# diag_zero397.py — 队397·work_contrast238 零区间 86 字段成因诊断（纯案头 CPU·只读读数域·0 触原件）
import json, hashlib, math, re, sys, os, ast, glob
import numpy as np, scipy.stats as sps
ROOT = "/home/z/my-project"
HERE = os.path.dirname(os.path.abspath(__file__))
RUNNER = ROOT + "/experiments/PR_CONTRAST_runner_鲍勃_20261221/run_pr_contrast237.py"
READ = ROOT + "/experiments/PR_CONTRAST读数_机2_鲍勃_20261221_终稿/work_contrast238/readings"
SCAN = ROOT + "/agents/6af676c5ba1be9017e5fe8c7/win_ci392_20261224/wave_scan_out.json"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
src = open(RUNNER, encoding="utf-8").read().split("\n")
# 纯函数段逐字装载（L199–L268·PURE SECTION·0 改写）
pure = "\n".join(src[198:268])
ns = {"np": np, "sps": sps, "math": math, "re": re}
exec(compile(pure, "r237_pure_L199_268", "exec"), ns)
paired, agree, label_of = ns["paired"], ns["agree"], ns["label_of"]
def fbody_sha(name):
    t = ast.parse("\n".join(src))
    for n in t.body:
        if isinstance(n, ast.FunctionDef) and n.name == name:
            return hashlib.sha256(ast.get_source_segment("\n".join(src), n).encode()).hexdigest()[:16]
CR = json.load(open(READ + "/contrast_readings.json"))
ST = json.load(open(READ + "/stats.json"))
probes, R = CR["probes"], CR["states"]
PAIRS = [[ [p["id"] for p in probes].index(a), [p["id"] for p in probes].index(b)] for a, b in CR["pairs_I1"]]
TEMPS, T_MAIN, ARMS = [0.3, 0.7, 1.0], 0.7, ["B_ALL", "B_M", "B_C", "B_T"]
I2_ONLY, RATE = ("B_T", "B_ALL"), ("I-1", "I-2")
def ind_I1(s): return [1.0 if label_of(R[s]["greedy"][a]) == label_of(R[s]["greedy"][b]) else 0.0 for a, b in PAIRS]
def ind_I2(s, T): return [agree(R[s]["samp"][("%g" % T if T != 1.0 else "1.0")][i]) for i in range(len(probes))]
def ind_I3(s): return list(R[s]["js"])
def ind_I4(s): return [R[s]["nll"][i] - R["base"]["nll"][i] for i, g in enumerate([p["group"] for p in probes]) if g == "para"]
def inds(s):
    d = {"I-1": ind_I1(s), "I-3": None if s == "B_T" else ind_I3(s), "I-4": None if s == "B_T" else ind_I4(s)}
    for T in TEMPS: d["I-2@T=%g" % T] = ind_I2(s, T)
    return d
I_of = {s: inds(s) for s in ["A0", "cell_on", "cell_off", "sham"] + ARMS}
IND = ["I-1", "I-3", "I-4"] + ["I-2@T=%g" % T for T in TEMPS]
# 重建每个统计位对应的差向量（镜像 runner L663–676 的 diff 构造）
def diffs():
    out = {}
    for k in IND:
        on, off, shm = I_of["cell_on"][k], I_of["cell_off"][k], I_of["sham"][k]; bk = k.split("@")[0]
        out[("G0", k)] = [a - b for a, b in zip(on, off)]
        out[("G0_cell_on_vs_sham", k)] = [a - b for a, b in zip(on, shm)]
        for s in ARMS:
            if k in ("I-3", "I-4") and s == "B_T": continue
            if bk == "I-2" and s not in I2_ONLY: continue
            cv, a0 = I_of[s][k], I_of["A0"][k]
            out[("faceA." + s, k)] = [a - b for a, b in zip(cv, a0)]
            out[("faceB." + s, k)] = [a - b for a, b in zip(on, cv)]
    return out
D = diffs()
def get(sec, k): return ST
# stats 树遍历：凡含 ci95 的配对统计位全部复算
def nodes(o, path=()):
    if isinstance(o, dict):
        if "ci95" in o and "ci90" in o and "n" in o: yield path, o, False
        elif "A_equiv" in o and "ci95" in o: yield path, o, True
        for k, v in o.items():
            if isinstance(v, dict): yield from nodes(v, path + (k,))
rec = []; allc = match = 0; aeq_all = aeq_match = 0
for path, o, is_ae in nodes(ST):
    key = (path[0], path[1]) if len(path) == 2 else (".".join(path[:2]), path[2])
    if key not in D: rec.append({"key": ".".join(path), "status": "no_diff_vector"}); continue
    st = paired(D[key])
    if is_ae:
        aeq_all += 1; ok = (st["ci95"] == o["ci95"] and st["mean"] == o["mean"] and (st["ci95"][1] < 0.05 or True) and o["A_equiv"] == bool(abs(st["mean"]) < o["bound"] and (st["ci95"][1] < 0.05 if path[2].split("@")[0] in RATE else True)))
        aeq_match += bool(ok)
        rec.append({"key": ".".join(path), "sec": key[0], "ind": key[1], "n": st["n"], "df": st["n"] - 1, "mean": st["mean"], "sd": st["sd"], "se": st["se"], "degenerate": st["degenerate"], "ci95": o["ci95"], "ci90": st["ci90"],
                    "zero_ci": o["ci95"] == [0.0, 0.0], "n_nonzero_diff": sum(1 for v in D[key] if v != 0), "n_unique_diff": len(set(D[key])), "recompute_match": bool(ok), "A_equiv_flag": o["A_equiv"]})
        continue
    allc += 1
    same = (st["n"] == o["n"] and all(abs(st[f] - o[f]) <= 1e-12 for f in ("mean", "sd", "se")) and st["ci95"] == o["ci95"] and st["ci90"] == o["ci90"] and st["degenerate"] == o.get("degenerate"))
    match += bool(same)
    x = D[key]
    rec.append({"key": ".".join(path), "sec": key[0], "ind": key[1], "n": st["n"], "df": st["n"] - 1, "mean": st["mean"], "sd": st["sd"], "se": st["se"], "degenerate": st["degenerate"],
                "ci95": o["ci95"], "ci90": o["ci90"], "zero_ci": (o["ci95"] == [0.0, 0.0] and o["ci90"] == [0.0, 0.0]), "n_nonzero_diff": sum(1 for v in x if v != 0), "n_unique_diff": len(set(x)),
                "recompute_match": bool(same), "verdict": o.get("verdict")})
scan = json.load(open(SCAN))
hits = [h for h in scan["hits"] if "work_contrast238" in h["file"]]
keys86 = sorted(set(h["key"].lstrip(".") for h in hits))
by = {r["key"]: r for r in rec if "n" in r}
assert len(by) == len([r for r in rec if "n" in r]), "key collision"
assert all(k.rsplit(".",1)[0] in by for k in keys86), "86 清单键有不在复算位者"
assert sorted(k + ".ci95" for k in by if by[k]["zero_ci"]) == [k for k in keys86 if k.endswith(".ci95")], "零区间 ci95 位集合 ≠ 清单"
assert sorted(k + ".ci90" for k in by if by[k]["zero_ci"] and "A_equiv_flag" not in by[k]) == [k for k in keys86 if k.endswith(".ci90")], "零区间 ci90 位集合 ≠ 清单"
print("NODES", len(by), sum(1 for r in by.values() if "A_equiv_flag" in r), sum(1 for r in by.values() if r["zero_ci"]))
assert all((by[k.rsplit(".",1)[0]]["ci95"] if k.endswith("ci95") else by[k.rsplit(".",1)[0]]["ci90"]) == [0.0, 0.0] for k in keys86)
reg = []
for kk in keys86:
    parts = kk.split("."); base = by.get(kk.rsplit(".", 1)[0])
    row = {"key": kk, "file_hits": [h["file"].split("/")[-1] for h in hits if h["key"].lstrip(".") == kk]}
    if base:
        lvl = kk.rsplit(".", 1)[1]; val = base["ci95"] if lvl == "ci95" else base["ci90"]
        row.update({k: base[k] for k in ("sec", "ind", "n", "df", "degenerate", "n_nonzero_diff", "n_unique_diff", "recompute_match")}); row["level"] = lvl; row["value"] = val; row["is_A_equiv"] = "A_equiv_flag" in base
    reg.append(row)
# 未出现在 86 清单但同为 [0,0] 的位（如 A_equiv.ci95 已含；核对全集）
extra = [r["key"] for r in rec if r.get("zero_ci") and (r["key"] + ".ci95") not in keys86]
nonzero86 = [r["key"] for r in rec if (r["key"] + ".ci95") in keys86 and not r.get("zero_ci")]
grp = {}
for r in reg:
    if "n" not in r: continue
    k_ = (r["ind"], r["degenerate"], r["n"]); grp[k_] = grp.get(k_, 0) + 1
# 成因原料：各零区间的两侧取值分布
def dist(v): 
    u = sorted(set(v)); return {repr(round(x, 6)): sum(1 for y in v if y == x) for x in u}
cause = {}
for r in reg:
    if "n" not in r: continue
    sec, ind = r["sec"], r["ind"]; cause_key = sec + "|" + ind
    if cause_key in cause: continue
    a = {"G0": ("cell_on", "cell_off"), "G0_cell_on_vs_sham": ("cell_on", "sham")}.get(sec, None)
    if a is None:
        arm = sec.split(".")[1]
        a = (arm, "A0") if sec.startswith("faceA") else ("cell_on", arm)
    cause[cause_key] = {"pair": a, "left_dist": dist(I_of[a[0]][ind]), "right_dist": dist(I_of[a[1]][ind])}
out = {"runner": os.path.relpath(RUNNER, ROOT), "runner_sha16": sha(RUNNER)[:16], "paired_body_sha16": fbody_sha("paired"), "agree_body_sha16": fbody_sha("agree"),
       "stats_sha16": sha(READ + "/stats.json")[:16], "contrast_stats_sha16": sha(READ + "/contrast_stats.json")[:16], "readings_sha16": sha(READ + "/contrast_readings.json")[:16],
       "n_stats_nodes_recomputed": allc, "n_match": match, "n_mismatch": allc - match, "n_aequiv_nodes": aeq_all, "n_aequiv_match": aeq_match, "mismatch_keys": [r["key"] for r in rec if r.get("recompute_match") is False],
       "wave_scan_hits_in_domain": len(hits), "n_files": sorted(set(h["file"].split("/")[-1] for h in hits)), "n_distinct_keys": len(keys86), "n_stat_nodes_total": len(by), "n_zero_nodes": sum(1 for r in by.values() if r["zero_ci"]),
       "n_distinct_keys_with_A_equiv": sum(1 for k in keys86 if k.endswith("A_equiv.ci95")),
       "group_counts": [{"ind": k[0], "degenerate": k[1], "n": k[2], "df": k[2] - 1, "fields": v} for k, v in sorted(grp.items(), key=lambda kv: (-kv[1], kv[0]))],
       "all_degenerate_zero": all(r.get("degenerate") == "zero" for r in reg), "n_registry_rows": len(reg), "n_registry_rows": len(reg), "n_registry_with_node": sum(1 for r in reg if "n" in r), "all_recompute_match": all(r.get("recompute_match") for r in reg if "n" in r) and all(r.get("n") for r in reg),
       "zero_ci_nodes_not_in_86": extra, "in_86_but_not_zero": nonzero86, "registry": reg, "cause_dist": cause, "all_nodes": rec}
json.dump(out, open(HERE + "/diag_zero397_out.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: out[k] for k in ("runner_sha16", "paired_body_sha16", "agree_body_sha16", "n_stats_nodes_recomputed", "n_match", "n_mismatch", "wave_scan_hits_in_domain", "n_distinct_keys", "n_distinct_keys_with_A_equiv", "all_degenerate_zero", "all_recompute_match", "zero_ci_nodes_not_in_86")})
for g in out["group_counts"]: print(g)
for k, v in cause.items(): print(k, v)

# ---- ③ 同函数族与同签名扫检（experiments/**/*.json 机械扫·只读·命中件读数 0 改） ----
import collections
def func_bodies(path, name):
    try: t = ast.parse(open(path, encoding="utf-8").read())
    except Exception: return []
    return [hashlib.sha256(ast.get_source_segment(open(path, encoding="utf-8").read(), n).encode()).hexdigest()[:16] for n in ast.walk(t) if isinstance(n, ast.FunctionDef) and n.name == name]
fam = collections.defaultdict(list); nct = collections.defaultdict(list)
for py in glob.glob(ROOT + "/experiments/**/*.py", recursive=True):
    for h in func_bodies(py, "paired"): fam[h].append(os.path.relpath(py, ROOT))
    for h in func_bodies(py, "d_ci_nct"): nct[h].append(os.path.relpath(py, ROOT))
REF = {"r336 缺陷体": "b2426af98064107f", "PR_CELL r2 正确体": "6fc77e09d121fcee", "r337": "8d253f3bfd1aea4d"}
deg_files = collections.Counter(); deg_true = 0; n_json = 0; bad = 0
for j in glob.glob(ROOT + "/experiments/**/*.json", recursive=True):
    if os.path.abspath(j).startswith(HERE + os.sep): continue   # 本诊断域自身 0 入扫检（自污染防）
    n_json += 1
    try: txt = open(j, encoding="utf-8").read()
    except Exception: bad += 1; continue
    if '"degenerate": "zero"' in txt:
        deg_true += 1; deg_files[os.path.relpath(os.path.dirname(j), ROOT)] += txt.count('"degenerate": "zero"')
ws_files = collections.Counter(h["file"].split("/")[1] for h in scan["hits"])
in_deg = sum(v for k, v in deg_files.items())
out["family_scan"] = {"paired_body_groups": [{"sha16": k, "n": len(v), "files": v} for k, v in fam.items()], "d_ci_nct_groups": [{"sha16": k, "n": len(v)} for k, v in nct.items()],
    "paired_sha_in_nct_ref_groups": [n_ for n_, h in REF.items() if h in fam or h == out["paired_body_sha16"]],
    "json_scanned": n_json, "unreadable": bad, "files_with_degenerate_zero": deg_true, "degenerate_zero_fields_total": in_deg,
    "dirs": [{"dir": k, "fields": v} for k, v in deg_files.most_common()], "own_dir_excluded": True}
json.dump(out, open(HERE + "/diag_zero397_out.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out["family_scan"], ensure_ascii=False)[:1500])
