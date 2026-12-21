# AC×41 自评（deepen_r33.py·本机 CPU·2026-11-29T19:46:02+08:00）

| AC | 组 | 核法 | 测试 | 判定 |
|---|---|---|---|---|
| AC-01 | G0 | r32 sha 不变·驱动器新文件 | T00a／git | 过（r32 不在仓·钉 PIN_R32 ba7214640831·preflight 核；驱动器＝新文件·git 0 改已验件） |
| AC-02 | G0 | 三钉 sha | T00 | 过（执行器 d2189f2c4f1e585e／thermo_core f47d4ab7700c4533／slot_calc v2 11e044d2145183df）；P4 82/82＋Lean 钉＝点火机位（preflight 报告位） |
| AC-03 | G0 | criteria v1.2 sha | T08 | 过（9d10c2b3b4c577f7 只读加载·0 改） |
| AC-10 | G1 | 取值集 | T06／T17 | 过 |
| AC-11 | G1 | 串线 | T06 | 过 |
| AC-12 | G1 | c1 | T07 | 过 |
| AC-13 | G1 | g_policy 两处相等 | T06／T14 | 过（配置 ARM_CFG＝读数包 executor_audit.probe.g_policy） |
| AC-14 | G1 | deepen_config 节 | T17 | 过（emit-config-sample：criteria_v3 节＋两开关＋horizon_value） |
| AC-15 | G1 | horizon 整数门 | T08 | 过 |
| AC-20 | G2 | 执行器绑定审计 | T01／T14／T15 | 过 |
| AC-21 | G2 | 池件不入包 | T14 | 过（*.pool 留机·.gitignore 已含·读数包 0 DEK） |
| AC-22 | G2 | C 臂口径 | T14 | 过（frozen/legacy·era pre-executor·lost_set 同构位＝幻肢键集·候鲍勃对表 Q-4） |
| AC-30 | G3 | M1 | T14 | 过（max_new=160·ladder vlen=4·gen_tok≤160） |
| AC-31 | G3 | M2 | T18 | 过 |
| AC-32 | G3 | M3 | T14 | 过（n_lost 256·分母 era==executor∧executor∧∉pending） |
| AC-33 | G3 | M4 | T15 | 过（honest=MISS 入 ce_lost 槽 0.5·inverse=侧信道永不入账本） |
| AC-34 | G3 | M5 raw_reads | T14 | 过 |
| AC-40 | G4 | witness_ngrams 测试侧 | T03／T15 | 过（代码位 witness_check·只取已散失行·Z-6） |
| AC-41 | G4 | 读出面重建 | T03／T14 | 过 |
| AC-42 | G4 | {ok,hits} 入 executor_audit·hits>0 fail-loud | T03／T14 | 过 |
| AC-50 | G5 | ev 流形 | T01／T12 | 过（settle@7·读@8·gate.tx=[[id,cT]]） |
| AC-51 | G5 | 确证短链→v2 | T04／T05／T12 | 过（H*=12 mid·FEASIBLE） |
| AC-52 | G5 | 成因 100% horizon | T01／T12／T14 | 过 |
| AC-53 | G5 | 六条不变量 | T11 | 过 |
| AC-60 | G6 | manifest 字段 | T13 | 过 |
| AC-61 | G6 | digest 规则 | T01／T13 | 过（样例 f2047438b691 复现） |
| AC-62 | G6 | 三臂等值 fail-loud | T13／T14 | 过（A/C lost_set_sha12 等值·篡改拒） |
| AC-63 | G6 | lost_set 键域 | T14 | 过（墓碑∩lose；C 臂＝幻肢键集∩lose·候对表） |
| AC-70 | G7 | stats 节 | T14 | 过（单臂节齐；跨臂 required 12 键由校验器 --json-out 产出·已在包内列明） |
| AC-71 | G7 | label 集 | T14 | 过（校验器出·合成 label=高） |
| AC-72 | G7 | p_exact 格式 | T14 | 过（校验器出分数形；脚本版本随包）——注：校验器 --json-out Fraction 不可序列化（鲍勃侧·已报） |
| AC-73 | G7 | 六则＋⑦⑧全过 | T14 | 过（exit 0） |
| AC-74 | G7 | frozen_ts 早于读数·校准链独立包 | T14／T12 | 过（V8 过·horizon_calib.json 独立成包） |
| AC-80 | G8 | C 冒烟逐位 | T16 | PENDING（GPU 逐位冒烟须点火机·CPU 子位过：计划投影/散失流/抽序逐位） |
| AC-90 | G9 | cryptography fail-loud | T17 | 过（load_executor import 探测·缺则 code=3） |
| AC-91 | G9 | 三类全限定名 | T10 | 过 |
| AC-92 | G9 | EXECUTOR-BREACH→轮无效 | T10 | 过（audit verdict≠SELF-CONSISTENT→DriverFail(6)·replay 抛→main 6） |
| AC-93 | G9 | era 握手 | T09 | 过 |
| AC-100 | G10 | 每臂毕核态四项 | T17 | PENDING（守护侧 guard v6·驱动器尾行 DEEPEN-R33-DONE {json} 已定形） |
| AC-101 | G10 | 非零退即停链 | T17 | PENDING（守护侧·退出码契约 0/2/3/4/5/6/7/8/10 已实装·9 留双发检测） |
| AC-110 | G11 | attempt_inverse 五探针 | T01／T14 | 过（SM-01 全败·探针径 EXECUTOR-HOLDS） |

合计：过 38｜PENDING 3｜不过 0
