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
OUT_DIR = HERE / "figures"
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
STATE_TAG = "正式环 r2 读数·预注册口径 SURVIVE（队182 验收轮主控定谳）·解释面归主控/论文线·本图 0 解释"
FOOT = ("Deposon · PR-CELL 正式环 r2 读数（队182·run_id 2026-12-20T17:35:38-2389·n=20 seed 仅 D 读数臂·NL 族＝单状态 seed×50 探针）·读数 0 改 0 编造 · "
        "图源脚本 make_figs184.py（同目录·入口 sha256 门）·队184 鲍勃-实验分析师 制图 2026-12-20")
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
    a.axvspan(-eqb, eqb, color="#d9d9d9", lw=0, label=f"预注册 TOST 等价界 ±{eqb:g} nat（p>0.05≠无足迹·预注册 §2.4·线性轴上近似于 0 线）")
    a.axvline(0, color="black", lw=0.9)
    for y, v, col, lab in ((1.0, d_on, C_ON, "cell-on - cell-off（A1 挂载）"), (0.0, d_sh, C_SHAM, "sham-on - cell-off（A8 假挂载）")):
        a.scatter(v, y + rng.uniform(-0.17, 0.17, N), s=15, color=col, alpha=0.6, lw=0, zorder=3)
        m, s, h, n = ci95(v)
        a.errorbar([m], [y], xerr=[[h], [h]], fmt="D", color="black", ms=6, capsize=4, lw=1.5, zorder=5)
        lo, hi = ci90(v)
        a.text(0.99, y + 0.34, f"均值 {m:.3f}·95%CI [{m - h:.3f}, {m + h:.3f}]·90%CI [{lo:.3f}, {hi:.3f}] nat·逐探针 n={n}", fontsize=7.4, color="#333333", ha="right", transform=a.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.5))
    a.set_yticks([1.0, 0.0]); a.set_yticklabels(["cell-on - cell-off", "sham-on - cell-off"])
    a.set_ylim(-0.7, 1.75); a.set_xlim(-0.5, 2.3)
    a.set_xlabel("ΔNLL ＝ NLL(挂载态) - NLL(卸载态) ［nat/探针·teacher-forced·逐探针均值］（线性轴·0 截断）")
    a.set_title(f"(a) NL-A 四态前向：逐探针 ΔNLL（点＝50 探针·菱形＝均值±95%CI）\nbase 与 cell-off 的 NLL 50/50 探针逐位同值＝base_eq_celloff_outputs {st['NL_A']['base_eq_celloff_outputs']}·TOST 等价登记值＝{st['NL_A']['tost_equiv_dnll']}（runner 字面读出）", loc="left")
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
        b.errorbar(x + off_, ms, yerr=hs, fmt=mk, color=col, ms=6, capsize=3, lw=1.3, label=f"{lang}（每格 n=5·均值±95%CI）", zorder=4)
    b.plot(x, [gmean[g] for g in groups], "D", color="black", ms=5.5, ls="none", label="子组合并 en+zh 均值（n=10·stats.json 登记值·复算合）", zorder=5)
    b.axhline(0, color="black", lw=0.8)
    b.set_xticks(x); b.set_xticklabels([f"{g}\n{gmean[g]:.3f}" for g in groups], fontsize=8.0)
    b.set_xlabel("探针子组（group 字段原样·行下＝合并均值 nat）")
    b.set_ylabel("ΔNLL（cell-on - cell-off）［nat］")
    b.set_title("(b) NL-A 子组与语种分层（单状态 seed×50 探针·每格 n=5·非 n=20）", loc="left")
    b.legend(fontsize=7.0, loc="upper left"); b.grid(axis="y", color="#eeeeee")

    # (c) NL-B 提示行对照
    PL_L = {"PL_ON": "提示行 on（PL_ON）", "PL_IRR": "无关提示（PL_IRR·长度与分词匹配）", "PL_SHUF": "打乱提示（PL_SHUF）"}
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
    c.set_xlabel("ΔNLL ［nat/探针·均值±95%CI·n=50］")
    c.set_title(f"(c) NL-B 提示行对照（cell-on 态·三条件）\nPL_IRR_token_match={nl['PL_IRR_token_match']}（三条件 token 数登记见轴标）", loc="left")
    c.plot([], [], "o", color=C_ON, label="(cell-on - cell-off)｜同提示行")
    c.plot([], [], "s", color=GREY, label="(cell-off＋提示行 - cell-off 无提示行)")
    c.legend(fontsize=7.0, loc="lower right"); c.grid(axis="x", color="#eeeeee")

    # (d) NL-C 机制干预（相对 cell-on 态）
    NLC_L = {"cell_on": "cell-on（参照）", "ablate1": "消融束1\n（末层 top 行 0–3 置零）", "ablate2": "消融束2\n（行 4–7 置零）", "swap": "交换绑定\n（两束行互换）", "clamp": "clamp-rescue\n（两束以固定步替代）"}
    for i, k in enumerate(nlc_keys):
        raw = np.array([p["nll_" + k] for p in P])
        v = raw - np.array([p["nll_cell_on"] for p in P])
        col = GREY if k == "cell_on" else C_ON
        d.scatter(v, i + rng.uniform(-0.08, 0.08, N), s=11, color=col, alpha=0.45, lw=0, zorder=3)
        m, _, h, _ = ci95(v)
        d.errorbar([m], [i], xerr=[[h], [h]], fmt="D", color="black", ms=5.5, capsize=3, lw=1.3, zorder=5)
        d.text(0.98, i + 0.34, f"原始均值 NLL {raw.mean():.4f} nat·相对值 {m:+.4f}±{h:.4f}", fontsize=7.0, ha="right", transform=d.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.2))
    d.axvline(0, color="black", lw=0.8)
    d.set_yticks(range(len(nlc_keys))); d.set_yticklabels([NLC_L[k] for k in nlc_keys], fontsize=7.8)
    d.set_ylim(-0.6, len(nlc_keys) - 0.2); d.set_xlim(-0.6, 0.9)
    d.set_xlabel("ΔNLL ＝ NLL(干预态) - NLL(cell-on) ［nat/探针·菱形＝均值±95%CI·n=50］")
    d.set_title("(d) NL-C 机制干预（cell-on 态上逐束消融/交换/clamp·登记面）", loc="left")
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
        e.text(i, v + 0.07, f"{v:.2f}（{c_}/{nn}）\nCP95%CI [{lo[i]:.3f}, {hi[i]:.3f}]", ha="center", fontsize=7.2)
    e.axhline(0.05, color="#c0392b", ls="--", lw=1.0, label=f"预注册判据线 5%（改变率 95%CI 上界＜5%·stats.json 登记上界 on_vs_off＝{st['NL_A']['change_rate_ci95_upper']:.4f}）")
    e.set_xticks(range(3)); e.set_xticklabels(ks, fontsize=8.0)
    e.set_ylim(0, 1.3); e.set_ylabel("贪心解码输出改变率（逐探针字符串不等计数／50·自 0 起）")
    e.set_title("(e) 贪心输出改变率（max_new_tokens=32·do_sample=False）\n误差棒＝Clopper–Pearson 95%CI（本席现算·n=50·runner 未登记）", loc="left")
    e.legend(fontsize=6.9, loc="upper right"); e.grid(axis="y", color="#eeeeee", zorder=0)

    fig.suptitle(f"图5  自然语言使用测试图表（NL-A 四态／NL-B 提示行对照／NL-C 机制干预／贪心输出改变率）——重制件·补队167 图5 占位\n{STATE_TAG}", fontsize=12, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig5_nl_usage_r2")

    # ================= 补位图：fig1 升级版候选（A5/A6/A7/A9 点估计并入·tau_num 实测带） =================
    fig, (f1, f2) = plt.subplots(1, 2, figsize=(16.6, 7.0), gridspec_kw={"width_ratios": [1.6, 1]}, constrained_layout=True)
    ULP = 2.0 ** -23
    tn = tau["tau"]["tau_num"]
    q_D = np.quantile(pd0["D_perm_seed0"], [0.025, 0.975])
    arms = [("A1 挂载（真束）·S=30·n=20", "D_true", C_TRUE_ := C_ON), ("A8 假挂载 sham·S=30·n=20", "D_sham", C_SHAM),
            ("A1·S=100 延展·n=20", "D_true_S100", C_ON), ("A8·S=100 延展·n=20", "D_sham_S100", C_SHAM), ("A4 伪束对照·n=20", "D_pseudo", C_PSEUDO)]
    pts = [("A5 空束对照·R=0（logits 逐位同）·点估计", [tau["A5"]["R"]], "#444444"),
           ("A6 同配置重复跑·两跑·点估计", [r["D"] for r in tau["A6"]["repeats"]], "#2a8f4a"),
           ("A7 可加孪生·torch/numpy fp64·点估计", [tau["A7"]["D_twin_torch_fp64"], tau["A7"]["D_twin_numpy_fp64"]], "#16a085"),
           ("A9 可加臂 kappa=0·点估计", [tau["A9"]["D_add"]], "#8e44ad"),
           ("A9 注入臂 kappa*=0.1（阳性对照）·点估计", [tau["A9"]["D_int"]], C_PT)]
    y = 0
    yticks, ylabs = [], []
    for lab, key, col in arms:
        v = np.array([r[key] for r in per_seed], dtype=float)
        f1.scatter(v, y + rng.uniform(-0.16, 0.16, len(v)), s=13, color=col, alpha=0.55, lw=0, zorder=3)
        m, s, h, _ = ci95(v)
        f1.errorbar([m], [y], xerr=[[h], [h]], fmt="D", color="black", ms=5.5, capsize=4, lw=1.4, zorder=5)
        f1.text(0.99, y + 0.31, f"均值 {m:.2e}·95%CI ±{h:.1e}·sd {s:.1e}", fontsize=7.2, color="#333333", ha="right", transform=f1.get_yaxis_transform(), bbox=dict(facecolor="white", alpha=0.85, lw=0, pad=1.2))
        yticks.append(y); ylabs.append(lab); y -= 1
    f1.axhline(y + 0.5, color="#999999", lw=0.8, ls=":")
    for lab, vals, col in pts:
        f1.scatter(vals, [y] * len(vals), marker="*", s=110, color=col, lw=0.5, edgecolor="black", zorder=6)
        for v in vals:
            f1.annotate(f"{v:.2e}", (v, y), textcoords="offset points", xytext=(8, -9), fontsize=7.2, color=col)
        yticks.append(y); ylabs.append(lab); y -= 1
    f1.axvspan(-tn, tn, color="#fde2c4", alpha=0.75, lw=0, label=f"tau_num 实测带 ±{tn:.2e}（numerics_tau.json·A6 两跑/A7 孪生点集取最大·非 95 分位·如实注）")
    f1.axvspan(-ULP, ULP, color="#d9d9d9", alpha=0.9, lw=0, label=f"float32 ulp@1.0 带 ±{ULP:.2e}")
    f1.axvline(q_D[0], color="#2a8f4a", ls="--", lw=0.9, label=f"seed0 置换零分布 95% 区间 [{q_D[0]:.1e}, {q_D[1]:.1e}]（R=1999）")
    f1.axvline(q_D[1], color="#2a8f4a", ls="--", lw=0.9)
    f1.axvline(10 * tn, color=C_PT, ls=":", lw=1.0, label=f"A9 门限 10·tau_num＝{10 * tn:.2e}（gate_mult=10·预注册 §2.3 A9）")
    f1.axvline(0, color="black", lw=0.9)
    f1.set_xscale("symlog", linthresh=1e-8, linscale=0.9)
    f1.set_xlim(-8e-4, 8e-4)
    f1.set_xticks([-4e-4, -1e-4, -1e-5, -1e-6, 0, 1e-6, 1e-5, 1e-4, 4e-4]); f1.xaxis.set_major_formatter(FuncFormatter(sci))
    f1.grid(axis="x", color="#e6e6e6", lw=0.6)
    f1.set_yticks(yticks); f1.set_yticklabels(ylabs, fontsize=8.0)
    f1.set_ylim(y - 0.6, 0.75)
    f1.set_xlabel("非可加性差 D = JS(联合) - Σ JS(单行) ［nats·float64 重算］（横轴 symlog·线性阈值 1e-08·0 截断）")
    f1.set_title(f"(a) 消融·逐臂 D 读数：n=20 臂（点＝逐 seed·菱形＝均值±95%CI）＋ A5/A6/A7/A9 点估计（星形＝点估计·无 n=20 CI·两点重合即分形）\nA9 登记 detected={tau['tau']['A9_detected']}（D_int≥10·tau_num 且 |D_add|≤tau_num·runner 字面读出）", loc="left")
    f1.legend(loc="lower right", fontsize=7.0, framealpha=0.95)

    lad = tau["A9"]["ladder_D登记面"]
    kp = [float(k) for k, _ in lad]; dv = [v for _, v in lad]
    f2.loglog(kp, dv, "o-", color=C_PT, ms=6, lw=1.2, label="A9 注入臂 D(kappa) 登记面")
    f2.axhline(tn, color="#d9822b", ls="--", lw=1.0, label=f"tau_num＝{tn:.2e}")
    f2.axhline(10 * tn, color=C_PT, ls=":", lw=1.0, label=f"门限 10·tau_num＝{10 * tn:.2e}")
    f2.scatter([1e-1], [tau["A9"]["D_int"]], marker="*", s=110, color=C_PT, edgecolor="black", lw=0.5, zorder=5)
    f2.annotate(f"kappa*=0.1：{tau['A9']['D_int']:.2e}", (1e-1, tau["A9"]["D_int"]), textcoords="offset points", xytext=(-10, 10), ha="right", fontsize=7.5)
    f2.set_xlabel("注入强度 kappa（对数轴）"); f2.set_ylabel("D ［nats］（对数轴）")
    f2.set_title("(b) A9 阳性对照阶梯（登记面·numerics_tau.json ladder）", loc="left")
    f2.legend(fontsize=7.3); f2.grid(which="both", color="#eeeeee", lw=0.5)
    f2.xaxis.set_major_formatter(FuncFormatter(sci)); f2.yaxis.set_major_formatter(FuncFormatter(sci))
    fig.suptitle(f"图1-b（补位图·fig1 升级版候选·0 覆盖队167 图1）  PR-CELL 消融：正式环 r2 全臂 D 读数与 tau_num 实测带\n{STATE_TAG}·队167 图1 数据源＝首跑部分读数域（work_cell164）·本图数据源＝r2 完整读数域·两包并存 0 合并", fontsize=11.5, fontweight="bold", x=0.01, ha="left")
    footer(fig)
    save(fig, "fig1b_ablation_D_arms_r2_candidate")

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
