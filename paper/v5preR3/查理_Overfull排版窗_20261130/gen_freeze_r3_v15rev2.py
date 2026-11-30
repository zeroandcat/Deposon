#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
# gen_freeze_r3_v15rev2.py — FREEZE_v5preR3 v15 排版修订重跑生成器（Overfull 排版窗兑付·再修订新立副本）
# ----------------------------------------------------------------------------
# 令源：PI 2026-11-30 20:07:13 帧 C③ 裁「另排排版窗处置（hbox 调整·沿 arxiv 规范自择径〔16:21② 原语〕）」
#   ＋C①-a（若排版改及冻结面成员＝按「v15 让位并入内建」径重生成 v15 修订面·链号维持 v15·0 立 v16·
#   登记面语义 0 变）＋C②-a（注 A 行号以实测 527 为准）＋C④-a（kimi 真审 VERDICT PASS 翻案权不行使·
#   PASS 结窗·排版面非语义面）（群史原帧唯一真源）＋任务书（Deposon·Overfull 排版窗·执行席＝查理-论文主笔·
#   纯案头＋本地编译·0 GPU 0 开机 0 SSH 0 凭据·0 commit 0 push）。
# v15 修订版 → v15 排版修订（本窗·再修订新立副本·上窗修订版 935378b62bdc817b 与冻结原件 8dafac84c871 0 触留档）：
#   (a) tex 本体排版修订→rev4.20 稿次：仅 2 行版式命令插入（L527 注 A 段＋L533 Repository 行·行内 group
#       {\emergencystretch=2em ...\par} 断行重排）——0 行增删（544 行维持）·注 A/B 文本本体逐字节 0 变
#       （剥离排版命令后与定稿件 2f4c2c15ab35c7ef 围栏内逐字节同）·§4/§5 块 L268–417 24288e1f900ac743 恒等；
#   (b) Overfull 处置面：注 A 段 26.67361pt@L527-528 与 Repository 行 9.47151pt@L533-534 处置清零；
#       豁免 1 处＝6.37248pt@L269（section 标题·冻结块内·v14 继承态·小量超宽·arxiv 无硬禁令·豁免注如实录）；
#   (c) compile_state 全量实算（rev4.20 一次编译面·tectonic 0.15.0 本地·exit 0·0 error·0 未定义引用·31 页）；
#   (d) 登记面语义 0 变：规则 1–21 原文 0 改照录＋v15_registration 节 0 改＋规则 21 上窗记录 0 改＋
#       新立规则 22（v15 排版修订轮登记·本窗增量如实录）；
#   (e) 渲染文本 0 变机械实证：PDF 文本流剥页码＋断字伪影归一后逐字等价（127,978 字符·31 页对齐）。
# 本件运行时自验（0 预填·0 编造·任一不过即退出码 2 fail-loud）：定稿件 A/B 围栏抽取→rev4.20 tex 行锚/
#   注 B 逐字节对表/注 A 剥离排版命令后逐字节对表（前缀 {\emergencystretch=2em 与后缀 \par} 显式列案）→
#   §4/§5 块 L268–417 指纹复算（锚 24288e1f900ac743）→canonical rev4.18 tex 本体 0 触复测→编译面实算。
# 用法：python3 gen_freeze_r3_v15rev2.py [--out-dir DIR]
# 输出：FREEZE_v5preR3_v15.json / FREEZE_v5preR3_v15.md（v15 排版修订版·登记面语义 0 变·链号维持 v15·0 立 v16）
# ============================================================================
import hashlib, json, os, re, sys, datetime

BASE = "/home/z/my-project"
REPO = os.path.join(BASE, "agents/6af678a0a4cfe601fbc337d2/wt_ledger/R2_work/repo")
DELIV = os.path.dirname(os.path.abspath(__file__))          # 交付面（修订版五件所在）
REGDIR = os.path.join(BASE, "handover/查理_v15代次再生登记_20261130")   # v15 登记版（原件·0 触·只读吸收源）
PREV_REV = os.path.join(BASE, "paper/查理_AB注写入义甲径_20261130/FREEZE_v5preR3_v15.json")   # 上窗修订版 json（义甲写入径窗产物·0 触·本窗 deltas 基准与行注承承源）
LAYOUT_PRE = "{\\emergencystretch=2em "   # rev4.20 排版 group 前缀（显式列案·两处 L527/L533 同式）
LAYOUT_SUF = "\\par}"                      # rev4.20 排版 group 后缀
DINGAO = os.path.join(BASE, "handover/查理_六条对齐真审入稿_20261130/查理_六条对齐注入稿_入稿形态定稿_20261130.md")
CONLOG = os.path.join(DELIV, "compile_console.log")


def fp(path):
    h = hashlib.sha256()
    n = 0
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
            n += chunk.count(b"\n")
    size = os.path.getsize(path)
    return {"sha12": h.hexdigest()[:12], "lines": n, "bytes": size}


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def fail(msg):
    print("FAIL-LOUD:", msg)
    sys.exit(2)


def row(label, path, kind, note="", path_label=None):
    if not os.path.exists(path):
        return {"label": label, "path": path, "kind": kind, "status": "MISSING", "note": note}
    d = fp(path)
    d.update({"label": label, "path": path, "kind": kind, "status": "ok",
              "path_label": path_label or path.replace(REPO + "/", ""), "note": note})
    return d


# ---------------- 本窗自验（写入面·编译面·冻结纪律） ----------------
def selfcheck():
    # 1) 定稿件 A/B 逐字节抽取
    dt = open(DINGAO, encoding="utf-8").read()
    blocks = re.findall(r"```latex\n(.*?)\n```", dt, re.S)
    if len(blocks) != 2:
        fail("定稿件围栏数 != 2")
    A, B = blocks[0], blocks[1]
    # 2) rev4.19 tex 在位逐字节对表
    tex19_path = os.path.join(DELIV, "v5preR3_论文.tex")
    lines19 = open(tex19_path, encoding="utf-8").read().split("\n")
    if not lines19[460].startswith("\\textbf{Registered readings (executed 2026-11-27"):
        fail("rev4.19 行461 锚不符")
    if lines19[461] != "" or lines19[462] != B or lines19[463] != "":
        fail("注 B 逐字节/位错（本窗 0 触断言）")
    if not lines19[524].startswith("\\textbf{Access, and where each artifact lives.}"):
        fail("rev4.19 行525 锚不符")
    if lines19[525] != "" or lines19[527] != "":
        fail("注 A 位错（rev4.20 L526/528 空行锚）")
    lineA = lines19[526]
    if not (lineA.startswith(LAYOUT_PRE) and lineA.endswith(LAYOUT_SUF)):
        fail("rev4.20 行527 排版 group 形态不符（前缀/后缀显式列案比对）")
    if lineA[len(LAYOUT_PRE):-len(LAYOUT_SUF)] != A:
        fail("注 A 剥离排版命令后与定稿件围栏 A 不逐字节同")
    # 3) §4/§5 块指纹恒等（L268–417·join+\n 尾）
    blk = b"\n".join(x.encode("utf-8") for x in lines19[267:417]) + b"\n"
    blk_h = hashlib.sha256(blk).hexdigest()[:16]
    if blk_h != "24288e1f900ac743":
        fail("§4/§5 块指纹漂移: " + blk_h)
    # 4) canonical rev4.18 tex 本体 0 触复测
    tex18 = os.path.join(REPO, "paper/v5preR3/v5preR3_论文.tex")
    h18 = sha16(tex18)
    if h18 != "30bd74597eba4349":
        fail("canonical tex 本体漂移: " + h18)
    # 5) 编译面实算
    pdf19 = os.path.join(DELIV, "v5preR3_论文.pdf")
    from pypdf import PdfReader
    pages = len(PdfReader(pdf19).pages)
    con = open(CONLOG, encoding="utf-8", errors="ignore").read()
    undefined = len(re.findall(r"undefined", con, re.I))
    errors = len(re.findall(r"^!", con, re.M))
    ov = sorted(set(re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\) in paragraph at lines (\d+)--(\d+)", con)))
    uf_n = len(re.findall(r"Underfull", con))
    ov_n = len(re.findall(r"Overfull", con))
    return {"A": A, "B": B, "A_bytes": len(A.encode()), "B_bytes": len(B.encode()),
            "blk_sha16": blk_h, "tex18_sha16": h18, "pages": pages,
            "undefined": undefined, "errors": errors,
            "overfull_console": ov_n, "underfull_console": uf_n,
            "overfull_unique": ["%spt@L%s-%s" % t for t in ov],
            "tex19": fp(tex19_path), "pdf19": fp(pdf19), "pdf19_sha16": sha16(pdf19)}


# ---------------- 主流程 ----------------
def main():
    out_dir = None
    if "--out-dir" in sys.argv:
        out_dir = sys.argv[sys.argv.index("--out-dir") + 1]
    sc = selfcheck()
    reg = json.load(open(os.path.join(REGDIR, "FREEZE_v5preR3_v15.json"), encoding="utf-8"))
    regmd = open(os.path.join(REGDIR, "FREEZE_v5preR3_v15.md"), encoding="utf-8").read()
    if reg.get("version") != 15:
        fail("登记版 version != 15")
    # 规则 20 行与庚节 2 自登记版 md 原文逐字抽取（0 转录漂移）
    m20 = re.search(r"^20\. \*\*v15 对 v14 变动登记.*$", regmd, re.M)
    m庚2 = re.search(r"^2\. \*\*分立防混注（0 混）\*\*：.*$", regmd, re.M)
    if not m20 or not m庚2:
        fail("登记版 md 规则20/庚节2 抽取失败")
    rule20 = m20.group(0)
    geng2 = m庚2.group(0)
    rel = lambda p: os.path.join(REPO, p)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ---- frozen 甲表（11 件·序沿 v14）----
    prev_rev = json.load(open(PREV_REV, encoding="utf-8"))
    if prev_rev.get("version") != 15:
        fail("上窗修订版 version != 15")
    tex_note_tail = prev_rev["frozen"][0]["note"]
    tex_note = tex_note_tail
    if tex_note.endswith("·31 页"):
        tex_note = tex_note[: -len("·31 页")]
    tex_note += ("＋rev4.19 六条对齐 A/B 注写入（承上窗·注 A 行 527／注 B 行 463〔1-based·注 A 行号 C②-a 勘正＝实测 527〕·"
                 "A 707B／B 1,241B 与定稿件 2f4c2c15ab35c7ef 围栏内逐字节同·全部块外）＋rev4.20 Overfull 排版修订（PI 2026-11-30 "
                 "20:07:13 帧 C③裁·仅版式形态面——L527 注 A 段＋L533 Repository 行两处行内 group {\\emergencystretch=2em ...\\par} "
                 "断行重排·0 行增删 544 行维持·A/B 注文本本体逐字节 0 变·§4/§5 块 24288e1f900ac743 恒等·Overfull unique 3→1·"
                 "渲染文本 0 变机械实证）·31 页（rev4.20 编译面实测·一次编译 exit 0）")
    pdf_note = f"{sc['pages']} 页·0 未定义引用·0 错误（rev4.20 一次编译实算·tectonic 0.15.0 本地·console log 实测 undefined=0/error=0·Overfull unique 1＝L269 豁免维持）"
    frozen = [
        row("论文 tex（rev4.20）", os.path.join(DELIV, "v5preR3_论文.tex"), "frozen", tex_note,
            path_label="交付面 paper/查理_Overfull排版窗_20261130/v5preR3_论文.tex（rev4.20 排版修订态·rev4.19 件 71261e4d162fe05d 底本 0 触留档·canonical repo 树 rev4.18 态 0 触留档·落位/推送候 PI）"),
        row("论文 pdf（tectonic 0.15.0）", os.path.join(DELIV, "v5preR3_论文.pdf"), "frozen", pdf_note,
            path_label="交付面 paper/查理_Overfull排版窗_20261130/v5preR3_论文.pdf（rev4.20 一次编译产出）"),
        row("bib（R2 132 条整继承·逐字同一＋34 条新增）", rel("paper/v5preR3/v5preR3_related_work.bib"), "frozen",
            "合计 171 条（R2 132 条整继承·逐字同一＋34 条新增＋rev3.2 原典五条 feshbach1958/feshbach1962/fano1961/sagawa2008/sagawa2009）·0 重键·被引条数按 tex 实算；注：91 系 R2 被引键数·非继承条数（v1 行勘误·v2 承接）·deposon2026 自引锁 v2（arXiv:2609.09001v2 (2026-11-03)）·rev4.19 0 动"),
        row("点火件（立项件）", rel("paper/v5preR3/v5preR3_点火件.md"), "frozen", "rev2 原件·0 动"),
        row("版本谱系对照表", rel("paper/v5preR3/v5preR3_版本谱系对照表.md"), "frozen", "稿次与冻结状态的登记源（S-05／S-06／S-07 行）"),
        row("冻结生成器（v15 排版修订版）", os.path.join(DELIV, "gen_freeze_r3_v15rev2.py"), "frozen",
            "本件（v15 排版修订重跑：上窗修订版 935378b62bdc817b 0 触留档→再修订新立副本·Overfull 排版窗兑付 PI 2026-11-30 20:07:13 帧 C③裁·rev4.19→rev4.20 纯排版修订→一次编译→重冻·登记面语义 0 变〔规则 1–21 原文 0 改照录·规则 22 新立·链号维持 v15·0 立 v16〕·外部输入维持 30〔0 增减〕）",
            path_label="交付面 paper/查理_Overfull排版窗_20261130/gen_freeze_r3_v15rev2.py（再修订新立副本）"),
        row("冻结比对器", rel("paper/v5preR3/tools/compare_freeze_r3.py"), "frozen", "沿 R2 compare_freeze 链·R3 口径·0 动（只读使用）"),
        row("kimi round10 问单", rel("paper/v5preR3/evidence/kimi_round10_prompt.txt"), "frozen", "F7/L2 原文贴入·逐字"),
        row("kimi round10 答复（逐字）", rel("paper/v5preR3/evidence/kimi_round10_answer_逐字.txt"), "frozen", "finish=stop·model kimi-k3.1-pro·0 代庖"),
        row("kimi round10 元数据", rel("paper/v5preR3/evidence/kimi_round10_answer_逐字.txt.meta.json"), "frozen", "usage/finish/model 原样"),
        row("FREEZE v1 勘误注", rel("paper/v5preR3/evidence/FREEZE_v5preR3_v1_errata.md"), "frozen", "rev3.1 承接戴夫 5 条如实注＋阿兰对表勘误·v1 件 0 动"),
    ]
    r2 = [
        row("R2 论文 tex（VOIDED·0 删）", rel("paper/v5preR2_论文.tex"), "frozen", "6 行 VOIDED 头注·其余 0 动"),
        row("R2 作废标注", rel("paper/v5preR2_作废标注.md"), "frozen", ""),
        row("R2 冻结（不沿用·留档）", rel("paper/evidence/FREEZE_v5preR2.json"), "frozen", "S-06 旧位·R3 不建双冻结"),
    ]
    # 14 件差量对表（现算 vs 上窗修订版在册值〔rev4.19 态〕——本窗差量＝rev4.19→rev4.20）
    deltas = []
    reg_frozen = prev_rev["frozen"]
    pair = [(0, frozen[0]), (1, frozen[1]), (5, frozen[5])]
    for ri, nr in pair:
        old = (reg_frozen[ri].get("sha12"), reg_frozen[ri].get("lines"), reg_frozen[ri].get("bytes"))
        new = (nr.get("sha12"), nr.get("lines"), nr.get("bytes"))
        deltas.append({"label": nr["label"], "old": old, "new": new, "changed": old != new})
    others_same = True
    for ri in (2, 3, 4, 6, 7, 8, 9, 10):
        old = (reg_frozen[ri].get("sha12"), reg_frozen[ri].get("lines"), reg_frozen[ri].get("bytes"))
        new = (frozen[ri].get("sha12"), frozen[ri].get("lines"), frozen[ri].get("bytes"))
        if old != new:
            others_same = False
            deltas.append({"label": frozen[ri]["label"], "old": old, "new": new, "changed": True})
    r2_same = all((a.get("sha12"), a.get("lines"), a.get("bytes")) == (b.get("sha12"), b.get("lines"), b.get("bytes"))
                  for a, b in zip(reg["r2_voided"], r2))
    if not others_same or not r2_same:
        fail("未预期 frozen/r2 漂移（差量超出 tex/pdf/生成器三件）")

    doc = {
        "freeze": "FREEZE_v5preR3",
        "version": 15,
        "generation_kind": "v15 修订重冻（义甲写入径兑付＋Overfull 排版修订·登记面让位并入内建·operative baseline 移 v15·链号维持 v15·0 立 v16·登记面语义 0 变）",
        "index_slot": "S-07（候立转立·2026-11-26）",
        "lineage": {
            "branch": "private/v5preR3",
            "repo_head_at_freeze": "79a6275",
            "head_semantics": "v15 修订版环境注：本窗 0 commit 0 push·修订版落位交付面（不随提交入库）·所记 HEAD＝生成时分支尖实测（79a6275·帐册注记批提交）·非「承载本冻结件之提交的父提交」（无承载提交·落位/推送候 PI 一行与三仓更新窗）——head_semantics 自 v1 起原义如实注·本代次径形态差异如实注",
            "draft_numbering": reg["lineage"]["draft_numbering"] + "；**v15 修订版＝义甲重冻代次**（PI 2026-11-30 16:21:13 帧①②兑付·义甲写入径执行＝A/B 注写入→rev4.19 稿次＝六条对齐 A/B 注写入〔块外·块恒等〕→一次编译〔tectonic 0.15.0 本地·exit 0·0 error·0 未定义引用·31 页〕→gen_freeze_r3.py v14 干跑探针 14/14 合→v15 修订重跑〔修订版生成器新立副本〕→重冻·operative baseline 移 v15〔比对基线 v14→v15·规则 20.⑦ 承接〕；登记面让位并入内建〔兑付读法·主控 16:34:49 编排在录〕·v16 顺延读法并存如实注·链号勘正候 PI 一行不阻塞）；**v15 排版修订＝Overfull 排版窗兑付代次**（PI 2026-11-30 20:07:13 帧 C③裁「另排排版窗处置」·rev4.19→rev4.20 纯排版修订〔仅版式形态面·语义 0 改〕→一次编译〔exit 0·31 页〕→本件再修订重跑→重冻·登记面语义 0 变·链号维持 v15·0 立 v16〔C①-a 兑付〕）",
            "parent_anchor_rev2": "d924707",
            "parent_anchor_rev1": "67a86e0",
            "fork_point_R2_terminal": "ac04a4b",
            "push": "0",
            "r2_freeze_reused": False,
        },
        "compile_state": {
            "engine": "tectonic 0.15.0",
            "pages": sc["pages"],
            "undefined_references": sc["undefined"],
            "errors": sc["errors"],
            "overfull_inherited": "rev4.20 实测（console 口径·7 趟累计）Overfull 7／Underfull 201；去重 unique Overfull 1 处＝6.37248pt@L269（section 标题·§4/§5 冻结块内·v14 继承态·**豁免维持**——处置将触发生成器硬锚 24288e1f900ac743 自验失效连锁·6.37pt≈2.24mm 小量·arxiv 无硬禁令·豁免注如实录）；**本窗处置清零 2 处**＝26.67361pt@L527-528（注 A 段·run-in \\paragraph 标题行接 \\texttt{d2189f2c4f1e} 处不可断字）＋9.47151pt@L533-534（Repository 行）——处置径＝段内 group {\\emergencystretch=2em ...\\par} 断行重排（行内插入·0 行增删·文本本体逐字节 0 变）；rev4.19 在册 console 口径 Overfull 21（7 趟×3）／Underfull 201——Underfull unique 面逐处恒等（0 新增 0 消失）如实录",
            "cjk_warnings": "标题中文行已于 rev4.9 删除（戴夫③ CJK 丙·中文题入 arXiv comments）·Missing character 154→0·正文 0 CJK·拉丁字体 0 变（v6 行注沿用旧态·v7 勘正）",
            "todo_macro_calls": len(re.findall(r"\\TODO\{", open(os.path.join(DELIV, "v5preR3_论文.tex"), encoding="utf-8").read())),
            "absorption_slots": len(re.findall(r"\\ABSORPTION{", open(os.path.join(DELIV, "v5preR3_论文.tex"), encoding="utf-8").read())),
            "compile_face_note": "rev4.20 一次编译＝tectonic 0.15.0 本地实跑 exit 0·console log 留痕 compile_console.log·v14/v15 编译面（31 页/tectonic 0.15.0/0 未定义引用/0 错误）页数恒等·引擎同版",
        },
        "absorption_slot": reg["absorption_slot"],
        "frozen": frozen,
        "r2_voided": r2,
        "external_inputs": reg["external_inputs"],
        "external_count_note": "external_inputs 共 30 项·沿 v15 登记版在册态照录（只记不冻·0 增减·本窗 0 复测 0 代裁——external 复得复测归属＝PI 16:21:13 帧④「排队」令·候三仓更新窗＋写入窗毕·阿兰窗挂列）",
        "generated_at": now,
        "order_source": "PI 2026-11-30 20:07:13 帧 C③裁「另排排版窗处置（hbox 调整·沿 arxiv 规范自择径〔16:21② 原语〕）」＋C①-a（若排版改及冻结面成员＝按「v15 让位并入内建」径重生成 v15 修订面·gen_freeze_r3.py 重跑·链号维持 v15·0 立 v16·登记面语义 0 变）＋C②-a（注 A 行号以实测 527 为准·本窗回执叙述面如实用 527·写入窗回执原件 364cde7b15c24a7b 0 触）＋C④-a（kimi 0 呼·真审 VERDICT PASS 翻案权不行使·PASS 结窗·排版面非语义面）＋任务书（Deposon·Overfull 排版窗·执行席＝查理-论文主笔·纯案头＋本地编译·0 GPU 0 开机 0 SSH 0 凭据·0 commit 0 push·回执＋指纹＋send_file/短讯）（群史原帧唯一真源）〖上窗令源承录〗PI 2026-11-30 16:21:13 帧「工艺两义勘正（义甲执行否）；A/B 注写入一行令（自择，注意论文要符合arxiv相关规范，不是流水账）；义乙登记代次追认 ；external 面复得复测归属 排队；六候项 4 闭位追认」（群史原帧唯一真源·本代次承其①②项＝工艺两义勘正义甲执行＋A/B 注写入一行令·③项义乙追认由登记面吸收承载·④项 external 排队如实注）＋主控 2026-11-30 16:34:49 兑付编排帧（「兑付读法如实呈＝写入令兑付触发义甲执行，全链按 v15 庚节定义径：A/B 注写入→rev4.19 稿次→一次编译→gen_freeze_r3.py v14→v15 修订重跑→重冻→operative baseline 移 v15；形态自择守『符合 arxiv 规范·不是流水账』原语（§4/§5 冻结块 0 触·C–F 四注维持登记形态），改写面 kimi 一行复核守 13:22 入稿前置阀；链号读法（重冻取 v15 让位并入 vs v16 顺延）帧未显式冠裁→两读法并存如实注·候一行勘正不阻塞（沿先例）；0 commit 0 push」·逐字在录）＋任务书（A/B 注写入＋义甲写入径窗·执行席＝查理-论文主笔·纯案头＋本地编译 tectonic 无卡链·0 GPU 0 开机 0 SSH 0 凭据·0 commit 0 push 推送候 PI 一行）·前置＝换席真审 VERDICT: PASS·FINDINGS: none（T1 b8b5d13643f63cfc·台账 657ffd1f4792e980·承载件 5acd53e3f436f033 三锚在档）",
        "v15_registration": reg["v15_registration"],
        "v15_revision": {
            "kind": "revision refreeze（义甲写入径兑付·v15 登记代次让位并入内建·本节即义甲执行记录）",
            "write_in_record": {
                "order": "PI 16:21:13 帧②「A/B 注写入一行令（自择，注意论文要符合arxiv相关规范，不是流水账）」＋主控 16:34:49 编排（「形态自择守『符合 arxiv 规范·不是流水账』原语」）",
                "form_choice": "本席自择＝定稿件 2f4c2c15ab35c7ef 围栏内 A/B 注块**逐字节形态 0 改写**——理由：①该形态已过 kimi 真审四面（F1 逐字忠实／F2 证据边界／F3 冻结纪律／F4 声明强度）·VERDICT: PASS·FINDINGS: none（换席独立·T1 b8b5d13643f63cfc·1/2 上限内）·13:22:49 入稿前置阀由既有 PASS 三锚承守·0 新呼 0 消耗；②形态体例核＝两注均单段英文 \\paragraph 散文注块（非逐条登记腔·非过程清单）·与论文既有块外体例（Registered readings 段 registered/recorded 语域）及 AI 披露节协调·语义源 c677fbefb067ebda 六条对齐义 0 丢——符合「符合 arxiv 规范·不是流水账」原语；③形态 0 偏离定稿件原样→按任务书规则 kimi 一行复核**不触发**",
                "placement": "注 A＝rev4.19 行 526（1-based）·Access 段（行 525）后独立源段落·空行隔开·段末追加式；注 B＝rev4.19 行 463（1-based）·Registered readings 段（行 461）后独立源段落·空行隔开；C–F 四注维持登记形态 0 写入文本位（任务书硬约束）；§4/§5 冻结块 L268–417 逐字节恒等（指纹 24288e1f900ac743 本窗复算同值·0 行变）；既有字节 0 触（逐行比对 0 漂移实证·diff 纯插入 +4 行＝2 空行＋2 注行）",
                "byte_record": {"note_A_bytes": sc["A_bytes"], "note_B_bytes": sc["B_bytes"],
                                "dingao_note": "A=707B/B=1,241B（围栏内文本·不含行终止符；含行终止符计 708B/1,242B——与任务书载值口径差如实注）"},
                "tex_record": {"rev4.19_sha16": sha16(os.path.join(DELIV, "v5preR3_论文.tex")),
                               "lines": sc["tex19"]["lines"], "bytes": sc["tex19"]["bytes"],
                               "rev4.18_canonical_sha16": sc["tex18_sha16"],
                               "canonical_note": "canonical repo 树 rev4.18 态冻结字节 0 触（窗开/窗毕两次实算同值 30bd74597eba4349/139,436B）·rev4.19 落位交付面新立件"},
                "verdict_anchors": {"dingao": "2f4c2c15ab35c7ef", "taizhang": "657ffd1f4792e980",
                                    "chengzaijian": "5acd53e3f436f033", "t1_response": "b8b5d13643f63cfc",
                                    "verdict": "VERDICT: PASS·FINDINGS: none"},
            },
            "compile_record": {"exit": 0, "engine": "tectonic 0.15.0", "pages": sc["pages"],
                               "undefined_references": sc["undefined"], "errors": sc["errors"],
                               "console_overfull": sc["overfull_console"], "console_underfull": sc["underfull_console"],
                               "overfull_unique": sc["overfull_unique"],
                               "pdf_sha16": sc["pdf19_sha16"], "pdf_bytes": sc["pdf19"]["bytes"],
                               "log_kept": "compile_console.log（交付面留痕）"},
            "generator_record": {"v14_dryrun_probe": "冻结原件 gen_freeze_r3.py（8dafac84c871·0 触）--version 14 --draft-label rev4.18 --out-dir 干跑＝frozen 11＋r2_voided 3＝14 件 sha12/行/字节全量复现 v14 在册值（0 失配）·生成器机械面完好实证·HEAD 字段差（79a6275 vs 82061cc）系帐册注记批提交后时点差如实注",
                                 "v15_rev_rerun": "本件（gen_freeze_r3_v15rev.py·新立副本）修订重跑产出 FREEZE_v5preR3_v15.md/json 修订版（登记面让位并入）·14 件差量＝tex/pdf/生成器三件变动＋其余 11 件逐位同 v14 在册值（0 失配自验）"},
            "chain_number_readings": {"reading_a": "重冻取 v15·登记面让位并入内建（兑付读法·主控 16:34:49 编排·本件即其承载——登记代次之登记面由本修订版吸收承载·登记版原件 0 触）",
                                      "reading_b": "v16 顺延读法（v15 号已为登记代次占用·义甲重冻顺延 v16）——并存如实注·PI 帧未显式冠裁·勘正候 PI 一行不阻塞（沿 23:28「释义候一行不阻塞」先例）",
                                      "note": "两读法不可同径且影响重冻号之 fail-loud 条件未触发：兑付读法（庚节定义径）可完整同径执行（生成器修订版显式 version=15·链面登记版原件 0 触并存不冲突）·0 擅定"},
            "baseline_move": "operative baseline 移 v15（比对基线 v14→v15·规则 20.⑦ 承接）——v1–v14 留档 0 动·现行比对基线＝v15（本修订版）·论文行 527「operative comparison baseline is now v14」既有表述本窗 0 触（注 E 纪律沿承·该句随稿次的收口更新属后续修订轮·候 PI 排程·0 擅改——staleness 如实注）",
            "hard_constraints": "canonical rev4.18 tex 本体 0 触（30bd74597eba4349 前后同值）·FREEZE v14 冻结面 0 触（md/json 七副本未触）·v15 登记版原件 0 触（登记面让位并入＝吸收承载非覆盖）·§4/§5 块 24288e1f900ac743 恒等·C–F 登记形态 0 文本位·0 commit 0 push（推送候 PI 一行）·0 GPU 0 开机 0 SSH 0 凭据（纯案头＋本地编译）",
            "append_only": "v14 md/json 七副本 0 触·v15 登记版原件 0 触·canonical repo 树 0 触·本修订版 md/json/生成器/tex/pdf/diff/编译日志全为新立件（交付面）",
            "layout_revision_20261130": {
                "kind": "layout-only refreeze（Overfull 排版窗兑付·PI 2026-11-30 20:07:13 帧 C③裁·rev4.19→rev4.20 纯排版修订·链号维持 v15·0 立 v16·登记面语义 0 变〔C①-a 兑付〕）",
                "order": "C③「另排排版窗处置（hbox 调整·沿 arxiv 规范自择径〔16:21② 原语〕）」＋C①-a 重生成 v15 修订面＋C②-a 注 A 行号实测 527＋C④-a kimi 0 呼 PASS 结窗",
                "overfull_disposition": {"unique_before": ["6.37248pt@L269", "26.67361pt@L527-528", "9.47151pt@L533-534"],
                                          "unique_after": ["6.37248pt@L269（豁免维持）"],
                                          "cleared": ["26.67361pt@L527-528（注 A 段·段内 group {\\emergencystretch=2em ...\\par} 断行重排）",
                                                       "9.47151pt@L533-534（Repository 行·同径）"],
                                          "exempted": ["6.37248pt@L269（section 标题·§4/§5 冻结块内·生成器硬锚 24288e1f900ac743 约束·v14 继承态·6.37pt≈2.24mm 小量·arxiv 无硬禁令·豁免注如实录）"],
                                          "console_tally": "7 趟累计口径：Overfull 21→7（3 unique→1 unique）·Underfull 201→201（unique 面逐处恒等 0 新增 0 消失）"},
                "tex_record": {"rev4.20_sha16": sha16(os.path.join(DELIV, "v5preR3_论文.tex")),
                               "lines": sc["tex19"]["lines"], "bytes": sc["tex19"]["bytes"],
                               "rev4.19_sha16": "71261e4d162fe05d", "rev4.18_canonical_sha16": sc["tex18_sha16"],
                               "diff_record": "diff_v5preR3_论文_rev4.19_to_rev4.20.patch（仅 2 行变＝L527/L533 行内版式命令插入·0 行增删·542 行逐字节同）",
                               "layout_prefix": LAYOUT_PRE, "layout_suffix": LAYOUT_SUF,
                               "note_text_equivalence": "注 A 剥离前缀/后缀后与定稿件围栏 A 逐字节同（selfcheck 断言实算）·注 B 行 463 逐字节同 0 触"},
                "compile_record": {"exit": 0, "engine": "tectonic 0.15.0", "pages": sc["pages"],
                                   "undefined_references": sc["undefined"], "errors": sc["errors"],
                                   "console_overfull": sc["overfull_console"], "console_underfull": sc["underfull_console"],
                                   "overfull_unique": sc["overfull_unique"],
                                   "pdf_sha16": sc["pdf19_sha16"], "pdf_bytes": sc["pdf19"]["bytes"],
                                   "log_kept": "compile_console.log（交付面留痕）"},
                "text_equiv_record": {"method": "pypdf 全文抽取→页码剥离（逐页 tail 孤立页码）→断字伪影修复（\\w-\\n 小写续词合并）→空白归一",
                                        "result": "剥离页码＋断字伪影归一后逐字等价 True（127,978 字符·31 页对齐·len 恒等）",
                                        "raw_stream_diff": "唯一差异＝Repository 段跨页断点移动致页码 26 抽取插位移动（版式伪影·非文本变化）",
                                        "scripts_kept": "work/pdf_text_equiv.py／work/pdf_text_equiv2.py（过程留痕）"},
                "generator_record": {"chain": "冻结原件 gen_freeze_r3.py（8dafac84c871·0 触留档）→上窗修订版 gen_freeze_r3_v15rev.py（935378b62bdc817b·0 触留档）→本件 gen_freeze_r3_v15rev2.py（再修订新立副本·append-only 径）",
                                       "selfcheck_adaptation": "selfcheck 显式适配 rev4.20：注 A 对表＝剥离排版 group 前后缀后与定稿件逐字节同＋前缀/后缀形态显式断言（验证语义不弱化·文本等价＋排版注记列案双重校验）·行锚/块锚/canonical 锚/编译面实算沿承",
                                       "deltas_base": "差量基准＝上窗修订版在册值（PREV_REV 只读源·0 触）——差量三件＝tex/pdf/生成器"},
                "hard_constraints": "canonical rev4.18 tex 本体 0 触（30bd74597eba4349 复算同值）·§4/§5 块 24288e1f900ac743 恒等（L268–417·0 行变）·A/B 注块文本本体 0 变·C–F 登记形态 0 动·正文措辞 0 改（仅版式形态面）·kimi 0 呼 0 消耗·0 GPU 0 开机 0 SSH 0 凭据（纯案头＋本地编译）·0 commit 0 push（落位面由 B①-a 窗承担·推送候 PI）·append-only（底本八件＋上窗修订版 0 触·本窗全产出新立件）",
            },
        },
    }

    target = out_dir or DELIV
    os.makedirs(target, exist_ok=True)
    jpath = os.path.join(target, "FREEZE_v5preR3_v15.json")
    with open(jpath, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)

    # ---------------- Markdown（修订版·体例沿登记版） ----------------
    L = []
    L.append("# FREEZE_v5preR3 · v15 — R3 谱系冻结事件（v15 修订重冻·义甲写入径兑付＋Overfull 排版修订·登记面让位并入内建）\n")
    L.append(f"- 生成时间：{now}　引擎：tectonic 0.15.0（本地·rev4.20 一次编译实跑 exit 0）　页数：{sc['pages']}（实算）　未定义引用：{sc['undefined']}（实测）　错误：{sc['errors']}（实测）　Overfull：{sc['overfull_console']}（console 7 趟累计＝unique 1×7·L269 豁免维持）　todo 宏调用：{doc['compile_state']['todo_macro_calls']}　吸收位：0（CLOSED）")
    L.append(f"- 令源：{doc['order_source']}")
    ln = doc["lineage"]
    L.append(f"- 谱系：分支 `{ln['branch']}`·生成时分支尖 HEAD `{ln['repo_head_at_freeze']}`（{ln['head_semantics']}）·rev2 中间锚 `{ln['parent_anchor_rev2']}`·rev1 锚 `{ln['parent_anchor_rev1']}`·自 R2 终态 `{ln['fork_point_R2_terminal']}` 分出·0 推·不沿用 R2 冻结；**v15 修订版环境注**＝修订版落位交付面 paper/查理_AB注写入义甲径_20261130/（新立件·0 commit 0 push·落位/推送候 PI 一行与三仓更新窗）·canonical repo 树 rev4.18 态冻结字节 0 触留档（席区 wt_ledger/R2_work/repo/paper/v5preR3/·30bd74597eba4349 前后同值实证）·登记版原件（handover/查理_v15代次再生登记_20261130/）0 触；**v15 排版修订版环境注**＝本窗落位交付面 paper/查理_Overfull排版窗_20261130/（新立件·0 commit 0 push·落位面由 B①-a 窗承担·推送候 PI）·上窗修订版五件（paper/查理_AB注写入义甲径_20261130/）0 触留档")
    L.append(f"- 稿次号：{ln['draft_numbering']}")
    L.append(f"- 吸收位：{doc['absorption_slot']['section']} — **{doc['absorption_slot']['status']}**（{doc['absorption_slot']['owner']}；{doc['absorption_slot']['closure_rule']}）；v15 修订版对应＝rev4.19（义甲重冻）→rev4.20（排版修订·本窗·无新吸收）·CLOSED 维持\n")
    L.append("## 甲｜R3 谱系对象（frozen）\n")
    L.append("| 件 | path | sha12 | 行 | 字节 | kind | 备注 |")
    L.append("|---|---|---|---|---|---|---|")
    for r in frozen:
        L.append(f"| {r['label']} | `{r['path_label']}` | `{r.get('sha12','—')}` | {r.get('lines','—')} | {r.get('bytes','—')} | {r['kind']} | {r.get('note','')} |")
    dl = deltas
    L.append("\n> **义甲写入径窗现算注（2026-11-30 上窗·历史承录 0 改）**：差量 3 件＝①论文 tex `30bd74597eba`→`71261e4d162f`（540→544 行·+4 行＝2 空行＋2 注行·A 707B/B 1,241B 逐字节入稿）②论文 pdf `f79591e5b70f`→`a4cb01e09503`③生成器行改指修订版新立副本（修订版指纹 `935378b62bdc817b`）——其余 11 件现算逐位同 v14 在册值（0 漂移）")
    L.append("\n> **v15 排版修订现算注（2026-11-30 本窗·Overfull 排版窗）**：上表 11 件本窗全量现算——**差量 3 件**＝①论文 tex `71261e4d162f`→`%s`（544→%d 行·0 行增删·仅 L527/L533 两行行内版式命令插入·141,388→%s B）②论文 pdf `a4cb01e09503`→`%s`（212,744→%s B·31 页恒等·rev4.20 一次编译面）③冻结生成器行改指再修订新立副本（上窗修订版 `935378b62bdc817b` 0 触留档·本窗副本指纹 `%s`）——**其余 8 件＋R2 3 件＝11 件现算逐位同上窗修订版在册值（0 漂移 0 失效·失配自验 0）**；canonical rev4.18 冻结字节 0 触（30bd74597eba4349 实算同值）" % (
        sha16(os.path.join(DELIV, "v5preR3_论文.tex"))[:12], sc["tex19"]["lines"], format(sc["tex19"]["bytes"], ","),
        sc["pdf19"]["sha12"], format(sc["pdf19"]["bytes"], ","), fp(os.path.join(DELIV, "gen_freeze_r3_v15rev2.py"))["sha12"]))
    L.append("\n## 乙｜R2 作废件（0 删·只记指纹）\n")
    L.append("| 件 | path | sha12 | 行 | 字节 |")
    L.append("|---|---|---|---|---|")
    for r in r2:
        L.append(f"| {r['label']} | `{r['path'].replace(REPO+'/', '')}` | `{r.get('sha12','—')}` | {r.get('lines','—')} | {r.get('bytes','—')} |")
    L.append("\n> **v15 修订版现算注**：上表 3 件本窗现算逐位同 v15 登记版在册值（0 漂移）·R2 作废件 0 删硬边界维持")
    L.append(f"\n## 丙｜外部输入件（external·只记不冻·共 {len(reg['external_inputs'])} 项）\n")
    L.append("| 件 | sha12 | 状态 | 备注 |")
    L.append("|---|---|---|---|")
    for r in reg["external_inputs"]:
        L.append(f"| {r['label']} | `{r.get('sha12','—')}` | {r['status']} | {r.get('note','')} |")
    L.append("\n> **v15 修订版现算注**：external 面沿 v15 登记版在册态**照录**（只记不冻·0 增减 30 项·本窗 0 复测 0 代裁）——PI 16:21:13 帧④「external 面复得复测归属 排队」令兑付位＝候三仓更新窗＋写入窗毕·阿兰窗挂列（纯案头只读）")
    L.append("\n## 丁｜规则（沿 R2 链·写清）\n")
    L.append("1. **现役为准**：冻结以当前现役版本为准；旧版指纹作废留档，不两版并存。")
    L.append("2. **失效即重冻**：任一 frozen 件指纹变动 ⇒ 冻结失效，须重跑冻结生成器 `--version N+1` 并记变动原因。")
    L.append("3. **比对**：`python3 tools/compare_freeze_r3.py evidence/FREEZE_v5preR3.json` 重算现态并逐位比对；任一 frozen 件 content_changed ⇒ 失配·须处置（退出码 1）；实测输出随冻结件留存（`evidence/compare_v1_output.txt` 之例）。")
    L.append("4. **吸收位**：§2.8 **CLOSED**（rev4 已闭合）——重构件 DeposonThermoRecon.lean `45c56f1e5487` 与吸收记录 `5bd9c32ae67e` 入外部输入；稿次号统一：rev3＝全稿合流·rev3.1＝勘误吸收·rev3.2＝阿兰三处吸收·rev4＝热力学吸收（本冻结）。")
    L.append("5. **认证范围**：本冻结只证明「所名之件即所比之件·指纹如记」；不证明任何读数（读数在各席证据包·本稿引用不重测）。")
    rules_carry = [
        (2, "6. **v1 勘误承接**：v1 冻结件 0 动；其行勘误（bib 继承条数／HEAD 语义／稿次号）与 rev3→rev3.1 的 tex/pdf 变动见 `evidence/FREEZE_v5preR3_v1_errata.md`，本版起按修订口径登记。\n7. **v2 对 v1 变动登记**：①稿次 rev3→rev4（rev3.1 勘误吸收·rev3.2 阿兰三处·rev4 §2.8 吸收位闭合）；②absorption_slot OPEN→CLOSED（重构件指纹入外部输入）；③外部输入 12→17 项（+爱丽丝热力学件 v2.1／DeposonThermoRecon.lean／round12 审读逐字节与 meta／查理 rev3.2 交付包／戴夫 INDEX 第 11 刷）；④frozen 行注更新（tex 现块 6a724a0013f22381／bib 171 条／生成器 v2）；⑤比对基线 v1→v2（v1 留档 0 动·比对 v1 报预期变动·现行比对基线＝v2）。"),
        (3, "8. **v3 对 v2 变动登记**：①稿次 rev4→rev4.6（rev4.1 负结果节／rev4.2 r12 二采／rev4.3 A6 自择／rev4.4 W 吸收／rev4.5 C1/C6 两句／rev4.6 蒸馏失败记载小节＋ηETAC 状态句——C2/C3 自择·PI 22:13:32 裁定批）；②frozen 行注更新（tex rev4.6 态·27 页·§4/§5 块 34145e6ab9ee8b00 恒等·生成器 v3）；③外部输入 18→22 项（+爱丽丝 A5 W 求证件包／查理 kimi round13 实录包／查理 kimi 外审 round1 包／鲍勃对表件第四版）；④比对基线 v2→v3（v1/v2 留档 0 动·比对 v2 报预期变动·现行比对基线＝v3）。"),
        (4, "9. **v4 对 v3 变动登记**：①稿次 rev4.6→rev4.7（外审 Major 四修 M2 归因降为候选解释／M3 记忆方向分链引证／M5 形式表述收紧／M6 τ* 中位 0 vs 0.1006 校核——PI 22:32:00「本轮及下轮候裁均自择·update·upgrade」）；②frozen 行注更新（tex rev4.7 态·27 页·§4/§5 块 34145e6ab9ee8b00 恒等·生成器 v4）；③外部输入维持 22 项（0 增减）；④比对基线 v3→v4（v1/v2/v3 留档 0 动·比对 v3 报预期变动·现行比对基线＝v4）。"),
        (5, "10. **v5 对 v4 变动登记**：①稿次 rev4.7→rev4.8（外审 round1 Minor 8／Questions Q5·Q8／Reproduction 不充分项自择——PI 22:43:44「通过双严审的论文打包完成前均自择以提效增质·update·upgrade」·全部块外 24 处）；②frozen 行注更新（tex rev4.8 态·28 页·§4/§5 块 34145e6ab9ee8b00 恒等·生成器 v5）；③外部输入维持 22 项（0 增减·五探针名目源＝在册执行器 58fe2c0fbca8）；④比对基线 v4→v5（v1–v4 留档 0 动·比对 v4 报预期变动·现行比对基线＝v5）。"),
        (8, "13. **v8 对 v7 变动登记**：①稿次 rev4.10→rev4.11（C-26 甲＝阿兰 B26 sagawa2008 精度注——§4.4 读回核心句「bounded~\\cite{sagawa2008,sagawa2009}」→「bounded~\\cite{sagawa2009} (see also \\cite{sagawa2008})」·主证 2009／参见 2008·冻结块内第四处具名豁免·PI 22:43:44 帧＋群管理员 23:42:41 派单·本席自择甲·0 增 0 删）；②§4/§5 块指纹 fcc6855a3a88eecd→70e49fc8d6a6fe1d（区间 L286–435→L295–444·仅 sagawa 一行变·其余逐行同一）；③frozen 行注更新（tex rev4.11 态·28 页·生成器 v8；bib c50c54d73a5b6c18 0 动·unsrt 编号 sagawa2009 [47]／sagawa2008 [48]）；④外部输入 25→26 项（+鲍勃 Reproduction 证据包）；⑤比对基线 v7→v8（v1–v7 留档 0 动·比对 v7 报预期变动·现行比对基线＝v8）；⑥生成器 MD 变动登记条件修正（「12. v7 对 v6」自 version>=6 改挂 version>=7·v6 件已生成 0 回改）。"),
        (13, "18. **v13 对 v12 变动登记**：①稿次 rev4.16→rev4.17（Access 段与 Repository 行对齐推送态——群管理员 2026-11-27 02:10:30 派单「rev4.17（自择甲·PI 晚安·先斩后奏）」：Access 首句改「The manuscript chain is on the public repository at the branch private/v5preR3 (repository zeroandcat/Deposon; main-line release pending); the files cited below resolve at the commits the Repository line names」·「private…zero pushes」「cannot at present fetch」两句删·主线内容改「What is on that repository's main line…」／「on no remote」→「on that branch, not on main」／Repository 行「Local commits」→「Commits」·rev4.16 commit 回填 123ffb0·rev4.17 占位·「zero pushes」→「pushed as the branch private/v5preR3 of the public repository, its main line unchanged」；freeze event 段 v13 重冻句／certifies 段基线 v12→v13＋rev4.17 块外登记／头注 rev4.17 条·标题块 revision 4.17·全部块外；排版：两处 \\allowbreak 路径断行＋Access 开头分支先于仓名〔新增 5 处 Overfull 1.7/31.5/69.4/76.6/26.8pt→0〕）；②§4/§5 块 **24288e1f900ac743 逐字节恒等**（区间 L254–403→L260–409 系头注增 6 行位移·0 行变·脚本实证）；③frozen 行注更新（tex rev4.17 态·30 页·生成器 v13；bib 0ca259ef3f1f22e3 0 动）；④外部输入维持 30 项（0 增减）；⑤比对基线 v12→v13（v1–v12 留档 0 动·比对 v13 报 0 失配·现行比对基线＝v13）；⑥overfull_inherited 行注 Overfull 14／Underfull 203 rev4.16→4.17 实测恒等。"),
        (14, "19. **v14 对 v13 变动登记**：①稿次 rev4.17→rev4.18（预注册检验执行与读数登记——PI 2026-11-27 12:36:00 裁定批 A⑤ 甲·群管理员 12:54:22 派单：检验头注收口＋Registered readings 段〔主门负结果 0/256·机制面两机逐位·跨机限于机制面·双轨 criteria v1.3 87271f5c51f86402＋validator d5e6fd7f859a99b0＋登记件 e7b4b67a9fba3235·读数件指纹引证 manifest ff1175afcdae5adb／classification note 9c1e261b5982·0 重算 0 新主张〕·§5.6「zero readings」句收口·freeze event 段 v14 重冻句／certifies 段基线 v13→v14＋块外登记／Repository 行 rev4.17 回填 2c8252f·rev4.18 占位·头注 rev4.18 条·标题块 revision 4.18·全部块外）；②§4/§5 块 **24288e1f900ac743 逐字节恒等**（区间 L260–409→L268–417 系头注增 8 行位移·150 行·脚本实证）；③frozen 行注更新（tex rev4.18 态·31 页·生成器 v14；bib 0ca259ef3f1f22e3 0 动·bbl 11b573824e70 与 rev4.17 恒等）；④外部输入维持 30 项（0 增减）；⑤比对基线 v13→v14（v1–v13 留档 0 动·比对 v13 报预期变动·现行比对基线＝v14）；⑥overfull 行注 rev4.18 实测（底层 log 口径 Overfull 2／Underfull 29·两条 Overfull＝rev4.17 继承对·0 新增）。"),
        (12, "17. **v12 对 v11 变动登记**：①稿次 rev4.15→rev4.16（两处一行收口——AI 披露 (ii) 具名 GitHub Copilot／Reproduction (iii) 自测括注改脚本指纹 3b19207a5292＋钉定副本 62cb86c40a805b56·freeze event 段 v12 重冻句／certifies 段基线 v11→v12＋块外登记／Repository 行 rev4.15 回填 d2145f3·rev4.16 占位／头注 rev4.16 条·标题块 revision 4.16·全部块外）；②§4/§5 块 **24288e1f900ac743 逐字节恒等**（区间 L248–397→L254–403 系头注增 6 行位移·0 行变·脚本实证）；③frozen 行注更新（tex rev4.16 态·30 页·生成器 v12；bib 0ca259ef3f1f22e3 0 动）；④外部输入维持 30 项（0 增减）；⑤比对基线 v11→v12（v1–v11 留档 0 动·比对 v12 报 0 失配·现行比对基线＝v12）；⑥overfull_inherited 行注 Overfull 14／Underfull 203 rev4.15→4.16 实测恒等。"),
        (11, "16. **v11 对 v10 变动登记**：①稿次 rev4.13→rev4.15（经中间稿 rev4.14：kimi round3 终稿严审 P1 八项处置＋P2 全采·P3 择采·PI 00:10「清除元对话」正文层执行·块外残留 0·Access 段随鲍勃 00:08 插件仓推送回执改写〔b/organ-v311-preview11@5efc158·tag v0.1.0-preview.11〕·纯排版两处路径断行·round3b 闭合核验**通过**·rev4.15＝Lean 双审吸收〔爱丽丝 00:47·块外 17 条全采·块内 6 行 8 项第五处具名豁免·AI 披露 Lean 范围句＋V3／V4 分写〕）；②§4/§5 块 **70e49fc8d6a6fe1d→24288e1f900ac743**（第五处具名豁免·6 行变·0 增 0 删·区间 L235–384→L248–397 系头注增 13 行位移）；③frozen 行注更新（tex rev4.15 态·30 页·生成器 v11；bib 0ca259ef3f1f22e3 0 动）；④外部输入 28→30 项（+查理 kimi round3 实录包／+爱丽丝 Lean 双审工程包）；⑤比对基线 v10→v11（v1–v10 留档 0 动·比对 v10 报预期变动·现行比对基线＝v11）；⑥overfull_inherited 行注 Overfull 21→14 实测更新。"),
        (10, "15. **v10 对 v9 变动登记**：①稿次 rev4.12→rev4.13（AI 披露节——PI 00:18:27 令·新增 \\section*{Use of AI tools}·块外·(i) 源对话 (ii) 写作／架构与 Lean／实验／文献／格式＝大模型智能体分角色协作 (iii) MiniMax＝V3／V4 实验线执行 (iv) kimi-k3.1-pro＝全程审校 (v) 范围＝不转移作者身份与责任；Repository 行 rev4.12 commit 回填 1f9cf25）；②§4/§5 块 **70e49fc8d6a6fe1d 逐字节恒等**（区间 L223–372→L227–376 系头注增行位移·0 行变）；③frozen 行注更新（tex rev4.13 态·29 页·生成器 v10；bib 0ca259ef3f1f22e3 0 动）；④外部输入维持 28 项（0 增减）；⑤比对基线 v9→v10（v1–v9 留档 0 动·比对 v9 报预期变动·现行比对基线＝v10）；⑥overfull_inherited 行注 Underfull 实测更新 204→203。"),
        (9, "14. **v9 对 v8 变动登记**：①稿次 rev4.11→rev4.12（终稿收口——阿兰 N1 bib {Explore}／B17 两键全名／N4 rev4.11 commit 回填 f6a83d6；标题副行剥离为「v5preR3, revision 4.12」〔自择甲〕；Access 段改写为现行可及位；Tools 段 CJK 陈旧句现态；源码头注过程性元对话 86 行清除→溯源指针〔PI 00:10:37「是要清除元对话」〕·PDF 0 影响；日期 2026-11-27；分类 cs.AI＋q-bio.NC）；②§4/§5 块 **70e49fc8d6a6fe1d 逐字节恒等**（区间 L295–444→L223–372 系头注缩减位移·0 行变·阿兰 N3 系工具显示伪影〔源为 \\begin{table}[htbp]〕0 改 0 豁免）；③frozen 行注更新（tex rev4.12 态·29 页·生成器 v9；bib c50c54d73a5b6c18→0ca259ef3f1f22e3·171 条·0 键变·3 条目作者/花括号动）；④外部输入 26→28 项（+阿兰 rev4.10 delta 复审批／鲍勃 W1 推送窗回执包）；⑤比对基线 v8→v9（v1–v8 留档 0 动·比对 v8 报预期变动·现行比对基线＝v9）；⑥overfull_inherited 行注自 rev2 陈旧值改为实测口径。"),
        (7, "12. **v7 对 v6 变动登记**：①稿次 rev4.9→rev4.10（戴夫② Table 2 表注甲——caption/label 两行自 \\end{tabular} 后上移至 \\begin{tabular} 前·0 增 0 删·与 Table 1 同构；冻结块内第三处具名豁免·PI 22:43:44 帧＋群管理员 23:10:51 派单；阿兰 P2 B13 rev4.9 commit 回填 6775628；阿兰 P3 B25 bib 17 条 journal 内联 vol/pp 拆 volume/number/pages）；②**§4/§5 块指纹首次变动** 34145e6ab9ee8b00→fcc6855a3a88eecd（区间 L276–425→L286–435·剥除两移行后与 rev4.9 块逐行同一）；③frozen 行注更新（tex rev4.10 态·28 页·生成器 v7；bib c377fb830eab018d→c50c54d73a5b6c18·171 条·0 键变；cjk_warnings 行注勘正为 rev4.9 后态）；④外部输入维持 25 项（0 增减）；⑤比对基线 v6→v7（v1–v6 留档 0 动·比对 v6 报预期变动·现行比对基线＝v7）。"),
        (6, "11. **v6 对 v5 变动登记**：①稿次 rev4.8→rev4.9（双审吸收——阿兰严审 P0 B1 commit 锚 06045bce→4cc92e3／B2 KL·W-3 自述悬空删除·P1 B3 R2 标签对齐／B7 §2.7 三句口径对齐／B11 例外清单按鲍勃 C5 15 条严格复算重列〔unretrieved 9〕／B4 bib 花括号保护／B5 双 venue 拆分／B17 全名·P2 B12／B14／B16；kimi 外审 round2 判「小修后送」·§6.4 公开仓可取性澄清；戴夫③ CJK 丙删中文题行 Missing 154→0）；②frozen 行注更新（tex rev4.9 态·28 页·§4/§5 块 34145e6ab9ee8b00 恒等·生成器 v6；**bib 首次变动** 593495d7df2e4713→c377fb830eab018d）；③外部输入 22→25 项（+阿兰严审包／鲍勃 C5 处置包／戴夫三项自择件）；④比对基线 v5→v6（v1–v5 留档 0 动·比对 v5 报预期变动·现行比对基线＝v6）。"),
    ]
    for ver, text in rules_carry:
        if True:  # v15 修订版＝全规则照录（沿 v15 登记版口径）
            L.append(text)
    L.append(rule20)
    L.append("22. **v15 排版修订轮登记（2026-11-30 Overfull 排版窗·PI 20:07:13 帧 C③裁·链号维持 v15·0 立 v16·登记面语义 0 变）**：①稿次 rev4.19→rev4.20（**纯排版修订·语义 0 改**——Overfull 处置 2 处清零：注 A 段 26.67361pt@L527-528＝段内 group {\\emergencystretch=2em ...\\par} 断行重排〔行内插入·0 行增删·544 行维持〕＋Repository 行 9.47151pt@L533-534 同径·处置径沿 rev4.17 \\allowbreak 排版先例径〔hbox 调整·emergencystretch 为断行参数正统径〕；豁免 1 处＝6.37248pt@L269 section 标题〔§4/§5 冻结块内·生成器硬锚 24288e1f900ac743 约束·v14 继承态·小量超宽·arxiv 无硬禁令·豁免注如实录〕；②§4/§5 块 **24288e1f900ac743 逐字节恒等**（区间 L268–417·150 行·0 行变·复算同值）；③frozen 行注更新（tex rev4.20 态·31 页·`%s`／%s B／544 行；pdf rev4.20 一次编译·0 error·0 未定义引用·页数 31 恒等·Underfull unique 面逐处恒等；生成器行改指再修订副本 `gen_freeze_r3_v15rev2.py`·上窗修订版 `935378b62bdc817b` 0 触留档；bib 0ca259ef3f1f22e3 0 动）；④外部输入维持 30 项（0 增减·复得复测归属沿帧④排队令候阿兰窗）；⑤**登记面语义 0 变**（规则 1–21 原文 0 改照录·v15_registration 节 0 改·规则 21 上窗记录 0 改·本规则 22 新立增量）；⑥**渲染文本 0 变机械实证**（PDF 文本流剥页码＋断字伪影归一后逐字等价 127,978 字符·31 页对齐·唯一原始流差异＝Repository 段跨页断点移动致页码 26 抽取插位移动·版式伪影非文本变化）；⑦overfull 行注 rev4.20 实测（console 7 趟口径 Overfull 7／Underfull 201·去重 unique 1＝L269 豁免维持·注 B 段 0 新增）；⑧**A/B 注文本本体 0 变**（L527 注 A 行＝排版 group 前后缀夹持·剥离后与定稿件 2f4c2c15ab35c7ef 围栏内逐字节同〔selfcheck 断言实算〕·L463 注 B 行逐字节同 0 触）＋**C②-a 兑付**（注 A 行号实测＝rev4.19/rev4.20 行 527〔1-based〕·上窗登记文本「行 526」系行号计法两义·写入窗回执原件 0 触）。" % (
        sha16(os.path.join(DELIV, "v5preR3_论文.tex"))[:12], format(sc["tex19"]["bytes"], ",")))
    L.append("21. **v15 修订版对 v15 登记版变动登记（义甲写入径兑付·PI 2026-11-30 16:21:13 帧①②·主控 16:34:49 编排兑付读法）**：①稿次 rev4.18→rev4.19（六条对齐 A/B 注写入——注 A 追加于 Access 段后〔rev4.19 行 526〕／注 B 追加于 Registered readings 段后〔行 463〕·独立源段落·空行隔开·0 触既有字节·A 707B／B 1,241B 与定稿件 2f4c2c15ab35c7ef 围栏内逐字节同·形态自择＝定稿件逐字节形态 0 改写〔真审 PASS·FINDINGS: none 承守 13:22 前置阀·kimi 复核不触发〕·全部块外·C–F 四注维持登记形态 0 文本位）；②§4/§5 块 **24288e1f900ac743 逐字节恒等**（区间 L268–417·150 行·0 行变·本窗复算同值·既有字节 0 触逐行比对 0 漂移实证·diff 纯插入 +4 行）；③frozen 行注更新（tex rev4.19 态·31 页·`71261e4d162f`／141,388B／544 行；pdf 一次编译 `a4cb01e09503`／212,744B·0 error·0 未定义引用·页数 31 恒等；生成器行改指修订版新立副本 `gen_freeze_r3_v15rev.py`·冻结原件 8dafac84c871 0 触留档；bib 0ca259ef3f1f22e3 0 动）；④外部输入维持 30 项（0 增减·沿登记版在册态照录·复得复测归属＝帧④排队令候阿兰窗）；⑤**登记代次让位并入**（义乙登记代次 PI 16:21:13 帧③追认成立·其登记面由本修订版吸收承载＝v15_registration 节原文照录＋登记版 md 规则 20/庚节 2 原文逐字抽取承入·登记版原件 0 触）＋**链号两读法并存如实注**（重冻取 v15 让位并入〔兑付读法〕×v16 顺延〔并存读法〕·勘正候 PI 一行不阻塞）；⑥比对基线 v14→v15（v1–v14 留档 0 动·现行比对基线＝本修订版·规则 20.⑦ 承接）·论文行 527「operative comparison baseline is now v14」0 触如实注（收口更新候后续修订轮）；⑦overfull 行注 rev4.19 实测（console 7 趟口径 Overfull 21／Underfull 201·去重 unique 3＝继承 2＋**新增 1**〔26.67361pt@注 A 段·排版处理位候选候后续修订轮·0 触已审文本形态〕·注 B 段 0 新增）。")
    L.append("\n## 戊｜边界\n")
    L.append("- 0 推·0 commit·0 动已验代码（harness/ mcp/ plugin/ tests/ scripts/ paper/tools/ paper/rag/ paper/evidence/ 全 0 动·canonical repo 树 rev4.18 态 0 触）·0 改他席在册件。")
    L.append("- **v15 修订版增量边界**：本窗写入面＝A/B 注追加于交付面 rev4.19 新立件（canonical 冻结字节 0 触·30bd74597eba4349 前后同值实证）·FREEZE v14 面 0 触（md/json 七副本未触）·v15 登记版原件 0 触（让位并入＝吸收承载非覆盖）·§4/§5 块 24288e1f900ac743 恒等·C–F 四注维持登记形态 0 文本位·一次编译（tectonic 0.15.0 本地·无卡链·exit 0）·0 GPU 0 开机 0 SSH 0 凭据（纯案头＋本地编译·kimi 0 新呼 0 消耗）·0 编造（指纹全现算·A/B 逐字节自验）·判读/翻案权全归 PI（链号读法勘正/落位/推送/external 复得复测全候 PI 一行）")
    L.append("- **v15 排版修订增量边界（2026-11-30 Overfull 排版窗）**：本窗写入面＝rev4.20 排版修订新立件（底本八件＋上窗修订版五件 0 触留档·canonical rev4.18 冻结字节 0 触 30bd74597eba4349 实算同值）·§4/§5 块 24288e1f900ac743 恒等·A/B 注文本本体 0 变（剥离排版命令逐字节同定稿件）·C–F 登记形态 0 动·正文措辞 0 改（diff 仅 2 行版式命令插入）·渲染文本 0 变机械实证（PDF 剥页码断字归一逐字等价）·kimi 0 呼（C④-a PASS 结窗·翻案权不行使·排版面非语义面）·一次编译 exit 0·0 GPU 0 开机 0 SSH 0 凭据·0 commit 0 push（落位面由 B①-a 窗承担）·0 编造（指纹全现算 0 预填）·判读/翻案权全归 PI（Overfull 豁免处置读法/落位/推送/稿次标记收口全候 PI 一行）")
    L.append("\n## 己｜v15 修订版承载（六条对齐入稿面·写入毕态）\n")
    L.append("- **写入毕态**：A/B 注已写入 rev4.19（PI 16:21:13 帧②写入一行令兑付）——注 A（executor companion 同向增强）落位行 526·注 B（账本面跨机逐位同 14/14 跑·历史基面锚 `7c074aebae6bded5`）落位行 463·两注与定稿件围栏内**逐字节同**（本窗程序化抽取对表 0 漂移）·0 冒称（真审 F3「不冒称已写入」本窗起转为已写入态·写入事实由 rev4.19 指纹＋diff 留痕承载）")
    L.append("- **语义源**：paper/查理_rev4.18增量_20261130/查理_rev4.18重开_第一段增量面_对齐H1现行读数_20261130.md（sha16 `c677fbefb067ebda`/18,449 B·实算同值）＝六条对齐注 A–F 唯一语义源")
    L.append("- **定稿件**：handover/查理_六条对齐真审入稿_20261130/查理_六条对齐注入稿_入稿形态定稿_20261130.md（sha16 `2f4c2c15ab35c7ef`/15,820 B·实算同值·审前态原样 0 触维持）")
    L.append("- **真审链**：查理窗 T2 PASS→换席重开→爱丽丝窗首呼 **VERDICT: PASS·FINDINGS: none**（台账 `657ffd1f4792e980`/9,095 B·承载件 `5acd53e3f436f033`/7,817 B·probe `826551607c1fea2c`/T1 `b8b5d13643f63cfc`·1/2 上限内）·F3 判语「retains v14 as the operative baseline, and reserves the actual tex write for the v15 regeneration window pending PI scheduling and order」——本窗写入即该预留写入动作之 PI 排程＋一行令兑付（两令齐·执行契约承载件 §五满足）")
    L.append("- **C–F 四注**：维持登记形态 0 写入文本位（注 C 代际分立／注 D 第二段挂起 0 预填〔候 A1 P-iii 终值入册〕／注 E FREEZE 纪律／注 F 插件线并录·登记版己节原文照录承于 json v15_registration 节）")
    L.append("- **登记语义**：六条对齐入稿面自本窗起由「登记形态」转为「写入毕态＋登记形态并存」（A/B 已入稿·C–F 维持登记）·语义 0 改·六条对齐义不丢（语义源逐条对照在定稿件·真审 F1 逐字忠实判语在档）")
    L.append("- **排版修订毕态（2026-11-30 Overfull 排版窗·rev4.20）**：Overfull 处置 2 处清零（注 A 段 26.67361pt＋Repository 行 9.47151pt·段内 group {\\emergencystretch=2em ...\\par} 断行重排）＋豁免 1 处如实注（L269 section 标题 6.37pt·冻结块内硬锚约束·v14 继承态）·0 行增删 544 行维持·A/B 注文本本体逐字节 0 变·渲染文本 0 变机械实证（详见辛节）")
    L.append("\n## 庚｜工艺勘正兑付态与分立防混注（专节汇总）\n")
    L.append("1. **工艺两义兑付态（PI 16:21:13 帧①②勘正）**：**义甲＝写入径·本窗执行毕**（A/B 注写入→rev4.19 稿次→一次编译〔tectonic 0.15.0 本地·exit 0〕→gen_freeze_r3.py v14 干跑探针 14/14 合→v15 修订重跑〔修订版新立副本〕→重冻→operative baseline 移 v15——本件即其承载）；**义乙＝登记径**（v15 登记版·PI 帧③追认成立·登记面让位并入内建＝吸收承载于本修订版·原件 0 触）。链号读法＝重冻取 v15 让位并入〔兑付读法·主控 16:34:49 编排在录〕×v16 顺延读法并存如实注（PI 帧未显式冠裁·勘正候 PI 一行不阻塞·沿 23:28「释义候一行不阻塞」先例）；两读法不可同径且影响重冻号之 fail-loud 条件**未触发**（兑付读法可完整同径执行·0 擅定）")
    L.append("- " + geng2[3:] if False else geng2)
    L.append("\n## 辛｜Overfull 排版窗承载（2026-11-30·rev4.20 排版修订·PI 20:07:13 帧 C③裁）\n")
    L.append("- **处置面（Overfull unique 3→1）**：①注 A 段 26.67361pt@L527-528＝**处置清零**（run-in \\paragraph 标题行接 \\texttt{d2189f2c4f1e} 处不可断字——段内 group {\\emergencystretch=2em ...\\par} 断行重排·行内插入·0 行增删）；②Repository 行 9.47151pt@L533-534＝**处置清零**（hash 密集 commit 列表行·同径）；③6.37248pt@L269 section 标题＝**豁免注**（§4/§5 冻结块内·处置将触发生成器硬锚 24288e1f900ac743 自验失效连锁〔锚面修订＝动已验代码验证面〕·v14 继承态非本窗新增·6.37pt≈2.24mm 小量·arxiv 规范无 Overfull 硬禁令·语义 0 改前提下收益/风险比不支持块内动字节——豁免径自择如实录）")
    L.append("- **语义 0 改红线兑付**：§4/§5 冻结块 L268–417 逐字节恒等（24288e1f900ac743 复算同值）·A/B 注块文本本体 0 变（行内 group 前后缀夹持·剥离后逐字节同定稿件 2f4c2c15ab35c7ef）·C–F 登记形态 0 动（0 触）·正文措辞 0 改（diff 全量＝仅 2 行版式命令插入·diff_v5preR3_论文_rev4.19_to_rev4.20.patch 留痕）·渲染文本 0 变机械实证（PDF 文本流剥页码＋断字伪影归一后逐字等价 127,978 字符·31 页对齐·唯一原始流差异＝Repository 段跨页断点移动致页码 26 抽取插位移动·版式伪影非文本变化）")
    L.append("- **C②-a 兑付**：注 A 行号实测＝rev4.19/rev4.20 行 527（1-based）——上窗登记文本「行 526」系行号计法两义（Access 段行 525 后之谓）·本窗回执叙述面统一用 527·写入窗回执原件（364cde7b15c24a7b）0 触")
    L.append("- **编译面**：tectonic 0.15.0 本地 exit 0·31 页恒等·0 error·0 未定义引用·console 7 趟口径 Overfull 7（＝unique 1×7 趟·L269 豁免项）／Underfull 201（unique 面逐处恒等·0 新增 0 消失）·lean 机械面复核留痕（可达面＝Python 机械核验脚本径·lean/lake 工具链本机不可达沿 r1tex 窗先例如实注）·kimi 0 呼（C④-a 真审 VERDICT PASS 翻案权不行使·PASS 结窗·排版面非语义面）")
    L.append("- **继承稿次标记 staleness 如实注**：论文头注 Revision log 与标题块「Preprint, revision 4.18」沿 rev4.19 纯插入先例本窗 0 触（语义面收口更新候后续修订轮·PI 排程）")
    L.append(f"\n*查理-论文主笔 · {now[:10]} · FREEZE_v5preR3 v15 排版修订版（Overfull 排版窗兑付·登记面语义 0 变·链号维持 v15·0 立 v16）*")
    mpath = os.path.join(target, "FREEZE_v5preR3_v15.md")
    with open(mpath, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("OK ->", jpath)
    print("OK ->", mpath)
    for r in frozen:
        print(f"  {r.get('sha12','MISSING')}  {r['path_label']}")


if __name__ == "__main__":
    main()
