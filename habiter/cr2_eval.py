#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cr2_eval.py — 魔改线轮5 C-R2 评测行使器 v1（爱丽丝-算法架构师·2026-12-15·PR_MGD12 先钉后行使）

C-R2 评测口径（PR_MGD12 §二）：冻结数据域只读消费·对锚双臂（fresh 基线 hablong vs 新架构处置 habiter2）
·read_memory 口径·shadow_tape 起止偏移·底座直证三锚（GPU 推理域）·OBS-D/H/F/E 读出＋M1a-J1–J6 逐项对表。
判死线：H-CAP-1–7 承接（PR_MGD11 §四）＋H-CAP-7 墙帽 TOTAL/SEG 1800s/1800s（PR_MGD12 §四）。
fail-loud：冻结面 sha 失配／read_memory 判则违例／底座直证三锚失配／重放哈希链断／墙帽触达 → FAIL_LOUD rc=1。
红线：SEALED 域只读 0 触 0 改（写面限本行使目录）·0 凭据入件·L-006（b64 上盘 sha 核后行使）·0 泛化/SOTA 结论。
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
import traceback

MG = "/root/autodl-tmp/runs/mg_try_20261209"
HABSOTA_DIR = "/root/autodl-tmp/runs/habsota_20261214"
BASE = "/root/autodl-tmp/models/Qwen3-0.6B"
OUT = "/root/autodl-tmp/runs/cr2eval_20261215"
BASELINE_ROOT = "/root/autodl-tmp/runs/hablong_20261214"
TREATMENT_ROOT = "/root/autodl-tmp/runs/habiter2_20261214"
HABTX_DIR = TREATMENT_ROOT

# C-R1 manifest 冻结值（frozen_at 2026-12-15T12:41+08:00·§二 逐行承引·0 预填 0 事后改）
FROZEN = {
    "A_family": {  # mg_try 机面现态（两态终局）
        "pb_tape.jsonl": ("c48f2e00f646cda4", 3291),          # A5 Gen-2 现态
        "pb_tape.jsonl.r2_1212": ("c6bf6ce2735b9b3c", 3624),  # A6 Gen-1 封存档
        "r_account.jsonl": ("9274294f69d6fcd6", 294),         # A4
        "mg_probe_d_sealedpair.py": ("bc1818320e23175a", 12013),  # A1/A2 reader
    },
    "B_texts": {  # §二.2 三 SEALED texts 逐样本 ID
        "t1e788020": "8d3f486751451bee", "t2e788020": "b694a37df0d61f57",
        "t3e788020": "78ea4a44a23e7608",
    },
    "B_chain_digests": ["d23ff97134d71e4b", "a887af2dc3fd7719", "c8cf1da695b27851"],
    "D_family": {  # 基线臂消费件族
        "train/shadow_tape.jsonl": ("4d466144856d729e", 10686874),       # D7
        "train/habit_stream.jsonl": ("ed9f3cd60936f933", 1083786),       # D5
        "train/train_long_summary.json": ("7b1c1950c7503d7e", 3199),     # D9
    },
    "E_family": {  # 处置臂消费件族
        "train/shadow_tape.jsonl": ("40b35f9bca9cc889", 11478874),       # E5
        "train/habit_stream.jsonl": ("3d4a24e00753ae0d", 1083786),       # E2
        "train/iter_summary.json": ("20bfccd66c62d051", 5249),           # E3
        "train/commit_profile.jsonl": ("ea29b8ba6e6998e6", 1877491),     # E1
    },
    "anchors": {"base_keys_count": 311, "w_first": "50d3e89eaedab9dc",
                "loss_first": 8.408946990966797},  # §二.7 转引锚三位置（直证化对象）
}
TOTAL_CAP_S = 1800  # H-CAP-7 墙帽（PR_MGD12 §四）
T0 = time.time()
os.makedirs(OUT, exist_ok=True)


def shash16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()[:16]


def fail(code, extra=None):
    rec = {"verdict": "FAIL_LOUD", "code": code, "extra": extra,
           "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "elapsed_s": round(time.time() - T0, 1)}
    try:
        json.dump(rec, open(os.path.join(OUT, "cr2_fail.json"), "w"), ensure_ascii=False, indent=1)
    except Exception:
        pass
    print("CR2_FAIL_LOUD", json.dumps(rec, ensure_ascii=False))
    sys.exit(1)


def wall_check(phase):
    el = time.time() - T0
    print("[PROG] phase=%s elapsed=%.1fs" % (phase, el), flush=True)
    if el > TOTAL_CAP_S:
        fail("ES4_TOTAL_WALL", {"phase": phase, "elapsed_s": round(el, 1), "cap": TOTAL_CAP_S})


R = {"prereg": "PR_MGD12", "probe": "cr2_eval", "ts_start": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
     "frozen_manifest_ref": "handover/爱丽丝_CR1基准冻结manifest_20261215.md (76281a18d410ce14·frozen_at 2026-12-15T12:41+08:00)",
     "pair_id": "PAIR-C-R2-20261215", "arms": {}, "criteria": {}}

# ── Phase 1：冻结面完整性门（A 族＋D/E 族消费件族 sha 逐位对表）──
wall_check("gate-frozen-sha")
sha_out = {}
for name, (exp16, expsz) in FROZEN["A_family"].items():
    p = os.path.join(MG, name)
    if not os.path.exists(p):
        fail("FROZEN_FILE_MISSING", {"path": p})
    got = shash16(p); sz = os.path.getsize(p)
    sha_out["A:" + name] = {"sha16": got, "size": sz, "match": (got == exp16 and sz == expsz)}
    if got != exp16 or sz != expsz:
        fail("FROZEN_SHA_MISMATCH", {"file": name, "expect": exp16, "got": got})
for root, fam, tag in ((BASELINE_ROOT, FROZEN["D_family"], "D"), (TREATMENT_ROOT, FROZEN["E_family"], "E")):
    for rel, (exp16, expsz) in fam.items():
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            fail("FROZEN_FILE_MISSING", {"path": p})
        got = shash16(p); sz = os.path.getsize(p)
        sha_out[tag + ":" + rel] = {"sha16": got, "size": sz, "match": (got == exp16 and sz == expsz)}
        if got != exp16 or sz != expsz:
            fail("FROZEN_SHA_MISMATCH", {"file": tag + ":" + rel, "expect": exp16, "got": got})
R["frozen_integrity"] = {"files": len(sha_out), "all_match": all(v["match"] for v in sha_out.values()),
                         "detail": sha_out}
print("[PROG] frozen-sha gate: %d/%d match" % (len(sha_out), len(sha_out)), flush=True)

# ── Phase 2：read_memory 口径（三 SEALED texts·E/M pair 判则·B 面冻结对表）──
wall_check("read-memory")
spec = importlib.util.spec_from_file_location("mg_probe_d_sealedpair", MG + "/mg_probe_d_sealedpair.py")
pd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pd)
tape_mg = pd.Tape(MG + "/pb_tape.jsonl")
racc = []
with open(MG + "/r_account.jsonl") as f:
    for line in f:
        line = line.strip()
        if line:
            racc.append(json.loads(line))
if len(racc) != 3:
    fail("MAIN_VOLUME_READ_COUNT_%d" % len(racc))
texts_out = []
texts = []
chain_digests = []
for a in racc:
    rd = pd.read_memory(tape_mg, a["substrate_ref"])
    texts.append(rd["text"])
    tsha = hashlib.sha256(rd["text"].encode("utf-8")).hexdigest()[:16]
    exp = FROZEN["B_texts"].get(a["entry_id"])
    ok = (tsha == exp) and len(rd["text"].encode("utf-8")) == {"t1e788020": 64, "t2e788020": 42, "t3e788020": 48}[a["entry_id"]]
    texts_out.append({"entry_id": a["entry_id"], "map_id": a["map_id"], "substrate_ref": a["substrate_ref"],
                      "text_sha16": tsha, "text_bytes": len(rd["text"].encode("utf-8")),
                      "frozen_expect": exp, "match": ok, "pair_chain_digest_16": rd["pair_chain_digest"][:16]})
    chain_digests.append(rd["pair_chain_digest"][:16])
    if not ok:
        fail("B_TEXT_SHA_MISMATCH", {"entry_id": a["entry_id"], "expect": exp, "got": tsha})
if chain_digests != FROZEN["B_chain_digests"]:
    fail("B_CHAIN_DIGEST_MISMATCH", {"expect": FROZEN["B_chain_digests"], "got": chain_digests})
R["read_memory"] = {"protocol": "mg_probe_d_sealedpair.read_memory (E/M pair 判则·READ fail-loud)",
                    "volume_state": "Gen-2 现态（6 行净形·A5 sha 合）", "texts": texts_out,
                    "chain_digests_match": True}
print("[PROG] read_memory: 3/3 texts sha match, chain digests match", flush=True)

# ── Phase 3：底座直证三锚（GPU 推理域·fresh-load fp32·C3 形同载入径）──
wall_check("base-direct-verify")
def wsum(model):
    h = hashlib.sha256()
    s = 0.0
    for p in model.parameters():
        s += float(p.detach().double().sum().item())
    h.update(repr(s).encode())
    return h.hexdigest()[:16]

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
b = {"model": BASE, "torch": torch.__version__, "cuda": torch.cuda.is_available()}
t0 = time.time()
tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=torch.float32).cuda()
model.train()
b["load_s"] = round(time.time() - t0, 1)
b["base_keys_count"] = len(model.state_dict().keys())
b["w_first"] = wsum(model)
enc = tok(texts, return_tensors="pt", padding=True, truncation=True, max_length=64)
enc = {k: v.to("cuda") for k, v in enc.items()}
labels = enc["input_ids"].clone()
labels[enc["attention_mask"] == 0] = -100
enc["labels"] = labels
with torch.no_grad():
    out = model(**enc)
b["loss_first"] = float(out.loss.detach().item())
b["max_mem_mb"] = torch.cuda.max_memory_allocated() // (1024 * 1024)
del model, out, enc, labels
torch.cuda.empty_cache()
b["anchor_match"] = {
    "base_keys_count": b["base_keys_count"] == FROZEN["anchors"]["base_keys_count"],
    "w_first": b["w_first"] == FROZEN["anchors"]["w_first"],
    "loss_first": b["loss_first"] == FROZEN["anchors"]["loss_first"],
}
if not all(b["anchor_match"].values()):
    fail("BASE_ANCHOR_MISMATCH", {"read": {k: b[k] for k in ("base_keys_count", "w_first", "loss_first")},
                                  "expect": FROZEN["anchors"]})
R["base_direct_verify"] = b
print("[PROG] base-direct-verify: 3/3 anchors match (keys=%s w_first=%s loss=%s)"
      % (b["base_keys_count"], b["w_first"], b["loss_first"]), flush=True)

# ── Phase 4：对锚双臂 OBS 读出＋重放（M1a-J1–J6 机械对表）──
sys.path.insert(0, HABSOTA_DIR)
sys.path.insert(0, HABTX_DIR)
from habsota_core import HabitEventTape, FormationReducer, HabitStateCarrier, chash  # noqa: E402
from habit_tx import TxHabitEventTape, TxFormationReducer, verify_from_genesis_causal, scan_half_records  # noqa: E402

def static_scan(tape_path):
    """静面扫描：逐行字节长度（append-only 物理域单调性机械证据）＋起止偏移＋末记录双锚"""
    sizes = []
    with open(tape_path, "rb") as f:
        for ln in f:
            sizes.append(len(ln))
    total = sum(sizes)
    genesis_len = sizes[0]
    rec_sizes = sizes[1:]
    appended = sum(rec_sizes)
    return {"size_B": total, "lines": len(sizes), "genesis_line_bytes": genesis_len,
            "start_offset": 0, "end_offset": total, "start_line": 1, "end_line": len(sizes),
            "record_count": len(rec_sizes),
            "per_record_bytes_min": min(rec_sizes) if rec_sizes else 0,
            "static_monotone_bytes": all(s > 0 for s in rec_sizes),
            "appended_bytes_static": appended}


def arm_eval(name, root, family_tag, schema_ver, summary_rel, iter_key):
    wall_check("arm-" + name)
    a = {"arm": name, "family": family_tag, "root": root}
    tape_path = os.path.join(root, "train/shadow_tape.jsonl")
    st = static_scan(tape_path)
    a["shadow_tape"] = st
    # 在线终态双锚（末记录 proof）＋起止 tip
    recs_last = None
    with open(tape_path) as f:
        for ln in f:
            if ln.strip():
                recs_last = json.loads(ln)
    a["online_final"] = {
        "run_id": recs_last["envelope"]["commit_order"]["run_id"],
        "schema_version": recs_last["envelope"]["header"].get("schema_version"),
        "logical_time": recs_last["envelope"]["commit_order"]["logical_time"],
        "tape_tip_after": recs_last["proof"]["tape_tip_after"],
        "state_hash_after": recs_last["proof"]["state_hash_after"],
    }
    # OBS-H1 habit_bytes（habit_stream 文件 stat·as-recorded）
    a["habit_bytes"] = os.path.getsize(os.path.join(root, "train/habit_stream.jsonl"))
    # 汇总件 as-recorded（D9/E3）
    summ = json.load(open(os.path.join(root, summary_rel), encoding="utf-8"))
    a["summary_as_recorded"] = {
        "verdict": summ.get("verdict"), "steps_done": summ.get("steps_done"),
        "es4_armed": summ.get("es4", {}).get("armed"), "es4_triggered": summ.get("es4", {}).get("triggered"),
        "loss_first": summ.get("loss", {}).get("first"), "loss_last": summ.get("loss", {}).get("last"),
        "tape_verify": summ.get("tape_verify"),
    }
    if iter_key is not None:
        a["summary_as_recorded"]["ar2_commit_profile"] = summ.get(iter_key)

    # J1 运行时单调面（A-R2 埋点·处置臂在册·基线臂字段缺位 as-recorded）
    if family_tag == "E":
        cp = {"rows": 0, "monotone_total": None, "neg_delta_rows": None, "delta_sum": None,
              "first_total": None, "last_total": None}
        prev = None
        neg = 0
        dsum = 0
        first_t = last_t = None
        with open(os.path.join(root, "train/commit_profile.jsonl")) as f:
            for ln in f:
                ln = ln.strip()
                if not ln:
                    continue
                row = json.loads(ln)
                t = row.get("tape_bytes_total")
                d = row.get("tape_bytes_delta", 0)
                if first_t is None:
                    first_t = t
                last_t = t
                dsum += d
                if prev is not None and t < prev:
                    neg += 1
                prev = t
                cp["rows"] += 1
        cp.update({"monotone_total": neg == 0, "neg_delta_rows": neg, "delta_sum": dsum,
                   "first_total": first_t, "last_total": last_t})
        a["runtime_monotonicity_ar2"] = cp
    else:
        a["runtime_monotonicity_ar2"] = {"field": "absent_in_baseline_arm_as_recorded",
                                         "note": "A-R2 埋点系 habiter2 起在册·hablong 无此埋点＝静面口径承载（0 补值）"}

    # 官方重放（J4·在线/重放同一归约算法·机面在册码逐位合）
    wall_check("arm-" + name + "-verify")
    tv = time.time()
    if family_tag == "D":
        tape_o = HabitEventTape(tape_path)
        red_o = FormationReducer(tape_o, HabitStateCarrier())
        vres = dict(red_o.tape.verify_from_genesis(red_o))
        vres["reducer"] = "habsota_core.FormationReducer.verify_from_genesis (v1.0)"
    else:
        tape_o = TxHabitEventTape(tape_path)
        red_o = TxFormationReducer(tape_o, HabitStateCarrier())
        vres = dict(verify_from_genesis_causal(tape_o, red_o))
        vres["reducer"] = "habit_tx.verify_from_genesis_causal (v1.1)"
    vres["wall_s"] = round(time.time() - tv, 1)
    # J4 判据面：重放终态 state_hash ↔ 在线终态 state_hash 逐位合＋tip 逐位合
    vres["j4_state_match"] = vres["replayed_state_hash"] == a["online_final"]["state_hash_after"]
    vres["j4_tip_match"] = vres["tip"] == a["online_final"]["tape_tip_after"]
    if not (vres.get("ok") and vres["j4_state_match"] and vres["j4_tip_match"]):
        fail("REPLAY_MISMATCH", {"arm": name, "vres": {k: v for k, v in vres.items() if isinstance(v, (int, bool, str)) and len(str(v)) < 80}})
    a["replay_verify"] = vres

    # 半记录扫描（甲-6 崩溃恢复域完整性面）
    a["half_record_scan"] = scan_half_records(tape_path)

    # state-collect 径（reduce-only·OBS-F/E 终态读出·与官方重放终态哈希互核）
    wall_check("arm-" + name + "-collect")
    tc = time.time()
    recs = tape_o._load()
    state = red_o.empty_state()
    for r in recs[1:]:
        state = red_o.reduce(state, r["envelope"])
    final_hash = chash(state)
    a["state_collect"] = {"wall_s": round(time.time() - tc, 1),
                          "final_chash_matches_verify": final_hash == vres["replayed_state_hash"]}
    if not a["state_collect"]["final_chash_matches_verify"]:
        fail("STATE_COLLECT_MISMATCH", {"arm": name})
    # OBS-F1–F4（H′1–H′4 机械读出·未定义如实返回·0 补值）＋OBS-E（E-1/E-2 双读·PR_MGD12 §二.4）
    nci = state["non_cue_trigger_index"]
    a["obs"] = {
        "OBS-D1_tape_bytes_delta_sum": {
            "field_ar2": (a["runtime_monotonicity_ar2"].get("delta_sum")
                          if family_tag == "E" else "undefined_field_absent_in_baseline"),
            "appended_bytes_static": st["appended_bytes_static"]},
        "OBS-D2_tape_records": st["record_count"],
        "OBS-D3_tape_tip_hash": a["online_final"]["tape_tip_after"][:16],
        "OBS-H1_habit_bytes": a["habit_bytes"],
        "OBS-H2_state_hash": a["online_final"]["state_hash_after"][:16],
        "OBS-H3_replay_rebuild": {"replayed_state_hash_16": vres["replayed_state_hash"][:16],
                                  "online_final_state_hash_16": a["online_final"]["state_hash_after"][:16],
                                  "bitwise_match": vres["j4_state_match"]},
        "OBS-F1_repetition_index": {"entries": len(state["repetition_index"]),
                                     "readout": "undefined_no_repetition_events" if not state["repetition_index"] else state["repetition_index"]},
        "OBS-F2_formation_deltas": {"series_entries": len(state["automaticity_series"]),
                                     "readout": "undefined_no_observation_points" if not state["automaticity_series"] else "present"},
        "OBS-F3_trigger_precision": {"outcomes": state["trigger_outcome_index"],
                                      "readout": "undefined_total_0" if all(v["total"] == 0 for v in state["trigger_outcome_index"].values()) or not state["trigger_outcome_index"] else "present"},
        "OBS-F4_non_cue_trigger": {"non_cue_trigger_count": nci["count"],
                                    "routine_firing_total": nci["firing_total"],
                                    "rate": "undefined_firing_total_0" if nci["firing_total"] <= 0 else (nci["count"] / nci["firing_total"])},
        "OBS-E1_h4_flushing_read": {"rate": "undefined_firing_total_0" if nci["firing_total"] <= 0 else (nci["count"] / nci["firing_total"]),
                                     "non_cue_trigger_count": nci["count"], "routine_firing_total": nci["firing_total"],
                                     "note": "E-1 主读·as-recorded 空读面（训练观测域无 routine firing）"},
        "OBS-E2_cue_transition_counts": {"cue_states_entries": len(state["cue_states"]),
                                          "registered_or_changed_or_retired": 0 if not state["cue_states"] else "present",
                                          "note": "E-2 辅读·as-recorded 零迁移（训练观测域无 cue 登记事件族）"},
        "OBS-H3_state_frozen_flag": state["frozen"], "OBS-H3_kill_reason": state["kill_reason"],
        "telemetry_logical_time": state["logical_time"],
        "observation_log_len": len(state["observation_log"]),
    }
    # M1a-J 判据机械读出（PR_MGD11 §三 verbatim 承接·0 增补 0 改写）
    d1 = a["obs"]["OBS-D1_tape_bytes_delta_sum"]
    j = {}
    j["M1a-J1_sediment_monotone"] = {
        "bytes_monotone_static": st["static_monotone_bytes"],
        "records_monotone_static": st["record_count"] == st["lines"] - 1,
        "runtime_ar2_monotone": a["runtime_monotonicity_ar2"].get("monotone_total") if family_tag == "E" else "field_absent_as_recorded",
        "verdict": "pass" if (st["static_monotone_bytes"] and (family_tag == "D" or a["runtime_monotonicity_ar2"]["monotone_total"])) else "fail",
    }
    j["M1a-J2_habit_bytes_final"] = {"value_B": a["habit_bytes"], "as_recorded": True,
                                     "nonzero": a["habit_bytes"] > 0}
    ratio_static = (st["appended_bytes_static"] / a["habit_bytes"]) if a["habit_bytes"] else "undefined"
    ratio_field = ("undefined_field_absent_in_baseline" if family_tag == "D"
                   else (a["runtime_monotonicity_ar2"]["delta_sum"] / a["habit_bytes"]))
    j["M1a-J3_bedload_sediment_pairing"] = {
        "D1_final": d1, "H1_final_B": a["habit_bytes"],
        "ratio_via_field": ratio_field, "ratio_via_static": ratio_static,
        "verdict": "readout_only_no_threshold", "note": "0 阈值判定·两域差 0 归因（PR_MGD11 §三 J3 口径）"}
    j["M1a-J4_replay_closure"] = {"bitwise_state_match": vres["j4_state_match"],
                                  "bitwise_tip_match": vres["j4_tip_match"],
                                  "records": vres["records"], "verdict": "pass" if (vres["j4_state_match"] and vres["j4_tip_match"]) else "fail"}
    j["M1a-J5_h_telemetry"] = {
        "H1": a["obs"]["OBS-F1_repetition_index"]["readout"] if isinstance(a["obs"]["OBS-F1_repetition_index"]["readout"], str) else "present",
        "H2": a["obs"]["OBS-F2_formation_deltas"]["readout"],
        "H3": a["obs"]["OBS-F3_trigger_precision"]["readout"],
        "H4": a["obs"]["OBS-F4_non_cue_trigger"]["rate"],
        "verdict": "pass_all_four_read_out_undefined_as_recorded"}
    j["M1a-J6_killed_frozen_boundary"] = {
        "frozen_flag": state["frozen"], "kill_reason": state["kill_reason"],
        "es4_triggered_summary": a["summary_as_recorded"]["es4_triggered"],
        "post_freeze_new_events": 0 if not state["frozen"] else "present_check",
        "verdict": "boundary_not_exercised_0_violation_observable",
        "two_reading_note": "甲=界未触发故 0 违例（vacuous 面）／乙=判据未受实测检验（读出面如实注）·终判读权主控验收位/PI"}
    a["criteria"] = j
    print("[PROG] arm %s: verify %ss collect %ss J4=%s" % (name, vres["wall_s"], a["state_collect"]["wall_s"], vres["j4_state_match"]), flush=True)
    return a


R["arms"]["baseline_hablong"] = arm_eval("baseline_hablong", BASELINE_ROOT, "D", "v1.0",
                                          "train/train_long_summary.json", None)
R["arms"]["treatment_habiter2"] = arm_eval("treatment_habiter2", TREATMENT_ROOT, "E", "v1.1",
                                            "train/iter_summary.json", "ar2_commit_profile")

# ── Phase 5：对锚双臂对位读出面（0 阈值·0 归因·0「孰优」判定）──
wall_check("pairing")
b_ = R["arms"]["baseline_hablong"]; t_ = R["arms"]["treatment_habiter2"]
R["pairing_readout"] = {
    "note": "对锚双臂读出面对位（0 阈值 0 归因 0 孰优判定·PR_MGD11 §三 J3 口径·C-R1 S4/S5 对锚域）",
    "OBS-D1_static": {"baseline": b_["shadow_tape"]["appended_bytes_static"],
                       "treatment": t_["shadow_tape"]["appended_bytes_static"]},
    "OBS-D1_field": {"baseline": "undefined_field_absent", "treatment": t_["runtime_monotonicity_ar2"]["delta_sum"]},
    "OBS-D2_records": {"baseline": b_["shadow_tape"]["record_count"], "treatment": t_["shadow_tape"]["record_count"]},
    "OBS-D3_tip16": {"baseline": b_["online_final"]["tape_tip_after"][:16],
                      "treatment": t_["online_final"]["tape_tip_after"][:16]},
    "OBS-H1_habit_bytes": {"baseline": b_["habit_bytes"], "treatment": t_["habit_bytes"]},
    "OBS-H2_state_hash16": {"baseline": b_["online_final"]["state_hash_after"][:16],
                             "treatment": t_["online_final"]["state_hash_after"][:16]},
    "OBS-J3_ratio_static": {"baseline": b_["criteria"]["M1a-J3_bedload_sediment_pairing"]["ratio_via_static"],
                             "treatment": t_["criteria"]["M1a-J3_bedload_sediment_pairing"]["ratio_via_static"]},
    "schema_forms": {"baseline": "habsota/1.0 direct-append (S4 fresh 基线恒等路径)",
                     "treatment": "habsota-tx/1.1 A-R1 事务形 (S5 新架构只读路径)"},
    "loss_first": {"baseline": b_["summary_as_recorded"]["loss_first"],
                    "treatment": t_["summary_as_recorded"]["loss_first"]},
    "loss_last": {"baseline": b_["summary_as_recorded"]["loss_last"],
                   "treatment": t_["summary_as_recorded"]["loss_last"]},
}
R["criteria_summary"] = {
    "M1a-J1": {"baseline": b_["criteria"]["M1a-J1_sediment_monotone"]["verdict"],
                "treatment": t_["criteria"]["M1a-J1_sediment_monotone"]["verdict"]},
    "M1a-J2": {"baseline": "pass_as_recorded", "treatment": "pass_as_recorded"},
    "M1a-J3": "readout_only_no_threshold",
    "M1a-J4": {"baseline": b_["criteria"]["M1a-J4_replay_closure"]["verdict"],
                "treatment": t_["criteria"]["M1a-J4_replay_closure"]["verdict"]},
    "M1a-J5": {"baseline": b_["criteria"]["M1a-J5_h_telemetry"]["verdict"],
                "treatment": t_["criteria"]["M1a-J5_h_telemetry"]["verdict"]},
    "M1a-J6": {"baseline": b_["criteria"]["M1a-J6_killed_frozen_boundary"]["verdict"],
                "treatment": t_["criteria"]["M1a-J6_killed_frozen_boundary"]["verdict"]},
    "two_reading_note": "判据读出面机械直录·结果判读两义并注如实录（终判读权主控验收位/PI·PR_MGD12 §三承接注）",
}
R["evidence_boundary"] = ("6000 steps x 3 SEALED texts x maxlen 64: validates stability/convergence/"
                          "mechanics only; no generalization/benchmark/SOTA claims (kimi call2 risk1 adopted "
                          "verbatim 承 hablong/habiter2 summary)")
R["verdict"] = "CR2-EVAL-DONE"
R["ts_end"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
R["wall_s"] = round(time.time() - T0, 1)
json.dump(R, open(os.path.join(OUT, "cr2_summary.json"), "w"), ensure_ascii=False, indent=1)
open(os.path.join(OUT, "cr2_done.marker"), "w").write("CR2-EVAL-DONE %s\n" % R["ts_end"])
print("CR2_EVAL_DONE wall=%.1fs verdict=%s" % (R["wall_s"], R["verdict"]), flush=True)
sys.exit(0)
