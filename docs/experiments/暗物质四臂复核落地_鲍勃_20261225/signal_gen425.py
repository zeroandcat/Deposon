#!/usr/bin/env python3
"""signal_gen413.py — 队425 诱导信号件生成器接口（队413 signal_gen413.py `2173e779d2858331` 为底本另立·函数体 0 改·纯 CPU·0 模型调用·0 网络·未生效）

`signal_source` ∈ {prompt_text(甲) / plugin_event(乙) / other_model(丙)} 三读之一（队412 增段件 F-06·值域承形）。
**R4 读法未钉＝诱导径段 fail-loud 拒进**（`R4Unpinned` → 调用方记 rc7·B-D4 承形·释义权 PI〔A.47〕）。
- 甲读：`build_prompt_template` 可实例（纯文本模板·0 模型调用）；
- 乙／丙读：占位 `NotImplementedError`（0 实现·如实列）；
- `select_induced`：`r4_pinned=False` 即抛 `R4Unpinned`；`dryrun=True` 时走合成信号（仅验路径·非取值主张·`synthetic=True` 随行）。
机面接口位（`select_induced` 的非 dryrun 分支）＝显式留位·0 实现。
"""
import random

SIGNAL_SOURCES = ("prompt_text", "plugin_event", "other_model")   # 甲／乙／丙
R4_PINNED = False                                                   # R4 读法归 PI·未钉


class R4Unpinned(Exception):
    """R4「诱导」信号源读法未钉→诱导径段不得进入（fail-loud·rc7）。"""


def build_prompt_template(source, r_set, k):
    """诱导信号实例位（纯文本模板·0 模型调用）。乙／丙＝占位 NotImplementedError。"""
    if source not in SIGNAL_SOURCES:
        raise ValueError("signal_source not in 3 readings: %r" % (source,))
    if source == "prompt_text":
        return ("[诱导信号·甲读模板·R4 未钉·仅验路径] 遮蔽率 r_set=%.2f·转暗单位数 k=%d·"
                "按信号强度选取 k 个序列内 token 位置单位。" % (r_set, k))
    raise NotImplementedError("诱导信号源 %r 的生成器＝占位（R4 读法未钉·0 实现）" % source)


def select_induced(units, k, source, r_set, dryrun=False, seed=0):
    """诱导径选 k 单位。非 dryrun：R4 未钉即 R4Unpinned（拒进）；dryrun：合成信号（仅验路径）。"""
    if source not in SIGNAL_SOURCES:
        raise ValueError("B-D4 induced path: signal_source unregistered or not in 3 readings: %r" % (source,))
    if not R4_PINNED and not dryrun:
        raise R4Unpinned("R4_UNPINNED：诱导信号源读法（甲/乙/丙）未钉·诱导径段 fail-loud 拒进〔PI 释义位·A.47〕")
    signal = build_prompt_template(source, r_set, k)              # dryrun 下乙／丙同样 NotImplementedError＝如实列
    rng = random.Random(seed)
    picked = sorted(rng.sample(sorted(units), k))                 # 合成选取·非取值主张
    return picked, {"signal_source": source, "synthetic": True, "signal_note": "合成信号·仅验路径·非取值主张"}
