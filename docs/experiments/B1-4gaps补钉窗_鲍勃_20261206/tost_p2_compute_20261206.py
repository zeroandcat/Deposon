#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
B1-4 gaps 补钉窗 · Gap 5a TOST 实算脚本（2026-12-06·鲍勃-实验分析师）
授权径：PI 2026-12-06 11:11 帧二.B3-7「排程」＋PI 2026-12-04 11:47 帧 A1/C1 授权语
  「判死线或钉定值等均由文献值或预实验拟定，预算或目标以外的实验细节不在我可直裁面」
（真源 upload/6b1237e84b68003f004b95e3_粘贴文本1.txt sha16 815da73f6fb4480b·行6/行57 双行承引位）

口径钉定底本：
- 检验界 ±δ_A = 0.10（PR_FA1 正式件 dcabed7f86a06bcb §一 D5 在册钉定值·0 改）
- 双单侧 α = 0.05 · 等价 CI = 90%（CI = 100 − 2α·D5「TOST 90% CI」在册语）
  文献锚：Schuirmann, D.J. (1987). J Pharmacokinetics and Biopharmaceutics, 15, 657-680
  （TOST 原始文献·本轮 web 实证引用格式逐字命中·web 沿调研准用沿例如实注）
- 配对键 = qid（FA1 §三「配对键＝题 ID」）；配对差 = acc_X(qid) − acc_BASE(qid)
- readings 原始件只读（指纹落笔前实算核在册值·0 触）

输出：p_TOST = max(p_lower, p_upper)；90% CI（参数 t 口径）与在册 boot CI90 并呈；
      附 P1 非劣单侧检验（附件量化位·非出口判据·出口按呈单钉定值表 Gap2 层级）。
确定性：解析计算·0 重采样·0 种子依赖。纯本地 CPU 秒级（0 开机 0 GPU 0 SSH 0 凭据）。
"""

import json, math, hashlib, sys

READINGS_DIR = "experiments/FA1_四臂读数_鲍勃_20261204/machine_face_20261204T1807"
IN册 = {
    "FA-BASE": "01ac1b82aa4c5a5c",
    "FA-A":    "51cd8b7c577e60ae",
    "FA-B":    "c43c6be2295208e3",
}
DELTA_A = 0.10   # PR_FA1 D5 在册钉定值
DELTA_B = 0.10   # PR_FA1 D6 在册钉定值（P1 非劣附件位同值承引）
N_EXPECT = 500

def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

def acc_map(arm):
    recs = json.load(open(f"{READINGS_DIR}/out_readings_{arm}.json"))["readings"]
    return {x["qid"]: (1.0 if x["correct"] else 0.0) for x in recs}

def main():
    from scipy import stats

    # 门核：readings 指纹先核（0 触·只读）
    fp = {}
    for arm, expect in IN册.items():
        p = f"{READINGS_DIR}/out_readings_{arm}.json"
        got = sha16(p)
        fp[arm] = {"在册": expect, "本轮实算": got, "match": got == expect}
        if got != expect:
            print(f"FAIL-LOUD: {arm} readings 指纹不符 在册={expect} 实算={got}", file=sys.stderr)
            sys.exit(9)

    qb, qa, fb = acc_map("FA-BASE"), acc_map("FA-A"), acc_map("FA-B")
    qids = sorted(qb.keys())
    assert len(qids) == N_EXPECT, f"n={len(qids)} != {N_EXPECT} fail-loud"
    assert set(qids) == set(qa.keys()) == set(fb.keys()), "qid 集不恒等 fail-loud"

    def paired_stats(dm):
        n = len(dm)
        dbar = sum(dm) / n
        sd = math.sqrt(sum((x - dbar) ** 2 for x in dm) / (n - 1))
        return n, dbar, sd, sd / math.sqrt(n), n - 1

    # ---- P2 TOST（FA-A vs FA-BASE·检验界 ±δ_A·D5 在册）----
    diffs2 = [qa[q] - qb[q] for q in qids]
    n, dbar, sd, se, df = paired_stats(diffs2)

    def sci(x):
        return float(f"{x:.6e}")

    t_lower = (dbar + DELTA_A) / se   # H0_lower: d <= -δ_A·拒绝域右侧
    t_upper = (dbar - DELTA_A) / se   # H0_upper: d >= +δ_A·拒绝域左侧
    p_lower = sci(float(stats.t.sf(t_lower, df)))    # P(T >= t_lower)
    p_upper = sci(float(stats.t.cdf(t_upper, df)))   # P(T <= t_upper)
    p_tost = max(p_lower, p_upper)

    t_crit = float(stats.t.ppf(0.95, df))
    ci90_param = [round(dbar - t_crit * se, 6), round(dbar + t_crit * se, 6)]

    # ---- 附件位：P1 非劣单侧（FA-B vs FA-BASE·H0: d <= -δ_B·δ_B=0.10 D6 在册）----
    diffs1 = [fb[q] - qb[q] for q in qids]
    n1, dbar1, sd1, se1, df1 = paired_stats(diffs1)
    t_noninf = (dbar1 + DELTA_B) / se1
    p_noninf = sci(float(stats.t.sf(t_noninf, df1)))  # P(T >= t) 单侧

    out = {
        "meta": {
            "script": "tost_p2_compute_20261206.py",
            "date": "2026-12-06",
            "seat": "鲍勃-实验分析师",
            "authorizing_frame": "PI 2026-12-06 11:11 帧二.B3-7「排程」·B1-4 gaps 补钉窗（Gap 5a 实测位实算补钉）",
            "readings_fingerprint_check": fp,
            "readings_touched": False,
            "determinism": "解析计算·0 重采样·0 种子依赖·0 预填",
        },
        "pairing": {"n": n, "pair_key": "qid", "qid_set_identical": True},
        "P2_TOST": {
            "delta_A_在册": DELTA_A,
            "alpha_one_sided": 0.05,
            "equivalent_CI": "90%（CI = 100 − 2α·D5 在册语）",
            "dbar": round(dbar, 6),
            "s_d": round(sd, 6),
            "se": round(se, 8),
            "df": df,
            "t_lower": round(t_lower, 6),
            "t_upper": round(t_upper, 6),
            "p_lower_H0_d_le_neg_delta": p_lower,
            "p_upper_H0_d_ge_pos_delta": p_upper,
            "p_TOST_max": p_tost,
            "ci90_param_t": ci90_param,
            "ci90_boot_在册": [-0.008, 0.036],
            "ci_note": "参数 t 口径与在册 boot CI90 并呈·两口径差如实注（bootstrap B=2000 seed 20261205 系在册口径·参数 t 系本钉定细则解析径·两者互为稳健性复核位）",
            "literature_anchor": "Schuirmann, D.J. (1987). J Pharmacokinetics and Biopharmaceutics, 15, 657-680（本轮 web 实证引用格式逐字命中）",
            "mechanical_position_vs_alpha005": ("equivalent_CI_mechanical_pass" if p_tost < 0.05 else "not_passed"),
            "out_note": "出口语义沿负边界1：未过只能写「未检出差异」不等于等效；判定权 PI·本件只产机械值",
        },
        "P1_noninferiority_attachment": {
            "delta_B_在册": DELTA_B,
            "dbar": round(dbar1, 6),
            "s_d": round(sd1, 6),
            "t_noninf": round(t_noninf, 6),
            "p_one_sided_H0_d_le_neg_deltaB": p_noninf,
            "role": "附件量化位·非出口判据（P1 支柱②出口按呈单钉定值表 Gap2 层级·点估计机械位为主判）",
        },
        "cross_check": {
            "acc_diff_A_minus_base_在册": 0.014,
            "acc_diff_recomputed": round(dbar, 6),
            "match": round(dbar, 6) == 0.014,
            "scope_note": "McNemar 精确检验只用不一致对（b_ok_a_bad=13/a_ok_b_bad=20 在册·修正版统计件字段位）·TOST 用全 500 题配对差·两检验子集口径分立如实注（呈单 Gap5 细则位）",
        },
    }
    with open("experiments/B1-4gaps补钉窗_鲍勃_20261206/tost_p2_result_20261206.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(json.dumps(out["P2_TOST"], ensure_ascii=False, indent=2))
    print("P1 attachment:", json.dumps(out["P1_noninferiority_attachment"], ensure_ascii=False))

if __name__ == "__main__":
    main()
