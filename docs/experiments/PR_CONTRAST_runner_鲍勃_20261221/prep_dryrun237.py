# -*- coding: utf-8 -*-
"""prep_dryrun237.py — 队237 CPU 干跑备料（沿 prep_dryrun236.py 形制·新目录 dryrun237/·原 dryrun236/ 0 触）
模板＝dryrun/work_contrast208 逐字节副本→dryrun237/work_contrast237（预注册件＝定稿件 ef1fff149024c959 原件副本·0 改）·profiles T1–T12"""
import os, json, shutil, hashlib
D = os.path.dirname(os.path.abspath(__file__)); DR = os.path.join(D, "dryrun237"); W = os.path.join(DR, "work_contrast237")
SHA = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
if os.path.exists(DR): shutil.rmtree(DR)
shutil.copytree(os.path.join(D, "dryrun", "work_contrast208"), W)
PR_MD = "/home/z/my-project/experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md"
shutil.copyfile(PR_MD, os.path.join(W, "prereg", os.path.basename(PR_MD))); assert SHA(PR_MD).startswith("ef1fff149024c959")
tiny = SHA(os.path.join(W, "base_tiny", "model.safetensors"))[:16]
base = {"dryrun": True, "here": "", "prereg_dir": os.path.join(W, "prereg"), "base_dir": os.path.join(W, "base_tiny"), "prestrc": os.path.join(W, "prestrc150"), "m152_dir": os.path.join(W, "m152"),
        "tokenizer_stub": os.path.join(W, "dryrun_tok_stub.py"), "device": "cpu", "n_seeds": 2, "S": 3, "temps": [0.3, 0.7, 1.0], "n_samp": 3, "top_k": 2, "chunk_tok": 16, "max_new_tokens": 4,
        "n_probes": 6, "lin_shape": [64, 128], "wall_cap_s": 900, "hard_deadline_s": 900, "require_watchdog_verify": False,
        "dryrun_prereg": os.path.join(D, "干跑预登记_PRCONTRAST237_干跑_20261221.md"), "expected_pins": {"prereg_md": "ef1fff149024c959", "model.safetensors": tiny}}
TAU_F = "/home/z/my-project/experiments/PR_CELL正式环读数_鲍勃_20261220_r2/readings/numerics_tau.json"; assert SHA(TAU_F).startswith("de638b4f09875b87")
tests = {"T1": {}, "T2": {"wall_cap_s": 1, "hard_deadline_s": 1}, "T3": {"expected_pins": dict(base["expected_pins"], prereg_md="0" * 16)},
         "T4": {}, "T5": {}, "T6": {"tau_num_file": TAU_F, "tau_num_file_sha16": "de638b4f09875b87"}, "T7": {"tau_num_file": TAU_F, "tau_num_file_sha16": "0" * 16},
         "T8": {}, "T10": {}, "T11": {}, "T12": {}}
for n, upd in tests.items():
    p = dict(base); p.update(upd); p["here"] = os.path.join(DR, "here_" + n); json.dump(p, open(os.path.join(DR, n + ".profile.json"), "w"), ensure_ascii=False, indent=1)
print("template", W, "tiny", tiny, "profiles", list(tests))
