#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队429｜C2 离线统计补位机械件（鲍勃·纯案头 CPU·输入读数域只读·0 判生死 0 verdict 自宣·final=None 归主控〔A.45〕）

口径（队392 r337 采认径＝离线计算归主控·席侧出机械件）＝逐臂逐档逐 probe：
  Δ_r＝D_true−D_sham（r＝40）·d̂＝mean(Δ)/sd(Δ)·配对 t 双侧 p·Wilcoxon 双侧 p 并注（零差全同→不可计算如实列）
  ·d 的 95% 区间＝非中心 t 反演（r337 `8a5b57fc057e6d8f` d_ci_nct 在册函数实跑·失败如实列并以 t 区间代位标注）
  ·τ_num＝c2_seg.json validity_probe_seed0_state 逐 probe·方向 true>pseudo ∧ true>sham 行数/40
  ·Holm（族 8·逐臂逐档）校正 p·seed×probe 方差分解矩估计（每单元 1 次→交互与误差不可分如实列）
  ·all_ones 臂 Δ 方差 0＝「不定」如实列·d 的 95% 上界＜0.5 判死线位仅列原值布尔对照·0 判生死。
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
EXP = os.path.dirname(HERE)
RD = os.path.join(EXP, "C1C4读数_鲍勃_20261225_复入", "c2")
R337 = os.path.join(EXP, "PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223", "run_pr_outlook337.py")
R337_SHA16 = "8a5b57fc057e6d8f"
OUT = os.path.join(HERE, "c2_offline_stats_429.json")
SEGS = ["all_ones_S30", "all_ones_S100", "noisy_step_S30", "noisy_step_S100"]
MISSING = ["b4_carrier_rand_S30（rc=2 未产出）", "b4_carrier_rand_S100（未点火＝未产出）"]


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


def main():
    if os.path.exists(OUT):
        sys.stderr.write("FAIL-LOUD rc=2: 出口件 0 覆盖守卫\n"); return 2
    from scipy import stats as sps
    if sha16(R337) != R337_SHA16:
        sys.stderr.write("FAIL-LOUD rc=2: r337 指纹漂移\n"); return 2
    R = load(R337, "r337_ro")
    res = {"item": "C2 离线统计补位机械件（队429·0 判读·final=None 归主控）", "reading_dir": os.path.relpath(RD, EXP),
           "r337_sha16": R337_SHA16, "nct_function": "run_pr_outlook337.d_ci_nct（在册·实跑）", "segments": {}, "missing_segments": MISSING,
           "final": None, "note": "机械对位件·判死线位仅列原值布尔·定谳归主控验收位〔A.45〕"}
    n_rows = n_ind = 0
    for s in SEGS:
        f = os.path.join(RD, s, "c2_seg.json")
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
            ts, ps_ = sum(dt) / n, sum(ds) / n; pp = sum(dp) / n
            row = {"n": n, "mean_delta": m, "sd_delta": sd, "mean_D_true": ts, "mean_D_sham": ds and ps_, "mean_D_pseudo": pp,
                   "true_gt_pseudo_of_n": sum(a > b for a, b in zip(dt, dp)), "true_gt_sham_of_n": sum(a > b for a, b in zip(dt, ds)),
                   "direction_both_of_n": sum((a > b) and (a > c) for a, b, c in zip(dt, dp, ds)), "tau_num_seed0": val[p]["tau_num"]}
            if sd == 0:
                row.update({"status": "indeterminate", "reason": "Δ 方差 0（40 重复 Δ 逐位同）→d/p/CI 不定·只可描述读数", "d_hat": None, "t": None,
                            "p_t": None, "p_wilcoxon": None, "d_ci95_nct": None, "ci_lo_gt_tau": None, "ci95_upper_lt_0.5": None, "p_holm": None})
                n_ind += 1
            else:
                d = m / sd; t = d * math.sqrt(n); p_t = float(2 * sps.t.sf(abs(t), n - 1))
                try:
                    nz = [x for x in dl if x != 0]; p_w = float(sps.wilcoxon(nz).pvalue) if nz else None
                except Exception as e:
                    p_w = "wilcoxon 不可计算: %s" % e
                try:
                    ci = list(R.d_ci_nct(n, t)); ci_note = "非中心t反演（r337 在册函数实跑）"
                except BaseException as e:
                    ci = None; ci_note = "r337 d_ci_nct 未返回区间（%s）→以 t 区间代位" % (type(e).__name__,)
                tcrit = float(sps.t.ppf(0.975, n - 1)); ci_t = [(m - tcrit * sd / math.sqrt(n)) / sd, (m + tcrit * sd / math.sqrt(n)) / sd]
                row.update({"status": "computed", "d_hat": d, "t": t, "p_t": p_t, "p_wilcoxon": p_w, "d_ci95_nct": ci, "ci_note": ci_note,
                            "d_ci95_t_interval_stand_in": ci_t, "ci_lo_gt_tau": (ci[0] > val[p]["tau_num"]) if ci else None,
                            "ci95_upper_lt_0.5": (ci[1] < 0.5) if ci else None})
            per[p] = row
        adj = holm([per[p]["p_t"] if per[p]["p_t"] is not None else 1.0 for p in probes])
        for p, a_ in zip(probes, adj):
            per[p]["p_holm"] = a_ if per[p]["p_t"] is not None else None
        mat = [[r["per_probe"][p]["delta"] for p in probes] for r in seg["rows"]]
        res["segments"][s] = {"seg_file_sha16": sha16(f), "n_rows": len(seg["rows"]), "digest_A1_unique": u1, "n_probes": len(probes),
                              "per_probe": per, "variance_decomp_delta": var_decomp(mat),
                              "n_indeterminate_probes": sum(per[p]["status"] == "indeterminate" for p in probes)}
        n_rows += len(probes)
    res["n_table_rows"] = n_rows; res["n_indeterminate_rows"] = n_ind
    res["t"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("rows", n_rows, "indeterminate", n_ind)
    return 0


if __name__ == "__main__":
    sys.exit(main())
