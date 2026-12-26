#!/usr/bin/env python3
"""stats425.py — 队425 统计件（回执_主控_队414验收_20261225.md §二.3／§二.4／§二.7 定谳落地·候选态·未生效·生效采认归主控〔A.45〕）

底本＝队413 stats413.py `3d2b9e5bcb4354c3`（只读 0 触）另立新件。定谳值逐字（回执 §二）：
- F1（§二.3）：Δ＝诱导−随机（U-4 甲）；每 seed 对五 r 点算术等权（U-5 甲）；20 seed 的 t 90% CI／TOST；
  CI 全落 (−δ,+δ)→等价→两径分离主张判死；**其余一律写「未证等价」（0 写「已证分离」）**；
  主张名称＝「固定 r 网格上的平均两径差」；完整性规则＝20 seed×5 点×两径全有效方出 F1 确认性结论・否则仅报诊断・
  0 事后补 seed/改权/删 r 点。
- F3（§二.4）：一次跨 seed 的单侧检验·α=0.05：每 seed 计算随机径 frac_jump 对 r 的 Spearman ρ_s（并列取平均秩；
  某 seed 五点全同值＝该 seed ρ_s 记 0 并登记・0 剔除）→统计量 T＝20 个 ρ_s 的算术均值 ρ̄；
  零分布＝seed 内 r 标签区组置换（并列秩同上；p 值取精确枚举或蒙特卡洛 ≥100,000 次二选一·跑前钉死入 prereg・
  取蒙特卡洛则置换随机种子入 prereg 非空）；p<0.05 ∧ ρ̄>0→趋势成立；否则趋势主张判死并注「不证明无趋势」；
  0 逐 seed 检验择显著。
读数 0 预填：本件只含函数＋合成数据自检（`selftest`）。`selftest` rc0＝函数路径与符号自检达·非任何主张的读数。
"""
import json
import sys

import numpy as np
from scipy import stats as sps

F1_CLAIM_NAME = "固定 r 网格上的平均两径差"
NOT_EQUIVALENT = "未证等价"
NO_TREND_NOTE = "不证明无趋势"


def f1_equiv(delta_by_seed, delta, complete, n_required=20, g_required=5):
    """delta_by_seed＝按 seed 对 g 个 r 点算术等权聚合后的 \\barΔ_s（诱导−随机）。complete＝完整性规则（调用方按 20 seed×5 点×两径全有效实计）。"""
    x = np.asarray(delta_by_seed, dtype=float)
    n = int(x.size)
    if n < 2:
        raise ValueError("F1: seed 数 n<2·无法成 CI")
    if not np.all(np.isfinite(x)):
        raise ValueError("F1: 聚合 Δ 含非有限值（C-D2 同形）")
    m, sd = float(x.mean()), float(x.std(ddof=1))
    se = sd / np.sqrt(n)
    tc = float(sps.t.ppf(0.95, n - 1))                           # 90% CI ＝双侧 5% 尾
    lo, hi = m - tc * se, m + tc * se
    p_low, p_high = float(sps.t.sf((m + delta) / se, n - 1)), float(sps.t.cdf((m - delta) / se, n - 1))
    equivalent = bool(lo > -delta and hi < delta)
    if not complete:
        verdict = "diagnostic_only_incomplete"
    elif equivalent:
        verdict = "equivalent_claim_dead"
    else:
        verdict = "not_shown_equivalent"
    return {"claim_name": F1_CLAIM_NAME, "n": int(n), "g_required": g_required, "n_required": n_required,
            "complete": bool(complete), "mean_delta": m, "sd": sd, "ci90": [lo, hi], "ci_level": 0.90,
            "tost_p_low": p_low, "tost_p_high": p_high, "tost_p": max(p_low, p_high), "delta": delta,
            "equivalent": equivalent, "verdict": verdict,
            "verdict_text": ("仅报诊断·0 出确认性结论（完整性规则未达）" if not complete else
                             ("等价→两径分离主张判死" if equivalent else NOT_EQUIVALENT + "（0 写「已证分离」）"))}


def _rank_avg(v):
    """平均秩（并列取平均）・末轴。"""
    lt = (v[..., None] > v[..., None, :]).sum(-1)
    eq = (v[..., None] == v[..., None, :]).sum(-1) - 1
    return 1.0 + lt + eq / 2.0


def rho_rows(M):
    """每行对 r 的 Spearman ρ（并列取平均秩）・行全同值＝记 0（登记・0 剔除）。M 形状 (n, g)。"""
    R = np.asarray(M, dtype=float)
    rk = _rank_avg(R)
    b = np.arange(R.shape[-1], dtype=float)
    b = b - b.mean()
    a = rk - rk.mean(-1, keepdims=True)
    den = np.sqrt((a * a).sum(-1) * (b * b).sum())
    with np.errstate(invalid="ignore", divide="ignore"):
        rho = np.where(den > 0, (a * b).sum(-1) / den, 0.0)
    return rho


def f3_perm(r_grid, frac_by_seed, alpha=0.05, method="monte_carlo", n_perm=100000, n_perm_min=100000,
            perm_seed=None, complete=True, n_required=20, g_required=5, chunk=4000):
    """F3＝一次跨 seed 的单侧检验：T＝各 seed ρ_s 的算术均值；零分布＝seed 内 r 标签区组置换（每 seed 行内置换＝r 标签重排）。
    method ∈ {"monte_carlo", "exact"}（跑前钉死于 prereg·二选一）：monte_carlo 须 n_perm ≥ n_perm_min 且 perm_seed 非空。"""
    r = np.asarray(r_grid, dtype=float)
    M = np.asarray(frac_by_seed, dtype=float)
    if M.ndim != 2 or M.shape[1] != r.size:
        raise ValueError("F3: frac_by_seed 形状 (n_seeds, g) 与 r_grid 不合")
    if np.unique(r).size != r.size:
        raise ValueError("F3: r_grid 须互异（区组内置换前提）")
    if not np.all(np.isfinite(M)):
        raise ValueError("F3: 形甲读出含非有限值（C-D2 同形）")
    n, g = M.shape
    if method == "monte_carlo":
        if n_perm < n_perm_min:
            raise ValueError("F3: 蒙特卡洛次数 %d < 钉定下限 %d" % (n_perm, n_perm_min))
        if perm_seed is None:
            raise ValueError("F3: 蒙特卡洛置换随机种子未钉（prereg 须非空）")
    elif method != "exact":
        raise ValueError("F3: 置换法未钉（monte_carlo / exact 二选一）: %r" % method)
    same = [int(i) for i in np.flatnonzero(np.ptp(M, axis=-1) == 0)]      # 全同值 seed 登记
    rho = rho_rows(M)
    T = float(rho.mean())
    if method == "exact":
        import itertools
        perms = np.array(list(itertools.permutations(range(g))))           # 单 seed 内 r 标签全排列
        if perms.shape[0] ** n > 10 ** 8:
            raise ValueError("F3 exact: 跨 seed 组合数 %d^%d 过大·改蒙特卡洛" % (perms.shape[0], n))
        # 精确＝逐 seed 行内全排列的笛卡尔积均值分布（此处按逐 seed 独立同分布卷积实现）
        dist = np.array([0.0])
        for i in range(n):
            rp = rho_rows(M[i][perms])                                   # (g!,)
            dist = np.concatenate([dist + x for x in rp])
        p = float((np.sum(dist >= T) + 0.0) / dist.size) if dist.size else 1.0
        n_used = int(dist.size)
    else:
        rng = np.random.default_rng(perm_seed)
        ge, done = 0, 0
        while done < n_perm:
            c = min(chunk, n_perm - done)
            idx = np.argsort(rng.random((c, n, g)), axis=-1)             # 每 seed 行内独立置换
            P = np.take_along_axis(np.broadcast_to(M, (c, n, g)), idx, axis=-1)
            Tp = rho_rows(P).mean(-1)
            ge += int(np.sum(Tp >= T))
            done += c
        p = (1.0 + ge) / (n_perm + 1.0)                                 # 单侧（H1: ρ̄>0）·加一修正
        n_used = int(n_perm)
    established = bool(complete and p < alpha and T > 0)
    return {"test": "一次跨 seed 的单侧检验·seed 内 r 标签区组置换", "alpha": alpha, "sided": "one_sided_greater",
            "method": method, "n_perm": n_used, "perm_seed": perm_seed if method == "monte_carlo" else None,
            "n_seeds": int(n), "g": int(g), "complete": bool(complete),
            "rho_s": rho.tolist(), "all_same_seeds_registered_rho0": same,
            "T_rho_mean": T, "p_one_sided": float(p),
            "trend_established": established,
            "verdict_text": ("仅报诊断·0 出确认性结论（完整性规则未达）" if not complete else
                             ("趋势成立" if established else "趋势主张判死（" + NO_TREND_NOTE + "）"))}


def selftest(n_perm=100000):
    """合成数据自检：正趋势合成→F3 p<0.05；无趋势合成→0 判成立；F1 近零→等价；F1 远→未证等价；完整性缺一格→仅诊断。"""
    rng = np.random.default_rng(20251225)
    g = 5
    grid = [0.10, 0.20, 0.30, 0.40, 0.50]
    up = (np.round(rng.random((20, g)) * 0.1, 3) + np.linspace(0, 0.3, g)).tolist()       # 正趋势合成
    flat = rng.random((20, g)).tolist()                                                  # 无趋势合成
    tie = [row[:] for row in flat]
    tie[3] = [0.25] * 5                                                                  # 一 seed 全同值→记 0 登记
    c = f3_perm(grid, up, perm_seed=20251225, n_perm=n_perm)
    d = f3_perm(grid, flat, perm_seed=20251225, n_perm=n_perm)
    t = f3_perm(grid, tie, perm_seed=20251225, n_perm=n_perm)
    a = f1_equiv(rng.normal(0.0, 0.005, 20).tolist(), 0.05, complete=True)
    b = f1_equiv(rng.normal(0.20, 0.005, 20).tolist(), 0.05, complete=True)
    e = f1_equiv(rng.normal(0.0, 0.005, 19).tolist(), 0.05, complete=False)             # 缺 1 seed
    try:
        f3_perm(grid, up, perm_seed=20251225, n_perm=1000)
        low = "NO_RAISE"
    except ValueError:
        low = "raised"
    try:
        f3_perm(grid, up, perm_seed=None, n_perm=n_perm)
        nos = "NO_RAISE"
    except ValueError:
        nos = "raised"
    checks = {"F3_pos_trend_p_lt_alpha": bool(c["p_one_sided"] < 0.05 and c["trend_established"]),
              "F3_pos_trend_T_gt_0": bool(c["T_rho_mean"] > 0),
              "F3_no_trend_not_established": bool(d["trend_established"] is False),
              "F3_no_trend_verdict_has_note": bool(NO_TREND_NOTE in d["verdict_text"]),
              "F3_all_same_seed_registered": bool(t["all_same_seeds_registered_rho0"] == [3] and t["rho_s"][3] == 0.0),
              "F3_perm_below_min_raises": low == "raised",
              "F3_perm_seed_none_raises": nos == "raised",
              "F1_near_zero_equivalent_claim_dead": bool(a["equivalent"] and a["verdict"] == "equivalent_claim_dead"),
              "F1_far_not_shown_equivalent": bool(b["verdict"] == "not_shown_equivalent" and "已证分离" not in b["verdict_text"].replace("0 写「已证分离」", "")),
              "F1_incomplete_diagnostic_only": bool(e["verdict"] == "diagnostic_only_incomplete")}
    return {"selftest_ok": bool(all(checks.values())), "checks": checks,
            "F3_pos_trend": {k: c[k] for k in ("T_rho_mean", "p_one_sided", "n_perm", "trend_established", "verdict_text")},
            "F3_no_trend": {k: d[k] for k in ("T_rho_mean", "p_one_sided", "trend_established", "verdict_text")},
            "F1_near_zero": {k: a[k] for k in ("ci90", "equivalent", "verdict")},
            "F1_far": {k: b[k] for k in ("ci90", "equivalent", "verdict", "verdict_text")},
            "F1_incomplete": {"n": e["n"], "verdict": e["verdict"]}}


if __name__ == "__main__":
    if sys.argv[1:] not in (["selftest"], ["selftest", "--fast"]):
        print("usage: stats425.py selftest [--fast]")
        sys.exit(2)
    res = selftest(n_perm=20000 if "--fast" in sys.argv else 100000)
    print(json.dumps(res, ensure_ascii=False))
    sys.exit(0 if res["selftest_ok"] else 7)
