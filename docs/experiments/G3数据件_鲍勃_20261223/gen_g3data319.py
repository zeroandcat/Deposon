# -*- coding: utf-8 -*-
"""gen_g3data319.py — 队319 G3 运行器（run_pr_outlook318.py）cuda 径三数据件生成（鲍勃·纯案头·0 机面 0 下载）

生成规则（逐条承引在册散件·0 席侧自造文本）：
  train.json  = 冒烟档预注册件 data.train_text（2 句·逐字）——与第2轮运行器 run_pr_cell_r2_276c.py L485／318 件 L496 同一拼接形制
  dev.json    = data_split.json split.dev.texts（6 句·逐字·eval_set_x8 idx 0–5）——final_test 2 句（idx 6–7）按在册隔离规则 0 读取
  probes.json = nl_probes.json probes[*].text（50 句·逐字取 text 字段）——318 件 L506/L611 以字符串直送分词器
源件指纹不符即 fail-loud（rc=2）·0 补造。输出 UTF-8·ensure_ascii=False·indent=1·末尾换行＝确定性可复现。
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
SRC = [
    ("smoke_prereg", os.path.join(os.path.dirname(EXP), "agents", "6af676c5ba1be9017e5fe8c7", "win_fix175_20261220",
                                  "dryrun", "work_cell175", "m152", "prereg", "PR_CELL_1_prereg_m152.json"), "782b156a9e18446a"),
    ("data_split", os.path.join(EXP, "PR_CELL正式环读数_鲍勃_20261220_r2", "prereg", "data_split.json"), "dde1a8bf28a949cc"),
    ("nl_probes", os.path.join(EXP, "PR_CELL正式环读数_鲍勃_20261220_r2", "prereg", "nl_probes.json"), "57dcbbae9c5889fb"),
]


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def main():
    objs = {}
    for name, path, want in SRC:
        if not os.path.exists(path):
            print("FAIL-LOUD rc=2: 源件缺位 %s" % name); sys.exit(2)
        got = sha16(path)
        if got != want:
            print("FAIL-LOUD rc=2: 源件指纹漂移 %s %s!=%s" % (name, got, want)); sys.exit(2)
        with open(path, encoding="utf-8") as f:
            objs[name] = json.load(f)
    sp, ds, np_ = objs["smoke_prereg"]["data"], objs["data_split"], objs["nl_probes"]
    # 训练文本集 sha 规则核（承 276c 件 L236 同式·sha256 of '\n'.join(train_text) utf-8）
    if hashlib.sha256("\n".join(ds["train_text"]).encode()).hexdigest() != ds["train_text_sha256"]:
        print("FAIL-LOUD rc=2: 训练文本集 sha 不合"); sys.exit(2)
    if sp["train_text"] != ds["train_text"]:
        print("FAIL-LOUD rc=2: 冒烟档 train_text 与 data_split.train_text 不同集"); sys.exit(2)
    dev6 = ds["split"]["dev"]["texts"]
    if dev6 != [sp["eval_set_x8"][i] for i in ds["split"]["dev"]["eval_set_x8_idx"]]:
        print("FAIL-LOUD rc=2: data_split.dev.texts 与 eval_set_x8 idx 0–5 不同集"); sys.exit(2)
    if sp["eval_anchor_index"] != 0:
        print("FAIL-LOUD rc=2: eval_anchor_index≠0（318 件 D 读出锚 dev0）"); sys.exit(2)
    out = {"train": list(sp["train_text"]), "dev": list(dev6), "probes": [p["text"] for p in np_["probes"]]}
    for k in ("train", "dev", "probes"):
        if not out[k] or not all(isinstance(t, str) and t.strip() for t in out[k]):
            print("FAIL-LOUD rc=2: %s 件含空串/非字符串/空表" % k); sys.exit(2)
        with open(os.path.join(HERE, k + ".json"), "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(out[k], ensure_ascii=False, indent=1) + "\n")
    print("rc=0 train=%d dev=%d probes=%d" % (len(out["train"]), len(out["dev"]), len(out["probes"])))


if __name__ == "__main__":
    main()
