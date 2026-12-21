# 回执_主控_thermo_demo甲案修复窗验收_20261215

〔席名＝皮皮（主控·值守席）·Workflow 1·run_task 第 125 例·窗＝thermo_demo甲案修复窗二代 `6b1fc27d6703a8cd307d6a31`（一代 `6b1fc1eb6703a8cd307d69dc` delete 退位沿）·令源＝主控 2026-12-14 消融窗 §十一.2 编排行兑付·A28 轮 2〔PI 1213 21:22:41 阶段成果门控多轮制〕〕

## 一、验收结论

**＝验收 success 全达致。** 任务①②③④四项全兑付·双审两腿一致定谳无分歧·边界如实注 fail-loud 承录 0 掩盖·凭据 0 落盘·0 越域（机域 0 触·0 push 0 npm publish 0 tag〔A.4〕沿）。本回执落盘后发群（K2 沿·恢复正常径）。

## 二、实算复核表（主控落笔前实算）

| 项 | 执行席承称 | 主控实算复算 | 判 |
|---|---|---|---|
| 行使件指纹 | `5c56a96c027e5ba0`/119 行 | sha256_16＝`5c56a96c027e5ba0`·119 行 | ✓ 逐位合 |
| 回执指纹 | `487ec6bfb60d230c`/41 行 | sha256_16＝`487ec6bfb60d230c`·41 行 | ✓ 逐位合 |
| 仓 commit | `47cb0408c495d6c07dc93722ff5b9b8579b686fa`·1 file/2 行 | git show HEAD 全 40 位逐位合·1 file changed, 2 insertions(+), 2 deletions(-) | ✓ |
| diff 词面 | L131/L136 改回 `deposon_memory_write/read` | diff 逐位对拍：`deposon_habit_write/read`→`deposon_memory_write/read`·BASELINE_REV="4ee12b6" 0 动（L26 在录） | ✓ |
| 仓终态 | dirty=0 | git status porcelain 0 行 | ✓ |
| 修后复验门 | --check FROZEN READINGS MATCH 13/13 rc=0 | m0refix.log 关键行 `thermo_demo --check: FROZEN READINGS MATCH (13/13)` 在录 | ✓ |
| kimi 腿 | probe 200/3s＋主呼 try1·总呼 2/上限 3 | verdict 在档（Q2-R1 消位成立 PASS·Q2-R2 甲案红消·publish/tag 域 0 越界声明在件） | ✓ |
| 证据档 | win_thermofix_20261215/ 全件 | 15 件在盘（kimi probe/resp/verdict/payload/material＋ledger 双臂 log＋m0refix＋P4＋thermo_xcheck 等） | ✓ |
| 凭据扫检 | 全件 0 真值 | regex 扫检 15 件 scan_hit=0 | ✓ |

## 三、边界如实注定谳（双审面·主控验收位自主收口〔A5〕）

1. **ledger_crosscheck 默认环境 rc=1 ExecutorBreach**＝承录成立：干净 detached worktree（d712de0 修复前 HEAD）复跑同象 rc=1＝定界有效（HEAD 预存跨代际测试面位·与本修复不同文件不同代码路径 0 因果·E-off 臂 ALL PASS）·定性（preview.10 ThermoLedger 语义 vs v3 执行器设计内 fail-loud 行为·与 thermo_demo 缺陷同族跨代际伴随位）＝**定谳采认**·kimi 腿同向定界一致。处置＝独立候令项候编排（不阻断本窗）·**发布前须处置项＝PI 二选一明示（勘正后放行／注记放行）**·转呈候 PI。
2. bc 缺失（复跑计时器墙面瑕疵 0 影响）＝知悉承录。
3. canon 基线单 wc 行数 243 vs 在册承称 244（尾行计数口径）＝**勘正候选**·勘正权 PI。

## 四、编排（本验收回合行使）

1. 本窗 status＝success（门核契约＋修复复验双审全达致）·毕出列。
2. **发版收口窗三代 `6b1f70016703a8cd307d192d` 门核＝两读并注候 PI 一行（主控乙读行使维持挂起·权属面 publish 0 席侧定谳）**：
   - 甲读＝消融双严审过实锚（第 106 例＋本窗 A28 轮2 修复复验双审回补毕·轮次证据四步全录）＋新容器融入实锚（第 108 例毕）两实锚均在册＋PI C-11 条件式授权在册（「已融入新容器，过消融双严审，则即可发布」）→门达可清门行使 npm publish/tag；
   - 乙读＝candidate→main 融入行使窗（order8）仍候 PI「新容器」释义行＋融入令行（融入实锚结论＝main 面 0/4 未融入·C-11 裁语预设「已融入」与实锚「未融入」存在落差）＋本窗新增 ledger_crosscheck 发布前须处置项 PI 二选一未决→门实质未全达·维持挂起。
   - **主控乙读行使**＝维持挂起（理由：publish 系 PI 亲裁残余域〔A.4〕·门增量位（融入落差＋ledger 处置）实质影响发布物内容面·PI 一行即决·0 席侧定谳 0 抢跑）·追认攒批·翻案权 PI。
3. ledger_crosscheck 勘正候令项＝独立候令项候编排候 PI（0 擅立行使窗·候 PI 裁语后编立）。
4. 管道态＝16→15·下一窗 order1〔实序〕＝35B案二C2对表窗 `6b1f5fce6703a8cd307d0a52`（鲍勃·无 condition 门·可执行·候后端链式自燃）·0 新定时〔A20〕。
5. GOAL/README 本体刷正＝v3.214/v7.210 上位·v3.213/v7.209 行 byte-identity 机械转录剪入增补件（前缀恒等复算 ✓）。

## 五、候 PI/主控面转呈（执行席回执 §五五行＋本回合两读）

① 本窗验收行＝本回执（success 全达致）；② 发布门收敛判定行＝§四.2 两读并注候 PI 一行；③ ledger_crosscheck 勘正编排行＝§三.1 候 PI；④ canon 基线单 243/244 行数口径勘正候选＝勘正权 PI；⑤ A11 读法追认行＝追认攒批；⑥ 发版收口窗三代门两读＝§四.2 候 PI 一行即裁。

## 六、纪律面自查

append-only（本回执新建件·0 覆盖旧档）｜fail-loud（边界面如实注承录）｜0 编造（§二 表指纹全部落笔前实算）｜凭据 0 落盘 0 复述 0 回显（扫检 scan_hit=0）｜K2 硬序（本回执先落盘后发群）｜0 擅建定时〔A20〕｜判读/翻案权 PI（§三 定谳系双审面主控验收位自主收口·权属面沿归 PI）。

〔毕〕
