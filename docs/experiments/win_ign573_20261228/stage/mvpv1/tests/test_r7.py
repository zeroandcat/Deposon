# -*- coding: utf-8 -*-
# [队496 入包适配·爱丽丝·2026-12-28] 自 experiments/habit_cell迭代_r7修订_爱丽丝_20261227/ 同名件派生·改动＝行内 [队496 入包适配] 标注处（逐条见队496 入包差异落点表）
"""队542 r7 修订候选轮 CPU 测试套（pytest·纯本地 CPU·stub tiny LM·非读数面）

[队542·自 test_r6.py 派生] 上段＝r7 沿用例（例名 0 改·词面 r7→r7＝件名/夹具名/断言字面随 r7 候选件・r3/r4/r512 沿革注字串不改义）；
  末段＝队525 新增沿（案头可补实质缺陷 4 位·回执_主控_队513验收 §三.3）：prestrc 异常原子／JsonlWriter 异常关闭・并发／退化词表门／拒绝续跑
  （其中 N5 登记语义位 3 处断言随 r7 [队542 N5] 刷正＝如实列入修订落点表·越界拦截判据面 0 改）。
  r7 新增段＝队542（回执_主控_队527验收_20261227 §二 定谳 2 必修 3 位＋§二.5 N4–N6 处置）：
  N1 提交段原子（settrace 构造·KeyboardInterrupt 面·回单复现径沿）／N2 close 双故障原异常保留（假流）／N3 close-only 置病（假流）／
  N4 self-import·互 import 语义位钉定（0 强改·题面注释口径对表）／N5 V_out=None 显式未检查态（stub 复现径沿）·N6＝案头注释位 0 代码例。

[队512 沿] r4 沿用 48 例（例名 0 改·词面 r4→r7 轮已批替换如实承录·A55 路径 samefile 对表沿）；
[队494 沿] r3 沿用例＋未修 4 位负例沿。
覆盖＝FoldedHolder 单测／启动与训练失败面负例／j1 状态恢复（异常注入）／段序前置／路径与输出隔离／包布局案头
用法（候选域根）：python3 -m pytest tests -q  → rc 表入 K1
"""
import contextlib
import importlib.util
import io
import json
import os
import shutil

import pytest

import conftest  # noqa: F401  （sys.path/拒 torch skip 承载）

torch = conftest.torch
import torch.nn as nn  # noqa: E402


def quiet(fn):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn()


# ---------------- FoldedHolder 单测（kimi 4／deepseek 4） ----------------
def _holder(r7, n_out=12, n_in=6):
    """独立 tiny 模型（层名对位 model.layers.0.mlp.down_proj）→ r7.FoldedHolder 实例。"""
    import types

    class _M(nn.Module):
        def __init__(self):
            super().__init__()
            self.config = types.SimpleNamespace(num_hidden_layers=1)
            self.model = nn.Module()
            self.model.layers = nn.ModuleList([nn.Module()])
            self.model.layers[0].mlp = nn.Module()
            self.model.layers[0].mlp.down_proj = nn.Linear(n_in, n_out)
    m = _M()
    return m, r7.FoldedHolder(m, {"cell_structure": {"membrane_keys_whitelist": []}}, None, {})


def test_holder_lt8_rows_fail(sk, r7):
    with pytest.raises(RuntimeError, match="<8 行"):
        _holder(r7, n_out=7)


def test_holder_register_trainable_and_buffers(sk, r7):
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    h.register_cell(3, None, None, empty=True)
    assert len(h.trainable()) == 4
    assert sorted(h.cells) == [1, 2, 3] and h.cells[3]["step"] is None and h.cells[3]["empty"]
    assert {k for k, _ in h.model.named_buffers()} == {
        "habit_cell_carrier_1", "habit_cell_step_1", "habit_cell_carrier_2", "habit_cell_step_2", "habit_cell_carrier_3"}


def test_holder_dup_buffer_fail(sk, r7):
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    with pytest.raises(RuntimeError, match="已在"):
        h.register_cell(1, 0, 3)


def test_holder_fold_unfold_forward_bitwise(sk, r7):
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    x = torch.randn(2, 5, 6)
    h.folded = False
    y_unf = h._fold_forward(x)
    assert torch.equal(y_unf, torch.nn.functional.linear(x, h.lin.weight, h.lin.bias))
    h.folded = True
    h.pulse_gain = 2.0
    y_f = h._fold_forward(x)
    rows = []
    for cid in (1, 2):
        c = h.cells[cid]
        rows.append((c["step"] * 2.0).unsqueeze(1) * c["carrier"].unsqueeze(0))
    Weff = torch.cat(rows + [h.lin.weight.detach()[8:, :]], dim=0)
    assert torch.equal(y_f, torch.nn.functional.linear(x, Weff, h.lin.bias))       # W_eff[成员行 i]＝s_i·c_k 逐位
    h.folded = False
    h.mode = "rows_perturb"
    h.rows_delta = torch.ones(8, 6) * 0.1
    y_p = h._fold_forward(x)
    Wp = h.lin.weight.detach().clone(); Wp[0:8, :] += h.rows_delta
    assert torch.equal(y_p, torch.nn.functional.linear(x, Wp, h.lin.bias))
    assert h.active_carriers() == 0 and h.routed_members() == 0   # 展开态计数 0
    h.folded = True
    assert h.active_carriers() == 2 and h.routed_members() == 8


def test_holder_ledger_without_hooks_fail(sk, r7):
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    with pytest.raises(RuntimeError, match="遥测缺位"):
        h.ledger_rows_for_step(1)


def test_holder_ledger_rows_counts(sk, r7):
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    x = torch.randn(2, 5, 6)
    h.folded = True
    h.lin(x).sum().backward()                                      # 经 nn.Module.__call__＝hooks 触发遥测
    contribs, inters = h.ledger_rows_for_step(1)
    assert len(contribs) == 8 and len(inters) == 12                  # stub 实跑同值（每步 8＋12）


# ---------------- 启动/训练失败面负例（kimi 2/3・deepseek 2/3） ----------------
FAULTS = [
    ("prereg-sha-drift", lambda m, r: setattr(m, "PREREG_SHA16_PIN", "0" * 16), "指纹漂移"),
    ("prereg-mtime", lambda m, r: os.utime(m.PREREG_PATH, (m.START_TS + 600,) * 2), "mtime"),
    ("device-invalid", lambda m, r: setattr(m, "DEVICE", "tpu"), "仅 cuda|cpu"),
    ("cuda-unavailable", lambda m, r: setattr(m, "DEVICE", "cuda"), "cuda unavailable"),
    ("base-dir-unset", lambda m, r: setattr(m, "BASE_DIR", None), "MVP152_BASE_DIR 未设"),
    ("base-dir-missing-file", lambda m, r: os.remove(os.path.join(m.BASE_DIR, "config.json")), "底座目录缺件"),
    ("base-sha-drift", lambda m, r: setattr(m, "BASE_SHA16_PIN", "0" * 16), "底座指纹漂移"),
    ("fresh-ce-nonfinite", lambda m, r: setattr(conftest.sk_module.LMStub, "nan_after_seq", 0), "fresh eval CE 非有限"),
    ("g1-wgrad-none", None, "G1 W.grad 缺位"),
    ("g1-nonfinite", lambda m, r: setattr(conftest.sk_module.LMStub, "nan_after_seq", 15), "G1 非有限读数"),
    ("bufs-not-4", None, "trainable buffers 数非 4"),
]


def _wgrad_patch():
    ob = torch.Tensor.backward

    def bw(self, *a, **k):
        ob(self, *a, **k)
        conftest.sk_module.LMStub.last.model.layers[conftest.sk_module.L_N - 1].mlp.down_proj.weight.grad = None
    torch.Tensor.backward = bw
    return ob


@pytest.mark.parametrize("tag,fault,key", FAULTS)
def test_fail_loud(sk, r7, tmp_path, tag, fault, key):
    conftest.sk_module = sk
    sk.prep(r7, str(tmp_path))
    undo = None
    if tag == "g1-wgrad-none":
        undo = _wgrad_patch()
    elif tag == "bufs-not-4":
        orig = r7.FoldedHolder.trainable
        r7.FoldedHolder.trainable = lambda self: orig(self)[:-1]
        undo = ("trainable", orig)
    else:
        fault(r7, str(tmp_path))
    try:
        with pytest.raises(RuntimeError, match=key):
            quiet(r7.main)
    finally:
        sk.LMStub.nan_after_seq = None
        if isinstance(undo, tuple):
            setattr(r7.FoldedHolder, undo[0], undo[1])
        elif undo is not None:
            torch.Tensor.backward = undo


def test_prereg_missing_fail_loud_message(sk, r7, tmp_path):
    """r3 缺位核前移＝fail-loud 文案可达（r2＝FileNotFoundError·文案分支不可达）。"""
    sk.prep(r7, str(tmp_path))
    r7.PREREG_PATH = str(tmp_path / "nope.json")
    with pytest.raises(RuntimeError, match="预注册件缺位"):
        quiet(r7.main)


# ---------------- j1 状态恢复・段序前置（kimi 18–23・deepseek 17–22・挑刺 3/4/5） ----------------
def _state(ctx):
    h = ctx.holder
    return (h.folded, h.mode, h.rows_delta, float(ctx.model.get_buffer("habit_cell_carrier_3").abs().sum()),
            [float(c["step"].abs().sum()) for _, c in sorted(h.cells.items()) if not c["empty"]])


def _to_g2(sk, mod, tmp_path):
    sk.prep(mod, str(tmp_path))
    ctx = mod.RunContext()
    quiet(ctx.setup)
    arms, probes, audit = mod.GridArms(ctx), mod.ContrastProbes(ctx), mod.AuditStage(ctx)
    quiet(arms.g1); quiet(arms.g2)
    return ctx, arms, probes, audit


def test_j1_success_state_restored(sk, r7, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r7, tmp_path)
    s0 = _state(ctx)
    quiet(probes.j1)
    assert _state(ctx) == s0 and "J_CELL_1" in ctx.rec


def test_j1_unfolded_initial_fail_loud(sk, r7, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r7, tmp_path)
    ctx.holder.folded = False
    with pytest.raises(RuntimeError, match="段序前置态"):
        quiet(probes.j1)


def test_j1_exception_restores_state(sk, r7, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r7, tmp_path)
    s0 = _state(ctx)
    orig = r7.RunContext.cur_logits
    st = {"n": 0}

    def cl(self):
        st["n"] += 1
        if st["n"] == 31:                 # 伪束单成员扰动内（mode=rows_perturb 时）
            raise ValueError("injected-test")
        return orig(self)
    ctx.cur_logits = cl.__get__(ctx)
    with pytest.raises(ValueError, match="injected-test"):
        quiet(probes.j1)
    assert _state(ctx) == s0               # try/finally 恢复（r2＝留 folded/mode/rows_delta 扰动）


def test_j1_carrier3_restored(sk, r7, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r7, tmp_path)
    with torch.no_grad():
        ctx.model.get_buffer("habit_cell_carrier_3").fill_(0.5)
    quiet(probes.j1)
    assert float(ctx.model.get_buffer("habit_cell_carrier_3").abs().sum()) > 0     # 原值恢复（r2＝无条件清零）


@pytest.mark.parametrize("nm", ["g3", "es_cell", "finish", "g4", "j1"])
def test_stage_order_fail_loud(sk, r7, tmp_path, nm):
    sk.prep(r7, str(tmp_path))
    ctx = r7.RunContext()
    quiet(ctx.setup)
    arms, probes, audit = r7.GridArms(ctx), r7.ContrastProbes(ctx), r7.AuditStage(ctx)
    fn = {"g3": arms.g3, "es_cell": audit.es_cell, "finish": audit.finish, "g4": audit.g4, "j1": probes.j1}[nm]
    with pytest.raises(RuntimeError, match="段序前置"):
        quiet(fn)


def test_rec_not_aliased(sk, r7, tmp_path):
    ctx, _, _, _ = _to_g2(sk, r7, tmp_path)
    assert ctx.rec["G2"] is not ctx.g2


# ---------------- 路径与输出隔离（kimi 16/37/39/42・deepseek 10/36/37/40） ----------------
def test_default_out_isolated_per_run(sk, r7, tmp_path):
    sk.prep(r7, str(tmp_path), set_out=False)
    r7.OUT = r7.PT_DIR = r7.A55_LATEST = r7.A55_BEST = None
    r7._RESOLVED_DIRS = set()
    outs = [quiet(r7.main) or r7.OUT for _ in range(2)]
    assert outs[0] != outs[1]
    for o in outs:
        assert o.startswith(os.environ["MVP152_WORKDIR"])
        assert sum(1 for x in open(os.path.join(o, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip()) == 13


def test_explicit_out_not_isolated(sk, r7, tmp_path):
    sk.prep(r7, str(tmp_path))
    quiet(r7.main)
    with pytest.raises(RuntimeError):          # 同 OUT 复用＝registry append-only 判死（显式＝0 隔离如实列）
        quiet(r7.main)


def test_runcontext_injection(sk, r7, tmp_path):
    sk.prep(r7, str(tmp_path))
    o = str(tmp_path / "inj_out")
    ctx = r7.RunContext(out=o)
    assert r7.OUT == o and ctx.run_id.startswith("run_")


def test_meminfo_key_logged_on_linux(sk, r7, tmp_path):
    sk.prep(r7, str(tmp_path))
    quiet(r7.main)
    lines = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    key = [json.loads(x) for x in lines.splitlines() if '"cpu_load_preflight"' in x][0]
    assert key["meminfo_source"] == ("/proc/meminfo" if os.path.isfile("/proc/meminfo") else "skipped(no-procfs)")


def test_runner_meta_is_filename(sk, r7, tmp_path):
    sk.prep(r7, str(tmp_path))
    quiet(r7.main)
    assert (json.load(open(os.path.join(r7.OUT, "run_summary.json"), encoding="utf-8"))["runnable_meta"]["runner"] == "mvp152_r7.py"
            and json.load(open(os.path.join(r7.OUT, "run_summary.json"), encoding="utf-8"))["runnable_meta"]["candidate_round"] == "r7")


def test_package_layout_resolution(sk, tmp_path):
    pkg = tmp_path / "pkg"
    os.makedirs(pkg / "mvpv1")
    shutil.copytree(os.path.join(sk.PKG, "prestrc150"), pkg / "prestrc150")
    shutil.copy(os.path.join(conftest.CAND, "mvp152_r7.py"), pkg / "mvpv1" / "mvp152_r7.py")
    shutil.copy(os.path.join(sk.PKG, "mvpv1", "PR_CELL_1_prereg_m152.json"), pkg / "mvpv1" / "PR_CELL_1_prereg_m152.json")
    base = sk.write_base(str(tmp_path / "mbase"))
    k, kp = os.environ.get("MVP152_BASE_DIR"), os.environ.pop("MVP152_PRESTRC", None)   # 0 MVP152_PRESTRC/PREREG 覆写
    os.environ["MVP152_BASE_DIR"] = base
    try:
        spec = importlib.util.spec_from_file_location("mvp152_r7_pkgt", str(pkg / "mvpv1" / "mvp152_r7.py"))
        pm = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pm)                               # 0 MVP152_PRESTRC/PREREG 覆写
        assert os.path.samefile(pm.PRESTRC, pkg / "prestrc150")
        assert os.path.samefile(pm.PREREG_PATH, pkg / "mvpv1" / "PR_CELL_1_prereg_m152.json")
        assert os.path.samefile(pm.BASE_DIR, base)
    finally:
        os.environ.pop("MVP152_BASE_DIR", None)
        if k:
            os.environ["MVP152_BASE_DIR"] = k
        if kp:
            os.environ["MVP152_PRESTRC"] = kp


# ---------------- 队494 新增：N1 账面来源（训练图成对快照） ----------------
# 令源＝回执_主控_队491验收_20261226 §二 定谳 2（N1 成立未修）・两回单 kimi:5＝deepseek:5（未修 4 位）
R3_FILE = os.environ.get("HABITCELL_R3_FILE", "")   # [队496 入包适配] r3 对照腿（只读取用·缺陷直证）＝项目内部档件 0 随包＝须设 HABITCELL_R3_FILE 指向 mvp152_r3.py·缺位＝相关例 skip


def _need_r3():
    if not (R3_FILE and os.path.isfile(R3_FILE)):
        pytest.skip("r3 对照腿缺位（0 随包·设 HABITCELL_R3_FILE 指向 mvp152_r3.py）")
S2 = ([1] * 8, [0.1] * 3 + [0, 0, 0])          # 分支矩阵 S2＝none×3（s1/s2 不点火·s3 折叠训练步·账面 step 4）


def _g3_prereg(sk):
    """单段训练文本＝train_len 12＝eval0_len 12（分支矩阵参数化·train_ids≠eval0_ids）。"""
    return dict(sk.PREREG, data=dict(sk.PREREG["data"], train_text=["伪自然 habit cell 逐位"]))


def _script(mod, losses, kls):
    """forward_loss/kl 脚本化（J3_done 后激活·沿 equiv_r3 script_patch）·返回恢复函数。"""
    SM = mod.ScatterMetrics
    orig_fl, orig_kl = SM.forward_loss, SM.kl_torch
    st = {"n": 0, "k": 0}

    def active():
        p = os.path.join(mod.OUT, "logs", "m152_progress.jsonl")
        return os.path.isfile(p) and "J3_done" in open(p, encoding="utf-8").read()

    def fl(model, ids):
        out, loss = orig_fl(model, ids)
        if active() and st["n"] < len(losses):
            loss = loss * 0.0 + torch.tensor(float(losses[st["n"]]))
            st["n"] += 1
        return out, loss

    def kl(p_, q_):
        v = orig_kl(p_, q_)
        if active() and st["k"] < len(kls):
            v = kls[st["k"]]
            st["k"] += 1
        return v
    SM.forward_loss = staticmethod(fl)
    SM.kl_torch = staticmethod(kl)

    def restore():
        SM.forward_loss, SM.kl_torch = staticmethod(orig_fl), staticmethod(orig_kl)
    return restore


def _capture(mod):
    """账面取用面旁路记录：ledger_rows_for_step 调用时刻的 y 快照/_last_y/gy＋down_proj 每次前向（requires_grad, out）。"""
    rec = {"ledger": [], "fwd": []}
    OH, OS = mod.FoldedHolder.ledger_rows_for_step, mod.RunContext.setup

    def lg(self, step):
        ty = getattr(self, "_train_y", None)
        rec["ledger"].append({"step": step, "n_fwd": len(rec["fwd"]),   # 调用时刻的前向日志长度（切片锚）
                              "y": None if ty is None else ty.detach().clone(),
                              "last_y": None if self._last_y is None else self._last_y.detach().clone(),
                              "gy": self._last_ygrad[0].detach().clone()})
        return OH(self, step)

    def su(self):
        OS(self)
        rec["ctx"] = self
        self.holder.lin.register_forward_hook(lambda m, i, o: rec["fwd"].append((bool(o.requires_grad), o.detach())))
    mod.FoldedHolder.ledger_rows_for_step = lg
    mod.RunContext.setup = su

    def undo():
        mod.FoldedHolder.ledger_rows_for_step = OH
        mod.RunContext.setup = OS
    return rec, undo


def _run_g3(sk, mod, tmp_path, sub, prereg=None, scen=S2):
    sk.prep(mod, str(tmp_path / sub), prereg=prereg or sk.PREREG)
    rec, undo = _capture(mod)
    restore = _script(mod, scen[0], scen[1])
    try:
        out = _stdout(mod.main)
    finally:
        restore()
        undo()
    return out, rec


def _ledger_all(mod):
    rows = []
    for c in (1, 2):
        with open(os.path.join(mod.OUT, "ledgers", f"credit_ledger_C{c}.jsonl"), encoding="utf-8") as f:
            rows += [json.loads(x) for x in f if x.strip()]
    return rows


def _step4(mod):
    rows = [r for r in _ledger_all(mod) if r.get("step") == 4]
    return ([r for r in rows if r["kind"] == "contribution"], [r for r in rows if r["kind"] == "interaction"])


def _stdout(fn):
    """跑 fn 并捕获 stdout（quiet＝0 返回 stdout·本窗读数面须取末行 JSON）。"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        fn()
    return buf.getvalue()


def _final(out):
    return json.loads(out.strip().splitlines()[-1])


@pytest.mark.parametrize("tag,eq_len,tlen,elen", [("unequal", False, 21, 12), ("equal", True, 12, 12)])
def test_n1_s3_ledger_train_sourced(sk, r7, tmp_path, tag, eq_len, tlen, elen):
    """N1 修后两长度情景：train_len≠eval0_len 不崩∧账面 y 逐位＝训练前向 y（≠eval 前向 y）。"""
    out, rec = _run_g3(sk, r7, tmp_path, "n1_" + tag, prereg=_g3_prereg(sk) if eq_len else None)
    fin = _final(out)
    assert fin["ok"] is True
    assert rec["ctx"].train_ids.shape[1] == tlen and rec["ctx"].eval0.shape[1] == elen
    le = [x for x in rec["ledger"] if x["step"] == 4]
    assert len(le) == 1
    fw = rec["fwd"][:le[0]["n_fwd"]]                                 # 账面调用时刻（其后 G3 末评估前向不计）
    assert fw[-1][0] is False and fw[-2][0] is True                  # 步序＝训练前向→eval no_grad 前向→反传→账面
    assert torch.equal(le[0]["y"], fw[-2][1])                        # 账面 y＝训练前向 y（逐位）
    assert not torch.equal(le[0]["y"], fw[-1][1])                    # ≠eval 前向 y
    assert torch.equal(le[0]["last_y"], fw[-1][1])                   # r3 语义位 _last_y＝eval 覆写沿（0 改＝账面 0 取用）
    assert not torch.equal(le[0]["y"], le[0]["last_y"])
    contrib, inter = _step4(r7)
    assert len(contrib) == 8 and len(inter) == 12
    gy0, yy = le[0]["gy"][0].float(), le[0]["y"][0].float()
    flows = [float((gy0[..., i] * yy[..., i]).sum()) for i in range(8)]
    assert [r["amount"] for r in sorted(contrib, key=lambda r: r["node"])] == flows   # 账面行＝训练 y×训练 gy 独立重算复现


def test_n1_r3_defect_direct_evidence(sk, tmp_path):
    """r3（只读取用）同景直证：等长景账面 y＝eval 前向 y（语义混入）・不等长景形状失配崩。"""
    _need_r3()
    r3 = sk.load_mod("mvp152_r3_n1", R3_FILE)
    out, rec = _run_g3(sk, r3, tmp_path, "n1_r3eq", prereg=_g3_prereg(sk))
    assert _final(out)["ok"] is True
    le = [x for x in rec["ledger"] if x["step"] == 4][0]
    fw = rec["fwd"][:le["n_fwd"]]
    assert fw[-2][0] is True and fw[-1][0] is False                 # 同步序（训练前向→eval no_grad 前向→反传→账面）
    assert torch.equal(le["last_y"], fw[-1][1]) and not torch.equal(le["last_y"], fw[-2][1])   # r3＝y 取自 eval 前向（缺陷直证）
    gy0, yy = le["gy"][0].float(), le["last_y"][0].float()
    flows = [float((gy0[..., i] * yy[..., i]).sum()) for i in range(8)]
    contrib, _ = _step4(r3)
    assert [r["amount"] for r in sorted(contrib, key=lambda r: r["node"])] == flows   # r3 账面行＝eval y×训练 gy 复现
    with pytest.raises(RuntimeError):                                                # 不等长景＝r3 崩（N1 原状）
        _run_g3(sk, r3, tmp_path, "n1_r3un")


def test_n1_holder_eval_forward_zero_touch(sk, r7):
    """holder 级：训练前向后未反传＝未成对 fail-loud・成对后 eval 前向 0 触快照・_last_y 语义沿 r3。"""
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    x = torch.randn(2, 5, 6)
    h.lin(x)
    with pytest.raises(RuntimeError, match="遥测缺位"):
        h.ledger_rows_for_step(1)
    h.lin(x).sum().backward()
    ty, tg = h._train_y, h._train_ygrad
    with torch.no_grad():
        for _ in range(3):
            h.lin(torch.randn(1, 3, 6))
    assert h._train_y is ty and h._train_ygrad is tg        # eval no_grad 前向 0 触（同一张量对象）
    assert h._last_y.shape == (1, 3, 12) and not torch.equal(h._last_y, ty)   # _last_y＝最近前向（r3 语义 0 改）
    contrib, inters = h.ledger_rows_for_step(1)
    assert len(contrib) == 8 and len(inters) == 12
    gy0, yy = tg[0].float(), ty[0].float()
    assert contrib[0]["flow"] == float((gy0[..., 0] * yy[..., 0]).sum())


def test_n1_g2_ledger_steps_bitwise_r3_r4(sk, r7, tmp_path):
    """g2 步序账面行（step 1–3）：r3↔r4 账面行数与 flow 逐位同（r4 取用面改动 0 波及 g2）。"""
    _need_r3()
    r3 = sk.load_mod("mvp152_r3_g2", R3_FILE)
    res = {}
    for tag, m in (("r3", r3), ("r4", r7)):
        sk.prep(m, str(tmp_path / ("g2_" + tag)))
        quiet(m.main)
        res[tag] = _ledger_all(m)
    k = lambda rows: [(r["kind"], r.get("node"), r.get("node_i"), r.get("node_j"), r.get("step"), repr(r.get("amount", r.get("grad_dot")))) for r in rows]
    assert k(res["r3"]) == k(res["r4"]) and {r["step"] for r in res["r4"] if "step" in r} == {1, 2, 3}


# ---------------- 未修 4 位负例（ES 硬判死/翻转・CELL-NULL killed・best_arm 两臂・写盘失败） ----------------
def _capture_ctx(mod):
    box = {}
    orig = mod.RunContext.__init__

    def init(self, *a, **k):
        orig(self, *a, **k)
        box["ctx"] = self
    mod.RunContext.__init__ = init
    return box, (lambda: setattr(mod.RunContext, "__init__", orig))


def _hard_kill_exit_shape(r7):
    """ES 硬判死出口件形制＝finish 未达：run_summary/a55/pt 0 落盘・账本在档・progress 无 A55_done。"""
    assert not os.path.isfile(os.path.join(r7.OUT, "run_summary.json"))
    assert not os.path.exists(r7.A55_LATEST) and not os.path.exists(r7.A55_BEST)
    assert os.path.isdir(r7.PT_DIR) and os.listdir(r7.PT_DIR) == []      # setup 建空目录・pt 0 落盘
    prog = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    assert "A55_done" not in prog and "G3_done" in prog
    for c in (1, 2):
        assert os.path.isfile(os.path.join(r7.OUT, "ledgers", f"credit_ledger_C{c}.jsonl"))


def test_es_hard_kill_real_trigger(sk, r7, tmp_path):
    """WALL_DISK 硬判死＝真触发（prereg disk_cap_mb=0）・stub esc 0 触・KILLED_FROZEN fail-loud 首败即停。"""
    pr = dict(sk.PREREG, frozen_values=dict(sk.PREREG["frozen_values"], disk_cap_mb=0))
    sk.prep(r7, str(tmp_path), prereg=pr)
    box, undo = _capture_ctx(r7)
    try:
        with pytest.raises(RuntimeError, match="ES-CELL 完整性族判死（KILLED_FROZEN）"):
            quiet(r7.main)
    finally:
        undo()
    bad = box["ctx"].rec["ES_CELL"]["bad"]
    assert [r["es"] for r in bad] == ["WALL_DISK"] and bad[0]["disk_cap"] == 0 and bad[0]["disk_b"] > 0
    assert box["ctx"].rec["ES_CELL"]["all_ok"] is False
    _hard_kill_exit_shape(r7)


@pytest.mark.parametrize("es,hard", [("KEYMIX", True), ("CELL-NULL", False)])
def test_es_flip_by_stub_run_all(sk, r7, tmp_path, es, hard):
    """ES 翻转（stub esc.run_all：一行 ok True→False）：非 CELL-NULL＝硬判死・CELL-NULL＝killed 候选记链跑完。"""
    sk.prep(r7, str(tmp_path))
    orig = r7.esc.run_all

    def run_all(ctx):
        rep = orig(ctx)
        row = next(r for r in rep["rows"] if r["es"] == es)
        assert row["ok"] is True                    # 翻转前＝成功轨迹该行 ok
        row["ok"] = False
        rep["bad"] = [r for r in rep["rows"] if not r["ok"]]
        rep["all_ok"] = not rep["bad"]
        return rep
    r7.esc.run_all = run_all
    box, undo = _capture_ctx(r7)
    try:
        if hard:
            with pytest.raises(RuntimeError, match="KILLED_FROZEN"):
                quiet(r7.main)
            _hard_kill_exit_shape(r7)
            assert [r["es"] for r in box["ctx"].rec["ES_CELL"]["bad"]] == [es]
        else:
            fin = _final(_stdout(r7.main))
            assert fin["ok"] is True and fin["cellnull_killed"] is True and fin["es_all_ok"] is False
            assert box["ctx"].cellnull_killed is True
            assert [r["es"] for r in box["ctx"].rec["ES_CELL"]["bad"]] == ["CELL-NULL"]
            prog = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
            assert "CELL_NULL_KILLED_FROZEN_CANDIDATE" in prog
            files, dirs, lines = sk.tree(str(tmp_path))
            assert len(files) == 12 and lines["out/logs/m152_progress.jsonl"] == 14
    finally:
        r7.esc.run_all = orig
        undo()


def test_cellnull_killed_real_trigger_and_bound_jq_none(sk, r7, tmp_path):
    """CELL-NULL killed＝真触发（S2 no_fire×3→bound_change/jq=None→槽 0/0.0 落噪声带）・读数链完整跑完。"""
    out, rec = _run_g3(sk, r7, tmp_path, "cn_real", prereg=_g3_prereg(sk))
    fin = _final(out)
    assert fin["ok"] is True and fin["cellnull_killed"] is True and fin["es_all_ok"] is False
    ctx = rec["ctx"]
    cn = ctx.rec["CELL_NULL_check"]
    assert cn["slot_bound_quantity_change"] is None and cn["slot_scatter_shift_js"] is None
    assert ctx.bound_change is None and ctx.jq is None
    assert cn["es_cell_null"]["ok"] is False and cn["es_cell_null"]["verdict"] == "KILLED_FROZEN-CANDIDATE"
    assert cn["noise_band"] == 2.0 * max(cn["repeat_reads_js"])
    row = next(r for r in ctx.rec["ES_CELL"]["rows"] if r["es"] == "CELL-NULL")
    assert row == cn["es_cell_null"]
    files, dirs, lines = sk.tree(str(tmp_path / "cn_real"))
    assert len(files) == 12 and lines["out/logs/m152_progress.jsonl"] == 14


@pytest.mark.parametrize("ce,arm,keys", [(-1.0, "G1", {"arm", "member_rows_delta", "judge_basis"}),
                                         (1e6, "G2", {"arm", "buffers", "judge_basis"})])
def test_best_arm_both_arms(sk, r7, tmp_path, ce, arm, keys):
    """best_arm 两臂（g1 eval0_ce_end 注入定值）＝出口件形制（best_obj 键面/rec/stdout/judge_basis）。"""
    sk.prep(r7, str(tmp_path))
    og1 = r7.GridArms.g1

    def g1(self):
        og1(self)
        self.ctx.g1["eval0_ce_end"] = ce
    r7.GridArms.g1 = g1
    try:
        fin = _final(_stdout(r7.main))
    finally:
        r7.GridArms.g1 = og1
    assert fin["best_arm"] == arm and fin["g1_ce"] == ce
    best = torch.load(os.path.join(r7.A55_BEST, "m152_best_effect.pt"), weights_only=False)
    assert set(best) == keys and best["arm"] == arm
    assert f"G1={ce:.6f}" in best["judge_basis"] and f"G2={fin['g2_ce']:.6f}" in best["judge_basis"]
    rec = json.load(open(os.path.join(r7.OUT, "run_summary.json"), encoding="utf-8"))
    # [队512 a] A55 路径＝实际落盘路径登记（r4 断言 WORK/… 写死字面＝固化缺陷·〔队495〕N5/X 采）→存在性＋samefile 对表
    assert rec["A55"]["best"]["arm"] == arm and "WORK/" not in rec["A55"]["latest"] + rec["A55"]["best"]["path"]
    assert os.path.isfile(rec["A55"]["latest"]) and os.path.isfile(rec["A55"]["best"]["path"])
    assert os.path.samefile(rec["A55"]["latest"], os.path.join(r7.A55_LATEST, "m152_g3_end_buffers.pt"))
    assert os.path.samefile(rec["A55"]["best"]["path"], os.path.join(r7.A55_BEST, "m152_best_effect.pt"))
    assert os.path.isfile(os.path.join(r7.PT_DIR, "m152_g2_end_buffers.pt")) and os.path.isfile(os.path.join(r7.PT_DIR, "m152_g3_end_buffers.pt"))


@pytest.mark.parametrize("where", ["torch.save@A55_latest", "IoKit.dump@run_summary", "JsonlWriter.write@setup"])
def test_disk_write_failure_first_stop(sk, r7, tmp_path, where):
    """写盘失败注入（OSError）＝异常原样外抛 0 吞 0 重试・首败即停（调用数＝1）・出口件形制。"""
    sk.prep(r7, str(tmp_path))
    calls = {"n": 0}

    def boom(*a, **k):
        calls["n"] += 1
        raise OSError("injected-disk-full")
    if where.startswith("torch.save"):
        o = torch.save
        torch.save = boom
    elif where.startswith("IoKit.dump"):
        o = r7.IoKit.dump
        r7.IoKit.dump = staticmethod(boom)
    else:
        o = r7.JsonlWriter.write
        r7.JsonlWriter.write = boom
    try:
        with pytest.raises(OSError, match="injected-disk-full"):
            quiet(r7.main)
    finally:
        if where.startswith("torch.save"):
            torch.save = o
        elif where.startswith("IoKit.dump"):
            r7.IoKit.dump = staticmethod(o)
        else:
            r7.JsonlWriter.write = o
    assert calls["n"] == 1
    assert not os.path.isfile(os.path.join(r7.OUT, "run_summary.json"))
    if where.startswith("torch.save"):
        # 首个 torch.save＝g1 末 logits_G1end.pt（g2 起 0 达＝账本/后续 logits/pt 0 落盘）
        assert not os.path.exists(r7.A55_LATEST) and not os.path.exists(r7.A55_BEST) and os.listdir(r7.PT_DIR) == []
        prog = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
        assert "holder_install" in prog and "G1_done" not in prog and "A55_done" not in prog
        assert os.listdir(os.path.join(r7.OUT, "logs")) == ["m152_progress.jsonl"] and os.listdir(os.path.join(r7.OUT, "ledgers")) == []
        assert os.listdir(os.path.join(r7.OUT, "registry")) == []
    elif where.startswith("IoKit.dump"):
        for p in ("a55_latest/m152_g3_end_buffers.pt", "a55_best/m152_best_effect.pt",
                  "pt_dir/m152_g2_end_buffers.pt", "pt_dir/m152_g3_end_buffers.pt"):
            assert os.path.isfile(os.path.join(tmp_path, p))
        assert "A55_done" in open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    else:
        files, dirs, lines = sk.tree(str(tmp_path))
        assert files == {"out/logs/m152_progress.jsonl"} and lines["out/logs/m152_progress.jsonl"] == 0




# ---------------- 队512 新增：(a) A55 路径 samefile（〔队495〕Q kimi:N2／deepseek:N2・N5・N10） ----------------
def test_a55_rec_paths_samefile_actual_files(sk, r7, tmp_path):
    """A55 rec 路径＝实际落盘路径登记：存在性＋samefile 对表（r4＝写死 WORK/ 字面＝元数据缺陷·pre/r4 同字面＝等价核不可见）。"""
    sk.prep(r7, str(tmp_path))
    fin = _final(_stdout(r7.main))
    assert fin["ok"] is True
    rec = json.load(open(os.path.join(r7.OUT, "run_summary.json"), encoding="utf-8"))
    assert "WORK/" not in rec["A55"]["latest"] and "WORK/" not in rec["A55"]["best"]["path"]
    assert os.path.isfile(rec["A55"]["latest"]) and os.path.isfile(rec["A55"]["best"]["path"])
    assert os.path.samefile(rec["A55"]["latest"], os.path.join(r7.A55_LATEST, "m152_g3_end_buffers.pt"))
    assert os.path.samefile(rec["A55"]["best"]["path"], os.path.join(r7.A55_BEST, "m152_best_effect.pt"))
    assert rec["A55"]["best"]["path"] == os.path.join(r7.A55_BEST, "m152_best_effect.pt")   # 登记值＝实际 torch.save 实参字面


# ---------------- (b) 显式注入后无参构造残留（〔队495〕Q deepseek:N4・N10・P3） ----------------
def test_injected_dirs_then_default_reresolved(sk, r7, tmp_path):
    """显式路径注入＝仅本实例照用；后次无参构造回落 env/缺省重解析（r4＝rs.discard 后沿用上次显式 OUT＝破坏缺省每运行独立）。"""
    sk.prep(r7, str(tmp_path), set_out=False)
    for n in ("OUT", "PT_DIR", "A55_LATEST", "A55_BEST"):
        setattr(r7, n, None)                 # 清 sk.prep 显式位→缺省径（env 0 给）
    r7._RESOLVED_DIRS, r7._INJECTED_DIRS = set(), set()
    o = str(tmp_path / "inj_out")
    c1 = r7.RunContext(out=o)
    assert r7.OUT == o and c1.run_id.startswith("run_") and "OUT" in r7._INJECTED_DIRS
    r7.RunContext()                          # 无参构造＝r4 沿用 o（残留缺陷）→ r7 重解析
    c2_out = r7.OUT
    assert c2_out != o and c2_out.startswith(os.environ["MVP152_WORKDIR"]) and "OUT" not in r7._INJECTED_DIRS
    assert all(getattr(r7, n).startswith(os.environ["MVP152_WORKDIR"]) for n in ("PT_DIR", "A55_LATEST", "A55_BEST"))
    o2 = str(tmp_path / "inj_out2")
    r7.RunContext(out=o2)
    assert r7.OUT == o2
    r7.RunContext()                          # 再注入再回落＝缺省每运行独立子目录沿
    assert r7.OUT != o2 and r7.OUT != c2_out and r7.OUT.startswith(os.environ["MVP152_WORKDIR"])
    env_like = str(tmp_path / "env_like")    # env 显式口径（模块级值·非 rs/ij 登记）＝0 变
    r7.A55_BEST = env_like
    r7.RunContext(out=o)
    assert r7.A55_BEST == env_like            # 显式注入他位 0 波及 env 位
    r7.RunContext()
    assert r7.A55_BEST == env_like            # 无参构造 0 重解析 env 位


# ---------------- (c) prestrc 构造注入重载（〔队495〕Q kimi:N3／deepseek:N3・N5・P4） ----------------
def test_prestrc_injection_reloads_ca_esc(sk, r7, tmp_path):
    """prestrc 构造注入＝异径重装 cell_alpha/es_cell 并重绑 ca/esc（r4＝仅改全局 PRESTRC・登记与代码来源可不一致）。"""
    old_ca, old_esc = r7.ca, r7.esc
    cp = tmp_path / "prestrc_copy"
    os.makedirs(cp)
    for m in (old_ca, old_esc):
        shutil.copy(m.__file__, os.path.join(cp, os.path.basename(m.__file__)))
    r7.RunContext(prestrc=str(cp))
    assert r7.PRESTRC == str(cp)
    assert r7.ca is not old_ca and r7.esc is not old_esc
    assert os.path.samefile(r7.ca.__file__, os.path.join(cp, "cell_alpha.py")) and os.path.samefile(r7.esc.__file__, os.path.join(cp, "es_cell.py"))
    assert r7.ca.CellRegistry is not old_ca.CellRegistry
    c_keep = r7.ca
    r7.RunContext(prestrc=str(cp))           # 同径再注入＝0 重载
    assert r7.ca is c_keep
    with pytest.raises(RuntimeError, match="预置件缺位"):
        r7.RunContext(prestrc=str(tmp_path / "empty_dir"))   # 双件缺位＝fail-loud（文案沿队195 F2）
    sk.prep(r7, str(tmp_path / "run"))      # 重装态下全链跑通＝registry/ES 取自注入径
    fin = _final(_stdout(r7.main))
    assert fin["ok"] is True
    rec = json.load(open(os.path.join(r7.OUT, "run_summary.json"), encoding="utf-8"))
    assert rec["runnable_meta"]["prestrc"] == str(cp)   # 登记＝代码来源一致


# ---------------- (d) j1「只读探测」字面如实（〔队495〕R kimi:18／deepseek:17・Q deepseek:N5） ----------------
def test_contrast_probes_literal_transient(sk, r7):
    """字面负例：r4「只读探测」废止→如实（瞬态改写＋毕恢复）；行为面＝r4 沿用例 j1 状态恢复 3 例沿。"""
    doc = r7.ContrastProbes.__doc__
    assert "只读探测" in doc and "字面「只读探测」废止" in doc and "瞬态改写" in doc and "try/finally 恢复" in doc
    assert "＝只读探测·不改训练域" not in doc


# ---------------- (e) 负例分项 5 位（〔队495〕Q kimi:N2・N3／deepseek:N2・N3・N8・R kimi:2/3／P2） ----------------
def test_cpu_full_load_infeasible_preflight(sk, r7, tmp_path, monkeypatch):
    """CPU 全量加载可行性预检＝专项负例（估算需 > 可用上限→CPU_FULL_LOAD_INFEASIBLE fail-loud・0 加载）。"""
    sk.prep(r7, str(tmp_path))
    og = os.path.getsize
    monkeypatch.setattr(os.path, "getsize", lambda p: 10 ** 12 if str(p).endswith("model.safetensors") else og(p))
    try:
        with pytest.raises(RuntimeError, match="CPU_FULL_LOAD_INFEASIBLE"):
            quiet(r7.main)
    finally:
        monkeypatch.undo()
    assert sk.LMStub.n_fwd == 0                                    # 如实退出 0 加载
    lines = [json.loads(x) for x in open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip()]
    ph = [x["phase"] for x in lines]
    assert "cpu_load_preflight" in ph and "base_load" not in ph and "holder_install" not in ph
    pf = next(x for x in lines if x["phase"] == "cpu_load_preflight")
    assert pf["est_need_b"] == 2 * 10 ** 12 + (256 << 20) and pf["est_need_b"] > pf["avail_cap_b"]
    assert not os.path.exists(r7.A55_LATEST) and not os.path.isfile(os.path.join(r7.OUT, "run_summary.json"))


def test_g1_inf_loss_nonfinite(sk, r7, tmp_path):
    """G1 Inf loss＝专项负例（loss=inf→G1 非有限读数 ES4_NONFINITE fail-loud・首败即停）。"""
    sk.prep(r7, str(tmp_path))
    SM = r7.ScatterMetrics
    ofl = SM.forward_loss
    st = {"n": 0}

    def fl(model, ids):
        out, loss = ofl(model, ids)
        st["n"] += 1
        if st["n"] == 1:                     # G1 step1（setup 前向不经 forward_loss）
            loss = loss * float("inf")
        return out, loss
    SM.forward_loss = staticmethod(fl)
    try:
        with pytest.raises(RuntimeError, match="G1 非有限读数"):
            quiet(r7.main)
    finally:
        SM.forward_loss = staticmethod(ofl)
    prog = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    assert "holder_install" in prog and "G1_done" not in prog and "G2_done" not in prog
    assert not os.path.exists(r7.A55_LATEST)


def test_g2_buffer_grad_nonfinite(sk, r7, tmp_path):
    """G2 buffer 梯度非有限＝专项负例（loss 有限・buffer.grad=NaN→G2 非有限读数 fail-loud）。"""
    sk.prep(r7, str(tmp_path))
    ob = torch.Tensor.backward

    def bw(self, *a, **k):
        ob(self, *a, **k)
        m = sk.LMStub.last
        b = dict(m.named_buffers()).get("habit_cell_carrier_1")
        if b is not None and b.grad is not None:
            b.grad.fill_(float("nan"))
    torch.Tensor.backward = bw
    try:
        with pytest.raises(RuntimeError, match="G2 非有限读数"):
            quiet(r7.main)
    finally:
        torch.Tensor.backward = ob
    prog = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    assert "G1_done" in prog and "G2_done" not in prog
    rows = [json.loads(x) for c in (1, 2) for x in open(os.path.join(r7.OUT, "ledgers", f"credit_ledger_C{c}.jsonl"), encoding="utf-8") if x.strip()]
    assert sum(1 for r in rows if r["kind"] == "contribution") == 8 and {r["step"] for r in rows if "step" in r} == {1}   # step1 账面行已落（判死在 opt.step 前）


def test_g3_nonfinite_loss_kill(sk, r7, tmp_path):
    """G3 非有限＝专项负例（s3 折叠训练步 loss=inf→G3 非有限读数 ES4_NONFINITE kill line・step4 账面行已落・opt.step 未达）。"""
    scen = ([1, 1, 1, 1, 1, 1, float("inf"), 1], S2[1])    # 末位＝s3 折叠训练步（loss_3）
    with pytest.raises(RuntimeError, match="G3 非有限读数"):
        _run_g3(sk, r7, tmp_path, "g3inf", prereg=_g3_prereg(sk), scen=scen)
    prog = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    assert "J3_done" in prog and "G3_done" not in prog and "A55_done" not in prog
    contrib, inter = _step4(r7)
    assert len(contrib) == 8 and len(inter) == 12           # 账面调用先于有限性核（r4 语序沿）


@pytest.mark.parametrize("where,key", [("telemetry-missing", "遥测缺位"), ("ledger-write-OSError", "injected-ledger-write-512")])
def test_main_ledger_failure_subitems(sk, r7, tmp_path, where, key):
    """主链 ledger 失败分项（首败即停・原样外抛 0 吞）：①遥测缺位（训练前向未配对反传→ledger fail-loud）②账本写盘 OSError。"""
    sk.prep(r7, str(tmp_path))
    calls = {"n": 0}
    if where == "telemetry-missing":
        og2 = r7.GridArms.g2

        def g2(self):
            h = self.ctx.holder
            h.lin._backward_hooks.clear()                   # 反传 hook 摘除→训练前向后 _train_y_pending 终态 True
            h.lin.register_full_backward_hook(lambda m, gi, go: None)
            return og2(self)
        r7.GridArms.g2 = g2
        try:
            with pytest.raises(RuntimeError, match=key):
                quiet(r7.main)
        finally:
            r7.GridArms.g2 = og2
        led = [os.path.join(r7.OUT, "ledgers", f"credit_ledger_C{c}.jsonl") for c in (1, 2)]   # 账本文件＝首写惰性建（r4 沿）
        rows = [json.loads(x) for q in led if os.path.isfile(q) for x in open(q, encoding="utf-8") if x.strip()]
        assert not [r for r in rows if "step" in r]    # 账面 fail-loud 先于首行 step 写入
    else:
        ocb = r7.ca.CreditLedger.contribution

        def cb(*a, **k):
            calls["n"] += 1
            raise OSError("injected-ledger-write-512")
        r7.ca.CreditLedger.contribution = cb
        try:
            with pytest.raises(OSError, match=key):
                quiet(r7.main)
        finally:
            r7.ca.CreditLedger.contribution = ocb
        assert calls["n"] == 1                             # 首败即停（调用数 1）
    prog = open(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    assert "G1_done" in prog and "G2_done" not in prog and "A55_done" not in prog
    assert not os.path.isfile(os.path.join(r7.OUT, "run_summary.json")) and not os.path.exists(r7.A55_LATEST)


# ---------------- (g) N1 配对口径：梯度累积 stub 负例＋_train_y_pending 终态布尔登记（〔队495〕Q deepseek:N1・N1・P1） ----------------
def _flows(y, gy):
    yy, gg = y[0].float(), gy[0].float()
    return [float((gg[..., i] * yy[..., i]).sum()) for i in range(8)]


def test_n1_two_train_fwd_one_bwd_pairs_latest(sk, r7):
    """两次训练前向×其后一次反传＝取最近训练前向成对（声明口径内）・终态 _train_y_pending=False。"""
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    o1 = h.lin(torch.randn(2, 5, 6))
    assert h._train_y_pending is True
    o2 = h.lin(torch.randn(2, 5, 6))                     # 第二训练前向覆写快照
    assert h._train_y_pending is True and torch.equal(h._train_y, o2.detach()) and not torch.equal(h._train_y, o1.detach())
    o2.sum().backward()                                   # 反传经第二前向图
    assert h._train_y_pending is False                    # 终态布尔登记
    assert torch.equal(h._train_ygrad, h._last_ygrad) and torch.equal(h._train_y, o2.detach())
    contrib, inters = h.ledger_rows_for_step(1)
    assert [c["flow"] for c in contrib] == _flows(o2.detach(), h._train_ygrad) and len(inters) == 12


def test_n1_pending_true_final_fail_loud(sk, r7):
    """成对后再训练前向未反传＝终态 _train_y_pending=True・账面 fail-loud（未配对不外推）。"""
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    h.lin(torch.randn(2, 5, 6)).sum().backward()
    assert h._train_y_pending is False
    h.lin(torch.randn(2, 5, 6))
    assert h._train_y_pending is True                     # 终态布尔登记
    with pytest.raises(RuntimeError, match="遥测缺位"):
        h.ledger_rows_for_step(1)


def test_n1_grad_accumulation_declared_out_of_domain(sk, r7):
    """梯度累积（两训练前向→各自反传）＝跨图配对＝声明域外如实登记（r7 0 改机制面·候主控判）。
    账面 y＝最近训练前向 o2・gy＝首次反传 g1（配对口径「最近训练前向×其后首次反传」字面成立・非同图）。"""
    _, h = _holder(r7)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    torch.manual_seed(512)
    o1 = h.lin(torch.randn(2, 5, 6))
    o2 = h.lin(torch.randn(2, 5, 6))
    o1.backward(torch.ones_like(o1))                     # 首次反传＝与最近训练前向 o2 配对（跨图）・g1=∂(Σo1)/∂o1=1
    g1 = h._train_ygrad.clone()
    assert h._train_y_pending is False
    o2.backward(torch.full_like(o2, 2.0))                # 第二反传＝pending False→不重配（gy 沿首次）・g2=2·1（异值＝可判别）
    assert h._train_y_pending is False and torch.equal(h._train_ygrad, g1) and torch.equal(h._train_y, o2.detach())
    contrib, _ = h.ledger_rows_for_step(1)
    assert [c["flow"] for c in contrib] == _flows(o2.detach(), g1)
    assert [c["flow"] for c in contrib] != _flows(o1.detach(), g1)              # 非 (o1,g1) 同图对
    assert [c["flow"] for c in contrib] != _flows(o2.detach(), h._last_ygrad)   # 非 (o2,g2) 同图对
import sys                       # noqa: E402  [队525]
import threading                 # noqa: E402  [队525]


# ================= 队525 r7 新增：案头可补实质缺陷 4 位（回执_主控_队513验收 §三.3・kimi N1/N4/N5/N6・C 行・队524 验收 §三.3 X:N:1） =================
def _lines(p):
    return [x for x in open(p, encoding="utf-8").read().split("\n") if x.strip()]


def _snap(d):
    return sorted(os.path.relpath(os.path.join(r_, f), d) for r_, _, fs in os.walk(d) for f in fs)


def _final7(fn):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        fn()
    return json.loads(out.getvalue().strip().splitlines()[-1])


# ---------------- (a) _reload_prestrc 异常原子（kimi N1「新引入」・C 行・X:N:1 sys.path 回滚与去重） ----------------
def _bad_prestrc(tmp_path, name, body):
    cp = tmp_path / name
    os.makedirs(cp)
    src_dir = os.path.join(conftest.CAND, os.pardir, "prestrc150")   # [队496 入包适配] 同一目录（候选域形＝上溯 2 级至项目根→repos/…；包布局＝mvpv1/ 上溯 1 级＝包根）·0 依赖夹具名（_bad_prestrc 助手无 sk 参）
    shutil.copy(os.path.join(src_dir, "cell_alpha.py"), os.path.join(cp, "cell_alpha.py"))
    open(os.path.join(cp, "es_cell.py"), "w", encoding="utf-8").write(body)
    return str(cp)


def _state7(mod):
    return (mod.ca, mod.esc, sys.modules.get("cell_alpha"), sys.modules.get("es_cell"), list(sys.path), mod.PRESTRC)


@pytest.mark.parametrize("body", [
    "raise RuntimeError('bad-es-cell-import')\n",                    # 导入期抛（kimi N1 例形）
    "def es_cell_null(x, nb):\n    return {'es': 'CELL-NULL'}\n",       # 可导入但缺取用属性 run_all（校验位）
    "def f(:\n",                                                     # 语法错
])
def test_r7_prestrc_reload_atomic_bad_es(sk, r7, tmp_path, body):
    """坏 es_cell.py（导入抛／缺属性／语法错）→ RuntimeError fail-loud・旧 ca/esc・sys.modules・sys.path・PRESTRC 全保留＝0 半重绑（r5＝ca 已换新・esc 仍旧・残缺）。"""
    old = _state7(r7)
    cp = _bad_prestrc(tmp_path, "bad_es", body)
    with pytest.raises(RuntimeError, match="prestrc 注入重装失败"):
        r7.RunContext(prestrc=cp)
    assert _state7(r7) == old
    assert r7.ca is old[0] and r7.esc is old[1] and sys.modules["es_cell"] is old[1] and sys.modules["cell_alpha"] is old[0]
    assert cp not in sys.path
    sk.prep(r7, str(tmp_path / "run"))            # 无参运行＝旧态全链跑通（回归例）
    assert _final7(r7.main)["ok"] is True
    rec = json.load(open(os.path.join(r7.OUT, "run_summary.json"), encoding="utf-8"))
    assert rec["runnable_meta"]["prestrc"] == old[5]


def test_r7_prestrc_reload_atomic_path_dedupe(sk, r7, tmp_path):
    """sys.path 去重：A→B→A 交替注入＝A 在 sys.path 恰 1 位（r5＝每注入一次插入一次＝重复）；一次性提交后 ca/esc/sys.modules 同为新件。"""
    a, b = tmp_path / "pa", tmp_path / "pb"
    for d_ in (a, b):
        os.makedirs(d_)
        for m_ in (r7.ca, r7.esc):
            shutil.copy(m_.__file__, os.path.join(d_, os.path.basename(m_.__file__)))
    r7.RunContext(prestrc=str(a))
    ca_a = r7.ca
    r7.RunContext(prestrc=str(b))
    assert r7.ca is not ca_a and sys.modules["cell_alpha"] is r7.ca and sys.modules["es_cell"] is r7.esc
    assert os.path.samefile(r7.ca.__file__, os.path.join(b, "cell_alpha.py")) and r7.PRESTRC == str(b)
    r7.RunContext(prestrc=str(a))
    assert os.path.samefile(r7.ca.__file__, os.path.join(a, "cell_alpha.py")) and sys.modules["cell_alpha"] is r7.ca
    assert sys.path.count(str(a)) == 1 and sys.path.count(str(b)) == 1


# ---------------- (b) JsonlWriter 异常关闭/异常后状态/并发写（kimi N4・C 行） ----------------
def test_r7_jsonl_close_semantics(sk, r7, tmp_path):
    """关闭语义：写→close＝行落盘；close 幂等；已关闭 write/flush＝fail-loud；上下文管理器退出即关；header 仅构造 1 行；重复构造＝追加沿。"""
    p = str(tmp_path / "a.jsonl")
    w = r7.JsonlWriter(p, header={"h": 1})
    w.write({"i": 1})
    w.close()
    w.close()                                        # 幂等 0 抛
    assert w.closed and w.f.closed
    assert _lines(p) == ['{"h": 1}', '{"i": 1}']
    for op in (lambda: w.write({"i": 2}), w.flush):
        with pytest.raises(RuntimeError, match="已关闭"):
            op()
    assert _lines(p) == ['{"h": 1}', '{"i": 1}']
    with r7.JsonlWriter(str(tmp_path / "b.jsonl")) as w2:     # 上下文管理器（无 header＝追加沿）
        w2.write({"k": "v"})
    assert w2.closed and _lines(str(tmp_path / "b.jsonl")) == ['{"k": "v"}']
    with pytest.raises(RuntimeError, match="已关闭"):
        w2.write({})
    w3 = r7.JsonlWriter(str(tmp_path / "b.jsonl"))           # 重复构造＝追加（字节面沿 r5）
    w3.write({"k": "w"})
    w3.close()
    assert _lines(str(tmp_path / "b.jsonl")) == ['{"k": "v"}', '{"k": "w"}']


def test_r7_jsonl_serialization_failure_no_partial(sk, r7, tmp_path):
    """序列化失败（TypeError）＝0 字节落盘·0 置病·其后写正常（行完整性）。"""
    p = str(tmp_path / "s.jsonl")
    w = r7.JsonlWriter(p)
    w.write({"ok": 1})
    with pytest.raises(TypeError):
        w.write({"x": {1, 2}})
    assert _lines(p) == ['{"ok": 1}'] and w._broken is None and not w.closed
    w.write({"ok": 2})
    w.close()
    assert _lines(p) == ['{"ok": 1}', '{"ok": 2}']


def test_r7_jsonl_write_oserror_poisons(sk, r7, tmp_path):
    """写/flush OSError＝原样外抛（0 吞）＋置病→其后 write fail-loud（0 带病续写）・close 仅释放句柄 0 再抛。"""
    p = str(tmp_path / "o.jsonl")
    w = r7.JsonlWriter(p)
    w.write({"a": 1})
    ow = w.f.write
    w.f.write = lambda s: (_ for _ in ()).throw(OSError("injected-disk-full"))
    with pytest.raises(OSError, match="injected-disk-full"):
        w.write({"b": 2})
    assert w._broken and _lines(p) == ['{"a": 1}']
    w.f.write = ow
    with pytest.raises(RuntimeError, match="已病"):
        w.write({"c": 3})
    w.close()                                        # 置病实例 close＝0 抛·句柄已关
    assert w.closed and _lines(p) == ['{"a": 1}']
    with pytest.raises(RuntimeError, match="已病"):
        w.write({"d": 4})


def test_r7_jsonl_close_flush_error(sk, r7, tmp_path):
    """close 内 flush 异常＝置病后原样外抛・句柄仍关（资源不泄漏）・幂等。"""
    p = str(tmp_path / "f.jsonl")
    w = r7.JsonlWriter(p)
    w.write({"a": 1})
    of = w.f.flush
    w.f.flush = lambda: (_ for _ in ()).throw(OSError("injected-flush"))
    with pytest.raises(OSError, match="injected-flush"):
        w.close()
    assert w.closed and w._broken
    w.f.flush = of
    w.close()


def test_r7_jsonl_two_threads_interleaved(sk, r7, tmp_path):
    """双线程交错写同实例（各 400 条·起跑栅栏）＝行完整性（每行合法 JSON）＋记录数守恒＋集合全等＋各线程自身次序守恒。"""
    p = str(tmp_path / "t.jsonl")
    w = r7.JsonlWriter(p)
    n, bar = 400, threading.Barrier(2)

    def run(t):
        bar.wait()
        for i in range(n):
            w.write({"t": t, "i": i})
    th = [threading.Thread(target=run, args=(t,)) for t in (0, 1)]
    [t_.start() for t_ in th]
    [t_.join() for t_ in th]
    w.close()
    ls = _lines(p)
    objs = [json.loads(x) for x in ls]
    assert len(ls) == 2 * n and {(o["t"], o["i"]) for o in objs} == {(t, i) for t in (0, 1) for i in range(n)}
    for t in (0, 1):                                  # 各线程自身次序守恒
        assert [o["i"] for o in objs if o["t"] == t] == list(range(n))


# ---------------- (c) 空/单 token/重复 token 退化词表（kimi N5・C 行） ----------------
class _TokV:
    def __init__(self, n, vocab=None):
        self.n, self._v = n, vocab

    def __len__(self):
        return self.n

    def get_vocab(self):
        return self._v or {}


class _OutEmb(nn.Module):
    def __init__(self, v):
        super().__init__()
        self.weight = nn.Parameter(torch.zeros(v, 4))


class _MdlV(nn.Module):
    def __init__(self, v):
        super().__init__()
        self._e = _OutEmb(v)

    def get_output_embeddings(self):
        return self._e


def test_r7_vocab_gate_empty_fail_loud(r7):
    with pytest.raises(RuntimeError, match="DEGENERATE_VOCAB_EMPTY"):
        r7.RunContext._vocab_gate(_TokV(0), _MdlV(8), torch.tensor([[1, 2]]), [torch.tensor([[1]])])
    with pytest.raises(RuntimeError, match="DEGENERATE_VOCAB_EMPTY"):
        r7.RunContext._vocab_gate(_TokV(8), _MdlV(0), torch.tensor([[0]]), [torch.tensor([[0]])])


def test_r7_vocab_gate_single_token_fail_loud(r7):
    with pytest.raises(RuntimeError, match="DEGENERATE_VOCAB_SINGLE"):
        r7.RunContext._vocab_gate(_TokV(1), _MdlV(8), torch.tensor([[0, 0, 0]]), [torch.tensor([[0]])])
    with pytest.raises(RuntimeError, match="DEGENERATE_VOCAB_SINGLE"):
        r7.RunContext._vocab_gate(_TokV(8), _MdlV(1), torch.tensor([[0, 0, 0]]), [torch.tensor([[0]])])


def test_r7_vocab_gate_ids_out_of_range_fail_loud(r7):
    with pytest.raises(RuntimeError, match="DEGENERATE_VOCAB_IDS_OOR"):
        r7.RunContext._vocab_gate(_TokV(97), _MdlV(97), torch.tensor([[1, 97, 2]]), [torch.tensor([[3]]), torch.tensor([[-1, 5]])])
    with pytest.raises(RuntimeError, match="2 个 id"):      # 越界计数＝train 1（97）＋eval 1（-1）
        r7.RunContext._vocab_gate(_TokV(97), _MdlV(97), torch.tensor([[1, 97, 2, 96]]), [torch.tensor([[3, -1, 96]])])


def test_r7_vocab_gate_dup_and_mismatch_supported(r7):
    """重复 token（同 id 多词形）＝明确支持 0 拦（计数登记）；V_tok≠V_out（垫位差）＝明确支持；V_out 不可得（stub）＝该维核跳过。"""
    g = r7.RunContext._vocab_gate(_TokV(50, vocab={"a": 1, "A": 1, "b": 2, "c": 2, "d": 3}), _MdlV(97), torch.tensor([[1, 2, 3]]), [torch.tensor([[49]])])
    assert g["dup_token_ids"] == 2 and g["v_out"] == 97 and g["vocab_size_tokenizer"] == 50 and g["ids_out_of_range"] == 0 and g["ids_out_of_range_status"] == "已检查"
    assert g["dup_support"].startswith("支持") and g["V_tok_ne_V_out"].startswith("支持")
    g2 = r7.RunContext._vocab_gate(_TokV(97), object(), torch.tensor([[1, 96]]), [torch.tensor([[0]])])   # V_out 不可得＝跳过・get_vocab 空＝重复 0
    assert g2["v_out"] is None and g2["dup_token_ids"] == 0 and g2["ids_out_of_range"] is None and g2["ids_out_of_range_status"].startswith("未检查")
    lenonly = type("LenOnly", (), {"__len__": lambda self_: 97})()                                 # get_vocab 不可得＝重复计数 None 如实注
    g3 = r7.RunContext._vocab_gate(lenonly, None, torch.tensor([[1, 96]]), [torch.tensor([[0]])])
    assert g3["dup_token_ids"] is None and g3["v_out"] is None


def test_r7_batch_ce_degenerate_direct(r7):
    """batch_ce 自身 0 改（评估路径守正）：V=0＝torch 自身报错（无读数面）・V=1＝CE 恒 0（退化面实证）→拦截由启动链前置门承载。"""
    with pytest.raises((IndexError, RuntimeError)):
        r7.ScatterMetrics.batch_ce(torch.zeros(1, 2, 0), torch.zeros(1, 2, dtype=torch.long))
    ce = r7.ScatterMetrics.batch_ce(torch.randn(1, 3, 1), torch.zeros(1, 3, dtype=torch.long))
    assert float(ce) == pytest.approx(0.0, abs=1e-7)


@pytest.mark.parametrize("nv, msg", [(0, "DEGENERATE_VOCAB_EMPTY"), (1, "DEGENERATE_VOCAB_SINGLE")])
def test_r7_startup_chain_rejects_degenerate_vocab(sk, r7, tmp_path, nv, msg):
    """启动链：空/单 token 词表＝tokenizer 后即 fail-loud（fresh-eval 前向前＝0 前向・0 run_summary・0 训练触）。"""
    sk.prep(r7, str(tmp_path))
    olen = sk.TokStub.__len__
    sk.TokStub.__len__ = lambda self: nv
    try:
        with pytest.raises(RuntimeError, match=msg):
            quiet(r7.main)
    finally:
        sk.TokStub.__len__ = olen
    assert sk.LMStub.n_fwd == 0
    prog = _lines(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"))
    assert sum('tokenizer_loaded' in x for x in prog) == 1 and not any('fresh_eval' in x for x in prog)
    assert not os.path.isfile(os.path.join(r7.OUT, "run_summary.json"))
    assert os.listdir(os.path.join(r7.OUT, "ledgers")) == [] and os.listdir(r7.PT_DIR) == []


def test_r7_startup_chain_vocab_gate_passes_stub(sk, r7, tmp_path):
    """正常词表（stub 97）＝门通过·ctx.vocab_gate 登记（V_out 不可得＝None 如实注）·登记 0 入日志＝输出面 0 变。"""
    sk.prep(r7, str(tmp_path))
    ctx = r7.RunContext()
    quiet(ctx.setup)
    assert ctx.vocab_gate["vocab_size_tokenizer"] == 97 and ctx.vocab_gate["v_out"] is None and ctx.vocab_gate["ids_out_of_range"] is None and ctx.vocab_gate["ids_out_of_range_status"].startswith("未检查")
    prog = _lines(os.path.join(r7.OUT, "logs", "m152_progress.jsonl"))
    assert any('tokenizer_loaded' in x for x in prog) and "vocab_gate" not in "".join(prog)   # setup 毕＝fresh_eval 在册·门登记 0 入日志
    assert sk.LMStub.n_fwd == 1                                                           # fresh-eval 1 前向＝0 额外前向


# ---------------- (d) 中断续跑语义＝拒绝续跑（kimi N6・C 行） ----------------
@pytest.mark.parametrize("stage", ["g1", "g2", "g3"])
def test_r7_resume_refused_explicit_out(sk, r7, tmp_path, stage):
    """G1/G2/G3 阶段中断（fault 注入）→同显式 OUT 重入 main＝setup 首位 RESUME_REFUSED（先于一切写盘）＝前次产物 append-only 保留 0 追加 0 删。"""
    sk.prep(r7, str(tmp_path))
    o = getattr(r7.GridArms, stage)
    setattr(r7.GridArms, stage, lambda self: (_ for _ in ()).throw(RuntimeError(f"injected-interrupt-{stage}")))
    try:
        with pytest.raises(RuntimeError, match=f"injected-interrupt-{stage}"):
            quiet(r7.main)
    finally:
        setattr(r7.GridArms, stage, o)
    out = r7.OUT
    snap, prog = _snap(out), _lines(os.path.join(out, "logs", "m152_progress.jsonl"))
    assert prog and not os.path.isfile(os.path.join(out, "run_summary.json"))
    with pytest.raises(RuntimeError, match="RESUME_REFUSED"):
        quiet(r7.main)
    assert _snap(out) == snap and _lines(os.path.join(out, "logs", "m152_progress.jsonl")) == prog
    assert not os.path.isfile(os.path.join(out, "run_summary.json"))


def test_r7_resume_default_out_new_isolated_run(sk, r7, tmp_path):
    """缺省每运行独立子目录：中断后重入＝全新运行（新 OUT・账面行数精确 0 重复・前次中断目录 0 触）。"""
    sk.prep(r7, str(tmp_path), set_out=False)
    for n in ("OUT", "PT_DIR", "A55_LATEST", "A55_BEST"):
        setattr(r7, n, None)
    r7._RESOLVED_DIRS = set()
    o = r7.GridArms.g2
    r7.GridArms.g2 = lambda self: (_ for _ in ()).throw(RuntimeError("injected-interrupt-g2"))
    try:
        with pytest.raises(RuntimeError, match="injected-interrupt-g2"):
            quiet(r7.main)
    finally:
        r7.GridArms.g2 = o
    old_out = r7.OUT
    old_snap = _snap(old_out)
    fin = _final7(r7.main)                                  # 无参重入＝新运行
    assert fin["ok"] is True and r7.OUT != old_out
    assert _snap(old_out) == old_snap                       # 前次中断产物 append-only 0 删
    for c in (1, 2):
        rows = [json.loads(x) for x in _lines(os.path.join(r7.OUT, "ledgers", f"credit_ledger_C{c}.jsonl"))]
        kinds = [r["kind"] for r in rows]
        assert kinds.count("contribution") == 12 and kinds.count("interaction") == 18     # 每步 4 贡献＋C(4,2)=6 交互×3 步＝账面 0 重复


# ================= 队542 r7 新增：必修 3 位＋N4–N5 回归例（回执_主控_队527验收_20261227 §二 定谳 2＋§二.5·回单复现径沿） =================
class _FaultStream:
    """假流（kimi N2/N3 复现径沿）：flush/close 各注入 OSError・closed 态与调用计数可断言·纯内存 0 真实文件。"""
    def __init__(self, flush_err=None, close_err=None):
        self._closed = False
        self.flush_err, self.close_err = flush_err, close_err
        self.n_flush = self.n_close = 0

    def write(self, s):
        pass

    def flush(self):
        self.n_flush += 1
        if self.flush_err:
            raise OSError(self.flush_err)

    def close(self):
        self.n_close += 1
        if self.close_err:
            raise OSError(self.close_err)
        self._closed = True

    @property
    def closed(self):
        return self._closed


def _fault_writer(r7, stream):
    w = r7.JsonlWriter.__new__(r7.JsonlWriter)      # 绕过构造＝0 触真实文件（纯假流面）
    w.path = "fault_stream"
    w._lock = threading.RLock()
    w._broken = None
    w.f = stream
    return w


def test_r542_jsonl_close_dual_fault_keeps_flush_error(r7):
    """[N2] close 双故障（flush 抛 F 后 close 抛 C）＝flush 原异常保留外抛（C 挂链 __cause__·0 覆盖）＋置病登记（F＋close 缀记）
    ＝「flush 异常原样外抛」承诺闭合（r6＝finally 内 f.close() 抛 C 覆盖 F）・close 调用恰 1 次・后续 write 拦截。"""
    fs = _FaultStream(flush_err="F", close_err="C")
    w = _fault_writer(r7, fs)
    with pytest.raises(OSError, match="^F$") as ei:
        w.close()
    assert isinstance(ei.value.__cause__, OSError) and str(ei.value.__cause__) == "C"
    assert w._broken and "OSError: F" in w._broken and "close" in w._broken
    assert fs.n_close == 1 and fs.n_flush == 1 and not fs.closed
    with pytest.raises(RuntimeError, match="已病"):
        w.write({"x": 1})


def test_r542_jsonl_close_only_error_poisons(r7):
    """[N3] close-only 异常（flush 正常・close 抛且 closed 保持 False）＝置病登记＋原样外抛→后续 write/flush 经 _writable 拦截＝异常后状态闭合
    （r6＝_broken 保持 None・后续 write 仍放行＝半关闭态）。"""
    fs = _FaultStream(flush_err=None, close_err="C")
    w = _fault_writer(r7, fs)
    with pytest.raises(OSError, match="^C$"):
        w.close()
    assert w._broken and "OSError: C" in w._broken
    assert fs.n_close == 1 and not fs.closed
    with pytest.raises(RuntimeError, match="已病"):
        w.write({"x": 1})
    with pytest.raises(RuntimeError, match="已病"):
        w.flush()


def _good_prestrc(tmp_path, name):
    cp = tmp_path / name
    os.makedirs(cp)
    src_dir = os.path.join(conftest.CAND, os.pardir, "prestrc150")   # [队496 入包适配] 同一目录（候选域形＝上溯 2 级至项目根→repos/…；包布局＝mvpv1/ 上溯 1 级＝包根）·0 依赖夹具名（_bad_prestrc 助手无 sk 参）
    for f_ in ("cell_alpha.py", "es_cell.py"):
        shutil.copy(os.path.join(src_dir, f_), os.path.join(cp, f_))
    return str(cp)


def _kill_on_commit():
    """settrace 触发器（kimi N1 复现径沿）：于 _reload_prestrc「sys.modules 双件已提交・ca/esc 全局未赋」中间态抛 KeyboardInterrupt
    ＝先撤 trace 再抛（0 递归触发）。"""
    def _trace(frame, event, arg):
        if event == "line" and frame.f_code.co_name == "_reload_prestrc":
            newv = frame.f_locals.get("new")
            if (newv and len(newv) == 2
                    and sys.modules.get("cell_alpha") is newv[0]
                    and frame.f_globals.get("ca") is not newv[0]):
                sys.settrace(None)
                raise KeyboardInterrupt("commit-interrupt")
        return _trace
    return _trace


def test_r542_prestrc_commit_interrupt_rollback(sk, r7, tmp_path):
    """[N1] 提交段原子（BaseException 面含·KeyboardInterrupt 可达）：settrace 于提交中间态抛 KeyboardInterrupt→r7 回滚
    sys.path/sys.modules 双件/ca,esc＝旧态全保留 0 半提交态・KeyboardInterrupt 原样外抛；后无参运行＝旧态全链跑通。"""
    old = _state7(r7)
    cp = _good_prestrc(tmp_path, "commit_ki")       # 合法异径双件（回单复现径＝构造合法异径双件）
    sys.settrace(_kill_on_commit())
    try:
        with pytest.raises(KeyboardInterrupt, match="commit-interrupt"):
            r7.RunContext(prestrc=cp)
    finally:
        sys.settrace(None)
    assert _state7(r7) == old
    assert r7.ca is old[0] and r7.esc is old[1]
    assert sys.modules["cell_alpha"] is old[2] and sys.modules["es_cell"] is old[3]
    assert list(sys.path) == old[4] and cp not in sys.path   # sys.path 本次插入位 0 残留
    sk.prep(r7, str(tmp_path / "run"))
    assert _final7(r7.main)["ok"] is True


def test_r542_prestrc_self_import_binds_prior(sk, r7, tmp_path):
    """[N4] exec_module 期 self-import＝绑 sys.modules 旧件（重载径新模块不占 sys.modules 位·旧双件先装载前提·0 强改）
    ＝题面「预置件 0 自引用／0 互 import＝实证」注释口径对表钉定（kimi/deepseek N4 回单复现径沿）。"""
    old = _state7(r7)
    cp = tmp_path / "self_imp"
    os.makedirs(cp)
    src_dir = os.path.join(conftest.CAND, os.pardir, "prestrc150")   # [队496 入包适配] 同一目录（候选域形＝上溯 2 级至项目根→repos/…；包布局＝mvpv1/ 上溯 1 级＝包根）·0 依赖夹具名（_bad_prestrc 助手无 sk 参）
    shutil.copy(os.path.join(src_dir, "es_cell.py"), os.path.join(cp, "es_cell.py"))
    open(os.path.join(cp, "cell_alpha.py"), "w", encoding="utf-8").write(
        "import cell_alpha as self_ref\n"
        "CellRegistry = self_ref.CellRegistry\n"
        "CreditLedger = self_ref.CreditLedger\n")
    r7.RunContext(prestrc=str(cp))                  # 必需属性 re-export＝校验过·重装成功
    assert getattr(r7.ca, "self_ref", None) is old[0]   # self_ref＝sys.modules 旧件（exec_module 期不占位语义）
    assert os.path.samefile(r7.ca.__file__, os.path.join(str(cp), "cell_alpha.py"))


def test_r542_prestrc_mutual_import_binds_prior(sk, r7, tmp_path):
    """[N4] 互 import（新 cell_alpha↔新 es_cell 互指）＝exec_module 期各绑 sys.modules 旧件·0 死锁 0 失败（旧双件先装载前提·0 强改）。"""
    old = _state7(r7)
    cp = tmp_path / "mutual_imp"
    os.makedirs(cp)
    open(os.path.join(cp, "cell_alpha.py"), "w", encoding="utf-8").write(
        "import es_cell as esc_ref\n"
        "import cell_alpha as _old_ca\n"
        "CellRegistry = _old_ca.CellRegistry\n"
        "CreditLedger = _old_ca.CreditLedger\n")
    open(os.path.join(cp, "es_cell.py"), "w", encoding="utf-8").write(
        "import cell_alpha as ca_ref\n"
        "import es_cell as _old_es\n"
        "es_cell_null = _old_es.es_cell_null\n"
        "run_all = _old_es.run_all\n")
    r7.RunContext(prestrc=str(cp))
    assert getattr(r7.ca, "esc_ref", None) is old[1]    # 新 cell_alpha 执行期 import es_cell＝旧 esc
    assert getattr(r7.esc, "ca_ref", None) is old[0]    # 新 es_cell 执行期 import cell_alpha＝旧 ca


def test_r542_vocab_gate_vout_none_unchecked_explicit(r7):
    """[N5] V_out=None（无 get_output_embeddings stub）＝ids_out_of_range 登记显式「未检查」态（None＋status 键·0＝未核数非
    「检查且无越界」误读·回单复现径沿）；V_out 可得＝「已检查」＋计数·越界拦截判据面 0 改。"""
    g = r7.RunContext._vocab_gate(_TokV(97), object(), torch.tensor([[1, 96]]), [torch.tensor([[0]])])
    assert g["v_out"] is None and g["ids_out_of_range"] is None
    assert g["ids_out_of_range_status"].startswith("未检查")
    g2 = r7.RunContext._vocab_gate(_TokV(50, vocab={"a": 1}), _MdlV(97), torch.tensor([[1, 2]]), [torch.tensor([[49]])])
    assert g2["ids_out_of_range"] == 0 and g2["ids_out_of_range_status"] == "已检查"
