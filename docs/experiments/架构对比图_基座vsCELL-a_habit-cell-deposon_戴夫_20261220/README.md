# 架构对比图｜基座原架构 vs CELL-α／MVP-V1（habit-cell-deposon·候选态）——队168 交付包

戴夫-格式专家·队168 架构对比图制备窗（第 210 例·PI 2026-12-20 10:43:34 帧「先制备架构对比图」分句）。候选态·追认攒批·PI 一行可翻〔A.46〕。

## 文件
| 文件 | 用途 |
|---|---|
| `figures/arch_compare_base_vs_cell_alpha_zh.svg` / `.pdf` | 中文全彩矢量图（Panel A 基座｜Panel B CELL-α／MVP-V1＋canon 继承位＋判据/判死线带＋MVP-V1 四格） |
| `figures/arch_compare_base_vs_cell_alpha_en_paper7in.svg` / `.pdf` | 英文论文版式（宽 7in·高 6.45in·矢量·Liberation Sans 字体已嵌入子集）·论文 `figure*` 直取 |
| `figures/*_preview2x.png` | 2× 预览（群内呈现用·非论文用） |
| `figures/figure_caption_zh.md` | 中文图注＋边界声明 |
| `figures/figure_caption_en.tex` | LaTeX `\caption{…}\label{fig:arch-base-vs-cell-alpha}` 论文图注 |
| `make_arch168.py` | 生成器（唯一图源·SVG 手工布局→cairosvg 出 PDF/PNG·文字宽度门越界即 fail-loud·同脚本连续运行输出逐位一致） |
| `MANIFEST.sha256` | 本包逐件 sha256（`sha256sum -c` 复核） |

## 取图（论文线）
```latex
\begin{figure*}[t]\centering
  \includegraphics[width=\textwidth]{arch_compare_base_vs_cell_alpha_en_paper7in.pdf}
  \input{figure_caption_en.tex}   % 或复制其中 \caption
\end{figure*}
```
重生成：`python3 make_arch168.py`（需 cairosvg·pypdf·Pillow·系统字体 Noto Serif SC／Liberation Sans／Sarasa Mono SC；输出落同目录 `figures/`）。

## 结构真源与边界（0 转述·0 另起炉灶）
- 队147 主干级魔改准备案（handover/爱丽丝_魔改主干级实现算法与最小实现验证方案_20261219.md·`cf4aca333089bf6e`／254）：§二 机制定义／§2.3–2.4 算法流程与数据流／§3.3–3.4 判据与判死线／§五 守正对表；
- 队152 K1（handover/爱丽丝_队152_MVP-V1实机行使窗_20261220.md·在册 `94038747cf042a2d`／99·盘上现值含队165 勘正注）：MVP-V1 实锚（added=5 buffers·成员行·调制形制·预注册值面）；
- 队44 K1 §二（基座公面 config 对表沿·Qwen/Qwen3-0.6B）。
- 本图 0 载入读数·0 新增任何结构断言·0 自称 SOTA〔A.36〕；值面（束数 k／θ／α／β／迟滞窗／聚类算法）全显式 0 预填候预注册钉定；CELL-α 系候选态（魔改结构终裁 PI 保留）；MVP-V1 系冒烟档（3 步帽·机制存在性 only）。外置 harness 插件线仅作关系示意（两架构同一外置·0 进主干）。
- 前代际件：队44（12-16）架构对比图（repos/Deposon/habiter/docs/architecture_comparison/）系 v5 世代件·本包 0 触·两图并存 0 互替。
