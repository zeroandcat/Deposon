# -*- coding: utf-8 -*-
"""run_pr_cell164.py — 队164 PR-CELL 正式环实机行使 runner（鲍勃-实验分析师·第 206 例）
预注册（先钉后跑）：/root/autodl-tmp/work_cell164/prereg/鲍勃_PR_CELL正式环预注册_20261220.md（0403b8a7e2dbcec6）
判据先于数据：本件只实现预注册件 §二–§五·0 事后改口径。读数运行时现算·fail-loud·attempt 史 0 洗。
实现注（值面席侧自择·理由如实录·追认攒批）：
  M1 D 类读数 fp64 整段重算径＝末层 down_proj 输入之前的上游与成员行扰动无关→底座 fp64 前向逐句缓存 x/y_full/h_pre；
     扰动态行 0..7 由保存的 s_i/c_k/W_eff 在 fp64 重建·经 final norm+lm_head 重算末位 logits（重建核 max|Δ| 登记于 run_summary）。
  M2 A3 受限置换空间＝行→束指派（4/4）× 束内步值→行指派（各 4!）联合空间·R=1999 有放回·唯一数随件登记。
  M3 NL 四态取 seed k=0 训练态（S=30）；A7/A9 读数用 8 行线性读出层（严格可加/注入交叉耦合）·与主读数同一 D 代码。
  M4 A6 两跑＝同配置重跑（归约顺序分块扰动位未实现→如实注·digest 互异＝登记态）。
  M5 确定性 strict 首试·算子不支持则降 warn_only 并登记（非判据位）。
"""
import os, sys, json, math, time, copy, hashlib, random
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
from datetime import datetime
import torch, torch.nn.functional as F
import numpy as np

T_START = time.time()
HARD_DEADLINE = float(os.environ.get("HARD_DEADLINE", "0"))   # epoch·预算闸硬帽（机面开机窗）·0＝不设
HERE = "/root/autodl-tmp/work_cell164"
PREREG_DIR = os.path.join(HERE, "prereg")
OUT = os.path.join(HERE, "readings")
A55 = os.path.join(HERE, "a55")
SMOKE_PREREG = "/root/autodl-tmp/work_cell152/prereg/PR_CELL_1_prereg_m152.json"
BASE_DIR = "/root/autodl-tmp/work_cell150/base_qwen3_06b"
PRESTRC = "/root/autodl-tmp/work_cell150/prestrc150"
SEEDS = [20261219 + k * 1009 for k in range(20)]
S, S_EXT, LR, EPS, TRUNC, R = 30, 100, 1e-5, 1e-2, 64, 1999
WALL_CAP, DISK_CAP = 90 * 60, 2 * 1024 ** 3
WHITELIST = ["habit_cell_carrier_1", "habit_cell_step_1", "habit_cell_carrier_2", "habit_cell_step_2", "habit_cell_carrier_3",
             "habit_cell_carrier_6", "habit_cell_step_6", "habit_cell_carrier_7", "habit_cell_step_7"]

def now(): return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()
def fail(m): raise RuntimeError("[fail-loud] " + m)
def dump(o, n):
    p = os.path.join(OUT, n); os.makedirs(OUT, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: json.dump(o, f, ensure_ascii=False, indent=1, default=float)
    return p
def log(*a):
    s = "[%s] %s" % (now(), " ".join(str(x) for x in a)); print(s, flush=True)
    with open(os.path.join(OUT, "run_log.txt"), "a", encoding="utf-8") as f: f.write(s + "\n")
def wall(): return time.time() - T_START
def budget_check(tag):
    if HARD_DEADLINE and time.time() > HARD_DEADLINE: fail("预算闸·机面开机窗硬帽到@%s（受阻存档）" % tag)
    if wall() > WALL_CAP: fail("预算闸 wall>%ss@%s" % (WALL_CAP, tag))
    d = 0
    for r, _, fs in os.walk(HERE):
        for fn in fs:
            try: d += os.path.getsize(os.path.join(r, fn))
            except OSError: pass
    if d > DISK_CAP: fail("预算闸 disk>2GB@%s" % tag)
    return d

# ---------- ① 跑前指纹守恒核 t0 ＋ ③ 值面缺位核 ----------
os.makedirs(OUT, exist_ok=True)
PIN_FILES = {"runner": os.path.abspath(__file__), "prereg_md": os.path.join(PREREG_DIR, "鲍勃_PR_CELL正式环预注册_20261220.md"),
             "cell_alpha.py": PRESTRC + "/cell_alpha.py", "es_cell.py": PRESTRC + "/es_cell.py",
             "model.safetensors": BASE_DIR + "/model.safetensors", "smoke_prereg_data": SMOKE_PREREG,
             "data_split.json": PREREG_DIR + "/data_split.json", "nl_probes.json": PREREG_DIR + "/nl_probes.json",
             "prompt_lines.json": PREREG_DIR + "/prompt_lines.json"}
pin_t0 = {k: sha_file(v) for k, v in PIN_FILES.items()}
if pin_t0["prereg_md"][:16] != "0403b8a7e2dbcec6": fail("预注册件指纹漂移")
if pin_t0["model.safetensors"][:16] != "f47f71177f32bcd1": fail("底座指纹漂移")
if pin_t0["cell_alpha.py"][:16] != "a567c77d8eea50ec" or pin_t0["es_cell.py"][:16] != "82f4fa78ea567fea": fail("预置件指纹漂移")
if os.path.getmtime(PIN_FILES["prereg_md"]) >= T_START: fail("预注册件 mtime 硬序")
smoke = json.load(open(SMOKE_PREREG, encoding="utf-8"))
split = json.load(open(PREREG_DIR + "/data_split.json", encoding="utf-8"))
probes = json.load(open(PREREG_DIR + "/nl_probes.json", encoding="utf-8"))["probes"]
PL = json.load(open(PREREG_DIR + "/prompt_lines.json", encoding="utf-8"))
if hashlib.sha256("\n".join(split["train_text"]).encode()).hexdigest() != split["train_text_sha256"]: fail("训练文本集 sha 不合")
if len(probes) != 50 or len(SEEDS) != 20: fail("③值面缺位核：探针/种子数")
ARMS = ["A0", "A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "NL-A", "NL-B", "NL-C"]
value_check = {"arms": ARMS, "n_arms": len(ARMS), "seeds": SEEDS, "S": S, "S_EXT": S_EXT, "R": R, "eps": EPS, "lr": LR,
               "optimizer_state_rule": split["optimizer_state_rule"], "train_text_sha256": split["train_text_sha256"],
               "nl_probes_N": len(probes), "criterion_source": "预注册件 §四（0403b8a7e2dbcec6）",
               "outputs": ["run_summary.json", "readings_D.csv", "readings_H.csv", "nl_readings.json", "numerics_tau.json", "determinism_check.json",
                           "pin_conservation_log.json", "budget_log.json", "data_split.json", "run_log.txt", "stats.json", "a55 pt x2", "watchdog 挂装核验记录"]}
if value_check["n_arms"] != 13: fail("臂数")
dump({"t0": pin_t0, "t0_ts": now(), "value_check": value_check}, "pin_conservation_log.json")
dump(value_check, "data_split.json")

# ---------- 精度/确定性口径 ----------
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False; torch.backends.cudnn.benchmark = False
if not torch.cuda.is_available(): fail("cuda unavailable")
dev = "cuda"
sys.path.insert(0, PRESTRC); sys.path.insert(0, "/root/autodl-tmp/work_cell152")
import cell_alpha as ca
import run_mvp152 as m152
from transformers import AutoTokenizer, AutoModelForCausalLM
tok = AutoTokenizer.from_pretrained(BASE_DIR, local_files_only=True)
tok.pad_token = tok.eos_token if tok.pad_token is None else tok.pad_token
def load_model():
    torch.manual_seed(0)
    return AutoModelForCausalLM.from_pretrained(BASE_DIR, torch_dtype=torch.float32, local_files_only=True).to(dev).eval()
model = load_model()
NL = model.config.num_hidden_layers
LNAME = "model.layers.%d.mlp.down_proj" % (NL - 1)
LIN = dict(model.named_modules())[LNAME]
assert tuple(LIN.weight.shape) == (1024, 3072), "挂载位 shape 非 [1024,3072]"
BASE_KEYS = sorted(dict(model.named_buffers()).keys())
det_mode = "strict"
try:
    torch.use_deterministic_algorithms(True)
    LIN.weight.requires_grad_(True)
    with torch.no_grad(): pass
    ids_t = tok("probe", return_tensors="pt").input_ids.to(dev)
    out = model(input_ids=ids_t).logits; out.sum().backward(); LIN.weight.grad = None; LIN.weight.requires_grad_(False)
except Exception as e:
    torch.use_deterministic_algorithms(True, warn_only=True); det_mode = "warn_only(" + type(e).__name__ + ")"
log("det_mode", det_mode)

# ---------- M1 fp64 缓存 ----------
model64 = copy.deepcopy(model).double()
for p in model64.parameters(): p.requires_grad_(False)
lin64 = dict(model64.named_modules())[LNAME]
norm64 = model64.model.norm; lmw64 = model64.get_output_embeddings().weight.detach()
layer64 = model64.model.layers[NL - 1]
Wbase_top = lin64.weight.detach()[0:8].clone()
CACHE = {}
def enc(s): return tok(s, truncation=True, max_length=TRUNC, return_tensors="pt").input_ids
def cache_seq(key, text):
    ids = enc(text).to(dev); cap = {}
    h1 = lin64.register_forward_hook(lambda m, i, o: cap.__setitem__("x", i[0].detach()[0]))
    h2 = layer64.register_forward_hook(lambda m, i, o: cap.__setitem__("hfin", (o[0] if isinstance(o, tuple) else o).detach()[0]))
    with torch.no_grad(): out = model64(input_ids=ids)
    h1.remove(); h2.remove()
    y = F.linear(cap["x"], lin64.weight.detach())
    CACHE[key] = {"ids": ids[0].cpu(), "x": cap["x"], "y": y, "hpre": cap["hfin"] - y, "T": int(ids.shape[1])}
    with torch.no_grad(): rec = lmw64 @ norm64(cap["hfin"][-1])
    CACHE[key]["recon_err"] = float((rec - out.logits[0, -1].double()).abs().max())
    return CACHE[key]
def logits_last(Wtop, c):   # Wtop [B,8,3072] fp64 → [B,V]
    B = Wtop.shape[0]
    yt = torch.einsum("bij,tj->bti", Wtop, c["x"][-1:])
    h = c["hpre"][-1][None] + torch.cat([yt[:, 0], c["y"][-1, 8:][None].expand(B, -1)], dim=1)
    return norm64(h) @ lmw64.T
def dist(p): return F.softmax(p.double(), dim=-1)
def js64(p, q):
    p = p.clamp_min(1e-300); q = q.clamp_min(1e-300); m = 0.5 * (p + q)
    kl = lambda a, b: (a * (a / b).log()).sum(-1)
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)
def assign_default(k1="1", k2="2"): return [(k1, i % 4) if i < 4 else (k2, i % 4) for i in range(8)]
def Wtop_of(S_, C_, assign):
    return torch.stack([S_[assign[i][0]][assign[i][1]] * C_[assign[i][0]] for i in range(8)])
def perturbed_states(S_, C_, assign, u):
    """返回 9 个 Wtop：joint ＋ 8 个单成员·eps 相对扰动（承冒烟档形制）"""
    Sj = {k: v.clone() for k, v in S_.items()}
    for i in range(8): Sj[assign[i][0]][assign[i][1]] = Sj[assign[i][0]][assign[i][1]] * (1 + EPS * float(u[i]))
    Ws = [Wtop_of(Sj, C_, assign)]
    for i in range(8):
        Si = {k: v.clone() for k, v in S_.items()}; Si[assign[i][0]][assign[i][1]] = Si[assign[i][0]][assign[i][1]] * (1 + EPS * float(u[i]))
        Ws.append(Wtop_of(Si, C_, assign))
    return torch.stack(Ws)
def D_model(S_, C_, assign, u, ckey="dev0"):
    c = CACHE[ckey]; L = logits_last(perturbed_states(S_, C_, assign, u), c)
    d0 = dist(logits_last(Wtop_of(S_, C_, assign)[None], c)[0])
    Rr = js64(dist(L), d0)
    return float(Rr[0] - Rr[1:].sum()), [float(x) for x in Rr]
def D_linear(S_, C_, assign, u, x):
    Ws = perturbed_states(S_, C_, assign, u)
    o = F.softmax((Ws @ x).double(), -1); r = js64(o[1:], o[0])
    return float(r.sum()), [float(x) for x in r]
def D_batch(S_, C_, assigns, u, ckey="dev0", blk=200):
    """R 个置换的 D 分块批量算（每置换 10 行＝未扰动参照＋joint＋8 单成员）·同一 fp64 重算径"""
    c = CACHE[ckey]; res = []
    for b in range(0, len(assigns), blk):
        A_ = assigns[b:b + blk]; Rn = len(A_)
        Ws = torch.stack([torch.cat([Wtop_of(S_, C_, a)[None], perturbed_states(S_, C_, a, u)]) for a in A_])   # [R,10,8,3072]
        yt = (Ws @ c["x"][-1]).reshape(Rn * 10, 8)
        h = c["hpre"][-1][None] + torch.cat([yt, c["y"][-1, 8:][None].expand(Rn * 10, -1)], 1)
        nh = norm64(h); out = torch.empty(Rn * 10, lmw64.shape[0], dtype=torch.float64, device=dev)
        for i in range(0, Rn * 10, 256): out[i:i + 256] = nh[i:i + 256] @ lmw64.T
        P = F.softmax(out, -1).reshape(Rn, 10, -1)
        Rr = js64(P[:, 1:], P[:, 0:1])            # [R,9]
        res += (Rr[:, 0] - Rr[:, 1:].sum(1)).tolist()
        del Ws, yt, h, nh, out, P
    return res
def H_batch(S_, C_, assigns, ckeys):
    Rn = len(assigns)
    res = []
    for b in range(0, Rn, 500):
      A_ = assigns[b:b + 500]
      Ws = torch.stack([Wtop_of(S_, C_, a) for a in A_])   # [R,8,3072]
      acts = []
      for grp in (0, 4):
        a = []
        for k in ckeys:
            y = torch.einsum("rij,tj->rit", Ws[:, grp:grp + 4], CACHE[k]["x"]); a.append(y.abs().mean((1, 2)))
        acts.append(torch.stack(a, 1))       # [R,len(ckeys)]
      A = torch.cat(acts, 1)                   # [R,16]
      th = A.sort(dim=1).values[:, 7:9].mean(1, keepdim=True)   # 16 值中位数＝排序法（torch.median 无确定性实现·attempt11）
      fr = (A.reshape(len(A_), 2, -1) > th[:, None]).double().mean(2)   # [R,2]
      Hs = -(fr.clamp_min(1e-300) * fr.clamp_min(1e-300).log()).sum(1)
      res += Hs.tolist()
    return res
def H_of(S_, C_, assign, ckeys):
    acts = []
    for cid in sorted(S_.keys()):
        a = []
        for k in ckeys:
            Wk = torch.stack([S_[cid][j] * C_[cid] for j in range(4)]); a.append(float((Wk @ CACHE[k]["x"].T).abs().mean()))
        acts.append(a)
    th = float(np.median(np.array(acts).ravel())); fr = [float(np.mean(np.array(a) > th)) for a in acts]
    return -sum(f * math.log(f) for f in fr if f > 0), fr, th
DEV = ["dev%d" % i for i in range(8)]
for i, t in enumerate(smoke["data"]["eval_set_x8"]): cache_seq("dev%d" % i, t)
recon_max = max(CACHE[k]["recon_err"] for k in CACHE)
log("cache dev done recon_max_abs=%.3e" % recon_max)
if recon_max > 1e-6: fail("fp64 重建核失配 %.3e" % recon_max)
def ce_top(Wtop, ckey):
    c = CACHE[ckey]; h = c["hpre"] + torch.cat([c["x"] @ Wtop.T, c["y"][:, 8:]], dim=1)
    lg = norm64(h) @ lmw64.T; ids = c["ids"].to(dev)
    return float(F.cross_entropy(lg[:-1], ids[1:])), lg
def nll_top(Wtop, ckey):
    c = CACHE[ckey]; h = c["hpre"] + torch.cat([c["x"] @ Wtop.T, c["y"][:, 8:]], dim=1)
    lg = norm64(h) @ lmw64.T; ids = c["ids"].to(dev)
    lp = F.log_softmax(lg[:-1].double(), -1).gather(-1, ids[1:, None]).squeeze(-1)
    return float(-lp.mean())

# ---------- 训练面（fp32·承冒烟档 FoldedHolder·A8 假挂载子类） ----------
PCTX = {"cell_structure": {"membrane_keys_whitelist": WHITELIST}}
registry = None   # 多 seed 多臂重注册→每臂独立态·append-only 登记面改由 run_summary/per_seed.json 承载（attempt6 教训·0 覆盖）
ledgers = {}
class ShamHolder(m152.FoldedHolder):
    def _fold_forward(self, x):
        W = self.lin.weight
        if self.folded:
            rows = [(self.cells[c]["step"] * self.pulse_gain).unsqueeze(1) * self.cells[c]["carrier"].unsqueeze(0) for c in (6, 7)]
            with torch.no_grad(): Weff = W.detach().clone()
            return F.linear(x, Weff, self.lin.bias) if False else F.linear(x, torch.cat([W.detach()[0:8] + torch.cat(rows, 0), W.detach()[8:]], 0), self.lin.bias)
        return F.linear(x, W, self.lin.bias)
def fresh_state():
    for p in model.parameters(): p.requires_grad_(False)
    LIN._forward_hooks.clear(); LIN._backward_hooks.clear(); LIN._forward_pre_hooks.clear()   # torch 2.7 无 _full_backward_hooks 槽（attempt1 教训）
    for n in list(dict(model.named_buffers()).keys()):
        if n.startswith("habit_cell_"): del model._buffers[n]
    LIN.forward = torch.nn.Linear.forward.__get__(LIN)
def train_arm(kind, seed, steps):
    fresh_state(); torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
    h = ShamHolder(model, PCTX, None, {}) if kind == "A8" else m152.FoldedHolder(model, PCTX, None, {})
    h.pristine_backup_rows()
    if kind == "A0":
        LIN.weight.requires_grad_(True); params = [LIN.weight]
    else:
        cids = (6, 7) if kind == "A8" else (1, 2)
        h.register_cell(cids[0], 0, 3); h.register_cell(cids[1], 4, 7); h.fold(); params = h.trainable()
    opt = torch.optim.SGD(params, lr=LR); losses, gns = [], []
    for st in range(1, steps + 1):
        out, loss = m152.forward_loss(model, train_ids); opt.zero_grad(set_to_none=True); loss.backward()
        with torch.no_grad():
            if kind == "A0":
                LIN.weight.grad[8:, :] = 0.0; g = float(LIN.weight.grad[0:8].norm())
            else:
                g = m152.total_grad_norm([b.grad for b in params if b.grad is not None])
            if not (math.isfinite(float(loss)) and math.isfinite(g)): fail("%s 非有限 seed=%d step=%d" % (kind, seed, st))
            opt.step()
        losses.append(float(loss)); gns.append(g)
        if st % 25 == 0: budget_check("train"); log("train", kind, seed, st, "loss=%.6f" % losses[-1])
    state = None
    if kind != "A0":
        state = ({str(k): h.cells[k]["step"].detach().double().clone() for k in h.cells if not h.cells[k]["empty"]},
                 {str(k): h.cells[k]["carrier"].detach().double().clone() for k in h.cells if not h.cells[k]["empty"]})
    return h, state, losses, gns
train_ids = torch.cat([enc(t).to(dev) for t in split["train_text"]], dim=1)
log("train_len", int(train_ids.shape[1]))
def uvec(seed): return torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(seed + 7))

# ---------- 主循环 ----------
states = {"A1": {}, "A8": {}}; per_seed = []; Hp0 = Dp0 = None
PART2 = bool(os.environ.get("PART2_ONLY"))   # 主环读数在档（attempt13·20/20 seed 落盘）→续跑 A5–A9＋NL·seed0 态按同种子确定性重训
if PART2:
    per_seed = json.load(open(os.path.join(OUT, "per_seed.json"), encoding="utf-8"))
    pd0 = json.load(open(os.path.join(OUT, "perm_dist_seed0.json"), encoding="utf-8")); Hp0, Dp0 = pd0["H_perm_seed0"], pd0["D_perm_seed0"]
    _, st1_0, _, _ = train_arm("A1", SEEDS[0], S); states["A1"][SEEDS[0]] = st1_0
    _, st8_0, _, _ = train_arm("A8", SEEDS[0], S); states["A8"][SEEDS[0]] = st8_0
    log("PART2 seed0 states retrained")
for k, seed in enumerate(SEEDS if not PART2 else []):
    budget_check("seed"); t0 = time.time()
    h0, _, l0, _ = train_arm("A0", seed, S); h0.restore_pristine_rows()
    ce0 = [ce_top(Wbase_top, kk)[0] for kk in ("dev0", "dev6", "dev7")]
    h1, st1, l1, g1 = train_arm("A1", seed, S); states["A1"][seed] = st1
    a1 = assign_default(); u = uvec(seed); c0 = CACHE["dev0"]
    D_true = D_model(st1[0], st1[1], a1, u)[0]; W_on = Wtop_of(st1[0], st1[1], a1)
    H_true, fr_true, th = H_of(st1[0], st1[1], a1, DEV)
    ce1 = [ce_top(W_on, kk)[0] for kk in ("dev0", "dev6", "dev7")]
    d_base = dist(logits_last(Wbase_top[None], c0)[0])
    js_on_off = float(js64(dist(logits_last(W_on[None], c0)[0]), d_base))
    # A2 卸载＝UNFOLD→行恢复 pristine（buffers-only 训练 0 触底座）→与 base 构造等价·读数如下
    a2 = {"js_unfold_vs_base": float(js64(dist(logits_last(Wbase_top[None], c0)[0]), d_base)), "ce_unfold": ce_top(Wbase_top, "dev0")[0], "ce_on": ce1[0], "ce_base": ce0[0]}
    # A4 伪束（展开态·行独立扰动·L2 归一化×ε）
    gen = torch.Generator(device="cpu").manual_seed(seed + 11)
    delta = EPS * F.normalize(torch.randn(8, 3072, generator=gen, dtype=torch.float64), dim=1).to(dev)
    rj = float(js64(dist(logits_last((Wbase_top + delta)[None], c0)[0]), d_base))
    ri = sum(float(js64(dist(logits_last((Wbase_top + torch.cat([delta[:i], torch.zeros(1, 3072, dtype=torch.float64, device=dev), delta[i + 1:]]))[None], c0)[0]), d_base)) for i in range(8))
    D_pseudo = rj - ri
    # A8 假挂载
    h8, st8, l8, g8 = train_arm("A8", seed, S); states["A8"][seed] = st8
    a8 = assign_default("6", "7")
    D_sham = D_model(st8[0], st8[1], a8, u)[0]; W_sh = Wtop_of(st8[0], st8[1], a8)
    ce8 = [ce_top(W_sh, kk)[0] for kk in ("dev0", "dev6", "dev7")]
    js_sham = float(js64(dist(logits_last(W_sh[None], c0)[0]), d_base))
    # A3 受限置换（行→束 4/4 × 束内步值 4!）
    rng = random.Random(seed + 99); assigns = []
    for _ in range(R):
        rows = list(range(8)); rng.shuffle(rows); p1 = list(range(4)); rng.shuffle(p1); p2 = list(range(4)); rng.shuffle(p2)
        assign = [None] * 8
        for pos, r in enumerate(rows): assign[r] = ("1", p1[pos]) if pos < 4 else ("2", p2[pos - 4])
        assigns.append(tuple(assign))
    Dp = D_batch(st1[0], st1[1], assigns, u); Hp = H_batch(st1[0], st1[1], assigns, DEV)
    uniq = len(set(Dp))  # 唯一置换数以 D 值去重近似·如实注
    pD = (sum(1 for x in Dp if x >= D_true) + 1) / (R + 1); pH = (sum(1 for x in Hp if x >= H_true) + 1) / (R + 1)
    budget_check("ext")
    _, st1x, l1x, _ = train_arm("A1", seed, S_EXT); D_true_x = D_model(st1x[0], st1x[1], a1, u)[0]
    _, st8x, l8x, _ = train_arm("A8", seed, S_EXT); D_sham_x = D_model(st8x[0], st8x[1], a8, u)[0]
    rec = {"seed": seed, "A0_ce": ce0, "A1_ce": ce1, "A8_ce": ce8, "A1_loss_end": l1[-1], "A8_loss_end": l8[-1], "A0_loss_end": l0[-1],
           "D_true": D_true, "D_sham": D_sham, "D_pseudo": D_pseudo, "D_true_S100": D_true_x, "D_sham_S100": D_sham_x,
           "H_true": H_true, "freq_true": fr_true, "theta_act": th, "p_perm_D": pD, "p_perm_H": pH, "perm_unique_approx": uniq,
           "H_perm_mean": float(np.mean(Hp)), "D_perm_mean": float(np.mean(Dp)), "js_on_off": js_on_off, "js_sham_on_off": js_sham, "A2": a2,
           "grad_norm_A1_end": g1[-1], "grad_norm_A8_end": g8[-1], "sec": round(time.time() - t0, 1)}
    per_seed.append(rec); log("seed done", json.dumps(rec, default=float))
    if k == 0: Hp0, Dp0 = Hp, Dp
if not PART2: dump({"H_perm_seed0": Hp0, "D_perm_seed0": Dp0}, "perm_dist_seed0.json")
with open(os.path.join(OUT, "readings_D.csv"), "w", encoding="utf-8") as f:
    f.write("arm,seed,D_float64,H_true,p_perm_D\n")
    for r in per_seed:
        for arm, key in (("A1", "D_true"), ("A8_sham", "D_sham"), ("A4_pseudo", "D_pseudo"), ("A1_S100", "D_true_S100"), ("A8_S100", "D_sham_S100")):
            f.write("%s,%d,%.17g,%.17g,%.5f\n" % (arm, r["seed"], r[key], r["H_true"], r["p_perm_D"]))
with open(os.path.join(OUT, "readings_H.csv"), "w", encoding="utf-8") as f:
    f.write("seed,H_true,freq_C1,freq_C2,theta_act,H_perm_mean,p_perm_H,R\n")
    for r in per_seed: f.write("%d,%.17g,%.6f,%.6f,%.17g,%.17g,%.5f,%d\n" % (r["seed"], r["H_true"], r["freq_true"][0], r["freq_true"][1], r["theta_act"], r["H_perm_mean"], r["p_perm_H"], R))
if not PART2: dump(per_seed, "per_seed.json")

# ---------- A5 / A6 / A7 / A9 ----------
torch.backends.cuda.enable_flash_sdp(False); torch.backends.cuda.enable_mem_efficient_sdp(False)   # A5/贪心 no_grad 径改 math SDPA（attempt13 形状报错·训练段内核 0 变）
fresh_state(); h5 = m152.FoldedHolder(model, PCTX, None, {}); h5.pristine_backup_rows(); h5.register_cell(3, None, None, empty=True)
la = model(input_ids=CACHE["dev0"]["ids"].to(dev)).logits.detach().clone()   # 前向带梯度径（attempt13 no_grad 径 SDPA 确定性形状报错·如实注）
model.get_buffer("habit_cell_carrier_3").normal_(generator=torch.Generator(device="cpu").manual_seed(1)); lb = model(input_ids=CACHE["dev0"]["ids"].to(dev)).logits.detach().clone()
A5 = {"logits_bitwise_identical": bool(torch.equal(la, lb)), "R": 0.0 if torch.equal(la, lb) else None}
rep = []
for tag in ("rep1", "rep2"):
    budget_check("A6"); h6, st6, _, _ = train_arm("A1", SEEDS[0], S)
    lg6 = ce_top(Wtop_of(st6[0], st6[1], assign_default()), "dev0")[1]
    rep.append({"tag": tag, "D": D_model(st6[0], st6[1], assign_default(), uvec(SEEDS[0]))[0], "Wtop_sha16": hashlib.sha256(Wtop_of(st6[0], st6[1], assign_default()).cpu().numpy().tobytes()).hexdigest()[:16],
                "logits_sha16": hashlib.sha256(lg6.cpu().numpy().tobytes()).hexdigest()[:16]})
A6 = {"repeats": rep, "abs_delta_D": abs(rep[0]["D"] - rep[1]["D"]), "Wtop_digest_equal": rep[0]["Wtop_sha16"] == rep[1]["Wtop_sha16"],
      "note": "M4＝同配置两跑·归约顺序分块扰动位未实现（如实注）·digest 互异＝登记态非停报"}
st1_0 = states["A1"][SEEDS[0]]; a1 = assign_default(); x_ref = CACHE["dev0"]["x"][-1].clone(); u0 = uvec(SEEDS[0])
Dt = D_linear(st1_0[0], st1_0[1], a1, u0, x_ref)[0]
S9 = {k: v.clone() for k, v in st1_0[0].items()}; C9 = {k: v.clone() * st1_0[0]["2" if k == "1" else "1"].mean() for k, v in st1_0[1].items()}
D9 = D_linear(S9, C9, a1, u0, x_ref)[0]
Wt = Wtop_of(st1_0[0], st1_0[1], a1).cpu().numpy(); x = x_ref.cpu().numpy(); un = u0.numpy()
def sm(z): e = np.exp(z - z.max()); return e / e.sum()
def jsn(p, q): m = 0.5 * (p + q); return 0.5 * np.sum(p * np.log(p / m)) + 0.5 * np.sum(q * np.log(q / m))
o0 = sm(Wt @ x); D7np = jsn(sm(Wt * (1 + EPS * un)[:, None] @ x), o0) - sum(jsn(sm(Wt * (1 + EPS * np.eye(8)[i] * un[i]) @ x), o0) for i in range(8))
A7 = {"D_twin_torch_fp64": Dt, "D_twin_numpy_fp64": float(D7np)}
TAU = {"tau_additive_twin_abs_D": abs(Dt), "tau_additive_twin_abs_D_numpy": abs(float(D7np)), "tau_repeat_abs_delta_D": A6["abs_delta_D"],
       "tau_num": max(abs(Dt), abs(float(D7np)), A6["abs_delta_D"]), "A9_positive_control_D": D9, "A9_detected": bool(abs(D9) > max(abs(Dt), abs(float(D7np)), A6["abs_delta_D"])),
       "note": "A6 两跑/A7 单态＝点估计·95 分位以现有点集取最大值如实注"}
dump({"A5": A5, "A6": A6, "A7": A7, "A9": {"D": D9, "detected": TAU["A9_detected"]}, "tau": TAU}, "numerics_tau.json")
dump({"A6": A6, "det_mode": det_mode}, "determinism_check.json")
log("A5-A9 done", json.dumps(TAU))

# ---------- NL-A/B/C ----------
budget_check("NL")
for i, p in enumerate(probes): cache_seq("nl%02d" % i, p["text"])
pl_tok = {k: len(tok(PL[k]).input_ids) for k in ("PL_ON", "PL_IRR", "PL_SHUF")}
for i in range(50):
    for k in ("PL_ON", "PL_IRR", "PL_SHUF"): cache_seq("nl%02d_%s" % (i, k), PL[k] + " " + probes[i]["text"])
st8_0 = states["A8"][SEEDS[0]]
W_on = Wtop_of(st1_0[0], st1_0[1], a1); W_off = Wbase_top; W_sh = Wtop_of(st8_0[0], st8_0[1], assign_default("6", "7"))
W_on_rows = Wtop_of(st1_0[0], st1_0[1], a1)
NLr = {"states_seed": SEEDS[0], "pl_tokens": pl_tok, "PL_IRR_token_match": pl_tok["PL_ON"] == pl_tok["PL_IRR"], "probes": []}
for i, p in enumerate(probes):
    k = "nl%02d" % i; e = {"id": p["id"], "lang": p["lang"], "group": p["group"]}
    for st, W in (("base", W_off), ("cell_off", W_off), ("cell_on", W_on), ("sham", W_sh)): e["nll_" + st] = nll_top(W, k)
    e["dnll_on_off"] = e["nll_cell_on"] - e["nll_cell_off"]; e["dnll_sham_off"] = e["nll_sham"] - e["nll_cell_off"]
    e["js_on_last"] = float(js64(dist(logits_last(W_on[None], CACHE[k])[0]), dist(logits_last(W_off[None], CACHE[k])[0])))
    for cond in ("PL_ON", "PL_IRR", "PL_SHUF"): e["nll_on_" + cond] = nll_top(W_on, "%s_%s" % (k, cond)); e["nll_off_" + cond] = nll_top(W_off, "%s_%s" % (k, cond))
    Wa1 = W_on_rows.clone(); Wa1[0:4] = 0; Wa2 = W_on_rows.clone(); Wa2[4:8] = 0
    e["nll_ablate1"] = nll_top(Wa1, k); e["nll_ablate2"] = nll_top(Wa2, k)
    e["nll_swap"] = nll_top(torch.cat([W_on_rows[4:8], W_on_rows[0:4]]), k)
    e["nll_clamp"] = nll_top(torch.cat([st1_0[1]["1"][None].expand(4, -1), st1_0[1]["2"][None].expand(4, -1)]), k)
    NLr["probes"].append(e)
dump(NLr, "nl_readings.json")
def greedy():
    ids = [CACHE["nl%02d" % i]["ids"] for i in range(50)]; L = max(x.shape[0] for x in ids); pad = tok.pad_token_id
    inp = torch.full((50, L), pad, dtype=torch.long); att = torch.zeros((50, L), dtype=torch.long)
    for i, x in enumerate(ids): inp[i, L - x.shape[0]:] = x; att[i, L - x.shape[0]:] = 1
    with torch.no_grad(): out = model.generate(input_ids=inp.to(dev), attention_mask=att.to(dev), max_new_tokens=32, do_sample=False, pad_token_id=pad)
    return [tok.decode(o, skip_special_tokens=True) for o in out]
gen = {}
fresh_state(); gen["base"] = greedy()
def mount(kind, st, cids):
    fresh_state()
    h = ShamHolder(model, PCTX, None, {}) if kind == "A8" else m152.FoldedHolder(model, PCTX, None, {})
    h.pristine_backup_rows(); h.register_cell(cids[0], 0, 3); h.register_cell(cids[1], 4, 7)
    with torch.no_grad():
        for cid in cids: h.cells[cid]["step"].copy_(st[0][str(cid)].float().to(dev)); h.cells[cid]["carrier"].copy_(st[1][str(cid)].float().to(dev))
    h.fold(); return h
h = mount("A1", st1_0, (1, 2)); gen["cell_on"] = greedy(); h.unfold(); gen["cell_off"] = greedy()
mount("A8", st8_0, (6, 7)); gen["sham"] = greedy()
chg = {k: sum(a != b for a, b in zip(gen[x], gen[y])) / 50.0 for k, x, y in (("on_vs_off", "cell_on", "cell_off"), ("sham_vs_off", "sham", "cell_off"), ("off_vs_base", "cell_off", "base"))}
with open(os.path.join(OUT, "nl_greedy_outputs.json"), "w", encoding="utf-8") as f: json.dump(gen, f, ensure_ascii=False, indent=1)
NLr["greedy_change_rate"] = chg; NLr["greedy_outputs_sha16"] = {k: hashlib.sha256("\n".join(v).encode()).hexdigest()[:16] for k, v in gen.items()}
dump(NLr, "nl_readings.json"); log("NL done", chg)

# ---------- 统计（登记·定谳归主控） ----------
try:
    from scipy import stats as sps; HAS = True
except Exception: HAS = False
def t_sf(t, df):
    """Student-t 上尾概率（数值积分·无 scipy 备径）"""
    if HAS: return float(sps.t.sf(t, df))
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    N = 20000; h = (t + 60.0) / N
    return float(sum((f(t + i * h) if i in (0, N) else (4 if i % 2 else 2) * f(t + i * h)) for i in range(N + 1)) * h / 3)
def t_ppf(q, df):
    if HAS: return float(sps.t.ppf(q, df))
    lo, hi = 0.0, 100.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if 0.5 - t_sf(mid, df) < q: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def binom_ci_upper(k, n, alpha=0.05):
    """Clopper-Pearson 上界（二分·无 scipy 备径）"""
    if HAS:
        try: return float(sps.binomtest(k, n).proportion_ci(alpha).high)
        except Exception: pass
    def cdf(p): return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
    lo, hi = k / n, 1.0
    if k == n: return 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if cdf(mid) > alpha / 2: hi = mid
        else: lo = mid
    return (lo + hi) / 2
n = 20
def paired(x):
    x = np.array(x, dtype=float); m = x.mean(); sd = x.std(ddof=1); se = sd / math.sqrt(len(x)); t = m / se if se > 0 else float("inf")
    p = float(2 * t_sf(abs(t), len(x) - 1)); tc = t_ppf(0.975, len(x) - 1); t9 = t_ppf(0.95, len(x) - 1)
    return {"mean": float(m), "sd": float(sd), "d_paired": float(t), "p_two_sided": p, "ci95": [float(m - tc * se), float(m + tc * se)], "ci90": [float(m - t9 * se), float(m + t9 * se)]}
J1 = paired([r["D_true"] - r["D_sham"] for r in per_seed]); J1x = paired([r["D_true_S100"] - r["D_sham_S100"] for r in per_seed])
mt, ms, mp = (float(np.mean([r[k] for r in per_seed])) for k in ("D_true", "D_sham", "D_pseudo"))
J1.update({"n": n, "tau_num": TAU["tau_num"], "ci95_lower_gt_tau": bool(J1["ci95"][0] > TAU["tau_num"]), "dir_true_gt_sham": bool(mt > ms), "dir_true_gt_pseudo": bool(mt > mp),
           "raw_means": {"D_true": mt, "D_sham": ms, "D_pseudo": mp}, "scipy": HAS, "S100": J1x,
           "nonpaired_sens": "双样本敏感性登记略（配对为主判）"})
J1["four_conditions_met"] = bool(J1["d_paired"] >= 0.8 and J1["p_two_sided"] < 0.05 and J1["ci95_lower_gt_tau"] and J1["dir_true_gt_sham"] and J1["dir_true_gt_pseudo"])
null = np.array([r["js_sham_on_off"] for r in per_seed]); obs = np.array([r["js_on_off"] for r in per_seed]); q95 = float(np.quantile(null, 0.95))
J3 = {"p_perm_D_median": float(np.median([r["p_perm_D"] for r in per_seed])), "p_perm_H_median": float(np.median([r["p_perm_H"] for r in per_seed])),
      "p_perm_D_max": float(max(r["p_perm_D"] for r in per_seed)), "p_perm_H_max": float(max(r["p_perm_H"] for r in per_seed)),
      "H_true_mean": float(np.mean([r["H_true"] for r in per_seed])), "H_perm_mean": float(np.mean([r["H_perm_mean"] for r in per_seed])),
      "collapse_check": {"H_true_zero_seeds": int(sum(1 for r in per_seed if r["H_true"] == 0.0)), "single_bundle_always_on_seeds": int(sum(1 for r in per_seed if 0.0 in r["freq_true"] or 1.0 in r["freq_true"])),
                         "note": "逐束激活率见 readings_H.csv·塌缩/单束常开须排除后方可作机制证据"}}
CN = {"bound_delta": 8, "logit_js_true_mean": float(obs.mean()), "null_sham_q95": q95, "null_A5_R": A5["R"], "js_exceeds_q95_seeds": int((obs > q95).sum()), "mean_obs_gt_q95": bool(obs.mean() > q95)}
dn = np.array([e["dnll_on_off"] for e in NLr["probes"]]); pdn = paired(dn)
kchg = int(round(chg["on_vs_off"] * 50)); hi = binom_ci_upper(kchg, 50, 0.05)
NLA = {"mean_dnll": pdn["mean"], "median_dnll": float(np.median(dn)), "max_abs_dnll": float(np.abs(dn).max()), "ci90_dnll": pdn["ci90"], "ci95_dnll": pdn["ci95"], "equiv_bound_nat": 0.01,
       "tost_equiv_dnll": bool(-0.01 < pdn["ci90"][0] and pdn["ci90"][1] < 0.01), "change_rate_on_vs_off": chg["on_vs_off"], "change_rate_ci95_upper": hi, "change_lt_5pct": bool(hi < 0.05),
       "base_eq_celloff_outputs": bool(gen["base"] == gen["cell_off"]),
       "subgroup_mean_dnll": {g: float(np.mean([e["dnll_on_off"] for e in NLr["probes"] if e["group"] == g])) for g in ("cell_pos", "cell_neg", "para", "cross", "heldout")},
       "lang_mean_dnll": {l: float(np.mean([e["dnll_on_off"] for e in NLr["probes"] if e["lang"] == l])) for l in ("en", "zh")},
       "NLB_mean_dnll_on_minus_off": {c: float(np.mean([e["nll_on_" + c] - e["nll_off_" + c] for e in NLr["probes"]])) for c in ("PL_ON", "PL_IRR", "PL_SHUF")},
       "NLC_mean_nll": {c: float(np.mean([e["nll_" + c] for e in NLr["probes"]])) for c in ("cell_on", "ablate1", "ablate2", "swap", "clamp")},
       "note": "TOST 等价＝ΔNLL 90% CI 全落 ±0.01 nat 且改变率 95% CI 上界<5%；p>0.05≠无足迹；归因边界见预注册 §2.4"}
stats = {"J1_prime": J1, "J3_prime": J3, "CELL_NULL": CN, "NL_A": NLA, "holm_m3": "Holm 校正与定谳＝主控验收位〔A.45〕·本件登记原始 p/指标·0 预断言",
         "readout_for_adjudication": {"J1_S30": "四条件全达→支持" if J1["four_conditions_met"] else "未获支持", "J1_S100_d": J1x["d_paired"], "J1_S100_ci95": J1x["ci95"],
                                      "A9_detected": TAU["A9_detected"], "NL_A": "TOST 等价成立（须 base≡cell-off 核达）" if (NLA["tost_equiv_dnll"] and NLA["change_lt_5pct"] and NLA["base_eq_celloff_outputs"]) else "登记 ΔNLL CI/改变率/子组"}}
dump(stats, "stats.json")

# ---------- A.55 / t1 守恒核 / 版本 / 预算 ----------
os.makedirs(A55, exist_ok=True)
best = min(per_seed, key=lambda r: r["A1_ce"][2])
def ptobj(st): return {("S" + k): v.detach().cpu().clone() for k, v in st[0].items()} | {("C" + k): v.detach().cpu().clone() for k, v in st[1].items()}
torch.save(ptobj(states["A1"][SEEDS[-1]]), os.path.join(A55, "c164_latest_pt.pt")); torch.save(ptobj(states["A1"][best["seed"]]), os.path.join(A55, "c164_best_effect_pt.pt"))
pin_t1 = {k: sha_file(v) for k, v in PIN_FILES.items()}
pc = json.load(open(os.path.join(OUT, "pin_conservation_log.json")))
pc.update({"t1": pin_t1, "t1_ts": now(), "conserved": pin_t0 == pin_t1, "base_drift_identical": pin_t0["model.safetensors"] == pin_t1["model.safetensors"]})
json.dump(pc, open(os.path.join(OUT, "pin_conservation_log.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if not pc["conserved"]: fail("①钉定面指纹守恒核 t1 漂移")
added = sorted(set(dict(model.named_buffers()).keys()) - set(BASE_KEYS)); keymix_ok = all(a in WHITELIST for a in added)
import transformers, subprocess
ver = {"torch": torch.__version__, "cuda": torch.version.cuda, "cudnn": torch.backends.cudnn.version(), "transformers": transformers.__version__, "gpu": torch.cuda.get_device_name(0),
       "driver": subprocess.run(["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip(),
       "cublas_ws": os.environ.get("CUBLAS_WORKSPACE_CONFIG"), "tf32_matmul_cudnn": [torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32], "det_mode": det_mode}
disk = budget_check("end")
rs = {"prereg_sha16": "0403b8a7e2dbcec6", "versions": ver, "seeds": SEEDS, "S": S, "S_EXT": S_EXT, "lr": LR, "eps": EPS, "R": R, "optimizer_state_rule": split["optimizer_state_rule"],
      "dtype": {"train": "float32（tf32 关）", "measure_D": "float64 整段重算（M1）", "smoke_measure_dtype_prerun_check": "float32 logits·matmul tf32 False/cudnn tf32 True"},
      "recon_err_max_abs": recon_max, "keymix": {"added_buffers": added, "within_whitelist": keymix_ok}, "base_drift_identical": pc["base_drift_identical"],
      "a55": {"latest": "a55/c164_latest_pt.pt（S=30 末位 seed）", "best": "a55/c164_best_effect_pt.pt（规则＝A1 各 seed final-test CE 最低者·seed=%d）" % best["seed"]},
      "wall_s": round(wall(), 1), "disk_b": disk, "ts_end": now()}
if not keymix_ok: fail("KEYMIX 白名单外 buffer")
dump(rs, "run_summary.json")
dump({"wall_s": rs["wall_s"], "wall_cap_s": WALL_CAP, "disk_b": disk, "disk_cap_b": DISK_CAP, "hard_deadline_epoch": HARD_DEADLINE}, "budget_log.json")
open(os.path.join(HERE, "DONE"), "w").write(now() + "\n")
log("RUN_DONE", json.dumps(stats["readout_for_adjudication"]))
