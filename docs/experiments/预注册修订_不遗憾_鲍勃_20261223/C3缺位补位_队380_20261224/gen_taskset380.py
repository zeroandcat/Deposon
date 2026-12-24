#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队380 C3 定义件缺位补位·题集数据件生成器（鲍勃-实验分析师·纯案头 CPU·0 下载 0 模型调用）

P-04 抽样协议（verbatim·`6db2481beb46a684` L13）：「2 个公开基准各固定 200 题子集（按固定 seed 抽样·题集 sha 钉定）」。
本脚本只做：已在本盘的公开基准 parquet → 固定 seed 抽 200 题 → 落盘子集件＋索引件（全 sha256 登记）。
基准 B（第二基准）本窗取数不可达（curl http=000 超时）→ 索引件内如实标缺＋生成协议，0 自造题。
用法：python3 gen_taskset380.py
"""
import hashlib, json, os, random, sys

SEED = 20261223          # 席侧拟定固定 seed（＝P-04 登记件落盘日·非门限值·理由见 D1 件）
N_SUB = 200              # P-04：每基准 200 题
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_A = "/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/win_s2_20261207/gsm8k_test.parquet"
SRC_A_SHA16_ONRECORD = "ee7b8da9e381df27"   # 在册载值＝S2 正式预注册 D1 行／S5 正式预注册 D1 行
OUT_A = "taskset_A_gsm8k_test_sub200_seed20261223.jsonl"
OUT_IDX = "taskset_index_队380_20261224.json"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def main():
    src_full = sha256_file(SRC_A)
    src16 = src_full[:16]
    if src16 != SRC_A_SHA16_ONRECORD:
        print("FAIL: 基准 A 源件指纹不符 实算 %s 在册 %s" % (src16, SRC_A_SHA16_ONRECORD))
        return 2
    import pyarrow.parquet as pq
    t = pq.read_table(SRC_A)
    n_rows = t.num_rows
    qs = t.column("question").to_pylist()
    ans = t.column("answer").to_pylist()
    rng = random.Random(SEED)
    idx = sorted(rng.sample(range(n_rows), N_SUB))
    lines = []
    for qid in idx:
        lines.append(canonical({"qid": qid, "question": qs[qid], "answer": ans[qid]}))
    body = ("\n".join(l.decode("utf-8") for l in lines) + "\n").encode("utf-8")
    with open(os.path.join(HERE, OUT_A), "wb") as f:
        f.write(body)
    sub_sha = sha256_file(os.path.join(HERE, OUT_A))
    idx_sha = sha256_bytes(canonical(idx))
    # 子集内自检：qid 唯一且数=200
    assert len(set(idx)) == N_SUB == len(idx)
    index = {
        "window": "队380 C3 定义件缺位补位·题集数据件",
        "author": "鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）",
        "date": "2026-12-24",
        "protocol_verbatim_P-04": "2 个公开基准各固定 200 题子集（按固定 seed 抽样·题集 sha 钉定）",
        "protocol_source": {"file": "experiments/预注册修订_不遗憾_鲍勃_20261223/P-04_任务面读数登记_队301_20261223.md",
                            "sha16": "6db2481beb46a684", "line": 12},
        "sampling": {"algorithm": "python random.Random(seed).sample(range(n_rows), 200) 后升序排序",
                     "seed": SEED, "python": sys.version.split()[0]},
        "benchmarks": [
            {"id": "A", "name": "GSM8K test", "split": "test", "source": "HF openai/gsm8k main test parquet（在盘承引·0 下载）",
             "source_path": SRC_A, "source_sha256": src_full, "source_sha16": src16,
             "source_sha16_onrecord": SRC_A_SHA16_ONRECORD, "n_rows_source": n_rows, "n_subset": N_SUB,
             "subset_file": OUT_A, "subset_sha256": sub_sha, "subset_sha16": sub_sha[:16],
             "subset_lines": len(lines), "index_sha256": idx_sha, "index_sha16": idx_sha[:16],
             "qid_definition": "源 parquet 行号（0 起）", "status": "已落盘",
             "note": "自由生成题·P-04「对数似然择优」候选集口径在册未定义→见 D1 件如实列缺"},
            {"id": "B", "name": None, "split": None, "n_subset": N_SUB, "status": "缺·取数不可达",
             "attempt": {"ts_start": "2026-12-24T18:11:58+08:00", "ts_end": "2026-12-24T18:12:58+08:00",
                         "endpoint": "https://huggingface.co/datasets/allenai/ai2_arc/resolve/main/ARC-Easy/test-00000-of-00001.parquet",
                         "result": "curl (28) Connection timed out after 60002 ms · http=000 · size=0 · 0 字节落盘",
                         "attempts_total": 1},
             "note": "基准名在册 0 指名；本窗 1 次取数失败即止〔限 1 次〕·生成协议见 D1 件 §四·0 自造题"},
        ],
        "total_status": "A 已落盘 1／B 缺 1",
    }
    with open(os.path.join(HERE, OUT_IDX), "wb") as f:
        f.write(canonical(index) + b"\n")
    print("OK A n_rows=%d sub=%d src16=%s sub16=%s idx16=%s" % (n_rows, N_SUB, src16, sub_sha[:16], idx_sha[:16]))
    print("idx16=%s" % sha256_file(os.path.join(HERE, OUT_IDX))[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
