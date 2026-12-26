# -*- coding: utf-8 -*-
"""mvp152_r3 —— habit-cell-deposon 迭代第 3 轮修订（爱丽丝·队490·2026-12-26·候选态·0 自宣生效 0 入包 0 入主干）

令源：PI 2026-12-25 08:05:09 帧第三句（verbatim 见 K1·0 释义〔A.47〕）
底本（只读 0 覆盖）：repos/Deposon/habit-cell-deposon/mvpv1/run_mvp152_fix195.py（队195 件·937 行·2 class/13 顶层函数）
生成：gen_r3.py（窗域 win_rev490_20261226/·以 r2 为底·定点替换表驱动·每处旧文恰 1 命中否则 fail-loud）；r2 本身＝gen_r2.py 机械生成底本。
r3 改向〔队490 回执 §二 定谳1/4/5〕＝仅工程卫生/元数据/文档/路径面（泄漏点修＋勘误＋入包必改）·前向/损失/kl/账面语义与浮点运算次序 0 触〔A.27〕。
改向（r1 续）：main() 单体 ≈630 行 → 4 个阶段类（RunContext/GridArms/ContrastProbes/AuditStage）·跨段态挂 ctx；
  辅助层 12 函数→r1 三类沿用（IoKit/ScatterMetrics/GradStats）·JsonlWriter/FoldedHolder 逐句并入·顶层函数余 main() 组合根 1。
  段内语句逐句沿用底本（含注释·判据/读数口径/预注册件/CELL-α 机制面 0 改〔A.27〕）·唯一算法面改动＝js_torch 的 kl 闭包提为
  ScatterMetrics._kl（浮点运算次序 0 变）·pearson 单遍化 0 实施（主控 0 采·改浮点次序）。
Big-O 标注见各方法 docstring（V=词表维·n=样本数·k=梯度个数·C_fwd=一次前向代价·C_bwd=一次反传代价）。
等价核：equiv_r3.py（以 equiv_r2 为底·原 48 例 pre↔r3 回归全保持＋失败面/G3 分支矩阵/dtype·布局/文件集清单/同 OUT 重复隔离/JsonlWriter 边界扩面·CPU tiny 逐位 0 容差·seed=435）。
运行形制与配置面沿底本（env 覆写·本目录非包布局→须设 MVP152_PRESTRC 指向 prestrc150·见等价核）；
r3 改＝输出目录缺省转 MVP152_WORKDIR/run_<id>/ 每运行独立子目录（原 HERE 相对废止）·RunContext 构造参数可注入覆写·/proc 平台门控。
[队494 r4 修订·爱丽丝·2026-12-26·候选态·0 自宣生效 0 入包 0 自推]（append 注·上文 r3 沿革字样 0 回改）·本件自 mvp152_r3.py 派生：
  (a) N1 修复〔回执_主控_队491验收_20261226 §二 定谳 2/4·主控甲读钉定·s3 账面取值时序＝遥测/账面正确性缺陷·非模型/训练机制面〕＝
      FoldedHolder 内加训练专用快照位（_train_y／_train_ygrad／_train_y_pending）＝仅 requires_grad 前向入位·其后首次反传配对·
      eval no_grad 前向 0 触账面状态（既有 _last_x／_last_y／_last_ygrad 语义 0 改＝旁路快照）·ledger_rows_for_step 改取成对快照·
      未成对（训练前向后未反传）即 fail-loud。配对口径边界（如实注）＝「最近训练前向×其后首次反传」＝本件全部账面调用点
      （g2 步序・s3 折叠步）均一前向一反传严格成对；跨多训练前向单反传＝取最近·未配对声明域外。
      g1 member_flow 读数位 0 触（r3 步序内本就前向→反传成对·最小改动）。
  (b) 机制面 0 改〔A.27〕＝前向/损失/kl_3/opt.step/梯度值/浮点运算次序 0 触；直证＝win_rev494_20261226/mech_face_r3_r4.py（r3↔r4 训练损失路径逐位 0 容差）。
  (c) 取用面＝runnable_meta 新增键 candidate_round（有意差异·等价核 intentional 登记）。收敛判定归主控〔A.45〕·本件 0 自评分。
"""
import copy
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
# [队195 F4][队490 c 改] 输出目录：env MVP152_OUT／MVP152_PT_DIR 显式给出＝照用；缺省不再写代码目录＝
#   WORK_DIR/run_<UTC 戳>_<pid>/ 下每运行独立子目录（RunContext 构造时定·见 RunContext._resolve_paths）·r2 缺省 HERE/readings・HERE/pt 废止
OUT = os.environ.get("MVP152_OUT") or None
PT_DIR = os.environ.get("MVP152_PT_DIR") or None
# [队195 F4][队490 c 改] A.55 双保留目录同上（原机1 硬编码→r2 HERE 相对→r3 工作目录每运行独立子目录）
A55_LATEST = os.environ.get("MVP152_A55_LATEST") or None
A55_BEST = os.environ.get("MVP152_A55_BEST") or None
# [队490 c] 工作目录缺省＝cwd/habitcell_work（env MVP152_WORKDIR 可覆写）·0 写代码目录
WORK_DIR = os.environ.get("MVP152_WORKDIR") or os.path.join(os.getcwd(), "habitcell_work")
# [队195 F3] 底座目录须显式配置（原 /root/autodl-tmp/work_cell150/base_qwen3_06b 机1 硬编码→0 缺省机器专属绝对路径）·缺位即 fail-loud 提示设置
# [队490 c 改] 入包位候选：HERE 相对包布局候选位（../base_qwen3_06b＝与 mvpv1/ 并列・../../base_qwen3_06b）三件齐者取首·0 机器专属绝对路径·env 优先·全缺位即 fail-loud（F3 文案沿）
_BASE_CANDIDATES = (os.path.normpath(os.path.join(HERE, os.pardir, "base_qwen3_06b")),
                    os.path.normpath(os.path.join(HERE, os.pardir, os.pardir, "base_qwen3_06b")))
BASE_DIR = os.environ.get("MVP152_BASE_DIR") or next(
    (c for c in _BASE_CANDIDATES
     if all(os.path.isfile(os.path.join(c, _f)) for _f in ("model.safetensors", "config.json", "tokenizer.json"))), None)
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


class IoKit:
    """文件/JSON/时间/报错工具（append-only 写面语义沿底本·0 回滚）。"""

    @staticmethod
    def fail(msg):
        raise RuntimeError(f"[fail-loud] {msg}")

    @staticmethod
    def now_iso():
        return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

    @staticmethod
    def sha256_file(p):
        """O(bytes)：1 MiB 分块读·流式·内存 O(1 MiB)。"""
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for c in iter(lambda: f.read(1 << 20), b""):
                h.update(c)
        return h.hexdigest()

    @staticmethod
    def load_json(p):
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def dump(obj, path):
        """O(bytes(obj))：indent=2 缩进序列化·原子性 0 保证（沿底本）。"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
        return path


def stage_req(ctx, stage, attrs, folded=None):
    """[队490 a] 段序前置显式核：跨段态属性须在位（缺位即 fail-loud 文案·代替裸 AttributeError）·folded 需求核。
    仅核存在性与布尔态（0 前向 0 数值面）·段内算术 0 触〔A.27〕。"""
    miss = [a for a in attrs if not hasattr(ctx, a)]
    if miss:
        IoKit.fail(f"段序前置缺位〔{stage}〕：ctx 缺 {miss}（段序＝setup→g1→g2→j1→j3→g3→cell_null→g4→es_cell→finish）")
    if folded is not None and bool(ctx.holder.folded) != folded:
        IoKit.fail(f"段序前置态〔{stage}〕：holder.folded={ctx.holder.folded}≠{folded}（须前段留态）")


class ScatterMetrics:
    """散射度量族（末位分布／JS／KL／批交叉熵／前向损失）·底本「散射度量」段逐句沿用。"""

    @staticmethod
    def last_dist(logits):
        """O(V)：末位 softmax。"""
        return F.softmax(logits[0, -1, :].float(), dim=-1)

    @staticmethod
    def _kl(a, b):
        """O(V)：KL(a‖b)·a/b 下限 1e-12（底本 js_torch 内闭包体逐句同·r2 提为方法级＝去每次调用重建闭包）。
        算子级（stub 实跑·TorchDispatchMode）＝clamp_min 2＋div 1＋log 1＋mul 1＋sum 1＝6 aten 调用；等价声明限定〔队490 a〕＝
        同 torch 版本/device/dtype 的 eager 执行未猴子补丁（CPU fp32 逐位实证）·跨 dtype/device/版本/编译 0 声明。"""
        a = a.clamp_min(1e-12); b = b.clamp_min(1e-12)
        return (a * (a / b).log()).sum()

    @staticmethod
    def js_torch(p, q):
        """O(V)：三阶段（m＝(p＋q)/2＋两次 _kl）·r2＝kl 提为方法级〔队428 K7 采认子集〕·浮点运算次序 0 变。
        算子级计数未展开〔队490 b·挑刺9 采〕（stub 实跑 js_torch 一次＝18 aten 调用含 float() 收口 1·证据 counts_r3.json）·等价声明限同 torch/device/dtype〔队490 a〕。"""
        m = 0.5 * (p + q)
        return float(0.5 * ScatterMetrics._kl(p, m) + 0.5 * ScatterMetrics._kl(q, m))

    @staticmethod
    def kl_torch(p, q):
        """O(V)。"""
        p = p.clamp_min(1e-12); q = q.clamp_min(1e-12)
        return float((p * (p / q).log()).sum())

    @staticmethod
    def batch_ce(logits, ids):
        """O(B·(T-1)·V)：交叉熵（与 forward_loss 同式·底本两存 0 合并〔A.27 守正〕）。"""
        lm_logits = logits[:, :-1, :]
        labels = ids[:, 1:]
        return F.cross_entropy(lm_logits.reshape(-1, lm_logits.shape[-1]),
                               labels.reshape(-1))

    @staticmethod
    def forward_loss(model, ids):
        """O(model 前向)＋O(B·(T-1)·V)。"""
        out = model(input_ids=ids).logits
        lm_logits = out[:, :-1, :]
        loss = F.cross_entropy(lm_logits.reshape(-1, lm_logits.shape[-1]),
                               ids[:, 1:].reshape(-1))
        return out, loss


class GradStats:
    """梯度统计族·底本「折叠承载面」后置辅助段逐句沿用。"""

    @staticmethod
    def pearson(xs, ys):
        """O(n)·三次扫描（Σx·Σy→Σ平方→Σ叉积）；n<2 或零方差→None（沿底本）。"""
        n = len(xs)
        if n < 2:
            return None
        mx, my = sum(xs) / n, sum(ys) / n
        sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
        sy = math.sqrt(sum((y - my) ** 2 for y in ys))
        if sx == 0 or sy == 0:
            return None
        return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)

    @staticmethod
    def total_grad_norm(grads):
        """O(Σd_k)：异形 grads（carrier[3072]＋step[4]）总范数＝sqrt(Σ‖g‖²)（attempt1 教训修正·fail-loud 沿）。"""
        return float(math.sqrt(sum(float(g.norm()) ** 2 for g in grads))) if grads else 0.0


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
            IoKit.fail("down_proj out 形 <8 行·成员行选段不可行 fail-loud")
        self.n_out, self.n_in = int(W.shape[0]), int(W.shape[1])
        self.device = W.device
        self.folded = False
        self.pulse_gain = 1.0
        self.mode = "normal"
        self.rows_delta = None
        self._last_x = None
        self._last_y = None
        self._last_ygrad = None
        # [队494 N1] 训练专用快照位（账面取用面）：仅 requires_grad 前向入位·其后首次反传配对·eval no_grad 前向 0 触
        self._train_y = None
        self._train_ygrad = None
        self._train_y_pending = False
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
        if out.requires_grad:              # [队494 N1] 仅训练前向图入账面快照·eval no_grad 前向 0 触账面状态
            self._train_y = out.detach()
            self._train_y_pending = True

    def _bw_hook(self, mod, grad_input, grad_output):
        self._last_ygrad = grad_output[0].detach()
        if self._train_y_pending:        # [队494 N1] 与最近训练前向成对（一前向一反传＝严格成对）
            self._train_ygrad = grad_output[0].detach()
            self._train_y_pending = False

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
                IoKit.fail(f"buffer {cname} 已在（0 重注册 fail-loud）")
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
            IoKit.fail(f"buffer {cname} 已在（0 重注册 fail-loud）")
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
        """加法式账面行（一阶流形制·队151 同构·近似声明沿 ALG-CELL-5）。
        [队494 N1] y/gy 取训练专用成对快照（_train_y×_train_ygrad＝同源于训练前向图）·0 取 _last_y（r3＝随每次前向覆写＝
        s3 步序〔训练前向→eval no_grad 前向→反传→账面〕下 y 取自 eval 前向＝语义混入/形状失配·回执_主控_队491验收 §二 定谳 2）。"""
        y = self._train_y
        gy = self._train_ygrad
        if y is None or gy is None or self._train_y_pending:
            IoKit.fail("ledger 遥测缺位（hooks 未触发或训练前向未配对反传）fail-loud")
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
                                 "ts": IoKit.now_iso()})
            mem = list(range(r0, r1 + 1))
            for a in range(len(mem)):
                for b in range(a + 1, len(mem)):
                    ia, ib = mem[a], mem[b]
                    dot = float((gg[..., ia] * gg[..., ib]).sum())
                    inters.append({"type": "interaction", "cell": f"C{cid}",
                                   "node_i": f"r{ia}", "node_j": f"r{ib}",
                                   "step": step, "grad_dot": dot, "ts": IoKit.now_iso()})
        return contribs, inters


class RunContext:
    """运行上下文（跨段共享态的唯一持有者）＋启动链（setup）＋main() 内两个嵌套 def 提升的方法。"""

    def __init__(self, prestrc=None, prereg_path=None, out=None, pt_dir=None, a55_latest=None, a55_best=None,
                 base_dir=None, device=None, work_dir=None):
        """[队490 a/c] 配置态可注入覆写（见 _resolve_paths）·0 实参＝模块级 env 口径沿。"""
        self.ctx = self  # 本类即上下文持有者
        self._resolve_paths(locals())
    _DIR_NAMES = {"OUT": "readings", "PT_DIR": "pt", "A55_LATEST": os.path.join("a55", "latest_pt"), "A55_BEST": os.path.join("a55", "best_pt")}

    def _resolve_paths(self, inj):
        """[队490 a/c] 配置态 RunContext 级可注入（构造参数＞env＞缺省）·非路径面缺省行为 0 变。
        输出目录缺省＝WORK_DIR/run_<UTC 戳>_<pid>_<进程内序号>/<位>（每运行独立子目录·0 写代码目录〔队490 c〕）·env/注入显式给出＝照用（0 隔离·自担）。
        如实边界：模块级名仍为同进程全局态（后写覆盖先写＝同进程多实例异配置互扰·0 隔离声明·多配置径＝多进程）。"""
        g = globals()
        for k, G in (("prestrc", "PRESTRC"), ("prereg_path", "PREREG_PATH"), ("base_dir", "BASE_DIR"), ("device", "DEVICE")):
            if inj[k]:
                g[G] = inj[k]
        g["_RUN_SEQ"] = g.get("_RUN_SEQ", 0) + 1
        rid = "run_%s_%d_%04d" % (time.strftime("%Y%m%dT%H%M%S", time.gmtime(g["START_TS"])), os.getpid(), g["_RUN_SEQ"])
        wd = inj["work_dir"] or g["WORK_DIR"]
        rs = g.setdefault("_RESOLVED_DIRS", set())   # 缺省解析值登记（同进程再构造＝重解析→每运行独立）
        for k, G in (("out", "OUT"), ("pt_dir", "PT_DIR"), ("a55_latest", "A55_LATEST"), ("a55_best", "A55_BEST")):
            if inj[k] is not None:
                g[G] = inj[k]            # 显式注入＝照用
                rs.discard(G)
            elif g[G] is None or g[G] in rs:   # env 未给（或仅前次缺省解析值）→每运行独立子目录
                g[G] = os.path.join(wd, rid, self._DIR_NAMES[G])
                rs.add(g[G])
        self.run_id = rid

    def cur_logits(self):
        """评估句末 logits（main() 内嵌套 def cur_logits 逐句提升·no-grad）。O(1·C_fwd)"""
        ctx = self.ctx
        with torch.no_grad():
            return ctx.model(input_ids=ctx.eval0).logits

    def read_jsonl(self, p):
        """JSONL 读回（main() 内嵌套 def read_jsonl 逐句提升）。O(bytes)"""
        with open(p, "r", encoding="utf-8") as f:
            return [json.loads(x) for x in f if x.strip()]

    def setup(self):
        """启动链与上下文装配（底本 main() :303–:431 逐句）：预注册钉定→目录/种子/设备→底座指纹核与加载→
    分词→fresh eval→registry/ledgers/holder 安装→rec 初始化。O(底座加载＋Σ|text| 分词＋1 次 fresh-eval 前向)＋I/O＝sha256_file 4
    （prereg 1＋model.safetensors 钉核 1＋base_sha 内 model.safetensors/config.json 2）〔队490 b 勘误·stub 实跑 setup 模型前向＝1（原「3 次前向」误）·计数证据 win_rev490_20261226/ev/counts_r3.json〕。
    跨段共享态一律挂 self（ctx）·各阶段类经 ctx 取用＝职责边界在「阶段」而不在「共享变量」。"""
        ctx = self.ctx
        if not os.path.exists(PREREG_PATH):     # [队490 c] 缺位核前移（r2 位于 load_json 之后＝先抛 FileNotFoundError·fail-loud 文案分支不可达）
            IoKit.fail(f"预注册件缺位 {PREREG_PATH}")
        ctx.prereg = IoKit.load_json(PREREG_PATH)
        fz = ctx.prereg["frozen_values"]
        ctx.seed = int(fz["seed"]); ctx.steps = int(fz["steps_per_grid"])
        ctx.lr = float(fz["lr"]); ctx.eps = float(fz["perturb_eps"])
        ctx.pseeds = [int(s) for s in fz["perturb_seeds_x3"]]
        ctx.wall_cap = float(fz["wall_cap_min"]) * 60.0
        ctx.disk_cap = float(fz["disk_cap_mb"]) * 1e6
        trunc = int(ctx.prereg["data"]["seq_trunc"])

        # 先钉后跑 mtime 硬序（ALG-P2 沿）〔队490 c 缺位核已前移至 load 之前〕
        # [队195 F1] 预注册件指纹钉定（在册件一致核·漂移即 fail-loud·0 带病续跑）
        _prereg_sha16 = IoKit.sha256_file(PREREG_PATH)[:16]
        if _prereg_sha16 != PREREG_SHA16_PIN:
            IoKit.fail(f"预注册件指纹漂移 sha16={_prereg_sha16}≠钉定 {PREREG_SHA16_PIN}（path={PREREG_PATH}）")
        if os.path.getmtime(PREREG_PATH) >= START_TS:
            IoKit.fail("预注册件 mtime 不早于运行启动（mtime 硬序 fail-loud）")

        os.makedirs(OUT, exist_ok=True)
        os.makedirs(PT_DIR, exist_ok=True)
        for sub in ("registry", "ledgers", "logs"):
            os.makedirs(os.path.join(OUT, sub), exist_ok=True)
        ctx.summary_log = JsonlWriter(os.path.join(OUT, "logs", "m152_progress.jsonl"))

        torch.manual_seed(ctx.seed)
        torch.cuda.manual_seed_all(ctx.seed)
        if DEVICE not in ("cuda", "cpu"):
            IoKit.fail(f"MVP152_DEVICE 仅 cuda|cpu（现值={DEVICE}）")
        if DEVICE == "cuda":
            if not torch.cuda.is_available():
                IoKit.fail("cuda unavailable（实机行使窗 GPU 域 fail-loud）")
            ctx.dev = "cuda"
            gpu_name = torch.cuda.get_device_name(0)
        else:
            # [队195 F5] cpu 档＝启动链探针/非 GPU 读数面（预注册件 GPU 域读数口径 0 改·本档产出 0 入 experiments 读数面）
            ctx.dev = "cpu"
            gpu_name = "cpu(队195 F5 启动链探针档·非 GPU 读数面)"
            ctx.summary_log.write({"phase": "device_cpu_probe_mode", "ts": IoKit.now_iso(),
                               "note": "MVP152_DEVICE=cpu＝启动链探针档·非 GPU 读数面·产出 0 入 experiments 读数面"})

        from transformers import AutoTokenizer, AutoModelForCausalLM
        # [队195 F3] 底座目录显式配置核（缺位/缺件/指纹漂移即 fail-loud）
        if not BASE_DIR:
            IoKit.fail("MVP152_BASE_DIR 未设（队195 F3：底座目录须显式配置·0 缺省机器专属绝对路径）·export MVP152_BASE_DIR=<Qwen3-0.6B 本地目录>")
        for _f in ("model.safetensors", "config.json", "tokenizer.json"):
            if not os.path.isfile(os.path.join(BASE_DIR, _f)):
                IoKit.fail(f"底座目录缺件 {os.path.join(BASE_DIR, _f)}（MVP152_BASE_DIR={BASE_DIR}）")
        _base_sha16 = IoKit.sha256_file(os.path.join(BASE_DIR, "model.safetensors"))[:16]
        if _base_sha16 != BASE_SHA16_PIN:
            IoKit.fail(f"底座指纹漂移 model.safetensors sha16={_base_sha16}≠钉定 {BASE_SHA16_PIN}")
        ctx.summary_log.write({"phase": "base_pin_ok", "ts": IoKit.now_iso(), "base_dir": BASE_DIR,
                           "model_sha256_16": _base_sha16, "prereg_sha256_16": PREREG_SHA16_PIN,
                           "prestrc": PRESTRC, "device": ctx.dev})
        tok = AutoTokenizer.from_pretrained(BASE_DIR, local_files_only=True)
        # [队195 F5] 配置/分词器阶段达成直证（探针判据＝越过路径/模块错误阶段进入配置/模型加载阶段）
        ctx.summary_log.write({"phase": "tokenizer_loaded", "ts": IoKit.now_iso(), "base_dir": BASE_DIR,
                           "vocab_size": int(len(tok)), "device": ctx.dev})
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
            # [队490 c] procfs 平台门控：非 Linux/无 /proc/meminfo→跳过 MemAvailable 读取并登记（0 中断启动链·判定仅凭 cgroup 上限/0 上限＝不拦）
            _mem_av = None
            _meminfo_src = "skipped(no-procfs)"
            if sys.platform.startswith("linux") and os.path.isfile("/proc/meminfo"):
                with open("/proc/meminfo") as _f:
                    for _l in _f:
                        if _l.startswith("MemAvailable:"):
                            _mem_av = int(_l.split()[1]) * 1024; break
                _meminfo_src = "/proc/meminfo"
            _caps = [x for x in (_cg_max, _mem_av) if x is not None]
            _avail_b = min(_caps) if _caps else None
            ctx.summary_log.write({"phase": "cpu_load_preflight", "ts": IoKit.now_iso(),
                               "safetensors_b": _st_b, "est_need_b": _need_b,
                               "cgroup_memory_max_b": _cg_max, "mem_available_b": _mem_av,
                               "avail_cap_b": _avail_b, "meminfo_source": _meminfo_src})   # [队490 c] 新增登记键（有意差异·等价核剔键登记）
            if _avail_b is not None and _need_b > _avail_b:
                IoKit.fail(f"CPU_FULL_LOAD_INFEASIBLE 全量加载不可行：估算需 ≈{_need_b} B > 可用上限 {_avail_b} B"
                     f"（cgroup memory.max={_cg_max} B·MemAvailable={_mem_av} B）·如实退出 0 加载（队195 F5·需放宽 cgroup 或有卡机）")
        ctx.model = AutoModelForCausalLM.from_pretrained(BASE_DIR, torch_dtype=torch.float32,
                                                     local_files_only=True).to(ctx.dev)
        ctx.model.eval()
        load_s = round(time.time() - t0_load, 2)

        ctx.base_sha = {f: IoKit.sha256_file(os.path.join(BASE_DIR, f))
                    for f in ("model.safetensors", "config.json")}
        ctx.base_keys_before = sorted(dict(ctx.model.named_buffers()).keys())
        n_params = sum(p.numel() for p in ctx.model.parameters())
        ctx.summary_log.write({"phase": "base_load", "ts": IoKit.now_iso(), "device": ctx.dev,
                           "gpu": gpu_name, "load_s": load_s,
                           "base_sha256_16": {k: v[:16] for k, v in ctx.base_sha.items()},
                           "buffers_before_n": len(ctx.base_keys_before), "fp32_params": n_params})

        ctx.train_ids = torch.cat([tok(t, truncation=True, max_length=trunc,
                                   return_tensors="pt").input_ids.to(ctx.dev)
                               for t in ctx.prereg["data"]["train_text"]], dim=1)
        ctx.eval_ids = [tok(t, truncation=True, max_length=trunc,
                        return_tensors="pt").input_ids.to(ctx.dev)
                    for t in ctx.prereg["data"]["eval_set_x8"]]
        ctx.eval0 = ctx.eval_ids[int(ctx.prereg["data"]["eval_anchor_index"])]

        with torch.no_grad():
            logits_base = ctx.model(input_ids=ctx.eval0).logits.detach().clone()
            ce_fresh = float(ScatterMetrics.batch_ce(logits_base, ctx.eval0))
            ctx.dist_base = ScatterMetrics.last_dist(logits_base)
        ctx.summary_log.write({"phase": "fresh_eval", "ts": IoKit.now_iso(), "fresh_eval0_ce": ce_fresh,
                           "train_len": int(ctx.train_ids.shape[1]), "eval0_len": int(ctx.eval0.shape[1])})
        if not math.isfinite(ce_fresh):
            IoKit.fail("fresh eval CE 非有限（ES4_NONFINITE）")

        registry = ca.CellRegistry(os.path.join(OUT, "registry", "cell_registry.jsonl"))
        ctx.ledgers = {cid: ca.CreditLedger(os.path.join(OUT, "ledgers", f"credit_ledger_C{cid}.jsonl"))
                   for cid in (1, 2)}
        ctx.holder = FoldedHolder(ctx.model, ctx.prereg, registry, ctx.ledgers)
        ctx.holder.pristine_backup_rows()
        ctx.summary_log.write({"phase": "holder_install", "ts": IoKit.now_iso(),
                           "member_layer": ctx.holder.layer_name,
                           "weight_shape": [ctx.holder.n_out, ctx.holder.n_in]})

        ctx.rec = {"prereg_id": ctx.prereg["prereg_id"], "ts_start": IoKit.now_iso(), "device": ctx.dev,
               "gpu": gpu_name, "fp32_params": n_params, "fresh_eval0_ce": ce_fresh,
               "runnable_meta": {"runner": os.path.basename(__file__), "base_sha256_16": _base_sha16,   # [队490 c 改] 实际文件名（原底本字面 run_mvp152_fix195.py＝有意差异·等价核登记）   # [队195 F1/F3/F5] 启动配置面登记
                                 "prereg_sha256_16": _prereg_sha16, "prestrc": PRESTRC,
                                 "readings_face": "非 GPU 读数面（启动链探针档·0 入 experiments）" if DEVICE == "cpu" else "GPU 实机读数面",   # [队494 r4] 下行新增键＝有意差异·等价核 intentional 登记
                                 "candidate_round": "r4"}}



class GridArms:
    """训练臂族（G1 基线／G2 折叠挂载／G3 切换一回合）＝会改模型权重或细胞 buffers 的全部段。"""

    def __init__(self, ctx):
        self.ctx = ctx

    def g1(self):
        """G1 基线臂（:433–:466 逐句）：成员行梯度掩码 SGD。前向＝steps 训练＋1 评估（stub 实跑 3＋1＝4）·反传 steps（3）
        ·每步另有 8 行 member_flow 求和 O(8·|y|)〔队490 b 勘误·原注漏 flow 行〕。O(steps·(C_fwd＋C_bwd＋8·|y|))＋1 评估前向。"""
        ctx = self.ctx
        stage_req(ctx, "g1", ("model", "holder", "lr", "steps", "train_ids", "eval0", "rec", "summary_log"), folded=False)
        for p in ctx.model.parameters():
            p.requires_grad_(False)
        W = ctx.holder.lin.weight
        W.requires_grad_(True)
        opt1 = torch.optim.SGD([W], lr=ctx.lr)
        ctx.g1 = {"grid": "G1", "config": "基线：fresh·无细胞·C3 形 fp32·SGD lr=1e-5·3 步·训练域＝成员行 r0..r7（梯度掩码）",
              "steps": []}
        for st in range(1, ctx.steps + 1):
            out, loss = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
            opt1.zero_grad(set_to_none=True)
            loss.backward()
            with torch.no_grad():
                if W.grad is None:
                    IoKit.fail("G1 W.grad 缺位")
                W.grad[8:, :] = 0.0
                gnorm = float(W.grad[0:8].norm())
                if not all(math.isfinite(v) for v in (float(loss), gnorm)):
                    IoKit.fail("G1 非有限读数（ES4_NONFINITE kill line）")
                opt1.step()
            yy, gg = ctx.holder._last_y[0].float(), ctx.holder._last_ygrad[0].float()
            flows = {f"r{i}": float((gg[..., i] * yy[..., i]).sum()) for i in range(8)}
            ctx.g1["steps"].append({"step": st, "train_loss": float(loss),
                                "grad_rows_norm": gnorm,
                                "member_flow_sum": sum(flows.values()),
                                "member_flows": flows, "ts": IoKit.now_iso()})
        with torch.no_grad():
            out_g1 = ctx.model(input_ids=ctx.eval0).logits
            ctx.g1["eval0_ce_end"] = float(ScatterMetrics.batch_ce(out_g1, ctx.eval0))
            torch.save(out_g1.detach().cpu().clone(), os.path.join(OUT, "logs", "logits_G1end.pt"))
        ctx.rec["G1"] = copy.deepcopy(ctx.g1)   # [队490 a] 深拷贝快照入账（r2 别名＝后改同步改审计记录）
        ctx.g1_delta_rows = W[0:8].detach().cpu().clone()   # A.55 候选（pristine 恢复前捕获）
        ctx.holder.restore_pristine_rows()
        ctx.summary_log.write({"phase": "G1_done", "ts": IoKit.now_iso(), "eval0_ce_end": ctx.g1["eval0_ce_end"]})

    def g2(self):
        """G2 折叠挂载臂（:468–:519 逐句）：细胞 buffers 训练＋账面行。前向＝1 起始评估＋steps 训练＋1 末评估（stub 实跑 1＋3＋1＝5）·反传 steps（3）
        ·账面行每步＝贡献 8（成员行）＋交互 C(4,2)×2＝12（成员对·stub 实跑）·遥测求和＝成员行数×|y|＋成员对数×|g|〔队490 b 勘误〕。
        O(steps·(C_fwd＋C_bwd＋成员行·|y|＋成员对·|g|))＋2 评估前向。"""
        ctx = self.ctx
        stage_req(ctx, "g2", ("model", "holder", "rec", "ledgers", "lr", "steps", "train_ids", "eval0", "dist_base"), folded=False)
        for p in ctx.model.parameters():
            p.requires_grad_(False)
        ctx.holder.register_cell(1, 0, 3)
        ctx.holder.register_cell(2, 4, 7)
        ctx.holder.register_cell(3, None, None, empty=True)
        ctx.bufs = ctx.holder.trainable()
        if len(ctx.bufs) != 4:
            IoKit.fail("细胞 trainable buffers 数非 4 fail-loud")
        ctx.opt2 = torch.optim.SGD(ctx.bufs, lr=ctx.lr)
        ctx.holder.fold()
        ctx.g2 = {"grid": "G2", "config": "折叠挂载：ALG-CELL-1/2·k=2·束秩 1·W_eff[i]=s_i·c_k·3 步·训练域＝细胞 buffers only",
              "steps": []}
        with torch.no_grad():
            _, g2_start_loss = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
        ctx.g2["start_loss"] = float(g2_start_loss)
        for st in range(1, ctx.steps + 1):
            out, loss = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
            ctx.opt2.zero_grad(set_to_none=True)
            loss.backward()
            rows, inters = ctx.holder.ledger_rows_for_step(st)
            for r in rows:
                (ctx.ledgers[1] if r["cell"] == "C1" else ctx.ledgers[2]).contribution(
                    r["node"], r["step"], r["flow"])
            for it in inters:
                (ctx.ledgers[1] if it["cell"] == "C1" else ctx.ledgers[2]).interaction(
                    it["node_i"], it["node_j"], it["step"], it["grad_dot"])
            with torch.no_grad():
                grads = [b.grad for b in ctx.bufs if b.grad is not None]
                bnorm = GradStats.total_grad_norm(grads)
                if not all(math.isfinite(v) for v in (float(loss), bnorm)):
                    IoKit.fail("G2 非有限读数（ES4_NONFINITE kill line）")
                ctx.opt2.step()
            ctx.g2["steps"].append({"step": st, "train_loss": float(loss),
                                "buffer_grad_norm": bnorm,
                                "ledger_contrib_rows": len(rows),
                                "interaction_rows": len(inters), "ts": IoKit.now_iso()})
        ctx.ledgers[1].declare_approx()
        ctx.ledgers[2].declare_approx()
        with torch.no_grad():
            out_g2 = ctx.model(input_ids=ctx.eval0).logits
            ctx.g2["eval0_ce_end"] = float(ScatterMetrics.batch_ce(out_g2, ctx.eval0))
            ctx.g2["eval0_js_vs_base"] = ScatterMetrics.js_torch(ScatterMetrics.last_dist(out_g2), ctx.dist_base)
            torch.save(out_g2.detach().cpu().clone(), os.path.join(OUT, "logs", "logits_G2end.pt"))
        ctx.logits_g2end = out_g2.detach().clone()
        ctx.rec["G2"] = copy.deepcopy(ctx.g2)   # [队490 a] 深拷贝快照入账
        ctx.summary_log.write({"phase": "G2_done", "ts": IoKit.now_iso(),
                           "eval0_ce_end": ctx.g2["eval0_ce_end"],
                           "js_vs_base": ctx.g2["eval0_js_vs_base"]})
        ctx.g2_buffers_snap = {k: ctx.model.get_buffer(k).detach().cpu().clone()
                           for k in ("habit_cell_carrier_1", "habit_cell_step_1",
                                     "habit_cell_carrier_2", "habit_cell_step_2")}

    def g3(self):
        """G3 切换一回合（:666–:804 逐句）：压力标定＋三步迟滞切换。前向＝1 锚定＋3 标定×2（train＋eval）＋s1 2＋s2 2＋s3 2＋末评估 1＝14 无条件
        ·事件探针＝展开 +1・重折 +2 → 至多 17（stub 实跑 17＝unfold@1＋fold@3）·反传 ≤1（s3 展开态＝0·stub 实跑 0）〔队490 b 勘误·原「≤6·C_fwd」误〕。
        O(≤17·C_fwd＋≤1·C_bwd)。"""
        ctx = self.ctx
        stage_req(ctx, "g3", ("model", "holder", "opt2", "bufs", "logits_g2end", "dist_base", "train_ids", "eval0", "prereg", "ledgers", "rec"), folded=True)
        ctx.g3 = {"grid": "G3", "alpha": 1.0, "beta": 1.0, "steps": [], "switch_events": []}
        with torch.no_grad():
            _, loss_0t = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
        loss_0 = float(loss_0t)
        p_cals = []
        for _ in range(3):
            with torch.no_grad():
                _, li_t = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
                kl_i = ScatterMetrics.kl_torch(ScatterMetrics.last_dist(ctx.model(input_ids=ctx.eval0).logits), ctx.dist_base)
            p_cals.append(abs(float(li_t) - loss_0) + kl_i)
        mu_c = sum(p_cals) / len(p_cals)
        sig_c = math.sqrt(sum((p - mu_c) ** 2 for p in p_cals) / (len(p_cals) - 1)) if len(p_cals) > 1 else 0.0
        theta_hi = mu_c + 3.0 * sig_c
        theta_lo = mu_c + 0.5 * sig_c
        ctx.g3.update({"loss_0_anchor": loss_0, "calib_p": p_cals, "mu_c": mu_c, "sigma_c": sig_c,
                   "theta_hi": theta_hi, "theta_lo": theta_lo,
                   "theta_rule": ctx.prereg["pressure_governor"]["theta_rule"]})
        loss_prev = loss_0
        # s1 脉冲步（γ=3.0·预置内部状态脉冲）
        ctx.holder.pulse_gain = 3.0
        out, loss_1t = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
        with torch.no_grad():
            kl_1 = ScatterMetrics.kl_torch(ScatterMetrics.last_dist(ctx.model(input_ids=ctx.eval0).logits), ctx.dist_base)
        p1 = abs(float(loss_1t) - loss_prev) + kl_1
        st1 = {"step": 1, "pulse": True, "state_in": "FOLDED", "loss": float(loss_1t),
               "kl_vs_base": kl_1, "p": p1, "ts": IoKit.now_iso()}
        if p1 > theta_hi:
            ctx.holder.pulse_gain = 1.0
            with torch.no_grad():
                post_logits = ctx.model(input_ids=ctx.eval0).logits
            slots = {"bound_quantity_before": {"active_carriers": ctx.holder.active_carriers(),
                                               "routed_members": ctx.holder.routed_members()},
                     "scatter_shift_js_pre_folded_nopulse_vs_post_unfolded":
                         ScatterMetrics.js_torch(ScatterMetrics.last_dist(ctx.logits_g2end), ScatterMetrics.last_dist(post_logits))}
            ctx.holder.unfold()
            ev = {"event": "unfold", "step": 1, "trigger": "p>theta_hi", "p": p1,
                  "theta_hi": theta_hi, "slots": slots, "ts": IoKit.now_iso()}
            ctx.g3["switch_events"].append(ev)
            st1["action"] = "UNFOLD"
        else:
            ctx.holder.pulse_gain = 1.0
            st1["action"] = "none"
            ctx.g3["switch_events"].append({"event": "no_fire", "step": 1, "p": p1,
                                        "theta_hi": theta_hi, "ts": IoKit.now_iso()})
        ctx.g3["steps"].append(st1)
        loss_prev = float(loss_1t)
        # s2 无脉冲步
        out, loss_2t = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
        with torch.no_grad():
            kl_2 = ScatterMetrics.kl_torch(ScatterMetrics.last_dist(ctx.model(input_ids=ctx.eval0).logits), ctx.dist_base)
        p2 = abs(float(loss_2t) - loss_prev) + kl_2
        st2 = {"step": 2, "pulse": False, "state_in": "UNFOLDED" if not ctx.holder.folded else "FOLDED",
               "loss": float(loss_2t), "kl_vs_base": kl_2, "p": p2, "ts": IoKit.now_iso()}
        if (not ctx.holder.folded) and p2 < theta_lo:
            with torch.no_grad():
                pre_l = ctx.model(input_ids=ctx.eval0).logits
            ctx.holder.fold()
            with torch.no_grad():
                post_l = ctx.model(input_ids=ctx.eval0).logits
            ev = {"event": "fold", "step": 2, "trigger": "p<theta_lo", "p": p2,
                  "theta_lo": theta_lo,
                  "slots": {"bound_quantity_before": {"active_carriers": ctx.holder.active_carriers(),
                                                      "routed_members": ctx.holder.routed_members()},
                            "scatter_shift_js_unfolded_vs_refolded":
                                ScatterMetrics.js_torch(ScatterMetrics.last_dist(pre_l), ScatterMetrics.last_dist(post_l))},
                  "ts": IoKit.now_iso()}
            ctx.g3["switch_events"].append(ev)
            st2["action"] = "FOLD"
        else:
            st2["action"] = "none"
            ctx.g3["switch_events"].append({"event": "no_fire", "step": 2, "p": p2,
                                        "state": "UNFOLDED" if not ctx.holder.folded else "FOLDED",
                                        "ts": IoKit.now_iso()})
        ctx.g3["steps"].append(st2)
        loss_prev = float(loss_2t)
        # s3 状态自适应步
        out, loss_3t = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
        with torch.no_grad():
            kl_3 = ScatterMetrics.kl_torch(ScatterMetrics.last_dist(ctx.model(input_ids=ctx.eval0).logits), ctx.dist_base)
        loss_3 = float(loss_3t)
        st3 = {"step": 3, "pulse": False, "state_in": "FOLDED" if ctx.holder.folded else "UNFOLDED",
               "loss": loss_3, "kl_vs_base": kl_3, "ts": IoKit.now_iso()}
        if ctx.holder.folded:
            ctx.opt2.zero_grad(set_to_none=True)
            loss_3t.backward()
            rows, inters = ctx.holder.ledger_rows_for_step(4)
            for r in rows:
                (ctx.ledgers[1] if r["cell"] == "C1" else ctx.ledgers[2]).contribution(
                    r["node"], r["step"], r["flow"])
            for it in inters:
                (ctx.ledgers[1] if it["cell"] == "C1" else ctx.ledgers[2]).interaction(
                    it["node_i"], it["node_j"], it["step"], it["grad_dot"])
            with torch.no_grad():
                grads = [b.grad for b in ctx.bufs if b.grad is not None]
                bnorm3 = GradStats.total_grad_norm(grads)
                if not all(math.isfinite(v) for v in (loss_3, bnorm3, kl_3)):
                    IoKit.fail("G3 非有限读数（ES4_NONFINITE kill line）")
                ctx.opt2.step()
            st3.update({"ledger_rows": len(rows), "opt_step": True})
        else:
            st3.update({"ledger_rows": 0, "opt_step": False,
                        "note": "展开态 buffers 出图→0 梯度 0 步（训练域局限如实注·非账面豁免·近似声明沿）"})
        p3 = abs(loss_3 - loss_prev) + kl_3
        st3["p"] = p3
        st3["action"] = "none"
        if ctx.holder.folded and p3 > theta_hi:
            st3["action"] = "UNFOLD_(cell_osc_watch)"
            ctx.g3["switch_events"].append({"event": "unfold", "step": 3,
                                        "trigger": "p>theta_hi@step3", "p": p3,
                                        "theta_hi": theta_hi, "ts": IoKit.now_iso()})
            ctx.holder.unfold()
        elif (not ctx.holder.folded) and p3 < theta_lo:
            with torch.no_grad():
                pre_l = ctx.model(input_ids=ctx.eval0).logits
            ctx.holder.fold()
            with torch.no_grad():
                post_l = ctx.model(input_ids=ctx.eval0).logits
            ev = {"event": "fold", "step": 3, "trigger": "p<theta_lo@step3", "p": p3,
                  "theta_lo": theta_lo,
                  "slots": {"bound_quantity_before": {"active_carriers": ctx.holder.active_carriers(),
                                                      "routed_members": ctx.holder.routed_members()},
                            "scatter_shift_js_unfolded_vs_refolded":
                                ScatterMetrics.js_torch(ScatterMetrics.last_dist(pre_l), ScatterMetrics.last_dist(post_l))},
                  "ts": IoKit.now_iso()}
            ctx.g3["switch_events"].append(ev)
            st3["action"] = "FOLD"
        else:
            ctx.g3["switch_events"].append({"event": "no_fire", "step": 3, "p": p3, "ts": IoKit.now_iso()})
        ctx.g3["steps"].append(st3)
        with torch.no_grad():
            out_g3 = ctx.model(input_ids=ctx.eval0).logits
            ctx.g3["eval0_ce_end"] = float(ScatterMetrics.batch_ce(out_g3, ctx.eval0))
            torch.save(out_g3.detach().cpu().clone(), os.path.join(OUT, "logs", "logits_G3end.pt"))
        ctx.rec["G3"] = copy.deepcopy(ctx.g3)   # [队490 a] 深拷贝快照入账
        ctx.summary_log.write({"phase": "G3_done", "ts": IoKit.now_iso(),
                           "switches": len([e for e in ctx.g3["switch_events"]
                                            if e.get("event") in ("unfold", "fold")]),
                           "eval0_ce_end": ctx.g3["eval0_ce_end"]})



class ContrastProbes:
    """对照族（J-CELL-1 三件／J-CELL-3 双组）＝只读探测·不改训练域。"""

    def __init__(self, ctx):
        self.ctx = ctx

    def j1(self):
        """J-CELL-1 对照族（:521–:615 逐句）：真束/伪束/空束三件。前向（no-grad）＝3 固定（初始 cur_logits 1＋伪束基准 cur_logits 1＋空束直接模型前向 1）
        ＋|pseeds|·(10＋4k)（真束 1＋4k・伪束 1＋8）＝3＋|pseeds|·(10＋4k)·C_fwd；k=2・3 seeds＝57（cur_logits 56＋直接模型前向 1·stub 实跑）
        〔队490 b 勘误·两读留痕＝kimi 31「56＝2＋|pseeds|·(10＋4k)」漏空束直接前向／deepseek 29・挑刺 1「57＝3＋…」→以实跑 57 为准〕。
        O((3＋|pseeds|·(10＋4k))·C_fwd^{no-grad})。"""
        ctx = self.ctx
        # [队490 a·kimi18–20/挑刺5] 初态断言（真束扰动须进前向＝folded 必真）＋原状态保存＋try/finally 恢复原值（folded/mode/rows_delta/carrier_3/step）
        stage_req(ctx, "j1", ("model", "holder", "eps", "pseeds", "eval0", "rec"), folded=True)
        if ctx.holder.mode != "normal" or ctx.holder.rows_delta is not None:
            IoKit.fail(f"段序前置态〔j1〕：holder.mode={ctx.holder.mode!r}/rows_delta={ctx.holder.rows_delta!r}（须 normal/None）")
        _orig = {"folded": ctx.holder.folded, "mode": ctx.holder.mode, "rows_delta": ctx.holder.rows_delta,
                "carrier_3": ctx.model.get_buffer("habit_cell_carrier_3").detach().clone(),
                "steps": {cid: c["step"].detach().clone() for cid, c in ctx.holder.cells.items() if not c["empty"]}}
        try:
            self._j1_body()
        finally:
            ctx.holder.folded = _orig["folded"]
            ctx.holder.mode = _orig["mode"]
            ctx.holder.rows_delta = _orig["rows_delta"]
            with torch.no_grad():
                ctx.model.get_buffer("habit_cell_carrier_3").copy_(_orig["carrier_3"])
                for _cid, _st in _orig["steps"].items():
                    ctx.holder.cells[_cid]["step"].copy_(_st)

    def _j1_body(self):
        """J-CELL-1 主体＝r2 j1 语句逐句（0 改）·由 j1() 包裹状态保存/恢复。"""
        ctx = self.ctx
        j1 = {"jcell": "J-CELL-1", "eps": ctx.eps, "seeds": ctx.pseeds,
              "metric": "末位 softmax JS nats", "real_bundle": {"per_seed": []},
              "pseudo_bundle": {"per_seed": []}, "empty_cell": {}}
        l_cur = ctx.cur_logits()
        d_cur = ScatterMetrics.last_dist(l_cur)
        # ① 真束（折叠态 s→s(1+εu)·相对量纲统一形）
        Ds = []
        for sd in ctx.pseeds:
            gen = torch.Generator(device="cpu").manual_seed(sd)
            u = torch.randn(8, generator=gen)
            saved = {cid: (c["carrier"].detach().clone(), c["step"].detach().clone())
                     for cid, c in ctx.holder.cells.items() if not c["empty"]}
            with torch.no_grad():
                for cid, c in ctx.holder.cells.items():
                    if not c["empty"]:
                        c["step"].copy_((saved[cid][1] * (1.0 + ctx.eps * u[4 * (cid - 1):4 * cid]).to(ctx.dev)))
                l_joint = ctx.cur_logits()
                r_joint = ScatterMetrics.js_torch(ScatterMetrics.last_dist(l_joint), d_cur)
                r_is = []
                for cid in (1, 2):
                    for mi in range(4):
                        for cid2, c2 in ctx.holder.cells.items():
                            if not c2["empty"]:
                                c2["step"].copy_(saved[cid2][1])
                        sv = saved[cid][1].clone()
                        sv[mi] = sv[mi] * (1.0 + ctx.eps * float(u[4 * (cid - 1) + mi]))
                        ctx.holder.cells[cid]["step"].copy_(sv.to(ctx.dev))
                        li = ctx.cur_logits()
                        r_is.append(ScatterMetrics.js_torch(ScatterMetrics.last_dist(li), d_cur))
                for cid, c in ctx.holder.cells.items():
                    if not c["empty"]:
                        c["step"].copy_(saved[cid][1])
            d = r_joint - sum(r_is)
            Ds.append(d)
            j1["real_bundle"]["per_seed"].append({"seed": sd, "R_joint": r_joint,
                                                  "sum_R_i": sum(r_is), "D": d,
                                                  "R_i": r_is, "ts": IoKit.now_iso()})
        dbar = sum(Ds) / len(Ds)
        dsig = math.sqrt(sum((d - dbar) ** 2 for d in Ds) / (len(Ds) - 1)) if len(Ds) > 1 else 0.0
        j1["real_bundle"].update({"mean_D": dbar, "sigma_band": dsig,
                                  "rule_band_2sigma": 2.0 * dsig,
                                  "nonadditive_candidate": bool(abs(dbar) > 2.0 * dsig),
                                  "note": "|mean(D)|>2σ_band→非可加性候选证（n=3 边界如实注·判定走主控双审/dsh 供裁径）"})
        # ② 伪束（展开态·行独立扰动·L2 归一化×ε）
        ctx.holder.folded = False
        l_unf = ctx.cur_logits()
        d_unf = ScatterMetrics.last_dist(l_unf)
        Dp = []
        for sd in ctx.pseeds:
            gen = torch.Generator(device="cpu").manual_seed(sd)
            delta = ctx.eps * F.normalize(torch.randn(8, ctx.holder.n_in, generator=gen), dim=1)
            ctx.holder.mode = "rows_perturb"
            ctx.holder.rows_delta = delta
            l_j = ctx.cur_logits()
            r_j = ScatterMetrics.js_torch(ScatterMetrics.last_dist(l_j), d_unf)
            r_is = []
            for mi in range(8):
                d2 = torch.zeros(8, ctx.holder.n_in)
                d2[mi, :] = delta[mi, :]
                ctx.holder.rows_delta = d2
                li = ctx.cur_logits()
                r_is.append(ScatterMetrics.js_torch(ScatterMetrics.last_dist(li), d_unf))
            ctx.holder.mode = "normal"
            ctx.holder.rows_delta = None
            d = r_j - sum(r_is)
            Dp.append(d)
            j1["pseudo_bundle"]["per_seed"].append({"seed": sd, "R_joint": r_j,
                                                    "sum_R_i": sum(r_is), "D": d, "ts": IoKit.now_iso()})
        dpbar = sum(Dp) / len(Dp)
        dpsig = math.sqrt(sum((d - dpbar) ** 2 for d in Dp) / (len(Dp) - 1)) if len(Dp) > 1 else 0.0
        j1["pseudo_bundle"].update({"mean_D": dpbar, "sigma_band": dpsig,
                                    "nonadditive_within_band": bool(abs(dpbar) <= 2.0 * dpsig),
                                    "sensitivity_ok": bool(abs(dpbar) < abs(dbar)),
                                    "note": "灵敏度检验：伪束非可加性应≈0/显著低于真束（dsh 位1 采断沿）"})
        ctx.holder.folded = True
        # ③ 空束对照（carrier_3 不连前向→bitwise identical→R=0 机械直证）
        with torch.no_grad():
            c3 = ctx.model.get_buffer("habit_cell_carrier_3")
            c3.copy_(torch.randn(ctx.holder.n_in, generator=torch.Generator(device="cpu").manual_seed(ctx.seed)).to(ctx.dev))
            l_empty = ctx.model(input_ids=ctx.eval0).logits
            identical = bool(torch.equal(l_empty, l_cur))
            c3.zero_()
        j1["empty_cell"] = {"logits_bitwise_identical": identical,
                            "R": 0.0 if identical else ScatterMetrics.js_torch(ScatterMetrics.last_dist(l_empty), d_cur),
                            "PASS": identical,
                            "note": "空束对照＝buffer 0 伪响应（dsh 位1 沿）"}
        ctx.rec["J_CELL_1"] = copy.deepcopy(j1)   # [队490 a] 深拷贝快照入账
        ctx.summary_log.write({"phase": "J1_done", "ts": IoKit.now_iso(),
                           "real_mean_D": dbar, "pseudo_mean_D": dpbar,
                           "empty_identical": identical})

    def j3(self):
        """J-CELL-3 防泄漏双组（:617–:664 逐句）：束激活频率熵。O(16·C_fwd^{no-grad}＋32·小矩阵运算＝16 次 `@`＋16 次 F.linear·stub 实跑 16 前向＋32
        〔队490 b 勘误·原「16·小矩阵乘」误〕)。"""
        ctx = self.ctx
        stage_req(ctx, "j3", ("model", "holder", "eval_ids", "rec"))
        if not all(cid in ctx.holder.cells and not ctx.holder.cells[cid]["empty"] for cid in (1, 2)):
            IoKit.fail("段序前置〔j3〕：细胞 C1/C2 未注册（g2 前置）")
        a = torch.zeros(8, 2)
        for si in range(8):
            with torch.no_grad():
                ctx.model(input_ids=ctx.eval_ids[si])
            x = ctx.holder._last_x[0].float()
            for ci, cid in enumerate((1, 2)):
                c = ctx.holder.cells[cid]
                s = (c["step"] * ctx.holder.pulse_gain).unsqueeze(1)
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
        c1, c2 = ctx.holder.cells[1], ctx.holder.cells[2]
        a2 = torch.zeros(8, 2)
        for si in range(8):
            with torch.no_grad():
                ctx.model(input_ids=ctx.eval_ids[si])
            x = ctx.holder._last_x[0].float()
            for ci, (rr, cc, ss) in enumerate([((0, 3), c2["carrier"], c2["step"]),
                                               ((4, 7), c1["carrier"], c1["step"])]):
                top = (ss.unsqueeze(1) * cc.unsqueeze(0))
                full = torch.cat([top,
                                  torch.zeros(ctx.holder.n_out - 8, ctx.holder.n_in,
                                              device=ctx.holder.device, dtype=torch.float32)], dim=0)
                y = F.linear(x, full)
                a2[si, ci] = y[rr[0]:rr[1] + 1, :].abs().mean()
        freq2 = (a2 > theta_act).float().mean(dim=0)
        H2 = 0.0
        for f in freq2.tolist():
            if f > 0:
                H2 -= f * math.log(f)
        ctx.rec["J_CELL_3"] = copy.deepcopy({"jcell": "J-CELL-3", "theta_act": theta_act,
                           "freq_C1": freq[0].item(), "freq_C2": freq[1].item(),
                           "entropy_H": H, "group1_shuffle_ID_H": H1,
                           "group1_invariance_ok": bool(abs(H1 - H) < 1e-9),
                           "group2_shuffle_bindings_H": H2,
                           "boundary": "机制存在性 only·分化结论候长窗（dsh 位3 最弱处＋位5 条款⑥）"})   # [队490 a] 深拷贝快照入账
        ctx.summary_log.write({"phase": "J3_done", "ts": IoKit.now_iso(), "H": H, "H2": H2})



class AuditStage:
    """审计与收口（CELL-NULL／G4 记账核／ES-CELL 完整性族／A.55 双保留）。"""

    def __init__(self, ctx):
        self.ctx = ctx

    def cell_null(self):
        """CELL-NULL 噪声带与核对（:806–:825 逐句）。O(4·C_fwd^{no-grad})＝参考 1＋重复 3（stub 实跑 cur_logits 4）〔队490 b 勘误·原「3」误〕。"""
        ctx = self.ctx
        stage_req(ctx, "cell_null", ("model", "holder", "g3", "eval0"))
        ref_l = ctx.cur_logits()
        noise_reads = [ScatterMetrics.js_torch(ScatterMetrics.last_dist(ctx.cur_logits()), ScatterMetrics.last_dist(ref_l)) for _ in range(3)]
        ctx.noise_band = 2.0 * max(noise_reads)
        ctx.bound_change, ctx.jq = None, None   # [队490 a·分支矩阵勘出] r2 转写缺位：无切换事件（或事件无 slots）时 ctx.jq 从未赋值
        #   →本段 es_cell_null 入参与 es_cell 取 ctx.jq 即 AttributeError（r2 缺陷·成功轨迹 48 例未覆盖）·底本＝局部 jq None→0.0 语义·本行复原该语义
        for e in ctx.g3["switch_events"]:
            if e.get("event") in ("unfold", "fold") and "slots" in e:
                b = e["slots"]["bound_quantity_before"]
                ctx.bound_change = abs(b["routed_members"] - 0)
                for k, v in e["slots"].items():
                    if isinstance(v, float) and "js" in k:
                        ctx.jq = v
        cellnull = esc.es_cell_null(
            {"bound_delta": ctx.bound_change if ctx.bound_change is not None else 0,
             "logit_js": ctx.jq if ctx.jq is not None else 0.0}, ctx.noise_band)
        ctx.rec["CELL_NULL_check"] = copy.deepcopy({"repeat_reads_js": noise_reads, "noise_band": ctx.noise_band,
                                  "slot_bound_quantity_change": ctx.bound_change,
                                  "slot_scatter_shift_js": ctx.jq,
                                  "es_cell_null": cellnull,
                                  "note": "CELL-NULL＝判定面位（verdict 记录承载·0 中断读数链）·判定走主控双审/dsh 供裁径"})   # [队490 a] 深拷贝快照入账

    def g4(self):
        """G4 记账核（:827–:854 逐句）：账面读数与耦合度初值。O(账面行数)·读账本文件与 ctx.g2（0 读 noise_band/bound_change/jq·挑刺4）。"""
        ctx = self.ctx
        stage_req(ctx, "g4", ("model", "g2", "prereg", "rec"))
        for _c in ("C1", "C2"):
            if not os.path.isfile(os.path.join(OUT, "ledgers", f"credit_ledger_{_c}.jsonl")):
                IoKit.fail(f"段序前置〔g4〕：账本文件缺位 credit_ledger_{_c}.jsonl（g2 前置）")
        l1 = ctx.read_jsonl(os.path.join(OUT, "ledgers", "credit_ledger_C1.jsonl"))
        l2 = ctx.read_jsonl(os.path.join(OUT, "ledgers", "credit_ledger_C2.jsonl"))
        contribs = [r for r in l1 + l2 if r.get("kind") == "contribution"]
        inters = [r for r in l1 + l2 if r.get("kind") == "interaction"]
        per_step_flow = {}
        for r in contribs:
            per_step_flow[r["step"]] = per_step_flow.get(r["step"], 0.0) + float(r["amount"])
        flows_v = [per_step_flow[s] for s in sorted(per_step_flow) if s in (1, 2, 3)]
        bnorms_v = [s["buffer_grad_norm"] for s in ctx.g2["steps"] if s["step"] in (1, 2, 3)]
        coupling = GradStats.pearson(flows_v, bnorms_v)
        g4 = {"grid": "G4", "config": "记账核：G2/G3 记账面读数·账面外交互项行·账-行为耦合度初值",
              "ledger_rows_total": {"contribution": len(contribs), "interaction": len(inters)},
              "per_step_flow": {str(k): v for k, v in sorted(per_step_flow.items())},
              "approx_declared": True,
              "coupling_init_pearson_r": coupling,
              "coupling_rule": ctx.prereg["metrics"]["coupling_init_rule"],
              "boundary": "3 步帽内结论边界＝机制存在性 only〔队147 K1 §3.3 边界条款⑥〕"}
        for cid in (1, 2):
            rows_c = ctx.read_jsonl(os.path.join(OUT, "ledgers", f"credit_ledger_C{cid}.jsonl"))
            g4[f"C{cid}_rows"] = {
                "contribution": sum(1 for r in rows_c if r.get("kind") == "contribution"),
                "interaction": sum(1 for r in rows_c if r.get("kind") == "interaction"),
                "note": sum(1 for r in rows_c if r.get("kind") == "note")}
        ctx.rec["G4"] = copy.deepcopy(g4)   # [队490 a] 深拷贝快照入账

    def es_cell(self):
        """ES-CELL 完整性族（:856–:896 逐句）：五族 fail-loud＋CELL-NULL 判定面位。O(sha256_file 1 次(|model.safetensors|)·sha_before＝ctx.base_sha 缓存
        ＋1 次训练前向（no-grad）＋梯度范数扫描 Σ‖g‖（bufs 4·stub 实跑）＋OUT 盘扫)〔队490 b 勘误·挑刺 6·原「2·哈希」误〕。"""
        ctx = self.ctx
        stage_req(ctx, "es_cell", ("model", "holder", "bufs", "base_keys_before", "base_sha", "noise_band", "bound_change", "jq",
                                  "g3", "wall_cap", "disk_cap", "prereg", "train_ids"))
        added_keys = [k for k in sorted(dict(ctx.model.named_buffers()).keys())
                      if k not in ctx.base_keys_before]
        with torch.no_grad():
            _, loss_fin_t = ScatterMetrics.forward_loss(ctx.model, ctx.train_ids)
        loss_fin = float(loss_fin_t)
        grads = [b.grad for b in ctx.bufs if b.grad is not None]
        gnorm_fin = GradStats.total_grad_norm(grads)
        ctx.wall_s = time.time() - START_TS
        disk_b = 0
        for root, _, files in os.walk(OUT):
            for fn in files:
                try:
                    disk_b += os.path.getsize(os.path.join(root, fn))
                except OSError:
                    pass
        es_ctx = {"keymix": {"base_keys": ctx.base_keys_before,
                             "after_keys": sorted(dict(ctx.model.named_buffers()).keys()),
                             "membrane_keys": ctx.prereg["cell_structure"]["membrane_keys_whitelist"]},
                  "sha_before": ctx.base_sha["model.safetensors"],
                  "sha_after": IoKit.sha256_file(os.path.join(BASE_DIR, "model.safetensors")),
                  "loss": loss_fin, "grad_norm": gnorm_fin,
                  "wall_s": ctx.wall_s, "disk_b": disk_b,
                  "wall_cap": ctx.wall_cap, "disk_cap": ctx.disk_cap,
                  "slots": {"bound_delta": ctx.bound_change if ctx.bound_change is not None else 0,
                            "logit_js": ctx.jq if ctx.jq is not None else 0.0},
                  "noise_band": ctx.noise_band,
                  "pressure_sources": ["loss_rate", "logit_kl", "internal_pulse"],
                  "switch_steps": [e["step"] for e in ctx.g3["switch_events"]
                                   if e.get("event") in ("unfold", "fold")],
                  "window_T": int(ctx.prereg["pressure_governor"]["window_T"])}
        ctx.es_report = esc.run_all(es_ctx)
        ctx.rec["ES_CELL"] = copy.deepcopy(ctx.es_report)   # [队490 a] 深拷贝快照入账（下行 added_keys_runtime 仅入 rec·0 回写 ctx.es_report）
        ctx.rec["ES_CELL"]["added_keys_runtime"] = added_keys
        hard_bad = [r for r in ctx.es_report["bad"] if r["es"] != "CELL-NULL"]
        if hard_bad:
            IoKit.fail("ES-CELL 完整性族判死（KILLED_FROZEN）: " + json.dumps(hard_bad, ensure_ascii=False))
        ctx.cellnull_killed = any(r["es"] == "CELL-NULL" and not r["ok"] for r in ctx.es_report["rows"])
        if ctx.cellnull_killed:
            ctx.summary_log.write({"phase": "CELL_NULL_KILLED_FROZEN_CANDIDATE", "ts": IoKit.now_iso(),
                               "note": "CELL-NULL 判死候选（0 立此形态候选·判定走主控双审/dsh 供裁径·读数链完整承载 0 洗数据）"})

    def finish(self):
        """A.55 双保留与收口（:898–:933 逐句）：latest/best 落盘＋run_summary。O(全部落盘/序列化对象字节＝latest 5 buffers＋best_obj（G1 臂＝8×n_in
        成员行候选／G2 臂＝4 buffers）＋g2 快照 4＋rec JSON 序列化＋stdout 一行）·torch.save 4 次〔队490 b 勘误·原「buffers 字节」不全〕。"""
        ctx = self.ctx
        stage_req(ctx, "finish", ("model", "es_report", "wall_s", "g1", "g2", "g1_delta_rows", "g2_buffers_snap", "cellnull_killed", "rec"))
        os.makedirs(A55_LATEST, exist_ok=True)
        os.makedirs(A55_BEST, exist_ok=True)
        latest = {k: ctx.model.get_buffer(k).detach().cpu().clone()
                  for k in ("habit_cell_carrier_1", "habit_cell_step_1",
                            "habit_cell_carrier_2", "habit_cell_step_2",
                            "habit_cell_carrier_3")}
        torch.save(latest, os.path.join(A55_LATEST, "m152_g3_end_buffers.pt"))
        best_arm = "G1" if ctx.g1["eval0_ce_end"] <= ctx.g2["eval0_ce_end"] else "G2"
        if best_arm == "G1":
            best_obj = {"arm": "G1", "member_rows_delta": ctx.g1_delta_rows,
                        "judge_basis": "eval0_ce_end 较低臂（G1=%.6f vs G2=%.6f）" %
                                       (ctx.g1["eval0_ce_end"], ctx.g2["eval0_ce_end"])}
        else:
            best_obj = {"arm": "G2", "buffers": ctx.g2_buffers_snap,
                        "judge_basis": "eval0_ce_end 较低臂（G1=%.6f vs G2=%.6f）" %
                                       (ctx.g1["eval0_ce_end"], ctx.g2["eval0_ce_end"])}
        torch.save(best_obj, os.path.join(A55_BEST, "m152_best_effect.pt"))
        torch.save(ctx.g2_buffers_snap, os.path.join(PT_DIR, "m152_g2_end_buffers.pt"))
        torch.save(latest, os.path.join(PT_DIR, "m152_g3_end_buffers.pt"))
        ctx.rec["A55"] = {"latest": "WORK/latest_pt/m152_g3_end_buffers.pt",
                      "best": {"arm": best_arm,
                               "path": "WORK/a55_best_pt/m152_best_effect.pt",
                               "judge_basis": best_obj["judge_basis"]},
                      "rule": "判不准留列候选 0 删〔A.55〕·本窗 0 删只增（保守侧〔A.25〕）"}
        ctx.summary_log.write({"phase": "A55_done", "ts": IoKit.now_iso(), "best_arm": best_arm})

        ctx.rec["ts_end"] = IoKit.now_iso()
        ctx.rec["wall_s"] = round(ctx.wall_s, 2)
        IoKit.dump(ctx.rec, os.path.join(OUT, "run_summary.json"))
        print(json.dumps({"ok": True, "wall_s": ctx.rec["wall_s"], "best_arm": best_arm,
                          "es_all_ok": ctx.es_report["all_ok"], "cellnull_killed": ctx.cellnull_killed,
                          "g1_ce": ctx.g1["eval0_ce_end"], "g2_ce": ctx.g2["eval0_ce_end"],
                          "switches": len([e for e in ctx.g3["switch_events"]
                                           if e.get("event") in ("unfold", "fold")])},
                         ensure_ascii=False))



def main():
    """组合根（0 算法·段序＝底本 main() 段序·各段入口 stage_req 段序前置 fail-loud〔队490 a〕）。O(Σ各段)。"""
    ctx = RunContext()
    ctx.setup()
    arms, probes, audit = GridArms(ctx), ContrastProbes(ctx), AuditStage(ctx)
    arms.g1()
    arms.g2()
    probes.j1()
    probes.j3()
    arms.g3()
    audit.cell_null()
    audit.g4()
    audit.es_cell()
    audit.finish()


if __name__ == "__main__":
    main()
