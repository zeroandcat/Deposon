#!/usr/bin/env python3
"""signal_gen467.py — 队467 诱导信号件修订件（底本＝生效件 signal_gen425.py `9efe37b546e37975` 另立·候选态·未生效·生效采认归主控〔A.45〕）

相对 425 的变更＝仅异常形制：乙／丙读的信号生成器位由通用占位异常改为 R4Unpinned（R4 读法未钉＝诱导径 guard 位·唯一允许保留位）。
函数签名・SIGNAL_SOURCES 值域・dryrun 合成信号逻辑・R4_PINNED=False 均逐字承 425。纯 CPU·0 模型调用·0 网络。
`signal_source` ∈ {prompt_text(甲) / plugin_event(乙) / other_model(丙)}（队412 增段件 F-06·值域承形）。
R4 读法归 PI 释义位〔A.47〕；R4 未钉＝诱导径非 dryrun 段 fail-loud 拒进（R4Unpinned → rc7）。
"""
import random

SIGNAL_SOURCES = ("prompt_text", "plugin_event", "other_model")   # 甲／乙／丙
R4_PINNED = False                                                   # R4 读法归 PI·未钉


class R4Unpinned(Exception):
    """R4「诱导」信号源读法未钉→诱导径段不得进入（fail-loud·rc7）。"""


def build_prompt_template(source, r_set, k):
    """诱导信号实例位（纯文本模板·0 模型调用）。乙／丙＝R4 未钉 guard（R4Unpinned）。"""
    if source not in SIGNAL_SOURCES:
        raise ValueError("signal_source not in 3 readings: %r" % (source,))
    if source == "prompt_text":
        return ("[诱导信号·甲读模板·R4 未钉·仅验路径] 遮蔽率 r_set=%.2f·转暗单位数 k=%d·"
                "按信号强度选取 k 个序列内 token 位置单位。" % (r_set, k))
    raise R4Unpinned("诱导信号源 %r 的生成器位＝R4 读法未钉 guard（乙／丙读归 PI 释义位·A.47）" % source)


def select_induced(units, k, source, r_set, dryrun=False, seed=0):
    """诱导径选 k 单位。非 dryrun：R4 未钉即 R4Unpinned（拒进）；dryrun：合成信号（仅验路径）。"""
    if source not in SIGNAL_SOURCES:
        raise ValueError("B-D4 induced path: signal_source unregistered or not in 3 readings: %r" % (source,))
    if not R4_PINNED and not dryrun:
        raise R4Unpinned("R4_UNPINNED：诱导信号源读法（甲/乙/丙）未钉·诱导径段 fail-loud 拒进〔PI 释义位·A.47〕")
    signal = build_prompt_template(source, r_set, k)              # dryrun 下乙／丙同样 R4Unpinned＝如实列
    rng = random.Random(seed)
    picked = sorted(rng.sample(sorted(units), k))                 # 合成选取·非取值主张
    return picked, {"signal_source": source, "synthetic": True, "signal_note": "合成信号·仅验路径·非取值主张"}
