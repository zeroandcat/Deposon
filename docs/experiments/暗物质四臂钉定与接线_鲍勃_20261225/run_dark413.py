#!/usr/bin/env python3
"""run_dark413.py — 队413 接线件·暗物质四臂运行器骨架（纯 CPU tiny 可跑·机面调用位 0 实现·0 点火·未生效）

形制来源（承形不承值·原件 0 触）：
  - 账面/核函数＝队412 增段件 dark_reg412_ledger.py（`55a9ba3c39cd5eef`·加载前指纹核·不符即 fail-loud）；
  - 出口事件账 `run_ledger.jsonl`（start/blocked/exit·非零退出须显式授权重跑）＝冻结运行器 run_pr_contrast237.py `f775ef05d5ae2d52` L282–L291/L331 承形。
接入序（队412 定稿件 00 §二·回执_主控_队412验收 §三.1 生效）＝
  write_prereg（缺钉拒落账 rc7）→ 每跑 init_scope → write_state →〔生成步＝机面调用位／tiny 合成〕→ access_scan
  → check_arm_a／check_b1／check_pair → 臂 C d_i=1−cos(v_i,v_{i+1})（R5 甲-1：v＝输入嵌入矩阵行·机面位 0 实现·tiny 合成向量）→ 统计件 stats413。
rc＝0 成功／7 fail-loud（RegError・R4Unpinned・机面位 NotImplemented・篡改链断）／1 未预期异常。
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import random
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER_REL = os.path.join("..", "暗物质预注册成包_鲍勃_20261225", "dark_reg412_ledger.py")
LEDGER_SHA16 = "55a9ba3c39cd5eef"
PINS_DEFAULT = os.path.join(HERE, "prereg_draft_413.json")
RC_OK, RC_FAIL, RC_UNEXPECTED = 0, 7, 1
sg = None                                   # signal_gen413 模块位（cmd_run 载入）
L_MIN = 20                                   # 回执 §三.2：L 须 ≥20（最小点 k≥2）否则该跑 fail-loud 停
NEED = ("tau_jump", "delta", "r_grid", "n", "rounding", "sampler", "jump_form", "step_unit")   # 同增段件 write_prereg


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def load_reg():
    """加载队412 增段件（只读）·指纹不符即停。"""
    path = os.path.normpath(os.path.join(HERE, LEDGER_REL))
    got = sha16(path)
    if got != LEDGER_SHA16:
        raise RuntimeError("增段件指纹不符（期望 %s·实得 %s）" % (LEDGER_SHA16, got))
    spec = importlib.util.spec_from_file_location("dark_reg412_ledger", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write_prereg(led, reg, pair_id, pins, ts):
    """prereg 行（链内首行）：NEED 任一缺即拒落账 rc7（增段件 write_prereg 同核）·增列键随 pins 原样落账（键名候选见钉定件）。"""
    miss = [k for k in NEED if pins.get(k) in (None, "", [])]
    if miss:
        raise reg.RegError("prereg pins missing (0 预填·不得跑): %s" % miss)
    if pins["step_unit"] != "序列内 token 位置":
        raise reg.RegError("prereg.step_unit != 采认草案钉甲「序列内 token 位置」")
    return led.append("prereg", dict({"pair_id": pair_id, "ts": ts}, **pins))


def guard_run_ledger(path, restart_auth):
    """承形：上次未完成/非零退出→blocked 事件＋拒跑（显式授权除外）。"""
    ev = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()] if os.path.exists(path) else []
    starts = [e for e in ev if e["event"] == "start"]
    exits = [e for e in ev if e["event"] == "exit"]
    if len(starts) > len(exits) or (exits and exits[-1]["status"] != "done"):
        if not restart_auth:
            with open(path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"event": "blocked", "ts": now(), "runner_sha16": sha16(os.path.abspath(__file__))}) + "\n")
            raise RuntimeError("D2 守卫：上次运行未完成/非零退出·须显式授权重跑")


def generation_step(mode, run_id, tokens, dark_set, units):
    """生成步＝机面调用位（冻结运行器径·0 实现·点火归队415）。tiny＝CPU 合成：上下文＝遮蔽暗态后的单位。"""
    if mode != "tiny":
        raise NotImplementedError("生成步＝机面调用位（0 实现·0 点火）")
    return [u for u, t in zip(units, tokens) if u not in dark_set]   # 上下文＝单位标识（pos:%d）·暗态单位被遮蔽


def embed_rows_lookup(mode, tokens, seed, tag):
    """R5 甲-1：v＝模型自身输入嵌入矩阵行（机面查表位·0 实现）。tiny＝合成向量（非取值主张）。"""
    if mode != "tiny":
        raise NotImplementedError("R5 甲-1 输入嵌入矩阵行＝机面查表位（0 实现·0 前向）")
    rng = random.Random("%s|%s" % (seed, tag))
    return [[rng.gauss(0, 1) for _ in range(8)] for _ in tokens]


def step_distances(vecs):
    """臂 C：d_i=1−cos(v_i,v_{i+1})·C-D2 核（非有限值／步数 0／零范数→fail-loud）。"""
    ds = []
    for a, b in zip(vecs, vecs[1:]):
        na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
        if na == 0 or nb == 0:
            raise ValueError("C-D2：零范数向量")
        cos = sum(x * y for x, y in zip(a, b)) / (na * nb)
        ds.append(1.0 - cos)
    if not ds or not all(math.isfinite(d) for d in ds):
        raise ValueError("C-D2：步数 0 或非有限值")
    return ds


def run_pair(led, reg, sg, pair_id, seed, r_set, L, pins, mode, signal_real=False):
    units = ["pos:%d" % i for i in range(L)]                   # F-07：单位＝序列内 token 位置
    if L < L_MIN:
        raise reg.RegError("L=%d < %d：输入序列长不足（最小点 k≥2 约束）·该跑 fail-loud 停" % (L, L_MIN))
    tokens = list(range(L))
    k = reg.k_of(r_set, L)
    ts, out = now(), {}
    for rule in ("random", "induced"):
        run_id = "%s-%s" % (pair_id, rule)
        reg.init_scope(led, run_id, pair_id, units, ts)
        if rule == "random":
            sel, sampler = reg.select_random(units, k, seed)
            evidence = {"sampler": sampler, "seed": seed}
        else:
            sel, evidence = sg.select_induced(units, k, evidence_source(pins), r_set, dryrun=(mode == "tiny" and not signal_real), seed=seed)
        reg.write_state(led, run_id, pair_id, units, k, r_set, {"rule": rule, "units": sel, "evidence": evidence}, ts)
        ctx = generation_step(mode, run_id, tokens, set(sel), units)
        states = reg.replay_state(led, run_id, units)
        reg.access_scan(led, run_id, 1, ctx, states)
        a = reg.check_arm_a(led, run_id, units)
        b1 = reg.check_b1(led, run_id)
        if not b1["b1_ok"]:
            raise reg.RegError("B-D1 遮蔽未成立：dark_access=%d" % b1["dark_access"])
        d = step_distances(embed_rows_lookup(mode, tokens, seed, rule))
        out[rule] = {"run_id": run_id, "k": k, "r_count": a["r_count"], "dark_access": b1["dark_access"],
                     "mean_d": sum(d) / len(d), "frac_jump": sum(1 for x in d if x > pins["tau_jump"]) / float(len(d))}
    reg.check_pair(led, out["random"]["run_id"], out["induced"]["run_id"])
    return {"pair_id": pair_id, "seed": seed, "r_set": r_set, "L": L, "pair_ok": True, **out}


def evidence_source(pins):
    src = pins.get("signal_source_tiny")
    if src not in sg.SIGNAL_SOURCES:
        raise ValueError("signal_source_tiny 不属三读")
    return src


def cmd_run(ap):
    out = os.path.abspath(ap.out)
    os.makedirs(out, exist_ok=True)
    reg = load_reg()
    global sg
    spec = importlib.util.spec_from_file_location("signal_gen413", os.path.join(HERE, "signal_gen413.py"))
    sg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sg)
    rl = os.path.join(out, "run_ledger.jsonl")
    try:
        guard_run_ledger(rl, ap.restart_auth)
    except RuntimeError as e:                                 # D2 守卫＝fail-loud rc7（0 进 try 主体＝0 start 事件）
        print(json.dumps({"rc": RC_FAIL, "status": "blocked", "reason": "RuntimeError: %s" % str(e)[:200]}, ensure_ascii=False))
        return RC_FAIL
    run_id = "%s-%d" % (now(), os.getpid())
    with open(rl, "a", encoding="utf-8") as f:
        f.write(json.dumps({"event": "start", "run_id": run_id, "ts": now(), "runner_sha16": sha16(os.path.abspath(__file__)),
                            "mode": ap.mode, "dryrun": ap.mode == "tiny"}) + "\n")
    status, msg = "done", None
    try:
        pins = json.load(open(ap.pins, encoding="utf-8"))
        if ap.inject == "missing-pins":
            pins = dict(pins, tau_jump=None)
        led = reg.Ledger(os.path.join(out, "reg_ledger.jsonl"), chain_id=ap.chain_id)
        led.recover()
        if ap.inject == "tamper":                              # 先落一链→改一行→重验链（S4 承形）
            write_prereg(led, reg, "p0", pins, now())
            p = led.path
            lines = open(p, encoding="utf-8").read().splitlines()
            row = json.loads(lines[0]); row["delta"] = 0.99
            open(p, "w", encoding="utf-8").write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")
            reg.Ledger(p, chain_id=ap.chain_id).recover()
        led = reg.Ledger(os.path.join(out, "reg_ledger.jsonl"), chain_id=ap.chain_id)
        led.recover()
        rows = led.rows()
        if not rows:
            write_prereg(led, reg, "chain", pins, now())        # 每链 1 行·链首
        reg.check_prereg_first(led)
        r_grid = [float(x) for x in ap.r_grid.split(",")]
        per_seed = []
        for i in range(ap.n_seeds):
            seed = ap.base_seed + i                            # F-05：连续整数
            blk = [run_pair(led, reg, sg, "s%02d_r%02d" % (i, round(r * 100)), seed, r, ap.L, pins, ap.mode, ap.signal_real) for r in r_grid]
            per_seed.append({"seed": seed, "pairs": blk})
            json.dump(per_seed, open(os.path.join(out, "per_seed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        spec2 = importlib.util.spec_from_file_location("stats413", os.path.join(HERE, "stats413.py"))
        st = importlib.util.module_from_spec(spec2)
        spec2.loader.exec_module(st)
        stats = {"F1": st.f1_equiv([sum(p["induced"]["mean_d"] - p["random"]["mean_d"] for p in s["pairs"]) / len(r_grid) for s in per_seed], pins["delta"])}
        stats["F3"] = (st.f3_trend(r_grid, [[p["random"]["frac_jump"] for p in s["pairs"]] for s in per_seed], 0.05)
                       if len(r_grid) >= 3 else {"skipped": "r_grid 点数 <3·秩趋势不可估（tiny 仅验路径）"})
        stats["F2"] = "弃用·0 实现（回执 §三.2）"
        json.dump(stats, open(os.path.join(out, "stats.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    except (reg.RegError, sg.R4Unpinned, NotImplementedError, RuntimeError, ValueError) as e:
        status, msg = "aborted", "%s: %s" % (type(e).__name__, str(e)[:200])
    with open(rl, "a", encoding="utf-8") as f:
        f.write(json.dumps({"event": "exit", "run_id": run_id, "ts": now(), "status": status, "reason": msg}) + "\n")
    print(json.dumps({"rc": RC_OK if status == "done" else RC_FAIL, "status": status, "reason": msg}, ensure_ascii=False))
    return RC_OK if status == "done" else RC_FAIL


def cmd_tiny(ap):
    """tiny 全径干跑编排：逐场景子进程实跑·rc 实读。"""
    base = os.path.abspath(ap.out)
    common = [sys.executable, os.path.abspath(__file__), "run", "--pins", ap.pins]
    sc = [("S1", "全径 n=3×g=2×两径（合成·L=20）", ["--n-seeds", "3", "--r-grid", "0.10,0.20"]),
          ("S2", "负例·缺钉（tau_jump 置 None）", ["--n-seeds", "1", "--r-grid", "0.10", "--inject", "missing-pins"]),
          ("S3", "负例·L<20（L=15）", ["--n-seeds", "1", "--r-grid", "0.10", "--L", "15"]),
          ("S4", "负例·篡改链（改 delta 后重验链）", ["--n-seeds", "1", "--r-grid", "0.10", "--inject", "tamper"]),
          ("S5", "负例·诱导径真实信号（R4 未钉→R4_UNPINNED 拒进）", ["--n-seeds", "1", "--r-grid", "0.10", "--signal-real"]),
          ("S7", "负例·机面模式（生成步机面位 0 实现→拒进）", ["--n-seeds", "1", "--r-grid", "0.10", "--mode", "machine"]),
          ("S6", "负例·上次非零退出未授权重跑（D2 守卫）", ["--n-seeds", "1", "--r-grid", "0.10", "--reuse", "S3"])]
    res, t0 = [], time.time()
    for tag, desc, extra in sc:
        d = os.path.join(base, "_%s" % tag.lower()) if "--reuse" not in extra else os.path.join(base, "_" + extra[extra.index("--reuse") + 1].lower())
        p = subprocess.run(common + ["--out", d, "--base-seed", "20251225", "--chain-id", "dark413"] + (extra[:extra.index("--reuse")] if "--reuse" in extra else extra),
                           capture_output=True, text=True)
        last = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
        res.append({"scenario": tag, "desc": desc, "rc": p.returncode, "tail": last[:240],
                    "stderr_tail": p.stderr.strip().splitlines()[-1][:160] if p.stderr.strip() else ""})
    res.append({"scenario": "ST", "desc": "stats413 selftest", "rc": subprocess.run([sys.executable, os.path.join(HERE, "stats413.py"), "selftest"],
                                                                             capture_output=True, text=True).returncode})
    exp = {"S1": 0, "S2": 7, "S3": 7, "S4": 7, "S5": 7, "S6": 7, "S7": 7, "ST": 0}
    for r in res:
        r["expected_rc"] = exp[r["scenario"]]
        r["match"] = r["rc"] == r["expected_rc"]
    doc = {"note": "tiny 读数仅窗域证据·合成信号/合成向量·非取值主张·未生效", "pins_sha16": sha16(ap.pins), "wall_s": round(time.time() - t0, 3),
           "scenarios": res, "all_match": all(r["match"] for r in res)}
    json.dump(doc, open(os.path.join(base, "tiny_readings_413.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(doc, ensure_ascii=False, indent=1))
    return RC_OK if doc["all_match"] else RC_FAIL


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    sub = a.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--out", required=True)
    r.add_argument("--pins", default=PINS_DEFAULT)
    r.add_argument("--n-seeds", type=int, default=3)
    r.add_argument("--r-grid", default="0.10,0.20")
    r.add_argument("--L", type=int, default=20)
    r.add_argument("--base-seed", type=int, default=20251225)
    r.add_argument("--chain-id", default="dark413")
    r.add_argument("--mode", choices=["tiny", "machine"], default="tiny")
    r.add_argument("--inject", choices=["none", "missing-pins", "tamper"], default="none")
    r.add_argument("--restart-auth", default="")
    r.add_argument("--signal-real", action="store_true")
    r.set_defaults(fn=cmd_run)
    t = sub.add_parser("tiny")
    t.add_argument("--out", required=True)
    t.add_argument("--pins", default=PINS_DEFAULT)
    t.set_defaults(fn=cmd_tiny)
    args = a.parse_args()
    try:
        sys.exit(args.fn(args))
    except Exception as e:                                   # 未预期异常＝fail-loud rc1
        print(json.dumps({"rc": RC_UNEXPECTED, "status": "unexpected", "reason": "%s: %s" % (type(e).__name__, str(e)[:200])}, ensure_ascii=False))
        sys.exit(RC_UNEXPECTED)
