#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# probe_ngz2_scan.py — PR_NGZ2「凝子五维词面×读数 schema 机械在场扫描」探针件（鲍勃·2026-12-14）
# 令源：凝子案二执行窗 6b1fd73d6703a8cd307d7758（order1·主控任务书派达 2026-12-14T23:42:32）
# 口径：纯文件级机械词面扫描·0 语义判读 0 释义·0 跑 sweep1_ledger 0 import 执行器 0 触账本
#       读数原档 0 触写（全只读）·原件字节 0 改（跑前跑后指纹守恒核·判死线 §3.1）
# 词面域＝五维五词 verbatim（物质/能量/信息/时空/抽象·PI 1213 帧二·连书五词切分系机械分词候选·切分权 PI）
#       ＋英文词面候选并列登记（matter/energy/information/spacetime/space/time/abstraction·0 钉定·两读并注值域 PI）
# 直匹规则＝substring 机械面·大小写敏感·0 同义扩展 0 语义判读（扩展与否值域 PI）
# 分层＝字段名层（schema 字段域·N′1 主登记域）＋全文层（机械直匹并列登记·N′2 分层域界值面 TODO 未钉定·
#       两层计数系机械面数据并列登记·不作 N′2 判点定谳面·值域 PI·0 擅钉）
import json, hashlib, ast, re, os, sys, io

ROOT = "/home/z/my-project"
OUT = os.path.join(ROOT, "experiments/NGZ2_五维schema扫描读数_鲍勃_20261214")

FILES = {
    "A_sweep1_ledger": ROOT + "/repos/handover_bob_20261128/b_seat_sweep1_1127/sweep1_ledger.py",
    "A_sweep1_ledger_alt": ROOT + "/repos/handover_bob_20261128/shared/鲍勃_N3扫参读数与N6删单编制_20261127/sweep1_ledger.py",
    "A_dep_irreversible_executor": ROOT + "/agents/6af676c5ba1be9017e5fe8c7/b_seat_w1_1126/wt_plugin_6110448/mcp/irreversible_executor.py",
    "A_dep_thermo_core": ROOT + "/agents/6af676c5ba1be9017e5fe8c7/b_seat_w1_1126/wt_plugin_6110448/mcp/thermo_core.py",
    "B_PR_CZC1": ROOT + "/experiments/预注册_PR_CZC1_鲍勃_成长_20261210_2252_正式.md",
    "B_PR_CZC2": ROOT + "/experiments/预注册_PR_CZC2_鲍勃_成长_20261210_2252_正式.md",
    "C_v3_config": ROOT + "/agents/6af675ea2ac8b49dca4b0351/win_v3impl_20261211/prep_local/v3_config.json",
}
EXPECT = {
    "A_sweep1_ledger": "d8040c125f31f78e", "A_sweep1_ledger_alt": "d8040c125f31f78e",
    "A_dep_irreversible_executor": "d2189f2c4f1e585e", "A_dep_thermo_core": "f47d4ab7700c4533",
    "B_PR_CZC1": "f86fa30cfcc0781b", "B_PR_CZC2": "d9ba138dbe7dcd18", "C_v3_config": "028cef7e14b0e9f6",
}
# 草稿登记面（PR_NGZ2 §一·终核基面·转录自草稿 §1.1–§1.5·代码面在场核反证转录损·差集如实注 0 臆补）
DRAFT = {
    "A1_keep27": ["tick","epoch","verdict","E0_rows","E0_q","E0","phi","R","D","U",
                   "util_A","util_U","util_T","util_R","selectivity","phantom_pain",
                   "D_by","deposited_by_cause","n_reads","n_tx","n_rj","n_ph","n_corrupt",
                   "live_rows","cap","phantoms","phantoms_felt"],
    "A2_deriv": ["r_share","digest","settle_period","probe_phantom_hits","probe_real_hits",
                  "live_read_hits","wall_s","wall_total_s","cfg","overrides"],
    "A2_settle_inner": ["period","D_by","deposited_by_cause","n_tx","n_rj","n_ph"],
    "A3_grid12": ["Q","c_T","c_A","c_P","phantom_k","lam","cap","horizon","phantom_ttl","k_max","Q_ref","g_policy"],
    "A4_rule_keys": ["floor","gate_rule_hits","monotone_keys"],
    "A4_mono7": ["r_share","util_R","util_T","selectivity","n_ph","D","util_A"],
    "B_JK": ["J1","J2","J3","J4","K1","K2","K3","K4"],
    "B_K2_six": ["D","R","live_rows","n_ph","r_share","tick"],
    "C_keys": {"_meta": ["prep_only","value_face_policy","source_anchors"],
               "_meta.source_anchors": ["design_piece","supplement","a3_receipt","value_face_pinning"],
               "boundary_volume": ["volume_name","volume_path","mount_domain","boundary_case_id","separation_invariant"],
               "main_trial_volume": ["volume_path","clean_state_required"],
               "e1_audit": ["scope_policy","rules_policy","note","writable_parameters"],
               "rerun.j4_boundary_three_refusals": ["on_volume","order","count"],
               "rerun.j3_b7_main_clean": ["on_volume","order","count"],
               "(top)": ["acceptance_criteria_ref"]},
}
ZH_WORDS = ["物质","能量","信息","时空","抽象"]
EN_CANDIDATES = ["matter","energy","information","spacetime","space","time","abstraction"]

def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]

log_lines = []
def log(s):
    print(s); log_lines.append(s)

# ---------- 1. 跑前指纹 ----------
pre_pins = {k: sha16(p) for k, p in FILES.items()}
pre_ok = {k: (pre_pins[k] == EXPECT[k]) for k in FILES}
log("PRE-PINS " + json.dumps(pre_pins, ensure_ascii=False))
for k in FILES:
    log("PRE %-30s %s expect=%s %s" % (k, pre_pins[k], EXPECT[k], "MATCH" if pre_ok[k] else "MISMATCH"))

# ---------- 2. 域A 代码面机械提取 ----------
src = open(FILES["A_sweep1_ledger"], encoding="utf-8").read()
tree = ast.parse(src)
str_consts = set()
for node in ast.walk(tree):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        str_consts.add(node.value)
keep_m = re.search(r"keep = \[(.*?)\]", src, re.S)
keep_code = re.findall(r'"([^"]+)"', keep_m.group(1)) if keep_m else []
assign_keys = sorted(set(re.findall(r'(?:m|rep|p)\["([A-Za-z_][A-Za-z0-9_]*)"\]\s*=', src)))
log("CODE keep_n=%d assign_keys=%s" % (len(keep_code), assign_keys))

# ---------- 3. 域B 机械提取 ----------
b1 = open(FILES["B_PR_CZC1"], encoding="utf-8").read()
b2 = open(FILES["B_PR_CZC2"], encoding="utf-8").read()
jk_code = sorted(set(re.findall(r"\b([JK][1-4])\b", b1 + b2)))
log("CODE JK_keys=%s" % jk_code)

# ---------- 4. 域C json 键名递归提取 ----------
cdata = json.load(open(FILES["C_v3_config"], encoding="utf-8"))
c_keys = []
def walk(obj, path):
    if isinstance(obj, dict):
        for k, v in obj.items():
            c_keys.append({"path": path, "key": k})
            walk(v, path + "." + k if path else k)
walk(cdata, "")
log("CODE c_key_n=%d" % len(c_keys))

# ---------- 5. 逐字段直匹（字段名层） ----------
def hit(word, s):
    return word in s
field_rows = []
def reg(dom, sub, name, locus):
    zh = [w for w in ZH_WORDS if hit(w, name)]
    en = [w for w in EN_CANDIDATES if hit(w, name)]
    code_in = (name in str_consts) if dom.startswith("A") else None
    field_rows.append({"域": dom, "子域": sub, "字段名": name, "登记位": locus,
                       "中五命中": zh, "英候选命中": en,
                       "代码面在场": code_in})
for i, k in enumerate(DRAFT["A1_keep27"], 1): reg("A", "keep27[%d]" % i, k, "草稿§1.1")
for k in DRAFT["A2_deriv"]: reg("A", "deriv", k, "草稿§1.2")
for k in DRAFT["A2_settle_inner"]: reg("A", "settle_inner", k, "草稿§1.2内键")
for k in DRAFT["A3_grid12"]: reg("A", "grid12", k, "草稿§1.3")
for k in DRAFT["A4_rule_keys"]: reg("A", "rule_keys", k, "草稿§1.3")
for k in DRAFT["A4_mono7"]: reg("A", "mono7", k, "草稿§1.3")
for k in DRAFT["B_JK"]: reg("B", "JK", k, "草稿§1.4")
for k in DRAFT["B_K2_six"]: reg("B", "K2_six", k, "草稿§1.4")
for sub, ks in DRAFT["C_keys"].items():
    for k in ks: reg("C", sub, k, "草稿§1.5")

# 代码面独立域与草稿登记面差集（机械·差集只注 0 补登）
diff = {
    "keep_code_minus_draft": [k for k in keep_code if k not in DRAFT["A1_keep27"]],
    "keep_draft_minus_code": [k for k in DRAFT["A1_keep27"] if k not in keep_code],
    "assign_keys_minus_draft_A2": [k for k in assign_keys if k not in DRAFT["A2_deriv"] and k not in DRAFT["A2_settle_inner"]],
    "draft_A2_minus_assign_or_consts": [k for k in DRAFT["A2_deriv"] if k not in assign_keys and k not in str_consts],
    "jk_code_minus_draft": [k for k in jk_code if k not in DRAFT["B_JK"]],
    "jk_draft_minus_code": [k for k in DRAFT["B_JK"] if k not in jk_code],
    "c_code_minus_draft": ["%s.%s" % (e["path"], e["key"]) for e in c_keys
                            if e["key"] not in [x for ks in DRAFT["C_keys"].values() for x in ks]
                            and e["path"] not in DRAFT["C_keys"]],
    "draft_C_minus_code": [k for k in [x for ks in DRAFT["C_keys"].values() for x in ks] if k not in [e["key"] for e in c_keys]],
}
# 字段名域中·代码面不在场核（0 臆补·缺位如实注）
absent = [r["字段名"] for r in field_rows if r["代码面在场"] is False]
log("DIFF " + json.dumps(diff, ensure_ascii=False))
log("ABSENT_in_code " + json.dumps(absent, ensure_ascii=False))

# ---------- 6. 全文层直匹（三域件全文·含依赖件·机械面并列登记） ----------
full_rows = []
for fk, fp in FILES.items():
    txt = open(fp, encoding="utf-8", errors="replace").read()
    lines = txt.splitlines()
    for w in ZH_WORDS + EN_CANDIDATES:
        ln = [i + 1 for i, l in enumerate(lines) if w in l]
        full_rows.append({"件": fk, "词面": w, "词域": "中五" if w in ZH_WORDS else "英候选",
                          "命中行数": len(ln), "命中行": ln[:40], "命中行余量": max(0, len(ln) - 40)})
    # A′ 径同值件只扫一次（byte 同）——排除重复扫描面
    if fk == "A_sweep1_ledger_alt":
        full_rows = [r for r in full_rows if r["件"] != "A_sweep1_ledger_alt"] or full_rows

# ---------- 7. N′1 两态登记汇总（字段名层×三域＋全文层×三域） ----------
def dom_state(dom_prefix, layer_rows, word):
    sub = [r for r in layer_rows if r["域"].startswith(dom_prefix)]
    return {"在场": any(word in r["中五命中"] for r in sub), "字段数": len(sub)}
zh_state_fieldname = {w: {d: dom_state(d, field_rows, w) for d in ("A", "B", "C")} for w in ZH_WORDS}
en_state_fieldname = {w: {d: dom_state(d, field_rows, w) for d in ("A", "B", "C")} for w in EN_CANDIDATES}
def full_state(fk, word):
    r = [x for x in full_rows if x["件"] == fk and x["词面"] == word]
    return {"在场": bool(r and r[0]["命中行数"] > 0), "命中行数": r[0]["命中行数"] if r else 0}
zh_state_full = {w: {fk: full_state(fk, w) for fk in FILES if fk != "A_sweep1_ledger_alt"} for w in ZH_WORDS}
en_state_full = {w: {fk: full_state(fk, w) for fk in FILES if fk != "A_sweep1_ledger_alt"} for w in EN_CANDIDATES}

# ---------- 8. 跑后指纹守恒核（判死线 §3.1） ----------
post_pins = {k: sha16(p) for k, p in FILES.items()}
conserved = {k: (pre_pins[k] == post_pins[k] == EXPECT[k]) for k in FILES}
log("POST-PINS " + json.dumps(post_pins, ensure_ascii=False))
for k in FILES:
    log("POST %-30s %s %s" % (k, post_pins[k], "CONSERVED_MATCH" if conserved[k] else "FAIL"))

# ---------- 9. N′3 命名层＋时差 ----------
import datetime
frame2_epoch = 1797134710  # PI 1213 帧二 send_time（五维框架词面令源·GOAL 在册折算 2026-12-13 12:05:10 +08:00）
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
diff_s = int(now.timestamp() - frame2_epoch)

readings = {
    "schema": "ngz2_scan_readings_v1_candidate",
    "pr": "PR_NGZ2_20261214_草稿→执行窗行使",
    "seat": "鲍勃-实验分析师", "window": "凝子案二执行窗 6b1fd73d6703a8cd307d7758",
    "exec_ts": now.strftime("%Y-%m-%d %H:%M:%S %z"),
    "word_domain": {"zh_five_verbatim": ZH_WORDS, "en_candidates": EN_CANDIDATES,
                    "match_rule": "substring·大小写敏感·0 同义扩展·0 语义判读",
                    "note": "五词切分系机械分词候选·切分权 PI；英候选 0 钉定·两读并注值域 PI"},
    "pre_pins": pre_pins, "pre_match": pre_ok,
    "post_pins": post_pins, "conserved_match": conserved,
    "N1_fieldname_state_zh": zh_state_fieldname,
    "N1_fieldname_state_en": en_state_fieldname,
    "N2_layer_note": "字段名层/全文层两层机械计数并列登记·N′2 分层域界值面 TODO 空位维持未钉定（值域 PI·0 擅钉）·两层系机械面数据非判点定谳面",
    "N2_fulltext_state_zh": zh_state_full,
    "N2_fulltext_state_en": en_state_full,
    "N3": {"name_candidate": "凝子五维 schema 扫描（候选命名·0 钉定·PI 一行可改）",
           "word_source_frame": "PI 1213 帧二五维框架词面（帧存 handover/PI_帧存_20261213_1138_1205_凝子物理再筑厦命题与理论线动基两帧.md 实算 sha256_16 f77a9efab12c05b3/43 行·GOAL 在册载值 3f5030b1354642ca 与本轮实算不合＝载值差如实注·勘正权 PI）",
           "frame2_ts": "2026-12-13 12:05:10 +08:00（send_time 1797134710·GOAL 在册折算）",
           "exec_ts": now.strftime("%Y-%m-%d %H:%M:%S %z"),
           "gap_s": diff_s, "gap_h": round(diff_s / 3600, 2)},
    "diff_code_vs_draft": diff,
    "fields_absent_in_code": absent,
    "draft_pin_check": {"A1_n": len(DRAFT["A1_keep27"]), "A2_n": len(DRAFT["A2_deriv"]),
                        "A3_n": len(DRAFT["A3_grid12"]), "C_key_n": len(c_keys),
                        "note": "草稿§1.2标题称9位·机械字段位计10（wall_s/wall_total_s 同行/cfg/overrides 同行）＝计数口径歧义如实注（勘正权 PI）"},
}
with open(os.path.join(OUT, "ngz2_scan_readings.json"), "w", encoding="utf-8") as f:
    json.dump(readings, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUT, "n_compare.json"), "w", encoding="utf-8") as f:
    json.dump({"field_rows": field_rows, "fulltext_rows": full_rows}, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUT, "run_log.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(log_lines) + "\n")

log("FIELD_ROWS=%d FULL_ROWS=%d" % (len(field_rows), len(full_rows)))
log("ZH_FIELDNAME_ALL_ZERO=" + json.dumps({w: all(not any(word in r["中五命中"] for r in field_rows) for word in [w]) for w in ZH_WORDS}))
log("DONE rc=0")
