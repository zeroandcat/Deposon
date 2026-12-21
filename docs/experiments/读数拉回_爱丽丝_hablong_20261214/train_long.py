#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""train_long.py — 机1 habit-SOTA 长程训练行使窗2 续件（爱丽丝 2026-12-14·PR_MGD6 先钉后行使）

长程值面（PI 1214 11:06 C-01「长程值面自择或双审代」授权域自择钉定·kimi 双审同意行使·一行可翻）：
  步数 6,000｜峰值 lr 2e-5｜warmup 150 步 linear → cosine 衰减至峰值 10%（floor 2e-6）｜
  checkpoint 每 1,000 步全量存盘（模型+opt+sched+遥测窗口+纸带锚）·滚动保留 config.ckpt_keep·
  存前盘面门（字节口径 27,262,965,760B）·存后 sha256 回读+尺寸留痕。
数值形＝C3（fp32 参数 raw AdamW·九度采认·fp16 直训/直挂 GS 配置拒）·冒烟值 0 外推（独立新钉）。
ES4 判死线长程形：NONFINITE（loss/master 非有限）/GRAD_CONSEC（连续≥5 步非有限梯度计数>0）/
  SEG_WALL（段墙>900s）/TOTAL_WALL（总墙>2,700s）/DISK（存前盘面不足）——触发即停圈→
  KILLED_FROZEN（仅追加终止审计）→终止快照（terminal 标注异常性质）→rc=1 fail-loud 0 续跑 0 重试。
kimi 审读采点③落码：非有限梯度当步 opt.step() 跳过（显式留痕 grad_nonfinite_skip）·
  不记有效权重校验通过·不提交 habit 事件（T3 甲-7 权重校验后方提交强化）。
红线：主卷 SEALED 只读取材·habit 层双流分立（run_id+step_id 关联不共写）·
  写面限本目录（train/ ckpts/ log）·底座只读载入·L-006 全单行·0 凭据入件。
证据边界（kimi 采点①）：6,000 步×3 SEALED×maxlen 64 结果只证本窗稳定性/收敛与机械受验·
  0 外推泛化/完整 benchmark/SOTA 结论。
"""
import hashlib
import importlib.util
import json
import math
import os
import shutil
import sys
import time

HABSOTA = "/root/autodl-tmp/runs/habsota_20261214"
RUNS_SRC = "/root/autodl-tmp/runs/mg_try_20261209"
BASE = "/root/autodl-tmp/models/Qwen3-0.6B"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "train")
CKPT_DIR = os.path.join(HERE, "ckpts")
DISK_GATE_BYTES = 27262965760          # 26,000MiB 字节整写（kimi 采点②口径统一）
ES4_SEG_WALL = 900
ES4_TOTAL_WALL = 2700
ES4_GRAD_CONSEC = 5

sys.path.insert(0, HABSOTA)
from habsota_core import (
    FailLoud, FormationReducer, HabitEventTape, HabitStateCarrier, HabitTelemetry,
    make_envelope, canon, chash, ts)

CFG_PATH = os.path.join(HERE, "config_long.json")
if not os.path.exists(CFG_PATH):
    raise FailLoud("CONFIG_LONG_MISSING")
CFG = json.load(open(CFG_PATH, encoding="utf-8"))
RUN_ID = CFG["run_id"]
STEPS = int(CFG["steps"])
PEAK_LR = float(CFG["peak_lr"])
WARMUP = int(CFG["warmup_steps"])
LR_FLOOR_RATIO = float(CFG["lr_floor_ratio"])
MAXLEN = int(CFG["maxlen"])
CKPT_EVERY = int(CFG["ckpt_every"])
CKPT_KEEP = int(CFG["ckpt_keep"])
T0 = time.time()
SEG_T0 = T0
os.makedirs(OUT, exist_ok=True)
os.makedirs(CKPT_DIR, exist_ok=True)


def lr_at(step_index):
    """peak lr × warmup × cosine（确定性公式·resume 由 step_index 重导出）"""
    if step_index <= WARMUP:
        wr = step_index / float(WARMUP)
        cr = 1.0
    else:
        wr = 1.0
        prog = (step_index - WARMUP) / float(STEPS - WARMUP)
        cr = LR_FLOOR_RATIO + (1.0 - LR_FLOOR_RATIO) * 0.5 * (1.0 + math.cos(math.pi * prog))
    return PEAK_LR * wr * cr


def load_texts():
    """主卷三 SEALED 条目取材（只读·前窗同径 0 改）"""
    spec = importlib.util.spec_from_file_location(
        "mg_probe_d_sealedpair", RUNS_SRC + "/mg_probe_d_sealedpair.py")
    pd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pd)
    tape = pd.Tape(RUNS_SRC + "/pb_tape.jsonl")
    racc = []
    with open(RUNS_SRC + "/r_account.jsonl") as f:
        for line in f:
            line = line.strip()
            if line:
                racc.append(json.loads(line))
    texts = [pd.read_memory(tape, a["substrate_ref"])["text"] for a in racc]
    if len(texts) != 3:
        raise FailLoud("MAIN_VOLUME_READ_COUNT_%d" % len(texts))
    return texts


def wsum(model):
    h = hashlib.sha256()
    s = 0.0
    for p in model.parameters():
        s += float(p.detach().double().sum().item())
    h.update(repr(s).encode())
    return h.hexdigest()[:16]


def grad_nonfinite_count(model):
    import torch
    n = 0
    for p in model.parameters():
        if p.grad is not None and not bool(torch.isfinite(p.grad).all()):
            n += 1
    return n


def disk_free():
    return shutil.disk_usage(HERE).free


def file_sha256(path, chunk=1 << 22):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def save_checkpoint(torch, step, model, opt, tel_tail, tape_path, terminal=False, es4_rec=None):
    """存前盘面门→tmp 原子落盘→sha256 回读+尺寸留痕→轮换保留（terminal 件恒留不轮换）"""
    free = disk_free()
    if free < DISK_GATE_BYTES:
        raise FailLoud("ES4_DISK:free=%dB<gate=%dB" % (free, DISK_GATE_BYTES))
    tag = "terminal_step_%d" % step if terminal else "ckpt_step_%d" % step
    tmp = os.path.join(CKPT_DIR, tag + ".pt.tmp")
    fin = os.path.join(CKPT_DIR, tag + ".pt")
    payload = {
        "terminal": terminal, "es4_record": es4_rec, "step": step,
        "run_id": RUN_ID, "config": CFG, "telemetry_tail": tel_tail,
        "model": model.state_dict(), "opt": opt.state_dict(),
        "sched": {"step_index": step, "formula": "lr_at(step_index) deterministic"},
    }
    try:
        tape_lines = sum(1 for _ in open(tape_path, "rb"))
    except OSError:
        tape_lines = -1
    payload["tape_anchor"] = {"lines": tape_lines, "sha256_16": file_sha256(tape_path)[:16]}
    torch.save(payload, tmp)
    os.replace(tmp, fin)
    sha = file_sha256(fin)
    size = os.path.getsize(fin)
    rec = {"tag": tag, "step": step, "terminal": terminal, "sha256_16": sha[:16],
           "size_B": size, "free_B_before": free, "ts": ts()}
    with open(os.path.join(CKPT_DIR, "ckpt_log.jsonl"), "a", encoding="utf-8") as f:
        f.write(canon(rec) + "\n")
    if not terminal:
        mine = sorted([f for f in os.listdir(CKPT_DIR)
                       if f.startswith("ckpt_step_") and f.endswith(".pt")],
                      key=lambda n: int(n.split("_")[2].split(".")[0]))
        while len(mine) > CKPT_KEEP:
            old = os.path.join(CKPT_DIR, mine[0])
            with open(os.path.join(CKPT_DIR, "ckpt_log.jsonl"), "a", encoding="utf-8") as f:
                f.write(canon({"rotated": os.path.basename(old), "step": step, "ts": ts()}) + "\n")
            os.remove(old)
            mine = mine[1:]
    return rec


def es4_halt(torch, red, carrier, model, opt, step, kind, rec, tape_path, gnc_skips):
    """ES4 统一停段径：冻结→终止快照（盘面门足时·DISK 族 N/A 如实录）→summary→rc=1"""
    frz = red.freeze("ES4_LONG:%s:%s" % (kind, json.dumps(rec, default=str)[:120]),
                     habit_id="HAB-train")
    snap_rec = None
    try:
        snap_rec = save_checkpoint(torch, step, model, opt, [], tape_path,
                                   terminal=True, es4_rec={"kind": kind, "record": rec})
    except FailLoud as e:
        snap_rec = {"terminal_snapshot": "N/A", "reason": str(e)[:160]}
    result = {
        "probe": "habsota_train_long", "prereg": "PR_MGD6", "ts_start": ts(),
        "verdict": "TRAIN-LONG-ES4-HALTED", "es4": {"kind": kind, "record": rec,
                                                    "freeze_verdict": frz.get("verdict")},
        "run_id": RUN_ID, "config": CFG, "halt_step": step,
        "gnc_skip_steps": gnc_skips, "terminal_snapshot": snap_rec,
        "wall_s": round(time.time() - T0, 2), "ts_end": ts(),
        "evidence_boundary": CFG.get("evidence_boundary", ""),
    }
    with open(os.path.join(OUT, "train_long_summary.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("ES4_HALTED kind=%s step=%d wall=%s" % (kind, step, result["wall_s"]), flush=True)
    sys.exit(1)


def main():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    cfg_chk = {"dtype": CFG.get("dtype", "fp32"), "scaler": CFG.get("scaler", "none"),
               "optimizer": CFG.get("optimizer", "AdamW")}
    if cfg_chk["dtype"] == "fp16":
        raise FailLoud("CONFIG_REJECTED_FP16_DIRECT_TRAIN")
    if cfg_chk["scaler"] == "GS" and cfg_chk["dtype"] == "fp16":
        raise FailLoud("CONFIG_REJECTED_FP16_DIRECT_GS")

    tape = HabitEventTape(os.path.join(OUT, "shadow_tape.jsonl"))
    carrier = HabitStateCarrier()
    red = FormationReducer(tape, carrier)
    carrier.hold(red.empty_state())
    tel = HabitTelemetry(red)
    carrier.roundtrip_selfcheck()

    texts = load_texts()
    tok = AutoTokenizer.from_pretrained(BASE)
    t0 = time.time()
    model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=torch.float32).cuda()
    model.train()
    load_s = round(time.time() - t0, 2)
    base_keys = sorted(model.state_dict().keys())
    enc = tok(texts, return_tensors="pt", padding=True, truncation=True, max_length=MAXLEN)
    enc = {k: v.to("cuda") for k, v in enc.items()}
    labels = enc["input_ids"].clone()
    labels[enc["attention_mask"] == 0] = -100
    enc["labels"] = labels
    opt = torch.optim.AdamW(model.parameters(), lr=lr_at(1))

    f_train = open(os.path.join(OUT, "training_stream.jsonl"), "a", encoding="utf-8")
    f_habit = open(os.path.join(OUT, "habit_stream.jsonl"), "a", encoding="utf-8")
    f_joint = open(os.path.join(OUT, "joint_index.jsonl"), "a", encoding="utf-8")
    training_stream = []
    applied_chain = []
    gnc_skip_steps = []
    grad_consec = 0
    losses = []
    ckpt_recs = []
    seg_start = T0

    for step in range(1, STEPS + 1):
        now = time.time()
        if now - T0 > ES4_TOTAL_WALL:
            es4_halt(torch, red, carrier, model, opt, step - 1, "TOTAL_WALL",
                     {"wall_s": round(now - T0, 2), "cap": ES4_TOTAL_WALL},
                     os.path.join(OUT, "shadow_tape.jsonl"), gnc_skip_steps)
        if now - seg_start > ES4_SEG_WALL:
            es4_halt(torch, red, carrier, model, opt, step - 1, "SEG_WALL",
                     {"seg_wall_s": round(now - seg_start, 2), "cap": ES4_SEG_WALL,
                      "since_step": seg_step_mark[0]},
                     os.path.join(OUT, "shadow_tape.jsonl"), gnc_skip_steps)
        lr_used = lr_at(step)
        for g in opt.param_groups:
            g["lr"] = lr_used
        ts_step = time.time()
        out = model(**enc)
        loss = out.loss
        lv = float(loss.detach().item())
        if not math.isfinite(lv):
            es4_halt(torch, red, carrier, model, opt, step, "NONFINITE_LOSS",
                     {"loss_raw": repr(lv), "step": step},
                     os.path.join(OUT, "shadow_tape.jsonl"), gnc_skip_steps)
        loss.backward()
        gnc = grad_nonfinite_count(model)
        if gnc > 0:
            grad_consec += 1
            gnc_skip_steps.append(step)
            opt.zero_grad()
            rec = {"step": step, "loss_raw": lv, "lr_used": lr_used,
                   "gnc": gnc, "grad_skip": True, "applied": False,
                   "note": "kimi_risk3_nonfinite_grad_skip",
                   "step_wall_s": round(time.time() - ts_step, 3)}
            f_train.write(canon(rec) + "\n")
            f_train.flush()
            training_stream.append(rec)
            losses.append(lv)
            if grad_consec >= ES4_GRAD_CONSEC:
                es4_halt(torch, red, carrier, model, opt, step, "GRAD_CONSEC",
                         {"consecutive": grad_consec, "cap": ES4_GRAD_CONSEC,
                          "last_step": step},
                         os.path.join(OUT, "shadow_tape.jsonl"), gnc_skip_steps)
            continue
        grad_consec = 0
        wh_before = wsum(model)
        opt.step()
        opt.zero_grad()
        wh_after = wsum(model)
        applied = (wh_after != wh_before)
        applied_chain.append(applied)
        rec = {"step": step, "loss_raw": lv, "lr_used": lr_used,
               "scale_reading": "n/a_c3_no_scaler", "gnc": gnc, "grad_skip": False,
               "applied": applied, "weight_hash_before": wh_before,
               "weight_hash_after": wh_after,
               "step_wall_s": round(time.time() - ts_step, 3)}
        f_train.write(canon(rec) + "\n")
        f_train.flush()
        training_stream.append(rec)
        losses.append(lv)
        tr_sha = chash(rec)
        env = make_envelope(
            "TrainingStepObserved", "HAB-train",
            {"run_id": RUN_ID, "step_id": step, "execution_record_sha": tr_sha,
             "readonly_view": {"loss_reading": lv, "lr_used": lr_used,
                               "gnc": gnc, "applied": applied}},
            run_id=RUN_ID, step_or_request_ref=str(step), input_sequence=step)
        env["artifact_refs"]["execution_record_sha"] = tr_sha
        hres = red.submit(env, tel)
        f_habit.write(canon({"event_id": hres.get("event_id"), "verdict": hres["verdict"],
                             "logical_time": hres.get("logical_time"),
                             "training_record_sha": tr_sha, "step": step}) + "\n")
        f_habit.flush()
        f_joint.write(canon({"run_id": RUN_ID, "step_id": step,
                             "training_record_sha": tr_sha,
                             "habit_event_id": hres.get("event_id"),
                             "habit_record_hash": hres.get("record_hash")}) + "\n")
        f_joint.flush()
        if not all(bool(torch.isfinite(p).all()) for p in model.parameters()):
            es4_halt(torch, red, carrier, model, opt, step, "NONFINITE_MASTER",
                     {"step": step},
                     os.path.join(OUT, "shadow_tape.jsonl"), gnc_skip_steps)
        if step % 100 == 0:
            print("PROG step=%d/%d loss=%.6f lr=%.3e applied_pct=%.4f gnc_skips=%d wall=%.1fs"
                  % (step, STEPS, lv, lr_used,
                     sum(applied_chain[-100:]) / max(1, len(applied_chain[-100:])),
                     len(gnc_skip_steps), time.time() - T0), flush=True)
        if step % CKPT_EVERY == 0:
            tel_tail = [{"step": r["step"], "loss_raw": r["loss_raw"],
                         "applied": r["applied"]} for r in training_stream[-10:]]
            ck = save_checkpoint(torch, step, model, opt, tel_tail,
                                 os.path.join(OUT, "shadow_tape.jsonl"))
            ckpt_recs.append(ck)
            seg_start = time.time()
            seg_step_mark[0] = step
            print("CKPT step=%d sha16=%s size=%dB free_before=%dB wall=%.1fs"
                  % (step, ck["sha256_16"], ck["size_B"], ck["free_B_before"],
                     time.time() - T0), flush=True)

    f_train.close()
    f_habit.close()
    f_joint.close()
    result = {
        "probe": "habsota_train_long", "prereg": "PR_MGD6", "ts_start": ts(),
        "verdict": "TRAIN-LONG-DONE",
        "numeric_domain": {"form": "C3", "detail": "fp32 params raw AdamW（九度采认·本窗值面授权行使）"},
        "run_id": RUN_ID, "config": CFG, "load_s": load_s,
        "base_keys_count": len(base_keys),
        "steps_done": len(training_stream),
        "applied_chain_true": sum(applied_chain), "applied_chain_false": len(applied_chain) - sum(applied_chain),
        "gnc_skip_steps": gnc_skip_steps,
        "loss": {"first": losses[0] if losses else None, "last": losses[-1] if losses else None,
                 "min": min(losses) if losses else None, "max": max(losses) if losses else None,
                 "tail50_mean": (sum(losses[-50:]) / len(losses[-50:])) if losses else None},
        "ckpt_records": ckpt_recs,
        "es4": {"armed": True, "triggered": None},
        "telemetry_after": {
            "observation_log_len": len(carrier.view()["observation_log"]),
            "logical_time": carrier.view()["logical_time"],
        },
        "tape_verify": red.replay_from_tape(),
        "wall_s": round(time.time() - T0, 2), "ts_end": ts(),
        "evidence_boundary": CFG.get("evidence_boundary", ""),
    }
    with open(os.path.join(OUT, "train_long_summary.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("TRAIN_LONG_DONE steps=%d applied=%d/%d ckpts=%d wall=%s" % (
        len(training_stream), sum(applied_chain), len(applied_chain),
        len(ckpt_recs), result["wall_s"]), flush=True)
    return 0


seg_step_mark = [0]

if __name__ == "__main__":
    try:
        sys.exit(main())
    except FailLoud as e:
        with open(os.path.join(OUT, "train_long_summary.json"), "a", encoding="utf-8") as f:
            json.dump({"probe": "habsota_train_long", "verdict": "FAIL_LOUD",
                       "fail_loud": str(e)[:300], "ts": ts()}, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("TRAIN_LONG_FAIL_LOUD", str(e)[:200], flush=True)
        sys.exit(1)
