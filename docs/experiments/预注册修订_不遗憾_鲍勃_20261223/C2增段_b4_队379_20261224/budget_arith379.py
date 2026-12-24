#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队379｜C2 三臂×两档卡时预算增补（纯算术·输入全取在册值·0 采模型自估·读数 0 预填）→ budget_arith379.json

在册锚（只读）：队295 估时实算_段级 `SMOKE 14／R2_MAIN40 934.5（S=30·n=40·A1+A8 训练＋读出）／R2_S55 7／R1_OTHER−SMOKE 47／FP64_UB 120／
R1_NL 245（÷20×n）／STATS 30`·上界系数 1.45（central 1,642.5×1.45＝2,381.6≈R2-9 钉 2,382 自洽）；S2 预算口径 A1 S3 段 68 s×8 probe；
A2 smoke 600／tail 600（预案值）；A3 单窗硬门 7,200 s；有效性门读出 1,000（S2 C2 行·估）；单价 2.18 元/(卡·时)〔A.36〕。
S=100 读法（保守上界·估）：主环按步数线性放大 ×(100/30)（训练与读出未分项计时在册 0 锚→整体计·如实列）。
"""
import json
import os

SMOKE_ANCHOR, MAIN40, S55, OTHER, FP64, NL40, STATS, UP = 14.0, 934.5, 7.0, 47.0, 120.0, 245.0 / 20 * 40, 30.0, 1.45
READ_UNIT, N_PROBES = 68.0, 8
WIN_SMOKE, WIN_TAIL, VALIDITY, GATE, PRICE = 600.0, 600.0, 1000.0, 7200.0, 2.18
N_ARMS, STEPS = 3, (30, 100)


def seg(s):
    main = MAIN40 * UP * s / 30
    rest = (SMOKE_ANCHOR + S55 + OTHER + FP64) * UP + NL40 * UP + STATS
    probe = READ_UNIT * N_PROBES
    return {"steps": s, "main_upper_s": round(main, 1), "nl_upper_s": round(NL40 * UP, 1), "smoke_anchor_s55_other_fp64_upper_s": round((SMOKE_ANCHOR + S55 + OTHER + FP64) * UP, 1),
            "stats_s": STATS, "probe_readout_upper_s": probe, "upper_s": round(main + rest + probe, 1)}


segs = {s: seg(s) for s in STEPS}
total = WIN_SMOKE + N_ARMS * sum(v["upper_s"] for v in segs.values()) + VALIDITY + WIN_TAIL
# 窗序（每窗 ≤ 硬门·每窗含尾块 600·首窗含 smoke 600）：W1＝2×S30 段·W2＝1×S30＋有效性门·W3–W5＝各 1×S100 段
wins = [("W1", ["smoke", "arm×S30", "arm×S30", "tail"], WIN_SMOKE + 2 * segs[30]["upper_s"] + WIN_TAIL),
        ("W2", ["arm×S30", "validity", "tail"], segs[30]["upper_s"] + VALIDITY + WIN_TAIL)]
for i in range(3):
    wins.append(("W%d" % (3 + i), ["arm×S100", "tail"], segs[100]["upper_s"] + WIN_TAIL))


def cost(s):
    return {"gpu_h": round(s / 3600, 4), "yuan": round(s / 3600 * PRICE, 2)}


out = {"item": "C2 三臂（all-ones／noisy-step-buffer／b4 carrier 单独随机化）×两档 卡时预算增补（队379·规划面拟定值·未生效）",
       "inputs": {"main40_s30_upper_x1p45": round(MAIN40 * UP, 1), "upper_factor": UP, "central_total_check_s": round(SMOKE_ANCHOR + MAIN40 + S55 + OTHER + FP64 + NL40 + STATS, 1),
                  "probe_readout_per_unit_s": READ_UNIT, "n_probes": N_PROBES, "n_arms": N_ARMS, "win_smoke": WIN_SMOKE, "win_tail": WIN_TAIL,
                  "validity_readout_est_s": VALIDITY, "single_window_gate_s": GATE, "price_yuan_per_gpu_h": PRICE,
                  "anchors": "队295 估时实算_段级（R2_MAIN40 等）＋S2_C1-C3卡时预算口径_队371 A1–A3＋A.36 单价"},
       "per_segment_arm_tier": {("S%d" % s): v for s, v in segs.items()},
       "total": {"upper_s": round(total, 1), **cost(total), "windows": len(wins), "multiple_of_single_gate": round(total / GATE, 2)},
       "window_plan": [{"window": w, "contents": c, "upper_s": round(v, 1), "under_gate": v < GATE, "margin_s": round(GATE - v, 1)} for w, c, v in wins],
       "s100_note": "S=100 段＝主环整体按步数线性放大（训练／读出在册未分项计时→保守上界·估）·smoke 后重冻结",
       "freeze_rule": "拟定值·有卡窗 smoke 锁定后先于读数冻结（S2 §三）·运行中 0 硬帽派生自停〔A.59〕·分段形制＝一段一臂×一档·续点＝段目录·断点文件＝c2_seg.json＋exit_rc.json"}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "budget_arith379.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"total": out["total"], "segs": {k: v["upper_s"] for k, v in out["per_segment_arm_tier"].items()},
                  "wins": [(w["window"], w["upper_s"], w["margin_s"]) for w in out["window_plan"]]}, ensure_ascii=False))
