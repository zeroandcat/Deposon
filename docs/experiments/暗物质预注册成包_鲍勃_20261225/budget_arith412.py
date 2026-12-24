#!/usr/bin/env python3
"""budget_arith412.py — 队412 链包估时纯算术（输入全取在册值·件:行逐条列·0 采模型自估〔A.36〕·阈值/n 0 预填＝估时以 n_seeds×g 为参）。
输出 budget_arith412.json（stdout 同形）。"""
import json

IN = {
    # —— 在册实测读数（机2 RTX 4090·0.6B）——
    "R1_nl_greedy_s": 109.0, "R1_nl_nll_s": 136.0, "R1_n_seeds": 20,
    "R1_src": "experiments/PR_展望06B4B_预注册_鲍勃_20261223/估时实算_段级_队295_20261223.py L5 R1_NL=136+109（第 1 轮 NL 段·n=20·0.6B·该轮机位 GPU 型号行本窗未定位→如实列）",
    "R2_fullchain_wall_s": 1605.6, "R2_n_seeds": 20,
    "R2_src": "experiments/PR_CELL第2轮读数_鲍勃_20261223/readings_fire300_done/fire288_a9k_r2_20261223/readings/budget_log.json wall_s=1605.6（n=20 全链）＋同目录 run_summary.json L17 gpu=RTX 4090",
    # —— 在册估锚（标「估」·非读数）——
    "smoke_s": 13.64, "smoke_src": "同 R1 脚本 L9 SMOKE（队254 e 项 wall 13.64 s·实测）",
    "stats_s": 30.0, "stats_src": "同 R1 脚本 L13 STATS=30（估）",
    "tail_s": 600.0, "tail_src": "experiments/点火链包_机2_鲍勃_20261223/CHAIN_MANIFEST.json items[C1].est_s.tail=600（估）",
    "reg_scan_s_per_run": 0.004, "reg_scan_src": "本窗 tiny 读数（win_pkg412_20261225/tiny_readings_412.json·单场景 ≤0.0024 s·登记＋扫描·量级上读·窗域证据）",
    # —— 门与单价 ——
    "single_window_gate_s": 7200.0, "gate_src": "同 CHAIN_MANIFEST.json idle_hard_gate_s=7200",
    "upper_cap_s": 27330.0, "upper_src": "任务书载值「上限 27,330 s」（本窗对表用）",
    "price_yuan_per_gpu_h": 2.18,
}
gen = IN["R1_nl_greedy_s"] / IN["R1_n_seeds"]      # 5.45 s/seed（生成段·greedy）
score = IN["R1_nl_nll_s"] / IN["R1_n_seeds"]        # 6.8 s/seed（评分段·nll）
jump_lo, jump_hi = 0.0, score                       # 臂 C 跳跃度量：在册 0 同族读数→以前向前向读出代理上界（标估·代理）
fixed = IN["smoke_s"] + IN["stats_s"] + IN["tail_s"]
lo_run, hi_run = gen + score + jump_lo + IN["reg_scan_s_per_run"], gen + score + jump_hi + IN["reg_scan_s_per_run"]


def total(n_seeds, g, run_s):
    runs = n_seeds * g * 2   # 两径（随机／诱导）
    s = fixed + runs * run_s
    return {"n_seeds": n_seeds, "r_grid_points": g, "runs_two_paths": runs, "total_s": round(s, 1), "gpu_h": round(s / 3600, 4),
            "yuan": round(s / 3600 * IN["price_yuan_per_gpu_h"], 2), "x1p45_upper_s": round(s * 1.45, 1),
            "under_single_gate": s <= IN["single_window_gate_s"], "under_upper_cap": s <= IN["upper_cap_s"]}


out = {
    "item": "队412 暗物质四臂预注册链包估时（规划面·估·未生效·阈值与 n 0 预填＝以 n_seeds×g 为参）",
    "per_run_s": {"gen_greedy": gen, "score_nll": score, "jump_measure_lo": jump_lo, "jump_measure_hi_proxy": jump_hi,
                  "reg_access_scan": IN["reg_scan_s_per_run"], "lo": round(lo_run, 3), "hi": round(hi_run, 3),
                  "note": "每跑＝1 seed×1 径×1 r 网格点；单位＝每 seed 的 NL 段（段内题数在册未定位→s/题不可换算·如实列）"},
    "fixed_s": {"smoke": IN["smoke_s"], "stats": IN["stats_s"], "tail": IN["tail_s"], "sum": fixed},
    "formula": "total_s = fixed + n_seeds × g × 2 × per_run_s",
    "break_even_runs": {"single_gate_hi": int((IN["single_window_gate_s"] - fixed) // hi_run),
                        "upper_cap_hi": int((IN["upper_cap_s"] - fixed) // hi_run)},
    "illustrative_unpinned": {"note": "示算输入未钉（n/g/阈值 0 预填维持）·仅示量级·非读数非预算冻结值",
                              "n10_g3_lo": total(10, 3, lo_run), "n10_g3_hi": total(10, 3, hi_run),
                              "n20_g5_hi": total(20, 5, hi_run)},
    "segment_resume": {"unit": "1 seed 块＝g×2 跑", "per_block_hi_s_formula": "g × 2 × per_run_hi",
                       "block_cap_s": IN["single_window_gate_s"] - fixed,
                       "max_g_per_block_at_hi": int((IN["single_window_gate_s"] - fixed) // (2 * hi_run)),
                       "resume_point": "已完成 seed 块序号（run_ledger.jsonl start/exit 事件式·run_pr_contrast237.py L282–L291/L331 形制）",
                       "checkpoint_files": ["reg_ledger.jsonl（hash 链·append-only·重开 recover）", "per_seed.json（逐 seed 读数·已读件在档＝中断保险）",
                                            "run_ledger.jsonl（start/blocked/exit）", "a55/<tag>_best_effect_pt.pt（最优效果 pt〔A.55〕）"]},
    "inputs": IN,
    "not_estimated": ["诱导径若取丙读（他模型输出）→外部模型调用段在册 0 锚·不估（如实列）",
                      "臂 C 若取 R5 乙读（外部文本嵌入空间）→外部嵌入模型调用·在册 0 锚·不估",
                      "4B 载体域→在册 0.6B→4B 换算系数仅队392 一例（非同族量度）·0 外推"],
}
print(json.dumps(out, ensure_ascii=False, indent=1))
