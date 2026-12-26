#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# n4_llm_adapter.py — N-4 运行器 LLM 腿（队373·候选态·未生效）
# 形制承 nl214_phantom2.py LLM 类（cc640d66a4a12763·只读参照）：Qwen3-0.6B 在位档·bf16·贪心解码（do_sample=False）·max_new=16
# ⚠ 本腿在有卡窗前未经任何实机行使（本地无模型档·0 下载）＝须随执行书「段 0 前 1 跑冒烟」首证后方可入读数域。
# ⚠ 系统提示段：幻肢修订 2 on 臂用 phantom_limb.en.txt＋brief_text；本腿默认通用系统提示（0 幻肢信念块）
#   ——信念块是否随 D-08 设计入系统提示＝未钉位（呈主控）·钉定后在本件加 --belief 开关·0 预设。
import os, time


class LLM(object):
    def __init__(self, model_dir, max_new=16):
        import torch
        from transformers import AutoTokenizer, AutoModelForCausalLM
        if not model_dir or not os.path.isdir(model_dir):
            raise RuntimeError("VALUE_MISSING model dir")
        self.torch = torch
        torch.set_num_threads(1)
        self.max_new = max_new
        self.tok = AutoTokenizer.from_pretrained(model_dir)
        t0 = time.time()
        self.model = AutoModelForCausalLM.from_pretrained(model_dir, torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
        self.model.eval()
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA_UNAVAILABLE")
        self.model.to("cuda")
        self.load_s = round(time.time() - t0, 3)

    def ask(self, ctx_lines, target):
        user = ("Habit notes (read-only rendering):\n%s\n\nQuestion: what number is recorded for key \"%s\"? "
                "Answer with the number only.") % ("\n".join(ctx_lines) if ctx_lines else "(empty)", target)
        msgs = [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": user}]
        ids = self.tok.apply_chat_template(msgs, add_generation_prompt=True, enable_thinking=False,
                                           return_dict=False, return_tensors="pt")
        if not hasattr(ids, "shape"):
            ids = ids["input_ids"]
        ids = ids.to("cuda")
        t0 = time.time()
        with self.torch.no_grad():
            out = self.model.generate(ids, max_new_tokens=self.max_new, do_sample=False, num_beams=1,
                                      pad_token_id=self.tok.eos_token_id)
        txt = self.tok.decode(out[0, ids.shape[1]:], skip_special_tokens=True)
        return {"text": txt, "gen_s": round(time.time() - t0, 3), "n_ctx_tokens": int(ids.shape[1])}
