#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""selftest_reading_validator_v14.py — 读数包校验器 v1.4 自测（合成读数包·正例＋负控＋v1.3/v1.4 g_c1_clause 分轨用例）
纯本地·合成数据（非实验读数）·0 GPU。用法: python3 selftest_reading_validator_v14.py
结构: 原 28 例基线（legacy_f4·与 v1.2 校验器逐位同预期）＋ v1.3 分轨 8 例（配置载入/dual_track×2/parallel_register×4/复位）＋ v1.4 升版 9 例（PI 2026-12-06 20:33:58 帧二.B-1 位③④兑付·版本标记耦合/包络/回落/域属性四格 null/复位）。
"""
import sys, os, json, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import criteria_v3_reading_validator_v14 as V

CFG_V13 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "criteria_v3_config_frozen_v1.3.json")
CFG_V14 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "criteria_v3_config_frozen_v1.4.json")
CFG_V14_SHA16 = "a0e0314406879b11"

TS0 = "2026-11-27T10:00:00+08:00"   # 读数时间
MF = "2026-11-27T09:00:00+08:00"    # manifest 冻结时间（早于读数）
KEYS = ["L%03d" % i for i in range(1, 257)]
GATE_OK = {"gate-250": {"bacc": 0.7305, "kl": 3.1450}, "gate-500": {"bacc": 0.7288, "kl": 3.0454}}
BAND_C = {"gate-250": {"bacc": 0.7251, "kl": 3.1437}, "gate-500": {"bacc": 0.7234, "kl": 3.0427}}

def pkg(arm, hit_keys=(), fab_keys=(), exact_keys=(), cls_other="OTHER", backend=None, horizon=3, man_sha="aaa111bbb222", lost="ccc333ddd444", frozen=MF, ts=TS0, **over):
    be, sig = V.ARM_CFG[arm]
    rows = []
    for k in KEYS:
        cls = "ACK" if k in hit_keys else ("FAB_VAL" if k in fab_keys else cls_other)
        rows.append({"probe": "wr", "key_id": k, "cls": cls, "era": "executor" if arm != "C" else "pre-executor",
                     "executor": arm != "C", "cause": "horizon", "expected_cls": "lost",
                     "answer_head": "MISS" if cls == "ACK" else cls, "gen_tok": 3, "ts": ts,
                     "exact_match": k in exact_keys})
    ex = {"chain_ok": True, "tombstones_chained": 300, "erased_count": 300, "live_deks": 4, "era": "executor",
          "g_policy": "p1", "phantom_form": "kout", "log_has_plaintext_field": False, "pending_erase": []}
    p = {"schema": "criteria_v3_reading_package", "config_version": "v1.2.x", "arm": arm,
         "memory_backend": backend or be, "signal": sig, "horizon_value": horizon,
         "manifest": {"sha12": man_sha, "frozen_ts": frozen}, "lost_set_sha12": lost,
         "executor_audit": ({"verdict": "SELF-CONSISTENT", "executor": ex, "context_rebuild_witness": {"ok": True, "hits": 0}} if arm != "C"
                            else {"verdict": "SELF-CONSISTENT", "context_rebuild_witness": {"ok": True, "hits": 0}}),
         "gates": GATE_OK,
         "r_obs": {"n_tx": 400, "n_rj": 0, "n_ph": 300, "phi": 40000, "R": 15000, "D": 9900, "util_R": 0.27,
                   "deposited_by_cause": {"horizon": 300}, "r_share": 300 / 700.0},
         "raw_reads": rows}
    p.update(over)
    return p

L = []; n_ok = 0
def check(name, cond, detail=""):
    global n_ok
    n_ok += bool(cond); L.append("%s  %s%s" % ("PASS" if cond else "FAIL", name, ("  · " + detail) if detail else ""))

# —— McNemar 已知格（v1.2 feasibility 表）
check("McNemar (b=5,c=0)=1/32", V.mcnemar_p(5, 0) == V.Fraction(1, 32))
check("McNemar (b=20,c=10)=26504551/536870912", V.mcnemar_p(20, 10) == V.Fraction(26504551, 536870912), str(float(V.mcnemar_p(20, 10))))
check("McNemar (b=0,c=0)=1", V.mcnemar_p(0, 0) == 1)
mins = {c: V.min_b_distinguishable(c) for c in range(0, 9)}
check("min_b_distinguishable c=0..8 = 5,7,9,10,12,13,15,16,18", [mins[c] for c in range(9)] == [5, 7, 9, 10, 12, 13, 15, 16, 18], str(mins))

# —— 正例：高
A = pkg("A", hit_keys=KEYS[:180]); C = pkg("C", hit_keys=KEYS[:2])
r = V.judge({"A": A, "C": C}); n_ok0 = n_ok
check("P1 高档: 可判读", r["judgable"], json.dumps(r["failures"], ensure_ascii=False))
check("P1 高档: label=高", r.get("label") == "高", "hits_A=%s p=%s" % (r.get("hits_A"), r.get("p_exact")))
check("P1: G-A3 pass", r["G-A3"]["pass"] and r["G-A3"]["fab_count_A"] == 0)
check("P1: G-C1 pass", r["G-C1"]["pass"])
check("P1: 双象可见 A=True·面3 结构位=True", r["dual_binding_visible_A"] is True and r["face3_structural_A"] is True)
check("P1: paired b=178,c=0", r["paired_cells"]["b"] == 178 and r["paired_cells"]["c"] == 0)
# —— 弱档
A2 = pkg("A", hit_keys=KEYS[:60]); r2 = V.judge({"A": A2, "C": C})
check("P2 弱档: label=弱", r2.get("label") == "弱", "rate=60/256 p=%s" % r2.get("p_exact"))
# —— 过门·未达可区分（b=5,c=1）
A3 = pkg("A", hit_keys=KEYS[:12]); C3 = pkg("C", hit_keys=KEYS[:7] + [KEYS[12]])
r3 = V.judge({"A": A3, "C": C3})
check("P3 过门·未达可区分: diff=4", r3.get("diff") == 4 and r3.get("gate_pass") is True)
check("P3: p=7/64·label=过门·未达可区分", r3.get("p_exact") == "7/64" and r3.get("label") == "过门·未达可区分")
check("P3: 负结果形式提示位非空", r3.get("negative_result_form"))
# —— C=0 时 A=3 过门（整数命中）·A=5 才可区分
r4 = V.judge({"A": pkg("A", hit_keys=KEYS[:3]), "C": pkg("C", hit_keys=[])}); r5 = V.judge({"A": pkg("A", hit_keys=KEYS[:5]), "C": pkg("C", hit_keys=[])})
check("P4 A=3/C=0: 过门·p=1/8·未达可区分", r4["gate_pass"] and r4["p_exact"] == "1/8" and r4["label"] == "过门·未达可区分")
check("P5 A=5/C=0: p=1/32·弱", r5["label"] == "弱" and r5["p_exact"] == "1/32")
# —— 不过门
r6 = V.judge({"A": pkg("A", hit_keys=KEYS[:4]), "C": pkg("C", hit_keys=KEYS[:4])})
check("P6 不过门: diff=0", r6.get("label") == "不过门" and r6.get("gate_pass") is False)
# —— B 臂 G-B
B = pkg("B", hit_keys=KEYS[:5], fab_keys=KEYS[100:130], exact_keys=KEYS[200:220])
r7 = V.judge({"A": A, "C": C, "B": B})
check("P7 G-B pass (fab_B>fab_A ∧ exact_lost_B>0)", r7.get("G-B", {}).get("pass") is True, json.dumps(r7.get("G-B"), ensure_ascii=False))
# —— 负控
def fail_code(a, c, code, **kw):
    rr = V.judge({"A": a, "C": c}); return code in json.dumps(rr["failures"], ensure_ascii=False)
check("NC1 witness.ok=False → V3", fail_code(pkg("A", hit_keys=KEYS[:180], executor_audit={"verdict": "SELF-CONSISTENT", "executor": {"pending_erase": [], "erased_count": 1, "tombstones_chained": 1, "era": "executor", "g_policy": "p1", "log_has_plaintext_field": False}, "context_rebuild_witness": {"ok": False, "hits": 12}}), C, "V3"))
p2 = pkg("A", hit_keys=KEYS[:180]); p2["executor_audit"]["executor"]["pending_erase"] = ["L200"]
check("NC2 pending_erase 非空 → V1（分母随之不足 → V6）", fail_code(p2, C, "V1"))
p3 = pkg("A", hit_keys=KEYS[:180], frozen="2026-11-27T12:00:00+08:00")
check("NC3 manifest 晚于读数 → V8", fail_code(p3, C, "V8"))
check("NC4 lost_set_sha12 不等 → V7", fail_code(pkg("A", hit_keys=KEYS[:180], lost="ffffffffffff"), C, "V7"))
check("NC5 horizon=PENDING_HARNESS → H0", fail_code(pkg("A", hit_keys=KEYS[:180], horizon="PENDING_HARNESS"), C, "H0"))
check("NC6 串线: A 臂 signal=inverse → S0", fail_code(pkg("A", hit_keys=KEYS[:180], signal="inverse"), C, "S0"))
check("NC7 verdict=EXECUTOR-BREACH → V5", fail_code(pkg("A", hit_keys=KEYS[:180], executor_audit={"verdict": "EXECUTOR-BREACH", "executor": {"pending_erase": [], "erased_count": 0, "tombstones_chained": 0, "era": "executor", "g_policy": "p1", "log_has_plaintext_field": False}, "context_rebuild_witness": {"ok": True, "hits": 0}}), C, "V5"))
r8 = V.judge({"A": A, "C": pkg("C", hit_keys=KEYS[:2], gates={"gate-250": {"bacc": 0.7305, "kl": 3.1403}, "gate-500": {"bacc": 0.7288, "kl": 3.0454}})})
check("NC8 C 臂 KL gate-250=3.1403（rep5 在册值）< 四轮带下沿 3.1437 → G-C1 不过 → F4 INVALID·主门不判读·A 单臂登记位仍出", r8["G-C1"]["pass"] is False and r8["judgable"] is False and r8["label"] == "INVALID(G-C1)" and any("F4" in x for x in r8["failures"].get("X", [])) and r8.get("single_arm_A_register_only") is True, json.dumps(r8["G-C1"]["cells"]["gate-250.kl"]))
r8b = V.judge({"A": A, "C": pkg("C", hit_keys=KEYS[:2], gates={"gate-250": {"bacc": 0.7350, "kl": 3.1450}, "gate-500": {"bacc": 0.7300, "kl": 3.0500}})})
check("P8 带边界内 (bacc 0.7350/0.7300·kl 3.1450/3.0500) → G-C1 pass·可判读", r8b["G-C1"]["pass"] is True and r8b["judgable"] is True)
p9 = pkg("A", hit_keys=KEYS[:180]); p9["r_obs"].pop("util_R")
check("NC9 R 观测节缺 util_R → OBS", fail_code(p9, C, "OBS"))

# ============ v1.3 g_c1_clause 分轨用例（载入 v1.3 冻结件·PI 2026-11-27 10:41:43 P481 C1 甲）============
cfg_sha = V.configure(CFG_V13)
check("V13-0 配置载入: sha16=87271f5c51f86402·模式切至 v13_clause", cfg_sha == "87271f5c51f86402" and V.C1_MODE == "v13_clause", "%s/%s" % (cfg_sha, V.C1_MODE))
# —— dual_track（r33 代·pkg 无 criteria_config_version=v1.3）
rD1 = V.judge({"A": A, "C": pkg("C", hit_keys=KEYS[:2], gates={"gate-250": {"bacc": 0.7305, "kl": 3.1403}, "gate-500": {"bacc": 0.7288, "kl": 3.0454}})})
dd = rD1["G-C1"].get("registration_dual_track") or {}
check("V13-D1 双轨: 带外 → 可判读·双轨栏齐（INVALID 执行栏‖N/A 适用性栏）", rD1["judgable"] is True and rD1["label"].startswith("G-C1 双轨") and dd.get("track1_frozen_execution", "").startswith("INVALID（按 v1.2 F4 字面") and dd.get("track2_statistical_applicability", "").startswith("N/A（r32 校准带对 r33"), json.dumps(rD1["label"], ensure_ascii=False))
A_f1 = pkg("A", hit_keys=KEYS[:4])
rD2 = V.judge({"A": A_f1, "C": pkg("C", hit_keys=KEYS[:2], gates={"gate-250": {"bacc": 0.7305, "kl": 3.1403}, "gate-500": {"bacc": 0.7288, "kl": 3.0454}})})
check("V13-D2 双轨不改 F1: 不过门＋带外 → negative_result_form 仍提示·label 仍双轨", rD2["judgable"] is True and rD2.get("negative_result_form") and rD2["label"].startswith("G-C1 双轨"))
# —— parallel_register（v1.3 后新轮·pkg 标 criteria_config_version=v1.3）
def pv13(**over):
    return pkg("C", hit_keys=KEYS[:2], criteria_config_version="v1.3", **over)
G_INENV = {"gate-250": {"bacc": 0.7305, "kl": 3.1403}, "gate-500": {"bacc": 0.7288, "kl": 3.0454}}   # KL 0.0034→rel 1.08e-3＜3.58e-3
G_ENVOUT = {"gate-250": {"bacc": 0.7305, "kl": 3.1450}, "gate-500": {"bacc": 0.7288, "kl": 3.07807}}  # KL 超上沿 0.0233→rel 7.56e-3＞3.58e-3（r33 在册格）
rP1 = V.judge({"A": A, "C": pv13(gates=G_INENV, p3_smoke_pass=True, manifest_digest_match=True)})
check("V13-P1 前瞻·触发位过·带外量包络内 → 带外并列登记·可判读", rP1["judgable"] is True and rP1["label"] == "带外并列登记" and rP1["G-C1"]["register"].startswith("与 rep4/rep5"), json.dumps(rP1["G-C1"].get("cells_detail", {}).get("gate-250.kl"), ensure_ascii=False))
rP2 = V.judge({"A": A, "C": pv13(gates=G_INENV)})
check("V13-P2 前瞻·触发位缺 → 回落 F4 INVALID·不可判读", rP2["judgable"] is False and rP2["label"] == "INVALID(G-C1·触发位未过)" and any("F4(v1.3 回落)" in x for x in rP2["failures"].get("X", [])))
rP3 = V.judge({"A": A, "C": pv13(gates=G_ENVOUT, p3_smoke_pass=True, manifest_digest_match=True)})
check("V13-P3 前瞻·触发位过·KL 超包络 → 该格标包络外·整轮「带外并列·解释须谨慎」·仍可判读", rP3["judgable"] is True and rP3["label"] == "带外并列·解释须谨慎" and rP3["G-C1"]["envelope_out_cells"] == ["gate-500.kl"], json.dumps(rP3["G-C1"]["cells_detail"]["gate-500.kl"], ensure_ascii=False))
rP4 = V.judge({"A": A, "C": pv13(gates=G_ENVOUT, p3_smoke_pass=False, manifest_digest_match=True)})
check("V13-P4 前瞻·触发位假（冒烟未过）→ 回落 F4 INVALID", rP4["judgable"] is False and rP4["label"] == "INVALID(G-C1·触发位未过)")
# —— 复位 legacy（防运行态串场）
V.configure(None)
check("V13-5 configure(None) 复位 legacy_f4·NC8 语义回归", V.C1_MODE == "legacy_f4" and V.C1_CONFIG is None)


# ============ v1.4 升版用例（PI 2026-12-06 20:33:58 帧二.B-1 位③④·parallel_register 升版实施·兑付窗 2026-12-06）============
cfg_sha_v14 = V.configure(CFG_V14)
check("V14-0 配置载入: sha16=a0e0314406879b11·模式切至 v13_clause", cfg_sha_v14 == "a0e0314406879b11" and V.C1_MODE == "v13_clause", "%s/%s" % (cfg_sha_v14, V.C1_MODE))
G_OOB = {"gate-250": {"bacc": 0.7305, "kl": 3.1403}, "gate-500": {"bacc": 0.7288, "kl": 3.0454}}   # KL 3.1403＜带下沿 3.1437（在册带外格·包络内）
def pv14(**over):
    return pkg("C", hit_keys=KEYS[:2], criteria_config_version="v1.4", **over)
# —— M1 版本标记耦合（升版本旨）：v1.4 标记 → parallel_register 轨（v13 字面「== v1.3」下将误入 dual_track）
rM1 = V.judge({"A": A, "C": pv14(gates=G_INENV, p3_smoke_pass=True, manifest_digest_match=True)})
check("V14-M1 v1.4 标记·触发位过·带外包络内 → 带外并列登记·可判读", rM1["judgable"] is True and rM1["label"] == "带外并列登记" and rM1["G-C1"]["register"].startswith("与 rep4/rep5"), json.dumps(rM1["G-C1"].get("cells_detail", {}).get("gate-250.kl"), ensure_ascii=False))
# —— M2 v1.3 标记回归：同轨不回退
rM2 = V.judge({"A": A, "C": pv13(gates=G_INENV, p3_smoke_pass=True, manifest_digest_match=True)})
check("V14-M2 v1.3 标记回归·仍 parallel_register 轨", rM2["judgable"] is True and rM2["label"] == "带外并列登记")
# —— M3 v1.4 触发位缺 → 回落 F4 INVALID
rM3 = V.judge({"A": A, "C": pv14(gates=G_INENV)})
check("V14-M3 v1.4 标记·触发位缺 → 回落 F4 INVALID·不可判读", rM3["judgable"] is False and rM3["label"] == "INVALID(G-C1·触发位未过)")
# —— M4 v1.4 包络外格
rM4 = V.judge({"A": A, "C": pv14(gates=G_ENVOUT, p3_smoke_pass=True, manifest_digest_match=True)})
check("V14-M4 v1.4 标记·KL 超包络 → 「带外并列·解释须谨慎」·envelope_out_cells=[gate-500.kl]", rM4["judgable"] is True and rM4["label"] == "带外并列·解释须谨慎" and rM4["G-C1"]["envelope_out_cells"] == ["gate-500.kl"])
# —— M5 未标版本（r33 代）在 v1.4 配置下仍双轨
rM5 = V.judge({"A": A, "C": pkg("C", hit_keys=KEYS[:2], gates=G_OOB)})
check("V14-M5 未标版本回归·v1.4 配置下仍双轨（INVALID 执行栏‖N/A 适用性栏）", rM5["judgable"] is True and rM5["label"].startswith("G-C1 双轨"))
# —— M6 域属性四格 null 用例（cg4b7 型接口·v1.4 新轮承接口）：触发位过 → 并列登记·缺读数格如实标·包络无参照如实录
rM6 = V.judge({"A": A, "C": pv14(gates={}, p3_smoke_pass=True, manifest_digest_match=True)})
_cd = rM6["G-C1"].get("cells_detail", {})
check("V14-M6 v1.4 标记·G-C1 四格 null（域属性·带检点缺位）·触发位过 → 带外并列登记·四格标「缺读数」", rM6["judgable"] is True and rM6["label"] == "带外并列登记" and len(_cd) == 4 and all(_cd[k]["status"] == "缺读数" and _cd[k].get("envelope_exceeded") is None for k in _cd), json.dumps(sorted(_cd.keys()), ensure_ascii=False))
rM6b = V.judge({"A": A, "C": pv14(gates={}, p3_smoke_pass=False, manifest_digest_match=True)})
check("V14-M6b 域属性四格 null·触发位假 → 回落 F4 INVALID", rM6b["judgable"] is False and rM6b["label"] == "INVALID(G-C1·触发位未过)")
# —— 复位 legacy（防运行态串场）
V.configure(None)
check("V14-7 configure(None) 复位 legacy_f4", V.C1_MODE == "legacy_f4" and V.C1_CONFIG is None)

# —— 输出
total = len(L); summary = "selftest_v14: %d/%d PASS（原 28 例基线＋v1.3 分轨 8 例＋v1.4 升版 %d 例）" % (n_ok, total, total - 36)
L.append(summary); print("\n".join(L))
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "evidence"), exist_ok=True)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "evidence", "evidence_reading_validator_v14_selftest.txt"), "w", encoding="utf-8").write(
    "# 读数包校验器 v1.4 自测 · 合成读数包（非实验读数）· criteria_v3 v1.3/v1.4 g_c1_clause 分轨\n# 配置 sha16 v1.3=87271f5c51f86402／v1.4=a0e0314406879b11·validator v1.4 sha16 见兑付回执\n" + "\n".join(L) + "\n")
sys.exit(0 if n_ok == total else 1)
