#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_tiny_fixture.py — 队260 runner 结构冒烟夹具生成器（非读数·仅结构直证）

用途：在本地 CPU 上为 mig_seg2.py 造一套「结构同形」的最小夹具＝tiny Qwen3 模型＋tiny 分词器＋
  seg1 同 schema 五键的 tiny 续燃起点 ckpt＋冒烟配置 config_seg2_tiny.json（钉定值全部本脚本实算写入）。
纪律：产物一律标 SMOKE_ONLY·不入读数域·不作任何读数解释；迁移码件夹具取自共享仓只读副本
  （habit_tx.py＝在册同指纹 450a3b620062d0ca；habsota_core.py＝仓现版 5630b58c53738944≠机2 在位版
  560ffd5e06dc10e7——本机可读范围 0 命中在位版·冒烟以仓现版代用并在配置如实钉其指纹·生产配置仍钉在位版）。
"""
import hashlib
import json
import os
import shutil
import sys

import torch
from tokenizers import Tokenizer, models, pre_tokenizers
from transformers import PreTrainedTokenizerFast, Qwen3Config, Qwen3ForCausalLM

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)                                   # runner 包根
FX = os.path.join(HERE, "smoke_fixture")
MODEL_DIR = os.path.join(FX, "tiny_model")
CODE_DIR = os.path.join(FX, "code")
CKPT = os.path.join(FX, "ckpt_step_0200.pt")
REPO_ARCH = "/home/z/my-project/repos/Deposon/habiter/architecture"
PREREG_DIR = "/home/z/my-project/experiments/T3-2_seg2_预注册_鲍勃_20261222"
TEXTS = ["the carrier holds a small habit state",
         "a sealed tape records each training step",
         "resume loads the optimizer state as well as the weights"]


def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:16]


def wsum(params):
    h = hashlib.sha256()
    s = 0.0
    for p in params:
        s += float(p.detach().double().sum().item())
    h.update(repr(s).encode())
    return h.hexdigest()[:16]


def main():
    if os.path.isdir(FX):
        shutil.rmtree(FX)
    os.makedirs(MODEL_DIR)
    os.makedirs(CODE_DIR)
    for fn in ("habsota_core.py", "habit_tx.py"):
        shutil.copyfile(os.path.join(REPO_ARCH, fn), os.path.join(CODE_DIR, fn))

    cfg = Qwen3Config(hidden_size=32, intermediate_size=64, num_hidden_layers=2,
                      num_attention_heads=2, num_key_value_heads=2, head_dim=16,
                      vocab_size=512, max_position_embeddings=64, tie_word_embeddings=True)
    model = Qwen3ForCausalLM(cfg)
    model.train()
    tok_raw = Tokenizer(models.WordLevel(vocab={"[UNK]": 0, "[PAD]": 1}, unk_token="[UNK]"))
    tok_raw.pre_tokenizer = pre_tokenizers.Whitespace()
    tok_raw.train_from_iterator([[w for t in TEXTS for w in t.split()]], length=500)
    tok = PreTrainedTokenizerFast(tokenizer_object=tok_raw, pad_token="[PAD]", unk_token="[UNK]")
    tok.save_pretrained(MODEL_DIR)
    model.save_pretrained(MODEL_DIR, safe_serialization=False)

    # —— tiny「seg1 同形」起点：param_subset 同选法→AdamW 走 3 步→五键同 schema 落盘 ——
    names = [n for n, _ in model.named_parameters()]
    layer_ids = sorted({int(n.split(".")[2]) for n in names
                        if n.startswith("model.layers.") and len(n.split(".")) > 3})
    last = set(layer_ids[-2:])
    trainable = []
    for n, p in model.named_parameters():
        ok = (n.startswith("model.layers.") and int(n.split(".")[2]) in last) or n.startswith("model.embed_tokens")
        p.requires_grad_(ok)
        if ok:
            trainable.append(p)
    opt = torch.optim.AdamW(trainable, lr=2e-5)
    torch.manual_seed(260)
    enc = tok(TEXTS, return_tensors="pt", padding=True, truncation=True, max_length=64)
    labels = enc["input_ids"].clone()
    labels[enc["attention_mask"] == 0] = -100
    enc["labels"] = labels
    for _ in range(3):
        opt.zero_grad()
        model(**enc).loss.backward()
        opt.step()
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(),
                "step": 200, "run_id": "RUN-MIGFORMAL1-20261216",
                "carrier_sha": sha16(os.path.join(CODE_DIR, "habsota_core.py"))}, CKPT)
    w = wsum(trainable)

    prereg_name = [f for f in os.listdir(PREREG_DIR) if f.endswith(".md") and f.startswith("预注册_")]
    assert len(prereg_name) == 1, prereg_name
    smoke_cfg = {
        "run_id": "RUN-MIGSEG2-SMOKE-TINY", "mode": "SMOKE_TINY_CPU(非读数·仅结构直证)",
        "prereg": {"name": prereg_name[0],
                   "sha16": sha16(os.path.join(PREREG_DIR, prereg_name[0])),
                   "path_candidates": [os.path.join(PREREG_DIR, prereg_name[0])]},
        "schema": "habsota-tx/1.1",
        "numeric_domain": {"form": "C3", "dtype": "float32", "scaler": "none", "optimizer": "AdamW"},
        "paths": {"code": CODE_DIR, "sealed": FX, "base": MODEL_DIR,
                  "out": os.path.join(HERE, "smoke_tiny_out")},
        "forbidden_out": [], "device": "cpu",
        "code_expect_sha16": {"habsota_core.py": sha16(os.path.join(CODE_DIR, "habsota_core.py")),
                              "habit_tx.py": sha16(os.path.join(CODE_DIR, "habit_tx.py"))},
        "start_step": 200, "steps": 4, "peak_lr": 2e-05, "warmup_steps": 5, "lr_floor_ratio": 0.1,
        "maxlen": 64, "ckpt_every": 2, "ckpt_keep": 2, "ckpt_write": True,
        "disk_gate_bytes": 1073741824,
        "es4": {"nonfinite": True, "grad_consec": 5, "seg_wall_s": 300, "total_wall_s": 600, "disk_gate": True},
        "habit_id": "HAB-migseg2-smoke",
        "param_mode": "subset_proven_form_seg1(同选法)",
        "param_subset": {"train_last_n_layers": 2, "train_embeddings": True, "freeze_rest": True,
                         "note": "SMOKE_ONLY fixture"},
        "texts_fixture": TEXTS,
        "resume": {"ckpt_path": CKPT, "expect_bytes": os.path.getsize(CKPT), "expect_sha16": sha16(CKPT),
                   "expect_step": 200, "expect_run_id": "RUN-MIGFORMAL1-20261216",
                   "expect_carrier_sha": sha16(os.path.join(CODE_DIR, "habsota_core.py")),
                   "expect_wsum_sha16": w},
        "evidence_boundary": "SMOKE_ONLY structure proof; not a reading; 0 value-surface verdict",
    }
    out_cfg = os.path.join(PKG, "config_seg2_tiny.json")
    if os.path.exists(out_cfg):
        os.remove(out_cfg)
    with open(out_cfg, "w", encoding="utf-8") as f:
        json.dump(smoke_cfg, f, ensure_ascii=False, indent=2)
    print("FIXTURE_OK ckpt_bytes=%d ckpt_sha16=%s wsum=%s cfg=%s" % (
        os.path.getsize(CKPT), smoke_cfg["resume"]["expect_sha16"], w, sha16(out_cfg)))


if __name__ == "__main__":
    sys.exit(main())
