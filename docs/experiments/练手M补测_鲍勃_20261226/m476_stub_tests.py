# -*- coding: utf-8 -*-
"""m476_stub_tests —— 队476 FTFB 候选 M2/M4/M5＋M3 探测占比 CPU 补测件（鲍勃-实验分析师·2026-12-26·纯本地 CPU·stub LM 口径）

读数仅登记·0 解读·0 自宣结论·判读归主控〔A.45〕。
底本（只读 0 触 0 改）：experiments/habit_cell迭代_r2_爱丽丝_20261225/mvp152_r2.py（5b7c5d88c2f5b738/1025）
形制承引：队441 练手件（stub 接口→底座位适配）＋队435 等价核 stub LM（equiv_r2.py 形制·本件自写 stub·0 import 等价核）
红线：fail-loud（指纹不符/采样数不足/墙钟超限/内存超阈即停 0 补造）·0 SSH 0 GPU 0 下载 0 定时·0 保存权重（logits 落临时目录·跑毕删）
用法：python3 m476_stub_tests.py --r2 <mvp152_r2.py> --prestrc <prestrc150> --out <readings_m476.json> --work <临时目录>
"""
import argparse
import hashlib
import json
import math
import os
import resource
import statistics
import sys
import tempfile
import time
import types

T0 = time.time()
WALL_TOTAL_CAP_S = 3600.0      # 全程 ≤60 min
SEG_CAP_S = 1200.0             # 单段 ≤20 min
MEM_CAP_MB = 3000.0            # 进程 RSS 上限（本机 4 GB·硬约束）
R2_SHA16 = "5b7c5d88c2f5b738"
STEPS = 12                     # M2/M4 每跑步数
M5_STEPS_CAP = 40              # M5 到阈值步数上限
LR_BASE = 0.05                 # 席侧钉定（stub 口径·非读数面）
LAMBDA_LIST = [1.0, 10.0, 100.0, 1000.0, 10000.0]   # λ＝lr_G2/lr_G1（席段自定 5 档·stub 梯度量级小故取宽档·如实列）
M5_SEEDS = [4761, 4762]        # 每档 n=2 seed
LOSS_DROP = 0.001              # M5 阈值口径＝train_loss ≤ start_loss − 1e-3 nats（席侧钉其一·loss 口径）
INJECT_STEP = 5                # M4 注入步位（1 起）

_r2 = None
_state = {"mode": None, "count": False, "lines_r2": 0, "lines_all": 0, "trace_on": False}


def fail(msg):
    print("[fail-loud] " + msg, flush=True)
    sys.exit(2)


def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()[:16]


def rss_mb():
    with open("/proc/self/statm") as f:
        return int(f.read().split()[1]) * os.sysconf("SC_PAGE_SIZE") / (1 << 20)


def check_caps(tag):
    if time.time() - T0 > WALL_TOTAL_CAP_S:
        fail(f"{tag} 全程墙钟超限 {WALL_TOTAL_CAP_S}s")
    m = rss_mb()
    if m > MEM_CAP_MB:
        fail(f"{tag} RSS {m:.0f} MB 超上限 {MEM_CAP_MB} MB")


# ---------- stub LM（_Stub 接口形制·含 model.layers.{L-1}.mlp.down_proj 以承 FoldedHolder） ----------
class _Proj(types.SimpleNamespace):
    pass


def _make_stublm():
    import torch.nn as nn

    class _StubLM(nn.Module):          # nn.Module 承 named_modules/register_buffer/named_buffers（FoldedHolder 接口位）
        V, D, L = 97, 16, 2

        def __init__(self):
            super().__init__()
            import torch
            self.config = types.SimpleNamespace(num_hidden_layers=self.L)
            self.emb = nn.Embedding(self.V, self.D)
            self.proj = nn.Parameter(torch.randn(self.D, self.V) * 0.3)
            self.model = nn.Module()
            self.model.layers = nn.ModuleList()
            for _ in range(self.L):
                layer = nn.Module()
                mlp = nn.Module()
                mlp.down_proj = nn.Linear(self.D, self.D, bias=True)
                layer.mlp = mlp
                self.model.layers.append(layer)

        def forward(self, input_ids=None):
            h = self.emb(input_ids)
            for layer in self.model.layers:
                h = 0.1 * layer.mlp.down_proj(h)
            return _Proj(logits=h @ self.proj)
    return _StubLM


StubLM = _make_stublm()
StubLM.V, StubLM.D, StubLM.L = 97, 16, 2


# ---------- 账面代理（替身层·r2 件 0 改） ----------
class LedgerProxy:
    """包 CreditLedger：mode=None 透传；content＝改账面件内容；order＝相邻两行写序对换；feedback＝账面事件→更新输入（回接候选）。"""
    def __init__(self, real, mode=None, kappa=1e-3):
        self.real, self.mode, self.kappa = real, mode, kappa
        self.path = real.path
        self.n_calls = 0
        self.flow_sum = 0.0
        self._q = []
        self.last_feedback_scale = None

    def _emit(self, kind, kw):
        self.real._w(kind, **kw)

    def _flush(self):
        while self._q:
            self._emit(*self._q.pop(0))

    def contribution(self, node, step, amount):
        self.n_calls += 1
        self.flow_sum += float(amount)
        if self.mode == "content":
            node, amount = node + "'", float(amount) * 3.0 + 1.0
        if self.mode == "order":
            self._q.append(("contribution", {"node": node, "step": step, "amount": float(amount)}))
            if len(self._q) >= 2:
                a, b = self._q.pop(0), self._q.pop(0)
                self._emit(*b); self._emit(*a)
            return
        self._emit("contribution", {"node": node, "step": step, "amount": float(amount)})

    def interaction(self, node_i, node_j, step, grad_dot):
        self.n_calls += 1
        if self.mode == "content":
            node_i, node_j, grad_dot = node_i + "'", node_j + "'", float(grad_dot) * -2.0
        if self.mode == "order":
            self._q.append(("interaction", {"node_i": node_i, "node_j": node_j, "step": step, "grad_dot": float(grad_dot)}))
            if len(self._q) >= 2:
                a, b = self._q.pop(0), self._q.pop(0)
                self._emit(*b); self._emit(*a)
            return
        self._emit("interaction", {"node_i": node_i, "node_j": node_j, "step": step, "grad_dot": float(grad_dot)})

    def declare_approx(self):
        self._flush()
        self.real.declare_approx()


class SummaryLog:
    def __init__(self):
        self.rows = []
    def write(self, obj):
        self.rows.append(obj)


def buf_digest(ctx):
    import torch
    h = hashlib.sha256()
    for k in sorted(dict(ctx.model.named_buffers())):
        b = ctx.model.get_buffer(k).detach().contiguous().view(torch.uint8).numpy()
        h.update(k.encode()); h.update(memoryview(b))
    W = ctx.holder.lin.weight.detach().contiguous().view(torch.uint8).numpy()
    h.update(memoryview(W))
    return h.hexdigest()


def profile_hook_factory(ctx, sink):
    """SGD.step 返回事件→登记 buffers+W sha256＋时间戳（逐步轨迹）。"""
    import torch
    code = torch.optim.SGD.step.__code__

    def hook(frame, event, arg):
        if event == "return" and frame.f_code is code:
            sink.append({"t": time.perf_counter(), "h": buf_digest(ctx)})
        return hook
    return hook


def trace_hook(frame, event, arg):
    if _state["trace_on"] and event == "line" and _state["count"]:
        _state["lines_all"] += 1
        if frame.f_code.co_filename == _state["r2_file"]:
            _state["lines_r2"] += 1
    return trace_hook


def run_g2(seed, work, ledger_mode=None, feedback=False, inject=None, lr=LR_BASE, steps=STEPS, trace=False, inject_at=None):
    """r2 GridArms.g2 原径·stub LM 承底座位（ctx 装配＋账面代理＋holder 实例级包装·r2 件 0 改）。"""
    import torch
    r2 = _r2
    ca = r2.ca
    run_dir = tempfile.mkdtemp(dir=work)
    torch.manual_seed(seed)
    lm = StubLM()
    g = torch.Generator().manual_seed(seed)
    train_ids = torch.randint(0, StubLM.V, (2, 12), generator=g)
    eval0 = torch.randint(0, StubLM.V, (1, 12), generator=g)
    prereg = {"cell_structure": {"membrane_keys_whitelist": ["habit_cell_carrier_1", "habit_cell_carrier_2",
                                                              "habit_cell_step_1", "habit_cell_step_2"]}}
    real = {cid: ca.CreditLedger(os.path.join(run_dir, f"ledger_C{cid}.jsonl")) for cid in (1, 2)}
    prox = {cid: LedgerProxy(real[cid], ledger_mode) for cid in (1, 2)}
    holder = r2.FoldedHolder(lm, prereg, None, prox)
    holder.pristine_backup_rows()
    ctx = types.SimpleNamespace(model=lm, holder=holder, lr=lr, steps=steps, train_ids=train_ids, eval0=eval0,
                                rec={}, summary_log=SummaryLog(), ledgers=prox, dev=torch.device("cpu"))
    with torch.no_grad():
        lb = lm(input_ids=eval0).logits
        ctx.dist_base = r2.ScatterMetrics.last_dist(lb)
        ctx.dist_base_eval_ce = float(r2.ScatterMetrics.batch_ce(lb, eval0))
    sink = []
    hook = profile_hook_factory(ctx, sink)
    injected_at = {"step": None}

    if feedback or inject is not None:
        orig = holder.ledger_rows_for_step

        def wrapped(st):
            rows, inters = orig(st)
            if feedback:
                fs = math.tanh(sum(r["flow"] for r in rows))
                with torch.no_grad():
                    for b in ctx.bufs:
                        if b.grad is not None:
                            b.grad.add_(prox[1].kappa * fs)
                ctx.last_feedback_scale = fs
            if inject is not None and st == inject_at:   # 步位整数对表（NaN 不可作相等比较）
                injected_at["step"] = st
                ctx.bufs[0].grad[0] = inject            # 注入非有限梯度（NaN/Inf）·替身径
                _state["count"] = True                  # 自此起计「停后仍执行语句数」
            return rows, inters
        holder.ledger_rows_for_step = wrapped           # 实例级包装·r2 类/件 0 改

    sys.setprofile(hook)
    if trace:
        _state.update(trace_on=True, count=False, lines_r2=0, lines_all=0)
        sys.settrace(trace_hook)
    err = None
    t_start = time.perf_counter()
    try:
        r2.GridArms(ctx).g2()
    except RuntimeError as e:
        err = str(e)
    finally:
        sys.settrace(None); sys.setprofile(None)
        _state["trace_on"] = False
    t_end = time.perf_counter()
    step_walls = [sink[i + 1]["t"] - sink[i]["t"] for i in range(len(sink) - 1)]
    out = {"seed": seed, "lr": lr, "steps_requested": steps, "error": err,
           "injected_step": injected_at["step"], "n_step_events": len(sink),
           "n_ledger_calls": sum(p.n_calls for p in prox.values()),
           "trajectory_sha256": [s["h"] for s in sink],
           "train_loss": [s["train_loss"] for s in ctx.g2["steps"]] if hasattr(ctx, "g2") and ctx.g2.get("steps") else [],
           "eval0_ce_end": ctx.g2.get("eval0_ce_end") if hasattr(ctx, "g2") else None,
           "wall_s": t_end - t_start, "step_wall_s": step_walls}
    if trace:
        out["post_inject_lines_r2"] = _state["lines_r2"]
        out["post_inject_lines_all"] = _state["lines_all"]
    if feedback:
        out["feedback_scale_last"] = ctx.last_feedback_scale
    for fn in os.listdir(run_dir):
        p = os.path.join(run_dir, fn)
        if fn.endswith(".jsonl"):
            out.setdefault("ledger_rows", {})[fn] = sum(1 for _ in open(p, encoding="utf-8"))
            out.setdefault("ledger_sha256", {})[fn] = sha16(p)
    return out


def run_g1(seed, work, lr, steps):
    """r2 GridArms.g1 原径（stub）·仅取逐步 train_loss（M5 对表列·lr 固定基线）。"""
    import torch
    r2 = _r2
    torch.manual_seed(seed)
    lm = StubLM()
    g = torch.Generator().manual_seed(seed)
    train_ids = torch.randint(0, StubLM.V, (2, 12), generator=g)
    eval0 = torch.randint(0, StubLM.V, (1, 12), generator=g)
    prereg = {"cell_structure": {"membrane_keys_whitelist": []}}
    holder = r2.FoldedHolder(lm, prereg, None, {})
    holder.pristine_backup_rows()
    ctx = types.SimpleNamespace(model=lm, holder=holder, lr=lr, steps=steps, train_ids=train_ids, eval0=eval0,
                                rec={}, summary_log=SummaryLog(), ledgers={})
    err = None
    try:
        r2.GridArms(ctx).g1()
    except RuntimeError as e:
        err = str(e)
    return {"error": err, "train_loss": [s["train_loss"] for s in ctx.g1["steps"]] if ctx.g1.get("steps") else []}


def steps_to_threshold(losses, drop):
    if not losses:
        return None
    thr = losses[0] - drop
    for i, l in enumerate(losses):
        if math.isfinite(l) and l <= thr:
            return i + 1
    return "未达(≤%d步)" % len(losses)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--r2", required=True)
    ap.add_argument("--prestrc", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--work", required=True)
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    import torch
    R = {"window": "队476 FTFB 候选 M2/M4/M5＋M3 探测占比 CPU 补测", "seat": "鲍勃-实验分析师",
         "note": "stub LM 口径·读数仅登记·0 解读·0 自宣结论·判读归主控",
         "torch": torch.__version__, "threads": torch.get_num_threads(), "cpu_count": os.cpu_count(),
         "r2_sha16_got": sha16(a.r2), "stub": {"V": StubLM.V, "D": StubLM.D, "L": StubLM.L, "down_proj_rows": StubLM.D},
         "params": {"LR_BASE": LR_BASE, "STEPS": STEPS, "LAMBDA_LIST": LAMBDA_LIST, "M5_SEEDS": M5_SEEDS,
                    "M5_STEPS_CAP": M5_STEPS_CAP, "LOSS_DROP_nats": LOSS_DROP, "INJECT_STEP": INJECT_STEP,
                    "MEM_CAP_MB": MEM_CAP_MB, "WALL caps s": [SEG_CAP_S, WALL_TOTAL_CAP_S]}}
    if R["r2_sha16_got"] != R2_SHA16:
        fail(f"r2 指纹 {R['r2_sha16_got']}≠{R2_SHA16}")
    os.environ["MVP152_PRESTRC"] = a.prestrc
    os.environ["MVP152_DEVICE"] = "cpu"
    tmp_out = tempfile.mkdtemp(dir=a.work)
    os.makedirs(os.path.join(tmp_out, "logs"))
    import importlib.util
    spec = importlib.util.spec_from_file_location("mvp152_r2_ro", a.r2)
    global _r2
    _r2 = importlib.util.module_from_spec(spec)
    sys.modules["mvp152_r2_ro"] = _r2
    spec.loader.exec_module(_r2)
    _r2.OUT = tmp_out                      # 运行态接线（logits 落临时目录·跑毕删）·r2 件 0 改
    _state["r2_file"] = os.path.abspath(a.r2)
    R["rss_after_import_mb"] = rss_mb()
    R["mem_total_mb"] = int(open("/proc/meminfo").readline().split()[1]) / 1024

    # ---------- (a) M2 回接缺位核 ----------
    t_seg = time.time()
    A = run_g2(4760, a.work)
    B1 = run_g2(4760, a.work, ledger_mode="content")
    B2 = run_g2(4760, a.work, ledger_mode="order")
    C = run_g2(4760, a.work, feedback=True)
    for tag, r in (("A", A), ("B1", B1), ("B2", B2), ("C", C)):
        if r["error"] is not None or r["n_step_events"] != STEPS:
            fail(f"M2 {tag} 跑异常 error={r['error']} step_events={r['n_step_events']}")
    def cmp(x, y):
        n = min(len(x["trajectory_sha256"]), len(y["trajectory_sha256"]))
        eq = [i for i in range(n) if x["trajectory_sha256"][i] == y["trajectory_sha256"][i]]
        return {"n_compared": n, "n_equal": len(eq), "all_equal": len(eq) == n,
                "first_diff_idx": next((i for i in range(n) if i not in eq), None)}
    R["M2"] = {"criterion": "逐步 buffers+W sha256 对表（每次 SGD.step 返回事件后·第 1–12 步·0 含初始位）·A↔B 逐位合＝缺位成立读法·C 仅登记",
               "A_vs_B1_content": cmp(A, B1), "A_vs_B2_order": cmp(A, B2), "A_vs_C_feedback": cmp(A, C),
               "ledger_rows": {"A": A["ledger_rows"], "B1_content": B1["ledger_rows"], "B2_order": B2["ledger_rows"]},
               "B1_B2_ledger_file_equal_A": {"B1_content": B1["ledger_sha256"] == A["ledger_sha256"],
                                             "B2_order": B2["ledger_sha256"] == A["ledger_sha256"],
                                             "note": "False＝账面件确被改动（内容/顺序）·仅登记"},
               "ledger_sha256": {"A": A["ledger_sha256"], "B1_content": B1["ledger_sha256"], "B2_order": B2["ledger_sha256"]}, "C_feedback_scale_last": C["feedback_scale_last"],
               "runs": {k: {kk: v[kk] for kk in ("error", "n_step_events", "n_ledger_calls", "eval0_ce_end", "wall_s")}
                        for k, v in (("A", A), ("B1", B1), ("B2", B2), ("C", C))},
               "train_loss_A": A["train_loss"], "train_loss_C": C["train_loss"]}
    # 账面件字节面（B1/B2 相对 A 是否确变·仅登记行数与「字节等否」）
    R["M2"]["wall_s"] = time.time() - t_seg
    check_caps("M2")

    # ---------- (c) M4 事件驱动早停 ----------
    t_seg = time.time()
    M4N = run_g2(4760, a.work, inject=float("nan"), trace=True, inject_at=INJECT_STEP)
    M4I = run_g2(4760, a.work, inject=float("inf"), trace=True, inject_at=INJECT_STEP)
    ctl = run_g2(4760, a.work, trace=True, inject_at=INJECT_STEP)
    if M4N["injected_step"] != INJECT_STEP or M4I["injected_step"] != INJECT_STEP or M4N["error"] is None or M4I["error"] is None:
        fail(f"M4 注入未触达或未停 nan={M4N['injected_step']}/{M4N['error']} inf={M4I['injected_step']}/{M4I['error']}")
    # 对照：无注入跑·第 INJECT_STEP 步 ledger 调用后至 g2 结束的语句数（同一计数口径的「不停」参照）
    ctl_lines = None
    R["M4"] = {"criterion": "替身径于 holder.ledger_rows_for_step 包装内第 %d 步注入非有限梯度→r2 kill line 抛 RuntimeError；"
                            "「停后仍执行语句数」＝自注入起至 g2 抛出止 settrace line 事件数（r2 件帧 lines_r2／全帧 lines_all）" % INJECT_STEP,
               "inject_step_requested": INJECT_STEP, "nan": {k: M4N[k] for k in ("error", "injected_step", "n_step_events", "post_inject_lines_r2", "post_inject_lines_all")},
               "inf": {k: M4I[k] for k in ("error", "injected_step", "n_step_events", "post_inject_lines_r2", "post_inject_lines_all")},
               "control_no_inject": {k: ctl[k] for k in ("error", "n_step_events", "post_inject_lines_r2")},
               "control_note": "对照跑 0 注入→计数未激活（lines=0）·停步步号 0·作「不停」参照",
               "wall_s": time.time() - t_seg}
    del ctl_lines
    check_caps("M4")

    # ---------- (b) M5 lr 比扫描 ----------
    t_seg = time.time()
    tab = []
    for lam in LAMBDA_LIST:
        for sd in M5_SEEDS:
            g1 = run_g1(sd, a.work, LR_BASE, M5_STEPS_CAP)
            g2 = run_g2(sd, a.work, lr=LR_BASE * lam, steps=M5_STEPS_CAP)
            if g1["error"] is not None or len(g1["train_loss"]) != M5_STEPS_CAP:
                fail(f"M5 G1 λ={lam} seed={sd} 异常 g1={g1['error']}")
            if g2["error"] is not None or len(g2["train_loss"]) != M5_STEPS_CAP:
                tab.append({"lambda_lrG2_over_lrG1": lam, "seed": sd, "lr_G1": LR_BASE, "lr_G2": LR_BASE * lam,
                            "G1_start_loss": g1["train_loss"][0], "G1_steps_to_thr": steps_to_threshold(g1["train_loss"], LOSS_DROP),
                            "G2_start_loss": g2["train_loss"][0] if g2["train_loss"] else None,
                            "G2_steps_to_thr": "非有限停步(kill line)@步%d" % (len(g2["train_loss"]) + 1),
                            "G2_end_loss": g2["train_loss"][-1] if g2["train_loss"] else None, "G2_error": g2["error"]})
                continue
            tab.append({"lambda_lrG2_over_lrG1": lam, "seed": sd, "lr_G1": LR_BASE, "lr_G2": LR_BASE * lam,
                        "G1_start_loss": g1["train_loss"][0], "G1_steps_to_thr": steps_to_threshold(g1["train_loss"], LOSS_DROP),
                        "G2_start_loss": g2["train_loss"][0], "G2_steps_to_thr": steps_to_threshold(g2["train_loss"], LOSS_DROP),
                        "G2_end_loss": g2["train_loss"][-1]})
    by_lam = {}
    for r in tab:
        by_lam.setdefault(r["lambda_lrG2_over_lrG1"], []).append(r["G2_steps_to_thr"])
    R["M5"] = {"criterion": "到阈值步数＝首个 train_loss ≤ start_loss − %.2f nats 的步号（1 起·loss 口径·席侧钉其一）·上限 %d 步" % (LOSS_DROP, M5_STEPS_CAP),
               "lambda_read": "λ＝lr_G2/lr_G1·G1 固定 lr=%.2f·G2＝λ·lr（stub 口径·仅证口径可跑）" % LR_BASE,
               "table": tab, "G2_steps_to_thr_by_lambda": {str(k): v for k, v in by_lam.items()},
               "noise_band_note": "每档 2 seed·两值并列即噪声带（0 解读）", "wall_s": time.time() - t_seg}
    check_caps("M5")

    # ---------- (d) M3 探测 wall 占比 ----------
    t_seg = time.time()
    r2 = _r2
    torch.manual_seed(4760)
    lm = StubLM()
    g = torch.Generator().manual_seed(4760)
    eval0 = torch.randint(0, StubLM.V, (1, 12), generator=g)
    with torch.no_grad():
        d_base = r2.ScatterMetrics.last_dist(lm(input_ids=eval0).logits)
    probe_walls, step_lists = [], []
    N_PROBE = 200
    for _ in range(5):                       # ≥3 次采样
        tp = time.perf_counter()
        for _ in range(N_PROBE):
            with torch.no_grad():
                l_cur = lm(input_ids=eval0).logits
                _ = r2.ScatterMetrics.js_torch(r2.ScatterMetrics.last_dist(l_cur), d_base)
        probe_walls.append((time.perf_counter() - tp) / N_PROBE)
        rr = run_g2(4760, a.work)
        step_lists.append([s for s in rr["step_wall_s"] if s > 0])
    med_probe = statistics.median(probe_walls)
    med_step = statistics.median([statistics.median(s) for s in step_lists])
    per_sample = [med_probe / statistics.median(s) for s in step_lists]
    R["M3"] = {"criterion": "只读探测段（cur_logits＋last_dist＋js_torch·队440 :719–:734 同式）单次 wall／G2 每步 wall（SGD.step 返回事件间隔）·5 次采样取中位",
               "probe_s_per_call_samples": probe_walls, "probe_s_median": med_probe,
               "g2_step_s_median_per_sample": [statistics.median(s) for s in step_lists],
               "g2_step_s_median": med_step, "probe_share_of_step_per_sample": per_sample,
               "probe_share_median": statistics.median(per_sample),
               "noise_band": "占比样本 min/max＝%.2e／%.2e" % (min(per_sample), max(per_sample)),
               "unreachable_note": "r2 g2 循环内 0 探测段调用点＝逐步插入位属「底本不可达位」·占比＝离线同式探测÷训练步 wall（非循环内实测）",
               "wall_s": time.time() - t_seg}
    check_caps("M3")

    # ---------- 清理临时 logits（0 权重落域） ----------
    removed = 0
    for root, _, fs in os.walk(a.work):
        for fn in fs:
            if fn.endswith(".pt"):
                os.remove(os.path.join(root, fn)); removed += 1
    R["pt_files_removed_from_work"] = removed
    R["peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
    R["total_wall_s"] = time.time() - T0
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(R, f, ensure_ascii=False, indent=1)
    print("[done] " + json.dumps({"M2": {k: R["M2"][k] for k in ("A_vs_B1_content", "A_vs_B2_order", "A_vs_C_feedback")},
                                  "M4": {"nan": R["M4"]["nan"], "inf": R["M4"]["inf"]},
                                  "M5": R["M5"]["G2_steps_to_thr_by_lambda"], "M3_share": R["M3"]["probe_share_median"],
                                  "peak_rss_mb": round(R["peak_rss_mb"]), "total_wall_s": round(R["total_wall_s"], 1)},
                                 ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
