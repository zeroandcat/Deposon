#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队429｜CP 下界缺陷波及面回捞＋受影响在册读数机械复算（鲍勃·纯案头·只读扫描·读数域 0 回改·0 判读 0 定谳〔A.45〕）

(a) 运行器族扫检：experiments/ 下 *.py（repos/ 镜像副本不计）中 `cp_interval(`／`cp95` 命中→逐件列调用位口径。
(b) 读数件扫检：experiments/ 下 *.json 中 `*_cp95`／`cp95` 键径→凡同层可取 k／n 者·以正确式重算并列旧值→新值。
    产出口径判定＝旧下界与骨架旧码值逐位合（容差 1e-12）者标「骨架旧码产出」·否则标「他径（scipy／上界键）」。
    仅机械对位；所判门仅并列原文门值·旧判→新判＝纯布尔对照·定谳归主控。
本地脚本名 0 与标准库同名。
"""
import glob
import importlib.util
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
PKG = os.path.join(EXP, "运行器修订候选_队429_鲍勃_20261225")
SKEL = os.path.join(EXP, "PR_展望06B4B_预注册_鲍勃_20261223", "run_pr_outlook295.py")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def walk(o, hits, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            hits.append((path + "/" + str(k), k, o, v))
            walk(v, hits, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, hits, path + "[%d]" % i)


def main():
    old = load(SKEL, "skel295_ro")
    new = load(os.path.join(PKG, "stats_patch429.py"), "st429")
    py_rows = []
    pat = re.compile(r"cp_interval\(|cp95")
    for f in sorted(glob.glob(os.path.join(EXP, "**", "*.py"), recursive=True)):
        if os.sep + "repos" + os.sep in f or "__pycache__" in f:
            continue
        for i, line in enumerate(open(f, encoding="utf-8", errors="replace"), 1):
            if pat.search(line) and not line.lstrip().startswith("#"):
                py_rows.append({"file": os.path.relpath(f, EXP), "line": i, "text": line.strip()[:160]})
    rd_rows, files_hit, files_scan = [], set(), 0
    for f in sorted(glob.glob(os.path.join(EXP, "**", "*.json"), recursive=True)):
        if os.sep + "repos" + os.sep in f or "__pycache__" in f:
            continue
        files_scan += 1
        try:
            j = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        hits = []
        walk(j, hits)
        for path, k, parent, v in hits:
            if not re.search(r"cp95", str(k)) or not (isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v)):
                continue
            files_hit.add(f)
            pref = re.sub(r"cp95.*$", "", str(k)).rstrip("_")
            k_ = parent.get(pref + "_k", parent.get("k"))
            n_ = parent.get("n")
            row = {"file": os.path.relpath(f, EXP), "key_path": path, "old": v, "k": k_, "n": n_}
            dry = ("dryrun" in f) or ("非读数" in f) or ("tiny" in f) or ("dry" in os.path.basename(f))
            if isinstance(k_, int) and isinstance(n_, int) and 0 <= k_ <= n_:
                o = old.cp_interval(k_, n_)
                c = new.cp_interval429(k_, n_)
                row.update({"old_code": o, "new": c, "lower_from_skeleton_old_code": abs(o[0] - v[0]) < 1e-12,
                            "upper_equal": abs(o[1] - v[1]) < 1e-12, "non_reading_dryrun_path": dry,
                            "lower_changed": abs(c[0] - v[0]) > 1e-9})
            else:
                row.update({"old_code": None, "new": None, "lower_from_skeleton_old_code": None, "note": "同层无 k/n→不可机械复算（多为上界单值键或他径）",
                            "non_reading_dryrun_path": dry})
            rd_rows.append(row)
    out = {"item": "CP 下界缺陷波及面回捞（队429·机械件·0 判读）", "skeleton_sha16": "eb72b753e5817f5e",
           "py_files_scanned_note": "experiments/**/*.py（repos/ 与 __pycache__ 不计）", "py_hits": py_rows,
           "json_files_scanned": files_scan, "json_files_with_cp95_key": len(files_hit), "reading_key_hits": rd_rows,
           "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    json.dump(out, open(os.path.join(HERE, "cp_blast_radius_429.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("py hits", len(py_rows), "json scanned", files_scan, "files hit", len(files_hit), "key hits", len(rd_rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
