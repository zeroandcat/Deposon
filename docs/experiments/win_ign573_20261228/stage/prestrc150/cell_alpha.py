#!/usr/bin/env python3
# cell_alpha.py —— CELL-α 实现代码骨架（预魔改预置件·队150）
# 设计 canon 真源＝handover/爱丽丝_魔改主干级实现算法与最小实现验证方案_20261219.md
#   `cf4aca333089bf6e`〔实算〕/254（队147 K1·CELL-α 已 PI 2113 追认达定案）·本骨架 0 改写 canon 本体
# 全篇类比位＝「结构隐喻/候选约束」沿 §4.4 六条边界条款·值面 0 预填位一律 fail-loud
# 红线：预魔改预置面＝0 训练 0 烧卡 0 点火（实机行使候卡承录〔A.44/B8/A.52〕）
import json, os, time, hashlib

import torch  # 预置自检/机面行使环境沿（setup_env.sh 预置 torch）

LEDGER_EVENT_KINDS = ("contribution", "interaction", "note")  # 加法式账面行类（ALG-CELL-5）
STATE_ENUM = ("FOLDED", "UNFOLDED", "ABOLISHED")


def _fail(msg):
    raise RuntimeError("CELL-ALPHA-FAIL-LOUD: " + msg)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


class CellRegistry:
    """ALG-CELL-1 细胞注册面：append-only JSONL·0 回滚（守恒账本 canon 沿·细胞灭≠抹除）。"""

    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        self._rows = []
        if os.path.exists(path):  # 只读回放·不改写历史行（append-only 直证）
            with open(path) as f:
                self._rows = [json.loads(x) for x in f if x.strip()]

    def append(self, cell_id, state, members, carrier_name, shape, dtype,
               membrane_keys, ledger_ref):
        if state not in STATE_ENUM:
            _fail("state %r not in %s" % (state, STATE_ENUM))
        if any(r.get("cell_id") == cell_id for r in self._rows):
            _fail("cell_id %s already registered (append-only·0 覆盖)" % cell_id)
        row = {"ts": time.strftime("%FT%T%z"), "cell_id": cell_id, "state": state,
               "members": list(members),
               "carrier": {"buffer_name": carrier_name, "shape": list(shape), "dtype": dtype},
               "membrane_keys": list(membrane_keys),
               "pressure_state": {"loss_rate": None, "logit_kl": None,
                                  "last_fold_step": None, "last_unfold_step": None},
               "credit_ledger_ref": ledger_ref}
        with open(self.path, "a") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        self._rows.append(row)
        return row

    def rows(self):
        return list(self._rows)


class CreditLedger:
    """ALG-CELL-5 信用显式记账（§四.1 第一风险位对位）：加法式 append-only 账面＋
    账面外交互项显式记录＋近似性声明（dsh 位4 采断沿）·梯度归因仅对照位 0 主判据。"""

    def __init__(self, path):
        self.path = path
        self.approx_declared = False  # 近似声明位：记账未覆盖全部耦合路径时必 True
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)

    def _w(self, kind, **kw):
        row = {"ts": time.strftime("%FT%T%z"), "kind": kind}
        row.update(kw)
        with open(self.path, "a") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    def contribution(self, node, step, amount):
        self._w("contribution", node=node, step=step, amount=float(amount))

    def interaction(self, node_i, node_j, step, grad_dot):
        self._w("interaction", node_i=node_i, node_j=node_j, step=step,
                grad_dot=float(grad_dot))  # 账面外交互项必录（buffer 间接交互含）

    def note(self, text):
        self._w("note", text=text)

    def declare_approx(self):
        self.approx_declared = True
        self.note("APPROX-DECLARED: 记账未覆盖所有耦合路径·信用分配结论标近似（dsh 位4 沿）")


class CellAlpha:
    """CELL-α 细胞（丙形结构编辑位形沿）：核＝束级承载 buffer 集·膜＝键域白名单·
    质＝束内节点（多对一）·枯荣交替＝fold/unfold 状态机·0 新参数 0 主干布局变化。"""

    def __init__(self, cell_id, module, members, rank=1, dtype=None, ledger=None,
                 registry=None):
        if rank < 1:
            _fail("rank<1")
        if not members:
            _fail("members empty")
        self.cell_id, self.module, self.members = cell_id, module, list(members)
        self.rank, self.state, self.ledger, self.registry = rank, "UNFOLDED", ledger, registry
        self.carrier_name = "habit_cell_carrier_" + cell_id   # 丙形命名沿（KEYMIX 白名单族）
        self.step_name = "habit_cell_step_" + cell_id
        self.membrane_keys = [self.carrier_name, self.step_name]  # 细胞膜键域白名单
        d = int(sum(p.numel() for p in self._member_params()))
        dt = dtype or next((p.dtype for p in self._member_params()), None)
        if dt is None:
            _fail("dtype undetermined")
        # 丙形沿：register_buffer 双 buffer（0 新参数·非 nn.Parameter·0 触主干布局）
        self.module.register_buffer(self.carrier_name,
                                    torch.zeros((rank, d), dtype=dt), persistent=True)
        self.module.register_buffer(self.step_name, torch.zeros((), dtype=dt), persistent=True)
        self.carrier = getattr(self.module, self.carrier_name)
        self.active = False
        self._base_state = None  # BASEDRIFT 用：底座文件指纹（挂载前）
        if registry is not None:
            registry.append(cell_id, self.state, self.members, self.carrier_name,
                            (rank, d), str(dt), self.membrane_keys, ledger.path if ledger else "")

    def _member_params(self):
        ps = []
        for name in self.members:
            m = dict(self.module.named_parameters())
            if name not in m:
                _fail("member node %r not in module" % name)
            ps.append(m[name])
        return ps

    # ALG-CELL-2 折叠算子（枯态·束压缩·低行使压力候选读法）
    def fold(self, step):
        self.state = "FOLDED"
        self.active = True
        getattr(self.module, self.step_name).fill_(1)
        if self.registry is not None:
            self.registry.rows()[-1]["state"] = self.state  # 内存观测面·盘面 append-only 0 改
        if self.ledger is not None:
            self.ledger.note("fold cell=%s step=%s" % (self.cell_id, step))
        return self.state

    # ALG-CELL-3 展开算子（荣态·束解除→节点独立展开·绑定关系恢复·0 删成员记录）
    def unfold(self, step):
        self.state = "UNFOLDED"
        self.active = False
        getattr(self.module, self.step_name).fill_(0)
        if self.ledger is not None:
            self.ledger.note("unfold cell=%s step=%s（束解除≠账本抹除·账本 0 回滚沿 canon）" % (self.cell_id, step))
        return self.state

    # ALG-CELL-2 可观测槽：束激活节点数（绑定量·J-CELL-2 冒烟可测槽位沿）
    def bound_count(self):
        return len(self.members) if self.active else 0

    def membrane_snapshot(self):
        return {k: list(v.shape) for k, v in self.module.named_buffers()
                if k in self.membrane_keys}


class PressureGovernor:
    """ALG-CELL-4 枯荣切换驱动器：p_t = α·|loss_t−loss_{t−1}| + β·KL(p_logit_t‖p_logit_base)
    压力源内部化条款〔dsh 位2 致命处采断〕＝全取模型内部可计算态·禁外部标签。
    θ_hi/θ_lo/α/β/迟滞窗 T＝值面 0 预填·预注册钉定后注入·缺位 fail-loud。
    CELL-OSC：迟滞窗 T 内 ≤1 次换向（预注册帽·违则判死候选位）。"""

    def __init__(self, theta_hi, theta_lo, alpha, beta, window_T):
        missing = [k for k, v in (("theta_hi", theta_hi), ("theta_lo", theta_lo),
                                  ("alpha", alpha), ("beta", beta),
                                  ("window_T", window_T)) if v is None]
        if missing:
            _fail("pressure params 0 预填·预注册钉定后注入·missing=%s" % missing)
        if not (theta_lo < theta_hi):
            _fail("require theta_lo<theta_hi")
        self.theta_hi, self.theta_lo, self.alpha, self.beta, self.T = \
            theta_hi, theta_lo, alpha, beta, int(window_T)
        self._last_loss, self._switch_steps, self._dir = None, [], None

    def pressure(self, loss_t, logit_kl_t):
        if self._last_loss is None:
            self._last_loss = loss_t
            return 0.0
        p = self.alpha * abs(loss_t - self._last_loss) + self.beta * logit_kl_t
        self._last_loss = loss_t
        return float(p)

    def decide(self, p_t, step):
        want = None
        if p_t > self.theta_hi:
            want = "unfold"
        elif p_t < self.theta_lo:
            want = "fold"
        if want is None:
            return None
        if self._dir == want:
            return None
        if self._switch_steps and step - self._switch_steps[-1] < self.T:
            raise RuntimeError("CELL-OSC-TRIGGERED: 迟滞窗 %d 内换向超帽（step %d）" % (self.T, step))
        self._switch_steps.append(step)
        self._dir = want
        return want  # 'fold'|'unfold'→执行席调 CellAlpha.fold/unfold


def pending_fields():
    """值面 0 预填位如实声明（预注册钉定前 0 使用）：束划分聚类算法/通用束数 k/
    θ/α/β/T/调制形制/WALL·DISK 帽——全部待正式行使窗预注册件钉定后注入。"""
    return {"cluster_alg": None, "k": None, "theta_hi": None, "theta_lo": None,
            "alpha": None, "beta": None, "window_T": None, "modulation_kind": None,
            "wall_cap": None, "disk_cap": None}
