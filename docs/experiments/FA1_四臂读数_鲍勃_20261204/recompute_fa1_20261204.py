#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""recompute_fa1_20261204.py — FA1 判点核验面独立复算（鲍勃-实验分析师·2026-12-04）
统计口径沿 PR_FA1 正式件 §七 预书：配对二分→精确 McNemar 双尾；连续量→配对 bootstrap B=2000 seed=20261205。
只产机械值 0 自判；与机面 judgment_inputs 逐项对表。"""
import json, random, math
from collections import Counter

BASE_DIR = "machine_face_20261204T1807"
arms = ["BASE","A","B","C"]
data = {}
for a in arms:
    d = json.load(open(f"{BASE_DIR}/out_readings_FA-{a}.json"))
    data[a] = {r["qid"]: r for r in d["readings"]}
    assert d["seed"] == 20261204, f"seed mismatch {a}"
qids = sorted(data["BASE"].keys())
print(f"[PAIR] qid sets identical: {all(sorted(data[a].keys())==qids for a in arms)} n={len(qids)}")

def acc(a): return sum(1 for q in qids if data[a][q]["correct"]) / len(qids)
accs = {a: acc(a) for a in arms}
print("[ACC]", {a: round(v,4) for a,v in accs.items()}, {a: round(v*500) for a,v in accs.items()})

def discordant(x, y):
    """x,y arm names; returns (x_ok_y_bad, x_bad_y_ok, both_ok)"""
    a = b = c = 0
    for q in qids:
        ox, oy = data[x][q]["correct"], data[y][q]["correct"]
        if ox and not oy: a += 1
        elif oy and not ox: b += 1
        elif ox and oy: c += 1
    return a, b, c

def mcnemar_exact_two_sided(b, c):
    """精确二项双尾：n=b+c, k=min(b,c), p = 2*sum_{i<=k} C(n,i)/2^n, capped at 1"""
    n = b + c
    if n == 0: return 1.0
    k = min(b, c)
    from math import comb
    s = sum(comb(n, i) for i in range(0, k+1)) / (2 ** n)
    return min(1.0, 2 * s)

pairs = [("B","BASE"), ("A","BASE"), ("C","B")]
disc = {}
for x, y in pairs:
    a_, b_, c_ = discordant(x, y)
    p = mcnemar_exact_two_sided(a_, b_)
    disc[f"{x}_vs_{y}"] = dict(x_ok_y_bad=a_, x_bad_y_ok=b_, both_ok=c_, p_exact_two_sided=p)
    print(f"[MCNEMAR] {x} vs {y}: x_ok&y_bad={a_} x_bad&y_ok={b_} both_ok={c_} p_exact={p:.6f}")

# speedup median (B wall / BASE wall per qid) + bootstrap B=2000 seed 20261205
ratios = [data["B"][q]["wall_s"] / data["BASE"][q]["wall_s"] for q in qids]
ratios_sorted = sorted(ratios)
def median(v):
    n = len(v); m = n // 2
    return v[m] if n % 2 else (v[m-1]+v[m])/2
med = median(ratios_sorted)
rng = random.Random(20261205)
B = 2000
boot = []
for _ in range(B):
    s = [ratios[rng.randrange(len(ratios))] for _ in range(len(ratios))]
    boot.append(median(sorted(s)))
boot.sort()
ci95 = (boot[int(0.025*B)], boot[int(0.975*B)-1])
print(f"[P1-SPEEDUP] median={med:.4f} bootCI95=[{ci95[0]:.4f},{ci95[1]:.4f}] p95_base={sorted(d['wall_s'] for d in data['BASE'].values())[int(0.95*500)-1]:.4f}")

# P2 paired diff (A-BASE) bootstrap CI90 seed 20261205
diffs = [int(data["A"][q]["correct"]) - int(data["BASE"][q]["correct"]) for q in qids]
rng2 = random.Random(20261205)
bootd = []
for _ in range(B):
    s = [diffs[rng2.randrange(len(diffs))] for _ in range(len(diffs))]
    bootd.append(sum(s)/len(s))
bootd.sort()
ci90 = (bootd[int(0.05*B)], bootd[int(0.95*B)-1])
print(f"[P2-DIFF] mean={sum(diffs)/len(diffs):+.4f} bootCI90=[{ci90[0]:+.4f},{ci90[1]:+.4f}] within±0.10={ci90[0]>=-0.10 and ci90[1]<=0.10}")

# P3 C-B
wtb = [data["B"][q]["wall_s"] for q in qids]; wtc = [data["C"][q]["wall_s"] for q in qids]
tokb = sum(data["B"][q]["completion_tokens"] for q in qids); tokc = sum(data["C"][q]["completion_tokens"] for q in qids)
es = sum(data["C"][q]["early_stop_triggers"] for q in qids)
print(f"[P3] acc_C-acc_B={accs['C']-accs['B']:+.4f} wall_median_B={median(sorted(wtb)):.4f} wall_median_C={median(sorted(wtc)):.4f} ratio={median(sorted(wtb))/median(sorted(wtc)):.4f} tokB={tokb} tokC={tokc} earlystop_C={es}")

# D8 face + answer-null face
for a in arms:
    vc = sum(data[a][q]["verifier_calls"] for q in qids)
    l1 = sum(data[a][q]["transpo_l1_hits"] for q in qids)
    l2 = sum(data[a][q]["transpo_l2_hits"] for q in qids)
    fm = sum(data[a][q]["false_merge_candidates"] for q in qids)
    nulls = sum(1 for q in qids if data[a][q]["answer"] is None)
    zero_calls = sum(1 for q in qids if data[a][q]["calls"] < 3)
    print(f"[D8-FACE] {a}: verifier_calls={vc} L1={l1} L2={l2} false_merge={fm} answer_null={nulls} calls<3={zero_calls}")

# budget face
for a in arms:
    be = sum(1 for q in qids if data[a][q]["budget_exhausted"])
    calls = sum(data[a][q]["calls"] for q in qids)
    print(f"[BUDGET] {a}: budget_exhausted={be}/500 calls_total={calls}")
