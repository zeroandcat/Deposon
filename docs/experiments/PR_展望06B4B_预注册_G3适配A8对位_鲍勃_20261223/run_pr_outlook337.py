#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队318 G3 运行器 A8 sham 前向对位修订（run_pr_outlook318.py·第 474 例·鲍勃-实验分析师·纯案头落码·非读数干跑）

关系如实列：
  * 派生源＝队313 run_pr_outlook313.py（89960b28bc046f2b·原件 0 触）：本件由其派生·启动核其指纹（漂移 rc=2）；
    **仅训练面折叠前向段（train_arm 内 folded 闭包）按源件对位改写**·并撤干跑专用 sham 微扰·其余段逐字同源（diff 见对位差异表）。
  * 对位真源（第 2 轮形制·冻结草案「臂承第 2 轮形制」所指）＝run_pr_cell_r2_299.py（ada106f149937e87·只读）：
      A1 真束＝FoldedHolder._fold_forward 替换式  Weff[0:8] = s_i·c_k           （成员行被 s·c 取代）
      A8 sham＝ShamHolder._fold_forward  加性式    Weff[0:8] = W_pristine[0:8] + s_i·c_k（假挂载·原行保留）
    313 件两臂同为加性式（仅换束键 1/2↔6/7·行指派同构）→A8 与 A1 数学同构·D_true≡D_sham。本件恢复源件两式。
  * 判据/门值/判死线/τ/读出（Wtop_of／D_model／NL）口径 0 改。

关系如实列：
  * 底本＝队295 运行器骨架 run_pr_outlook295.py（eb72b753e5817f5e·原件 0 触）：启动即核骨架指纹后按路径装载，
    **冻结判据值／三态机械核／CP 95%／自检件一律复用骨架对象（0 改写 0 复制漂移）**；本件仅补 GPU 计算段适配件。
  * 计算段形制参考（只读）＝run_pr_cell_r2_299.py（ada106f149937e87·M1 fp64 缓存读出／A9 注入对／判死线）＋
    mig_seg3.py（366a0369fb82ea7a·模型载入与指纹钉形制）。
  * **判据/门值/判死线/τ 口径 0 改**：J1′ 四条件·J-CELL-1·A9 门（κ*=1.0·gate_mult=10）·SEEDS2·S=30·R=1999 全取骨架常量。
  * **fp64 全链对照段处置〔主控钉定②·席侧自择〕＝径甲「逐层重算」为默认**：按解码层逐层升 fp64→前向→回落原 dtype
    （残差流全程 fp64·层间 0 降精度）·常驻显存＝单层 fp64＋norm/lm_head fp64·**0 整模型 fp64 深拷贝**（4B≈29.95 GB＞24 GB 位消除）。
    理由一行＝显存面可达且保留 GPU 读出速度；径乙「移 CPU」（--fp64-mode cpu·整模型 fp64 副本置 CPU）同件落码为备径。
    「按降项序略去」＝末位·本件 0 实现·须经偏离披露件呈主控。
  * **分段续跑〔主控钉定①〕**＝seg_plan 4×10 seed·段末原子落盘（临时件＋os.replace）·续跑校验（已完成段文件 sha16 核·
    不合 fail-loud rc=2·0 静默重跑）·全段齐方一次出三态（缺段＝rc=4 断点态·0 出口三态）·--remain-s 规划门改段级
    （余量→可容纳段数计划·登记 0 拒跑 0 降档 0 空等）·**0 嵌开机窗硬帽派生自停〔A.59〕**。
  * 后端：`--backend synthetic --profile tiny`＝CPU 干跑（本地随机初始化 tiny Qwen3 结构·合成文本·显式「非读数」）；
    `--backend cuda`＝真机面（本窗 0 GPU·**待有卡窗冒烟**·cuda 不可达即 rc=2·0 冒充）。
  * 0.6B 六项增段（PR-02/03/04/05/07/11）＝段表已载·计算段为显式桩 rc=2（指标束/题集/语料/迹与形状定义须逐字承散件与
    定稿件·本窗未取源）·训练/读出/fp64/NL 机器与 PR-01 共用·如实列「未达位」。
出口：rc=0 三态之一（support／dead／underdetermined）；rc=2 受阻 fail-loud；rc=3 规划门拒点火；rc=4 段未齐（断点·非三态）。

队333 修订（run_pr_outlook333.py·鲍勃-实验分析师·纯案头·原件 318 件 0 触）：
  * D1 cuda 径 Machine 未置 self.dev（318 件 L156 仅合成径置 cpu·L207/L270/L272/L274/L281/L285/L346/L348/L380 引用）→cuda 分支置 "cuda"；
  * D2 digest() 对设备张量 .numpy()→先 .cpu()（字节面 0 变）；
  * D3 τ_num 段 Wtop_of／CACHE x 的 .numpy()→先 .cpu()（数值面 0 变）；
  * D3b 与 D3a 同行（; 分隔）→D3 行 0 加行尾注释（首版行尾注释吞其后语句·合成径干跑 rc=1 检出·已撤回重制）；
  * D4 D_pseudo 段 delta／零行置 M.dev（与 Wbase_top 同设备·数值面 0 变）。
  判据/门值/判死线/τ/seed/步数/n/估时口径 0 改；真 cuda 冒烟锚待下一开机帧机上实证（本地 CPU 假 tok 通路验证 ≠ 真机验证）。

队346 修订（run_pr_outlook334.py·鲍勃-实验分析师·纯案头·r333 件 0 触）＝fp64 重建核自检参照位修订（甲径·消源）：
  * 题源＝队335 机2 真机 C3.log「FAIL-LOUD rc=2: fp64 重建核失配 2.569e-06」（容差 1e-6·L520 同）；
  * E1 重建核参照位：原＝模型出口 out.logits（CausalLM.forward 末位·若库版含出口单精度转型则把转型舍入计入失配）→
       改＝lm_head 模块 fp64 输出（出口转型前·hook 捕获）；容差 1e-6／判据／门值／判死线／读数口径 0 改；
  * E2 模型出口对照改为仅诊断字段（recon_err_vs_model_out_ungated·0 入门）＋max_abs_logit／max_abs_idx 诊断字段；
  * 本地 CPU tiny 通路（transformers 5.26.0）未复现 2.57e-06 量级＝该库版无出口转型；机面库版未在档→
       真机首证＝下一开机帧 S5a（门过＝消源成立；门仍不过＝假设证伪·诊断字段定位·fail-loud 停）；
  * 径乙（容差改先验 dtype 界）0 取＝舍入源非数据类型固有（bf16 权重两径同经 fp64 升精·0 贡献）。

队350 修订（run_pr_outlook335.py·鲍勃-实验分析师·r334 件 0 触·仅诊断面·门行/容差/判据/读数口径 0 改）：
  * 题源＝队349 真机 C3 r334 起 28 s「FAIL-LOUD rc=2: fp64 重建核失配 2.569e-06」（与 r333 同值）·诊断字段因先 fail 后落盘丢失；
  * F1 诊断先落盘：S5a 门判定前把 fp64_chain_reference＋逐缓存诊断表原子写 --out/s5a_fp64_diag.json（fsync·pass/fail 两路都落）；
  * F2 增诊断变体（仅诊断·0 入门）：recon_libnorm＝库 RMSNorm 同一代码路径（m.model.norm 临时升 fp64）／recon_f32var＝显式 fp32 方差复刻／
       recon_rel＝相对误差／dtype 与 TF32·matmul precision·torch/CUDA 版本登记；
  * F3 席侧增列（仅诊断·主控问询单未列·如实注）：recon_pure64＝纯 fp64 方差复刻／recon_fullseq＝整序列过库 norm 后取末位（形状位）；
  * 本件未经真机点火（队350 点火截止前未落成＝0 点火）·合成径干跑≠真机验证。

队351 修订（run_pr_outlook336.py·鲍勃-实验分析师·纯案头·r335 件 0 触）＝fp64 重建核门核形状对齐（径甲·主控定谳＝回执_主控_队352验收 §二.3·kimi 回单同向）：
  * 题源＝r335 真机诊断件（56 位）：recon_fullseq 全位 ≤2.13e-14·单行形状变体 15 位 e-06（max 2.569e-06）＝门核两侧 norm 调用形状不对称
       （参照＝lm_head 对整序列调用＝norm 多行形状；原门核＝norm64(hfin[-1][None]) 单行形状）；
  * G1 门核重建位改「整序列过库 RMSNorm 代码路径后取末位」（与 r335 诊断字段 recon_fullseq 同一算式＝门值即 recon_fullseq）；
  * G2 单行形状变体降为诊断字段 recon_lastrow（原门值·0 入门·保留落盘）；recon_err_vs_model_out_ungated／recon_rel 沿用单行变体（仅诊断·0 改）；
  * G3 增 1 诊断字段族 recon_gate_ele_*（门值位对参照逐元素绝对差·全词表全缓存位·逐元素向量另存 s5a_gate_ele_diff.pt·先落盘后判门·非门）
       〔主控〔队353 验收 §二.3〕增列⑦·kimi Q4 残余风险收尾核〕；
  * G4 自核门〔增列⑥·仅合成径干跑〕：门值位对参照逐位差须全 ≤1e-14 方过（形状一致化逐位回核）·不达 fail-loud rc=2；
  * **容差 1e-6／门值／判据／判死线／读数口径 0 改**；相对界 recon_rel 不入门 0 增（主控钉·不采）；
  * 形状注明〔增列⑧·Q3〕：门核与参照＝整序列形状；实用位 logits_last（D_model／D_a9）＝单行形状·nll_top＝整序列形状（口径 0 改·仅注明）。
  * 本件未经真机点火·合成径干跑≠真机验证·真机复跑逐位回核＝队354。
"""
import argparse
import copy
import csv
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SKEL_DIR = os.path.join(os.path.dirname(HERE), "PR_展望06B4B_预注册_鲍勃_20261223")
SKEL_FILE = os.path.join(SKEL_DIR, "run_pr_outlook295.py")
SKEL_SHA16 = "eb72b753e5817f5e"
PIN_FILE = os.path.join(SKEL_DIR, "prereg_pins_队295_20261223.json")
RC_DONE, RC_FAIL, RC_GATE, RC_PENDING = 0, 2, 3, 4
SRC313_FILE = os.environ.get("G3_SRC313") or os.path.join(
    os.path.dirname(HERE), "PR_展望06B4B_预注册_G3适配_鲍勃_20261223", "run_pr_outlook313.py")
SRC313_SHA16 = "89960b28bc046f2b"


def check_src313():
    """[队318] 派生源指纹核：313 件缺位/漂移即 fail-loud（0 补造）。"""
    got = sha16(SRC313_FILE) if os.path.exists(SRC313_FILE) else None
    if got != SRC313_SHA16:
        fail("派生源 run_pr_outlook313.py 指纹漂移/缺位 %s!=%s（路径 %s·可用 G3_SRC313 指定）" % (got, SRC313_SHA16, SRC313_FILE))


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def load_skeleton():
    """装载队295 骨架（指纹核先行·漂移即 fail-loud）＝冻结判据与三态机械核的唯一源。"""
    got = sha16(SKEL_FILE) if os.path.exists(SKEL_FILE) else None
    if got != SKEL_SHA16:
        fail("骨架指纹漂移 %s!=%s" % (got, SKEL_SHA16))
    spec = importlib.util.spec_from_file_location("outlook_skeleton_295", SKEL_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def atomic_write(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def jdump(obj, path):
    atomic_write(path, json.dumps(obj, ensure_ascii=False, indent=1, default=float))


def d_ci_nct(n, t_obs, conf=0.95):
    """配对 d 的 95% 区间＝非中心 t 反演（R2-5 口径·scipy.nct）·d_ci=δ/√n。
    [队392 修订·本件唯一函数改动·r336 原件 0 触·生效采认归主控] 根因（r336）＝两段二分尾概率取 1-a（应取 a）：
      sf(t|δ) 随 δ 单调增、cdf(t|δ) 随 δ 单调减；首步 mid=0 处 sf(t|0)≈p/2＜0.975 → 下界段 hi=0·
      其后谓词在 [−50,0] 恒假 → hi→lo=−50；上界段同理 → 两端同为 −50/√n（边界值·非区间）。
    正确口径：下界 δ_L 解 sf(t|δ_L)=a（≡cdf(t|δ_L)=1-a）·上界 δ_U 解 cdf(t|δ_U)=a（≡sf(t|δ_U)=1-a）。
    搜索界 ±50 的单位＝δ（非中心量）·返回时 ÷√n；两端须在界内夹到根且 dl<du·否则 fail-loud（0 静默返回边界值）。"""
    from scipy import stats as sps
    df = n - 1
    a = (1 - conf) / 2
    lo, hi = -50.0, 50.0
    for _ in range(200):  # 下界 δ_L：sf(t|δ_L)=a·sf 随 δ 单调增 → 根在 δ<t 侧
        mid = (lo + hi) / 2
        if sps.nct.sf(t_obs, df, mid) > a:
            hi = mid
        else:
            lo = mid
    dl = (lo + hi) / 2
    lo, hi = -50.0, 50.0
    for _ in range(200):  # 上界 δ_U：cdf(t|δ_U)=a·cdf 随 δ 单调减 → 根在 δ>t 侧
        mid = (lo + hi) / 2
        if sps.nct.cdf(t_obs, df, mid) > a:
            lo = mid
        else:
            hi = mid
    du = (lo + hi) / 2
    if not (-50.0 < dl < du < 50.0):
        fail("d_ci_nct 反演未在 ±50(δ) 内夹到根·t=%.6g df=%d→区间不可计算（0 静默返回边界值）" % (t_obs, df))
    return dl / math.sqrt(n), du / math.sqrt(n)


def paired_prod(xs):
    from scipy import stats as sps
    n = len(xs)
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    if sd == 0:
        fail("配对差 sd=0·统计面不可计算（D_true≡D_sham 退化）")
    d = m / sd
    t = d * math.sqrt(n)
    p = float(2 * sps.t.sf(abs(t), n - 1))
    lo, hi = d_ci_nct(n, t)
    return {"n": n, "d_hat": d, "t_paired": t, "p_two_sided": p, "d_ci95_nct": [lo, hi], "ci_method": "非中心t反演(R2-5)"}


# ---------------- 机器面（模型／分词／挂载位） ----------------
class Machine:
    def __init__(self, a, log):
        self.a, self.log = a, log
        self.dry = a.backend == "synthetic"
        import torch
        import torch.nn.functional as F
        self.torch, self.F = torch, F
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        torch.backends.cudnn.benchmark = False
        self.register = {"backend": a.backend, "dryrun_non_reading": self.dry}
        if self.dry:
            from transformers import Qwen3Config, Qwen3ForCausalLM
            cfg = Qwen3Config(vocab_size=97, hidden_size=16, intermediate_size=32, num_hidden_layers=2,
                              num_attention_heads=2, num_key_value_heads=1, head_dim=8, max_position_embeddings=64)
            torch.manual_seed(0)
            self.model = Qwen3ForCausalLM(cfg).eval()
            self.dev = "cpu"
            self.register.update({"model": "本地随机初始化 tiny Qwen3 结构·非读数·0 权重下载", "config": "tiny(hidden16/inter32/L2/V97)"})
            self.texts = {"train": ["carrier step buffer binds rows"] * 4,
                          "dev": ["dev probe %d carrier rows" % i for i in range(8)],
                          "probes": ["nl probe %d of habit carrier" % i for i in range(12)]}
            self.register["data"] = "合成文本·非读数"
        else:
            if not torch.cuda.is_available():
                fail("cuda 不可达＝真机面待有卡窗冒烟·0 冒充（本机 CPU 域）")
            if not (a.model_path and a.data_dir and a.model_sha16):
                fail("cuda 径须给 --model-path/--model-sha16/--data-dir（机上 config/权重/数据件实读登记·0 预填）")
            mf = sorted(f for f in os.listdir(a.model_path) if f.endswith(".safetensors"))
            got = {f: sha16(os.path.join(a.model_path, f)) for f in mf}
            if a.model_sha16 not in got.values():
                fail("底座权重指纹漂移 %s" % got)
            from transformers import AutoTokenizer, AutoModelForCausalLM
            dt = {"bf16": torch.bfloat16, "fp32": torch.float32}[a.load_dtype]
            self.model = AutoModelForCausalLM.from_pretrained(a.model_path, torch_dtype=dt).to("cuda").eval()
            self.dev = "cuda"   # [队333 修订·D1] cuda 径置 dev（318 件仅合成径置 cpu→机上 S1 冒烟锚 AttributeError·队320 C3.log）
            self.register.update({"model": a.model_path, "model_sha16": got, "load_dtype": a.load_dtype,
                                  "dtype_note": "bf16 载入＝席侧自择（4B fp32≈16 GB＋fp64 常驻≈5 GB 逼近 24 GB）·训练/读出精度面待冒烟重估"})
            self.texts = {k: json.load(open(os.path.join(a.data_dir, k + ".json"), encoding="utf-8")) for k in ("train", "dev", "probes")}
            self.register["data"] = {k: sha16(os.path.join(a.data_dir, k + ".json")) for k in self.texts}
            self.register["nvidia_smi_pre"] = [self.nvidia_smi() for _ in range(3)]
        m = self.model
        self.NL = m.config.num_hidden_layers
        self.lname = "model.layers.%d.mlp.down_proj" % (self.NL - 1)
        self.LIN = dict(m.named_modules())[self.lname]
        self.shape = tuple(self.LIN.weight.shape)
        self.register.update({"mount_site": self.lname, "num_hidden_layers": self.NL, "down_proj_shape": list(self.shape),
                              "state_dict_keys": len(m.state_dict()), "bundles": 2, "rows_per_bundle": 4, "top_rows": 8})
        self.orig_dtype = next(m.parameters()).dtype
        # fp64 常驻件（0 整模型深拷贝）：norm 副本＋lm_head 权重副本
        self.norm64 = copy.deepcopy(m.model.norm).to(torch.float64)
        for p in self.norm64.parameters():
            p.requires_grad_(False)
        self.lmw64 = m.get_output_embeddings().weight.detach().to(torch.float64).clone()
        self.Wbase_top = self.LIN.weight.detach()[0:8].to(torch.float64).clone()
        self.CACHE = {}
        self.pristine = self.LIN.weight.detach().clone()

    def nvidia_smi(self):
        try:
            return subprocess.run(["nvidia-smi", "--query-gpu=name,memory.used,memory.total", "--format=csv,noheader"],
                                  capture_output=True, text=True, timeout=20).stdout.strip()
        except Exception as e:
            return "nvidia-smi 不可得: %s" % type(e).__name__

    # ---- 分词（干跑＝确定性字符哈希桩·非真实分词器·非读数） ----
    def ids_of(self, s):
        if self.dry:
            return self.torch.tensor([[ord(c) % 96 + 1 for c in s][:60]], dtype=self.torch.long, device=self.dev)
        return self.tok(s, truncation=True, max_length=64, return_tensors="pt").input_ids.to(self.dev)

    # ---- 径甲：逐层重算 fp64 全链（残差流全程 fp64） ----
    def fp64_pass(self, ids):
        torch, F = self.torch, self.F
        m = self.model
        cap = {}
        handles = []
        layers = m.model.layers
        odt = {id(l): next(l.parameters()).dtype for l in layers}

        def pre_layer(mod, args, kwargs):
            a = list(args)
            a[0] = a[0].to(torch.float64)
            if len(a) > 1 and isinstance(a[1], tuple):
                a[1] = tuple(t.to(torch.float64) if self.torch.is_tensor(t) else t for t in a[1])
            mod.to(torch.float64)
            return tuple(a), kwargs

        def post_layer(mod, args, out):
            mod.to(odt[id(mod)])
            return out
        for l in layers:
            handles.append(l.register_forward_pre_hook(pre_layer, with_kwargs=True))
            handles.append(l.register_forward_hook(post_layer))
        handles.append(m.model.embed_tokens.register_forward_hook(lambda mod, i, o: o.to(torch.float64)))
        on, ol = m.model.norm, m.lm_head
        handles.append(on.register_forward_pre_hook(lambda mod, a: (a[0].to(torch.float64),)))
        handles.append(ol.register_forward_pre_hook(lambda mod, a: (a[0].to(torch.float64),)))
        on.to(torch.float64); ol.to(torch.float64)
        handles.append(ol.register_forward_hook(lambda mod, i, o: cap.__setitem__("lg_out", o.detach()[0, -1].to(torch.float64).clone())))   # [队346·E1] 参照位＝lm_head fp64 输出（出口转型前）
        handles.append(self.LIN.register_forward_pre_hook(lambda mod, a: cap.__setitem__("x", a[0].detach()[0].clone())))
        handles.append(layers[self.NL - 1].register_forward_hook(
            lambda mod, i, o: cap.__setitem__("hfin", (o[0] if isinstance(o, tuple) else o).detach()[0].clone())))
        try:
            with torch.no_grad():
                out = m(input_ids=ids)
        finally:
            for h in handles:
                h.remove()
            on.to(self.orig_dtype); ol.to(self.orig_dtype)
        cap["lg_fp32out"] = out.logits[0, -1].detach().to(torch.float64).clone()   # [队346·E2] 模型出口·仅诊断
        return cap, cap["lg_out"]

    def fp64_pass_cpu(self, ids):
        """径乙：整模型 fp64 副本置 CPU（4B≈32 GB 主存·机2 cgroup 120 GiB 可容·速度慢）·--fp64-mode cpu 备径。"""
        torch = self.torch
        if not hasattr(self, "m64"):
            self.fresh_state()   # 深拷贝前复位挂载态（0 复制折叠闭包）
            self.m64 = copy.deepcopy(self.model).to(torch.float64).to("cpu")
            for p in self.m64.parameters():
                p.requires_grad_(False)
        m = self.m64
        cap = {}
        h1 = dict(m.named_modules())[self.lname].register_forward_pre_hook(lambda mod, a: cap.__setitem__("x", a[0].detach()[0].clone()))
        h2 = m.model.layers[self.NL - 1].register_forward_hook(lambda mod, i, o: cap.__setitem__("hfin", (o[0] if isinstance(o, tuple) else o).detach()[0].clone()))
        h3 = m.lm_head.register_forward_hook(lambda mod, i, o: cap.__setitem__("lg_out", o.detach()[0, -1].to(torch.float64).clone()))   # [队346·E1]
        with torch.no_grad():
            out = m(input_ids=ids.to("cpu"))
        h1.remove(); h2.remove(); h3.remove()
        cap["lg_fp32out"] = out.logits[0, -1].detach().to(torch.float64).clone()   # [队346·E2]
        return cap, cap["lg_out"]

    def _lib_norm64(self, h):   # [队350·诊断 a] 库 RMSNorm 同一代码路径：m.model.norm 临时升 fp64·用毕复位（仅诊断）
        on = self.model.model.norm
        od = next(on.parameters()).dtype
        on.to(self.torch.float64)
        try:
            return on(h.to(self.torch.float64))
        finally:
            on.to(od)

    def cache_seq(self, key, text):
        torch, F = self.torch, self.F
        ids = self.ids_of(text)
        cap, logits_last = (self.fp64_pass_cpu(ids) if self.a.fp64_mode == "cpu" else self.fp64_pass(ids))
        x = cap["x"].to(self.dev); hfin = cap["hfin"].to(self.dev)
        y = F.linear(x, self.LIN.weight.detach().to(torch.float64))
        rec_last = self.norm64(hfin[-1][None].to(torch.float64)) @ self.lmw64.to(self.dev).T   # [队351·G2] 单行形状变体·降诊断字段（原门值·0 入门）
        h1 = hfin[-1][None].to(self.torch.float64); lmw = self.lmw64.to(self.dev); ref = logits_last.to(self.dev)
        eps_n = self.model.model.norm.variance_epsilon
        rec_lib = self._lib_norm64(h1) @ lmw.T   # [队350·诊断 a]
        hf32 = h1.to(self.torch.float32)   # [队350·诊断 b]
        rec_f32 = ((hf32 * self.torch.rsqrt(hf32.pow(2).mean(-1, keepdim=True) + eps_n)).to(self.torch.float64) * self.norm64.weight.to(self.dev)) @ lmw.T
        rec_64 = ((h1 * self.torch.rsqrt(h1.pow(2).mean(-1, keepdim=True) + eps_n)) * self.norm64.weight.to(self.dev)) @ lmw.T   # [队350·席侧增列·纯 fp64 方差]
        rec_full = self._lib_norm64(hfin.to(self.torch.float64))[-1][None] @ lmw.T   # [队350·席侧增列] [队351·G1] 整序列过库 RMSNorm 代码路径后取末位＝门值位（与参照 norm 调用形状同）
        gate_ele = (rec_full[0] - logits_last.to(self.dev)).abs()   # [队351·G3] 门值位对参照逐元素绝对差（全词表·仅诊断）
        if not hasattr(self, "_gate_ele"):
            self._gate_ele = {}
        self._gate_ele[key] = gate_ele.detach().to("cpu").clone()
        self.CACHE[key] = {"ids": ids[0].cpu(), "x": x, "y": y, "hpre": hfin - y, "T": int(ids.shape[1]),
                           "recon_lastrow": float((rec_last[0] - logits_last.to(self.dev)).abs().max()),   # [队346·E1→队351·G2] 单行形状变体·仅诊断 0 入门（参照位＝lm_head fp64 输出·容差 1e-6 不动）
                           "recon_err_vs_model_out_ungated": float((rec_last[0] - cap["lg_fp32out"].to(self.dev)).abs().max()),   # [队346·E2] 仅诊断（单行变体对模型出口）
                           "max_abs_logit": float(logits_last.to(self.dev).abs().max()), "max_abs_idx": int(logits_last.to(self.dev).abs().argmax()),
                           "recon_libnorm": float((rec_lib[0] - ref).abs().max()), "recon_f32var": float((rec_f32[0] - ref).abs().max()),   # [队350]
                           "recon_pure64": float((rec_64[0] - ref).abs().max()), "recon_fullseq": float((rec_full[0] - ref).abs().max()),
                           "recon_rel": float((rec_last[0] - ref).abs().max() / max(float(ref.abs().max()), 1e-300)),
                           "recon_gate_ele_absmax": float(gate_ele.max()), "recon_gate_ele_argmax": int(gate_ele.argmax()),   # [队351·G3] 门值位对参照逐元素绝对差·仅诊断
                           "recon_gate_ele_n_gt_1e-14": int((gate_ele > 1e-14).sum()), "recon_gate_ele_n_eq0": int((gate_ele == 0).sum()),
                           "dtype": {"hfin": str(hfin.dtype), "gate_fullseq": str(rec_full.dtype), "lastrow": str(rec_last.dtype), "ref": str(ref.dtype)}}   # [队351] rec→gate_fullseq/lastrow
        return self.CACHE[key]

    # ---- fp64 末位读出（承 299 件 M1·口径 0 改） ----
    # [队351·形状注明] 实用位 logits_last＝单行形状（norm64(h[-1][None])）·与门核/参照的整序列形状不同（口径 0 改·Q3 披露候选）
    def logits_last(self, Wtop, c, dy=None):
        F = self.F
        B = Wtop.shape[0]
        yt = self.torch.einsum("bij,tj->bti", Wtop.to(self.dev), c["x"][-1:]).clone()
        if dy is not None:
            yt[0, 0] = yt[0, 0] + dy
        h = c["hpre"][-1][None] + self.torch.cat([yt[:, 0], c["y"][-1, 8:][None].expand(B, -1)], dim=1)
        return self.norm64(h) @ self.lmw64.to(self.dev).T

    def dist(self, p):
        return self.F.softmax(p.to(self.torch.float64), dim=-1)

    def js64(self, p, q):
        p = p.clamp_min(1e-300); q = q.clamp_min(1e-300); mm = 0.5 * (p + q)
        kl = lambda a, b: (a * (a / b).log()).sum(-1)
        return 0.5 * kl(p, mm) + 0.5 * kl(q, mm)

    @staticmethod
    def assign_default():
        return [("1", i % 4) if i < 4 else ("2", i % 4) for i in range(8)]

    @staticmethod
    def _key(S_, a):
        ks = sorted(S_, key=int)
        return ks[0] if a == "1" else ks[1]   # 束键＝按数值序（A1＝1/2·A8 sham＝6/7·行指派同构）

    def Wtop_of(self, S_, C_, assign):
        return self.torch.stack([S_[self._key(S_, assign[i][0])][assign[i][1]] * C_[self._key(S_, assign[i][0])] for i in range(8)])

    def perturbed_states(self, S_, C_, assign, u):
        Sj = {k: v.clone() for k, v in S_.items()}
        for i in range(8):
            k = self._key(Sj, assign[i][0]); Sj[k][assign[i][1]] = Sj[k][assign[i][1]] * (1 + self.a.eps * float(u[i]))
        Ws = [self.Wtop_of(Sj, C_, assign)]
        for i in range(8):
            Si = {k: v.clone() for k, v in S_.items()}
            k = self._key(Si, assign[i][0]); Si[k][assign[i][1]] = Si[k][assign[i][1]] * (1 + self.a.eps * float(u[i]))
            Ws.append(self.Wtop_of(Si, C_, assign))
        return self.torch.stack(Ws)

    def D_model(self, S_, C_, assign, u, ckey="dev0"):
        c = self.CACHE[ckey]
        L = self.logits_last(self.perturbed_states(S_, C_, assign, u), c)
        d0 = self.dist(self.logits_last(self.Wtop_of(S_, C_, assign)[None], c)[0])
        Rr = self.js64(self.dist(L), d0)
        return float(Rr[0] - Rr[1:].sum()), [float(x) for x in Rr]

    def D_a9(self, S_, C_, assign, u, kappa, ckey="dev0"):
        c = self.CACHE[ckey]; uu = u.to(self.torch.float64)
        g = 0.5 * (float((uu ** 2).sum()) ** 2 - float((uu ** 4).sum()))
        yb = self.torch.einsum("ij,j->i", self.Wtop_of(S_, C_, assign), c["x"][-1].to(self.torch.float64))
        dy = kappa * g * (yb / 8.0)
        L = self.logits_last(self.perturbed_states(S_, C_, assign, u), c, dy)
        d0 = self.dist(self.logits_last(self.Wtop_of(S_, C_, assign)[None], c)[0])
        Rr = self.js64(self.dist(L), d0)
        Lx = self.logits_last(self.Wtop_of(S_, C_, assign)[None], c, dy)
        return float(Rr[0] - Rr[1:].sum()), {"g_u": g, "kappa": kappa, "dy_norm": float(dy.abs().max()),
                                             "js_xt_only_vs_base": float(self.js64(self.dist(Lx)[0], d0))}

    def D_linear(self, S_, C_, assign, u, x):
        """A7 严格可加线性读出孪生（joint−Σ8 单成员·数学恒 0）＝τ_num 分解件。"""
        Ws = self.perturbed_states(S_, C_, assign, u).to(self.torch.float64)
        o = self.F.softmax(Ws @ x.to(self.torch.float64), -1)
        ob = self.F.softmax(self.Wtop_of(S_, C_, assign).to(self.torch.float64) @ x.to(self.torch.float64), -1)
        r = self.js64(o, ob)
        return float(r[0] - r[1:].sum())

    def nll_top(self, Wtop, ckey):
        c = self.CACHE[ckey]; ids = c["ids"].to(self.dev)   # [队351·形状注明] nll_top＝整序列形状（与门核/参照同）
        h = c["hpre"] + self.torch.cat([c["x"].to(self.torch.float64) @ Wtop.to(self.torch.float64).T, c["y"][:, 8:]], dim=1)
        lg = self.norm64(h) @ self.lmw64.to(self.dev).T
        lp = self.F.log_softmax(lg[:-1], -1).gather(-1, ids[1:, None]).squeeze(-1)
        return float(-lp.mean())

    # ---- 训练面（承 299 件 FoldedHolder 形制·本件内联等价实现） ----
    def fresh_state(self):
        torch = self.torch
        for p in self.model.parameters():
            p.requires_grad_(False)
        self.LIN._forward_hooks.clear(); self.LIN._forward_pre_hooks.clear()
        self.LIN.forward = torch.nn.Linear.forward.__get__(self.LIN)
        with torch.no_grad():
            self.LIN.weight.copy_(self.pristine)

    def step_noise(self, seed):
        if not hasattr(self, "_noise"):
            self._noise = {}
        if seed not in self._noise:
            self._noise[seed] = self.torch.randn(2, 4, generator=self.torch.Generator(device="cpu").manual_seed(seed), dtype=self.torch.float64)
        return self._noise[seed]

    def train_arm(self, kind, seed, steps, train_ids, lr):
        torch = self.torch
        self.fresh_state(); torch.manual_seed(seed)
        cids = (6, 7) if kind == "A8" else (1, 2)
        holder = {"kind": kind, "cids": cids, "step": {}, "carrier": {}, "rows": {}}
        if kind == "A0":
            self.LIN.weight.requires_grad_(True); params = [self.LIN.weight]
        else:
            g = self.step_noise(seed); W = self.LIN.weight
            for j, cid in enumerate(cids):
                rows = slice(j * 4, j * 4 + 4)
                st = (1.0 + 1e-2 * g[j]).to(torch.float32).to(self.dev).clone().requires_grad_(True)   # step＝逐成员 4 值（承 299 件 digest 口径 step 全 8 值）
                ca = (W.detach()[rows].to(torch.float64).mean(0).to(torch.float32).clone()).requires_grad_(True)
                holder["step"][cid], holder["carrier"][cid], holder["rows"][cid] = st, ca, rows

            def folded(x, _h=holder):
                Wr = self.LIN.weight
                add = torch.cat([(_h["step"][c][:, None] * _h["carrier"][c][None, :]).to(Wr.dtype) for c in _h["cids"]], 0)
                if _h["kind"] == "A8":   # [队318 对位] sham＝假挂载加性式：pristine 成员行＋s_i·c_k（源件 299 ShamHolder._fold_forward）
                    top = Wr.detach()[0:8] + add
                else:                     # [队318 对位] A1 真束＝替换式：成员行＝s_i·c_k（源件 299/m152 FoldedHolder._fold_forward）
                    top = add
                return self.F.linear(x, torch.cat([top, Wr.detach()[8:]], 0), self.LIN.bias)
            self.LIN.forward = folded
            params = list(holder["step"].values()) + list(holder["carrier"].values())
        opt = torch.optim.SGD(params, lr=lr)
        last = None
        for st_i in range(1, steps + 1):
            out = self.model(input_ids=train_ids)
            loss = self.F.cross_entropy(out.logits[0, :-1].float(), train_ids[0, 1:])
            opt.zero_grad(set_to_none=True); loss.backward()
            with torch.no_grad():
                if kind == "A0":
                    self.LIN.weight.grad[8:, :] = 0.0
                gn = float(sum(float(p.grad.norm()) for p in params if p.grad is not None))
            if not (math.isfinite(float(loss)) and math.isfinite(gn)):
                fail("%s 非有限 seed=%d step=%d" % (kind, seed, st_i))
            opt.step(); last = float(loss)
        state = None
        if kind != "A0":
            state = ({str(k): holder["step"][k].detach().to(torch.float64).clone() for k in holder["cids"]},
                     {str(k): holder["carrier"][k].detach().to(torch.float64).clone() for k in holder["cids"]})
        return state, last, gn


def digest(state):
    ks = sorted(state[0], key=int)
    b = b"".join(state[0][k].detach().cpu().numpy().tobytes() + state[1][k].detach().cpu().numpy().tobytes() for k in ks)  # [队333 修订·D2]
    return hashlib.sha256(b).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--item", default="PR-01", choices=["PR-01", "PR-02", "PR-03", "PR-04", "PR-05", "PR-07", "PR-11"])
    ap.add_argument("--backend", default="synthetic", choices=["synthetic", "cuda"])
    ap.add_argument("--profile", default="tiny", choices=["tiny", "prod"])
    ap.add_argument("--n", type=int, default=40, choices=[20, 40])
    ap.add_argument("--segs", type=int, default=4, help="分段数（主控钉定＝4×10）")
    ap.add_argument("--max-segs", type=int, default=0, help="本次最多跑段数（0=全部未完段）")
    ap.add_argument("--remain-s", type=float, default=float("nan"))
    ap.add_argument("--enforce-plan-gate", action="store_true")
    ap.add_argument("--fp64-mode", default="layerwise", choices=["layerwise", "cpu"])
    ap.add_argument("--load-dtype", default="bf16", choices=["bf16", "fp32"])
    ap.add_argument("--model-path", default=""); ap.add_argument("--model-sha16", default=""); ap.add_argument("--data-dir", default="")
    ap.add_argument("--steps", type=int, default=30, help="S（主档 30·仅干跑可降）")
    ap.add_argument("--eps", type=float, default=1e-2)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    if a.profile != "tiny" and a.backend == "synthetic":
        fail("synthetic 后端仅 tiny 档")
    check_src313()
    sk = load_skeleton()
    pins = sk.load_pins(PIN_FILE)
    bad = sk.verify_pins(pins)
    if bad:
        fail("判据源钉漂移 %s" % bad)
    if a.item != "PR-01":
        fail("0.6B 增段 %s 计算段适配件未装载（指标束/题集/语料/迹与形状定义须逐字承散件与定稿件·本窗未取源）→rc=2·0 点火" % a.item)
    out = a.out or os.path.join(HERE, "dryrun_非读数", "PR01_%s_n%d_%d" % (a.backend, a.n, int(time.time())))
    os.makedirs(os.path.join(out, "sealed"), exist_ok=True)
    if os.path.exists(os.path.join(out, "run_summary.json")):
        fail("出口件 0 覆盖守卫：run_summary.json 已在档 %s" % out)
    os.chmod(os.path.join(out, "sealed"), 0o700)
    run_log = open(os.path.join(out, "run_log.txt"), "a", encoding="utf-8")
    t_all = time.time()
    summary = {"item": a.item, "backend": a.backend, "profile": a.profile, "n": a.n, "segs": a.segs,
               "n_tier": "判读主档" if a.n == 40 else "功效不足档·登记面·0 充 J-CELL-1 判读读数",
               "runner_sha16": sha16(os.path.abspath(__file__)), "derived_from_313_sha16": SRC313_SHA16, "a8_alignment": "A1 替换式／A8 加性式（源件 299 形制）", "skeleton_sha16": SKEL_SHA16, "prereg_pins": pins["files"],
               "fp64_mode": a.fp64_mode, "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "readings": "dryrun_非读数" if a.backend == "synthetic" else "readings"}
    sk.selfcheck(summary)
    _ci = d_ci_nct(40, 6.440546596217002)   # [队392 修订] CI 区间已知值自检 1 项：独立 brentq 离线复算值（n=40·r336 t 载值）
    _ci_ok = bool(abs(_ci[0] - 0.6309003877844179) < 1e-9 and abs(_ci[1] - 1.3971013191282369) < 1e-9 and _ci[0] < _ci[1])
    summary["selfcheck"]["ci95_known_value"] = _ci_ok
    if not _ci_ok:
        fail("自检：CI 区间已知值不合 %r" % (_ci,))
    run_log.write("PINS ok\n")
    # ---- 分段续跑计划（4×10）＋段级规划门 ----
    per = -(-a.n // a.segs)
    plan = [{"seg": i, "seeds": sk.SEEDS2[i * per:(i + 1) * per]} for i in range(a.segs) if i * per < a.n]
    est = {s[1]: s[3] for s in sk.STAGES_PR01}
    fixed = sum(v for k, v in est.items() if k not in ("main_loop_a1_a8_per_seed", "nl_per_seed"))
    per_seed = (est["main_loop_a1_a8_per_seed"] + est["nl_per_seed"]) / 40.0
    est_upper = pins["est_upper_s"]["PR-01"]["n%d" % a.n]
    man_path = os.path.join(out, "seg_manifest.json")
    man = json.load(open(man_path, encoding="utf-8")) if os.path.exists(man_path) else {"plan": plan, "segs": {}, "runner_sha16": summary["runner_sha16"]}
    if man["plan"] != plan or man["runner_sha16"] != summary["runner_sha16"]:
        fail("断点计划/运行器指纹与在档 manifest 不合·0 静默重跑")
    for i, rec in man["segs"].items():  # 续跑校验：已完成段 sha 核
        for fn, want in (("file", "sha16"), ("states", "states_sha16")):
            p = os.path.join(out, rec[fn])
            if not os.path.exists(p) or sha16(p) != rec[want]:
                fail("已完成段 %s 件 %s sha 不合·0 静默重跑" % (i, rec[fn]))
    todo = [p["seg"] for p in plan if str(p["seg"]) not in man["segs"]]
    seg_est = fixed + per_seed * per
    fits = None
    if not math.isnan(a.remain_s):
        fits = max(0, int((a.remain_s - fixed) // seg_est))
    max_segs = a.max_segs or (fits if fits is not None else len(todo))
    summary["plan_gate_pre_ignition"] = {"remain_s": a.remain_s, "est_upper_s_total": est_upper, "est_upper_s_per_seg": round(seg_est, 1),
                                         "segments_total": len(plan), "segments_done": len(plan) - len(todo), "segments_fit": fits,
                                         "segments_this_run": min(max_segs, len(todo)), "note": "段级规划面·仅点火前〔A.59〕·运行中 0 硬帽派生自停·0 拒跑 0 降档"}
    if a.enforce_plan_gate and fits is not None and fits == 0 and todo:
        fail("规划门：物理余量 %.0f s＜单段估时上限 %.0f s→0 点火" % (a.remain_s, seg_est), code=RC_GATE)
    # ---- 机器面 ----
    run_log.write("STAGE S0 load_model\n")
    M = Machine(a, run_log)
    if not M.dry:
        from transformers import AutoTokenizer
        M.tok = AutoTokenizer.from_pretrained(a.model_path, local_files_only=True)
    summary["register"] = M.register
    run_log.write("STAGE S1 smoke_anchor_s3\n")
    t0 = time.time(); walls = []
    train_ids = M.torch.cat([M.ids_of(t) for t in M.texts["train"]], dim=1)
    _, l_sm, _ = M.train_arm("A1", sk.SEEDS2[0], 3, train_ids, 1e-5)
    if not math.isfinite(l_sm):
        fail("冒烟锚 S=3 不达")
    M.fresh_state()
    walls.append({"stage": "S1", "wall_s": round(time.time() - t0, 3)})
    run_log.write("STAGE S5a fp64_cache\n")
    t0 = time.time()
    for i, t in enumerate(M.texts["dev"]):
        M.cache_seq("dev%d" % i, t)
    for i, t in enumerate(M.texts["probes"]):
        M.cache_seq("p%d" % i, t)
    recon_max = max(c["recon_fullseq"] for c in M.CACHE.values())   # [队351·G1] 门值＝recon_fullseq（整序列形状·与参照 norm 调用形状同）
    recon_max_lastrow = max(c["recon_lastrow"] for c in M.CACHE.values())   # [队351·G2] 单行形状变体·仅诊断
    summary["fp64_chain_reference"] = {"mode": a.fp64_mode, "recon_max_abs": recon_max, "n_cached": len(M.CACHE),
                                       "gate_variant": "fullseq〔队351·径甲 形状对齐〕＝recon_fullseq（整序列过库 RMSNorm 代码路径后取末位）",
                                       "recon_max_abs_lastrow_diag": recon_max_lastrow,
                                       "recon_max_gate_ele_absmax": max(c["recon_gate_ele_absmax"] for c in M.CACHE.values()),
                                       "shape_convention": {"gate_recon": "整序列形状（norm 多行）后取末位", "reference": "lm_head 对整序列调用（norm 多行形状）",
                                                           "logits_last_D_model_D_a9": "单行形状 norm64(h[-1][None])（口径 0 改·Q3 披露候选）",
                                                           "nll_top": "整序列形状（口径 0 改）"},
                                       "rev351": "门核形状对齐（径甲）·容差/门值/判据/判死线/读数口径 0 改·单行变体降诊断字段",
                                       "whole_model_fp64_copy": a.fp64_mode == "cpu",
                                       "reference": "lm_head 模块 fp64 输出（模型出口转型前）〔队346·E1〕",
                                       "recon_max_abs_vs_model_out_ungated": max(c["recon_err_vs_model_out_ungated"] for c in M.CACHE.values()),
                                       "max_abs_logit": max(c["max_abs_logit"] for c in M.CACHE.values()),
                                       "tol_abs": 1e-6, "rev346": "重建核参照位修订（甲径消源）·容差/判据/门值 0 改"}
    diag_fields = ("recon_fullseq", "recon_lastrow", "recon_libnorm", "recon_f32var", "recon_pure64", "recon_rel", "recon_err_vs_model_out_ungated",
                   "recon_gate_ele_absmax", "recon_gate_ele_argmax", "recon_gate_ele_n_gt_1e-14", "recon_gate_ele_n_eq0",
                   "max_abs_logit", "max_abs_idx", "dtype")   # [队350·F1/F2/F3] [队351·G2/G3] recon_err→recon_lastrow
    gate_ele_f = "s5a_gate_ele_diff.pt"
    M.torch.save(M._gate_ele, os.path.join(out, gate_ele_f))   # [队351·G3] 逐元素绝对差向量（全词表·全缓存位）·判门前落盘
    diag = {"rev350": "诊断先落盘（pass/fail 两路）·门行/容差/判据 0 改",
            "rev351": "门值＝recon_fullseq（整序列形状）·单行变体 recon_lastrow 仅诊断·逐元素差向量另存 %s" % gate_ele_f, "gate_ele_file": gate_ele_f,
            "gate_variant": "fullseq〔队351·径甲〕", "shape_convention": summary["fp64_chain_reference"]["shape_convention"],
            "selfcheck_gate_ele_max": max(c["recon_gate_ele_absmax"] for c in M.CACHE.values()),
            "written_before_gate": True, "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "fp64_chain_reference": summary["fp64_chain_reference"],
            "env": {"torch": M.torch.__version__, "cuda": M.torch.version.cuda, "allow_tf32_matmul": bool(M.torch.backends.cuda.matmul.allow_tf32),
                    "float32_matmul_precision": M.torch.get_float32_matmul_precision()},
            "per_cache": [dict([("key", k)] + [(f, c[f]) for f in diag_fields]) for k, c in M.CACHE.items()]}
    jdump(diag, os.path.join(out, "s5a_fp64_diag.json"))
    run_log.write("STAGE S5a diag written pre-gate recon_max=%.3e n=%d variant=fullseq lastrow_diag=%.3e ele_max=%.3e\n"
                  % (recon_max, len(M.CACHE), recon_max_lastrow, diag["selfcheck_gate_ele_max"]))
    if M.dry:   # [队351·G4] 自核门〔增列⑥·仅合成径干跑〕：形状一致化逐位回核·门值位对参照逐位差须全 ≤1e-14
        bad_pos = sorted(k for k, c in M.CACHE.items() if not (c["recon_fullseq"] <= 1e-14))
        run_log.write("SELFCHECK shape_align n=%d bad=%d\n" % (len(M.CACHE), len(bad_pos)))
        if bad_pos:
            fail("自核门⑥ 形状一致化逐位回核不达（合成径门值位对参照逐位差须全 ≤1e-14）%s" % bad_pos)
    if recon_max > 1e-6:   # 门行 0 改（容差 1e-6·判据族 0 改）
        fail("fp64 重建核失配 %.3e" % recon_max)
    walls.append({"stage": "S5a", "wall_s": round(time.time() - t0, 3)})
    u0 = M.torch.randn(8, generator=M.torch.Generator(device="cpu").manual_seed(sk.SEEDS2[0] + 7))
    asg = M.assign_default()
    # ---- S2 分段主环 ----
    run_segs = todo[:max_segs]
    for si in run_segs:
        seeds = plan[si]["seeds"]; t0 = time.time()
        run_log.write("STAGE S2 seg=%d start n=%d\n" % (si, len(seeds)))
        rows, states = [], {}
        for seed in seeds:
            _, _, _ = M.train_arm("A0", seed, a.steps, train_ids, 1e-5); M.fresh_state()
            st1, _, _ = M.train_arm("A1", seed, a.steps, train_ids, 1e-5); M.fresh_state()
            st8, _, _ = M.train_arm("A8", seed, a.steps, train_ids, 1e-5); M.fresh_state()
            if not M.torch.equal(M.LIN.weight.detach(), M.pristine):
                fail("A2 卸载后成员行未逐位恢复 seed=%d" % seed)
            dt, _ = M.D_model(st1[0], st1[1], asg, u0); ds, _ = M.D_model(st8[0], st8[1], asg, u0)
            gen = M.torch.Generator(device="cpu").manual_seed(sk.SEEDS2[0] + 11)
            delta = (a.eps * M.torch.nn.functional.normalize(M.torch.randn(8, M.shape[1], generator=gen, dtype=M.torch.float64), dim=1)).to(M.dev)  # [队333 修订·D4] 与 Wbase_top 同设备
            c0 = M.CACHE["dev0"]; d_base = M.dist(M.logits_last(M.Wbase_top[None], c0)[0])
            rj = float(M.js64(M.dist(M.logits_last((M.Wbase_top + delta)[None], c0)[0]), d_base))
            ri = 0.0
            for i in range(8):
                dd = M.torch.cat([delta[:i], M.torch.zeros(1, M.shape[1], dtype=M.torch.float64, device=M.dev), delta[i + 1:]])
                ri += float(M.js64(M.dist(M.logits_last((M.Wbase_top + dd)[None], c0)[0]), d_base))
            rows.append({"seed": seed, "D_true": dt, "D_sham": ds, "D_pseudo": rj - ri})
            states[seed] = {"A1": st1, "A8": st8}
            run_log.write("SEED %d done\n" % seed)
        # 段末原子落盘：段读数＋断点（临时件＋rename）
        seg_f = os.path.join(out, "sealed", "seg_%02d.json" % si); st_f = os.path.join(out, "sealed", "seg_%02d_states.pt" % si)
        jdump({"seg": si, "seeds": seeds, "rows": rows, "runner_sha16": summary["runner_sha16"]}, seg_f)
        M.torch.save(states, st_f + ".tmp"); os.replace(st_f + ".tmp", st_f)
        os.chmod(seg_f, 0o600); os.chmod(st_f, 0o600)
        man["segs"][str(si)] = {"file": os.path.relpath(seg_f, out), "sha16": sha16(seg_f), "states": os.path.relpath(st_f, out),
                                "states_sha16": sha16(st_f), "seeds": seeds, "ts": time.strftime("%Y-%m-%dT%H:%M:%S")}
        jdump(man, man_path)
        walls.append({"stage": "S2", "seg": si, "wall_s": round(time.time() - t0, 3)})
        run_log.write("STAGE S2 seg=%d committed\n" % si)
    done_all = len(man["segs"]) == len(plan)
    summary["stage_wall"] = walls
    if not done_all:
        summary["exit"] = {"status": "segments_pending", "segments_done": len(man["segs"]), "segments_total": len(plan),
                           "three_state": None, "note": "缺段＝0 出三态·rc=4 断点态·下窗自断点续"}
        jdump(summary, os.path.join(out, "run_summary_pending.json"))   # 断点态登记件·非出口件（出口件 run_summary.json 仅全段齐落盘）
        run_log.write("EXIT segments_pending %d/%d\n" % (len(man["segs"]), len(plan))); run_log.close()
        print("rc=4 segments_pending %d/%d out=%s" % (len(man["segs"]), len(plan), out))
        sys.exit(RC_PENDING)
    # ---- 全段齐：S3 直证核＋A9 判死线 → S4 置换 → S6 NL → S7 统计 ----
    rows, states = [], {}
    for p in plan:
        rec = man["segs"][str(p["seg"])]
        rows += json.load(open(os.path.join(out, rec["file"]), encoding="utf-8"))["rows"]
        states.update(M.torch.load(os.path.join(out, rec["states"]), weights_only=False))
    run_log.write("STAGE S3 s55_direct_check_tau_a9\n"); t0 = time.time()
    digests = [digest(M.train_arm("A1", sd_, a.steps, train_ids, 1e-5)[0]) for sd_ in (sk.SEEDS2[0], sk.SEEDS2[0], sk.SEEDS2[1])]
    M.fresh_state()
    s55 = {"same_seed_rerun_digest_equal": digests[0] == digests[1], "digest_seed0_vs_seed1_differ": digests[0] != digests[2]}
    if not (s55["same_seed_rerun_digest_equal"] and s55["digest_seed0_vs_seed1_differ"]):
        fail("§五.5 训练方差注入直证核不达 %s" % s55)
    # τ_num 分解（承 299 件 L664 口径·三件取最大）：线性孪生 torch／numpy 独立实现／A6 同态两读 ΔD
    import numpy as np
    _S0, _C0 = states[sk.SEEDS2[0]]["A1"]
    Wt = M.Wtop_of(_S0, _C0, asg).cpu().numpy().astype(np.longdouble); xx = M.CACHE["dev0"]["x"][-1].cpu().numpy().astype(np.longdouble); un = u0.to(M.torch.float64).numpy().astype(np.longdouble)
    _sm = lambda z: np.exp(z - z.max()) / np.exp(z - z.max()).sum()
    def _jsn(p_, q_):
        mm = 0.5 * (p_ + q_); return 0.5 * np.sum(p_ * np.log(p_ / mm)) + 0.5 * np.sum(q_ * np.log(q_ / mm))
    _o0 = _sm(Wt @ xx)
    _rr = [_jsn(_sm((Wt * (1 + a.eps * un)[:, None]) @ xx), _o0)] + [_jsn(_sm((Wt * (1 + a.eps * np.eye(8, dtype=np.longdouble)[i] * un[i])[:, None]) @ xx), _o0) for i in range(8)]
    tau_np = abs(float(_rr[0] - sum(_rr[1:])))
    tau_lin = abs(M.D_linear(*states[sk.SEEDS2[0]]["A1"], asg, u0, M.CACHE["dev0"]["x"][-1]))
    d_rep = abs(M.D_model(*states[sk.SEEDS2[0]]["A1"], asg, u0)[0] - M.D_model(*states[sk.SEEDS2[0]]["A1"], asg, u0)[0])
    D_int, m9 = M.D_a9(*states[sk.SEEDS2[0]]["A1"], asg, u0, sk.A9["kappa_star"])
    D_add, _ = M.D_a9(*states[sk.SEEDS2[0]]["A1"], asg, u0, 0.0)
    tau_num = max(tau_lin, tau_np, d_rep)
    a9_ok = bool(D_int >= sk.A9["gate_mult"] * tau_num and abs(D_add) <= tau_num * (1 + 1e-9))
    a9_skip = os.environ.get("G3_DRYRUN_SKIP_A9") == "1"   # 仅干跑验证下游段通路·生产径不可达（synthetic 外即拒）
    if a9_skip and a.backend != "synthetic":
        fail("G3_DRYRUN_SKIP_A9 仅限 synthetic 干跑")
    summary["numerics_tau"] = {"tau_additive_twin_abs_D": tau_lin, "tau_additive_twin_abs_D_numpy_longdouble": tau_np, "tau_repeat_abs_delta_D": d_rep,
                               "A9_gate_skipped_dryrun_only": a9_skip, "tau_num": tau_num, "A9_D_int": D_int, "A9_D_add": D_add,
                               "A9_detected": a9_ok, "kappa_star": sk.A9["kappa_star"], "gate_mult": sk.A9["gate_mult"], "s55": s55, "g_u": m9["g_u"]}
    walls.append({"stage": "S3", "wall_s": round(time.time() - t0, 3)})
    if not a9_ok and not a9_skip:
        jdump(summary, os.path.join(out, "run_summary.json"))
        fail("A9 阳性对照未检出（D_int=%.6g·门=%.6g）→D 有效性判死线·停于 NL 段前" % (D_int, sk.A9["gate_mult"] * tau_num))
    run_log.write("STAGE S4 a3_permutation_r1999\n"); t0 = time.time()
    import random as _rnd
    rn = _rnd.Random(sk.SEEDS2[0] + 99); perm = []
    for _ in range(1999):
        a_ = [("1", i % 4) if i < 4 else ("2", i % 4) for i in range(8)]
        rn.shuffle(a_); perm.append(a_)
    Dp = [M.D_model(*states[sk.SEEDS2[0]]["A1"], a_, u0)[0] for a_ in perm]
    obs = [r["D_true"] - r["D_sham"] for r in rows if r["seed"] == sk.SEEDS2[0]][0]
    summary["A3"] = {"R": 1999, "p_perm_D_seed0": (1 + sum(1 for x in Dp if abs(x) >= abs(obs))) / 2000.0, "unique_assign": len({tuple(x) for x in perm})}
    walls.append({"stage": "S4", "wall_s": round(time.time() - t0, 3)})
    run_log.write("STAGE S6 nl_per_seed\n"); t0 = time.time()
    nl = []
    for r in rows:
        s_ = states[r["seed"]]
        on = sum(M.nll_top(M.Wtop_of(*s_["A1"], asg), "p%d" % i) for i in range(len(M.texts["probes"]))) / len(M.texts["probes"])
        sh = sum(M.nll_top(M.Wtop_of(*s_["A8"], asg), "p%d" % i) for i in range(len(M.texts["probes"]))) / len(M.texts["probes"])
        nl.append({"seed": r["seed"], "dnll_on_minus_sham": on - sh})
    summary["nl_per_seed"] = {"n": len(nl), "mean_dnll": sum(x["dnll_on_minus_sham"] for x in nl) / len(nl), "note": "登记面·nll 面逐 seed（fp64 缓存读出）"}
    walls.append({"stage": "S6", "wall_s": round(time.time() - t0, 3)})
    run_log.write("STAGE S7 stats_exit_files\n"); t0 = time.time()
    J1 = paired_prod([r["D_true"] - r["D_sham"] for r in rows])
    mt = sum(r["D_true"] for r in rows) / len(rows); ms = sum(r["D_sham"] for r in rows) / len(rows); mp = sum(r["D_pseudo"] for r in rows) / len(rows)
    direction_ok = mt > mp and mt > ms
    verdict, _ = sk.j_cell_1_verdict(J1["d_hat"], J1["p_two_sided"], J1["d_ci95_nct"][0], J1["d_ci95_nct"][1], tau_num, direction_ok)
    if a.n != 40:
        verdict = "功效不足档·登记面·0 出判读三态"
    summary["J_CELL_1"] = {"J1": J1, "mean_D_true": mt, "mean_D_sham": ms, "mean_D_pseudo": mp, "direction_ok": direction_ok, "verdict": verdict}
    walls.append({"stage": "S7", "wall_s": round(time.time() - t0, 3)})
    if not M.dry:
        summary["register"]["nvidia_smi_post"] = [M.nvidia_smi() for _ in range(3)]
    summary["wall_s_total"] = round(time.time() - t_all, 3)
    summary["exit"] = {"status": "done", "verdict": verdict, "three_state_exit": ["support", "dead", "underdetermined"]}
    sealed = os.path.join(out, "sealed", "per_seed.csv")
    with open(sealed, "w", newline="", encoding="utf-8") as sf:
        os.chmod(sealed, 0o600); w = csv.writer(sf); w.writerow(["seed", "D_true", "D_sham", "D_pseudo"])
        for r in rows:
            w.writerow([r["seed"], repr(r["D_true"]), repr(r["D_sham"]), repr(r["D_pseudo"])])
    jdump(summary, os.path.join(out, "run_summary.json"))
    with open(sealed, encoding="utf-8") as sf:  # [P-13] 出口后逐 seed 摘要行并入
        run_log.write("EXIT 达·逐 seed 摘要行并入\n" + sf.read())
    run_log.close()
    print("rc=0 exit=%s out=%s wall=%.2fs" % (verdict, out, summary["wall_s_total"]))


if __name__ == "__main__":
    main()
