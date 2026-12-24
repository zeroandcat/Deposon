#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队392·r336 J1 区间离线复算件（鲍勃-实验分析师·纯案头 CPU·读数域 r336 只读 0 触 0 覆盖·原出口值 0 回改）
口径：d_hat／t／p 由 sealed/per_seed.csv 40 行重算；CI95＝非中心 t 反演（下界解 sf(t|δ_L)=a・上界解 cdf(t|δ_U)=a）；
交叉核 3 组＝①修正二分（r337 件内 d_ci_nct 逐字抽取）②bootstrap 百分位（定种子）③正态近似 Wald；
参数敏感 1 组＝conf 0.90/0.99。机械核＝队295 骨架 j_cell_1_verdict 逐字装载（阈值 0 改）。
verdict 仅登记为候选·判读定谳归主控〔A.45〕。"""
import csv, hashlib, importlib.util, json, math, os, sys, time
import numpy as np
from scipy import stats as sps
from scipy.optimize import brentq
ROOT = "/home/z/my-project"
F_PER = os.path.join(ROOT, "experiments/G3读数_r336_鲍勃_20261224/g3out_r336/sealed/per_seed.csv")
F_SUM = os.path.join(ROOT, "experiments/G3读数_r336_鲍勃_20261224/g3out_r336/run_summary.json")
F_SK = os.path.join(ROOT, "experiments/PR_展望06B4B_预注册_鲍勃_20261223/run_pr_outlook295.py")
F_337 = os.path.join(ROOT, "experiments/PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223/run_pr_outlook337.py")
F_336 = os.path.join(ROOT, "experiments/PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223/run_pr_outlook336.py")
WANT = {F_PER: "c785b57e9a77f84b", F_SUM: "68a4144128d97c02", F_SK: "eb72b753e5817f5e", F_336: "8050a367d4df27cf"}
def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
def fail(m):
    sys.stderr.write("FAIL-LOUD: %s\n" % m); sys.exit(2)
for p, w in WANT.items():
    g = sha16(p)
    if g != w: fail("取用件指纹不符 %s %s!=%s" % (p, g, w))
rs = json.load(open(F_SUM, encoding="utf-8"))
rows = list(csv.DictReader(open(F_PER, encoding="utf-8")))
if len(rows) != 40: fail("per_seed 行数 %d!=40" % len(rows))
x = np.array([float(r["D_true"]) - float(r["D_sham"]) for r in rows], dtype=np.float64)
mt = sum(float(r["D_true"]) for r in rows) / 40; ms = sum(float(r["D_sham"]) for r in rows) / 40; mp = sum(float(r["D_pseudo"]) for r in rows) / 40
n = len(x); df = n - 1
m = float(sum(x) / n); sd = math.sqrt(float(sum((v - m) ** 2 for v in x)) / (n - 1))
d = m / sd; t = d * math.sqrt(n); p = float(2 * sps.t.sf(abs(t), df))
def ci_brentq(t_, conf=0.95):
    a = (1 - conf) / 2
    dL = brentq(lambda dl: float(sps.nct.sf(t_, df, dl)) - a, -50, 50, xtol=1e-14, rtol=1e-15, maxiter=500)
    dU = brentq(lambda dl: float(sps.nct.cdf(t_, df, dl)) - a, -50, 50, xtol=1e-14, rtol=1e-15, maxiter=500)
    return dL / math.sqrt(n), dU / math.sqrt(n)
lo, hi = ci_brentq(t)
# 交叉核①：r337 修正二分（逐字抽取函数体）
L = open(F_337, encoding="utf-8").read().split("\n")
i0 = next(i for i, l in enumerate(L) if l.startswith("def d_ci_nct(")); i1 = next(i for i in range(i0 + 1, len(L)) if L[i].startswith("def "))
ns = {"math": math, "fail": fail}; exec("\n".join(L[i0:i1]), ns)
lo2, hi2 = ns["d_ci_nct"](n, t)
# 交叉核②：bootstrap 百分位（B=20000·种子 20261224）
rng = np.random.default_rng(20261224); B = 20000
idx = rng.integers(0, n, size=(B, n)); bs = x[idx]
bd = bs.mean(1) / bs.std(1, ddof=1)
blo, bhi = (float(np.percentile(bd, 2.5)), float(np.percentile(bd, 97.5)))
# 交叉核③：正态近似 Wald d ± 1.96·SE（SE=sqrt(1/n + d²/(2n))）
se_w = math.sqrt(1 / n + d * d / (2 * n)); wlo, whi = (d - 1.959963984540054 * se_w, d + 1.959963984540054 * se_w)
sens = {"conf90": ci_brentq(t, 0.90), "conf99": ci_brentq(t, 0.99)}
# 残差核：反演点处尾概率
resid = {"sf_at_dL_minus_a": float(sps.nct.sf(t, df, lo * math.sqrt(n))) - 0.025, "cdf_at_dU_minus_a": float(sps.nct.cdf(t, df, hi * math.sqrt(n))) - 0.025}
# 机械核（骨架逐字装载·阈值 0 改）
spec = importlib.util.spec_from_file_location("outlook_skeleton_295", F_SK); sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
tau_num = rs["numerics_tau"]["tau_num"]
direction_ok = bool(mt > mp and mt > ms)
verdict, supported = sk.j_cell_1_verdict(d, p, lo, hi, tau_num, direction_ok)
J1 = rs["J_CELL_1"]["J1"]
out = {
 "item": "r336 J1 区间离线复算（登记面·原出口值 0 回改·verdict 候选非定谳）", "t_gen": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
 "inputs_sha16": {os.path.relpath(p, ROOT): sha16(p) for p in WANT}, "scipy": sps.__name__ and __import__("scipy").__version__, "numpy": np.__version__,
 "per_seed": {"n": n, "D_true_gt_D_sham": int(sum(1 for r in rows if float(r["D_true"]) > float(r["D_sham"]))), "mean_D_true": mt, "mean_D_sham": ms, "mean_D_pseudo": mp},
 "recomputed": {"d_hat": d, "t_paired": t, "p_two_sided": p, "ci95_nct_brentq": [lo, hi], "ci95_nct_bisec_r337": [lo2, hi2],
                "ci95_bootstrap_pct_B20000_seed20261224": [blo, bhi], "ci95_normal_wald": [wlo, whi], "ci90_nct": sens["conf90"], "ci99_nct": sens["conf99"],
                "ci_contains_d_hat": bool(lo < d < hi), "tail_residuals": resid},
 "vs_run_summary": {"d_hat_equal": d == J1["d_hat"], "t_equal": t == J1["t_paired"], "p_equal": p == J1["p_two_sided"],
                    "ci_run_summary_orig": J1["d_ci95_nct"], "ci_orig_is_minus50_over_sqrtn": J1["d_ci95_nct"] == [-50.0 / math.sqrt(40)] * 2,
                    "ci_orig_contains_d_hat": bool(J1["d_ci95_nct"][0] < d < J1["d_ci95_nct"][1]),
                    "master_brentq_ref_631_1397": [0.631, 1.397], "master_ref_match_3dp": [round(lo, 3), round(hi, 3)] == [0.631, 1.397]},
 "mechanical_check": {"thresholds_verbatim": {"J1P": sk.J1P, "JCELL1": sk.JCELL1, "tau_num": tau_num},
                      "c1_d_hat_ge_0.8": bool(d >= sk.J1P["d_min"]), "c2_p_lt_0.05": bool(p < sk.J1P["p_max"]), "c3_ci_lo_gt_tau_num": bool(lo > tau_num), "c4_direction_ok": direction_ok,
                      "dead_if_ci_upper_below_0.5": bool(hi < sk.JCELL1["dead_if_ci95_upper_below"]), "supported_all4": bool(supported)},
 "verdict_run_summary_orig": rs["J_CELL_1"]["verdict"], "verdict_candidate_recomputed": verdict,
 "note": "verdict_candidate＝机械核登记候选·判读定谳归主控〔A.45〕·0 自判生死 0 入稿·终裁/翻案权 PI〔A.46〕"}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "offline_recompute_r336.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
