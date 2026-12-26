# -*- coding: utf-8 -*-
"""equiv_r2 —— 队435 行为等价核＋CPU tiny 计时（纯本地 CPU·0 机面 0 GPU 0 下载·候选态剖面）

pre ＝ 底本 repos/Deposon/habit-cell-deposon/mvpv1/run_mvp152_fix195.py（只读 import·main() 0 自动触）
post＝ mvp152_r2（本目录新件）·r1 对照列＝r1 件（只读 import）
判据＝逐位一致（repr 全等／torch.equal／JSON 规范串全等／文件字节全等）·0 容差 0 放宽·seed=435
三面：(A) 辅助层 r1 口径沿（29 例族同形）＋ kl 优化面（r2 js_torch vs 底本 逐位）
     (B) CPU tiny 计时（同机同进程·每项 ≥3 轮·交替·取中位）
     (C) main() 路径全链入核＝stub transformers＋tiny LM 令 main() 走完 10 段·pre/post 产物逐件对表
         不可逐位项（如实列·剔除口径）＝时间戳类 ts/ts_start/ts_end＋计时类 wall_s/load_s
用法：python3 equiv_r2.py → 写 equiv_report.json＋timing_table.tsv·任一不等 rc=3（fail-loud）
"""
import ast
import contextlib
import importlib.util
import io
import json
import os
import statistics
import sys
import tempfile
import time
import types

import torch
import torch.nn as nn

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, os.pardir, os.pardir))
PKG = os.path.join(ROOT, "repos", "Deposon", "habit-cell-deposon")
PRE_FILE = os.path.join(PKG, "mvpv1", "run_mvp152_fix195.py")
R1_FILE = os.path.join(ROOT, "experiments", "habit_cell迭代_r1_爱丽丝_20261225", "mvp152_helpers_r1.py")
POST_FILE = os.path.join(HERE, "mvp152_r2.py")
sys.path.insert(0, HERE)
os.environ["MVP152_PRESTRC"] = os.path.join(PKG, "prestrc150")
os.environ["MVP152_DEVICE"] = "cpu"
os.environ["MVP152_OUT"] = tempfile.mkdtemp(prefix="r2_import_out_")
os.environ["MVP152_PT_DIR"] = tempfile.mkdtemp(prefix="r2_import_pt_")
os.environ["MVP152_A55_LATEST"] = tempfile.mkdtemp(prefix="r2_import_a55l_")
os.environ["MVP152_A55_BEST"] = tempfile.mkdtemp(prefix="r2_import_a55b_")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)          # 顶层仅配置/导入·main() 0 触
    return m


pre = _load("mvp152_pre", PRE_FILE)
r1 = _load("mvp152_r1", R1_FILE)
post = _load("mvp152_r2", POST_FILE)

torch.manual_seed(435)
V = 151936  # 底座词表量级（计时用·随机 logits·非读数）
ROWS, T_OK = [], []


def ck(name, ok, note=""):
    ROWS.append({"case": name, "bit_equal": bool(ok), "note": note})
    T_OK.append(bool(ok))


# ---------- ast 计数（整件口径） ----------
def ast_counts(path):
    t = ast.parse(open(path, encoding="utf-8").read())
    return (sum(isinstance(n, ast.ClassDef) for n in t.body),
            sum(isinstance(n, ast.FunctionDef) for n in t.body))


pre_c, pre_f = ast_counts(PRE_FILE)
post_c, post_f = ast_counts(POST_FILE)
MN = ast.parse(open(PRE_FILE, encoding="utf-8").read())
main_node = next(n for n in MN.body if isinstance(n, ast.FunctionDef) and n.name == "main")
MAIN_LEN = main_node.end_lineno - main_node.lineno + 1

# ---------- (A) 辅助层（r1 口径沿） ----------
with tempfile.TemporaryDirectory() as td:
    blobs = {s: os.urandom(s) for s in (0, 1, (1 << 20) + 5, (3 << 20) - 7)}
    for i, (n, b) in enumerate(blobs.items()):
        p = os.path.join(td, f"b{i}.bin")
        open(p, "wb").write(b)
        ck(f"sha256_file[{n}B]", pre.sha256_file(p) == post.IoKit.sha256_file(p))
    obj = {"k": [1, 2.5, None, True, "习惯⟨幻肢⟩"], "nested": {"z": "γ"}, "n": 9}
    a = pre.dump(obj, os.path.join(td, "a", "x.json"))
    b = post.IoKit.dump(obj, os.path.join(td, "b", "x.json"))
    ck("dump[bytes]", open(a, "rb").read() == open(b, "rb").read())
    ck("load_json[roundtrip]", repr(pre.load_json(a)) == repr(post.IoKit.load_json(b))
       and post.IoKit.load_json(b) == obj)


def _raise(fn):
    try:
        fn("x")
        return None
    except RuntimeError as e:
        return str(e)


ck("fail[raise-msg]", _raise(pre.fail) == "[fail-loud] x" == _raise(post.IoKit.fail))

shapes = [(1, 5, 97), (2, 7, 1000), (1, 1, 31)]
for sh in shapes:
    lg = torch.randn(*sh)
    ck(f"last_dist{sh}", torch.equal(pre.last_dist(lg), post.ScatterMetrics.last_dist(lg)))
    ids = torch.randint(0, sh[-1], (sh[0], sh[1]))
    ck(f"batch_ce{sh}", repr(pre.batch_ce(lg, ids)) == repr(post.ScatterMetrics.batch_ce(lg, ids)))
    lg2 = torch.randn(*sh)

    class _Stub:
        def __call__(self, input_ids=None):
            return types.SimpleNamespace(logits=lg2)

    o1, l1 = pre.forward_loss(_Stub(), ids)
    o2, l2 = post.ScatterMetrics.forward_loss(_Stub(), ids)
    ck(f"forward_loss{sh}", torch.equal(o1, o2) and repr(l1) == repr(l2))

JS_IN = {"rand": tuple(torch.softmax(torch.randn(V), -1) for _ in range(2)),
         "zero-vec": (torch.zeros(16), torch.zeros(16)),
         "onehot": (torch.tensor([1e-13, 1.0]), torch.tensor([1.0, 1e-13])),
         "clamp-edge": (torch.tensor([0.0, 1e-13, 3.0]), torch.tensor([2e-12, 0.0, 7.0])),
         "V=151936-tail": (torch.cat([torch.zeros(V - 3), torch.tensor([1.0, 2.0, 0.0])]),
                           torch.rand(V))}
for tag, (p, q) in JS_IN.items():
    ck(f"js_torch[{tag}]", repr(pre.js_torch(p, q)) == repr(post.ScatterMetrics.js_torch(p, q)))
    ck(f"kl_torch[{tag}]", repr(pre.kl_torch(p, q)) == repr(post.ScatterMetrics.kl_torch(p, q)))

for tag, (xs, ys) in {
    "rand": ([float(x) for x in torch.randn(1000)], [float(x) for x in torch.randn(1000)]),
    "n<2": ([1.0], [2.0]), "zero-var": ([1.0] * 5, [float(x) for x in torch.randn(5)]),
    "exact": ([1.0, 2.0, 3.0], [2.0, 4.0, 6.0]),
}.items():
    ck(f"pearson[{tag}]", repr(pre.pearson(xs, ys)) == repr(post.GradStats.pearson(xs, ys)))
g1 = [torch.randn(3072), torch.randn(4)]
g2 = [torch.randn(3072), torch.randn(4), torch.randn(17)]
for tag, g in (("carrier+step", g1), ("three", g2), ("empty", [])):
    ck(f"total_grad_norm[{tag}]", repr(pre.total_grad_norm(g)) == repr(post.GradStats.total_grad_norm(g)))

# JsonlWriter 字节面
with tempfile.TemporaryDirectory() as td:
    w1 = pre.JsonlWriter(os.path.join(td, "a", "l.jsonl"), {"h": 1})
    w2 = post.JsonlWriter(os.path.join(td, "b", "l.jsonl"), {"h": 1})
    for w in (w1, w2):
        w.write({"x": "α", "y": [1, 2]})
        w.f.close()
    ck("JsonlWriter[bytes]", open(w1.path, "rb").read() == open(w2.path, "rb").read())

# ---------- (C) main() 路径全链（stub transformers＋tiny LM） ----------
VS, D_IN, D_OUT, L_N = 97, 8, 16, 2


class _Tok:
    def __call__(self, t, truncation=True, max_length=64, return_tensors=None):
        ids = [(7 + 131 * ord(c)) % (VS - 1) + 1 for c in t][:max_length]
        return types.SimpleNamespace(input_ids=torch.tensor([ids]))

    def __len__(self):
        return VS


class _Out:
    def __init__(self, logits):
        self.logits = logits


class _Layer(nn.Module):
    def __init__(self, d_in, d_out):
        super().__init__()
        self.mlp = nn.Module()
        self.mlp.down_proj = nn.Linear(d_in, d_out)


class _LM(nn.Module):
    def __init__(self):
        super().__init__()
        self.config = types.SimpleNamespace(num_hidden_layers=L_N)
        self.emb = nn.Embedding(VS, D_IN)
        self.proj = nn.Parameter(torch.randn(D_OUT, VS) * 0.3)
        self.model = nn.Module()
        self.model.layers = nn.ModuleList([_Layer(D_IN, D_OUT)] + [_Layer(D_OUT, D_OUT) for _ in range(L_N - 1)])

    def forward(self, input_ids=None):
        h = self.emb(input_ids)
        for layer in self.model.layers:
            h = 0.1 * layer.mlp.down_proj(h)
        return _Out(h @ self.proj)


fake_tf = types.ModuleType("transformers")
fake_tf.AutoTokenizer = types.SimpleNamespace(from_pretrained=lambda d, local_files_only=True: _Tok())
fake_tf.AutoModelForCausalLM = types.SimpleNamespace(
    from_pretrained=lambda d, torch_dtype=None, local_files_only=True: _LM())
sys.modules["transformers"] = fake_tf

PREREG = {
    "prereg_id": "PR_CELL_1_equiv435_stub", "note": "等价核专用 stub 预注册件·非读数面",
    "frozen_values": {"seed": 435, "steps_per_grid": 3, "lr": 0.1, "optimizer": "SGD",
                      "perturb_eps": 0.05, "perturb_seeds_x3": [1, 2, 3],
                      "wall_cap_min": 6000, "disk_cap_mb": 500, "domain": "stub"},
    "cell_structure": {"membrane_keys_whitelist": [
        "habit_cell_carrier_1", "habit_cell_carrier_2", "habit_cell_carrier_3",
        "habit_cell_step_1", "habit_cell_step_2"]},
    "pressure_governor": {"theta_rule": "stub", "window_T": 1},
    "metrics": {"coupling_init_rule": "stub"},
    "data": {"train_text": ["细胞 α 折叠承载", "伪自然 habit cell 逐位"], "eval_anchor_index": 0, "seq_trunc": 12,
             "eval_set_x8": [f"评估句 {i} 号·习惯⟨{i}⟩" for i in range(8)]},
}


def sha16(p):
    import hashlib
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def run_main(mod, root):
    base = os.path.join(root, "base")
    os.makedirs(base)
    open(os.path.join(base, "model.safetensors"), "wb").write(bytes(range(256)) * 12 + b"stub435")  # 确定性字节（两侧同）
    for f in ("config.json", "tokenizer.json"):
        open(os.path.join(base, f), "w").write('{"stub": true}')
    pp = os.path.join(root, "prereg.json")
    json.dump(PREREG, open(pp, "w"), ensure_ascii=False)
    mod.PREREG_PATH = pp
    mod.PREREG_SHA16_PIN = sha16(pp)
    mod.BASE_DIR = base
    mod.BASE_SHA16_PIN = sha16(os.path.join(base, "model.safetensors"))
    for n in ("OUT", "PT_DIR", "A55_LATEST", "A55_BEST"):
        setattr(mod, n, os.path.join(root, n.lower()))
    time.sleep(0.05)
    mod.START_TS = time.time()
    torch.manual_seed(435)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        mod.main()
    return root, buf.getvalue()


# 不可逐位项（剔除口径·五类·数值读数 0 在内）
STRIP_CLS = {
    "ts": "时间戳类", "ts_start": "时间戳类", "ts_end": "时间戳类",
    "wall_s": "计时类", "load_s": "计时类",
    "mem_available_b": "宿主内存读数类", "avail_cap_b": "宿主内存读数类", "cgroup_memory_max_b": "宿主内存读数类",
    "disk_b": "盘占用读数类（随时间戳字节长变）",
    "base_dir": "路径类", "credit_ledger_ref": "路径类",
}
STRIP = set(STRIP_CLS)


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in STRIP}
    if isinstance(o, list):
        return [strip(x) for x in o]
    return o


def eq(a, b):
    if isinstance(a, torch.Tensor):
        return isinstance(b, torch.Tensor) and torch.equal(a, b) and a.dtype == b.dtype
    if isinstance(a, dict):
        return isinstance(b, dict) and list(a) == list(b) and all(eq(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return type(a) is type(b) and len(a) == len(b) and all(eq(x, y) for x, y in zip(a, b))
    if isinstance(a, float):
        return isinstance(b, float) and repr(a) == repr(b)
    return type(a) is type(b) and a == b


_KEEP = os.environ.get("EQUIV_KEEP")  # 调试保留产物用（0 入报告）
with (contextlib.nullcontext(_KEEP) if _KEEP else tempfile.TemporaryDirectory()) as td:
    ra, out_a = run_main(pre, os.path.join(td, "pre"))
    rb, out_b = run_main(post, os.path.join(td, "post"))
    rels = []
    for sub in ("out", "pt_dir", "a55_latest", "a55_best"):
        for r, _, fs in os.walk(os.path.join(ra, sub)):
            for fn in fs:
                rels.append(os.path.relpath(os.path.join(r, fn), ra))
    ck("main()[file-set]", sorted(rels) == sorted(
        os.path.relpath(os.path.join(r2, fn), rb) for s2 in ("out", "pt_dir", "a55_latest", "a55_best")
        for r2, _, _fs in os.walk(os.path.join(rb, s2)) for fn in _fs),
        f"{len(rels)} 件·剔除键={sorted(STRIP)}")
    for rel in sorted(rels):
        pa, pb = os.path.join(ra, rel), os.path.join(rb, rel)
        if rel.endswith(".pt"):
            ck(f"main(){rel}", eq(torch.load(pa, weights_only=False), torch.load(pb, weights_only=False)))
        elif rel.endswith((".json", ".jsonl")):
            if rel.endswith(".jsonl"):
                da = [strip(json.loads(x)) for x in open(pa, encoding="utf-8") if x.strip()]
                db = [strip(json.loads(x)) for x in open(pb, encoding="utf-8") if x.strip()]
            else:
                da, db = strip(json.load(open(pa, encoding="utf-8"))), strip(json.load(open(pb, encoding="utf-8")))
            ca = json.dumps(da, ensure_ascii=False, sort_keys=True)
            cb = json.dumps(db, ensure_ascii=False, sort_keys=True)
            ck(f"main(){rel}", ca == cb, f"规范串 {len(ca)} 字符")
        else:
            ck(f"main(){rel}", open(pa, "rb").read() == open(pb, "rb").read())
    ck("main()[stdout-final]", strip(json.loads(out_a)) == strip(json.loads(out_b)))

# ---------- (B) CPU tiny 计时（≥3 轮·交替·中位） ----------


def _t(fn, reps):
    t0 = time.perf_counter()
    for _ in range(reps):
        fn()
    return (time.perf_counter() - t0) / reps


P, Q = tuple(torch.softmax(torch.randn(V), -1) for _ in range(2))
LG = torch.randn(2, 64, V)
IDS = torch.randint(0, V, (2, 64))
XS = [float(x) for x in torch.randn(100000)]
YS = [float(x) for x in torch.randn(100000)]
BENCH = {
    "js_torch[V=151936]": ((lambda: pre.js_torch(P, Q), lambda: r1.ScatterMetrics.js_torch(P, Q),
                            lambda: post.ScatterMetrics.js_torch(P, Q)), 20),
    "batch_ce[2x64xV]": ((lambda: pre.batch_ce(LG, IDS), lambda: r1.ScatterMetrics.batch_ce(LG, IDS),
                          lambda: post.ScatterMetrics.batch_ce(LG, IDS)), 3),
    "pearson[n=100000]": ((lambda: pre.pearson(XS, YS), lambda: r1.GradStats.pearson(XS, YS),
                           lambda: post.GradStats.pearson(XS, YS)), 5),
}
for trio, _ in BENCH.values():
    for f in trio:
        f()
timing = []
for name, (trio, reps) in BENCH.items():
    cols = [[], [], []]
    for r in range(7):                       # 7 轮·轮内轮换序（公平交替）
        order = (0, 1, 2) if r % 2 == 0 else (2, 1, 0)
        for i in order:
            cols[i].append(_t(trio[i], reps))
    meds = [statistics.median(c) for c in cols]
    timing.append({"bench": name, "reps": reps, "rounds": 7,
                   "pre_s_med": f"{meds[0]:.6g}", "pre_s_all": [f"{x:.6g}" for x in cols[0]],
                   "r1_s_med": f"{meds[1]:.6g}", "r1_s_all": [f"{x:.6g}" for x in cols[1]],
                   "post_s_med": f"{meds[2]:.6g}", "post_s_all": [f"{x:.6g}" for x in cols[2]],
                   "ratio_post_over_pre": f"{meds[2] / meds[0]:.4f}", "ratio_post_over_r1": f"{meds[2] / meds[1]:.4f}"})

rep = {
    "window": "队435 habit-cell-deposon 迭代 r2·行为等价核（CPU tiny·含 main() 路径）",
    "pre_file": PRE_FILE, "post_file": POST_FILE,
    "pre_ast_whole_file": {"class": pre_c, "top_func": pre_f},
    "post_ast_whole_file": {"class": post_c, "top_func": post_f},
    "pre_main_lines": MAIN_LEN,
    "main_in_scope": any(r["case"].startswith("main()") for r in ROWS),
    "strip_keys_non_bitwise": STRIP_CLS,
    "torch": torch.__version__, "threads": torch.get_num_threads(),
    "n_cases": len(ROWS), "n_equal": sum(T_OK), "all_equal": all(T_OK),
    "n_main_cases": sum(r["case"].startswith("main()") for r in ROWS),
    "rows": ROWS, "timing": timing,
}
with open(os.path.join(HERE, "equiv_report.json"), "w", encoding="utf-8") as f:
    json.dump(rep, f, ensure_ascii=False, indent=2)
with open(os.path.join(HERE, "timing_table.tsv"), "w", encoding="utf-8") as f:
    f.write("bench\treps\trounds\tpre_s_med\tr1_s_med\tpost_s_med\tratio_post_over_pre\tratio_post_over_r1\n")
    for t in timing:
        f.write(f"{t['bench']}\t{t['reps']}\t{t['rounds']}\t{t['pre_s_med']}\t{t['r1_s_med']}\t{t['post_s_med']}\t{t['ratio_post_over_pre']}\t{t['ratio_post_over_r1']}\n")
print(json.dumps({k: rep[k] for k in ("pre_ast_whole_file", "post_ast_whole_file", "pre_main_lines", "main_in_scope",
                                      "n_cases", "n_equal", "n_main_cases", "all_equal")}, ensure_ascii=False))
for t in timing:
    print(t["bench"], "pre", t["pre_s_med"], "r1", t["r1_s_med"], "post", t["post_s_med"],
          "ratio/pre", t["ratio_post_over_pre"], "ratio/r1", t["ratio_post_over_r1"])
bad = [r for r in ROWS if not r["bit_equal"]]
if bad:
    print("FAIL-Loud not-equal:", bad)
sys.exit(0 if rep["all_equal"] else 3)
