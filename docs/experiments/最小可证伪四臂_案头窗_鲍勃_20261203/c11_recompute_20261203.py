#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
C11 数值复算脚本（§九a 径·鲍勃-实验分析师·2026-12-03 案头窗）
================================================================
令源：PI 2026-12-03 12:34:20「②全选且因地制宜」a/b 径＋「③编制」兑付（v225 候位②·fable §九a）
底本：fable5.2 审计件 §四 C11（upload/6b10ebe56af93316158a2b01_凝子deposon_撞车点审计_20261203.md·
      sha16 ec011d6d11114650·0 触）＋阿兰核验回执 §五（sha16 5a169a914a2a2430·在盘·对表用）
红线：审计断言 0 采认（复算只录）／0 判读（判定权全归 PI）／本地 CPU 纯案头（0 开机 0 GPU 0 网络）

复算面（三面板·只录）：
  A 代数面：audit 自引公式族 λₙ ≍ exp(−c·n^{1/d})·d=768·ε=10⁻³ → N(c)=(ln(1/ε)/c)^768
            扫 c∈[1,10] 画 log₁₀N 曲线·录 N∈[10⁴,10⁵] 对应 c 窗·与阿兰 §5.2 十点表对表
  B 数值面：高斯核积核精确结构（k(x,y)=exp(−(x−y)²/2σ²)·[0,1] 均匀测度·张量积）
            1D 谱 grid 600 梯形权 eigvalsh（沿阿兰 §5.3 同径·对表互证）
            d 维谱＝1D 谱有序乘积元组·组合精确枚举计数 N(λ≥10⁻³)
            切片 σ∈{0.5,1,2,4}×d∈{2,8,64,768}·与阿兰 §5.3 四×四表对表
  C 扫描面：σ∈[0.25,8] 对数网格 40 点×d=768 计数曲线 N(σ)·录 N∈[30,50]／N∈[10⁴,10⁵] σ 窗（若有）
  D 交叉核：σ=1·d=2 直接 2D 谱分解（grid 50²=2500·eigvalsh）vs 积核枚举同值核
            ＋其 top-200 谱 log λ≈a·√n+b 拟合（伸展指数形定性核·对表阿兰 a=−5.5804·b=6.6695）

产物：c11_recompute_readings_20261203.json（全读数）＋ c11_recompute_20261203.png（一页图）
复算值只录·0 采认 0 判读 0 代裁。
"""
import json
import math
import sys
from datetime import datetime

import numpy as np

# ---------- 钉定参数（跑前写死·0 擅改） ----------
EPS = 1e-3                     # 目标精度 ε
LOG_EPS = math.log(EPS)        # ln(10⁻³) = −6.907755
LOG_INV = -LOG_EPS             # ln(1000) = 6.907755
D_MAIN = 768
GRID_1D = 600                  # 沿阿兰 §5.3 同径（grid 600 梯形权）
SIG_SLICES = [0.5, 1.0, 2.0, 4.0]
D_SLICES = [2, 8, 64, 768]
SIG_SCAN = list(np.round(np.logspace(math.log10(0.25), math.log10(8.0), 40), 4))
C_SCAN_POINTS = [1, 2, 4, 6, 6.5, 6.8, 6.805, 6.825, 6.9, 7.0]   # 沿阿兰 §5.2 表
C_FINE = list(np.linspace(1.0, 10.0, 400))

READINGS = {"meta": {
    "script": "c11_recompute_20261203.py",
    "seat": "鲍勃-实验分析师",
    "ran_at": datetime.now().isoformat(timespec="seconds"),
    "eps": EPS, "grid_1d": GRID_1D, "d_main": D_MAIN,
    "machine": "本地 CPU（纯案头·0 开机 0 GPU）",
    "stance": "复算值只录·审计断言 0 采认·0 判读·判定权全归 PI",
}}

# ---------- 面板 A：代数面（log 域·N 可达 10^644 量级·0 构造 N 本体防溢出） ----------
def panel_A():
    out = {"points": {}, "fine_curve": [], "window_1e4_1e5": None}
    for c in C_SCAN_POINTS:
        out["points"][str(c)] = D_MAIN * math.log10(LOG_INV / c)   # log₁₀ N(c)
    for c in C_FINE:
        out["fine_curve"].append([round(c, 4), D_MAIN * math.log10(LOG_INV / c)])
    # N∈[10⁴,10⁵] 对应 c 窗：N=10⁴ ⟺ c=(6.907755)/10^(4/768)；N=10⁵ ⟺ c=(6.907755)/10^(5/768)
    c_lo = LOG_INV / (10 ** (5.0 / D_MAIN))   # N=1e5 的 c（较小 c → 较大 N）
    c_hi = LOG_INV / (10 ** (4.0 / D_MAIN))   # N=1e4 的 c（较大 c → 较小 N）
    out["window_1e4_1e5"] = [round(c_lo, 5), round(c_hi, 5),
                             round(c_hi - c_lo, 5),
                             round((c_hi - c_lo) / ((c_lo + c_hi) / 2) * 100, 3)]
    READINGS["panelA_algebraic"] = out
    return out

# ---------- 1D 谱（[0,1] 均匀测度·梯形权·grid 600） ----------
_X = np.linspace(0.0, 1.0, GRID_1D)
_W = np.full(GRID_1D, 1.0 / (GRID_1D - 1))
_W[0] = _W[-1] = 0.5 / (GRID_1D - 1)
_SQRTW = np.sqrt(_W)

def spec1d(sig):
    K = np.exp(-(_X[:, None] - _X[None, :]) ** 2 / (2.0 * sig * sig))
    A = _SQRTW[:, None] * K * _SQRTW[None, :]
    mu = np.linalg.eigvalsh(A)[::-1]
    return np.clip(mu, 1e-300, None)   # 数值防护·负/零值钳到 1e-300（如实注）

# ---------- 积核计数（组合精确枚举·ln 域 DFS） ----------
def count_products(mu1d, d, log_thresh=LOG_INV):
    """d 维积核谱中 ≥10⁻³ 的特征值计数（有序元组口径＝跨维组合重数计入·精确枚举）。
    mu1d：1D 谱（降序）。λ_{k₁..k_d}=∏μ_{k_i}≥ε ⟺ Σℓ_{k_i}≤ln(1/ε)·ℓ=−ln μ。
    计数＝满足约束的多重集个数·每个多重集按 ∏C(累计,n_k) 计重数。"""
    ell = [-math.log(m) for m in mu1d]          # ℓ_k ≥ 0 递增
    ell = [l if l > 0 else 1e-15 for l in ell]  # 防护·μ≈1 数值噪声
    M = len(ell)
    total = 0

    def dfs2(k, dims_left, budget, ways):
        """多重集组合精确枚举：按模序逐层决定各模使用次数 n_k，
        重数＝∏C(剩余维位置, n_k)（有序元组口径），预算约束 Σ n_k·ℓ_k ≤ ln(1/ε)。"""
        nonlocal total
        if budget < -1e-9:
            return
        if dims_left == 0:
            total += ways
            return
        if k == M:
            return
        lk = ell[k]
        nmax = int(budget / lk) if lk > 0 else dims_left
        nmax = min(nmax, dims_left)
        placed = d - dims_left
        for n in range(nmax + 1):
            dfs2(k + 1, dims_left - n, budget - n * lk,
                 ways * math.comb(d - placed, n))

    dfs2(0, d, log_thresh, 1)
    return total

# ---------- 面板 B：切片计数＋对表 ----------
def panel_B():
    out = {"spec1d": {}, "counts": {}, "mu1_pow768": {}}
    for sig in SIG_SLICES:
        mu = spec1d(sig)
        out["spec1d"][str(sig)] = {
            "mu1": float(mu[0]), "mu2": float(mu[1]), "mu3": float(mu[2]),
        }
        out["mu1_pow768"][str(sig)] = float(mu[0]) ** D_MAIN   # 第一模 768 次幂（沿阿兰注记口径·μ₁^768·阿兰 μ₁=第一模 0-indexed μ₀）
        for d in D_SLICES:
            cnt = count_products(mu, d)
            out["counts"][f"sig{sig}_d{d}"] = cnt
    READINGS["panelB_product"] = out
    return out

# ---------- 面板 C：σ 扫描（d=768） ----------
def panel_C():
    curve = []
    for sig in SIG_SCAN:
        mu = spec1d(float(sig))
        cnt = count_products(mu, D_MAIN)
        curve.append([float(sig), int(cnt)])
    win_30_50 = [s for s, c in curve if 30 <= c <= 50]
    win_1e4_1e5 = [s for s, c in curve if 1e4 <= c <= 1e5]
    READINGS["panelC_sigma_scan"] = {
        "curve": curve,
        "sigma_window_count_30_50": win_30_50,
        "sigma_window_count_1e4_1e5": win_1e4_1e5,
    }
    return READINGS["panelC_sigma_scan"]

# ---------- 面板 D：交叉核（σ=1·d=2 直接 2D 谱） ----------
def panel_D():
    out = {}
    sig = 1.0
    g = 50
    x = np.linspace(0.0, 1.0, g)
    w = np.full(g, 1.0 / (g - 1)); w[0] = w[-1] = 0.5 / (g - 1)
    sw = np.sqrt(w)
    X1 = x[:, None] - x[None, :]
    K1 = np.exp(-(X1 ** 2) / (2 * sig * sig))
    A1 = sw[:, None] * K1 * sw[None, :]
    K2 = np.kron(A1, A1)                       # 2D 积核＝1D 算子的 Kronecker 积（同口径直接谱分解）
    lam2 = np.linalg.eigvalsh(K2)[::-1]
    lam2 = np.clip(lam2, 1e-300, None)
    n_direct = int(np.sum(lam2 >= EPS))
    mu = spec1d(sig)
    cnt_product = count_products(mu, 2)
    out["d2_direct_grid50"] = {"n_ge_eps": n_direct, "dim": g * g}
    out["d2_product_enum"] = cnt_product
    out["d2_direct_top200_fit"] = _fit_sqrtn(lam2[:200])
    out["d2_product_top200_fit"] = _fit_sqrtn(_product_top(mu, 2, 200))
    READINGS["panelD_crosscheck"] = out
    return out

def _product_top(mu, d, m):
    """积核谱前 m 个（d=2 口径）：有序对 (i,j) 乘积 μ_i·μ_j 降序展开（i≠j 重数 2）。"""
    pairs = []
    for i in range(len(mu)):
        if mu[i] * mu[0] < EPS * 1e-9:
            break
        for j in range(i, len(mu)):
            v = mu[i] * mu[j]
            if v < EPS * 1e-9:
                break
            pairs.append((v, 2 if i != j else 1))
    pairs.sort(key=lambda t: -t[0])
    out = []
    for v, mlt in pairs:
        out.extend([v] * mlt)
        if len(out) >= m:
            break
    return np.array(out[:m])

def _fit_sqrtn(lam):
    n = np.arange(1, len(lam) + 1)
    y = np.log(lam)
    a, b = np.polyfit(np.sqrt(n), y, 1)
    return {"a": float(a), "b": float(b), "n_points": int(len(lam))}

# ---------- 主流程 ----------
if __name__ == "__main__":
    print("[C11 recompute] start", flush=True)
    pA = panel_A()
    print("  panel A done: window(c)=", pA["window_1e4_1e5"], flush=True)
    pB = panel_B()
    print("  panel B done: counts=", pB["counts"], flush=True)
    pC = panel_C()
    print("  panel C done: win30_50=", pC["sigma_window_count_30_50"],
          " win1e4_1e5=", pC["sigma_window_count_1e4_1e5"], flush=True)
    pD = panel_D()
    print("  panel D done:", pD, flush=True)

    with open("c11_recompute_readings_20261203.json", "w", encoding="utf-8") as f:
        json.dump(READINGS, f, ensure_ascii=False, indent=1)
    print("[C11 recompute] readings saved", flush=True)

    # ---------- 一页图（2×2·四面板） ----------
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    from matplotlib.ticker import ScalarFormatter

    # 中文字体配置（系统实存·霞鹜文楷／更纱黑体 SC·逐候选探测）
    _zh_font = None
    for _fp in ["/usr/share/fonts/truetype/lxgw-wenkai/LXGWWenKai-Regular.ttf",
                "/usr/share/fonts/truetype/lxgw-wenkai/LXGWWenKai-Light.ttf",
                "/usr/share/fonts/truetype/chinese/SarasaMonoSC-Regular.ttf"]:
        import os
        if os.path.exists(_fp):
            font_manager.fontManager.addfont(_fp)
            _zh_font = font_manager.FontProperties(fname=_fp).get_name()
            break
    if _zh_font:
        matplotlib.rcParams["font.family"] = ["sans-serif"]
        matplotlib.rcParams["font.sans-serif"] = [_zh_font, "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = False

    fig, axes = plt.subplots(2, 2, figsize=(12.5, 9.0))
    fig.suptitle("C11 数值复算一页图（fable §九a 径·本地 CPU·复算值只录 0 判读·鲍勃 2026-12-03）",
                 fontsize=12.5)

    # A 代数面
    ax = axes[0, 0]
    fine = np.array([[c, v] for c, v in READINGS["panelA_algebraic"]["fine_curve"] if True])
    ax.plot(fine[:, 0], fine[:, 1], lw=1.8, color="#1f77b4")
    pts = READINGS["panelA_algebraic"]["points"]
    ax.scatter(list(pts.keys()), list(pts.values()), s=28, color="#d62728", zorder=3,
               label="逐点实算（沿阿兰 §5.2 十点）")
    w0 = READINGS["panelA_algebraic"]["window_1e4_1e5"]
    ax.axvspan(w0[0], w0[1], color="#2ca02c", alpha=0.25,
               label=f"N∈[10⁴,10⁵] c 窗 [{w0[0]:.3f},{w0[1]:.3f}]（宽 {w0[3]:.2f}%）")
    ax.axhline(4, ls="--", lw=1, color="#888")
    ax.axhline(5, ls="--", lw=1, color="#888")
    ax.text(1.15, 4.15, "log₁₀N=4（10⁴ 项）", fontsize=8.5, color="#555")
    ax.text(1.15, 5.15, "log₁₀N=5（10⁵ 项）", fontsize=8.5, color="#555")
    ax.set_xlabel("公式族参数 c（λₙ ≍ exp(−c·n^{1/768})）")
    ax.set_ylabel("log₁₀ N(λₙ≤10⁻³)（所需项数）")
    ax.set_title("A 代数面：audit 自引公式族 d=768·ε=10⁻³ 项数界 N(c)=(ln1000/c)^768", fontsize=10)
    ax.set_ylim(-10, 660)
    ax.legend(fontsize=8, loc="upper right")
    ax.grid(alpha=0.3)

    # B 切片计数
    ax = axes[0, 1]
    sigs = SIG_SLICES
    ds = D_SLICES
    width = 0.2
    xs = np.arange(len(ds))
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"]
    for i, sig in enumerate(sigs):
        vals = [READINGS["panelB_product"]["counts"][f"sig{sig}_d{d}"] for d in ds]
        ax.bar(xs + (i - 1.5) * width, [max(v, 0.35) if v > 0 else 0.35 for v in vals],
               width, label=f"σ={sig}", color=colors[i], alpha=0.85)
        for xi, v in zip(xs + (i - 1.5) * width, vals):
            ax.text(xi, max(v, 0.35) * 1.06 + 0.6, str(v), ha="center", fontsize=7.5)
    ax.set_yscale("log")
    ax.set_ylim(0.2, 2000)
    ax.set_xticks(xs); ax.set_xticklabels([f"d={d}" for d in ds])
    ax.set_ylabel("N(λ≥10⁻³)（积核精确枚举计数）")
    ax.set_title("B 数值面：积核切片计数（[0,1] 均匀测度·grid 600·精确枚举）\n0 值亦如实绘（计数为 0·条高为下限占位）", fontsize=10)
    ax.legend(fontsize=8.5)
    ax.grid(alpha=0.3, axis="y")

    # C σ 扫描
    ax = axes[1, 0]
    curve = READINGS["panelC_sigma_scan"]["curve"]
    sgs = np.array([c[0] for c in curve])
    cnts = np.array([c[1] for c in curve], dtype=float)
    ax.step(sgs, np.maximum(cnts, 0.5), where="mid", lw=1.6, color="#1f77b4",
            label="N(σ)·d=768（0 值绘于 0.5 占位线）")
    ax.scatter(sgs, np.maximum(cnts, 0.5), s=12, color="#1f77b4")
    w3050 = READINGS["panelC_sigma_scan"]["sigma_window_count_30_50"]
    w1e5 = READINGS["panelC_sigma_scan"]["sigma_window_count_1e4_1e5"]
    if w3050:
        ax.axvspan(min(w3050), max(w3050), color="#2ca02c", alpha=0.2,
                   label=f"N∈[30,50] σ 窗：[{min(w3050)},{max(w3050)}]")
    else:
        ax.text(0.985, 0.92, "扫描网格内无 N∈[30,50] 点", transform=ax.transAxes,
                ha="right", fontsize=8.5, color="#2ca02c")
    if w1e5:
        ax.axvspan(min(w1e5), max(w1e5), color="#d62728", alpha=0.15,
                   label=f"N∈[10⁴,10⁵] σ 窗：[{min(w1e5)},{max(w1e5)}]")
    else:
        ax.text(0.985, 0.86, "扫描网格内无 N∈[10⁴,10⁵] 点", transform=ax.transAxes,
                ha="right", fontsize=8.5, color="#d62728")
    ax.set_yscale("log")
    ax.set_ylim(0.3, 1e7)
    ax.set_xlabel("核带宽 σ（k(x,y)=exp(−(x−y)²/2σ²)·[0,1] 均匀测度）")
    ax.set_ylabel("N(λ≥10⁻³)·d=768")
    ax.set_title("C 扫描面：d=768 计数 N(σ)（对数网格 40 点·只录）", fontsize=10)
    ax.legend(fontsize=8, loc="lower right")
    ax.grid(alpha=0.3, which="both")

    # D 交叉核谱形
    ax = axes[1, 1]
    mu = spec1d(1.0)
    k = np.arange(1, 31)
    for sig, col in zip(SIG_SLICES, colors):
        mu_s = spec1d(sig)[:30]
        ax.semilogy(k, mu_s, "-o", ms=3.5, lw=1.2, color=col, label=f"σ={sig}")
    ax.set_xlabel("1D 模序号 k")
    ax.set_ylabel("1D 本征值 μ_k（半对数）")
    dd = READINGS["panelD_crosscheck"]
    ax.set_title(f"D 交叉核与谱形：σ=1·d=2 直接 2D 谱 N={dd['d2_direct_grid50']['n_ge_eps']}"
                 f" vs 积核枚举 N={dd['d2_product_enum']}（grid 50²·沿阿兰同径）\n"
                 f"top-200 拟合 log λ≈{dd['d2_direct_top200_fit']['a']:.4f}·√n+{dd['d2_direct_top200_fit']['b']:.4f}"
                 f"（阿兰 −5.5804·√n+6.6695）", fontsize=9.5)
    ax.legend(fontsize=8.5)
    ax.grid(alpha=0.3, which="both")

    fig.tight_layout(rect=[0, 0, 1, 0.965])
    fig.savefig("c11_recompute_20261203.png", dpi=160)
    print("[C11 recompute] figure saved", flush=True)
