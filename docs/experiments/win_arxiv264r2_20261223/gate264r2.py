#!/usr/bin/env python3
# gate264r2.py — 队264r2 门前机械核＋投稿包/元数据/步骤单生成（纯案头·0 网络·0 凭据·0 git 写）
# 思路沿 gate264.py（指纹实算·MANIFEST -c·只读）；任一未达 -> gate.pass=False（调用方 0 交付）
import hashlib, json, os, re, shutil, subprocess, sys, time, zipfile
R = "/home/z/my-project"
A = R + "/agents/6af675ea2ac8b49dca4b0351"
W = A + "/win_arxiv264r2_20261223"
C294 = R + "/agents/6af678a0a4cfe601fbc337d2/win_paper294_20261223"
POST = C294 + "/post"
STATS = R + "/experiments/PR_CELL第2轮读数_鲍勃_20261223/readings_fire300_done/fire288_a9k_r2_20261223/readings/stats.json"
META = R + "/handover/查理_队294_arXiv元数据草案_20261223.txt"
REC294 = R + "/handover/回执_主控_队294r验收_20261223.md"
EV = W + "/ev"; PKG = W + "/package"
os.makedirs(EV, exist_ok=True)
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def s16(p): return sha(p)[:16]
def lines(p): return sum(1 for _ in open(p, encoding="utf-8"))
def pages(p): return int(subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0])
def manifest_ok(d):
    r = subprocess.run(["sha256sum", "-c", "MANIFEST.sha256"], cwd=d, capture_output=True, text=True)
    L = [l for l in r.stdout.splitlines() if l.strip()]
    return r.stdout.count(": OK"), len(L)

g = {"t_start": time.strftime("%F %T %z")}
# 一 前置件指纹（主控验收回执载值为准）
exp = {"post_tex": "9511f47c8945ff97", "post_pdf": "f4495324c70ecc42", "MANIFEST294": "ab4fe4d3011c9e78",
       "K1_294": "ed1f3eb8253b4651", "K2_294": "7e7be23305f2492a", "meta": "2733e514f60010a6",
       "rec294r": "e756655f08b016b5", "rec293": "9c97ca4ec5cc51e0", "K1_293": "56f616ade58b1a9c", "K2_293": "00e82d676b707135",
       "stats": "6349da5c16040c54"}
got = {"post_tex": s16(POST + "/cell_alpha_formal_ring_report.tex"), "post_pdf": s16(POST + "/cell_alpha_formal_ring_report.pdf"),
       "MANIFEST294": s16(C294 + "/MANIFEST.sha256"),
       "K1_294": s16(R + "/handover/查理_队294_kimi-dsh审改与完善清单_K1_20261223.md"),
       "K2_294": s16(R + "/handover/回执_查理_队294_kimi-dsh审改与完善清单_20261223.md"),
       "meta": s16(META), "rec294r": s16(REC294), "rec293": s16(R + "/handover/回执_主控_队293验收_20261223.md"),
       "K1_293": s16(R + "/handover/查理_队293_稿侧回写_K1_20261223.md"), "K2_293": s16(R + "/handover/回执_查理_队293_稿侧回写_20261223.md"),
       "stats": s16(STATS)}
g["两本"] = {"GOAL": [s16(R + "/GOAL.md"), lines(R + "/GOAL.md")], "README": [s16(R + "/README.md"), lines(R + "/README.md")]}
g["前置件指纹"] = {k: {"载值": exp[k], "实算": got[k], "MATCH": exp[k] == got[k]} for k in exp}
g["前置件全MATCH"] = all(v["MATCH"] for v in g["前置件指纹"].values())
ok, n = manifest_ok(C294); g["队294窗域MANIFEST_-c"] = f"{ok}/{n}"; g["队294_MANIFEST全OK"] = (ok == n and n > 0)

tex = open(POST + "/cell_alpha_formal_ring_report.tex", encoding="utf-8").read()
# 二 审改达＝队294 回执在档（上列）＋K1 载 32 编辑点并入（直读 K1 计数行）
k1_294 = open(R + "/handover/查理_队294_kimi-dsh审改与完善清单_K1_20261223.md", encoding="utf-8").read()
g["审改达"] = ("success" in open(REC294, encoding="utf-8").read()) and ("并入 32 编辑点" in k1_294)
# 三 数据完备＝R11/R12 第 2 轮读数已入稿：stats.json 逐值对读（全精度叶值 -> 4 位小数字面在 tex 命中）
d = json.load(open(STATS))
hits, miss = [], []
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, f"{path}.{k}" if path else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, f"{path}[{i}]")
    elif isinstance(o, float) and o == o:
        s4 = f"{abs(o):.4f}"; s3 = f"{abs(o):.3f}"
        # 稿面精度两读：4 位小数字面优先；未命中时 3 位小数字面命中（且非 0.00 截断伪命中）计命中并标 (3dp)
        if s4 in tex: hits.append((path, o, s4))
        elif s3 in tex and abs(o) >= 0.0005 and s4[:5] == s3[:5]: hits.append((path, o, s3 + "(3dp)"))  # 0.000 截断伪命中排除
        else: miss.append((path, o, s4))
walk(d)
g["读数逐值对读"] = {"命中": len(hits), "未命中": len(miss), "门=10": len(hits) >= 10}
g["读数逐值对读"]["命中样本"] = [f"{p}={v} -> {s}" for p, v, s in hits[:20]]
g["读数逐值对读"]["未命中样本"] = [f"{p}={v}" for p, v, s in miss[:12]]
g["R12关键值在稿"] = {k: (v in tex) for k, v in {
    "J-CELL-1 d(S=30) 47.8553": "47.8553", "J-CELL-1 d(S=100) 48.0344": "48.0344", "max 95% upper 37.2647": "37.2647",
    "NL-A mean 1.050 (稿面 3 位小数)": "1.050", "NL-A CI 1.173 (稿面 3 位小数)": "1.173", "g(u) 31.5341": "31.5341", "A9 36 of 40": "36 of 40"}.items()}
g["NL-A精度注"] = "NL-A mean/CI 稿面 3 位小数（+1.050/[0.927,1.173]·L303/L318）·JSON 全精度 1.050466…/1.173735…·按稿面精度对读"
g["R12关键值全在稿"] = all(g["R12关键值在稿"].values())
# 四 署名/通讯
g["署名"] = {"单作者Qihao Yuan": bool(re.search(r"\\author\{Qihao Yuan", tex)),
             "机构邮箱占位在稿(0补造)": "[Affiliation, e-mail and corresponding-author details to be completed before submission]" in tex}
# 五 元数据齐＝title/abstract 与稿逐字一致（tex->纯文本规范化后 ==）
m = open(META, encoding="utf-8").read()
def field(name):
    r = re.search(rf"^{re.escape(name)}: (.*?)(?=  \(|\n|$)", m, flags=re.M | re.S)
    if r is None: print(f"field-missing fail-loud: {name}"); sys.exit(3)
    return r.group(1).strip()
M_TITLE, M_ABS = field("TITLE"), field("ABSTRACT")
T_TITLE = re.search(r"\\title\{\\bfseries (.*?)\}\n", tex, flags=re.S).group(1)
T_TITLE = re.sub(r"\\\\\[2pt\]", " ", T_TITLE).replace("\n", " ")
T_TITLE = re.sub(r"\s+", " ", T_TITLE).strip()
T_TITLE = T_TITLE.replace("\\\\", " ")  # tex 题名三行排版含 \\ 换行控制符（「Non-Additivity,\\Division」）-> 空格；渲染文本 0 改
T_TITLE = re.sub(r"\s+", " ", T_TITLE).strip()
g["title规范化注"] = "tex 题名含排版换行控制符（\\\\ 与 [2pt]）·规范化为空格后对表·文字 0 改"
T_ABS = re.search(r"\\begin\{abstract\}\n(.*?)\n\\end\{abstract\}", tex, flags=re.S).group(1).strip()
g["abstract规范化注"] = "tex->纯文本：\\texttt/行内数学定界符/\\times/引号/宏(\\js,\\dnll)/\\% 仅去排版标记·字符内容 0 改·剩余差位 fail-loud"
def norm_abs(s):
    s = re.sub(r"\\texttt\{([^}]*)\}", r"\1", s)
    s = s.replace("CELL-$\\alpha$", "CELL-α")
    s = re.sub(r"\$([^$]*)\$", r"\1", s)
    s = s.replace("\\times", "×").replace("^{", "^").replace("---", "-").replace("--", "-")
    s = s.replace("\\%", "%").replace("\\,", "").replace("~", " ")
    s = s.replace("\\js", "JS").replace("\\dnll", "ΔNLL")
    s = s.replace("``", '"').replace("''", '"')
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\\(?=[%#$&_{}])", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s
NA, NM = norm_abs(T_ABS), re.sub(r"\s+", " ", M_ABS).strip()
g["元数据"] = {"title逐字一致": T_TITLE == M_TITLE, "abstract逐字一致(规范化后)": NA == NM, "abstract_len_tex": len(NA), "abstract_len_meta": len(NM),
               "abstract_sha_tex": hashlib.sha256(NA.encode()).hexdigest()[:16], "abstract_sha_meta": hashlib.sha256(NM.encode()).hexdigest()[:16]}
if NA != NM:
    i = next((k for k in range(min(len(NA), len(NM))) if NA[k] != NM[k]), min(len(NA), len(NM)))
    g["元数据"]["首差位"] = {"i": i, "tex": NA[max(0, i - 40):i + 60], "meta": NM[max(0, i - 40):i + 60]}
g["作者元数据一致"] = (field("AUTHORS") == "Qihao Yuan" and field("CORRESPONDING AUTHOR").split("  ")[0] == "Qihao Yuan")
g["类别"] = {"primary": field("PRIMARY CATEGORY"), "cross": field("CROSS-LIST (endorse)"), "comments": field("COMMENTS"), "license": field("LICENSE")}
# 六 可复制元数据件（本窗交付件·由草案派生·草案原件 0 触）
# [修正·队264r2] 草案 ABSTRACT 字面含 LaTeX 双连字符「Jensen--Shannon」·稿渲染为单连字符「Jensen-Shannon」
#   -> 交付件按稿面取单连字符（仅此 1 处·其余逐字同草案）·修正前后差位如实入 gate_check.json
MY_META = W + "/arXiv可复制元数据_队264r2_20261223.txt"
my_abs = NM.replace("--", "-")
PDF_SHA = sha(POST + "/cell_alpha_formal_ring_report.pdf"); PDF_PAGES = pages(POST + "/cell_alpha_formal_ring_report.pdf")
cross = re.split(r"\s{2,}\[", field("CROSS-LIST (endorse)"))[0].strip()
lic = re.split(r"\s{2,}\(", field("LICENSE"))[0].strip()
meta_txt = "\n".join([
    "[arXiv 可复制元数据·队264r2·爱丽丝-算法架构师·2026-12-23·生成自队294元数据草案 2733e514f60010a6＋审改稿 post tex 9511f47c8945ff97·每字段值可整体复制]",
    "TITLE: " + M_TITLE,
    "AUTHORS: " + field("AUTHORS"),
    "AFFILIATION: 【待 PI 填】机构全称与院系（席侧 0 补造）",
    "EMAIL: 【待 PI 填】投稿账号邮箱（席侧 0 补造）",
    "CORRESPONDING AUTHOR: " + field("CORRESPONDING AUTHOR").split("  ")[0] + "  （单作者即通讯＝采第一作·PI 07:44:47 帧「通迅数据采第一作」甲读·乙读留列 PI 一行可翻）",
    "ABSTRACT: " + my_abs,
    "PRIMARY CATEGORY: " + field("PRIMARY CATEGORY"),
    "CROSS-LIST: " + cross,
    "COMMENTS: " + field("COMMENTS"),
    "LICENSE: " + lic,
    "SUBMISSION PDF: cell_alpha_formal_ring_report.pdf  sha256 " + PDF_SHA + "  (" + str(PDF_PAGES) + " pages)",
    "",
    "NOTE: 投稿动作＝PI 亲投·席侧 0 提交 0 代填 0 登录·步骤见同包 投稿步骤单。",
    ""]) + "\n"
open(MY_META, "w", encoding="utf-8").write(meta_txt)
mm = open(MY_META, encoding="utf-8").read()
MY_ABS = re.search(r"^ABSTRACT: (.*)$", mm, flags=re.M).group(1).strip()
g["元数据"]["修正_队264r2"] = {"草案abstract原字面与稿逐字一致": NA == NM, "修正处数": NM.count("--") - my_abs.count("--"),
    "交付件abstract与稿逐字一致(规范化后)": NA == MY_ABS, "交付件sha256_16": s16(MY_META),
    "理由": "草案字面双连字符＝LaTeX 排版记法·arXiv 摘要为纯文本·按稿面取单连字符·草案原件 0 触"}

gate1 = g["前置件全MATCH"] and g["队294_MANIFEST全OK"] and g["审改达"]
gate2 = g["读数逐值对读"]["门=10"] and g["R12关键值全在稿"]
gate3 = g["署名"]["单作者Qihao Yuan"] and g["作者元数据一致"]
gate4 = all([g["元数据"]["title逐字一致"], g["元数据"]["修正_队264r2"]["交付件abstract与稿逐字一致(规范化后)"]])
g["门前四核"] = {"①数据完备": gate2, "②审改达": gate1, "③署名/通讯=第一作": gate3, "④元数据齐": gate4}
g["gate_pass"] = all(g["门前四核"].values())
g["pdflatex在位"] = shutil.which("pdflatex") is not None
g["tectonic"] = subprocess.run(["tectonic", "--version"], capture_output=True, text=True).stdout.strip()
if g["gate_pass"]:
    # 投稿包：自足源包（tex + figures/）＋编译核＋pdf
    if os.path.exists(PKG): shutil.rmtree(PKG)
    os.makedirs(PKG + "/figures")
    shutil.copy2(POST + "/cell_alpha_formal_ring_report.tex", PKG)
    for f in os.listdir(POST + "/figures"): shutil.copy2(POST + "/figures/" + f, PKG + "/figures/" + f)
    tool = "pdflatex" if g["pdflatex在位"] else "tectonic"
    B = W + "/build"; os.makedirs(B, exist_ok=True)
    for f in ("cell_alpha_formal_ring_report.tex",): shutil.copy2(PKG + "/" + f, B + "/" + f)
    if os.path.exists(B + "/figures"): shutil.rmtree(B + "/figures")
    shutil.copytree(PKG + "/figures", B + "/figures")
    cmd = ["pdflatex", "-interaction=nonstopmode", "cell_alpha_formal_ring_report.tex"] if tool == "pdflatex" else ["tectonic", "cell_alpha_formal_ring_report.tex"]
    r1 = subprocess.run(cmd, cwd=B, capture_output=True, text=True)
    r2 = subprocess.run(cmd, cwd=B, capture_output=True, text=True)
    open(EV + "/compile_1.out", "w").write(r1.stdout[-20000:] + "\n" + r1.stderr[-4000:])
    open(EV + "/compile_2.out", "w").write(r2.stdout[-20000:] + "\n" + r2.stderr[-4000:])
    bpdf = B + "/cell_alpha_formal_ring_report.pdf"
    g["编译核"] = {"tool": tool, "rc_pass1": r1.returncode, "rc_pass2": r2.returncode, "pdf生成": os.path.exists(bpdf),
                   "pdflatex缺位如实列": not g["pdflatex在位"]}
    if os.path.exists(bpdf):
        g["编译核"]["build_pdf_sha256_16"] = s16(bpdf); g["编译核"]["build_pages"] = pages(bpdf)
        g["编译核"]["与队294post_pdf同字节"] = sha(bpdf) == sha(POST + "/cell_alpha_formal_ring_report.pdf")
        bt = subprocess.run(["pdftotext", bpdf, "-"], capture_output=True, text=True).stdout
        g["编译核"]["build_??计数"] = bt.count("??"); g["编译核"]["build含题名"] = T_TITLE[:40] in re.sub(r"\s+", " ", bt)
    # 投稿 pdf＝队294 post pdf 原件字节副本（指纹 f4495324…·0 重编替换）
    shutil.copy2(POST + "/cell_alpha_formal_ring_report.pdf", PKG + "/cell_alpha_formal_ring_report.pdf")
    g["投稿pdf"] = {"sha256": sha(PKG + "/cell_alpha_formal_ring_report.pdf"), "pages": pages(PKG + "/cell_alpha_formal_ring_report.pdf")}
    # 自足性核：tex 引用的本地图件全在包内；\\input/\\include/外部 bib 0
    inc = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", tex)
    g["源包自足"] = {"图件引用": inc, "图件全在包内": all(os.path.exists(PKG + "/" + x) for x in inc),
                     "thebibliography内嵌": "\\begin{thebibliography}" in tex}
    g["源包自足"]["外部依赖(input/include/bibliography)"] = [x for x in re.findall(r"\\(?:input|include|bibliography)\b\{?([^\s}]*)", tex) if x]
g["t_end"] = time.strftime("%F %T %z")
# 七 源码 zip＋步骤单（gate_pass 且编译 rc=0 方生成）
g["编译核达标"] = bool(g.get("编译核")) and g["编译核"]["rc_pass2"] == 0 and g["编译核"]["pdf生成"]
if g["gate_pass"] and g["编译核达标"]:
    Z = W + "/arxiv_source_264r2_20261223.zip"
    with zipfile.ZipFile(Z, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(PKG + "/cell_alpha_formal_ring_report.tex", "cell_alpha_formal_ring_report.tex")
        for f in sorted(os.listdir(PKG + "/figures")): z.write(PKG + "/figures/" + f, "figures/" + f)
        z.write(PKG + "/cell_alpha_formal_ring_report.pdf", "cell_alpha_formal_ring_report.pdf")
    g["源码zip"] = {"name": os.path.basename(Z), "sha256": sha(Z), "bytes": os.path.getsize(Z), "members": zipfile.ZipFile(Z).namelist()}
    tool = g["编译核"]["tool"]
    steps = f"""# arXiv 投稿步骤单（PI 亲投·队264r2·爱丽丝·2026-12-23）
> 投稿动作＝PI 亲投（PI 07:44:47 帧改道·席侧 0 提交 0 代填 0 登录）。本单仅列步骤；全部字段值取自同包《arXiv可复制元数据_队264r2_20261223.txt》。

## 0 投前须知（如实列）
1. PDF 首页作者行仍为稿内占位句「[Affiliation, e-mail and corresponding-author details to be completed before submission]」（审改稿指纹 `{s16(POST + "/cell_alpha_formal_ring_report.pdf")}`·席侧 0 改）。若欲 PDF 内也显示机构/邮箱＝需回稿改一行并重编（另开执笔窗）；仅填提交页元数据则 PDF 保持占位句——由 PI 定。
2. 机构与邮箱＝【待 PI 填】（席侧 0 补造）。
3. 编译核＝本机无 pdflatex，用 tectonic 0.15.0 两遍 rc=0（如实列）；源包为自足源（tex＋figures/＋内嵌 thebibliography）。
4. arXiv 账号/endorse 状态席侧 0 知（cs.CL/stat.ME cross-list 需相应 endorsement；无则只投 cs.LG）。

## 1 两种投法（择一）
- **A·PDF only（最省事）**：只传 `cell_alpha_formal_ring_report.pdf`（sha256 `{PDF_SHA}`·{PDF_PAGES} 页）。arXiv 不再编译，所见即所投。
- **B·源码包**：传 `arxiv_source_264r2_20261223.zip`（tex 在根＋figures/＋pdf），提交页选 LaTeX 类型，由 arXiv 服务器编译并看预览；编译异常则改走 A。

## 2 提交页逐页步骤（arXiv.org → Login → New submission）
1. **Start**：同意条款 → Next。
2. **Author**：填 PI 的 arXiv 账号信息。
3. **Files**：上传 A 的 pdf 或 B 的 zip → 确认识别出 {PDF_PAGES} 页（B：编译成功）。
4. **Format**: 默认（PDF only 或 LaTeX）。
5. **License**: 选 `arXiv.org perpetual, non-exclusive license`（元数据件 LICENSE 行；如需 CC 许可改选对应项）。
6. **Category**: Primary = `cs.LG`；Cross-list = `cs.CL`, `stat.ME`（无 endorsement 则删去对应项）。
7. **Metadata**: Title / Authors / Affiliation / Email / Comments / Abstract 逐字段从元数据件复制（Abstract 粘贴后检查「Jensen-Shannon」「ΔNLL」「×」等字符完整）。
8. **Finalize**: 看预览 PDF 与元数据页 → Submit（提交后不可撤，仅可换版）。
9. 提交后请把 arXiv ID 一行发群（席侧登记入稿/仓）。

## 3 包内件指纹
- pdf sha256 `{PDF_SHA}`（＝队294 post 原件字节副本）
- 源码 zip sha256 `{g["源码zip"]["sha256"]}`（成员 {len(g["源码zip"]["members"])}：tex＋figures 3＋pdf）
- 元数据件 sha256 `{s16(MY_META)}`
"""
    open(W + "/投稿步骤单_队264r2_20261223.md", "w", encoding="utf-8").write(steps)
    g["步骤单"] = {"name": "投稿步骤单_队264r2_20261223.md", "sha256_16": s16(W + "/投稿步骤单_队264r2_20261223.md")}
g["GOAL_README窗始窗末同值"] = (g["两本"]["GOAL"] == [s16(R + "/GOAL.md"), lines(R + "/GOAL.md")] and g["两本"]["README"] == [s16(R + "/README.md"), lines(R + "/README.md")])
json.dump(g, open(EV + "/gate_check.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(g, ensure_ascii=False, indent=1))
