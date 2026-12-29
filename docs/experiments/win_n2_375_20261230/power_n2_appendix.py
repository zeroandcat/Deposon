#!/usr/bin/env python3
# N-2｜第 2 轮 power rule 公开可复算附录·可复算脚本（队375·鲍勃-实验分析师·2026-12-30）
# 用法（任意目录）：python3 power_n2_appendix.py              # 复算＋合成径自检·写 power_n2_recompute.json
#                        python3 power_n2_appendix.py --selfcheck-only
# 自包含：仅依赖 scipy/numpy；0 import 在册 power255.py（独立重写·仅读其 JSON 作对表基准）。
# 红线：复算不能重现 0.8798 → 只标「数值核对位」并 rc=2 呈主控；0 改 n·0 改 verdict。
# [修正·队375 当窗] 初版 JSON 序列化 np.bool_ 失败（rc 非 0）→ 统一 bool() 转换；反演 MC 计数独立参数化（inversion_mc_reps）。
import json, math, os, sys, hashlib
from scipy.stats import nct, t as tdist
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("N2_REPO_ROOT", "/home/z/my-project")
P = json.load(open(os.path.join(HERE, "power_n2_params.json"), encoding="utf-8"))
R = P["rule"]; I = P["interval"]; T = P["tolerance"]
ALPHA = 1 - I["confidence"]
D_BOUND = 0.5
BRACKET = I["root_finder"]["bracket"]; ITERS = I["root_finder"]["iterations"]

def d_ci(n, t_obs):
    """非中心 t 反演双侧 CI（甲读）：δ_L: cdf(t;df,δ_L)=1-α/2；δ_U: cdf(t;df,δ_U)=α/2；d_CI=[δ_L/√n, δ_U/√n]。"""
    df = n - 1; a = ALPHA / 2
    def root(p):
        lo, hi = BRACKET
        for _ in range(ITERS):
            mid = (lo + hi) / 2
            if nct.cdf(t_obs, df, mid) > p: lo = mid   # cdf 关于 δ 单调递减
            else: hi = mid
        return (lo + hi) / 2
    return [root(1 - a) / math.sqrt(n), root(a) / math.sqrt(n)]

def t_star(n):
    """判死线可达的临界 t：d_up < D_BOUND ⇔ t_obs ≤ nct.ppf(α/2, df, D_BOUND·√n)。"""
    return float(nct.ppf(ALPHA / 2, n - 1, D_BOUND * math.sqrt(n)))

def p_kill(n, d_true):
    """P(d_CI 上界 < D_BOUND | d_true)。"""
    return float(nct.cdf(t_star(n), n - 1, d_true * math.sqrt(n)))

def power_b(n, d_true):
    """子项 (b) 配对检验功效（双侧 α）。"""
    df = n - 1; tc = float(tdist.ppf(1 - ALPHA / 2, df)); nc = d_true * math.sqrt(n)
    return float(1 - (nct.cdf(tc, df, nc) - nct.cdf(-tc, df, nc)))

def rule_min_n():
    c = R["candidates_n"]
    return [n for n in range(c["start"], 1000, c["step"])
            if p_kill(n, 0.0) >= R["gate_1"]["threshold"] and power_b(n, 0.8) >= R["gate_2"]["threshold"]][:1]

def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]

def main():
    self_only = "--selfcheck-only" in sys.argv
    out = {"status": None, "numerical_check_flag": None, "rows": [], "rule_min_n": None, "selfcheck": {}, "environment": {}}
    # 0) 输入件指纹门（fail-loud）
    for inp in P["in_register_inputs"]:
        p = os.path.join(ROOT, inp["file"])
        got = sha16(p)
        if got != inp["sha16"]:
            print("FAIL-LOUD input fingerprint mismatch", inp["file"], got, "!=", inp["sha16"]); return 3
    out["inputs_sha16_ok"] = [i["sha16"] for i in P["in_register_inputs"]]
    import scipy
    out["environment"] = {"scipy": scipy.__version__, "numpy": np.__version__, "python": sys.version.split()[0]}
    ok_num = True
    if not self_only:
        # 1) 复算在册功效表（n=20..120 步 10·7 列）
        base = json.load(open(os.path.join(ROOT, P["in_register_inputs"][2]["file"]), encoding="utf-8"))
        tol = T["abs_tol_probability_vs_register"]; maxdev = 0.0; ncell = 0; bad = []
        for b in base:
            n = int(b["n"])
            row = {"n": n, "t_star": t_star(n),
                   "P(up<0.5|d=0)": p_kill(n, 0.0), "P(up<0.5|d=0.1)": p_kill(n, 0.1),
                   "P(up<0.5|d=0.2)": p_kill(n, 0.2), "P(up<0.5|d=0.5)": p_kill(n, 0.5),
                   "pow_b(d=0.8)": power_b(n, 0.8), "pow_b(d=0.5)": power_b(n, 0.5)}
            for k, v in row.items():
                if k == "n": continue
                dev = abs(v - float(b[k])); maxdev = max(maxdev, dev); ncell += 1
                if dev > tol: bad.append({"n": n, "key": k, "recomputed": v, "register": b[k]})
            out["rows"].append({k: (round(v, 4) if k != "n" else v) for k, v in row.items()})
        out["register_table_compare"] = {"cells": ncell, "max_abs_dev": maxdev, "abs_tol": tol, "mismatch": bad}
        n40 = [r for r in out["rows"] if r["n"] == 40][0]
        out["n40_recomputed_P_up_lt_0p5_given_d0"] = n40["P(up<0.5|d=0)"]
        out["n40_reproduces_0.8798"] = bool(abs(n40["P(up<0.5|d=0)"] - R["in_register_value_n40"]) < 1e-9)
        out["rule_min_n"] = rule_min_n()[0]
        out["rule_min_n_matches_register"] = bool(out["rule_min_n"] == R["in_register_n"])
        ok_num = (not bad) and out["n40_reproduces_0.8798"] and out["rule_min_n_matches_register"]
        out["numerical_check_flag"] = None if ok_num else "数值核对位（复算不能重现 0.8798·呈主控·0 改 n 0 改 verdict）"
    # 2) 合成径自检（CPU·Monte Carlo·0 真读数）
    sc = T["synthetic_selfcheck"]; reps = int(sc["monte_carlo_reps"]); mct = float(sc["mc_abs_tol"])
    rng = np.random.default_rng(int(sc["seed"])); checks = {}
    n = 40; df = n - 1
    # 2a MC 判死可达性 n=40 d=0：t~t_39 → 逐点反演上界（逐点二分开销大→独立计数 inversion_mc_reps·如实注）
    k_inv = int(sc["inversion_mc_reps"])
    tsmp = tdist.rvs(df, size=k_inv, random_state=rng)
    ups = np.array([d_ci(n, float(t))[1] for t in tsmp])
    mc_a = float(np.mean(ups < D_BOUND)); an_a = p_kill(n, 0.0)
    se_a = math.sqrt(an_a * (1 - an_a) / k_inv); tol_a = max(mct, 4 * se_a)
    checks["A_mc_kill_reachability_n40_d0"] = {"mc": mc_a, "analytic": an_a, "reps": k_inv, "tol": tol_a, "pass": bool(abs(mc_a - an_a) <= tol_a)}
    # 2b MC 子项(b)功效 n=40 d=0.8：t~nct(39, 0.8√40)·|t|>t_crit
    tc = float(tdist.ppf(1 - ALPHA / 2, df))
    tsb = nct.rvs(df, 0.8 * math.sqrt(n), size=reps, random_state=rng)
    mc_b = float(np.mean(np.abs(tsb) > tc)); an_b = power_b(n, 0.8)
    se_b = math.sqrt(an_b * (1 - an_b) / reps); tol_b = max(mct, 4 * se_b)
    checks["B_mc_power_b_n40_d0p8"] = {"mc": mc_b, "analytic": an_b, "reps": reps, "tol": tol_b, "pass": bool(abs(mc_b - an_b) <= tol_b)}
    # 2c CI 包含点估计
    cont = True; ex = []
    for t in (0.5, 2.0, 3.578, -1.7):
        lo, hi = d_ci(20, t); dh = t / math.sqrt(20); ex.append([t, dh, lo, hi]); cont = cont and bool(lo <= dh <= hi)
    checks["C_ci_contains_point_estimate"] = {"cases": ex, "pass": bool(cont)}
    # 2d 反演对称性
    sym = True
    for t in (0.3, 1.0, 2.5):
        for m in (20, 40):
            a_, b_ = d_ci(m, -t), d_ci(m, t)
            sym = sym and bool(abs(a_[0] + b_[1]) < 1e-6 and abs(a_[1] + b_[0]) < 1e-6)
    checks["D_ci_symmetry"] = {"pass": bool(sym)}
    # 2e 构造恒等式 P(up<0.5|d=0.5)=α/2
    ident = max(abs(p_kill(m, 0.5) - ALPHA / 2) for m in range(10, 130, 10))
    checks["E_identity_P_up_lt_bound_given_d_eq_bound_equals_alpha_over_2"] = {"max_abs_dev": ident, "pass": bool(ident < 1e-6)}
    # 2f 反演与 nct.ppf 对偶：δ_U(t_star)=0.5√n
    dual = abs(d_ci(n, t_star(n))[1] - D_BOUND)
    checks["F_dual_inversion_at_t_star"] = {"abs_dev": dual, "pass": bool(dual < 1e-6)}
    if not self_only:
        checks["G_register_table_reproduced"] = {"pass": bool(not out["register_table_compare"]["mismatch"])}
        checks["H_rule_min_n_equals_40"] = {"pass": bool(out["rule_min_n_matches_register"])}
    out["selfcheck"] = checks
    allpass = all(c["pass"] for c in checks.values())
    out["selfcheck_rc"] = 0 if allpass else 1
    out["status"] = "success" if ((self_only or ok_num) and allpass) else ("numerical_check_flag" if allpass else "selfcheck_failed")
    json.dump(out, open(os.path.join(HERE, "power_n2_recompute.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: out[k] for k in ("status", "numerical_check_flag", "n40_recomputed_P_up_lt_0p5_given_d0", "rule_min_n", "selfcheck_rc") if k in out}, ensure_ascii=False))
    for k, c in checks.items(): print(k, "PASS" if c["pass"] else "FAIL")
    if out["status"] == "numerical_check_flag": return 2
    return out["selfcheck_rc"]

if __name__ == "__main__":
    sys.exit(main())
