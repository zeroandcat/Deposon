#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队454｜C2 补位重算件（鲍勃·纯案头 CPU·重算输入＝c2_offline_stats_429.json 只读·补位域 0 回改·0 verdict 自宣·final=None 归主控〔A.45〕）

口径＝队429 补位件同形逐行对位（32 表行）：
  ·noisy_step 16 行「t 区间代位」位＝以 stats_dci454.d_ci_nct454 重算 d 的 95% 非中心 t 区间（成功／仍不可计算如实列原因）
  ·all_ones 16 行维持「不定」（Δ 方差 0·回执_主控_队429验收 §二.2 候选 (c)·n_eff=1·d/p/CI 不定）·0 计算 0 改
  ·方向行数（true>pseudo／true>sham／both）／p_t／p_wilcoxon／Holm p／tau_num＝原值照录（0 重算）
  ·判死线位 ci_lo_gt_tau／ci95_upper_lt_0.5＝同式机械布尔（区间对 tau_num_seed0／0.5）·仅列对照·0 判生死
本地脚本名 0 与标准库同名。
"""
import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
C2JSON = os.path.join(EXP, "C2离线统计补位_鲍勃_20261225", "c2_offline_stats_429.json")
C2JSON_SHA16 = "fb622b5d580e7e76"
STATS = os.path.join(HERE, "stats_dci454.py")
OUT = os.path.join(HERE, "c2_dci_recompute_454.json")
SEGS = ["all_ones_S30", "all_ones_S100", "noisy_step_S30", "noisy_step_S100"]
CARRY = ["n", "status", "reason", "d_hat", "t", "p_t", "p_wilcoxon", "p_holm", "true_gt_pseudo_of_n", "true_gt_sham_of_n", "direction_both_of_n", "tau_num_seed0",
         "mean_delta", "sd_delta", "mean_D_true", "mean_D_sham", "mean_D_pseudo"]


def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def load(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def main():
    if os.path.exists(OUT):
        sys.stderr.write("FAIL-LOUD rc=2: 出口件 0 覆盖守卫\n")
        return 2
    got = sha16(C2JSON) if os.path.exists(C2JSON) else None
    if got != C2JSON_SHA16:
        sys.stderr.write("FAIL-LOUD rc=2: 重算输入指纹不符 %s!=%s\n" % (got, C2JSON_SHA16))
        return 2
    S = load(STATS, "stats_dci454_recomp")
    src = json.load(open(C2JSON, encoding="utf-8"))
    res = {"item": "C2 补位重算件（队454·d_ci_nct454 重算·机械对位·0 判读）", "input": os.path.relpath(C2JSON, EXP), "input_sha16": C2JSON_SHA16,
           "stats_dci454_sha16": sha16(STATS), "nct_function": "stats_dci454.d_ci_nct454（括区自适应·bisection 逐字沿 r337 底本序）",
           "segments": {}, "final": None, "verdict": None,
           "note": "机械对位件·判死线位仅列同式机械布尔对照·0 判生死·定谳归主控验收位〔A.45〕·C2 verdict 0 自宣",
           "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    n_rows = n_ind = n_recomp = n_ok = n_fail = n_old_fail = n_old_ci = n_old_ci_eq = 0
    for s in SEGS:
        seg = src["segments"][s]
        per = {}
        for p, r in seg["per_probe"].items():
            row = {k: r.get(k) for k in CARRY}
            row["old"] = {"d_ci95_nct": r.get("d_ci95_nct"), "ci_note": r.get("ci_note"), "d_ci95_t_interval_stand_in": r.get("d_ci95_t_interval_stand_in"),
                          "ci_lo_gt_tau": r.get("ci_lo_gt_tau"), "ci95_upper_lt_0.5": r.get("ci95_upper_lt_0.5")}
            row["new"] = None
            if r.get("status") == "indeterminate":
                n_ind += 1
                row["new"] = {"d_ci95_nct": None, "computed": False, "note": "all_ones Δ 方差 0＝维持「不定」·0 计算（回执 §二.2 候选 (c)·n_eff=1）"}
            else:
                n_recomp += 1
                if r.get("d_ci95_nct") is None:
                    n_old_fail += 1
                else:
                    n_old_ci += 1
                try:
                    lo, hi, meta = S.d_ci_nct454(r["n"], r["t"], return_meta=True)
                    ci = [lo, hi]
                    eq_old = (bool(ci[0] == r["d_ci95_nct"][0] and ci[1] == r["d_ci95_nct"][1])) if r.get("d_ci95_nct") is not None else None
                    if eq_old:
                        n_old_ci_eq += 1
                    tau = r.get("tau_num_seed0")
                    row["new"] = {"d_ci95_nct": ci, "computed": True, "delta_L": meta["delta_L"], "delta_U": meta["delta_U"], "B": meta["B"], "B0": meta["B0"],
                                  "widen": meta["widen"], "endpoints": meta["endpoints"], "bracket_formula": meta["bracket_formula"],
                                  "new_equals_old_bitwise": eq_old,
                                  "new_minus_t_stand_in": [ci[0] - r["d_ci95_t_interval_stand_in"][0], ci[1] - r["d_ci95_t_interval_stand_in"][1]],
                                  "ci_lo_gt_tau": (bool(ci[0] > tau) if tau is not None else None),
                                  "ci95_upper_lt_0.5": bool(ci[1] < 0.5)}
                    n_ok += 1
                except SystemExit as e:
                    n_fail += 1
                    row["new"] = {"d_ci95_nct": None, "computed": False, "reason": "d_ci_nct454 fail-loud SystemExit rc=%s" % (e.code,)}
                except Exception as e:  # noqa: BLE001 - 仅登记
                    n_fail += 1
                    row["new"] = {"d_ci95_nct": None, "computed": False, "reason": "d_ci_nct454 异常 %s: %s" % (type(e).__name__, str(e)[:120])}
            per[p] = row
            n_rows += 1
        res["segments"][s] = {"seg_file_sha16": seg.get("seg_file_sha16"), "n_rows": seg.get("n_rows"), "digest_A1_unique": seg.get("digest_A1_unique"),
                              "per_probe": per, "variance_decomp_delta_原值照录": seg.get("variance_decomp_delta"),
                              "n_indeterminate_probes": seg.get("n_indeterminate_probes")}
    res["missing_segments_原值照录"] = src.get("missing_segments")
    res["summary"] = {"n_table_rows": n_rows, "n_indeterminate_rows_maintained": n_ind, "n_recomputed_rows": n_recomp, "n_new_success": n_ok, "n_new_fail_loud": n_fail,
                      "n_old_fail_loud": n_old_fail, "n_old_had_ci": n_old_ci, "n_old_had_ci_and_new_bitwise_equal": n_old_ci_eq,
                      "mechanical_bool_counts_new": {
                          "ci_lo_gt_tau_true": sum(1 for s in SEGS for r in res["segments"][s]["per_probe"].values() if r["new"] and r["new"].get("ci_lo_gt_tau") is True),
                          "ci95_upper_lt_0.5_true": sum(1 for s in SEGS for r in res["segments"][s]["per_probe"].values() if r["new"] and r["new"].get("ci95_upper_lt_0.5") is True)},
                      "note": "机械布尔仅对照·0 判生死·C2 verdict 归主控"}
    res["t_end"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(res["summary"], ensure_ascii=False))
    return 0 if n_fail == 0 else 0  # 仍不可计算行如实列≠失败（0 补造）


if __name__ == "__main__":
    sys.exit(main())
