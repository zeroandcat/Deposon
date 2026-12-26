# -*- coding: utf-8 -*-
"""mvp152_helpers_r1 —— habit-cell-deposon 迭代 r1 辅助层（爱丽丝·队428·2026-12-25·候选态 0 自宣生效）

令源：PI 2026-12-25 08:05:09 帧第三句（verbatim 见 K1·0 释义〔A.47〕）
底本（只读 0 覆盖）：repos/Deposon/habit-cell-deposon/mvpv1/run_mvp152_fix195.py（队195 件·混合式·13 顶层函数）
改向：底本辅助层 12 顶层函数 → 3 个类承载（static 方法·0 实例态）；方法体逐句沿用底本（0 语义改动〔A.27〕）。
未竟：底本 main() 单体（≈630 行）0 触＝下轮续；本件不是底本的替代运行器，0 入包 0 入主干。
等价核：equiv_r1.py（CPU tiny·逐位）。
Big-O 标注见各方法 docstring（V=词表维·n=样本数·B=批·T=序列长·k=梯度个数·d_k=第 k 个梯度维）。
"""
import hashlib  # noqa: F401  (与底本导入面同形·保留以便逐句沿用)
import json
import math
import os
import time  # noqa: F401
from datetime import datetime

import torch
import torch.nn.functional as F


class IoKit:
    """文件/JSON/时间/报错工具（append-only 写面语义沿底本·0 回滚）。"""

    @staticmethod
    def fail(msg):
        raise RuntimeError(f"[fail-loud] {msg}")

    @staticmethod
    def now_iso():
        return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

    @staticmethod
    def sha256_file(p):
        """O(bytes)：1 MiB 分块读·流式·内存 O(1 MiB)。"""
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for c in iter(lambda: f.read(1 << 20), b""):
                h.update(c)
        return h.hexdigest()

    @staticmethod
    def load_json(p):
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def dump(obj, path):
        """O(bytes(obj))：indent=2 缩进序列化·原子性 0 保证（沿底本）。"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
        return path


class ScatterMetrics:
    """散射度量族（末位分布／JS／KL／批交叉熵／前向损失）·底本「散射度量」段逐句沿用。"""

    @staticmethod
    def last_dist(logits):
        """O(V)：末位 softmax。"""
        return F.softmax(logits[0, -1, :].float(), dim=-1)

    @staticmethod
    def js_torch(p, q):
        """O(V)：三次逐元素扫描（m＋两次 kl）·0 优化（候选态·计时见 K1）。"""
        m = 0.5 * (p + q)
        def kl(a, b):
            a = a.clamp_min(1e-12); b = b.clamp_min(1e-12)
            return (a * (a / b).log()).sum()
        return float(0.5 * kl(p, m) + 0.5 * kl(q, m))

    @staticmethod
    def kl_torch(p, q):
        """O(V)。"""
        p = p.clamp_min(1e-12); q = q.clamp_min(1e-12)
        return float((p * (p / q).log()).sum())

    @staticmethod
    def batch_ce(logits, ids):
        """O(B·(T-1)·V)：交叉熵（与 forward_loss 同式·底本两存 0 合并〔A.27 守正〕）。"""
        lm_logits = logits[:, :-1, :]
        labels = ids[:, 1:]
        return F.cross_entropy(lm_logits.reshape(-1, lm_logits.shape[-1]),
                               labels.reshape(-1))

    @staticmethod
    def forward_loss(model, ids):
        """O(model 前向)＋O(B·(T-1)·V)。"""
        out = model(input_ids=ids).logits
        lm_logits = out[:, :-1, :]
        loss = F.cross_entropy(lm_logits.reshape(-1, lm_logits.shape[-1]),
                               ids[:, 1:].reshape(-1))
        return out, loss


class GradStats:
    """梯度统计族·底本「折叠承载面」后置辅助段逐句沿用。"""

    @staticmethod
    def pearson(xs, ys):
        """O(n)·三次扫描（Σx·Σy→Σ平方→Σ叉积）；n<2 或零方差→None（沿底本）。"""
        n = len(xs)
        if n < 2:
            return None
        mx, my = sum(xs) / n, sum(ys) / n
        sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
        sy = math.sqrt(sum((y - my) ** 2 for y in ys))
        if sx == 0 or sy == 0:
            return None
        return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)

    @staticmethod
    def total_grad_norm(grads):
        """O(Σd_k)：异形 grads（carrier[3072]＋step[4]）总范数＝sqrt(Σ‖g‖²)（attempt1 教训修正·fail-loud 沿）。"""
        return float(math.sqrt(sum(float(g.norm()) ** 2 for g in grads))) if grads else 0.0
