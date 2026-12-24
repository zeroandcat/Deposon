#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队382｜C3 评分段卡时算术件（纯算术·输入全取在册值·0 采模型自估·读数 0 预填）→ budget_arith382.json

在册锚（只读·逐条）：
  A8  队301 P-04 `6db2481beb46a684` 估时行＝四态×2×200 题≈870 s（预注册拟定值·估·S2 §一 A8 同载）→ 每题评分单位＝870/(4×2×200)＝0.54375 s/题
      （每题＝4 候选 teacher-forced 前向·题集 B 含 3 题 3 选 1→按每题 4 候选读法＝保守侧〔A.25〕）
  A2  S2 `S2_C1-C3卡时预算口径_队371` A2＝smoke 600／tail 600（预案值）；上界系数 1.45（budget_arith379 同用）
  A3  单窗硬门 7,200 s（CHAIN_MANIFEST idle_hard_gate_s）
  L   模型加载 load_s 4.07（队254 机2 RTX 4090 实锚·链包 items[C3].est_s.basis 载）→每段 1 次
  价  2.18 元/(卡·时)〔A.36〕平铺直算
算式：段（一臂×一基准）上限＝(200×0.54375×1.45)＋4.07×1.45；总上限＝smoke＋臂数×2×段上限＋tail。
生成面段（评审 50 题×2 基准×max_new_tokens=32）＝在册 0 单位锚→不估不冻结（如实列）；评审段估时＝不估（钉定 (5)·读数窗 smoke 后定）。
"""
import json
import os

PER_Q_S = 870.0 / (4 * 2 * 200)      # A8 → 0.54375 s/题
UP, SMOKE, TAIL, GATE, PRICE, LOAD_S = 1.45, 600.0, 600.0, 7200.0, 2.18, 4.07
N_Q, N_BENCH = 200, 2
JUDGES = ("deepseek-flash-1214", "minimax-M4")   # D4 补 §一·模名原名〔A.41④〕


def seg_upper():
    return round(N_Q * PER_Q_S * UP + LOAD_S * UP, 1)


def cost(s):
    return {"upper_s": round(s, 1), "gpu_h": round(s / 3600, 4), "yuan": round(s / 3600 * PRICE, 2)}


SU = seg_upper()
arms = {}
for n in (4, 8):
    total = SMOKE + n * N_BENCH * SU + TAIL
    segs = n * N_BENCH
    wins = 1 if total <= GATE else int(-(-(segs * SU + SMOKE + TAIL) // (GATE - SMOKE - TAIL)))   # 每窗净容量＝硬门−smoke−tail
    arms["arms_%d" % n] = {"n_segments": segs, "total": cost(total), "under_single_gate": total < GATE,
                           "windows_if_segmented": int(wins),
                           "judge_calls_cap": n * N_BENCH * 50 * 2, "judge_concurrency_max": 2, "judge_time_est": "不估（smoke 后定）"}

out = {"item": "C3 评分段卡时算术（队382·规划面拟定值·未生效）",
       "inputs": {"per_question_s": PER_Q_S, "per_question_anchor": "P-04 870 s÷(4 态×2×200 题)〔A8〕", "upper_factor": UP, "n_questions": N_Q,
                  "n_bench": N_BENCH, "model_load_s": LOAD_S, "load_anchor": "队254 机2 4090 实锚 4.07 s", "win_smoke_s": SMOKE, "win_tail_s": TAIL,
                  "single_window_gate_s": GATE, "price_yuan_per_gpu_h": PRICE},
       "segment_upper_s": SU, "segment_rule": "一段＝一臂×一基准·段目录续点·断点文件＝c3_per_question.json＋c3_seg.json＋exit_rc.json〔A.55 保留制〕",
       "by_arms": arms,
       "not_estimated": ["生成面段（50 题×2 基准×32 token 贪心）＝在册 0 单位锚·不估不冻结·读数窗 smoke 后补",
                         "评审段（评判器双评）＝不估（主控钉定 (5)）"],
       "candidate_forward_count": {"per_arm_per_bench": N_Q * 4, "note": "题集 B 3 题 3 选 1→实际 797＜800·按 800 读＝保守侧"},
       "freeze_rule": "拟定值·有卡窗 smoke 锁定后先于读数冻结（S2 §三）·运行中 0 硬帽派生自停〔A.59〕"}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "budget_arith382.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"segment_upper_s": SU, "by_arms": arms}, ensure_ascii=False))
