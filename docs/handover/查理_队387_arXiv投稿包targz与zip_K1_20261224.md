# K1·队387 arXiv 投稿包 tar.gz＋外层 zip 打包窗（查理-论文主笔·实体 6af678a0a4cfe601fbc337d2·第 579 例·2026-12-24 20:5x–21:0x）

> **令源 verbatim**＝PI 2026-12-24T20:50:55+08:00 输入帧：「要投稿包打包为tar.gz，且符合arxiv要求，否则图片不易上传，又因为平台特性，tar.gz不能直接发群，与可复制元数据件一同再套一层打包为zip供我取用」。主控编排〔Workflow 2·PI 直令插队〔GOAL §三.6〕·order1·队385/324/386 顺延 1 位·追认攒批·PI 一行可翻〔A.46〕〕。
> 纯本地 0 机面 0 SSH 0 卡时 0 模型调用 0 定时〔A20〕·**投稿动作＝PI 亲投·席侧 0 提交 0 登录 0 代填**。

## 一、呈 PI 一行
**tar.gz `d56e64645e2b4029`〔实算〕＝132,928 字节·成员 5（tex 包根＋figures/ 3 图件＋1 目录项＝文件 4）·目录形制取甲读（figures/ 子目录·tex 与终稿字节一致）；解包洁净编译 tectonic rc=0·27 页·与 r4 成稿逐页文本 27/27＋逐页渲染 27/27 一致；排除项计数 0；外层 zip `f79f4cace6de0089`〔实算〕137,838 字节·成员 3·`unzip -t` rc=0；0 提交。**

## 二、磁盘实读与取用指纹（落笔前实算·全对表）
| 件 | sha256（前 16 位〔实算〕） | 对表 |
|---|---|---|
| GOAL.md | `0928724877fe25f9` | 窗始读取·本窗 0 触·窗末复核同值 |
| README.md | `0c3cd732ef923069` | 同上 |
| r4 包 MANIFEST.sha256 | `96091270e1428383` | 符·`sha256sum -c` 9/9 OK·窗末复核 9/9 OK 0 触 0 删 0 覆盖 |
| tex cell_alpha_formal_ring_report.tex | `8455f7f65e57d365`/662 行 | 符 |
| pdf cell_alpha_formal_ring_report.pdf | `b517cc0b3e5bd2e4`/322,265 B/27 页（pdfinfo） | 符 |
| arXiv可复制元数据_r4_队384_20261224.txt | `a80fc582b7e2b725`/13 行 | 符 |
| arxiv_source_384_r4_20261224.zip | `88eaab7407ca88ad`/成员 5（含成稿 pdf） | 符 |
| handover/查理_队384_终稿定版与打包_K1_20261224.md | `15fb2fcf072be5bb`/65 行 | 符 |
| handover/回执_主控_队384验收_20261224.md | `b4a2040b940add32`/42 行 | 符 |
| figures/ 3 图件 | `0c72c8d290ea3dfd`/41,626 B・`35bec24098252575`/20,953 B・`84588e41fd7f9c2c`/39,231 B | 符·`file` 均 PDF 1 页 |

## 三、源码包与形制择断
- 实核 tex：`\includegraphics` 3 处＝112/245/311 行，路径均 `figures/…pdf`；`\input/\include`/`\bibliography` 0 命中；参考文献＝内嵌 `thebibliography`（505–553 行）→ **.bbl 免**。
- **择断＝甲读**（沿 `figures/` 子目录）。理由：①tex 与 r4 终稿字节一致（解包后 sha256 `8455f7f65e57d365` 同值）·免乙读「改 3 处路径」造成的 tex 偏离与 [修正] 披露；②arXiv TeX 投稿支持子目录〔属通行认知·本窗未联网核文档＝如实列〕；③乙读仅在被服务器侧拒绝时才需·届时可另窗。
- 打包参数＝`tar --sort=name --owner=0 --group=0 --numeric-owner --no-xattrs --no-acls --no-selinux --format=ustar -czf`。头结构实读＝type 0/5·uid/gid 0/0·uname/gname 空·**PAX 头无**·mode 664/775。

## 四、arXiv 合规核（实做读数）
| 核项 | 读数 |
|---|---|
| `file` 类型 | gzip compressed data, from Unix, original size modulo 2^32 245760 |
| `tar -tzvf` 成员 | `cell_alpha_formal_ring_report.tex` 135,554／`figures/`（目录项）／`figures/arch_compare_base_vs_cell_alpha_en_paper7in.pdf` 41,626／`figures/fig_ablation_D_arms_formal_ring.pdf` 20,953／`figures/fig_nl_usage_formal_ring.pdf` 39,231 |
| 压缩后体积 | 132,928 B（≈0.13 MB）。**arXiv 体积上限本窗未联网核＝如实列**；常用安全线 ≤10 MB 内 |
| 包内总字节 | 237,364 B（tar 成员 size 实算） |
| 文件名 ASCII | 5/5 全 ASCII·非 ASCII 0 |
| **排除项计数** | **0**（成稿 pdf／.aux/.log/.out／隐藏件·grep 0 命中） |
| 解包洁净编译 | 窗域 `洁净编译_387/` 新建干净目录解 tar.gz→`tectonic 0.15.0`（本机无 pdflatex·沿队384）**rc=0**；pdf 27 页·Title/Author 同 r4；编译告警 Float too large/Overfull/Underfull＝**0/0/18**（与 r4 底本同值·Underfull 18 沿承＝表格窄栏） |
| 页数对表 | 27＝27 ✓ |
| 逐页文本比对 | `pdftotext` 逐页 1–27 sha256 **27/27 一致**·全文 `cmp` 同 |
| 页面图像对表 | `pdftoppm -r 60` 逐页 **27/27 一致** |
| 图件落位 | 图注 Figure 1/2/3 落 p3/p8/p10·该三页渲染一致＝**图件落位达**；`pdfimages -list` 2 行＝0 位图（图件为矢量 PDF·计数不可用·如实列） |
| 洁净 pdf 指纹 | `55745e9ff9521cb5`/322,264 B（与 r4 pdf 字节差 1＝CreationDate 时间戳·文本/渲染全同） |
| **未实测位** | **arXiv 服务器侧编译未实测＝0 宣称**；回退路径＝PDF only（r4 pdf `b517cc0b3e5bd2e4`） |

## 五、可复制元数据件与步骤短单
- `arXiv可复制元数据_r4_队387_20261224.txt`＝`8d0f604de7ee5501`〔实算〕/14 行。**行 2–11（TITLE…SUBMISSION PDF）与 NOTE 行同 r4 逐字一致**（脚本断言核达）；仅刷首行形制说明＋新增 1 行 `SOURCE PACKAGE:`（载 tar.gz 指纹/成员/包内字节）。0 邮箱 0 ORCID 补造。
- `投稿步骤短单_队387_20261224.md`＝`df3ffc4d76ffc370`/25 行（席侧自择随 zip 附·≤1 页·上传的是 tar.gz 本体非 zip·含回退路径）。

## 六、外层 zip 与窗域
- `交付_队387_arXiv投稿包_zip_20261224.zip`＝`f79f4cace6de0089`/137,838 B·成员 3（tar.gz 132,928／元数据 4,856／步骤短单 2,400）·`unzip -t` rc=0 No errors。注：zip 内 2 成员名为中文（元数据/短单·平台取用件·非 arXiv 上传件）。
- 窗域 `交付_队387_arXiv源码包targz_20261224/`＝MANIFEST.sha256 `7157c86e8f6d3f5e`〔实算〕/13 条·相对路径 `sha256sum -c` rc=0 全 OK（含洁净编译证据域 tex/figures/pdf/log/aux/out/stdout log `b22e96599b55be35`）。
- **包件 0 入仓 0 推**（入仓归队324）·r4 包/win_paper384/两本 0 触。

## 七、席侧自错即诊即修〔A.1〕
1. 元数据首写＝包内总字节手算误填 237164（正确 237364）＋自检断言下标错→**[修正]** 同窗改由 tar 成员 size 实算并断言逐字核后重写·错误版本未交付未发群。
2. `tar -tzf --verbose` 一笔误（只读命令报错·0 影响）→改 python tarfile 头核。
3. 过程口述「成员 4」计数口误→正读＝成员 5 含 1 目录项（文件 4）。

## 八、红线自核
fail-loud 位 0 触发（取用指纹全符/rc=0/页数 27）·append-only（在册件 0 触）·0 编造（未实测位逐项列）·凭据 0 落盘 0 回显·帧存件 0 读·0 定时·0 自称 SOTA 0 元对话。**权属**＝打包与形制择断查理行使〔A.47〕·定谳验收归主控〔A.45〕·投稿/arXiv ID＝PI 亲行·翻案权 PI〔A.46〕。
