#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队454｜d_ci_nct454 自检件（鲍勃·纯案头 CPU·输入件只读·指纹不符 fail-loud rc=2·出口件 0 覆盖守卫）

A 已知值自检＝d_ci_nct454(40, 6.440546596217002) 对 runner_patch429.CI_KNOWN 逐位合（== 布尔·不合 fail-loud）
B |t|≲50 行新旧对表＝底本 r337 d_ci_nct 实跑 vs d_ci_nct454（容差 TOL_D=1e-12·d 标度·超差 fail-loud·底本 fail-loud 行如实列）
C C2 补位件 noisy_step 16 行（「t 区间代位」位＝fail-loud 行为主）新旧对照＋brentq 独立复算（容差 TOL_BRENT=1e-8·δ 标度）
D 单调性（δ_L／δ_U 随 t 单调不减）／对称性（t→−t 区间反号·容差 TOL_SYM=1e-9）自检
E 括区加宽径探针（小 n／大 t·仅登记·0 判读）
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
R337 = os.path.join(EXP, "PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223", "run_pr_outlook337.py")
PATCH429 = os.path.join(EXP, "运行器修订候选_队429_鲍勃_20261225", "runner_patch429.py")
C2JSON = os.path.join(EXP, "C2离线统计补位_鲍勃_20261225", "c2_offline_stats_429.json")
PIN = {R337: "8a5b57fc057e6d8f", PATCH429: "97ace1c7976db73e", C2JSON: "fb622b5d580e7e76"}
OUT_JSON = os.path.join(HERE, "selfcheck_dci454.json")
OUT_MD = os.path.join(HERE, "新旧对照表_dci454.md")
TOL_D, TOL_BRENT, TOL_SYM, TOL_MONO = 1e-12, 1e-8, 1e-9, 1e-9
GRID_T40 = [0.0, 0.1, 0.5, 1.0, 2.02270749142745, 6.440546596217002, 10.0, 20.0, 27.017619330850323, 27.752500349050962,
            30.0, 35.0, 38.0, 40.0, 40.5, 41.0, 45.0, 49.0]
GRID_OTHER_N = {5: [1.0, 6.440546596217002, 10.0], 10: [1.0, 6.440546596217002, 10.0], 80: [1.0, 6.440546596217002, 10.0],
                200: [1.0, 6.440546596217002, 10.0]}
PROBES = [(3, 60.0), (3, 200.0), (4, 100.0), (40, 1e4), (40, -1e4), (40, float("nan"))]


def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def load(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def base_call(R, n, t):
    try:
        v = list(R.d_ci_nct(n, t))
        return {"ok": True, "ci": v}
    except SystemExit as e:
        return {"ok": False, "rc": e.code}
    except Exception as e:  # noqa: BLE001 - 仅登记
        return {"ok": False, "rc": None, "exc": type(e).__name__}


def new_call(S, n, t):
    try:
        lo, hi, meta = S.d_ci_nct454(n, t, return_meta=True)
        return {"ok": True, "ci": [lo, hi], "meta": meta}
    except SystemExit as e:
        return {"ok": False, "rc": e.code}
    except Exception as e:  # noqa: BLE001 - 仅登记
        return {"ok": False, "rc": None, "exc": type(e).__name__}


def brentq_roots(sps, t, df, a, B):
    from scipy.optimize import brentq
    eps = float(np_finfo_eps())
    dL = brentq(lambda d: float(sps.nct.sf(t, df, d)) - a, -B, B, xtol=1e-12, rtol=4 * eps, maxiter=1000)
    dU = brentq(lambda d: float(sps.nct.cdf(t, df, d)) - a, -B, B, xtol=1e-12, rtol=4 * eps, maxiter=1000)
    return dL, dU


def np_finfo_eps():
    import numpy as np
    return float(np.finfo(float).eps)


def fmt(x, nd=6):
    return "—" if x is None else ("%.*g" % (nd, x))


def main():
    if os.path.exists(OUT_JSON) or os.path.exists(OUT_MD):
        sys.stderr.write("FAIL-LOUD rc=2: 出口件 0 覆盖守卫\n")
        return 2
    t0 = time.time()
    for p, want in PIN.items():
        got = sha16(p) if os.path.exists(p) else None
        if got != want:
            sys.stderr.write("FAIL-LOUD rc=2: 取用件指纹不符 %s!=%s（%s）\n" % (got, want, p))
            return 2
    from scipy import stats as sps
    R = load(R337, "r337_ro_454")
    P = load(PATCH429, "runner_patch429_ro_454")
    S = load(os.path.join(HERE, "stats_dci454.py"), "stats_dci454")
    res = {"item": "d_ci_nct454 自检件（队454·机械自检·0 判读）", "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
           "inputs_sha16": {os.path.relpath(p, EXP): sha16(p) for p in (R337, PATCH429, C2JSON)},
           "stats_dci454_sha16": sha16(os.path.join(HERE, "stats_dci454.py")),
           "tolerances": {"TOL_D": TOL_D, "TOL_BRENT": TOL_BRENT, "TOL_SYM": TOL_SYM, "TOL_MONO": TOL_MONO},
           "env": {"python": sys.version.split()[0], "scipy": __import__("scipy").__version__, "numpy": __import__("numpy").__version__}}
    # ---- A 已知值逐位合
    kn = P.CI_KNOWN
    gotA = list(S.d_ci_nct454(kn["n"], kn["t"]))
    bitwise = bool(gotA[0] == kn["ci"][0] and gotA[1] == kn["ci"][1] and gotA[0] < gotA[1])
    res["A_known_value"] = {"n": kn["n"], "t": kn["t"], "got": gotA, "known": list(kn["ci"]), "bitwise_equal": bitwise,
                            "hex_got": [gotA[0].hex(), gotA[1].hex()], "hex_known": [kn["ci"][0].hex(), kn["ci"][1].hex()]}
    if not bitwise:
        json.dump(res, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        sys.stderr.write("FAIL-LOUD rc=2: A 已知值逐位不合 got=%r known=%r\n" % (gotA, kn["ci"]))
        return 2
    # ---- B |t|≲50 行新旧对表
    rowsB, maxdiff, n_eq, n_base_fail, n_new_fail, bad = [], 0.0, 0, 0, 0, 0
    grid = [(40, t) for t in GRID_T40] + [(40, -t) for t in GRID_T40 if t != 0] + \
           [(n, t) for n, ts in GRID_OTHER_N.items() for t in ts] + [(n, -t) for n, ts in GRID_OTHER_N.items() for t in ts]
    for n, t in grid:
        b, w = base_call(R, n, t), new_call(S, n, t)
        row = {"n": n, "t": t, "base": b, "new": w}
        if not b["ok"]:
            n_base_fail += 1
        if not w["ok"]:
            n_new_fail += 1
        if b["ok"] and w["ok"]:
            d0 = abs(b["ci"][0] - w["ci"][0]); d1 = abs(b["ci"][1] - w["ci"][1])
            row["absdiff"] = [d0, d1]; row["bitwise_equal"] = bool(b["ci"][0] == w["ci"][0] and b["ci"][1] == w["ci"][1])
            n_eq += int(row["bitwise_equal"]); maxdiff = max(maxdiff, d0, d1)
            if d0 > TOL_D or d1 > TOL_D:
                bad += 1
        rowsB.append(row)
    res["B_base_vs_new"] = {"n_rows": len(rowsB), "n_base_ok_new_ok": sum(1 for r in rowsB if r["base"]["ok"] and r["new"]["ok"]),
                            "n_base_fail_loud": n_base_fail, "n_new_fail_loud": n_new_fail, "n_bitwise_equal": n_eq,
                            "max_absdiff_d": maxdiff, "tol_D": TOL_D, "n_over_tol": bad, "rows": rowsB}
    if bad or n_new_fail:
        json.dump(res, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        sys.stderr.write("FAIL-LOUD rc=2: B 超差 %d 行／新函数 fail-loud %d 行\n" % (bad, n_new_fail))
        return 2
    # ---- C C2 noisy_step 16 行新旧对照＋brentq
    c2 = json.load(open(C2JSON, encoding="utf-8"))
    rowsC, n_fail_old, n_succ_new, n_fail_new, max_brent = [], 0, 0, 0, 0.0
    for seg in ("noisy_step_S30", "noisy_step_S100"):
        for p, r in c2["segments"][seg]["per_probe"].items():
            n, t = r["n"], r["t"]
            w = new_call(S, n, t)
            row = {"seg": seg, "probe": p, "n": n, "t": t, "d_hat": r["d_hat"], "old_ci": r["d_ci95_nct"], "old_note": r["ci_note"],
                   "old_stand_in": r["d_ci95_t_interval_stand_in"], "new": w}
            if r["d_ci95_nct"] is None:
                n_fail_old += 1
            if w["ok"]:
                n_succ_new += 1
                B = w["meta"]["B"]; df = w["meta"]["df"]; a = w["meta"]["a"]
                dL, dU = brentq_roots(sps, t, df, a, B)
                row["brentq"] = {"delta_L": dL, "delta_U": dU, "absdiff_L": abs(dL - w["meta"]["delta_L"]), "absdiff_U": abs(dU - w["meta"]["delta_U"])}
                max_brent = max(max_brent, row["brentq"]["absdiff_L"], row["brentq"]["absdiff_U"])
                row["resid"] = {"sf(t|dL)-a": float(sps.nct.sf(t, df, w["meta"]["delta_L"])) - a,
                                "cdf(t|dU)-a": float(sps.nct.cdf(t, df, w["meta"]["delta_U"])) - a}
                row["new_vs_old_bitwise"] = (bool(w["ci"][0] == r["d_ci95_nct"][0] and w["ci"][1] == r["d_ci95_nct"][1])
                                             if r["d_ci95_nct"] is not None else None)
                row["new_minus_stand_in"] = [w["ci"][0] - r["d_ci95_t_interval_stand_in"][0], w["ci"][1] - r["d_ci95_t_interval_stand_in"][1]]
            else:
                n_fail_new += 1
            rowsC.append(row)
    res["C_c2_rows"] = {"n_rows": len(rowsC), "n_old_fail_loud": n_fail_old, "n_new_success": n_succ_new, "n_new_fail_loud": n_fail_new,
                        "max_brentq_absdiff_delta": max_brent, "tol_BRENT": TOL_BRENT, "rows": rowsC,
                        "n_new_vs_old_bitwise_equal": sum(1 for r in rowsC if r.get("new_vs_old_bitwise") is True),
                        "n_old_had_ci": sum(1 for r in rowsC if r["old_ci"] is not None)}
    if max_brent > TOL_BRENT or n_fail_new:
        json.dump(res, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        sys.stderr.write("FAIL-LOUD rc=2: C brentq 超差 %.3g／新函数 fail-loud %d 行\n" % (max_brent, n_fail_new))
        return 2
    # ---- D 单调性／对称性
    ts = sorted(set([round(-400.0 + 10.0 * i, 6) for i in range(81)] + [round(-45.0 + 2.5 * i, 6) for i in range(37)] + [0.0]))
    mono, sym = [], []
    prev = None; min_step = float("inf"); max_sym = 0.0
    for t in ts:
        w = new_call(S, 40, t)
        if not w["ok"]:
            json.dump(res, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            sys.stderr.write("FAIL-LOUD rc=2: D 网格 t=%r 新函数 fail-loud\n" % t)
            return 2
        dL, dU = w["meta"]["delta_L"], w["meta"]["delta_U"]
        if prev is not None:
            min_step = min(min_step, dL - prev[0], dU - prev[1])
        prev = (dL, dU); mono.append({"t": t, "delta_L": dL, "delta_U": dU})
        if t > 0:
            wm = new_call(S, 40, -t)
            dd = max(abs(wm["meta"]["delta_L"] + dU), abs(wm["meta"]["delta_U"] + dL))
            max_sym = max(max_sym, dd); sym.append({"t": t, "absdiff": dd})
    res["D_mono_sym"] = {"n_grid": len(ts), "min_successive_step_delta": min_step, "tol_MONO": TOL_MONO, "monotone_nondecreasing": bool(min_step >= -TOL_MONO),
                         "n_sym_pairs": len(sym), "max_sym_absdiff_delta": max_sym, "tol_SYM": TOL_SYM, "symmetry_ok": bool(max_sym <= TOL_SYM),
                         "grid": mono, "sym": sym}
    if not (res["D_mono_sym"]["monotone_nondecreasing"] and res["D_mono_sym"]["symmetry_ok"]):
        json.dump(res, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        sys.stderr.write("FAIL-LOUD rc=2: D 单调/对称自检不合 min_step=%.3g max_sym=%.3g\n" % (min_step, max_sym))
        return 2
    # ---- E 加宽径探针（仅登记）
    rowsE = []
    for n, t in PROBES:
        w = new_call(S, n, t)
        rowsE.append({"n": n, "t": t, "ok": w["ok"], "rc": w.get("rc"), "exc": w.get("exc"),
                      "B0": (w["meta"]["B0"] if w["ok"] else None), "B": (w["meta"]["B"] if w["ok"] else None),
                      "widen": (w["meta"]["widen"] if w["ok"] else None), "ci": (w["ci"] if w["ok"] else None)})
    res["E_widen_probes"] = {"rows": rowsE, "note": "探针仅登记括区加宽径与不可判 fail-loud 径·0 判读"}
    res["rc"] = 0
    res["wall_s"] = round(time.time() - t0, 3)
    res["t_end"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    json.dump(res, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # ---- 新旧对照表（md·16 行）
    L = ["| 行 | t_obs | 旧结果（fail-loud／t 代位） | 新 δ_L/δ_U | 新 d 区间 [δ_L/√n, δ_U/√n] | 括区 B（加宽） | 根残差 |sf−a|／|cdf−a| | brentq 差 |δ| |",
         "|---|---:|---|---|---|---|---|---|"]
    for i, r in enumerate(rowsC, 1):
        w = r["new"]
        if r["old_ci"] is None:
            old = "fail-loud（%s）→t 代位 [%s, %s]" % ("SystemExit" if "SystemExit" in r["old_note"] else r["old_note"], fmt(r["old_stand_in"][0]), fmt(r["old_stand_in"][1]))
        else:
            old = "已返回 [%s, %s]" % (fmt(r["old_ci"][0]), fmt(r["old_ci"][1]))
        if w["ok"]:
            m = w["meta"]
            L.append("| R%02d %s/%s | %.6f | %s | %.6f／%.6f | [%s, %s] | %.1f（+%d） | %.1e／%.1e | %.1e／%.1e |" % (
                i, r["seg"].replace("noisy_step_", ""), r["probe"], r["t"], old, m["delta_L"], m["delta_U"], fmt(w["ci"][0]), fmt(w["ci"][1]),
                m["B"], m["widen"], abs(r["resid"]["sf(t|dL)-a"]), abs(r["resid"]["cdf(t|dU)-a"]),
                r["brentq"]["absdiff_L"], r["brentq"]["absdiff_U"]))
        else:
            L.append("| R%02d %s/%s | %.6f | %s | 仍不可计算（rc=%s） | — | — | — | — |" % (i, r["seg"], r["probe"], r["t"], old, w.get("rc")))
    open(OUT_MD, "w", encoding="utf-8").write(
        "# 新旧对照表_dci454（队454·C2 补位件 noisy_step 16 行·机械件·0 判读）\n\n" + "\n".join(L) + "\n\n" +
        "- 旧结果真源＝c2_offline_stats_429.json `fb622b5d580e7e76`（只读）；新结果＝stats_dci454.d_ci_nct454 实跑（selfcheck_dci454.json C 节）。\n" +
        "- 旧 fail-loud 行数＝%d／16（主控回执 §二.5 载 11/16＝两值并注如实列）；新成功行数＝%d／16；仍不可计算＝%d。\n" % (n_fail_old, n_succ_new, n_fail_new) +
        "- 根残差＝|sf(t|δ_L)−a|／|cdf(t|δ_U)−a|（概率标度）；brentq 差＝二分结果对独立 brentq 根的 |δ| 差（容差 %g）。\n" % TOL_BRENT)
    print("A bitwise=%s | B rows=%d base_ok=%d base_fail=%d bitwise_eq=%d maxdiff=%.3g | C old_fail=%d new_ok=%d new_fail=%d brent=%.3g | D mono=%s sym=%.3g | %.1fs" % (
        bitwise, len(rowsB), res["B_base_vs_new"]["n_base_ok_new_ok"], n_base_fail, n_eq, maxdiff, n_fail_old, n_succ_new, n_fail_new, max_brent,
        res["D_mono_sym"]["monotone_nondecreasing"], max_sym, res["wall_s"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
