# -*- coding: utf-8 -*-
"""regress237_vs_236.py — 队237 确定性回归核〔kimi Q6-1 修补采纳〕：同模板同 profile（dryrun236/here_T1＝runner 236 产物 vs dryrun237/here_T1＝runner 237 产物）
逐键比对 contrast_readings.json（states＋7 键）与 contrast_stats.json 全键·剔除时间戳/路径/run_id 类键后 sha256 对读·0 模型互证依赖"""
import json, hashlib, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = "dryrun236/here_T1/readings/"; B = sys.argv[1] if len(sys.argv) > 1 else "dryrun237/here_T1/readings/"
SKIP = ("ts", "run_id", "dryrun_tag", "states_manifest", "state_times_s", "dryrun_prereg")
def strip(o):
    if isinstance(o, dict): return {k: strip(v) for k, v in o.items() if k not in SKIP}
    if isinstance(o, list): return [strip(x) for x in o]
    return o
h = lambda o: hashlib.sha256(json.dumps(strip(o), sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
ra = json.load(open(A + "contrast_readings.json", encoding="utf-8")); rb = json.load(open(B + "contrast_readings.json", encoding="utf-8"))
sa = json.load(open(A + "contrast_stats.json", encoding="utf-8")); sb = json.load(open(B + "contrast_stats.json", encoding="utf-8"))
rows = [("readings." + k, h(ra[k]) == h(rb[k])) for k in ("states", "probes", "pairs_I1", "retrieval_hits", "retrieval_detail", "n_zero_hit", "n_trunc", "pl_on_tokens")] + [("stats." + k, h(sa[k]) == h(sb[k])) for k in sa]
for n, ok in rows: print("%-28s same=%s" % (n, ok))
print("REGRESS237 %s pass=%d/%d" % ("PASS" if all(ok for _, ok in rows) else "FAIL", sum(ok for _, ok in rows), len(rows)))
