# 爱丽丝_插件仓habit改名diff留痕_20261213

- **席名**：爱丽丝（算法架构师·凭据帧接入/三仓资产恢复/机器运维/工程收口/插件升级）
- **窗名**：插件仓+插件包改名行使窗（PI 1213 10:39:06 全线升级habit改名令兑付直编第二窗·候补窗直编制沿）
- **令源**：帧存 handover/PI_帧存_20261213_1039_全线升级habit改名令.md（sha16 `871ff5edf1285aca`〔实算〕/10 行·verbatim：「全线升级，涉memory者均改名habit，含插件仓、插件包、计划书、readme、handoff等」）
- **底本**：盘点清单 handover/阿兰_memory涉点全量盘点清单_20261213.md（sha16 `0c294973988ee2c6`〔实算〕·§二 RP_DSH 域＋§五 建议处置「改」行）
- **行使时点**：2026-12-13 16:30–17:1x（本窗以行使时点自扫为准·0 沿用清单时点数〔清单 §六 要求〕）
- **基线**：分支 `alice/phantom-dualbind-20261212`·commit `96a7a4b212a9099207e92b787ce39bd79a484818`·工作区 clean（改前 git status 实核）
- **行使性质**：PI 直令插队权①〔A18〕·PI 直令改名域覆盖式行使注〔append-only 纪律之 PI 明令例外〕·本地仓面纯案头（0 开机 0 GPU 0 SSH 0 凭据 0 push 0 npm publish 0 tag＝PI 亲裁残余域〔A.4〕）
- **行使时点自扫口径**：rg -i 'memory|memories|memoriz' → EN 137 行/25 件；rg '记忆' → ZH 60 行/16 件；文件/目录名级命中 0 件（无文件/目录改名需求·与清单 RP_DSH EN 136/ZH 60 比对差 EN +1＝时点面动态·如实注）

## §一 逐件改前改后指纹（sha16〔实算〕·31 件·211 insertions/186 deletions）

| # | 文件 | 改前 sha16 | 改后 sha16 | +/− 行 | 变更面 |
|---|---|---|---|---|---|
| 1 | mcp/mcp_server.py | `4e19d0876506951e` | `021731f29adf721a` | 12/12 | 工具名 TOOL_WRITE/TOOL_READ 常量→deposon_habit_write/read·中文工具 description 记忆→习惯·活水记忆文案→活水习惯·注释记忆→习惯 |
| 2 | mcp/selftest_mcp.py | `d87c8a3a5e5438cd` | `cf629c1a4ea0b53b` | 31/31 | 全部工具名调用/断言联动·注释 memory harness→habit harness·信念块断言「活水习惯层」同步 |
| 3 | mcp/thermo_core.py | `f47d4ab7700c4533` | `c6cca72307528988` | 9/9 | 头注/诊断注记忆→习惯·**幻肢回射文案「该记忆已散失」→「该习惯已散失」（用户可见面）**·footer「活水习惯」·幻肢感一行 |
| 4 | mcp/thermo_demo.py | `4afb5af36a234f9e` | `e4a3c688ec302b75` | 4/4 | 工具名调用·头注 preview.9 记忆面→习惯面·BASELINE_REV 注释 |
| 5 | mcp/ledger_crosscheck.py | `de7aa816fc7ee086` | `c0124946d6f7c1b3` | 1/1 | 工具名调用 |
| 6 | mcp/phantom_limb.py | `25a69cf326095650` | `c1c666d288b97efc` | 4/4 | 头注/红线注记忆→习惯（活水记忆层→活水习惯层·0 记忆数据→0 习惯数据） |
| 7 | mcp/phantom_limb.zh.txt | `cc7a03311b808616` | `91c1748e4bca1f4b` | 6/6 | 信念块文本全链：活水记忆层→活水习惯层·工具名·「记忆是活水不是死库」→「习惯是活水不是死库」·末行断言联动行 |
| 8 | mcp/phantom_limb.en.txt | `0ff8818894c8837f` | `8625f2497c854769` | 6/6 | living-water memory→living-water habit·external memory organ→external habit organ·Memory is living water→Habit is living water·dissipated memory→dissipated habit·末行 condenses and dissipates memory→habit |
| 9 | mcp/selftest_organ_v3.py | `7ecf9a1135b0cac0` | `ddb9ceefdc9c37f7` | 5/5 | 幻肢文案断言「该习惯已散失」联动·zh/en 末行断言联动·催眠红线注 |
| 10 | mcp/irreversible_executor.py | `d2189f2c4f1e585e` | `aab2108a63701cf8` | 1/1 | 注释 record_key＝记忆地址→习惯地址 |
| 11 | mcp/README.md | `96cdd1d15f6caca7` | `8166014ae17e90aa` | 6/6 | memory harness/container→habit·zero memory data→zero habit data·工具名表格两行 |
| 12 | plugin/index.js | `b5004da1bdc6bb25` | `706dc5f7c15357f1` | 14/14 | THERMO_TOOLS name 镜像＋usage 文本·中文 description 记忆→习惯·0 memory data 注·cryptography 警告文案「habit 工具调用」 |
| 13 | plugin/update.mjs | `b77728777975d4c0` | `24aad49d37e559c3` | 1/1 | 注释 destroy live memory→destroy live habit |
| 14 | scripts/quickcheck.mjs | `1bfbe66e2cd09f4d` | `6db30c8158d82ee8` | 1/1 | 段名 memory harness MCP self-test→habit harness |
| 15 | tests/test_plugin_load.mjs | `e05998a0232fdbff` | `d000b761e8398404` | 14/14 | 工具名期望/调用全链·0 memory data 断言·幻肢文案断言·「活水习惯层」断言联动 |
| 16 | package.json | `2e7b73cc5deee679` | `3fffebd4edfb6982` | 2/2 | description memory-probe/living-water memory ledger→habit ×2·keywords "memory"→"habit"·**version 0.1.0-preview.16 维持 0 bump（实核 diff 0 触 version 行）** |
| 17 | README.md | `c4c354e371a280b1` | `736857d35a214bcf` | 10/10 | memory and selection behavior→habit·memory harness/ledger/organ→habit·工具名引用·zero memory data·BIBTEX title memory-probe→habit-probe |
| 18 | README.zh.md | `9588bb2ed739f6c4` | `2313dce42143a8f3` | 5/5 | 记忆 harness 本体→习惯·deposon-memory 不及预期→deposon-habit·散失的记忆→散失的习惯·记忆器官→习惯器官·工具名·0 记忆数据→0 习惯数据 |
| 19 | HANDOFF.md | `a5b873174be5b1ee` | `4f0c9a8b8b301cdf` | 2/2 | memory-tree v2 candidate→habit-tree（令源点名 handoff 面） |
| 20 | BENCHMARK.md | `6b88db66e24bf3e2` | `ec4e76955ef50764` | 2/2 | memory-probe behavior→habit-probe·臂名 M (memory plugin on)→M (habit plugin on)·**历史实测数值 0 触** |
| 21 | cordis.patch.yml | `49cd2e20d43fdc02` | `8339636671f9e96a` | 2/2 | living-water memory→habit·0 memory data→0 habit data |
| 22 | docs/thermo-generation.md | `a3871b2ccd9071ed` | `49a763f8a459bad5` | 8/8 | 中文摘要记忆面→习惯面·memory ledger/face→habit ×5·"this memory has dissipated"→"this habit has dissipated"·memories→habits ×2 |
| 23 | harness/README.md | `3fd21d6181eac92b` | `be900e2eaf2250de` | 1/1 | core formalization of the memory harness→habit harness |
| 24 | harness/CondensateLedger.lean | `b8cd63a1c120ddde` | `5d7451759fadbd99` | 1/1 | T2 定理注释 append-only ⟹ memory only grows→habit only grows（Lean 代码标识符 0 触·纯注释） |
| 25 | harness/IrreversibleDeposon.lean | `0decb3a4059fd9e4` | `ea70abd9f629501c` | 2/2 | 注释 记忆地址→习惯地址 ×2（Lean 代码标识符 0 触） |
| 26 | harness/NingziContainer.lean | `2382634edd3f1c6f` | `7db832f30145a4bd` | 1/1 | 注释 0 触记忆状态→0 触习惯状态（代码标识符 0 触） |
| 27 | harness/thermo_live_round.py | `e4bd79583ce89c9d` | `cde9f225f8204f78` | 11/11 | 工具名调用 ×6·ACT1/ACT3/ACT4 实验提示词「活水记忆/记忆工具」→「活水习惯/习惯工具」·幻肢判据注释 |
| 28 | harness/deepen_r33.py | `335082d86437e8b8` | `d4cf4820417de39e` | 15/15 | CLI --memory-backend→--habit-backend（argparse/校验/臂注 ×2）·schema 键 memory_backend→habit_backend（dest/config 节/读数包 pkg 键 ×3）·Memory store protocol→Habit store protocol（执行器提示词协议文本）·中文注释记忆批→习惯批 ×4·**torch API 三处豁免 0 触（§三）** |
| 29 | harness/selftest_p3_driver.py | `01a11e290d74db79` | `ecfb6bc3bfa3f126` | 2/2 | cfg['habit_backend'] 读侧联动（读 deepen_r33 自产 deepen_config_sample_A.json·仓内闭环）·--habit-backend 传参 |
| 30 | .github/workflows/ci.yml | `e896fbc83b1a6b77` | `a2385777e3c02086` | 7/7 | step 名 Memory harness→Habit harness·注释 preview.9 memory face→habit face·内联 python 工具名调用 ×5 |
| 31 | CHANGELOG.md | `87be318851d5451e` | `44fb550b3c1005ad` | 25/0 | **纯增行 0 回改**：preview.16 candidate 段增行注 PI 1213 10:39:06 改名令全貌＋豁免位如实列（:31 既有历史行「0 memory data」verbatim 0 触） |

## §二 改名映射总表（词面→词面）

| 域 | 改前 | 改后 | 面 |
|---|---|---|---|
| 工具名/API 面 | `deposon_memory_write` / `deposon_memory_read` | `deposon_habit_write` / `deposon_habit_read` | mcp_server 常量·THERMO_TOOLS 镜像·全调用/断言/文档/CI 内联 |
| CLI 参数 | `--memory-backend` | `--habit-backend` | deepen_r33 argparse＋p3_driver 传参 |
| schema 键 | `memory_backend` | `habit_backend` | deepen_r33 dest/config 节/读数包 pkg 键＋p3_driver 读侧（仓内 emit→read 闭环同改） |
| 协议字符串 | `Memory store protocol` | `Habit store protocol` | deepen_r33 MEM_HDR 执行器提示词 |
| 英文业务词 | memory harness/organ/ledger/face/layer/probe·memories·memory-tree·memory plugin | habit 对应 | README×2/mcp README/harness README/docs/HANDOFF/BENCHMARK/cordis.patch.yml/ci.yml/plugin 注释 |
| 中文业务词 | 记忆（活水记忆/记忆批/记忆地址/记忆面/记忆工具/0 记忆数据 等） | 习惯（对应） | mcp/plugin/harness/tests 注释与用户可见文案（幻肢行/footer/信念块） |
| 元数据 | description×2＋keyword `"memory"` | habit 对应 | package.json |

## §三 豁免位（0 触·如实列候 PI·改名域界/释义权 PI）

1. **torch 第三方 API（deepen_r33.py 4 行）**：`torch.OutOfMemoryError`（:706）／`torch.cuda.reset_peak_memory_stats()`（:1331）／`torch.cuda.max_memory_allocated()`（:1406、:1550）——库 API 面·改名即代码崩·机械豁免·候 PI 知悉。
2. **CHANGELOG 历史段**：preview.15 及更早段＋preview.16 段既有行（含 :31 "0 memory data"）verbatim 0 回改（append-only·历史 release 记录如实性）·本窗仅增行（任务书②口径）。
3. **mem 缩写标识符**（deepen_r33.py：MEM_HDR/MEM_SEED/MEM_BATCH/MEM_KLEN/MEM_VLEN/MEM_DOMAIN/LAMBDA_MEM/rng_mem/gen_mem_episode/mem 流 等）：字面不含全拼 memory·不在 PI 令词面（memory）机械域·**扩否候 PI**（若 PI 意图含缩写扩面→另窗补改）。
4. **仓外读数包旧键并存期**：deepen_r33 读数包 schema 键已改 `habit_backend`·仓外既有读数包（experiments/ 363 件等·历史实证档 verbatim 留）持旧键 `memory_backend`——跨臂对表/validator 面（仓外鲍勃工程包 criteria_v3_reading_validator·本窗 0 触仓外）需键名映射注·**候编排/候 PI**。
5. **在航实验敏感位如实注**：deepen_r33＝strata35B 魔改实验驱动器·本轮改其 CLI 参数名/schema 键/执行器提示词协议词面（Memory store protocol→Habit store protocol）——后续轮次以新词面行使·与既有轮次刺激文本存在词面差（键值语义 0 变·MEM WRITE 键词 0 变）·**实验语义敏感面候 PI 追认/翻案**。
6. **语义微移位如实注**：中文「妖的记忆」（thermo_core 注释·麦克斯韦妖物理隐喻）→「妖的习惯」·「记忆是活水」→「习惯是活水」等隐喻位随全线机械改·语义通顺度候 PI 翻案（PI 直令全线·执行席无释义定谳权·如实注）。

## §四 联动断言链（改后全链同步·selftest 过关实证）

| 文本面 | 联动断言位 |
|---|---|
| phantom_limb.zh.txt 「活水习惯层」 | selftest_mcp.py:285＋tests/test_plugin_load.mjs:150 |
| phantom_limb.zh.txt 末行「该层只负责习惯的凝华与散失，不替你判断。」 | selftest_organ_v3.py:483 |
| phantom_limb.en.txt 末行 "…condenses and dissipates habit…" | selftest_organ_v3.py:485 |
| thermo_core.py 幻肢行「该习惯已散失·不可复原」 | selftest_organ_v3.py:399/435 |
| 工具名 deposon_habit_write/read | mcp_server TOOL_* ↔ THERMO_TOOLS 镜像 ↔ schema parity 断言 ↔ 全调用面 |

## §五 本地验证 rc（如实报·全绿）

| 验证 | 命令口径 | rc | 结果 |
|---|---|---|---|
| selftest_organ_v3 | `python3 mcp/selftest_organ_v3.py` | **0** | ORGAN-V3.1.1-SELFTEST-PASS · 87/87 断言 |
| selftest_mcp | `DEPOSON_EXECUTOR=0 python3 mcp/selftest_mcp.py` | **0** | SELFTEST-PASS · 30/30 断言 · 0 网络 |
| plugin load smoke | `DEPOSON_EXECUTOR=0 node tests/test_plugin_load.mjs` | **0** | all checks passed（含账本真往返 write→read→audit→settle→幻肢） |
| py_compile（11 py） | `python3 -m py_compile …` | 0 | 全过 |
| node --check（4 js/mjs） | `node --check …` | 0 | 全过 |
| deepen_r33 CLI 面 | `python3 harness/deepen_r33.py --help` | 0 | --habit-backend 挂载·dest/校验一致·ARM_CFG 值面 0 触 |
| 残留自检 | rg EN/ZH/旧工具名 | — | EN 残留恰＝torch 4 行＋CHANGELOG 1 历史行；ZH 残留 0；deposon_memory 残留 0 |

## §六 全量 diff

- 本件为逐件指纹＋变更面摘要层·**全量 diff 原文（1350 行 unified patch）存私区证据档**：agents/6af675ea2ac8b49dca4b0351/win_habitrename_20261213/full_diff.patch（含 sha_before.txt/sha_after.txt/三验证 stdout）。
- git 落痕：增量 commit 于 alice 分支（本件成稿时点 commit hash 见回执·0 push 0 tag）。

（完·本件 sha16 见回执 handover/回执_爱丽丝_插件仓habit改名窗_20261213.md）
