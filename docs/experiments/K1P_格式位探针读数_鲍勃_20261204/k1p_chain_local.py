#!/usr/bin/env python3
# k1p_chain.py — K1′ fresh-run 双跑＋格式位提取＋滤规则对比＋P2 汇编（外层·鲍勃·2026-12-04）
# 红线：探针原件 0 触 0 改 0 造字段·只读输出面形态·滤规则沿 PR_K1p 正式件 §三（先落盘后跑）
import json, os, re, subprocess, sys, hashlib, time, platform

RUNS = "/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/k1p_exec_20261204/local_runs"
PY = "/home/z/.venv/bin/python3"
def sha16(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()[:16]

def log(m): print(m, flush=True)
os.makedirs(RUNS, exist_ok=True)
os.chdir(RUNS)

# 0. 钉定面机侧复算（跑前实算·对表钉定件值）
pins = {}
MCPT="/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/b_seat_w1_1126/wt_plugin_6110448/mcp"
for n, exp, d in [("sweep1_ledger.py","d8040c125f31f78e",RUNS),("thermo_core.py","f47d4ab7700c4533",MCPT),
               ("irreversible_executor.py","d2189f2c4f1e585e",MCPT),("probe_r2_cpu.py","3f4949ae9a4d3c20",RUNS),
               ("sweep1_readings.json","c50d2b8e86adeaba",RUNS),("reveal_out.json","81cc578fd60ac883",RUNS),
               ("预注册_PR_K1p_鲍勃_成格案二K1p_20261204_正式.md", None, RUNS)]:
    p = os.path.join(d, n)
    pins[n] = {"sha16": sha16(p) if os.path.exists(p) else "MISSING", "expect": exp}
log("[pins] " + json.dumps(pins, ensure_ascii=False))
missing = [k for k,v in pins.items() if v["sha16"]=="MISSING"]
mism = [k for k,v in pins.items() if v["expect"] and v["sha16"]!=v["expect"]]
if missing: log(f"[FAIL-LOUD] 缺件: {missing}"); sys.exit(3)
if mism: log(f"[FAIL-LOUD] 指纹不符: {mism}"); sys.exit(3)
log("[pins] ALL MATCH — 双跑开")

# 1. fresh-run 双跑（同 CLI 0 参·pii 模式·外层两独立进程·同机同 shell 模板）
outs = {}
for r in ("r1","r2"):
    t0=time.time()
    cmd = f"cd {RUNS} && {PY} probe_r2_cpu.py pii out_{r}.json > stdout_{r}.txt 2>&1; echo rc=$?"
    p = subprocess.run(["bash","-c",cmd], capture_output=True, text=True, timeout=120)
    outs[r] = {"rc_line": p.stdout.strip(), "wall": round(time.time()-t0,2)}
    log(f"[run {r}] {outs[r]}")

# 2. 读输出面（0 改探针·只读）
def load(r):
    j = json.load(open(f"{RUNS}/out_{r}.json", encoding="utf-8"))
    raw = open(f"{RUNS}/out_{r}.json","rb").read()
    so = open(f"{RUNS}/stdout_{r}.txt","r",encoding="utf-8",errors="replace").read()
    return j, raw, so

fmt = {}
for r in ("r1","r2"):
    j, raw, so = load(r)
    first_line = so.strip().splitlines()[0] if so.strip() else ""
    try: first_keys = list(json.loads(first_line).keys())
    except Exception as e: first_keys = f"PARSE-FAIL:{e}"
    verdict = j.get("verdict_raw","")
    digest = j.get("p_ii_proc",{}).get("digest","")
    fmt[r] = {
      "G1_stdout_firstline_keys": first_keys,
      "G1_stdout_firstline_verbatim": first_line,
      "G2_top_keys": list(j.keys()),
      "G3_verdict_raw": verdict,
      "G3_verdict_template_ok": bool(re.fullmatch(r"PII-PROC-[0-9a-f]{16}", verdict)),
      "G4_digest_hex16_lower": bool(re.fullmatch(r"[0-9a-f]{16}", digest)),
      "G4_digest_value": digest,
      "G5_baseline_cfg_keys": list(j.get("baseline_cfg",{}).keys()),
      "G6_json_tail_byte": raw[-1:],
      "G6_indent_sample": raw.split(b"\n")[1].decode(errors="replace") if b"\n" in raw else "",
      "digest": digest,
      "FILTER1_wall_s": j.get("reading",{}).get("wall_s"),
      "FILTER2_argv": j.get("env",{}).get("argv"),
      "FILTER3_pid": j.get("env",{}).get("pid"),
      "CMP_cpu_count": j.get("env",{}).get("cpu_count"),
      "CMP_reading_full": j.get("reading",{}),
      "CMP_pins": j.get("pins"), "CMP_pins_expect": j.get("pins_expect"),
      "CMP_expect_digest": j.get("expect_digest"),
      "CMP_p_ii_proc": j.get("p_ii_proc"),
    }

# 3. 对比（全量对比位 0 滤·滤位单列）
def cmpv(a,b): return a==b
cmp_rows = []
def row(name, filt, ok):
    cmp_rows.append({"field": name, "class": ("FILTER" if filt else "COMPARE"), "equal": ok})
for k in ["G1_stdout_firstline_keys","G1_stdout_firstline_verbatim","G2_top_keys","G3_verdict_raw",
          "G3_verdict_template_ok","G4_digest_hex16_lower","G4_digest_value","G5_baseline_cfg_keys",
          "G6_json_tail_byte","G6_indent_sample"]:
    row(k, False, cmpv(fmt["r1"][k], fmt["r2"][k]))
row("digest", False, fmt["r1"]["digest"]==fmt["r2"]["digest"])
for k in ["CMP_cpu_count","CMP_pins","CMP_pins_expect","CMP_expect_digest","CMP_p_ii_proc"]:
    row(k, False, cmpv(fmt["r1"][k], fmt["r2"][k]))
rd1, rd2 = fmt["r1"]["CMP_reading_full"], fmt["r2"]["CMP_reading_full"]
reading_fields_equal = {}
for k in sorted(set(list(rd1.keys())+list(rd2.keys()))):
    if k == "wall_s": continue  # FILTER1
    reading_fields_equal[k] = rd1.get(k)==rd2.get(k)
    row("reading."+k, False, reading_fields_equal[k])
cmp_out = {"G1..G6+full": all(r["equal"] for r in cmp_rows if r["class"]=="COMPARE"),
           "rows": cmp_rows,
           "filter_disclosed": {"FILTER1_wall_s": [fmt["r1"]["FILTER1_wall_s"], fmt["r2"]["FILTER1_wall_s"]],
                                 "FILTER2_argv": [fmt["r1"]["FILTER2_argv"], fmt["r2"]["FILTER2_argv"]],
                                 "FILTER3_pid": [fmt["r1"]["FILTER3_pid"], fmt["r2"]["FILTER3_pid"]]}}
log("[cmp] all_compare_equal=" + str(cmp_out["G1..G6+full"]))
if not cmp_out["G1..G6+full"]:
    log("[FILTER-OUT 差异位原样登记] " + json.dumps([r for r in cmp_rows if not r["equal"]], ensure_ascii=False))

# 4. K1′-P2 汇编位（reveal 失格读数族·只登记 0 跨层代比）
rev = json.load(open(f"{RUNS}/reveal_out.json", encoding="utf-8"))
p2 = {"note": "单列汇编·0 跨层代比·只登记", "reveal_sha16": sha16(f"{RUNS}/reveal_out.json"),
      "reveal_keys": list(rev.keys()),
      "reveal_0of12_positions": [str(k) for k,v in (rev.items() if isinstance(rev,dict) else []) if "0/12" in json.dumps(v)],
      "reveal_8of12_positions": [str(k) for k,v in (rev.items() if isinstance(rev,dict) else []) if "8/12" in json.dumps(v)],
      "k1p_format_reading_side": {"G3_verdict_template": fmt["r1"]["G3_verdict_raw"]}}

# 5. 材料位件落盘
mat = {"schema":"k1p_format_probe_v1","prereg":"PR_K1p_20261204_正式","seat":"鲍勃-实验分析师",
       "executed_at": time.strftime("%F %T %z"), "machine":"local_workstation_cpu","python":PY,
       "runs": outs, "pins_runside": pins, "format_readings": fmt,
       "P1_compare": cmp_out, "P2_assembly": p2,
       "verdict_raw_material": "K1P1-EQUAL-MATERIAL" if cmp_out["G1..G6+full"] else "K1P1-DIFF-MATERIAL",
       "judge_note": "判读方向/语义归属判定权 PI·本件只呈材料位"}
open(f"{RUNS}/K1P1_materials.json","w",encoding="utf-8").write(json.dumps(mat, ensure_ascii=False, indent=1))
log("[material] K1P1_materials.json written · verdict_raw_material=" + mat["verdict_raw_material"])
log("[chain] DONE rc=0")
