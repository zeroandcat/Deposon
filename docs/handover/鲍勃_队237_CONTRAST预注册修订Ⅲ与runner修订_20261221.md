# 鲍勃_队237_CONTRAST预注册修订Ⅲ与runner修订_20261221（队237·K1·第 320 例）

> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7·显式席名·实验执行席·预注册修订位＋runner 修订位席侧行使〔A.47〕）｜窗＝队237 PR_CONTRAST 预注册修订Ⅲ＋runner 修订Ⅲ＋CPU 干跑＋双审问单窗（order1·纯案头·0 机面动作）｜接令 2026-12-21T19:54:45+08:00｜窗域＝`agents/6af676c5ba1be9017e5fe8c7/win_rev237_20261221/`（MANIFEST 在档·含值脚本 0 入）｜任务书＝[修正·PI 1221 19:33 帧兑付] 版（主控·Workflow 2）。

## §一 一行结论＋规划面估时外推表

**判达＝达（[修正] 版判达口径六项全落盘）**：修订Ⅲ runner `run_pr_contrast237.py`（`f775ef05d5ae2d52`/734·底本 236 `bb0b5d8e7bbaab62` 原件 0 触）＋CPU 干跑全绿（T1–T12＋纯函数 20/20＋236↔237 确定性回归 25/25）＋执行书 [修正] §六（M7–M10·前缀恒等）＋双审回单（kimi 腿 3 呼·完整回单 1）＋K1。**预注册修订Ⅲ＝0 新立（0 值面变更）**：定稿件 `ef1fff149024c959` 0 触·探针 50／温度集 {0.3,0.7,1.0}／采样 4／9 态全量维持。**修订对照表＝无值面改动**（§二）。

> **人话**：按 PI 19:33 帧的读法，硬帽只管点火前——机器开着、门过了、有东西可跑就点火，点着之后跑完这一项为止，不因为剩余时间不够而中途停。所以这一窗不再压缩实验规模，只改 runner 的三件工程事：每个状态读完立刻存盘；被 Ctrl-C 或 kill 时能正常收尾留档；超时只记录不中断。真卡耗时如实外推：九个状态线性下界约 93 分钟，比典型点火余量（约 56 分钟）长——现在这是「知情」而不是「不点火」的理由。

**规划面估时外推表（[修正] ①·依据＝队233 真卡下界·线性外推·0 缩编 0 目标压缩）**

| 段 | 单位耗时（真卡实测·来源） | 数量 | 外推 | 备注 |
|---|---|---:|---:|---|
| 点火→训练开始（启动/钉定核/模型加载） | ≈35 s（队233 §四 18:54:02→18:54:37） | 1 | ≈35 s | 含在 T_FIRE 之后 |
| 训练面（A0/A1/A8×S=30） | 20 seed 共 ≈94 s（队233 §五） | 1 | ≈94 s | 队233 实跑完成 |
| 对照系态读数 | **≥607 s/态**（base＝最短态·607 s 时未完成） | **9 态** | **≥5,463 s＝≥91.1 min** | 每态 50 探针×14 次生成×32 token；注入态（B_M/B_C/B_ALL）上下文更长→实际只会更长 |
| 预检（PREFLIGHT·点火前） | ≈7 s（队233 §三实锚表） | 1 | ≈7 s | 点火前规划面 |
| **合计（点火后·下界）** | | | **≥5,592 s≈93.2 min≈1.55 h** | GPU 在用≈1.55 h×2.18≈**3.39 元**（下界）·修订件 §七「≈0.15–0.35 h」预估作废（偏一个量级·队233 定谳） |

- 对位：队233 点火时硬帽余量 3,379 s≈56 min → 按下界将越帽 **≥37 min**；[修正] 读法下此为规划面知情项，0 作准入闸、0 作中止触发。上界不可证（注入态耗时未实测）→ 如实列「仅下界」。
- runner 内规划面件 `budget_projection.json`：首态实测后滚动均值外推（仅首态时标「读数耗时下界」·多态后标「非上下界启发估计」）·机器可检 `authoritative_for_admission/stop/statistics=false`。

## §二 刷新再认＋修订对照表（0 值面变更）

- 19:55 磁盘实读：GOAL v3.58x `c78d7140578a52df`/86 行·README `c8c23e1dfa2a8ceb`/136 行（窗末 20:17 复算同值·**两本 0 触**）·本地盘 overlay 100% 余 219 MB（每步落盘前 df 核·窗末 210 MB）。
- 令源件（本窗复算全合任务书）＝主控队233 验收回执 `589caceb52d80e17`/33（§三.2 耗时机证·§三.4 设计位两项·§四② 编立）｜队233 K1 `579c81e2fcecf083`/97｜PI 1933 帧存 `bcfea2a03ee416e2`/16（原文 verbatim「卡链了，此外硬帽读法不是已更新为点火后不计吗？毕竟已非空转」·凭据族 0）｜runner 底本 `bb0b5d8e7bbaab62`/640｜定稿件 `ef1fff149024c959`/151｜执行书 [队236 修正] `6ea32fe9773a46e4`/58｜包 MANIFEST（窗前）`5a761ec842164cae`/421｜队232 K1 `58fba4c70a6e5578`/184｜主控队236 回执 `fcd524040b7ec41e`/40｜队233 窗域 MANIFEST `a4c7f4d9dd992884`/84。

| 项 | 前值（定稿件 ef1fff149024c959） | 新值 | 理由 |
|---|---|---|---|
| 探针数 N_PROBE | 50（全集·生产子集＝fail-loud S7） | **50（0 变）** | [修正] ②：值面 0 缩编·PI 19:33 帧作废「2.0 h 窗为硬约束」前提 |
| 温度集 | {0.3, 0.7, 1.0}（T_MAIN=0.7） | **同（0 变）** | 同上 |
| 采样数 N_SAMP／top-p／top-k／块长／max_new | 4／0.95／4／128／32 | **同（0 变）** | 同上 |
| 态集 | 9 态（base/A0/cell_off/cell_on/sham/B_M/B_C/B_T/B_ALL） | **同（0 变）** | 同上 |
| 判死线/等价界/门限 | 定稿件 §3.2/§四 | **0 新造 0 放宽** | 值面 0 改·统计功效面 0 变 |
| 预注册件 | 定稿件 `ef1fff149024c959` | **0 触·修订Ⅲ件 0 新立** | K1 如实注：0 值面变更·修订对照表＝无值面改动 |
| **唯一变更面＝判死线② 的 runner 执行形**（席侧钉定·理由如实录·判定面呈主控〔A.45〕） | 硬帽/wall 越界→运行中中止（受阻存档） | 点火前＝余量规划面如实列（原两处「0 点火」闸改 log）／运行中＝登记 0 止损／**disk 2 GB 闸维持 fail-loud**（写盘保护·非帽/余量类） | PI 11:51:04＋19:33 帧「点火后不计」·**如实注**：定稿件 §四② 文字面仍列「预算闸 90 min／开机窗硬帽」而件 0 触→文字面与 runner 行为分界以执行书 §六 M8 为准·是否需预注册文字同步＝候主控 |

## §三 runner 修订Ⅲ：diff 台账＋R1–R14 落码位对表

生成链＝`patch_runner237.py`（E1–E14·首稿 `8d5c562aeabc4ef4`）→`patch_runner237_v2.py`（E15–E18·双审回单最小修补·终稿 `f775ef05d5ae2d52`/734）·两脚本逐条 old 串唯一命中断言·完整 diff＝窗域 `runner236_to_237.diff`（`d6e7e51a6adfb76a`·9 hunk）。

| 编号 | 面 | 236 行→237 行 | 内容 |
|---|---|---|---|
| E1 | 头注 | L2→L2–11（终稿） | [队237 a/b/c/d] 段新增·236 头注原文承录 |
| E2 | import | L39→L48 | 增 `signal` |
| E3/E5 | 硬帽推导/余量自检 | L105／L241–242→L114／L300–302 | 「未钉定→0 点火」「余量＜600 s→0 点火」两闸改规划面 log〔c 改形〕 |
| E4 | PURE SECTION | L133–138→L142–206 | `budget_check` 硬帽/wall 改 `_budget_note` 登记（disk 闸保留）；新增 STATE_ORDER/STATE_TIMES/OVERRUN/_budget_note/_projection/dump_atomic/write_projection/_write_state/_write_manifest |
| E6 | 出口件守卫 | L239→L298–299 | 增逐态目录/规划面件在档即拒启（同一守卫） |
| E7 | 出口 | L248–257→L308–344 | `_archive_once` 幂等（锁＋完成 Event）＋`_archive_body`＋`_signal_exit` 处理器（SIGTERM/SIGINT→线程归档→`os._exit(128+signum)`·try/finally 必退） |
| E8 | watchdog | L259–263→L346–351 | 越界 interrupt_main 中止→一次性登记＋规划面刷新（0 中止） |
| E9 | read_state | L513–525→L601–617 | 态计时＋每态读毕原子落盘＋MANIFEST＋规划面刷新 |
| E10/E11 | 全量件/run_summary | L542–546／L632→L636–641／L724–727 | 增 `states_manifest`/`state_times_s`/`budget_projection`/`signal_exit`/`mid_run_budget_stop` 登记键（判据键 0 改） |
| E12–E14 | 文案 | 头注/budget_check/run_summary | 「0 mid-run stop」限定为预算/帽类〔kimi Q3〕 |
| E15–E18 | 二遍修补 | — | 重复信号等待首次归档完成＋出口线程必 `_exit`〔Q2-7/Q2-2〕；出口归档重建 MANIFEST＋run_id 核〔Q1-1〕；规划面件 estimate_kind/bound_type/authoritative_* 字段〔Q4〕 |

**R1–R14 落码位对表（0 回退直证）**：PURE 六函数体 md5 逐函数同值（four_cond 30a45828／tost 71e93124／a_equiv bb999be4／label_of 7e924709／bm25_scores 7b0061ef／build_ctx cc6c872d·236＝237）；统计段（`# ---------- 统计`→`# ---------- A.55`）diff 空；训练段 diff 空；落码位行号平移（236→237·终稿）＝R1 甲 `passed` L590→L682／`held` L591→L683·判死触发候选行 L596→L688·R2 甲 label_of L187→L246（地板守卫 L575→L667）·R3 甲 I2_ONLY_ARMS L568→L660·R4 乙 TAU_APPLICABLE L63→L72·R5 甲 paired L141→L200·R6 甲 tost L171→L230·R7 甲 G0_sham L578→L670·R9 甲 SEED_INVARIANT L481→L569·R10 a_equiv 调用 L583→L675·R11 甲 bm25_scores L191→L248·R12 甲 `_TAU_FILE` L212→L271·R13 T_MAIN L64→L73·R14 EXIT_FILES 17 项 L234→L293／S7 L311→L399／出口件齐核 L638→L732·B_T 全量件 nll/js 置 None L541→L632。值面常量 L56–L66→L65–L75 逐字同。**确定性回归（kimi Q6-1 采纳）**＝同模板同 profile 下 236 产物（dryrun236/here_T1）对 237 产物（dryrun237/here_T1）`contrast_readings.json` states＋7 键、`contrast_stats.json` 全 17 键逐键 sha 同值（`tests237/regress237_vs_236.py`→`REGRESS237 PASS 25/25`·窗域 `regress237_vs_236.log`）。

## §四 CPU 干跑矩阵（`tests237/summary.txt` `e652e7072e9ffaf4`·tiny 桩模型·0 下载〔PI 2332〕·冒烟登记态 0 作判死读数引用）

先钉后跑〔C.10〕：干跑预登记 `干跑预登记_PRCONTRAST237_干跑_20261221.md`（`98d4bbfed8841440`·mtime 19:58:56）＜ runner 首启 19:59:07（runner mtime 硬核过）。

| 判点 | 测试 | 结果 |
|---|---|---|
| J1 启动链通＋回归 | T1 全链 | rc=0·RUN_DONE·必要臂出口＝队236 T1 同值（B_ALL/B_M/B_C 分离·B_T 未决） |
| J2 逐态落盘可见 | T1/T2/T6/T12 后检 | 9/9 `state_*.json`·MANIFEST sha 复算 9/9 OK·`single_run=true`·B_T 件 nll/js＝None（全量件同口径核合） |
| J3 信号出口 | T4 SIGTERM／T5 SIGINT（首态落盘后外部送达） | rc=143／130·台账 exit 事件 status=aborted·reason「信号 15／2」·`exit_reason=signal:15/2`·budget_log 在档（states_on_disk=1）·pin t1 conserved=True·0 DONE·已落件 manifest OK |
| J4 预算闸改形 | T2（硬帽 1 s／wall 1 s） | 仍 RUN_DONE rc=0·`overrun` 两项 true·`mid_run_stop=false`·run_log「[规划面] 已越…」2 条·中止行 0 |
| J5 规划面外推件 | T1/T2 | `state_times_s`＋`extrapolation`（estimate_kind／bound_type／projected_end_*／authoritative_*=false） |
| J6 判死线自检沿 | T3 坏指纹／T7 τ 错 sha／T8 钉定件漂移／T9 在档目录复跑／T10 信号中止后无授权复跑／T11 interrupt_main／T12 G0 占位 | rc=1 fail-loud×5（D2 守卫拒·t1 漂移停·出口件守卫停）·T11 rc=130（经 SIGINT 处理器出口·与 236 的 atexit 径不同＝预期）·T12 必要臂「未决」0 判死触发候选·T6 τ 文件读入 `tau_src_file` 入钉定面 conserved=True |
| J7 纯函数 | unit_pure237 | PASS 20/20 |
| 包 MANIFEST | 整跑 `sha256sum -c` 落临时件后计数 | **787/787 OK·非 OK 0**（`db1ad7793a00dff5`·前 420 行逐字保留·唯一变动行＝执行书 [修正]·本窗新增 366 行·窗域存刷新前副本） |

席侧自错 4 起（自诊即修·0 机面影响）：①首遍后检取台账末行·T10 向 T4 目录追加 blocked 事件后 KeyError→改取「exit」事件·矩阵本体 0 重跑（首遍汇总留窗域 `summary_firstpass_v1.txt`）；②Write 径产物 root 属主致 chmod/就地改失败→`mv` 副本替换（测试脚本/调用脚本/K1 本件三处·K1 一次成稿后仅行号勘正）；③kimi 呼 2 误以非流式发起后客户端即杀（§五）；④K1 首稿差异台账行号取自首稿版 runner→按终稿实測逐锚点勘正（本段）。

## §五 双审问单（A.31/A.48·工程修订面·值面挑刺位因 0 值面变更不设题）

- **本地 dsh 核**〔A.40〕＝CLI 在位（`~/.npm-global/bin/dsh`）·`--dump-default-config` 0 输出·沿队232 结论（kimi 承载不可达·0 新写配置 0 呼）→回退 teamorouter。
- **凭据径**〔A.17〕＝`kimi_call237.py`（窗域·0 含值）帧存 `PI_帧存_20261221_0002…令帧.md` L13/L14 行首精确正则各唯一命中→内存直通请求头·输出仅 `url_len=29 key_len=57 hits=1/1`·值 0 打印 0 落盘 0 argv·回显守卫断言过。
- **呼账（总呼 3/3·调用模名原名 kimi-k3.1-pro·0 换模 0 504）**：呼 1 非流式 HTTP 200 finish=stop·completion 119 tokens＝仅一句审查计划（`kimi_main1_resp.json` `39c0da6202793576`·不可用）→呼 2 同形制发起后客户端即杀（席侧自错③·0 回单·如实计呼）→**呼 3 SSE 流式 HTTP 200·finish=stop·178.5 s·completion 5,563 tokens·完整回单**（`kimi_main3_resp.json` `6e3b78ed3424534c`/22,489 B·verbatim 落盘·日志 `kimi_main3_log.json` `0d6f493e6fd24977`）。问单＝`quiz237_questions.md` `27fd2b6e71879480`（Q1–Q6＋完整 diff 附件 35,192 B）。
- **逐题读法（席侧·判定面呈主控〔A.45〕）**：

| 题 | kimi 结论（摘） | 席侧处置 |
|---|---|---|
| Q1 逐态落盘 | 部分达：MANIFEST 目录重建可自愈但被杀后不自动；**态内逐探针进度丢失窗口** | **达（粒度＝完整态·如实注）**·出口归档重建 MANIFEST＋run_id 核＝已修（E16）·态内 checkpoint／父目录 fsync＝候选（预注册修订位/工程后续） |
| Q2 信号出口 | 部分达：主线程卡原生调用时处理器延迟；出口线程异常不留 _exit；**重复信号抢先 _exit 截断在途归档** | **达（修补后）**：try/finally 必 `_exit`＋完成 Event 等待＝已修（E15）·残余（SIGKILL/OOM/断电/原生调用阻塞不覆盖）头注如实注·故障注入测试＝候选 |
| Q3 判死线/资源分界 | 基本自洽；「0 mid-run stop」文案过宽；disk 闸检查粒度/预写空间 | **达（文案限定 E18）**·disk 闸维持（机面写盘保护）·逐写盘前空间预检＋disk 闸测试＝候选 |
| Q4 规划面外推 | 仅首态＝下界·多态后非上下界；字段名易被误用为准入闸 | **达（E17：estimate_kind/bound_type/authoritative_*=false＋note）** |
| Q5 续跑语义 | 本版不续跑可接受且更安全；须钉清明细并列入预注册修订位 | **采认**：执行书 M9 已注（已读件＝留证·重跑新目录·续跑＝预注册修订位候选） |
| Q6 回归面 | 未见直接通路；须实测同输入逐键比对＋核 B_T 全量件口径 | **达**：`regress237_vs_236.py` 25/25 同值＋B_T 全量件/逐态件 nll/js 均 None 核合·「统计入口只接受完整 run」＝候选（runner 已有 DONE＋17 件齐核） |

## §六 呈主控位（0 自排·候选）

1. **判死线② 文字面同步**：定稿件 §四② 仍写「预算闸 90 min／开机窗硬帽」而 runner 运行中已改登记→是否需预注册文字修订（新立修订Ⅲ件仅改文字面·0 值面）＝候主控钉定。
2. **队238 条件件供料**：消费件＝`run_pr_contrast237.py`（`f775ef05d5ae2d52`）＋定稿件双钉沿＋执行书 §六；**未机证**＝(a)(b)(c) 三项仅 CPU 干跑验证·真卡逐态落盘耗时与信号出口仍待有卡窗首步核。
3. 候选（非本窗）：态内逐探针 checkpoint／disk 逐写预检与闸测试／信号故障注入矩阵／父目录 fsync／续跑议题。

## §七 指纹台账〔实算·落笔前〕

GOAL `c78d7140578a52df`/86·README `c8c23e1dfa2a8ceb`/136（窗始末同值·0 触）｜runner 237 `f775ef05d5ae2d52`/734（首稿 `8d5c562aeabc4ef4`/713）｜执行书 `58d9a9c2f5223db6`/76（前 9,248 B＝`6ea32fe9773a46e4` 恒等）｜包 MANIFEST `db1ad7793a00dff5`/787｜干跑预登记 `98d4bbfed8841440`｜prep `500343e5d8bdf556`｜run_tests237.sh `87c4225fcacf0e2f`｜summary `e652e7072e9ffaf4`｜post_check `e707effd1d90edac`｜regress `84faeb596b7902a1`｜unit_pure `9a3ee47ee13dfe2c`｜patch v1 `152a2d341cc57281`／v2 `327397bb5355a7d9`｜diff `d6e7e51a6adfb76a`｜kimi_call237 `fe6c51caf0195418`｜窗域 MANIFEST 见件。

## §八 红线自查

0 机面动作 ✓（0 SSH 0 开机 0 点火 0 下载）｜append-only ✓（底本 236/定稿件/干跑 236/tests236 0 触·执行书前缀恒等·MANIFEST 前 420 行逐字保留·K1 一次成稿）｜fail-loud ✓｜0 编造 ✓（指纹实算·干跑读数 0 入判死面·未跑/未机证项 0 填·kimi 呼 2 无回单如实计）｜凭据 0 落盘 0 回显 0 argv ✓（窗域全件凭据形扫检 0 命中·帧存件 0 开读全文）｜0 擅建定时 ✓｜C.12 ✓｜两本 0 触 ✓｜0 元对话 0 自称SOTA ✓｜df 每步先核 ✓。

——鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队237·第 320 例·2026-12-21 19:54–20:2x（Asia/Shanghai）
