R｜kimi:1｜成立-已修｜6 情景及失配同崩、分支命中共 8 例已入核；但 s3 混合遥测机制缺陷仍未修，另列 N1。｜equiv_r3.py:328-401
R｜kimi:2｜成立-部分修｜9 类启动失败已入核，但原列 CPU 预检不可行未覆盖。｜equiv_r3.py:434-510
R｜kimi:3｜成立-部分修｜4 类训练判死已入核；Inf、梯度本身非有限及主链 hooks 缺失未分别覆盖。｜equiv_r3.py:468-510
R｜kimi:4｜成立-已修｜FoldedHolder 的 `<8` 行、重复 buffer、空束、fold/unfold、hooks 缺位及账面行数已有 6 个独立单测。｜tests/test_r3.py:27-109
R｜kimi:5｜成立-未修｜ES 硬判死、CELL-NULL killed、best_arm=G1、写盘失败均无专项用例。｜tests/test_r3.py:112-302
R｜kimi:6｜成立-已修｜已有独立硬编码 12 文件、7 目录及 JSONL 行数期望，不再仅以 pre 实产出为基准。｜equiv_r3.py:279-298
R｜kimi:7｜成立-部分修｜stdout 前行及 stderr 已核；strip 键存在性/类型/值、float 存储位级、JSON 键序与重复键仍未核。｜equiv_r3.py:223-275,317-324
R｜kimi:8｜成立-部分修｜CPU 四 dtype、非连续及 NaN/Inf/负值已覆盖；CUDA、退化词表、跨 torch 版本未覆盖。｜equiv_r3.py:155-190
R｜kimi:9｜成立-部分修｜无 header、追加、重复构造已覆盖；异常关闭与并发写未覆盖。｜equiv_r3.py:192-211
R｜kimi:10｜须实机（案头不可判）｜stub safetensors 仅供哈希，真实解析、装载和指纹仍须真实底座。｜stubkit_r3.py:45-77,118-126
R｜kimi:11｜须实机（案头不可判）｜tiny LM 不含 Qwen 结构、真实 tokenizer 或真实层宽。｜stubkit_r3.py:24-68
R｜kimi:12｜须实机（案头不可判）｜stub 数值与切换读数不能外推真实模型，且缺跨族独立复算硬锚。｜stubkit_r3.py:80-92
R｜kimi:13｜须实机（案头不可判）｜CUDA、GPU hooks/反向、显存及跨设备数值均无实机证据。｜mvp152_r3.py:414-428
R｜kimi:14｜须实机（案头不可判）｜案头仅核真实 prereg 文件指纹，真实阈值、文本和执行轨迹未核。｜equiv_r3.py:611-640
R｜kimi:15｜须实机（案头不可判）｜真实 wall/disk、盘满、长时运行及宿主资源变化未注入实测。｜mvp152_r3.py:1032-1055
R｜kimi:16｜成立-部分修｜缺省每运行隔离及显式 OUT 不复用承诺已核；中断续跑仍未覆盖。｜mvp152_r3.py:351-370;equiv_r3.py:403-432
R｜kimi:17｜成立-部分修｜已增加排序耗时列并保留双峰证据；轮数仍 7，完整 main/GPU 计时应未测。｜equiv_r3.py:645-682
R｜kimi:18｜成立-部分修｜j1 出调状态泄漏已修，但执行中仍改写 step/folded/mode/rows_delta/carrier_3，类docstring“只读探测”字面仍未完全相符。｜mvp152_r3.py:775-776,808-894
R｜kimi:19｜成立-已修｜增加 folded/mode/rows_delta 初态核，并保存恢复 folded 与 carrier_3；异常及非零初态均有对照例。｜mvp152_r3.py:787-803;equiv_r3.py:533-583
R｜kimi:20｜成立-已修｜try/finally 已覆盖主体，注入异常后选定状态恢复有直证。｜mvp152_r3.py:791-803;equiv_r3.py:547-572
R｜kimi:21｜成立-部分修｜段序核只代偿部分前置属性，optimizer 内部态、RNG、句柄、hooks 遥测及 requires_grad 仍无完整边界快照。｜mvp152_r3.py:103-110
R｜kimi:22｜成立-已修｜g3 前置显式核包含 G2 遗留属性及 folded=True，未错误声称依赖 J3 特有输出。｜mvp152_r3.py:633
R｜kimi:23｜成立-已修｜cell_null→es_cell→finish 与 G2/账本→g4 的前置已显式化，g4 未多读 CELL-NULL 三值。｜mvp152_r3.py:965,990-993,1023-1024,1070
R｜kimi:24｜成立-已修｜各 rec 入账均改深拷贝，G2 别名有 r2/r3 对照；模型张量共享属未改的既有机制面。｜mvp152_r3.py:565,620,767,894,946-951,981-985,1017,1056;equiv_r3.py:605-609
R｜kimi:25｜成立-部分修｜构造注入已加但仍写模块全局量，且 prestrc 注入不能改变 import 时已装载模块，见 N3。｜mvp152_r3.py:60-66,344-370
R｜kimi:26｜成立-已修｜PIN=36、剔两提升方法=34 已由主控回执采认为生效口径，本窗无独立重算证据。｜无证据·未核
R｜kimi:27｜成立-已修｜等价声明已限同 torch/device/dtype eager，CPU dtype/布局/特殊值有对表，跨版本未作声明。｜mvp152_r3.py:122-134;equiv_r3.py:155-190
R｜kimi:28｜成立-已修｜“三次逐元素扫描”已改三阶段及“算子级计数未展开”，符合挑刺9。｜mvp152_r3.py:129-134
R｜kimi:29｜成立-已修｜setup 已标 1 次 fresh-eval 前向及 sha256_file 4，与计数表一致。｜mvp152_r3.py:383-386
R｜kimi:30｜成立-已修｜g1 补 flow 8，g2 补起末前向与 8+12 账面行。｜mvp152_r3.py:531-533,570-573
R｜kimi:31｜成立-已修｜以总前向 57、cur_logits 56、空束直接前向 1 为准，并保留两读。｜mvp152_r3.py:781-785
R｜kimi:32｜成立-已修｜j3 已标 16 前向及 16 次 `@`+16 次 F.linear。｜mvp152_r3.py:899-901
R｜kimi:33｜成立-已修｜g3 已标 14 无条件、探针至多 3、总计至多 17、反传至多 1。｜mvp152_r3.py:628-631
R｜kimi:34｜成立-已修｜cell_null 已标参考 1+重复 3=4。｜mvp152_r3.py:962-967
R｜kimi:35｜成立-已修｜es_cell 已标 1 次 sha_after、缓存 sha_before、1 次训练前向及梯度范数扫描。｜mvp152_r3.py:1019-1021
R｜kimi:36｜成立-已修｜finish 已扩为全部落盘/序列化对象字节并列 torch.save 4。｜mvp152_r3.py:1066-1068
R｜kimi:37｜成立-已修｜runner 改实际文件名，并在 norm_intent 与 intentional_differences 登记。｜mvp152_r3.py:519;equiv_r3.py:242-255
R｜kimi:38｜成立-部分修｜案头包布局路径、真实 prereg 指纹及 stub main 已核；真包 import/安装冒烟仍未做。｜equiv_r3.py:611-640
R｜kimi:39｜成立-已修｜缺省输出已迁往 WORK_DIR/run_id 下，显式位不隔离的边界亦已实证。｜mvp152_r3.py:33-41,351-370;equiv_r3.py:415-432
R｜kimi:40｜成立-部分修｜已有候选域 34 例 pytest 及 rc=0 在册读数；干净环境复跑、非零传播及包内既有 CI 未核。｜tests/test_r3.py:1-302
R｜kimi:41｜成立-未修｜本窗 0 入包，包清单/MANIFEST/README/CI 同步仍属入包窗余缺。｜mvp152_r3.py:1-16
R｜kimi:42｜成立-部分修｜代码已加 Linux/procfs 门控和登记键，真非 Linux/无 procfs 环境未核。｜mvp152_r3.py:459-473
R｜deepseek:挑刺1｜成立-已修｜57=56 次 cur_logits+1 次空束直接前向，公式和计数表一致。｜mvp152_r3.py:781-785
R｜deepseek:挑刺2｜成立-已修｜已收窄为 optimizer 内部 state、句柄内部、RNG、hooks 遥测等未显式态，但运行时边界仍只部分代偿。｜mvp152_r3.py:103-110
R｜deepseek:挑刺3｜成立-已修｜g3 stage_req 仅列 G2/J1 所需状态，无 J3 特有输出依赖。｜mvp152_r3.py:633
R｜deepseek:挑刺4｜成立-已修｜g4 只核账本文件与 ctx.g2 等，docstring 明载不读 noise_band/bound_change/jq。｜mvp152_r3.py:987-1003
R｜deepseek:挑刺5｜成立-已修｜j1 folded=True 初态断言及 unfolded 退化对照均已落。｜mvp152_r3.py:787-790;equiv_r3.py:533-546
R｜deepseek:挑刺6｜成立-已修｜es_cell docstring 已改 1 次哈希并注明 sha_before 为缓存。｜mvp152_r3.py:1019-1021,1043-1044
R｜deepseek:挑刺7｜成立-已修｜现比较末行以前全部 stdout 行、末行 JSON 及完整 stderr。｜equiv_r3.py:317-324
R｜deepseek:挑刺8｜成立-已修｜增加同 OUT 连跑 pre/r2/r3，实证追加污染及 append-only 判死。｜equiv_r3.py:403-432
R｜deepseek:挑刺9｜成立-已修｜已采用“算子级计数未展开”而非否定三阶段/O(V)口径。｜mvp152_r3.py:129-134
R｜deepseek:挑刺10｜成立-已修｜目录结构及空目录面已由独立期望目录集比较。｜equiv_r3.py:286-298
R｜deepseek:1｜成立-已修｜G3 分支矩阵已覆盖并登记命中；其 s3 遥测机制余缺另列 N1。｜equiv_r3.py:328-401
R｜deepseek:2｜成立-部分修｜9 类启动失败已覆盖，CPU 预检不可行仍缺。｜equiv_r3.py:434-510
R｜deepseek:3｜成立-部分修｜4 类主链训练判死及独立 hooks 缺位单测已有；Inf、梯度非有限和主链 ledger 失败未分项。｜equiv_r3.py:468-510;tests/test_r3.py:94-98
R｜deepseek:4｜成立-已修｜FoldedHolder 所列边界已有独立 tiny 单测。｜tests/test_r3.py:27-109
R｜deepseek:5｜成立-未修｜ES/CELL-NULL 翻转、best_arm 两臂和写盘失败均未系统覆盖。｜tests/test_r3.py:112-302
R｜deepseek:6｜成立-已修｜硬编码文件、目录和行数三类独立期望均已落。｜equiv_r3.py:279-298
R｜deepseek:7｜成立-部分修｜stdout/stderr 已修；strip、repr、sort_keys 所留比较盲区仍在。｜equiv_r3.py:223-275,317-324
R｜deepseek:8｜成立-部分修｜CPU dtype/layout/特殊值已补，CUDA、退化词表和跨版本未补。｜equiv_r3.py:155-190
R｜deepseek:9｜成立-部分修｜前三项 JsonlWriter 边界已补，异常关闭与并发未补。｜equiv_r3.py:192-211
R｜deepseek:10｜成立-部分修｜同 OUT 重复运行已补，中断续跑仍未测。｜equiv_r3.py:403-432
R｜deepseek:11｜成立-部分修｜双峰排序证据已补；完整 main、构造/调用开销和 GPU 计时未测。｜equiv_r3.py:645-682
R｜deepseek:12｜须实机（案头不可判）｜真实 safetensors/Qwen 装载仍不可由 stub 证明。｜stubkit_r3.py:45-77,118-126
R｜deepseek:13｜须实机（案头不可判）｜真实 Qwen 接线、hooks、tokenizer 与显存未核。｜stubkit_r3.py:24-68
R｜deepseek:14｜须实机（案头不可判）｜真实 prereg 仅核文件指纹，真实配置读数与轨迹未核。｜equiv_r3.py:611-640
R｜deepseek:15｜须实机（案头不可判）｜GPU 与真实资源面均未实机消融。｜mvp152_r3.py:414-428,1032-1055
R｜deepseek:16｜成立-部分修｜非 Linux 分支已有代码，真实非 Linux/cgroup 变体行为未核。｜mvp152_r3.py:453-473
R｜deepseek:17｜成立-部分修｜出调泄漏已修，但探针内部瞬态写与“只读探测”字面边界仍不一致。｜mvp152_r3.py:775-776,808-894
R｜deepseek:18｜成立-已修｜初态断言及 folded/carrier_3 原值恢复已覆盖。｜mvp152_r3.py:787-803;equiv_r3.py:533-583
R｜deepseek:19｜成立-已修｜try/finally 和异常注入恢复已落。｜mvp152_r3.py:791-803;equiv_r3.py:547-572
R｜deepseek:20｜成立-部分修｜rec 别名已修，optimizer/RNG/句柄/hooks/requires_grad 等完整隐式态仍未闭合。｜mvp152_r3.py:103-110,565,620,767,1056
R｜deepseek:21｜成立-已修｜g3 所需 G2 属性、细胞及 folded 前置已显式 fail-loud。｜mvp152_r3.py:633
R｜deepseek:22｜成立-已修｜AuditStage 各硬序已转为显式前置核。｜mvp152_r3.py:965,990-993,1023-1024,1070
R｜deepseek:23｜成立-部分修｜仍共享模块全局态且构造注入会互相覆写；prestrc 注入另有无效面，见 N3。｜mvp152_r3.py:344-370
R｜deepseek:24｜成立-已修｜PIN 36/34 的生效勘正已有主控回执，本窗未独立复算。｜无证据·未核
R｜deepseek:25｜成立-已修｜声明边界已限缩，CPU 可证范围已扩，跨版本/编译明确不声明。｜mvp152_r3.py:122-134
R｜deepseek:26｜成立-已修｜setup 计数及 I/O 标注与计数表一致。｜mvp152_r3.py:383-386
R｜deepseek:27｜成立-已修｜g1 前向/反传和每步 8 行 flow 已补齐。｜mvp152_r3.py:531-533
R｜deepseek:28｜成立-已修｜g2 起末前向、贡献行和成员对交互遥测已补齐。｜mvp152_r3.py:570-573
R｜deepseek:29｜成立-已修｜j1 总前向公式及 57/56/1 拆分一致。｜mvp152_r3.py:781-785
R｜deepseek:30｜成立-已修｜j3 16 前向+32 小矩阵运算一致。｜mvp152_r3.py:899-901
R｜deepseek:31｜成立-已修｜g3 14/17/≤1 标注一致。｜mvp152_r3.py:628-631
R｜deepseek:32｜成立-已修｜cell_null 4 次前向一致。｜mvp152_r3.py:962-967
R｜deepseek:33｜成立-已修｜es_cell 前向、范数和 1 次哈希均一致。｜mvp152_r3.py:1019-1021
R｜deepseek:34｜成立-已修｜finish 全部落盘/序列化对象及 save 4 次一致。｜mvp152_r3.py:1066-1068
R｜deepseek:35｜成立-已修｜runner 元数据及有意差异登记已落。｜mvp152_r3.py:519;equiv_r3.py:242-255
R｜deepseek:36｜成立-部分修｜案头布局模拟完成，真包导入、安装及干净环境冒烟未完成。｜equiv_r3.py:611-640
R｜deepseek:37｜成立-已修｜缺省写代码目录已改每运行独立工作目录。｜mvp152_r3.py:33-41,351-370
R｜deepseek:38｜成立-部分修｜候选测试套已有，干净环境、包内 CI 与退出传播仍未核。｜tests/test_r3.py:1-302
R｜deepseek:39｜成立-未修｜包清单、MANIFEST、README 和 CI 同步仍待入包窗。｜mvp152_r3.py:1-16
R｜deepseek:40｜成立-部分修｜procfs 门控已落，真非 Linux 环境未核。｜mvp152_r3.py:459-473
R｜deepseek:41｜成立-已修｜runner 差异已规范化并逐项登记，成功轨迹 run_summary raw=False 而登记后相等。｜equiv_r3.py:242-255,310-314
B｜mvp152_r3.py:383-386｜一致｜setup model_fwd=1、sha256_file=4，与 §七一致。
B｜mvp152_r3.py:531-533｜一致｜g1 forward=4、backward=3，每步 8 个成员行 flow，与 §七及代码 543-560 一致。
B｜mvp152_r3.py:570-573｜一致｜g2 forward=5、backward=3，每步贡献 8、交互 C(4,2)×2=12，与 §七一致。
B｜mvp152_r3.py:781-785｜一致｜3+3×(10+4×2)=57；cur_logits=56、直接模型前向=1，与 §七一致。
B｜mvp152_r3.py:899-901｜一致｜j3 forward=16、matmul_calls=32，其中 `@`16+F.linear16，与 §七一致。
B｜mvp152_r3.py:628-631｜一致｜g3 无条件 14+可选探针至多 3=至多 17，backward≤1；本轨迹 17/0 与 §七一致。
B｜mvp152_r3.py:962-963｜一致｜cell_null 参考 1+重复 3=4，model_fwd/cur_logits 均 4。
B｜mvp152_r3.py:1019-1021｜一致｜es_cell model_fwd=1、sha256_file=1，另有 4 个 buffers 的梯度范数扫描，与 §七一致。
B｜mvp152_r3.py:1066-1068｜一致｜latest、best、g2 快照、PT latest 共 torch.save 4，另有 rec 序列化与 stdout。
B｜mvp152_r3.py:122-127｜一致｜_kl 为 clamp_min2+div+log+mul+sum=6 aten；O(V)未变。
B｜mvp152_r3.py:129-134｜一致｜js_torch 为 m 加两次 _kl，未展开算子级计数；在册一次 V=1000 为 18 aten，与 §七阶段键说明一致。
N｜1｜余盲区｜主控必列位成立且未修：s3 折叠态训练前向后又执行 eval 前向，`_last_y` 被改成 eval 形，而 backward 的 `_last_ygrad` 来自训练图；长度不等即崩，长度相等也会把不同前向的 y/gy 混入同一账面行，分支矩阵的等长参数化只能绕开形状崩、不能证明遥测语义正确。｜mvp152_r3.py:225-230,312-338,710-719;equiv_r3.py:369-399｜令 s3 保持 folded，分别设 train_len≠eval0_len 与 train_len=eval0_len；前者复现 RuntimeError，后者比较训练前向保存的 y 与当前 eval y 并核账面 flow。
N｜2｜勘误｜输出迁址后 run_summary 的 A.55 路径仍写死 `WORK/latest_pt/...`、`WORK/a55_best_pt/...`，与实际 `run_id/a55/latest_pt`、`run_id/a55/best_pt` 不一致；等价核因 pre/post 同错而不会发现。｜mvp152_r3.py:363-369,1071-1094｜跑 stub main，读取 run_summary["A55"]，与实际 torch.save 目标逐一 samefile/存在性对表。
N｜3｜新引入｜新增 `RunContext(prestrc=...)` 看似可注入预置件路径，但 cell_alpha/es_cell 在模块 import 时已按原 PRESTRC 装载，构造时改全局 PRESTRC 不会重载依赖，可能形成登记路径与实际代码来源不一致。｜mvp152_r3.py:60-66,344-358,440-442,520｜以两个含不同 cell_alpha 实现的目录先后构造 RunContext(prestrc=...)，核 sys.modules、ca/esc 实际 `__file__` 与登记 PRESTRC。
N｜4｜泄漏点｜j1 的 finally 只恢复选定 holder/buffer 状态，未恢复 RNG 状态，且主体仍瞬态改 folded/mode/rows_delta/step/carrier_3；因此“独立复用时选定状态恢复”已证，“只读探测”严格字面及相同 RNG 后续轨迹复现未证。｜mvp152_r3.py:775-776,791-897｜j1 前后保存 torch CPU RNG state，并在同模型同种子下比较“直接后续随机操作”与“j1 后续随机操作”。
N｜5｜余盲区｜G3 六情景只比较 run_summary 的 G3 子树及预期事件，未逐位比较这些分支下 CELL_NULL、G4、ES_CELL、A55、完整文件集与 stdout；故 8/8 不等于分支全产物等价。｜equiv_r3.py:384-401｜在每情景 pre/post 完成后保存完整 tree/run_summary/progress/stdout，按同一剔键与有意差异口径全量对表。
N｜6｜余盲区｜`all_equal=true` 仍建立在递归删除资源/路径键、float repr、JSON sort_keys 之上；被剔键若类型或值异常可完全不可见，因此该总计数只支持登记口径内等价。｜equiv_r3.py:223-275,691-706｜仅改 post 的 wall_s 类型、disk_b 值或注入重复 JSON 键，重跑并观察对应 orig48 是否仍通过。
N｜7｜余盲区｜启动失败面仍缺 CPU_FULL_LOAD_INFEASIBLE；训练面未把 Inf loss、非有限 buffer 梯度、G3 非有限、ES 硬判死及 CELL-NULL killed 分项覆盖。｜equiv_r3.py:468-510;tests/test_r3.py:112-168｜分别缩小组内存上限、注入 Inf、令 bufs.grad 非有限、stub esc.run_all 返回各判死组合并核异常与产物。
N｜8｜入包前余缺｜包布局冒烟仍是复制单文件、stub transformers 和伪底座字节，不是从源码归档安装后的真实包 import；故不能闭合包依赖、清单、入口及真实模块解析。｜equiv_r3.py:611-640;stubkit_r3.py:71-77｜构建源码归档，在干净环境安装后以真实包依赖执行 import/启动链，并核 MANIFEST、README 命令与产物路径。
P｜1｜G3 s3 混合遥测缺陷须另立机制面改动并补不等长/等长两态测试｜否｜本轮 A.27 明确 0 机制面扩改；案头可复现但不能在本候选内自行修，实机核另列。
P｜2｜ES/CELL-NULL 判死、best_arm 两臂、写盘失败、CPU 预检、Inf/梯度/G3 非有限及中断续跑测试｜是｜均可由 stub/fault 注入案头闭合。
P｜3｜强化 strip/浮点位级/JSON 重复键对表，并扩 G3 分支全产物比较｜是｜均属于 equiv_r3 核本身，无需真实底座。
P｜4｜修正 A55 run_summary 路径及 prestrc 注入语义，并明确 j1 RNG/“只读”边界｜是｜均有确定代码落点和案头复现径；是否改机制口径须主控另定。
P｜5｜真包安装/import、文件清单/MANIFEST/README/CI、干净环境冒烟｜是｜属入包工程面，案头包环境可完成；当前仅单文件布局模拟。
P｜6｜真实 Qwen/safetensors/tokenizer、真实 prereg 读数、CUDA hooks/反向/显存及跨族独立复算｜须实机｜stub 结构上不能提供这些证据。
P｜7｜真实 wall/disk/盘满/长时资源、非 Linux/procfs/cgroup 变体、跨 torch/CUDA 版本及完整 main/GPU 计时｜须实机｜需要相应宿主、平台或设备环境。
P｜8｜JsonlWriter 异常关闭/并发、空/退化词表及更多 CPU 边界｜是｜可在 CPU 案头补测；并发语义是否承诺须先定口径。
V｜有条件可｜案头已证面可作为 A.28 收敛判定的有限原料进入主控复核，但 131/131 不代表全分支/全产物/真实读数等价；须至少明列 N1–N8 与未闭余缺，真实底座、GPU、资源和跨族硬锚另列实机腿，本行不构成收敛定谳。