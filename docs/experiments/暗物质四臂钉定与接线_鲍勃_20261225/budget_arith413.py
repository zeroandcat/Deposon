#!/usr/bin/env python3
"""budget_arith413.py — 队413 估时刷新件算术（承 budget_arith412.py 形制·输入＝在册读数转引·0 采模型自估〔A.36〕）
刷新点＝R5 钉甲-1（输入嵌入矩阵行·0 前向）→ S4 臂 C 跳跃度量＝查表＋余弦·CPU 量级（按 0 计·候选）→ per_run lo=hi。
"""
import json

S0_SMOKE, S1_REG, S2_GEN, S3_SCORE, S4_LOOKUP, S5_STATS, S6_TAIL = 13.64, 0.004, 5.45, 6.8, 0.0, 30.0, 600.0
PRICE, GATE, CAP, MARGIN = 2.18, 7200.0, 27330.0, 1.45
per_run_lo = S1_REG + S2_GEN + S3_SCORE + S4_LOOKUP
per_run_hi = per_run_lo                     # R5 甲-1 候选：上界同收敛（S4 由代理上界 6.8 → 0）
fixed = S0_SMOKE + S5_STATS + S6_TAIL


def chain(n, g, per_run):
    s = fixed + n * g * 2 * per_run
    return {"runs": n * g * 2, "total_s": round(s, 1), "hours": round(s / 3600, 2), "yuan": round(s / 3600 * PRICE, 2),
            "with_margin_s": round(s * MARGIN, 1), "with_margin_yuan": round(s * MARGIN / 3600 * PRICE, 2)}


out = {"per_run_s": {"lo": round(per_run_lo, 3), "hi": round(per_run_hi, 3), "note": "S4=0 候选（R5 甲-1 查表·CPU 量级按 0 计）·冒烟锚后实测重钉"},
       "fixed_s": round(fixed, 2), "n20_g5": chain(20, 5, per_run_lo), "n10_g3": chain(10, 3, per_run_lo),
       "block_1seed_s": round(5 * 2 * per_run_lo, 2), "blocks_per_window": int((GATE - fixed) // (5 * 2 * per_run_lo)),
       "breakeven_runs_gate": int((GATE - fixed) // per_run_lo), "breakeven_runs_cap": int((CAP - fixed) // per_run_lo),
       "seed_block_runs": 10, "price": PRICE, "gate_s": GATE, "cap_s": CAP, "margin": MARGIN,
       "not_estimated": ["诱导径若取丙读（他模型输出）＝外部调用段在册 0 锚", "R5 乙读（末层隐状态列·备选）＝需前向·在册同族读数 0",
                         "R2 诊断读出位增量成本＝在册 0 同族读数", "s/题读数缺位不估（队412 估时件 §一 沿）"]}
print(json.dumps(out, ensure_ascii=False, indent=1))
