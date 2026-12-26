#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队458｜C3 臂清单逐臂 ignitable 过滤器（鲍勃·纯案头 CPU·0 模型）。
用法＝python3 c3_ignitable_filter458.py <清单件 json> <子集输出 json>
读法＝arms[] 逐臂读顶层键 `ignitable`·仅 ignitable is True 的臂进子集（其余键逐字保留·0 硬编码 0 改写）；子集顶层 ignitable=（子集臂数＞0）。
stdout＝{"n_total","n_ignitable","names"}；清单缺 arms 列表／JSON 解析失败→rc=2。本地脚本名 0 与标准库同名。"""
import json
import sys


def main():
    if len(sys.argv) != 3:
        sys.stderr.write("FAIL-LOUD rc=2: usage <manifest> <subset_out>\n")
        return 2
    try:
        m = json.load(open(sys.argv[1], encoding="utf-8"))
        arms = m["arms"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.stderr.write("FAIL-LOUD rc=2: manifest read %s\n" % type(e).__name__)
        return 2
    keep = [a for a in arms if a.get("ignitable") is True]
    sub = dict(m)
    sub["arms"] = keep
    sub["ignitable"] = bool(keep)
    sub["subset_of_队458"] = "chain458 逐臂 ignitable=true 子集·源件 arms 逐字保留"
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        json.dump(sub, f, ensure_ascii=False, indent=1)
    print(json.dumps({"n_total": len(arms), "n_ignitable": len(keep), "names": [a.get("name") for a in keep]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
