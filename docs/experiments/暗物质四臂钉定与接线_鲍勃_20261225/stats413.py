#!/usr/bin/env python3
"""stats413.py — 队413 统计件骨架（回执_主控_队412验收 §三.2 统计口径原则·候队414 复核·未生效）

口径（逐字承引）：以 seed 为独立单位（F1：按 seed 聚合 Δ 后 CI；F3：seed 内 Spearman ρ_i 单样本检验取显著正值·α=0.05）。
- F1（形乙 mean_d·主读出量）：每 (seed,r) 配对差 Δ_{s,r}=mean_d(诱导)−mean_d(随机) → 按 seed 聚合 \barΔ_s → 单样本 t 的 90% CI（t 分布·df=n−1）
  → CI 完全落入 (−δ,+δ) 即等价 →「两径分离」主张判死。TOST 同义＝双单侧 α=0.05。
- F3（形甲 frac_jump·随机径对 r）：seed 内 Spearman ρ_s(r, frac_jump) → 单样本 t 检验 H0: ρ≤0·α=0.05·取显著正值（p<0.05 ∧ ρ̄>0）。
- **F2 方向形弃用＝本件 0 实现**（「优」方向无锚·回执 §三.2）。F4 机械帽恒在＝非统计件职责（运行器出口事件承载）。
读数 0 预填：本件只含函数＋合成数据自检（`selftest`）。`selftest` rc0＝函数可运行·非任何主张的读数。
"""
import json
import sys

import numpy as np
from scipy import stats as sps


def f1_equiv(delta_by_seed, delta):
    """delta_by_seed＝按 seed 聚合后的 \barΔ_s 列表（长度 n）。返回 90% CI 与等价判定（TOST 同义）。"""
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
    return {"n": n, "mean_delta": m, "sd": sd, "ci90": [lo, hi], "ci_level": 0.90,
            "tost_p_low": p_low, "tost_p_high": p_high,
            "equivalent": bool(lo > -delta and hi < delta),
            "tost_p": max(p_low, p_high), "delta": delta}


def f3_trend(r_grid, frac_by_seed, alpha=0.05):
    """frac_by_seed＝每 seed 一行形甲读出（对 r_grid 等长）。返回各 seed Spearman ρ_i 与单样本 t 检验。"""
    r = np.asarray(r_grid, dtype=float)
    M = np.asarray(frac_by_seed, dtype=float)
    if M.ndim != 2 or M.shape[1] != r.size:
        raise ValueError("F3: frac_by_seed 形状 (n_seeds, g) 与 r_grid 不合")
    if np.unique(r).size < 2:
        raise ValueError("F3: r_grid 须 ≥2 个不同取值点")
    if not np.all(np.isfinite(M)):
        raise ValueError("F3: 形甲读出含非有限值（C-D2 同形）")
    rho = np.array([float(sps.spearmanr(r, row).statistic) for row in M])
    n = int(rho.size)
    t, p = sps.ttest_1samp(rho, 0.0)                             # 双侧 p·「显著正值」＝p<α ∧ ρ̄>0
    return {"n": n, "rho_i": rho.tolist(), "rho_mean": float(rho.mean()), "t": float(t), "p_two_sided": float(p),
            "alpha": alpha, "significant_positive": bool(p < alpha and rho.mean() > 0)}


def selftest():
    """合成数据自检（仅证函数可运行·非读数）。"""
    rng = np.random.default_rng(20251225)
    g = 5
    a = f1_equiv(rng.normal(0.0, 0.005, 20).tolist(), 0.05)
    b = f1_equiv(rng.normal(0.20, 0.005, 20).tolist(), 0.05)
    c = f3_trend([0.10, 0.20, 0.30, 0.40, 0.50], (rng.random((20, g)) * 0.1 + np.linspace(0, 0.2, g)).tolist())
    d = f3_trend([0.10, 0.20, 0.30, 0.40, 0.50], rng.random((20, g)).tolist())
    ok = (a["equivalent"] is True and b["equivalent"] is False and c["significant_positive"] is True
          and len(a["ci90"]) == 2 and len(c["rho_i"]) == 20)
    return {"selftest_ok": bool(ok), "F1_near_zero_equivalent": a["equivalent"], "F1_far_equivalent": b["equivalent"],
            "F3_up_trend_significant_positive": c["significant_positive"], "F3_noise_significant_positive": d["significant_positive"]}


if __name__ == "__main__":
    if sys.argv[1:] != ["selftest"]:
        print("usage: stats413.py selftest")
        sys.exit(2)
    res = selftest()
    print(json.dumps(res, ensure_ascii=False))
    sys.exit(0 if res["selftest_ok"] else 7)
