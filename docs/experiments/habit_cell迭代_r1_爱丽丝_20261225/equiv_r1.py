# -*- coding: utf-8 -*-
"""equiv_r1 —— 队428 行为等价核＋CPU tiny 计时（纯本地 CPU·0 机面 0 GPU 0 下载·剖面不入读数〔K7 候采认态〕）

pre＝底本辅助层（repos/Deposon/habit-cell-deposon/mvpv1/run_mvp152_fix195.py·只读 import·0 执行 main）
post＝mvp152_helpers_r1（本目录新件）
判据＝逐位一致（repr 全等／torch.equal／文件字节全等）·0 容差 0 放宽。
计时＝同机同进程·每项 3 轮·pre/post 交替·取中位（K7 档案面·0 优化实施·0 结论）。
用法：python3 equiv_r1.py  → 写 equiv_report.json＋timing_table.tsv·任一不等 rc=3（fail-loud）
"""
import ast
import importlib.util
import json
import os
import statistics
import sys
import tempfile
import time
import types

import torch

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.normpath(os.path.join(HERE, os.pardir, os.pardir,
                                    "repos", "Deposon", "habit-cell-deposon"))
PRE_FILE = os.path.join(PKG, "mvpv1", "run_mvp152_fix195.py")
sys.path.insert(0, HERE)

os.environ["MVP152_PRESTRC"] = os.path.join(PKG, "prestrc150")
spec = importlib.util.spec_from_file_location("mvp152_pre", PRE_FILE)
pre = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pre)          # 顶层仅配置/导入·main() 0 触
import mvp152_helpers_r1 as post

torch.manual_seed(428)
V = 151936  # 底座词表量级（计时用·随机 logits·非读数）
ROWS, T_OK = [], []


def ck(name, ok, note=""):
    ROWS.append({"case": name, "bit_equal": bool(ok), "note": note})
    T_OK.append(bool(ok))


# ---------- ast 计数（整件口径） ----------
def ast_counts(path):
    t = ast.parse(open(path, encoding="utf-8").read())
    return sum(isinstance(n, ast.ClassDef) for n in t.body), \
        sum(isinstance(n, ast.FunctionDef) for n in t.body)


pre_c, pre_f = ast_counts(PRE_FILE)
post_c, post_f = ast_counts(os.path.join(HERE, "mvp152_helpers_r1.py"))
HELPER_PRE = ["fail", "now_iso", "sha256_file", "load_json", "dump", "last_dist", "js_torch",
              "kl_torch", "batch_ce", "forward_loss", "pearson", "total_grad_norm"]
helper_f = {n.name for n in ast.parse(open(PRE_FILE, encoding="utf-8").read()).body
            if isinstance(n, ast.FunctionDef) and n.name in HELPER_PRE}

# ---------- IoKit ----------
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


# ---------- ScatterMetrics ----------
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

for tag, (p, q) in {
    "rand": tuple(torch.softmax(torch.randn(V), -1) for _ in range(2)),
    "zero-vec": (torch.zeros(16), torch.zeros(16)),
    "onehot": (torch.tensor([1e-13, 1.0]), torch.tensor([1.0, 1e-13])),
}.items():
    ck(f"js_torch[{tag}]", repr(pre.js_torch(p, q)) == repr(post.ScatterMetrics.js_torch(p, q)))
    ck(f"kl_torch[{tag}]", repr(pre.kl_torch(p, q)) == repr(post.ScatterMetrics.kl_torch(p, q)))

# ---------- GradStats ----------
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


# ---------- CPU tiny 计时（档案面·3 轮·交替·中位） ----------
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
    "js_torch[V=151936]": (lambda: pre.js_torch(P, Q), lambda: post.ScatterMetrics.js_torch(P, Q), 20),
    "batch_ce[2x64xV]": (lambda: pre.batch_ce(LG, IDS), lambda: post.ScatterMetrics.batch_ce(LG, IDS), 3),
    "pearson[n=100000]": (lambda: pre.pearson(XS, YS), lambda: post.GradStats.pearson(XS, YS), 5),
}
for fp, fq, _ in BENCH.values():      # 预热
    fp(); fq()
timing = []
for name, (fpre, fpost, reps) in BENCH.items():
    a, b = [], []
    for _ in range(3):
        a.append(_t(fpre, reps)); b.append(_t(fpost, reps))
    mpre, mpost = statistics.median(a), statistics.median(b)
    timing.append({"bench": name, "reps": reps,
                   "pre_s_med": f"{mpre:.6g}", "pre_s_3": [f"{x:.6g}" for x in a],
                   "post_s_med": f"{mpost:.6g}", "post_s_3": [f"{x:.6g}" for x in b],
                   "ratio_post_over_pre": f"{mpost / mpre:.4f}"})

rep = {
    "window": "队428 habit-cell-deposon 迭代 r1·行为等价核（CPU tiny）",
    "pre_file": PRE_FILE, "pre_ast_whole_file": {"class": pre_c, "top_func": pre_f},
    "post_ast_whole_file": {"class": post_c, "top_func": post_f},
    "helper_scope_pre_top_func": len(helper_f), "helper_scope_names": sorted(helper_f),
    "helper_scope_post": {"class": 3, "top_func": 0},
    "torch": torch.__version__, "threads": torch.get_num_threads(),
    "n_cases": len(ROWS), "n_equal": sum(T_OK), "all_equal": all(T_OK),
    "rows": ROWS, "timing": timing,
}
with open(os.path.join(HERE, "equiv_report.json"), "w", encoding="utf-8") as f:
    json.dump(rep, f, ensure_ascii=False, indent=2)
with open(os.path.join(HERE, "timing_table.tsv"), "w", encoding="utf-8") as f:
    f.write("bench\treps\tpre_s_med\tpost_s_med\tratio_post_over_pre\n")
    for t in timing:
        f.write(f"{t['bench']}\t{t['reps']}\t{t['pre_s_med']}\t{t['post_s_med']}\t{t['ratio_post_over_pre']}\n")

print(json.dumps({k: rep[k] for k in ("pre_ast_whole_file", "post_ast_whole_file", "helper_scope_pre_top_func",
                                      "helper_scope_post", "n_cases", "n_equal", "all_equal")}, ensure_ascii=False))
for t in timing:
    print(t["bench"], "pre", t["pre_s_med"], "post", t["post_s_med"], "ratio", t["ratio_post_over_pre"])
bad = [r for r in ROWS if not r["bit_equal"]]
if bad:
    print("FAIL-Loud not-equal:", bad)
sys.exit(0 if rep["all_equal"] else 3)
