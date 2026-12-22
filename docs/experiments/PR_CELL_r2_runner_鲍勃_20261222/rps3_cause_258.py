# -*- coding: utf-8 -*-
"""rps3_cause_258.py — 队258 R-PS3 成因核（案头 CPU 段·鲍勃·第 361 例）
对象＝队225 §六③：第 1 轮 A7 可加孪生 D（torch fp64 D_linear vs numpy fp64 孪生）逐 seed 相对差 min 3.56e-08／median 1.37e-05／max 1.55e-04·19/20 >1e-6。
本件 0 改第 1 轮读数域·0 复算第 1 轮真值（真模型状态/底座本地不在位·0 下载）：
 (a) 现象回捞＝numerics_tau_per_seed.json 原样值表；
 (b) 成因①机制复现（proxy）＝numpy 孪生 joint 项因子 `1+EPS*un` 以 float32 舍入（原码 un=u.numpy()＝fp32）→用第 1 轮 20 个真实 u 向量＋proxy Wt/x 复现相对差量级；
 (c) 成因分解（CPU tiny 干跑在档训练态 a55/c164_latest_pt.pt）＝torch／numpy(fp64)／numpy(fp32 因子·原 bug 形)／longdouble 参考／稳定 JS（log1p）／fsum 归约·逐项相对差；
 (d) 尺度注＝相对差判据随 |D| 变化（JS 的 log(p/m) 比值舍入绝对误差 ~p·eps／项·D 极小时相对差放大）。
输出＝rps3_cause_result.json（登记面·定谳归主控〔A.45〕）。
"""
import json, math, os, sys, hashlib, importlib.util
import numpy as np, torch, torch.nn.functional as F
PKG = os.path.dirname(os.path.abspath(__file__)); HERE = os.path.join(PKG, "dryrun_非读数", "here_r2_258")
R1 = "/home/z/my-project/experiments/补实验读数_机2_鲍勃_20261221/n20_fire212/readings/numerics_tau_per_seed.json"
FIX = "/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/win_fix175_20261220/dryrun/work_cell175"
EPS = 1e-2
out = {"design": __doc__, "r1_source_sha16": hashlib.sha256(open(R1, "rb").read()).hexdigest()[:16]}
# ---------- (a) 现象 ----------
r1 = json.load(open(R1, encoding="utf-8"))["per_seed"]
rel1 = [abs(r["A7_D_twin_torch_fp64"] - r["A7_D_twin_numpy_fp64"]) / max(abs(r["A7_D_twin_torch_fp64"]), 1e-300) for r in r1]
out["a_phenomenon"] = {"n": len(rel1), "rel_diff_min": min(rel1), "rel_diff_median": float(np.median(rel1)), "rel_diff_max": max(rel1), "n_gt_1e-6": int(sum(x > 1e-6 for x in rel1)),
                       "abs_D_torch_range": [min(abs(r["A7_D_twin_torch_fp64"]) for r in r1), max(abs(r["A7_D_twin_torch_fp64"]) for r in r1)]}
# ---------- (b) 成因①机制复现（proxy Wt/x·真实 u 向量）----------
def uvec(seed): return torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(seed + 7))
def js_np(p, q, stable=False):
    m = 0.5 * (p + q)
    if stable:
        return 0.5 * np.sum(p * np.log1p((p - m) / m)) + 0.5 * np.sum(q * np.log1p((q - m) / m))
    return 0.5 * np.sum(p * np.log(p / m)) + 0.5 * np.sum(q * np.log(q / m))
def sm(z): e = np.exp(z - z.max()); return e / e.sum()
def D_np(Wt, x, un, stable=False):
    o0 = sm(Wt @ x); r = [sm((Wt * (1 + EPS * un)[:, None]) @ x)] + [sm((Wt * (1 + EPS * np.eye(8)[i] * un[i])[:, None]) @ x) for i in range(8)]
    rr = [js_np(z, o0, stable) for z in r]; return float(rr[0] - sum(rr[1:]))
g = torch.Generator().manual_seed(258)
Wp = (torch.rand(8, 3072, generator=g, dtype=torch.float64) - 0.5) * 0.05; xp = torch.randn(3072, generator=g, dtype=torch.float64) / math.sqrt(3072)
# 尺度校准：调 x 使 proxy D 落在第 1 轮 |D| 量级（1e-6..1e-4）
for scale in (1.0, 3.0, 10.0, 30.0, 100.0):
    Dp = D_np(Wp.numpy(), (xp * scale).numpy(), uvec(20261219).double().numpy())
    if abs(Dp) > 3e-5: break
prox = []
for r in r1:
    u = uvec(r["seed"]); un64 = u.double().numpy(); un32 = u.numpy()   # 原码形＝fp32
    d64 = D_np(Wp.numpy(), (xp * scale).numpy(), un64); d32 = D_np(Wp.numpy(), (xp * scale).numpy(), un32)
    prox.append({"seed": r["seed"], "D_factor_fp64": d64, "D_factor_fp32_original_form": d32, "rel_diff_fp32_vs_fp64_factor": abs(d32 - d64) / max(abs(d64), 1e-300), "r1_observed_rel_diff": abs(r["A7_D_twin_torch_fp64"] - r["A7_D_twin_numpy_fp64"]) / abs(r["A7_D_twin_torch_fp64"])})
pr = [p["rel_diff_fp32_vs_fp64_factor"] for p in prox]
out["b_cause1_fp32_factor_proxy"] = {"proxy_scale_x": scale, "proxy_abs_D_range": [min(abs(p["D_factor_fp64"]) for p in prox), max(abs(p["D_factor_fp64"]) for p in prox)],
    "rel_diff_fp32_factor_min_median_max": [min(pr), float(np.median(pr)), max(pr)], "n_gt_1e-6": int(sum(x > 1e-6 for x in pr)),
    "mechanism": "un=u.numpy() 为 float32→(1+EPS*un) 在 float32 舍入：因子绝对误差≤6e-8（1 附近 ulp 1.19e-7 之半）→u 相对误差≤6e-6→D（ε²·φ(u)）相对误差同阶放大；单成员项 (1+EPS*eye*un[i]) 经 float64 数组运算为 fp64→joint 与 single 项因子精度不一致",
    "note": "proxy Wt/x＝随机·非第 1 轮状态→仅复现量级与机制·非第 1 轮值复算", "per_seed": prox}
# ---------- (c) 成因分解（CPU tiny 干跑在档训练态）----------
spec = importlib.util.spec_from_file_location("tokstub", "/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/win_fix175_20261220/dryrun_tok_stub.py"); tok = importlib.util.module_from_spec(spec); spec.loader.exec_module(tok); tok = tok.StubTokenizer()
from transformers import AutoModelForCausalLM
BASE = os.path.join(FIX, "base_tiny"); torch.manual_seed(0)
m = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.float32, local_files_only=True).eval(); m64 = m.double()
NL = m.config.num_hidden_layers; lin = dict(m64.named_modules())["model.layers.%d.mlp.down_proj" % (NL - 1)]; lay = m64.model.layers[NL - 1]; norm64 = m64.model.norm; lmw = m64.get_output_embeddings().weight.detach()
text = json.load(open(os.path.join(FIX, "m152/prereg/PR_CELL_1_prereg_m152.json"), encoding="utf-8"))["data"]["eval_set_x8"][0]
ids = tok(text, truncation=True, max_length=64, return_tensors="pt").input_ids; cap = {}
h1 = lin.register_forward_hook(lambda mo, i, o: cap.__setitem__("x", i[0].detach()[0])); h2 = lay.register_forward_hook(lambda mo, i, o: cap.__setitem__("h", (o[0] if isinstance(o, tuple) else o).detach()[0]))
with torch.no_grad(): m64(input_ids=ids)
h1.remove(); h2.remove(); x = cap["x"][-1].clone()
pt = torch.load(os.path.join(HERE, "a55", "c164_latest_pt.pt"), map_location="cpu", weights_only=False)
S_ = {"1": pt["S1"].double(), "2": pt["S2"].double()}; C_ = {"1": pt["C1"].double(), "2": pt["C2"].double()}
assign = [("1", i % 4) if i < 4 else ("2", i % 4) for i in range(8)]
def Wtop_of(S_, C_, a): return torch.stack([S_[a[i][0]][a[i][1]] * C_[a[i][0]] for i in range(8)])
def perturbed(S_, C_, a, u):
    Ws = []
    for k in (None, *range(8)):
        Sk = {kk: v.clone() for kk, v in S_.items()}
        for i in range(8):
            if k is None or k == i: Sk[a[i][0]][a[i][1]] = Sk[a[i][0]][a[i][1]] * (1 + EPS * float(u[i]))
        Ws.append(Wtop_of(Sk, C_, a))
    return torch.stack(Ws)
def js_t(p, q):
    p = p.clamp_min(1e-300); q = q.clamp_min(1e-300); mm = 0.5 * (p + q); kl = lambda a, b: (a * (a / b).log()).sum(-1); return 0.5 * kl(p, mm) + 0.5 * kl(q, mm)
def D_torch(S_, C_, a, u, x):
    Ws = perturbed(S_, C_, a, u); o = F.softmax((Ws @ x).double(), -1); ob = F.softmax((Wtop_of(S_, C_, a) @ x).double(), -1); r = js_t(o, ob); return float(r[0] - r[1:].sum())
def D_ld(S_, C_, a, u, x, stable=False):
    Wt = Wtop_of(S_, C_, a).numpy().astype(np.longdouble); xx = x.numpy().astype(np.longdouble); un = u.double().numpy().astype(np.longdouble)
    def _sm(z): e = np.exp(z - z.max()); return e / e.sum()
    o0 = _sm(Wt @ xx); r = [_sm((Wt * (1 + EPS * un)[:, None]) @ xx)] + [_sm((Wt * (1 + EPS * np.eye(8, dtype=np.longdouble)[i] * un[i])[:, None]) @ xx) for i in range(8)]
    mm = lambda p, q: 0.5 * (p + q)
    def _js(p, q):
        m_ = mm(p, q)
        if stable: return 0.5 * np.sum(p * np.log1p((p - m_) / m_)) + 0.5 * np.sum(q * np.log1p((q - m_) / m_))
        return 0.5 * np.sum(p * np.log(p / m_)) + 0.5 * np.sum(q * np.log(q / m_))
    rr = [_js(z, o0) for z in r]; return float(rr[0] - sum(rr[1:]))
def D_fsum(S_, C_, a, u, x):   # 归约顺序变量隔离：logits 用 math.fsum 精确归约·其余同 numpy fp64
    Wt = Wtop_of(S_, C_, a).numpy(); xx = x.numpy(); un = u.double().numpy()
    lg = lambda W: np.array([math.fsum(W[i][j] * xx[j] for j in range(W.shape[1])) for i in range(8)])
    o0 = sm(lg(Wt)); r = [sm(lg(Wt * (1 + EPS * un)[:, None]))] + [sm(lg(Wt * (1 + EPS * np.eye(8)[i] * un[i])[:, None])) for i in range(8)]
    rr = [js_np(z, o0) for z in r]; return float(rr[0] - sum(rr[1:]))
u0 = uvec(20261222)   # 干跑末位 seed＝20263240？→a55 latest＝末位 seed 训练态·u 取该 seed 的 uvec（任意固定 u 均可·仅作分解载体）
u0 = uvec(20263240)
Wt = Wtop_of(S_, C_, assign).numpy(); xx = x.numpy(); un64 = u0.double().numpy(); un32 = u0.numpy()
V = {"V1_torch_fp64": D_torch(S_, C_, assign, u0, x), "V2_numpy_fp64_fixed": D_np(Wt, xx, un64), "V3_numpy_fp32_factor_original_bug": D_np(Wt, xx, un32),
     "V4_longdouble_ref": D_ld(S_, C_, assign, u0, x), "V5_numpy_fp64_stable_js_log1p": D_np(Wt, xx, un64, stable=True), "V6_fsum_logits_fp64": D_fsum(S_, C_, assign, u0, x), "V7_longdouble_stable_js": D_ld(S_, C_, assign, u0, x, stable=True)}
ref = V["V4_longdouble_ref"]; rel = {k: abs(v - ref) / max(abs(ref), 1e-300) for k, v in V.items()}
out["c_decomposition_tiny_state"] = {"state": "CPU tiny 干跑 a55/c164_latest_pt.pt（末位 seed 20263240·S=3）·u=uvec(seed+7)", "values": V, "rel_diff_vs_V4": rel,
    "torch_vs_numpy_fp64": abs(V["V1_torch_fp64"] - V["V2_numpy_fp64_fixed"]) / abs(V["V2_numpy_fp64_fixed"]),
    "reading": {"归约顺序": "V6(fsum)−V4＝%.2e｜V2−V6＝%.2e" % (rel["V6_fsum_logits_fp64"], abs(V["V2_numpy_fp64_fixed"] - V["V6_fsum_logits_fp64"]) / abs(V["V6_fsum_logits_fp64"])),
                "算法选择(JS 形式)": "V5(稳定 log1p)−V4＝%.2e vs V2(log(p/m))−V4＝%.2e→log(p/m) 比值舍入＝tiny 尺度主因" % (rel["V5_numpy_fp64_stable_js_log1p"], rel["V2_numpy_fp64_fixed"]),
                "因子精度(成因①)": "V3(fp32 因子·原 bug 形)−V4＝%.2e" % rel["V3_numpy_fp32_factor_original_bug"],
                "TF32": "不适用（D 读出全程 fp64；训练 fp32 且 TF32 关）"}}
# ---------- (d) 尺度注 ----------
sc = []
for s in (1.0, 0.3, 0.1, 0.03, 0.01):
    xs = x * s; Vt = D_torch(S_, C_, assign, u0, xs); Vr = D_ld(S_, C_, assign, u0, xs)
    sc.append({"x_scale": s, "abs_D_ref": abs(Vr), "rel_diff_torch_vs_ref": abs(Vt - Vr) / abs(Vr)})
out["d_scale_dependence"] = {"rows": sc, "note": "相对差随 |D| 减小而放大（log(p/m) 比值舍入绝对误差≈p·eps/项·与 D 尺度无关）→1e-6 相对差判据在 |D|≪1e-9 时由数值噪声主导·真模型 |D|≈1e-5..1e-4 量级下该项≈1e-13（外推·未机证）"}
json.dump(out, open(os.path.join(PKG, "rps3_cause_result.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
print("see rps3_cause_result.json")
print("scale rows:", json.dumps(sc, default=float))
