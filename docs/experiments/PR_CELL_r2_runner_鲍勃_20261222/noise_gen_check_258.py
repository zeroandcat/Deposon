# -*- coding: utf-8 -*-
"""noise_gen_check_258.py — 队258 训练方差注入直证核·CPU 段（噪声发生器三件·修订件 §五.5 口径·鲍勃·第 361 例）
(i) 40 seed 初值张量 s_init=1+σ·g（[束 2,成员 4]→展平 8 值 fp64）sha16 互异＝40/40；(ii) 逐对相对 L2 距离 ‖Δs‖₂/‖s‖₂ 最小值＞1e-6；(iii) 同 seed 重生成 digest 逐位一致。
附核＝配对两臂同 seed 取同一张量对象（id 相等）／跨 seed 生成器独立（生成器状态 0 共享：逐 seed 新建）。0 模型 0 读数·仅噪声发生器层。
"""
import hashlib, json, os, torch
SIGMA = 1.0e-2; SEEDS2 = [20261222 + k * 1009 for k in range(40)]; cache = {}
def step_noise(seed):
    if seed not in cache: cache[seed] = torch.randn(2, 4, generator=torch.Generator(device="cpu").manual_seed(seed), dtype=torch.float64)
    return cache[seed]
def digest(t): return hashlib.sha256(t.double().numpy().tobytes()).hexdigest()[:16]
S = {sd: 1.0 + SIGMA * step_noise(sd) for sd in SEEDS2}
digs = {sd: digest(S[sd]) for sd in SEEDS2}; T = torch.stack([S[sd].reshape(8) for sd in SEEDS2])
rel = [float((T[i] - T[j]).norm() / T[j].norm()) for i in range(40) for j in range(40) if i != j]
regen = {sd: digest(1.0 + SIGMA * torch.randn(2, 4, generator=torch.Generator(device="cpu").manual_seed(sd), dtype=torch.float64)) == digs[sd] for sd in SEEDS2}
A1 = [id(step_noise(sd)) for sd in SEEDS2]; A8 = [id(step_noise(sd)) for sd in SEEDS2]
res = {"n": len(SEEDS2), "seeds_first_last": [SEEDS2[0], SEEDS2[-1]], "sigma_init": SIGMA, "digest_scope": "s_init=1+σ·g 展平 8 值 fp64 字节 sha256[:16]（噪声发生器层·训练张量终态 digest 见运行器 seed_training_variance.json）",
       "i_digest_distinct": len(set(digs.values())), "i_pass": len(set(digs.values())) == len(SEEDS2),
       "ii_pairwise_min_distance": min(rel), "ii_pairwise_max_distance": max(rel), "ii_gate": 1e-6, "ii_pass": min(rel) > 1e-6,
       "iii_same_seed_regen_bitwise_equal": all(regen.values()), "iii_pass": all(regen.values()),
       "pair_shared_object_A1_A8": all(a == b for a, b in zip(A1, A8)), "init_value_range": [float(T.min()), float(T.max())], "torch": torch.__version__}
res["all_pass"] = bool(res["i_pass"] and res["ii_pass"] and res["iii_pass"])
print(json.dumps(res, ensure_ascii=False, indent=1))
out = os.environ.get("NOISE_CHECK_OUT")
if out: json.dump(dict(res, digests=digs), open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
