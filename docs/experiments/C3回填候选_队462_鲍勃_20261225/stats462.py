#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队462｜C2 b4 两段离线统计候选件（鲍勃·纯案头 CPU·输入读数域只读·0 判生死 0 verdict 自宣·final=None 归主控〔A.45〕）

底本＝experiments/C2离线统计补位_鲍勃_20261225/c2_offline_stats429.py（只读·本件另立·口径逐条沿底本）＝逐段逐 probe：
  Δ_r＝D_true−D_sham（r＝40）·d̂＝mean(Δ)/sd(Δ)·配对 t 双侧 p·Wilcoxon 双侧 p 并注（零差全同→不可计算如实列）
  ·d 的 95% 区间＝非中心 t 反演（r337 `8a5b57fc057e6d8f` d_ci_nct 在册函数实跑·底本现值＝搜索界 ±50(δ)）
    括区缺陷位〔|t|≳50 时上界根 δ_U>50→fail-loud「未在 ±50(δ) 内夹到根」·队454 修订在册·生效采认归主控〕
    ＝本件按底本现值算·命中行如实列（nct_bracket_hit）·失败时沿底本以 t 区间代位标注
    ＋ 另给同算法放宽界 ±5000(δ) 的参考值 d_ci95_nct_wide_ref（**非在册口径·仅参考·0 采认自宣**）
  ·τ_num＝c2_seg.json validity_probe_seed0_state 逐 probe·方向 true>pseudo ∧ true>sham 行数/40（仅复列原始计数）
  ·Holm（族 8·逐段逐 probe·沿底本序）校正 p·seed×probe 方差分解矩估计（每单元 1 次→交互与误差不可分如实列）
  ·r337 自检＝d_ci_nct(40, 6.440546596217002) 对已知值 [0.6309003877844179, 1.3971013191282369]（r337 L537–539 同式）
  ·all_ones/noisy_step 四段 0 重算（队429 件 `fb622b5d580e7e76` 在册·all_ones＝候选 (c) n_eff=1 照录沿）
本地脚本名 0 与标准库同名。
"""
import hashlib
import importlib.util
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = "/home/z/my-project/experiments"
RD = os.path.join(EXP, "C1C4读数_鲍勃_20261225_复入Ⅲ", "c2")
R337 = os.path.join(EXP, "PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223", "run_pr_outlook337.py")
R337_SHA16 = "8a5b57fc057e6d8f"
BASE429 = os.path.join(EXP, "C2离线统计补位_鲍勃_20261225", "c2_offline_stats429.py")
BASE429_SHA16 = None  # 落笔前实算登记（任务书未载值＝实算值入件·0 预填）
OUT429 = os.path.join(EXP, "C2离线统计补位_鲍勃_20261225", "c2_offline_stats_429.json")
OUT = os.path.join(HERE, "c2_offline_stats_b4_462.json")
SEGS = {"b4_carrier_rand_S30": "4d7042a989e4736e", "b4_carrier_rand_S100": "d75042d6ef13dbb0"}
NOT_RECOMPUTED = ["all_ones_S30", "all_ones_S100", "noisy_step_S30", "noisy_step_S100"]
RECEIPT_DIRECTION_COUNTS = {"b4_carrier_rand_S30": {"P03": 40, "P04": 40, "P07": 21}, "b4_carrier_rand_S100": {"P03": 40, "P04": 40, "P07": 19}}
KNOWN_NCT = (0.6309003877844179, 1.3971013191282369)


def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def load(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def holm(pv):
    m = len(pv); order = sorted(range(m), key=lambda i: pv[i]); adj = [None] * m; run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * pv[i])); adj[i] = run
    return adj


def var_decomp(mat):
    nr, npr = len(mat), len(mat[0])
    m = sum(sum(r) for r in mat) / (nr * npr)
    mr = [sum(r) / npr for r in mat]; mp = [sum(mat[i][j] for i in range(nr)) / nr for j in range(npr)]
    ms_seed = npr * sum((x - m) ** 2 for x in mr) / (nr - 1)
    ms_probe = nr * sum((x - m) ** 2 for x in mp) / (npr - 1)
    ms_res = sum((mat[i][j] - mr[i] - mp[j] + m) ** 2 for i in range(nr) for j in range(npr)) / ((nr - 1) * (npr - 1))
    raw = {"seed": (ms_seed - ms_res) / npr, "probe": (ms_probe - ms_res) / nr, "residual_interaction_plus_error": ms_res}
    tot = sum(max(v, 0.0) for v in raw.values())
    return {"n_seed": nr, "n_probe": npr, "sigma2_raw": raw, "sigma2_truncated_at_0": {k: max(v, 0.0) for k, v in raw.items()},
            "share": {k: (max(v, 0.0) / tot if tot > 0 else None) for k, v in raw.items()},
            "note": "每单元 1 次→交互方差与误差方差不可分（同归残差）·负分量按 0 截断并留原值"}


def d_ci_nct_wide_ref(n, t_obs, conf=0.95, bound=5000.0):
    """参考值专用（非在册口径）：与 r337 d_ci_nct 同一二分算法·仅搜索界 ±50→±bound。未夹到根返回 None。"""
    from scipy import stats as sps
    df = n - 1
    a = (1 - conf) / 2
    lo, hi = -bound, bound
    for _ in range(200):
        mid = (lo + hi) / 2
        if sps.nct.sf(t_obs, df, mid) > a:
            hi = mid
        else:
            lo = mid
    dl = (lo + hi) / 2
    lo, hi = -bound, bound
    for _ in range(200):
        mid = (lo + hi) / 2
        if sps.nct.cdf(t_obs, df, mid) > a:
            lo = mid
        else:
            hi = mid
    du = (lo + hi) / 2
    if not (-bound < dl < du < bound):
        return None
    return [dl / math.sqrt(n), du / math.sqrt(n), "delta_L=%.3f delta_U=%.3f（±50 界内=%s）" % (dl, du, bool(-50 < dl < du < 50))]


def main():
    if os.path.exists(OUT):
        sys.stderr.write("FAIL-LOUD rc=2: 出口件 0 覆盖守卫\n"); return 2
    from scipy import stats as sps
    global BASE429_SHA16
    BASE429_SHA16 = sha16(BASE429)
    if sha16(R337) != R337_SHA16:
        sys.stderr.write("FAIL-LOUD rc=2: r337 指纹漂移\n"); return 2
    R = load(R337, "r337_ro")
    ci_k = list(R.d_ci_nct(40, 6.440546596217002))
    nct_selfcheck = bool(abs(ci_k[0] - KNOWN_NCT[0]) < 1e-9 and abs(ci_k[1] - KNOWN_NCT[1]) < 1e-9 and ci_k[0] < ci_k[1])
    o429 = json.load(open(OUT429, encoding="utf-8"))
    res = {"item": "C2 b4 两段离线统计候选件（队462·0 判读·final=None 归主控）", "reading_dir": os.path.relpath(RD, "/home/z/my-project"),
           "base_script": {"file": os.path.relpath(BASE429, "/home/z/my-project"), "sha16": BASE429_SHA16, "relation": "底本只读·本件另立 stats462.py·口径逐条沿底本"},
           "r337_sha16": R337_SHA16, "nct_function": "run_pr_outlook337.d_ci_nct（在册·实跑·底本现值＝搜索界 ±50(δ)）",
           "nct_known_value_selfcheck": {"ci": ci_k, "ok": nct_selfcheck},
           "bracket_defect_note": "括区缺陷位＝|t|≳50 时上界根 δ_U>50(δ)→fail-loud「未在 ±50(δ) 内夹到根」（队454 修订在册·生效采认归主控〔A.45〕）·本件按底本现值算·命中行 nct_bracket_hit=true 如实列·失败行沿底本以 t 区间代位·d_ci95_nct_wide_ref＝同算法放宽界 ±5000 的参考值（非在册口径·仅参考·0 采认自宣）",
           "segments": {}, "not_recomputed": {"segments": NOT_RECOMPUTED, "basis": "队429 件 c2_offline_stats_429.json %s 在册·all_ones＝候选 (c) n_eff=1 照录沿·本件 0 重算" % sha16(OUT429),
                                               "n_table_rows_429": o429.get("n_table_rows"), "n_indeterminate_rows_429": o429.get("n_indeterminate_rows")},
           "final": None, "verdict": None,
           "note": "机械对位件·方向行数仅复列原始计数·判死线位仅列原值布尔·定谳归主控验收位〔A.45〕"}
    n_rows = n_ind = n_ci_ok = n_ci_no = n_hit = 0
    for s, pin in SEGS.items():
        f = os.path.join(RD, s, "c2_seg.json")
        if sha16(f) != pin:
            sys.stderr.write("FAIL-LOUD rc=2: 段读数指纹不符 %s\n" % s); return 2
        seg = json.load(open(f, encoding="utf-8"))
        u1 = len(set(r["digest_A1"] for r in seg["rows"]))
        probes = list(seg["rows"][0]["per_probe"].keys())
        val = {v["probe"]: v for v in seg["validity_probe_seed0_state"]}
        per = {}
        for p in probes:
            dt = [r["per_probe"][p]["D_true"] for r in seg["rows"]]; ds = [r["per_probe"][p]["D_sham"] for r in seg["rows"]]
            dp = [r["per_probe"][p]["D_pseudo"] for r in seg["rows"]]
            dl = [a - b for a, b in zip(dt, ds)]
            n = len(dl); m = sum(dl) / n
            sd = math.sqrt(sum((x - m) ** 2 for x in dl) / (n - 1))
            ts, ps_, pp = sum(dt) / n, sum(ds) / n, sum(dp) / n
            row = {"n": n, "mean_delta": m, "sd_delta": sd, "mean_D_true": ts, "mean_D_sham": ps_, "mean_D_pseudo": pp,
                   "true_gt_pseudo_of_n": sum(a > b for a, b in zip(dt, dp)), "true_gt_sham_of_n": sum(a > b for a, b in zip(dt, ds)),
                   "direction_both_of_n": sum((a > b) and (a > c) for a, b, c in zip(dt, dp, ds)), "tau_num_seed0": val[p]["tau_num"],
                   "nct_bracket_hit": False, "d_ci95_nct_wide_ref": None}
            exp = RECEIPT_DIRECTION_COUNTS[s].get(p)
            row["direction_both_receipt_match"] = (row["direction_both_of_n"] == exp) if exp is not None else None
            if sd == 0:
                row.update({"status": "indeterminate", "reason": "Δ 方差 0（40 重复 Δ 逐位同）→d/p/CI 不定·只可描述读数", "d_hat": None, "t": None,
                            "p_t": None, "p_wilcoxon": None, "d_ci95_nct": None, "ci_lo_gt_tau": None, "ci95_upper_lt_0.5": None, "p_holm": None, "ci_note": None,
                            "d_ci95_t_interval_stand_in": None})
                n_ind += 1; n_ci_no += 1
            else:
                d = m / sd; t = d * math.sqrt(n); p_t = float(2 * sps.t.sf(abs(t), n - 1))
                try:
                    nz = [x for x in dl if x != 0]; p_w = float(sps.wilcoxon(nz).pvalue) if nz else None
                except Exception as e:
                    p_w = "wilcoxon 不可计算: %s" % e
                try:
                    ci = list(R.d_ci_nct(n, t)); ci_note = "非中心t反演（r337 在册函数实跑）"
                except BaseException as e:
                    ci = None; ci_note = "r337 d_ci_nct 未返回区间（%s）→以 t 区间代位" % (type(e).__name__,); row["nct_bracket_hit"] = True; n_hit += 1; n_ci_no += 1
                else:
                    n_ci_ok += 1
                tcrit = float(sps.t.ppf(0.975, n - 1)); ci_t = [(m - tcrit * sd / math.sqrt(n)) / sd, (m + tcrit * sd / math.sqrt(n)) / sd]
                try:
                    row["d_ci95_nct_wide_ref"] = d_ci_nct_wide_ref(n, t) if ci is None else None
                except BaseException as e:
                    row["d_ci95_nct_wide_ref"] = "参考值不可计算: %s" % (type(e).__name__,)
                row.update({"status": "computed", "d_hat": d, "t": t, "p_t": p_t, "p_wilcoxon": p_w, "d_ci95_nct": ci, "ci_note": ci_note,
                            "d_ci95_t_interval_stand_in": ci_t, "ci_lo_gt_tau": (ci[0] > val[p]["tau_num"]) if ci else None,
                            "ci95_upper_lt_0.5": (ci[1] < 0.5) if ci else None})
            per[p] = row
        adj = holm([per[p]["p_t"] if per[p]["p_t"] is not None else 1.0 for p in probes])
        for p, a_ in zip(probes, adj):
            per[p]["p_holm"] = a_ if per[p]["p_t"] is not None else None
        mat = [[r["per_probe"][p]["delta"] for p in probes] for r in seg["rows"]]
        res["segments"][s] = {"seg_file_sha16": pin, "n_rows": len(seg["rows"]), "digest_A1_unique": u1, "n_probes": len(probes),
                              "tier": seg.get("tier"), "steps": seg.get("steps"), "wall_s_total": seg.get("wall_s_total"), "exit": seg.get("exit"),
                              "per_probe": per, "variance_decomp_delta": var_decomp(mat),
                              "n_indeterminate_probes": sum(per[p]["status"] == "indeterminate" for p in probes),
                              "n_ci95_nct_computable": sum(per[p]["d_ci95_nct"] is not None for p in probes),
                              "n_bracket_hit": sum(bool(per[p]["nct_bracket_hit"]) for p in probes)}
        n_rows += len(probes)
    res["n_table_rows"] = n_rows; res["n_indeterminate_rows"] = n_ind
    res["n_ci95_nct_computable_rows"] = n_ci_ok; res["n_ci95_nct_not_computable_rows"] = n_ci_no; res["n_bracket_hit_rows"] = n_hit
    res["direction_counts_raw_only"] = {s: {p: res["segments"][s]["per_probe"][p]["direction_both_of_n"] for p in ("P03", "P04", "P07")} for s in SEGS}
    res["direction_counts_receipt_match_all"] = all(v for s in SEGS for v in (res["segments"][s]["per_probe"][p]["direction_both_receipt_match"] for p in ("P03", "P04", "P07")))
    res["t"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("rows", n_rows, "indeterminate", n_ind, "ci_ok", n_ci_ok, "ci_no", n_ci_no, "bracket_hit", n_hit, "selfcheck", nct_selfcheck, "dir_match", res["direction_counts_receipt_match_all"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
