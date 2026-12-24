#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队378｜C1 预算重算（优化后上界·段级可溯·纯算术·0 采模型自估）→ budget_arith378.json

输入全取在册值（S2 §一锚 A1–A4）·本脚本只做加减乘除。
"""
import json
import os

SMOKE, TRAIN_STATE, CACHE, READ_UNIT, STATS = 600.0, 934.5 / 40, 1173.0, 68.0, 30.0   # A2 smoke / A4 逐态(934.5÷40) / A1 S5 / A1 S3 / S2
N_PROBES, N_STATES = 8, 10
CHILD_START = 600.0   # 子进程启动段（载模型＋回读落盘态）在册 0 独立锚→取 A2 smoke 预案值作上界（smoke 含载模型·保守侧）
PRICE = 2.18          # 元/(卡·时)〔A.36〕


def upper(n_states, with_smoke, reuse, split=None):
    seg = n_states if split is None else n_states // split
    read = READ_UNIT * N_PROBES * seg / N_STATES
    base = (SMOKE if with_smoke else 0) + TRAIN_STATE * seg + CACHE + read + STATS
    full = CACHE + TRAIN_STATE * seg + read                      # 单变体现码径成本（S2 §二·threads1 进程内变体保守同计·0 改）
    a6 = full + 2 * ((read + CHILD_START) if reuse else full)   # threads1 变体成本 0 改＋2 个子进程
    return {"smoke": SMOKE if with_smoke else 0, "train_states": TRAIN_STATE * seg, "fp64_cache": CACHE,
            "readout_8probe": read, "a6_two_children": a6, "stats": STATS, "upper_s": round(base + a6, 1)}


cur = upper(N_STATES, True, False)
opt_pinned = round(cur["upper_s"] - 2 * (CACHE + TRAIN_STATE * N_STATES), 1)     # 主控钉定式：现码径减 2×(重缓存＋重训)
opt = upper(N_STATES, True, True)
segs = [upper(N_STATES, k == 0, True, split=3 if k < 2 else None) for k in range(3)]
seg = [dict(with_smoke=(k == 0), n_states=4 if k < 2 else 2, **upper(4 if k < 2 else 2, k == 0, True)) for k in range(3)]


def cost(s):
    return {"gpu_h": round(s / 3600, 4), "yuan": round(s / 3600 * PRICE, 2)}


out = {"item": "C1 卡时预算重算（队378·优化后上界·拟定值·未生效）", "inputs": {"smoke": SMOKE, "train_per_state": round(TRAIN_STATE, 4),
       "fp64_cache": CACHE, "readout_per_unit": READ_UNIT, "stats": STATS, "n_probes": N_PROBES, "n_states": N_STATES,
       "child_start_upper": CHILD_START, "price_yuan_per_gpu_h": PRICE, "single_window_gate_s": 7200,
       "anchors": "S2_C1-C3卡时预算口径_队371 §一 A1/A2/A4（只读）"},
       "current_code_path": dict(cur, **cost(cur["upper_s"])),
       "optimized_pinned_by_controller": {"formula": "现码径 − 2×(fp64 缓存 1,173＋重训 234)＝5,619.2（回执_主控_队371验收 §二.3 值）",
                                          "upper_s": opt_pinned, **cost(opt_pinned), "note": "子进程启动段 0 计"},
       "optimized_conservative": dict(opt, **cost(opt["upper_s"]),
                                      note="子进程启动段 2×600 计入（保守上界读法·席侧补列）"),
       "under_single_window_gate": {"pinned": opt_pinned < 7200, "conservative": opt["upper_s"] < 7200,
                                    "margin_conservative_s": round(7200 - opt["upper_s"], 1)},
       "segmented_fallback": {"segment_s": [x["upper_s"] for x in seg], "total_s": round(sum(x["upper_s"] for x in seg), 1),
                              "each_under_gate": all(x["upper_s"] < 7200 for x in seg), "detail": seg},
       "freeze_rule": "预算为规划面拟定值·有卡窗 smoke 锁定后、先于读数冻结（S2 §三）·运行中 0 硬帽派生自停〔A.59〕"}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "budget_arith378.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ("current_code_path", "optimized_pinned_by_controller", "optimized_conservative", "under_single_window_gate")},
                 ensure_ascii=False))
print(out["segmented_fallback"]["segment_s"], out["segmented_fallback"]["total_s"])
