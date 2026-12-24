#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队381 C3 题集口径兑付·选择型题集生成器（鲍勃-实验分析师·纯案头 CPU·本脚本 0 下载 0 模型调用）

主控 [A.45] 钉定（回执_主控_队380验收_20261224 §三.2–3·逐字承引·席侧 0 改值）：
  题集口径＝甲＝选择型公开基准；每题带固定答案候选集；抽样协议沿 P-04＝固定 200 题·固定 seed 20261223·
  `random.Random(seed).sample(range(n_rows),200)` 升序；索引件载源件全值 sha256＋三层 sha（源件/子集行索引/题集 jsonl）
  ＋端点 URL＋取数时刻。
本脚本只做：已在盘的公开基准 parquet（src/·取数台账见 fetch_ledger 副本）→ 指纹门 → 固定 seed 抽 200 题 → 落盘
子集件＋索引件。源件指纹门不符 → rc=2（fail-loud·0 补造 0 自造题）。
用法：python3 gen_taskset381.py
"""
import hashlib, json, os, random, sys

SEED = 20261223          # P-04／队380 D1 §一 固定 seed（0 改）
N_SUB = 200              # P-04：每基准 200 题
HERE = os.path.dirname(os.path.abspath(__file__))
FETCH_DIR = "/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/win_c3task381_20261224/fetch_log"
BENCH = [
    # (位, 基准名, 源文件名, 在册源件 sha16〔本窗实算钉〕, 端点 URL, 取数时刻, n_rows 在册)
    ("A", "ARC-Challenge test", "ARC-Challenge_test-00000-of-00001.parquet", "62f03257e737aed2",
     "https://hf-mirror.com/datasets/allenai/ai2_arc/resolve/main/ARC-Challenge/test-00000-of-00001.parquet",
     "2026-12-24T18:30:13+08:00→2026-12-24T18:30:15+08:00"),
    ("B", "ARC-Easy test", "ARC-Easy_test-00000-of-00001.parquet", "4160597d618ae851",
     "https://hf-mirror.com/datasets/allenai/ai2_arc/resolve/main/ARC-Easy/test-00000-of-00001.parquet",
     "2026-12-24T18:30:12+08:00→2026-12-24T18:30:13+08:00"),
]
OUT_IDX = "taskset_index_队381_20261224.json"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def main():
    import pyarrow.parquet as pq
    out = []
    for tag, name, fname, sha16_onrecord, url, ts in BENCH:
        src = os.path.join(HERE, "src", fname)
        src_full = sha256_file(src)
        if src_full[:16] != sha16_onrecord:
            print("FAIL: 基准 %s 源件指纹不符 实算 %s 在册 %s" % (tag, src_full[:16], sha16_onrecord))
            return 2
        t = pq.read_table(src)
        n_rows = t.num_rows
        ids = t.column("id").to_pylist()
        qs = t.column("question").to_pylist()
        chs = t.column("choices").to_pylist()
        keys = t.column("answerKey").to_pylist()
        rng = random.Random(SEED)
        idx = sorted(rng.sample(range(n_rows), N_SUB))
        assert len(set(idx)) == N_SUB == len(idx)
        cands_all, bad = [], 0
        for qid in idx:
            labels = [str(x) for x in chs[qid]["label"]]
            texts = [str(x) for x in chs[qid]["text"]]
            if len(labels) < 2 or len(labels) != len(texts) or str(keys[qid]) not in labels:
                bad += 1
            cands_all.append({"qid": qid, "src_id": str(ids[qid]), "question": str(qs[qid]),
                              "choices": [{"label": l, "text": x} for l, x in zip(labels, texts)],
                              "answer_label": str(keys[qid])})
        if bad:
            print("FAIL: 基准 %s 候选集/答案键不合规 %d 题" % (tag, bad))
            return 2
        out_name = "taskset_%s_arc_%s_sub200_seed%d.jsonl" % (
            tag, "challenge" if tag == "A" else "easy", SEED)
        body = ("\n".join(canonical(r).decode("utf-8") for r in cands_all) + "\n").encode("utf-8")
        with open(os.path.join(HERE, out_name), "wb") as f:
            f.write(body)
        sub_full = sha256_file(os.path.join(HERE, out_name))
        idx_full = hashlib.sha256(canonical(idx)).hexdigest()
        out.append({"id": tag, "name": name, "split": "test",
                    "task_type": "选择型（每题固定答案候选集·候选逐题入题集件）",
                    "source_repo": "allenai/ai2_arc（HF main parquet）", "source_file": "src/" + fname,
                    "source_sha256": src_full, "source_sha16": src_full[:16], "source_sha16_onrecord": sha16_onrecord,
                    "n_rows_source": n_rows, "n_subset": N_SUB, "n_candidate_or_key_invalid": bad,
                    "fetch": {"endpoint": url, "endpoint_kind": "公开镜像端点（HF 官方端点首试超时后第 2 试）",
                              "attempts_total": 2, "fetched_at": ts, "ledger": "fetch_ledger_队381_20261224.txt（同目录副本）"},
                    "subset_file": out_name, "subset_sha256": sub_full, "subset_sha16": sub_full[:16],
                    "subset_lines": len(cands_all), "index_sha256": idx_full, "index_sha16": idx_full[:16],
                    "qid_definition": "源 parquet 行号（0 起）·src_id＝源件 id 字段原值", "status": "已落盘"})
    index = {
        "window": "队381 C3 题集口径兑付·选择型题集 A′／B", "author": "鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）",
        "date": "2026-12-24", "example_no": 573,
        "protocol_verbatim_P-04": "2 个公开基准各固定 200 题子集（按固定 seed 抽样·题集 sha 钉定）",
        "protocol_source": {"file": "experiments/预注册修订_不遗憾_鲍勃_20261223/P-04_任务面读数登记_队301_20261223.md",
                            "sha16": "6db2481beb46a684", "lines": "L12–L14"},
        "scoring_verbatim_P-04": "对数似然择优（承 runner 既有 teacher-forced NLL 径·0 新依赖）",
        "master_pin_source": "回执_主控_队380验收_20261224 §三.2–3（题集口径钉甲＝选择型公开基准）",
        "sampling": {"algorithm": "python random.Random(seed).sample(range(n_rows), 200) 后升序排序",
                     "seed": SEED, "python": sys.version.split()[0]},
        "benchmarks": out,
        "retained_backup": {"file": "../C3缺位补位_队380_20261224/taskset_A_gsm8k_test_sub200_seed20261223.jsonl",
                            "sha16": "a1a7cfdb7f0f629c", "role": "候选/备用件·0 删 0 触·生成面/足迹定性辅助·不充当 C3 主量题集"},
        "total_status": "选择型 A′／B 均已落盘（各 200 题）",
    }
    with open(os.path.join(HERE, OUT_IDX), "wb") as f:
        f.write(canonical(index) + b"\n")
    for b in out:
        print("OK %s n_rows=%d sub=%d src16=%s sub16=%s idx16=%s" % (
            b["id"], b["n_rows_source"], N_SUB, b["source_sha16"], b["subset_sha16"], b["index_sha16"]))
    print("idx16=%s" % sha256_file(os.path.join(HERE, OUT_IDX))[:16])
    return 0


if __name__ == "__main__":
    sys.exit(main())
