# -*- coding: utf-8 -*-
"""队494 r4 修订轮 CPU 测试套（pytest·纯本地 CPU·stub tiny LM·非读数面）

[队494·自 test_r3.py 派生] 上段＝r3 沿用例（例名 0 改·词面 r3→r4＝件名/夹具名/断言字面随 r4 候选件·r3 沿革注字串不改义）；
末段＝队494 新增：N1 账面来源（训练图成对快照）＋未修 4 位负例（ES 硬判死/翻转・CELL-NULL killed・best_arm 两臂・写盘失败·首败即停）。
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
def _holder(r4, n_out=12, n_in=6):
    """独立 tiny 模型（层名对位 model.layers.0.mlp.down_proj）→ r4.FoldedHolder 实例。"""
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
    return m, r4.FoldedHolder(m, {"cell_structure": {"membrane_keys_whitelist": []}}, None, {})


def test_holder_lt8_rows_fail(sk, r4):
    with pytest.raises(RuntimeError, match="<8 行"):
        _holder(r4, n_out=7)


def test_holder_register_trainable_and_buffers(sk, r4):
    _, h = _holder(r4)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    h.register_cell(3, None, None, empty=True)
    assert len(h.trainable()) == 4
    assert sorted(h.cells) == [1, 2, 3] and h.cells[3]["step"] is None and h.cells[3]["empty"]
    assert {k for k, _ in h.model.named_buffers()} == {
        "habit_cell_carrier_1", "habit_cell_step_1", "habit_cell_carrier_2", "habit_cell_step_2", "habit_cell_carrier_3"}


def test_holder_dup_buffer_fail(sk, r4):
    _, h = _holder(r4)
    h.register_cell(1, 0, 3)
    with pytest.raises(RuntimeError, match="已在"):
        h.register_cell(1, 0, 3)


def test_holder_fold_unfold_forward_bitwise(sk, r4):
    _, h = _holder(r4)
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


def test_holder_ledger_without_hooks_fail(sk, r4):
    _, h = _holder(r4)
    h.register_cell(1, 0, 3)
    with pytest.raises(RuntimeError, match="遥测缺位"):
        h.ledger_rows_for_step(1)


def test_holder_ledger_rows_counts(sk, r4):
    _, h = _holder(r4)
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
def test_fail_loud(sk, r4, tmp_path, tag, fault, key):
    conftest.sk_module = sk
    sk.prep(r4, str(tmp_path))
    undo = None
    if tag == "g1-wgrad-none":
        undo = _wgrad_patch()
    elif tag == "bufs-not-4":
        orig = r4.FoldedHolder.trainable
        r4.FoldedHolder.trainable = lambda self: orig(self)[:-1]
        undo = ("trainable", orig)
    else:
        fault(r4, str(tmp_path))
    try:
        with pytest.raises(RuntimeError, match=key):
            quiet(r4.main)
    finally:
        sk.LMStub.nan_after_seq = None
        if isinstance(undo, tuple):
            setattr(r4.FoldedHolder, undo[0], undo[1])
        elif undo is not None:
            torch.Tensor.backward = undo


def test_prereg_missing_fail_loud_message(sk, r4, tmp_path):
    """r3 缺位核前移＝fail-loud 文案可达（r2＝FileNotFoundError·文案分支不可达）。"""
    sk.prep(r4, str(tmp_path))
    r4.PREREG_PATH = str(tmp_path / "nope.json")
    with pytest.raises(RuntimeError, match="预注册件缺位"):
        quiet(r4.main)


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


def test_j1_success_state_restored(sk, r4, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r4, tmp_path)
    s0 = _state(ctx)
    quiet(probes.j1)
    assert _state(ctx) == s0 and "J_CELL_1" in ctx.rec


def test_j1_unfolded_initial_fail_loud(sk, r4, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r4, tmp_path)
    ctx.holder.folded = False
    with pytest.raises(RuntimeError, match="段序前置态"):
        quiet(probes.j1)


def test_j1_exception_restores_state(sk, r4, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r4, tmp_path)
    s0 = _state(ctx)
    orig = r4.RunContext.cur_logits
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


def test_j1_carrier3_restored(sk, r4, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r4, tmp_path)
    with torch.no_grad():
        ctx.model.get_buffer("habit_cell_carrier_3").fill_(0.5)
    quiet(probes.j1)
    assert float(ctx.model.get_buffer("habit_cell_carrier_3").abs().sum()) > 0     # 原值恢复（r2＝无条件清零）


@pytest.mark.parametrize("nm", ["g3", "es_cell", "finish", "g4", "j1"])
def test_stage_order_fail_loud(sk, r4, tmp_path, nm):
    sk.prep(r4, str(tmp_path))
    ctx = r4.RunContext()
    quiet(ctx.setup)
    arms, probes, audit = r4.GridArms(ctx), r4.ContrastProbes(ctx), r4.AuditStage(ctx)
    fn = {"g3": arms.g3, "es_cell": audit.es_cell, "finish": audit.finish, "g4": audit.g4, "j1": probes.j1}[nm]
    with pytest.raises(RuntimeError, match="段序前置"):
        quiet(fn)


def test_rec_not_aliased(sk, r4, tmp_path):
    ctx, _, _, _ = _to_g2(sk, r4, tmp_path)
    assert ctx.rec["G2"] is not ctx.g2


# ---------------- 路径与输出隔离（kimi 16/37/39/42・deepseek 10/36/37/40） ----------------
def test_default_out_isolated_per_run(sk, r4, tmp_path):
    sk.prep(r4, str(tmp_path), set_out=False)
    r4.OUT = r4.PT_DIR = r4.A55_LATEST = r4.A55_BEST = None
    r4._RESOLVED_DIRS = set()
    outs = [quiet(r4.main) or r4.OUT for _ in range(2)]
    assert outs[0] != outs[1]
    for o in outs:
        assert o.startswith(os.environ["MVP152_WORKDIR"])
        assert sum(1 for x in open(os.path.join(o, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip()) == 13


def test_explicit_out_not_isolated(sk, r4, tmp_path):
    sk.prep(r4, str(tmp_path))
    quiet(r4.main)
    with pytest.raises(RuntimeError):          # 同 OUT 复用＝registry append-only 判死（显式＝0 隔离如实列）
        quiet(r4.main)


def test_runcontext_injection(sk, r4, tmp_path):
    sk.prep(r4, str(tmp_path))
    o = str(tmp_path / "inj_out")
    ctx = r4.RunContext(out=o)
    assert r4.OUT == o and ctx.run_id.startswith("run_")


def test_meminfo_key_logged_on_linux(sk, r4, tmp_path):
    sk.prep(r4, str(tmp_path))
    quiet(r4.main)
    lines = open(os.path.join(r4.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    key = [json.loads(x) for x in lines.splitlines() if '"cpu_load_preflight"' in x][0]
    assert key["meminfo_source"] == ("/proc/meminfo" if os.path.isfile("/proc/meminfo") else "skipped(no-procfs)")


def test_runner_meta_is_filename(sk, r4, tmp_path):
    sk.prep(r4, str(tmp_path))
    quiet(r4.main)
    assert (json.load(open(os.path.join(r4.OUT, "run_summary.json"), encoding="utf-8"))["runnable_meta"]["runner"] == "mvp152_r4.py"
            and json.load(open(os.path.join(r4.OUT, "run_summary.json"), encoding="utf-8"))["runnable_meta"]["candidate_round"] == "r4")


def test_package_layout_resolution(sk, tmp_path):
    pkg = tmp_path / "pkg"
    os.makedirs(pkg / "mvpv1")
    shutil.copytree(os.path.join(sk.PKG, "prestrc150"), pkg / "prestrc150")
    shutil.copy(os.path.join(conftest.CAND, "mvp152_r4.py"), pkg / "mvpv1" / "mvp152_r4.py")
    shutil.copy(os.path.join(sk.PKG, "mvpv1", "PR_CELL_1_prereg_m152.json"), pkg / "mvpv1" / "PR_CELL_1_prereg_m152.json")
    base = sk.write_base(str(tmp_path / "mbase"))
    k, kp = os.environ.get("MVP152_BASE_DIR"), os.environ.pop("MVP152_PRESTRC", None)   # 0 MVP152_PRESTRC/PREREG 覆写
    os.environ["MVP152_BASE_DIR"] = base
    try:
        spec = importlib.util.spec_from_file_location("mvp152_r4_pkgt", str(pkg / "mvpv1" / "mvp152_r4.py"))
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
R3_FILE = os.path.join(os.path.dirname(conftest.CAND), "habit_cell迭代_r3修订_爱丽丝_20261226", "mvp152_r3.py")   # 只读取用（缺陷直证）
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
def test_n1_s3_ledger_train_sourced(sk, r4, tmp_path, tag, eq_len, tlen, elen):
    """N1 修后两长度情景：train_len≠eval0_len 不崩∧账面 y 逐位＝训练前向 y（≠eval 前向 y）。"""
    out, rec = _run_g3(sk, r4, tmp_path, "n1_" + tag, prereg=_g3_prereg(sk) if eq_len else None)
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
    contrib, inter = _step4(r4)
    assert len(contrib) == 8 and len(inter) == 12
    gy0, yy = le[0]["gy"][0].float(), le[0]["y"][0].float()
    flows = [float((gy0[..., i] * yy[..., i]).sum()) for i in range(8)]
    assert [r["amount"] for r in sorted(contrib, key=lambda r: r["node"])] == flows   # 账面行＝训练 y×训练 gy 独立重算复现


def test_n1_r3_defect_direct_evidence(sk, tmp_path):
    """r3（只读取用）同景直证：等长景账面 y＝eval 前向 y（语义混入）・不等长景形状失配崩。"""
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


def test_n1_holder_eval_forward_zero_touch(sk, r4):
    """holder 级：训练前向后未反传＝未成对 fail-loud・成对后 eval 前向 0 触快照・_last_y 语义沿 r3。"""
    _, h = _holder(r4)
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


def test_n1_g2_ledger_steps_bitwise_r3_r4(sk, r4, tmp_path):
    """g2 步序账面行（step 1–3）：r3↔r4 账面行数与 flow 逐位同（r4 取用面改动 0 波及 g2）。"""
    r3 = sk.load_mod("mvp152_r3_g2", R3_FILE)
    res = {}
    for tag, m in (("r3", r3), ("r4", r4)):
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


def _hard_kill_exit_shape(r4):
    """ES 硬判死出口件形制＝finish 未达：run_summary/a55/pt 0 落盘・账本在档・progress 无 A55_done。"""
    assert not os.path.isfile(os.path.join(r4.OUT, "run_summary.json"))
    assert not os.path.exists(r4.A55_LATEST) and not os.path.exists(r4.A55_BEST)
    assert os.path.isdir(r4.PT_DIR) and os.listdir(r4.PT_DIR) == []      # setup 建空目录・pt 0 落盘
    prog = open(os.path.join(r4.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    assert "A55_done" not in prog and "G3_done" in prog
    for c in (1, 2):
        assert os.path.isfile(os.path.join(r4.OUT, "ledgers", f"credit_ledger_C{c}.jsonl"))


def test_es_hard_kill_real_trigger(sk, r4, tmp_path):
    """WALL_DISK 硬判死＝真触发（prereg disk_cap_mb=0）・stub esc 0 触・KILLED_FROZEN fail-loud 首败即停。"""
    pr = dict(sk.PREREG, frozen_values=dict(sk.PREREG["frozen_values"], disk_cap_mb=0))
    sk.prep(r4, str(tmp_path), prereg=pr)
    box, undo = _capture_ctx(r4)
    try:
        with pytest.raises(RuntimeError, match="ES-CELL 完整性族判死（KILLED_FROZEN）"):
            quiet(r4.main)
    finally:
        undo()
    bad = box["ctx"].rec["ES_CELL"]["bad"]
    assert [r["es"] for r in bad] == ["WALL_DISK"] and bad[0]["disk_cap"] == 0 and bad[0]["disk_b"] > 0
    assert box["ctx"].rec["ES_CELL"]["all_ok"] is False
    _hard_kill_exit_shape(r4)


@pytest.mark.parametrize("es,hard", [("KEYMIX", True), ("CELL-NULL", False)])
def test_es_flip_by_stub_run_all(sk, r4, tmp_path, es, hard):
    """ES 翻转（stub esc.run_all：一行 ok True→False）：非 CELL-NULL＝硬判死・CELL-NULL＝killed 候选记链跑完。"""
    sk.prep(r4, str(tmp_path))
    orig = r4.esc.run_all

    def run_all(ctx):
        rep = orig(ctx)
        row = next(r for r in rep["rows"] if r["es"] == es)
        assert row["ok"] is True                    # 翻转前＝成功轨迹该行 ok
        row["ok"] = False
        rep["bad"] = [r for r in rep["rows"] if not r["ok"]]
        rep["all_ok"] = not rep["bad"]
        return rep
    r4.esc.run_all = run_all
    box, undo = _capture_ctx(r4)
    try:
        if hard:
            with pytest.raises(RuntimeError, match="KILLED_FROZEN"):
                quiet(r4.main)
            _hard_kill_exit_shape(r4)
            assert [r["es"] for r in box["ctx"].rec["ES_CELL"]["bad"]] == [es]
        else:
            fin = _final(_stdout(r4.main))
            assert fin["ok"] is True and fin["cellnull_killed"] is True and fin["es_all_ok"] is False
            assert box["ctx"].cellnull_killed is True
            assert [r["es"] for r in box["ctx"].rec["ES_CELL"]["bad"]] == ["CELL-NULL"]
            prog = open(os.path.join(r4.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
            assert "CELL_NULL_KILLED_FROZEN_CANDIDATE" in prog
            files, dirs, lines = sk.tree(str(tmp_path))
            assert len(files) == 12 and lines["out/logs/m152_progress.jsonl"] == 14
    finally:
        r4.esc.run_all = orig
        undo()


def test_cellnull_killed_real_trigger_and_bound_jq_none(sk, r4, tmp_path):
    """CELL-NULL killed＝真触发（S2 no_fire×3→bound_change/jq=None→槽 0/0.0 落噪声带）・读数链完整跑完。"""
    out, rec = _run_g3(sk, r4, tmp_path, "cn_real", prereg=_g3_prereg(sk))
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
def test_best_arm_both_arms(sk, r4, tmp_path, ce, arm, keys):
    """best_arm 两臂（g1 eval0_ce_end 注入定值）＝出口件形制（best_obj 键面/rec/stdout/judge_basis）。"""
    sk.prep(r4, str(tmp_path))
    og1 = r4.GridArms.g1

    def g1(self):
        og1(self)
        self.ctx.g1["eval0_ce_end"] = ce
    r4.GridArms.g1 = g1
    try:
        fin = _final(_stdout(r4.main))
    finally:
        r4.GridArms.g1 = og1
    assert fin["best_arm"] == arm and fin["g1_ce"] == ce
    best = torch.load(os.path.join(r4.A55_BEST, "m152_best_effect.pt"), weights_only=False)
    assert set(best) == keys and best["arm"] == arm
    assert f"G1={ce:.6f}" in best["judge_basis"] and f"G2={fin['g2_ce']:.6f}" in best["judge_basis"]
    rec = json.load(open(os.path.join(r4.OUT, "run_summary.json"), encoding="utf-8"))
    assert rec["A55"]["best"]["arm"] == arm and rec["A55"]["best"]["path"] == "WORK/a55_best_pt/m152_best_effect.pt"
    assert os.path.isfile(os.path.join(r4.PT_DIR, "m152_g2_end_buffers.pt")) and os.path.isfile(os.path.join(r4.PT_DIR, "m152_g3_end_buffers.pt"))


@pytest.mark.parametrize("where", ["torch.save@A55_latest", "IoKit.dump@run_summary", "JsonlWriter.write@setup"])
def test_disk_write_failure_first_stop(sk, r4, tmp_path, where):
    """写盘失败注入（OSError）＝异常原样外抛 0 吞 0 重试・首败即停（调用数＝1）・出口件形制。"""
    sk.prep(r4, str(tmp_path))
    calls = {"n": 0}

    def boom(*a, **k):
        calls["n"] += 1
        raise OSError("injected-disk-full")
    if where.startswith("torch.save"):
        o = torch.save
        torch.save = boom
    elif where.startswith("IoKit.dump"):
        o = r4.IoKit.dump
        r4.IoKit.dump = staticmethod(boom)
    else:
        o = r4.JsonlWriter.write
        r4.JsonlWriter.write = boom
    try:
        with pytest.raises(OSError, match="injected-disk-full"):
            quiet(r4.main)
    finally:
        if where.startswith("torch.save"):
            torch.save = o
        elif where.startswith("IoKit.dump"):
            r4.IoKit.dump = staticmethod(o)
        else:
            r4.JsonlWriter.write = o
    assert calls["n"] == 1
    assert not os.path.isfile(os.path.join(r4.OUT, "run_summary.json"))
    if where.startswith("torch.save"):
        # 首个 torch.save＝g1 末 logits_G1end.pt（g2 起 0 达＝账本/后续 logits/pt 0 落盘）
        assert not os.path.exists(r4.A55_LATEST) and not os.path.exists(r4.A55_BEST) and os.listdir(r4.PT_DIR) == []
        prog = open(os.path.join(r4.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
        assert "holder_install" in prog and "G1_done" not in prog and "A55_done" not in prog
        assert os.listdir(os.path.join(r4.OUT, "logs")) == ["m152_progress.jsonl"] and os.listdir(os.path.join(r4.OUT, "ledgers")) == []
        assert os.listdir(os.path.join(r4.OUT, "registry")) == []
    elif where.startswith("IoKit.dump"):
        for p in ("a55_latest/m152_g3_end_buffers.pt", "a55_best/m152_best_effect.pt",
                  "pt_dir/m152_g2_end_buffers.pt", "pt_dir/m152_g3_end_buffers.pt"):
            assert os.path.isfile(os.path.join(tmp_path, p))
        assert "A55_done" in open(os.path.join(r4.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    else:
        files, dirs, lines = sk.tree(str(tmp_path))
        assert files == {"out/logs/m152_progress.jsonl"} and lines["out/logs/m152_progress.jsonl"] == 0
