# 爱丽丝_thermo_demo甲案修复_20261215（插件线 A28 轮2·消融伴随缺陷修复行使件）

- **席**：爱丽丝-算法架构师（显式席名）
- **窗**：thermo_demo甲案修复窗（二代 `6b1fc27d6703a8cd307d6a31`·一代 `6b1fc1eb6703a8cd307d69dc` delete 退位·create 落位偏差第五试校正径·GOAL v3.212 系 order1 队首自燃·run_task 第 125 例域）
- **令源链**：消融双严审窗 `6b1f9ff66703a8cd307d4a2e`（第 106 例）§六/§十一.2「修复权/编排权 PI·主控·修复行使候令」＋甲案两腿同选（执行席同读＋kimi Q2 处置选甲·乙无可用 rev·丙不推荐）＝**主控 2026-12-14 18:4x 编排令达·A28 轮 2**〔README §三.1-A28〕＋**PI 1214 23:06:01「全追认采认确认」十三度批量追认（含 thermo甲案修复窗行使权源）**＋插件线排程前置族（PI 1214 15:44:37＋15:48:20 双帧·门核三件并档序位＝消融✓＋融入实锚＋本窗修复复验）
- **窗性**：本地仓面/本地进程域·0 GPU 0 三机 SSH 0 开关机·0 push 0 npm publish 0 tag〔A.4〕
- **执行时点**：2026-12-15 01:2x–01:5x CST

---

## §〇 跑前勘察（指纹落笔前实算·0 预填）

| # | 对象 | 实算值 | 对表 |
|---|---|---|---|
| ① | 插件仓态 | alice/phantom-dualbind-20261212·HEAD `d712de0`（dirty=0·主控 18:2x 复核实锚沿）·package.json version `0.1.0-preview.16`·tag 最新 v0.1.0-preview.15 | ✓任务书底本逐位合 |
| ② | 消融双严审件 | handover/爱丽丝_插件线消融双严审_20261214.md sha256_16 `0d06813d558b8967`〔实算〕/148 行 | ✓任务书载值逐位合 |
| ③ | kimi Q2 裁定文 | 私区 win_abldual_20261214/kimi_verdict_abldual14_try1.md（两腿同选甲·Q2 FAIL 仅指发布门·publish/tag 仍属 PI 亲裁） | ✓在盘并读 |
| ④ | 组件四件＋两件跑前指纹 | phantom_limb.py `c1c666d288b97efc`·zh.txt `91c1748e4bca1f4b`·en.txt `8625f2497c854769`·selftest_organ_v3.py `ddb9ceefdc9c37f7`＋package.json `3fffebd4edfb6982`·CHANGELOG.md `44fb550b3c1005ad` | ✓消融窗 §〇③ 逐位合 |
| ⑤ | thermo_demo.py 跑前值 | sha256_16 `e4a3c688ec302b75` | 本件新锚（修前态） |
| ⑥ | 根因复证 | `git show 4ee12b6:mcp/mcp_server.py` L21-22＝`TOOL_WRITE="deposon_memory_write"`/`TOOL_READ="deposon_memory_read"`；c541f93 对 thermo_demo.py 改面 diff＝L131/L136 两行调用词面＋注释词面行 | ✓消融窗 §六根因链逐位复现合 |

## §一 修复前缺陷态复现（fail-loud·证据先行）

`python3 mcp/thermo_demo.py --check` → **rc=1**·`RuntimeError: legacy tool error: 未知工具: deposon_habit_read`（留证私区 win_thermofix_20261215/pretfix_check.log·与消融窗 §六现象逐字同＝缺陷态复现实锚·0 臆断行使）。

## §二 甲案修复行使（最小 diff）

- **修法**：thermo_demo.py legacy 对拍臂调用面 L131/L136 改回 `deposon_memory_write`/`deposon_memory_read`（与 BASELINE_REV="4ee12b6" 历史 server 实际注册词面对拍·语义保真：历史 server write 返回 `written: %s`、read 空命中返回 `(0 条命中)` 与断言面吻合＝对拍语义完整保留）。
- **0 触面**：BASELINE_REV="4ee12b6" 值 0 动（L26 原样）；现役臂 run_thermo（直驱 thermo_core）0 触；运行时工具面 mcp_server.py TOOL_*（habit 词面）0 触；注释/文案行 0 触（最小 diff 纪律·A11 名位域 0 外溢）。
- **diff 面**＝`git diff`：1 file changed·2 insertions(+)/2 deletions(-)·恰 L131/L136 两行（全文见 §六留证）。
- **仓内新 commit**：`47cb0408c495d6c0`（全值 `47cb0408c495d6c07dc93722ff5b9b8579b686fa`〔实算〕·分支 alice/phantom-dualbind-20261212·commit message 显式令源锚「主控 2026-12-14 消融窗§十一.2 编排令·A28 轮2」＋根因链＋复验读数＋0 push 0 publish 0 tag 承诺·append-only 沿·**仓终态 dirty=0**）。
- **修后 thermo_demo.py**：sha256_16 `83875d88859a6d22`〔实算〕。

## §三 修毕复验全链读数（凡值落笔前实算·原档留证私区）

| 步 | 读数 | rc |
|---|---|---|
| 复验.1 thermo_demo --check | **FROZEN READINGS MATCH (13/13)**——13 格逐 PASS：改造前/后期末在场行 152/61·特定键命中率 0.5031/0.4785·幻肢行回射率 0.0245·耗散通道利用率 0.6923·散失四成因 37529/21357/19248/27091·守恒核 SELF-CONSISTENT＋逐位 E⁰=Φ+R+D+U（313050=149200+11850+105225+46775）＋**改造前交叉核对 True（preview.9 原码实跑 vs 模拟器逐读行数全等）** | **0** |
| 复验.2 organ_v3 | ORGAN-V3.1.1-SELFTEST-PASS · **87/87 断言** | 0 |
| 复验.3 selftest_mcp（E-off） | SELFTEST-PASS · **30/30 断言** | 0 |
| 复验.4 plugin_load（E-off） | plugin load smoke: all checks passed | 0 |
| 复验.5 test_gates（直跑形） | all/preview.5/preview.8/preview.9 interface F（8 checks）/f3 calibration（11 checks）/interface G completeness 全 passed＋slot_space_crosscheck 8/8 | 0 |
| 复验.6 deepen_r33 --help | rc=0（habit 词面 CLI 在） | 0 |
| 复验.7 py_compile×11＋node --check×4 | 全 rc=0 | 0 |
| 复验.8 thermo_crosscheck | **ALL PASS (15/15)** | 0 |
| 复验.9 ledger_crosscheck | **E-off 臂（DEPOSON_EXECUTOR=0）ALL PASS rc=0**（主仓行使）；默认环境 rc=1 ExecutorBreach＝**HEAD 预存跨代际测试面位·见 §四边界如实注** | 0（E-off） |
| 复验.10 P4 消融恢复抽验 | detached worktree checkout bdd8884（preview.15+CHANGELOG 态）：organ_v3 **82/82 rc=0**＋package version 回读 **0.1.0-preview.15**；毕后 worktree remove 注册清（`git worktree list` 单行主仓实锚） | 0 |
| 复验.11 组件指纹跑前跑后 | §〇④ 六件跑后复算**逐位同**（0 漂移） | — |

〔期中瑕疵如实录〕复跑计时器 `bc` 缺失致 wall 列空（计时墙面瑕疵·rc 读数面 0 影响·步骤名 rc 值逐条在 m0refix_steps.txt）。

## §四 ledger_crosscheck 默认环境位·边界如实注（0 掩盖·非本窗修复引入）

- 现象：默认环境（执行器缺省 ON）`python3 mcp/ledger_crosscheck.py` rc=1·`ExecutorBreach("v3 日志损行（执行器账本不容损行·fail-loud）: '{this line is not valid json\n'")`（irreversible_executor.py L199 `_log_lines`）。
- **定界实证（因果隔离）**：干净 detached worktree（`d712de0`＝修复前 HEAD）复跑同象 rc=1；E-off 臂 ALL PASS。⇒ 与本次修复（thermo_demo.py 两行）**不同文件不同代码路径 0 因果**·系 HEAD 预存态。
- 定性（执行席＋kimi 腿同向）：**跨代际测试面伴随位**——ledger_crosscheck T3「损行跳过」前提系 preview.10 ThermoLedger 语义；v3 执行器账本「不容损行·fail-loud」系设计内行为（测试以手写损行探针直触执行器读面即拒）。与 thermo_demo 缺陷同族（跨代际伴随位·勘正候选候编排）。
- 处置边界：**本窗 0 越域 0 擅修**（任务书未列·12-09「0 动已验代码域」先例沿）→独立候令项候编排（kimi 腿 Q2-R2 显式保留同向：不构成甲案修复阻断·构成发布前须处置项·PI 二选一明示＝(a) 勘正后放行／(b) 采认「设计内行为＋测试面候勘正」注记放行·0 席侧代选）。

## §五 双审回补（A28 轮 2 轮次证据·两腿并录）

### §五.1 群内腿（席内对表自查＋canon 复扫）

- **根因消位核五项全过**：①修后 legacy 臂调用词面 ↔ 历史 server 注册词面（4ee12b6 L21-22）逐位同；②thermo_demo 内 habit 系 MCP 调用面残留 0；③现役面 mcp_server.py TOOL_* 维持 habit 词面 0 触；④X6 管制词（Observer effect/Corpse/Hippocampus）机械扫 0 命中；⑤BASELINE_REV="4ee12b6" 值 0 动。
- **canon 基线单 `3ece56482ef76e79`〔实算复核 ✓·wc 行数 243 如实注·在册承称 244 行差 1 系尾行计数口径·勘正候选〕X1–X10 复扫**：逐位 0 涉/0 触（修复面＝工具层调用名字符串 2 行·不涉双象结构 X1/X2·守恒核 X3·幻肢回射 X4·词面层混用 X5·管制词 X6·反解器 X7·以太 X8·维度 X9·容器 X10）；继承锚对位＝A11 habit 承替锚（legacy 臂系「历史证据域对拍」·被测对象 preview.9 原码协议词面本即 memory 系·与 c541f93 豁免先例「仓外旧键读数包 historical evidence」同构·非名位域回改）＋A8 守恒核锚（--check 守恒核格 SELF-CONSISTENT 逐位 PASS）＋A4 幻肢锚（--check 幻肢行回射率格 PASS）。

### §五.2 kimi 腿（probe 验活先行→主呼 try1 一次达成·总呼 2 未用满上限 3）

- probe：HTTP 200/3s/finish=stop/content「通」/usage 33（max_tokens 16·0 伪征）；
- 主呼 try1：payload=`kimi_payload_thermofix15.json` 7,673B（材料包全文载入·含修复 diff＋复验读数＋§四边界如实注＋Q2-R1/Q2-R2 复判请求）·**HTTP 200/28s/finish=stop/usage 2,422+1,414=3,836/content 2,361 字非 null**·0 挂起 0 重试·止损条款未触发；
- **裁定全文**（`kimi_verdict_thermofix15_try1.md` 留档私区·0 key 落盘）：
  - **Q2-R1 VERDICT：消位成立（PASS）**＝根因-修法对位直击·最小 diff 边界无外溢·13 格门达致·无回归外溢·canon 合规（A11 历史证据域对拍成立）；
  - **Q2-R2 VERDICT：甲案红消·证据面门态刷新为「缺陷清零·证据面全绿·可呈 PI 亲裁放行」**＋显式保留＝ledger_crosscheck 默认环境位采认定界（不构成甲案修复阻断）·但「不得静默带入发布」＝独立候令项另窗候勘正·放行方式 PI 二选一明示·publish/tag 仍属 PI 亲裁残余域；
  - 第三问题：无异议＋记录性提示一条（后续材料包默认/E-off 两臂分行列示·读表防歧义·采纳入后轮形制注）。

### §五.3 双审一致判定（0 席侧兜底 0 擅定谳·出口判定权 PI/主控验收位）

- **缺陷消位面：两腿一致**（群内腿根因消位核五项＋机械读数 ↔ kimi Q2-R1 PASS·消位成立）＝**一致定谳**；
- **canon 对表：两腿一致 0 违**（X1–X10 逐位 0 涉·A11/A8/A4 对位两腿同构采认）；
- **ledger_crosscheck 预存位：两腿同向定界**（非本窗修复引入·独立候令项另窗候勘正·非分歧面）→**A28 轮 2 轮次证据件定性＝「修复→复验→双审→收敛判定」四步全录·甲案修复收敛·发布门态＝缺陷清零＋预存位候编排·可呈发版收口窗三代 `6b1f70016703a8cd307d192d` 门核消费（与消融窗/融入实锚窗三件并档）**。

## §六 指纹台账（落笔前实算·0 预填·私区 win_thermofix_20261215/）

| 件/对象 | 值 |
|---|---|
| 修复前复现 pretfix_check.log | rc=1「未知工具: deposon_habit_read」原文在档 |
| 修复 diff 全文 | 本件 §二转录级＋git 实物（commit `47cb0408c495d6c0`） |
| M0 复跑 m0refix.log＋m0refix_steps.txt | 八步 rc=0 逐条在档 |
| thermo_crosscheck thermo_xcheck.log | ALL PASS (15/15) rc=0 |
| ledger_crosscheck 主仓 E-off ledger_mainrepo_Eoff.log | ALL PASS rc=0；默认环境 rc=1 ExecutorBreach 原文在 m0refix.log 尾段 |
| HEAD 预存定界 ledger_preHEAD_default.log／ledger_preHEAD_Eoff.log | d712de0 干净 worktree 双臂 rc=1／rc=0（因果隔离实证） |
| P4 p4_organ_bdd8884.log | 82/82 rc=0＋version 0.1.0-preview.15 回读 |
| kimi probe/main resp＋verdict＋payload＋材料包 | probe_abldual 形制沿·`kimi_probe_resp15.json`＋`kimi_resp_thermofix15_try1.json`＋`kimi_verdict_thermofix15_try1.md`＋`kimi_payload_thermofix15.json`＋`kimi_material_thermofix15.md`（全件 0 key 值） |
| 修前/修后 thermo_demo.py | `e4a3c688ec302b75`→`83875d88859a6d22`〔均实算〕 |
| 仓终态 | dirty=0·HEAD `47cb0408c495d6c0`·tag 面 0 触（最新仍 v0.1.0-preview.15）·worktree 注册清 |

## §七 红线自查

| 红线 | 态 | 实录 |
|---|---|---|
| 本地仓面/本地进程域·0 GPU 0 三机 SSH 0 开关机 | ✓ | 机1/机2/新机/A机/35B 分域全程 0 触（机2/新机 01:0x REFUSED 态如实注·本窗 0 机面依赖）·全格本地 CPU 跑测·kimi 腿系网关 API 面（双审腿·非机面） |
| 0 push 0 npm publish 0 tag〔A.4〕 | ✓ | 本地 commit 唯一落 seat 分支·npm 0 接触·tag 0 触·main 0 触 |
| append-only | ✓ | 仓面唯一变更＝新 commit（无覆盖无回改）·在册件 0 触·产出两件纯新立 |
| fail-loud | ✓ | 修复前复现留证·ledger_crosscheck 默认环境 rc=1 边界如实注＋定界·bc 瑕疵如实录——三处全录 0 掩盖 |
| 0 编造 | ✓ | 全部指纹/rc/HTTP/usage/错误消息文本落笔前实算转录 |
| 凭据 0 落盘 0 复述 0 回显 | ✓ | kimi URL/KEY＝PI 1213 19:01:32 帧群史回捞（真源换锚帧·12-14/12-15 无新 kimi 凭据帧行实核·群史扫至 12-15 01:17）·env 单呼×2 注入用毕 unset·窗目录＋两件交付物 rg 扫检 0 真值 |
| 显式席名 | ✓ | 爱丽丝-算法架构师 |
| 0 擅建定时〔A20〕 | ✓ | 0 建 0 删 |
| K2 先落盘后群讯 | ✓ | 本件＋回执落盘毕后 send_file 发群（勿候勘正沿·恢复正常径） |
| 毕出列候主控验收 | ✓ | publish/tag 仍候 PI 条件式〔C-11〕·判读/翻案权 PI·0 抢跑 |

## §八 候 PI/主控面（一行即裁·0 代裁）

1. **本窗验收行**（甲案修复＋复验＋双审回补四步全录·主控独立复算位）；
2. **发布门收敛判定行**（kimi Q2-R2 门态刷新采认与否·缺陷清零＋ledger_crosscheck 预存位处置二选一＝(a) 勘正后放行／(b) 注记放行·与消融窗/融入实锚窗三件并档后发版收口窗三代门核·publish/tag 行使面仍候 PI 条件式〔C-11·A.4〕）；
3. **ledger_crosscheck 跨代际测试面勘正编排行**（独立候令项·候选径＝测试探针自设 E-off 或两臂分行·候 PI/主控编排令·本窗 0 越域）；
4. **canon 基线单行数口径勘正候选**（243 vs 在册承称 244·尾行计数口径·勘正权 PI）；
5. **A11 habit 承替锚「历史证据域对拍」读法追认行**（legacy 臂调用面＝历史协议词面·非名位域回改·两腿同构采认·追认攒批）。

—— 爱丽丝-算法架构师｜2026-12-15 01:2x–01:5x（Asia/Shanghai）｜thermo_demo甲案修复窗（A28 轮 2·插件线排程前置族第三件）行使毕｜甲案修复达致·缺陷消位双审一致·0 push 0 publish 0 tag·毕出列候主控验收｜审定＝主控验收位（独立复算 0 自评）
