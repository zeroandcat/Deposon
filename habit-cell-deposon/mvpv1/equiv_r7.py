# -*- coding: utf-8 -*-
# [队496 入包适配·爱丽丝·2026-12-28] 自 experiments/habit_cell迭代_r7修订_爱丽丝_20261227/ 同名件派生·改动＝行内 [队496 入包适配] 标注处（逐条见队496 入包差异落点表）
"""equiv_r7 —— 队542 habit-cell r7 修订候选轮·行为等价核（自 equiv_r6 派生·纯本地 CPU·seed=435·候选态剖面）
[队542 沿] 例集＝r6 例名 0 改全保持（pre↔r7·169 例＝orig48 48＋r3/r4 沿用组＋r5-eq 组＋r6-eq 9 例＋r6-meta 1 例）·判据 0 改＝INTENT 37/37 沿；
       post＝mvp152_r7·pre/prev/r5 报告基线沿（0 触 r6 埙〔C.12〕·r6-eq 对照腿照录＝r5 只读）·N1/N2/N3/N5 修复位（提交段原子/close 异常语义/
       V_out=None 登记态）对 r6-eq 例观测面 0 变（失败路径差异·成功轨迹 0 触）＝对照实证归 tests/test_r7.py r542 组＋mech_face_r6_r7.py＋
       win_rev542 n1_commit_probe_r6_r7.py（r6 缺陷形 vs r7 回滚形）。
[队525] 例集＝r5 159 例名 0 改全保持（pre↔r6）＋新增 r6-eq 组（〔队513 双审门Ⅳ〕案头可补实质缺陷 4 位＝r5↔r6 对照腿＋INTENT 登记：
       prestrc 注入异常原子／JsonlWriter 关闭・序列化・并发／退化词表门／拒绝续跑）
       其中「r3[显式 OUT×2=同 OUT 复用·0 隔离如实列]」例判据改（例名保持）＝r5 追加写至 registry 重注册判死→r6 setup 首位拒绝续跑・INTENT 登记
[队512 沿] 例集＝r4 141 例名 0 改全保持（pre↔r5）＋新增 r5-eq 组（〔队495 双审门Ⅲ〕equiv 核自身补：G3 六情景全产物／strip 剔键存在性·类型·值／
       float 存储位级／JSON 重复键／A55 路径 samefile／norm_intent 长度·缺键不遮蔽自检／负例分项 pre↔post 对表 4 位）
       例集核消息改＝相对前轮新增（new_vs_prev）与 new_cases.n（非 orig48 组）语义分列（〔队495〕N9）。
[队494 沿] r3 131 例名 0 改全保持＋r4-n1 组（s3 账面来源·训练图成对快照·r3↔r4 对照）
       其中「r3-g3[s3 折叠训练步=遥测形状失配·pre/post 同崩]」例判据改（例名保持）＝pre/r3 崩→r4/r5 不崩·INTENT 登记

pre ＝ 底本 repos/Deposon/habit-cell-deposon/mvpv1/run_mvp152_fix195.py（只读）
r1/r2＝前轮件（只读·r2＝j1 状态面 before/after 对照）·post＝ mvp152_r7（本目录候选件）〔队525 勘误沿：r5 件头误书「post＝ mvp152_r4」（〔队513〕kimi N2·字样沿 0 回改）〕
prev＝ mvp152_r5（只读·r6-eq 对照腿沿·r7 例集 0 改＝r6↔r7 对照腿归 tests r542 组与 mech_face_r6_r7.py）
判据＝逐位一致（repr 全等／torch.equal／JSON 规范串全等／文件字节全等）·0 容差 0 放宽
面：
 (A) 辅助层 r1 口径沿＋kl 优化面（原例名保持）  (B) CPU tiny 计时（沿 r2·7 轮中位·加排序列）
 (C) main() 成功轨迹·原 48 例 pre↔r3 回归全保持（文件集名以 pre 实产出为基准·原例名保持）
 (D) 启动失败面 9 类＋训练判死 4 类（pre/post 异常类型·文案·产物面对表）
 (F) G3 分支矩阵（forward_loss/kl 脚本化·J3_done 后激活·6 情景·命中分支登记）
 (G) dtype/布局矩阵（kl/散射算术 fp32/fp64/fp16/bf16 CPU・非连续・NaN/Inf/负）
 (H) 文件集期望清单硬编码＋目录结构＋JSONL 行数  (I) 同 OUT 重复运行隔离（pre/r2 追加危害 vs r3 每运行独立子目录）
 (J) JsonlWriter 边界（无 header/追加/重复构造）  (K) stdout 全量/stderr
 (L) j1 状态恢复·段序前置·rec 别名（r2 vs r3）  (M) 包布局案头模拟（0 入包）
有意差异登记表（INTENT·pre 值↔post 值）＝runner 字面／meminfo_source 键／预注册缺位异常类型＋〔队494 增〕runnable_meta.candidate_round 键／N1 修复（形状失配崩→不崩・step4 账面行值变）＋〔队512 增〕A55 路径登记（写死字面 WORK/…→实际落盘）＋〔队525 增〕candidate_round=r6／prestrc 注入异常原子（半重绑→旧态全保留）／
       JsonlWriter 关闭 API＋已关闭写异常类型／退化词表门（静默放行・torch 自身报错→启动链 fail-loud）／拒绝续跑（追加混入→setup 首位拦）
       ＋〔队542 沿〕例集与判据 0 改＝INTENT 37/37 沿（candidate_round 登记字面 r6→r7 适配〔队542 N5〕close/V_out=None 登记态为登记面差异·
       例观测面 0 变·对照实证归 tests r542 组＋mech_face r6↔r7＋窗域 probe）·报告逐条列
用法：python3 equiv_r7.py → 写 equiv_report_r7.json·任一不等 rc=3（fail-loud）
"""
import ast
import builtins                    # noqa: E402  [队512] CPU 预检负例 /proc/meminfo 定值注入用
import contextlib
import importlib.util
import io
import json
import os
import shutil
import statistics
import sys
import tempfile
import time
import types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import torch                      # noqa: E402
import stubkit_r7 as sk            # noqa: E402

os.environ["MVP152_WORKDIR"] = tempfile.mkdtemp(prefix="r525_work_")   # r6 缺省工作目录（窗末删）
ROOT = os.environ.get("HABITCELL_EXP_ROOT") or sk.ROOT   # [队496 入包适配] r1–r5 对照腿底本（项目内部档·0 随包）＝须设 HABITCELL_EXP_ROOT 指向含 experiments/ 的工作区根·缺位即路径缺位 fail-loud
PRE_FILE = os.path.join(sk.PKG, "mvpv1", "run_mvp152_fix195.py")
R1_FILE = os.path.join(ROOT, "experiments", "habit_cell迭代_r1_爱丽丝_20261225", "mvp152_helpers_r1.py")
R2_DIR = os.path.join(ROOT, "experiments", "habit_cell迭代_r2_爱丽丝_20261225")
R2_FILE = os.path.join(R2_DIR, "mvp152_r2.py")
R2_REPORT = os.path.join(R2_DIR, "equiv_report.json")
R3_DIR = os.path.join(ROOT, "experiments", "habit_cell迭代_r3修订_爱丽丝_20261226")
R3_FILE = os.path.join(R3_DIR, "mvp152_r3.py")               # r3 候选件（只读·N1 对照腿）
R3_REPORT = os.path.join(R3_DIR, "equiv_report_r3.json")     # 131 例名集合基准
R4_DIR = os.path.join(ROOT, "experiments", "habit_cell迭代_r4修订_爱丽丝_20261226")
R4_REPORT = os.path.join(R4_DIR, "equiv_report_r4.json")     # 141 例名集合基准（〔队512〕相对前轮新增计数的基线）
R5_DIR = os.path.join(ROOT, "experiments", "habit_cell迭代_r5修订_爱丽丝_20261226")
R5_REPORT = os.path.join(R5_DIR, "equiv_report_r5.json")     # 159 例名集合基准（〔队525〕相对前轮新增计数的基线）
R5_FILE = os.path.join(R5_DIR, "mvp152_r5.py")              # r5 候选件（只读・r6-eq 对照腿）
POST_FILE = os.path.join(HERE, "mvp152_r7.py")
PRE_RUNNER, POST_RUNNER = "run_mvp152_fix195.py", "mvp152_r7.py"

sk.install_patch()
pre = sk.load_mod("mvp152_pre", PRE_FILE)
r1 = sk.load_mod("mvp152_r1", R1_FILE)
r2 = sk.load_mod("mvp152_r2", R2_FILE)
post = sk.load_mod("mvp152_r7", POST_FILE)
prev = sk.load_mod("mvp152_r5", R5_FILE)          # r5（只读・r6-eq 对照腿）
r3 = sk.load_mod("mvp152_r3", R3_FILE)          # r3（只读·N1 对照腿）

torch.manual_seed(435)
V = 151936  # 底座词表量级（计时用·随机 logits·非读数）
ROWS, INTENT = [], []


def ck(name, group, ok, note="", raw=None):
    ROWS.append({"case": name, "group": group, "bit_equal": bool(ok), "raw_equal": raw, "note": note})


def intent(case, kind, pa, pb, note, ok):
    INTENT.append({"case": case, "kind": kind, "pre": pa, "post": pb, "note": note, "ok": bool(ok)})


def quiet(fn):
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn()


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
ck("r3[ast class/func]", "r3-meta", (pre_c, pre_f) == (2, 13), f"pre {pre_c}/{pre_f}·post {post_c}/{post_f}")

# ---------- (A) 辅助层（r1 口径沿·原 29 例名保持） ----------
with tempfile.TemporaryDirectory() as td:
    blobs = {s: os.urandom(s) for s in (0, 1, (1 << 20) + 5, (3 << 20) - 7)}
    for i, (n, b) in enumerate(blobs.items()):
        p = os.path.join(td, f"b{i}.bin")
        open(p, "wb").write(b)
        ck(f"sha256_file[{n}B]", "orig48", pre.sha256_file(p) == post.IoKit.sha256_file(p))
    obj = {"k": [1, 2.5, None, True, "习惯⟨幻肢⟩"], "nested": {"z": "γ"}, "n": 9}
    a = pre.dump(obj, os.path.join(td, "a", "x.json"))
    b = post.IoKit.dump(obj, os.path.join(td, "b", "x.json"))
    ck("dump[bytes]", "orig48", open(a, "rb").read() == open(b, "rb").read())
    ck("load_json[roundtrip]", "orig48", repr(pre.load_json(a)) == repr(post.IoKit.load_json(b))
       and post.IoKit.load_json(b) == obj)


def _raise(fn):
    try:
        fn("x")
        return None
    except RuntimeError as e:
        return str(e)


ck("fail[raise-msg]", "orig48", _raise(pre.fail) == "[fail-loud] x" == _raise(post.IoKit.fail))

shapes = [(1, 5, 97), (2, 7, 1000), (1, 1, 31)]
for sh in shapes:
    lg = torch.randn(*sh)
    ck(f"last_dist{sh}", "orig48", torch.equal(pre.last_dist(lg), post.ScatterMetrics.last_dist(lg)))
    ids = torch.randint(0, sh[-1], (sh[0], sh[1]))
    ck(f"batch_ce{sh}", "orig48", repr(pre.batch_ce(lg, ids)) == repr(post.ScatterMetrics.batch_ce(lg, ids)))
    lg2 = torch.randn(*sh)

    class _Stub:
        def __call__(self, input_ids=None):
            return types.SimpleNamespace(logits=lg2)

    o1, l1 = pre.forward_loss(_Stub(), ids)
    o2, l2 = post.ScatterMetrics.forward_loss(_Stub(), ids)
    ck(f"forward_loss{sh}", "orig48", torch.equal(o1, o2) and repr(l1) == repr(l2))

JS_IN = {"rand": tuple(torch.softmax(torch.randn(V), -1) for _ in range(2)),
         "zero-vec": (torch.zeros(16), torch.zeros(16)),
         "onehot": (torch.tensor([1e-13, 1.0]), torch.tensor([1.0, 1e-13])),
         "clamp-edge": (torch.tensor([0.0, 1e-13, 3.0]), torch.tensor([2e-12, 0.0, 7.0])),
         "V=151936-tail": (torch.cat([torch.zeros(V - 3), torch.tensor([1.0, 2.0, 0.0])]),
                           torch.rand(V))}
for tag, (p, q) in JS_IN.items():
    ck(f"js_torch[{tag}]", "orig48", repr(pre.js_torch(p, q)) == repr(post.ScatterMetrics.js_torch(p, q)))
    ck(f"kl_torch[{tag}]", "orig48", repr(pre.kl_torch(p, q)) == repr(post.ScatterMetrics.kl_torch(p, q)))

for tag, (xs, ys) in {
    "rand": ([float(x) for x in torch.randn(1000)], [float(x) for x in torch.randn(1000)]),
    "n<2": ([1.0], [2.0]), "zero-var": ([1.0] * 5, [float(x) for x in torch.randn(5)]),
    "exact": ([1.0, 2.0, 3.0], [2.0, 4.0, 6.0]),
}.items():
    ck(f"pearson[{tag}]", "orig48", repr(pre.pearson(xs, ys)) == repr(post.GradStats.pearson(xs, ys)))
g1g = [torch.randn(3072), torch.randn(4)]
g2g = [torch.randn(3072), torch.randn(4), torch.randn(17)]
for tag, g in (("carrier+step", g1g), ("three", g2g), ("empty", [])):
    ck(f"total_grad_norm[{tag}]", "orig48", repr(pre.total_grad_norm(g)) == repr(post.GradStats.total_grad_norm(g)))

with tempfile.TemporaryDirectory() as td:
    w1 = pre.JsonlWriter(os.path.join(td, "a", "l.jsonl"), {"h": 1})
    w2 = post.JsonlWriter(os.path.join(td, "b", "l.jsonl"), {"h": 1})
    for w in (w1, w2):
        w.write({"x": "α", "y": [1, 2]})
        w.f.close()
    ck("JsonlWriter[bytes]", "orig48", open(w1.path, "rb").read() == open(w2.path, "rb").read())

# ---------- (G) dtype/布局矩阵 ----------
DTYPES = {"fp32": torch.float32, "fp64": torch.float64, "fp16": torch.float16, "bf16": torch.bfloat16}


def _call(fn, *a):
    try:
        return ("ok", repr(fn(*a)))
    except Exception as e:                      # noqa: BLE001  异常对表面
        return ("exc", type(e).__name__ + ":" + str(e)[:120])


for dn, dt in DTYPES.items():
    base = torch.randn(2, 6, 64).to(dt)
    for lay in ("contig", "noncontig"):
        lg = base if lay == "contig" else base[:, ::2, :]
        assert (lay == "contig") == lg.is_contiguous()
        ids = torch.randint(0, lg.shape[-1], (lg.shape[0], lg.shape[1]))
        for nm, fp, fq in (("last_dist", lambda x: pre.last_dist(x), lambda x: post.ScatterMetrics.last_dist(x)),
                          ("batch_ce", lambda x, i: pre.batch_ce(x, i), lambda x, i: post.ScatterMetrics.batch_ce(x, i))):
            if nm == "last_dist":
                ra, rb = _call(fp, lg), _call(fq, lg)
            else:
                ra, rb = _call(fp, lg, ids), _call(fq, lg, ids)
            ck(f"r3-dtype[{dn}/{lay}].{nm}", "r3-dtype", ra == rb, f"{ra[0]}·{ra[1][:50]}")
    pq = tuple(torch.softmax(torch.randn(1000).to(dt), -1) for _ in range(2))
    for lay in ("contig", "noncontig"):
        p_, q_ = pq if lay == "contig" else (pq[0][::2], pq[1][::2])
        for nm, fp, fq in (("js_torch", pre.js_torch, post.ScatterMetrics.js_torch),
                           ("kl_torch", pre.kl_torch, post.ScatterMetrics.kl_torch)):
            ck(f"r3-dtype[{dn}/{lay}].{nm}", "r3-dtype", _call(fp, p_, q_) == _call(fq, p_, q_), _call(fp, p_, q_)[0])
for tag, (p_, q_) in {"nan": (torch.tensor([float("nan"), 0.5, 0.5]), torch.tensor([0.5, 0.5, 0.5])),
                      "inf": (torch.tensor([float("inf"), 0.5, 0.5]), torch.tensor([0.5, 0.5, 0.5])),
                      "neg": (torch.tensor([-1.0, 2.0]), torch.tensor([0.5, 0.5]))}.items():
    for nm, fp, fq in (("js_torch", pre.js_torch, post.ScatterMetrics.js_torch),
                       ("kl_torch", pre.kl_torch, post.ScatterMetrics.kl_torch)):
        ck(f"r3-special[{tag}].{nm}", "r3-dtype", _call(fp, p_, q_) == _call(fq, p_, q_), _call(fp, p_, q_)[1][:40])

# ---------- (J) JsonlWriter 边界 ----------
with tempfile.TemporaryDirectory() as td:
    for tag in ("no-header-new", "append-existing", "construct-twice"):
        pa, pb = os.path.join(td, tag, "pre.jsonl"), os.path.join(td, tag, "post.jsonl")
        os.makedirs(os.path.dirname(pa))
        if tag == "append-existing":
            for p in (pa, pb):
                open(p, "w").write('{"old": 1}\n')

        def mk(p, W):
            if tag == "construct-twice":
                w0 = W(p, {"h": 9}); w0.write({"a": 1})
                return W(p, {"h": 9})
            return W(p, None)
        wa, wb = mk(pa, pre.JsonlWriter), mk(pb, post.JsonlWriter)
        for w in (wa, wb):
            w.write({"x": tag, "y": [1, 2]})
            w.f.close()
        ck(f"r3-jsonl[{tag}]", "r3-jsonl", open(pa, "rb").read() == open(pb, "rb").read(),
           f"{sum(1 for _ in open(pa))} 行")

# ---------- main() 路径公共件 ----------
def run_main(mod, root):
    os.makedirs(root)
    sk.prep(mod, root)
    buf, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
        mod.main()
    return root, buf.getvalue(), err.getvalue()


STRIP_CLS = {
    "ts": "时间戳类", "ts_start": "时间戳类", "ts_end": "时间戳类",
    "wall_s": "计时类", "load_s": "计时类",
    "mem_available_b": "宿主内存读数类", "avail_cap_b": "宿主内存读数类", "cgroup_memory_max_b": "宿主内存读数类",
    "disk_b": "盘占用读数类（随时间戳字节长变）",
    "base_dir": "路径类", "credit_ledger_ref": "路径类",
    "meminfo_source": "〔r3 新增·有意差异〕procfs 平台门控登记键（仅 post 有·norm_intent 登记后剔）",
}
STRIP = set(STRIP_CLS)


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in STRIP}
    if isinstance(o, list):
        return [strip(x) for x in o]
    return o


def norm_intent(case, a, b):
    """有意差异规范化（返回 (a, b) 新对象）：runner 字面（pre/post 各预期值→归 pre）·meminfo_source（post 独有→删）·逐处登记。"""
    if isinstance(a, dict) and isinstance(b, dict):
        a, b = dict(a), dict(b)
        if "runnable_meta" in a and "runnable_meta" in b:
            pa, pb = a["runnable_meta"].get("runner"), b["runnable_meta"].get("runner")
            ok = pa == PRE_RUNNER and pb == POST_RUNNER
            intent(case, "runner 字面", pa, pb, "〔队490 c 改〕runnable_meta.runner＝实际文件名", ok)
            b["runnable_meta"] = dict(b["runnable_meta"]); b["runnable_meta"]["runner"] = pa
            pb2 = b["runnable_meta"].get("candidate_round")
            ok2 = pb2 == "r7" and "candidate_round" not in a["runnable_meta"]
            intent(case, "新增键 runnable_meta.candidate_round", None, pb2, "〔队494 c 沿・队525 r6・队542 r7〕候选轮次登记（pre/r3 无）", ok2)
            b["runnable_meta"].pop("candidate_round", None)
        if "meminfo_source" in b:
            intent(case, "新增键 meminfo_source", None, b["meminfo_source"], "〔队490 c〕procfs 平台门控登记（pre 0 有）",
                   "meminfo_source" not in a)
            b.pop("meminfo_source")
        if all(isinstance(x.get("A55"), dict) and isinstance(x["A55"].get("best"), dict) and isinstance(x["A55"].get("latest"), str) for x in (a, b)):
            # [队512 a] A55 路径登记：pre/r4＝写死字面 WORK/…（元数据缺陷・pre/r4 同字面＝等价核不可见）・post(r5)＝实际落盘路径
            #   （随运行根而异）→有意差异登记（存在性核）后归 pre 字面
            la_, lb_ = a["A55"]["latest"], b["A55"]["latest"]
            pa_, pb_ = a["A55"]["best"]["path"], b["A55"]["best"]["path"]
            ok = (isinstance(lb_, str) and isinstance(pb_, str) and "WORK/" not in (lb_ + pb_)
                  and os.path.isfile(lb_) and os.path.isfile(pb_) and la_.startswith("WORK/") and pa_.startswith("WORK/"))
            intent(case, "A55 路径登记（写死字面→实际落盘）", (la_, pa_), (os.path.basename(lb_), os.path.basename(pb_)),
                   "〔队512 a〕pre/r4＝WORK/… 写死＝元数据缺陷（〔队495〕Q kimi:N2／deepseek:N2・N5・N10）→r5＝torch.save 实参路径登记", ok)
            b["A55"] = dict(b["A55"]); b["A55"]["latest"] = la_
            b["A55"]["best"] = dict(b["A55"]["best"]); b["A55"]["best"]["path"] = pa_
        miss = sorted(set(a) ^ set(b))          # [队512 f] 缺键不遮蔽（r4＝b[k]/a[k] 裸 KeyError 路径可遮蔽）
        if miss:
            raise RuntimeError(f"[fail-loud] norm_intent 键集不对称〔{case}〕：{miss[:6]}")
        return {k: norm_intent(case, v, b[k])[0] for k, v in a.items()}, {k: norm_intent(case, a[k], v)[1] for k, v in b.items()}
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):                    # [队512 f] 嵌套 list 长度差不遮蔽（r4＝zip 截断）
            raise RuntimeError(f"[fail-loud] norm_intent 嵌套 list 长度差〔{case}〕：{len(a)}≠{len(b)}")
        ab = [norm_intent(case, x, y) for x, y in zip(a, b)]
        return [x for x, _ in ab], [y for _, y in ab]
    return a, b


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


def canon(o):
    return json.dumps(o, ensure_ascii=False, sort_keys=True)


# ---------- (C)(H)(K) 成功轨迹 ----------
EXPECTED_FILES = {
    "a55_best/m152_best_effect.pt", "a55_latest/m152_g3_end_buffers.pt",
    "out/ledgers/credit_ledger_C1.jsonl", "out/ledgers/credit_ledger_C2.jsonl",
    "out/logs/logits_G1end.pt", "out/logs/logits_G2end.pt", "out/logs/logits_G3end.pt",
    "out/logs/m152_progress.jsonl", "out/registry/cell_registry.jsonl", "out/run_summary.json",
    "pt_dir/m152_g2_end_buffers.pt", "pt_dir/m152_g3_end_buffers.pt",
}
EXPECTED_DIRS = {"a55_best", "a55_latest", "out", "out/ledgers", "out/logs", "out/registry", "pt_dir"}
EXPECTED_LINES = {"out/logs/m152_progress.jsonl": 13, "out/registry/cell_registry.jsonl": 3,
                 "out/ledgers/credit_ledger_C1.jsonl": 31, "out/ledgers/credit_ledger_C2.jsonl": 31}
_KEEP = os.environ.get("EQUIV_KEEP")  # 调试保留产物用（0 入报告）
with (contextlib.nullcontext(_KEEP) if _KEEP else tempfile.TemporaryDirectory()) as td:
    ra, out_a, err_a = run_main(pre, os.path.join(td, "pre"))
    rb, out_b, err_b = run_main(post, os.path.join(td, "post"))
    fa, da, la = sk.tree(ra)
    fb, db, lb = sk.tree(rb)
    ck("main()[file-set]", "orig48", fa == fb, f"{len(fa)} 件·剔除键={sorted(STRIP)}")
    ck("r3[file-set=期望清单]", "r3-fileset", fa == fb == EXPECTED_FILES, "硬编码 12 件（原例以 pre 实产出为基准→本例独立期望）")
    ck("r3[dir-structure]", "r3-fileset", da == db == EXPECTED_DIRS, f"{sorted(da)}")
    ck("r3[jsonl-line-counts]", "r3-fileset", la == lb == EXPECTED_LINES, str(EXPECTED_LINES))
    for rel in sorted(fa):
        pa, pb = os.path.join(ra, rel), os.path.join(rb, rel)
        if rel.endswith(".pt"):
            ck(f"main(){rel}", "orig48", eq(torch.load(pa, weights_only=False), torch.load(pb, weights_only=False)))
        elif rel.endswith(".jsonl"):
            A = [json.loads(x) for x in open(pa, encoding="utf-8") if x.strip()]
            B = [json.loads(x) for x in open(pb, encoding="utf-8") if x.strip()]
            raw = len(A) == len(B) and canon([strip(x) for x in A]) == canon([strip(x) for x in B])
            A2, B2 = (norm_intent(f"main(){rel}", A, B) if len(A) == len(B) else ([], [1]))
            ck(f"main(){rel}", "orig48", canon([strip(x) for x in A2]) == canon([strip(x) for x in B2]),
               "规范串·含有意差异规范化", raw=raw)
        elif rel.endswith(".json"):
            A, B = strip(json.load(open(pa, encoding="utf-8"))), strip(json.load(open(pb, encoding="utf-8")))
            raw = canon(A) == canon(B)
            _, B2 = norm_intent(f"main(){rel}", A, B)
            ck(f"main(){rel}", "orig48", canon(A) == canon(B2), "规范串·含有意差异规范化", raw=raw)
        else:
            ck(f"main(){rel}", "orig48", open(pa, "rb").read() == open(pb, "rb").read())
    la_, lb_ = out_a.strip().splitlines(), out_b.strip().splitlines()
    A, B = strip(json.loads(la_[-1])), strip(json.loads(lb_[-1]))
    _, B2 = norm_intent("main()[stdout-final]", A, B)
    ck("main()[stdout-final]", "orig48", la_[:-1] == lb_[:-1] and canon(A) == canon(B2), f"stdout 行数 pre {len(la_)}")
    ck("r3[stderr 全量]", "r3-stdout", err_a == err_b, f"stderr 字节 pre {len(err_a)}／post {len(err_b)}")
    kA = [x for x in open(os.path.join(ra, "out/logs/m152_progress.jsonl"), encoding="utf-8") if "meminfo_source" in x]
    kB = [x for x in open(os.path.join(rb, "out/logs/m152_progress.jsonl"), encoding="utf-8") if "meminfo_source" in x]
    ck("r3[meminfo_source 键=post 独有]", "r3-stdout", len(kA) == 0 and len(kB) == 1, kB[0].strip()[:160] if kB else "0 命中")
    # ---------- [队512 f] equiv 核自身补：(C) 成功轨迹全产物位（〔队495〕Q kimi:N6／deepseek:N6・N5・N8・P5） ----------
    #   strip 剔键存在性·类型·值对表／float 存储位级／JSON 重复键／A55 rec 路径 samefile／norm_intent 不遮蔽自检
    #   （r4＝递归剔键＋repr＋sort_keys 只支持登记口径内等价＝剔键类型/值·重复键·嵌套长度差不可见）
    def strip_audit(x, y, path_, out):
        """按 dict 键位递归：STRIP 键的 (路径, 键, 在pre, 在post, 类型等, 值等)。"""
        if isinstance(x, dict) and isinstance(y, dict):
            for k in sorted(set(x) | set(y)):
                if k in STRIP:
                    a_, b_ = (k in x), (k in y)
                    out.append((path_, k, a_, b_, bool(a_ and b_ and type(x[k]) is type(y[k])),
                                bool(a_ and b_ and repr(x[k]) == repr(y[k]))))
            for k in x.keys() & y.keys():
                strip_audit(x[k], y[k], path_ + "/" + k, out)
        elif isinstance(x, list) and isinstance(y, list):
            for i, (u, v) in enumerate(zip(x, y)):
                strip_audit(u, v, f"{path_}[{i}]", out)

    AUD = []
    for rel in sorted(fa):
        if rel.endswith(".jsonl"):
            A = [json.loads(x) for x in open(os.path.join(ra, rel), encoding="utf-8") if x.strip()]
            B = [json.loads(x) for x in open(os.path.join(rb, rel), encoding="utf-8") if x.strip()]
        elif rel.endswith(".json"):
            A = json.load(open(os.path.join(ra, rel), encoding="utf-8"))
            B = json.load(open(os.path.join(rb, rel), encoding="utf-8"))
        else:
            continue
        strip_audit(A, B, rel, AUD)
    au = [t for t in AUD if t[1] != "meminfo_source"]       # meminfo_source＝post 独有（r3 有意差异已登记·本核剔）
    ck("r5-eq[strip 剔键存在性对称·pre↔post]", "r5-eq", len(au) > 0 and all(t[2] == t[3] for t in au),
       f"剔键位 {len(AUD)}（meminfo_source post 独有 {sum(1 for t in AUD if t[1] == 'meminfo_source' and not t[2] and t[3])}）·不对称位={[(t[0], t[1]) for t in au if t[2] != t[3]][:4]}", raw=None)
    ck("r5-eq[strip 剔键类型全等·pre↔post]", "r5-eq", all(t[4] for t in au),
       f"类型不等位={[(t[0], t[1]) for t in au if not t[4]][:4]}", raw=None)
    _RUNVar = ("ts", "ts_start", "ts_end", "wall_s", "load_s", "disk_b", "mem_available_b", "avail_cap_b", "base_dir", "credit_ledger_ref")   # 随运行而异类（时标/计时/宿主/路径＝STRIP_CLS 路径类含 credit_ledger_ref·首跑值不等 2 位实读后归位）
    vt = {}
    for t in au:
        vt.setdefault(t[1], [0, 0])[0 if t[5] else 1] += 1
    ck("r5-eq[strip 剔键值对表·值不等位限随运行而异类]", "r5-eq",
       all(t[5] or t[1] in _RUNVar for t in au),
       "值等/不等计数（键:[等,不等]）=" + json.dumps(vt, ensure_ascii=False, sort_keys=True), raw=None)

    import struct                       # noqa: E402

    def fbits(o, acc):
        """float 存储位级收集（IEEE754 double 字节·ts 等剔键后）。"""
        if isinstance(o, float):
            acc.append(struct.pack("<d", o))
        elif isinstance(o, dict):
            for v in o.values():
                fbits(v, acc)
        elif isinstance(o, list):
            for v in o:
                fbits(v, acc)
        return acc

    def led_jsonl(rt):
        return [json.loads(x) for c in (1, 2) for x in open(os.path.join(rt, "out/ledgers", f"credit_ledger_C{c}.jsonl"), encoding="utf-8") if x.strip()]
    fb_a, fb_b = fbits(strip(json.load(open(os.path.join(ra, "out/run_summary.json"), encoding="utf-8"))), []), \
        fbits(strip(json.load(open(os.path.join(rb, "out/run_summary.json"), encoding="utf-8"))), [])
    fl_a, fl_b = fbits(strip(led_jsonl(ra)), []), fbits(strip(led_jsonl(rb)), [])
    ck("r5-eq[float 存储位级·run_summary＋账本 jsonl·pre↔post]", "r5-eq", fb_a == fb_b and fl_a == fl_b,
       f"run_summary float 数 pre {len(fb_a)}／post {len(fb_b)}·账本 {len(fl_a)}／{len(fl_b)}（剔键后 IEEE754 字节逐位）", raw=None)

    def dup_scan(txt):
        """JSON 重复键检出：object_pairs_hook 逐对象收集重复键（r4＝json.loads 默认后者覆盖前者＝不可见）。"""
        found = []

        def hook(pairs):
            seen = set()
            for k, _v in pairs:
                if k in seen:
                    found.append(k)
                seen.add(k)
            return dict(pairs)
        json.loads(txt, object_pairs_hook=hook)
        return sorted(set(found))

    def dups(path_):
        txt = open(path_, encoding="utf-8").read()
        recs = txt.splitlines() if path_.endswith(".jsonl") else [txt]
        return sorted({k for r_ in recs if r_.strip() for k in dup_scan(r_)})
    self_dup = dup_scan('{"a": 1, "a": 2, "b": {"c": 1, "c": 3}}')
    DUPS = {f"{side}:{rel}": dups(os.path.join(rt, rel)) for side, rt in (("pre", ra), ("post", rb))
            for rel in sorted(fa) if rel.endswith((".json", ".jsonl"))}
    ck("r5-eq[JSON 重复键·全产物 0 重复＋检出器自检]", "r5-eq", self_dup == ["a", "c"] and not any(DUPS.values()),
       f"产物 json/jsonl {len(DUPS)} 件·重复键命中={ {k: v for k, v in DUPS.items() if v} }·自检={self_dup}", raw=None)
    rec_b = json.load(open(os.path.join(rb, "out/run_summary.json"), encoding="utf-8"))
    a55 = rec_b["A55"]
    ck("r5-eq[A55 rec 路径=实际落盘·存在性＋samefile]", "r5-eq",
       "WORK/" not in (a55["latest"] + a55["best"]["path"]) and os.path.isfile(a55["latest"]) and os.path.isfile(a55["best"]["path"])
       and os.path.samefile(a55["latest"], os.path.join(rb, "a55_latest", "m152_g3_end_buffers.pt"))
       and os.path.samefile(a55["best"]["path"], os.path.join(rb, "a55_best", "m152_best_effect.pt")),
       f"latest={os.path.relpath(a55['latest'], rb)}·best.path={os.path.relpath(a55['best']['path'], rb)}·arm={a55['best']['arm']}", raw=None)
    _n1 = _call(norm_intent, "r5-self", {"k": [1, 2]}, {"k": [1]})
    _n2 = _call(norm_intent, "r5-self", {"k": 1}, {})
    _n3 = norm_intent("r5-self", {"k": [1, {"z": 2.0}]}, {"k": [1, {"z": 2.0}]})
    ck("r5-eq[norm_intent 长度差/缺键=fail-loud 不遮蔽·自检]", "r5-eq",
       _n1[0] == "exc" and "长度" in _n1[1] and _n2[0] == "exc" and "键集" in _n2[1]
       and _n3 == ({"k": [1, {"z": 2.0}]}, {"k": [1, {"z": 2.0}]}),
       f"嵌套 list 长度差＝{_n1[1][:70]}｜缺键＝{_n2[1][:70]}｜对称样本照归＝{_n3[0] == _n3[1]}", raw=None)

    r2names = [r["case"] for r in json.load(open(R2_REPORT, encoding="utf-8"))["rows"]]
    ck("r3[orig48 例名=r2 报告逐名同]", "r3-meta", [r["case"] for r in ROWS if r["group"] == "orig48"] == r2names, "0 遗漏 0 增删")

    # ---------- (F) G3 分支矩阵 ----------
    def script_patch(mod, losses, kls):
        """forward_loss/kl 脚本化（J3_done 后激活）·loss＝loss×0＋脚本值（保图）·返回恢复函数。"""
        is_cls = hasattr(mod, "ScatterMetrics")
        SM = mod.ScatterMetrics if is_cls else mod
        orig_fl, orig_kl = SM.forward_loss, SM.kl_torch
        st = {"n": 0, "k": 0}

        def active():
            p = os.path.join(mod.OUT, "logs", "m152_progress.jsonl")
            return os.path.isfile(p) and "J3_done" in open(p, encoding="utf-8").read()

        def fl(model, ids):
            out, loss = orig_fl(model, ids)
            if active() and st["n"] < len(losses):
                loss = loss * 0.0 + losses[st["n"]]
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
            SM.forward_loss, SM.kl_torch = (staticmethod(orig_fl), staticmethod(orig_kl)) if is_cls else (orig_fl, orig_kl)
        return restore

    SCEN = [   # (名, [L0, c1..c3, L1, L2, L3, es], [kl_c×3, kl1, kl2, kl3], 预期事件)
        ("S1 u1-f2-s3folded", [1, 1, 1, 1, 1.3, 1.3, 1.3, 1], [0.1] * 3 + [0, 0.05, 0], [("unfold", 1), ("fold", 2), ("no_fire", 3)]),
        ("S2 none×3(opt)", [1, 1, 1, 1, 1, 1, 1, 1], [0.1] * 3 + [0, 0, 0], [("no_fire", 1), ("no_fire", 2), ("no_fire", 3)]),
        ("S3 u1-none-f3", [1, 1, 1, 1, 1.3, 1.3, 1.3, 1], [0.1] * 3 + [0, 0.3, 0.05], [("unfold", 1), ("no_fire", 2), ("fold", 3)]),
        ("S4 u1-none-none", [1, 1, 1, 1, 1.3, 1.3, 1.3, 1], [0.1] * 3 + [0, 0.3, 0.5], [("unfold", 1), ("no_fire", 2), ("no_fire", 3)]),
        ("S5 none-none-u3", [1, 1, 1, 1, 1, 1, 1.5, 1], [0.1] * 3 + [0, 0, 0.5], [("no_fire", 1), ("no_fire", 2), ("unfold", 3)]),
        ("S6 high-theta-none", [1, 1, 1, 1, 1, 1, 1, 1], [0.0, 0.2, 0.4, 0.5, 0.5, 0.5], [("no_fire", 1), ("no_fire", 2), ("no_fire", 3)]),
    ]
    BRANCH = set()
    # ---------- [队494 N1] s3 账面来源核（r3↔r4）・底本潜伏缺陷登记（原「s3 折叠训练步=遥测形状失配」例判据改·例名保持） ----------
    #   〔队491 验收 §二 定谳 2〕s3 折叠态训练步＝forward_loss(train)→eval 前向（r3：_last_y 改写为 eval 形）→backward→ledger
    #   ＝r3/pre 遥测形状失配（train_len≠eval0_len 即崩）・等长亦语义混入 → r4＝账面取训练图成对快照（_train_y×_train_ygrad）。
    PR3G = dict(sk.PREREG, data=dict(sk.PREREG["data"], train_text=["伪自然 habit cell 逐位"]))   # train_len 12＝eval0_len 12
    S2L = ([1] * 8, [0.1] * 3 + [0, 0, 0])          # 分支矩阵 S2＝none×3（s3 折叠训练步·账面 step 4）

    def script_keepgrad(mod, losses, kls):
        """[队494] 压力读数脚本化＝保图（loss＋(脚本值−loss.detach())）→梯度＝真实梯度
        （script_patch＝loss×0＋脚本值＝零梯度→账面 flow 全 0 不可判·r3↔r4 差异不可见）。"""
        is_cls = hasattr(mod, "ScatterMetrics")
        SM = mod.ScatterMetrics if is_cls else mod
        orig_fl, orig_kl = SM.forward_loss, SM.kl_torch
        st = {"n": 0, "k": 0}

        def active():
            p_ = os.path.join(mod.OUT, "logs", "m152_progress.jsonl")
            return os.path.isfile(p_) and "J3_done" in open(p_, encoding="utf-8").read()

        def fl(model, ids):
            out, loss = orig_fl(model, ids)
            if active() and st["n"] < len(losses):
                loss = loss + (float(losses[st["n"]]) - loss.detach())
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
            SM.forward_loss, SM.kl_torch = (staticmethod(orig_fl), staticmethod(orig_kl)) if is_cls else (orig_fl, orig_kl)
        return restore

    def n1_run(mod, tag, prereg, scen, bypass=False):
        root_ = os.path.join(td, "n1_" + tag)
        os.makedirs(root_)
        sk.prep(mod, root_, prereg=prereg)
        rec = {"ledger": [], "fwd": []}
        cls = hasattr(mod, "RunContext")                # pre＝单体 main（有 FoldedHolder・无 RunContext）→仅取异常面（账面捕获腿仅 r3/r4）
        OL, OS = (mod.FoldedHolder.ledger_rows_for_step, mod.RunContext.setup) if cls else (None, None)

        def lg(self, step):
            y = getattr(self, "_train_y", None)          # r4＝训练专用快照 y／r3＝_last_y（账面取用位旁路同记）
            if y is None:
                y = self._last_y
            rec["ledger"].append({"step": step, "n": len(rec["fwd"]),
                                  "y": None if y is None else y.detach().clone(),
                                  "last_y": None if self._last_y is None else self._last_y.detach().clone(),
                                  "gy": None if self._last_ygrad is None else self._last_ygrad[0].detach().clone()})
            if y is not None and self._last_ygrad is not None and step == 4:
                # [队494] 调用时刻同张量对象独立重算（clone/异地址＝向量化归约路径可差末位·0 容差复现须同对象）
                _yy, _gg = y[0].float(), self._last_ygrad[0].float()
                rec["ledger"][-1]["calc"] = sorted((f"r{i}", float((_gg[..., i] * _yy[..., i]).sum())) for i in range(8))
            try:
                return OL(self, step)
            except RuntimeError:
                if not bypass:
                    raise
                return [], []

        def su(self):
            OS(self)
            rec["ctx"] = self
            self.holder.lin.register_forward_hook(lambda m, i, o: rec["fwd"].append((bool(o.requires_grad), o.detach())))
        if cls:
            mod.FoldedHolder.ledger_rows_for_step, mod.RunContext.setup = lg, su
        restore = script_keepgrad(mod, scen[0], scen[1])
        try:
            try:
                quiet(mod.main)
                exc = ("none", "")
            except BaseException as e:                # noqa: BLE001
                exc = (type(e).__name__, str(e)[:110])
        finally:
            restore()
            if cls:
                mod.FoldedHolder.ledger_rows_for_step, mod.RunContext.setup = OL, OS
        led = []
        for c in (1, 2):
            p_ = os.path.join(mod.OUT, "ledgers", f"credit_ledger_C{c}.jsonl")
            if os.path.isfile(p_):
                led += [json.loads(x) for x in open(p_, encoding="utf-8") if x.strip()]
        s4 = [r for r in led if r.get("step") == 4]
        return {"exc": exc, "rec": rec, "led": led,
                "n4": (sum(1 for r in s4 if r["kind"] == "contribution"), sum(1 for r in s4 if r["kind"] == "interaction")),
                "flows": sorted((r["node"], r["amount"]) for r in s4 if r["kind"] == "contribution")}

    def s4cap(res):
        le = [x for x in res["rec"]["ledger"] if x["step"] == 4]
        return (le[0], res["rec"]["fwd"][:le[0]["n"]]) if len(le) == 1 else (None, [])

    def src_ok(res, train):
        le, fw = s4cap(res)
        if le is None or len(fw) < 2:
            return False, "step4 账面调用≠1 或前向日志不足"
        tr, ev = torch.equal(le["y"], fw[-2][1]), torch.equal(le["y"], fw[-1][1])
        note = f"步序尾二元 requires_grad=({fw[-2][0]},{fw[-1][0]})·y=训练前向 y? {tr}·y=eval 前向 y? {ev}·形状 {tuple(le['y'].shape)}·train_len {res['rec']['ctx'].train_ids.shape[1]}／eval0_len {res['rec']['ctx'].eval0.shape[1]}"
        return (tr and not ev) if train else (ev and not tr), note

    mis_pre = n1_run(pre, "pre_mis", sk.PREREG, S2L)["exc"]      # 底本＝不等长折叠 s3 形状失配崩（潜伏缺陷沿·底本 0 触）
    mis_r3 = n1_run(r3, "r3_mis", sk.PREREG, S2L)["exc"]
    p_u = n1_run(post, "post_un", sk.PREREG, S2L)                 # r4 不等长（train 21／eval 12）
    p_e = n1_run(post, "post_eq", PR3G, S2L)                      # r4 等长（12／12）
    r3_e = n1_run(r3, "r3_eq", PR3G, S2L)                         # r3 等长（跑通·y＝eval 前向＝语义混入）
    mis_ok = (mis_pre[0] == mis_r3[0] == "RuntimeError" and "must match" in mis_pre[1]
              and mis_pre[1] == mis_r3[1] and p_u["exc"] == ("none", "") and p_e["exc"] == ("none", ""))
    intent("r3-g3[s3 折叠训练步=遥测形状失配·pre/post 同崩]", "N1 修复（形状失配崩→不崩）", mis_pre, p_u["exc"],
           "〔队494 a〕pre/r3＝崩（底本既有潜伏缺陷·r3 0 修）→r4＝账面取训练图成对快照·不崩·step4 账面 8＋12", mis_ok)
    ck("r3-g3[s3 折叠训练步=遥测形状失配·pre/post 同崩]", "r3-g3", mis_ok,
       f"〔队494 判据改·例名保持〕pre={mis_pre[0]}·{mis_pre[1][:96]}｜r3 同崩={mis_r3[0]}｜r4 不等长={p_u['exc']}·step4 行 {p_u['n4']}", raw=False)
    ck("r4-n1[train_len≠eval0_len·s3 折叠·不崩·账面 step4＝8＋12]", "r4-n1",
       p_u["exc"] == ("none", "") and p_u["n4"] == (8, 12) and len(p_u["rec"]["ctx"].rec["G3"]["steps"]) == 3,
       f"r4={p_u['exc']}·(contribution,interaction)={p_u['n4']}（r3 同景＝{mis_r3[1][:60]}）", raw=False)
    ok_u, nt_u = src_ok(p_u, True)
    ck("r4-n1[train_len≠eval0_len·账面 y 逐位=训练前向 y·≠eval 前向 y]", "r4-n1", ok_u, nt_u, raw=None)
    ck("r4-n1[train_len=eval0_len·s3 折叠·不崩·账面 step4＝8＋12]", "r4-n1",
       p_e["exc"] == ("none", "") and p_e["n4"] == (8, 12) and r3_e["exc"] == ("none", "") and r3_e["n4"] == (8, 12),
       f"r4={p_e['exc']}·{p_e['n4']}｜r3={r3_e['exc']}·{r3_e['n4']}", raw=False)
    ok_e, nt_e = src_ok(p_e, True)
    ck("r4-n1[train_len=eval0_len·账面 y 逐位=训练前向 y·≠eval 前向 y]", "r4-n1", ok_e, nt_e, raw=None)
    ok_r3, nt_r3 = src_ok(r3_e, False)
    ck("r4-n1[r3 同景直证＝账面 y 取自 eval 前向（N1 原状·只读腿）]", "r4-n1", ok_r3, nt_r3, raw=None)
    le_e, fw_e = s4cap(p_e)
    ck("r4-n1[eval 前向 0 触账面快照·_last_y 语义位沿 r3]", "r4-n1",
       fw_e[-1][0] is False and torch.equal(le_e["last_y"], fw_e[-1][1]) and not torch.equal(le_e["last_y"], le_e["y"]),
       f"账面调用时刻 _last_y=eval 前向 y（沿 r3 覆写语义）={torch.equal(le_e['last_y'], fw_e[-1][1])}·训练快照 y≠_last_y={not torch.equal(le_e['last_y'], le_e['y'])}", raw=None)

    def recompute(res):            # 调用时刻同张量对象独立重算值（lg 内·账面取用面之外的第二算路）
        le, _ = s4cap(res)
        return le.get("calc", [])
    rc_e, rc_u, rc_3 = recompute(p_e), recompute(p_u), recompute(r3_e)
    ck("r4-n1[账面行独立重算复现·r4=训练 y×训练 gy／r3=eval y×训练 gy]", "r4-n1",
       rc_e == p_e["flows"] and rc_u == p_u["flows"] and rc_3 == r3_e["flows"],
       f"r4 等长 {len(rc_e)} 行复现={rc_e == p_e['flows']}·r4 不等长={rc_u == p_u['flows']}·r3 等长={rc_3 == r3_e['flows']}", raw=None)
    dif = rc_e != rc_3 and [n for n, _ in rc_e] == [n for n, _ in rc_3]
    intent("r4-n1[S2 等长景·账面 step4 flow 值]", "N1 修复（账面行值变：r3 eval y×训练 gy→r4 训练 y×训练 gy）", rc_3, rc_e,
           "〔队494 a〕遥测/账面面有意差异（机制面 0 改＝mech_face_r3_r4 另证）", dif)
    ck("r4-n1[S2 等长景·账面 step4 flow 值 r3≠r4（有意差异登记）]", "r4-n1", dif,
       f"8 行 flow r3↔r4 不等行数={sum(a != b for (_, a), (_, b) in zip(rc_3, rc_e))}", raw=None)
    r3d, _, _ = run_main(r3, os.path.join(td, "r3default_n1"))        # (I) 段已占 r3default 名

    def ledk(root_):
        out_ = []
        for c in (1, 2):
            out_ += [strip(json.loads(x)) for x in open(os.path.join(root_, "out", "ledgers", f"credit_ledger_C{c}.jsonl"), encoding="utf-8") if x.strip()]
        return canon(out_)
    ck("r4-n1[默认成功轨迹账面 jsonl r3↔r4 逐位同（ts 剔·g2 步序 0 波及）]", "r4-n1",
       ledk(r3d) == ledk(rb) and '"step": 4' not in ledk(rb), f"行数 r3={ledk(r3d).count('\"kind\"')}／r4={ledk(rb).count('\"kind\"')}", raw=None)

    def full_products(r_a, r_b, o_a, e_a, o_b, e_b, case):
        """[队512 f] G3 分支全产物对表（〔队495〕Q kimi:N5／deepseek:N7・N8・P5）：文件集/目录集/JSONL 行数＋逐文件
        （pt 逐位・jsonl/json 规范串含有意差异规范化・norm_intent fail-loud 不遮蔽・其余字节）＋stdout 全行＋stderr → (ok, 明细)。"""
        f_a, d_a, l_a = sk.tree(r_a)
        f_b, d_b, l_b = sk.tree(r_b)
        det = {"file-set": f_a == f_b, "dirs": d_a == d_b, "lines": l_a == l_b, "files": {}}
        ok = det["file-set"] and det["dirs"] and det["lines"]
        for rel in sorted(f_a & f_b):
            pa_, pb_ = os.path.join(r_a, rel), os.path.join(r_b, rel)
            if rel.endswith(".pt"):
                e = eq(torch.load(pa_, weights_only=False), torch.load(pb_, weights_only=False))
            elif rel.endswith(".jsonl"):
                A = [json.loads(x) for x in open(pa_, encoding="utf-8") if x.strip()]
                B = [json.loads(x) for x in open(pb_, encoding="utf-8") if x.strip()]
                if len(A) != len(B):
                    e = "LEN"
                else:
                    try:
                        A2, B2 = norm_intent(case + "|" + rel, A, B)
                        e = canon([strip(x) for x in A2]) == canon([strip(x) for x in B2])
                    except RuntimeError as ex:        # noqa: BLE001  norm_intent fail-loud＝不遮蔽（明细登记）
                        e = "RAISE:" + str(ex)[:70]
            elif rel.endswith(".json"):
                A, B = strip(json.load(open(pa_, encoding="utf-8"))), strip(json.load(open(pb_, encoding="utf-8")))
                try:
                    _, B2 = norm_intent(case + "|" + rel, A, B)
                    e = canon(A) == canon(B2)
                except RuntimeError as ex:             # noqa: BLE001
                    e = "RAISE:" + str(ex)[:70]
            else:
                e = open(pa_, "rb").read() == open(pb_, "rb").read()
            det["files"][rel] = e
            ok = ok and (e is True)
        sa_, sb_ = o_a.strip().splitlines(), o_b.strip().splitlines()
        try:
            _, Bf = norm_intent(case + "|stdout", strip(json.loads(sa_[-1])), strip(json.loads(sb_[-1])))
            det["stdout"] = (sa_[:-1] == sb_[:-1]) and canon(strip(json.loads(sa_[-1]))) == canon(Bf)
        except Exception as ex:                        # noqa: BLE001
            det["stdout"] = "RAISE:" + str(ex)[:70]
        det["stderr"] = (e_a == e_b)
        return ok and det["stdout"] is True and det["stderr"], det

    PREREG_G3 = dict(sk.PREREG, data=dict(sk.PREREG["data"], train_text=["伪自然 habit cell 逐位"]))   # train_len 12＝eval0 12＝遥测形状对齐（分支矩阵可跑的 stub 参数化）
    for name, losses, kls, expect in SCEN:
        res, roots, so = {}, {}, {}
        for tag, mod in (("pre", pre), ("post", post)):
            root_ = os.path.join(td, "g3_" + name.split()[0] + "_" + tag)
            os.makedirs(root_)
            sk.prep(mod, root_, prereg=PREREG_G3)
            restore = script_patch(mod, [torch.tensor(float(x)) for x in losses], kls)
            buf_, err_ = io.StringIO(), io.StringIO()
            roots[tag] = root_
            try:
                with contextlib.redirect_stdout(buf_), contextlib.redirect_stderr(err_):
                    mod.main()                       # [队512] quiet 改显式捕获＝stdout/stderr 入全产物对表
                res[tag] = json.load(open(os.path.join(mod.OUT, "run_summary.json"), encoding="utf-8"))["G3"]
            finally:
                restore()
                so[tag] = (buf_.getvalue(), err_.getvalue())
        ev = [(e["event"], e["step"]) for e in res["post"]["switch_events"]]
        acts = [(s["step"], s["action"], s.get("opt_step")) for s in res["post"]["steps"]]
        BRANCH.update(a for _, a, _ in acts)
        A_, B_ = norm_intent(f"r3-g3[{name}]", strip(res["pre"]), strip(res["post"]))   # [队494] runnable_meta 有意差异规范化后逐位
        ck(f"r3-g3[{name}]", "r3-g3", eq(A_, B_) and ev == expect, f"事件={ev}·(step,action,opt_step)={acts}")
        fok, fdet = full_products(roots["pre"], roots["post"], so["pre"][0], so["pre"][1], so["post"][0], so["post"][1], f"r3-g3[{name}]")
        ck(f"r5-eq[G3 全产物·{name}]", "r5-eq", fok, json.dumps(fdet, ensure_ascii=False)[:240], raw=None)   # [队512 f] G3 分支下完整文件集/CELL_NULL/G4/ES_CELL/A55/stdout
    ck("r3-g3[分支命中登记]", "r3-g3", {"none", "UNFOLD", "FOLD", "UNFOLD_(cell_osc_watch)"} <= BRANCH,
       f"命中 action 集={sorted(BRANCH)}·opt_step T/F 双态见上列")

    # ---------- (I) 同 OUT 重复运行隔离 ----------
    # (i) pre/r2：同一 OUT 连跑两次＝追加写＋registry append-only 判死（危害实证·非等价声明）
    for tag, mod in (("pre", pre), ("r2", r2)):
        root_ = os.path.join(td, "dup_" + tag)
        os.makedirs(root_)
        sk.prep(mod, root_)
        quiet(mod.main)
        second = _call(quiet, mod.main)          # 第二跑（同 OUT）
        n2 = sum(1 for x in open(os.path.join(mod.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip())
        ck(f"r3[same-OUT×2·{tag}=旧产物混入/判死]", "r3-isolate",
           n2 > EXPECTED_LINES["out/logs/m152_progress.jsonl"] or second[0] == "exc",
           f"{tag} 同 OUT 第二跑＝{second[0]}·{second[1][:90]}·progress 行数 {n2}（追加写·旧产物混入危害实证）", raw=None)
    for n in ("OUT", "PT_DIR", "A55_LATEST", "A55_BEST"):
        setattr(post, n, None)             # 清显式覆写→r3 缺省径
    root_ = os.path.join(td, "r3default")
    os.makedirs(root_)
    sk.prep(post, root_, set_out=False)
    outs = [quiet(post.main) or post.OUT for _ in range(2)]
    ls = [sum(1 for x in open(os.path.join(o, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip()) for o in outs]
    ck("r3[同 WORKDIR×2=每运行独立子目录]", "r3-isolate",
       outs[0] != outs[1] and ls == [13, 13] and os.path.commonpath(outs) == os.environ["MVP152_WORKDIR"],
       f"run_id={os.path.basename(os.path.dirname(outs[0]))}／{os.path.basename(os.path.dirname(outs[1]))}·progress 行 {ls}", raw=None)
    root_ = os.path.join(td, "r3env")
    os.makedirs(root_)
    sk.prep(post, root_)                  # 显式位＝照用
    quiet(post.main)
    second = _call(quiet, post.main)
    n3 = sum(1 for x in open(os.path.join(post.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip())
    refused = second[0] == "exc" and "RESUME_REFUSED" in second[1] and n3 == 13
    ck("r3[显式 OUT×2=同 OUT 复用·0 隔离如实列]", "r3-isolate", refused,
       f"显式覆写＝照用（0 隔离自担）〔队525 d 判据改・例名保持〕·第二跑＝{second[1][:80]}·progress 行 {n3}（0 追加）", raw=None)
    intent("r3[显式 OUT×2=同 OUT 复用·0 隔离如实列]", "拒绝续跑门（中断续跑语义＝拒绝续跑）",
           "r5＝第二跑追加写至 registry 重注册判死（progress 行 >13）", "r6＝setup 首位 RESUME_REFUSED・progress 行 13",
           "〔队525 d〕案头可补实质缺陷 (d) 补闭（kimi N6）＝有意差异（机制面 0 改＝mech_face_r5_r6 另证）", refused)
    # [队525 d] G2 中断后同显式 OUT 重入（r5↔r6 对照腿）：r5＝追加写（旧产物混入可致）・r6＝setup 首位拦・产物面 0 变
    res_ = {}
    for tag_, mod_ in (("r5", prev), ("r6", post)):
        root_ = os.path.join(td, "resume_" + tag_)
        os.makedirs(root_)
        sk.prep(mod_, root_)
        og_ = mod_.GridArms.g2
        mod_.GridArms.g2 = lambda self: (_ for _ in ()).throw(RuntimeError("injected-interrupt-g2"))
        first = _call(quiet, mod_.main)
        mod_.GridArms.g2 = og_
        snap_ = sk.tree(root_)
        again = _call(quiet, mod_.main)
        n_ = sum(1 for x in open(os.path.join(mod_.OUT, "logs", "m152_progress.jsonl"), encoding="utf-8") if x.strip())
        res_[tag_] = (first, again, sk.tree(root_) == snap_, n_)
    ok_r6 = (res_["r6"][0][0] == "exc" and "injected-interrupt-g2" in res_["r6"][0][1] and res_["r6"][1][0] == "exc"
             and "RESUME_REFUSED" in res_["r6"][1][1] and res_["r6"][2])
    ck("r6-eq[拒绝续跑·G2 中断后同显式 OUT 重入＝r6 setup 首位 fail-loud・产物面 0 追加 0 删]", "r6-eq", ok_r6,
       f"r6＝中断 {res_['r6'][0][0]}（progress 行 {res_['r6'][3]}）→重入 {res_['r6'][1][1][:70]}·产物面不变={res_['r6'][2]}", raw=None)
    ck("r6-eq[拒绝续跑·r5 对照腿＝同景重入后产物面变（追加写）＝r5↔r6 有意差异实证]", "r6-eq",
       res_["r5"][0][0] == "exc" and not res_["r5"][2],
       f"r5＝中断 {res_['r5'][0][0]}→重入 {res_['r5'][1][1][:70]}·产物面变={not res_['r5'][2]}（progress 行 {res_['r5'][3]}）", raw=None)
    intent("r6-eq[拒绝续跑·G2 中断后同显式 OUT 重入]", "拒绝续跑门（中断续跑语义＝拒绝续跑）",
           f"r5＝重入 {res_['r5'][1][0]}・产物面变={not res_['r5'][2]}", f"r6＝重入 {res_['r6'][1][0]}・RESUME_REFUSED・产物面不变",
           "〔队525 d〕案头可补实质缺陷 (d)（kimi N6）＝有意差异（机制面 0 改）", ok_r6)

    # ---------- [队525 a] prestrc 注入异常原子（r5↔r6 对照腿・〔队513〕kimi N1「新引入」・〔队524〕X:N:1） ----------
    def _pre_state(mod_):
        return (mod_.ca, mod_.esc, sys.modules.get("cell_alpha"), sys.modules.get("es_cell"), list(sys.path), mod_.PRESTRC)
    pre_res = {}
    for tag_, mod_ in (("r5", prev), ("r6", post)):
        cp_ = os.path.join(td, "badpre_" + tag_)
        os.makedirs(cp_)
        shutil.copy(os.path.join(sk.PKG, "prestrc150", "cell_alpha.py"), os.path.join(cp_, "cell_alpha.py"))
        open(os.path.join(cp_, "es_cell.py"), "w", encoding="utf-8").write("raise RuntimeError('bad-es-cell-import')\n")
        before = _pre_state(mod_)
        res = _call(mod_.RunContext, cp_)                      # RunContext(prestrc=cp_)＝位置参首位
        after = _pre_state(mod_)
        pre_res[tag_] = {"res": res, "all_kept": before == after, "ca_kept": after[0] is before[0], "esc_kept": after[1] is before[1],
                        "mod_ca_kept": after[2] is before[2], "mod_esc_kept": after[3] is before[3],
                        "path_kept": after[4] == before[4], "prestrc_kept": after[5] == before[5]}
    a6, a5 = pre_res["r6"], pre_res["r5"]
    ck("r6-eq[prestrc 注入异常原子·坏 es_cell.py→旧 ca/esc・sys.modules・sys.path・PRESTRC 全保留 0 半重绑]", "r6-eq",
       a6["res"][0] == "exc" and "prestrc 注入重装失败" in a6["res"][1] and all(
           a6[k] for k in ("all_kept", "ca_kept", "esc_kept", "mod_ca_kept", "mod_esc_kept", "path_kept", "prestrc_kept")),
       f"r6＝{a6['res'][1][:90]}｜state_kept={a6['all_kept']}", raw=None)
    ck("r6-eq[prestrc 注入异常・r5 对照腿＝半重绑（ca 已换新・esc 仍旧・sys.modules es_cell 残缺・sys.path 残留）＝kimi N1 实证]", "r6-eq",
       a5["res"][0] == "exc" and not a5["ca_kept"] and a5["esc_kept"] and not a5["mod_esc_kept"] and not a5["path_kept"] and a5["prestrc_kept"],
       f"r5＝{a5['res'][1][:70]}｜ca_kept={a5['ca_kept']}·esc_kept={a5['esc_kept']}·mod_es_kept={a5['mod_esc_kept']}·path_kept={a5['path_kept']}", raw=None)
    intent("r6-eq[prestrc 注入异常原子]", "prestrc 注入重载异常原子（半重绑→旧态全保留）",
           f"r5＝ca 换新 {not a5['ca_kept']}・sys.modules es_cell 残缺 {not a5['mod_esc_kept']}・sys.path 残留 {not a5['path_kept']}",
           "r6＝旧态全保留（ca/esc・sys.modules・sys.path・PRESTRC）",
           "〔队525 a〕案头可补实质缺陷 (a)（kimi N1・队524 X:N:1）＝有意差异（机制面 0 改＝mech_face_r5_r6 另证）", a6["all_kept"])
    for tag_ in ("r5", "r6"):                                   # 对照腿现场复位（r5 腿 sys.path 位・sys.modules 残留→PRESTRC 现行件）
        p_ = os.path.join(td, "badpre_" + tag_)
        if p_ in sys.path:
            sys.path.remove(p_)
    for n_ in ("cell_alpha", "es_cell"):
        sys.modules.pop(n_, None)
    import cell_alpha as _ca0, es_cell as _es0                  # noqa: E402,F401

    # ---------- [队525 b] JsonlWriter 关闭・序列化失败・并发（r5↔r6 对照腿・kimi N4） ----------
    import threading                                           # noqa: E402
    jw = {}
    for tag_, mod_ in (("r5", prev), ("r6", post)):
        p_ = os.path.join(td, "jw_" + tag_)
        os.makedirs(p_)
        f_ = os.path.join(p_, "l.jsonl")
        w_ = mod_.JsonlWriter(f_, {"h": 1})
        r_ = {"ok1": _call(w_.write, {"a": 1}), "ser": _call(w_.write, {"x": {1, 2}}), "ok2": _call(w_.write, {"b": 2})}
        r_["lines_after_ser"] = len([x for x in open(f_, encoding="utf-8").read().split("\n") if x.strip()])
        if hasattr(w_, "close"):
            r_["close1"], r_["close2"], r_["w_closed"] = _call(w_.close), _call(w_.close), _call(w_.write, {"c": 3})
            r_["closed"] = w_.closed
        else:                                                  # r5＝无 close API（裸句柄关・已关闭写＝ValueError）
            r_["close1"], r_["close2"] = _call(w_.f.close), _call(w_.f.flush)
            r_["w_closed"] = _call(w_.write, {"c": 3})
            r_["closed"] = w_.f.closed
        pt_ = os.path.join(p_, "t.jsonl")
        w2_ = mod_.JsonlWriter(pt_)
        bar = threading.Barrier(2)

        def _run(t):
            bar.wait()
            for i in range(200):
                w2_.write({"t": t, "i": i})
        th = [threading.Thread(target=_run, args=(t,)) for t in (0, 1)]
        [t.start() for t in th]
        [t.join() for t in th]
        ls_ = [x for x in open(pt_, encoding="utf-8").read().split("\n") if x.strip()]
        try:
            objs_ = [json.loads(x) for x in ls_]
            r_["conc"] = (len(ls_), len({(o["t"], o["i"]) for o in objs_}))
        except Exception as e:                                 # noqa: BLE001
            r_["conc"] = (len(ls_), "badjson:" + type(e).__name__)
        (w2_.close if hasattr(w2_, "close") else w2_.f.close)()
        jw[tag_] = r_
    b6, b5 = jw["r6"], jw["r5"]
    ck("r6-eq[JsonlWriter·序列化失败 0 半行・close 幂等・已关闭写 fail-loud・双线程 400 行完整]", "r6-eq",
       b6["ok1"][0] == "ok" and b6["ser"][0] == "exc" and b6["ser"][1].startswith("TypeError") and b6["lines_after_ser"] == 3 and b6["ok2"][0] == "ok"
       and b6["close1"][0] == "ok" and b6["close2"][0] == "ok" and b6["closed"] and b6["w_closed"][0] == "exc" and "已关闭" in b6["w_closed"][1]
       and b6["conc"] == (400, 400),
       f"ser={b6['ser'][0]}·lines={b6['lines_after_ser']}·closed={b6['closed']}·w_closed={b6['w_closed'][1][:60]}·conc={b6['conc']}", raw=None)
    ck("r6-eq[JsonlWriter·r5↔r6 成功写字节面同（header＋2 行＝3 行・序列化失败同 0 半行）・并发行数同]", "r6-eq",
       b5["lines_after_ser"] == 3 and b5["conc"][0] == b6["conc"][0] and b5["ser"][0] == "exc" and b5["ser"][1].startswith("TypeError"),
       f"r5 lines={b5['lines_after_ser']}·ser={b5['ser'][1][:30]}·conc={b5['conc']}｜r6 conc={b6['conc']}", raw=None)
    intent("r6-eq[JsonlWriter·关闭语义与异常后状态]", "JsonlWriter API 新增（close/上下文管理器/closed・置病）＋已关闭写异常类型",
           f"r5＝无 close API・已关闭写 {b5['w_closed'][0]}:{b5['w_closed'][1][:30]}", f"r6＝close 幂等・已关闭写 {b6['w_closed'][1][:50]}",
           "〔队525 b〕案头可补实质缺陷 (b)（kimi N4）＝健壮性面有意差异（成功轨迹字节面 0 变＝orig48/r3-jsonl 同证・机制面 0 改）",
           b6["closed"] and b6["w_closed"][0] == "exc")

    # ---------- [队525 c] 退化词表门（r5↔r6 对照腿・kimi N5） ----------
    ol_ = sk.TokStub.__len__
    vo = {}
    try:
        sk.TokStub.__len__ = lambda self: 1                     # 单 token 词表（分词器维）
        for tag_, mod_ in (("r5", prev), ("r6", post)):
            root_ = os.path.join(td, "vocab1_" + tag_)
            os.makedirs(root_)
            sk.prep(mod_, root_)
            res = _call(quiet, mod_.main)
            vo["single_" + tag_] = (res[0], res[1][:70], sk.LMStub.n_fwd)
        vo["ce_v1"] = (float(prev.ScatterMetrics.batch_ce(torch.randn(1, 3, 1), torch.zeros(1, 3, dtype=torch.long))),
                       float(post.ScatterMetrics.batch_ce(torch.randn(1, 3, 1), torch.zeros(1, 3, dtype=torch.long))))
        sk.TokStub.__len__ = ol_
        # token id 越界：V_out 经 get_output_embeddings 注入可得＝97・分词器产 id∈[98,193]（全越界）
        oe_ = getattr(sk.LMStub, "get_output_embeddings", None)
        sk.LMStub.get_output_embeddings = lambda self: types.SimpleNamespace(weight=self.proj)
        oc_ = sk.TokStub.__call__
        sk.TokStub.__call__ = lambda self, t, truncation=True, max_length=64, return_tensors=None: types.SimpleNamespace(
            input_ids=torch.tensor([[(7 + 131 * ord(c)) % (sk.VS - 1) + 1 + sk.VS for c in t][:max_length]]))
        for tag_, mod_ in (("r5", prev), ("r6", post)):
            root_ = os.path.join(td, "voob_" + tag_)
            os.makedirs(root_)
            sk.prep(mod_, root_)
            res = _call(quiet, mod_.main)
            vo["oor_" + tag_] = (res[0], res[1][:70], sk.LMStub.n_fwd)
        sk.TokStub.__call__ = oc_
        if oe_ is None:
            del sk.LMStub.get_output_embeddings
        else:
            sk.LMStub.get_output_embeddings = oe_
    finally:
        sk.TokStub.__len__ = ol_
    s5, s6 = vo["single_r5"], vo["single_r6"]
    ck("r6-eq[退化词表门·单 token 词表→启动链 fail-loud（fresh-eval 前向前＝0 前向）]", "r6-eq",
       s6[0] == "exc" and "DEGENERATE_VOCAB_SINGLE" in s6[1] and s6[2] == 0, f"r6＝{s6[1][:80]}·n_fwd={s6[2]}", raw=None)
    ck("r6-eq[退化词表门·batch_ce V=1＝CE 恒 0（r5/r6 同值＝batch_ce 自身 0 改实证）]", "r6-eq",
       vo["ce_v1"] == (0.0, 0.0), f"r5={vo['ce_v1'][0]}·r6={vo['ce_v1'][1]}", raw=None)
    intent("r6-eq[退化词表门·单 token 词表]", "退化词表门（静默放行→启动链 fail-loud）",
           f"r5＝main {s5[0]}（len(tok)=1 静默放行・stub 前向维未随 len 变＝仅证放行）", "r6＝DEGENERATE_VOCAB_SINGLE・0 前向",
           "〔队525 c〕案头可补实质缺陷 (c)（kimi N5）＝有意差异（batch_ce/forward_loss 自身 0 改＝机制面守正）",
           s5[0] != "exc" and s6[0] == "exc")
    o5, o6 = vo["oor_r5"], vo["oor_r6"]
    ck("r6-eq[退化词表门·token id 越界→前置 fail-loud（r5＝IndexError 于首次前向）]", "r6-eq",
       o6[0] == "exc" and "DEGENERATE_VOCAB_IDS_OOR" in o6[1] and o6[2] == 0 and o5[0] == "exc" and "IndexError" in o5[1],
       f"r5＝{o5[1][:50]}·n_fwd={o5[2]}｜r6＝{o6[1][:60]}·n_fwd={o6[2]}", raw=None)
    intent("r6-eq[退化词表门·token id 越界]", "退化词表门（torch 自身 IndexError／CUDA device assert→前置 fail-loud）",
           f"r5＝{o5[1][:40]}", "r6＝DEGENERATE_VOCAB_IDS_OOR", "〔队525 c〕同上＝有意差异（机制面 0 改）", o6[0] == "exc")

    # ---------- (D) 启动失败面 9 类＋训练判死 4 类 ----------
    def sp_wgrad(m):
        ob = torch.Tensor.backward

        def bw(self, *a, **k):
            ob(self, *a, **k)
            sk.LMStub.last.model.layers[sk.L_N - 1].mlp.down_proj.weight.grad = None
        torch.Tensor.backward = bw
        return lambda: setattr(torch.Tensor, "backward", ob)

    def sp_g1nan(m):
        sk.LMStub.nan_after_seq = 15
        return lambda: setattr(sk.LMStub, "nan_after_seq", None)

    def sp_g2nan(m):
        is_cls = hasattr(m, "ScatterMetrics")
        SM = m.ScatterMetrics if is_cls else m
        ofl = SM.forward_loss
        st = {"n": 0}

        def fl(model, ids):
            out, loss = ofl(model, ids)
            st["n"] += 1
            if 5 <= st["n"] <= 8:
                loss = loss * float("nan")
            return out, loss
        SM.forward_loss = staticmethod(fl)
        return lambda: setattr(SM, "forward_loss", staticmethod(ofl) if is_cls else ofl)

    def sp_bufs(m):
        tr = m.FoldedHolder.trainable
        m.FoldedHolder.trainable = lambda self: tr(self)[:-1]
        return lambda: setattr(m.FoldedHolder, "trainable", tr)

    def sp_cpufull(m):
        og = os.path.getsize
        ob = builtins.open
        os.path.getsize = lambda p: 10 ** 12 if str(p).endswith("model.safetensors") else og(p)   # 估算需≈2 TB
        builtins.open = lambda p, *a, **k: io.StringIO("MemAvailable:       1024 kB\n") if str(p) == "/proc/meminfo" else ob(p, *a, **k)
        return lambda: (setattr(os.path, "getsize", og), setattr(builtins, "open", ob))

    def sp_g1inf(m):                                 # G1 step1 loss=inf（loss 非有限分项・NaN 例另在 train-g1-nonfinite）
        is_cls = hasattr(m, "ScatterMetrics")
        SM = m.ScatterMetrics if is_cls else m
        ofl = SM.forward_loss
        st = {"n": 0}

        def fl(model, ids):
            out, loss = ofl(model, ids)
            st["n"] += 1
            if st["n"] == 1:
                loss = loss * float("inf")
            return out, loss
        SM.forward_loss = staticmethod(fl)
        return lambda: setattr(SM, "forward_loss", staticmethod(ofl) if is_cls else ofl)

    def sp_g2bgrad(m):                               # G2 buffer.grad=NaN（梯度非有限分项・loss 有限）
        obw = torch.Tensor.backward

        def bw(self, *a, **k):
            obw(self, *a, **k)
            lm = sk.LMStub.last
            b = dict(lm.named_buffers()).get("habit_cell_carrier_1")
            if b is not None and b.grad is not None:
                b.grad.fill_(float("nan"))
        torch.Tensor.backward = bw
        return lambda: setattr(torch.Tensor, "backward", obw)

    def sp_ledger(m):                                # 主链账本写盘 OSError（原样外抛 0 吞）
        ocb = m.ca.CreditLedger.contribution

        def cb(*a, **k):
            raise OSError("injected-ledger-write-512")
        m.ca.CreditLedger.contribution = cb
        return lambda: setattr(m.ca.CreditLedger, "contribution", ocb)

    FAULTS = [
        ("prereg-missing", lambda m, r: setattr(m, "PREREG_PATH", os.path.join(r, "nope.json")), None),
        ("prereg-sha-drift", lambda m, r: setattr(m, "PREREG_SHA16_PIN", "0000000000000000"), None),
        ("prereg-mtime", lambda m, r: os.utime(m.PREREG_PATH, (m.START_TS + 600, m.START_TS + 600)), None),
        ("device-invalid", lambda m, r: setattr(m, "DEVICE", "tpu"), None),
        ("cuda-unavailable", lambda m, r: setattr(m, "DEVICE", "cuda"), None),
        ("base-dir-unset", lambda m, r: setattr(m, "BASE_DIR", None), None),
        ("base-dir-missing-file", lambda m, r: os.remove(os.path.join(m.BASE_DIR, "config.json")), None),
        ("base-sha-drift", lambda m, r: setattr(m, "BASE_SHA16_PIN", "0000000000000000"), None),
        ("fresh-ce-nonfinite", lambda m, r: setattr(sk.LMStub, "nan_after_seq", 0), None),
        ("train-g1-wgrad-none", None, sp_wgrad),
        ("train-g1-nonfinite", None, sp_g1nan),
        ("train-g2-nonfinite", None, sp_g2nan),
        ("train-bufs-not-4", None, sp_bufs),
        ("cpu-full-load-infeasible", None, sp_cpufull),          # [队512 e] 以下 4 位＝〔队495〕Q kimi:N2/N3・deepseek:N2/N3/N8・P2 负例分项
        ("train-g1-inf-loss", None, sp_g1inf),
        ("train-g2-buffer-grad-nonfinite", None, sp_g2bgrad),
        ("main-ledger-write-failure", None, sp_ledger),
    ]
    for tag, fault, special in FAULTS:
        got = {}
        for side, mod in (("pre", pre), ("post", post)):
            root_ = os.path.join(td, f"f_{tag}_{side}")
            os.makedirs(root_)
            sk.prep(mod, root_)
            undo = special(mod) if special else fault(mod, root_)
            try:
                try:
                    quiet(mod.main)
                    exc = ("none", "")
                except BaseException as e:                # noqa: BLE001
                    exc = (type(e).__name__, str(e).replace(root_, "<root>"))
            finally:
                sk.LMStub.nan_after_seq = None
                if undo:
                    undo()
            f_, d_, l_ = sk.tree(root_)
            got[side] = (exc, f_, d_, l_)
        ea, eb = got["pre"], got["post"]
        if tag == "prereg-missing":
            note = "〔队490 c〕r3 缺位核前移＝RuntimeError fail-loud 文案（pre＝FileNotFoundError·该文案分支在 pre/r2 不可达）"
            ok = ea[0][0] == "FileNotFoundError" and eb[0][0] == "RuntimeError" and "预注册件缺位" in eb[0][1] \
                and ea[1:] == eb[1:]
            intent(f"r3-fail[{tag}]", "异常类型/文案", ea[0], eb[0], note, ok)
            ck(f"r3-fail[{tag}]", "r3-fail", ok, f"pre={ea[0][0]}·post={eb[0][1][:70]}·产物面同={ea[1:] == eb[1:]}", raw=False)
        else:
            ck(f"r3-fail[{tag}]", "r3-fail", ea == eb, f"异常={ea[0][0]}·{ea[0][1][:88]}·产物件数 {len(ea[1])}", raw=ea == eb)

# ---------- (L) j1 状态恢复·段序前置·rec 别名（r2 vs r3） ----------
with tempfile.TemporaryDirectory() as td:
    def holder_state(ctx):
        h = ctx.holder
        return {"folded": h.folded, "mode": h.mode, "rows_delta": None if h.rows_delta is None else float(h.rows_delta.abs().sum()),
                "carrier_3": float(ctx.model.get_buffer("habit_cell_carrier_3").abs().sum()),
                "steps": [float(c["step"].abs().sum()) for _, c in sorted(h.cells.items()) if not c["empty"]]}

    def build(mod, tag):
        root_ = os.path.join(td, "L_" + tag)
        os.makedirs(root_)
        sk.prep(mod, root_)
        return sk.to_g2(mod)

    # L1 成功路径：r3 j1 毕状态＝调用前·J_CELL_1 r2↔r3 逐位
    c2, _, p2, _ = build(r2, "r2ok")
    c3, _, p3, _ = build(post, "r3ok")
    s0 = holder_state(c3)
    quiet(p2.j1); quiet(p3.j1)
    ck("r3[j1 毕状态=调用前]", "r3-j1", holder_state(c3) == s0, str(holder_state(c3)))
    ck("r3[J_CELL_1 r2↔r3 逐位]", "r3-j1", eq(strip(c2.rec["J_CELL_1"]), strip(c3.rec["J_CELL_1"])), "成功轨迹读数 0 变")
    # L2 初态 unfolded：r2 跑完（原值 0 保存＝末态无条件 True·真束扰动 0 进前向＝D 退化）·r3 fail-loud
    c2b, _, p2b, _ = build(r2, "r2unf")
    c2b.holder.folded = False
    quiet(p2b.j1)
    r2_end = (c2b.holder.folded, c2b.rec["J_CELL_1"]["real_bundle"]["mean_D"])
    c3b, _, p3b, _ = build(post, "r3unf")
    c3b.holder.folded = False
    try:
        quiet(p3b.j1)
        e3 = ("none", "")
    except RuntimeError as e:
        e3 = (type(e).__name__, str(e))
    ck("r3[j1 初态 unfolded=fail-loud]", "r3-j1", e3[0] == "RuntimeError" and "holder.folded" in e3[1],
       f"r2＝跑完·末态 folded={r2_end[0]}·real mean_D={r2_end[1]}（r2 成功态 mean_D={c2.rec['J_CELL_1']['real_bundle']['mean_D']}）·r3={e3[1][:70]}", raw=False)
    # L3 异常注入（伪束单成员第 31 次 cur_logits 抛错）：r2 留扰动态·r3 恢复
    def inj(ctx, mod, nth=31):
        orig = mod.RunContext.cur_logits
        st = {"n": 0}

        def cl(self):
            st["n"] += 1
            if st["n"] == nth:
                raise ValueError("injected-r490")
            return orig(self)
        ctx.cur_logits = cl.__get__(ctx)

    res = {}
    for tag, mod in (("r2", r2), ("post", post)):
        ctx_, arms_, pr_, _ = build(mod, "inj_" + tag)
        s_ = holder_state(ctx_)
        inj(ctx_, mod)
        try:
            quiet(pr_.j1)
            ex = "none"
        except ValueError as e:
            ex = str(e)
        st_ = holder_state(ctx_)
        res[tag] = (ex, st_ == s_, {k: v for k, v in st_.items() if s_.get(k) != v})
    ck("r3[j1 异常注入=状态恢复]", "r3-j1", res["post"][0] == "injected-r490" and res["post"][1] and not res["post"][2],
       f"r2 异常={res['r2'][0]}·r2 留扰动={res['r2'][2]}·r3 恢复={res['post'][1]}", raw=False)
    # L4 carrier_3 非零初态：r2 清零·r3 恢复原值
    res4 = {}
    for tag, mod in (("r2", r2), ("post", post)):
        ctx_, arms_, pr_, _ = build(mod, "c3_" + tag)
        with torch.no_grad():
            ctx_.model.get_buffer("habit_cell_carrier_3").fill_(0.5)
        before = holder_state(ctx_)["carrier_3"]
        quiet(pr_.j1)
        res4[tag] = (before, holder_state(ctx_)["carrier_3"])
    ck("r3[carrier_3 非零初态=恢复原值]", "r3-j1", res4["post"][0] == res4["post"][1] != 0.0,
       f"r2 前/后={res4['r2']}·r3 前/后={res4['post']}", raw=False)
    # L5 段序前置：r3 缺位即 fail-loud 文案·r2＝裸 AttributeError 或静默跑完
    so = {}
    for tag, mod in (("r2", r2), ("post", post)):
        root_ = os.path.join(td, "so_" + tag)
        os.makedirs(root_)
        sk.prep(mod, root_)
        ctx_ = mod.RunContext()
        quiet(ctx_.setup)
        arms_, pr_, au_ = mod.GridArms(ctx_), mod.ContrastProbes(ctx_), mod.AuditStage(ctx_)
        for nm, fn in (("g3-before-g2", arms_.g3), ("es_cell-before-cell_null", au_.es_cell), ("finish-first", au_.finish),
                       ("g4-before-g2", au_.g4), ("j1-before-g2", pr_.j1), ("g1", arms_.g1)):
            try:
                quiet(fn)
                so[(tag, nm)] = "none"
            except Exception as e:                # noqa: BLE001
                so[(tag, nm)] = type(e).__name__ + ("·段序前置" if "段序前置" in str(e) else "")
    want = {"g3-before-g2": "RuntimeError·段序前置", "es_cell-before-cell_null": "RuntimeError·段序前置",
            "finish-first": "RuntimeError·段序前置", "g4-before-g2": "RuntimeError·段序前置", "j1-before-g2": "RuntimeError·段序前置", "g1": "none"}
    got3 = {k[1]: v for k, v in so.items() if k[0] == "post"}
    ck("r3[段序前置缺位=fail-loud]", "r3-order", got3 == want,
       f"r3={got3}·r2={ {k[1]: v for k, v in so.items() if k[0] == 'r2'} }", raw=False)
    # L6 rec 别名：r2 rec['G2'] is ctx.g2＝True·r3＝False
    c2c, _, _, _ = build(r2, "al2")
    c3c, _, _, _ = build(post, "al3")
    ck("r3[rec 深拷贝=0 别名]", "r3-alias", (c2c.rec["G2"] is c2c.g2) and (c3c.rec["G2"] is not c3c.g2),
       f"r2 rec['G2'] is ctx.g2＝{c2c.rec['G2'] is c2c.g2}·r3＝{c3c.rec['G2'] is c3c.g2}", raw=False)

# ---------- (M) 包布局案头模拟（0 入包） ----------
with tempfile.TemporaryDirectory() as td:
    pkg = os.path.join(td, "pkg")
    os.makedirs(os.path.join(pkg, "mvpv1"))
    shutil.copytree(os.path.join(sk.PKG, "prestrc150"), os.path.join(pkg, "prestrc150"))
    shutil.copy(POST_FILE, os.path.join(pkg, "mvpv1", "mvp152_r5.py"))
    real_prereg = os.path.join(sk.PKG, "mvpv1", "PR_CELL_1_prereg_m152.json")
    shutil.copy(real_prereg, os.path.join(pkg, "mvpv1", "PR_CELL_1_prereg_m152.json"))
    base = sk.write_base(os.path.join(td, "mbase"))
    sk.clean_env()
    os.environ["MVP152_BASE_DIR"] = base                       # 仅设 BASE_DIR·0 MVP152_PRESTRC/PREREG/OUT 覆写
    os.environ.pop("MVP152_PRESTRC", None)
    spec = importlib.util.spec_from_file_location("mvp152_r5_pkg", os.path.join(pkg, "mvpv1", "mvp152_r5.py"))
    pm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pm)
    imp_ok = (os.path.samefile(pm.PRESTRC, os.path.join(pkg, "prestrc150"))
              and os.path.samefile(pm.PREREG_PATH, os.path.join(pkg, "mvpv1", "PR_CELL_1_prereg_m152.json"))
              and os.path.samefile(pm.BASE_DIR, base))
    real_pin = sk.sha16(real_prereg)
    pm.BASE_SHA16_PIN = sk.sha16(os.path.join(base, "model.safetensors"))   # 仅底座指纹随 stub（包内 prereg 指纹钉定 0 改）
    pm.START_TS = time.time()
    try:
        quiet(pm.main)
        smoke = "full-main-ok"
    except Exception as e:                       # noqa: BLE001
        smoke = f"{type(e).__name__}:{str(e)[:100]}"
    ck("r3[包布局案头·路径解析]", "r3-pkg", imp_ok, "PRESTRC/PREREG 由入包位 HERE 推导·BASE_DIR＝env·0 覆写")
    ck("r3[包布局案头·真实 prereg 指纹]", "r3-pkg", real_pin == pm.PREREG_SHA16_PIN, f"包内 prereg sha16={real_pin}＝钉定 {pm.PREREG_SHA16_PIN}")
    ck("r3[包布局案头·启动链冒烟]", "r3-pkg", smoke == "full-main-ok",
       f"{smoke}·OUT={os.path.relpath(pm.OUT, os.environ['MVP152_WORKDIR'])}·0 入包")
    os.environ.pop("MVP152_BASE_DIR", None)
    sys.modules.pop("mvp152_r5_pkg", None)
    sk.install_patch()

# ---------- (B) CPU tiny 计时（沿 r2·≥3 轮·交替·中位） ----------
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
                   "pre_s_all_sorted": sorted(f"{x:.6g}" for x in cols[0]), "post_s_all_sorted": sorted(f"{x:.6g}" for x in cols[2]),
                   "ratio_post_over_pre": f"{meds[2] / meds[0]:.4f}", "ratio_post_over_r1": f"{meds[2] / meds[1]:.4f}"})

# ---------- 队494 例集核：r3 131 例名 0 改全保持＋新增 r4-n1 组 ----------
r3names = [r["case"] for r in json.load(open(R3_REPORT, encoding="utf-8"))["rows"]]
names = [r["case"] for r in ROWS]
kept = [c for c in names if c in set(r3names)]
newcases = [c for c in names if c not in set(r3names)]
# [队512 f] 消息语义分列（〔队495〕N9：r4 消息「新增9（组 r4-n1）」＝ck 时刻自剔·终值含本例 10·且报告 new_cases.n 实义＝非 orig48 而非相对前轮新增）
ck("r4[例集=r3 131 例名逐名同·0 遗漏 0 改名]", "r4-meta", kept == r3names and len(r3names) == 131 and len(set(names)) == len(names),
   f"保持 {len(kept)}／r3 报告 {len(r3names)}·本例时刻非 r3 例名 {len(newcases)}（不含本例＝非终值·终值见 r5[相对 r4 新增计数]）", raw=None)
r4names = [r["case"] for r in json.load(open(R4_REPORT, encoding="utf-8"))["rows"]]
names4 = [r["case"] for r in ROWS]                  # 本例时刻全行（含 r4-meta 例·names＝其前快照）
kept4 = [c for c in names4 if c in set(r4names)]
ck("r5[例集=r4 141 例名逐名同·0 遗漏 0 改名]", "r5-meta", kept4 == r4names and len(r4names) == 141 and len(set(names)) == len(names),
   f"保持 {len(kept4)}／r4 报告 {len(r4names)}·本例时刻相对 r4 新增 {len(names4) - len(kept4)}（不含本例）", raw=None)
r5names = [r["case"] for r in json.load(open(R5_REPORT, encoding="utf-8"))["rows"]]
names5 = [r["case"] for r in ROWS]                  # 本例时刻全行（含 r5-meta 例）
kept5 = [c for c in names5 if c in set(r5names)]
ck("r6[例集=r5 159 例名逐名同·0 遗漏 0 改名]", "r6-meta", kept5 == r5names and len(r5names) == 159 and len(set(names5)) == len(names5),
   f"保持 {len(kept5)}／r5 报告 {len(r5names)}·本例时刻相对 r5 新增 {len(names5) - len(kept5)}（不含本例＝非终值·终值见 new_vs_prev）", raw=None)
orig48 = [r for r in ROWS if r["group"] == "orig48"]
newc = [r for r in ROWS if r["group"] != "orig48"]
groups = {}
for r in newc:
    groups.setdefault(r["group"], [0, 0])
    groups[r["group"]][0] += 1
    groups[r["group"]][1] += int(r["bit_equal"])
rep = {
    "window": "队525 habit-cell r6 修订候选轮·行为等价核（CPU tiny·含 main() 路径·自 equiv_r5 派生）",
    "pre_file": PRE_FILE, "post_file": POST_FILE, "r2_file": R2_FILE, "r3_file": R3_FILE, "r4_file": R4_DIR + "/equiv_r4.py", "r5_file": R5_FILE,
    "pre_ast_whole_file": {"class": pre_c, "top_func": pre_f},
    "post_ast_whole_file": {"class": post_c, "top_func": post_f},
    "pre_main_lines": MAIN_LEN,
    "orig48": {"n": len(orig48), "equal": sum(r["bit_equal"] for r in orig48),
               "raw_unequal_but_intentional": [r["case"] for r in orig48 if r["raw_equal"] is False and r["bit_equal"]],
               "case_names_equal_r2_report": True},
    "new_cases": {"n": len(newc), "equal": sum(r["bit_equal"] for r in newc), "by_group": groups},
    "new_cases_semantics": "new_cases.n＝非 orig48 组合计（沿 r3/r4 字段语义＝相对 pre 原 48 例的扩面数·非相对前轮新增）",
    "new_vs_prev": {"baseline": "equiv_report_r5.json（r5 159 例名）",
                    "n": sum(1 for r in ROWS if r["case"] not in set(r5names)),
                    "names": [r["case"] for r in ROWS if r["case"] not in set(r5names)],
                    "note": "〔队525〕相对前轮（r5）新增＝终值（含 r6 meta 例）·与 new_cases.n 语义分列（〔队495〕N9 沿）"},
    "n_cases": len(ROWS), "n_equal": sum(r["bit_equal"] for r in ROWS), "all_equal": all(r["bit_equal"] for r in ROWS),
    "intentional_differences": INTENT,
    "strip_keys_non_bitwise": STRIP_CLS,
    "expected_files": sorted(EXPECTED_FILES), "expected_dirs": sorted(EXPECTED_DIRS), "expected_lines": EXPECTED_LINES,
    "torch": torch.__version__, "threads": torch.get_num_threads(),
    "rows": ROWS, "timing": timing,
}
with open(os.path.join(HERE, "equiv_report_r7.json"), "w", encoding="utf-8") as f:
    json.dump(rep, f, ensure_ascii=False, indent=2)
print(json.dumps({k: rep[k] for k in ("orig48", "new_cases", "n_cases", "n_equal", "all_equal")}, ensure_ascii=False))
print("intentional:", len(INTENT), "ok", sum(i["ok"] for i in INTENT))
for t in timing:
    print(t["bench"], "pre", t["pre_s_med"], "r1", t["r1_s_med"], "post", t["post_s_med"], "ratio/pre", t["ratio_post_over_pre"])
bad = [r for r in ROWS if not r["bit_equal"]]
if bad:
    print("FAIL-Loud not-equal:", bad)
shutil.rmtree(os.environ["MVP152_WORKDIR"], ignore_errors=True)
sys.exit(0 if rep["all_equal"] and all(i["ok"] for i in INTENT) else 3)
