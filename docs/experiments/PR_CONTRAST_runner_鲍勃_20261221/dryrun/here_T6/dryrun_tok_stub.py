# -*- coding: utf-8 -*-
"""dryrun_tok_stub.py — 队175 CPU 干跑桩分词器（仅干跑 profile 加载·生产路径 0 触）
确定性词哈希分词：id = 2 + fnv1a(word) % 300·特殊位 0=<pad> 1=<eos>；接口＝runner 所用最小子集。"""
import torch

class _Enc:
    def __init__(self, ids): self.input_ids = torch.tensor([ids], dtype=torch.long)

class StubTokenizer:
    pad_token = "<pad>"; pad_token_id = 0; eos_token = "<eos>"; eos_token_id = 1
    def _ids(self, s):
        out = []
        for w in s.encode("utf-8").decode("utf-8").split():
            h = 2166136261
            for b in w.encode("utf-8"): h = ((h ^ b) * 16777619) & 0xFFFFFFFF
            out.append(2 + h % 300)
        return out or [1]
    def __call__(self, s, truncation=True, max_length=None, return_tensors=None):
        ids = self._ids(s)
        if truncation and max_length: ids = ids[:max_length]
        return _Enc(ids)
    def decode(self, ids, skip_special_tokens=True):
        return "".join(chr(0x4E00 + int(i) % 2000) for i in ids)
