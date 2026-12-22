# -*- coding: utf-8 -*-
"""rps3_precheck_275.py — 队275 R-PS3 点火前复测·量级条件化门版（修订件 R2-6 [修正·队275]·G3·鲍勃·第 392 例）
  [队275 G3-修] 底本＝rps3_precheck_258.py（30575ac9544a079f·原件 0 改）·本件＝独立新件·改动处标 [队275 G3-修]：
    门由「相对差 ≤1e-6 单门」改为量级条件化门＝|D_ref| ≥ D_FLOOR(1e-8) → 相对差 ≤1e-6（原门）；|D_ref| ＜ D_FLOOR → 绝对偏差 ≤ ABS_CAP(1e-14)。
    阈值实证＝窗域 win_rev275_20261222/g3_multipoint_result.json（tiny 40 点＋合成 260 点 CPU 多点·非读数）。原门读数 pass_le_1e-6 保留为登记键（0 删）。
用法（机1/机2·source env 后·点火前）：PRCELL_BASE_DIR=<Qwen3-0.6B 目录> PRCELL_SMOKE_PREREG=<PR_CELL_1_prereg_m152.json> python3 rps3_precheck_258.py
对象＝A7 可加孪生 D（线性读出）：底座态（未训练·S=全 1·C=成员行均值）× 固定探针 u0＝uvec(SEEDS2[0])·dev0 文本末位。
三实现互核＝torch fp64（运行器 D_linear 同式）／numpy fp64（队258 修·un 取 fp64）／longdouble 参考（运行器 D_a7_ref 同式）。
判读＝量级条件化门（上）→ rc=0（清门）；否则 rc=2（未通过＝0 点火·fail-loud 受阻存档）。余量/估时门不在本件（运行器 R2-9）。登记面同时打印 |D|（尺度）与 fp32 因子原 bug 形对照值。
0 训练 0 点火 0 写读数域；输出仅 stdout＋--out 指定 json（缺省不落盘）。
"""
import os, sys, json, math, hashlib, importlib.util
import numpy as np, torch, torch.nn.functional as F
EPS = 1e-2; SEED0 = 20261222
D_FLOOR, ABS_CAP, REL_GATE = 1e-8, 1e-14, 1e-6   # [队275 G3-修] 量级条件化门阈值（ABS_CAP＝REL_GATE×D_FLOOR＝边界连续·实证见窗域 g3_multipoint_result.json）
BASE = os.environ.get("PRCELL_BASE_DIR", ""); SMOKE = os.environ.get("PRCELL_SMOKE_PREREG", "")
if not BASE or not SMOKE: print("[fail-loud] 须设 PRCELL_BASE_DIR 与 PRCELL_SMOKE_PREREG"); sys.exit(3)
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
torch.manual_seed(0)
from transformers import AutoTokenizer, AutoModelForCausalLM
def _stub(path):
    sp = importlib.util.spec_from_file_location("tokstub", path); mo = importlib.util.module_from_spec(sp); sp.loader.exec_module(mo); return mo.StubTokenizer()
tok = _stub(os.environ["PRCELL_TOK_STUB"]) if os.environ.get("PRCELL_TOK_STUB") else AutoTokenizer.from_pretrained(BASE, local_files_only=True)
m = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.float32, local_files_only=True).eval().double()
NL = m.config.num_hidden_layers; lin = dict(m.named_modules())["model.layers.%d.mlp.down_proj" % (NL - 1)]; lay = m.model.layers[NL - 1]
text = json.load(open(SMOKE, encoding="utf-8"))["data"]["eval_set_x8"][0]; ids = tok(text, truncation=True, max_length=64, return_tensors="pt").input_ids; cap = {}
h1 = lin.register_forward_hook(lambda mo, i, o: cap.__setitem__("x", i[0].detach()[0])); h2 = lay.register_forward_hook(lambda mo, i, o: cap.__setitem__("h", (o[0] if isinstance(o, tuple) else o).detach()[0]))
with torch.no_grad(): m(input_ids=ids)
h1.remove(); h2.remove(); x = cap["x"][-1].clone(); Wt = lin.weight.detach()[0:8].clone()
u = torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(SEED0 + 7))
def js_t(p, q):
    p = p.clamp_min(1e-300); q = q.clamp_min(1e-300); mm = 0.5 * (p + q); kl = lambda a, b: (a * (a / b).log()).sum(-1); return 0.5 * kl(p, mm) + 0.5 * kl(q, mm)
Ws = torch.stack([Wt * (1 + EPS * u.double()[:, None])] + [Wt * (1 + EPS * torch.eye(8, dtype=torch.float64)[i][:, None] * float(u[i])) for i in range(8)])
r = js_t(F.softmax((Ws @ x).double(), -1), F.softmax((Wt @ x).double(), -1)[None].expand(9, -1)); D_torch = float(r[0] - r[1:].sum())
def sm(z): e = np.exp(z - z.max()); return e / e.sum()
def js_n(p, q): mm = 0.5 * (p + q); return 0.5 * np.sum(p * np.log(p / mm)) + 0.5 * np.sum(q * np.log(q / mm))
Wn, xn = Wt.numpy(), x.numpy()
def D_n(un, dt): 
    o0 = sm(Wn @ xn); rr = [sm((Wn * (1 + EPS * un)[:, None]) @ xn)] + [sm((Wn * (1 + EPS * np.eye(8, dtype=dt)[i] * un[i])[:, None]) @ xn) for i in range(8)]
    v = [js_n(z, o0) for z in rr]; return float(v[0] - sum(v[1:]))
D_np64 = D_n(u.double().numpy(), np.float64); D_np32 = D_n(u.numpy(), np.float64); D_ref = D_n(u.double().numpy().astype(np.longdouble), np.longdouble)
rel = lambda a, b: abs(a - b) / max(abs(b), 1e-300)
res = {"design": "队258 R-PS3 点火前复测·A7 线性读出·底座态×u0", "base_sha16": hashlib.sha256(open(os.path.join(BASE, "model.safetensors"), "rb").read()).hexdigest()[:16], "abs_D_ref": abs(D_ref),
       "D": {"torch_fp64": D_torch, "numpy_fp64": D_np64, "longdouble_ref": D_ref, "numpy_fp32_factor_original_bug_form": D_np32},
       "rel_diff": {"torch_vs_ref": rel(D_torch, D_ref), "numpy_fp64_vs_ref": rel(D_np64, D_ref), "fp32_factor_vs_ref": rel(D_np32, D_ref)},
       "gate": "[队275 G3-修] 量级条件化门：|D_ref|≥D_FLOOR→相对差≤1e-6；|D_ref|<D_FLOOR→绝对偏差≤ABS_CAP（修订件 R2-6 [修正·队275]）",
       "gate_thresholds_rev275": {"D_FLOOR": D_FLOOR, "ABS_CAP": ABS_CAP, "REL_GATE": REL_GATE}, "abs_diff_torch_ref": abs(D_torch - D_ref), "regime_rev275": ("相对差域｜|D_ref|≥D_FLOOR" if abs(D_ref) >= D_FLOOR else "绝对差域｜|D_ref|<D_FLOOR"),
       "pass_le_1e-6": bool(rel(D_torch, D_ref) <= REL_GATE),
       "pass": bool(rel(D_torch, D_ref) <= REL_GATE) if abs(D_ref) >= D_FLOOR else bool(abs(D_torch - D_ref) <= ABS_CAP), "versions": {"torch": torch.__version__, "numpy": np.__version__, "python": sys.version.split()[0]}}
print(json.dumps(res, ensure_ascii=False, indent=1, default=float))
if os.environ.get("PRCELL_PRECHECK_OUT"): json.dump(res, open(os.environ["PRCELL_PRECHECK_OUT"], "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
sys.exit(0 if res["pass"] else 2)
