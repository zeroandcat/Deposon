#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队381｜评审题量索引生成器（鲍勃·CPU·0 模型调用）
主控 [A.45] 钉定 (5)（回执_主控_队380验收 §三.5）：评审题量＝每臂×每基准固定 seed 抽 50 题（自该 200 题评估集内抽样·seed 与索引入件）。
抽样式＝random.Random(SEED_REVIEW).sample(<题集 200 个 qid 升序列表>, 50) 后升序；题集件指纹门不符 → rc=2。
"""
import hashlib, json, os, random, sys
SEED_REVIEW = 20261224   # 席侧拟定固定 seed（＝本窗落盘日·非门限值·与题集抽样 seed 20261223 分列如实注）
N_REVIEW = 50
HERE = os.path.dirname(os.path.abspath(__file__))
TS = {"A": ("taskset_A_arc_challenge_sub200_seed20261223.jsonl", "bbccd3dde7e227ae"),
      "B": ("taskset_B_arc_easy_sub200_seed20261223.jsonl", "70da59103bde048d")}
def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()[:16]
def canon(x): return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
out = []
for tag, (fn, pin) in TS.items():
    p = os.path.join(HERE, fn)
    got = sha16(p)
    if got != pin:
        print("FAIL: 题集件指纹不符 %s 实算 %s 在册 %s" % (tag, got, pin)); sys.exit(2)
    qids = [json.loads(l)["qid"] for l in open(p, encoding="utf-8") if l.strip()]
    assert len(qids) == 200 and qids == sorted(qids)
    sel = sorted(random.Random(SEED_REVIEW).sample(qids, N_REVIEW))
    assert len(set(sel)) == N_REVIEW
    s = hashlib.sha256(canon(sel)).hexdigest()
    out.append({"id": tag, "taskset_file": fn, "taskset_sha16": got, "n_pool": 200, "n_review": N_REVIEW,
                "review_qids": sel, "review_index_sha256": s, "review_index_sha16": s[:16]})
idx = {"schema": "c3_review_index_v1", "window": "队381 评审题量索引", "seed": SEED_REVIEW,
       "algorithm": "python random.Random(seed).sample(<题集 200 qid 升序>, 50) 后升序", "n_review": N_REVIEW,
       "master_pin": "回执_主控_队380验收_20261224 §三.5", "python": sys.version.split()[0], "benchmarks": out,
       "call_formula": {"formula": "臂数 × 基准数 × 50 × 2 评判器（deepseek-flash-1214 × minimax-M4）",
                        "n_bench": 2, "n_review": N_REVIEW, "n_judges": 2,
                        "instances": {"n_arms=8（C3 臂设计行计数）": 8 * 2 * N_REVIEW * 2,
                                      "n_arms=4（P-04 四状态臂）": 4 * 2 * N_REVIEW * 2}}}
with open(os.path.join(HERE, "review_index_队381_20261224.json"), "wb") as f: f.write(canon(idx) + b"\n")
for b in out: print("OK %s review16=%s first=%s last=%s" % (b["id"], b["review_index_sha16"], b["review_qids"][:3], b["review_qids"][-1]))
print("calls n_arms=8 →", 8*2*N_REVIEW*2, "| n_arms=4 →", 4*2*N_REVIEW*2)
