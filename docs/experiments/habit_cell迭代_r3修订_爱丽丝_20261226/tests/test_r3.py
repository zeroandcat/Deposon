# -*- coding: utf-8 -*-
"""队490 r3 修订轮 CPU 测试套（pytest·纯本地 CPU·stub tiny LM·非读数面）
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
def _holder(r3, n_out=12, n_in=6):
    """独立 tiny 模型（层名对位 model.layers.0.mlp.down_proj）→ r3.FoldedHolder 实例。"""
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
    return m, r3.FoldedHolder(m, {"cell_structure": {"membrane_keys_whitelist": []}}, None, {})


def test_holder_lt8_rows_fail(sk, r3):
    with pytest.raises(RuntimeError, match="<8 行"):
        _holder(r3, n_out=7)


def test_holder_register_trainable_and_buffers(sk, r3):
    _, h = _holder(r3)
    h.register_cell(1, 0, 3)
    h.register_cell(2, 4, 7)
    h.register_cell(3, None, None, empty=True)
    assert len(h.trainable()) == 4
    assert sorted(h.cells) == [1, 2, 3] and h.cells[3]["step"] is None and h.cells[3]["empty"]
    assert {k for k, _ in h.model.named_buffers()} == {
        "habit_cell_carrier_1", "habit_cell_step_1", "habit_cell_carrier_2", "habit_cell_step_2", "habit_cell_carrier_3"}


def test_holder_dup_buffer_fail(sk, r3):
    _, h = _holder(r3)
    h.register_cell(1, 0, 3)
    with pytest.raises(RuntimeError, match="已在"):
        h.register_cell(1, 0, 3)


def test_holder_fold_unfold_forward_bitwise(sk, r3):
    _, h = _holder(r3)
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


def test_holder_ledger_without_hooks_fail(sk, r3):
    _, h = _holder(r3)
    h.register_cell(1, 0, 3)
    with pytest.raises(RuntimeError, match="遥测缺位"):
        h.ledger_rows_for_step(1)


def test_holder_ledger_rows_counts(sk, r3):
    _, h = _holder(r3)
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
def test_fail_loud(sk, r3, tmp_path, tag, fault, key):
    conftest.sk_module = sk
    sk.prep(r3, str(tmp_path))
    undo = None
    if tag == "g1-wgrad-none":
        undo = _wgrad_patch()
    elif tag == "bufs-not-4":
        orig = r3.FoldedHolder.trainable
        r3.FoldedHolder.trainable = lambda self: orig(self)[:-1]
        undo = ("trainable", orig)
    else:
        fault(r3, str(tmp_path))
    try:
        with pytest.raises(RuntimeError, match=key):
            quiet(r3.main)
    finally:
        sk.LMStub.nan_after_seq = None
        if isinstance(undo, tuple):
            setattr(r3.FoldedHolder, undo[0], undo[1])
        elif undo is not None:
            torch.Tensor.backward = undo


def test_prereg_missing_fail_loud_message(sk, r3, tmp_path):
    """r3 缺位核前移＝fail-loud 文案可达（r2＝FileNotFoundError·文案分支不可达）。"""
    sk.prep(r3, str(tmp_path))
    r3.PREREG_PATH = str(tmp_path / "nope.json")
    with pytest.raises(RuntimeError, match="预注册件缺位"):
        quiet(r3.main)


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


def test_j1_success_state_restored(sk, r3, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r3, tmp_path)
    s0 = _state(ctx)
    quiet(probes.j1)
    assert _state(ctx) == s0 and "J_CELL_1" in ctx.rec


def test_j1_unfolded_initial_fail_loud(sk, r3, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r3, tmp_path)
    ctx.holder.folded = False
    with pytest.raises(RuntimeError, match="段序前置态"):
        quiet(probes.j1)


def test_j1_exception_restores_state(sk, r3, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r3, tmp_path)
    s0 = _state(ctx)
    orig = r3.RunContext.cur_logits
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


def test_j1_carrier3_restored(sk, r3, tmp_path):
    ctx, _, probes, _ = _to_g2(sk, r3, tmp_path)
    with torch.no_grad():
        ctx.model.get_buffer("habit_cell_carrier_3").fill_(0.5)
    quiet(probes.j1)
    assert float(ctx.model.get_buffer("habit_cell_carrier_3").abs().sum()) > 0     # 原值恢复（r2＝无条件清零）


@pytest.mark.parametrize("nm", ["g3", "es_cell", "finish", "g4", "j1"])
def test_stage_order_fail_loud(sk, r3, tmp_path, nm):
    sk.prep(r3, str(tmp_path))
    ctx = r3.RunContext()
    quiet(ctx.setup)
    arms, probes, audit = r3.GridArms(ctx), r3.ContrastProbes(ctx), r3.AuditStage(ctx)
    fn = {"g3": arms.g3, "es_cell": audit.es_cell, "finish": audit.finish, "g4": audit.g4, "j1": probes.j1}[nm]
    with pytest.raises(RuntimeError, match="段序前置"):
        quiet(fn)


def test_rec_not_aliased(sk, r3, tmp_path):
    ctx, _, _, _ = _to_g2(sk, r3, tmp_path)
    assert ctx.rec["G2"] is not ctx.g2


# ---------------- 路径与输出隔离（kimi 16/37/39/42・deepseek 10/36/37/40） ----------------
def test_default_out_isolated_per_run(sk, r3, tmp_path):
    sk.prep(r3, str(tmp_path), set_out=False)
    r3.OUT = r3.PT_DIR = r3.A55_LATEST = r3.A55_BEST = None
    r3._RESOLVED_DIRS = set()
    outs = [quiet(r3.main) or r3.OUT for _ in range(2)]
    assert outs[0] != outs[1]
    for o in outs:
        assert o.startswith(os.environ["MVP152_WORKDIR"])
        assert sum(1 for x in open(os.path.join(o, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip()) == 13


def test_explicit_out_not_isolated(sk, r3, tmp_path):
    sk.prep(r3, str(tmp_path))
    quiet(r3.main)
    with pytest.raises(RuntimeError):          # 同 OUT 复用＝registry append-only 判死（显式＝0 隔离如实列）
        quiet(r3.main)


def test_runcontext_injection(sk, r3, tmp_path):
    sk.prep(r3, str(tmp_path))
    o = str(tmp_path / "inj_out")
    ctx = r3.RunContext(out=o)
    assert r3.OUT == o and ctx.run_id.startswith("run_")


def test_meminfo_key_logged_on_linux(sk, r3, tmp_path):
    sk.prep(r3, str(tmp_path))
    quiet(r3.main)
    lines = open(os.path.join(r3.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8").read()
    key = [json.loads(x) for x in lines.splitlines() if '"cpu_load_preflight"' in x][0]
    assert key["meminfo_source"] == ("/proc/meminfo" if os.path.isfile("/proc/meminfo") else "skipped(no-procfs)")


def test_runner_meta_is_filename(sk, r3, tmp_path):
    sk.prep(r3, str(tmp_path))
    quiet(r3.main)
    assert json.load(open(os.path.join(r3.OUT, "run_summary.json"), encoding="utf-8"))["runnable_meta"]["runner"] == "mvp152_r3.py"


def test_package_layout_resolution(sk, tmp_path):
    pkg = tmp_path / "pkg"
    os.makedirs(pkg / "mvpv1")
    shutil.copytree(os.path.join(sk.PKG, "prestrc150"), pkg / "prestrc150")
    shutil.copy(os.path.join(conftest.CAND, "mvp152_r3.py"), pkg / "mvpv1" / "mvp152_r3.py")
    shutil.copy(os.path.join(sk.PKG, "mvpv1", "PR_CELL_1_prereg_m152.json"), pkg / "mvpv1" / "PR_CELL_1_prereg_m152.json")
    base = sk.write_base(str(tmp_path / "mbase"))
    k, kp = os.environ.get("MVP152_BASE_DIR"), os.environ.pop("MVP152_PRESTRC", None)   # 0 MVP152_PRESTRC/PREREG 覆写
    os.environ["MVP152_BASE_DIR"] = base
    try:
        spec = importlib.util.spec_from_file_location("mvp152_r3_pkgt", str(pkg / "mvpv1" / "mvp152_r3.py"))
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
