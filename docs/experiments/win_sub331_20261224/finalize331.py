#!/usr/bin/env python3
"""team-331 finalize package (alice seat): writes steps sheet, README (with COMPUTED fingerprints only),
delivery MANIFEST + window MANIFEST (relative paths) for the files present at run time. 0 git / 0 network."""
import hashlib, json, os, re, subprocess, sys
ROOT = "/home/z/my-project"
A = ROOT + "/home/z675ea"  # placeholder guard (unused)
A = ROOT + "/agents/6af675ea2ac8b49dca4b0351"
W = A + "/win_sub331_20261224"; EV = W + "/ev"; B = W + "/build"
DST = ROOT + "/交付_队331_csAI投稿包_r3_20261224"
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def s16(p): return sha(p)[:16]
PDF = DST + "/cell_alpha_formal_ring_report.pdf"
pdf_sha = sha(PDF)
# compile-check evidence (computed)
comp = {"compile_rc": None, "build_pages": None, "build_pdf_same_bytes_as_post": None, "qq_in_build_pdf_text": None, "float_too_large_in_log": None, "undefined_refs_in_log": None}
out = open(EV + "/compile_1.out", encoding="utf-8", errors="ignore").read()
m = re.search(r"rc=(\d+)", out)
if m: comp["compile_rc"] = int(m.group(1))
bp = B + "/cell_alpha_formal_ring_report.pdf"
if os.path.exists(bp):
    comp["build_pages"] = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", bp], capture_output=True, text=True).stdout).group(1))
    comp["build_pdf_same_bytes_as_post"] = (sha(bp) == pdf_sha)
    txt = subprocess.run(["pdftotext", bp, "-"], capture_output=True).stdout.decode("utf-8", "ignore")
    comp["qq_in_build_pdf_text"] = txt.count("??")
    log = open(B + "/cell_alpha_formal_ring_report.log", encoding="utf-8", errors="ignore").read()
    comp["float_too_large_in_log"] = len(re.findall(r"Float too large", log))
    comp["undefined_refs_in_log"] = len(re.findall(r"undefined", log, flags=re.I)) + len(re.findall(r"multiply", log, flags=re.I))
    comp["tool"] = "tectonic (pdflatex absent on host; listed as-is; team-264r2 precedent)"
json.dump(comp, open(EV + "/compile_check.json", "w"), ensure_ascii=False, indent=1)
# post pdf text sanity (the file PI uploads)
ptxt = subprocess.run(["pdftotext", "-f", "1", "-l", "1", PDF, "-"], capture_output=True).stdout.decode("utf-8", "ignore")
post_chk = {"pages": int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", PDF], capture_output=True, text=True).stdout).group(1)),
            "title_on_p1": "A Pre-Registered Test of a Candidate Habit-Cell" in ptxt.replace("\n", " "),
            "author_on_p1": "Qihao Yuan" in ptxt,
            "affiliation_on_p1": "School of Chemistry and Life Resources, Renmin University of China" in ptxt.replace("\n", " "),
            "email_at_sign_p1": ptxt.count("@"), "bracket_placeholder_p1": ptxt.count("[Affiliation")}
json.dump(post_chk, open(EV + "/post_pdf_check.json", "w"), ensure_ascii=False, indent=1)
# ---------------- steps sheet ----------------
steps = f"""# arXiv 投稿步骤单（PI 亲投·队331·cs.AI 主投版·包号 r3·爱丽丝-算法架构师·2026-12-24）
> 投稿动作＝PI 亲投（席侧 0 提交 0 代填 0 登录）。本单仅列步骤；全部字段值取自同包《arXiv可复制元数据_r4_队343_20261224.txt》（＝查理队343 元数据 r4 字节副本）。

## 0 投前须知（如实列）
1. **主投类别＝cs.AI**（PI 12-23 19:15:27 帧「主投限定已获背书的cs.AI」·元数据件 PRIMARY CATEGORY 行逐字在位）。cross-list 候选＝cs.CL；stat.ME（须相应 endorsement，无则删去）。
2. **邮箱＝PI 上传时自填**（PI 12-23 21:38:26 帧）：元数据件 0 邮箱行；ORCID 未获留空（席侧 0 补造）。机构已载＝School of Chemistry and Life Resources, Renmin University of China（公开继承值）；PDF 首页作者块已含机构与通讯作者行、0 邮箱。
3. **终稿采认暂缓注〔A-1〕**（PI 0838「暂缓，若多阴性成果，则应再接再厉」）＝本包＝投稿就绪件；投与否、何时投＝PI 亲裁。
4. **已知版式/文字残项 2（队343 验收留列·席侧 0 改）**：①图1 编译告警「Float too large for page by 77pt」（队330 底本沿承·投稿 pdf 为队343 post 原件）②§11「Not measured」末悬垂片段（删改候选）。是否回稿处理＝PI 一行。
5. 编译核＝本机无 pdflatex，用 tectonic 单遍 rc={comp["compile_rc"]}·build {comp["build_pages"]} 页（见 README 指纹表下方「编译核」）。

## 1 两种投法（择一）
- **A·PDF only（最省事·所见即所投）**：只传 `cell_alpha_formal_ring_report.pdf`（{post_chk["pages"]} 页·sha256 `{pdf_sha}`）。
- **B·源码包**：传 `arxiv_source_331_r3_20261224.zip`（tex 在根＋figures/ 3＋pdf），提交页选 LaTeX 类型，由 arXiv 服务器编译并看预览；编译异常或版式有异则改走 A。

## 2 提交页逐页步骤（arXiv.org → Login → New submission）
1. **Start**：同意条款 → Next。
2. **Author**：填 PI 的 arXiv 账号信息。
3. **Files**：上传 A 的 pdf 或 B 的 zip → 确认识别出 {post_chk["pages"]} 页（B：编译成功）。
4. **Format**：默认（PDF only 或 LaTeX）。
5. **License**：选 `arXiv.org perpetual, non-exclusive license`（元数据件 LICENSE 行；如需 CC 许可改选提交页对应项）。
6. **Category**：Primary = `cs.AI`；Cross-list = `cs.CL`, `stat.ME`（无 endorsement 则删去对应项）。
7. **Metadata**：Title / Authors / Affiliation / Email / Comments / Abstract 逐字段从元数据件复制（Email 由 PI 自填；Abstract 粘贴后检查「Jensen--Shannon」「ΔNLL」「×」等字符完整——纯文本惯例可作单连字符「Jensen-Shannon」，队264r2 主控知情位沿）。
8. **Finalize**：看预览 PDF 与元数据页 → Submit（提交后不可撤，仅可换版）。
9. 提交后请把 arXiv ID 一行发群（席侧登记入稿/仓）。

## 3 包内件指纹
见同包 README_队331_csAI投稿包r3_20261224.md「指纹表」（sha256 全值·本窗实算）。
"""
open(DST + "/投稿步骤单_队331_r3_20261224.md", "w", encoding="utf-8").write(steps)
# ---------------- README (fingerprints computed below, table inserted) ----------------
names = sorted(os.listdir(DST))
files = []
for n in names:
    p = DST + "/" + n
    if os.path.isfile(p): files.append((n, p))
    else:
        for f in sorted(os.listdir(p)): files.append((n + "/" + f, p + "/" + f))
rows = "\n".join(f"| `{r}` | `{sha(p)}` | {os.path.getsize(p):,} |" for r, p in files)
b04 = json.load(open(EV + "/b04_release_scope.json"))
c = b04["classes"]
readme = f"""# README·队331 cs.AI 主投版投稿包 r3（2026-12-24·爱丽丝-算法架构师）

**取用＝队343 终版 post（pdf/tex）＋元数据 r4（查理·字节副本）·包号 r3 沿任务书**（队330 post tex/pdf 与元数据 r3 让位·队264r2 旧交付目录与队330/队343 交付目录均 0 触·仅此注明让位）。投稿动作＝PI 亲投；本包＝投稿就绪件；arXiv 终稿采认暂缓注〔A-1〕如实载于步骤单 §0.3。

## 一、包内容（{len(files)} 件＋本 README＋MANIFEST）
| 件 | 说明 |
|---|---|
| `cell_alpha_formal_ring_report.pdf` | 投稿 pdf＝队343 终版 post 原件字节副本（{post_chk["pages"]} 页） |
| `cell_alpha_formal_ring_report.tex`＋`figures/`（3） | tex 源·自足源（\\includegraphics 3 全在包内·无 \\input/外部 bib·thebibliography 内嵌） |
| `arxiv_source_331_r3_20261224.zip` | arXiv 源码包（成员 5＝tex＋figures 3＋pdf） |
| `arXiv可复制元数据_r4_队343_20261224.txt` | 逐字段可复制元数据＝查理队343 r4 字节副本（PRIMARY cs.AI·AFFILIATION 已载·0 邮箱行） |
| `投稿步骤单_队331_r3_20261224.md` | PI 亲投步骤（席侧 0 提交） |

## 二、指纹表（sha256 全值·本窗实算·同值载于 MANIFEST.sha256 相对路径）
| 件 | sha256 | bytes |
|---|---|---|
{rows}

编译核（席侧·非投稿件）＝tectonic 单遍 rc={comp["compile_rc"]}·build {comp["build_pages"]} 页·与 post pdf 同字节＝{comp["build_pdf_same_bytes_as_post"]}（PDF 内嵌时间戳差·源 0 改）·build 文本 `??` 计数 {comp["qq_in_build_pdf_text"]}·log「Float too large」{comp["float_too_large_in_log"]} 处（＝步骤单 §0.4 残项①）·undefined/multiply {comp["undefined_refs_in_log"]}。本机无 pdflatex（如实列）。

## 三、未获/待 PI 填字段（如实列·席侧 0 补造）
| 字段 | 状态 |
|---|---|
| EMAIL | 未获——PI 上传时自填（PI 12-23 21:38:26 帧） |
| ORCID | 未获——留空 |
| AFFILIATION | 已载（公开继承值）——如需变更由 PI 在提交页改 |

## 四、B04 发布范围逐类核（kimi-dsh 审改回单 B04·承载位＝本节·核对象＝公开仓 `zeroandcat/Deposon` 本地镜像 HEAD `{b04["repo_head"][:12]}`＝上次推送后现态）
稿面 §Data and code availability 写「release … is planned but not yet done; no claim is made that these artefact classes are currently available in that repository」——**未写 released / available at**（回单红线合规）。逐类按文件名精确命中核公开仓跟踪树（只计件数·名称不全的类可能少计，如实列）：

| 类 | 公开仓同名件命中 | 版本/许可/manifest 核 |
|---|---|---|
| 修改与 cell 模块（魔改本体） | 预魔改开源包 `habit-cell-deposon/` {b04["open_source_pkg_files"]} 件（代码类 {b04["open_source_pkg_code_files"]}）·魔改本体未随包 | 未核（开源门四条件〔A.56〕未全达） |
| 预注册（指纹前缀 a22dd1fedb521630） | 0（按指纹名不可解析·类名未定） | 未核 |
| 第一轮读数 | readings_D.csv {c["first_round_readings"]["readings_D.csv"]}·readings_H.csv {c["first_round_readings"]["readings_H.csv"]}·nl_readings.json {c["first_round_readings"]["nl_readings.json"]}·nl_greedy_outputs.json {c["first_round_readings"]["nl_greedy_outputs.json"]}（docs/experiments 镜像多副本） | 未逐件核 |
| 逐重复扩展 | per_seed.json {c["per_repetition_extension"]["per_seed.json"]}·perm_dist_seed0.json {c["per_repetition_extension"]["perm_dist_seed0.json"]} | 未逐件核 |
| 账本同点重复 | dup194_rerun_readings.json {c["ledger_same_point_repeat"]["dup194_rerun_readings.json"]}·dup194_compare_result.json {c["ledger_same_point_repeat"]["dup194_compare_result.json"]} | 未逐件核 |
| 幻肢面探针 | nl214_phantom2_readings.json {c["phantom_face_probe"]["nl214_phantom2_readings.json"]} | 未逐件核 |
| 第二轮已停首启（stopped start） | 类内件名不能自稿面解析·ckpt_step_0200.pt {c["stopped_second_round_start"]["ckpt_step_0200.pt"]} | 未核 |
| 第二轮完成轮 | stats.json {c["completed_round_two"]["stats.json"]}（同名多域·稿引前缀 6349da5c16040c54 未在此处逐一比对） | 未逐件核 |
| 完整训练 ckpt | 稿面「不公开」·公开仓跟踪 .pt {b04["classes"]["full_training_checkpoints"]["note"].split("= ")[-1]} 件（多为小 cell-buffer·未分类） | — |

仓级＝根 LICENSE {b04["license_named_tracked_top"]}（MIT License）·release tag 数 {len(b04["release_tags"])}。
**结论（如实列·判读归主控〔A.45〕）**：①稿面未作 released/available 断言＝合规；②公开仓镜像树内**已存在**多类读数/统计同名件（docs/experiments 镜像径），稿面「no claim … currently available」属保守弱述、非虚述；③各件版本/许可/manifest 未逐件核实＝不得升写 released。是否把 §Data 的表述刷为「读数与统计镜像已在仓、代码发布待定」＝执笔窗候选（PI/主控一行）。

## 五、来源与红线
令源＝README A.33（非内部件皆上传）＋PI 12-23 19:15:27 帧（主投 cs.AI）＋PI 07:44:47 帧（kimi-dsh 审改后交 PI 来投＋可复制元数据）。本包纯本地构建：0 提交投稿·0 登录 arXiv·0 机面·0 凭据。指纹凡注＝本窗实算（ev/gate_check.json·e2e_bytes.json·compile_check.json·post_pdf_check.json·b04_release_scope.json）。
"""
open(DST + "/README_队331_csAI投稿包r3_20261224.md", "w", encoding="utf-8").write(readme)
# MANIFEST (relative paths) = every file except itself
rels = []
for dp, dn, fn in os.walk(DST):
    for f in fn:
        if f == "MANIFEST.sha256": continue
        rels.append(os.path.relpath(os.path.join(dp, f), DST))
open(DST + "/MANIFEST.sha256", "w", encoding="utf-8").write("".join(f"{sha(DST + '/' + r)}  {r}\n" for r in sorted(rels)))
# window MANIFEST: all window files except itself (build/ included as evidence of compile)
wrels = []
for dp, dn, fn in os.walk(W):
    for f in fn:
        if f == "MANIFEST.sha256": continue
        wrels.append(os.path.relpath(os.path.join(dp, f), W))
open(W + "/MANIFEST.sha256", "w", encoding="utf-8").write("".join(f"{sha(W + '/' + r)}  {r}\n" for r in sorted(wrels)))
print(json.dumps({"delivery_files": len(rels), "delivery_manifest_lines": len(rels), "window_manifest_lines": len(wrels), "compile": comp, "post": post_chk}, ensure_ascii=False))
for r in sorted(rels): print(s16(DST + "/" + r), r)
