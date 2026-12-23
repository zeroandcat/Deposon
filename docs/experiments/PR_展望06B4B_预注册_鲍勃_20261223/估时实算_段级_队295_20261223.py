#!/usr/bin/env python3
"""队295 估时实算脚本（纯算术·输入全取在册值·0 读数预填）。输出 JSON 至 stdout。"""
import json
# 0.6B 在册段级输入（秒）
R1_WALL = 808.7          # 第 1 轮 budget_log.json（n=20 全链）
R1_TRAIN = 378 + 123     # train A1 + train A8（round1_wall_breakdown_rough.json）
R1_NL = 136 + 109        # NL nll + NL greedy
R1_OTHER = 61            # 其余（含冒烟锚 13.64）
SMOKE = 14               # 队254 e 项 wall 13.64 s
R2_MAIN40 = 934.5        # fire276c 主环 40 seed 逐 seed 合计（队288 K1 L60）
R2_MAIN40_WALL = 911.0   # 墙钟差
R2_S55 = 7               # §五.5 直证核段（含 A6 两 rep 重训＋A7 三实现＋A9 读出）
FP64_UB = 120            # fp64 全链对照未单列计时→上界估（标「估」）
STATS = 30               # 统计块/出口件写盘·估
PER_SEED = R2_MAIN40 / 40
def chain(n, ratio, per_seed):
    main = per_seed * n
    scaling = SMOKE + main + R2_S55 + (R1_OTHER - SMOKE) + FP64_UB + R1_NL / 20 * n
    return {"smoke_anchor_s": SMOKE * ratio, "main_loop_s": main * ratio, "s55_direct_check_s": R2_S55 * ratio,
            "a3_perm_and_misc_s": (R1_OTHER - SMOKE) * ratio, "fp64_chain_ub_s": FP64_UB * ratio,
            "nl_per_seed_s": R1_NL / 20 * n * ratio, "stats_io_s": STATS,
            "total_central_s": round(scaling * ratio + STATS, 1), "total_upper_s_x1p45": round((scaling * ratio + STATS) * 1.45, 1)}
RATIO = 4.02e9 / 0.596e9
out = {"inputs": {"R1_WALL": R1_WALL, "R1_TRAIN": R1_TRAIN, "R1_NL": R1_NL, "R1_OTHER": R1_OTHER, "SMOKE": SMOKE,
                  "R2_MAIN40": R2_MAIN40, "R2_MAIN40_WALL": R2_MAIN40_WALL, "R2_S55": R2_S55, "FP64_UB_est": FP64_UB, "STATS_est": STATS,
                  "per_seed_s": PER_SEED, "param_ratio": RATIO, "R2_9_upper_pin_s": 2400},
       "06B": {"n40": chain(40, 1.0, PER_SEED), "n20": chain(20, 1.0, PER_SEED)},
       "4B_x_ratio": {"n40": chain(40, RATIO, PER_SEED), "n20": chain(20, RATIO, PER_SEED)},
       "4B_x_ratio_rounded_6p7": {"n40": chain(40, 6.7, PER_SEED), "n20": chain(20, 6.7, PER_SEED)},
       "price": {"unit_cny_per_gpu_h": 2.18,
                 "4B_n40_cny": round(chain(40, RATIO, PER_SEED)["total_upper_s_x1p45"] / 3600 * 2.18, 1),
                 "4B_n20_cny": round(chain(20, RATIO, PER_SEED)["total_upper_s_x1p45"] / 3600 * 2.18, 1)},
       "fp64_twin_bytes_4B": 4.02e9 * 8, "gpu_mem_bytes_4090": 24 * 1024**3}
print(json.dumps(out, ensure_ascii=False, indent=1))
