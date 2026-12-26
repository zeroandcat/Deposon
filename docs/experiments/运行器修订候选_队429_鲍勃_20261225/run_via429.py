#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队429｜393 系运行器内存态改指启动器（鲍勃·纯案头·修订候选·生效采认归主控〔A.45〕）

用法＝python3 run_via429.py --runner <393 系运行器路径> --provenance-out <出处件目录> [运行器原参数（含其自身 --out）...]
做法＝读入 393 系运行器源码（文件 0 触）→仅把「共用补丁件 runner_patch393.py」的加载路径 1 处（正则命中数须＝1·否则 rc=2）
      在内存态改指本包 runner_patch429.py→经 exec 以原 __file__ 执行（HERE／EXP_ROOT 解析同原）。
效果＝该运行器经补丁件取得的 r337 模块·其骨架 cp_interval 调用改走 cp_interval429；其余代码逐字＝原运行器。
如实列（主控采认前须知）＝①运行器出口件内 runner_sha16＝原 393 系文件指纹（字段取自 __file__·实际执行码＝内存态改指版）
      →实际执行码以本启动器落盘的 provenance_429.json 为准；②b4 臂设备缺陷不在本启动器修订范围（C2 请用 run_c2_cross429.py）。
本地脚本名 0 与标准库同名。
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PATCH429 = os.path.join(HERE, "runner_patch429.py")
PAT = re.compile(r'os\.path\.join\(\w+, "runner_patch393\.py"\)')


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runner", required=True)
    ap.add_argument("--provenance-out", required=True, help="provenance_429.json 落盘目录（与运行器 --out 异名·[修正·自错] 原用 --out 与运行器同名参数被 argparse 重复消费→运行器落默认目录")
    a, rest = ap.parse_known_args()
    hits = PAT.findall(open(a.runner, encoding="utf-8").read())
    if len(hits) != 1:
        sys.stderr.write("FAIL-LOUD rc=2: 补丁件加载位命中数=%d（须=1）%s\n" % (len(hits), hits))
        return 2
    src = open(a.runner, encoding="utf-8").read().replace(hits[0], 'os.path.abspath(%r)' % PATCH429)
    os.makedirs(a.provenance_out, exist_ok=True)
    rec = {"item": "393 系运行器内存态改指出处（队429·run_via429）", "runner_file": os.path.abspath(a.runner),
           "runner_file_sha16": sha16(a.runner), "replaced_expr": hits[0], "replacement": "os.path.abspath(%r)" % PATCH429,
           "runner_patch429_sha16": sha16(PATCH429),
           "stats_patch429_sha16": sha16(os.path.join(HERE, "stats_patch429.py")),
           "argv_rest": rest, "note": "出口件 runner_sha16＝原 393 系文件指纹；实际执行码＝内存态改指版（以本件为准）",
           "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    sys.argv = [os.path.abspath(a.runner)] + rest
    rc, note = 0, ""
    try:
        exec(compile(src, os.path.abspath(a.runner), "exec"), {"__name__": "__main__", "__file__": os.path.abspath(a.runner)})
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else (0 if e.code is None else 2)
        note = "SystemExit"
    rec.update({"rc": rc, "note_exit": note, "t_end": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
    with open(os.path.join(a.provenance_out, "provenance_429.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
    return rc


if __name__ == "__main__":
    sys.exit(main())
