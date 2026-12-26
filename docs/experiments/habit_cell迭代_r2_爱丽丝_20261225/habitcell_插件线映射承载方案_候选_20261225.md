# habit-cell 本体·插件线映射承载方案（候选态·队435·爱丽丝·2026-12-25）

> **状态＝方案件·候选·0 实施**：本窗插件仓 **0 新增模块 0 改依赖 0 提交 0 推**（本地分支 `win428_iter` 续用·HEAD `c27f087898fd8037febf5e54473786fd4a995e80`＝main·0 提交·工作树 clean）。采纳范围/生效/依赖策略钉定＝主控〔A.45〕·释义与翻案权 PI〔A.46/A.47〕·追认攒批。
> 令源（verbatim·0 释义）：PI 2026-12-25 08:22:25 帧第三句「队395后而新版论文前优先迭代魔改线，并映射于插件线，此外还须解决[zeroandcat/dsh-plugin-deposon] Run failed: ci - main。」
> 制度对位：A.38 映射本体落位（0 仅提示词注入·全线七线各线本体承载位）／A.27 守正（机制面 0 改）／A.28 阶段门控（改动→自测→双审/消融→收敛）／A.56 开源门（魔改＋配置补全＋双审＋各项测试）。

## (a) 魔改线本体承载位 → 插件仓目标路径逐项表（候选路径·未定）

| # | 魔改线本体件（源仓 repos/Deposon/habit-cell-deposon/ 或 r1/r2 新件） | 内容／依赖面 | 插件仓目标路径（候选） | 现状 | 备注 |
|---|---|---|---|---|---|
| 1 | `mvp152_helpers_r1.py`（IoKit／ScatterMetrics／GradStats） | torch＋标准库 | `mcp/cell_scatter.py`（或丁读＝顶层 0 torch·惰性） | 0 命中（队428 检索沿） | 散射度量族（js／kl／last_dist／batch_ce／pearson／总范数） |
| 2 | `mvp152_r2.py`（RunContext／GridArms／ContrastProbes／AuditStage＋JsonlWriter／FoldedHolder·候选态） | torch＋transformers（底座加载段）＋cell_alpha/es_cell | `harness/cell_runner.py`（训练/切换族＝会改权重·归 harness 而非 mcp） | 0 命中 | r2 须先过 A.28 双审门方可入 |
| 3 | `prestrc150/cell_alpha.py`（CellRegistry／CreditLedger append-only 面） | 标准库 | `mcp/cell_ledger.py` | 源码 0 命中 | 与 mcp 既有 JSONL 账面（thermo_core）同族但语义不同＝**0 合并**〔A.27〕 |
| 4 | `prestrc150/es_cell.py`（ES 五族判死线） | 标准库 | `gates/es_cell.py` | 0 命中 | 入 gates/ 即入 ci.yml `compileall`＋可加自测步 |
| 5 | `prestrc150/j_cell.py`（判读面骨架） | torch | 随 #2 或 0 单列 | 0 命中 | 判读归主控验收位〔A.45〕＝插件侧仅算术承载 |
| 6 | `mvpv1/PR_CELL_1_prereg_m152.json`（预注册件·指纹钉定 782b156a9e18446a） | — | `frozen/pr_cell_1_prereg_m152.json` | 0 命中 | frozen/ 既有盲面先例（g6f／p2p blind json）＝同形 |
| 7 | `prestrc150/pr_cell_runner.py`、`fix195/`、`readings/`、`pt/`、A.55 权重 | — | **0 映射** | — | 读数域与权重 0 入 npm 包（A.55 留列·非内部件上传归底座仓 A.33） |
| 8 | `pr_strc/strc_edit_*`（结构编辑件·K4 占位零形） | — | **0 映射** | — | 语义填充＝PI 释义〔A.47〕·未定前 0 入 |

## (b) torch 依赖策略——多读并注（**席侧 0 钉定 0 实施**·呈主控）

插件仓 Python 面现状（ls/grep 实读）：mcp／gates／scripts／tests 顶层导入全为标准库（mcp/thermo_core.py:35 自述「Python 3.7+ 标准库·0 网络·0 凭据」）＋执行器面 cryptography；**既有 torch 先例 2 件＝`harness/deepen_r33.py`、`harness/selftest_p3_driver.py`·形制＝函数内惰性 `import torch as _t`·顶层 0 torch·不在 ci.yml 任一步**。ci.yml＝ubuntu-latest＋python 3.11＋仅 `pip install cryptography`＋`compileall -q harness gates mocks scripts tests`。

| 读 | 形制 | 成本 | 风险 | 等价核径 | 席侧倾向（非钉定） |
|---|---|---|---|---|---|
| **甲＝插件仓直接新增 torch 依赖** | requirements/CI 步 `pip install torch`＋模块顶层 import | CI 每跑＋CPU wheel 下载（≈200 MB 级·分钟级）；本地开发需装 torch；mcp「纯标准库」自述须改写 | 破坏「E-off 面 0 第三方依赖」纪律面（mcp/mcp_server.py:29）与 3.7+ 兼容声明；npm 包体积不变（Python 不随包）但**依赖面实质扩张** | equiv_r2.py 口径直接复用（逐位 0 容差） | 仅在主控钉「插件仓＝habit-cell 运行器正式承载位」时成立 |
| **乙＝0 新重依赖·子进程调用底座仓件** | 插件侧薄封装经 env（如 `DEPOSON_CELL_RUNNER`）指向 habit-cell-deposon 包内 runner·`subprocess` 调用·JSONL 回读 | 跨仓配置与路径门（fail-loud 缺位即停）；两仓版本漂移需指纹钉定 | 两仓漂移＝读数口径分裂；CI 上无底座仓→只能跑「缺位 fail-loud」分支 | 跨仓指纹门（runner sha16 钉定·沿 F1/F3 形制）＋子进程 rc/产物对表 | **最省依赖面**·但「本体承载」弱化（A.38 本体落位＝算术不在插件仓内） |
| **丁（席侧自择候选·补列）＝惰性 import 沿既有先例** | 散射度量/账面/判死线模块顶层 0 torch·仅函数内惰性 import（沿 harness/deepen_r33.py:290 形制）·CI 不装 torch＝只跑标准库面自测 | 0 新 CI 安装；torch 面测试须「有 torch 才跑」标记 | 惰性面无 CI 覆盖＝回归靠本地等价核；与甲的差别仅是「何时装」而非「是否依赖」 | equiv_r2.py 本地逐位＋CI 标准库面 | 与甲/乙可叠用＝**默认不破坏现有 CI·torch 面测试留本地/有卡机** |
| 丙（补列·0 推荐）＝纯 numpy 复算 | numpy 重写 js/kl/pearson | 需定容差口径（在册 0 容差·浮点次序变） | 改读数口径＝触预注册面 | 需新口径·非逐位 | 0 推荐 |

**两读并注结论＝0 钉定**：甲＝依赖面扩张换「本体全落位」；乙＝依赖面 0 扩张换「本体留底座仓」；丁＝折中（惰性·沿先例）可与之叠用。择断归主控〔A.45〕·如涉「映射于插件线」释义（PI 直令第三句）的两义位→终裁单专列呈 PI〔A.1/A.47〕。

## (c) A.38「0 仅提示词注入」对位句

映射本体落位＝habit-cell 的**算术与账面**（表 #1–#6）须在插件仓内有可执行模块＋自测＋CI 步承载，方计「本体承载位」；`plugin/index.js` 提示词/工具描述句、`initialize.instructions` 注入文本（含 mcp/phantom_limb.*.txt 协议文本）＝**表达面·不计映射**。现状＝源码 0 命中（队428 检索沿·本窗未重检＝沿采认）＝映射位 0·本件出方案＝前置达·实施未达（如实列）。

## (d) 实施前置清单（主控钉读后·另窗·A.28）

1. **测试套**：habit-cell-deposon 包＝无 pytest/tests 套件（r1 以包 MANIFEST -c 代位）→入插件仓前须补 CPU tiny 自测（`tests/test_cell_equiv.py`·口径＝equiv_r2：逐位 0 容差＋stub 全链·seed 钉定）并接 `npm run quickcheck`／ci.yml 步。
2. **CI 影响**：①新目录/文件须入 ci.yml `compileall` 清单与 package.json `files`；②甲读需加 `pip install torch`（时限/缓存）·丁/乙读 0 新安装；③mcp/thermo_core.py:35、mcp/mcp_server.py:29 的「标准库/0 第三方」自述须同步改写（append-only [修正]）·否则文档与依赖不符；④`tests/test_update_path.mjs` rc=1 在册基线同败（队426/428）＝非本件引入·维持留列。
3. **A.28 双审门位**：改动（本件 r2＋映射实施）→CPU 自测（本窗已达）→**双审/消融＝候选收敛后另窗**（主控编排·非同族核验〔A.48〕·kimi 腿/dsh 供裁）→收敛判定后方可采认入分支→A.56 开源门（配置补全＋双审＋各项测试）→发版/publish 席侧自择〔A.33〕。
4. **版本/命名**：0 version bump·0 publish·0 tag；命名承缀沿 habit-herald-deposon 演形自择授权（追认攒批·PI 一行可翻）。
5. **权重/读数**：A.55 权重与 experiments 读数 0 入 npm 包·非内部件上传归底座仓〔A.33〕。
