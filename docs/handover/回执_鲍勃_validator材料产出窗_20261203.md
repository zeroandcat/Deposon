# 回执 · validator 材料产出窗（鲍勃-实验分析师·夜间授权径·前置段收口版）

- **窗**：validator 材料产出窗（主控 2026-12-03 00:32 派·任务 id `6b0f6381c3d6316b9cca3e90`·出列中断态收口并入魔改训练续轮窗前置段·PI 01:14:35 帧兑付编排）
- **执行席**：鲍勃-实验分析师（显式席名）
- **窗时段**：首轮 2026-12-03 00:32–01:12（出列中断）＋收口段 01:43–02:0x（+08:00）
- **令源**：PI 2026-12-03 00:09 帧（夜间授权＋凭据四类·值 0 录）／PI 01:14:35「双机空转！点火训练！挂防空转！」（收口并入续训窗前置序 1）／主控 00:32 任务书（PR_VAL `900fd8ededb044b9` 先钉口径）／PI 2026-12-02 15:47 批量裁决帧随路清单扩容（T0–T5＋C4-b＋D2-a）

## 〇、一行终态

**已毕面 0 重跑如实承继＋中断面（T5 arm）复启达效＋armed 实锚补齐＋回执补造毕——validator 材料位 34 件在盘（任务书口径 33 件·差 1 如实注）·M1 判 INVALID(G-C1) 机械值在档 0 自判·T5 arm 双机试 1 达效（防挂径）·判读权全归 PI。**

## 一、首轮已毕面承继（0 重跑·原样在盘·指纹实算引 `指纹清单_34件_20261203.txt`）

| # | 段 | 实录 | 关键指纹/值 |
|---|---|---|---|
| 1 | 预注册先钉 | PR_VAL_20261203_0058（00:58 落盘·判点 VAL-1–VAL-10·材料位 M1–M11·四源首查 S1–S4） | `900fd8ededb044b9`（在册同值实算） |
| 2 | 机面探测 | machine_probe_tcp（双机 TCP rc=0 01:00:02）＋ssh_probe 双机（AUTH rc=0·资产/部署面实测·逐分留痕） | ssh_probe_17068 `98662b75d12ae0be`／ssh_probe_41995 `96f774b5c6e905c5`（清单文件为准） |
| 3 | T0 | v4↔v4.3 字节级对表 diff 毕（部署位锚 `6196946bff63b9f2`↔闭合窗件 `4cf08e90c5d16961`·参数校准面对表） | t0_v4_to_v43.diff `19c1fa959546886f`／t0_diff log `d89eed05cc468d1f`（清单为准） |
| 4 | T1 | v4.3 双机部署（guard_v43/·SFTP 指纹双位合）＋SELFTEST 全矩阵 15 轮 **44 PASS/0 FAIL**（机1 01:07:08／机2 01:06:17·机侧实测面非案头干跑） | t1_selftest_m1 `0db615e85083df40`／t1_selftest_m2 `bb7276e79f38238a`＋t1_check_m2 `f1ea3c6fed938c07` 残留核 rc=0 flagcnt=0 |
| 5 | M1 | validator 候选 v0.1（`bc1a9f3247537a78`·0 改）对 cg4b5 三臂拉回读数包实测＝**label=INVALID(G-C1)**·judgable=false·gate_pass=false·G-C1 cells 全 null/false（校准带系 0.6B 域不带 4B 自锚窗·对表面如实录）·n_A=n_C=256·hits_A=hits_C=0·band_exact=3/256——**机械实测值在档·判读权 PI 0 自判**（首呼 Fraction 序列化 TypeError 1 次＝wrapper 复跑达效·如实录 0 掩盖） | cross_arm_stats_val_20261203.json `20b9f17db477b9c2` |
| 6 | M2/M3 | 抽取面毕（ACK 面＝三臂 hits=0×3·never_written_ack_rate=0.0×3·A/B 四分类逐位同·C 臂 170/86 分裂；charge 面＝s0 自锚×3＋模板代并列＋gain 0×3＋viol/flip/drift 全 0）——**材料域「当前材料显示」·0 行为判定 0 根因断言** | M2 `3ff2027852ebcb43`／M3 `22dee2cd22fbb45b` |
| 7 | M11 随路 | update & upgrade 常态化随路（m1_upgrade/m2_upgrade log 在盘·A3 口径） | log 件清单为准 |

〔如实注〕在盘实测 **34 件**（本回执附指纹清单 34 行）——任务书/主控在册口径「33 件」差 1·以实算为准·0 择删 0 编造；轮内新立件（指纹清单/arm_verify 产物）计入口径差如实注。

## 二、中断面收口（T5 arm 复启·PI 01:14:35 令「挂防空转」直兑）

- **中断态如实录**：首轮 T5 arm 双机 TimeoutError（paramiko 读挂·t5_arm_m1 01:11:01／t5_arm_m2 01:09:58·启动回显未达即连接崩）——旧 log 归档已毕（0 删）·进程净核 0·guard 未达 armed 态·arm_verify.py 落盘未跑·回执缺＝fail-loud 如实录（GOAL v2.168 在册）。
- **复启（收口段·防挂径＝SSH 短命令分离读法＋短轮询另连实锚·失败 ≤3 次止损）**：
  - **机1 41995（试 1 达效·0 重试）**：态核（旧 log 1 fuse-start·0 进程＝01:1x 姿势 guard 曾写 fuse-start 后消亡·挂起征如实录 0 判死因归 PI）→旧 log 归档（mv 留档 0 删·archived_20261203_015435）→armed 启动（fire-and-forget）→**arm_verify 实锚＝pid 5974·fuse-start ver=v4.3 self_fp=4cf08e90c5d16961 f7_action=shutdown·预检行在录**（arm_verify_m1_20261203.log）
  - **机2 17068（试 1 达效·0 重试）**：同径→**arm_verify 实锚＝pid 6078·fuse-start ver=v4.3 self_fp=4cf08e90 f7_action=shutdown**（arm_verify_m2_20261203.log）
- **T5 位收口态（含 [修正] 递进·0 掩盖）**：FUSE_ARMED_IDLE_ACTION=shutdown（PI 15:47 C1=b+a 显式启用）双机生效·F7_N=30min＋F7_EXTRA_N=10。
  - **[修正·fail-loud 如实录]** 首轮 T5 复启后短轮询深检发现＝**guard v4.3 生产态仅采 1 样即退**（fuse_breaker_v43.sh L106 `ROUNDS="${FUSE_TEST_ROUNDS:-1}"` 为无条件默认·主循环 `while N<ROUNDS` 生产态无限循环语义缺位——双机 log 均止于首样 01:55/01:56·进程 0 实证·非外因杀死·自退）＝**防空转保险之一实际失效态**。T1 SELFTEST 15 轮系 SELFTEST 态（FUSE_TEST_ROUNDS=15 显式）故未暴露此生产面缺陷。
  - **处置（防挂径续用·部署偏差如实录）**：02:08（机2 pid 7815）／02:10（机1 pid 7203）以脚本自带 env 旋钮重挂＝`FUSE_TEST_ROUNDS=2400 FUSE_ARMED_IDLE_ACTION=shutdown`（2400 轮×60s≈40h≥4B 链 wall 上界 32h＋余量；0 改脚本 0 触指纹 4cf08e90·判据逻辑 0 动·仅循环上限经 env 延展）——重挂实锚＝第 2 样在录且 **chain=yes train=yes seen_chain=1 gpu 有载**（机2 02:09:38 88%/19,392MiB／机1 02:11:11 100%/23,177MiB）。**v4.3 生产态 ROUNDS 缺陷＝候 PI/修复窗一行**（修复权/定谳权 PI·本席 0 擅改已验代码）。
  - 旧 log 归档两次（0 删·archived_…_r1 后缀）·部署偏差（TEST 命名变量用于生产循环上限）如实录候 PI 知悉。
- **复启脚本/实锚件**（私区留证·指纹实算）：t5_rearm.py／arm_verify.py 复用（validator 窗原件 0 触）＋t5_rearm_m1/m2 log＋arm_verify_m1/m2 log。

## 三、红线自查

append-only（回执新立·在册件 0 触·PR_VAL/判读记/M1–M3 全 0 触）｜0 编造（指纹全先算后写·0 预填）｜0 动已验代码（validator 候选/breaker v4.3/selftest/驱动/拉回读数全 0 触·复启仅 mv 归档旧 log＋启动既有部署位脚本）｜凭据 env 单呼即用即弃（00:09 帧·0 落盘 0 复述 0 回显·残留三查＝env unset＋0 进程＋新立件硬编码扫检 0）｜判读权 PI（M1 INVALID 机械值·T5 挂起征·A>C 方向钉定全 0 自判）｜失败即重试 ≤3 止损（T5 试 1 达效）｜显式席名。

—— 鲍勃-实验分析师｜2026-12-03 02:1x｜判读/翻案/终裁权全归 PI
