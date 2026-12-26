#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队429｜Clopper–Pearson 区间修订函数（鲍勃-实验分析师·纯案头·修订候选·生效采认归主控〔A.45〕·0 自宣生效）

缺陷（回执_主控_队395验收_20261225 §二.1 逐字承引·骨架 295 run_pr_outlook295.py `eb72b753e5817f5e` L91＝0 触）：
  现码 lo＝`_solve(lambda p: 1 - tail(p, k - 1), 1 - alpha / 2)` 解的是 P(X≤k−1|p)=α/2＝非下置信界（k/n 内点位恒≥点估计）。
正确式（本件）＝下界解 **P(X≥k|p)=α/2 即 `1 - tail(p,k-1)=alpha/2`**（与 scipy.stats.beta.ppf(α/2, k, n−k+1) 同值）；
  上界＝解 P(X≤k|p)=α/2（与骨架既有上界同式同值·`beta.ppf(1−α/2, k+1, n−k)`）。
二项尾和反演·math.comb·0 依赖 scipy；判据/阈值/预注册正文 0 改；本地脚本名 0 与标准库同名。
"""
import math


def _tail_le(n, kk, p):
    """P(X<=kk)·X~Bin(n,p)。"""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(kk + 1))


def _bisect(fn, target, lo, hi, iters=200):
    """二分反演·调用方保证 fn(lo)-target 与 fn(hi)-target 异号。"""
    flo = fn(lo) - target
    fhi = fn(hi) - target
    if flo * fhi > 0:
        raise ValueError("cp_interval429 反演括区失效 lo=%r hi=%r" % (lo, hi))
    for _ in range(iters):
        mid = (lo + hi) / 2
        fm = fn(mid) - target
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi, fhi = mid, fm
    return (lo + hi) / 2


def cp_interval429(k, n, alpha=0.05):
    """Clopper–Pearson 双侧精确区间（下界＝P(X≥k|p)=α/2 反演·上界＝P(X≤k|p)=α/2 反演）。返回 [lo, hi]。"""
    if k < 0 or k > n or n <= 0:
        raise ValueError("k/n out of range")
    pk = k / n
    lo = 0.0 if k == 0 else _bisect(lambda p: 1 - _tail_le(n, k - 1, p), alpha / 2, 0.0, pk)
    hi = 1.0 if k == n else _bisect(lambda p: _tail_le(n, k, p), alpha / 2, pk, 1.0)
    return [lo, hi]
