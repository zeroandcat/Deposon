#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队458｜C4 `--c1-verdict-file` 硬门链侧预检（鲍勃·纯案头 CPU·0 模型）·语义照录 run_c4_confirm394.py gate_c1_validity L107–120：
validity_verdict=pass ∧ 同目录 exit_rc.json rc=0 方续（rc=0）·否则拒点火如实列（rc=4）·件读取/解析异常（rc=2）。
运行器内同门照常行使（本件＝链侧预检·0 替代 0 绕过）。stdout＝{"file","validity_verdict","exit_rc","pass","note"}。本地脚本名 0 与标准库同名。"""
import json
import os
import sys


def main():
    if len(sys.argv) != 2:
        sys.stderr.write("FAIL-LOUD rc=2: usage <verdict_file>\n")
        return 2
    vf = sys.argv[1]
    rec = {"file": vf, "validity_verdict": None, "exit_rc": None, "pass": False}
    ex = os.path.join(os.path.dirname(os.path.abspath(vf)), "exit_rc.json")
    try:
        if not vf or not os.path.exists(vf):
            rec["note"] = "verdict 件缺位→拒点火"
            print(json.dumps(rec, ensure_ascii=False)); return 4
        rec["validity_verdict"] = json.load(open(vf, encoding="utf-8")).get("validity_verdict")
        rec["exit_rc"] = json.load(open(ex, encoding="utf-8")).get("rc") if os.path.exists(ex) else None
    except (OSError, ValueError) as e:
        rec["note"] = "读取/解析异常 %s" % type(e).__name__
        print(json.dumps(rec, ensure_ascii=False)); return 2
    if rec["validity_verdict"] != "pass" or rec["exit_rc"] != 0:
        rec["note"] = "C1 同型有效性门未达→拒点火"
        print(json.dumps(rec, ensure_ascii=False)); return 4
    rec["pass"] = True; rec["note"] = "pass ∧ exit_rc=0"
    print(json.dumps(rec, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
