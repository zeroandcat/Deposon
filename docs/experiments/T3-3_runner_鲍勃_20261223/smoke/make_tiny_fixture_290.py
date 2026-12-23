#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_tiny_fixture_290.py — 队290 T3-3 runner 结构冒烟夹具生成器（非读数·仅结构直证）

用途：本地 CPU 上为 mig_seg3.py 造一套「结构同形」最小夹具＝tiny Qwen3＋tiny 分词器＋三句固定文本＋
  seg2 同 schema 五键的 tiny 续燃起点 ckpt_step_0400.pt（step=400／run_id=RUN-MIGSEG2-20261222）＋冒烟配置。
纪律：产物一律标 SMOKE_ONLY·不入读数域·不作任何读数解释；钉定值全部本脚本实算写入（0 预填）；
  迁移码件夹具取共享仓只读副本（habit_tx.py＝在册同指纹 450a3b620062d0ca；habsota_core.py 仓现版
  5630b58c53738944≠机2 在位版 560ffd5e06dc10e7——本机可读范围 0 命中在位版·冒烟代用并如实钉其指纹·生产配置仍钉在位版）。
"""
import hashlib
import json
import os
import shutil
import sys
import time

import torch
from tokenizers import Tokenizer, models, pre_tokenizers
from transformers import PreTrainedTokenizerFast, Qwen3Config, Qwen3ForCausalLM

PKG = "/home/z/my-project/experiments/T3-3_runner_鲍勃_20261223"
FX = "/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/win_t3pkg290_20261223/smoke_fixture_290"
MODEL_DIR = os.path.join(FX, "tiny_model")
CODE_DIR = os.path.join(FX, "code")
CKPT = os.path.join(FX, "ckpt_step_0400.pt")
REPO_ARCH = "/home/z/my-project/repos/Deposon/habiter/architecture"
PREREG = "/home/z/my-project/experiments/T3-3_扩步_预注册_鲍勃_20261223/预注册_T3-3_扩步续燃_队283_20261223.md"
PREREG_NAME = "预注册_T3-3_扩步续燃_队283_20261223.md"
PREREG_SHA16 = "c0d717e95b93642d"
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
    assert sha16(PREREG) == PREREG_SHA16, sha16(PREREG)
    if os.path.isdir(FX):
        shutil.rmtree(FX)
    os.makedirs(MODEL_DIR)
    os.makedirs(CODE_DIR)
    for fn in ("habsota_core.py", "habit_tx.py"):
        shutil.copyfile(os.path.join(REPO_ARCH, fn), os.path.join(CODE_DIR, fn))
    csha = sha16(os.path.join(CODE_DIR, "habsota_core.py"))

    torch.manual_seed(290)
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

    # —— tiny「seg2 终态同形」起点：param_subset 同选法→AdamW 走 3 步→五键同 schema（step=400·run_id=RUN-MIGSEG2）——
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
    enc = tok(TEXTS, return_tensors="pt", padding=True, truncation=True, max_length=64)
    labels = enc["input_ids"].clone()
    labels[enc["attention_mask"] == 0] = -100
    enc["labels"] = labels
    for _ in range(3):
        opt.zero_grad()
        model(**enc).loss.backward()
        opt.step()
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(),
                "step": 400, "run_id": "RUN-MIGSEG2-20261222", "carrier_sha": csha}, CKPT)
    w = wsum(trainable)

    base = {
        "run_id": "RUN-MIGSEG3-SMOKE-TINY", "mode": "SMOKE_TINY_CPU(非读数·仅结构直证)",
        "prereg": {"name": PREREG_NAME, "sha16": PREREG_SHA16, "path_candidates": [PREREG]},
        "schema": "habsota-tx/1.1",
        "numeric_domain": {"form": "C3", "dtype": "float32", "scaler": "none", "optimizer": "AdamW"},
        "paths": {"code": CODE_DIR, "sealed": FX, "base": MODEL_DIR,
                  "out": os.path.join(PKG, "smoke", "smoke_tiny_out")},
        "forbidden_out": [], "device": "cpu",
        "code_expect_sha16": {"habsota_core.py": csha, "habit_tx.py": sha16(os.path.join(CODE_DIR, "habit_tx.py"))},
        "start_step": 400, "steps": 4, "peak_lr": 2e-05, "warmup_steps": 5, "lr_floor_ratio": 0.1,
        "maxlen": 64, "ckpt_every": 4, "ckpt_keep": 1, "ckpt_write": True,
        "disk_gate_bytes": 1073741824,
        "es4": {"nonfinite": True, "grad_consec": 5, "seg_wall_s": 600, "total_wall_s": 1200, "disk_gate": True},
        "headroom": {"item_est_upper_s": 1200, "open_window_cap_s": 7200,
                     "hard_deadline_epoch": None,
                     "hard_deadline_epoch_override": time.time() + 7200},
        "habit_id": "HAB-migseg3-smoke",
        "param_mode": "subset_proven_form_seg1(同选法)",
        "param_subset": {"train_last_n_layers": 2, "train_embeddings": True, "freeze_rest": True,
                         "note": "SMOKE_ONLY fixture"},
        "texts_fixture": TEXTS,
        "seg2_loss_last_reference": 0.008358,
        "resume": {"ckpt_path": CKPT, "expect_bytes": os.path.getsize(CKPT), "expect_sha16": sha16(CKPT),
                   "expect_step": 400, "expect_run_id": "RUN-MIGSEG2-20261222",
                   "expect_carrier_sha": csha, "expect_wsum_sha16": w},
        "evidence_boundary": "SMOKE_ONLY structure proof; not a reading; 0 value-surface verdict",
        "smoke_note": "冒烟盘门 1 GiB（SMOKE_ONLY·生产 20 GiB）·余量门 epoch 覆写（SMOKE_ONLY）·E4 帽值与生产同值 600/1,200 s",
    }
    out_cfg = os.path.join(PKG, "config_seg3_tiny.json")
    with open(out_cfg, "w", encoding="utf-8") as f:
        json.dump(base, f, ensure_ascii=False, indent=2)
    print("FIXTURE_OK ckpt_bytes=%d ckpt_sha16=%s wsum=%s code=%s cfg=%s" % (
        os.path.getsize(CKPT), base["resume"]["expect_sha16"], w, csha, sha16(out_cfg)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
