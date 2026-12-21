# -*- coding: utf-8 -*-
"""prep_dryrun208.py — 队208 CPU 干跑备料（鲍勃·0 GPU 0 开机 0 触真实权重·队175 prep_dryrun175.py 形制沿）
产出 dryrun/work_contrast208/：tiny 随机 Qwen3＋依赖件逐字节副本＋桩分词器副本＋干跑 profile（T1–T6）"""
import os, json, shutil, hashlib
D = os.path.dirname(os.path.abspath(__file__)); DR = os.path.join(D, "dryrun"); W = os.path.join(DR, "work_contrast208")
SHA = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
SRC = "/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/win_fix175_20261220"   # 本席私区·队175 干跑依赖件副本（指纹逐件核）
PR = "/home/z/my-project/experiments/PR_CELL正式环读数_鲍勃_20261220_r2/prereg"
for sub in ("prereg", "prestrc150", "m152/prereg", "base_tiny"): os.makedirs(os.path.join(W, sub), exist_ok=True)
for src, dst, want in ((SRC + "/dryrun/work_cell175/prestrc150/cell_alpha.py", "prestrc150/cell_alpha.py", "a567c77d8eea50ec"),
                       (SRC + "/dryrun/work_cell175/prestrc150/es_cell.py", "prestrc150/es_cell.py", "82f4fa78ea567fea"),
                       (SRC + "/dryrun/work_cell175/m152/run_mvp152.py", "m152/run_mvp152.py", "dbb6e99bdc0b155c"),
                       (PR + "/data_split.json", "prereg/data_split.json", "dde1a8bf28a949cc"), (PR + "/nl_probes.json", "prereg/nl_probes.json", "57dcbbae9c5889fb"),
                       (PR + "/prompt_lines.json", "prereg/prompt_lines.json", "d67f11cf62235c5e"),
                       ("/home/z/my-project/experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_草稿_20261220.md", "prereg/预注册_PR_CONTRAST_ARM_草稿_20261220.md", "5434859c161d98ac"),
                       (SRC + "/dryrun_tok_stub.py", "dryrun_tok_stub.py", None)):
    shutil.copyfile(src, os.path.join(W, dst)); s = SHA(os.path.join(W, dst)); assert (want is None) or s.startswith(want), (dst, s); print("copy", dst, s[:16])
import torch
from transformers import Qwen3Config, Qwen3ForCausalLM
cfg = Qwen3Config(vocab_size=320, hidden_size=64, intermediate_size=128, num_hidden_layers=2, num_attention_heads=4, num_key_value_heads=2, head_dim=16, max_position_embeddings=512)
torch.manual_seed(0); m = Qwen3ForCausalLM(cfg).eval(); bd = os.path.join(W, "base_tiny"); m.save_pretrained(bd); del m
tiny = SHA(os.path.join(bd, "model.safetensors"))[:16]; print("tiny model.safetensors", tiny)
base = {"dryrun": True, "here": "", "prereg_dir": os.path.join(W, "prereg"), "base_dir": bd, "prestrc": os.path.join(W, "prestrc150"), "m152_dir": os.path.join(W, "m152"),
        "tokenizer_stub": os.path.join(W, "dryrun_tok_stub.py"), "device": "cpu", "n_seeds": 2, "S": 3, "temps": [0.3, 1.0], "n_samp": 3, "top_k": 2, "chunk_tok": 16, "max_new_tokens": 4,
        "n_probes": 6, "lin_shape": [64, 128], "wall_cap_s": 900, "hard_deadline_s": 900, "require_watchdog_verify": False,
        "dryrun_prereg": os.path.join(D, "干跑预登记_PRCONTRAST208_干跑_20261221.md"), "expected_pins": {"prereg_md": "5434859c161d98ac", "model.safetensors": tiny}}
tests = {"T1": {}, "T2": {"tau_num": 1e-3, "tau_num_src": "干跑测试值（仅验证四条件机械求值·非读数·非门限）"}, "T3": {"expected_pins": dict(base["expected_pins"], prereg_md="0" * 16)},
         "T5": {}, "T6": {}, "T6b": {}}
for n, upd in tests.items():
    p = dict(base); p.update(upd); p["here"] = os.path.join(DR, "here_" + n); json.dump(p, open(os.path.join(DR, n + ".profile.json"), "w"), ensure_ascii=False, indent=1)
print("profiles", list(tests))
