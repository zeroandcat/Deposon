#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队429｜cp_interval429 已知值自检（鲍勃·纯案头·〔实跑〕·不合 rc=2）

下界＋上界逐值对表 scipy.stats.beta.ppf（容差 1e-6）＋与骨架 295 旧码值并排（旧码只读加载实跑·旧值逐字留档）。
出口：cp_selfcheck_429.json（本包内·0 覆盖守卫）。本地脚本名 0 与标准库同名。
"""
import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_ROOT = os.path.dirname(HERE)
SKEL = os.path.join(EXP_ROOT, "PR_展望06B4B_预注册_鲍勃_20261223", "run_pr_outlook295.py")
SKEL_SHA16 = "eb72b753e5817f5e"
OUT = os.path.join(HERE, "cp_selfcheck_429.json")
TOL = 1e-6
CASES = [(24, 80), (20, 80), (79, 80), (0, 80), (80, 80), (0, 40), (40, 40)]


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    if os.path.exists(OUT):
        sys.stderr.write("FAIL-LOUD rc=2: 出口件 0 覆盖守卫 %s\n" % OUT)
        return 2
    from scipy.stats import beta
    if sha16(SKEL) != SKEL_SHA16:
        sys.stderr.write("FAIL-LOUD rc=2: 骨架指纹漂移\n")
        return 2
    old = load(SKEL, "skel295_readonly")
    new = load(os.path.join(HERE, "stats_patch429.py"), "stats_patch429")
    rows, n_ok = [], 0
    for k, n in CASES:
        o = old.cp_interval(k, n)
        c = new.cp_interval429(k, n)
        a = 0.05 / 2
        ref = [0.0 if k == 0 else float(beta.ppf(a, k, n - k + 1)), 1.0 if k == n else float(beta.ppf(1 - a, k + 1, n - k))]
        ok = all(abs(c[i] - ref[i]) < TOL for i in (0, 1)) and abs(c[1] - o[1]) < 1e-12
        n_ok += int(ok)
        rows.append({"k/n": "%d/%d" % (k, n), "old_lo": o[0], "old_hi": o[1], "new_lo": c[0], "new_hi": c[1],
                     "scipy_ref": ref, "abs_err_new_vs_scipy": [abs(c[0] - ref[0]), abs(c[1] - ref[1])],
                     "old_lo_abs_err": abs(o[0] - ref[0]), "hi_equal_old": abs(c[1] - o[1]) < 1e-12, "ok": ok})
    rec = {"item": "cp_interval429 已知值自检（队429）", "tol": TOL, "skeleton_sha16": SKEL_SHA16,
           "stats429_sha16": sha16(os.path.join(HERE, "stats_patch429.py")), "n_ok": n_ok, "n": len(CASES),
           "rows": rows, "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    json.dump(rec, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for r in rows:
        print("%-6s old=[%.6f,%.6f] new=[%.6f,%.6f] scipy=%s ok=%s" % (r["k/n"], r["old_lo"], r["old_hi"], r["new_lo"], r["new_hi"],
              ["%.6f" % x for x in r["scipy_ref"]], r["ok"]))
    print("rc_table %d/%d" % (n_ok, len(CASES)))
    return 0 if n_ok == len(CASES) else 2


if __name__ == "__main__":
    sys.exit(main())
