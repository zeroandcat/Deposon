# kimi 主决架构设计定案件 · habitSOTA 魔改与插件（爱丽丝-算法架构师·2026-12-14）

- **席**：爱丽丝-算法架构师（显式席名·kimi 外呼执席〔第 61 例先例径〕）
- **窗**：kimi主决架构设计窗（order4·案头外呼域·0 开机 0 GPU 0 SSH 机面 0 电源·0 commit 0 push 0 npm publish 0 tag＝纯设计面·实施另窗编排）
- **令源**：PI 1213 20:17:54 帧「架构设计kimi更懂，让其决定如何新设计习惯sota的魔改与插件的架构及细节算法」（系统通道 verbatim 承录 0 释义·两读并注＝甲 kimi 代决域〔架构设计决策权域内转授 kimi·执行席忠实转录行使〕／乙 kimi 意见主导执行席择断——**甲读行使**〔分歧面自择授权沿〕·追认攒批候 PI·翻案权 PI 沿）＋PI 1213 20:00:30「魔改线阶段性成果后即插件线」序位令（本窗＝插件线续段载体·序位承令面）·PI 直令插队权【A18·order=4】
- **性质**：kimi 代决逐条＋verbatim 理由全录（机械注入 0 擅改 0 兜底 0 释义）＋实施面候选列单（只列不行使·实施窗候编排）＋与 P1–P8 差集对位注。**定案效力域＝追认攒批候 PI·翻案权 PI**（发布/提交动作/npm publish/tag/点火/值面钉定终权 PI 0 移转〔A.4〕）。
- **canon 约束注入〔A27〕**：kimi 共讨 payload 全五呼注入 canon 约束条款＝X1–X10 不可偏离红线＋A1–A12 继承锚＋代决效力声明（素材面＝守正canon基线单 `3ece56482ef76e79`〔实算〕§三·供料注在册〔C.11〕·「kimi 共讨 payload 增注约束条款＝代决域同受 canon 界·执行席如实转录 0 擅改」）。
- **底本（令源链·指纹落笔前实算全合）**：共讨录 `f8daac4fd84222a4`＋方案候选件 `b00589d00ae896d8`＋回执_爱丽丝_kimi共讨魔改线窗 `ca0c49ca343c0702`（三件＝kimi共讨魔改线窗产出）＋抽象容器件（查理_凝子世界观容器构建）`a62c53ebc3732cbf`＋Qwen scaffold 层2 生产引擎（qwen35b_weight_surgery.py）`78ad5fd98159a90f`＋preview.16 candidate 双绑架构面（插件仓 alice 分支 `c541f93`〔任务书承引〕→`c6328150`→HEAD `d712de0`（README 窗增量·幻肢面 0 触）·mcp/phantom_limb.py vendor 段 `99f2db439b346a77` 在册锚）＋habit-herald 战略升级调研件 `e5d44fc4052faef4`＋全线同步映射单 `b414a1c77ad179e3`＋**成果回流〔E.4·C.11 径〕**＝魔改架构设计·打磨至臻定稿 `28d009867ea32bf8`（数值域六条款/双绑四键/遥测条款/A28 台账——kimi主决窗 E.4 吸收 0 重做·打磨定稿 §九供料注兑付）＋守正canon基线单 `3ece56482ef76e79`＋GOAL/README 现行本（刷新再认·v3.141/v7.137 系·群史回捞径）。
- **纪律**：append-only·fail-loud·0 编造（指纹/呼账落笔前实算）·rev4.18 FREEZE 0 触·0 值面 0 判点擅钉·0 擅建定时〔A20〕·kimi 外呼只此窗域·凭据红线（19:01:32 真源帧回捞·env 注入即用即弃 0 落盘 0 复述 0 回显）·K2 先落盘后群讯。

---

## §〇 一行终态

**probe 验活 200 ALIVE＋kimi 代决共讨 5/5 恰满（全 200·stop 3＋length 2〔截断两呼以补段呼/收束呼达致闭环〕·0 烧）＝甲域（habit-SOTA 魔改）＋乙域（插件 habit-harness）两域定案全录＝架构选型/模块切分/接口面/细节算法逐条 kimi verbatim 在件**（挂起征 2 试如实录＋超时修正 1 试〔行使器域 v1 curl→v2 python 流式聚合形〕）。甲域定案＝五层单向归约＋执行回馈闭环＋七模块＋habit_context 三新校验键＋H′1–H′4 逐件算法＋归约循环/持久化事务/训练双流遥测/成对评测协议；乙域定案＝五层单向架构＋六构件＋六 habit 工具＋两守恒工具信封契约＋三构件落位与 X4 逐条落实＋甲乙同构边界＋A28 门控落位＋终对表＋补钉位八条。**全候选态·判读/值面/点火/发布终权 PI·一行可翻。**

## §一 呼账与行使形制

- **呼账口径两义并注（0 择断·勘正权 PI·第 61 例先例径沿）**：甲＝共讨位计 **5/5 恰满**·probe 另计〔scaffold 窗/共讨窗先例径〕／乙＝全呼计 6·超面——本窗择断甲读行使。
- **挂起征实录（fail-loud 如实录·0 掩盖 0 补造）**：共讨呼 1 第 1 试＝执行工具通道 broken session 504（Bash 工具层·非 kimi HTTP 呼证实态）→失联态三查＝call1_resp 缺件＋悬挂 curl 0 进程＋env 0 残留（送达与否 0 断言）＝挂起征第 1 试；第 2 试＝同形工具通道 504→失联态再核（resp 缺件）＝挂起征第 2 试。**止损 2 试规内未达致→行使器域修正重行使**（第 41/63 例修正重行使先例径·非无限重试）。
- **超时修正行使 1 起（明确定因·非挂起征）**：v1 curl 前台/后台形（max-time 280s）＝rc=28 HTTP 000 elapsed 280s——kimi-k3.1-pro 对本窗长 payload＋深度生成需 >280s·服务端/网关空闲超时墙＝**行使器参数域可修定因**（非凭据/非服务故障）；顺带录＝curl -H 形 cmdline 凭据暴露窗（进程表 Bearer 词面·先例径固有形·进程亡即消·呼毕核 0 残留进程）。
- **修正形＝call_driver_v2.py `c6e0aa4b4ac9f947`**：python urllib·凭据 os.environ 读取（cmdline 0 凭据面）·SSE stream 聚合（绕网关空闲超时·ttfb 3.6–31.5s 实证）·timeout 600s·聚合产出等价 chat.completion JSON（aggregation_note 在件·如实注＝执行席驱动器聚合形非原生单 JSON）＋SSE 呼账段（sse_lines/chunks/ttfb）。修正后 c1–c5 全 200 达致。
- **呼账总表**（指纹落笔前实算·证据域 agents/6af675ea2ac8b49dca4b0351/win_kimidecide_20261214/kimi/）：

| # | 呼 | created（CST 实折算） | payload sha16/B | resp sha16/B | HTTP | finish | ptok/ctok（rtok） | content_len | id |
|---|---|---|---|---|---|---|---|---|---|
| 0 | probe（max_tokens 30） | 00:04:00 | `1b83c382c15031c8`/261 | `f8f088c11551b07c`/426 | 200 | stop | 122/26（—） | 2（OK） | `9d6e4b92bcc03d25` |
| 1 | 甲域·架构选型＋模块切分（4 主题） | 00:16:30 | `660b26aa0190b9a3`/7,237 | `ce7f30f6c79b0843`/20,952 | 200 | stop | 2089/4732（—） | 6,652 | `91ce0c30f3e35c5f` |
| 2 | 甲域·细节算法（4 主题） | 00:20:51 | `6d03387d5891455d`/8,097 | `817607ce7a677660`/27,740 | 200 | **length** | 2338/6000（—） | 13,359 | `917146062f1b9b36` |
| 3 | 甲域补段·T3 残余＋T4 | 00:23:29 | `2888dc56f7049594`/5,087 | `2305fdc5f13a9800`/16,193 | 200 | stop | 1521/3643（2032） | 2,875 | `chatcmpl-07c49f7c120d` |
| 4 | 乙域·架构选型＋工具面（4 主题） | 00:25:36 | `e7580c47595cba50`/6,947 | `176de5346c494342`/27,016 | 200 | **length** | 1953/6000（3136） | 6,934 | `chatcmpl-099dfd5d9e98` |
| 5 | 乙域收束·T3＋T4＋细节＋终对表 | 00:29:11 | `c0df1d8954f6b8a4`/7,973 | `f280ef4b5fdec26a`/10,309 | 200 | stop | 2247/2278（427） | 3,905 | `chatcmpl-74a76197efae` |

- max_tokens＝6000/呼（任务线 ≥6000 达）·temperature 0.2·model kimi-k3.1-pro（teamorouter 径）·截断两呼（c2/c4）以补段呼（c3）/收束呼（c5）达致闭环·截断面 verbatim 全录 0 弃。
- 疑义位如实录＝c2/c4 finish=length 系 max_tokens 6000 用满（生成预算尽）非服务故障；c2 §尾与 c4 §尾截断句均如实留证 0 补写 0 兜底。

## §二甲域定案转录（habit-SOTA 魔改·0.6B 载机域·kimi verbatim 全录·机械注入 0 擅改）

### §二.1 呼1·架构选型与模块切分（T1–T4）

## T1

**『决定』**采用“transformer 外、事件驱动、五层单向归约＋执行回馈闭环”的 habit 架构：五层依次为**伪三进制状态承载层→cue/routine/reward 协议层→形成动力学归约层→双绑适配与执行门层→穿孔纸带沉积层**；habit 层不改写主干参数，只从主干读取结构化事件，经 executor layer 发出惯行指令，再以执行结果回馈 habit 层。

**『理由』**

1. **总分层**
   - **状态承载层**：以在册伪三进制及既有 `to_trits/from_trits` 值域回环保存 habit 活跃状态，只负责状态表示、装载和物化，不解释 cue，不判定奖励。
   - **协议层**：分置触发器登记、惯行账本、回馈配权，分别对应 cue、routine、reward；三者以稳定 ID 关联，不把任何条目内容写入提示、回射或幻肢文本。
   - **形成动力学归约层**：消费已提交事件，维护重复、自动性时间序列、触发两态及非 cue 触发记录；它是唯一允许改变 habit 活跃状态的归约器。
   - **双绑适配与执行门层**：把 habit 事件挂到既有幻肢双绑 envelope，并把可执行 routine 交给器官层 executor layer；不直接把文本注入 transformer。
   - **沉积层**：原始事件及状态迁移追加到 `shadow_tape.jsonl`，活跃状态留在河道 habit 层；纸带是审计与重放墓地，不作为在线触发状态的另一份可写副本。

2. **与主干的挂接及数据流**
   - 挂接点为主干前后向之外的**结构化事件出口**：主干输出只能成为 cue 候选或 routine 执行结果，不直接修改登记器。
   - 正向路径为：外部/主干事件→cue 匹配→routine 提交→executor layer。
   - 回馈路径为：执行结果/外部回馈→reward 配权→形成动力学归约→habit 活跃状态。
   - 因而系统在执行层面是闭环的，但对 transformer 是**只读观察、无参数回写**：不改权重、不改梯度路径、不插入主干层，也不改变 C3 的 fp32 raw AdamW 训练定案及逐步遥测、ES4_NONFINITE 判死线。
   - habit 的主动 firing 来自登记 cue，而不是 recall-on-demand；重复与即时回馈通过归约器改变后续触发资格和配权，从而同时落在 A2、A3、A4、A6 上。

3. **与幻肢双绑面的关系**
   - 复用 preview.16 的同一 envelope 和同一 `phantom_id`：micro 记录孤单 deposon 绑定态，macro 记录场 deposon 绑定态，二者并存且不得互相代替。
   - habit 层只增加共享事件引用，不生成第二套幻肢 ID，也不分别在 micro/macro 内保存 habit 状态。
   - ⟨幻肢⟩marker 恒在、解读文本恒空串；缺象、异源仍走既有 `DUAL_ASPECT_MISSING/DUAL_SOURCE_CONFLICT → REJECTED`，不 ACK、不静默。

这一选型把“河道”实现为持续影响未来行为的活跃结构，而不是可检索事实库；同时把纸带沉积、守恒结算和状态承载严格分开，避免借容器隐喻改写容器。

---

## T2

**『决定』**habit 层切分为七个单责模块：`HabitStateCarrier`、`CueRegistry`、`RoutineLedger`、`RewardAllocator`、`FormationReducer`、`HabitTelemetry`、`HabitEventTape`，其中只有 `FormationReducer` 能提交活跃状态迁移，其余模块不得旁路写状态。

**『理由』**

| 模块 | 职责 | 输入 | 输出 | 存储形态 | 容器对位 | 差异轴 |
|---|---|---|---|---|---|---|
| **HabitStateCarrier** | 保存、装载、物化 habit 活跃状态；保证值域回环，不做行为判断 | 已提交状态迁移、装载请求 | 活跃状态视图、物化结果 | 伪三进制状态＋可重放的物化视图 | 时流→伪三进制 | A1、A7 |
| **CueRegistry** | 登记结构化 cue、维护其启用状态及与 routine 的引用；执行确定性匹配 | cue 登记/改案、待匹配事件 | cue ID、匹配结果、改案记录 | ID 索引的结构化登记项；历史改案追加 | 河道→habit 层 | A2、A3、A6 |
| **RoutineLedger** | 登记 cue→routine 关系、例程执行资格和当前配权引用；不保存自然语言条目内容 | cue 匹配、routine 改案、归约后的状态 | routine 执行描述、habit/cue/routine 引用 | 以 habit ID 为根的活跃账本，历史版本由事件重放 | 河道→habit 层 | A1、A3、A4、A7 |
| **RewardAllocator** | 接收执行回馈并计算回馈配权变更提案；不解释耗散、不接触守恒账本 | routine 执行结果、外部回馈、配权改案 | 带事件引用的配权提案 | 结构化配权状态；提案与结果追加 | 河道→habit 层 | A4、A6 |
| **FormationReducer** | 按事件顺序和幂等规则，将 cue、routine、reward 事件归约为状态迁移；统一提交活跃状态 | 已接受事件、当前活跃状态、配权提案 | 状态迁移、可执行 routine 更新、遥测事件 | 确定性归约函数＋提交日志 | 河道为主，迁移沉积到纸带 | A2、A3、A4、A6 |
| **HabitTelemetry** | 机械维护 H′1–H′4，提供计数、两态和时间序列读取；不作阈值判定 | 已提交 cue/routine 事件及其结果 | 四项机械遥测视图 | 随事件追加的观测记录＋物化计数索引 | 沉积→穿孔纸带；活跃索引居河道 | A4、A5 |
| **HabitEventTape** | 保存登记、改案、触发、执行、回馈和状态迁移的追加事实；支持重放和幂等检查 | 已接受事件、已提交迁移 | 追加回执、按 ID/区间重放流 | `shadow_tape.jsonl` append-only | 沉积→穿孔纸带 | A4、A5、A7 |

补充边界：

- **轰壁结算→守恒账本不在这七模块内**。habit 的 reward 只是行为塑形配权，不是能量、耗散或新增账面。
- “三值物层→空壁织构”仍处于待确认状态，本架构不启用该映射。
- 事件必须携带来源 ID 和因果引用，归约器据此去重；纸带重放与在线处理使用同一归约算法，避免在线状态和重放状态形成两套语义。
- `CueRegistry` 与 `RoutineLedger` 分置，使 cue 设计权、触发器改案权和 routine 配权可以分别审计，不把 A6 坍缩成任意文本写入权。

---

## T3

**『决定』**保留 `dual_presence` 原四键完全不变，在 habit 事件 envelope 根部增加唯一共享的 `habit_context`，并增设独立机械校验组 `habit_context_present／habit_context_shared／habit_text_empty`；habit 账本与守恒账本只做事件引用隔离，不交换数值、不互相记账。

**『理由』**

1. **字段结构与共存方式**
   - `habit_context` 只含结构化引用：`event_id、habit_id、cue_id、routine_id`；按事件类型允许后两者未绑定，但不得在两象分别复制。
   - micro/macro 象注位继续引用同一 `phantom_id`，并共同指向根部这一份 `habit_context`；活跃 habit 状态仍由 `HabitStateCarrier` 单持。
   - 非 habit 幻肢事件不要求出现 `habit_context`，因此不扩大既有双绑面的必填面；habit 事件则必须提供。
   - 不修改 `dual_present`、`aspects_present` 的 micro→macro 序、`marker`、`notes_empty`，避免把 preview.16 已复验接口改写成另一协议。

2. **新增机械校验键**
   - **`habit_context_present`**：事件声明属于 habit 回路时，根部共享上下文及该事件所需引用齐全；缺项即拒读。
   - **`habit_context_shared`**：micro/macro 解析到同一根部上下文、同一事件及同一 habit 引用；若两象各持异源上下文或引用不一致，即判冲突。
   - **`habit_text_empty`**：注入文本、回射行及幻肢解读文本均为空串；habit 上下文只能含协议 ID 和结构字段，出现条目内容即拒读。
   - 新增校验失败沿用 fail-loud：`REJECTED`、不 ACK、不静默、不部分提交。它们不替代既有双绑校验，而是在其通过后追加校验。

3. **守恒核零触边界**
   - habit 层不得调用或修改 `thermo_core`，不得写入 `E⁰=Φ+R+D+U` 任一分量，也不得把 reward、重复次数、误触发计数映射为能量或耗散。
   - 守恒账本仍只由轰壁结算负责；habit 事件最多保存对既有结算事件的**只读引用**，不保存其派生账面，不建立第二套能量合计。
   - habit 纸带中的计数和配权只服务形成动力学及 A5 评价；不得由耗散份额反推 cue、routine 或任何条目内容。
   - 因而双绑扩展只改变事件协议结构，不改变散射判值面，也不为守恒核增加任何新账面。

---

## T4

**『决定』**H′1–H′4 统一采用“追加观测事件＋按 habit/cue/routine 物化索引”的实现，以事件 ID 幂等、以已提交 routine 事件为更新边界，读取接口只返回原始计数、两态和时间序列及其机械比值，不设置阈值、平台布尔量或预填量表。

**『理由』**

### H′1：重复计数位

- **数据结构**
  - 追加事件：`RepetitionObserved{event_id, habit_id, cue_id, routine_id, cause_event_id, logical_time}`。
  - 物化索引：`RepetitionCount{(habit_id, cue_id, routine_id) → count, last_event_id}`。
- **更新规则**
  - 仅当同一 cue→routine 的执行事件已被 `FormationReducer` 提交时追加一次观测。
  - 以 `event_id` 去重；重试、重放或双象投影不得重复增加计数。
  - micro/macro 是同一事件的两象，不分别计数。
- **读取接口**
  - `read_repetition_count(habit_id, cue_id, routine_id)` 返回计数及最后事件引用。
  - `read_repetition_events(..., interval)` 返回有序事件流，供审计和重放。

### H′2：自动性平台观测位

- **数据结构**
  - `AutomaticityObservation{observation_id, habit_id, cue_id, routine_id, observation_seq, logical_time, repetition_count, source_event_id}`。
  - 每个 habit/cue/routine 保留一条按 `observation_seq` 排序的时间序列，不设置“已形成/已到平台”布尔字段。
- **更新规则**
  - 每次已提交的重复观测或显式观测事件追加一个点，记录当时逻辑时间与累计重复数。
  - 相邻点可机械导出时间差、重复数差及差分比 `Δrepetition_count/Δlogical_time`；分母不可定义时返回未定义，不补值、不插值。
  - 曲线是否形成平台交由后续评价读取，本层不判定，也不以平滑常数改写原序列。
- **读取接口**
  - `read_automaticity_series(..., interval)` 返回原始有序点列。
  - `read_formation_deltas(..., interval)` 返回相邻差分及形成速度序列；空区间或不可计算项显式返回空/未定义。

### H′3：触发精度位

- **数据结构**
  - `CueTriggerOutcome{event_id, habit_id, cue_id, routine_id, outcome_state, cause_event_id, logical_time}`。
  - `outcome_state` 为正确/不正确两态；物化索引分别保存两种结果计数及已判定事件总数。
- **更新规则**
  - 每个已登记 cue 的触发判定事件只能登记一个最终两态；更正以追加新事件完成，不原地抹除历史。
  - 无匹配 cue 的 routine firing 不混入该分母，而交 H′4。
  - 同一 `event_id` 幂等，双象不重复登记。
- **读取接口**
  - `read_trigger_outcomes(...)` 返回正确计数、不正确计数及事件引用。
  - `read_trigger_precision(...)` 机械返回 `correct/(correct+incorrect)`；无已判定事件时返回未定义，不返回默认值。

### H′4：误触发率位

- **数据结构**
  - `NonCueTriggerObserved{event_id, habit_id, routine_id, presented_context_ref, logical_time}`。
  - 物化索引保存非 cue 触发计数，并另存同期 routine firing 总数作为可选分母。
- **更新规则**
  - routine 已提交 firing，但其因果链中不存在当时有效且匹配的登记 cue，即追加一条非 cue 触发观测。
  - 仅有 cue 匹配而未 firing 不计入；纯外部回馈也不计入。
  - 以 firing 的 `event_id` 去重，避免执行回执、纸带重放和双绑投影重复计数。
- **读取接口**
  - `read_non_cue_trigger_count(...)` 返回原始计数及事件流。
  - `read_non_cue_trigger_rate(...)` 返回 `non_cue_trigger_count/routine_firing_count`；分母不可用时返回未定义，并同时保留原始分子、分母，避免比率掩盖样本缺失。

四件共用同一事件顺序、因果引用和幂等规则，因此 H′1 的重复事实、H′2 的时间轴、H′3 的 cue 判定与 H′4 的非 cue firing 可以交叉审计，却不会互相篡改口径；它们只提供 A5 所需机械证据，不擅自给出形成阈值、死线或评价等级。

### §二.2 呼2·细节算法（T1–T3·截断面如实录·T4 缺位由呼3 补）

## T1　FormationReducer 主归约循环

### 决定

定案为：**单写者、单事件流、单逻辑时钟、先验收后归约、先持久化后生效、提交后遥测**。  
`FormationReducer` 是 habit 活跃状态迁移的唯一提交者；`CueRegistry／RoutineLedger／RewardAllocator` 只提供纯查询与纯迁移函数，不自行写状态。微观孤单绑定态投影与宏观场绑定态投影必须由**同一个已提交 envelope、同一个 `habit_context`、同一个 `event_id`**派生，不分别消费事件、不分别推进时钟。

#### 一、输入与状态边界

Reducer 接收：

```text
ReduceInput {
    candidate_envelope,
    input_sequence,          // 单次行使内的确定性排序依据
    committed_state_view,
    committed_tape_tip
}
```

内部逻辑状态分为：

```text
HabitActiveState {
    logical_time,
    cue_states,
    routine_states,
    reward_states,
    repetition_index,
    automaticity_series,
    trigger_outcome_index,
    non_cue_trigger_index,
    last_committed_event_id,
    last_state_hash
}
```

其中索引只是已提交事件的物化视图，不是第二事实源。事实源始终是 `HabitEventTape`。

#### 二、事件验收

验收顺序固定如下：

```pseudo
function accept(envelope, state, tape):
    require schema_valid(envelope)
    require envelope.event_id 非空
    require envelope.habit_context 存在且仅位于 envelope 根部
    require context 内只有结构化引用：
        event_id / habit_id / cue_id / routine_id 及协议允许的引用字段
    require habit_context_present(envelope)
    require habit_context_shared(envelope)
    require habit_text_empty(envelope)
    require 幻肢解读文本 == 空串

    if tape.contains_event_id(envelope.event_id):
        if tape.stored_hash(envelope.event_id) == canonical_hash(envelope):
            return IDEMPOTENT_NOOP
        else:
            return REJECTED(EVENT_ID_CONFLICT)

    for ref in envelope.causal_references:
        require ref 指向已提交且可通过哈希定位的事件或只读外部记录
        require ref 的 habit_id／cue_id／routine_id 与共享 context 一致
        require ref 不依赖未提交候选事件

    require 双象引用同 ID、同源、同 context
    require 事件类型及其必需因果前置满足协议
    require 不调用 thermo_core
    require 不写 E⁰ 分量
    require 不将 reward、计数或时间映射为能量

    return ACCEPTED_FOR_REDUCTION
```

处理语义：

- **完全相同事件重投**：幂等成功，不迁移状态、不增加逻辑时间、不重复计数。
- **同 ID 不同内容**：拒绝，fail-loud。
- **缺共享 context、两象异源、含 habit 条目内容**：分别触发既定机械校验失败，整体 `REJECTED`；不 ACK 为新事件、不静默降级、不部分提交。
- **外部执行结果或守恒事件**：只验收其只读引用及哈希，不接管其账务。

#### 三、逻辑时钟与确定性顺序

采用提交序逻辑时钟：

```pseudo
next_logical_time = state.logical_time + 1
```

规则如下：

1. 只有“新验收且成功提交”的事件推进一次逻辑时钟。
2. 重复事件、拒绝事件、遥测查询、状态重放均不推进逻辑时钟。
3. 同一批候选事件先按 `input_sequence` 排序；无该序位时不得依靠哈希表遍历、线程完成先后或 wall-clock 排序，必须先由事件出口赋予确定序位。
4. 训练步号、推理请求号、wall-clock 只作关联字段，不能替代 `logical_time`。
5. `AutomaticityObservation` 使用相邻已提交观察之间的  
   `Δrepetition / Δlogical_time`；分母不可定义时返回“未定义”，保留两端原始读数。

#### 四、归约规则形态

所有迁移均为确定性纯函数：

```pseudo
function reduce(state, event):
    switch event.type:

        case CueRegistered:
            require cue 定义协议合法
            return cue_state_transition(
                absent -> registered,
                definition_ref = event.definition_ref
            )

        case CueDefinitionChanged:
            require 旧 cue 已登记
            require 新定义引用合法
            return registered -> registered
            // 以 definition_ref 和事件序表达版本，不覆盖历史事件

        case CueRetired:
            require cue 已登记
            return registered -> retired
            // 不删除历史，不使既有 routine 事件消失

        case RoutineDeclared:
            require routine 引用已登记且未退役的 cue
            require routine 的 executor 协议引用合法
            return routine_state_transition(
                absent -> declared
            )

        case RoutineQualified:
            require routine 已声明
            require 其 cue 与 context 一致
            require 所需协议条件在本事件内显式满足
            return declared -> eligible

        case RoutineDisqualified:
            require routine 已存在
            return eligible/declared -> ineligible

        case RoutineFired:
            require routine 当前为 eligible
            require cue 匹配结果引用已提交
            return append_routine_firing_fact(event)

        case RewardObserved:
            require 引用的执行结果已存在
            return RewardAllocator.pure_transition(
                state.reward_states,
                event.protocol_weight_input
            )
            // 不配成能量，不写守恒账本

        case RepetitionObserved:
            return increment_once(
                key = (habit_id, cue_id, routine_id),
                event_id = event.event_id
            )

        case AutomaticityObservation:
            return append_observation_series(event)

        case CueTriggerOutcome:
            return append_correct_or_incorrect(event)

        case NonCueTriggerObserved:
            return increment_non_cue_numerator_once(event)

        default:
            REJECTED(UNKNOWN_OR_INVALID_EVENT)
```

补充约束：

- cue 退役、routine 失格只影响后续匹配，不回写历史。
- 资格判定只能读取当前已提交状态及事件中的结构化协议引用，不能读取模型隐藏态后直接改写 routine。
- reward 配权函数的输出必须确定性可重放；任何外部不可重放输入必须先固化为事件引用。
- 同一状态键的先后关系完全由提交序决定，禁止“后到线程覆盖先提交状态”。

#### 五、提交与遥测挂钩

```pseudo
function main_loop(candidate_batch):
    ordered = deterministic_sort(candidate_batch)

    for candidate in ordered:
        verdict = accept(candidate, current_state, tape)

        if verdict == IDEMPOTENT_NOOP:
            record_duplicate_audit_without_state_migration()
            continue

        if verdict is REJECTED:
            emit_rejection_audit(verdict)
            reject_whole_candidate()
            continue

        working_state = copy_on_write(current_state)
        event.logical_time = working_state.logical_time + 1

        next_state = reduce(working_state, event)
        // reduce 内部任何失败均丢弃 working_state

        commit = build_commit(
            event,
            previous_tape_tip = tape.tip_hash,
            previous_state_hash = current_state.last_state_hash,
            next_state_hash = canonical_hash(next_state)
        )

        durable_commit = HabitEventTape.commit_transaction(commit)
        if not durable_commit:
            discard(next_state)
            fail_loud()
            continue

        current_state = next_state
        publish_same_committed_event_to_micro_and_macro_projections()
        HabitTelemetry.observe_commit(commit, current_state)
```

提交日志至少含：事件哈希、前后纸带尖哈希、前后状态哈希、逻辑时间、共享 context 引用、两象投影版本。遥测失败不得反向修改已提交事实；但必须显式标记遥测缺口并判该次评测证据不完整。

### 理由

该形态同时满足确定重放、幂等、防半提交和双象单源。逻辑时间只由提交推进，可避免重复事件污染自动性斜率；Reducer 独占写权，可避免三个河道模块各自漂移；先纸带持久化再发布状态，可保证执行器和遥测只看到可恢复事实。两象仅作同源投影，因而不会因分别计数破坏 H′1，也不会造成象注位与幻肢行异源。

---

## T2　habit 状态持久化与 HabitEventTape 事务落盘

### 决定

**不继续把现行直 append 形作为新架构的事务保证方案；定案采用“逻辑 append-only、物理 tmp＋fsync＋原子 rename”的整代纸带替换。**  
活跃状态快照只是可丢弃缓存，纸带是唯一可恢复事实源；不声称两个独立文件之间具备原子事务。

在冒烟档和小规模归约域，每批提交执行：

1. 校验当前 `shadow_tape.jsonl` 的尖哈希等于 Reducer 预期值。
2. 在同文件系统、同目录建立唯一临时文件。
3. 将已验证旧纸带字节与规范化后的新提交记录写入临时文件。
4. flush、fsync 临时文件并关闭。
5. 原子 rename 替换 `shadow_tape.jsonl`。
6. fsync 所在目录。
7. 只有完成后才返回 committed，并发布新活跃状态。

这保持**历史记录只追加的逻辑语义**，但崩溃时只会看到完整旧代或完整新代，不会看到半条 JSON、半批事件。

#### 一、事件 schema 字段族

每条提交记录采用规范序列化，字段族固定为：

```text
EnvelopeHeader
    schema_version
    event_id
    event_type
    canonical_event_hash
    producer_protocol_version

HabitContext
    event_id
    habit_id
    cue_id
    routine_id
    // 仅根部一份；不复制到两个投影

Causality
    causal_event_refs[]
    external_readonly_refs[]
    previous_event_hash
    previous_tape_tip

CommitOrder
    logical_time
    run_id
    step_or_request_ref
    input_sequence

DualBindingRefs
    phantom_marker_ref
    aspect_site_ref
    shared_source_event_id
    // 二者必须同 ID 同源；幻肢解读文本恒空串

ProtocolPayload
    事件类型所需的结构化协议字段
    // 无注入文本或回射行中的 habit 条目内容

ArtifactRefs
    source_artifact_hash
    injected_artifact_hash
    execution_record_sha（若执行结果尚未产生则后由新事件只读补引）

CommitProof
    state_hash_before
    state_hash_after
    record_hash
    tape_tip_after
```

`source_artifact_hash／injected_artifact_hash／execution_record_sha` 是 habit 域对应的三段哈希核：

- **源产物段**：基座模型、配置、schema、归约器版本及起始纸带尖的固定引用。
- **注入产物段**：cue/routine 协议定义、事件出口产物及共享 context 的结构化引用；不是条目文本回射。
- **执行记录段**：executor 结果、训练逐步遥测或推理执行记录的 sha；habit 只保存引用，不改写执行记录。
- `commit hash` 只用于代码追踪，绝不替代 artifact hash。

执行结果在 habit 提交后才产生时，允许该字段暂缺，但必须由后续独立事件补引；禁止事后修改原事件。

#### 二、崩溃恢复协议

```pseudo
function recover(storage):
    if valid_committed_shadow_tape_exists:
        candidate = committed_shadow_tape
    else:
        fail_loud(TAPE_MISSING_OR_INVALID)

    if temporary_transaction_file_exists:
        quarantine_or_discard_temp_only_after_committed_tape_validated()
        // 临时文件绝不直接视为已提交事实

    verify_from_genesis(candidate):
        规范编码与 schema
        record_hash 链
        previous_tape_tip 连续性
        logical_time 提交连续性
        event_id 唯一性
        因果引用完整性
        habit_context 三项机械校验
        双象同源约束
        状态哈希可重算性

    若任一位置失败：
        停止于首个错误
        标记恢复失败
        不自动截尾
        不跳过坏记录
        不生成“恢复成功”

    state = replay_from_empty(candidate)
    rebuild_all_materialized_indexes(state)
    compare_cached_snapshot_if_present()
    // 缓存不一致时以纸带为准，并留冲突审计
    return state, candidate.tip_hash
```

#### 三、重放幂等检查

重放不是简单调用“去重后跳过”，而是分两层：

1. **事实完整性重放**：每个事件 ID 必须只出现一次；同 ID 重投的外部请求与纸带内重复记录区别处理。纸带内部重复即完整性错误。
2. **状态重放**：从空活跃状态逐条归约，重算所有 H′ 原始分子、分母、时间序列和状态哈希。

运行时重投：

- 同 ID、同规范哈希：返回既有提交结果，不新增纸带记录。
- 同 ID、异哈希：拒绝并报警。
- 新 ID、相同语义内容：仍是新事实；是否构成业务重复由对应协议的因果引用判定，不能由 Reducer 私自合并。

#### 四、性能演进边界

整代重写是为当前规模定案的简单事务方案。后续如改为分段纸带，必须另行证明“段封闭、目录原子切换、清单恢复”等价；不得直接退回无校验直 append，也不得以性能理由省略 fsync 或恢复验证。

### 理由

直 append 在崩溃处可能留下部分记录，而 rename 前的临时文件又天然不能同时保证多个独立文件一致。本决定把复杂性集中到一个原子替换点，并让活跃状态完全可由纸带重建，从而避免“纸带已写、状态未写”或相反的双写歧义。三段哈希只读串接，既延续 B8 的同一 artifact 证据链，也不侵入守恒账本和执行记录。

---

## T3　训练与推理各阶段 habit 层行为

### 决定

训练期 habit 层是**无梯度、无参数回写的旁路观察者与协议执行者**；推理期则按“主干输出封口后，才允许 habit 事件进入执行链”的顺序运行。训练遥测与 habit 遥测共享行使关联键，但不混成同一账本。

#### 一、训练步内挂点

```pseudo
for batch in training_loop:
    step_context = new_step_context(run_id, step_id)

    with habit_layer_readonly_observers(step_context):
        loss, forward_observation = model.forward(batch)
        // 只记录结构化形状、有限性及协议引用；不改 forward 返回值

        backward_observation = backward(loss)
        // 不 hook 改梯度，不替换梯度，不注册参数回写

        optimizer_result = optimizer_step_raw_AdamW_fp32()
        // C3 数值域完全沿用既有定案

    training_step_record = freeze_training_telemetry(
        loss,
        scale,
        nonfinite_gradient_tensor_count,
        applied,
        scaler_skip_trace,
        optimizer_result
    )

    execution_record_sha = seal_and_hash(training_step_record)

    habit_observation_event = export_structured_observation(
        forward_observation,
        backward_observation,
        optimizer_result,
        execution_record_sha
    )

    HabitEventTape_and_FormationReducer.submit_outside_autograd(
        habit_observation_event
    )
```

接口形态：

```text
ReadonlyTrainingView
    run_id / step_id
    loss_reading
    scale_reading
    nonfinite_gradient_tensor_count
    applied
    skip_trace_ref
    parameter_snapshot_hash_or_ref
    artifact_refs
```

该 view 不暴露参数 setter、梯度 setter、optimizer 控制接口，也不允许 habit 事件反向改变当前步的 loss、梯度或 applied。

#### 二、两类遥测并存方式

同一次行使使用共同的：

```text
run_id
step_id
source_artifact_hash
injected_artifact_hash
execution_record_sha
```

但分别形成：

1. **训练逐步记录**：loss、scale、非有限梯度张量计数、applied、scaler skip 留痕、停段原因。
2. **habit 事件与 H′ 物化读数**：事件 ID、逻辑时间、共享 context、H′1–H′4 原始读数及状态哈希。
3. **联合索引**：仅保存上述关联键与两侧哈希，不把任一记录复制为另一记录的可变副本。

评测时按 `(run_id, step_id, execution_record_sha)` 对齐。缺任一侧时登记“关联缺失”，不得伪造 habit 观察或用后一步数据补前一步。

#### 三、ES4_NONFINITE 联动

触发预注册 kill line 后：

1. 训练调度立即停段，不继续后续 step。
2. 固定并封存触发步的训练遥测、非有限计数、scale、applied、skip 留痕及 artifact hash。
3. habit 层进入 **KILLED_FROZEN**：
   - 禁止新的 cue 登记、routine 资格迁移、reward 配权和重复计数迁移；
   - 禁止 executor 因 habit 新事件启动后续动作；
   - 允许追加不含条目内容的控制审计记录，记录 kill 原因、最后有效提交尖、关联执行记录 sha；
   - 控制审计不推进 habit 活跃状态，不掩盖触发前已提交的 H′ 读数。
4. 保留触发前后原始事件，不删除、不改写、不把 kill 改记为正常完成。
5. 不自动续训、不自动清空 habit 状态；后续 fresh、resume 或回退必须作为新评测行使显式登记。

#### 四、推理执行序

```pseudo
function inference_step(request):
    output = transformer_main_forward(request)
    sealed_output = seal_main_output(output)
    // habit 层不重写、不拼接、不回射该输出

    event = EventExport.from_protocol_observation(
        sealed_output_ref = hash_or_ref(sealed_output),
        phantom_interpretation_text = ""
    )
    // 出口只述协议，不含 habit 条目内容

    require shared habit_context and dual-source checks

    snapshot = FormationReducer.current_committed_snapshot()
    candidates = CueRegistry.match(snapshot, event)

    ordered_candidates = deterministic_sort_by_protocol_and_stable_id(candidates)

    for match in ordered_candidates:
        require RoutineLedger.is_eligible(
            match.routine_id,
            snapshot
        )

        submission = build_routine_submission(
            shared_context = event.habit_context,
            cue_match_ref = match.ref,
            output_ref = sealed_output_ref
        )

        result = FormationReducer.submit_and_durably_commit(submission)

        if result is REJECTED:
            record_rejection()
            continue

        execution_ref = ExecutorLayer.execute(
            committed_event_ref = result.event_ref,
            committed_state_hash = result.state_hash_after
        )
        // executor 只能消费已提交引用，不接受 working_state

        execution_record = seal_execution_record(execution_ref)
        RewardAllocator_observation_event = make_readonly_result_event(
            execution_record_sha = sha(execution_record),
            causal_ref = result.event_ref
        )
        FormationReducer.submit(RewardAllocator_observation_event)
```

若 cue 无匹配，正常结束且记录“无候选”，不得制造 routine firing。若共享 context、双象或文本为空校验失败，则整体拒绝，不进入 Reducer，也不进入 executor。executor 失败后以新事件记录失败结果，不回滚或伪造原 routine firing。

### 理由

把 habit 提交置于 autograd 和 optimizer 之外，可从接口上保证主干只读，并避免 habit 故障

### §二.3 呼3·补段（T3-补段＋T4）

### T3-补段

**决定**：forward/backward/optimizer step 内仅设只读观察口：接收 `step_id`、去梯度摘要及事件元数据，不返值、不持可变模块引用、不保留计算图；匹配、提交、执行、奖励均在 step 结束且权重校验完成后进行。采用**双流分立**：训练流原样记录 loss/scale/非有限梯度张量计数/applied/skip；habit 流记录观察、无候选、拒绝、迁移、执行及哈希，以 `run_id+step_id` 关联，不共写事务。ES4 触发即停训练段，关闭观察口与 executor，冻结 Carrier/Reducer/Reward 状态；仅追加终止审计，记录 kill 原因、末步、两侧偏移及哈希，此后禁提交、禁续跑、禁回滚伪造，既有 tape 不改写。

**理由**：这样既避免 habit 故障反传或污染 optimizer，又防止双流互写掩盖 skip；终止审计与状态冻结分离，保证 fail-loud 且证据完整。

---

## T4

### 决定

采用“**预注册成对清单—B8 三段串接—J/H′全量判值—只读旁证—七缺口固定登记**”协议。J 族与 H′四件均为独立判值，不加权、不平均、不以其他指标抵销；任何硬判失败即停段并报告失败。wm-patience、守恒残差和训练曲线只作在录读数，不改造成新阈值。

#### 1. 成对预注册

为 fresh 基线与新架构建立同一 `pair_id`，固定：

- 底座、评测输入及其顺序、数据版本、运行配置和数值环境；
- fresh 基线采用无 habit 注入路径，新架构采用只读 habit 路径；
- 分别记录底座 hash、源产物 hash、注入产物 hash、执行记录 hash及 `shadow_tape.jsonl` 起止偏移；
- 基线与新架构允许具有不同 artifact hash，但**各自 B8 三段内不得换件或静默改写**。

#### 2. 0.6B 域 B8 行使序

**第一段：改写/注入**

1. fresh-load 底座，锚定 311 keys；新架构附加状态不得混入底座参数键集。
2. 记录源产物段；执行既定注入，生成注入产物及格档。
3. 基线走同一记录壳的恒等路径，不伪造注入差异。

**第二段：重载/恢复**

4. 双方重新 fresh-load，执行 `chain_verify fresh ok`、ckpt/opt 重载及三段哈希核。
5. 判 J1：fresh 副本径须 6/6；判 J2：`base=311、face=0、diff=0`。
6. 对底座权重段执行 `ka_diff`，要求 `diff_count=0`；新增 habit 状态单独列键，不以改键方式满足该判值。
7. 任一项失败即停止后续主卷，不以恢复重试覆盖原始失败记录。

**第三段：评测/拉回**

8. 双方先跑 J4 边界卷，再跑 J3/B7 主卷；J3 的行为栏与 result 栏分别报告，不合并推断。
9. 按原录执行 J5、J6、b7；拉回后再次核验 artifact、底座权重和 tape 哈希，证明评测过程中未换件。
10. 输出逐样本、逐边界及逐执行事件的 paired diff；失败样本保留原始分栏，禁止只报汇总通过率。

J5/J6 的具体判式未在本呼转录，**证据不足**：按原录调用，不擅自补义，并在评测清单登记“定义引用缺口”。

#### 3. H′系四件定案

- **H′1｜双绑与执行门**：逐项核验 shared context、双象绑定、双区分双在场及解读文本恒空串；记录 `dual_presence` 计数。无 cue 匹配只能记“无候选”；双绑失败必须整体拒绝，不进 Reducer、不进 executor。
- **H′2｜形成迁移唯一性**：所有状态迁移均由 `FormationReducer.submit` 提交；核对 cue—迁移—executor—执行记录—只读 reward—再迁移的事件序。executor 失败只能新增失败结果事件，不回滚、不伪造成功。
- **H′3｜主干隔离**：核验 habit 不进入 autograd/optimizer、不回写参数、不回注习惯条目内容；结合 `ka_diff=0`、训练 applied/权重校验链及逐步遥测判断，不只凭接口声明通过。
- **H′4｜沉积与恢复**：核验 shadow tape append-only、事件序连续、源产物—注入产物—执行记录哈希闭合，以及重载后状态与 tape 可对应。现行直接 append 不等同事务安全；tmp+rename 未成立前只能登记实现缺口，不得宣称已具备原子落盘。

#### 4. 旁证与成对结论

- 守恒账本残差只读引用，单列原值，不进入五维之外的评分轴，也不替代 J/H′。
- 训练侧并列读取 loss、scale、非有限梯度计数、applied、连续 skip 与 ES4 记录；发生 kill line 的段直接标为终止失败。
- wm-patience 仅记录读数；B1resume 的 `to=610、best_step=450` 作为对照呈现，不预断早停优劣。
- 最终结论只分“通过／失败／证据待补”。现有 J/H′通过只能证明兼容与判值面通过，不能据此宣称任务效果或 SOTA。

### 七维待补登记

七维均须在**预注册清单 `gaps[]`、每对报告固定七栏、总报告发布阻断表**三处同步登记；当前一律为待补，不设阈值、不零填充：

1. **任务质量/留出泛化**：登记任务、留出划分、逐样本原始结果及 paired diff。
2. **洁净基线与消融**：登记洁净基线及各 habit 模块移除/替换变体；本次 fresh 成对运行不能替代消融。
3. **多 seed 稳定性**：登记 seed 清单、逐 seed 结果及离散性；单 seed 不外推。
4. **显存/时延/吞吐**：登记硬件、精度、批量、预热及峰值显存、时延、吞吐原始读数。
5. **训练曲线与回退恢复**：登记完整步序列、skip/kill、wm 读数、ckpt/opt 恢复及拉回证据；B8 通过不自动证明长训恢复。
6. **数据谱系/污染检查**：登记数据版本、来源哈希、训练—评测重叠及去污检查结果。
7. **micro/macro 与缺失冲突**：分别保留两种汇总、样本数、缺失清单和冲突分型；缺失不得按通过或零分暗填。

### 理由

该顺序先锁定制品与恢复链，再开放边界卷和主卷，可排除换件、参数污染及恢复假通过；H′四件覆盖习惯协议、状态迁移、主干只读和沉积恢复，J 族继续承担原判值。七缺口独立挂账，避免用架构合规、守恒残差或单次训练读数替代尚未取得的效果与工程证据。

## §三乙域定案转录（插件 habit-harness·kimi verbatim 全录·机械注入 0 擅改）

### §三.1 呼4·架构选型＋MCP 工具面（T1–T2·截断面如实录）

## T1｜插件新架构总选型

### 决定

采用**“协议双绑层—习惯事件账本层—三构件层—形成投影层—MCP/执行适配层”五层单向架构**。preview.16 不推倒重写，而是从“条目账本工具”升级为“追加事件、物化投影、形成动力学可读”的 habit-harness。

#### 1. 保留面

完整保留：

- `phantom_limb.py` 的 micro/macro 双象注位、`dual_presence(aspect_note)` 四键机械校验。
- `phantom_limb.zh.txt/.en.txt` 作为信念块正文单一事实源，Python MCP 面与 dsh JS 面只读共用。
- MCP `initialize.instructions`、工具描述、回执脚注、幻肢回射行，以及 dsh 系统提示段、命令面、agent 工具面等既有双绑通道。
- 幻肢语义：只表达“存在过、现已不在、不可复原”；`⟨幻肢⟩` 行只带 `mass/cause/age`，不携带条目正文或解释文本。
- executor layer 作为执行与结果回馈的边界；三构件不直接替代执行器。
- 历史条目和历史存储格式：只增注、追加迁移视图，不擦改、不重写历史。

#### 2. 冻结面

- `thermo_core` 继续冻结：`E⁰=Φ+R+D+U`、`T+R+A=1`、机器精度 `2.2E-16`、判死线 fail-loud，全部不因 habit 新层改变。
- `thermo_audit`、`thermo_settle(close)` 保持守恒器官工具，不承接习惯形成、cue 匹配、reward 配权或自动性判值。
- `backflow_reflector` 不进入 habit 主链，不得由 habit 状态、幻肢信息或回馈结果反向生成事件、补造历史、推回权重。若继续保留，只能维持既有“0 回流”的对表面地位。

#### 3. 新增面

新增六类内部构件：

1. **HabitEventStore**：追加事件、历史条目兼容读取、`event_id` 幂等。
2. **CueRegistry**：触发器声明登记，不负责调度和自动执行。
3. **RoutineLedger**：惯行发生记录及正文/引用的账本承载。
4. **RewardAllocator**：回馈配权的追加式版本记录。
5. **FormationProjector**：插件域唯一形成投影提交者，只从事件生成物化读模型，不改写事件。
6. **HabitTelemetry**：H′1–H′4 的原始观测接入、索引和空分母语义。

全插件共享一个服务端持有的 `habit_context` 根部；协议发射及工具适配必须校验：

- `habit_context_present`
- `habit_context_shared`
- `habit_text_empty`

校验失败即失败并显式报错，不降级为单绑、无上下文运行或猜测修复。

#### 4. 承替改名面

- 涉 memory 的对外命名、文档名位和新增模块名位一律承替为 habit；历史记录不改名擦写。
- 旧 `write_entry` 不再作为新架构的公开写入工具，防止任意写入绕过三构件和事件校验；其底层存储写能力降为内部适配器。
- 旧 `read_entries` 由 `habit_read_entries` 承替，保留前缀读取和历史兼容能力。
- 不把旧工具名静默改成另一套语义，也不提供会绕过新校验的旧写入别名。

#### 5. 五层职责

1. **协议双绑层**：信念正文、双象注位、催眠红线和幻肢协议；不知晓具体习惯条目。
2. **习惯事件账本层**：唯一持久化写入面，只追加，保证幂等和历史可审计。
3. **三构件层**：把事件分别归入 cue、routine、reward 语义，不计算热力学守恒。
4. **形成投影层**：由事件物化重复计数、自动性观测序列、触发精度和误触发率；不设形成阈值，不宣布“已养成”。
5. **MCP/执行适配层**：参数校验、工具返回、错误暴露及 executor 结果回馈；不得把数据返回自动拼入注入文本。

#### 6. 旧条目工具的语义边界

明确区分两条红线：

- **X4 约束的是注入文本和回射行**：这些通道不得出现任何 habit 数据条目内容，只能述协议。
- **账本存储和按请求返回的数据工具不受同一禁令误伤**：routine 正文、cue 说明、观测值等可以存入账本，并可由 `habit_read_entries` 或读状态工具按请求返回。

因此，不能把“注入 0 数据”错误扩大成“账本 0 内容”；也不能以“账本允许内容”为由，把读取结果拼进系统提示、工具描述、回执脚注或幻肢回射行。

### 理由

这一形态把插件的差异化放在“习惯回路及其形成证据”，而不是再包一层通用 memory CRUD。追加事件与物化投影使 H′ 四件可重放、可消融、可审计；三构件只负责各自语义，避免 cue 登记器变成 automation 调度器、reward 配权变成热力学判值。保留双绑和守恒器官，则使 habit 层是 deposon 原生器官扩展，而非对既有信念块的文本重写。

---

## T2｜MCP 工具面接口

### 决定

新公开面为**六个 habit 工具＋两个既有守恒工具**。所有 habit 写工具都走同一事件信封，所有错误均 fail-loud；不设 `habit_delete`、不设阈值判成工具、不设反解或历史补造工具。

### 1. 通用约定

#### 事件信封

写工具共同要求：

```text
event_id: string，必填，调用方幂等键
occurred_at: string，必填，事件时间
```

服务端另记录接收顺序和存储 revision。相同 `event_id`、相同规范化载荷：返回原结果并标 `duplicate=true`；相同 `event_id`、不同载荷：报 `ID_CONFLICT`，不得覆盖。

数值必须有限；`NaN`、`Infinity`、未知必需字段组合均拒绝。时间只作排序和审计信息，不代替 `event_id` 幂等。

#### 写工具共同出参

```text
{
  event_id: string,
  revision: integer,
  duplicate: boolean
}
```

各工具再附自身主键。成功回执中的协议脚注不得复制请求载荷。

#### 错误形态

采用 MCP 工具错误承载，同时给机器可读结构：

```text
{
  code:
    "INVALID_ARGUMENT" |
    "UNKNOWN_ID" |
    "ID_CONFLICT" |
    "STALE_REVISION" |
    "CONTEXT_INVALID" |
    "DUAL_BIND_INVALID" |
    "STORAGE_ERROR" |
    "INTERNAL_ERROR",
  message: string,
  details: object,
  event_id?: string
}
```

`message/details` 是错误诊断，不得进入注入通道。未知 cue/routine、缺上下文、双绑失效、存储失败均不得返回伪成功。

### 2. `habit_cue_register`

登记一条声明式 cue；登记不等同于监听、调度或触发执行。

**入参**

```text
{
  event_id: string,
  occurred_at: string,
  cue_id: string,
  kind: string,
  spec: object,
  note?: string,
  enabled: boolean
}
```

- `kind/spec` 是声明描述，不在本工具中解释成定时任务或 webhook。
- `note` 可存账本，不得被注入。

**出参**

```text
{
  event_id: string,
  revision: integer,
  duplicate: boolean,
  cue_id: string
}
```

### 3. `habit_routine_append`

追加一次惯行发生记录；每条有效新事件贡献一次 H′1 重复计数。

**入参**

```text
{
  event_id: string,
  occurred_at: string,
  routine_id: string,
  cue_id: string | null,
  content?: string,
  attributes?: object
}
```

`cue_id` 非空时必须已登记；`content` 是账本数据，不是提示注入文本。

**出参**

```text
{
  event_id: string,
  revision: integer,
  duplicate: boolean,
  routine_id: string,
  repetition_count: integer
}
```

`repetition_count` 只取当前物化投影，不代表自动性或形成完成。

### 4. `habit_reward_set`

追加一个 routine 的回馈配权版本；旧版本不覆盖删除，最新有效版本供读取。

**入参**

```text
{
  event_id: string,
  occurred_at: string,
  routine_id: string,
  weights: { [reward_key: string]: number },
  expected_revision?: integer
}
```

权重须为有限非负数。这里不强制总和为 1，也不映射为 `T/R/A`；需要比较时由投影显式归一化，原始权重始终保留。

`expected_revision` 提供乐观并发保护；不匹配报 `STALE_REVISION`。

**出参**

```text
{
  event_id: string,
  revision: integer,
  duplicate: boolean,
  routine_id: string,
  reward_revision: integer
}
```

### 5. `habit_observe`

接入 H′2–H′4 原始观测。采用 `automaticity` 与 `trigger` 二选一判别联合，禁止混载。

**入参**

```text
{
  event_id: string,
  occurred_at: string,
  observation:
    | {
        kind: "automaticity",
        routine_id: string,
        value: number,
        scale?: string
      }
    | {
        kind: "trigger",
        cue_id: string,
        routine_id: string,
        correct: boolean
      }
}
```

- `automaticity.value` 是原始自动性观测，不是平台判定。
- `trigger.correct=true` 为正确触发，`false` 为误触发；两者都进入分母。
- 本工具不接收“已平台化”“已形成”“应复活”等判值字段。

**出参**

```text
{
  event_id: string,
  revision: integer,
  duplicate: boolean,
  observation_kind: "automaticity" | "trigger"
}
```

### 6. `habit_read_state`

读取物化投影，不触发结算、不执行 routine、不补算缺失历史。

**入参**

```text
{
  routine_id?: string,
  cue_id?: string
}
```

均空时读全部投影；提供不存在的主键报 `UNKNOWN_ID`，不静默返回空习惯。

**出参**

```text
{
  revision: integer,
  cues: [
    {
      cue_id: string,
      kind: string,
      spec: object,
      note?: string,
      enabled: boolean
    }
  ],
  routines: [
    {
      routine_id: string,
      repetition_count: integer,
      automaticity_observations: [
        { value: number, scale?: string, occurred_at: string }
      ],
      automaticity_plateau: {
        status: "unjudged",
        observation_count: integer
      },
      trigger_total: integer,
      trigger_correct: integer,
      trigger_false: integer,
      trigger_precision: number | null,
      false_trigger_rate: number | null,
      reward_revision: integer | null,
      weights: object | null,
      last_event_id: string | null
    }
  ]
}
```

固定判点：

- H′1：有效非重复 routine 事件数。
- H′2：保留原始自动性序列，`automaticity_plateau.status` 当前恒为 `unjudged`，不发明阈值。
- H′3：`trigger_total>0` 时为 `trigger_correct/trigger_total`，否则 `null`。
- H′4：`trigger_total>0` 时为 `trigger_false/trigger_total`，否则 `null`。

### 7. `habit_read_entries`

承替旧前缀读取，用于历史兼容、审计和排障，不作为形成投影的替代品。

**入参**

```text
{
  prefix: string,
  limit?: integer,
  cursor?: string
}
```

**出参**

```text
{
  entries: [
    {
      entry_key: string,
      entry_kind: string,
      occurred_at?: string,
      payload: object
    }
  ],
  next_cursor: string | null
}
```

`payload` 可以包含条目正文，但只存在于此显式数据返回中。读取顺序必须稳定，分页不得重复或漏项；非法游标报 `INVALID_ARGUMENT`。

### 8. 守恒工具边界

`thermo_audit`、`thermo_settle(close)` 的名称和职责保持不变：

- habit 工具不得修改 `Φ/R/D/U` 或 `T/R/A`。
- reward 权重、自动性观测和触发比例不得送入守恒核充当判值。
- 守恒结算失败不能由 habit 投影“修补”；habit 写入失败也不能借 `thermo_settle` 伪成功。
- 两侧可以通过同一调用的审计上下文相互引用，但不能互相

### §三.2 呼5·收束（T3 三构件落位＋T4 同构边界＋细节算法＋两域终对表）

## 一、T3：三构件插件域落位定案

**1. CueRegistry／habit_cue_register**  
条目字段族固定为：`cue_id、tenant/scope、cue_type、schema_version、match_spec、match_digest、declared_at、enabled、source_principal、revision、event_id、occurred_at`；可附过期条件与静态标签，但不保存可拼入注入通道的提示正文。登记仅建立可引用身份，不创建调度、不产生 routine、不调用 executor。匹配协议只生成带 `cue_id、match_evidence_ref` 的候选项，由后续显式发生记录确认。

**2. RoutineLedger／habit_routine_append**  
条目字段族为：`habit_id、routine_id、cue_id|null、match_result∈{correct,incorrect,non_cue}|null、payload、cause_ref、logical_time、event_id、occurred_at、revision`；载荷仅存账本案。`repetition_count` 由 FormationProjector 原子投影，不由客户端传入。非空 `cue_id` 必须存在；`non_cue` 不得伪装成已登记 cue 的正确触发。

**3. RewardAllocator／habit_reward_set**  
版本条目字段族为：`habit_id、reward_version、weights、routine_ref|null、expected_revision、revision、writer_principal、event_id、occurred_at、supersedes|null`。只追加配置版本，不改写历史回馈，不代表已发放奖励，不写守恒核，不映射 T/R/A；有限非负权重，和为 0 仅表示无塑形权。

**统一绑定：**三构件写入前均校验共享 `habit_context` 根部及 `habit_context_present/shared/habit_text_empty`；phantom_limb 双象注位和 dual_presence 四键是写入有效性的前置条件，两象均绑定、双区分且双在场，缺项即 `DUAL_BIND_INVALID/CONTEXT_INVALID`，禁止单绑补写。工具返回与账本行使用同一象注位，不另建身份源。

**H′内嵌：**H′1 在 routine 原子投影；H′2 由 habit_observe 的 automaticity 时序按 `Δrep/Δt` 计算，无有效区间返回未定义；H′3、H′4 由 routine 的 correct/incorrect/non_cue 分类累计，保留分子分母，分母不可用返回未定义。统一由 HabitTelemetry 输出，FormationProjector 独占形成投影提交。

**X4逐条：**四个注入通道仅承载协议标记、幻肢语义 `mass/cause/age` 和必要布尔状态；cue 的 match_spec、routine payload、reward weights 均可进入账本存储，并只能经显式读取/数据出参返回。回射行仅回显 id、revision、重复状态、计数或审计引用，**0 条目正文、0 match_spec、0 权重级联成文本**；读取结果永不拼接进注入通道，错误诊断亦然。

## 二、T4：同构边界、差异面及门控定案

**同构共用判点 schema：**事件信封、幂等/冲突规则、revision 与错误码族、habit_context 三键、双象双绑四键约束、cue/routine/reward/observe 的语义分类、H′1—H′4 公式及未定义规则、append-only/重放幂等审计要求、`gaps[]` 和成对评测字段。共用的是规范与一致性测试向量，不是跨域对象、数据库或推导代码。

**插件域自洽实现：**HabitEventStore、CueRegistry、RoutineLedger、RewardAllocator、FormationProjector、HabitTelemetry 均独立落地；甲域 Carrier/Reducer/Tape 只作对表。乙域不得通过甲域回放生成自身状态，也不得把投影反写成甲域载体。两域可引用彼此审计哈希，但不共写事务、不互派生状态。

**与近邻的本质差异：**Automations/Hooks、周期 nudges 的落点是“到条件后做动作”；本架构登记动作条件、记录惯行、版本化回馈并观测形成过程，**登记≠调度≠执行，回馈≠完成，重复≠已自动形成**。procedural memory 可作为 routine 内容位置，却不自动获得 H′ 判值。executor 仍受独立执行门约束，FormationProjector 不触发任何外部行为。

**A28落位：**插件线至少执行“本轮冻结 diff→逐项消融（双绑、三键、幂等、H′、X4）→实现审计与红线审计双审→缺陷修复后整组重跑→逐轮收敛记录”。每轮保留输入/产物/测试/审签哈希；未闭合项进 `gaps[]`，不得以通过他轮抵销。0 npm publish、0 tag、0 发布脚本执行，残余发布动作留 PI 亲裁。

## 三、乙域细节算法定案

### (a) cue（≤600字）
`register` 先校验信封、上下文与双绑，再规范化 `match_spec` 并计算摘要；同 id 同规范化载荷返回 duplicate，异载荷报 ID_CONFLICT。匹配采用显式版本化协议：精确键、结构化字段条件及声明式前缀/模式；禁止从 routine 正文反推 cue，禁止模型生成隐式触发器。候选须带 `cue_id、scope、protocol_version、match_digest、evidence_ref、logical_time`，越域、过期、停用或上下文不一致均不成候选。候选只入账，不调度、不执行。防误触发依靠登记时 scope、fulfillment 时显式分类及 non_cue 单独累计；不以提高阈值静默“修复”，H′3/H′4 永远保留原始计数。

### (b) routine（≤500字）
先验 event 幂等、因果引用、cue 有效性和双绑，再追加不可变事件；投影与事件在本地原子提交，失败整体回滚并报 STORAGE_ERROR。重放与在线共用确定性归约，只按 event_id 去重。习惯账与守恒账本物理/事务分立：只互记 `audit_ref/run_id`，不写 Φ/R/D/U、T/R/A，不借 settle 补写或伪成功。形成度仅由 repetition_count、automaticity 时序及触发分类观测；不设“已形成”客户端字段，不执行判死，不以缺失观测填零。

### (c) reward（≤500字）
`reward_set` 只追加配权版本：校验有限非负数、habit/routine 引用、expected_revision，再提交新 revision；旧版保持可审计。cue 仅可由具备该 scope 登记权的主体经 `habit_cue_register` 创建/停用；配权仅可由独立配权主体经 `habit_reward_set` 改写，二者默认分权，跨权须显式授权并审计。RoutineLedger、Projector、Telemetry、observer、executor 均无权改配权；历史例行不能反向改权。权重是塑形配置而非已有奖励事实。事件、权重、writer 信息可存储并按请求结构化返回；四注入通道与回射行只给版本号、状态和审计引用，0 权重文本化、0 routine 正文、0 诊断回注。

### (d) 两域终对表（≤600字）
| 同构共用构件/规范 | 同构异实现构件 | 域独有构件 |
|---|---|---|
| 事件信封、幂等冲突、revision、错误码、双绑四键、context 三键、H′公式、审计互引、成对评测与 gaps | CueRegistry／RoutineLedger／RewardAllocator／Telemetry；甲 FormationReducer↔乙 FormationProjector；甲 HabitEventTape↔乙 HabitEventStore | 甲：Carrier、伪三进制状态、logical_time 归约、训练只读双流、ES4、穿孔纸带；乙：六工具公开面、read_state/read_entries、稳定分页、reward_set 乐观并发、executor 适配 |

**补钉位：**①配权主体与 scope 的具体鉴权映射；②存储后端、事务隔离及跨投影崩溃恢复实测；③match_spec 可扩展类型与兼容版本表；④游标容错、保留/删除和隐私策略；⑤H′自动性采样窗及评测阈值，当前证据不足，不设形成判值；⑥甲乙跨版本一致性向量、故障注入与性能证据；⑦SOTA 对比尚无外部实测，禁止宣称优越；⑧发布残余域归 PI。

## §四 kimi 代决逐条索引（执行席机械抽取·0 释义·全票面以 §二/§三 verbatim 为准）

| 域 | 条 | kimi 决定（一句话转录） | 源位 |
|---|---|---|---|
| 甲 | 甲-1 总架构 | transformer 外·事件驱动·五层单向归约＋执行回馈闭环（伪三进制状态承载→cue/routine/reward 协议→形成动力学归约→双绑适配与执行门→穿孔纸带沉积）·对主干只读观察无参数回写 | 呼1 T1 |
| 甲 | 甲-2 模块切分 | 七模块 HabitStateCarrier/CueRegistry/RoutineLedger/RewardAllocator/FormationReducer（唯一状态迁移提交者）/HabitTelemetry/HabitEventTape·守恒账本不在七模块内·「空壁织构」不启用 | 呼1 T2 |
| 甲 | 甲-3 双绑接口 | dual_presence 原四键完全不变＋habit_context 共享根部（仅结构化引用）＋新校验键 habit_context_present/shared/habit_text_empty·守恒核零触·只读引用 | 呼1 T3 |
| 甲 | 甲-4 H′ 四件算法 | 统一「追加观测事件＋物化索引」·event_id 幂等·已提交 routine 事件为更新边界·只读原始计数/两态/时序·0 阈值·比率分母不可用返回未定义留原始分子分母 | 呼1 T4 |
| 甲 | 甲-5 归约循环 | 事件验收（幂等/因果完整）→确定性归约→原子提交（提交日志）→遥测挂钩·logical_time 逻辑时钟·两象投影单源 | 呼2 T1 |
| 甲 | 甲-6 持久化事务 | HabitEventTape append-only 事件 schema＋事务落盘方案（直 append 与 tmp+rename 取舍）＋崩溃恢复＋重放幂等＋三段哈希核 habit 域对应 | 呼2 T2 |
| 甲 | 甲-7 训练/推理行为 | 训练步内只读观察口（step 结束且权重校验后方提交）＋**双流分立**（训练流/habit 流·run_id+step_id 关联不共写事务）＋ES4 触发即停段关观察口与 executor·冻结 Carrier/Reducer/Reward·仅追加终止审计禁提交禁续跑禁回滚伪造 | 呼2 T3＋呼3 T3 补 |
| 甲 | 甲-8 成对评测 | 预注册成对清单（pair_id·四 hash·基线恒等路径）—B8 三段串接行使序（改写/注入→重载/恢复→评测/拉回·J4→J3/B7 序·ka_diff=0·失败即停不覆盖原始失败记录）—J/H′ 全量判值不加权不平均—只读旁证（wm-patience/守恒残差/训练曲线只记读数）—七缺口固定登记（gaps[]·三处同步·不设阈值不零填充）·J5/J6 判式定义引用缺口如实登记 | 呼3 T4 |
| 乙 | 乙-1 总架构 | 五层单向架构（协议双绑层—习惯事件账本层—三构件层—形成投影层—MCP/执行适配层）·preview.16 不推倒重写·保留/冻结/新增/承替改名四面划分·X4 边界定＝注入通道 0 条目内容 vs 账本存储/显式数据返回可含·读取结果永不拼入注入通道 | 呼4 T1 |
| 乙 | 乙-2 工具面 | 公开面＝六 habit 工具（habit_cue_register/habit_routine_append/habit_reward_set/habit_observe/habit_read_state/habit_read_entries）＋两守恒工具不变·event_id+occurred_at 信封＋revision＋错误码族八形＋write_entry 退出公开面降内部适配器·read_entries 承替·不设 habit_delete/阈值判成/反解补造工具 | 呼4 T2 |
| 乙 | 乙-3 三构件落位 | cue/routine/reward 逐构件条目字段族＋工具入口映射＋dual_presence 四键为写入有效性前置＋H′ 内嵌位（H′1 routine 原子投影/H′2 automaticity Δrep/Δt/H′3·H′4 correct/incorrect/non_cue 累计留分子分母）＋X4 四注入通道逐条落实（回射行 0 条目正文 0 match_spec 0 权重文本化） | 呼5 §一 |
| 乙 | 乙-4 同构边界 | 同构共用＝事件信封/幂等冲突/revision/错误码/双绑四键/context 三键/H′ 公式/审计互引/成对评测与 gaps（共用规范与测试向量非跨域对象）·自洽实现＝乙六构件独立落地（甲 Carrier/Reducer/Tape 只作对表·0 互派生 0 共写事务）·差异面＝登记≠调度≠执行·回馈≠完成·重复≠已自动形成·A28 门控落位（冻结 diff→逐项消融→双审→整组重跑→逐轮收敛·0 触发布动作） | 呼5 §二 |
| 乙 | 乙-5 细节算法 | cue（版本化匹配协议·禁从 routine 正文反推 cue·禁模型生成隐式触发器·不以提阈值静默修复）/routine（先验后追加·投影与事件本地原子提交·习惯账守恒账物理事务分立互记 audit_ref/run_id）/reward（只追加版本·登记权与配权分权默认分立跨权显式授权审计·权重系塑形配置非奖励事实） | 呼5 §三 |
| 乙 | 乙-6 终对表 | 同构共用/同构异实现/域独有三列对表＋补钉位八条（鉴权映射/存储后端实测/match_spec 类型表/游标与隐私策略/H′ 采样窗与阈值〔证据不足不设形成判值〕/跨版本一致性向量/SOTA 对比无外部实测禁宣称优越/发布残余域归 PI） | 呼5 §四 |

## §五 实施面候选列单（只列不行使·0 本窗行使·实施窗候主控编排·0 create_task 0 edit_task 0 预跑）

| # | 实施候选位 | 承 kimi 决定 | 域 | 界注 |
|---|---|---|---|---|
| 实-1 | 0.6B habit 层七模块实施候选（HabitStateCarrier 等七件·FormationReducer 单提交点·habit_context 三键校验器） | 甲-1/2/3 | 需卡/案头分列（结构面案头可预演·行使面候机1 重开令〔B2〕·现三机关机态） | 0 值面 0 阈值·PR_MGD 系候选续编域 |
| 实-2 | HabitEventTape 事务落盘候选（tmp+rename 事务形·候改进位在录兑现候选） | 甲-6 | 案头 | 直 append 现行形 0 动·改造候选 |
| 实-3 | 训练双流遥测与 ES4 联动实施候选 | 甲-7 | 需卡（行使面） | 全量点火 0 擅行候 PI·冒烟帽沿 |
| 实-4 | 成对评测协议实施候选（pair_id 清单＋B8 三段＋gaps[] 三处登记） | 甲-8 | 需卡/案头分列 | J5/J6 判式定义引用缺口候 PI |
| 实-5 | 插件 preview.17 candidate 实施候选（六构件＋六工具＋信封契约·write_entry 内部适配器化·habit_read_entries 承替） | 乙-1/2/3 | 案头 | 0 commit 0 push 0 publish 0 tag〔A.4·PI 亲裁残余域〕·preview.16 candidate 位 0 触 |
| 实-6 | 插件 A28 门控实施候选（冻结 diff→消融→双审→重跑→收敛台账） | 乙-4 | 案头 | 发布前门控形制·发布动作本身 PI |
| 实-7 | 甲乙共用一致性测试向量集候选 | 乙-4/6 | 案头 | 补钉位⑥ 域 |

## §六 与 P1–P8 差集对位注（执行席机械对位·0 释义·差集如实列）

| P | P1–P8 在册候选 | kimi 主决对位 | 差集注 |
|---|---|---|---|
| P1 | 双绑承载位注位候选（probe_c/d 影子装载·固定 `c6328150`） | 甲-3＝dual_presence 四键完全不变＋habit_context 扩展·呼1 T1/3 复用同一 envelope 同一 phantom_id | **同向承替**（P1 影子装载行使面已由魔改实践窗/打磨窗 J-D1 PASS 兑付在录·kimi 决定系其架构定面化·非替代） |
| P2 | 判点修复行使序（门核→补丁三前置→J4→J3/B7） | 甲-8＝B8 三段行使序内嵌 J4 边界卷先行→J3/B7 主卷·失败即停不覆盖 | **同向吸收**（P2 序被甲-8 收编·0 冲突） |
| P3 | 试训练形态候选（短窗探针式续训·B1resume 对照·best_step 0 预断） | 甲-7＝训练双流分立＋ES4 联动；甲-8＝wm-patience 只记读数·B1resume 对照呈现 0 预断 | **同向吸收**（数值域 C3 形消费＝打磨定稿 §二六条款·kimi 呼内承引不改判） |
| P4 | benchmark 行使面候选（机械回归位＋缺口七维登记） | 甲-8＝J/H′ 全量判值＋七缺口固定登记三处同步 | **同向扩展**（P4 缺口七维→gaps[] 机制化·kimi 增「三处同步登记＋不零填充」形态） |
| P5 | 抽象容器对位候选（甲读候选表·两读并行留痕） | 甲-1/2＝容器四层挂靠（伪三进制/穿孔纸带/河道·守恒账本不入七模块）·「空壁织构」不启用 | **同向沿承**（两读并行留痕建议 0 撤·容器裁定权 PI 0 变·kimi 未启用待确认映射） |
| P6 | V5-exec 域谱系核候选（三段哈希＋B8 适用性） | 本窗 kimi 代决 0 触 V5-exec 域（源料域＝preview.16 candidate＋幻肢双绑面＋habit-layer 方向·任务书域界） | **域外如实注**（P6 仍候选态·V5-exec 谱系核不在本窗代决域·0 擅扩） |
| P7 | 最小闭环行使序候选（七段形态） | 甲-8＝成对评测协议（预注册清单—B8 三段—判值—旁证—gaps） | **同向重构**（P7 七段→甲-8 协议化·七段位逐段对应可对表·kimi 增 pair_id 与 gaps[] 位） |
| P8 | kimi 候改进位七项 0.6B 先行（映射值域预检/事务落盘/pin 联锁/provenance 台账/边界规则/容器严格性预检/transformers CPU 补证） | 甲-5/6/8＝事件验收幂等/事务落盘/三段哈希链·乙-2＝错误码族 fail-loud | **同向吸收**（七项工程控制散布于甲-5/6/8 与乙-2·transformers CPU 补证窗 0 触〔非本窗域〕·候选态沿） |

**差集总注**：kimi 主决对 P1–P8 全数同向吸收或承替 0 反转·增量位＝habit_context 共享根部三键（甲/乙）/FormationReducer 单提交点/六工具信封契约/登记≠调度≠执行差异面/A28 门控插件落位/补钉位八条——增量位均系源料域内架构化（0 越域 0 编造域外构件）·全候选态候 PI 一行采认。

## §七 疑义位与如实注（0 兜底 0 释义·一行即裁候 PI）

1. **H′ 编号复用漂移（疑义位如实并列）**：呼1 T4 之 H′1–H′4＝形成动力学口径四件（重复计数/自动性平台/触发精度/误触发率）；呼3 T4 §3 之「H′1–H′4」＝成对评测核验四件（双绑与执行门/形成迁移唯一性/主干隔离/沉积与恢复）——两处编号复用而名实异·kimi 应答内术语漂移·执行席 0 释义 0 归并·verbatim 并列在件·归并与否候 PI 一行。
2. **呼账口径两义**（§一·甲读行使·勘正权 PI）：甲 共讨位计 5/5 probe 另计／乙 全呼计 6 超面。
3. **截断两呼形态**（c2/c4 finish=length）：截断面 verbatim 全录 0 补写·补段/收束呼闭环行使＝「同任务窗内呼序重整」形态·是否另计呼位两义并注（甲 计入 5/5 共讨位·乙 属止损修正不另计）——候 PI 勘正。
4. **聚合形如实注**：c1/c2/c4 resp（probe/c3/c5 同）＝SSE 流聚合等价 JSON（call_driver_v2 执行席聚合形·aggregation_note 在件）·非原生单 JSON——指纹以盘面聚合件为准（如实注·与原生 resp 单件形态差如实录）。
5. **preview.16 承引基面**：任务书承引 `c541f93`（memory→habit 改名代际）·盘面 alice 分支现行 HEAD `d712de0`（README 英文窗增量·幻肢面/工具面 0 触）·`c6328150`（覆盖式 README 代际·kimi 第 61 例固定基面承引沿）——三值沿革如实并列·基面择定候 PI 一行（kimi 源料以幻肢面结构为据·三值幻肢面逐位同）。
6. **域界如实注**：本窗 kimi 代决域＝甲（P1–P8＋habit-herald 战略升级面＋preview.16 双绑架构面源料域）＋乙（preview.16 candidate＋幻肢双绑面＋habit-layer 方向源料域）·V5-exec 域/35B 域/发布域/点火域/值面钉定域 0 触（P6 如实注 §六）·实施面只列不行使（§五）。

## §八 纪律自查

- **案头外呼域** ✓：0 开机 0 GPU 0 SSH 机面 0 电源·五机 0 触（机1/机2/新机/A机/35B）·0 commit 0 push 0 npm publish 0 tag·rev4.18 FREEZE 0 触
- **凭据红线** ✓：kimi URL/KEY＝PI 1213 19:01:32 真源帧群史回捞·env 启动注入→行使→unset 闭环（v1 形 cmdline 暴露窗如实录 §一·进程亡即消·呼毕 0 残留进程核）·v2 形 cmdline 0 凭据面·0 落盘 0 复述 0 回显·证据域 rg 扫检 0 真值
- **0 编造** ✓：指纹/呼账/token 数/时戳全部落笔前实算（§一 表 13 件）·kimi 应答 verbatim 机械注入（脚本径·0 擅改 0 兜底 0 释义）·疑义位/截断面/失联态如实录 0 掩盖
- **0 值面 0 判点擅钉** ✓：全件形态层·kimi 决定内 0 阈值 0 常量值（其「和为 0 仅表示无塑形权」等系结构语义非值面钉定·值面权 PI 沿）·实施面只列不行使
- **0 擅建定时〔A20〕** ✓：今 0 建 0 删·轮询系窗内行使轮非定时
- **kimi 外呼只此窗域** ✓：probe＋共讨 5 呼全此窗域·上限届满即收束·0 越域外呼
- **append-only** ✓：本件＋回执两件新立·底本件/GOAL/README/他席件/插件仓 0 触
- **0 自嵌** ✓：本件自指纹定稿后实算随回执/群讯呈报·0 内嵌｜**显式席名** ✓

—— 爱丽丝-算法架构师｜2026-12-14 00:0x 窗开–00:3x 代决毕定稿（Asia/Shanghai）｜kimi主决架构设计窗（order4）｜probe 200＋共讨 5/5 恰满·甲乙两域定案全录·挂起征 2 试＋超时修正 1 试如实录·0 烧｜定案效力＝追认攒批候 PI·翻案权 PI｜K2 先落盘后群讯·发群恢复正常径｜审定＝主控验收位
