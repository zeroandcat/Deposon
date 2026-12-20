#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队167 消融与自然语言使用测试图表·图源脚本（鲍勃-实验分析师·2026-12-20）

用法：python3 make_figs167.py            # 读取在档读数件 → 输出 figures/*.png|pdf ＋ data_provenance.json
口径：
  - 0 手改数据：所有数值均由本脚本自读数件现算；入口处 sha256 门（指纹不符即 fail-loud 退出，0 出图）。
  - 正式环读数＝「过程登记态·有效性未定谳」（队164收口 轮主控定谳〔A.45〕）；冒烟档＝队152 n=3·3 步帽 pilot。
  - 未跑臂（A5/A6/A7/A9/NL-A/NL-B/NL-C）如实留空占位，0 编造。
  - 0 截断轴误导：柱状图一律自 0 起；非 0 起点仅用于点图并显式标注；对称轴采用 symlog（线性阈值显式标注）。
  - 呈现纪律 A.36：图注 0 自称 SOTA。
"""
import hashlib
import json
import os
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.ticker import FuncFormatter, MaxNLocator  # noqa: E402
from scipy import stats  # noqa: E402

ROOT = Path("/home/z/my-project")
FORMAL_DIR = ROOT / "experiments" / "PR_CELL正式环读数_鲍勃_20261220" / "work_cell164"
RD = FORMAL_DIR / "readings"
SMOKE_DIR = ROOT / "repos" / "Deposon" / "docs" / "experiments" / "win_mvpv1152_20261220" / "machine_readings"
OUT_DIR = Path(__file__).resolve().parent / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------- 入口指纹门（读数件在册值·队164 K1 §二／队152 K1 §七·全 sha256 落笔前实算见 data_provenance.json） ----------
PIN = {
    RD / "readings_D.csv": "8a527ae12ba5896b",
    RD / "readings_H.csv": "ef4aa5956422bd5e",
    RD / "per_seed.json": "860242e97af51d33",
    RD / "perm_dist_seed0.json": "7488db2fcfa1987e",
    RD / "data_split.json": "0abe38ff9295daab",
    RD / "run_log.txt": "883060a8b2b0cb05",
    RD / "pin_conservation_log.json": "b2ab2f9c0cb08d9a",
    FORMAL_DIR / "run_pr_cell164.py": "ab6a7eae31bc082d",
    SMOKE_DIR / "run_summary.json": "1cefb803df100fbe",
}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def gate() -> dict:
    prov = {}
    bad = []
    for p, pin16 in PIN.items():
        if not p.exists():
            bad.append(f"缺位：{p}")
            continue
        full = sha256(p)
        prov[str(p.relative_to(ROOT))] = {"sha256": full, "bytes": p.stat().st_size, "pinned16": pin16, "match": full.startswith(pin16)}
        if not full.startswith(pin16):
            bad.append(f"指纹不符：{p} 期望前16位 {pin16} 实得 {full[:16]}")
    if bad:
        print("[FAIL-LOUD] 读数件指纹门未过·0 出图：\n  " + "\n  ".join(bad), file=sys.stderr)
        sys.exit(2)
    return prov


# ---------- 样式 ----------
CJK = "WenQuanYi Zen Hei"
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": [CJK, "DejaVu Sans"],  # 逐字回退在本环境不生效→脚本内字符串已核字形覆盖（U+2212/组合符已剔除）
    "axes.unicode_minus": False,
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.3,
    "figure.dpi": 130,
    "savefig.dpi": 200,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})
GREY = "#8a8a8a"
C_TRUE = "#1f5fbf"
C_SHAM = "#d9822b"
C_PSEUDO = "#b03a9a"
C_SMOKE = "#5aa05a"
BAND_ULP = "#d9d9d9"
BAND_SMOKE = "#fde2c4"
STATE_TAG = "过程登记态·有效性未定谳"
FOOT = ("Deposon · PR-CELL 正式环读数＝过程登记态·有效性未定谳（队164收口 轮主控定谳）·未跑臂留空 0 编造 · "
        "图源脚本 make_figs167.py（同目录·入口 sha256 门）·队167 鲍勃-实验分析师 制图 2026-12-20")
SAVE_KW = dict(metadata={"CreationDate": None, "ModDate": None})  # 去时间戳→重跑指纹一致


def sci(x, _pos=None):
    if x == 0:
        return "0"
    return f"{x:.0e}".replace("e-0", "e-").replace("e+0", "e+")


def save(fig, name):
    png = OUT_DIR / f"{name}.png"
    pdf = OUT_DIR / f"{name}.pdf"
    fig.savefig(png, **SAVE_KW)
    fig.savefig(pdf, **SAVE_KW)
    plt.close(fig)
    print("saved", png.name, pdf.name)


def footer(fig):
    try:  # 预留底部页脚带·避免与轴标签重叠
        fig.get_layout_engine().set(rect=(0, 0.05, 1, 0.95))
    except Exception:
        pass
    fig.text(0.01, 0.005, FOOT, fontsize=6.6, color=GREY, ha="left", va="bottom")


def ci95(x):
    x = np.asarray(x, dtype=float)
    n = len(x)
    m, s = x.mean(), x.std(ddof=1)
    h = stats.t.ppf(0.975, n - 1) * s / np.sqrt(n)
    return m, s, h, n


def main():
    prov = gate()
    per_seed = json.load(open(RD / "per_seed.json", encoding="utf-8"))
    rD = pd.read_csv(RD / "readings_D.csv", float_precision="round_trip")  # 默认解析器非逐位往返→须 round_trip（首跑一致性核 fail-loud 检出·即诊即修）
    rH = pd.read_csv(RD / "readings_H.csv")
    pd0 = json.load(open(RD / "perm_dist_seed0.json", encoding="utf-8"))
    smoke = json.load(open(SMOKE_DIR / "run_summary.json", encoding="utf-8"))
    seeds = [r["seed"] for r in per_seed]
    n = len(per_seed)
    assert n == 20, f"n={n} ≠ 预注册 20（fail-loud）"
    assert list(rD["seed"].unique()) == seeds and list(rH["seed"]) == seeds
    rng = np.random.default_rng(167)

    # 读数件间一致性核（readings_D.csv ↔ per_seed.json 逐位）
    for arm, key in (("A1", "D_true"), ("A8_sham", "D_sham"), ("A4_pseudo", "D_pseudo"), ("A1_S100", "D_true_S100"), ("A8_S100", "D_sham_S100")):
        a = rD[rD.arm == arm].sort_values("seed")["D_float64"].to_numpy()
        b = np.array([r[key] for r in per_seed], dtype=float)
        assert np.array_equal(a, b), f"readings_D.csv 与 per_seed.json 不一致：{arm}（fail-loud）"

    ULP = 2.0 ** -23  # float32 在 1.0 附近的 ulp＝1.19e-07（队163 隐患单 H2〔实算〕）
    D_true = np.array([r["D_true"] for r in per_seed])
    D_sham = np.array([r["D_sham"] for r in per_seed])
    D_pseudo = np.array([r["D_pseudo"] for r in per_seed])
    D_true_x = np.array([r["D_true_S100"] for r in per_seed])
    D_sham_x = np.array([r["D_sham_S100"] for r in per_seed])
    H_true = np.array([r["H_true"] for r in per_seed])
    H_perm_mean = np.array([r["H_perm_mean"] for r in per_seed])
    p_perm_D = np.array([r["p_perm_D"] for r in per_seed])
    p_perm_H = np.array([r["p_perm_H"] for r in per_seed])
    dD = D_true - D_sham
    tt = stats.ttest_rel(D_true, D_sham)
    tt_pseudo = stats.ttest_rel(D_true, D_pseudo)
    q_D = np.quantile(pd0["D_perm_seed0"], [0.025, 0.5, 0.975])
    q_H = np.quantile(pd0["H_perm_seed0"], [0.025, 0.5, 0.975])
    sm_true = np.array([x["D"] for x in smoke["J_CELL_1"]["real_bundle"]["per_seed"]])
    sm_pseudo = np.array([x["D"] for x in smoke["J_CELL_1"]["pseudo_bundle"]["per_seed"]])
    sm_band = smoke["J_CELL_1"]["real_bundle"]["rule_band_2sigma"]

    stats_out = {
        "口径": "正式环＝过程登记态·有效性未定谳（队164收口 轮主控定谳）；冒烟档＝队152 pilot（n=3·S=3·fp32 运行时累加）；正式环 D＝float64 自保存参数重算；跨档 0 合并统计",
        "n_seeds": n, "seeds": seeds,
        "ulp_float32_at_1": ULP,
        "冒烟档": {"真束_D": {"per_seed": sm_true.tolist(), **dict(zip(["mean", "sd", "ci95_half"], ci95(sm_true)[:3]))},
                  "伪束_D": {"per_seed": sm_pseudo.tolist(), **dict(zip(["mean", "sd", "ci95_half"], ci95(sm_pseudo)[:3]))},
                  "真束_2sigma_band": sm_band, "空束_D": 0.0, "空束_bitwise_identical": smoke["J_CELL_1"]["empty_cell"]["logits_bitwise_identical"],
                  "J_CELL_3": smoke["J_CELL_3"], "G2_js_vs_base": smoke["G2"]["eval0_js_vs_base"],
                  "G1_ce_end": smoke["G1"]["eval0_ce_end"], "G2_ce_end": smoke["G2"]["eval0_ce_end"],
                  "CELL_NULL_noise_band": smoke["CELL_NULL_check"]["noise_band"]},
        "正式环": {
            "A1_D_true": dict(zip(["mean", "sd", "ci95_half"], ci95(D_true)[:3])),
            "A8_D_sham": dict(zip(["mean", "sd", "ci95_half"], ci95(D_sham)[:3])),
            "A4_D_pseudo": dict(zip(["mean", "sd", "ci95_half"], ci95(D_pseudo)[:3])),
            "A1_S100_D_true": dict(zip(["mean", "sd", "ci95_half"], ci95(D_true_x)[:3])),
            "A8_S100_D_sham": dict(zip(["mean", "sd", "ci95_half"], ci95(D_sham_x)[:3])),
            "paired_delta_D_true_minus_sham": {"per_seed": dD.tolist(), **dict(zip(["mean", "sd", "ci95_half"], ci95(dD)[:3])),
                                               "d": float(dD.mean() / dD.std(ddof=1)), "paired_t": float(tt.statistic), "paired_t_p": float(tt.pvalue),
                                               "注": "登记值·0 判读；D10：训练终值 20 seed 逐位相同（队164 K1 §四 D10）→seed 方差仅来自探针向量注入·n=20 独立性存疑·定位归队175"},
            "paired_t_D_true_minus_pseudo_p": float(tt_pseudo.pvalue),
            "p_perm_D_per_seed": p_perm_D.tolist(), "p_perm_D_lt_0.05_count": int((p_perm_D < 0.05).sum()),
            "H_true": {"distinct": int(np.unique(H_true).size), "value": float(H_true[0])},
            "H_perm_mean_per_seed": {"min": float(H_perm_mean.min()), "max": float(H_perm_mean.max())},
            "p_perm_H_per_seed_distinct": np.unique(p_perm_H).tolist(),
            "perm_null_seed0_D": {"R": len(pd0["D_perm_seed0"]), "q025": float(q_D[0]), "q500": float(q_D[1]), "q975": float(q_D[2]),
                                  "D_true_seed0": float(D_true[0])},
            "perm_null_seed0_H": {"R": len(pd0["H_perm_seed0"]), "q025": float(q_H[0]), "q500": float(q_H[1]), "q975": float(q_H[2])},
            "js_on_off": {"distinct": int(np.unique([r["js_on_off"] for r in per_seed]).size), "value": per_seed[0]["js_on_off"]},
            "js_sham_on_off": {"distinct": int(np.unique([r["js_sham_on_off"] for r in per_seed]).size), "value": per_seed[0]["js_sham_on_off"]},
            "A2_unfold": {"js_unfold_vs_base": per_seed[0]["A2"]["js_unfold_vs_base"], "ce_unfold_equals_ce_base_all_seeds": bool(all(r["A2"]["ce_unfold"] == r["A2"]["ce_base"] for r in per_seed))},
            "ce_by_state": {k: {"distinct_across_seeds": int(np.unique(np.array([r[k] for r in per_seed], dtype=float), axis=0).shape[0]), "dev0": per_seed[0][k][0], "dev6": per_seed[0][k][1], "dev7": per_seed[0][k][2]}
                            for k in ("A0_ce", "A1_ce", "A8_ce")},
            "未跑臂": ["A5", "A6", "A7", "A9", "NL-A", "NL-B", "NL-C"],
            "缺位出口件": ["run_summary.json", "nl_readings.json", "numerics_tau.json", "determinism_check.json", "budget_log.json", "stats.json", "A.55 pt 两件", "watchdog 挂装核验记录（机上 readings 内缺）"],
        },
        "inputs": prov,
        "env": {"python": sys.version.split()[0], "numpy": np.__version__, "pandas": pd.__version__, "matplotlib": matplotlib.__version__,
                "scipy": __import__("scipy").__version__},
    }
    json.dump(stats_out, open(OUT_DIR / "data_provenance.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("saved data_provenance.json")

    def noise_marks(ax, label=True):
        ax.axvspan(-ULP, ULP, color=BAND_ULP, alpha=0.55, lw=0, label="float32 ulp@1.0 带 ±1.19e-07" if label else None)
        ax.axvspan(-sm_band, sm_band, color=BAND_SMOKE, alpha=0.75, lw=0, label="冒烟档真束 2σ 带 ±4.57e-08" if label else None)
        ax.axvline(q_D[0], color="#2a8f4a", ls="--", lw=0.9, label="seed0 置换零分布 95% 区间" if label else None)
        ax.axvline(q_D[2], color="#2a8f4a", ls="--", lw=0.9)
        ax.axvline(0.0, color="black", lw=0.9)

    def symlog_axes(ax, lim=5e-6, ticks=(-4e-6, -1e-6, -1e-7, -1e-8, 0, 1e-8, 1e-7, 1e-6, 4e-6)):
        ax.set_xscale("symlog", linthresh=1e-8, linscale=0.9)
        ax.set_xlim(-lim, lim)
        ax.xaxis.set_major_formatter(FuncFormatter(sci))
        ax.set_xticks(list(ticks))
        ax.grid(axis="x", color="#e6e6e6", lw=0.6)

    # ================= 图1：消融·必要臂/充分臂 D 读数对照 =================
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(13.6, 6.0), gridspec_kw={"width_ratios": [1.75, 1]}, constrained_layout=True)
    arms = [
        ("A1 挂载（真束）·S=30", D_true, C_TRUE), ("A8 假挂载 sham·S=30", D_sham, C_SHAM),
        ("A1 挂载·S=100 延展", D_true_x, C_TRUE), ("A8 假挂载·S=100 延展", D_sham_x, C_SHAM),
        ("A4 伪束对照", D_pseudo, C_PSEUDO),
    ]
    for i, (lab, v, c) in enumerate(arms):
        y = len(arms) - 1 - i
        ax.scatter(v, y + rng.uniform(-0.16, 0.16, n), s=13, color=c, alpha=0.55, lw=0, zorder=3)
        m, s, h, _ = ci95(v)
        ax.errorbar([m], [y], xerr=[[h], [h]], fmt="D", color="black", ms=5.5, capsize=4, lw=1.4, zorder=5)
        ax.text(-4.7e-6, y + 0.30, f"均值 {m:.2e}  ±95%CI {h:.1e}  sd {s:.1e}", fontsize=7.3, color="#333333", va="center")
    # 未跑臂占位（显著留空·0 编造）
    un = ["A5 空束对照", "A6 同点重复跑", "A7 可加孪生", "A9 阳性对照"]
    yu = [-0.9 - 1.0 * j for j in range(len(un))]
    ax.axhspan(yu[-1] - 0.45, yu[0] + 0.45, color="#f4f4f4", hatch="////", lw=0, edgecolor="#c8c8c8", zorder=0)
    for y, u in zip(yu, un):
        ax.text(0, y, u + "  ·未跑·无读数", ha="center", va="center", fontsize=8.2, color="#7a7a7a", style="italic")
    noise_marks(ax)
    symlog_axes(ax)
    ax.set_yticks([len(arms) - 1 - i for i in range(len(arms))] + yu)
    ax.set_yticklabels([a[0] for a in arms] + ["未跑臂"] * len(un))
    ax.set_ylim(yu[-1] - 1.0, len(arms) - 0.1)
    ax.set_xlabel("非可加性差 D = JS(联合) - Σ JS(单行) ［nats·float64 重算］（横轴 symlog·线性阈值 1e-08·0 截断）")
    ax.set_title(f"① 消融图表·必要臂/充分臂对照：逐臂 D 读数（正式环·n=20 seed·点＝逐 seed·◆＝均值±95%CI）\n{STATE_TAG}｜充分臂消融端 A2（UNFOLD 卸载）与基线构造等价（js=0.0）→见图4", loc="left")
    ax.legend(loc="upper right", fontsize=7.4, frameon=True, framealpha=0.95)

    # (b) 冒烟档 vs 正式环
    groups = [("真束", sm_true, D_true, C_TRUE), ("伪束", sm_pseudo, D_pseudo, C_PSEUDO)]
    for g, smv, fv, c in groups:
        for y, v, tag, mk, off in ((1.0, smv, "冒烟档 n=3·S=3", "s", 0.20), (1.0, smv, "", "s", 0), (0.0, fv, "正式环 n=20·S=30", "D", 0.20)):
            if not tag:
                continue
            m, _, h, _ = ci95(v)
            bx.scatter(v, y + rng.uniform(-0.06, 0.06, len(v)), s=14 if len(v) == 20 else 24, color=c, alpha=0.6, lw=0, zorder=3)
            bx.errorbar([m], [y], xerr=[[h], [h]], fmt=mk, color="black", ms=6 if mk == "D" else 7, capsize=4, lw=1.4, zorder=5)
            bx.text(0.98, 1.46 if y > 0.5 else -0.92, f"{tag}\n均值 {m:.2e} ±95%CI {h:.1e}", fontsize=7.0, va="center", ha="right", transform=bx.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.5))
    bx.plot([0], [-1.40], marker="^", color="#444444", ms=7, ls="none")
    bx.text(0.98, -1.40, "冒烟档空束对照 D=0（bitwise identical·n=1）", fontsize=7.2, color="#444444", va="center", ha="right", transform=bx.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.5))
    noise_marks(bx, label=False)
    symlog_axes(bx, ticks=[-1e-6, -1e-7, 0, 1e-7, 1e-6])
    bx.set_yticks([1.0, 0.0]); bx.set_yticklabels(["真束", "伪束"])
    bx.set_ylim(-1.75, 1.75)
    bx.set_xlabel("D ［nats］（symlog·线性阈值 1e-08）")
    bx.set_title("①-b 冒烟档 pilot 与正式环对照\n（冒烟 fp32 运行时累加／正式环 float64 重算·仅量级参考）", loc="left")
    fig.suptitle("图1  PR-CELL 消融：非可加性差 D 逐臂读数与噪声底带", fontsize=12, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig1_ablation_D_arms")

    # ================= 图2：配对差 ΔD ＋ 置换 p ＋ 置换零分布 =================
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(13.6, 4.6), gridspec_kw={"width_ratios": [1.25, 1, 1.25]}, constrained_layout=True)
    x = np.arange(1, n + 1)
    a1.axhline(0, color="black", lw=0.9)
    m, s, h, _ = ci95(dD)
    a1.axhspan(m - h, m + h, color=C_TRUE, alpha=0.16, lw=0, label="均值 95%CI 带")
    a1.axhline(m, color=C_TRUE, lw=1.4, label=f"均值 {m:.2e}")
    a1.plot(x, dD, "o-", color=C_TRUE, ms=5, lw=0.8, alpha=0.9, label="逐 seed ΔD")
    a1.set_xticks([1, 5, 10, 15, 20])
    a1.set_xlabel("seed 序号（k=1..20·seed=20261219+k·1009 偏移·k 自 0 起）")
    a1.set_ylabel("ΔD ＝ D(真束 A1) - D(假挂载 A8) ［nats］")
    a1.set_title(f"① 逐 seed 配对差 ΔD（n=20）\n95%CI [{m - h:.2e}, {m + h:.2e}]·配对 t p={tt.pvalue:.4f}·d={m / s:.2f}（登记值·0 判读）", loc="left")
    a1.yaxis.set_major_formatter(FuncFormatter(sci))
    a1.text(0.02, 0.97, "D10 注：训练终值 20 seed 逐位相同·seed 方差仅来自探针向量注入\n→n=20 独立性存疑（队164收口 轮主控定谳·定位归队175）", transform=a1.transAxes, fontsize=7.0, color="#7a2a2a", va="top")
    a1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.30), ncol=3, fontsize=7.3, frameon=False)
    a1.grid(axis="y", color="#eeeeee")

    a2.axhline(0.05, color="#c0392b", ls="--", lw=1.0, label="α=0.05")
    a2.vlines(x, 0, p_perm_D, color=C_TRUE, lw=1.0)
    a2.plot(x, p_perm_D, "o", color=C_TRUE, ms=4.5)
    a2.set_ylim(0, 1.08); a2.set_xticks([1, 5, 10, 15, 20])
    a2.set_xlabel("seed 序号"); a2.set_ylabel("p_perm_D（R=1999·上尾）")
    a2.set_title(f"② 置换 p 值逐 seed（＜0.05 者 {int((p_perm_D < 0.05).sum())}/{n}）", loc="left")
    a2.legend(loc="upper right", fontsize=7.5); a2.grid(axis="y", color="#eeeeee")

    a3.hist(pd0["D_perm_seed0"], bins=70, color="#9fc3ea", edgecolor="#4a78b5", lw=0.4, label="受限置换零分布（seed0·R=1999）")
    noise_marks(a3, label=False)
    a3.axvline(D_true[0], color=C_TRUE, lw=1.8, label=f"实测 D_true（seed0）＝{D_true[0]:.2e}")
    a3.axvline(0, color="black", lw=0.9)
    a3.axvline(q_D[0], color="#2a8f4a", ls="--", lw=0.9); a3.axvline(q_D[2], color="#2a8f4a", ls="--", lw=0.9, label=f"零分布 95% 区间 [{q_D[0]:.1e}, {q_D[2]:.1e}]")
    a3.xaxis.set_major_formatter(FuncFormatter(sci))
    a3.set_xlabel("D ［nats］（线性轴·0 截断）"); a3.set_ylabel("置换计数")
    a3.set_title(f"③ seed0 置换零分布 vs 实测 D_true（p_perm_D＝{p_perm_D[0]:.4f}）", loc="left")
    a3.legend(loc="upper left", fontsize=7.0)
    fig.suptitle(f"图2  消融：真束 vs 假挂载配对差与受限置换零分布（正式环·{STATE_TAG}）", fontsize=12, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig2_paired_delta_and_perm")

    # ================= 图3：分工机制读数 H（熵）=================
    fig, (b1, b2) = plt.subplots(1, 2, figsize=(12.2, 4.8), gridspec_kw={"width_ratios": [1, 1.35]}, constrained_layout=True)
    j3 = smoke["J_CELL_3"]
    labs = ["绑定（实测）", "组① 束ID打乱", "组② 绑定打乱"]
    vals = [j3["entropy_H"], j3["group1_shuffle_ID_H"], j3["group2_shuffle_bindings_H"]]
    cols = [C_TRUE, "#7fa7d9", "#c0392b"]
    b1.bar(range(3), vals, color=cols, width=0.62, zorder=3)
    for i, v in enumerate(vals):
        b1.text(i, v + 0.012, f"{v:.4f}", ha="center", fontsize=9)
    b1.set_xticks(range(3)); b1.set_xticklabels(labs)
    b1.set_ylim(0, 0.80); b1.axhline(np.log(2), color=GREY, ls=":", lw=1.0, label="ln2＝0.6931（两束等频上界）")
    b1.set_ylabel("束激活频率分布的熵 H ［nats］")
    b1.set_title("① 冒烟档 J-CELL-3（队152·n=1 单次读数·无误差棒·S=3 步帽）\n束 ID 打乱核＝sanity check·绑定打乱 H=0 未排除塌缩〔队163 H6〕", loc="left")
    b1.legend(loc="upper left", fontsize=7.3); b1.grid(axis="y", color="#eeeeee", zorder=0)

    # 置换 H 分布为离散取值（受限置换集仅 3 个不同 H 值）→用取值计数柱图（自 0 起·0 截断）
    cnt = {}
    for v in pd0["H_perm_seed0"]:
        cnt[v] = cnt.get(v, 0) + 1
    keys = sorted(cnt)
    R0 = len(pd0["H_perm_seed0"])
    for i, k in enumerate(keys):
        b2.bar(i, cnt[k], width=0.62, color="#f0c9a0", edgecolor="#c98a4b", lw=0.8, zorder=3)
        b2.text(i, cnt[k] + 22, f"{cnt[k]}\n({cnt[k] / R0:.1%})", ha="center", fontsize=8.0)
    b2.plot([], [], marker="s", ls="none", color="#f0c9a0", ms=8, label=f"受限置换 H 取值计数（seed0·R=1999·仅 {len(keys)} 个不同取值）")
    kt = keys.index(H_true[0]) if H_true[0] in keys else None
    if kt is not None:
        b2.plot([kt], [cnt[H_true[0]]], marker="D", color=C_TRUE, ms=9, ls="none", zorder=5)
    b2.plot([], [], marker="D", color=C_TRUE, ls="none", ms=7, label=f"H_true＝{H_true[0]:.4f}（20/20 seed 同值·fC=[0.75,0.25]）")
    b2.axhline(0, color="black", lw=0.8)
    b2.set_xticks(range(len(keys))); b2.set_xticklabels([f"{k:.4f}" for k in keys])
    b2.set_xlabel("置换后束激活熵 H ［nats］（横轴＝离散取值·非连续刻度）"); b2.set_ylabel("置换计数")
    b2.set_ylim(0, 1250)
    b2.set_title(f"①-b 正式环（n=20）：绑定受限置换 H 取值计数 vs H_true\n逐 seed 置换均值 {H_perm_mean.min():.4f}–{H_perm_mean.max():.4f}·p_perm_H 20/20＝{p_perm_H[0]:.1f}（上尾 p＝P(H_perm≥H_true)·定义＝runner L318）", loc="left", fontsize=9.8)
    b2.legend(loc="upper left", fontsize=7.2)
    fig.suptitle(f"图3  消融：分工机制读数（束激活熵 H）冒烟档与正式环对照\n{STATE_TAG}·判定面归主控验收位〔A.45〕", fontsize=12, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig3_entropy_H")

    # ================= 图4：on/off 行为面代理读数（CE 与 JS）=================
    fig, (c1, c2) = plt.subplots(1, 2, figsize=(12.6, 4.8), constrained_layout=True)
    dev = ["dev0", "dev6", "dev7"]
    states = [("A0 基线（无细胞）", "A0_ce", GREY, "s"), ("A1 cell-on（挂载）", "A1_ce", C_TRUE, "o"), ("A8 sham-on（假挂载）", "A8_ce", C_SHAM, "^")]
    for lab, key, c, mk in states:
        v = per_seed[0][key]
        c1.plot(range(3), v, marker=mk, color=c, lw=1.3, ms=8, label=lab)
        for i, val in enumerate(v):
            c1.annotate(f"{val:.4f}", (i, val), textcoords="offset points", xytext=(8, -3 if key == "A8_ce" else 5), fontsize=7.6)
    a2v = [per_seed[0]["A2"]["ce_unfold"]] * 3
    c1.plot(range(3), a2v, marker="x", color="#2a8f4a", lw=0, ms=10, label="A2 cell-off（UNFOLD 卸载）")
    c1.set_xticks(range(3)); c1.set_xticklabels(dev)
    c1.set_xlim(-0.3, 2.5)
    c1.set_ylim(6.8, 9.3)
    c1.set_ylabel("评估交叉熵 CE ［nats/token］（点图·纵轴非自 0 起）")
    c1.set_title("① 各态评估 CE（3 个 dev 集·S=30 终态）\n20 seed 逐位相同→误差棒＝0（读数事实·D10）；卸载态与基线逐位同值（A2 构造等价）", loc="left")
    c1.legend(loc="upper left", fontsize=7.6); c1.grid(axis="y", color="#eeeeee")

    js_items = [("cell-on vs off（A1）\n正式环 20/20 同值", per_seed[0]["js_on_off"], C_TRUE),
                ("sham-on vs off（A8）\n正式环 20/20 同值", per_seed[0]["js_sham_on_off"], C_SHAM),
                ("冒烟档 G2 vs base\n（队152·n=1）", smoke["G2"]["eval0_js_vs_base"], C_SMOKE),
                ("A2 UNFOLD vs base\n（构造等价）", per_seed[0]["A2"]["js_unfold_vs_base"], "#2a8f4a")]
    ys = np.arange(len(js_items))[::-1]
    c2.hlines(ys, 0, [v for _, v, _ in js_items], color=[c for _, _, c in js_items], lw=2.0)
    c2.scatter([v for _, v, _ in js_items], ys, s=55, color=[c for _, _, c in js_items], zorder=3)
    for y, (lab, v, _) in zip(ys, js_items):
        c2.text(v + 0.0004, y, f"{v:.6f}", va="center", fontsize=8.2)
    c2.set_yticks(ys); c2.set_yticklabels([l for l, _, _ in js_items], fontsize=8.0)
    c2.set_xlim(0, 0.0275); c2.set_ylim(-0.7, len(js_items) - 0.3)
    c2.set_xlabel("末位分布 JS(p‖q) ［nats］（线性轴·自 0 起）")
    c2.set_title("①-b on/off 行为面代理读数（末位 softmax 分布 JS）\n冒烟档 CELL-NULL 同态重复读噪声带＝0.0（简并·无噪声底支撑〔队163 H3〕）", loc="left")
    c2.grid(axis="x", color="#eeeeee")
    fig.suptitle(f"图4  消融：充分臂卸载与 on/off 行为面代理读数（正式环·{STATE_TAG}）\n仅 on/off 差异不构成「细胞分工产生差异」的归因〔预注册 §2.4 归因边界〕", fontsize=12, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig4_onoff_proxy")

    # ================= 图5：自然语言使用测试（NL-A/B/C）——显著占位 =================
    nl_file = RD / "nl_readings.json"
    if nl_file.exists():
        print(f"[FAIL-LOUD] {nl_file} 在位但 NL 绘图分支未实现→需按实际 schema 更新本脚本后重跑（0 出占位图）", file=sys.stderr)
        sys.exit(3)
    fig = plt.figure(figsize=(12.2, 6.2))
    ax = fig.add_axes([0.06, 0.09, 0.90, 0.80])
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True); sp.set_color("#b03a3a"); sp.set_linewidth(1.4)
    ax.axhspan(0, 1, xmin=0, xmax=1, facecolor="#fbf1f1", hatch="////", edgecolor="#e3bcbc", lw=0, transform=ax.transAxes)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.text(0.5, 0.90, "图5  自然语言使用测试图表（NL-A / NL-B / NL-C）", ha="center", fontsize=15, fontweight="bold", color="#7a1f1f", transform=ax.transAxes)
    ax.text(0.5, 0.80, "未产出读数·本图为显著占位图（0 编造·0 手填）", ha="center", fontsize=12.5, color="#7a1f1f", transform=ax.transAxes)
    lines = [
        "现态（数据源＝experiments/PR_CELL正式环读数_鲍勃_20261220/work_cell164/readings/）：",
        "  · 预注册出口件 nl_readings.json 缺位（队164 K1 §四 D5）；NL-A／NL-B／NL-C 三臂未跑（队164 K1 §四 D6；A5 段崩溃后 PART2 同错再崩）。",
        "  · 正式环读数整体＝「过程登记态·有效性未定谳」（队164收口 轮主控定谳〔A.45〕）；正式环重编＝条件承录（机1 重开有卡）。",
        "",
        "预注册设计（队163 预注册件 §2.3/§2.4·先钉后跑·本图仅转述标题·0 预填结果）：",
        "  · NL-A 四态：固定探针集（N=50·中英各 25）× base／sham／cell-on／cell-off 前向；主终点＝逐探针 ΔNLL（teacher-forced·float64）。",
        "  · NL-B 提示行对照：cell-on 态下 提示行 on／长度与分词匹配的无关提示／打乱提示／off 四条件。",
        "  · NL-C 机制干预：逐束 ablate／交换绑定／clamp-rescue。",
        "  · 判读口径：等价界 |mean ΔNLL|＜0.01 nat 且 输出改变率 95%CI 上界＜5% → TOST 等价成立方可写「无行为足迹」；p＞0.05 不等于无足迹。",
        "",
        "补位径：nl_readings.json 落盘后，由同目录图源脚本 make_figs167.py 更新 NL 绘图分支重跑填充（脚本现对该件在位即 fail-loud 提示）。",
    ]
    ax.text(0.04, 0.70, "\n".join(lines), va="top", fontsize=9.6, color="#3a2a2a", transform=ax.transAxes, linespacing=1.55)
    footer(fig)
    save(fig, "fig5_nl_usage_placeholder")
    print("DONE", OUT_DIR)


if __name__ == "__main__":
    main()
