# [队210 g210 变体·鲍勃·2026-12-21] 源自 handover/premod_bundle_fix195_20261220/mvpv1/run_mvp152_fix195.py (9d5b3cd704341dfa)·变更仅 1 处＝cuda 档 from_pretrained 加 device_map 直上 GPU·其余逐字同源·diff 随包
# -*- coding: utf-8 -*-
"""run_mvp152_fix195.py — 队195 开源包 runner 自洽修复副本（爱丽丝-算法架构师·第 216 例）

底本＝队152 实跑 runner run_mvp152.py（dbb6e99bdc0b155c·在档 0 触）·本件＝独立副本·改动逐处标 [队195 F#]·
判据/读数口径/预注册件/CELL-α 机制面原文 0 改（F1–F5 全为启动路径/配置面）。
  F1 预注册件路径包内相对化（HERE/PR_CELL_1_prereg_m152.json＝premod172 包布局）＋指纹钉定 782b156a9e18446a 启动即核
     （原 HERE/prereg/ 子目录包内缺位＝队173 Q5 机1「预注册件路径不存在」之因）
  F2 PRESTRC 去机1 硬编码（原 /root/autodl-tmp/work_cell150/prestrc150＝新机 ModuleNotFoundError: cell_alpha 之因）
     →缺省＝包内相对 ../prestrc150·cell_alpha/es_cell 在位核缺位即 fail-loud
  F3 底座目录须显式配置 MVP152_BASE_DIR（原机1 硬编码→0 缺省机器专属绝对路径）·缺位/缺件/指纹≠f47f71177f32bcd1 即 fail-loud
  F4 A.55 双保留目录与 OUT/PT_DIR 缺省包内相对·env 可覆写（原 work_cell150/{latest_pt,a55_best_pt} 机1 硬编码）
  F5 设备门配置化 MVP152_DEVICE（缺省 cuda＝生产行为 0 变·不可达即 fail-loud）；cpu 档＝启动链探针/非 GPU 读数面如实标注
     ＋CPU 全量加载可行性预检（cgroup memory.max／MemAvailable vs 估算需量·不可行即 fail-loud 如实退出·替代 OOM SIGKILL）
  路径覆写形制＝env 径（参照 run_pr_cell181.py PROFILE 可覆写形制·取更简 env 形＝队150 pr_cell_runner CELL150_BASE_DIR 既有先例）
  ---- 以下为队152 原注（承引·路径事实以 F1–F5 修复后为准） ----
预注册: PR_CELL_1_prereg_m152.json（先钉后跑 mtime 硬序·运行启动时戳必晚于预注册件 mtime）
读数纪律: 全读数运行时现算 0 预填·凡落盘皆〔实算〕·fail-loud。
设计 canon: 队147 K1 cf4aca333089bf6e（CELL-α·PI 2113 追认达定案·0 改）·流程底本＝队151 练手窗 run_pr151.py（实机判定面首行使·练手≠判定面〔A.31〕沿）。
预置件复用: prestrc150/{cell_alpha.py,es_cell.py}（队150 预置·a567c77d8eea50ec／82f4fa78ea567fea·CellRegistry/CreditLedger append-only 面＋ES-CELL 五族实现复用·0 重传 0 改；j_cell.py 骨架判读面按 prereg 钉定形制以 torch 实算承载·如实注）。
"""
import json
import math
import os
import sys
import time
from datetime import datetime

START_TS = time.time()

HERE = os.path.dirname(os.path.abspath(__file__))
# [队195 F2] PRESTRC 去机1 硬编码→缺省＝包内相对 ../prestrc150（premod172 包布局：mvpv1/ 与 prestrc150/ 同包并列）·env MVP152_PRESTRC 可覆写
PRESTRC = os.environ.get("MVP152_PRESTRC") or os.path.normpath(os.path.join(HERE, os.pardir, "prestrc150"))
# [队195 F1] 预注册件路径包内相对化（包内 mvpv1/ 直放·原 HERE/prereg/ 子目录包内缺位）·env MVP152_PREREG 可覆写·指纹钉定见 PREREG_SHA16_PIN
PREREG_PATH = os.environ.get("MVP152_PREREG") or os.path.join(HERE, "PR_CELL_1_prereg_m152.json")
PREREG_SHA16_PIN = "782b156a9e18446a"   # [队195 F1] 在册预注册件指纹（队152/172/173 在册值）·启动即核·漂移 fail-loud
# [队195 F4] 输出目录缺省包内相对·env MVP152_OUT／MVP152_PT_DIR 可覆写（探针副本域 0 污染包内）
OUT = os.environ.get("MVP152_OUT") or os.path.join(HERE, "readings")
PT_DIR = os.environ.get("MVP152_PT_DIR") or os.path.join(HERE, "pt")
# [队195 F4] A.55 双保留目录缺省包内相对（原 work_cell150/latest_pt、a55_best_pt 机1 硬编码）·env 可覆写
A55_LATEST = os.environ.get("MVP152_A55_LATEST") or os.path.join(HERE, "a55", "latest_pt")
A55_BEST = os.environ.get("MVP152_A55_BEST") or os.path.join(HERE, "a55", "best_pt")
# [队195 F3] 底座目录须显式配置（原 /root/autodl-tmp/work_cell150/base_qwen3_06b 机1 硬编码→0 缺省机器专属绝对路径）·缺位即 fail-loud 提示设置
BASE_DIR = os.environ.get("MVP152_BASE_DIR") or None
BASE_SHA16_PIN = "f47f71177f32bcd1"      # [队195 F3] 官方 model.safetensors 指纹（队162/172 在册值）·加载前核·漂移 fail-loud
# [队195 F5] 设备门配置化：缺省 cuda＝生产行为 0 变；cpu＝启动链探针/非 GPU 读数面（须显式给出·如实标注）
DEVICE = os.environ.get("MVP152_DEVICE", "cuda")

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"

import hashlib
import torch
import torch.nn.functional as F

# [队195 F2] 预置件在位核（原版径直 import→新机 ModuleNotFoundError: cell_alpha）·缺位即 fail-loud 并给出设置径
for _f in ("cell_alpha.py", "es_cell.py"):
    if not os.path.isfile(os.path.join(PRESTRC, _f)):
        raise RuntimeError(f"[fail-loud] 预置件缺位 {os.path.join(PRESTRC, _f)}（PRESTRC={PRESTRC}）·请设 MVP152_PRESTRC 指向含 cell_alpha.py/es_cell.py 的 prestrc150 目录")
sys.path.insert(0, PRESTRC)
import cell_alpha as ca          # 队150 预置件（CellRegistry/CreditLedger append-only 面）
import es_cell as esc            # 队150 预置件（ES-CELL 五族）


def fail(msg):
    raise RuntimeError(f"[fail-loud] {msg}")


def now_iso():
    return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def load_json(p):
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


def dump(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
    return path


class JsonlWriter:
    def __init__(self, path, header=None):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.f = open(path, "a", encoding="utf-8")
        if header is not None:
            self.f.write(json.dumps(header, ensure_ascii=False) + "\n")
            self.f.flush()

    def write(self, obj):
        self.f.write(json.dumps(obj, ensure_ascii=False) + "\n")
        self.f.flush()


# ---------- 散射度量（末位 softmax 分布·torch 实算） ----------
def last_dist(logits):
    return F.softmax(logits[0, -1, :].float(), dim=-1)


def js_torch(p, q):
    m = 0.5 * (p + q)
    def kl(a, b):
        a = a.clamp_min(1e-12); b = b.clamp_min(1e-12)
        return (a * (a / b).log()).sum()
    return float(0.5 * kl(p, m) + 0.5 * kl(q, m))


def kl_torch(p, q):
    p = p.clamp_min(1e-12); q = q.clamp_min(1e-12)
    return float((p * (p / q).log()).sum())


def batch_ce(logits, ids):
    lm_logits = logits[:, :-1, :]
    labels = ids[:, 1:]
    return F.cross_entropy(lm_logits.reshape(-1, lm_logits.shape[-1]),
                           labels.reshape(-1))


def forward_loss(model, ids):
    out = model(input_ids=ids).logits
    lm_logits = out[:, :-1, :]
    loss = F.cross_entropy(lm_logits.reshape(-1, lm_logits.shape[-1]),
                           ids[:, 1:].reshape(-1))
    return out, loss


# ---------- CELL-α 折叠承载面（机制接线·队151 跑通形制同构·值面全出 prereg） ----------
class FoldedHolder:
    """末层 down_proj 折叠承载：折叠态 W_eff[成员行 i] = s_i·c_k（prereg 钉定形制）·展开态原行恢复。
    buffers 挂模型根（membrane 白名单·KEYMIX 面沿）·registry/ledger 用队150 预置件 append-only 面。"""

    def __init__(self, model, prereg, registry, ledgers):
        self.model = model
        layers = model.config.num_hidden_layers
        self.layer_name = f"model.layers.{layers - 1}.mlp.down_proj"
        self.lin = dict(model.named_modules())[self.layer_name]
        W = self.lin.weight
        if int(W.shape[0]) < 8:
            fail("down_proj out 形 <8 行·成员行选段不可行 fail-loud")
        self.n_out, self.n_in = int(W.shape[0]), int(W.shape[1])
        self.device = W.device
        self.folded = False
        self.pulse_gain = 1.0
        self.mode = "normal"
        self.rows_delta = None
        self._last_x = None
        self._last_y = None
        self._last_ygrad = None
        self.cells = {}
        self.whitelist = prereg["cell_structure"]["membrane_keys_whitelist"]
        self.registry = registry
        self.ledgers = ledgers
        self.lin.register_forward_hook(self._fw_hook)
        self.lin.register_full_backward_hook(self._bw_hook)
        self.lin.forward = self._fold_forward  # 机制接线（__call__ 仍触发 hooks）

    def _fw_hook(self, mod, inp, out):
        self._last_x = inp[0].detach()
        self._last_y = out if out.requires_grad else out.detach()

    def _bw_hook(self, mod, grad_input, grad_output):
        self._last_ygrad = grad_output[0].detach()

    def _fold_forward(self, x):
        W = self.lin.weight
        if self.mode == "rows_perturb":
            with torch.no_grad():
                Weff = W.detach().clone()
                Weff[0:8, :] += self.rows_delta.to(W.device).to(W.dtype)
            return F.linear(x, Weff, self.lin.bias)
        if self.folded:
            rows = []
            for cid in (1, 2):
                c = self.cells[cid]
                s = c["step"] * self.pulse_gain            # [4]
                rows.append(s.unsqueeze(1) * c["carrier"].unsqueeze(0))  # [4, n_in]
            top = torch.cat(rows, dim=0)                   # 对 s/c 可微
            Weff = torch.cat([top, W.detach()[8:, :]], dim=0)  # 非成员行 pristine 0 触
            return F.linear(x, Weff, self.lin.bias)
        return F.linear(x, W, self.lin.bias)

    def pristine_backup_rows(self):
        with torch.no_grad():
            self._pristine = self.lin.weight[0:8, :].detach().clone()

    def restore_pristine_rows(self):
        with torch.no_grad():
            self.lin.weight[0:8, :].copy_(self._pristine)

    def register_cell(self, cid, r0, r1, empty=False):
        if empty:
            # 空束对照＝carrier 独立 buffer 不连前向·step buffer 0 注册
            # （attempt4 KEYMIX 教训修正＝白名单 5 键对位·prereg 白名单 0 触）
            cname = f"habit_cell_carrier_{cid}"
            carrier = torch.zeros(self.n_in, dtype=torch.float32, device=self.device)
            carrier.requires_grad_(False)
            if cname in dict(self.model.named_buffers()):
                fail(f"buffer {cname} 已在（0 重注册 fail-loud）")
            self.model.register_buffer(cname, carrier, persistent=True)
            self.cells[cid] = {"carrier": self.model.get_buffer(cname),
                               "step": None, "members": [], "empty": True, "rows": None}
            if self.registry is not None:
                self.registry.append(f"C{cid}", "FOLDED", [], cname,
                                     [self.n_in], "float32", [cname], "")
            return self.cells[cid]
        with torch.no_grad():
            rows = self.lin.weight[r0:r1 + 1, :]
            carrier = rows.mean(dim=0).detach().clone()   # c_k = 成员行均值（钉定）
        step = torch.ones(4, dtype=torch.float32, device=self.device)  # s_i=1.0·每成员（钉定）
        carrier.requires_grad_(True)
        step.requires_grad_(True)
        cname, sname = f"habit_cell_carrier_{cid}", f"habit_cell_step_{cid}"
        if cname in dict(self.model.named_buffers()):
            fail(f"buffer {cname} 已在（0 重注册 fail-loud）")
        self.model.register_buffer(cname, carrier, persistent=True)
        self.model.register_buffer(sname, step, persistent=True)
        members = [f"r{i}" for i in range(r0, r1 + 1)]
        self.cells[cid] = {"carrier": self.model.get_buffer(cname),
                           "step": self.model.get_buffer(sname),
                           "members": members, "empty": False, "rows": (r0, r1)}
        if self.registry is not None:
            self.registry.append(f"C{cid}", "FOLDED", members, cname,
                                 [self.n_in], "float32", [cname, sname],
                                 self.ledgers[cid].path if cid in self.ledgers else "")
        return self.cells[cid]

    def fold(self):
        self.folded = True   # 枯态（束压缩·承载面活跃·trained s_i 0 触＝训练值保留）

    def unfold(self):
        self.folded = False  # 荣态（束解除→节点独立展开·绑定关系 0 删·registry/账本 0 抹）

    def active_carriers(self):
        return sum(1 for cid, c in self.cells.items() if not c["empty"] and self.folded)

    def routed_members(self):
        return sum(len(c["members"]) for c in self.cells.values()
                   if not c["empty"] and self.folded)

    def trainable(self):
        return [c["carrier"] for c in self.cells.values() if not c["empty"]] + \
               [c["step"] for c in self.cells.values() if not c["empty"]]

    def ledger_rows_for_step(self, step):
        """加法式账面行（一阶流形制·队151 同构·近似声明沿 ALG-CELL-5）。"""
        y = self._last_y
        gy = self._last_ygrad
        if y is None or gy is None:
            fail("ledger 遥测缺位（hooks 未触发）fail-loud")
        contribs, inters = [], []
        yy = y[0].float()
        gg = gy[0].float()
        for cid, c in self.cells.items():
            if c["empty"]:
                continue
            r0, r1 = c["rows"]
            for i in range(r0, r1 + 1):
                flow = float((gg[..., i] * yy[..., i]).sum())
                contribs.append({"type": "contribution", "cell": f"C{cid}",
                                 "node": f"r{i}", "step": step, "flow": flow,
                                 "ts": now_iso()})
            mem = list(range(r0, r1 + 1))
            for a in range(len(mem)):
                for b in range(a + 1, len(mem)):
                    ia, ib = mem[a], mem[b]
                    dot = float((gg[..., ia] * gg[..., ib]).sum())
                    inters.append({"type": "interaction", "cell": f"C{cid}",
                                   "node_i": f"r{ia}", "node_j": f"r{ib}",
                                   "step": step, "grad_dot": dot, "ts": now_iso()})
        return contribs, inters


def pearson(xs, ys):
    n = len(xs)
    if n < 2:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx == 0 or sy == 0:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)


def total_grad_norm(grads):
    """异形 grads（carrier[3072]＋step[4]）总范数＝sqrt(Σ‖g‖²)（attempt1 教训修正·fail-loud 沿）。"""
    return float(math.sqrt(sum(float(g.norm()) ** 2 for g in grads))) if grads else 0.0


def main():
    prereg = load_json(PREREG_PATH)
    fz = prereg["frozen_values"]
    seed = int(fz["seed"]); steps = int(fz["steps_per_grid"])
    lr = float(fz["lr"]); eps = float(fz["perturb_eps"])
    pseeds = [int(s) for s in fz["perturb_seeds_x3"]]
    wall_cap = float(fz["wall_cap_min"]) * 60.0
    disk_cap = float(fz["disk_cap_mb"]) * 1e6
    trunc = int(prereg["data"]["seq_trunc"])

    # 先钉后跑 mtime 硬序（ALG-P2 沿）
    if not os.path.exists(PREREG_PATH):
        fail(f"预注册件缺位 {PREREG_PATH}")
    # [队195 F1] 预注册件指纹钉定（在册件一致核·漂移即 fail-loud·0 带病续跑）
    _prereg_sha16 = sha256_file(PREREG_PATH)[:16]
    if _prereg_sha16 != PREREG_SHA16_PIN:
        fail(f"预注册件指纹漂移 sha16={_prereg_sha16}≠钉定 {PREREG_SHA16_PIN}（path={PREREG_PATH}）")
    if os.path.getmtime(PREREG_PATH) >= START_TS:
        fail("预注册件 mtime 不早于运行启动（mtime 硬序 fail-loud）")

    os.makedirs(OUT, exist_ok=True)
    os.makedirs(PT_DIR, exist_ok=True)
    for sub in ("registry", "ledgers", "logs"):
        os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    summary_log = JsonlWriter(os.path.join(OUT, "logs", "m152_progress.jsonl"))

    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    if DEVICE not in ("cuda", "cpu"):
        fail(f"MVP152_DEVICE 仅 cuda|cpu（现值={DEVICE}）")
    if DEVICE == "cuda":
        if not torch.cuda.is_available():
            fail("cuda unavailable（实机行使窗 GPU 域 fail-loud）")
        dev = "cuda"
        gpu_name = torch.cuda.get_device_name(0)
    else:
        # [队195 F5] cpu 档＝启动链探针/非 GPU 读数面（预注册件 GPU 域读数口径 0 改·本档产出 0 入 experiments 读数面）
        dev = "cpu"
        gpu_name = "cpu(队195 F5 启动链探针档·非 GPU 读数面)"
        summary_log.write({"phase": "device_cpu_probe_mode", "ts": now_iso(),
                           "note": "MVP152_DEVICE=cpu＝启动链探针档·非 GPU 读数面·产出 0 入 experiments 读数面"})

    from transformers import AutoTokenizer, AutoModelForCausalLM
    # [队195 F3] 底座目录显式配置核（缺位/缺件/指纹漂移即 fail-loud）
    if not BASE_DIR:
        fail("MVP152_BASE_DIR 未设（队195 F3：底座目录须显式配置·0 缺省机器专属绝对路径）·export MVP152_BASE_DIR=<Qwen3-0.6B 本地目录>")
    for _f in ("model.safetensors", "config.json", "tokenizer.json"):
        if not os.path.isfile(os.path.join(BASE_DIR, _f)):
            fail(f"底座目录缺件 {os.path.join(BASE_DIR, _f)}（MVP152_BASE_DIR={BASE_DIR}）")
    _base_sha16 = sha256_file(os.path.join(BASE_DIR, "model.safetensors"))[:16]
    if _base_sha16 != BASE_SHA16_PIN:
        fail(f"底座指纹漂移 model.safetensors sha16={_base_sha16}≠钉定 {BASE_SHA16_PIN}")
    summary_log.write({"phase": "base_pin_ok", "ts": now_iso(), "base_dir": BASE_DIR,
                       "model_sha256_16": _base_sha16, "prereg_sha256_16": PREREG_SHA16_PIN,
                       "prestrc": PRESTRC, "device": dev})
    tok = AutoTokenizer.from_pretrained(BASE_DIR, local_files_only=True)
    # [队195 F5] 配置/分词器阶段达成直证（探针判据＝越过路径/模块错误阶段进入配置/模型加载阶段）
    summary_log.write({"phase": "tokenizer_loaded", "ts": now_iso(), "base_dir": BASE_DIR,
                       "vocab_size": int(len(tok)), "device": dev})
    t0_load = time.time()
    if DEVICE == "cpu":
        # [队195 F5] CPU 全量加载可行性预检（cgroup 限核／MemAvailable vs 估算需量＝fp32 权重 2×safetensors 字节＋256 MiB 余量）
        #   不可行即 fail-loud 如实退出（替代 OOM SIGKILL rc=137 之形·队173 T4 全量加载 SKIP_INFEASIBLE 同因）·生产 cuda 档 0 触
        _st_b = os.path.getsize(os.path.join(BASE_DIR, "model.safetensors"))
        _need_b = 2 * _st_b + (256 << 20)
        _cg_max = None
        for _p in ("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"):
            if os.path.isfile(_p):
                _raw = open(_p).read().strip()
                if _raw.isdigit():
                    _cg_max = int(_raw); break
        _mem_av = None
        with open("/proc/meminfo") as _f:
            for _l in _f:
                if _l.startswith("MemAvailable:"):
                    _mem_av = int(_l.split()[1]) * 1024; break
        _caps = [x for x in (_cg_max, _mem_av) if x is not None]
        _avail_b = min(_caps) if _caps else None
        summary_log.write({"phase": "cpu_load_preflight", "ts": now_iso(),
                           "safetensors_b": _st_b, "est_need_b": _need_b,
                           "cgroup_memory_max_b": _cg_max, "mem_available_b": _mem_av,
                           "avail_cap_b": _avail_b})
        if _avail_b is not None and _need_b > _avail_b:
            fail(f"CPU_FULL_LOAD_INFEASIBLE 全量加载不可行：估算需 ≈{_need_b} B > 可用上限 {_avail_b} B"
                 f"（cgroup memory.max={_cg_max} B·MemAvailable={_mem_av} B）·如实退出 0 加载（队195 F5·需放宽 cgroup 或有卡机）")
    # [队210 g210 变体·仅此一处] cuda 档加 device_map 直上 GPU（规避 fp32 先落 CPU ≈3.28 GB > 机1 cgroup 2 GiB 的 SIGKILL 风险·队193 第二跑同形）
    #   数值口径 0 变（fp32·同权重）·cpu 档 device_map=None＝原行为·原件 run_mvp152_fix195.py 0 改
    _dm = {"": "cuda"} if dev == "cuda" else None
    model = AutoModelForCausalLM.from_pretrained(BASE_DIR, torch_dtype=torch.float32,
                                                 local_files_only=True, device_map=_dm).to(dev)
    model.eval()
    load_s = round(time.time() - t0_load, 2)

    base_sha = {f: sha256_file(os.path.join(BASE_DIR, f))
                for f in ("model.safetensors", "config.json")}
    base_keys_before = sorted(dict(model.named_buffers()).keys())
    n_params = sum(p.numel() for p in model.parameters())
    summary_log.write({"phase": "base_load", "ts": now_iso(), "device": dev,
                       "gpu": gpu_name, "load_s": load_s,
                       "base_sha256_16": {k: v[:16] for k, v in base_sha.items()},
                       "buffers_before_n": len(base_keys_before), "fp32_params": n_params})

    train_ids = torch.cat([tok(t, truncation=True, max_length=trunc,
                               return_tensors="pt").input_ids.to(dev)
                           for t in prereg["data"]["train_text"]], dim=1)
    eval_ids = [tok(t, truncation=True, max_length=trunc,
                    return_tensors="pt").input_ids.to(dev)
                for t in prereg["data"]["eval_set_x8"]]
    eval0 = eval_ids[int(prereg["data"]["eval_anchor_index"])]

    with torch.no_grad():
        logits_base = model(input_ids=eval0).logits.detach().clone()
        ce_fresh = float(batch_ce(logits_base, eval0))
        dist_base = last_dist(logits_base)
    summary_log.write({"phase": "fresh_eval", "ts": now_iso(), "fresh_eval0_ce": ce_fresh,
                       "train_len": int(train_ids.shape[1]), "eval0_len": int(eval0.shape[1])})
    if not math.isfinite(ce_fresh):
        fail("fresh eval CE 非有限（ES4_NONFINITE）")

    registry = ca.CellRegistry(os.path.join(OUT, "registry", "cell_registry.jsonl"))
    ledgers = {cid: ca.CreditLedger(os.path.join(OUT, "ledgers", f"credit_ledger_C{cid}.jsonl"))
               for cid in (1, 2)}
    holder = FoldedHolder(model, prereg, registry, ledgers)
    holder.pristine_backup_rows()
    summary_log.write({"phase": "holder_install", "ts": now_iso(),
                       "member_layer": holder.layer_name,
                       "weight_shape": [holder.n_out, holder.n_in]})

    rec = {"prereg_id": prereg["prereg_id"], "ts_start": now_iso(), "device": dev,
           "gpu": gpu_name, "fp32_params": n_params, "fresh_eval0_ce": ce_fresh,
           "runnable_meta": {"runner": "run_mvp152_fix195.py", "base_sha256_16": _base_sha16,   # [队195 F1/F3/F5] 启动配置面登记
                             "prereg_sha256_16": _prereg_sha16, "prestrc": PRESTRC,
                             "readings_face": "非 GPU 读数面（启动链探针档·0 入 experiments）" if DEVICE == "cpu" else "GPU 实机读数面"}}

    # ================================================= G1 基线臂（fresh·无细胞·成员行梯度掩码）
    for p in model.parameters():
        p.requires_grad_(False)
    W = holder.lin.weight
    W.requires_grad_(True)
    opt1 = torch.optim.SGD([W], lr=lr)
    g1 = {"grid": "G1", "config": "基线：fresh·无细胞·C3 形 fp32·SGD lr=1e-5·3 步·训练域＝成员行 r0..r7（梯度掩码）",
          "steps": []}
    for st in range(1, steps + 1):
        out, loss = forward_loss(model, train_ids)
        opt1.zero_grad(set_to_none=True)
        loss.backward()
        with torch.no_grad():
            if W.grad is None:
                fail("G1 W.grad 缺位")
            W.grad[8:, :] = 0.0
            gnorm = float(W.grad[0:8].norm())
            if not all(math.isfinite(v) for v in (float(loss), gnorm)):
                fail("G1 非有限读数（ES4_NONFINITE kill line）")
            opt1.step()
        yy, gg = holder._last_y[0].float(), holder._last_ygrad[0].float()
        flows = {f"r{i}": float((gg[..., i] * yy[..., i]).sum()) for i in range(8)}
        g1["steps"].append({"step": st, "train_loss": float(loss),
                            "grad_rows_norm": gnorm,
                            "member_flow_sum": sum(flows.values()),
                            "member_flows": flows, "ts": now_iso()})
    with torch.no_grad():
        out_g1 = model(input_ids=eval0).logits
        g1["eval0_ce_end"] = float(batch_ce(out_g1, eval0))
        torch.save(out_g1.detach().cpu().clone(), os.path.join(OUT, "logs", "logits_G1end.pt"))
    rec["G1"] = g1
    g1_delta_rows = W[0:8].detach().cpu().clone()   # A.55 候选（pristine 恢复前捕获）
    holder.restore_pristine_rows()
    summary_log.write({"phase": "G1_done", "ts": now_iso(), "eval0_ce_end": g1["eval0_ce_end"]})

    # ================================================= G2 折叠挂载臂（ALG-CELL-1/2·k=2·束秩 1）
    for p in model.parameters():
        p.requires_grad_(False)
    holder.register_cell(1, 0, 3)
    holder.register_cell(2, 4, 7)
    holder.register_cell(3, None, None, empty=True)
    bufs = holder.trainable()
    if len(bufs) != 4:
        fail("细胞 trainable buffers 数非 4 fail-loud")
    opt2 = torch.optim.SGD(bufs, lr=lr)
    holder.fold()
    g2 = {"grid": "G2", "config": "折叠挂载：ALG-CELL-1/2·k=2·束秩 1·W_eff[i]=s_i·c_k·3 步·训练域＝细胞 buffers only",
          "steps": []}
    with torch.no_grad():
        _, g2_start_loss = forward_loss(model, train_ids)
    g2["start_loss"] = float(g2_start_loss)
    for st in range(1, steps + 1):
        out, loss = forward_loss(model, train_ids)
        opt2.zero_grad(set_to_none=True)
        loss.backward()
        rows, inters = holder.ledger_rows_for_step(st)
        for r in rows:
            (ledgers[1] if r["cell"] == "C1" else ledgers[2]).contribution(
                r["node"], r["step"], r["flow"])
        for it in inters:
            (ledgers[1] if it["cell"] == "C1" else ledgers[2]).interaction(
                it["node_i"], it["node_j"], it["step"], it["grad_dot"])
        with torch.no_grad():
            grads = [b.grad for b in bufs if b.grad is not None]
            bnorm = total_grad_norm(grads)
            if not all(math.isfinite(v) for v in (float(loss), bnorm)):
                fail("G2 非有限读数（ES4_NONFINITE kill line）")
            opt2.step()
        g2["steps"].append({"step": st, "train_loss": float(loss),
                            "buffer_grad_norm": bnorm,
                            "ledger_contrib_rows": len(rows),
                            "interaction_rows": len(inters), "ts": now_iso()})
    ledgers[1].declare_approx()
    ledgers[2].declare_approx()
    with torch.no_grad():
        out_g2 = model(input_ids=eval0).logits
        g2["eval0_ce_end"] = float(batch_ce(out_g2, eval0))
        g2["eval0_js_vs_base"] = js_torch(last_dist(out_g2), dist_base)
        torch.save(out_g2.detach().cpu().clone(), os.path.join(OUT, "logs", "logits_G2end.pt"))
    logits_g2end = out_g2.detach().clone()
    rec["G2"] = g2
    summary_log.write({"phase": "G2_done", "ts": now_iso(),
                       "eval0_ce_end": g2["eval0_ce_end"],
                       "js_vs_base": g2["eval0_js_vs_base"]})
    g2_buffers_snap = {k: model.get_buffer(k).detach().cpu().clone()
                       for k in ("habit_cell_carrier_1", "habit_cell_step_1",
                                 "habit_cell_carrier_2", "habit_cell_step_2")}

    # ================================================= J-CELL-1（对照族四件·G2 终态折叠）
    def cur_logits():
        with torch.no_grad():
            return model(input_ids=eval0).logits

    j1 = {"jcell": "J-CELL-1", "eps": eps, "seeds": pseeds,
          "metric": "末位 softmax JS nats", "real_bundle": {"per_seed": []},
          "pseudo_bundle": {"per_seed": []}, "empty_cell": {}}
    l_cur = cur_logits()
    d_cur = last_dist(l_cur)
    # ① 真束（折叠态 s→s(1+εu)·相对量纲统一形）
    Ds = []
    for sd in pseeds:
        gen = torch.Generator(device="cpu").manual_seed(sd)
        u = torch.randn(8, generator=gen)
        saved = {cid: (c["carrier"].detach().clone(), c["step"].detach().clone())
                 for cid, c in holder.cells.items() if not c["empty"]}
        with torch.no_grad():
            for cid, c in holder.cells.items():
                if not c["empty"]:
                    c["step"].copy_((saved[cid][1] * (1.0 + eps * u[4 * (cid - 1):4 * cid]).to(dev)))
            l_joint = cur_logits()
            r_joint = js_torch(last_dist(l_joint), d_cur)
            r_is = []
            for cid in (1, 2):
                for mi in range(4):
                    for cid2, c2 in holder.cells.items():
                        if not c2["empty"]:
                            c2["step"].copy_(saved[cid2][1])
                    sv = saved[cid][1].clone()
                    sv[mi] = sv[mi] * (1.0 + eps * float(u[4 * (cid - 1) + mi]))
                    holder.cells[cid]["step"].copy_(sv.to(dev))
                    li = cur_logits()
                    r_is.append(js_torch(last_dist(li), d_cur))
            for cid, c in holder.cells.items():
                if not c["empty"]:
                    c["step"].copy_(saved[cid][1])
        d = r_joint - sum(r_is)
        Ds.append(d)
        j1["real_bundle"]["per_seed"].append({"seed": sd, "R_joint": r_joint,
                                              "sum_R_i": sum(r_is), "D": d,
                                              "R_i": r_is, "ts": now_iso()})
    dbar = sum(Ds) / len(Ds)
    dsig = math.sqrt(sum((d - dbar) ** 2 for d in Ds) / (len(Ds) - 1)) if len(Ds) > 1 else 0.0
    j1["real_bundle"].update({"mean_D": dbar, "sigma_band": dsig,
                              "rule_band_2sigma": 2.0 * dsig,
                              "nonadditive_candidate": bool(abs(dbar) > 2.0 * dsig),
                              "note": "|mean(D)|>2σ_band→非可加性候选证（n=3 边界如实注·判定走主控双审/dsh 供裁径）"})
    # ② 伪束（展开态·行独立扰动·L2 归一化×ε）
    holder.folded = False
    l_unf = cur_logits()
    d_unf = last_dist(l_unf)
    Dp = []
    for sd in pseeds:
        gen = torch.Generator(device="cpu").manual_seed(sd)
        delta = eps * F.normalize(torch.randn(8, holder.n_in, generator=gen), dim=1)
        holder.mode = "rows_perturb"
        holder.rows_delta = delta
        l_j = cur_logits()
        r_j = js_torch(last_dist(l_j), d_unf)
        r_is = []
        for mi in range(8):
            d2 = torch.zeros(8, holder.n_in)
            d2[mi, :] = delta[mi, :]
            holder.rows_delta = d2
            li = cur_logits()
            r_is.append(js_torch(last_dist(li), d_unf))
        holder.mode = "normal"
        holder.rows_delta = None
        d = r_j - sum(r_is)
        Dp.append(d)
        j1["pseudo_bundle"]["per_seed"].append({"seed": sd, "R_joint": r_j,
                                                "sum_R_i": sum(r_is), "D": d, "ts": now_iso()})
    dpbar = sum(Dp) / len(Dp)
    dpsig = math.sqrt(sum((d - dpbar) ** 2 for d in Dp) / (len(Dp) - 1)) if len(Dp) > 1 else 0.0
    j1["pseudo_bundle"].update({"mean_D": dpbar, "sigma_band": dpsig,
                                "nonadditive_within_band": bool(abs(dpbar) <= 2.0 * dpsig),
                                "sensitivity_ok": bool(abs(dpbar) < abs(dbar)),
                                "note": "灵敏度检验：伪束非可加性应≈0/显著低于真束（dsh 位1 采断沿）"})
    holder.folded = True
    # ③ 空束对照（carrier_3 不连前向→bitwise identical→R=0 机械直证）
    with torch.no_grad():
        c3 = model.get_buffer("habit_cell_carrier_3")
        c3.copy_(torch.randn(holder.n_in, generator=torch.Generator(device="cpu").manual_seed(seed)).to(dev))
        l_empty = model(input_ids=eval0).logits
        identical = bool(torch.equal(l_empty, l_cur))
        c3.zero_()
    j1["empty_cell"] = {"logits_bitwise_identical": identical,
                        "R": 0.0 if identical else js_torch(last_dist(l_empty), d_cur),
                        "PASS": identical,
                        "note": "空束对照＝buffer 0 伪响应（dsh 位1 沿）"}
    rec["J_CELL_1"] = j1
    summary_log.write({"phase": "J1_done", "ts": now_iso(),
                       "real_mean_D": dbar, "pseudo_mean_D": dpbar,
                       "empty_identical": identical})

    # ================================================= J-CELL-3（防泄漏双组·束激活频率分布）
    a = torch.zeros(8, 2)
    for si in range(8):
        with torch.no_grad():
            model(input_ids=eval_ids[si])
        x = holder._last_x[0].float()
        for ci, cid in enumerate((1, 2)):
            c = holder.cells[cid]
            s = (c["step"] * holder.pulse_gain).unsqueeze(1)
            yk = (s * c["carrier"].unsqueeze(0)) @ x.T
            a[si, ci] = yk.abs().mean()
    theta_act = float(a.flatten().median())
    freq = (a > theta_act).float().mean(dim=0)
    H = 0.0
    for f in freq.tolist():
        if f > 0:
            H -= f * math.log(f)
    freq1 = freq.flip(0)
    H1 = 0.0
    for f in freq1.tolist():
        if f > 0:
            H1 -= f * math.log(f)
    c1, c2 = holder.cells[1], holder.cells[2]
    a2 = torch.zeros(8, 2)
    for si in range(8):
        with torch.no_grad():
            model(input_ids=eval_ids[si])
        x = holder._last_x[0].float()
        for ci, (rr, cc, ss) in enumerate([((0, 3), c2["carrier"], c2["step"]),
                                           ((4, 7), c1["carrier"], c1["step"])]):
            top = (ss.unsqueeze(1) * cc.unsqueeze(0))
            full = torch.cat([top,
                              torch.zeros(holder.n_out - 8, holder.n_in,
                                          device=holder.device, dtype=torch.float32)], dim=0)
            y = F.linear(x, full)
            a2[si, ci] = y[rr[0]:rr[1] + 1, :].abs().mean()
    freq2 = (a2 > theta_act).float().mean(dim=0)
    H2 = 0.0
    for f in freq2.tolist():
        if f > 0:
            H2 -= f * math.log(f)
    rec["J_CELL_3"] = {"jcell": "J-CELL-3", "theta_act": theta_act,
                       "freq_C1": freq[0].item(), "freq_C2": freq[1].item(),
                       "entropy_H": H, "group1_shuffle_ID_H": H1,
                       "group1_invariance_ok": bool(abs(H1 - H) < 1e-9),
                       "group2_shuffle_bindings_H": H2,
                       "boundary": "机制存在性 only·分化结论候长窗（dsh 位3 最弱处＋位5 条款⑥）"}
    summary_log.write({"phase": "J3_done", "ts": now_iso(), "H": H, "H2": H2})

    # ================================================= G3 切换一回合（ALG-CELL-3/4·预置内部状态脉冲）
    g3 = {"grid": "G3", "alpha": 1.0, "beta": 1.0, "steps": [], "switch_events": []}
    with torch.no_grad():
        _, loss_0t = forward_loss(model, train_ids)
    loss_0 = float(loss_0t)
    p_cals = []
    for _ in range(3):
        with torch.no_grad():
            _, li_t = forward_loss(model, train_ids)
            kl_i = kl_torch(last_dist(model(input_ids=eval0).logits), dist_base)
        p_cals.append(abs(float(li_t) - loss_0) + kl_i)
    mu_c = sum(p_cals) / len(p_cals)
    sig_c = math.sqrt(sum((p - mu_c) ** 2 for p in p_cals) / (len(p_cals) - 1)) if len(p_cals) > 1 else 0.0
    theta_hi = mu_c + 3.0 * sig_c
    theta_lo = mu_c + 0.5 * sig_c
    g3.update({"loss_0_anchor": loss_0, "calib_p": p_cals, "mu_c": mu_c, "sigma_c": sig_c,
               "theta_hi": theta_hi, "theta_lo": theta_lo,
               "theta_rule": prereg["pressure_governor"]["theta_rule"]})
    loss_prev = loss_0
    # s1 脉冲步（γ=3.0·预置内部状态脉冲）
    holder.pulse_gain = 3.0
    out, loss_1t = forward_loss(model, train_ids)
    with torch.no_grad():
        kl_1 = kl_torch(last_dist(model(input_ids=eval0).logits), dist_base)
    p1 = abs(float(loss_1t) - loss_prev) + kl_1
    st1 = {"step": 1, "pulse": True, "state_in": "FOLDED", "loss": float(loss_1t),
           "kl_vs_base": kl_1, "p": p1, "ts": now_iso()}
    if p1 > theta_hi:
        holder.pulse_gain = 1.0
        with torch.no_grad():
            post_logits = model(input_ids=eval0).logits
        slots = {"bound_quantity_before": {"active_carriers": holder.active_carriers(),
                                           "routed_members": holder.routed_members()},
                 "scatter_shift_js_pre_folded_nopulse_vs_post_unfolded":
                     js_torch(last_dist(logits_g2end), last_dist(post_logits))}
        holder.unfold()
        ev = {"event": "unfold", "step": 1, "trigger": "p>theta_hi", "p": p1,
              "theta_hi": theta_hi, "slots": slots, "ts": now_iso()}
        g3["switch_events"].append(ev)
        st1["action"] = "UNFOLD"
    else:
        holder.pulse_gain = 1.0
        st1["action"] = "none"
        g3["switch_events"].append({"event": "no_fire", "step": 1, "p": p1,
                                    "theta_hi": theta_hi, "ts": now_iso()})
    g3["steps"].append(st1)
    loss_prev = float(loss_1t)
    # s2 无脉冲步
    out, loss_2t = forward_loss(model, train_ids)
    with torch.no_grad():
        kl_2 = kl_torch(last_dist(model(input_ids=eval0).logits), dist_base)
    p2 = abs(float(loss_2t) - loss_prev) + kl_2
    st2 = {"step": 2, "pulse": False, "state_in": "UNFOLDED" if not holder.folded else "FOLDED",
           "loss": float(loss_2t), "kl_vs_base": kl_2, "p": p2, "ts": now_iso()}
    if (not holder.folded) and p2 < theta_lo:
        with torch.no_grad():
            pre_l = model(input_ids=eval0).logits
        holder.fold()
        with torch.no_grad():
            post_l = model(input_ids=eval0).logits
        ev = {"event": "fold", "step": 2, "trigger": "p<theta_lo", "p": p2,
              "theta_lo": theta_lo,
              "slots": {"bound_quantity_before": {"active_carriers": holder.active_carriers(),
                                                  "routed_members": holder.routed_members()},
                        "scatter_shift_js_unfolded_vs_refolded":
                            js_torch(last_dist(pre_l), last_dist(post_l))},
              "ts": now_iso()}
        g3["switch_events"].append(ev)
        st2["action"] = "FOLD"
    else:
        st2["action"] = "none"
        g3["switch_events"].append({"event": "no_fire", "step": 2, "p": p2,
                                    "state": "UNFOLDED" if not holder.folded else "FOLDED",
                                    "ts": now_iso()})
    g3["steps"].append(st2)
    loss_prev = float(loss_2t)
    # s3 状态自适应步
    out, loss_3t = forward_loss(model, train_ids)
    with torch.no_grad():
        kl_3 = kl_torch(last_dist(model(input_ids=eval0).logits), dist_base)
    loss_3 = float(loss_3t)
    st3 = {"step": 3, "pulse": False, "state_in": "FOLDED" if holder.folded else "UNFOLDED",
           "loss": loss_3, "kl_vs_base": kl_3, "ts": now_iso()}
    if holder.folded:
        opt2.zero_grad(set_to_none=True)
        loss_3t.backward()
        rows, inters = holder.ledger_rows_for_step(4)
        for r in rows:
            (ledgers[1] if r["cell"] == "C1" else ledgers[2]).contribution(
                r["node"], r["step"], r["flow"])
        for it in inters:
            (ledgers[1] if it["cell"] == "C1" else ledgers[2]).interaction(
                it["node_i"], it["node_j"], it["step"], it["grad_dot"])
        with torch.no_grad():
            grads = [b.grad for b in bufs if b.grad is not None]
            bnorm3 = total_grad_norm(grads)
            if not all(math.isfinite(v) for v in (loss_3, bnorm3, kl_3)):
                fail("G3 非有限读数（ES4_NONFINITE kill line）")
            opt2.step()
        st3.update({"ledger_rows": len(rows), "opt_step": True})
    else:
        st3.update({"ledger_rows": 0, "opt_step": False,
                    "note": "展开态 buffers 出图→0 梯度 0 步（训练域局限如实注·非账面豁免·近似声明沿）"})
    p3 = abs(loss_3 - loss_prev) + kl_3
    st3["p"] = p3
    st3["action"] = "none"
    if holder.folded and p3 > theta_hi:
        st3["action"] = "UNFOLD_(cell_osc_watch)"
        g3["switch_events"].append({"event": "unfold", "step": 3,
                                    "trigger": "p>theta_hi@step3", "p": p3,
                                    "theta_hi": theta_hi, "ts": now_iso()})
        holder.unfold()
    elif (not holder.folded) and p3 < theta_lo:
        with torch.no_grad():
            pre_l = model(input_ids=eval0).logits
        holder.fold()
        with torch.no_grad():
            post_l = model(input_ids=eval0).logits
        ev = {"event": "fold", "step": 3, "trigger": "p<theta_lo@step3", "p": p3,
              "theta_lo": theta_lo,
              "slots": {"bound_quantity_before": {"active_carriers": holder.active_carriers(),
                                                  "routed_members": holder.routed_members()},
                        "scatter_shift_js_unfolded_vs_refolded":
                            js_torch(last_dist(pre_l), last_dist(post_l))},
              "ts": now_iso()}
        g3["switch_events"].append(ev)
        st3["action"] = "FOLD"
    else:
        g3["switch_events"].append({"event": "no_fire", "step": 3, "p": p3, "ts": now_iso()})
    g3["steps"].append(st3)
    with torch.no_grad():
        out_g3 = model(input_ids=eval0).logits
        g3["eval0_ce_end"] = float(batch_ce(out_g3, eval0))
        torch.save(out_g3.detach().cpu().clone(), os.path.join(OUT, "logs", "logits_G3end.pt"))
    rec["G3"] = g3
    summary_log.write({"phase": "G3_done", "ts": now_iso(),
                       "switches": len([e for e in g3["switch_events"]
                                        if e.get("event") in ("unfold", "fold")]),
                       "eval0_ce_end": g3["eval0_ce_end"]})

    # ================================================= CELL-NULL 噪声带与核对（规则预注册·数值现算）
    ref_l = cur_logits()
    noise_reads = [js_torch(last_dist(cur_logits()), last_dist(ref_l)) for _ in range(3)]
    noise_band = 2.0 * max(noise_reads)
    bound_change, jq = None, None
    for e in g3["switch_events"]:
        if e.get("event") in ("unfold", "fold") and "slots" in e:
            b = e["slots"]["bound_quantity_before"]
            bound_change = abs(b["routed_members"] - 0)
            for k, v in e["slots"].items():
                if isinstance(v, float) and "js" in k:
                    jq = v
    cellnull = esc.es_cell_null(
        {"bound_delta": bound_change if bound_change is not None else 0,
         "logit_js": jq if jq is not None else 0.0}, noise_band)
    rec["CELL_NULL_check"] = {"repeat_reads_js": noise_reads, "noise_band": noise_band,
                              "slot_bound_quantity_change": bound_change,
                              "slot_scatter_shift_js": jq,
                              "es_cell_null": cellnull,
                              "note": "CELL-NULL＝判定面位（verdict 记录承载·0 中断读数链）·判定走主控双审/dsh 供裁径"}

    # ================================================= G4 记账核（G2/G3 账面读数）
    def read_jsonl(p):
        with open(p, "r", encoding="utf-8") as f:
            return [json.loads(x) for x in f if x.strip()]
    l1 = read_jsonl(os.path.join(OUT, "ledgers", "credit_ledger_C1.jsonl"))
    l2 = read_jsonl(os.path.join(OUT, "ledgers", "credit_ledger_C2.jsonl"))
    contribs = [r for r in l1 + l2 if r.get("kind") == "contribution"]
    inters = [r for r in l1 + l2 if r.get("kind") == "interaction"]
    per_step_flow = {}
    for r in contribs:
        per_step_flow[r["step"]] = per_step_flow.get(r["step"], 0.0) + float(r["amount"])
    flows_v = [per_step_flow[s] for s in sorted(per_step_flow) if s in (1, 2, 3)]
    bnorms_v = [s["buffer_grad_norm"] for s in g2["steps"] if s["step"] in (1, 2, 3)]
    coupling = pearson(flows_v, bnorms_v)
    g4 = {"grid": "G4", "config": "记账核：G2/G3 记账面读数·账面外交互项行·账-行为耦合度初值",
          "ledger_rows_total": {"contribution": len(contribs), "interaction": len(inters)},
          "per_step_flow": {str(k): v for k, v in sorted(per_step_flow.items())},
          "approx_declared": True,
          "coupling_init_pearson_r": coupling,
          "coupling_rule": prereg["metrics"]["coupling_init_rule"],
          "boundary": "3 步帽内结论边界＝机制存在性 only〔队147 K1 §3.3 边界条款⑥〕"}
    for cid in (1, 2):
        rows_c = read_jsonl(os.path.join(OUT, "ledgers", f"credit_ledger_C{cid}.jsonl"))
        g4[f"C{cid}_rows"] = {
            "contribution": sum(1 for r in rows_c if r.get("kind") == "contribution"),
            "interaction": sum(1 for r in rows_c if r.get("kind") == "interaction"),
            "note": sum(1 for r in rows_c if r.get("kind") == "note")}
    rec["G4"] = g4

    # ================================================= ES-CELL（完整性族 fail-loud·CELL-NULL＝判定面位记录承载）
    added_keys = [k for k in sorted(dict(model.named_buffers()).keys())
                  if k not in base_keys_before]
    with torch.no_grad():
        _, loss_fin_t = forward_loss(model, train_ids)
    loss_fin = float(loss_fin_t)
    grads = [b.grad for b in bufs if b.grad is not None]
    gnorm_fin = total_grad_norm(grads)
    wall_s = time.time() - START_TS
    disk_b = 0
    for root, _, files in os.walk(OUT):
        for fn in files:
            try:
                disk_b += os.path.getsize(os.path.join(root, fn))
            except OSError:
                pass
    es_ctx = {"keymix": {"base_keys": base_keys_before,
                         "after_keys": sorted(dict(model.named_buffers()).keys()),
                         "membrane_keys": prereg["cell_structure"]["membrane_keys_whitelist"]},
              "sha_before": base_sha["model.safetensors"],
              "sha_after": sha256_file(os.path.join(BASE_DIR, "model.safetensors")),
              "loss": loss_fin, "grad_norm": gnorm_fin,
              "wall_s": wall_s, "disk_b": disk_b,
              "wall_cap": wall_cap, "disk_cap": disk_cap,
              "slots": {"bound_delta": bound_change if bound_change is not None else 0,
                        "logit_js": jq if jq is not None else 0.0},
              "noise_band": noise_band,
              "pressure_sources": ["loss_rate", "logit_kl", "internal_pulse"],
              "switch_steps": [e["step"] for e in g3["switch_events"]
                               if e.get("event") in ("unfold", "fold")],
              "window_T": int(prereg["pressure_governor"]["window_T"])}
    es_report = esc.run_all(es_ctx)
    rec["ES_CELL"] = es_report
    rec["ES_CELL"]["added_keys_runtime"] = added_keys
    hard_bad = [r for r in es_report["bad"] if r["es"] != "CELL-NULL"]
    if hard_bad:
        fail("ES-CELL 完整性族判死（KILLED_FROZEN）: " + json.dumps(hard_bad, ensure_ascii=False))
    cellnull_killed = any(r["es"] == "CELL-NULL" and not r["ok"] for r in es_report["rows"])
    if cellnull_killed:
        summary_log.write({"phase": "CELL_NULL_KILLED_FROZEN_CANDIDATE", "ts": now_iso(),
                           "note": "CELL-NULL 判死候选（0 立此形态候选·判定走主控双审/dsh 供裁径·读数链完整承载 0 洗数据）"})

    # ================================================= A.55 双保留（latest + best·0 删只增）
    os.makedirs(A55_LATEST, exist_ok=True)
    os.makedirs(A55_BEST, exist_ok=True)
    latest = {k: model.get_buffer(k).detach().cpu().clone()
              for k in ("habit_cell_carrier_1", "habit_cell_step_1",
                        "habit_cell_carrier_2", "habit_cell_step_2",
                        "habit_cell_carrier_3")}
    torch.save(latest, os.path.join(A55_LATEST, "m152_g3_end_buffers.pt"))
    best_arm = "G1" if g1["eval0_ce_end"] <= g2["eval0_ce_end"] else "G2"
    if best_arm == "G1":
        best_obj = {"arm": "G1", "member_rows_delta": g1_delta_rows,
                    "judge_basis": "eval0_ce_end 较低臂（G1=%.6f vs G2=%.6f）" %
                                   (g1["eval0_ce_end"], g2["eval0_ce_end"])}
    else:
        best_obj = {"arm": "G2", "buffers": g2_buffers_snap,
                    "judge_basis": "eval0_ce_end 较低臂（G1=%.6f vs G2=%.6f）" %
                                   (g1["eval0_ce_end"], g2["eval0_ce_end"])}
    torch.save(best_obj, os.path.join(A55_BEST, "m152_best_effect.pt"))
    torch.save(g2_buffers_snap, os.path.join(PT_DIR, "m152_g2_end_buffers.pt"))
    torch.save(latest, os.path.join(PT_DIR, "m152_g3_end_buffers.pt"))
    rec["A55"] = {"latest": "WORK/latest_pt/m152_g3_end_buffers.pt",
                  "best": {"arm": best_arm,
                           "path": "WORK/a55_best_pt/m152_best_effect.pt",
                           "judge_basis": best_obj["judge_basis"]},
                  "rule": "判不准留列候选 0 删〔A.55〕·本窗 0 删只增（保守侧〔A.25〕）"}
    summary_log.write({"phase": "A55_done", "ts": now_iso(), "best_arm": best_arm})

    rec["ts_end"] = now_iso()
    rec["wall_s"] = round(wall_s, 2)
    dump(rec, os.path.join(OUT, "run_summary.json"))
    print(json.dumps({"ok": True, "wall_s": rec["wall_s"], "best_arm": best_arm,
                      "es_all_ok": es_report["all_ok"], "cellnull_killed": cellnull_killed,
                      "g1_ce": g1["eval0_ce_end"], "g2_ce": g2["eval0_ce_end"],
                      "switches": len([e for e in g3["switch_events"]
                                       if e.get("event") in ("unfold", "fold")])},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
