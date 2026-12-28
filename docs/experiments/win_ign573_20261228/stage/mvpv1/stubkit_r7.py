# -*- coding: utf-8 -*-
# [队496 入包适配·爱丽丝·2026-12-28] 自 experiments/habit_cell迭代_r7修订_爱丽丝_20261227/ 同名件派生·改动＝行内 [队496 入包适配] 标注处（逐条见队496 入包差异落点表）
"""stubkit_r7 —— 队542 r7 修订候选 stub 工具箱（自 stubkit_r6.py 派生·功能 0 改·仅件头注〔队525 派生形制沿〕）（equiv_r7.py 与 tests/ 共用·纯 CPU·非读数面·0 凭据）
内容＝tiny LM/tokenizer stub＋stub 预注册件＋模块装载＋运行根装配＋fault 注入位＋阶段调用计数器
（本地脚本自建类名避开标准库同名）
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
import types

import torch
import torch.nn as nn

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, os.pardir))   # [队496 入包适配] 包布局＝mvpv1/ 上溯 1 级＝包根（候选域形＝上溯 2 级至项目根）
PKG = ROOT                                                      # [队496 入包适配] 包根即底座包（候选域形＝ROOT/repos/Deposon/habit-cell-deposon）

VS, D_IN, D_OUT, L_N = 97, 8, 16, 2


class TokStub:
    def __call__(self, t, truncation=True, max_length=64, return_tensors=None):
        ids = [(7 + 131 * ord(c)) % (VS - 1) + 1 for c in t][:max_length]
        return types.SimpleNamespace(input_ids=torch.tensor([ids]))

    def __len__(self):
        return VS


class OutStub:
    def __init__(self, logits):
        self.logits = logits


class LayerStub(nn.Module):
    def __init__(self, d_in, d_out):
        super().__init__()
        self.mlp = nn.Module()
        self.mlp.down_proj = nn.Linear(d_in, d_out)


class LMStub(nn.Module):
    """tiny LM stub·seq_len_gt→NaN 开关＝fresh/train 非有限 fault 注入位（0 读数面）。"""
    n_fwd = 0
    nan_after_seq = None
    last = None

    def __init__(self):
        super().__init__()
        LMStub.last = self
        self.config = types.SimpleNamespace(num_hidden_layers=L_N)
        self.emb = nn.Embedding(VS, D_IN)
        self.proj = nn.Parameter(torch.randn(D_OUT, VS) * 0.3)
        self.model = nn.Module()
        self.model.layers = nn.ModuleList([LayerStub(D_IN, D_OUT)] + [LayerStub(D_OUT, D_OUT) for _ in range(L_N - 1)])

    def forward(self, input_ids=None):
        LMStub.n_fwd += 1
        h = self.emb(input_ids)
        for layer in self.model.layers:
            h = 0.1 * layer.mlp.down_proj(h)
        out = OutStub(h @ self.proj)
        if LMStub.nan_after_seq is not None and input_ids.shape[1] > LMStub.nan_after_seq:
            out.logits = out.logits * float("nan")
        return out


def install_patch():
    """stub transformers 注入 sys.modules（须在候选模块 setup 前就位）。"""
    fake_tf = types.ModuleType("transformers")
    fake_tf.AutoTokenizer = types.SimpleNamespace(from_pretrained=lambda d, local_files_only=True: TokStub())
    fake_tf.AutoModelForCausalLM = types.SimpleNamespace(
        from_pretrained=lambda d, torch_dtype=None, local_files_only=True: LMStub())
    sys.modules["transformers"] = fake_tf


PREREG = {
    "prereg_id": "PR_CELL_1_equiv435_stub", "note": "等价核专用 stub 预注册件·非读数面",
    "frozen_values": {"seed": 435, "steps_per_grid": 3, "lr": 0.1, "optimizer": "SGD",
                      "perturb_eps": 0.05, "perturb_seeds_x3": [1, 2, 3],
                      "wall_cap_min": 6000, "disk_cap_mb": 500, "domain": "stub"},
    "cell_structure": {"membrane_keys_whitelist": [
        "habit_cell_carrier_1", "habit_cell_carrier_2", "habit_cell_carrier_3",
        "habit_cell_step_1", "habit_cell_step_2"]},
    "pressure_governor": {"theta_rule": "stub", "window_T": 1},
    "metrics": {"coupling_init_rule": "stub"},
    "data": {"train_text": ["细胞 α 折叠承载", "伪自然 habit cell 逐位"], "eval_anchor_index": 0, "seq_trunc": 12,
             "eval_set_x8": [f"评估句 {i} 号·习惯⟨{i}⟩" for i in range(8)]},
}


def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def clean_env():
    """清 MVP152_* env（令缺省径可达）·PRESTRC/DEVICE/WORKDIR 除外（另设）。"""
    for k in list(os.environ):
        if k.startswith("MVP152_") and k not in ("MVP152_PRESTRC", "MVP152_DEVICE", "MVP152_WORKDIR"):
            del os.environ[k]
    os.environ["MVP152_PRESTRC"] = os.path.join(PKG, "prestrc150")
    os.environ["MVP152_DEVICE"] = "cpu"
    sys.modules.pop("cell_alpha", None)
    sys.modules.pop("es_cell", None)


def load_mod(name, path):
    clean_env()
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def write_base(root, drop=()):
    base = os.path.join(root, "base")
    os.makedirs(base)
    open(os.path.join(base, "model.safetensors"), "wb").write(bytes(range(256)) * 12 + b"stub435")  # 确定性字节
    for f in ("config.json", "tokenizer.json"):
        open(os.path.join(base, f), "w").write('{"stub": true}')
    for f in drop:
        os.remove(os.path.join(base, f))
    return base


def prep(mod, root, set_out=True, prereg=None):
    """运行根装配（prereg/base/指纹钉定/四输出位）·set_out=False＝保留模块缺省径（r3 每运行独立子目录核用）。"""
    base = write_base(root)
    pp = os.path.join(root, "prereg.json")
    json.dump(prereg or PREREG, open(pp, "w"), ensure_ascii=False)
    mod.PREREG_PATH = pp
    mod.PREREG_SHA16_PIN = sha16(pp)
    mod.BASE_DIR = base
    mod.BASE_SHA16_PIN = sha16(os.path.join(base, "model.safetensors"))
    if set_out:
        for n in ("OUT", "PT_DIR", "A55_LATEST", "A55_BEST"):
            setattr(mod, n, os.path.join(root, n.lower()))
    mod.START_TS = time.time()
    mod.DEVICE = os.environ["MVP152_DEVICE"]        # fault 注入残留复位（cuda-unavailable/device-invalid）
    torch.manual_seed(435)
    LMStub.n_fwd = 0
    LMStub.nan_after_seq = None


def tree(root, sub_roots=("out", "pt_dir", "a55_latest", "a55_best")):
    """产物面快照＝相对文件集＋目录集＋每 JSONL 行数（时间戳字节 0 入比）。"""
    files, dirs, lines = set(), set(), {}
    for s in sub_roots:
        top = os.path.join(root, s)
        for r, ds, fs in os.walk(top):
            rel = os.path.relpath(r, root)
            dirs.add(rel)
            for fn in fs:
                files.add(os.path.join(rel, fn))
                if fn.endswith(".jsonl"):
                    p = os.path.join(r, fn)
                    lines[os.path.join(rel, fn)] = sum(1 for x in open(p, encoding="utf-8") if x.strip())
    return files, dirs, lines


def to_g2(mod):
    """装配至 g2 毕（j1/g3 前置态）→ (ctx, arms, probes, audit)。"""
    ctx = mod.RunContext()
    ctx.setup()
    arms, probes, audit = mod.GridArms(ctx), mod.ContrastProbes(ctx), mod.AuditStage(ctx)
    arms.g1()
    arms.g2()
    return ctx, arms, probes, audit
