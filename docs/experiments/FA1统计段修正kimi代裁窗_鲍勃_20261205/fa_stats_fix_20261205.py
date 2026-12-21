#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fa_stats_fix_20261205.py — FA1 统计段修正窗（C5-b·PI 2026-12-05 01:01 批量裁决帧裁语
「b，实事求是，不误导」兑付·鲍勃-实验分析师·2026-12-05）

修正面＝fa_run_20261204.py（修复版拉回件 sha16 2f56a448e4d2fe7e）L545 变量错位：
  原 L545：ab, bbv, abv = acc_vec("FA-BASE"), acc_vec("FA-B"), acc_vec("FA-A")
  → P1 准确率支柱四字段误用 abv（FA-A 向量）＝实算面 A vs BASE·非名义 B vs BASE
    （acc_diff_B_minus_base／acc_diff_ci95_boot／b_ok_base_bad＋base_ok_b_bad／mcnemar_p_two_sided）
  → 本脚本仅修 P1 段该四字段＝改用 bbv（FA-B 向量）；其余全部字段逐字承 fa_run 原实现。

红线：0 动四臂 readings 原始件（只读）／0 动 judgment_inputs 原件（只读对表）／0 动已验判点面
（P1 speedup 面与 P2/P3 全字段原值不变）；纯本地重算·0 开机 0 GPU 0 SSH 0 网络 0 凭据。
统计口径沿 PR_FA1 §七 预书（精确 McNemar 双尾·bootstrap B=2000 seed=20261205）·代码逐字承 fa_run。
"""
import json, random, statistics, os, sys, hashlib

BASE_DIR = "/home/z/my-project/experiments/FA1_四臂读数_鲍勃_20261204/machine_face_20261204T1807"
OUT_DIR = "/home/z/my-project/experiments/FA1统计段修正kimi代裁窗_鲍勃_20261205"
DELTA_A = 0.10
DELTA_B = 0.10
BOOTSTRAP_B = 2000
STAT_SEED = 20261205
ARMS = ["FA-BASE", "FA-A", "FA-B", "FA-C"]

# ---- readings 载入（只读·0 触）----
all_recs = {}
for a in ARMS:
    d = json.load(open(os.path.join(BASE_DIR, f"out_readings_{a}.json")))
    assert d["seed"] == 20261204, f"seed mismatch {a}"
    all_recs[a] = d["readings"]
summaries = json.load(open(os.path.join(BASE_DIR, "out_summary_arms.json")))["summaries"]
jd_orig = json.load(open(os.path.join(BASE_DIR, "out_judgment_inputs.json")))

def sha16(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]

# ---- 统计工具（逐字承 fa_run L417–450·0 改）----
def mcnemar_exact(b_ok_a_bad, a_ok_b_bad):
    from math import comb
    n = b_ok_a_bad + a_ok_b_bad
    if n == 0:
        return 1.0
    k = min(b_ok_a_bad, a_ok_b_bad)
    p = sum(comb(n, i) for i in range(0, k + 1)) / 2 ** n * 2
    return min(1.0, p)

def boot_ci(samples, stat, b=BOOTSTRAP_B, seed=STAT_SEED):
    rng = random.Random(seed)
    vals = []
    n = len(samples)
    for _ in range(b):
        s = [samples[rng.randrange(n)] for _ in range(n)]
        vals.append(stat(s))
    vals.sort()
    return [vals[int(0.025 * b)], vals[int(0.975 * b) - 1]]

def paired_ratio_boot(base, arm, stat, b=BOOTSTRAP_B, seed=STAT_SEED):
    rng = random.Random(seed)
    n = len(base)
    vals = []
    for _ in range(b):
        idx = [rng.randrange(n) for _ in range(n)]
        bs = stat([base[i] for i in idx]); as_ = stat([arm[i] for i in idx])
        vals.append(bs / as_ if as_ else float("inf"))
    vals.sort()
    return [vals[int(0.025 * b)], vals[int(0.975 * b) - 1]]

def pctl(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1) + 0.5))]

# ---- 统计段重算（逐字承 fa_run L536–596·仅 P1 四字段 abv→bbv）----
jd = {"note": "机械统计值·三出口判定权 PI·0 自判（PR_FA1 正式件 §六）·〔修正版 2026-12-05·C5-b：P1 准确率支柱四字段 L545 变量错位修正 abv(FA-A)→bbv(FA-B)＝实算面改 B vs BASE·其余字段与原件逐位同〕",
      "P1_FA-B_vs_BASE": {}, "P2_FA-A_vs_BASE": {}, "P3_FA-C_vs_FA-B": {}}

def acc_vec(a):
    return [1.0 if x["correct"] else 0.0 for x in all_recs[a]]
def wall_vec(a):
    return [x["wall_s"] for x in all_recs[a]]

assert all(a in all_recs for a in ARMS)
b, bb, a_, c = wall_vec("FA-BASE"), wall_vec("FA-B"), wall_vec("FA-A"), wall_vec("FA-C")
ab, bbv, abv = acc_vec("FA-BASE"), acc_vec("FA-B"), acc_vec("FA-A")
cb, cv = acc_vec("FA-B"), acc_vec("FA-C")
med_b, med_bb = statistics.median(b), statistics.median(bb)
jd["P1_FA-B_vs_BASE"] = {
    "speedup_median": round(med_b / med_bb, 4) if med_bb else None,
    "speedup_median_ci95_boot": paired_ratio_boot(b, bb, statistics.median),
    "speedup_p95_base": round(pctl(b, 0.95), 4), "speedup_p95_B": round(pctl(bb, 0.95), 4),
    "speedup_p95_ratio": round(pctl(b, 0.95) / pctl(bb, 0.95), 4) if pctl(bb, 0.95) else None,
    "acc_base": summaries["FA-BASE"]["accuracy"], "acc_B": summaries["FA-B"]["accuracy"],
    # ↓↓↓ 修正位：abv（FA-A）→ bbv（FA-B）·四字段＝B vs BASE 名义面如实实算 ↓↓↓
    "acc_diff_B_minus_base": round(sum(bbv) / len(bbv) - sum(ab) / len(ab), 4),
    "acc_diff_ci95_boot": [round(x, 4) for x in boot_ci(
        [bbv[i] - ab[i] for i in range(len(ab))], statistics.mean)],
    "noninferior_margin_delta_B": DELTA_B,
    "false_merge_candidates": summaries["FA-B"]["false_merge_candidates"],
    "false_merge_rate": round(summaries["FA-B"]["false_merge_candidates"] /
                              max(1, summaries["FA-B"]["transpo_l2_hits"]), 4),
    "b_ok_base_bad": sum(1 for i in range(len(ab)) if bbv[i] and not ab[i]),
    "base_ok_b_bad": sum(1 for i in range(len(ab)) if ab[i] and not bbv[i]),
    "mcnemar_p_two_sided": round(mcnemar_exact(
        sum(1 for i in range(len(ab)) if bbv[i] and not ab[i]),
        sum(1 for i in range(len(ab)) if ab[i] and not bbv[i])), 6),
    # ↑↑↑ 修正位毕（其余字段与原实现逐字同）↑↑↑
}
da = [abv[i] - ab[i] for i in range(len(ab))]
ci90 = boot_ci(da, statistics.mean, b=BOOTSTRAP_B)
jd["P2_FA-A_vs_BASE"] = {
    "acc_base": summaries["FA-BASE"]["accuracy"], "acc_A": summaries["FA-A"]["accuracy"],
    "acc_diff_A_minus_base": round(sum(da) / len(da), 4),
    "paired_diff_ci90_boot": [round(x, 4) for x in ci90],
    "equiv_margin_delta_A": DELTA_A,
    "ci_within_margin_mechanical": bool(ci90[0] >= -DELTA_A and ci90[1] <= DELTA_A),
    "b_ok_a_bad": sum(1 for i in range(len(da)) if ab[i] and not abv[i]),
    "a_ok_b_bad": sum(1 for i in range(len(da)) if abv[i] and not ab[i]),
    "mcnemar_p_two_sided": round(mcnemar_exact(
        sum(1 for i in range(len(da)) if ab[i] and not abv[i]),
        sum(1 for i in range(len(da)) if abv[i] and not ab[i])), 6),
    "wall_median_ratio_BASE_over_A": round(statistics.median(b) / statistics.median(a_), 4),
    "condensate_writes": summaries["FA-BASE"]["condensate_writes"],
    "condensate_reads": summaries["FA-BASE"]["condensate_reads"],
}
jd["P3_FA-C_vs_FA-B"] = {
    "acc_B": summaries["FA-B"]["accuracy"], "acc_C": summaries["FA-C"]["accuracy"],
    "acc_diff_C_minus_B": round(sum(cv) / len(cv) - sum(cb) / len(cb), 4),
    "wall_median_B": statistics.median(bb), "wall_median_C": statistics.median(c),
    "wall_median_ratio_B_over_C": round(statistics.median(bb) / statistics.median(c), 4)
        if statistics.median(c) else None,
    "total_completion_tokens_B": summaries["FA-B"]["completion_tokens"],
    "total_completion_tokens_C": summaries["FA-C"]["completion_tokens"],
    "early_stop_triggers": summaries["FA-C"]["early_stop_triggers"],
    "early_stop_rate": round(summaries["FA-C"]["early_stop_triggers"] / len(cv), 4),
    "noninferior_margin_delta_B": DELTA_B,
    "mcnemar_p_two_sided_B_vs_C": round(mcnemar_exact(
        sum(1 for i in range(len(cv)) if cv[i] and not cb[i]),
        sum(1 for i in range(len(cv)) if cb[i] and not cv[i])), 6),
}

# ---- 对表核 A：修正四字段 vs 鲍勃补位值（拉回窗回执 §3.4.2 在册·both_ok 勘正后=2）----
p1 = jd["P1_FA-B_vs_BASE"]
checks_sup = {
    "acc_diff_B_minus_base == -0.026": p1["acc_diff_B_minus_base"] == -0.026,
    "b_ok_base_bad == 5": p1["b_ok_base_bad"] == 5,
    "base_ok_b_bad == 18": p1["base_ok_b_bad"] == 18,
    "mcnemar_p_two_sided == 0.010622": p1["mcnemar_p_two_sided"] == 0.010622,
}

# ---- 对表核 B：其余全部字段 vs judgment_inputs 原件（0 动已验判点面实证）----
CHANGED = ["acc_diff_B_minus_base", "acc_diff_ci95_boot", "b_ok_base_bad", "base_ok_b_bad", "mcnemar_p_two_sided"]
diffs, sames = [], []
for blk in ["P1_FA-B_vs_BASE", "P2_FA-A_vs_BASE", "P3_FA-C_vs_FA-B"]:
    for k in jd[blk]:
        o, n_ = jd_orig[blk].get(k), jd[blk].get(k)
        same = (o == n_)
        (sames if same else diffs).append(f"{blk}.{k}{'(修正位)' if blk=='P1_FA-B_vs_BASE' and k in CHANGED else ''}")
        if blk == "P1_FA-B_vs_BASE" and k in CHANGED:
            continue  # 修正位预期不同
        assert same, f"非修正位出现差异: {blk}.{k}: orig={o} new={n_}"

out_path = os.path.join(OUT_DIR, "judgment_inputs_修正版_20261205.json")
with open(out_path, "w") as f:
    json.dump(jd, f, ensure_ascii=False, indent=1)

print("=== C5-b 统计段修正重算·机械报告 ===")
print("[对表A] 修正四字段 vs 鲍勃补位值（拉回窗回执 §3.4.2·勘正后 both_ok=2）:")
for k, v in checks_sup.items():
    print(f"  {'PASS' if v else 'FAIL'}  {k}")
assert all(checks_sup.values()), "补位值对表 FAIL - fail-loud"
print("[对表B] 其余字段 vs judgment_inputs 原件逐位同:")
print(f"  同值 {len(sames)} 字段·差异 {len(diffs)} 字段（全部落 P1 修正位五键内）")
print(f"  差异字段清单: {diffs}")
print("[修正四字段] 原版 → 修正版:")
print(f"  acc_diff_B_minus_base: {jd_orig['P1_FA-B_vs_BASE']['acc_diff_B_minus_base']} → {p1['acc_diff_B_minus_base']}")
print(f"  acc_diff_ci95_boot: {jd_orig['P1_FA-B_vs_BASE']['acc_diff_ci95_boot']} → {p1['acc_diff_ci95_boot']}")
print(f"  b_ok_base_bad: {jd_orig['P1_FA-B_vs_BASE']['b_ok_base_bad']} → {p1['b_ok_base_bad']}")
print(f"  base_ok_b_bad: {jd_orig['P1_FA-B_vs_BASE']['base_ok_b_bad']} → {p1['base_ok_b_bad']}")
print(f"  mcnemar_p_two_sided: {jd_orig['P1_FA-B_vs_BASE']['mcnemar_p_two_sided']} → {p1['mcnemar_p_two_sided']}")
print(f"[OUT] {out_path}")
print(f"[OUT sha16] {sha16(out_path)}")
print("[原件指纹复核·0 触] judgment_inputs 原件 sha16 =", sha16(os.path.join(BASE_DIR, "out_judgment_inputs.json")), "（在册 0352f2573cb9042a）")
print("[readings 0 触] 四臂 readings sha16 =", [sha16(os.path.join(BASE_DIR, f"out_readings_{a}.json")) for a in ARMS])
