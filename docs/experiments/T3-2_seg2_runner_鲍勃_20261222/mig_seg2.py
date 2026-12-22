#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mig_seg2.py — PR_MGD14 迁移线续燃正式臂第二段（seg2）行使器草稿（鲍勃-实验分析师 2026-12-22·队260 案头成包窗）

定义件＝handover/爱丽丝_T3迁移测试后续段_20261217.md `3f836313ae86200f` §四 段 T3-2：
  「seg2 续燃行使（PR_MGD14-continuation-formal-seg2 形·预注册先行制先钉后行使）」。
底本＝mig_formal1.py `16b95b89621ffea2`/401 行（seg1 行使器·队43·MIG-FORMAL1-DONE）·原件 0 触。
形沿＝seg1 行使器最小改动径·0 另起炉灶：ES4 帽族/fail-loud/A-R1 事务带形/A-R2 四段埋点/
  因果带 genesis 验证/param_subset proven form/ckpt 写面/读出流＝逐行沿袭。
改动面（逐处·见包 README §二 diff 表）：
  ①路径与钉定值全部改由配置件承载（paths/prereg/resume）＋预注册件 sha16 门（名＋指纹不合即拒跑）
  ②续燃恢复段：ckpt_step_0200.pt（model+opt 全态）在位核→载入→恢复保真核（trainable 权重和哈希对 seg1 末步
    weight_hash_after·等值机械核·非阈值）→resume_check.json 先落盘
  ③步号＝全局步（start_step＋seg2 步序）·lr 调度按 seg2 步序重钉（两读位见预注册件 §四）
  ④habit_id HAB-migseg2·新 tape 新 out 域（seg1 out/ 0 触·出口件 0 覆盖守卫）
  ⑤verdict MIG-SEG2-DONE／MIG-SEG2-ES4-HALTED·出口件清单 exit_files_check.json
红线：先钉后跑（预注册件 sha16 门）·fail-loud·0 值面定谳·0 泛化/benchmark/SOTA 结论·
  写面限配置 out 白名单域·0 凭据入件·0 下载。本件为草稿·有卡行使归主控编排〔A.45〕。
"""
import hashlib
import importlib.util
import json
import math
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CFG_PATH = os.environ.get("T32_CONFIG", os.path.join(HERE, "config_seg2.json"))


class FailLoud(Exception):
    pass


def gate_fail(msg):
    """模块级前置门 fail-loud 统一出口（ABORTED·rc=2·0 读数产生）"""
    print("FAIL_LOUD %s" % msg, flush=True)
    sys.exit(2)


if not os.path.exists(CFG_PATH):
    raise FailLoud("CONFIG_MISSING:%s" % CFG_PATH)
CFG = json.load(open(CFG_PATH, encoding="utf-8"))
P = CFG["paths"]
CODE, SEALED, BASE, OUT = P["code"], P["sealed"], P["base"], P["out"]
RUN_ID = CFG["run_id"]
START_STEP = int(CFG["start_step"])
STEPS = int(CFG["steps"])
PEAK_LR = float(CFG["peak_lr"])
WARMUP = int(CFG["warmup_steps"])
LR_FLOOR_RATIO = float(CFG["lr_floor_ratio"])
MAXLEN = int(CFG["maxlen"])
DISK_GATE_BYTES = int(CFG["disk_gate_bytes"])
ES4_SEG_WALL = int(CFG["es4"]["seg_wall_s"])
ES4_TOTAL_WALL = int(CFG["es4"]["total_wall_s"])
ES4_GRAD_CONSEC = int(CFG["es4"]["grad_consec"])
CKPT_EVERY = int(CFG.get("ckpt_every", 0))
SUB = CFG["param_subset"]
RS = CFG["resume"]
DTYPE = CFG["numeric_domain"]["dtype"]
HABIT_ID = CFG["habit_id"]
DEVICE = CFG.get("device", "cuda")          # 缺省 cuda＝生产行为；cpu 仅结构冒烟配置使用
EXPECT = CFG["code_expect_sha16"]
PC = time.perf_counter
T0 = time.time()
SEG_T0 = PC()


def ts():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def lr_at(step_index):
    """seg2 步序（1..STEPS）上的 lr 调度·函数形与 seg1 逐字同（0 改形）·定义域＝seg2 步序（预注册件 §四 两读位①）"""
    if step_index <= WARMUP:
        wr = step_index / float(WARMUP)
        cr = 1.0
    else:
        wr = 1.0
        prog = (step_index - WARMUP) / float(STEPS - WARMUP)
        cr = LR_FLOOR_RATIO + (1.0 - LR_FLOOR_RATIO) * 0.5 * (1.0 + math.cos(math.pi * prog))
    return PEAK_LR * wr * cr


def load_texts():
    """SEALED 主卷三取材（seg1 同径 0 改）；仅结构冒烟配置以 texts_fixture 替代（非读数·仅结构直证）"""
    if CFG.get("texts_fixture") is not None:
        texts = list(CFG["texts_fixture"])
        mode = "texts_fixture(SMOKE_ONLY)"
    else:
        spec = importlib.util.spec_from_file_location(
            "mg_probe_d_sealedpair", SEALED + "/mg_probe_d_sealedpair.py")
        pd = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pd)
        tape = pd.Tape(SEALED + "/pb_tape.jsonl")
        racc = []
        with open(SEALED + "/r_account.jsonl") as f:
            for line in f:
                line = line.strip()
                if line:
                    racc.append(json.loads(line))
        texts = [pd.read_memory(tape, a["substrate_ref"])["text"] for a in racc]
        mode = "sealed_main_volume"
    if len(texts) != 3:
        raise FailLoud("MAIN_VOLUME_READ_COUNT_%d" % len(texts))
    return texts, mode


def fsha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 22)
            if not b:
                break
            h.update(b)
    return h.hexdigest()[:16]


def wsum_trainable(params):
    """与 seg1 逐字同（0 改形）＝恢复保真核的对表口径"""
    h = hashlib.sha256()
    s = 0.0
    for p in params:
        s += float(p.detach().double().sum().item())
    h.update(repr(s).encode())
    return h.hexdigest()[:16]


def grad_nonfinite_count(params):
    import torch
    n = 0
    for p in params:
        if p.grad is not None and not bool(torch.isfinite(p.grad).all()):
            n += 1
    return n


def disk_free():
    return shutil.disk_usage(HERE).free


def write_exit_files_check(status):
    exp = ["iter_summary.json", "training_stream.jsonl", "habit_stream.jsonl", "joint_index.jsonl",
           "commit_profile.jsonl", "shadow_tape.jsonl", "resume_check.json"]
    ck = sorted(f for f in os.listdir(os.path.join(OUT, "ckpts"))
                if f.startswith("ckpt_step_") and f.endswith(".pt")) \
        if os.path.isdir(os.path.join(OUT, "ckpts")) else []
    present = [f for f in exp if os.path.exists(os.path.join(OUT, f))]
    rec = {"status": status, "expected": exp, "present": present,
           "missing": [f for f in exp if f not in present], "ckpt_files": ck,
           "ts": ts(), "note": "structure check only; 0 reading verdict"}
    with open(os.path.join(OUT, "exit_files_check.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
    return rec


def es4_halt(step, kind, rec, tape, gnc_skips, red):
    """ES4 统一停段径（seg1 同形）：冻结→verify 因果带→summary→exit 清单→rc=1（ckpt 写面 halt 径 0 触）"""
    try:
        frz = red.freeze("ES4_SEG2:%s:%s" % (kind, json.dumps(rec, default=str)[:120]),
                         habit_id=HABIT_ID)
    except Exception as fe:
        frz = {"verdict": "FREEZE_ERROR:%s" % str(fe)[:120]}
    try:
        vres = verify_from_genesis_causal(tape, red)
        vstate = "CAUSAL_VERIFY_%s" % ("OK" if vres.get("ok") else "NOT_OK")
    except Exception as ve:
        vstate = "CAUSAL_VERIFY_ERROR:%s" % str(ve)[:160]
    result = {
        "probe": "mig_seg2", "prereg": CFG["prereg"]["name"], "prereg_sha16": PREREG_SHA16,
        "mode": CFG["mode"], "ts_start": TS_START,
        "verdict": "MIG-SEG2-ES4-HALTED",
        "es4": {"kind": kind, "record": rec, "freeze_verdict": frz.get("verdict")},
        "run_id": RUN_ID, "config": CFG, "halt_step": step, "halt_seg2_step": step - START_STEP,
        "gnc_skip_steps": gnc_skips, "causal_verify": vstate,
        "carrier_sha": carrier_sha, "base_domain": BASE,
        "wall_s": round(time.time() - T0, 2), "ts_end": ts(),
        "evidence_boundary": CFG["evidence_boundary"],
    }
    with open(os.path.join(OUT, "iter_summary.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    write_exit_files_check("halted")
    print("ES4_HALTED kind=%s step=%d wall=%s" % (kind, step, result["wall_s"]), flush=True)
    sys.exit(1)


# —— ⓪ 预注册件钉定门（先钉后跑·名＋sha16 合方行·队255 R2-10 形制）——
PR = CFG["prereg"]
PREREG_PATH = None
for cand in PR["path_candidates"]:
    if os.path.exists(cand):
        PREREG_PATH = cand
        break
if PREREG_PATH is None:
    gate_fail("PREREG_NOT_FOUND:%s" % PR["name"])
PREREG_SHA16 = fsha16(PREREG_PATH)
if PREREG_SHA16 != PR["sha16"]:
    gate_fail("PREREG_SHA_MISMATCH:%s!=%s" % (PREREG_SHA16, PR["sha16"]))
TS_START = ts()

# —— ① 写面守卫（出口件 0 覆盖·seg1 out/ 另域 0 触）——
for fb in CFG.get("forbidden_out", []):            # 配置钉定禁写域（seg1 out/ 等）
    if os.path.abspath(OUT) == os.path.abspath(fb):
        gate_fail("OUT_IN_FORBIDDEN_DOMAIN:%s" % fb)
os.makedirs(OUT, exist_ok=True)
if os.path.exists(os.path.join(OUT, "iter_summary.json")):
    gate_fail("OUT_NOT_FRESH_EXIT_FILE_PRESENT")
if os.path.exists(os.path.join(OUT, "training_stream.jsonl")):
    gate_fail("OUT_NOT_FRESH_TRAINING_STREAM_PRESENT")
print("PREREG_PINNED name=%s sha16=%s path=%s" % (PR["name"], PREREG_SHA16, PREREG_PATH), flush=True)

# —— ② 迁移件指纹核（配置钉定值·上盘对位值核后 import·fail-loud·seg1 EXPECT 同值＝生产配置）——
for fn, exp in EXPECT.items():
    got = fsha16(os.path.join(CODE, fn))
    if got != exp:
        gate_fail("MIG_CODE_MISMATCH:%s:%s!=%s" % (fn, got, exp))

sys.path.insert(0, CODE)
from habsota_core import (  # noqa: E402
    HabitStateCarrier, HabitTelemetry, make_envelope, canon, chash)
from habit_tx import (  # noqa: E402
    TX_SCHEMA_VERSION, TxHabitEventTape, TxFormationReducer,
    verify_from_genesis_causal)


def save_ckpt(model, opt, step, ckpt_dir):
    """ckpt 写面（seg1 同 schema 五键·0 改形）：model+opt 全态·写后存在性＋字节数核（fail-loud）"""
    import torch
    os.makedirs(ckpt_dir, exist_ok=True)
    path = os.path.join(ckpt_dir, "ckpt_step_%04d.pt" % step)
    if os.path.exists(path):
        raise FailLoud("CKPT_EXISTS_NO_OVERWRITE:%s" % path)
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(),
                "step": step, "run_id": RUN_ID, "carrier_sha": carrier_sha}, path)
    sz = os.path.getsize(path)
    if sz <= 0:
        raise FailLoud("CKPT_WRITE_EMPTY:%s" % path)
    return {"path": path, "bytes": sz, "ts": ts()}


def main():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tape = TxHabitEventTape(os.path.join(OUT, "shadow_tape.jsonl"))
    global carrier_sha
    carrier = HabitStateCarrier()
    red = TxFormationReducer(tape, carrier)
    carrier.hold(red.empty_state())
    tel = HabitTelemetry(red)
    carrier.roundtrip_selfcheck()
    carrier_sha = fsha16(os.path.join(CODE, "habsota_core.py"))

    # —— ③ 续燃恢复段前置核（在位/字节数/可选 sha16·配置钉定值·不合即 fail-loud·0 读数产生）——
    t_ck = time.time()
    ck_path = RS["ckpt_path"]
    if not os.path.exists(ck_path):
        raise FailLoud("RESUME_CKPT_MISSING:%s" % ck_path)
    ck_bytes = os.path.getsize(ck_path)
    if ck_bytes != int(RS["expect_bytes"]):
        raise FailLoud("RESUME_CKPT_BYTES_MISMATCH:%d!=%d" % (ck_bytes, int(RS["expect_bytes"])))
    ck_sha16 = fsha16(ck_path) if RS.get("expect_sha16") else None
    if ck_sha16 is not None and ck_sha16 != RS["expect_sha16"]:
        raise FailLoud("RESUME_CKPT_SHA_MISMATCH:%s!=%s" % (ck_sha16, RS["expect_sha16"]))
    ck = torch.load(ck_path, map_location="cpu", weights_only=False)
    for key, expk in (("step", "expect_step"), ("run_id", "expect_run_id"),
                      ("carrier_sha", "expect_carrier_sha")):
        if ck.get(key) != RS[expk]:
            raise FailLoud("RESUME_CKPT_FIELD_MISMATCH:%s:%r!=%r" % (key, ck.get(key), RS[expk]))
    if int(ck["step"]) != START_STEP:
        raise FailLoud("RESUME_STEP_START_STEP_MISMATCH:%d!=%d" % (int(ck["step"]), START_STEP))

    texts, texts_mode = load_texts()
    tok = AutoTokenizer.from_pretrained(BASE)
    t0 = time.time()
    model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=getattr(torch, DTYPE)).to(DEVICE)
    model.train()
    load_s = round(time.time() - t0, 2)

    # —— param_subset proven form（seg1 逐字同·0 改形·恢复段须先定 trainable 集再载 opt 态）——
    names = [n for n, _ in model.named_parameters()]
    layer_ids = sorted({int(n.split(".")[2]) for n in names
                        if n.startswith("model.layers.") and len(n.split(".")) > 3})
    last_layers = set(layer_ids[-int(SUB["train_last_n_layers"]):])
    trainable, frozen_n = [], 0
    for n, p in model.named_parameters():
        is_last = n.startswith("model.layers.") and len(n.split(".")) > 3 and int(n.split(".")[2]) in last_layers
        is_emb = n.startswith("model.embed_tokens")
        if is_last or is_emb:
            p.requires_grad_(True)
            trainable.append(p)
        else:
            p.requires_grad_(False)
            frozen_n += 1
    if not trainable:
        raise FailLoud("TRAINABLE_SUBSET_EMPTY")
    n_train = sum(p.numel() for p in trainable)
    n_total = sum(p.numel() for p in model.parameters())

    # —— 载入 model+opt 全态（strict）＋恢复保真核（哈希等值机械核·非阈值·配置 expect_wsum_sha16）——
    model.load_state_dict(ck["model"], strict=True)
    opt = torch.optim.AdamW(trainable, lr=lr_at(1))
    opt.load_state_dict(ck["opt"])
    opt_state_n = sum(len(v) for v in opt.state.values()) if isinstance(opt.state, dict) else None
    wsum_loaded = wsum_trainable(trainable)
    wsum_match = (wsum_loaded == RS["expect_wsum_sha16"]) if RS.get("expect_wsum_sha16") else None
    resume_check = {
        "ckpt_path": ck_path, "ckpt_bytes": ck_bytes,
        "ckpt_sha16": ck_sha16 if ck_sha16 is not None else "not_provided_in_config",
        "ckpt_step": int(ck["step"]), "ckpt_run_id": ck["run_id"], "ckpt_carrier_sha": ck["carrier_sha"],
        "model_state_loaded_strict": True, "opt_state_loaded": True,
        "opt_state_entries": opt_state_n, "opt_param_groups": len(opt.param_groups),
        "trainable_tensors": len(trainable), "frozen_tensors": frozen_n,
        "trainable_params": n_train, "total_params": n_total,
        "wsum_sha16_loaded": wsum_loaded,
        "expect_wsum_sha16": RS.get("expect_wsum_sha16", "not_provided_in_config"),
        "wsum_match": wsum_match,
        "ckpt_load_wall_s": round(time.time() - t_ck, 2),
        "ts": ts(), "note": "mechanical equality check (hash equality), not a threshold; 判读归主控",
    }
    with open(os.path.join(OUT, "resume_check.json"), "w", encoding="utf-8") as f:
        json.dump(resume_check, f, ensure_ascii=False, indent=1)
    print("RESUME_LOADED wsum_match=%s ckpt_load_wall=%ss" % (wsum_match, resume_check["ckpt_load_wall_s"]), flush=True)
    if wsum_match is False:
        raise FailLoud("RESUME_WSUM_MISMATCH:%s!=%s" % (wsum_loaded, RS["expect_wsum_sha16"]))
    del ck

    enc = tok(texts, return_tensors="pt", padding=True, truncation=True, max_length=MAXLEN)
    enc = {k: v.to(DEVICE) for k, v in enc.items()}
    labels = enc["input_ids"].clone()
    labels[enc["attention_mask"] == 0] = -100
    enc["labels"] = labels

    f_train = open(os.path.join(OUT, "training_stream.jsonl"), "a", encoding="utf-8")
    f_habit = open(os.path.join(OUT, "habit_stream.jsonl"), "a", encoding="utf-8")
    f_joint = open(os.path.join(OUT, "joint_index.jsonl"), "a", encoding="utf-8")
    f_prof = open(os.path.join(OUT, "commit_profile.jsonl"), "a", encoding="utf-8")
    tape_path = os.path.join(OUT, "shadow_tape.jsonl")
    habit_path = os.path.join(OUT, "habit_stream.jsonl")
    gnc_skip_steps = []
    grad_consec = 0
    losses = []
    seg_step_mark = [START_STEP]
    seg_start = PC()
    ckpt_dir = os.path.join(OUT, "ckpts")
    ckpt_records = []

    for i in range(1, STEPS + 1):
        step = START_STEP + i                      # 全局步号（seg1 末步 200 → seg2 自 201 起）
        now = time.time()
        if now - T0 > ES4_TOTAL_WALL:
            es4_halt(step - 1, "TOTAL_WALL",
                     {"wall_s": round(now - T0, 2), "cap": ES4_TOTAL_WALL},
                     tape, gnc_skip_steps, red)
        pnow = PC()
        if pnow - seg_start > ES4_SEG_WALL:
            es4_halt(step - 1, "SEG_WALL",
                     {"seg_wall_s": round(pnow - seg_start, 3), "cap": ES4_SEG_WALL,
                      "since_step": seg_step_mark[0]},
                     tape, gnc_skip_steps, red)
        if disk_free() < DISK_GATE_BYTES:
            es4_halt(step - 1, "DISK",
                     {"free_B": disk_free(), "gate_B": DISK_GATE_BYTES},
                     tape, gnc_skip_steps, red)
        lr_used = lr_at(i)
        for g in opt.param_groups:
            g["lr"] = lr_used
        ts_step = PC()
        out = model(**enc)
        loss = out.loss
        lv = float(loss.detach().item())
        if not math.isfinite(lv):
            es4_halt(step, "NONFINITE_LOSS",
                     {"loss_raw": repr(lv), "step": step},
                     tape, gnc_skip_steps, red)
        loss.backward()
        gnc = grad_nonfinite_count(trainable)
        if gnc > 0:
            grad_consec += 1
            gnc_skip_steps.append(step)
            opt.zero_grad()
            rec = {"step": step, "seg2_step": i, "loss_raw": lv, "lr_used": lr_used, "gnc": gnc,
                   "grad_skip": True, "applied": False,
                   "note": "kimi_risk3_nonfinite_grad_skip",
                   "step_wall_s": round(PC() - ts_step, 6)}
            f_train.write(canon(rec) + "\n")
            f_train.flush()
            losses.append(lv)
            if grad_consec >= ES4_GRAD_CONSEC:
                es4_halt(step, "GRAD_CONSEC",
                         {"consecutive": grad_consec, "cap": ES4_GRAD_CONSEC,
                          "last_step": step},
                         tape, gnc_skip_steps, red)
            continue
        grad_consec = 0
        wh_before = wsum_trainable(trainable)
        opt.step()
        opt.zero_grad()
        wh_after = wsum_trainable(trainable)
        applied = (wh_after != wh_before)
        tape_bytes_b = os.path.getsize(tape_path)
        habit_bytes_b = os.path.getsize(habit_path)
        t_ser0 = PC()
        rec = {"step": step, "seg2_step": i, "loss_raw": lv, "lr_used": lr_used,
               "scale_reading": "n/a_c3_no_scaler", "gnc": gnc, "grad_skip": False,
               "applied": applied, "weight_hash_before": wh_before,
               "weight_hash_after": wh_after,
               "step_wall_s": round(PC() - ts_step, 6)}
        rec_line = canon(rec)
        tr_sha = chash(rec)
        t_ser1 = PC()
        env = make_envelope(
            "TrainingStepObserved", HABIT_ID,
            {"run_id": RUN_ID, "step_id": step, "seg2_step": i, "execution_record_sha": tr_sha,
             "readonly_view": {"loss_reading": lv, "lr_used": lr_used,
                               "gnc": gnc, "applied": applied}},
            run_id=RUN_ID, step_or_request_ref=str(step), input_sequence=step)
        env["artifact_refs"]["execution_record_sha"] = tr_sha
        t_ser2 = PC()
        hres = red.submit(env, tel)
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
        t_flu1 = PC()
        f_joint.write(canon({"run_id": RUN_ID, "step_id": step,
                             "training_record_sha": tr_sha,
                             "habit_event_id": hres.get("event_id"),
                             "habit_record_hash": hres.get("record_hash")}) + "\n")
        f_joint.flush()
        t_idx1 = PC()
        step_wall = PC() - ts_step
        seg_sum = (t_ser2 - t_ser0) + (t_sub1 - t_ser2) + (t_flu1 - t_sub1) + (t_idx1 - t_flu1)
        prof = {"step": step, "seg2_step": i,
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
        losses.append(lv)
        seg_step_mark[0] = step
        print("STEP %d/%d (seg2 %d/%d) loss=%.6f applied=%s wall=%.2fs" % (
            step, START_STEP + STEPS, i, STEPS, lv, applied, step_wall), flush=True)
        if CKPT_EVERY > 0 and (i % CKPT_EVERY == 0 or i == STEPS):
            ck = save_ckpt(model, opt, step, ckpt_dir)
            ckpt_records.append(ck)
            print("CKPT_SAVED step=%d bytes=%d" % (step, ck["bytes"]), flush=True)

    # —— 终段：因果带 genesis 验证＋summary＋出口件清单（状态面以 summary 承载）——
    vres = verify_from_genesis_causal(tape, red)
    if not vres.get("ok"):
        raise FailLoud("CAUSAL_VERIFY_FAIL:%s" % json.dumps(vres, default=str)[:200])
    result = {
        "probe": "mig_seg2", "prereg": PR["name"], "prereg_sha16": PREREG_SHA16,
        "mode": CFG["mode"], "ts_start": TS_START,
        "verdict": "MIG-SEG2-DONE", "steps_done": STEPS,
        "start_step": START_STEP, "end_step": START_STEP + STEPS,
        "resume_from": {"ckpt_path": ck_path, "ckpt_step": int(START_STEP), "ckpt_bytes": ck_bytes,
                        "ckpt_sha16": ck_sha16 if ck_sha16 is not None else "not_provided_in_config"},
        "resume_wsum_match": wsum_match,
        "texts_mode": texts_mode,
        "run_id": RUN_ID, "config": CFG, "schema": TX_SCHEMA_VERSION,
        "carrier_sha": carrier_sha, "base_domain": BASE,
        "param_subset_applied": {"trainable_tensors": len(trainable),
                                 "frozen_tensors": frozen_n,
                                 "trainable_params": n_train, "total_params": n_total},
        "load_s": load_s, "loss_first_seg2": losses[0] if losses else None,
        "loss_last": losses[-1] if losses else None,
        "gnc_skip_steps": gnc_skip_steps,
        "causal_verify": {"ok": vres.get("ok"), "records": vres.get("records"),
                          "tip": vres.get("tip"), "schema": vres.get("schema")},
        "ckpt_write": True, "ckpt_every": CKPT_EVERY,
        "ckpt_records": ckpt_records,
        "wall_s": round(time.time() - T0, 2), "ts_end": ts(),
        "evidence_boundary": CFG["evidence_boundary"],
    }
    with open(os.path.join(OUT, "iter_summary.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    write_exit_files_check("done")
    print("MIG_SEG2_DONE steps=%d end_step=%d wall=%ss causal=%s ckpts=%d" % (
        STEPS, START_STEP + STEPS, result["wall_s"], vres.get("ok"), len(ckpt_records)), flush=True)


if __name__ == "__main__":
    try:
        main()
    except FailLoud as e:
        print("FAIL_LOUD %s" % e, flush=True)
        try:
            if os.path.isdir(OUT) and "TS_START" in globals():
                write_exit_files_check("fail_loud")
        except Exception:
            pass
        sys.exit(2)
