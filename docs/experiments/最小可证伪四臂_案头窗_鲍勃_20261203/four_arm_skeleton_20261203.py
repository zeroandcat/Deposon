#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最小可证伪四臂对照实验·代码骨架（fable §九b＋§七·鲍勃-实验分析师·2026-12-03 案头窗）
=================================================================================
【SKELETON·骨架态·0 点火 0 执行】本件系代码骨架·草稿态：
  - 本窗 0 运行本件 0 调模型 0 造数据 0 产出读数（py_compile 语法核除外·案头级）；
  - 执行窗候 PI 有卡窗排程·0 自排 0 自启（沿 12-03 v225 候位②③任务书红线）；
  - 判点/口径以配套预注册件为准：预注册_PR_FA1_鲍勃_最小可证伪四臂_20261203_草稿.md
    （草稿态·候 PI 采认后执行窗开时转正式·判点先钉 0 擅改）。

令源：PI 2026-12-03 12:34:20「②全选且因地制宜」b 径＋「③编制」（v225 候位②③）
底本：
  - fable5.2 审计件 §七/§九b（upload/6b10ebe56af93316158a2b01_凝子deposon_撞车点审计_20261203.md
    ·sha16 ec011d6d11114650·0 触·审计断言 0 采认·其 §七 设计系外部意见面·本骨架为「按意见面
    搭骨架」的工程化落位·非采认其物理断言）；
  - kimi 轮3 c 束设计意见（handover/回执_鲍勃_KIMI追问轮3_五外审全景_20261203.md·sha16
    459c7a4b70ddcb57·0 触·意见候选面·采认权 PI·骨架已按 c1 缺口清单预埋接口/按 c2 修正
    候选预埋双口径与成本分解位·0 代裁）；
  - 阿兰撞车核验回执（handover/阿兰_撞车意见书证核验回执_20261203.md·sha16 5a169a914a2a2430
    ·0 触·C11 三值互异面承接：本骨架不预填任何核项数/复杂度数字）。

臂设计（命名 FA-*·与现役训练三臂 A→C→B 显式区分·防臂号混淆〔kimi c1 分层候选承录〕）：
  FA-BASE  冻结基线 v3（凝子层全量·含核门控等全部组件·版本跑前钉定）
  FA-A     删凝子层只留核门控（fable §七 A）
  FA-B     FA-A ＋ 转置表（等价判据两层：L1 规范化归一化哈希精确重复集；L2 验证器判定
           等价集·验证成本单列入账〔kimi c1 缺口3 预埋〕）
  FA-C     FA-B ＋ 早停（分层置信度阈值·early-exit）

指标（预注册件钉死·此处只落接口）：
  主终点：准确率（等 token 预算）／P95 端到端延迟／显存峰值；
  双口径：等 token 主口径＋端到端墙钟同录（kimi c2 候选承录·防「选择性上升总工作量不变」类争议）；
  成本分解：模型调用次数／输入输出 token／验证器调用次数／重投·重生成次数／哈希建表时长
           ／缓存冷·暖态（防「免费预计算」口径）；
  B 臂专记：误合并率／合法展开率；C 臂专记：早停触发率／输出长度分布；
  保证层指标（审计完整性等）只作探索性单列·不与准确率混总分。

红线：0 点火 0 执行 0 判读｜判点先钉 0 擅改｜0 编造（版本号/题集/阈值留 TODO 钉定位·0 预填）
     ｜显式席名｜凭据 0 接触｜执行窗候 PI。
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import re
import statistics
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Callable, Optional

# ============================================================================
# §0 钉定位（全部 TODO·执行窗跑前实钉·0 预填——预注册件 §钉定面 对应）
# ============================================================================

PINS = {
    "baseline_v3_version": "TODO_执行窗跑前钉定（代码 commit/参数/提示/缓存态/公式版本·留指纹）",
    "question_set_source": "TODO_执行窗跑前钉定（500 题源/任务构成/难度分层/配对键·0 编造）",
    "token_budget_per_question": "TODO_执行窗跑前钉定（等 token 预算值·四臂同值）",
    "seed": "TODO_执行窗跑前钉定（全局种子·配对抽样种子分离）",
    "n_questions": 500,                      # fable §七 各 500 题配对（预注册件口径）
    "equiv_margin_delta_A": "TODO_执行窗跑前钉定（FA-A 等效界·TOST 用）",
    "noninferior_margin_delta_B": "TODO_执行窗跑前钉定（FA-B/FA-C 准确率非劣界 guardrail）",
    "speedup_threshold_B": "2x",             # 沿 fable §七原文「≥2×」录·系 fable 提议候选阈值
    "earlystop_conf_thresholds": "TODO_执行窗跑前钉定（FA-C 分层置信阈值·跑前钉防调参漂移）",
    "verifier_backend": "TODO_执行窗跑前钉定（L2 等价验证器·若启用·其调用成本入账）",
    "hardware_env": "TODO_执行窗跑前钉定（机型/卡数/驱动/并发·显存峰值同环境可比性前提）",
}

# ============================================================================
# §1 模型后端抽象（执行窗才实接·骨架 0 网络调用）
# ============================================================================


class ModelBackend(ABC):
    """模型调用抽象。骨架态仅定义接口与记账字段·0 实现网络径。"""

    @abstractmethod
    def invoke(self, prompt: str, max_tokens: int) -> dict:
        """返回 {text, prompt_tokens, completion_tokens, latency_s, stop_reason}。
        执行窗钉定：模型名/温度/解码参数全跑前留指纹·四臂同一后端同参（仅臂组件差）。"""


class CostLedger:
    """成本分解账本（kimi c2 候选承录：判别/验证/建表/缓存/重投/重生成全部入账）。"""

    def __init__(self) -> None:
        self.model_calls = 0
        self.prompt_tokens = 0
        self.completion_tokens = 0
        self.verifier_calls = 0
        self.reproject_events = 0
        self.regen_events = 0
        self.hashtable_build_seconds = 0.0
        self.cache_state: str = "TODO_cold|warm_执行窗录"   # 冷/暖缓存态逐题记录
        self.wall_seconds = 0.0

    def as_dict(self) -> dict:
        return dataclasses.asdict(self) if dataclasses.is_dataclass(self) else dict(self.__dict__)


# ============================================================================
# §2 组件层（四臂差全部落在组件组合·模型后端与题集四臂共享）
# ============================================================================


def normalized_hash(state: str) -> str:
    """L1 等价判据：字符串归一化哈希（fable §七 B 原口径）。
    归一化规则（空白折叠/大小写/变量名规范等）执行窗跑前钉定入预注册件·防「滤到合意为止」。
    边界（预注册件负边界5）：只覆盖严格形式等价·自然语言字面不同不必然不等价。"""
    norm = re.sub(r"\s+", " ", state).strip().lower()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()


class KernelGating:
    """核门控剪枝（fable §七 存留条1·O(d) 闭式直接核计算）。
    实现口径执行窗钉定：核函数/σ/缓存策略跑前留指纹。
    注：核参数 0 预填（C11 三值互异面承阿兰回执·核项数不预填任何数字）。"""

    def __init__(self, kernel_fn: Optional[Callable[[str, str], float]] = None) -> None:
        self.kernel_fn = kernel_fn            # TODO_执行窗钉定：RBF 闭式 O(d)·对 embedding 向量
        self.cache: dict[tuple[str, str], float] = {}   # 核值缓存冷暖态入账

    def gate(self, candidates: list[str], query: str, top_k: int) -> list[str]:
        if self.kernel_fn is None:
            raise RuntimeError("SKELETON: kernel_fn 未钉定·执行窗跑前实钉（0 预填）")
        scored = sorted(
            ((self.kernel_fn(query, c), c) for c in candidates), key=lambda t: -t[0]
        )
        return [c for _, c in scored[:top_k]]


class CondensedSublayer:
    """凝子层占位（仅 FA-BASE 装载）。
    骨架态不实现任何物理机制——执行窗钉定＝冻结基线 v3 中该层的现行工程实现原样挂接
    （L0 版本冻结口径·源 docx/tool-face/rev4.18 版本隔离·0 新造机制）。"""

    def __init__(self, frozen_impl: Optional[Callable] = None) -> None:
        self.frozen_impl = frozen_impl        # TODO_执行窗钉定：v3 冻结实现指针·0 改其行为

    def process(self, path_state: str) -> str:
        if self.frozen_impl is None:
            raise RuntimeError("SKELETON: baseline v3 冻结实现未钉定（PINS.baseline_v3_version）")
        return self.frozen_impl(path_state)


class TranspositionTable:
    """转置表（fable §七 B·两层等价判据〔kimi c1 缺口3 预埋〕）：
      L1 normalized-hash 精确重复集——0 额外验证成本·字面严格等价才合并；
      L2 验证器判定等价集——验证器调用次数/成本单列入账（oracle 只作上界不作可部署基线）。
    边界（预注册件负边界6）：本组件系转置表/精确等价合并·非共轭边/语义捷径实验。"""

    def __init__(self, use_layer2: bool = False,
                 verifier: Optional[Callable[[str, str], bool]] = None) -> None:
        self.l1: dict[str, str] = {}          # hash -> canonical state
        self.l2: dict[tuple[str, str], bool] = {}
        self.use_layer2 = use_layer2
        self.verifier = verifier              # TODO_执行窗钉定（若启用 L2）
        self.merged_hits = 0
        self.false_merge_candidates = 0       # 误合并审计位（指标面）

    def lookup(self, state: str) -> Optional[str]:
        h = normalized_hash(state)
        if h in self.l1:
            self.merged_hits += 1
            return self.l1[h]
        if self.use_layer2:
            for known in list(self.l1.values())[:0]:   # 骨架占位：候选近邻检索策略执行窗钉定
                self.l2[(known, state)] = bool(self.verifier and self.verifier(known, state))
        return None

    def insert(self, state: str) -> None:
        self.l1.setdefault(normalized_hash(state), state)

    def build(self, prior_states: list[str]) -> float:
        """建表（预热态·时长入账 hashtable_build_seconds——防免费预计算口径）。"""
        t0 = time.perf_counter()
        for s in prior_states:
            self.insert(s)
        return time.perf_counter() - t0


class EarlyStop:
    """早停/分层预算（fable §七 存留条3·early-exit）。
    分层置信阈值跑前钉定（PINS.earlystop_conf_thresholds）·防跑内调参漂移。"""

    def __init__(self, thresholds: Optional[list[float]] = None) -> None:
        self.thresholds = thresholds          # TODO_执行窗钉定
        self.trigger_events = 0               # 早停触发率指标位

    def should_stop(self, layer: int, confidence: float) -> bool:
        if self.thresholds is None:
            raise RuntimeError("SKELETON: early-stop 阈值未钉定（PINS）")
        ok = confidence >= self.thresholds[layer]
        if ok:
            self.trigger_events += 1
        return ok


# ============================================================================
# §3 四臂装配（组件组合差异·其余全同）
# ============================================================================


@dataclass
class Arm:
    arm_id: str                    # FA-BASE / FA-A / FA-B / FA-C
    condensed: Optional[CondensedSublayer] = None
    gating: Optional[KernelGating] = None
    table: Optional[TranspositionTable] = None
    early: Optional[EarlyStop] = None
    notes: str = ""


def build_arms() -> dict[str, Arm]:
    """骨架装配（占位实现·执行窗按 PINS 钉定面实装）。"""
    return {
        "FA-BASE": Arm("FA-BASE", condensed=CondensedSublayer(), gating=KernelGating(),
                       notes="冻结基线 v3·凝子层全量含核门控"),
        "FA-A":   Arm("FA-A", gating=KernelGating(),
                      notes="删凝子层只留核门控"),
        "FA-B":   Arm("FA-B", gating=KernelGating(),
                      table=TranspositionTable(use_layer2=False),
                      notes="A＋转置表·L1 归一化哈希（L2 验证器径是否启用沿预注册件）"),
        "FA-C":   Arm("FA-C", gating=KernelGating(),
                      table=TranspositionTable(use_layer2=False), early=EarlyStop(),
                      notes="B＋早停"),
    }


# ============================================================================
# §4 配对跑批骨架（等 token 预算·逐题四臂配对·读数只录 0 自判）
# ============================================================================


def run_paired_question(q: dict[str, Any], arms: dict[str, Arm],
                        backend: ModelBackend, budget_tokens: int) -> dict[str, Any]:
    """单题四臂配对执行骨架。返回逐臂读数（准确率判定/延迟/显存/成本账本）。
    骨架态：raise 即出——执行窗实装·本窗 0 调用。"""
    raise RuntimeError("SKELETON: 执行窗未开·0 点火 0 执行（候 PI 有卡窗排程）")


def run_all(n: int, arms: dict[str, Arm], backend: ModelBackend) -> dict[str, Any]:
    """500 题配对全跑骨架（题序/配对键/分层抽样执行窗按预注册件实装）。"""
    raise RuntimeError("SKELETON: 执行窗未开·0 点火 0 执行（候 PI 有卡窗排程）")


def capture_vram_peak() -> float:
    """显存峰值采样口径执行窗钉定（同硬件环境可比性前提·PINS.hardware_env）。"""
    raise RuntimeError("SKELETON: 采样口径执行窗钉定")


# ============================================================================
# §5 统计面（判点统计工具·跑前钉定口径·此处只落实现位）
# ============================================================================


def mcnemar_exact(b_ok_a_bad: int, a_ok_b_bad: int) -> float:
    """配对二分精确 McNemar（双尾）。A/B 两臂逐题对表用。"""
    from math import comb
    n = b_ok_a_bad + a_ok_b_bad
    if n == 0:
        return 1.0
    k = min(b_ok_a_bad, a_ok_b_bad)
    p = sum(comb(n, i) for i in range(0, k + 1)) / 2 ** n * 2
    return min(1.0, p)


def tost_equivalence(diff_stats: list[float], margin: float) -> dict[str, Any]:
    """等效检验（TOST 思路位·配对差置信区间是否落入 ±margin）。
    margin＝PINS.equiv_margin_delta_A（执行窗钉定）。骨架返回占位结构。"""
    return {"margin": margin, "ci": None, "within": None,
            "note": "SKELETON: 区间估计执行窗实装·未检出差异≠等效（负边界1）"}


def bootstrap_p95(samples: list[float], b: int = 2000, seed: int = 0) -> dict[str, Any]:
    """P95 延迟 bootstrap 区间（kimi c2 候选承录·B 固定跑前钉定）。"""
    if not samples:
        return {"p95": None, "ci": None}
    import random
    rng = random.Random(seed)
    stats_: list[float] = []
    n = len(samples)
    for _ in range(b):
        res = [samples[rng.randrange(n)] for _ in range(n)]
        res.sort()
        stats_.append(res[min(n - 1, int(0.95 * (n - 1) + 0.5))])
    stats_.sort()
    return {"p95": sorted(samples)[min(n - 1, int(0.95 * (n - 1) + 0.5))],
            "ci": [stats_[int(0.025 * b)], stats_[int(0.975 * b) - 1]]}


def speedup_ratio(base_latency: float, arm_latency: float) -> float:
    """加速比（口径＝中位或 P95·执行窗钉定·主比较口径跑前固定）。"""
    if arm_latency <= 0:
        raise ValueError("latency must be positive")
    return base_latency / arm_latency


# ============================================================================
# §6 判点出口位（与预注册件 §判点 一字对齐·判读权全归 PI·本骨架 0 判读）
# ============================================================================

VERDICT_SCHEMA = {
    "P1_FA-B_vs_BASE": {
        "prediction": "加速比 ≥2×（PINS.speedup_threshold_B·fable 提议候选阈值·高风险预注册）"
                      " 且准确率非劣（≥ −δ_B·PINS.noninferior_margin_delta_B）",
        "falsified_if": "加速不足 2× 或 准确率越非劣界 或 误合并率越界",
    },
    "P2_FA-A_vs_BASE": {
        "prediction": "无实际意义差异（等效界 TOST·δ_A 钉定；未过等效检验只能写「未检出差异」）",
        "falsified_if": "配对区间不支持等效；A 显著更好 ⇒ 功劳在核门控·与物理无关"
                        "（fable §七原文语义承录·0 判读）",
    },
    "P3_FA-C_vs_FA-B": {
        "prediction": "C−B 增量来自早停且质量—成本折中满足 guardrail",
        "falsified_if": "仅改变输出长度而总成本不降或质量越 guardrail（不称独立收益）",
    },
}


def main() -> None:
    ap = argparse.ArgumentParser(description="SKELETON·最小可证伪四臂对照（0 点火 0 执行）")
    ap.add_argument("--dry-inspect", action="store_true",
                    help="仅打印钉定面与臂装配检查（不动模型·不产读数）")
    args = ap.parse_args()
    if args.dry_inspect:
        print(json.dumps({"PINS": PINS,
                          "arms": {k: {"notes": v.notes,
                                       "components": [c is not None for c in
                                                      (v.condensed, v.gating, v.table, v.early)]}
                                  for k, v in build_arms().items()},
                          "verdict_schema": VERDICT_SCHEMA},
                         ensure_ascii=False, indent=1))
        return
    raise RuntimeError("SKELETON: 执行窗未开·0 点火 0 执行（候 PI 有卡窗排程·0 自排 0 自启）")


if __name__ == "__main__":
    main()
