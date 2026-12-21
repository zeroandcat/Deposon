#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
I-1 C11/C12 扫域数值复算窗（阿兰-文献调研员·2026-12-06）
================================================================
令源：PI 2026-12-06 11:36:25 增补版 A/B/C 批量冠裁帧 B-1=a 全准入（帧存真源
      handover/PI_批量冠裁帧_增补版ABC束13位面_20261206_1136帧存.md·B-1=a）
底本：立项化兑付单 49a228ffa083256d §5.1 草案 A（I-1·逐要素承引）
      ＋轮3 c3 扫域口径 459c7a4b70ddcb57 §c3「实验设计应扫域、σ、归一化与
        误差口径，而非只复现阿兰或 fable 单一切片」
      ＋三值互异面承引 5a169a914a2a2430 §5.2/§5.3
        （源件 docx「30–50 足够」／audit「10⁴–10⁵」／阿兰切片 d=768 计数 0–1）
      ＋本地先例两件（沿承不覆盖）：
        agents/6af67759cef4a126c2173135/c11c12_recalc_20261203.py（阿兰 12-03）
        experiments/最小可证伪四臂_案头窗_鲍勃_20261203/c11_recompute_20261203.py
        （鲍勃 §九a·panelC raw 口径 σ∈[0.25,8] 40 点全程 0–1·两参考带空集·承引对表）
方法：本地 CPU·numpy eigvalsh 沿先例（1-d 谱 grid 600 梯形权）
      d 维谱＝1-d 谱张量积（精确结构）·叶子枚举双计数口径并录：
        多重集口径＝先例 count_tuples 实现口径（每多重集计 1）
        有序含重数口径＝回执 §5.3 表格口径（每多重集计 d!/∏c_j! 个·大整数精确）
扫域三轴（c3 口径）：
  σ 轴：11 档 0.125–8.0
  归一化轴：raw／λmax 归一／trace 归一（本核族 trace≡1·与 raw 恒等如实注）
           ＋连续尺度 s 扫描曲线（fig2 数据·闭合点）
  误差口径轴：λ≥ε 逐模口径 ε∈{1e-2,1e-3,1e-4}＋trace 尾/λ² 尾口径（闭合点精确）
             ＋C12 RFF 误差公式族多读法扫域（面板 0）
红线：纯案头本地 CPU（0 开机 0 GPU 0 SSH 0 凭据 0 web 0 机面动作）
      0 触稿面／append-only 新立件／0 编造（数值落笔前实算·capped/截断面如实注）
      0 判读 0 代裁（数值只录·判定权全归 PI）／显式席名
产物：i1_sweep_readings_20261206.json＋扫域表 CSV×2＋图面数据 CSV×3＋PNG×3
"""
import json
import math
import sys
import time
from datetime import datetime
from math import comb, factorial
from pathlib import Path

import numpy as np

sys.setrecursionlimit(100000)

OUT_DIR = Path("/home/z/my-project/experiments/阿兰_I1扫域复算_20261206")
OUT_DIR.mkdir(parents=True, exist_ok=True)

EPS_MAIN = 1e-3
EPS_SET = [1e-2, 1e-3, 1e-4]
GRID_1D = 600
SIGMAS = [0.125, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0]
D_SET = [2, 8, 64, 768]
LEAF_CAP = 1_500_000
TIME_CAP_S = 18.0
K_MAX_SKIP = 80          # 预探替换层数超限→该阈值走受限下界径（组合爆炸防呆）

LOG10 = math.log(10.0)
LG10_FACT = [math.lgamma(k + 1) / LOG10 for k in range(1200)]   # log10(k!)

READINGS = {"meta": {
    "script": "i1_sweep_recalc_20261206.py",
    "seat": "阿兰-文献调研员",
    "window": "I-1 C11/C12 扫域数值复算窗（PI 2026-12-06 11:36:25 帧 B-1=a 全准入）",
    "ran_at": datetime.now().isoformat(timespec="seconds"),
    "eps_main": EPS_MAIN, "eps_set": EPS_SET,
    "grid_1d": GRID_1D, "sigmas": SIGMAS, "d_set": D_SET,
    "machine": "本地 CPU（纯案头·0 开机 0 GPU 0 SSH 0 凭据 0 web 0 机面动作）",
    "stance": ("数值结论 0 重钉 0 预填·实测落笔前实算·只录 0 判读·判定权全归 PI·"
               "capped/截断面如实注 0 编造"),
    "caliber_note": (
        "多重集口径＝先例 count_tuples 实现口径（非降索引多重集·每多重集计 1）；"
        "有序含重数口径＝回执 §5.3 表格口径＝d 维算子特征值逐个计数"
        "（每多重集计 d!/∏c_j! 个·重数因子大整数/lgamma 双轨）·两口径并录"),
}}


# ================= 面板 0：C12 代数面（公式族多读法扫域） =================
def panel0_algebra():
    out = {}
    out["fable_c12_base"] = {
        "sqrt_768_over_200": math.sqrt(768.0 / 200.0),
        "sqrt_64_over_200": math.sqrt(64.0 / 200.0),
        "D_1pct_no_log_d768": 768.0 * 1e4,
        "D_1pct_log1_over_eps2_d768": 768.0 * 1e4 * math.log(1e4),
        "log_factor_log1_over_eps2": math.log(1e4),
        "pow_5_5_7": 5.0 ** 5.7,
    }
    B = -math.log(EPS_MAIN)
    out["audit_window_c"] = {
        "c_lo_N_1e5": B / (1e5 ** (1.0 / 768)),
        "c_hi_N_1e4": B / (1e4 ** (1.0 / 768)),
    }
    rows = []
    for dd in [64, 768]:
        for eps in EPS_SET:
            base = dd * eps ** -2
            rd = {
                "no_log": base,
                "x_log(1/eps)": base * math.log(1 / eps),
                "x_log(1/eps^2)": base * math.log(1 / eps ** 2),
                "x_log(d/eps)": base * math.log(dd / eps),
                "x_log(d/eps^2)": base * math.log(dd / eps ** 2),
            }
            rows.append({"d": dd, "eps": eps,
                         "readings_log10D": {k: round(math.log10(v), 6)
                                             for k, v in rd.items()},
                         "readings_D": {k: (v if v <= 1e15 else None)
                                        for k, v in rd.items()}})
    out["c12_D_scan"] = rows
    rows2 = []
    for dd in [64, 768]:
        eps = 1e-2
        for diam in [1.0, 10.0, 100.0, math.sqrt(dd), float(dd), 1e4]:
            D = dd * eps ** -2 * math.log(diam / eps)
            rows2.append({"d": dd, "eps": eps, "sigma_p_diam": round(diam, 6),
                          "D": D if D <= 1e15 else None,
                          "log10_D": round(math.log10(D), 6)})
    out["c12_sigma_p_diam_scan_eps1e2"] = rows2
    out["c12_D200_curve"] = [{"d": dd, "rel_err": round(math.sqrt(dd / 200.0), 6)}
                             for dd in [64, 128, 256, 384, 512, 640, 768, 896, 1024]]
    return out


# ================= 1-d 高斯核谱（沿先例） =================
XS = np.linspace(0, 1, GRID_1D)
WQ = np.ones(GRID_1D); WQ[0] = WQ[-1] = 0.5; WQ /= WQ.sum()


def one_d_spectrum(sigma):
    D2 = (XS[:, None] - XS[None, :]) ** 2 / (2 * sigma * sigma)
    K = np.exp(-D2) * np.sqrt(np.outer(WQ, WQ))
    mu = np.linalg.eigvalsh(K)[::-1]
    return mu[mu > 1e-14]


def weights_of(mu, m=400):
    w = -np.log(mu[:m])
    return np.sort(w[w > 0])


# ================= 叶子枚举（逐阈值·DFS·双轨） =================
def preprobe_kmax(w, d, Bp):
    """仅 {1,2} 支撑的替换层数估计（树规模下界指示）"""
    if len(w) < 2 or w[1] <= w[0]:
        return 0.0
    return (Bp - d * w[0]) / (w[1] - w[0])


def enum_leaves_float(w, d, Bp):
    """返回 leaves=[(sum_w, log10_factor)]·capped·nodes·elapsed
    factor=d!/∏c_j!（有序含重数重数因子）·log 域：lg10_d − Σlog10(c_j!)"""
    lg10_d = math.lgamma(d + 1) / LOG10
    leaves = []
    nodes = 0
    capped = None
    t0 = time.time()
    stack = [(0, d, Bp, 0.0)]     # cum=Σ log10(c_j!) 已消耗
    while stack:
        i, k, b, cum = stack.pop()
        nodes += 1
        if time.time() - t0 > TIME_CAP_S:
            capped = "time"
            break
        if k == 0:
            leaves.append((Bp - b, lg10_d - cum))
            if len(leaves) >= LEAF_CAP:
                capped = "leaf"
                break
            continue
        if i >= len(w) or k * w[i] > b:
            continue
        wi = w[i]
        jmax = min(k, int(b / wi + 1e-9))
        for j in range(jmax, -1, -1):        # 逆序 push 保正序展开
            stack.append((i + 1, k - j, b - j * wi, cum + LG10_FACT[j]))
    return leaves, capped, nodes, round(time.time() - t0, 3)


def enum_leaves_int(w, d, Bp, leaf_cap=200_000, time_cap=15.0):
    """大整数精确轨：leaves=[(sum_w, factor_int)]·factor=d!//∏c_j!"""
    fact_d = factorial(d)
    leaves = []
    nodes = 0
    capped = None
    t0 = time.time()
    stack = [(0, d, Bp, 1)]       # cum=∏c_j! 已消耗
    while stack:
        i, k, b, cum = stack.pop()
        nodes += 1
        if time.time() - t0 > time_cap:
            capped = "time"
            break
        if k == 0:
            leaves.append((Bp - b, fact_d // cum))
            if len(leaves) >= leaf_cap:
                capped = "leaf"
                break
            continue
        if i >= len(w) or k * w[i] > b:
            continue
        wi = w[i]
        jmax = min(k, int(b / wi + 1e-12))
        for j in range(jmax, -1, -1):
            stack.append((i + 1, k - j, b - j * wi, cum * factorial(j)))
    return leaves, capped, nodes, round(time.time() - t0, 3)


def bounded_lower_bound_2mode(w, d, Bp):
    """受限支撑 {1,2} 精确下界（整数组合）·组合爆炸面如实注下界口径"""
    w1, w2 = w[0], w[1]
    n_ms = 0
    n_ord = 0
    c2 = 0
    while c2 <= d:
        sw = (d - c2) * w1 + c2 * w2
        if sw <= Bp + 1e-12:
            n_ms += 1
            n_ord += comb(d, c2)
            c2 += 1
        else:
            break
    return n_ms, n_ord


def layer_stats(leaves, capped, Bp):
    """多重集计数＋log 域有序和＋λ 降序分层序列（尾和径用）"""
    sw = np.array([l[0] for l in leaves], float)
    lf = np.array([l[1] for l in leaves], float)
    order = np.argsort(sw)               # sum_w 升序＝λ 降序
    sw, lf = sw[order], lf[order]
    sel = sw <= Bp + 1e-12
    n_ms = int(sel.sum())
    if n_ms == 0:
        return {"N_ms": 0, "log10_N_ord": None,
                "exact": capped is None, "capped": capped}, (sw, lf)
    m = lf[sel]
    mx = m.max()
    log10_n = mx + math.log10(float(np.exp(m - mx).sum()))
    return {"N_ms": n_ms, "log10_N_ord": round(float(log10_n), 6),
            "exact": capped is None, "capped": capped}, (sw, lf)


def tail_caliber(sw_sorted, mu, d, total_trace, eps_list):
    """trace 尾/λ² 尾口径（闭合点精确·截断余量/数值域外如实注）"""
    lam_sorted = np.exp(-sw_sorted)              # λ 降序
    lam2_sorted = lam_sorted ** 2
    cum1 = np.cumsum(lam_sorted)
    cum2 = np.cumsum(lam2_sorted)
    total2 = float((mu ** 2).sum()) ** d
    out = {"total_trace": total_trace, "total_lam2": total2,
           "enum_trace_mass": float(cum1[-1]) if len(cum1) else 0.0,
           "per_eps": {}}
    # 数值域外判定：总质量在 d 维浮点下溢/层内质量全下溢时如实注
    domain_ok1 = total_trace > 0 and (len(cum1) == 0 or cum1[-1] > 0)
    domain_ok2 = total2 > 0 and (len(cum2) == 0 or cum2[-1] > 0)
    if not (domain_ok1 and domain_ok2):
        out["status"] = ("λ²（或 trace）总质量在 d 维浮点域下溢·本点尾口径数值域外"
                         "（如实注·0 编造）")
        return out
    for e in eps_list:
        tgt = total_trace - e
        j = int(np.searchsorted(cum1, tgt, side="left"))
        n_tail = (j + 1) if j < len(cum1) else None
        tgt2 = total2 - e * e
        j2 = int(np.searchsorted(cum2, tgt2, side="left"))
        n_tail2 = (j2 + 1) if j2 < len(cum2) else None
        out["per_eps"][f"{e:g}"] = {
            "N_tail_trace_minN": n_tail,
            "N_tail_lam2_minN": n_tail2,
        }
    if any(v["N_tail_trace_minN"] is None
           for v in out["per_eps"].values()):
        out["tail_unclosed_note"] = (
            "N_tail=None＝枚举面内不可达：d 维积谱尾质量主体位于 λ<ε 区"
            "（未枚举小特征值主导）·trace 尾口径在本逐模枚举面内未闭合"
            "（如实注 0 编造）·低维点（d=2）闭合面如实录")
    return out


# ================= 面板 A：1-d 谱扫域 =================
def panelA(spec1d):
    out = {"spectra": {}}
    for s in SIGMAS:
        mu = spec1d[s]
        cum = np.cumsum(mu)
        total = float(cum[-1])
        entry = {"mu1": float(mu[0]), "mu2": float(mu[1]), "mu3": float(mu[2]),
                 "mu4": float(mu[3]) if len(mu) > 3 else None,
                 "sum_mu": total,
                 "N1d_ge_eps": {f"{e:g}": int((mu >= e).sum()) for e in EPS_SET},
                 "N1d_tail": {}}
        for e in EPS_SET:
            j = int(np.searchsorted(cum, total - e, side="left"))
            entry["N1d_tail"][f"{e:g}"] = (j + 1) if j < len(cum) else None
        out["spectra"][str(s)] = entry
    return out


# ================= 面板 B：d 维积核扫域（双口径×双归一×三 ε） =================
def panelB(spec1d):
    B_main = -math.log(EPS_MAIN)
    out = {"points": {}, "anchors_vs_registry": {}}
    anchors = {}
    for s in SIGMAS:
        mu = spec1d[s]
        w = weights_of(mu)
        sum_mu = float(mu.sum())
        for dd in D_SET:
            key = f"sigma={s}_d={dd}"
            lam_max_ln = dd * math.log(float(mu[0]))      # 对数域（防 μ₁^d 下溢）
            lam_max_d = math.exp(lam_max_ln) if lam_max_ln > -700 else 0.0
            trace_dd = sum_mu ** dd
            thresholds = {}
            for e in EPS_SET:
                thresholds[f"raw_eps{e:g}"] = -math.log(e)
                # λmax 归一口径：λ/λmax≥ε ⟺ Σc·w ≤ B_ε − d·ln μ₁（对数域稳定）
                thresholds[f"lammax_norm_eps{e:g}"] = (-math.log(e)) - lam_max_ln
            entry = {"thresholds": thresholds,
                     "lam_max_d": lam_max_d, "trace_d": trace_dd,
                     "trace_note": ("本核族 k(x,x)=1·均匀测度 → trace≡1 → "
                                    "trace 归一化口径与 raw 口径恒等（如实注）"),
                     "by_threshold": {}}
            for tname, Bp in thresholds.items():
                kmax = preprobe_kmax(w, dd, Bp)
                rec = {"Bp": round(Bp, 9), "kmax_preprobe": round(kmax, 1)}
                if dd * w[0] > Bp + 1e-9:
                    rec.update({"N_ms": 0, "log10_N_ord": None, "exact": True,
                                "route": "no_tuple_above_eps（d·w₁>B′ 连首模式积已低于阈）"})
                elif kmax > K_MAX_SKIP:
                    n_ms_lb, n_ord_lb = bounded_lower_bound_2mode(w, dd, Bp)
                    rec.update({
                        "N_ms": None, "log10_N_ord": None, "exact": False,
                        "route": "preskip（预探替换层数超限·组合爆炸防呆）",
                        "N_ms_lb_2mode": n_ms_lb,
                        "log10_N_ord_lb_2mode": (round(math.log10(n_ord_lb), 6)
                                                 if n_ord_lb > 0 else None),
                        "lb_note": "下界口径＝仅支撑模式 {1,2} 的组合子集·精确整数"})
                else:
                    leaves, capped, nodes, el = enum_leaves_float(w, dd, Bp)
                    st, layers = layer_stats(leaves, capped, Bp)
                    st["route"] = "full_enum_float"
                    st["nodes"] = nodes
                    st["elapsed_s"] = el
                    if capped is None:
                        sw_s, lf_s = layers
                        sel = sw_s <= Bp + 1e-9
                        t2 = tail_caliber(sw_s[sel], mu, dd, trace_dd, EPS_SET)
                        st["tail"] = t2
                        # 小树整数精算轨（对表锚与 N_ord 精确值）
                        if len(leaves) <= 20000 and dd >= 2:
                            li, cb2, nd2, el2 = enum_leaves_int(w, dd, Bp)
                            if cb2 is None:
                                n_ord_int = sum(f_ for (swv, f_) in li
                                                if swv <= Bp + 1e-12)
                                st["N_ord_int"] = n_ord_int
                                st["N_ms_int"] = len([1 for (swv, _) in li
                                                      if swv <= Bp + 1e-12])
                    rec.update(st)
                entry["by_threshold"][tname] = rec
                if tname == f"raw_eps{EPS_MAIN:g}" and s in (0.5, 1.0, 2.0, 4.0):
                    anchors[f"sig{s}_d{dd}"] = rec.get("N_ms")
            out["points"][key] = entry
    out["anchors_vs_registry"] = {
        "this_run_N_ms_raw_1e3": anchors,
        "registry_ref_5a169a91_5_3": {
            "sig0.5": {"d2": 10, "d8": 157, "d64": 0, "d768": 0},
            "sig1.0": {"d2": 6, "d8": 45, "d64": 1, "d768": 0},
            "sig2.0": {"d2": 3, "d8": 9, "d64": 65, "d768": 0},
            "sig4.0": {"d2": 3, "d8": 9, "d64": 65, "d768": 1},
        },
        "registry_ref_bob_panelC": "raw 口径 σ∈[0.25,8] 40 点全程 0–1·"
                                   "N∈[30,50]/N∈[1e4,1e5] σ 窗均空集（c11_recompute_20261203.json）",
        "note": "对表＝承引锚值比对核验·0 重钉 0 择一（判定权 PI）",
    }
    return out


# ================= 面板 C：d=2 σ=1 直接分解交叉核（沿先例） =================
def panelC_crosscheck():
    s = 1.0
    G = 50
    x = np.linspace(0, 1, G)
    wq = np.ones(G); wq[0] = wq[-1] = 0.5; wq /= wq.sum()
    XY = np.stack(np.meshgrid(x, x, indexing="ij"), -1).reshape(-1, 2)
    D2m = ((XY[:, 0][:, None] - XY[:, 0][None, :]) ** 2
           + (XY[:, 1][:, None] - XY[:, 1][None, :]) ** 2) / (2 * s)
    W = np.outer(wq, wq).reshape(G * G)
    K = np.exp(-D2m) * np.sqrt(np.outer(W, W))
    ev = np.linalg.eigvalsh(K)[::-1]
    ev = ev[ev > 1e-14]
    n_direct = int((ev >= EPS_MAIN).sum())
    idx = np.arange(1, min(200, len(ev)) + 1)
    ll = np.log(np.clip(ev[:len(idx)], 1e-300, None))
    a, b = np.polyfit(np.sqrt(idx), ll, 1)
    return {"sigma": s, "d": 2, "grid": G * G,
            "N_direct_ge_1e3": n_direct,
            "fit_log_lam_vs_sqrtn": {"slope_a": round(float(a), 4),
                                     "intercept_b": round(float(b), 4)},
            "registry_ref": "回执 §5.3＝N 6·a −5.5804·b 6.6695（对表核验）"}


# ================= 图面数据 =================
def build_fig_data(spec1d, panelB_out):
    fd = {}
    B_main = -math.log(1e-3)
    # fig1: N vs σ（d=64/768·raw＋λmax 归一）
    rows = []
    for s in SIGMAS:
        for dd in [64, 768]:
            e = panelB_out["points"][f"sigma={s}_d={dd}"]
            raw = e["by_threshold"][f"raw_eps{1e-3:g}"]
            lmn = e["by_threshold"][f"lammax_norm_eps{1e-3:g}"]
            rows.append({
                "sigma": s, "d": dd,
                "raw": {k: raw.get(k) for k in
                        ("N_ms", "log10_N_ord", "exact", "route",
                         "N_ms_lb_2mode", "log10_N_ord_lb_2mode")},
                "lammax_norm": {k: lmn.get(k) for k in
                                ("N_ms", "log10_N_ord", "exact", "route",
                                 "N_ms_lb_2mode", "log10_N_ord_lb_2mode")},
            })
    fd["fig1_rows"] = rows
    # fig2: 归一化尺度扫描（s=阈值 λ≥s）·B′_hi=−log(min s_grid) 深度统一重枚举
    s_grid = [float(v) for v in np.logspace(-13, 0, 53)]
    BP_HI = -math.log(s_grid[0])
    rows2 = []
    for s in SIGMAS:
        for dd in [64, 768]:
            key = f"sigma={s}_d={dd}"
            mu = spec1d[s]
            w = weights_of(mu)
            if dd * w[0] > BP_HI + 1e-9:
                rows2.append({"sigma": s, "d": dd,
                              "status": "no_solution_at_scan_depth"
                                        "（d·w₁>B′_hi 扫描深度内积谱全低于最深阈值·如实注）"})
                continue
            kmax = preprobe_kmax(w, dd, BP_HI)
            if kmax > K_MAX_SKIP:
                n_lb, no_lb = bounded_lower_bound_2mode(w, dd, BP_HI)
                rows2.append({"sigma": s, "d": dd,
                              "status": f"preskip（kmax={kmax:.0f}）",
                              "N_ms_lb_2mode_at_depth": n_lb,
                              "log10_N_ord_lb_2mode": round(math.log10(no_lb), 6)
                              if no_lb > 0 else None})
                continue
            leaves, capped, _, _ = enum_leaves_float(w, dd, BP_HI)
            sw = np.sort(np.array([l[0] for l in leaves]))
            curve = [[round(v, 12), int((sw <= -math.log(v) + 1e-9).sum())]
                     for v in s_grid]
            b1 = [v for v, n in curve if v > 0 and 30 <= n <= 50]
            b2 = [v for v, n in curve if v > 0 and 10000 <= n <= 100000]
            rows2.append({"sigma": s, "d": dd, "status": "ok" if capped is None
                          else f"capped:{capped}",
                          "curve_s_vs_N": curve,
                          "s_band_N30_50": [min(b1), max(b1)] if b1 else None,
                          "s_band_N1e4_1e5": [min(b2), max(b2)] if b2 else None})
    fd["fig2_rows"] = rows2
    # fig3: c_eff 反解（λₙ≍exp(−c·n^{1/d}) 公式族参数化·c_eff=B′/N^(1/d)）
    rows3 = []
    for r in rows:
        s, dd = r["sigma"], r["d"]
        e = panelB_out["points"][f"sigma={s}_d={dd}"]
        row = {"sigma": s, "d": dd}
        for cal, tname in [("c_eff_raw", f"raw_eps{1e-3:g}"),
                           ("c_eff_lammaxnorm", f"lammax_norm_eps{1e-3:g}")]:
            rec = e["by_threshold"][tname]
            n = rec.get("N_ms")
            if n:
                row[cal] = round(rec["Bp"] / (n ** (1.0 / dd)), 6)
            elif rec.get("log10_N_ord_lb_2mode"):
                # 下界反解（如实注下界口径）
                n_lb = 10 ** rec["log10_N_ord_lb_2mode"]
                row[cal + "_lb"] = round(rec["Bp"] / (n_lb ** (1.0 / dd)), 6)
            else:
                row[cal] = None
        rows3.append(row)
    fd["fig3_rows"] = rows3
    fd["fig3_audit_window_c"] = [
        round(-math.log(1e-3) / (1e5 ** (1 / 768)), 6),
        round(-math.log(1e-3) / (1e4 ** (1 / 768)), 6)]
    return fd


# ================= CSV 导出 =================
def export_csv(READINGS, figd):
    import csv
    # 扫域表（d=64 / d=768）
    for dd in [64, 768]:
        path = OUT_DIR / f"sweep_table_d{dd}.csv"
        with open(path, "w", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(["sigma", "caliber", "eps", "route", "N_ms",
                         "log10_N_ord", "exact", "N_ms_lb_2mode",
                         "log10_N_ord_lb_2mode", "N_ord_int",
                         "N_tail_trace_1e-3", "N_tail_lam2_1e-3"])
            for s in SIGMAS:
                e = READINGS["panelB_dvec_sweep"]["points"][f"sigma={s}_d={dd}"]
                for tname, rec in e["by_threshold"].items():
                    eps = tname.split("eps")[1]
                    tail = rec.get("tail", {}).get("per_eps", {}) if rec.get("tail") else {}
                    wr.writerow([s, tname.split("_eps")[0], eps,
                                 rec.get("route", ""), rec.get("N_ms"),
                                 rec.get("log10_N_ord"), rec.get("exact"),
                                 rec.get("N_ms_lb_2mode"),
                                 rec.get("log10_N_ord_lb_2mode"),
                                 rec.get("N_ord_int"),
                                 tail.get("0.001", {}).get("N_tail_trace_minN"),
                                 tail.get("0.001", {}).get("N_tail_lam2_minN")])
    # 图面数据
    with open(OUT_DIR / "fig1_data.csv", "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["sigma", "d", "N_ms_raw", "log10_N_ord_raw", "raw_route",
                     "N_ms_lammaxnorm", "log10_N_ord_lammaxnorm", "lammax_route"])
        for r in figd["fig1_rows"]:
            wr.writerow([r["sigma"], r["d"],
                         r["raw"]["N_ms"], r["raw"]["log10_N_ord"], r["raw"]["route"],
                         r["lammax_norm"]["N_ms"], r["lammax_norm"]["log10_N_ord"],
                         r["lammax_norm"]["route"]])
    with open(OUT_DIR / "fig2_data.csv", "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["sigma", "d", "status", "s_threshold", "N"])
        for r in figd["fig2_rows"]:
            if "curve_s_vs_N" in r:
                for v, n in r["curve_s_vs_N"]:
                    wr.writerow([r["sigma"], r["d"], r["status"], v, n])
            else:
                wr.writerow([r["sigma"], r["d"], r["status"], "", ""])
    with open(OUT_DIR / "fig3_data.csv", "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["sigma", "d", "c_eff_raw", "c_eff_raw_lb",
                     "c_eff_lammaxnorm", "c_eff_lammaxnorm_lb"])
        for r in figd["fig3_rows"]:
            wr.writerow([r["sigma"], r["d"], r.get("c_eff_raw"),
                         r.get("c_eff_raw_lb"), r.get("c_eff_lammaxnorm"),
                         r.get("c_eff_lammaxnorm_lb")])
    # C12 复算件表
    with open(OUT_DIR / "c12_rff_error_table.csv", "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["d", "eps", "reading", "log10_D", "D"])
        for row in READINGS["panel0_algebra"]["c12_D_scan"]:
            for k, lg in row["readings_log10D"].items():
                wr.writerow([row["d"], row["eps"], k, lg,
                             row["readings_D"][k]])
        for row in READINGS["panel0_algebra"]["c12_sigma_p_diam_scan_eps1e2"]:
            wr.writerow([row["d"], row["eps"], f"sigma_p_diam={row['sigma_p_diam']}",
                         row["log10_D"], row["D"]])


# ================= PNG 图（Agg·图面数据可视化兑现） =================
def export_png(figd):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams["font.sans-serif"] = ["WenQuanYi Zen Hei", "Noto Serif SC",
                                              "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = False
    # fig1（双口径曲线：raw＋λmax 归一）
    fig, ax = plt.subplots(figsize=(9.5, 5.8))
    marks = {64: "o", 768: "s"}
    for caliber, style in [("raw", "-"), ("lammax_norm", "--")]:
        for dd in [64, 768]:
            xs, ys, txts = [], [], []
            for r in figd["fig1_rows"]:
                if r["d"] != dd:
                    continue
                rec = r[caliber]
                v = rec.get("log10_N_ord")
                if v is None and rec.get("N_ms"):
                    v = math.log10(rec["N_ms"])
                if v is None:
                    v = rec.get("log10_N_ord_lb_2mode")
                    t = "lb" if v else "0"
                else:
                    t = "ex"
                if v is None:
                    v = 0.0; t = "0"
                xs.append(r["sigma"]); ys.append(v); txts.append(t)
            ax.plot(xs, ys, marks[dd] + style,
                    label=f"d={dd} {caliber} (log10 N)")
            for x, y, t in zip(xs, ys, txts):
                if t != "ex":
                    ax.annotate(t, (x, y), fontsize=7)
    ax.axhspan(math.log10(30), math.log10(50), color="green", alpha=0.15,
               label="源件带 30–50")
    ax.axhspan(4, 5, color="red", alpha=0.12, label="audit 带 10^4–10^5")
    ax.set_xlabel("σ（带宽）"); ax.set_ylabel("log10 N(λ≥1e-3)")
    ax.set_title("C11 扫域：达到 1e-3 实际所需 N vs σ（raw 实线／λmax 归一虚线"
                 "·lb=下界·0=计数零）")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig1_N_vs_sigma.png", dpi=130)
    plt.close(fig)
    # fig2 归一化尺度扫描
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for r in figd["fig2_rows"]:
        if "curve_s_vs_N" not in r:
            continue
        vs = [p[0] for p in r["curve_s_vs_N"]]
        ns = [p[1] for p in r["curve_s_vs_N"]]
        ax.plot(vs, ns, label=f"σ={r['sigma']} d={r['d']}")
    ax.set_xscale("log"); ax.set_yscale("log")
    from matplotlib.ticker import FuncFormatter
    ax.xaxis.set_major_formatter(FuncFormatter(
        lambda v, _p: ("1e%d" % round(math.log10(v))) if v > 0 else ""))
    ax.axhspan(30, 50, color="green", alpha=0.15, label="源件带 30–50")
    ax.axhspan(1e4, 1e5, color="red", alpha=0.12, label="audit 带 10^4–10^5")
    ax.set_xlabel("阈值 s（λ≥s·归一化尺度参数·log 域）"); ax.set_ylabel("N")
    ax.set_title("归一化尺度扫描: N(λ≥s) 曲线（扫描深度 s≥1e-13·端点如实注）")
    ax.legend(fontsize=8); ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig2_normalization_scan.png", dpi=130)
    plt.close(fig)
    # fig3 c_eff
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for dd in [64, 768]:
        xs, ys = [], []
        for r in figd["fig3_rows"]:
            if r["d"] != dd:
                continue
            v = r.get("c_eff_raw") or r.get("c_eff_raw_lb")
            if v:
                xs.append(r["sigma"]); ys.append(v)
        ax.plot(xs, ys, marks[dd] + "--", label=f"d={dd} c_eff（raw·含 lb 点）")
    lo, hi = figd["fig3_audit_window_c"]
    ax.axhspan(lo, hi, color="red", alpha=0.15, label="audit razor-thin 窗 c∈[6.805,6.825]")
    ax.set_xlabel("σ"); ax.set_ylabel("c_eff 反解（Bp/N^(1/d)）")
    ax.set_title("c_eff = Bp/N^(1/d) 反解 vs σ（公式族参数化对表）")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "fig3_ceff.png", dpi=130)
    plt.close(fig)


# ================= 主流程 =================
def main():
    t_all = time.time()
    READINGS["panel0_algebra"] = panel0_algebra()
    spec1d = {s: one_d_spectrum(s) for s in SIGMAS}
    READINGS["panelA_1d_spectra"] = panelA(spec1d)
    READINGS["panelB_dvec_sweep"] = panelB(spec1d)
    READINGS["panelC_crosscheck"] = panelC_crosscheck()
    figd = build_fig_data(spec1d, READINGS["panelB_dvec_sweep"])
    READINGS["fig_data_summary"] = {
        "fig1_rows": figd["fig1_rows"],
        "fig2_bands": [{"sigma": r["sigma"], "d": r["d"], "status": r["status"],
                        "band_30_50": r.get("s_band_N30_50"),
                        "band_1e4_1e5": r.get("s_band_N1e4_1e5")}
                       for r in figd["fig2_rows"]],
        "fig3_rows": figd["fig3_rows"],
        "fig3_audit_window_c": figd["fig3_audit_window_c"],
    }
    READINGS["runtime_total_s"] = round(time.time() - t_all, 2)
    (OUT_DIR / "i1_sweep_readings_20261206.json").write_text(
        json.dumps(READINGS, ensure_ascii=False, indent=1, default=str))
    export_csv(READINGS, figd)
    export_png(figd)
    print("runtime_total_s:", READINGS["runtime_total_s"])
    print("anchors:", json.dumps(
        READINGS["panelB_dvec_sweep"]["anchors_vs_registry"]["this_run_N_ms_raw_1e3"]))


if __name__ == "__main__":
    main()
