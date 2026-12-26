# -*- coding: utf-8 -*-
"""gen_r2 —— 队435 迭代第 2 轮：由只读底本机械生成 mvp152_r2.py（候选态·0 自宣生效）

输入（指纹不符即 fail-loud·0 补造）：
  底本 repos/Deposon/habit-cell-deposon/mvpv1/run_mvp152_fix195.py   9d5b3cd704341dfa / 937
  r1 件 experiments/habit_cell迭代_r1_爱丽丝_20261225/mvp152_helpers_r1.py  2613352b33a3d4a5 / 116
做法（机械·可复现）：底本 main()（:302–:935）按「# ====.」段标记切成 10 个阶段段，每段逐行原样
（含注释·缩进 0 变）落入一个方法；跨段共享的局部名经 ast 实算后改写为 ctx.<名>（RunContext 实例态）；
段内嵌套 def（cur_logits／read_jsonl）提为 RunContext 方法；辅助层 12 函数名改写为 r1 三类限定名
（js_torch 内 kl 闭包提为 ScatterMetrics._kl 方法级·浮点运算次序 0 变）；JsonlWriter／FoldedHolder 逐句并入。
跨段名集合＝ast 实算 ∩ 本件 PIN 钉定表（实算≠钉定即 fail-loud·防静默漂移）。
用法：python3 gen_r2.py → 写 mvp152_r2.py（已存在则拒绝覆盖）
"""
import ast
import hashlib
import io
import os
import sys
import tokenize

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, os.pardir, os.pardir))
BASE = os.path.join(ROOT, "repos", "Deposon", "habit-cell-deposon", "mvpv1", "run_mvp152_fix195.py")
R1 = os.path.join(ROOT, "experiments", "habit_cell迭代_r1_爱丽丝_20261225", "mvp152_helpers_r1.py")
OUT = os.path.join(HERE, "mvp152_r2.py")
PIN_BASE = ("9d5b3cd704341dfa", 937)
PIN_R1 = ("2613352b33a3d4a5", 116)


def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def linecount(p):
    return sum(1 for _ in open(p, "rb"))


for p, pin in ((BASE, PIN_BASE), (R1, PIN_R1)):
    got = (sha16(p), linecount(p))
    if got != pin:
        sys.exit(f"[fail-loud] 取用件指纹不符 {os.path.basename(p)}: got {got} ≠ pin {pin}")
if os.path.exists(OUT):
    sys.exit("[fail-loud] mvp152_r2.py 已在·拒绝覆盖（append-only）")

src = open(BASE, encoding="utf-8").read()
L = src.split("\n")
tree = ast.parse(src)
main = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "main")

# ---------- 阶段段（按「# ====.」标记·顺序） ----------
STAGES = [  # (段键, 类, 方法名)
    ("setup", "RunContext", "setup"),
    ("G1", "GridArms", "g1"),
    ("G2", "GridArms", "g2"),
    ("J-CELL-1", "ContrastProbes", "j1"),
    ("J-CELL-3", "ContrastProbes", "j3"),
    ("G3", "GridArms", "g3"),
    ("CELL-NULL", "AuditStage", "cell_null"),
    ("G4", "AuditStage", "g4"),
    ("ES-CELL", "AuditStage", "es_cell"),
    ("A.55", "AuditStage", "finish"),
]
markers = [i + 1 for i in range(main.lineno - 1, main.end_lineno)
           if L[i].lstrip().startswith("# ====")]
assert len(markers) == len(STAGES) - 1, markers
seg_of = {}
hoisted = []
for st in main.body:
    idx = sum(1 for m in markers if m < st.lineno)
    if isinstance(st, ast.FunctionDef):
        hoisted.append(st)
        continue
    seg_of.setdefault(idx, []).append(st)
assert sorted(seg_of) == list(range(len(STAGES))), sorted(seg_of)
assert [f.name for f in hoisted] == ["cur_logits", "read_jsonl"]

# ---------- 跨段共享名（ast 实算） ----------
MODULE_NAMES = set()
for x in tree.body:
    if isinstance(x, (ast.FunctionDef, ast.ClassDef)):
        MODULE_NAMES.add(x.name)
    elif isinstance(x, (ast.Import, ast.ImportFrom)):
        MODULE_NAMES |= {a.asname or a.name.split(".")[0] for a in x.names}
    elif isinstance(x, (ast.Assign, ast.AnnAssign, ast.For)):
        for n in x.targets if hasattr(x, "targets") else [x.target]:
            for m in ast.walk(n):
                if isinstance(m, ast.Name):
                    MODULE_NAMES.add(m.id)
    assert x.name if isinstance(x,(ast.FunctionDef,ast.ClassDef)) else True, ast.dump(x)[:80]
import builtins
MODULE_NAMES |= set(dir(builtins)) | {"__file__", "__name__"}


def walk_nf(s):
    """语句内遍历：不进入嵌套 def/lambda（另案处理）；推导式目标名按「行 0 已绑定」登记。"""
    stack = [s]
    while stack:
        n = stack.pop()
        yield n
        for ch in ast.iter_child_nodes(n):
            if isinstance(n, ast.comprehension) and ch is n.target:
                for m in ast.walk(ch):
                    if isinstance(m, ast.Name):
                        yield ("comp-bound", m.id)
                continue
            stack.append(ch)


def first_use(stmts):
    lo, st_ = {}, {}
    for s in stmts:
        if isinstance(s, (ast.Import, ast.ImportFrom)):      # 段内 import＝该段绑定
            for a in s.names:
                nm = a.asname or a.name.split(".")[0]
                st_[nm] = min(st_.get(nm, 10 ** 9), s.lineno)
            continue
        if isinstance(s, ast.FunctionDef):                    # 嵌套 def＝仅记名·体另案
            st_[s.name] = min(st_.get(s.name, 10 ** 9), s.lineno)
            continue
        for n in walk_nf(s):
            if isinstance(n, tuple):
                st_[n[1]] = 0
                continue
            if isinstance(n, ast.Name):
                d = st_ if isinstance(n.ctx, (ast.Store, ast.Del)) else lo
                d[n.id] = min(d.get(n.id, 10 ** 9), n.lineno)
    return lo, st_


state = set()
for idx, stmts in seg_of.items():
    lo, st_ = first_use(stmts)
    for name, ln in lo.items():
        if name in MODULE_NAMES or name in ("ctx", "self"):
            continue
        if name not in st_ or ln < st_[name]:
            state.add(name)
# 嵌套 def 提为方法后引用的外层名（形参/体内自绑定/推导式变量除外）
for f in hoisted:
    bound = {a.arg for a in f.args.args + f.args.kwonlyargs}
    inner_lo, inner_st = first_use(f.body)
    for n in inner_lo:
        if n not in MODULE_NAMES and n not in inner_st and n not in bound:
            state.add(n)
for name in state - {'cur_logits', 'read_jsonl'}:      # 两名为 main() 内嵌套 def（提升为 ctx 方法）
    ok = any(name in first_use(seg_of[i])[1] for i in seg_of)
    if not ok:
        sys.exit(f"[fail-loud] 跨段名 {name} 无任何段的赋值（生成器分析缺陷·停）")

PIN = {
    "bound_change",
    "base_keys_before",
    "base_sha",
    "bufs",
    "cellnull_killed",
    "cur_logits",
    "dev",
    "disk_cap",
    "dist_base",
    "eps",
    "es_report",
    "eval0",
    "eval_ids",
    "g1",
    "g1_delta_rows",
    "g2",
    "g2_buffers_snap",
    "g3",
    "holder",
    "jq",
    "ledgers",
    "logits_g2end",
    "lr",
    "model",
    "noise_band",
    "opt2",
    "prereg",
    "pseeds",
    "read_jsonl",
    "rec",
    "seed",
    "steps",
    "summary_log",
    "train_ids",
    "wall_cap",
    "wall_s",
}
# 计算态集合与钉定表对表（不符即停·差异逐名打印）
if state != PIN:
    sys.exit(f"[fail-loud] 跨段名集合≠钉定表·仅实算有={sorted(state - PIN)}·仅钉定有={sorted(PIN - state)}")

HELPER = {n: f"IoKit.{n}" for n in ("fail", "now_iso", "sha256_file", "load_json", "dump")}
HELPER.update({n: f"ScatterMetrics.{n}" for n in ("last_dist", "js_torch", "kl_torch", "batch_ce", "forward_loss")})
HELPER.update({n: f"GradStats.{n}" for n in ("pearson", "total_grad_norm")})
RW_MAIN = {n: f"ctx.{n}" for n in state}
RW_MAIN.update(HELPER)
RW_MAIN.update({"cur_logits": "ctx.cur_logits", "read_jsonl": "ctx.read_jsonl"})


def rewrite(lo_line, hi_line, rw):
    text = "\n".join(L[lo_line - 1:hi_line]) + "\n"
    toks = list(tokenize.generate_tokens(io.StringIO(text).readline))
    sig = [t for t in toks if t.type in (tokenize.NAME, tokenize.OP, tokenize.NUMBER, tokenize.STRING)]
    changes = {}
    for i, t in enumerate(sig):
        if t.type != tokenize.NAME or t.string not in rw:
            continue
        if i > 0 and sig[i - 1].type == tokenize.OP and sig[i - 1].string == ".":
            continue                      # 属性名
        if (i + 1 < len(sig) and sig[i + 1].string == "=" and i > 0
                and sig[i - 1].string in ("(", ",")):
            continue                      # 关键字实参名＝前一显著符为 ( 或 ,
        changes.setdefault(t.start[0], []).append((t.start[1], t.string, rw[t.string]))
    out = text.split("\n")
    for r, chs in changes.items():
        s = out[r - 1]
        for col, old, new in sorted(chs, key=lambda c: -c[0]):
            assert s[col:col + len(old)] == old, (r, s)
            s = s[:col] + new + s[col + len(old):]
        out[r - 1] = s
    return "\n".join(out).rstrip("\n")


# ---------- 组装 ----------
r1_src = open(R1, encoding="utf-8").read()
r1_l = r1_src.split("\n")
r1_tree = ast.parse(r1_src)
cls = {c.name: c for c in r1_tree.body if isinstance(c, ast.ClassDef)}
helpers = "\n\n\n".join("\n".join(r1_l[c.lineno - 1:c.end_lineno]) for c in
                        (cls["IoKit"], cls["ScatterMetrics"], cls["GradStats"]))
OLD_JS = """    @staticmethod
    def js_torch(p, q):
        \"\"\"O(V)：三次逐元素扫描（m＋两次 kl）·0 优化（候选态·计时见 K1）。\"\"\"
        m = 0.5 * (p + q)
        def kl(a, b):
            a = a.clamp_min(1e-12); b = b.clamp_min(1e-12)
            return (a * (a / b).log()).sum()
        return float(0.5 * kl(p, m) + 0.5 * kl(q, m))
"""
NEW_JS = """    @staticmethod
    def _kl(a, b):
        \"\"\"O(V)：KL(a‖b)·a/b 下限 1e-12（底本 js_torch 内闭包体逐句同·r2 提为方法级＝去每次调用重建闭包）。\"\"\"
        a = a.clamp_min(1e-12); b = b.clamp_min(1e-12)
        return (a * (a / b).log()).sum()

    @staticmethod
    def js_torch(p, q):
        \"\"\"O(V)：三次逐元素扫描（m＋两次 kl）·r2＝kl 提为方法级〔队428 K7 采认子集〕·浮点运算次序 0 变。\"\"\"
        m = 0.5 * (p + q)
        return float(0.5 * ScatterMetrics._kl(p, m) + 0.5 * ScatterMetrics._kl(q, m))
"""
assert helpers.count(OLD_JS) == 1
helpers = helpers.replace(OLD_JS, NEW_JS)

jsonl = "\n".join(L[91:103])
folded = rewrite(140, 282, HELPER)
rw_body = {k: v for k, v in HELPER.items()}

DOC = {
    "setup": "启动链与上下文装配（底本 main() :303–:431 逐句）：预注册钉定→目录/种子/设备→底座指纹核与加载→\n    分词→fresh eval→registry/ledgers/holder 安装→rec 初始化。O(底座加载＋Σ|text| 分词＋3 次前向)。\n    跨段共享态一律挂 self（ctx）·各阶段类经 ctx 取用＝职责边界在「阶段」而不在「共享变量」。",
    "g1": "G1 基线臂（:433–:466 逐句）：成员行梯度掩码 SGD。O(steps·(C_fwd＋C_bwd))＋1 次评估前向。",
    "g2": "G2 折叠挂载臂（:468–:519 逐句）：细胞 buffers 训练＋账面行。O(steps·(C_fwd＋C_bwd＋Σ成员行·|y|))。",
    "j1": "J-CELL-1 对照族（:521–:615 逐句）：真束/伪束/空束三件。O(|pseeds|·(2＋k·4＋1＋8)·C_fwd^{no-grad})。",
    "j3": "J-CELL-3 防泄漏双组（:617–:664 逐句）：束激活频率熵。O(16·C_fwd^{no-grad}＋16·小矩阵乘)。",
    "g3": "G3 切换一回合（:666–:804 逐句）：压力标定＋三步迟滞切换。O(≤6·C_fwd＋≤1·C_bwd)。",
    "cell_null": "CELL-NULL 噪声带与核对（:806–:825 逐句）。O(3·C_fwd^{no-grad})。",
    "g4": "G4 记账核（:827–:854 逐句）：账面读数与耦合度初值。O(账面行数)。",
    "es_cell": "ES-CELL 完整性族（:856–:896 逐句）：五族 fail-loud＋CELL-NULL 判定面位。O(2·|model.safetensors| 哈希＋OUT 盘扫)。",
    "finish": "A.55 双保留与收口（:898–:933 逐句）：latest/best 落盘＋run_summary。O(buffers 字节)。",
}
CLASS_DOC = {
    "RunContext": "运行上下文（跨段共享态的唯一持有者）＋启动链（setup）＋main() 内两个嵌套 def 提升的方法。",
    "GridArms": "训练臂族（G1 基线／G2 折叠挂载／G3 切换一回合）＝会改模型权重或细胞 buffers 的全部段。",
    "ContrastProbes": "对照族（J-CELL-1 三件／J-CELL-3 双组）＝只读探测·不改训练域。",
    "AuditStage": "审计与收口（CELL-NULL／G4 记账核／ES-CELL 完整性族／A.55 双保留）。",
}
parts_by_class = {}
for (key, cname, meth), idx in zip(STAGES, range(len(STAGES))):
    stmts = seg_of[idx]
    lo, hi = min(s.lineno for s in stmts), max(s.end_lineno for s in stmts)
    body = rewrite(lo, hi, RW_MAIN)
    body = "\n".join(("    " + x) if x.strip() else x for x in body.split("\n"))  # 方法体缩进 +4
    parts_by_class.setdefault(cname, []).append(
        f"    def {meth}(self):\n        \"\"\"{DOC[meth]}\"\"\"\n        ctx = self.ctx\n{body}\n")


def class_block(cname, parts):
    init = ("    def __init__(self):\n        self.ctx = self  # 本类即上下文持有者" if cname == "RunContext"
            else "    def __init__(self, ctx):\n        self.ctx = ctx")
    return "class " + cname + ":\n    \"\"\"" + CLASS_DOC[cname] + "\"\"\"\n\n" + init + "\n\n" + "\n".join(parts)


CTX_METHODS = '''    def cur_logits(self):
        """评估句末 logits（main() 内嵌套 def cur_logits 逐句提升·no-grad）。O(1·C_fwd)"""
        ctx = self.ctx
        with torch.no_grad():
            return ctx.model(input_ids=ctx.eval0).logits

    def read_jsonl(self, p):
        """JSONL 读回（main() 内嵌套 def read_jsonl 逐句提升）。O(bytes)"""
        with open(p, "r", encoding="utf-8") as f:
            return [json.loads(x) for x in f if x.strip()]
'''
ctx_parts = parts_by_class["RunContext"]
ctx_parts.insert(0, CTX_METHODS)

header = '''# -*- coding: utf-8 -*-
"""mvp152_r2 —— habit-cell-deposon 迭代第 2 轮（爱丽丝·队435·2026-12-25·候选态·0 自宣生效 0 入包 0 入主干）

令源：PI 2026-12-25 08:05:09 帧第三句（verbatim 见 K1·0 释义〔A.47〕）
底本（只读 0 覆盖）：repos/Deposon/habit-cell-deposon/mvpv1/run_mvp152_fix195.py（队195 件·937 行·2 class/13 顶层函数）
生成：gen_r2.py 机械生成（段切分/跨段名/改写规则全在该件·指纹钉定不符即 fail-loud）·手写仅 main() 组合根与 docstring。
改向（r1 续）：main() 单体 ≈630 行 → 4 个阶段类（RunContext/GridArms/ContrastProbes/AuditStage）·跨段态挂 ctx；
  辅助层 12 函数→r1 三类沿用（IoKit/ScatterMetrics/GradStats）·JsonlWriter/FoldedHolder 逐句并入·顶层函数余 main() 组合根 1。
  段内语句逐句沿用底本（含注释·判据/读数口径/预注册件/CELL-α 机制面 0 改〔A.27〕）·唯一算法面改动＝js_torch 的 kl 闭包提为
  ScatterMetrics._kl（浮点运算次序 0 变）·pearson 单遍化 0 实施（主控 0 采·改浮点次序）。
Big-O 标注见各方法 docstring（V=词表维·n=样本数·k=梯度个数·C_fwd=一次前向代价·C_bwd=一次反传代价）。
等价核：equiv_r2.py（CPU tiny 逐位 0 容差·seed=435·含 main() 路径 stub 全链入核）。
运行形制与配置面沿底本（env 覆写·本目录非包布局→须设 MVP152_PRESTRC 指向 prestrc150·见等价核）。
"""''' + "\n" + "\n".join(L[20:61]) + "\n\n\n"

MAIN = '''def main():
    """组合根（0 算法·段序＝底本 main() 段序）。O(Σ各段)。"""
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
'''
out = (header + helpers + "\n\n\n" + jsonl + "\n\n\n" + folded + "\n\n\n"
       + class_block("RunContext", parts_by_class["RunContext"]) + "\n\n\n"
       + class_block("GridArms", parts_by_class["GridArms"]) + "\n\n\n"
       + class_block("ContrastProbes", parts_by_class["ContrastProbes"]) + "\n\n\n"
       + class_block("AuditStage", parts_by_class["AuditStage"]) + "\n\n\n" + MAIN)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(out)
t2 = ast.parse(out)
print("written", OUT, "lines", out.count("\n"))
print("ranges", {k[2]: (min(s.lineno for s in seg_of[i]), max(s.end_lineno for s in seg_of[i])) for i, k in enumerate(STAGES)})
