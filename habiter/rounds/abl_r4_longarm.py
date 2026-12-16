#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""abl_r4_longarm.py — 魔改线轮4长臂行使器（爱丽丝-算法架构师 2026-12-15·PR_MGD10 先钉后行使）

令源＝主控 R3 处置回执 §五 轮4编排（A30 链毕即补链·order1 `6b20ab00841a8b944c5fd709` 队首·GOAL v3.228 §四）
＋PI 1215 0759「点火，值面自择，先短后长挂守护与监控」＋PI 0929 卡时优先＋PI 0953/0954 问责帧
（有卡空载双轨硬序）＋值面钉定自择授权〔PI 1211 14:56:54 standing〕。
长臂双臂×1500 步（PR_MGD10 §一 V1/V2/V11）：A_C2FIX_LONG=C2fix+R3commit（主证臂·终件 ckpt）/
C2_C3_LONG=C3+R3commit（对照锚臂）。habit 层 0 开（V7 单变量·M1-a 留独立窗）·benchmark 域 0 触（V8·C-R1 缺位如实注）。
C-14 判准对位：行使对象＝数值域 commit 路径工程变体的长程域复验，deposon 设计构件（双绑影子/守恒核/幻肢行/记忆层）
0 触＝「可消融则偏离」判准 0 违。判读/晋级/定谳权 PI/主控验收位·本器 0 晋级 0 采定（X12）。
写面限 /root/autodl-tmp/runs/habiter4_20261215/。红线：SEALED 域（habiter2/habiter3/ablc2/mg_try/hablong/ckpts/模型域）
只读取材（mg_try sealed pair 沿轮3 形）·0 凭据入件·fail-loud·L-006·0 泛化/SOTA 结论·evidence_boundary 沿。
"""
import hashlib, importlib.util, json, math, os, shutil, sys, time

HABSOTA = "/root/autodl-tmp/runs/habsota_20261214"
RUNS_SRC = "/root/autodl-tmp/runs/mg_try_20261209"
BASE = "/root/autodl-tmp/models/Qwen3-0.6B"
HERE = os.path.dirname(os.path.abspath(__file__))
CHAIN = os.path.join(HERE, "chain")
CFG_F = os.path.join(HERE, "config_r4.json")
PC = time.perf_counter
RUN_ID = "RUN-HABITER4-20261215"

sys.path.insert(0, HABSOTA)
from habsota_core import FailLoud, ts, canon


def lr_at(i, steps, peak_lr, warmup, floor_ratio):
    if i <= warmup:
        return peak_lr * (i / float(warmup))
    prog = (i - warmup) / float(steps - warmup)
    return peak_lr * (floor_ratio + (1.0 - floor_ratio) * 0.5 * (1.0 + math.cos(math.pi * prog)))


def load_texts():
    spec = importlib.util.spec_from_file_location("mg_probe_d_sealedpair", RUNS_SRC + "/mg_probe_d_sealedpair.py")
    pd = importlib.util.module_from_spec(spec); spec.loader.exec_module(pd)
    tape = pd.Tape(RUNS_SRC + "/pb_tape.jsonl")
    racc = []
    with open(RUNS_SRC + "/r_account.jsonl") as f:
        for line in f:
            if line.strip():
                racc.append(json.loads(line))
    texts = [pd.read_memory(tape, a["substrate_ref"])["text"] for a in racc]
    if len(texts) != 3:
        raise FailLoud("MAIN_VOLUME_READ_COUNT_%d" % len(texts))
    return texts


def wsum(model):
    """full float64 全参和指纹（首/末步判据面·与轮2/轮3 wsum 同口径·J-C2② 保真）"""
    h = hashlib.sha256(); s = 0.0
    for p in model.parameters():
        s += float(p.detach().double().sum().item())
    h.update(repr(s).encode())
    return h.hexdigest()[:16]


def fp_light(model):
    """轻指纹＝全参单融合 GPU 和·单次同步（R3 频域位沿·每 25 步）"""
    import torch
    st = torch.stack([p.detach().float().sum() for p in model.parameters()])
    return float(st.sum().item())


def grad_nonfinite_count(model):
    import torch
    n = 0
    for p in model.parameters():
        if p.grad is not None and not bool(torch.isfinite(p.grad).all()):
            n += 1
    return n


def disk_gate():
    free = shutil.disk_usage("/root/autodl-tmp").free
    gate = CFG["es4"].get("disk_gate_bytes", CFG.get("disk_gate_bytes"))
    if gate is None:
        raise FailLoud("DISK_GATE_VALUE_MISSING")
    return free, free >= gate


CFG = json.load(open(CFG_F, encoding="utf-8"))
STEPS = CFG["steps"]
PEAK_LR = CFG["peak_lr"]; WARMUP = CFG["warmup_steps"]; FLOOR = CFG["lr_floor_ratio"]
MAXLEN = CFG["maxlen"]
ES4_TOTAL = CFG["es4"]["total_wall_s"]; ES4_SEG = CFG["es4"]["seg_wall_s"]
ES4_GC = CFG["es4"]["grad_consec"]
R4CONF = CFG.get("r4", CFG.get("r3", {}))
HASH_EVERY = R4CONF.get("hash_every", 25)
ARM_DEFS = CFG["arms"]

OS_OUT = {"arms": {}, "verdict": None}


def chain_halt(why, extra):
    OS_OUT["verdict"] = "R4-CHAIN-FAIL"
    OS_OUT["fail"] = {"why": why, **extra}
    os.makedirs(CHAIN, exist_ok=True)
    with open(os.path.join(CHAIN, "chain_summary.json"), "w", encoding="utf-8") as f:
        json.dump(OS_OUT, f, ensure_ascii=False, indent=1)
    print("R4_CHAIN_FAIL %s" % why, flush=True)
    sys.exit(1)


def run_arm(arm):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    aid = arm["id"]; form = arm["form"]; commit = arm["commit"]
    heavy = arm.get("heavy_fp", False); want_ckpt = arm.get("ckpt", False)
    aout = os.path.join(HERE, "arms", aid, "train")
    os.makedirs(aout, exist_ok=True)
    t0 = PC()
    rec = {"arm_id": aid, "form": form, "commit": commit, "heavy_fp": heavy, "ts_start": ts()}
    texts = load_texts()
    tok = AutoTokenizer.from_pretrained(BASE)
    model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=torch.float32).cuda()
    model.train()
    rec["load_s"] = round(PC() - t0, 2)
    base_keys = sorted(model.state_dict().keys())
    if len(base_keys) != 311:
        raise FailLoud("BASE_KEYS_COUNT_%d" % len(base_keys))
    for p in model.parameters():
        if p.dtype != torch.float32:
            raise FailLoud("FP32_MASTER_ASSERT_FAIL")
    enc = tok(texts, return_tensors="pt", padding=True, truncation=True, max_length=MAXLEN)
    enc = {k: v.to("cuda") for k, v in enc.items()}
    labels = enc["input_ids"].clone()
    labels[enc["attention_mask"] == 0] = -100
    enc["labels"] = labels
    opt = torch.optim.AdamW(model.parameters(), lr=lr_at(1, STEPS, PEAK_LR, WARMUP, FLOOR))
    use_amp = (form in ("C2fix", "C2legacy"))
    gs = torch.amp.GradScaler("cuda") if use_amp else None

    f_train = open(os.path.join(aout, "training_stream.jsonl"), "a", encoding="utf-8")
    rows = []; applied_n = 0; skip_steps = []; grad_consec = 0; losses = []
    vram_peak = 0; scale0 = None; scale_last = None
    scale_history = []
    w_first = wsum(model)
    seg_start = PC()
    ckpt_log_f = None
    ckpt_dir = os.path.join(HERE, "ckpts")
    if want_ckpt:
        os.makedirs(ckpt_dir, exist_ok=True)
        ckpt_log_f = open(os.path.join(ckpt_dir, "ckpt_log.jsonl"), "a", encoding="utf-8")

    def write_ckpt(step):
        import torch
        free, ok = disk_gate()
        if not ok:
            return "DISK_GATE_%d" % free
        path = os.path.join(ckpt_dir, "ckpt_step_%d.pt" % step)
        torch.save({"step": step, "model": model.state_dict()}, path)
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for b in iter(lambda: f.read(1 << 22), b""):
                h.update(b)
        row = {"step": step, "sha256_16": h.hexdigest()[:16], "size_B": os.path.getsize(path),
               "free_B_before": free, "ts": ts()}
        ckpt_log_f.write(canon(row) + "\n"); ckpt_log_f.flush()
        return None

    def arm_halt(step, kind, extra):
        rec2 = dict(rec)
        rec2.update({"verdict": "ARM-ES4-HALTED", "es4": {"kind": kind, **extra}, "halt_step": step,
                     "steps_done": len(rows), "applied_true": applied_n, "scale_start": scale0,
                     "scale_last": scale_last, "scale_history": scale_history,
                     "loss_first100_mean": (sum(losses[:100]) / len(losses[:100])) if losses else None,
                     "loss_last100_mean": (sum(losses[-100:]) / len(losses[-100:])) if losses else None,
                     "w_first": w_first, "wall_s": round(PC() - t0, 2), "ts_end": ts(),
                     "evidence_boundary": "1500-step numeric-domain long-arm arm only; no generalization/benchmark/SOTA claims"})
        with open(os.path.join(aout, "arm_summary.json"), "w", encoding="utf-8") as f:
            json.dump(rec2, f, ensure_ascii=False, indent=1)
        OS_OUT["arms"][aid] = {"verdict": rec2["verdict"], "steps_done": len(rows),
                               "applied_true": applied_n, "es4_kind": kind,
                               "scale_start": scale0, "scale_last": scale_last}
        print("R4_ARM_ES4_HALTED arm=%s kind=%s step=%d" % (aid, kind, step), flush=True)
        return "ES4_" + kind

    try:
        for step in range(1, STEPS + 1):
            pn = PC()
            if pn - t0 > ES4_TOTAL:
                return arm_halt(step - 1, "TOTAL_WALL", {"wall_s": round(pn - t0, 2)})
            if pn - seg_start > ES4_SEG:
                return arm_halt(step - 1, "SEG_WALL", {"seg_wall_s": round(pn - seg_start, 3)})
            lr_used = lr_at(step, STEPS, PEAK_LR, WARMUP, FLOOR)
            for g in opt.param_groups:
                g["lr"] = lr_used
            ts_step = PC()
            loss = None
            if use_amp:
                with torch.amp.autocast(device_type="cuda", dtype=torch.float16):
                    out = model(**enc); loss = out.loss
            else:
                out = model(**enc); loss = out.loss
            lv = float(loss.detach().item())
            if not math.isfinite(lv):
                return arm_halt(step, "NONFINITE_LOSS", {"loss_raw": repr(lv), "step": step})
            opt.zero_grad()
            if use_amp:
                gs.scale(loss).backward()
                scale_b = float(gs.get_scale())
                if scale0 is None:
                    scale0 = scale_b
                # C2fix＝R3 commit 正形沿（PR_MGD9 V6 修复面·轮3 双审定谳承录 0 动）
                gs.unscale_(opt)
                gnc = grad_nonfinite_count(model)
                wh_b = None
                do_hash = (step == 1 or step % HASH_EVERY == 0 or heavy or step == STEPS)
                fpv = None
                if heavy:
                    wh_b = wsum(model)
                elif do_hash:
                    wh_b = wsum(model)
                else:
                    fpv = fp_light(model)
                gs.step(opt)   # scaler 内建 found_inf skip 语义
                gs.update()    # 恒行使＝scale 恢复路径（V6 修复核·长程域 R4-J2 承载）
                opt.zero_grad()
                wh_a = None
                if heavy:
                    wh_a = wsum(model)
                    applied = (wh_a != wh_b)
                elif do_hash:
                    wh_a = wsum(model)
                    applied = (wh_a != wh_b) if gnc == 0 else False
                else:
                    applied = (gnc == 0)
                if applied:
                    applied_n += 1; grad_consec = 0
                else:
                    grad_consec += 1; skip_steps.append(step)
                scale_last = float(gs.get_scale())
                scale_history.append(scale_last)
                row = {"step": step, "loss_raw": lv, "lr_used": lr_used, "scale_reading": scale_last,
                       "gnc": gnc, "grad_skip": (not applied), "applied": applied,
                       "weight_hash_before": wh_b,
                       "weight_hash_after": (wh_a if (heavy or do_hash) else None),
                       "fp": fpv, "hash_mode": ("full2_heavy" if heavy else ("full" if do_hash else "light")),
                       "step_wall_s": round(PC() - ts_step, 6)}
                f_train.write(canon(row) + "\n"); f_train.flush()
                rows.append(row); losses.append(lv)
                # v2 [修正]：GRAD_CONSEC halt 检查已删——轮3 正形（abl_r3_matrix.py C2fix 分支）无此检查
                # ＝ES4_GRAD_CONSEC 族仅 legacy 臂判据面（V9）；C2fix 修复面溢出自愈域 5 步 skip 为预期轨迹
            else:
                # C3 形＝fp32 raw（hablong 同数值域）
                loss.backward()
                gnc = grad_nonfinite_count(model)
                wh_b = None
                do_hash = (step == 1 or step % HASH_EVERY == 0 or heavy or step == STEPS)
                fpv = None
                if heavy:
                    wh_b = wsum(model)
                elif do_hash:
                    wh_b = wsum(model)
                else:
                    fpv = fp_light(model)
                if gnc == 0:
                    opt.step(); applied = True; grad_consec = 0; applied_n += 1
                else:
                    applied = False; grad_consec += 1; skip_steps.append(step)
                opt.zero_grad()
                wh_a = None
                if heavy or do_hash:
                    wh_a = wsum(model)
                else:
                    wh_a = None
                scale_history.append(None)
                row = {"step": step, "loss_raw": lv, "lr_used": lr_used, "scale_reading": None,
                       "gnc": gnc, "grad_skip": (not applied), "applied": applied,
                       "weight_hash_before": wh_b, "weight_hash_after": wh_a, "fp": fpv,
                       "hash_mode": ("full2_heavy" if heavy else ("full" if do_hash else "light")),
                       "step_wall_s": round(PC() - ts_step, 6)}
                f_train.write(canon(row) + "\n"); f_train.flush()
                rows.append(row); losses.append(lv)
            if step % 100 == 0:
                if use_amp:
                    vram_peak = max(vram_peak, int(torch.cuda.max_memory_allocated()))
                print("R4 ARM arm=%s step=%d/%d loss=%.6f scale=%s applied_pct=%.4f skips=%d wall=%.1fs"
                      % (aid, step, STEPS, lv, (scale_last if use_amp else "n/a"),
                         sum(1 for r in rows[-100:] if r["applied"]) / max(1, len(rows[-100:])),
                         len(skip_steps), PC() - t0), flush=True)
        # 臂毕（DONE 面）
        w_last = wsum(model)
        if want_ckpt:
            err = write_ckpt(STEPS)
            if err:
                return arm_halt(STEPS, "DISK", {"detail": err})
            if ckpt_log_f:
                ckpt_log_f.close()
        f_train.close()
        sw = [r["step_wall_s"] for r in rows]
        first100 = [r["loss_raw"] for r in rows[:100]]
        last100 = [r["loss_raw"] for r in rows[-100:]]
        rec.update({"verdict": "ARM-DONE", "steps_done": len(rows), "applied_true": applied_n,
                    "applied_ratio": round(applied_n / STEPS, 4), "skip_steps": skip_steps,
                    "scale_start": scale0, "scale_last": scale_last, "scale_history": scale_history,
                    "loss_first": rows[0]["loss_raw"], "loss_last": rows[-1]["loss_raw"],
                    "loss_first100_mean": (sum(first100) / len(first100)) if first100 else None,
                    "loss_last100_mean": (sum(last100) / len(last100)) if last100 else None,
                    "loss_descends": bool(last100 and first100 and (sum(last100) / len(last100)) < (sum(first100) / len(first100))),
                    "w_first": w_first, "w_last": w_last, "weight_updated": (w_first != w_last),
                    "step_wall_mean_s": round(sum(sw) / len(sw), 6) if sw else None,
                    "step_wall_first100_mean": round(sum(sw[:100]) / len(sw[:100]), 6) if sw else None,
                    "step_wall_last100_mean": round(sum(sw[-100:]) / len(sw[-100:]), 6) if sw else None,
                    "vram_peak_B": vram_peak, "es4": {"armed": True, "triggered": None},
                    "wall_s": round(PC() - t0, 2), "ts_end": ts(),
                    "evidence_boundary": "1500-step numeric-domain long-arm arm only; no generalization/benchmark/SOTA claims; no promotion decision (PI)"})
        with open(os.path.join(aout, "arm_summary.json"), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
        print("R4_ARM_DONE arm=%s steps=%d applied=%d/%d sw_mean=%s wall=%s"
              % (aid, len(rows), applied_n, len(rows), rec["step_wall_mean_s"], rec["wall_s"]), flush=True)
        OS_OUT["arms"][aid] = {"verdict": rec["verdict"], "steps_done": len(rows),
                               "applied_ratio": rec.get("applied_ratio"),
                               "step_wall_mean_s": rec.get("step_wall_mean_s")}
        return None
    except FailLoud as e:
        with open(os.path.join(aout, "arm_summary.json"), "a", encoding="utf-8") as f:
            json.dump({"arm_id": aid, "verdict": "FAIL_LOUD", "fail_loud": str(e)[:300], "ts": ts()}, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("R4_ARM_FAIL_LOUD arm=%s %s" % (aid, str(e)[:200]), flush=True)
        return "FAIL_LOUD"


def main():
    import torch
    chain_t0 = PC()
    print("R4_LONGARM_START run_id=%s arms=%s" % (RUN_ID, [a["id"] for a in ARM_DEFS]), flush=True)
    print("R4_ENV torch=%s transformers=%s" % (torch.__version__, importlib.import_module("transformers").__version__), flush=True)
    arm_fail = None
    for arm in ARM_DEFS:
        err = run_arm(arm)
        OS_OUT["arms"].setdefault(arm["id"], {})
        if err:
            # V9 臂级 ES4（TOTAL_WALL/SEG_WALL/GRAD_CONSEC/NONFINITE_LOSS）＝as-recorded 续行；
            # 链级 fail＝FAIL_LOUD（装载/IO/进程域）＋ES4_DISK（盘面门）
            if err in ("ES4_TOTAL_WALL", "ES4_SEG_WALL", "ES4_GRAD_CONSEC", "ES4_NONFINITE_LOSS"):
                OS_OUT["arms"][arm["id"]]["es4_kind"] = err
            else:
                arm_fail = (arm["id"], err)
                break
    all_exit = all(a.get("verdict") in ("ARM-DONE", "ARM-ES4-HALTED", "FAIL_LOUD") for a in OS_OUT["arms"].values()) and len(OS_OUT["arms"]) >= 2
    OS_OUT["run_id"] = RUN_ID
    OS_OUT["prereg"] = "PR_MGD10"
    OS_OUT["ts_end"] = ts()
    OS_OUT["chain_wall_s"] = round(PC() - chain_t0, 2)
    if arm_fail:
        OS_OUT["verdict"] = "R4-CHAIN-FAIL"
        OS_OUT["chain_fail"] = {"arm": arm_fail[0], "why": str(arm_fail[1])[:200]}
    else:
        OS_OUT["verdict"] = "R4-LONGARM-DONE"
    os.makedirs(CHAIN, exist_ok=True)
    with open(os.path.join(CHAIN, "chain_summary.json"), "w", encoding="utf-8") as f:
        json.dump(OS_OUT, f, ensure_ascii=False, indent=1)
    if arm_fail:
        print("R4_CHAIN_FAIL arm=%s why=%s" % (arm_fail[0], str(arm_fail[1])[:120]), flush=True)
        sys.exit(1)
    print("R4_LONGARM_DONE arms=%d wall=%s" % (len(OS_OUT["arms"]), OS_OUT["chain_wall_s"]), flush=True)
    with open(os.path.join(CHAIN, "chain_done.marker"), "w") as f:
        f.write("")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except FailLoud as e:
        OS_OUT["verdict"] = "R4-CHAIN-FAIL"
        OS_OUT["fail"] = {"why": str(e)[:300]}
        os.makedirs(CHAIN, exist_ok=True)
        with open(os.path.join(CHAIN, "chain_summary.json"), "w", encoding="utf-8") as f:
            json.dump(OS_OUT, f, ensure_ascii=False, indent=1)
        print("R4_CHAIN_FAIL %s" % str(e)[:200], flush=True)
        sys.exit(1)
