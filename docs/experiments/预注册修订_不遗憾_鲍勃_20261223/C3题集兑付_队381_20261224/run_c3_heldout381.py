#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队381｜C3 运行器增段·held-out 交集机械核（鲍勃-实验分析师·CPU 案头落码·tiny 干跑≠真机验证）

主控 [A.45] 钉定 (6)（回执_主控_队380验收_20261224 §三.6·逐字承引·席侧 0 改值）：
  「held-out 交集机械核转 CPU 运行器增段落码（队381）＝队380 D3 条款级升执行级」
核什么（两层·0 合并）：
  L1 qid 层＝评估题集 qid 集 ∩ train/dev/probes 冻结件 qid 集；冻结件为纯文本列表（无 qid 字段）时＝结构性 ∅·如实标注「qid 字段缺位」。
  L2 文本层＝评估题集「题干＋候选文本」归一串集 ∩ 冻结件文本归一串集（归一＝NFKC·去首尾空白·空白折叠·小写）。
判据＝各冻结件 × 各题集 两层交集均＝∅ → rc=0；任一非 ∅ → rc=2（fail-loud·列交集样例）；冻结件指纹漂移/缺位 → rc=2。
冻结件路径与指纹取在册·只读（experiments/G3数据件_鲍勃_20261223/ MANIFEST 载值）。
用法：
  python3 run_c3_heldout381.py --taskset <jsonl> [--taskset <jsonl> ...] --out <json>
  python3 run_c3_heldout381.py --selftest --out <dir>      # 合成 tiny 双路径：正路径 rc=0＋注入交集负路径 rc=2
自宣生效 0＝C3 生效定谳归主控验收位〔A.45〕。本文件名 0 与标准库同名。
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unicodedata

RC_OK, RC_FAIL = 0, 2
FROZEN_DIR_DEFAULT = "/home/z/my-project/experiments/G3数据件_鲍勃_20261223"
FROZEN_PINS = {"train": "984683fc4dc7b896", "dev": "f3cb185d51464ba0", "probes": "d95e6f4ed006d398"}


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def norm(s):
    return " ".join(unicodedata.normalize("NFKC", str(s)).split()).lower()


def fail(msg):
    sys.stderr.write("FAIL-LOUD rc=2: %s\n" % msg)
    sys.exit(RC_FAIL)


def load_frozen(frozen_dir, pins=None):
    """只读载入三冻结件·指纹门先行·返回 {name: {"path","sha16","n","qids","qid_field_present","texts"}}"""
    res = {}
    for name, pin in (pins or FROZEN_PINS).items():
        p = os.path.join(frozen_dir, name + ".json")
        if not os.path.exists(p):
            fail("冻结件缺位 %s" % p)
        got = sha16(p)
        if got != pin:
            fail("冻结件指纹漂移 %s 实算 %s 在册 %s（%s）" % (name, got, pin, p))
        data = json.load(open(p, encoding="utf-8"))
        if not isinstance(data, list):
            fail("冻结件结构非列表 %s（%s）" % (name, p))
        qids, texts = set(), set()
        for it in data:
            if isinstance(it, dict):
                for k in ("qid", "id"):
                    if k in it:
                        qids.add(str(it[k]))
                for v in it.values():
                    if isinstance(v, str):
                        texts.add(norm(v))
            elif isinstance(it, str):
                texts.add(norm(it))
        res[name] = {"path": p, "sha16": got, "n": len(data), "qids": qids,
                     "qid_field_present": bool(qids), "texts": texts}
    return res


def check(tasksets, frozen_dir, pins=None):
    frozen = load_frozen(frozen_dir, pins)
    report = {"schema": "c3_heldout_intersection_v1", "frozen_dir": frozen_dir,
              "pins_kind": "selftest 合成件" if pins else "在册载值",
              "frozen": {k: {"path": v["path"], "sha16": v["sha16"], "n": v["n"],
                             "qid_field_present": v["qid_field_present"]} for k, v in frozen.items()},
              "tasksets": [], "ok": True}
    for ts in tasksets:
        ts_sha = sha16(ts)
        qids, texts, n = set(), set(), 0
        with open(ts, encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                r = json.loads(line)
                n += 1
                qids.add(str(r["qid"]))
                texts.add(norm(r["question"]))
                for c in r.get("choices", []):
                    texts.add(norm(c["text"]))
        entry = {"taskset": os.path.basename(ts), "sha16": ts_sha, "n": n,
                 "n_qid": len(qids), "n_norm_text": len(texts), "per_frozen": {}}
        for name, fz in frozen.items():
            iq = sorted(qids & fz["qids"])
            it = sorted(texts & fz["texts"])
            entry["per_frozen"][name] = {
                "qid_overlap_n": len(iq), "qid_overlap_sample": iq[:5],
                "qid_note": None if fz["qid_field_present"] else "冻结件为纯文本列表·qid 字段缺位＝qid 层结构性 ∅（如实注·以文本层为实质核）",
                "text_overlap_n": len(it), "text_overlap_sample": it[:5]}
            if iq or it:
                report["ok"] = False
        report["tasksets"].append(entry)
    report["verdict"] = "交集全 ∅" if report["ok"] else "交集非 ∅"
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--taskset", action="append", default=[])
    ap.add_argument("--frozen-dir", default=FROZEN_DIR_DEFAULT)
    ap.add_argument("--out", required=True)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--pins-file", default=None, help="仅 selftest 合成冻结件用：{train,dev,probes}→sha16；真件用内置在册载值")
    a = ap.parse_args()
    if a.selftest:
        d = tempfile.mkdtemp(prefix="c3_heldout_tiny_")
        fd = os.path.join(d, "frozen")
        os.makedirs(fd)
        pins = {}
        for name in FROZEN_PINS:
            with open(os.path.join(fd, name + ".json"), "w") as f:
                json.dump(["tiny frozen text %s" % name, "another frozen line"], f)
            pins[name] = sha16(os.path.join(fd, name + ".json"))
        pins_file = os.path.join(d, "tiny_pins.json")      # 合成件指纹门（真件指纹门 0 改）
        with open(pins_file, "w") as f:
            json.dump(pins, f)
        pos = os.path.join(d, "tiny_pos.jsonl")
        neg = os.path.join(d, "tiny_neg.jsonl")

        def row(qid, q):
            return json.dumps({"qid": qid, "question": q,
                               "choices": [{"label": "A", "text": "opt a"}, {"label": "B", "text": "opt b"}]})

        with open(pos, "w", encoding="utf-8") as f:
            for i in range(3):
                f.write(row(i, "held-out question %d" % i) + "\n")
        with open(neg, "w", encoding="utf-8") as f:
            for i in range(3):
                # 注入交集（空白/大小写扰动·归一后应命中冻结件 "tiny frozen text train"）
                f.write(row(i, "TINY  frozen   TEXT train" if i == 1 else "held-out question %d" % i) + "\n")
        base = [sys.executable, os.path.abspath(__file__), "--frozen-dir", fd, "--pins-file", pins_file]
        cp_pos = subprocess.run(base + ["--out", os.path.join(d, "pos_report.json"), "--taskset", pos],
                                capture_output=True, text=True)
        cp_neg = subprocess.run(base + ["--out", os.path.join(d, "neg_report.json"), "--taskset", neg],
                                capture_output=True, text=True)
        summ = {"schema": "c3_heldout_selftest_v1", "tmpdir": d,
                "positive": {"rc": cp_pos.returncode, "stdout_tail": cp_pos.stdout[-200:], "stderr_tail": cp_pos.stderr[-200:]},
                "negative": {"rc": cp_neg.returncode, "stdout_tail": cp_neg.stdout[-200:], "stderr_tail": cp_neg.stderr[-200:]},
                "expected": {"positive_rc": 0, "negative_rc": 2},
                "pass": cp_pos.returncode == 0 and cp_neg.returncode == 2}
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, "tiny_selftest_summary.json"), "w", encoding="utf-8") as f:
            json.dump(summ, f, ensure_ascii=False, indent=1)
        print("selftest pos_rc=%d neg_rc=%d pass=%s" % (cp_pos.returncode, cp_neg.returncode, summ["pass"]))
        return 0 if summ["pass"] else 2
    if not a.taskset:
        fail("须给 --taskset")
    pins = json.load(open(a.pins_file)) if a.pins_file else None
    rep = check(a.taskset, a.frozen_dir, pins)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    rc = RC_OK if rep["ok"] else RC_FAIL
    print("rc=%d verdict=%s tasksets=%d out=%s" % (rc, rep["verdict"], len(rep["tasksets"]), a.out))
    return rc


if __name__ == "__main__":
    sys.exit(main())
