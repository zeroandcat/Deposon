# 爱丽丝_三仓README英文v6节diff留痕_20261213

- 窗＝三仓README英文为主与v6节补全＋同步推送窗（task_id `6b1e8e6f4e580315d8b9d7bd`·爱丽丝·算法架构师）
- 令源＝PI 1213 20:00:30 四点令之三/之四 verbatim「三仓readme应英文为主，且缺少了v6相关单节」·A26 覆盖式例外授权域第二次行使
- 改前锚＝主仓 `457cb66`（sha256_16 `4ab829dbe4910f10`/96 行/9,001 B）·V5-exec `71b44ab`（`1edcdd314a74d50f`/120 行/7,694 B）·插件仓 alice `c632815`（README.md `455889cf699b54bd`/134 行/8,896 B＋README.zh.md `06f9fb3cb8642004`/63 行/7,738 B）〔均实算〕
- 改后＝主仓 `ba89b9076abfabd1`/196 行/12,861 B·V5-exec `cc8379a576f9ad4e`/165 行/10,930 B·插件仓 README.md `ee5f85905c9f50b4`/182 行/12,894 B＋README.zh.md `6060f012f841e9d1`/89 行/10,836 B〔均实算〕
- diffstat＝主仓 README.md 156+/56-·V5-exec README.md 110+/65-·插件仓 README.md 99+/51-＋README.zh.md 45+/19-（git diff --numstat 实算·首版导言预填值 96+/54-·48+/16- 系落笔时未实算·即察即勘正·留此注）；其余文件 0 触
- 覆盖式例外域如实注＝本件 diff 即 A26 授权域行使面·PI 明令覆盖式更新除外·git 史轮次账 0 删改语义

## 一、主仓 repos/Deposon README.md unified diff
```diff
diff --git a/README.md b/README.md
index a798aa2..17f8dd9 100644
--- a/README.md
+++ b/README.md
@@ -1,46 +1,120 @@
-# Deposon（凝子）— deposon v6
+# Deposon (凝子) — deposon v6
+
+> **Overwrite note (PI-ordered exception, second exercise)**: this README is rewritten
+> in place — **English-primary restructure + dedicated deposon-v6 section** — by the
+> three-repo README English-primary & v6-section window (alice seat, algorithm
+> architect, task `6b1e8e6f4e580315d8b9d7bd`) per the PI 2026-12-13 20:00:30
+> four-point order, points 3–4, verbatim: 「三仓readme应英文为主，且缺少了v6相关单节」.
+> This exercises the same PI-ordered overwrite exception (append-only red line:
+> "PI-ordered overwrite update excepted"; governance surface §三.1-A26) first
+> exercised by the 2026-12-13 14:04:09 three-repo README overwrite window. Pre-change
+> anchor = commit `457cb66` (this repo `main` tip before this rewrite; README.md
+> sha256_16 `4ab829dbe4910f10`, 96 lines, 9,001 B [computed]) — git history is the
+> round ledger, nothing deleted, byte-recoverable. **No other file in this repo is
+> touched.**
+
+## 1. Project positioning
+
+Deposon (凝子) is a research program on making multi-step LLM reasoning
+**machine-recheckable**: LLM-generated concept-decomposition graph nodes are bound to
+"condensate states" (凝子态), and reasoning paths scatter through three channels
+(transmission / reflection / irreversible dissipation) under the conservation law
+`T+R+A=1`, with per-path audit deviation ≤ 2.2e-16 (machine precision). This
+repository (`zeroandcat/Deposon`) is the **program body**: public code, verifiers,
+and record sets of the Deposon research program. As of the PI 2026-12-13 14:04:09
+verdict the program version face is **deposon v6** — see the dedicated §2.
+
+## 2. The deposon v6 section (dedicated) — 「此即deposon v6」
+
+**Verdict, PI 2026-12-13 14:04:09 frame verbatim** (frame archive sha256_16
+`b1ee3a0f89458e1f` [computed]):
 
-> **覆盖式更新注（PI 明令例外）**：本 README 由三仓README覆盖式更新窗（爱丽丝·算法架构师·task_id `6b1e3cbb4e580315d8b97adc`）按 PI 2026-12-13 14:04:09「覆盖式更新三仓readme」令覆盖式重写（append-only 红线「PI 明令覆盖式更新除外」行使径）。改前全文 byte 级锚＝commit `30f228d`（本仓 `main` 窗前尖端·sha256_16 `5469912be8d85d4c`/127 行/15,602 B〔均实算〕）——git 史即轮次账·0 删除语义·byte 级可回溯。**仓内其余文件 0 触**；0 push 0 tag（项目所有者亲裁残余域）。
+> 「均采认追认确认，全线冗余与迭代，此即deposon v6，deposon v5同时合并推进，覆盖式更新三仓readme」
 
-## 1. 项目定位（此即 deposon v6）
+**deposon v6 = the program's current version verdict** (governance surface §三.1-A25;
+first-reading carried record; definition / interpretation / version-lineage final
+authority: the project owner; ratification batched to PI; reversal right PI). This
+dedicated section is added per PI 2026-12-13 20:00:30 point 4
+「缺少了v6相关单节」 (0 interpretation, 0 extension; every characterization line below
+is verbatim-sourced).
 
-PI 2026-12-13 14:04:09 帧 verbatim（帧存件 sha256_16 `b1ee3a0f89458e1f`〔实算〕）：
+### 2.1 v6 domain list (four 2026-12-13 domains · verbatim-sourced)
 
-> 「均采认追认确认，全线冗余与迭代，此即deposon v6，deposon v5同时合并推进，覆盖式更新三仓readme」
+| # | v6 domain | PI frame verbatim | Source frame (sha256_16 [computed]) |
+|---|---|---|---|
+| D1 | habit-herald strategic upgrade (habit-herald 战略升级) | 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」 | PI 1213 ≈10:14:35 · `4e157909da91481b` |
+| D2 | theory-line dynamics (理论线动基) | 「已三机关机，deposon理论面要动基了因而全线都要等理论线，物质能量信息时空抽象五维，抽象维是一切抽象向量的总称，deposon原理论面的以太空间亦然其中」 | PI 1213 ≈12:05:10 · `f77a9efab12c05b3` (two-frame archive) |
+| D3 | Ningzi worldview container (凝子世界观容器) | 「deposon凝子原本的世界观容器并未完整构建，既然野心要做habit-herald-deposon，就不能只有器官没有容器」 | PI 1213 ≈12:52:07 · `2b5a62669aad2142` |
+| D4 | line-wide memory→habit rename (habit 全线改称) | 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」 | PI 1213 10:39:06 · `871ff5edf1285aca` |
 
-**deposon v6＝项目版本现态定性**（甲读承录·定性/释义终权 PI·追认攒批·翻案权 PI）。v6 域＝**habit-herald 战略升级＋理论线动基＋凝子世界观容器＋habit 全线改称**等 2026-12-13 新域。本仓（`zeroandcat/Deposon`）＝**论文／项目主体**：Deposon（凝子）研究计划的公共代码、验证器与记录集——研究主旨：让多步 LLM 推理**可机器复核**（machine-recheckable）。
+### 2.2 v5/v6 merged advancement (「deposon v5同时合并推进」)
 
-## 2. 版本谱系（deposon v5 同时合并推进·0 割裂）
+The v5 lineage face — **rev4.18 FREEZE v15 + the 0.6B/4B experiment chains + the v3
+domain + the four theme chains + the `Deposon-V5-exec` repo domain** — advances
+**merged with v6 in one pipeline (0 split)**: v5 heritage keeps current discipline;
+v6 domains stack on top (ratification batched to PI; reversal right PI). The v6
+verdict tears nothing out of the v5 operational face; the naming face (§6) and this
+README face are the v6-carried surfaces in this repo.
 
-v5 版本谱系面（甲读承录）＝**rev4.18 FREEZE v15＋0.6B/4B 实验链＋v3 域＋四主题链＋Deposon-V5-exec 仓域**；与 v6 单管道合并推进 0 割裂——v5 遗产面沿现行纪律继续·v6 新域叠加（追认攒批·翻案权 PI）。v5 已发表／已收口面（本仓在档）：
+### 2.3 v6/v5 lineage table
 
-| 线 | 主题 | 状态 |
+| Version | Face (verbatim-sourced from governance surface §三.1-A25) | State |
 |---|---|---|
-| **V1** | **脑图主线 / Mind-map** — LLM 生成的概念分解图作为推理基底 | ✅ published |
-| **V2** | **博弈论解释 / Game-theory explanation** — 散射机制的博弈论解释与检验 | ✅ published |
-| **V3** | **博弈论主线 / Game-theory line** — 预登记判死协议、对抗与均衡分析、独立验证套件 | ✅ closed |
-| **V4** | **蒸馏主线 / Distillation line** — 人类判断**方法**的蒸馏（AI 批判性学习·方法迁移而非画像） | ✅ closed |
-| **V5** | **物心回路 / Mind–matter formulation** — r1 计划本体＋执行域（`Deposon-V5-exec` 仓）·v5 谱系面合并推进中 | 🔀 merged-forward（v5/v6 合并推进） |
-
-**已发表**：*Deposon: An Auditable, Conservation-Guaranteed, Game-Theoretically Tested Scattering Layer over LLM Reasoning Paths* — Qihao Yuan, [arXiv:2609.09001](https://arxiv.org/abs/2609.09001)（cs.AI·2026-09）。
-
-措辞边界注（承前版口径承录·0 改写）：「已结束（closed）」＝该线已在判定件上收口，**不表该线之假设皆被证实**——负结果、已知缺陷、乃至「构造失灵而非命题被证伪」之判定皆在册可查；V5 措辞边界承 r1 计划本体冻结面（0 SPEC 起草·0 种子映射表·0 判死实验设计之冻结面沿·草案期措辞以计划本体为准）。机制核心（V1＋V2）：概念分解图节点绑定「凝子态」，路径经三通道散射（透射／反射／不可逆耗散）满足 `T+R+A=1`，逐路径审计偏差 ≤ 2.2e-16（机器精度）。
+| **deposon v5** | rev4.18 FREEZE v15 + 0.6B/4B experiment chains + v3 domain + four theme chains + `Deposon-V5-exec` repo domain | 「deposon v5同时合并推进」 — merged-forward (see §4 for the per-line register) |
+| **deposon v6** | habit-herald strategic upgrade + theory-line dynamics (理论线动基) + Ningzi worldview container (凝子世界观容器) + line-wide memory→habit rename | 「此即deposon v6」 — current verdict (PI 1213 14:04:09) |
 
-## 3. 全线方法论：冗余与迭代（PI 2026-12-13 14:04:09 定性令）
+Working-ledger version lines (v3.x / v7.x on the project governance surface) continue
+unchanged (0 mixing); the deposon version verdict above is the program-version face.
 
-- **冗余**＝多径互备·失效安全向保守侧兜底（防空转双径互备族沿）。
-- **迭代**＝小步快跑·逐窗验收·候补窗直编沿。
+## 3. Line-wide methodology: redundancy & iteration (PI 2026-12-13 14:04:09 verdict)
 
-全线常设方法论（项目治理面 §三.1-A25③ 升格位·甲读行使·追认攒批·翻案权 PI）。
+- **Redundancy (冗余)** = multi-path mutual backup; fail-safe toward the conservative
+  side (anti-idle dual-path mutual-backup family carried).
+- **Iteration (迭代)** = small fast steps; per-window acceptance; candidate-window
+  direct-enlistment carried.
 
-## 4. 本仓角色（主仓＝论文／项目主体）
+Line-wide standing methodology (governance surface §三.1-A25③; ratification batched
+to PI; reversal right PI).
 
-- **论文线锚**：rev4.18 FREEZE v15 冻结现行（0 触·涉 memory 词面候 PI）；rev5/uc 系推进面详 `paper/` 与项目共享治理面现行本（本仓 0 擅改 FREEZE 域）。
-- **仓库布局**：`tools/` 实验装配与 LLM 客户端｜`verifier/` 审计套件与独立验证（`audit/`·`kill_lines/`·`runs/`）｜`docs/` 规格与审查报告（`V3X/`·`reviews/`）｜`results/` 实验记录与审计登记（JSON）｜`paper/` 稿源与图（CN/EN）｜`mindmap_corpus_v20.py`·`scripts/`·`run_*.py` 脑图语料与实验 runner。
-- **快速开始**：`git clone https://github.com/zeroandcat/Deposon.git && cd Deposon && pip install -r requirements.txt`；各实验脚本自描述（见文件头）·输出写 `results/`。
-- **英文简报（English brief）**：Deposon is a research program on making multi-step LLM reasoning **machine-recheckable**. V1 (mind-map) and V2 (game-theory explanation) are published ([arXiv:2609.09001](https://arxiv.org/abs/2609.09001)); V3 and V4 are closed with verdicts on disk; the V5 mind–matter line is carried by the plan-of-record r1 and the execution repo `Deposon-V5-exec`. As of PI 2026-12-13 the program verdict is **deposon v6** — v5 heritage merged forward, habit-layer strategic upgrade and the theory-line domains stacked on top, one pipeline, no split.
+## 4. Version lineage register (v5 published & closed faces, carried)
 
-### 引用（Citation）
+| Line | Theme | State |
+|---|---|---|
+| **V1** | **Mind-map** — LLM-generated concept-decomposition graphs as the reasoning substrate | ✅ published |
+| **V2** | **Game-theory explanation** — game-theoretic explanation and testing of the scattering mechanism | ✅ published |
+| **V3** | **Game-theory line** — pre-registered kill-line protocols, adversarial & equilibrium analysis, independent verification suite | ✅ closed |
+| **V4** | **Distillation line** — distillation of human-judgment *method* (AI critical learning; method transfer, not profiling) | ✅ closed |
+| **V5** | **Mind–matter loop** — plan-of-record r1 + execution domain (`Deposon-V5-exec` repo) | 🔀 merged-forward (v5/v6 one pipeline) |
+
+**Published**: *Deposon: An Auditable, Conservation-Guaranteed, Game-Theoretically
+Tested Scattering Layer over LLM Reasoning Paths* — Qihao Yuan,
+[arXiv:2609.09001](https://arxiv.org/abs/2609.09001) (cs.AI, 2026-09).
+
+Wording boundary (carried from the pre-rewrite face, 0 rewrite of its caliber):
+"closed" = the line is settled on its verdict documents — it does **not** mean every
+hypothesis in the line was confirmed; negative results, known defects, and even
+"construction failure rather than proposition falsified" verdicts are on disk and
+retrievable. V5 wording boundaries follow the r1 plan-of-record frozen face (0 SPEC
+drafting · 0 seed-mapping table · 0 kill-line experiment design; draft-stage wording
+defers to the plan-of-record).
+
+## 5. This repo's role & layout
+
+- **Paper-line anchor**: rev4.18 FREEZE v15 frozen current (0 touch; the memory
+  word-face inside the FREEZE domain awaits the project owner per the rename order);
+  rev5/uc advancement lives under `paper/` and the shared governance surface (this
+  repo does not touch the FREEZE domain).
+- **Layout**: `tools/` experiment assembly & LLM clients · `verifier/` audit suite &
+  independent verification (`audit/` · `kill_lines/` · `runs/`) · `docs/` specs &
+  review reports (`V3X/` · `reviews/`) · `results/` experiment records & audit
+  registers (JSON) · `paper/` manuscript sources & figures (CN/EN) ·
+  `mindmap_corpus_v20.py` / `scripts/` / `run_*.py` mind-map corpus & experiment
+  runners.
+- **Quick start**: `git clone https://github.com/zeroandcat/Deposon.git && cd Deposon
+  && pip install -r requirements.txt`; experiment scripts are self-describing (see
+  file headers); outputs land in `results/`.
+
+### Citation
 
 ```bibtex
 @misc{yuan2026deposon,
@@ -54,43 +128,69 @@ v5 版本谱系面（甲读承录）＝**rev4.18 FREEZE v15＋0.6B/4B 实验链
 }
 ```
 
-### 可观成果证据轮指针（v5 遗产面·2026-11-12 起覆盖式登记）
+### Evidence-round pointer register (v5 heritage · overwrite-style registration since 2026-11-12)
 
-> 只保留轮号/资产/指纹现行指针；各轮完整叙事与协作链＝git log 考古；后续执行线读数包入私仓 `results/`·主仓只保持指针面。
+> Only round number / asset / fingerprint current pointers are kept; full per-round
+> narratives and collaboration chains = git-log archaeology; execution-line reading
+> packages go to the private repo `results/`; the main repo keeps the pointer face.
 
-| 轮 | 日期 | 内容 | 远端指针 |
+| Round | Date | Content | Remote pointer |
 |---|---|---|---|
-| R35 | 2026-11-12 | 隔夜终态读数呈报 `2cd005abe5c8` · W1 训练曲线 XLSX `fcf7c60d2479` · 中径 v11 日志 `d0b3acb51582` | `3bf0738` |
-| R36 | 2026-11-12 | trial_fire_v2 读数长表 `ab33c298ddcb` · perm 终图 `d0b5f7c5aa7d` · v11 patch `3110309788ce` · SPEC 差异表 `26811ab5e679` | `d7b251d` |
-| R37 | 2026-11-13 | W-3 修复轮闭合：三检点+reeval+JSON+scripts/logs+uvw2 17 卷（42 资产·34.3 GB）→ 私仓 `mirror-4B-w3-20261113` | — |
-| R38 | 2026-11-13 | 0.6B W1 容器轮读数包（12 资产）→ 私仓 `mirror-0.6B-w1-20261113` | — |
-| R39 | 2026-11-14 | 4B SP 轮 ALL-GREEN（20 资产·design `b405c2df3d88`）→ 私仓 `mirror-4B-sp-20261114` | — |
-| R40 | 2026-11-14 | 0.6B SP 轮 ALL-GREEN（21 资产·母体 `40b281f62a88`·tag→commit `ab0ce0a5fb55`）→ 私仓 `mirror-0.6B-sp-20261114` | — |
-| R41 | 2026-11-14 | SIM 轮 ALL-GREEN（读数包 6 件·工具 `ecadb06b51b1`/读数 `6c70894b6fa8`）→ 私仓 `results/sim_20261114/`（commit `2b3eb87fac2e`） | — |
+| R35 | 2026-11-12 | overnight final-state readings `2cd005abe5c8` · W1 training-curve XLSX `fcf7c60d2479` · mid-path v11 log `d0b3acb51582` | `3bf0738` |
+| R36 | 2026-11-12 | trial_fire_v2 reading long-table `ab33c298ddcb` · perm final figure `d0b5f7c5aa7d` · v11 patch `3110309788ce` · SPEC diff table `26811ab5e679` | `d7b251d` |
+| R37 | 2026-11-13 | W-3 repair-round closure: three-check points + reeval + JSON + scripts/logs + uvw2 17 volumes (42 assets · 34.3 GB) → private repo `mirror-4B-w3-20261113` | — |
+| R38 | 2026-11-13 | 0.6B W1 container-round reading package (12 assets) → private repo `mirror-0.6B-w1-20261113` | — |
+| R39 | 2026-11-14 | 4B SP round ALL-GREEN (20 assets · design `b405c2df3d88`) → private repo `mirror-4B-sp-20261114` | — |
+| R40 | 2026-11-14 | 0.6B SP round ALL-GREEN (21 assets · parent `40b281f62a88` · tag→commit `ab0ce0a5fb55`) → private repo `mirror-0.6B-sp-20261114` | — |
+| R41 | 2026-11-14 | SIM round ALL-GREEN (reading package 6 items · tools `ecadb06b51b1` / readings `6c70894b6fa8`) → private repo `results/sim_20261114/` (commit `2b3eb87fac2e`) | — |
 
-历史登记区（R27 本地交付账·镜像治理注记·`handoff_machine_readable.json` 同步注）＝git 史考古（前版 verbatim 留 git 史·本窗 0 删改语义）。
+Historical register area (R27 local-delivery ledger · mirror-governance notes ·
+`handoff_machine_readable.json` sync notes) = git-history archaeology (the prior
+version stays verbatim in git history; this rewrite carries 0 delete semantics).
 
-## 5. habit 终态词面（memory/记忆 → habit/习惯）
+## 6. Habit word-face final state (memory/记忆 → habit/习惯)
 
-PI 2026-12-13 10:39:06 帧 verbatim（帧存件 sha256_16 `871ff5edf1285aca`〔实算〕）：
+PI 2026-12-13 10:39:06 frame verbatim (frame archive sha256_16 `871ff5edf1285aca`
+[computed]):
 
 > 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」
 
-PI 2026-12-13 ≈10:14:35 战略升级帧 verbatim 承引（帧存件 sha256_16 `4e157909da91481b`〔实算〕）：
-
-> 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」
-
-行使注（甲读·分歧面自择授权·追认攒批）：名位承替面（标识符/文档/词面域）——**历史档 verbatim 0 回改**；rev4.18 FREEZE 域涉 memory 词面候 PI 0 擅改；本 README 即 readme 系行使载体（覆盖式·PI 1213 14:04:09 令）。
-
-## 6. 纪律与方法论指针
-
-- **六准则**（PI 2026-12-07 重申常设）：大材小用｜落到实处｜与死同行（预注册·判死线）｜FTFB（虚实回环·科幻自洽）｜物心回环｜权责合一。
-- **预注册／判死线**：判据先冻结后跑·负结果按原样登记（0 调门·0 补跑）·测量、判据结果、构造失灵与命题级终判分账。
-- **append-only 例外注**：常规 append-only·**PI 明令覆盖式更新除外**——本次三仓 README 覆盖式重写即该例外行使径（PI 2026-12-13 14:04:09）·越域 0 擅扩。
-- **权属面**：git push／tag／远端写＝项目所有者（PI）亲裁残余域·本窗仅本地 commit。
-- **密钥纪律**：一切 API key 只经环境变量·0 硬编码·0 入库。
-- **许可**：MIT — 见 [LICENSE](LICENSE)。
+Exercise note (first-reading self-exercise under the disagreement self-exercise
+authorization; ratification batched to PI): name-position succession
+(identifiers / documents / word-face) — **historical archives stay verbatim, 0
+rewrite**; the rev4.18 FREEZE domain's memory word-face awaits the project owner
+(0 seat-side change); this README is the readme-system exercise carrier for this
+repo.
+
+## 7. Discipline & pointers
+
+- **Six criteria** (PI 2026-12-07 standing): 大材小用 · 落到实处 · 与死同行
+  (pre-registration · kill-lines) · FTFB (virtual-real loop · sci-fi
+  self-consistency) · 物心回环 (mind–matter loop) · 权责合一.
+- **Preregistration / kill-lines**: criteria frozen before every run; negative results
+  registered as-is (no gate tuning, no re-run to fill); measurement, criterion
+  verdicts, construction failure, and proposition-level final judgments are kept in
+  separate accounts.
+- **Canon constraint note** (governance surface §三.1-A27): the three-repo README v6
+  face is bound to the Deposon sci-fi-physics + abstract-dimension sci-fi-physics
+  baseline; dual-aspect organ / true double-binding designs are inherited
+  (0 reinterpretation; final authority PI).
+- **append-only exception note**: append-only by default; **PI-ordered overwrite
+  update excepted** — this English-primary restructure + v6-section addendum is that
+  exception exercised inside the §三.1-A26 authorized domain (PI 2026-12-13 20:00:30,
+  points 3–4); scope not extended beyond the three-repo README face.
+- **Rights surface**: git push / tags / remote writes = project-owner (PI) reserved
+  domain; this window pushes via the example-60 anchored path under the PI 1213
+  19:14:12 + standing push authorization face (ratification batched); 0 force, 0 tag.
+- **Credentials**: environment variables only; zero credential values in-repo.
+- **License**: MIT — see [LICENSE](LICENSE).
 
 ---
 
-*本 README 由三仓README覆盖式更新窗（爱丽丝·算法架构师·2026-12-13）覆盖式重写·令源 PI 1213 14:04:09 帧（帧存 `b1ee3a0f89458e1f`〔实算〕）·改前锚 commit `30f228d`·定性/释义/版本谱系终裁 PI·追认攒批·翻案权 PI。*
+*This README was rewritten English-primary with a dedicated deposon-v6 section by the
+three-repo README English-primary & v6-section window (爱丽丝 / alice seat, algorithm
+architect, 2026-12-13), order source PI 1213 20:00:30 four-point order points 3–4,
+inside the §三.1-A26 overwrite-exception domain; pre-change anchor commit `457cb66`
+(README.md sha256_16 `4ab829dbe4910f10`); definition / interpretation /
+version-lineage final authority: the project owner; ratification batched; reversal
+right PI.*
```

## 二、私仓 repos/Deposon-V5-exec README.md unified diff
```diff
diff --git a/README.md b/README.md
index 95bda99..6b5841b 100644
--- a/README.md
+++ b/README.md
@@ -1,65 +1,97 @@
 # Deposon-V5-exec — deposon v6 face (execution repository, cold-start entry)
 
-> **Overwrite note (PI-ordered exception)**: this README was overwritten in place by the
-> three-repo README overwrite window (alice seat, algorithm architect, task
-> `6b1e3cbb4e580315d8b97adc`) per the PI 2026-12-13 14:04:09 order
-> 「覆盖式更新三仓readme」 (append-only red line: "PI-ordered overwrite update excepted").
-> Pre-overwrite byte anchor = commit `f11a559` (this repo `main` pre-window tip;
-> sha256_16 `424331424b9f8a13`, 202 lines, 21,617 B [computed]) — git history is the
-> round ledger, nothing deleted, byte-recoverable. The former §1–§8 operational text
-> (incl. the 2026-12-08 §8 current-state register, superseded by this overwrite) lives
-> verbatim in git history; [HANDOFF.md](HANDOFF.md) (untouched) stays the handoff
-> snapshot; live project state lives on the shared governance surface. **No other file
-> in this repo is touched**; 0 push, 0 tag (project-owner reserved domain).
-
-## 1. Project positioning — 「此即deposon v6」
-
-PI 2026-12-13 14:04:09 frame verbatim (frame archive sha256_16 `b1ee3a0f89458e1f` [computed]):
+> **Overwrite note (PI-ordered exception, second exercise)**: this README is rewritten
+> in place — **English-primary restructure + dedicated deposon-v6 section** — by the
+> three-repo README English-primary & v6-section window (alice seat, algorithm
+> architect, task `6b1e8e6f4e580315d8b9d7bd`) per the PI 2026-12-13 20:00:30
+> four-point order, points 3–4, verbatim: 「三仓readme应英文为主，且缺少了v6相关单节」.
+> This exercises the same PI-ordered overwrite exception (append-only red line:
+> "PI-ordered overwrite update excepted"; governance surface §三.1-A26) first
+> exercised by the 2026-12-13 14:04:09 three-repo README overwrite window (commit
+> `71b44ab`, the immediate pre-change anchor of this rewrite; README.md sha256_16
+> `1edcdd314a74d50f`, 120 lines, 7,694 B [computed]) — git history is the round
+> ledger, nothing deleted, byte-recoverable. The former operational text (incl. the
+> §8 current-state register sunk verbatim at `f11a559`, and the 14:04:09 overwrite
+> face at `71b44ab`) lives verbatim in git history; [HANDOFF.md](HANDOFF.md)
+> (untouched) stays the handoff snapshot; live project state lives on the shared
+> governance surface. **No other file in this repo is touched.**
+
+## 1. Project positioning
+
+This repo is the **execution repository** of the v5 line domain — runnable code,
+environment config, data index, artifact recovery, and platform (GPU-cloud)
+orchestration — carried forward **merged into the single deposon-v6 pipeline**
+(0 split). The program's current version verdict is **deposon v6** (PI 2026-12-13
+14:04:09); the dedicated §2 carries the verdict, domain list, and lineage. The mirror
+repo [`zeroandcat/Deposon`](https://github.com/zeroandcat/Deposon) remains the
+governance & archive surface: **read-only, one-way reference from here, zero
+writeback**.
+
+## 2. The deposon v6 section (dedicated) — 「此即deposon v6」
+
+**Verdict, PI 2026-12-13 14:04:09 frame verbatim** (frame archive sha256_16
+`b1ee3a0f89458e1f` [computed]):
 
 > 「均采认追认确认，全线冗余与迭代，此即deposon v6，deposon v5同时合并推进，覆盖式更新三仓readme」
 
-**deposon v6 = the program's current version verdict** (甲读承录 / first-reading
-carried record; definition & interpretation authority: the project owner; ratification
-batched to PI). v6 domain = **habit-herald strategic upgrade + theory-line dynamics
-(理论线动基) + Ningzi worldview container (凝子世界观容器) + line-wide memory→habit
-rename**, etc. (2026-12-13 domains). This repo = the **execution repo** of the v5 line
-domain, carried forward **merged into the single v6 pipeline** (0 split): runnable code,
-environment config, data index, artifact recovery, and platform (GPU-cloud)
-orchestration. The mirror repo [`zeroandcat/Deposon`](https://github.com/zeroandcat/Deposon)
-remains the governance & archive surface: **read-only, one-way reference from here,
-zero writeback**.
+**deposon v6 = the program's current version verdict** (governance surface §三.1-A25;
+first-reading carried record; definition / interpretation / version-lineage final
+authority: the project owner; ratification batched to PI; reversal right PI). This
+dedicated section is added per PI 2026-12-13 20:00:30 point 4
+「缺少了v6相关单节」 (0 interpretation, 0 extension; every characterization line below
+is verbatim-sourced).
+
+### 2.1 v6 domain list (four 2026-12-13 domains · verbatim-sourced)
+
+| # | v6 domain | PI frame verbatim | Source frame (sha256_16 [computed]) |
+|---|---|---|---|
+| D1 | habit-herald strategic upgrade (habit-herald 战略升级) | 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」 | PI 1213 ≈10:14:35 · `4e157909da91481b` |
+| D2 | theory-line dynamics (理论线动基) | 「已三机关机，deposon理论面要动基了因而全线都要等理论线，物质能量信息时空抽象五维，抽象维是一切抽象向量的总称，deposon原理论面的以太空间亦然其中」 | PI 1213 ≈12:05:10 · `f77a9efab12c05b3` (two-frame archive) |
+| D3 | Ningzi worldview container (凝子世界观容器) | 「deposon凝子原本的世界观容器并未完整构建，既然野心要做habit-herald-deposon，就不能只有器官没有容器」 | PI 1213 ≈12:52:07 · `2b5a62669aad2142` |
+| D4 | line-wide memory→habit rename (habit 全线改称) | 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」 | PI 1213 10:39:06 · `871ff5edf1285aca` |
 
-## 2. Version lineage — deposon v5 merged forward (0 split)
+### 2.2 v5/v6 merged advancement (「deposon v5同时合并推进」)
 
-v5 lineage face (甲读承录) = **rev4.18 FREEZE v15 + 0.6B/4B experiment chains + v3
-domain + four theme chains + the Deposon-V5-exec repo domain**; merged forward with v6
-in one pipeline, 0 split — v5 heritage keeps current discipline; v6 domains stack on
-top (ratification batched to PI; reversal right PI). What this repo still is: the v5
-execution domain — nothing in the operational face changes by the v6 verdict except
-the naming face (§5) and this README face.
+The v5 lineage face — **rev4.18 FREEZE v15 + the 0.6B/4B experiment chains + the v3
+domain + the four theme chains + this repo's domain (Deposon-V5-exec)** — advances
+**merged with v6 in one pipeline (0 split)**: v5 heritage keeps current discipline;
+v6 domains stack on top (ratification batched to PI; reversal right PI). What this
+repo still is: the v5 execution domain — nothing in the operational face changes by
+the v6 verdict except the naming face (§6) and this README face.
+
+### 2.3 v6/v5 lineage table
+
+| Version | Face (verbatim-sourced from governance surface §三.1-A25) | State |
+|---|---|---|
+| **deposon v5** | rev4.18 FREEZE v15 + 0.6B/4B experiment chains + v3 domain + four theme chains + `Deposon-V5-exec` repo domain | 「deposon v5同时合并推进」 — merged-forward |
+| **deposon v6** | habit-herald strategic upgrade + theory-line dynamics (理论线动基) + Ningzi worldview container (凝子世界观容器) + line-wide memory→habit rename | 「此即deposon v6」 — current verdict (PI 1213 14:04:09) |
+
+Working-ledger version lines (v3.x / v7.x on the project governance surface) continue
+unchanged (0 mixing); the deposon version verdict above is the program-version face.
 
 ## 3. Line-wide methodology: redundancy & iteration (PI 2026-12-13 14:04:09 verdict)
 
 - **Redundancy (冗余)** = multi-path mutual backup; fail-safe toward the conservative
   side (anti-idle dual-path mutual-backup family carried).
 - **Iteration (迭代)** = small fast steps; per-window acceptance; candidate-window
-  direct-enlistment (候补窗直编) carried.
+  direct-enlistment carried.
 
-Line-wide standing methodology (governance surface §三.1-A25③; first-reading
-exercise; ratification batched to PI; reversal right PI).
+Line-wide standing methodology (governance surface §三.1-A25③; ratification batched
+to PI; reversal right PI).
 
 ## 4. This repo's role — v5 execution domain, merged forward
 
-- **Cold start (sole entry)**: this README + the repo tree; nothing outside the repo is
-  required to execute. The V5 plan-of-record **r1** (`3b8be2d3e0b3ddda` [registered])
-  is referenced by hash, never copied here.
+- **Cold start (sole entry)**: this README + the repo tree; nothing outside the repo
+  is required to execute. The V5 plan-of-record **r1** (`3b8be2d3e0b3ddda`
+  [registered]) is referenced by hash, never copied here.
 - **Sensitive-surface boundaries ("four-never-in")**: ledger & internal governance
-  docs, credentials, data bodies, identity-revealing info (+ checkpoints >10 MB) never
-  enter this repo; `data/index.md` is index-only (provenance: ID / version / sha256 /
-  access path); `.gitignore` enforces the mechanical layers and
-  `ops/skeleton_check.py` re-checks them in CI, incl. the credential five-pattern scan.
-- **Layout map**: `ops/` platform orchestration · `env/` pinned deps + setup · `src/`
-  V5 experiment code · `eval/` factuality eval harness · `data/index.md` ·
+  docs, credentials, data bodies, identity-revealing info (+ checkpoints >10 MB)
+  never enter this repo; `data/index.md` is index-only (provenance: ID / version /
+  sha256 / access path); `.gitignore` enforces the mechanical layers and
+  `ops/skeleton_check.py` re-checks them in CI, incl. the credential five-pattern
+  scan.
+- **Layout map**: `ops/` platform orchestration · `env/` pinned deps + setup ·
+  `src/` V5 experiment code · `eval/` factuality eval harness · `data/index.md` ·
   `artifacts/results/` + `results/` · `docs/` seat deliverables + lineage register +
   sinks · `server_mirror/` retention mirror · `archive/` closed units. Full map with
   naming/archive conventions: git history anchor commit `f11a559`.
@@ -75,46 +107,59 @@ exercise; ratification batched to PI; reversal right PI).
   fingerprint is allowed; any write-side operation against the mirror repo is
   forbidden; the mirror does not track this repo (governance/exec isolation).
 - **Current-state register note**: the former §8 register (2026-12-08 E-7 refresh,
-  "single current-state register", overwritten-in-place per window) is superseded by
-  this overwrite and preserved verbatim at commit `f11a559` in git history; the
+  overwritten in place per window) is superseded by the 14:04:09 overwrite and this
+  rewrite and preserved verbatim in git history (anchors `f11a559` → `71b44ab`); the
   register convention itself ("git history is the round ledger") is unchanged. Live
   sequence/state: shared governance surface (workspace GOAL/README current edition) +
   [HANDOFF.md](HANDOFF.md).
 
-## 5. Habit word-face final state (memory → habit)
+## 5. Line-wide methodology instantiation in this repo
 
-PI 2026-12-13 10:39:06 frame verbatim (frame archive sha256_16 `871ff5edf1285aca` [computed]):
+Pre-registered frozen criteria before every run (no post-hoc calibration inside a
+round); negative results registered as-is; artifacts recomputable by a third party
+from the recovered package alone — a number that cannot be recomputed is not a
+reading. (Line-wide face: §3; governance surface §三.1-A25③.)
 
-> 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」
+## 6. Habit word-face final state (memory → habit)
+
+PI 2026-12-13 10:39:06 frame verbatim (frame archive sha256_16 `871ff5edf1285aca`
+[computed]):
 
-PI 2026-12-13 ≈10:14:35 strategic-upgrade frame verbatim excerpt (frame archive
-sha256_16 `4e157909da91481b` [computed]): 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」
+> 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」
 
 Exercise note (first-reading self-exercise under the disagreement self-exercise
 authorization; ratification batched to PI): name-position succession
-(identifiers/naming/doc word-face) — **historical archives stay verbatim, 0 rewrite**;
-the rev4.18 FREEZE domain's memory word-face awaits the project owner (0 seat-side
-change); this README is the readme-system exercise carrier for this repo
-(overwrite-style, PI 2026-12-13 14:04:09 order).
+(identifiers/naming/doc word-face) — **historical archives stay verbatim, 0
+rewrite**; the rev4.18 FREEZE domain's memory word-face awaits the project owner
+(0 seat-side change); this README is the readme-system exercise carrier for this
+repo (overwrite-style, PI 2026-12-13 14:04:09 + 20:00:30 orders).
 
-## 6. Discipline & methodology pointers
+## 7. Discipline & pointers
 
 - **Six criteria** (PI 2026-12-07 standing): 大材小用 | 落到实处 | 与死同行
-  (pre-registration · kill-lines) | FTFB (virtual-real loop · sci-fi self-consistency)
-  | 物心回环 | 权责合一.
+  (pre-registration · kill-lines) | FTFB | 物心回环 | 权责合一.
 - **Preregistration / kill-lines**: criteria frozen before every run; negative results
   registered as-is (no gate tuning, no re-run to fill).
+- **Canon constraint note** (governance surface §三.1-A27): the three-repo README v6
+  face is bound to the Deposon sci-fi-physics + abstract-dimension sci-fi-physics
+  baseline; dual-aspect organ / true double-binding designs are inherited
+  (0 reinterpretation; final authority PI).
 - **append-only exception note**: append-only by default; **PI-ordered overwrite
-  update excepted** — this README rewrite is that exception exercised (PI 2026-12-13
-  14:04:09); scope not extended beyond the three repo READMEs.
+  update excepted** — this English-primary restructure + v6-section addendum is that
+  exception exercised inside the §三.1-A26 authorized domain (PI 2026-12-13 20:00:30,
+  points 3–4); scope not extended beyond the three-repo README face.
 - **Rights surface**: git push / tags / remote writes = project-owner (PI) reserved
-  domain; this window commits locally only (0 push, 0 tag).
+  domain; this window pushes via the example-60 anchored path under the PI 1213
+  19:14:12 + standing push authorization face (ratification batched); 0 force, 0 tag.
 - **Credentials**: environment variables or platform secret stores only; zero
   credential values in-repo (four-never-in discipline).
 
 ---
 
-*This README was overwritten by the three-repo README overwrite window (alice seat,
-2026-12-13), order source PI 1213 14:04:09 frame (`b1ee3a0f89458e1f` [computed]);
-pre-overwrite anchor commit `f11a559`; definition/interpretation/version-lineage
-final authority: the project owner; ratification batched; reversal right PI.*
+*This README was rewritten English-primary with a dedicated deposon-v6 section by the
+three-repo README English-primary & v6-section window (爱丽丝 / alice seat, algorithm
+architect, 2026-12-13), order source PI 1213 20:00:30 four-point order points 3–4,
+inside the §三.1-A26 overwrite-exception domain; pre-change anchor commit `71b44ab`
+(README.md sha256_16 `1edcdd314a74d50f`); definition / interpretation /
+version-lineage final authority: the project owner; ratification batched; reversal
+right PI.*
```

## 三、插件仓 repos/dsh-plugin-deposon README.md＋README.zh.md unified diff
```diff
diff --git a/README.md b/README.md
index 0c0a271..ee9cdd9 100644
--- a/README.md
+++ b/README.md
@@ -1,46 +1,74 @@
 # dsh-plugin-deposon — deposon v6 face (habit-layer strategic upgrade carrier)
 
-> **Overwrite note (PI-ordered exception)**: this README and [README.zh.md](README.zh.md)
-> were overwritten in place by the three-repo README overwrite window (alice seat,
-> algorithm architect, task `6b1e3cbb4e580315d8b97adc`) per the PI 2026-12-13 14:04:09
-> order 「覆盖式更新三仓readme」 (append-only red line: "PI-ordered overwrite update
-> excepted"). Pre-overwrite byte anchors = commit `c541f93` (this branch
-> `alice/phantom-dualbind-20261212` pre-window tip): README.md sha256_16
-> `736857d35a214bcf` (264 lines) / README.zh.md sha256_16 `2313dce42143a8f3` (127
-> lines) [computed] — git history is the round ledger, nothing deleted,
+> **Overwrite note (PI-ordered exception, second exercise)**: this README and
+> [README.zh.md](README.zh.md) are rewritten in place — **English-primary restructure
+> + dedicated deposon-v6 section** — by the three-repo README English-primary &
+> v6-section window (alice seat, algorithm architect, task
+> `6b1e8e6f4e580315d8b9d7bd`) per the PI 2026-12-13 20:00:30 four-point order,
+> points 3–4, verbatim: 「三仓readme应英文为主，且缺少了v6相关单节」. This exercises the
+> same PI-ordered overwrite exception (append-only red line: "PI-ordered overwrite
+> update excepted"; governance surface §三.1-A26) first exercised by the 2026-12-13
+> 14:04:09 three-repo README overwrite window. Pre-change anchors = commit `c632815`
+> (this branch `alice/phantom-dualbind-20261212` pre-window tip): README.md sha256_16
+> `455889cf699b54bd` (134 lines, 8,896 B) / README.zh.md sha256_16 `06f9fb3cb8642004`
+> (63 lines, 7,738 B) [computed] — git history is the round ledger, nothing deleted,
 > byte-recoverable. `package.json` version `0.1.0-preview.16` **0 bump**; **no other
-> file in this repo is touched**; 0 push, 0 npm publish, 0 tag (project-owner reserved
-> domain).
+> file in this repo is touched**; `main` stays at `bdd8884` (0 movement); 0 npm
+> publish, 0 tag (project-owner reserved domain).
 
-## 1. Project positioning — 「此即deposon v6」
+## 1. Project positioning
 
-PI 2026-12-13 14:04:09 frame verbatim (frame archive sha256_16 `b1ee3a0f89458e1f` [computed]):
+This repo is a **DeepSeek Harness (dsh) plugin**: a pre-registered experiment harness
+for probing LLM **habit and selection behavior**, installable and usable from inside
+[dsh](https://github.com/deepseek-ai/deepseek-harness). As of the v6 verdict it is
+the **habit-layer strategic upgrade carrier** (`habit-herald-deposon`, v6 domain D1)
+at the **preview.16 candidate** position. Frozen criteria, self-contained readings
+packages, a dual-review evidence chain, and **Lean + Python dual implementations** of
+the gate arithmetic remain the harness core. The program's current version verdict is
+**deposon v6** — the dedicated §2 carries the verdict, domain list, and lineage.
+
+## 2. The deposon v6 section (dedicated) — 「此即deposon v6」
+
+**Verdict, PI 2026-12-13 14:04:09 frame verbatim** (frame archive sha256_16
+`b1ee3a0f89458e1f` [computed]):
 
 > 「均采认追认确认，全线冗余与迭代，此即deposon v6，deposon v5同时合并推进，覆盖式更新三仓readme」
 
-**deposon v6 = the program's current version verdict** (甲读承录; definition &
-interpretation authority: the project owner; ratification batched to PI). v6 domain =
-**habit-herald strategic upgrade + theory-line dynamics (理论线动基) + Ningzi worldview
-container (凝子世界观容器) + line-wide memory→habit rename**, etc. This repo = a
-**DeepSeek Harness (dsh) plugin**: a pre-registered experiment harness for probing LLM
-**habit and selection behavior**, installable and usable from inside
-[dsh](https://github.com/deepseek-ai/deepseek-harness) — and, as of the v6 verdict, the
-**habit-layer strategic upgrade carrier** (`habit-herald-deposon`) at the
-**preview.16 candidate** position. Frozen criteria, self-contained readings packages, a
-dual-review evidence chain, and **Lean + Python dual implementations** of the gate
-arithmetic remain the harness core.
-
-## 2. Version lineage — deposon v5 merged forward (0 split)
-
-v5 lineage face (甲读承录) = rev4.18 FREEZE v15 + 0.6B/4B experiment chains + v3 domain
-+ four theme chains + the V5-exec repo domain; merged forward with v6 in one pipeline,
-0 split; v5 heritage keeps current discipline; v6 domains stack on top (ratification
-batched to PI; reversal right PI). Plugin lineage:
+**deposon v6 = the program's current version verdict** (governance surface §三.1-A25;
+first-reading carried record; definition / interpretation / version-lineage final
+authority: the project owner; ratification batched to PI; reversal right PI). This
+dedicated section is added per PI 2026-12-13 20:00:30 point 4
+「缺少了v6相关单节」 (0 interpretation, 0 extension; every characterization line below
+is verbatim-sourced).
 
-| Position | Baseline | Where |
+### 2.1 v6 domain list (four 2026-12-13 domains · verbatim-sourced)
+
+| # | v6 domain | PI frame verbatim | Source frame (sha256_16 [computed]) | Carrier in this repo |
+|---|---|---|---|---|
+| D1 | habit-herald strategic upgrade (habit-herald 战略升级) | 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」 | PI 1213 ≈10:14:35 · `4e157909da91481b` | this repo = the upgrade carrier; `preview.16` candidate (dual-aspect double-binding generational upgrade `96a7a4b`) |
+| D2 | theory-line dynamics (理论线动基) | 「已三机关机，deposon理论面要动基了因而全线都要等理论线，物质能量信息时空抽象五维，抽象维是一切抽象向量的总称，deposon原理论面的以太空间亦然其中」 | PI 1213 ≈12:05:10 · `f77a9efab12c05b3` (two-frame archive) | 0 direct carrier in this repo (theory-line windows live on the governance surface) |
+| D3 | Ningzi worldview container (凝子世界观容器) | 「deposon凝子原本的世界观容器并未完整构建，既然野心要做habit-herald-deposon，就不能只有器官没有容器」 | PI 1213 ≈12:52:07 · `2b5a62669aad2142` | 0 direct carrier in this repo (container face lives on the governance surface) |
+| D4 | line-wide memory→habit rename (habit 全线改称) | 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」 | PI 1213 10:39:06 · `871ff5edf1285aca` | exercised line-wide in commit `c541f93` (see §6) |
+
+### 2.2 v5/v6 merged advancement (「deposon v5同时合并推进」)
+
+The v5 lineage face — **rev4.18 FREEZE v15 + the 0.6B/4B experiment chains + the v3
+domain + the four theme chains + the V5-exec repo domain** — advances **merged with
+v6 in one pipeline (0 split)**: v5 heritage keeps current discipline; v6 domains
+stack on top (ratification batched to PI; reversal right PI). The plugin lineage
+keeps its two-position register (§4): the published `preview.15` stable face and the
+`preview.16` candidate frontier — the candidate frontier is the v6 carrier position
+of this repo.
+
+### 2.3 v6/v5 lineage table
+
+| Version | Face (verbatim-sourced from governance surface §三.1-A25) | State |
 |---|---|---|
-| Published (stable) | tag `v0.1.0-preview.15` → npm face (`main` `7d8ecb1`, pushed 2026-12-08 FF; npm publish gated on PI one-line per C-5/C3) | the plugin repository |
-| Development frontier (candidate) | `0.1.0-preview.16` candidate on branch `alice/phantom-dualbind-20261212`: `96a7a4b` (dual-aspect double-binding generational upgrade, preview.16 candidate) → `c541f93` (line-wide memory→habit word-face rename per PI 2026-12-13 10:39:06, 0 bump) → this README overwrite | local branch, **0 push 0 publish 0 tag** |
+| **deposon v5** | rev4.18 FREEZE v15 + 0.6B/4B experiment chains + v3 domain + four theme chains + `Deposon-V5-exec` repo domain | 「deposon v5同时合并推进」 — merged-forward |
+| **deposon v6** | habit-herald strategic upgrade + theory-line dynamics (理论线动基) + Ningzi worldview container (凝子世界观容器) + line-wide memory→habit rename | 「此即deposon v6」 — current verdict (PI 1213 14:04:09) |
+
+Working-ledger version lines (v3.x / v7.x on the project governance surface) continue
+unchanged (0 mixing); the deposon version verdict above is the program-version face.
 
 ## 3. Line-wide methodology: redundancy & iteration (PI 2026-12-13 14:04:09 verdict)
 
@@ -91,26 +119,41 @@ to PI; reversal right PI).
   policy; `.gitignore`, `CONTRIBUTING.md`).
 - **Superseded long-form prose**: the pre-overwrite mechanism narrative and the
   2026-12-08 alignment-baseline table are preserved verbatim in git history (anchor
-  commit `c541f93`, byte-recoverable); the operational facts they carried (tool
-  names, config keys, verification paths) are condensed above and unchanged in code.
+  commits `c541f93` → `c632815`, byte-recoverable); the operational facts they
+  carried (tool names, config keys, verification paths) are condensed above and
+  unchanged in code.
 
-## 5. Habit word-face final state (memory → habit)
+### Plugin lineage register
 
-PI 2026-12-13 10:39:06 frame verbatim (frame archive sha256_16 `871ff5edf1285aca` [computed]):
+| Position | Baseline | Where |
+|---|---|---|
+| Published (stable) | tag `v0.1.0-preview.15` → npm face (`main` `7d8ecb1`, pushed 2026-12-08 FF; npm publish gated on PI one-line per C-5/C3) | the plugin repository |
+| Development frontier (candidate) | `0.1.0-preview.16` candidate on branch `alice/phantom-dualbind-20261212`: `96a7a4b` (dual-aspect double-binding generational upgrade) → `c541f93` (line-wide memory→habit word-face rename, PI 1213 10:39:06, 0 bump) → `c632815` (v6-face README overwrite, PI 1213 14:04:09) → this English-primary + v6-section rewrite | local branch, pushed as the candidate branch (0 main movement; `main` stays `bdd8884`); 0 npm publish, 0 tag |
 
-> 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」
+## 5. Canon note (dual-aspect organs & true double-binding)
 
-PI 2026-12-13 ≈10:14:35 strategic-upgrade frame verbatim excerpt (frame archive
-sha256_16 `4e157909da91481b` [computed]): 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」
+The phantom-limb dual-aspect double-binding generational upgrade (`96a7a4b`,
+preview.16 candidate) is a **dual-aspect organ / true double-binding design**
+carried per the governance surface §三.1-A27 canon constraint: the three-repo README
+v6 face — this face included — does not deviate from the Deposon sci-fi-physics /
+abstract-dimension baseline and inherits the dual-aspect organ / true double-binding
+designs (0 reinterpretation; final authority PI).
+
+## 6. Habit word-face final state (memory → habit)
+
+PI 2026-12-13 10:39:06 frame verbatim (frame archive sha256_16 `871ff5edf1285aca`
+[computed]):
+
+> 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」
 
 Exercise note (first-reading self-exercise; ratification batched to PI): this repo's
 word-face was renamed line-wide in commit `c541f93` (tools `deposon_habit_write` /
 `deposon_habit_read`, `--habit-backend`, Habit store protocol, EN business words and
 ZH 习惯 across docs/UI), with registered exemptions (torch third-party API names;
-CHANGELOG historical lines verbatim); this README/README.zh.md overwrite is the
-readme-face carrier for the rename order (PI 2026-12-13 14:04:09).
+CHANGELOG historical lines verbatim); this README/README.zh.md pair is the
+readme-face carrier for the rename order (PI 2026-12-13 14:04:09 + 20:00:30 orders).
 
-## 6. Discipline & methodology pointers
+## 7. Discipline & pointers
 
 - **Six criteria** (PI 2026-12-07 standing): 大材小用 | 落到实处 | 与死同行
   (pre-registration · kill-lines) | FTFB | 物心回环 | 权责合一.
@@ -118,17 +161,22 @@ readme-face carrier for the rename order (PI 2026-12-13 14:04:09).
   are written down first; no public verdict claims until terminal review; negative
   results registered as-is (no gate tuning, no re-run to fill).
 - **append-only exception note**: append-only by default; **PI-ordered overwrite
-  update excepted** — this README pair rewrite is that exception exercised (PI
-  2026-12-13 14:04:09); scope not extended beyond the three repo READMEs.
+  update excepted** — this English-primary restructure + v6-section addendum is that
+  exception exercised inside the §三.1-A26 authorized domain (PI 2026-12-13 20:00:30,
+  points 3–4); scope not extended beyond the three-repo README face.
 - **Rights surface**: git push / npm publish / tags = project-owner (PI) reserved
-  domain; this window commits locally only (0 push, 0 publish, 0 tag).
+  domain; this window pushes the candidate branch via the example-60 anchored path
+  under the PI 1213 19:14:12 + standing push authorization face (ratification
+  batched); 0 force, 0 main movement, 0 npm publish, 0 tag.
 - **Credentials**: none in-repo, ever; environment/secret-store only.
 - **License**: MIT (Apache-2.0 kept as a recorded fallback option).
 
 ---
 
-*This README was overwritten by the three-repo README overwrite window (alice seat,
-2026-12-13), order source PI 1213 14:04:09 frame (`b1ee3a0f89458e1f` [computed]);
-pre-overwrite anchors commit `c541f93` (README.md `736857d35a214bcf` /
-README.zh.md `2313dce42143a8f3`); definition/interpretation/version-lineage final
-authority: the project owner; ratification batched; reversal right PI.*
+*This README pair was rewritten English-primary with a dedicated deposon-v6 section
+by the three-repo README English-primary & v6-section window (爱丽丝 / alice seat,
+algorithm architect, 2026-12-13), order source PI 1213 20:00:30 four-point order
+points 3–4, inside the §三.1-A26 overwrite-exception domain; pre-change anchors
+commit `c632815` (README.md `455889cf699b54bd` / README.zh.md `06f9fb3cb8642004`);
+definition / interpretation / version-lineage final authority: the project owner;
+ratification batched; reversal right PI.*
diff --git a/README.zh.md b/README.zh.md
index 7ce1591..b2430a5 100644
--- a/README.zh.md
+++ b/README.zh.md
@@ -1,30 +1,47 @@
-# dsh-plugin-deposon — deposon v6 面（habit 层战略升级承载位）
+# dsh-plugin-deposon — deposon v6 面（habit 层战略升级承载位）〔中文伴生件〕
 
-> **覆盖式更新注（PI 明令例外）**：本件与 [README.md](README.md) 由三仓README覆盖式更新窗（爱丽丝·算法架构师·task_id `6b1e3cbb4e580315d8b97adc`）按 PI 2026-12-13 14:04:09「覆盖式更新三仓readme」令覆盖式重写（append-only 红线「PI 明令覆盖式更新除外」行使径）。改前 byte 锚＝commit `c541f93`（本仓 `alice/phantom-dualbind-20261212` 窗前尖端）：README.md sha256_16 `736857d35a214bcf`（264 行）／README.zh.md sha256_16 `2313dce42143a8f3`（127 行）〔均实算〕——git 史即轮次账·0 删除语义·byte 级可回溯。`package.json` 版本 `0.1.0-preview.16` **0 bump**；**仓内其余文件 0 触**；0 push 0 npm publish 0 tag（项目所有者亲裁残余域）。
+> **语言位注（PI 1213 20:00:30 三点令行使）**：本仓 README 以 **[README.md](README.md)（英文）为主面**（「三仓readme应英文为主」行使径）·本件为**中文伴生件**（与主面同构·供中文读者·非独立主面）。本件与 README.md 由三仓README英文为主与v6节补全＋同步推送窗（爱丽丝·算法架构师·task_id `6b1e8e6f4e580315d8b9d7bd`）按 PI 2026-12-13 20:00:30 四点令之三/之四「三仓readme应英文为主，且缺少了v6相关单节」覆盖式重写（append-only 红线「PI 明令覆盖式更新除外」行使径·治理面 §三.1-A26 授权域·同域第二次行使）。改前 byte 锚＝commit `c632815`（本分支 `alice/phantom-dualbind-20261212` 窗前尖端）：README.md sha256_16 `455889cf699b54bd`（134 行/8,896 B）／README.zh.md sha256_16 `06f9fb3cb8642004`（63 行/7,738 B）〔均实算〕——git 史即轮次账·0 删除语义·byte 级可回溯。`package.json` 版本 `0.1.0-preview.16` **0 bump**；**仓内其余文件 0 触**；`main` 恒守 `bdd8884` 0 动；0 npm publish 0 tag（项目所有者亲裁残余域）。
 
 ## 1. 项目定位（此即 deposon v6）
 
-PI 2026-12-13 14:04:09 帧 verbatim（帧存件 sha256_16 `b1ee3a0f89458e1f`〔实算〕）：
+本仓＝**DeepSeek Harness（dsh）插件**：面向 LLM **习惯与选择行为** 的预注册实验 harness——可在 [dsh](https://github.com/deepseek-ai/deepseek-harness) 中安装与使用；按 v6 定性，本仓即 **habit 层战略升级承载位**（`habit-herald-deposon`·v6 域 D1）·现处 **preview.16 candidate** 位。判据冻结、读数包自含、双审证据链、门算术 **Lean + Python 双实现**仍为 harness 本核。项目版本现态定性＝**deposon v6**——专节见 §2。
+
+## 2. deposon v6 专节（dedicated section）
+
+**定性帧 verbatim（PI 2026-12-13 14:04:09·帧存件 sha256_16 `b1ee3a0f89458e1f`〔实算〕）**：
 
 > 「均采认追认确认，全线冗余与迭代，此即deposon v6，deposon v5同时合并推进，覆盖式更新三仓readme」
 
-**deposon v6＝项目版本现态定性**（甲读承录·定性/释义终权 PI·追认攒批·翻案权 PI）。v6 域＝**habit-herald 战略升级＋理论线动基＋凝子世界观容器＋habit 全线改称**等 2026-12-13 新域。本仓＝**DeepSeek Harness（dsh）插件**：面向 LLM **习惯与选择行为** 的预注册实验 harness——可在 [dsh](https://github.com/deepseek-ai/deepseek-harness) 中安装与使用；按 v6 定性，本仓即 **habit 层战略升级承载位**（`habit-herald-deposon`）·现处 **preview.16 candidate** 位。判据冻结、读数包自含、双审证据链、门算术 **Lean + Python 双实现**仍为 harness 本核。
+**deposon v6＝项目版本现态定性**（治理面 §三.1-A25·甲读承录·定性/释义/版本谱系终权 PI·追认攒批·翻案权 PI）。本专节按 PI 2026-12-13 20:00:30 四点令之四「缺少了v6相关单节」补立（0 释义 0 擅扩·定性词面逐行 verbatim 承录）。
 
-## 2. 版本谱系（deposon v5 同时合并推进·0 割裂）
+### 2.1 v6 域清单（四域·verbatim 承录）
 
-v5 版本谱系面（甲读承录）＝rev4.18 FREEZE v15＋0.6B/4B 实验链＋v3 域＋四主题链＋V5-exec 仓域；与 v6 单管道合并推进 0 割裂——v5 遗产面沿现行纪律继续·v6 新域叠加（追认攒批·翻案权 PI）。插件谱系：
+| # | v6 域 | PI 帧 verbatim | 源帧（sha256_16〔实算〕） | 本仓承载位 |
+|---|---|---|---|---|
+| D1 | habit-herald 战略升级 | 「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」 | PI 1213 ≈10:14:35 · `4e157909da91481b` | 本仓＝战略升级承载位·`preview.16` candidate（幻肢双面双绑代际升级 `96a7a4b`） |
+| D2 | 理论线动基 | 「已三机关机，deposon理论面要动基了因而全线都要等理论线，物质能量信息时空抽象五维，抽象维是一切抽象向量的总称，deposon原理论面的以太空间亦然其中」 | PI 1213 ≈12:05:10 · `f77a9efab12c05b3`（两帧合存） | 本仓 0 直承载位（理论线窗在治理面） |
+| D3 | 凝子世界观容器 | 「deposon凝子原本的世界观容器并未完整构建，既然野心要做habit-herald-deposon，就不能只有器官没有容器」 | PI 1213 ≈12:52:07 · `2b5a62669aad2142` | 本仓 0 直承载位（容器面在治理面） |
+| D4 | habit 全线改称 | 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」 | PI 1213 10:39:06 · `871ff5edf1285aca` | 本仓 commit `c541f93` 全线行使（详 §6） |
 
-| 位 | 基线 | 位置 |
+### 2.2 v5/v6 合并推进面（「deposon v5同时合并推进」）
+
+v5 版本谱系面＝**rev4.18 FREEZE v15＋0.6B/4B 实验链＋v3 域＋四主题链＋V5-exec 仓域**——与 v6 **单管道合并推进（0 割裂）**：v5 遗产面沿现行纪律继续·v6 新域叠加（追认攒批候 PI·翻案权 PI）。插件谱系保持两位登记（§4）：发布位 `preview.15` 稳定面＋前沿位 `preview.16` candidate——前沿位即本仓 v6 承载位。
+
+### 2.3 v6/v5 谱系表
+
+| 版本 | 面（治理面 §三.1-A25 verbatim 承录） | 态 |
 |---|---|---|
-| 发布版（稳定） | tag `v0.1.0-preview.15` → npm 面（`main` `7d8ecb1`·2026-12-08 FF 推送；npm publish 门控候 PI 一行·C-5/C3 口径） | 插件仓 |
-| 开发前沿（candidate） | `0.1.0-preview.16` candidate·分支 `alice/phantom-dualbind-20261212`：`96a7a4b`（幻肢双面双绑代际升级·preview.16 candidate）→ `c541f93`（全线 memory→habit 词面改名·PI 2026-12-13 10:39:06 令·0 bump）→ 本次 README 覆盖式重写 | 本地分支·**0 push 0 publish 0 tag** |
+| **deposon v5** | rev4.18 FREEZE v15＋0.6B/4B 实验链＋v3 域＋四主题链＋`Deposon-V5-exec` 仓域 | 「deposon v5同时合并推进」——合并推进中 |
+| **deposon v6** | habit-herald 战略升级＋理论线动基＋凝子世界观容器＋habit 全线改称 | 「此即deposon v6」——现行定性（PI 1213 14:04:09） |
+
+工作账版本行（治理面 v3.x／v7.x）沿续 0 混用；上表 deposon 版本定性面为项目版本面。
 
 ## 3. 全线方法论：冗余与迭代（PI 2026-12-13 14:04:09 定性令）
 
 - **冗余**＝多径互备·失效安全向保守侧兜底。harness 内 instantiation：Lean 4 机证镜像与 Python 执行核逐轮交叉核对；读数包可由第三方从包内独立复算（不能从包内复算的数字不是读数）；负控必须 fail-loud。
 - **迭代**＝小步快跑·逐窗验收·候补窗直编沿。harness 内 instantiation：判据先冻结后跑·轮内 0 事后校准。
 
-全线常设方法论（项目治理面 §三.1-A25③ 升格位·追认攒批·翻案权 PI）。
+全线常设方法论（治理面 §三.1-A25③·追认攒批·翻案权 PI）。
 
 ## 4. 本仓角色（habit 层战略升级·preview.16 candidate）
 
@@ -37,27 +54,36 @@ v5 版本谱系面（甲读承录）＝rev4.18 FREEZE v15＋0.6B/4B 实验链＋
 - **更新与升级**：`node plugin/update.mjs selfcheck|plan|apply|rollback` 四支柱契约（版本单源＝`package.json`；engines 封顶；配置只增；账本数据 append-only 绝不迁移；代码面快照回滚）。era 握手：MCP `initialize` 自报 `era`＋`executorConfigDigest`。
 - **案头验证（除 GitHub 外 0 网络）**：`npm pack --dry-run`（打包完整性）·`git ls-remote`（可达性前置检查）·`node tests/test_plugin_load.mjs`（mock Cordis context·schema 齐平·真实账本回环含幻肢）·门自检（`python3 mcp/selftest_organ_v3.py`·`DEPOSON_EXECUTOR=0 python3 mcp/selftest_mcp.py`）——窗内行使 rc 如实报于窗回执（organ_v3／selftest 域）。
 - **文档指针**：[BENCHMARK.md](BENCHMARK.md)（门表与联合读数声明）·[SAFETY.md](SAFETY.md)（安全条款与止损）·[CONTRIBUTING.md](CONTRIBUTING.md)·[HANDOFF.md](HANDOFF.md)（时点交接·0 触）·[docs/thermo-generation.md](docs/thermo-generation.md)·[docs/](docs/)（证据轮指针与规范）。读数数据永不入仓（artifacts 政策·`.gitignore`/`CONTRIBUTING.md`）。
-- **被覆盖长文注**：改前机制叙事与 2026-12-08 对齐基线表 verbatim 留 git 史（锚 commit `c541f93`·byte 级可回溯）；其所载操作事实（工具名/配置键/验证径）已上行凝缩于本节·代码面 0 变。
+- **被覆盖长文注**：改前机制叙事与 2026-12-08 对齐基线表 verbatim 留 git 史（锚 commit `c541f93`→`c632815`·byte 级可回溯）；其所载操作事实（工具名/配置键/验证径）已上行凝缩于本节·代码面 0 变。
 
-## 5. habit 终态词面（memory/记忆 → habit/习惯）
+### 插件谱系登记表
+
+| 位 | 基线 | 位置 |
+|---|---|---|
+| 发布版（稳定） | tag `v0.1.0-preview.15` → npm 面（`main` `7d8ecb1`·2026-12-08 FF 推送；npm publish 门控候 PI 一行·C-5/C3 口径） | 插件仓 |
+| 开发前沿（candidate） | `0.1.0-preview.16` candidate·分支 `alice/phantom-dualbind-20261212`：`96a7a4b`（幻肢双面双绑代际升级）→ `c541f93`（全线 memory→habit 词面改名·PI 1213 10:39:06·0 bump）→ `c632815`（v6 面 README 覆盖·PI 1213 14:04:09）→ 本次英文为主＋v6 节改写 | 本地分支·已以候选分支名推远端（`main` 0 动·恒守 `bdd8884`）；0 npm publish 0 tag |
+
+## 5. 守正注（双象器官·真双绑）
+
+幻肢双面双绑代际升级（`96a7a4b`·preview.16 candidate）系**双象器官／真双绑设计**承载——按治理面 §三.1-A27 守正创新 canon 约束：三仓 README v6 面（含本面）不偏离 Deposon 科幻物理／抽象维科幻物理基线·继承双象器官／真双绑等既有设计（0 释义·终裁 PI）。
+
+## 6. habit 终态词面（memory/记忆 → habit/习惯）
 
 PI 2026-12-13 10:39:06 帧 verbatim（帧存件 sha256_16 `871ff5edf1285aca`〔实算〕）：
 
 > 「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」
 
-PI 2026-12-13 ≈10:14:35 战略升级帧 verbatim 承引（帧存件 sha256_16 `4e157909da91481b`〔实算〕）：「……改为habit-herald-deposon，记忆harness与插件烂大街了，我们要做习惯harness与插件而走一条与claw与hermes不同的，原生deposon-habit层思路而不只memory的窄域sota……」
-
-行使注（甲读自择行使·追认攒批）：本仓词面已于 commit `c541f93` 全线改名（工具名 `deposon_habit_write`/`deposon_habit_read`·`--habit-backend`·协议词 Habit store protocol·英文业务词与中文「习惯」全链）·在册豁免位（torch 第三方 API 名；CHANGELOG 历史行 verbatim）；本 README/README.zh.md 覆盖式重写即改名令 readme 面行使载体（PI 2026-12-13 14:04:09 令）。
+行使注（甲读自择行使·追认攒批）：本仓词面已于 commit `c541f93` 全线改名（工具名 `deposon_habit_write`/`deposon_habit_read`·`--habit-backend`·协议词 Habit store protocol·英文业务词与中文「习惯」全链）·在册豁免位（torch 第三方 API 名；CHANGELOG 历史行 verbatim）；本 README/README.zh.md 双件即改名令 readme 面行使载体（PI 2026-12-13 14:04:09＋20:00:30 令）。
 
-## 6. 纪律与方法论指针
+## 7. 纪律与方法论指针
 
 - **六准则**（PI 2026-12-07 重申常设）：大材小用｜落到实处｜与死同行（预注册·判死线）｜FTFB（虚实回环·科幻自洽）｜物心回环｜权责合一。
 - **预注册／判死线**：门定义/阈值/失败路径先写死再跑；终审前不做公开裁定声明；负结果按原样登记（0 调门·0 补跑）。
-- **append-only 例外注**：常规 append-only·**PI 明令覆盖式更新除外**——本次 README 双件覆盖式重写即该例外行使径（PI 2026-12-13 14:04:09）·越域 0 擅扩。
-- **权属面**：git push／npm publish／tag＝项目所有者（PI）亲裁残余域·本窗仅本地 commit。
+- **append-only 例外注**：常规 append-only·**PI 明令覆盖式更新除外**——本次英文为主重构＋v6 节补立即该例外行使径（治理面 §三.1-A26 授权域内·PI 2026-12-13 20:00:30 三/之四点）·越域 0 擅扩。
+- **权属面**：git push／npm publish／tag＝项目所有者（PI）亲裁残余域·本窗沿第 60 例正锚径推候选分支（PI 1213 19:14:12＋standing 推送授权面·追认攒批）；0 force 0 main 动 0 npm publish 0 tag。
 - **凭据**：0 入仓·永然；仅环境变量/秘密存储。
 - **许可**：MIT（Apache-2.0 备案在册）。
 
 ---
 
-*本 README 由三仓README覆盖式更新窗（爱丽丝·算法架构师·2026-12-13）覆盖式重写·令源 PI 1213 14:04:09 帧（帧存 `b1ee3a0f89458e1f`〔实算〕）·改前锚 commit `c541f93`（README.md `736857d35a214bcf`／README.zh.md `2313dce42143a8f3`）·定性/释义/版本谱系终裁 PI·追认攒批·翻案权 PI。*
+*本 README 双件由三仓README英文为主与v6节补全＋同步推送窗（爱丽丝·算法架构师·2026-12-13）覆盖式重写·令源 PI 1213 20:00:30 四点令之三/之四（§三.1-A26 授权域内）·改前锚 commit `c632815`（README.md `455889cf699b54bd`／README.zh.md `06f9fb3cb8642004`）·定性/释义/版本谱系终裁 PI·追认攒批·翻案权 PI。*
```
