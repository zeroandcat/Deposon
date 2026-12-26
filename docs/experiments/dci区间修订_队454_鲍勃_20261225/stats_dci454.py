#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队454｜d_ci_nct 括区缺陷修订件（鲍勃-实验分析师·纯案头 CPU 域·修订候选·生效采认归主控〔A.45〕·0 自宣生效）

缺陷位（真源＝回执_主控_队429验收_20261225 `e99b16dbe3c41e01` §二.5·首证位＝队429 K1 `33d5a3688a4abd33` §C2「新检出如实列」）：
  r337 `8a5b57fc057e6d8f` L137–165 d_ci_nct＝定括区 [−50,50]（δ 单位·L147／L155）·|t|≳50 行根落在界外→
  L163–164「反演未在 ±50(δ) 内夹到根」fail-loud（C2 补位件 noisy_step 16 行·主控回执载 11/16·本窗机械重数如实列于 K1）。

本件改动（仅括区定宽·两段 bisection 与出口守卫逐字沿底本序·判据/阈值/R2-5 口径 0 改）：
  括区半宽 B 由 |t_obs| 自适应定宽＝B0 = max(50, 2·|t_obs|) + n（任务书示例式）；
  界内端点条件须可判（下界段 sf(t|−B) ≤ a < sf(t|B)·上界段 cdf(t|−B) > a ≥ cdf(t|B)）·
  不可判即 B←2B 有界加宽（≤MAX_WIDEN 次）·仍不可判→fail-loud 照旧（0 静默返回边界值·0 硬修）。
  已知值自检位 (n=40·t=6.440546596217002) 对 runner_patch429.CI_KNOWN 逐位合＝selfcheck_dci454.py 实跑；
  |t|≲50（底本可返回）行与底本值对表（容差如实列·超差 fail-loud）＝同件实跑。
候选改指位＝install_dci454（内存态·r337 文件 0 触·幂等）·启动器径是否改指＝主控〔A.45〕·本件 0 自接启动器。
本地脚本名 0 与标准库同名·0 凭据·r337／393／429 包・补位域・读数域 0 触。
"""
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN337_SHA16 = "8a5b57fc057e6d8f"
RC_FAIL = 2
MAX_WIDEN = 6
BRACKET_FORMULA = "B0=max(50, 2·|t_obs|)+n（δ 单位）·端点条件不可判则 B←2B（≤%d 次）" % MAX_WIDEN


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def bracket_half_width(n, t_obs):
    """括区半宽 B0（δ 单位）＝max(50, 2·|t_obs|) + n。"""
    return max(50.0, 2.0 * abs(t_obs)) + n


def endpoints_ok(sps, t_obs, df, a, B):
    """端点条件可判布尔（任一端点值 NaN/inf 一律不可判）＋四端点值。"""
    sf_lo, sf_hi = float(sps.nct.sf(t_obs, df, -B)), float(sps.nct.sf(t_obs, df, B))
    cdf_lo, cdf_hi = float(sps.nct.cdf(t_obs, df, -B)), float(sps.nct.cdf(t_obs, df, B))
    vals = (sf_lo, sf_hi, cdf_lo, cdf_hi)
    if not all(math.isfinite(v) for v in vals):
        return False, vals
    return bool(sf_lo <= a < sf_hi and cdf_lo > a >= cdf_hi), vals


def d_ci_nct454(n, t_obs, conf=0.95, max_iter=200, return_meta=False):
    """配对 d 的 95% 区间＝非中心 t 反演（R2-5 口径·scipy.nct）·d_ci=δ/√n。
    [队454 修订·括区自适应定宽·两段 bisection／出口守卫逐字沿 r337 L137–165 底本序]
      下界 δ_L 解 sf(t|δ_L)=a·上界 δ_U 解 cdf(t|δ_U)=a（队392 正确口径沿·0 改）。
    默认返回 (d_lo, d_hi) 与底本同形；return_meta=True 返回 (d_lo, d_hi, meta)（meta＝括区/加宽/端点值·自检用）。"""
    from scipy import stats as sps
    df = n - 1
    a = (1 - conf) / 2
    B0 = float(bracket_half_width(n, t_obs))
    B = B0
    ok, ends = endpoints_ok(sps, t_obs, df, a, B)
    widen = 0
    while not ok and widen < MAX_WIDEN:
        B *= 2.0
        widen += 1
        ok, ends = endpoints_ok(sps, t_obs, df, a, B)
    if not ok:
        fail("d_ci_nct454 端点条件不可判·括区加宽 %d 次至 ±%.6g(δ) 仍未夹到根·t=%.6g df=%d→区间不可计算（0 静默返回边界值）" % (widen, B, t_obs, df))
    lo, hi = -B, B
    for _ in range(max_iter):  # 下界 δ_L：sf(t|δ_L)=a·sf 随 δ 单调增 → 根在 δ<t 侧
        mid = (lo + hi) / 2
        if sps.nct.sf(t_obs, df, mid) > a:
            hi = mid
        else:
            lo = mid
    dl = (lo + hi) / 2
    lo, hi = -B, B
    for _ in range(max_iter):  # 上界 δ_U：cdf(t|δ_U)=a·cdf 随 δ 单调减 → 根在 δ>t 侧
        mid = (lo + hi) / 2
        if sps.nct.cdf(t_obs, df, mid) > a:
            lo = mid
        else:
            hi = mid
    du = (lo + hi) / 2
    if not (-B < dl < du < B):
        fail("d_ci_nct454 反演未在 ±%.6g(δ) 内夹到根·t=%.6g df=%d→区间不可计算（0 静默返回边界值）" % (B, t_obs, df))
    out = (dl / math.sqrt(n), du / math.sqrt(n))
    if return_meta:
        return out[0], out[1], {"B": B, "B0": B0, "widen": widen, "df": df, "a": a, "delta_L": dl, "delta_U": du,
                                "endpoints": {"sf(-B)": ends[0], "sf(B)": ends[1], "cdf(-B)": ends[2], "cdf(B)": ends[3]},
                                "bracket_formula": BRACKET_FORMULA}
    return out


def install_dci454(R337):
    """候选改指（内存态·r337 文件 0 触·幂等）：R337.d_ci_nct → d_ci_nct454（paired_prod L178 与 L537 自检位随全局名查取改指）。
    生效采认（启动器径是否改指）＝主控〔A.45〕·本件 0 自宣生效 0 自接启动器。"""
    if getattr(R337, "_dci454_installed", False):
        return R337
    if not callable(getattr(R337, "d_ci_nct", None)) or not callable(getattr(R337, "paired_prod", None)):
        fail("r337 模块形态异常（d_ci_nct／paired_prod 不可调用）→0 改指")
    f = getattr(R337, "__file__", None)
    if not f or not os.path.isfile(f) or sha16(f) != RUN337_SHA16:
        fail("r337 指纹漂移/缺位（应 %s）→0 改指" % RUN337_SHA16)
    R337.d_ci_nct = d_ci_nct454
    R337._dci454_installed = {"d_ci_nct": "d_ci_nct454（括区自适应定宽）", "stats454_sha16": sha16(os.path.abspath(__file__)),
                              "r337_file_sha16": RUN337_SHA16, "bracket_formula": BRACKET_FORMULA}
    return R337
