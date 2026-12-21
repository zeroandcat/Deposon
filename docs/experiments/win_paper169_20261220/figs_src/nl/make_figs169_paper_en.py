#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队184 图5 NL 族读数入图重制＋补位图（fig1 升级版候选）·图源脚本（鲍勃-实验分析师·2026-12-20）

用法：python3 make_figs184.py      # 读在档读数件 → 输出 figures/*.png|pdf ＋ data_provenance.json ＋ 数据溯源表.md
口径：
  - 0 手改数据：全部数值由本脚本自读数件现算；入口处 sha256 门（指纹不符即 fail-loud 退出·0 出图）。
  - 读数源＝experiments/PR_CELL正式环读数_鲍勃_20261220_r2/（队182 正式环 r2·队182 验收轮主控定谳＝读数原样采认）。
  - NL 族读数＝单状态 seed（states_seed=20261219）× 50 探针（中英各 25·5 子组×5）——非 n=20 逐 seed（runner L561 直证）。
  - 逐点＝逐探针（N=50）＋均值±95%CI（t 分布）；A5/A6/A7/A9＝点估计（无 n=20 CI）·与 n=20 臂分形标记。
  - 读数态照实标注·0 解释性断语（效应归因/判死线解释归主控验收位〔A.45〕与论文线）；0 自称 SOTA〔A.36〕；涉 memory 词面一律 habit〔A.23〕。
  - 本脚本 0 触旧图表包 experiments/图表_消融与NL测试_鲍勃_20261220/（队167 件在档·append-only）。
"""
import hashlib
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402
from scipy import stats  # noqa: E402

ROOT = Path("/home/z/my-project")
RD = ROOT / "experiments" / "PR_CELL正式环读数_鲍勃_20261220_r2"
HERE = Path(__file__).resolve().parent
OUT_DIR = Path("/home/z/my-project/agents/6af678a0a4cfe601fbc337d2/win_paper169_20261220/paper/figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------- 入口指纹门（读数域 r2 在册值·队182 K1/MANIFEST `f7f52c991a913b20`·全 sha256 落盘见 data_provenance.json） ----------
PIN = {
    RD / "readings" / "nl_readings.json": "2ca2ee0ecbcee305",
    RD / "readings" / "nl_greedy_outputs.json": "ac5e201fc1c4cf1c",
    RD / "readings" / "stats.json": "fe727919a818ac9c",
    RD / "readings" / "numerics_tau.json": "de638b4f09875b87",
    RD / "readings" / "readings_D.csv": "4950215dd97e3faa",
    RD / "readings" / "per_seed.json": "c70fd99961d483d8",
    RD / "readings" / "perm_dist_seed0.json": "7488db2fcfa1987e",
    RD / "prereg" / "nl_probes.json": "57dcbbae9c5889fb",
    RD / "prereg" / "prompt_lines.json": "d67f11cf62235c5e",
    RD / "run_pr_cell181.py": "9ce184aac272c0d8",
}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def gate() -> dict:
    prov, bad = {}, []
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


# ---------- 样式（沿队167 采认图式） ----------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["WenQuanYi Zen Hei", "DejaVu Sans"], "axes.unicode_minus": False,
    "font.size": 9.5, "axes.titlesize": 10.2, "axes.labelsize": 9.5, "legend.fontsize": 8.2,
    "figure.dpi": 130, "savefig.dpi": 200, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42,
})
GREY = "#8a8a8a"
C_ON = "#1f5fbf"
C_SHAM = "#d9822b"
C_PSEUDO = "#b03a9a"
C_PT = "#c0392b"
STATE_TAG = "Formal-ring readings (attempt 1, 0 re-runs); pre-registered SURVIVE exit. Readings as registered; this figure carries no interpretation."
FOOT = ("Deposon · PR-CELL formal-ring readings (run_id 2026-12-20T17:35:38-2389; n=20 probe vectors for the D arms only; NL family = single trained state x 50 probes) · readings unmodified · "
        "figure script make_figs169_paper_en.py (sha256-gated inputs) · 2026-12-20")
SAVE_KW = dict(metadata={"CreationDate": None, "ModDate": None})


def sci(x, _pos=None):
    return "0" if x == 0 else f"{x:.0e}".replace("e-0", "e-").replace("e+0", "e+")


def save(fig, name):
    fig.savefig(OUT_DIR / f"{name}.png", **SAVE_KW)
    fig.savefig(OUT_DIR / f"{name}.pdf", **SAVE_KW)
    plt.close(fig)
    print("saved", name)


def footer(fig):
    try:
        fig.get_layout_engine().set(rect=(0, 0.045, 1, 0.955))
    except Exception:
        pass
    fig.text(0.01, 0.004, FOOT, fontsize=6.6, color=GREY, ha="left", va="bottom")


def ci95(x):
    x = np.asarray(x, dtype=float)
    n = len(x)
    m, s = x.mean(), x.std(ddof=1)
    return m, s, stats.t.ppf(0.975, n - 1) * s / np.sqrt(n), n


def ci90(x):
    x = np.asarray(x, dtype=float)
    m, s = x.mean(), x.std(ddof=1)
    h = stats.t.ppf(0.95, len(x) - 1) * s / np.sqrt(len(x))
    return m - h, m + h


def lines_of(text: str, needle: str):
    """needle 所在行号列表（1 起）"""
    return [i + 1 for i, l in enumerate(text.splitlines()) if needle in l]


def json_obj_span(text: str, key_line: int):
    """key_line＝条目 id 行；条目自其上一行 '{' 起·至同缩进收尾 '}' 行止（含）→ 本条目行区间 [start, end]"""
    ls = text.splitlines()
    assert ls[key_line - 2].strip() == "{", "探针条目起始花括号行不符（fail-loud）"
    start = key_line - 1
    indent = len(ls[start - 1]) - len(ls[start - 1].lstrip())
    for j in range(key_line, len(ls)):
        l = ls[j]
        if l.strip() and (len(l) - len(l.lstrip())) <= indent and (l.strip().startswith('"') or l.strip()[0] in "]}"):
            assert l.strip().startswith("}"), "探针条目未正常收尾（fail-loud）"
            return start, j
    return start, len(ls)


def key_line(text: str, key: str):
    r = lines_of(text, f'"{key}"')
    assert r, f"stats/tau 件内未找到键 {key}（fail-loud）"
    return r[0]


def main():
    prov = gate()
    nl_t = open(RD / "readings" / "nl_readings.json", encoding="utf-8").read()
    nl = json.loads(nl_t)
    st = json.load(open(RD / "readings" / "stats.json", encoding="utf-8"))
    tau = json.load(open(RD / "readings" / "numerics_tau.json", encoding="utf-8"))
    gen = json.load(open(RD / "readings" / "nl_greedy_outputs.json", encoding="utf-8"))
    prb = json.load(open(RD / "prereg" / "nl_probes.json", encoding="utf-8"))
    rD = pd.read_csv(RD / "readings" / "readings_D.csv", float_precision="round_trip")
    per_seed = json.load(open(RD / "readings" / "per_seed.json", encoding="utf-8"))
    pd0 = json.load(open(RD / "readings" / "perm_dist_seed0.json", encoding="utf-8"))
    P = nl["probes"]
    N = len(P)
    assert N == prb["N"] == 50, f"NL 探针数 {N} ≠ 预注册 50（fail-loud）"
    assert [p["id"] for p in P] == [q["id"] for q in prb["probes"]], "探针顺序与预注册件不一致（fail-loud）"
    assert nl["states_seed"] == per_seed[0]["seed"], "states_seed ≠ SEEDS[0]（fail-loud）"
    seeds = [r["seed"] for r in per_seed]
    assert len(seeds) == 20
    for arm, key in (("A1", "D_true"), ("A8_sham", "D_sham"), ("A4_pseudo", "D_pseudo"), ("A1_S100", "D_true_S100"), ("A8_S100", "D_sham_S100")):
        a = rD[rD.arm == arm].sort_values("seed")["D_float64"].to_numpy()
        assert np.array_equal(a, np.array([r[key] for r in per_seed], dtype=float)), f"readings_D.csv↔per_seed.json 不一致：{arm}（fail-loud）"
    d_on = np.array([p["dnll_on_off"] for p in P])
    d_sh = np.array([p["dnll_sham_off"] for p in P])
    # 本席现算 ↔ runner 登记值（stats.json）一致性核
    assert abs(d_on.mean() - st["NL_A"]["mean_dnll"]) < 1e-12, "NL-A 均值复算不符（fail-loud）"
    lo90, hi90 = ci90(d_on)
    assert abs(lo90 - st["NL_A"]["ci90_dnll"][0]) < 1e-9 and abs(hi90 - st["NL_A"]["ci90_dnll"][1]) < 1e-9, "NL-A 90%CI 复算不符（fail-loud）"
    _, _, h95, _ = ci95(d_on)
    assert abs(d_on.mean() - h95 - st["NL_A"]["ci95_dnll"][0]) < 1e-9, "NL-A 95%CI 复算不符（fail-loud）"
    base_eq_off = all(p["nll_base"] == p["nll_cell_off"] for p in P)
    assert base_eq_off == st["NL_A"]["base_eq_celloff_outputs"], "base≡cell-off 登记不符（fail-loud）"
    groups = ["cell_pos", "cell_neg", "para", "cross", "heldout"]
    gmean = {g: float(np.mean([p["dnll_on_off"] for p in P if p["group"] == g])) for g in groups}
    for g in groups:
        assert abs(gmean[g] - st["NL_A"]["subgroup_mean_dnll"][g]) < 1e-12, f"子组均值复算不符 {g}（fail-loud）"
    pls = ["PL_ON", "PL_IRR", "PL_SHUF"]
    bmean = {k: float(np.mean([p["nll_on_" + k] - p["nll_off_" + k] for p in P])) for k in pls}
    for k in pls:
        assert abs(bmean[k] - st["NL_A"]["NLB_mean_dnll_on_minus_off"][k]) < 1e-12, f"NL-B 均值复算不符 {k}（fail-loud）"
    nlc_keys = ["cell_on", "ablate1", "ablate2", "swap", "clamp"]
    for k in nlc_keys:
        assert abs(np.mean([p["nll_" + k] for p in P]) - st["NL_A"]["NLC_mean_nll"][k]) < 1e-12, f"NL-C 均值复算不符 {k}（fail-loud）"
    pairs = {"on_vs_off": ("cell_on", "cell_off"), "sham_vs_off": ("sham", "cell_off"), "off_vs_base": ("cell_off", "base")}
    chg = {k: sum(a != b for a, b in zip(gen[x], gen[y])) / float(N) for k, (x, y) in pairs.items()}
    assert chg == nl["greedy_change_rate"], "贪心改变率复算不符（fail-loud）"
    for k, v in nl["greedy_outputs_sha16"].items():
        assert hashlib.sha256("\n".join(gen[k]).encode()).hexdigest()[:16] == v, f"贪心输出摘要不符 {k}（fail-loud）"

    # ================= 图5 重制：NL-A/B/C =================
    rng = np.random.default_rng(184)
    fig = plt.figure(figsize=(17.2, 9.8), constrained_layout=True)
    gs = fig.add_gridspec(2, 3, height_ratios=[1.0, 1.0])
    a = fig.add_subplot(gs[0, 0:2])
    e = fig.add_subplot(gs[0, 2])
    b = fig.add_subplot(gs[1, 0])
    c = fig.add_subplot(gs[1, 1])
    d = fig.add_subplot(gs[1, 2])

    # (a) NL-A 四态 ΔNLL
    eqb = st["NL_A"]["equiv_bound_nat"]
    a.axvspan(-eqb, eqb, color="#d9d9d9", lw=0, label=f"pre-registered TOST equivalence bound ±{eqb:g} nat (a non-significant p is not 'no footprint'; on a linear axis the bound sits on the 0 line)")
    a.axvline(0, color="black", lw=0.9)
    for y, v, col, lab in ((1.0, d_on, C_ON, "cell-on - cell-off (A1 mount)"), (0.0, d_sh, C_SHAM, "sham-on - cell-off (A8 sham mount)")):
        a.scatter(v, y + rng.uniform(-0.17, 0.17, N), s=15, color=col, alpha=0.6, lw=0, zorder=3)
        m, s, h, n = ci95(v)
        a.errorbar([m], [y], xerr=[[h], [h]], fmt="D", color="black", ms=6, capsize=4, lw=1.5, zorder=5)
        lo, hi = ci90(v)
        a.text(0.99, y + 0.34, f"mean {m:.3f}; 95% CI [{m - h:.3f}, {m + h:.3f}]; 90% CI [{lo:.3f}, {hi:.3f}] nat; per-probe n={n}", fontsize=7.4, color="#333333", ha="right", transform=a.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.5))
    a.set_yticks([1.0, 0.0]); a.set_yticklabels(["cell-on - cell-off", "sham-on - cell-off"])
    a.set_ylim(-0.7, 1.75); a.set_xlim(-0.5, 2.3)
    a.set_xlabel("ΔNLL = NLL(mounted state) - NLL(unmounted state) [nat per probe; teacher-forced; per-probe values] (linear axis; clipped at 0)")
    a.set_title(f"(a) NL-A four-state forward pass: per-probe ΔNLL (dots = 50 probes; diamond = mean ± 95% CI)\nbase and cell-off NLL bit-identical on 50/50 probes = base_eq_celloff_outputs {st['NL_A']['base_eq_celloff_outputs']}; registered TOST equivalence = {st['NL_A']['tost_equiv_dnll']} (runner readout, verbatim)", loc="left")
    a.grid(axis="x", color="#eeeeee"); a.legend(loc="upper right", fontsize=7.3)

    # (b) 子组 × 语种
    x = np.arange(len(groups))
    for off_, lang, col, mk in ((-0.17, "en", "#7fa7d9", "o"), (0.17, "zh", "#8e44ad", "s")):
        ms, hs = [], []
        for gi, g in enumerate(groups):
            v = np.array([p["dnll_on_off"] for p in P if p["group"] == g and p["lang"] == lang])
            assert len(v) == 5
            m, _, h, _ = ci95(v); ms.append(m); hs.append(h)
            b.scatter(np.full(len(v), gi + off_) + rng.uniform(-0.03, 0.03, len(v)), v, s=11, color=col, alpha=0.45, lw=0, zorder=3)
        b.errorbar(x + off_, ms, yerr=hs, fmt=mk, color=col, ms=6, capsize=3, lw=1.3, label=f"{lang} (n=5 per cell; mean ± 95% CI)", zorder=4)
    b.plot(x, [gmean[g] for g in groups], "D", color="black", ms=5.5, ls="none", label="subgroup mean over en+zh (n=10; registered in stats.json; recomputed, equal)", zorder=5)
    b.axhline(0, color="black", lw=0.8)
    b.set_xticks(x); b.set_xticklabels([f"{g}\n{gmean[g]:.3f}" for g in groups], fontsize=8.0)
    b.set_xlabel("probe subgroup (group field as registered; value under label = merged mean, nat)")
    b.set_ylabel("ΔNLL (cell-on - cell-off) [nat]")
    b.set_title("(b) NL-A by subgroup and language (single trained state x 50 probes; n=5 per cell; not n=20)", loc="left")
    b.legend(fontsize=7.0, loc="upper left"); b.grid(axis="y", color="#eeeeee")

    # (c) NL-B 提示行对照
    PL_L = {"PL_ON": "prompt line on (PL_ON)", "PL_IRR": "irrelevant prompt (PL_IRR; length- and token-matched)", "PL_SHUF": "shuffled prompt (PL_SHUF)"}
    tok = nl["pl_tokens"]
    for i, k in enumerate(pls):
        v = np.array([p["nll_on_" + k] - p["nll_off_" + k] for p in P])
        v2 = np.array([p["nll_off_" + k] - p["nll_cell_off"] for p in P])
        for y, arr, col, mk in ((i + 0.18, v, C_ON, "o"), (i - 0.18, v2, GREY, "s")):
            c.scatter(arr, y + rng.uniform(-0.05, 0.05, N), s=10, color=col, alpha=0.35, lw=0, zorder=3)
            m, _, h, _ = ci95(arr)
            c.errorbar([m], [y], xerr=[[h], [h]], fmt=mk, color=col, ms=6, capsize=3, lw=1.4, zorder=5)
            c.text(m, y + (0.36 if mk == "o" else -0.40), f"{m:.3f}±{h:.3f}", fontsize=7.0, ha="center", va="bottom" if mk == "o" else "top", color=col)
    c.axvline(0, color="black", lw=0.8)
    c.set_yticks(range(len(pls))); c.set_yticklabels([f"{PL_L[k]}\n{tok[k]} tokens" for k in pls], fontsize=8.0)
    c.set_ylim(-0.75, len(pls) - 0.25)
    c.set_xlabel("ΔNLL [nat per probe; mean ± 95% CI; n=50]")
    c.set_title(f"(c) NL-B prompt-line controls (cell-on state)\nPL_IRR_token_match={nl['PL_IRR_token_match']} (token counts on axis labels)", loc="left")
    c.plot([], [], "o", color=C_ON, label="(cell-on - cell-off) | same prompt line")
    c.plot([], [], "s", color=GREY, label="(cell-off + prompt line - cell-off without prompt line)")
    c.legend(fontsize=7.0, loc="lower right"); c.grid(axis="x", color="#eeeeee")

    # (d) NL-C 机制干预（相对 cell-on 态）
    NLC_L = {"cell_on": "cell-on (reference)", "ablate1": "ablate bundle 1\n(top rows 0-3 of the last layer zeroed)", "ablate2": "ablate bundle 2\n(rows 4-7 zeroed)", "swap": "swap bindings\n(row sets of the two bundles exchanged)", "clamp": "clamp-rescue\n(both bundles replaced by fixed steps)"}
    for i, k in enumerate(nlc_keys):
        raw = np.array([p["nll_" + k] for p in P])
        v = raw - np.array([p["nll_cell_on"] for p in P])
        col = GREY if k == "cell_on" else C_ON
        d.scatter(v, i + rng.uniform(-0.08, 0.08, N), s=11, color=col, alpha=0.45, lw=0, zorder=3)
        m, _, h, _ = ci95(v)
        d.errorbar([m], [i], xerr=[[h], [h]], fmt="D", color="black", ms=5.5, capsize=3, lw=1.3, zorder=5)
        d.text(0.98, i + 0.34, f"mean NLL {raw.mean():.4f}; rel. {m:+.4f} ± {h:.4f}", fontsize=7.0, ha="right", transform=d.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.2))
    d.axvline(0, color="black", lw=0.8)
    d.set_yticks(range(len(nlc_keys))); d.set_yticklabels([NLC_L[k] for k in nlc_keys], fontsize=7.8)
    d.set_ylim(-0.6, len(nlc_keys) - 0.2); d.set_xlim(-0.6, 0.9)
    d.set_xlabel("ΔNLL = NLL(intervened) - NLL(cell-on) [nat/probe; diamond = mean ± 95% CI; n=50]", fontsize=8.2)
    d.set_title("(d) NL-C interventions on the cell-on state (registered)", loc="left")
    d.grid(axis="x", color="#eeeeee")

    # (e) 贪心输出改变率
    ks = list(pairs)
    vals = [chg[k] for k in ks]
    nn = len(gen["base"])
    cnts, lo, hi = [], [], []
    for k in ks:
        x_, y_ = gen[pairs[k][0]], gen[pairs[k][1]]
        assert len(x_) == len(y_) == nn == 50
        c_ = sum(p != q for p, q in zip(x_, y_))
        cnts.append(c_)
        lo.append(0.0 if c_ == 0 else float(stats.beta.ppf(0.025, c_, nn - c_ + 1)))
        hi.append(float(stats.beta.ppf(0.975, c_ + 1, nn - c_)))
    cols = [C_ON, C_SHAM, GREY]
    e.bar(range(3), vals, color=cols, width=0.6, zorder=3)
    e.errorbar(range(3), vals, yerr=[[v - l for v, l in zip(vals, lo)], [h - v for v, h in zip(vals, hi)]], fmt="none", ecolor="black", capsize=4, lw=1.2, zorder=4)
    for i, (v, c_) in enumerate(zip(vals, cnts)):
        e.text(i, v + 0.07, f"{v:.2f} ({c_}/{nn})\nCP 95% CI [{lo[i]:.3f}, {hi[i]:.3f}]", ha="center", fontsize=7.2)
    e.axhline(0.05, color="#c0392b", ls="--", lw=1.0, label=f"pre-registered 5% line (95% CI upper bound of the change rate < 5%; registered on_vs_off bound = {st['NL_A']['change_rate_ci95_upper']:.4f})")
    e.set_xticks(range(3)); e.set_xticklabels(ks, fontsize=8.0)
    e.set_ylim(0, 1.3); e.set_ylabel("greedy output change rate (unequal strings / 50)")
    e.set_title("(e) greedy output change rate (32 new tokens, greedy)\nbars = Clopper-Pearson 95% CI (n=50; computed here, not registered)", loc="left", fontsize=8.0)
    e.legend(fontsize=6.9, loc="upper right"); e.grid(axis="y", color="#eeeeee", zorder=0)

    fig.suptitle(f"Natural-language usage readings (NL-A four states / NL-B prompt-line controls / NL-C interventions / greedy change rate)\n{STATE_TAG}", fontsize=12, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig_nl_usage_formal_ring")

    # ================= 补位图：fig1 升级版候选（A5/A6/A7/A9 点估计并入·tau_num 实测带） =================
    fig, (f1, f2) = plt.subplots(1, 2, figsize=(16.6, 7.0), gridspec_kw={"width_ratios": [1.6, 1]}, constrained_layout=True)
    ULP = 2.0 ** -23
    tn = tau["tau"]["tau_num"]
    q_D = np.quantile(pd0["D_perm_seed0"], [0.025, 0.975])
    arms = [("A1 mount (true bundles) · S=30 · n=20", "D_true", C_TRUE_ := C_ON), ("A8 sham mount · S=30 · n=20", "D_sham", C_SHAM),
            ("A1 · S=100 extension · n=20", "D_true_S100", C_ON), ("A8 · S=100 extension · n=20", "D_sham_S100", C_SHAM), ("A4 pseudo-bundle control · n=20", "D_pseudo", C_PSEUDO)]
    pts = [("A5 empty-bundle control · R=0 (logits bit-identical) · point estimate", [tau["A5"]["R"]], "#444444"),
           ("A6 same-configuration repeat · two runs · point estimates", [r["D"] for r in tau["A6"]["repeats"]], "#2a8f4a"),
           ("A7 additive twin · torch/numpy fp64 · point estimates", [tau["A7"]["D_twin_torch_fp64"], tau["A7"]["D_twin_numpy_fp64"]], "#16a085"),
           ("A9 additive arm, kappa=0 · point estimate", [tau["A9"]["D_add"]], "#8e44ad"),
           ("A9 injected arm, kappa*=0.1 (positive control) · point estimate", [tau["A9"]["D_int"]], C_PT)]
    y = 0
    yticks, ylabs = [], []
    for lab, key, col in arms:
        v = np.array([r[key] for r in per_seed], dtype=float)
        f1.scatter(v, y + rng.uniform(-0.16, 0.16, len(v)), s=13, color=col, alpha=0.55, lw=0, zorder=3)
        m, s, h, _ = ci95(v)
        f1.errorbar([m], [y], xerr=[[h], [h]], fmt="D", color="black", ms=5.5, capsize=4, lw=1.4, zorder=5)
        f1.text(0.99, y + 0.31, f"mean {m:.2e}; 95% CI ±{h:.1e}; sd {s:.1e}", fontsize=7.2, color="#333333", ha="right", transform=f1.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.2))
        yticks.append(y); ylabs.append(lab); y -= 1
    f1.axhline(y + 0.5, color="#999999", lw=0.8, ls=":")
    for lab, vals, col in pts:
        f1.scatter(vals, [y] * len(vals), marker="*", s=110, color=col, lw=0.5, edgecolor="black", zorder=6)
        for v in vals:
            f1.annotate(f"{v:.2e}", (v, y), textcoords="offset points", xytext=(8, -9), fontsize=7.2, color=col)
        yticks.append(y); ylabs.append(lab); y -= 1
    f1.axvspan(-tn, tn, color="#fde2c4", alpha=0.75, lw=0, label=f"measured tau_num band ±{tn:.2e} (numerics_tau.json; max of the A6 two-run / A7 twin point set, not a 95% quantile; as registered)")
    f1.axvspan(-ULP, ULP, color="#d9d9d9", alpha=0.9, lw=0, label=f"float32 ulp at 1.0 band ±{ULP:.2e}")
    f1.axvline(q_D[0], color="#2a8f4a", ls="--", lw=0.9, label=f"seed-0 permutation null 95% interval [{q_D[0]:.1e}, {q_D[1]:.1e}] (R=1999)")
    f1.axvline(q_D[1], color="#2a8f4a", ls="--", lw=0.9)
    f1.axvline(10 * tn, color=C_PT, ls=":", lw=1.0, label=f"A9 gate 10·tau_num = {10 * tn:.2e} (gate_mult=10, pre-registered)")
    f1.axvline(0, color="black", lw=0.9)
    f1.set_xscale("symlog", linthresh=1e-8, linscale=0.9)
    f1.set_xlim(-8e-4, 8e-4)
    f1.set_xticks([-4e-4, -1e-4, -1e-5, -1e-6, 0, 1e-6, 1e-5, 1e-4, 4e-4]); f1.xaxis.set_major_formatter(FuncFormatter(sci))
    f1.grid(axis="x", color="#e6e6e6", lw=0.6)
    f1.set_yticks(yticks); f1.set_yticklabels(ylabs, fontsize=8.0)
    f1.set_ylim(y - 0.6, 0.75)
    f1.set_xlabel("non-additivity difference D = JS(joint) - Σ JS(single rows) [nats; float64 recomputation] (symlog axis, linear threshold 1e-08; clipped at 0)")
    f1.set_title(f"(a) Ablation arms: D readings for n=20 arms (dots = per-probe; diamond = mean ± 95% CI) + A5/A6/A7/A9 point estimates (stars)\nA9 registered detected={tau['tau']['A9_detected']} (D_int >= 10·tau_num and |D_add| <= tau_num; runner readout)", loc="left")
    f1.legend(loc="lower right", fontsize=7.0, framealpha=0.95)

    lad = tau["A9"]["ladder_D登记面"]
    kp = [float(k) for k, _ in lad]; dv = [v for _, v in lad]
    f2.loglog(kp, dv, "o-", color=C_PT, ms=6, lw=1.2, label="A9 injected arm D(kappa), registered")
    f2.axhline(tn, color="#d9822b", ls="--", lw=1.0, label=f"tau_num = {tn:.2e}")
    f2.axhline(10 * tn, color=C_PT, ls=":", lw=1.0, label=f"gate 10·tau_num = {10 * tn:.2e}")
    f2.scatter([1e-1], [tau["A9"]["D_int"]], marker="*", s=110, color=C_PT, edgecolor="black", lw=0.5, zorder=5)
    f2.annotate(f"kappa*=0.1: {tau['A9']['D_int']:.2e}", (1e-1, tau["A9"]["D_int"]), textcoords="offset points", xytext=(-10, 10), ha="right", fontsize=7.5)
    f2.set_xlabel("injection strength kappa (log axis)"); f2.set_ylabel("D [nats] (log axis)")
    f2.set_title("(b) A9 positive-control ladder (registered; numerics_tau.json ladder)", loc="left")
    f2.legend(fontsize=7.3); f2.grid(which="both", color="#eeeeee", lw=0.5)
    f2.xaxis.set_major_formatter(FuncFormatter(sci)); f2.yaxis.set_major_formatter(FuncFormatter(sci))
    fig.suptitle(f"PR-CELL ablation: D readings of all arms (formal ring, complete readings domain) with the measured tau_num band\n{STATE_TAG} · source = complete formal-ring readings; the partial first-run readings are not merged", fontsize=11.5, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig_ablation_D_arms_formal_ring")

    # ================= 数据溯源表（逐点→读数件行号）＋ data_provenance.json =================
    st_t = open(RD / "readings" / "stats.json", encoding="utf-8").read()
    tau_t = open(RD / "readings" / "numerics_tau.json", encoding="utf-8").read()
    rD_t = open(RD / "readings" / "readings_D.csv", encoding="utf-8").read().splitlines()
    L = []
    for p in P:
        s_, e_ = json_obj_span(nl_t, lines_of(nl_t, f'"id": "{p["id"]}"')[0])
        rng_ = f"L{s_}–L{e_}"
        L.append(("图5(a)", "ΔNLL cell-on-cell-off", p["id"], "nl_readings.json", rng_, repr(p["dnll_on_off"])))
        L.append(("图5(a)", "ΔNLL sham-cell-off", p["id"], "nl_readings.json", rng_, repr(p["dnll_sham_off"])))
        L.append(("图5(b)", "子组×语种 ΔNLL", f"{p['id']} [{p['lang']}/{p['group']}]", "nl_readings.json", rng_, repr(p["dnll_on_off"])))
        for k in pls:
            L.append(("图5(c)", f"NL-B {k}：on-off（同提示行）", p["id"], "nl_readings.json", rng_, repr(p["nll_on_" + k] - p["nll_off_" + k])))
            L.append(("图5(c)", f"NL-B {k}：off＋提示行-off 无提示行", p["id"], "nl_readings.json", rng_, repr(p["nll_off_" + k] - p["nll_cell_off"])))
        for k in nlc_keys:
            L.append(("图5(d)", f"NL-C {k} 相对 cell-on", p["id"], "nl_readings.json", rng_, repr(p["nll_" + k] - p["nll_cell_on"])))
    L.append(("图5(e)", "贪心改变率（runner 登记值·本席自 nl_greedy_outputs.json 复算逐位合）", "greedy_change_rate", "nl_readings.json", f"L{lines_of(nl_t, '\"greedy_change_rate\"')[0]}–L{lines_of(nl_t, '\"greedy_outputs_sha16\"')[0] - 1}", json.dumps(chg)))
    for k in ks:
        L.append(("图5(e)", "贪心改变率不等计数", f"{pairs[k][0]} vs {pairs[k][1]}", "nl_greedy_outputs.json", "全文（4 列表×50 条）", f"{cnts[ks.index(k)]}/50"))
    for key, fig_, lab in (("mean_dnll", "图5(a)", "NL-A 均值"), ("ci90_dnll", "图5(a)", "NL-A 90%CI"), ("ci95_dnll", "图5(a)", "NL-A 95%CI"), ("equiv_bound_nat", "图5(a)", "等价界"), ("tost_equiv_dnll", "图5(a)", "TOST 登记值"), ("change_rate_ci95_upper", "图5(e)", "改变率 CI 上界")):
        L.append((fig_, "stats.json 登记值（本席复算合）", lab, "stats.json", f"L{key_line(st_t, key)}", json.dumps(st["NL_A"][key])))
    for g in groups:
        L.append(("图5(b)", "子组合并均值登记值（复算合）", g, "stats.json", f"L{key_line(st_t, g)}", repr(st["NL_A"]["subgroup_mean_dnll"][g])))
    for g in ("en", "zh"):
        L.append(("图5(b)", "语种均值登记值（复算合·图内未单列·仅溯源）", g, "stats.json", f"L{key_line(st_t, g)}", repr(st["NL_A"]["lang_mean_dnll"][g])))
    for k in pls:
        L.append(("图5(c)", "NL-B 均值登记值（复算合）", k, "stats.json", f"L{key_line(st_t, k)}", repr(st["NL_A"]["NLB_mean_dnll_on_minus_off"][k])))
    for k in nlc_keys:
        L.append(("图5(d)", "NL-C 原始均值登记值（复算合）", k, "stats.json", f"L{key_line(st_t, k)}", repr(st["NL_A"]["NLC_mean_nll"][k])))
    for arm_key, lab in (("A1", "A1 挂载"), ("A8_sham", "A8 sham"), ("A4_pseudo", "A4 伪束"), ("A1_S100", "A1 S100"), ("A8_S100", "A8 S100")):
        rows_ = [i + 2 for i, l in enumerate(rD_t[1:]) if l.split(",")[0] == arm_key]
        assert len(rows_) == 20
        L.append(("图1-b(a)", f"{lab}·n=20 逐 seed", "seed×20", "readings_D.csv", f"L{rows_[0]}–L{rows_[-1]}（行集 20）", "D_float64 列原值·↔per_seed.json 逐位核合"))
    for key, lab, fig_ in (("A5", "A5 空束 R", "图1-b(a)"), ("A6", "A6 两跑 D", "图1-b(a)"), ("A7", "A7 孪生 D", "图1-b(a)"), ("A9", "A9 D_add/D_int/ladder", "图1-b(a)(b)")):
        L.append((fig_, f"{lab}·点估计", key, "numerics_tau.json", f"L{key_line(tau_t, key)} 起", ""))
    L.append(("图1-b(a)(b)", "tau_num／门限 10·tau_num", "tau.tau_num", "numerics_tau.json", f"L{key_line(tau_t, 'tau_num')}", repr(tn)))
    L.append(("图1-b(a)", "seed0 置换零分布 95% 区间", "D_perm_seed0 R=1999", "perm_dist_seed0.json", "全文", f"[{q_D[0]!r}, {q_D[1]!r}]"))
    with open(HERE / "数据溯源表.md", "w", encoding="utf-8") as f:
        f.write("# 数据溯源表（队184·图5 重制＋图1-b 补位图·逐点→读数件行号）\n\n")
        f.write(f"- 读数域＝`experiments/PR_CELL正式环读数_鲍勃_20261220_r2/`（MANIFEST `f7f52c991a913b20`·29/29 OK）·行号＝1 起·件内物理行\n- NL 族逐探针条目行区间＝`\"id\"` 行至下一条目/收尾行前（区间内含该探针全部字段）\n- 图5(c) 灰系与图5(d) 相对值、图5(e) Clopper–Pearson CI＝本席脚本现算派生量（源值同区间·0 手填）\n- 共 {len(L)} 行\n\n")
        f.write("| 图 | 量 | 点/条目 | 读数件 | 行号 | 值 |\n|---|---|---|---|---|---|\n")
        for r in L:
            f.write("| " + " | ".join(str(v) for v in r) + " |\n")
    json.dump({"inputs": prov,
               "NL": {"N": N, "states_seed": nl["states_seed"], "pl_tokens": tok, "PL_IRR_token_match": nl["PL_IRR_token_match"], "base_eq_celloff_bitwise_50": base_eq_off,
                      "dnll_on_off": {"mean": float(d_on.mean()), "ci90": [float(lo90), float(hi90)], "ci95": [float(d_on.mean() - h95), float(d_on.mean() + h95)], "neg_count": int((d_on < 0).sum()), "min": float(d_on.min()), "max": float(d_on.max())},
                      "dnll_sham_off": {"mean": float(d_sh.mean())}, "subgroup_mean": gmean, "NLB_mean": bmean,
                      "NLC_mean_raw_nll": {k: float(np.mean([p["nll_" + k] for p in P])) for k in nlc_keys},
                      "greedy_change_rate": chg, "greedy_change_counts": dict(zip(ks, cnts)), "greedy_CP95": {k: [lo[i], hi[i]] for i, k in enumerate(ks)}},
               "D_arms_r2": {k: {"mean": float(np.mean([r[k] for r in per_seed])), "ci95_half": float(ci95([r[k] for r in per_seed])[2])} for k in ("D_true", "D_sham", "D_pseudo", "D_true_S100", "D_sham_S100")},
               "tau_num": tn, "A9": {k: tau["A9"][k] for k in ("D_int", "D_add", "detected")}, "perm_null_seed0_q": [float(q_D[0]), float(q_D[1])],
               "env": {"python": sys.version.split()[0], "numpy": np.__version__, "pandas": pd.__version__, "matplotlib": matplotlib.__version__, "scipy": __import__("scipy").__version__}},
              open(HERE / "data_provenance.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("saved 数据溯源表.md / data_provenance.json")
    print("DONE", OUT_DIR)


if __name__ == "__main__":
    main()
