# MANIFEST.md — 机1(:41995) habit-SOTA迭代轮2（habiter2_20261214）链毕小件读数拉回清单（B.12 提取式·三源对表·爱丽丝-算法架构师·2026-12-14）

- **窗**：机1链毕小件补拉＋有卡空载择断关机窗 `6b1ffe1b841a8b944c5f7e45`（order1 队头·卡时窗编立硬序首例〔README §三.1-B.8〕）＝呼1 22:46:51–22:47:12（双查前置＋补拉）＋呼2 22:48:44–22:48:55（行前双查复核＋卸腿 107408＋活日志终态再取＋关机）·SSH 2 呼 attempt1 均 OK·0 AUTHFAIL·呼3 余量未用
- **源域**：机1(:41995) `/root/autodl-tmp/runs/{habiter2_20261214,ablc2_20261214,watchdog_habiter2_20261214}/`（只读 sftp get＋sha256sum＋stat·机面源件 0 触改 0 删 0 移）
- **形制**：B.12 提取式＝清单先钉（sftp 递归枚举 42 件）→机面 sha256sum（pre）↔本地 sha256（post）↔size **三源对表**·逐件落盘前 LEAKSCAN（真值面＋形态系 0 命中）·失配即 fail-loud（本窗 **0 失配**）·拉回范围＝执行席回执 §四.4 余件族（0 擅扩）
- **总量**：**27 件**＝呼1 补拉 25 件 19,600,315B＋已落盘 2 件 21,913B（前窗 pull_20261214T222012 件 cp 并入·0 重拉 0 覆盖·机面独立 sha 补对达）；活日志 2 件呼2 终态再取 123,248B→125,084B；目录实占 19,627,762B（含本件＋MANIFEST.sha256）
- **MANIFEST.sha256**：27 行·sha256_16 `38f5299febb84829`〔实算〕·行式＝机面全径（自 runs/ 根映射 `sha256sum -c` 27/27 OK·本地重算逐位合）
- **机面现态**：**机1 已关机·卡释放回池（FIRE seq=1 22:48:51→TCP CLOSED 22:48:55→终核 22:49:25 维持）·重开权唯 PI【B2】**——本清单机面源自关机时点起滞留机面（候 PI 重开令）

## 一、拉回件全表（27 件·逐件 MATCH＝机面 sha(pre)＝本地 sha(post)＝size 三源逐位合·64 位全值见 MANIFEST.sha256）

| # | 远端路径（/root/autodl-tmp/runs/ 下） | size_B | mtime(+08:00) | sha256_16〔实算〕 | 来源 | 注 |
|---|---|---|---|---|---|---|
| 1 | ablc2_20261214/abl_console.log | 578 | 21:11:10 | `061f8e351167a177` | 呼1 补拉 | 3 行·末行 ABL_C2_ES4_HALTED kind=GRAD_CONSEC step=5 |
| 2 | ablc2_20261214/train/abl_summary.json | 380 | 21:11:10 | `d18edc01505d1e22` | 呼1 补拉 | 16 行·verdict ABL-C2-ES4-HALTED kind=GRAD_CONSEC halt_step=5（全文转录见回执 §四） |
| 3 | ablc2_20261214/train/training_stream.jsonl | 1,202 | 21:11:10 | `78affd76f3725871` | 呼1 补拉 | 5 行·四判据机械读出源（回执 §四） |
| 4 | habiter2_20261214/ckpts/ckpt_log.jsonl | 1,315 | 21:08:44 | `0952d41c043cd564` | 已落盘件 cp 并入 | 11 行·6 周期 ckpt 自录·机面独立 sha 补对达（前窗 size 同·sha 未对→本窗 `0952d41c043cd564` 合） |
| 5 | habiter2_20261214/fail1_archive/ckpt_log_fail1.jsonl | 316 | 20:24:38 | `6ea68d2436b4df78` | 呼1 补拉 | fail1 隔离归档（ES4_DISK 判死线行使实锚·§二.6 执行席回执） |
| 6 | habiter2_20261214/fail1_archive/train_iter_console.log | 1,693 | 20:25:42 | `4ea7c2282bd3ef68` | 呼1 补拉 | fail1 隔离归档（ES4_DISK 判死线行使实锚·§二.6 执行席回执） |
| 7 | habiter2_20261214/fail1_archive/train_streams/commit_profile.jsonl | 231,729 | 20:25:42 | `46ea574c52c33576` | 呼1 补拉 | fail1 隔离归档（ES4_DISK 判死线行使实锚·§二.6 执行席回执） |
| 8 | habiter2_20261214/fail1_archive/train_streams/habit_stream.jsonl | 134,034 | 20:25:42 | `699e65adf9ffe172` | 呼1 补拉 | fail1 隔离归档（ES4_DISK 判死线行使实锚·§二.6 执行席回执） |
| 9 | habiter2_20261214/fail1_archive/train_streams/iter_summary.json | 152 | 20:25:42 | `2dc974293f3ff27e` | 呼1 补拉 | fail1 隔离档·verdict FAIL_LOUD（152B） |
| 10 | habiter2_20261214/fail1_archive/train_streams/joint_index.jsonl | 164,142 | 20:25:42 | `11cf4a44922b7445` | 呼1 补拉 | fail1 隔离归档（ES4_DISK 判死线行使实锚·§二.6 执行席回执） |
| 11 | habiter2_20261214/fail1_archive/train_streams/shadow_tape.jsonl | 1,431,646 | 20:25:42 | `271e4f370a172c55` | 呼1 补拉 | fail1 隔离归档（ES4_DISK 判死线行使实锚·§二.6 执行席回执） |
| 12 | habiter2_20261214/fail1_archive/train_streams/training_stream.jsonl | 192,078 | 20:25:42 | `c03cca28c038c476` | 呼1 补拉 | fail1 隔离归档（ES4_DISK 判死线行使实锚·§二.6 执行席回执） |
| 13 | habiter2_20261214/train/commit_profile.jsonl | 1,877,491 | 21:08:30 | `ea29b8ba6e6998e6` | 呼1 补拉 | A-R2 构成表 |
| 14 | habiter2_20261214/train/habit_stream.jsonl | 1,083,786 | 21:08:30 | `3d4a24e00753ae0d` | 呼1 补拉 | habit 层双流 |
| 15 | habiter2_20261214/train/iter_summary.json | 5,249 | 21:10:47 | `20bfccd66c62d051` | 呼1 补拉 | verdict TRAIN-ITER-DONE·207 行·＝呼1 前转录面 `20bfccd66c62d051` 逐位合·C-R1 回填源 |
| 16 | habiter2_20261214/train/joint_index.jsonl | 1,318,893 | 21:08:30 | `261e48b5f873250f` | 呼1 补拉 | 联合索引流 |
| 17 | habiter2_20261214/train/shadow_tape.jsonl | 11,478,874 | 21:08:30 | `40b35f9bca9cc889` | 呼1 补拉 | 纸带锚 6,001 行·末行 proof.tape_tip_after＝summary tip 全值（机械对表合·全 tape 唯一 1 行） |
| 18 | habiter2_20261214/train/training_stream.jsonl | 1,545,448 | 21:08:30 | `96c1a04f06e6597d` | 呼1 补拉 | 逐步遥测 |
| 19 | habiter2_20261214/train_iter.py | 20,598 | 20:21:07 | `4d79bc9c16e4e26e` | 已落盘件 cp 并入 | 机面终态行使件＝本地原件 win_habit1 train_iter.py `4d79bc9c16e4e26e` 逐位合（补对达） |
| 20 | habiter2_20261214/train_iter_console.log | 8,466 | 21:10:47 | `44f8d07b4e4a51e0` | 呼1 补拉 | 69 行·末行 TRAIN_ITER_DONE steps=6000 |
| 21 | habiter2_20261214/waiter2.log | 410 | 21:11:15 | `d0b818d08edcf31b` | 呼1 补拉 | 8 行·＝转录面 `d0b818d08edcf31b` 逐位合·CHAIN-DONE-MARK 21:11:15 |
| 22 | watchdog_habiter2_20261214/machine_state.log | 25,139 | 22:48:39（终态） | `c5b74111a59df815` | 呼1 快照→呼2 终态 | 活日志·呼2 终态再取（卸腿后静态·机面 sha＝本地·147 行）·呼1 快照 24,829 B sha16 98ad220065e9ae73＝终态前缀 ✓（快照留证 win_habiter2_20261214/pull1snap_*） |
| 23 | watchdog_habiter2_20261214/state/chaindone_body.txt | 219 | 21:11:14 | `fc03608c4880f165` | 呼1 补拉 | 事件响应体（非凭据·自含）·与 dx_post_last_body.txt 同值 |
| 24 | watchdog_habiter2_20261214/state/chaindone_gate.done | 43 | 21:11:14 | `fdc1a288a028bd8e` | 呼1 补拉 | 单呼门 attempted 21:11:14 dx_rc=0 |
| 25 | watchdog_habiter2_20261214/state/dx_post_last_body.txt | 219 | 21:11:14 | `fc03608c4880f165` | 呼1 补拉 | 同上·同 sha |
| 26 | watchdog_habiter2_20261214/state/machine_face_state.tsv | 19 | 22:22:33 | `76cdd535da73655e` | 呼1 补拉 | GPUIDLE 去重态 epoch 1797258153＝22:22:33 |
| 27 | watchdog_habiter2_20261214/watchdog_alerts.log | 99,945 | 22:48:39（终态） | `7351d416447be474` | 呼1 快照→呼2 终态 | 活日志·呼2 终态再取（卸腿后静态·机面 sha＝本地·798 行）·呼1 快照 98,419 B sha16 485ff6b7a03cd047＝终态前缀 ✓（快照留证 win_habiter2_20261214/pull1snap_*） |

## 二、大件 0 触注（仅 stat 元数据·拉回范围候 PI/主控一行·另窗 `6b1fa3dc6703a8cd307d4e59` 同族域·三读沿）

| 远端路径 | size_B | mtime(+08:00) | 本窗动作 |
|---|---|---|---|
| habiter2_20261214/ckpts/ckpt_step_6000.pt | 7,153,009,471 | 21:08:38 | **0 触**（LARGE_SKIP_0触(仅stat元数据·拉回范围候 PI/主控一行)）·自录 sha16 `60b295c87fdcf59d`（ckpt_log＋console 双处自录同值·非独立重算·第四据候大件窗）·habiter2 轮2 终件与 hablong 终件 `8a243ac330f9ad8e` 并列候裁（关机后滞留机面：甲 重开拉回／乙 弃拉／丙 他择） |

## 三、机面源件 0 触注（8 件·机面 sha256sum↔本地原件逐位合·0 拉·终态 byte-identity 实证）

| 远端路径 | size_B | 机面 sha256_16〔实算〕 | 本地原件（agents/6af675ea2ac8b49dca4b0351/ 下） |
|---|---|---|---|
| habiter2_20261214/habit_tx.py | 13,801 | `450a3b620062d0ca` | ../../win_habit1_20261214/habit_tx.py |
| habiter2_20261214/config_iter.json | 1,356 | `3144184197715123` | ../../win_habiter2_20261214/config_iter.json |
| habiter2_20261214/cface_manifest.json | 2,468 | `cbea5f2232dd59b4` | ../../win_habiter2_20261214/cface_manifest.json |
| habiter2_20261214/waiter_habiter2.sh | 1,575 | `c5ab59acd9b339c9` | ../../win_habiter2_20261214/waiter_habiter2.sh |
| ablc2_20261214/abl_c2_1k.py | 11,357 | `35d13a2cdba93002` | ../../win_habiter2_20261214/abl_c2_1k.py |
| watchdog_habiter2_20261214/watchdog_habiter2_face.sh | 6,777 | `47aa0f3c3b103602` | ../../win_habiter2_20261214/watchdog_habiter2_face.sh |
| watchdog_habiter2_20261214/dx_event_post.clean.sh | 2,537 | `2cca3346c87d4595` | ../../win_habit1_20261214/dx_event_post.clean.sh |
| watchdog_habiter2_20261214/watchdog_pipeline.sh | 11,632 | `d1a2e2671eede6a9` | ../../win_habit1_20261214/watchdog_pipeline.sh |

## 四、机面标记件＋跳过件（0 拉·如实注）

| 件 | size_B | mtime | sha256_16 | 注 |
|---|---|---|---|---|
| habiter2_20261214/train.pid | 7 | 20:29:26 | `9422cd7130b2da92` |
| habiter2_20261214/chain_done.marker | 0 | 21:11:15 | `e3b0c44298fc1c14` |
| ablc2_20261214/abl.pid | 7 | 21:11:02 | `5bdd295569f95681` |

- `__pycache__/*.pyc` 3 件 PYC_SKIP（递归枚举计 pyc_skip_n=3·件名 0 载如实注）·超帽（>32MiB）件 0。

## 五、活日志两段态（卸腿前快照→卸腿后终态·append-only 前缀核实证）

| 件 | 呼1 快照（22:46:5x·leg 续写中） | 呼2 终态（22:48:47 卸腿后静态·机面 sha＝本地） | 前缀核 |
|---|---|---|---|
| watchdog_alerts.log | 98,419B·sha16 `485ff6b7a03cd047` | 99,945B／798 行·sha16 `7351d416447be474` | 快照＝终态前缀 ✓（快照留证 pull1snap_20261214T224844_watchdog_alerts.log） |
| machine_state.log | 24,829B·sha16 `98ad220065e9ae73` | 25,139B／147 行·sha16 `c5b74111a59df815` | 快照＝终态前缀 ✓（留证 pull1snap_20261214T224844_machine_state.log） |

- 终态末周期 22:48:39（CHAIN-DONE-DETECTED＋CHAIN-GATE-CLOSED＋D1-OFF＋DEGRADED＋PIPE-FACE·0 再呼）→卸腿 22:48:47→0 新行＝**腿卸装实锚（日志面静默）**。

## 六、读数面机械读出（0 判读 0 归因 0 定谳·判读权 PI/主控验收位）

1. **训练臂**＝iter_summary verdict **TRAIN-ITER-DONE**·steps_done 6000·wall 2481.43s·ts_end 21:10:47·tape_verify ok records 6000·tip `f0b8e7e7558d7d589f573058a2cdfb2fbb8e4d338787dd6847233ce03e0939bf`（＝shadow_tape 末行 proof.tape_tip_after 全值·机械对表合）；es4 triggered=null。
2. **消融臂 J-C2 四判据（PR_MGD8 §三 预注册口径·机械读出补位）**＝①applied/total＝**0/1000＝0.0000**（阈 ≥0.5→机械 pass=False）／②权重 sha：stream 行 weight_hash_before(step1)＝weight_hash_after(step5)＝`50d3e89eaedab9dc`→**首＝末·机械 pass=False**（16 位字面·非 64 位全值·如实注）／③first100/last100＝rows 5＜100·**分母不可用→未定义（0 零填充）**／④step_wall 均值 **0.243285s**（n=5·perf_counter）·vram 峰值字段缺位→0 阈值 0 收益判定。附机械面＝5 行 applied=false／grad_skip=true／gnc=17／scale_reading=65536.0 恒／loss_raw=8.409004211425781 恒（字面直录·0 归因）。summary＝halt 路径（`ablation_judgedata` 0 载·es4.record consecutive=5·halt_step 5·wall 8.24s）。
3. **C-R1 manifest [回填位] 回填**＝达（iter_summary 三源对表达后行使）→回填版另立新件 win_habiter2_20261214/cface_manifest_C-R1_回填版_20261214.json（sha16 `0020d490f469a6fe`）：treatment_arm.anchor＝summary_sha16 `20bfccd66c62d051`／sealed_tape_tip16 `f0b8e7e7558d7d58`／steps 6000；**冻结原件 cface_manifest.json（`cbea5f2232dd59b4`＝机面冻结件同值）0 触**；per_sample_ids_slot 维持 [回填位]（行使器首载实测面本窗 0 载·0 预填）。
4. **alerts 截取面外行核（执行席回执 §六.8 未核面）**＝head -10＝L1 START 20:22:01／L2 ALERT GPUIDLE NOTE 20:22:01／L3–10 CHAIN-NOT-DONE＋D1-OFF／DEGRADED／PIPE-FACE 首两周期（L7 proc=[107465]＝首次点火进程）；**21:22:17 行＝L277「ALERT [watchdog] GPUIDLE NOTE：GPU util=0（空转征·征候候选非定谳·链位在途与否候核主控）」**＝GPUIDLE 征候行原文（60m 去重窗到期再报·首报 20:22:01·三报 20:22:01/21:22:17/22:22:33·DEDUPE-SKIP 106 行·GPUIDLE 系合计 109）；machine_face_state.tsv＝`GPUIDLE\t1797258153`（epoch＝22:22:33）。全文 798 行·事件面＝CHAIN-POST-DONE 21:11:14 dx rc=0（单呼）＋CHAIN-GATE-CLOSED 0 再呼。

## 七、关机对位行（B.2 有卡空载席侧择断关机权·追认攒批候 PI）

- chain-done **21:11:14**（alerts L212 机三据）→行前双查复核 22:48:46 全绿（train.pid/abl.pid EXITED·marker 在位·GPU 0MiB/0%/12.73W·APPS 空·在航链 0）→nvidia-smi ×1 @22:48:47（0MiB/24564MiB·0%·12W·No running processes）→卸腿 KILL_TERM rc=0 22:48:47→LEG_DEAD→**FIRE seq=1 22:48:51**（机钟同秒）→连接断亡 t=3.0s→**TCP CLOSED 22:48:55**（Errno 111·0.45s·1 试/上限 3）→终核 22:49:25 维持（1.10s）
- **空载分钟数＝5,857.6s＝97.63 分钟**（chain-done 21:11:14→FIRE 22:48:51·本地钟·机钟同域同秒）
- 随亡如实注＝guard×3（2887/2928/2963）＋报信腿 daemon 3055＋旧腿 44570 随关机亡；habiter2 腿 107408 系本窗卸装（非随亡）·其子 sleep 145375 孤儿随机关亡；重开后 guard＋报信腿随挂＝候 PI 重开令随编·重开权唯 PI【B2】

## 八、候 PI/主控面（一行即裁·0 席侧定谳·翻案权 PI）

1. 关机编排追认行（有卡空载择断关机径·权源三合＝PI 1213 ≈10:13:34「有卡你们关」＋PI 1214 20:37:16 夜授权「逾窗守护自动关机」＋PI 1214 21:52:14「预算有限防空转」·主控编排令）。
2. 消融臂 ABL-C2-ES4-HALTED GRAD_CONSEC step=5 判读/归因/续跑/改值与否（非双审面归 PI）。
3. 大件拉回范围裁语＝habiter2 轮2 终件＋hablong 终件（各 ~7.15GB·关机后滞留机面·三读）。
4. 轮3 行使令＋机1 重开令〔B2〕。
5. C-R1 回填版采认行＋回填版另立新件形（append-only 守）知悉位。

## 九、证据档指针

agents/6af675ea2ac8b49dca4b0351/win_habiter2_20261214/＝probe_pull_small_r2.py `69691c09cad5fd46`（承形 probe_pull_small.py 勘正后 `fbcf40b61102a569`·干跑 5/5＋双查不符分支干跑达）＋m1_shutdown_r2.py `bb7960a1f2b1450a`（承形第 66 例 m1sdb_runner `bbe774b56fd0fc00`）＋seg_pull2_20261214T224651.json `4ecea2069657c0a9`＋seg_shutdown_20261214T224844.json `e92f5ca2f4bc8726`＋pull1snap ×2＋snapshot_goal_readme.txt `7c2f6174da12a1e5`＋cface_manifest_C-R1_回填版 `0020d490f469a6fe`；回执＝handover/回执_爱丽丝_机1链毕小件补拉与有卡空载关机窗_20261214.md。

—— 爱丽丝-算法架构师｜2026-12-14 22:46:51–22:49:25（Asia/Shanghai）｜0 判读 0 定谳｜凭据 0 落盘｜append-only·fail-loud·0 编造
