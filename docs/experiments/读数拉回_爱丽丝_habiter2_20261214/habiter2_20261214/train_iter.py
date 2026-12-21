#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""train_iter.py — 机1 habit-SOTA迭代行使窗 A28 轮1 训练行使件（爱丽丝 2026-12-14·PR_MGD7 先钉后行使）

令源＝PI 1214 ≈14:07:27「请在机1上自择建立任务并实测watchdog，依据训练读数继续迭代」＋PI 1330 继续迭代支
  ＋PI 1623「下一轮点火请附带事件监控长任务或benchmark完成空转watchdog」＋PI 1652「依冗余读法迭代」。
A28 轮1 一次行使域打包（方案件 §二.4）：A-R1（habit_tx.py 事务形 causality 落码 v1.1·0 回填旧带）＋
  A-R2（每步提交路径四段埋点＋I/O 规模面＋总包络残差）＋B-R4（step_wall 计时源 perf_counter）。
值面（C-01 standing「长程值面自择或双审代」授权域自择·逐项理由 PR_MGD7 §一）：步数 1,000／峰值 lr 2e-5／
  warmup 25→cosine 至峰值 10%／ckpt 每 300 步滚动保留 2／ES4 五族帽 SEG_WALL 600s·TOTAL_WALL 1500s。
ES4 触发即停圈→KILLED_FROZEN→终止快照→rc=1 fail-loud 0 续跑 0 重试。
kimi 采点沿：非有限梯度当步 opt.step() 跳过（显式留痕）·不提交 habit 事件·证据边界 verbatim。
红线：主卷 SEALED 只读取材·写面限本行使目录·旧带（hablong_20261214 SEALED 纸带）0 触 0 改写·
  L-006 全单行·0 凭据入件·0 泛化/SOTA 结论（evidence_boundary）。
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

sys.path.insert(0, HABSOTA)
sys.path.insert(0, HERE)
from habsota_core import (
    FailLoud, HabitEventTape, HabitStateCarrier, HabitTelemetry,
    make_envelope, canon, chash, ts)
from habit_tx import (
    TX_SCHEMA_VERSION, TxHabitEventTape, TxFormationReducer,
    verify_from_genesis_causal, scan_half_records)

CFG_PATH = os.path.join(HERE, "config_iter.json")
if not os.path.exists(CFG_PATH):
    raise FailLoud("CONFIG_ITER_MISSING")
CFG = json.load(open(CFG_PATH, encoding="utf-8"))
RUN_ID = CFG["run_id"]
STEPS = int(CFG["steps"])
PEAK_LR = float(CFG["peak_lr"])
WARMUP = int(CFG["warmup_steps"])
LR_FLOOR_RATIO = float(CFG["lr_floor_ratio"])
MAXLEN = int(CFG["maxlen"])
CKPT_EVERY = int(CFG["ckpt_every"])
CKPT_KEEP = int(CFG["ckpt_keep"])
DISK_GATE_BYTES = int(CFG["disk_gate_bytes"])
ES4_SEG_WALL = int(CFG["es4"]["seg_wall_s"])
ES4_TOTAL_WALL = int(CFG["es4"]["total_wall_s"])
ES4_GRAD_CONSEC = int(CFG["es4"]["grad_consec"])
PC = time.perf_counter          # B-R4：计时源 perf_counter（F4 勘正行使）
T0 = time.time()                # 墙钟（对位 hablong 口径保留）
SEG_T0 = PC()
os.makedirs(OUT, exist_ok=True)
os.makedirs(CKPT_DIR, exist_ok=True)


def lr_at(step_index):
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


def save_checkpoint(torch, step, model, opt, tape_path, terminal=False, es4_rec=None):
    """存前盘面门→tmp 原子落盘→sha256 回读+尺寸留痕→轮换保留（terminal 件恒留不轮换）"""
    free = disk_free()
    if free < DISK_GATE_BYTES:
        raise FailLoud("ES4_DISK:free=%dB<gate=%dB" % (free, DISK_GATE_BYTES))
    tag = "terminal_step_%d" % step if terminal else "ckpt_step_%d" % step
    tmp = os.path.join(CKPT_DIR, tag + ".pt.tmp")
    fin = os.path.join(CKPT_DIR, tag + ".pt")
    payload = {
        "terminal": terminal, "es4_record": es4_rec, "step": step,
        "run_id": RUN_ID, "config": CFG, "schema": TX_SCHEMA_VERSION,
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
    frz = red.freeze("ES4_ITER:%s:%s" % (kind, json.dumps(rec, default=str)[:120]),
                     habit_id="HAB-train")
    snap_rec = None
    try:
        snap_rec = save_checkpoint(torch, step, model, opt, tape_path,
                                   terminal=True, es4_rec={"kind": kind, "record": rec})
    except FailLoud as e:
        snap_rec = {"terminal_snapshot": "N/A", "reason": str(e)[:160]}
    result = {
        "probe": "habsota_train_iter", "prereg": "PR_MGD7", "ts_start": ts(),
        "verdict": "TRAIN-ITER-ES4-HALTED",
        "es4": {"kind": kind, "record": rec, "freeze_verdict": frz.get("verdict")},
        "run_id": RUN_ID, "config": CFG, "halt_step": step,
        "gnc_skip_steps": gnc_skips, "terminal_snapshot": snap_rec,
        "wall_s": round(time.time() - T0, 2), "ts_end": ts(),
        "evidence_boundary": CFG.get("evidence_boundary", ""),
    }
    with open(os.path.join(OUT, "iter_summary.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("ES4_HALTED kind=%s step=%d wall=%s" % (kind, step, result["wall_s"]), flush=True)
    sys.exit(1)


def main():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    cfg_chk = {"dtype": CFG.get("numeric_domain", {}).get("dtype", "fp32"),
               "scaler": CFG.get("numeric_domain", {}).get("scaler", "none"),
               "optimizer": CFG.get("numeric_domain", {}).get("optimizer", "AdamW")}
    if cfg_chk["dtype"] == "fp16":
        raise FailLoud("CONFIG_REJECTED_FP16_DIRECT_TRAIN")
    if cfg_chk["scaler"] == "GS" and cfg_chk["dtype"] == "fp16":
        raise FailLoud("CONFIG_REJECTED_FP16_DIRECT_GS")

    tape = TxHabitEventTape(os.path.join(OUT, "shadow_tape.jsonl"))      # A-R1 事务形纸带
    carrier = HabitStateCarrier()
    red = TxFormationReducer(tape, carrier)                              # A-R1 causality 落码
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
    f_prof = open(os.path.join(OUT, "commit_profile.jsonl"), "a", encoding="utf-8")
    tape_path = os.path.join(OUT, "shadow_tape.jsonl")
    habit_path = os.path.join(OUT, "habit_stream.jsonl")
    training_stream = []
    applied_chain = []
    gnc_skip_steps = []
    grad_consec = 0
    losses = []
    ckpt_recs = []
    seg_start = PC()   # B-R4 口径段钟

    for step in range(1, STEPS + 1):
        now = time.time()
        if now - T0 > ES4_TOTAL_WALL:
            es4_halt(torch, red, carrier, model, opt, step - 1, "TOTAL_WALL",
                     {"wall_s": round(now - T0, 2), "cap": ES4_TOTAL_WALL}, tape_path, gnc_skip_steps)
        pnow = PC()
        if pnow - seg_start > ES4_SEG_WALL:
            es4_halt(torch, red, carrier, model, opt, step - 1, "SEG_WALL",
                     {"seg_wall_s": round(pnow - seg_start, 3), "cap": ES4_SEG_WALL,
                      "since_step": seg_step_mark[0]}, tape_path, gnc_skip_steps)
        lr_used = lr_at(step)
        for g in opt.param_groups:
            g["lr"] = lr_used
        ts_step = PC()                                                   # B-R4
        out = model(**enc)
        loss = out.loss
        lv = float(loss.detach().item())
        if not math.isfinite(lv):
            es4_halt(torch, red, carrier, model, opt, step, "NONFINITE_LOSS",
                     {"loss_raw": repr(lv), "step": step}, tape_path, gnc_skip_steps)
        loss.backward()
        gnc = grad_nonfinite_count(model)
        if gnc > 0:
            grad_consec += 1
            gnc_skip_steps.append(step)
            opt.zero_grad()
            rec = {"step": step, "loss_raw": lv, "lr_used": lr_used,
                   "gnc": gnc, "grad_skip": True, "applied": False,
                   "note": "kimi_risk3_nonfinite_grad_skip",
                   "step_wall_s": round(PC() - ts_step, 6)}
            f_train.write(canon(rec) + "\n")
            f_train.flush()
            training_stream.append(rec)
            losses.append(lv)
            if grad_consec >= ES4_GRAD_CONSEC:
                es4_halt(torch, red, carrier, model, opt, step, "GRAD_CONSEC",
                         {"consecutive": grad_consec, "cap": ES4_GRAD_CONSEC,
                          "last_step": step}, tape_path, gnc_skip_steps)
            continue
        grad_consec = 0
        wh_before = wsum(model)
        opt.step()
        opt.zero_grad()
        wh_after = wsum(model)
        applied = (wh_after != wh_before)
        applied_chain.append(applied)
        # —— A-R2 四段埋点（纯计时 0 判定）＋B-R4 perf_counter ——
        tape_bytes_b = os.path.getsize(tape_path)
        habit_bytes_b = os.path.getsize(habit_path)
        tape_stats_b = dict(tape.stats)
        t_ser0 = PC()
        rec = {"step": step, "loss_raw": lv, "lr_used": lr_used,
               "scale_reading": "n/a_c3_no_scaler", "gnc": gnc, "grad_skip": False,
               "applied": applied, "weight_hash_before": wh_before,
               "weight_hash_after": wh_after,
               "step_wall_s": round(PC() - ts_step, 6)}
        rec_line = canon(rec)
        tr_sha = chash(rec)
        t_ser1 = PC()
        env = make_envelope(
            "TrainingStepObserved", "HAB-train",
            {"run_id": RUN_ID, "step_id": step, "execution_record_sha": tr_sha,
             "readonly_view": {"loss_reading": lv, "lr_used": lr_used,
                               "gnc": gnc, "applied": applied}},
            run_id=RUN_ID, step_or_request_ref=str(step), input_sequence=step)
        env["artifact_refs"]["execution_record_sha"] = tr_sha
        t_ser2 = PC()                                                    # serialize 段毕
        hres = red.submit(env, tel)                                      # tape_submit 段（含事务落盘）
        t_sub1 = PC()
        if hres.get("verdict") != "COMMITTED":
            raise FailLoud("HABIT_SUBMIT_NOT_COMMITTED:%s" % hres.get("verdict"))
        tape_bytes_a = os.path.getsize(tape_path)
        f_train.write(rec_line + "\n")
        f_train.flush()
        f_habit.write(canon({"event_id": hres.get("event_id"), "verdict": hres["verdict"],
                             "logical_time": hres.get("logical_time"),
                             "training_record_sha": tr_sha, "step": step}) + "\n")
        f_habit.flush()
        habit_bytes_a = os.path.getsize(habit_path)
        t_flu1 = PC()                                                    # 双流 flush 段毕
        f_joint.write(canon({"run_id": RUN_ID, "step_id": step,
                             "training_record_sha": tr_sha,
                             "habit_event_id": hres.get("event_id"),
                             "habit_record_hash": hres.get("record_hash")}) + "\n")
        f_joint.flush()
        t_idx1 = PC()                                                    # 索引段毕
        step_wall = PC() - ts_step
        seg_sum = (t_ser2 - t_ser0) + (t_sub1 - t_ser2) + (t_flu1 - t_sub1) + (t_idx1 - t_flu1)
        prof = {"step": step,
                "t_serialize_s": round(t_ser2 - t_ser0, 6),
                "t_tape_submit_s": round(t_sub1 - t_ser2, 6),
                "t_stream_flush_s": round(t_flu1 - t_sub1, 6),
                "t_joint_index_s": round(t_idx1 - t_flu1, 6),
                "t_envelope_s": round(step_wall, 6),
                "t_residual_s": round(step_wall - seg_sum, 6),
                "tape_bytes_delta": tape_bytes_a - tape_bytes_b,
                "habit_bytes_delta": habit_bytes_a - habit_bytes_b,
                "tape_bytes_total": tape_bytes_a,
                "tape_fsync_total": tape.stats["fsync_file"],
                "tape_rename_total": tape.stats["rename"],
                "step_wall_s": round(step_wall, 6)}
        f_prof.write(canon(prof) + "\n")
        f_prof.flush()
        training_stream.append(rec)
        losses.append(lv)
        if not all(bool(torch.isfinite(p).all()) for p in model.parameters()):
            es4_halt(torch, red, carrier, model, opt, step, "NONFINITE_MASTER",
                     {"step": step}, tape_path, gnc_skip_steps)
        if step % 100 == 0:
            print("PROG step=%d/%d loss=%.6f lr=%.3e applied_pct=%.4f gnc_skips=%d wall=%.1fs "
                  "step_wall=%.4f resid=%.4f"
                  % (step, STEPS, lv, lr_used,
                     sum(applied_chain[-100:]) / max(1, len(applied_chain[-100:])),
                     len(gnc_skip_steps), time.time() - T0,
                     prof["step_wall_s"], prof["t_residual_s"]), flush=True)
        if step % CKPT_EVERY == 0:
            ck = save_checkpoint(torch, step, model, opt, tape_path)
            ckpt_recs.append(ck)
            seg_start = PC()
            seg_step_mark[0] = step
            print("CKPT step=%d sha16=%s size=%dB free_before=%dB wall=%.1fs"
                  % (step, ck["sha256_16"], ck["size_B"], ck["free_B_before"],
                     time.time() - T0), flush=True)

    f_train.close()
    f_habit.close()
    f_joint.close()
    f_prof.close()
    # 毕后三面机械核（0 判定·如实录）：causal 重放＋半条扫检＋终尖对表
    tape_verify = verify_from_genesis_causal(
        TxHabitEventTape(tape_path), TxFormationReducer(
            TxHabitEventTape(tape_path), HabitStateCarrier()))
    half_scan = scan_half_records(tape_path)
    profs = [json.loads(l) for l in open(os.path.join(OUT, "commit_profile.jsonl"),
                                         encoding="utf-8") if l.strip()]
    def agg(k):
        vs = [p[k] for p in profs]
        return {"mean": round(sum(vs) / len(vs), 6), "max": round(max(vs), 6),
                "sum": round(sum(vs), 4)} if vs else None
    result = {
        "probe": "habsota_train_iter", "prereg": "PR_MGD7", "ts_start": ts(),
        "verdict": "TRAIN-ITER-DONE",
        "schema": TX_SCHEMA_VERSION,
        "numeric_domain": {"form": "C3", "detail": "fp32 params raw AdamW（九度采认·C-01 standing 域内行使）"},
        "run_id": RUN_ID, "config": CFG, "load_s": load_s,
        "base_keys_count": len(base_keys),
        "steps_done": len(training_stream),
        "applied_chain_true": sum(applied_chain),
        "applied_chain_false": len(applied_chain) - sum(applied_chain),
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
        "ar1_verify": {"tape_verify_causal": tape_verify, "half_record_scan": half_scan,
                       "tx_schema": TX_SCHEMA_VERSION},
        "ar2_commit_profile": {
            "rows": len(profs),
            "t_serialize_s": agg("t_serialize_s"),
            "t_tape_submit_s": agg("t_tape_submit_s"),
            "t_stream_flush_s": agg("t_stream_flush_s"),
            "t_joint_index_s": agg("t_joint_index_s"),
            "t_residual_s": agg("t_residual_s"),
            "step_wall_s": agg("step_wall_s"),
            "tape_bytes_delta_sum": sum(p["tape_bytes_delta"] for p in profs),
            "habit_bytes_delta_sum": sum(p["habit_bytes_delta"] for p in profs),
            "tape_fsync_total_final": tape.stats["fsync_file"],
            "tape_rename_total_final": tape.stats["rename"],
            "note": "纯计时 0 判定·构成占比读数面（F2 消位域·归因定谳权 PI/主控）",
        },
        "tape_verify": tape_verify,   # 兼容 watchdog chain-done face grep 面
        "wall_s": round(time.time() - T0, 2), "ts_end": ts(),
        "evidence_boundary": CFG.get("evidence_boundary", ""),
    }
    with open(os.path.join(OUT, "iter_summary.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("TRAIN_ITER_DONE steps=%d applied=%d/%d ckpts=%d wall=%s tape_ok=%s"
          % (len(training_stream), sum(applied_chain), len(applied_chain),
             len(ckpt_recs), result["wall_s"], tape_verify["ok"]), flush=True)
    return 0


seg_step_mark = [0]

if __name__ == "__main__":
    try:
        sys.exit(main())
    except FailLoud as e:
        with open(os.path.join(OUT, "iter_summary.json"), "a", encoding="utf-8") as f:
            json.dump({"probe": "habsota_train_iter", "verdict": "FAIL_LOUD",
                       "fail_loud": str(e)[:300], "ts": ts()}, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("TRAIN_ITER_FAIL_LOUD", str(e)[:200], flush=True)
        sys.exit(1)
