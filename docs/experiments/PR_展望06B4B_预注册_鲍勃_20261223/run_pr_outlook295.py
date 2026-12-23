#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队295 展望预注册成包·运行器骨架（run_pr_outlook295.py·第 435 例·鲍勃-实验分析师）

性质如实列：
  * 本件＝**骨架**：段表／判据源钉核／J-CELL-1 三态机械核／统计口径自检／P-13 摘要行隔离／
    分段续跑计划／点火前规划门（仅点火前·可选拒点火）。**0 嵌开机窗硬帽派生自停**〔A.59·PI 1100:23 帧〕。
  * GPU 计算段（训练／读出／NL／环境验证）＝显式桩：`--backend cuda` 时未装载适配件即 rc=2 fail-loud。
    4B／0.6B 增段适配件＝队296 点火前 G3 件·本窗未建。
  * `--backend synthetic --profile tiny`＝CPU 干跑（合成数据·非读数·0 入 experiments 读数面）。
出口：rc=0 三态之一（support／dead／underdetermined）；rc=2 受阻（fail-loud）；rc=3 规划门拒点火。
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PIN_FILE = os.path.join(HERE, "prereg_pins_队295_20261223.json")

# 段表：(段号, 段名, 是否 GPU 计算段, n=40 估时上限 s·4B 档·取自 PR-01 §二 上限读法比例)
STAGES_PR01 = [
    ("S1", "smoke_anchor_s3", True, 137),
    ("S2", "main_loop_a1_a8_per_seed", True, 9135),
    ("S3", "s55_direct_check_tau_a9", True, 68),
    ("S4", "a3_permutation_r1999", True, 460),
    ("S5", "fp64_chain_reference", True, 1173),
    ("S6", "nl_per_seed", True, 4790),
    ("S7", "stats_exit_files", False, 30),
]
# 冻结判据值（逐字承引第 2 轮修订件／总件·0 改）
J1P = {"d_min": 0.8, "p_max": 0.05, "ci": 0.95, "dir": "true>pseudo and true>sham"}
JCELL1 = {"dead_if_ci95_upper_below": 0.5}
A9 = {"kappa_star": 1.0, "gate_mult": 10.0}
SEEDS2 = [20261222 + k * 1009 for k in range(40)]


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=2):
    """fail-loud：受阻存档出口（不计入三态）。"""
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def load_pins(pin_file):
    if not os.path.exists(pin_file):
        fail("判据源钉件缺位 %s" % os.path.basename(pin_file))
    with open(pin_file, encoding="utf-8") as f:
        return json.load(f)


def verify_pins(pins):
    bad = []
    for name, want in pins["files"].items():
        p = os.path.join(HERE, name)
        got = sha16(p) if os.path.exists(p) else None
        if got != want:
            bad.append((name, want, got))
    return bad


def paired(deltas):
    """配对差 d＝mean(Δ)/sd(Δ)·配对 t·95% 区间（t 分位数用正态近似→标 approx·生产径＝非中心 t 反演 R2-5）。"""
    n = len(deltas)
    m = sum(deltas) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in deltas) / (n - 1)) if n > 1 else float("nan")
    d = m / sd if sd > 0 else float("inf") if m > 0 else float("-inf")
    t = d * math.sqrt(n)
    se = sd / math.sqrt(n)
    return {"n": n, "d_hat": d, "t": t, "sd": sd,
            "d_ci95_approx": [m - 1.96 * se, m + 1.96 * se], "ci_method": "normal_approx(骨架自检用)·生产径=非中心t反演"}


def cp_interval(k, n, alpha=0.05):
    """Clopper–Pearson 双侧精确区间（二项尾和反演·math.comb）。"""
    def tail(p, kk):  # P(X<=kk)
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(kk + 1))
    if k < 0 or k > n:
        raise ValueError("k out of range")
    lo = 0.0 if k == 0 else _solve(lambda p: 1 - tail(p, k - 1), 1 - alpha / 2)
    hi = 1.0 if k == n else _solve(lambda p: tail(p, k), alpha / 2, increasing=False)
    return [lo, hi]


def _solve(fn, target, lo=0.0, hi=1.0, iters=80, increasing=True):
    """二分反演·increasing 标明 fn 单调向（首版上界反演单调向写反＝干跑自检 cp_upper 检出·本窗内即修）。"""
    for _ in range(iters):
        mid = (lo + hi) / 2
        below = fn(mid) < target
        if below == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def j_cell_1_verdict(d_hat, p, ci_lo, ci_hi, tau_num, direction_ok):
    """J1′ 四条件＋J-CELL-1 机械核·阈值逐字承引·0 改。"""
    supported = (d_hat >= J1P["d_min"]) and (p < J1P["p_max"]) and (ci_lo > tau_num) and direction_ok
    if supported:
        return "support", supported
    if ci_hi < JCELL1["dead_if_ci95_upper_below"]:
        return "dead", supported
    return "underdetermined", supported


def selfcheck(log):
    """抽检自检 ≥1 项（本件 3 项）·任一不达即 fail-loud。"""
    ok = True
    r = paired([1.0, 2.0, 3.0, 4.0])
    exp = 2.5 / math.sqrt(5.0 / 3.0)
    c1 = abs(r["d_hat"] - exp) < 1e-12
    lo, hi = cp_interval(0, 40)
    c2 = abs(hi - (1 - 0.025 ** (1.0 / 40))) < 1e-9 and lo == 0.0
    v_dead = j_cell_1_verdict(0.1, 0.5, -0.5, 0.3, 1e-5, False)[0]
    v_under = j_cell_1_verdict(0.3, 0.2, -0.5, 0.9, 1e-5, False)[0]
    v_sup = j_cell_1_verdict(1.2, 0.001, 0.6, 1.8, 1e-5, True)[0]
    c3 = (v_dead, v_under, v_sup) == ("dead", "underdetermined", "support")
    ok = c1 and c2 and c3
    log["selfcheck"] = {"paired_d_known_value": c1, "cp_upper_k0_n40": c2, "j_cell_1_truth_table": c3, "all_ok": ok}
    if not ok:
        fail("自检不达 %s" % json.dumps(log["selfcheck"], ensure_ascii=False))


def gpu_stage(name):
    fail("GPU 计算段「%s」适配件未装载（4B／0.6B 增段＝队296 点火前 G3 件·本窗未建）→0 点火" % name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--item", default="PR-01", choices=["PR-01", "PR-12"])
    ap.add_argument("--backend", default="synthetic", choices=["synthetic", "cuda"])
    ap.add_argument("--profile", default="tiny", choices=["tiny", "prod"])
    ap.add_argument("--n", type=int, default=40, choices=[20, 40], help="训练重复档（40=判读主档；20=功效不足档·登记面）")
    ap.add_argument("--out", default="", help="运行目录（0 覆盖守卫：已有出口件即 fail-loud）")
    ap.add_argument("--segs", type=int, default=0, help="分段续跑段数（0=不分段）")
    ap.add_argument("--remain-s", type=float, default=float("nan"), help="点火前物理余量秒（规划门·仅记录/可选拒点火）")
    ap.add_argument("--enforce-plan-gate", action="store_true", help="余量＜估时上限时拒点火 rc=3（点火前·0 运行中自停）")
    a = ap.parse_args()

    summary = {"item": a.item, "profile": a.profile, "backend": a.backend, "n": a.n,
               "n_tier": "判读主档" if a.n == 40 else "功效不足档·登记面·0 充 J-CELL-1 判读读数",
               "runner_sha16": sha16(os.path.abspath(__file__)), "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    selfcheck(summary)
    pins = load_pins(PIN_FILE)
    bad = verify_pins(pins)
    summary["prereg_pins"] = pins["files"]
    if bad:
        fail("判据源钉漂移 %s" % bad)
    est_upper = {20: pins["est_upper_s"][a.item]["n20"], 40: pins["est_upper_s"][a.item]["n40"]}[a.n]
    stages = STAGES_PR01 if a.item == "PR-01" else [("L1", "load_35b_bf16", True, 720), ("F1", "fwd_20_steps", True, 600), ("F2", "fwd_repeat_digest", True, 600)]
    summary["est_upper_s"] = est_upper
    summary["plan_gate_pre_ignition"] = {"remain_s_recorded": a.remain_s, "est_upper_s": est_upper,
                                         "sufficient": (not math.isnan(a.remain_s)) and a.remain_s >= est_upper,
                                         "note": "仅点火前规划面〔A.59〕·运行中 0 硬帽派生自停"}
    if a.enforce_plan_gate and not summary["plan_gate_pre_ignition"]["sufficient"]:
        fail("规划门：物理余量＜估时上限→0 点火", code=3)
    if a.segs > 1:
        per = math.ceil(a.n / a.segs)
        summary["seg_plan"] = [{"seg": i, "seeds": SEEDS2[i * per:(i + 1) * per]} for i in range(a.segs) if i * per < a.n]
    out = a.out or os.path.join(HERE, "dryrun_非读数", "%s_%s_n%d_%d" % (a.item, a.backend, a.n, int(time.time())))
    os.makedirs(os.path.join(out, "sealed"), exist_ok=True)
    for f in ("run_summary.json",):
        if os.path.exists(os.path.join(out, f)):
            fail("出口件 0 覆盖守卫：%s 已在档" % os.path.join(out, f))
    os.chmod(os.path.join(out, "sealed"), 0o700)
    run_log = open(os.path.join(out, "run_log.txt"), "w", encoding="utf-8")
    t_all = time.time()
    deltas, stage_wall = [], []
    sealed_path = os.path.join(out, "sealed", "per_seed.csv")
    with open(sealed_path, "w", newline="", encoding="utf-8") as sf:  # [P-13] 逐 seed 行仅入封存件
        os.chmod(sealed_path, 0o600)
        w = csv.writer(sf)
        w.writerow(["seed", "D_true", "D_sham", "dD"])
        rnd = 12345
        for sid, name, is_gpu, _est in stages:
            t0 = time.time()
            run_log.write("STAGE %s %s\n" % (sid, name))  # 运行日志仅阶段标记行
            if is_gpu:
                if a.backend == "cuda":
                    gpu_stage(name)
                elif name == "main_loop_a1_a8_per_seed":  # 合成数据·非读数
                    for k in range(a.n):
                        rnd = (1103515245 * rnd + 12345) % (2 ** 31)
                        dt = ((rnd % 1000) / 1000.0 - 0.5) * 2e-3
                        ds = ((rnd % 997) / 997.0 - 0.5) * 2e-3
                        deltas.append(dt - ds)
                        w.writerow([SEEDS2[k], repr(dt), repr(ds), repr(dt - ds)])
            stage_wall.append({"stage": sid, "name": name, "wall_s": round(time.time() - t0, 4)})
    # 判读仅在全部段齐后一次出（0 以部分 n 出三态）
    r = paired(deltas) if deltas else None
    verdict = None
    if r:
        verdict, _sup = j_cell_1_verdict(r["d_hat"], 1.0, r["d_ci95_approx"][0], r["d_ci95_approx"][1], 1e-5, True)
        summary["J_CELL_1_synthetic"] = {"paired": r, "tau_num_synthetic": 1e-5, "verdict": verdict}
    summary["stage_wall"] = stage_wall
    summary["wall_s_total"] = round(time.time() - t_all, 3)
    summary["exit"] = {"status": "done", "readings": "dryrun_非读数" if a.backend == "synthetic" else "readings",
                       "verdict_synthetic": verdict, "three_state_exit": ["support", "dead", "underdetermined"]}
    with open(os.path.join(out, "run_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    # 出口后：逐 seed 摘要行并入 run_log〔P-13〕
    with open(sealed_path, encoding="utf-8") as sf:
        run_log.write("EXIT 达·逐 seed 摘要行并入\n" + sf.read())
    run_log.close()
    print("rc=0 exit=%s out=%s wall=%.2fs" % (verdict, out, summary["wall_s_total"]))


if __name__ == "__main__":
    main()
