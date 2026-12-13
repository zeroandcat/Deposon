# Deposon（凝子）— deposon v6

> **覆盖式更新注（PI 明令例外）**：本 README 由三仓README覆盖式更新窗（爱丽丝·算法架构师·task_id `6b1e3cbb4e580315d8b97adc`）按 PI 2026-12-13 14:04:09「覆盖式更新三仓readme」令覆盖式重写（append-only 红线「PI 明令覆盖式更新除外」行使径）。改前全文 byte 级锚＝commit `30f228d`（本仓 `main` 窗前尖端·sha256_16 `5469912be8d85d4c`/127 行/15,602 B〔均实算〕）——git 史即轮次账·0 删除语义·byte 级可回溯。**仓内其余文件 0 触**；0 push 0 tag（项目所有者亲裁残余域）。

## 1. 项目定位（此即 deposon v6）

PI 2026-12-13 14:04:09 帧 verbatim（帧存件 sha256_16 `b1ee3a0f89458e1f`〔实算〕）：

> 「均采认追认确认，全线冗余与迭代，此即deposon v6，deposon v5同时合并推进，覆盖式更新三仓readme」

**deposon v6＝项目版本现态定性**（甲读承录·定性/释义终权 PI·追认攒批·翻案权 PI）。v6 域＝**habit-herald 战略升级＋理论线动基＋凝子世界观容器＋habit 全线改称**等 2026-12-13 新域。本仓（`zeroandcat/Deposon`）＝**论文／项目主体**：Deposon（凝子）研究计划的公共代码、验证器与记录集——研究主旨：让多步 LLM 推理**可机器复核**（machine-recheckable）。

## 2. 版本谱系（deposon v5 同时合并推进·0 割裂）

v5 版本谱系面（甲读承录）＝**rev4.18 FREEZE v15＋0.6B/4B 实验链＋v3 域＋四主题链＋Deposon-V5-exec 仓域**；与 v6 单管道合并推进 0 割裂——v5 遗产面沿现行纪律继续·v6 新域叠加（追认攒批·翻案权 PI）。v5 已发表／已收口面（本仓在档）：

| 线 | 主题 | 状态 |
|---|---|---|
| **V1** | **脑图主线 / Mind-map** — LLM 生成的概念分解图作为推理基底 | ✅ published |
| **V2** | **博弈论解释 / Game-theory explanation** — 散射机制的博弈论解释与检验 | ✅ published |
| **V3** | **博弈论主线 / Game-theory line** — 预登记判死协议、对抗与均衡分析、独立验证套件 | ✅ closed |
| **V4** | **蒸馏主线 / Distillation line** — 人类判断**方法**的蒸馏（AI 批判性学习·方法迁移而非画像） | ✅ closed |
| **V5** | **物心回路 / Mind–matter formulation** — r1 计划本体＋执行域（`Deposon-V5-exec` 仓）·v5 谱系面合并推进中 | 🔀 merged-forward（v5/v6 合并推进） |

**已发表**：*Deposon: An Auditable, Conservation-Guaranteed, Game-Theoretically Tested Scattering Layer over LLM Reasoning Paths* — Qihao Yuan, [arXiv:2609.09001](https://arxiv.org/abs/2609.09001)（cs.AI·2026-09）。

措辞边界注（承前版口径承录·0 改写）：「已结束（closed）」＝该线已在判定件上收口，**不表该线之假设皆被证实**——负结果、已知缺陷、乃至「构造失灵而非命题被证伪」之判定皆在册可查；V5 措辞边界承 r1 计划本体冻结面（0 SPEC 起草·0 种子映射表·0 判死实验设计之冻结面沿·草案期措辞以计划本体为准）。机制核心（V1＋V2）：概念分解图节点绑定「凝子态」，路径经三通道散射（透射／反射／不可逆耗散）满足 `T+R+A=1`，逐路径审计偏差 ≤ 2.2e-16（机器精度）。

## 3. 全线方法论：冗余与迭代（PI 2026-12-13 14:04:09 定性令）

- **冗余**＝多径互备·失效安全向保守侧兜底（防空转双径互备族沿）。
- **迭代**＝小步快跑·逐窗验收·候补窗直编沿。

全线常设方法论（项目治理面 §三.1-A25③ 升格位·甲读行使·追认攒批·翻案权 PI）。

## 4. 本仓角色（主仓＝论文／项目主体）

- **论文线锚**：rev4.18 FREEZE v15 冻结现行（0 触·涉 memory 词面候 PI）；rev5/uc 系推进面详 `paper/` 与项目共享治理面现行本（本仓 0 擅改 FREEZE 域）。
- **仓库布局**：`tools/` 实验装配与 LLM 客户端｜`verifier/` 审计套件与独立验证（`audit/`·`kill_lines/`·`runs/`）｜`docs/` 规格与审查报告（`V3X/`·`reviews/`）｜`results/` 实验记录与审计登记（JSON）｜`paper/` 稿源与图（CN/EN）｜`mindmap_corpus_v20.py`·`scripts/`·`run_*.py` 脑图语料与实验 runner。
- **快速开始**：`git clone https://github.com/zeroandcat/Deposon.git && cd Deposon && pip install -r requirements.txt`；各实验脚本自描述（见文件头）·输出写 `results/`。
- **英文简报（English brief）**：Deposon is a research program on making multi-step LLM reasoning **machine-recheckable**. V1 (mind-map) and V2 (game-theory explanation) are published ([arXiv:2609.09001](https://arxiv.org/abs/2609.09001)); V3 and V4 are closed with verdicts on disk; the V5 mind–matter line is carried by the plan-of-record r1 and the execution repo `Deposon-V5-exec`. As of PI 2026-12-13 the program verdict is **deposon v6** — v5 heritage merged forward, habit-layer strategic upgrade and the theory-line domains stacked on top, one pipeline, no split.

### 引用（Citation）

```bibtex
@misc{yuan2026deposon,
  title         = {Deposon: An Auditable, Conservation-Guaranteed, Game-Theoretically Tested Scattering Layer over LLM Reasoning Paths},
  author        = {Yuan, Qihao},
  year          = {2026},
  eprint        = {2609.09001},
  archivePrefix = {arXiv},
  primaryClass  = {cs.AI},
  doi           = {10.48550/arXiv.2609.09001}
}
```

### 可观成果证据轮指针（v5 遗产面·2026-11-12 起覆盖式登记）

> 只保留轮号/资产/指纹现行指针；各轮完整叙事与协作链＝git log 考古；后续执行线读数包入私仓 `results/`·主仓只保持指针面。

| 轮 | 日期 | 内容 | 远端指针 |
|---|---|---|---|
| R35 | 2026-11-12 | 隔夜终态读数呈报 `2cd005abe5c8` · W1 训练曲线 XLSX `fcf7c60d2479` · 中径 v11 日志 `d0b3acb51582` | `3bf0738` |
| R36 | 2026-11-12 | trial_fire_v2 读数长表 `ab33c298ddcb` · perm 终图 `d0b5f7c5aa7d` · v11 patch `3110309788ce` · SPEC 差异表 `26811ab5e679` | `d7b251d` |
| R37 | 2026-11-13 | W-3 修复轮闭合：三检点+reeval+JSON+scripts/logs+uvw2 17 卷（42 资产·34.3 GB）→ 私仓 `mirror-4B-w3-20261113` | — |
| R38 | 2026-11-13 | 0.6B W1 容器轮读数包（12 资产）→ 私仓 `mirror-0.6B-w1-20261113` | — |
| R39 | 2026-11-14 | 4B SP 轮 ALL-GREEN（20 资产·design `b405c2df3d88`）→ 私仓 `mirror-4B-sp-20261114` | — |
| R40 | 2026-11-14 | 0.6B SP 轮 ALL-GREEN（21 资产·母体 `40b281f62a88`·tag→commit `ab0ce0a5fb55`）→ 私仓 `mirror-0.6B-sp-20261114` | — |
| R41 | 2026-11-14 | SIM 轮 ALL-GREEN（读数包 6 件·工具 `ecadb06b51b1`/读数 `6c70894b6fa8`）→ 私仓 `results/sim_20261114/`（commit `2b3eb87fac2e`） | — |

历史登记区（R27 本地交付账·镜像治理注记·`handoff_machine_readable.json` 同步注）＝git 史考古（前版 verbatim 留 git 史·本窗 0 删改语义）。

## 5. habit 终态词面（memory/记忆 → habit/习惯）

PI 2026-12-13 10:39:06 帧 verbatim（帧存件 sha256_16 `871ff5edf1285aca`〔实算〕）：

> 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」

PI 2026-12-13 ≈10:14:35 战略升级帧 verbatim 承引（帧存件 sha256_16 `4e157909da91481b`〔实算〕）：

> 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」

行使注（甲读·分歧面自择授权·追认攒批）：名位承替面（标识符/文档/词面域）——**历史档 verbatim 0 回改**；rev4.18 FREEZE 域涉 memory 词面候 PI 0 擅改；本 README 即 readme 系行使载体（覆盖式·PI 1213 14:04:09 令）。

## 6. 纪律与方法论指针

- **六准则**（PI 2026-12-07 重申常设）：大材小用｜落到实处｜与死同行（预注册·判死线）｜FTFB（虚实回环·科幻自洽）｜物心回环｜权责合一。
- **预注册／判死线**：判据先冻结后跑·负结果按原样登记（0 调门·0 补跑）·测量、判据结果、构造失灵与命题级终判分账。
- **append-only 例外注**：常规 append-only·**PI 明令覆盖式更新除外**——本次三仓 README 覆盖式重写即该例外行使径（PI 2026-12-13 14:04:09）·越域 0 擅扩。
- **权属面**：git push／tag／远端写＝项目所有者（PI）亲裁残余域·本窗仅本地 commit。
- **密钥纪律**：一切 API key 只经环境变量·0 硬编码·0 入库。
- **许可**：MIT — 见 [LICENSE](LICENSE)。

---

*本 README 由三仓README覆盖式更新窗（爱丽丝·算法架构师·2026-12-13）覆盖式重写·令源 PI 1213 14:04:09 帧（帧存 `b1ee3a0f89458e1f`〔实算〕）·改前锚 commit `30f228d`·定性/释义/版本谱系终裁 PI·追认攒批·翻案权 PI。*
