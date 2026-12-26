R｜kimi:1｜成立-已修｜G3 六情景、失配同崩与分支命中已入 equiv；s3 混合遥测缺陷另列必列复问位，非本支覆盖问题。｜equiv_r3.py:328-401
R｜kimi:2｜成立-部分修｜9 类启动失败已入核，但 CPU_FULL_LOAD_INFEASIBLE／CPU 预检不可行仍未覆盖。｜equiv_r3.py:468-510
R｜kimi:3｜成立-部分修｜W.grad、NaN、buffers 非 4 已覆盖；Inf loss、梯度本身非有限、主链 hooks/ledger 缺位未分项。｜equiv_r3.py:445-510；tests/test_r3.py:94-98
R｜kimi:4｜成立-已修｜FoldedHolder `<8` 行、重复 buffer、空束、fold/unfold、hooks 缺位与 8+12 行已有 6 个独立单测。｜tests/test_r3.py:43-109
R｜kimi:5｜成立-未修｜ES 硬判死、CELL-NULL killed、bound_change/jq=None、best_arm=G1 与写盘失败均无专项覆盖。｜tests/test_r3.py:112-302
R｜kimi:6｜成立-已修｜已有硬编码 12 文件、7 目录、4 个 JSONL 行数期望，不再仅以 pre 实产出为基准。｜equiv_r3.py:279-298
R｜kimi:7｜成立-部分修｜stdout 前行与 stderr 已核；strip 不核被剔键存在性/类型值、float 用 repr、JSON sort_keys 仍忽略键序与重复键。｜equiv_r3.py:223-275,317-324
R｜kimi:8｜成立-部分修｜CPU fp32/fp64/fp16/bf16、连续/非连续、NaN/Inf/负已覆盖；CUDA、退化空词表、跨 torch 版本未覆盖。｜equiv_r3.py:155-190
R｜kimi:9｜成立-部分修｜无 header、追加既有、重复构造已覆盖；异常关闭与并发写未覆盖。｜equiv_r3.py:192-211
R｜kimi:10｜须实机（案头不可判）｜stub safetensors 仅供哈希，真实解析、Qwen 权重装载、state_dict 映射与真实指纹须真实底座腿。｜stubkit_r3.py:45-77,118-126
R｜kimi:11｜须实机（案头不可判）｜tiny LM 无 Qwen attention/归一化/RoPE/真实层宽/tokenizer，真实 down_proj 接线不可证。｜stubkit_r3.py:24-68
R｜kimi:12｜须实机（案头不可判）｜stub 下 loss/梯度/Dσ/JS/KL/flow/耦合/切换/ES 不可外推，且跨族独立复算未做。｜stubkit_r3.py:80-92
R｜kimi:13｜须实机（案头不可判）｜CUDA 可用性、GPU hooks/反向、跨设备数值、真实显存与 CUDA 性能均无实机证据。｜mvp152_r3.py:414-428
R｜kimi:14｜须实机（案头不可判）｜案头仅核真实 prereg 文件指纹；真实阈值、文本长度、压力标定与执行轨迹须实机。｜equiv_r3.py:611-640
R｜kimi:15｜须实机（案头不可判）｜真实 wall/disk cap、盘满、长时运行与宿主资源变化未注入实测。｜mvp152_r3.py:1032-1055
R｜kimi:16｜成立-部分修｜缺省每运行独立子目录及显式 OUT 同跑判死已核；中断续跑未覆盖，显式 OUT 是照用且 0 隔离。｜mvp152_r3.py:33-41,351-370；equiv_r3.py:403-432
R｜kimi:17｜成立-部分修｜已加排序耗时列并保留双峰；仍 7 轮，完整 main/GPU 计时未测。｜equiv_r3.py:645-682
R｜kimi:18｜成立-部分修｜出调状态泄漏已修；执行中仍瞬态改写 step/folded/mode/rows_delta/carrier_3，类 docstring「只读探测·不改训练域」字面仍未改。｜mvp152_r3.py:775-776,791-897
R｜kimi:19｜成立-已修｜初态 folded=True 断言、folded/mode/rows_delta 保存恢复与 carrier_3 原值恢复已落，非零初态有对照。｜mvp152_r3.py:787-803；equiv_r3.py:533-583
R｜kimi:20｜成立-已修｜j1 主体已包 try/finally，异常注入后选定状态恢复有直证。｜mvp152_r3.py:791-803；equiv_r3.py:547-572
R｜kimi:21｜成立-部分修｜stage_req 仅代偿部分前置；optimizer 内部态、RNG、句柄、hooks 遥测与 requires_grad 无完整边界快照。｜mvp152_r3.py:103-110
R｜kimi:22｜成立-已修｜g3 前置显式含 opt2/bufs/logits_g2end/ledgers/folded=True，不依赖 J3 特有输出。｜mvp152_r3.py:633
R｜kimi:23｜成立-已修｜cell_null→es_cell→finish 与 G2/账本→g4 前置已显式化；g4 未读 noise_band/bound_change/jq。｜mvp152_r3.py:965,990-993,1023-1024,1070
R｜kimi:24｜成立-部分修｜rec 深拷贝已修；原条目所指 buffer/optimizer 共享模型张量未改，trainable 仍返回模型 buffer 对象，须列机制面余缺。｜mvp152_r3.py:309-310,565,581-584
R｜kimi:25｜成立-部分修｜构造参数可注入已加，但仍写回模块全局；prestrc 注入不重载已 import 的 ca/esc，多实例仍互扰。｜mvp152_r3.py:60-66,344-370
R｜kimi:26｜成立-已修｜原料已载补记件实算 PIN len=36、剔两提升名=34，且主控采认为生效口径；非无证据。｜勘正补记件:60-63；主控回执:33
R｜kimi:27｜成立-已修｜等价声明已限同 torch/device/dtype eager，CPU dtype/布局/特殊值已对表，跨版本/编译不声明。｜mvp152_r3.py:122-134；equiv_r3.py:155-190
R｜kimi:28｜成立-已修｜已改三阶段与「算子级计数未展开」，_kl 6 aten 与回执定值一致。｜mvp152_r3.py:129-134
R｜kimi:29｜成立-已修｜setup 已标 1 次 fresh-eval 前向及 sha256_file 4，与计数表一致。｜mvp152_r3.py:383-386
R｜kimi:30｜成立-已修｜g1 补 flow 8，g2 补起末前向与每步 8+12 账面行，与 §七一致。｜mvp152_r3.py:531-533,570-573
R｜kimi:31｜成立-已修｜已以 57＝cur_logits 56＋空束直接前向 1 为准并保留两读。｜mvp152_r3.py:781-785
R｜kimi:32｜成立-已修｜j3 已标 16 前向及额外 16 次 `@`＋16 次 F.linear 小矩阵运算。｜mvp152_r3.py:899-901
R｜kimi:33｜成立-已修｜g3 已标 14 无条件＋探针至多 3＝至多 17、反传≤1，本轨迹 17/0。｜mvp152_r3.py:628-631
R｜kimi:34｜成立-已修｜cell_null 已标参考 1＋重复 3＝4，计数表 model_fwd/cur_logits 均 4。｜mvp152_r3.py:962-963
R｜kimi:35｜成立-已修｜es_cell 已标 sha_after 1、sha_before 缓存、训练前向 1、梯度范数扫描与盘扫。｜mvp152_r3.py:1019-1021,1043-1044
R｜kimi:36｜成立-已修｜finish 已扩为全部落盘/序列化对象字节并列 torch.save 4 次。｜mvp152_r3.py:1066-1068
R｜kimi:37｜成立-已修｜runner 已改实际文件名，并在 norm_intent/intentional_differences 登记为有意差异。｜mvp152_r3.py:519；equiv_r3.py:242-255
R｜kimi:38｜成立-部分修｜案头包布局、真实 prereg 指纹与 stub main 已核；真包 import/安装冒烟未做。｜mvp152_r3.py:28-48；equiv_r3.py:611-640
R｜kimi:39｜成立-已修｜缺省输出已迁 WORK_DIR/run_id 下，显式位不隔离边界亦已实证。｜mvp152_r3.py:33-41,351-370；equiv_r3.py:415-432
R｜kimi:40｜成立-部分修｜候选域已有 34 passed 与 rc=0 在册读数；干净环境独立复跑、非零退出传播与包内 CI 未核。｜tests/test_r3.py:1-302；§七 tests_rc.txt
R｜kimi:41｜成立-未修｜本窗 0 入包，包清单/MANIFEST/README/CI 同步仍属入包窗余缺。｜mvp152_r3.py:1-16
R｜kimi:42｜成立-部分修｜代码已加 Linux/procfs 门控与 meminfo_source 登记键；真非 Linux/无 procfs 环境未核。｜mvp152_r3.py:459-473
R｜deepseek:挑刺1｜成立-已修｜j1 总前向 57＝56 cur_logits＋1 空束直接前向，公式与计数表一致，kimi 56 漏算已纠。｜mvp152_r3.py:781-785
R｜deepseek:挑刺2｜成立-部分修｜挑刺成立：opt2/summary_log/bufs/model 已在 PIN 相关集合；但 r3 正文未改职责/边界句，仅在落点表自述收窄，证据不足。｜mvp152_r3.py:103-110,342；勘正补记件:60-63
R｜deepseek:挑刺3｜成立-已修｜g3 前置只列 G2 遗留态与 folded=True，不依赖 J3 特有输出。｜mvp152_r3.py:633
R｜deepseek:挑刺4｜成立-已修｜g4 只核账本文件与 ctx.g2 等，docstring 明载不读 noise_band/bound_change/jq。｜mvp152_r3.py:987-993
R｜deepseek:挑刺5｜成立-已修｜j1 已加 folded=True 初态断言，并以 unfolded 退化对照直证。｜mvp152_r3.py:787-790；equiv_r3.py:533-546
R｜deepseek:挑刺6｜成立-已修｜es_cell 已改 1 次 sha_after 并注明 sha_before 为缓存，另列训练前向/梯度范数。｜mvp152_r3.py:1019-1021,1043-1044
R｜deepseek:挑刺7｜成立-已修｜已比较末行前全部 stdout 行、末行 JSON 及完整 stderr。｜equiv_r3.py:317-324
R｜deepseek:挑刺8｜成立-已修｜新增同 OUT 连跑 pre/r2/r3，实证追加污染及 append-only 判死。｜equiv_r3.py:403-432
R｜deepseek:挑刺9｜成立-已修｜已采「算子级计数未展开」，不再否定三阶段/O(V) 口径。｜mvp152_r3.py:129-134
R｜deepseek:挑刺10｜成立-已修｜已比较目录结构及期望目录集，含空目录面。｜equiv_r3.py:286-298；stubkit_r3.py:148-161
R｜deepseek:1｜成立-已修｜G3 分支矩阵已覆盖并登记命中；s3 遥测混合缺陷另列 N1。｜equiv_r3.py:328-401
R｜deepseek:2｜成立-部分修｜9 类启动失败已覆盖，CPU 预检不可行仍缺。｜equiv_r3.py:468-510
R｜deepseek:3｜成立-部分修｜W.grad、NaN、bufs 非 4 已覆盖；Inf、梯度非有限与主链 ledger 失败未分项。｜equiv_r3.py:445-510；tests/test_r3.py:94-98
R｜deepseek:4｜成立-已修｜FoldedHolder 所列边界已有独立 tiny 单测。｜tests/test_r3.py:43-109
R｜deepseek:5｜成立-未修｜ES/CELL-NULL 翻转、bound_change/jq=None、best_arm 两臂与写盘失败未系统覆盖。｜tests/test_r3.py:112-302
R｜deepseek:6｜成立-已修｜硬编码文件、目录、行数三类独立期望均已落。｜equiv_r3.py:279-298
R｜deepseek:7｜成立-部分修｜stdout/stderr 已修；strip、repr、sort_keys 所留比较盲区仍在。｜equiv_r3.py:223-275,317-324
R｜deepseek:8｜成立-部分修｜CPU dtype/layout/特殊值已补；CUDA、退化词表、跨版本未补。｜equiv_r3.py:155-190
R｜deepseek:9｜成立-部分修｜无 header/追加/重复构造已补；异常关闭与并发未补。｜equiv_r3.py:192-211
R｜deepseek:10｜成立-部分修｜同 OUT 重复运行已补；中断续跑仍未测。｜equiv_r3.py:403-432
R｜deepseek:11｜成立-部分修｜双峰排序证据已补；完整 main、对象化构造/调用开销与 GPU 计时未测。｜equiv_r3.py:645-682
R｜deepseek:12｜须实机（案头不可判）｜真实 safetensors/Qwen 权重装载不可由 stub 证明。｜stubkit_r3.py:45-77,118-126
R｜deepseek:13｜须实机（案头不可判）｜真实 Qwen 接线、hooks、tokenizer 与显存未核。｜stubkit_r3.py:24-68
R｜deepseek:14｜须实机（案头不可判）｜真实 prereg 仅核文件指纹，真实阈值/配置读数与轨迹未核。｜equiv_r3.py:611-640
R｜deepseek:15｜须实机（案头不可判）｜GPU、真实资源 cap、盘满与长时资源面未实机消融。｜mvp152_r3.py:414-428,1032-1055
R｜deepseek:16｜成立-部分修｜已加 Linux/procfs 门控与登记键；真非 Linux、无 procfs、不同 cgroup 版本行为未核。｜mvp152_r3.py:453-473
R｜deepseek:17｜成立-部分修｜出调泄漏已修；执行中瞬态写与「只读探测」字面边界仍不一致。｜mvp152_r3.py:775-776,791-897
R｜deepseek:18｜成立-已修｜初态断言及 folded/carrier_3 原值恢复已覆盖。｜mvp152_r3.py:787-803；equiv_r3.py:533-583
R｜deepseek:19｜成立-已修｜try/finally 与异常注入状态恢复已落。｜mvp152_r3.py:791-803；equiv_r3.py:547-572
R｜deepseek:20｜成立-部分修｜rec 别名已修；optimizer/RNG/句柄/hooks/requires_grad 等完整隐式态仍未闭合，模型张量共享未改。｜mvp152_r3.py:103-110,565,620,767,1056
R｜deepseek:21｜成立-已修｜g3 所需 G2 属性、细胞及 folded 前置已显式 fail-loud。｜mvp152_r3.py:633
R｜deepseek:22｜成立-已修｜AuditStage 各硬序已转显式前置核，g4 仅依赖账本与 g2。｜mvp152_r3.py:965,990-993,1023-1024,1070
R｜deepseek:23｜成立-部分修｜仍共享模块全局态且构造注入互相覆写；prestrc 注入另有不重载已 import 模块的无效面。｜mvp152_r3.py:60-66,344-370
R｜deepseek:24｜成立-已修｜PIN 36/34 生效勘正有补记件实算与主控采认，本窗无须另造独立重算。｜勘正补记件:60-63；主控回执:33
R｜deepseek:25｜成立-已修｜等价声明已限缩，CPU 可证范围已扩，跨版本/编译明确不声明。｜mvp152_r3.py:122-134；equiv_r3.py:155-190
R｜deepseek:26｜成立-已修｜setup 计数及 I/O 标注与计数表一致。｜mvp152_r3.py:383-386
R｜deepseek:27｜成立-已修｜g1 前向/反传与每步 8 行 flow 已补齐。｜mvp152_r3.py:531-533
R｜deepseek:28｜成立-已修｜g2 起末前向、贡献行与成员对交互遥测已补齐。｜mvp152_r3.py:570-573
R｜deepseek:29｜成立-已修｜j1 总前向公式及 57/56/1 拆分一致。｜mvp152_r3.py:781-785
R｜deepseek:30｜成立-已修｜j3 16 前向＋32 小矩阵运算一致。｜mvp152_r3.py:899-901
R｜deepseek:31｜成立-已修｜g3 14/17/≤1 标注一致。｜mvp152_r3.py:628-631
R｜deepseek:32｜成立-已修｜cell_null 4 次前向一致。｜mvp152_r3.py:962-963
R｜deepseek:33｜成立-已修｜es_cell 前向、范数与 1 次哈希均一致。｜mvp152_r3.py:1019-1021
R｜deepseek:34｜成立-已修｜finish 全部落盘/序列化对象与 save 4 次一致。｜mvp152_r3.py:1066-1068
R｜deepseek:35｜成立-已修｜runner 元数据及有意差异登记已落。｜mvp152_r3.py:519；equiv_r3.py:242-255
R｜deepseek:36｜成立-部分修｜案头布局模拟完成；真包导入、安装及干净环境冒烟未完成。｜equiv_r3.py:611-640
R｜deepseek:37｜成立-已修｜缺省写代码目录已改每运行独立工作目录。｜mvp152_r3.py:33-41,351-370
R｜deepseek:38｜成立-部分修｜候选测试套已有；干净环境、包内 CI 与独立退出传播仍未核。｜tests/test_r3.py:1-302；§七 tests_rc.txt
R｜deepseek:39｜成立-未修｜包清单、MANIFEST、README 与 CI 同步仍待入包窗。｜mvp152_r3.py:1-16
R｜deepseek:40｜成立-部分修｜procfs 门控已落；真非 Linux/不同 cgroup 变体未核。｜mvp152_r3.py:459-473
R｜deepseek:41｜成立-已修｜runner 差异已规范化并逐项登记，run_summary raw=False 而登记后相等。｜equiv_r3.py:242-255,310-314
B｜mvp152_r3.py:383-386｜一致｜setup model_fwd=1、sha256_file=4，与 §七及回执定值一致。
B｜mvp152_r3.py:531-533｜一致｜g1 model_fwd=4、backward=3，每步 8 行 flow，与 §七一致。
B｜mvp152_r3.py:570-573｜一致｜g2 model_fwd=5、backward=3，每步贡献 8＋交互 12，与 §七一致。
B｜mvp152_r3.py:781-785｜一致｜总前向 3＋3×(10+4×2)=57；cur_logits=56、直接模型前向=1，与 §七一致。
B｜mvp152_r3.py:899-901｜一致｜docstring 的 16 次 `@`＋16 次 F.linear 是额外小矩阵面；§七 matmul_calls=32 含模型前向 16，F_linear_calls=48 含模型 32，口径可解释，非矛盾。
B｜mvp152_r3.py:628-631｜一致｜g3 无条件 14＋探针至多 3＝至多 17，backward≤1；本轨迹 17/0 与 §七一致。
B｜mvp152_r3.py:962-963｜一致｜cell_null 参考 1＋重复 3＝4；model_fwd/cur_logits 均 4。
B｜mvp152_r3.py:1019-1021｜一致｜es_cell model_fwd=1、sha256_file=1，另有 bufs 4 的梯度范数扫描；与 §七一致。
B｜mvp152_r3.py:1066-1068｜一致｜latest 5 buffers、best_obj、g2 快照、PT latest 共 torch.save 4，另有 rec 序列化与 stdout。
B｜mvp152_r3.py:122-125｜一致｜_kl 为 clamp_min 2＋div＋log＋mul＋sum＝6 aten，O(V) 未变。
B｜mvp152_r3.py:129-134｜一致｜js_torch 为 m 加两次 _kl；一次 V=1000 为 18 aten（含 float 收口 1），与定值表及 §七阶段键说明一致。
N｜1｜余盲区｜主控必列位成立且未修：G3 s3 折叠态训练步先 train 前向，再 eval 前向改写 `_last_y`，backward 的 `_last_ygrad` 仍来自训练图；长度不等即崩，长度相等也会混用不同前向的 y/gy 生成账面 flow。｜mvp152_r3.py:225-230,312-338,710-719；equiv_r3.py:369-399｜令 s3 保持 folded，分别设 train_len≠eval0_len 与 train_len=eval0_len，前者复现 RuntimeError，后者比对训练 y 与当前 eval y 及账面 flow。
N｜2｜勘误｜run_summary 的 A.55 路径仍写死 `WORK/latest_pt/...`、`WORK/a55_best_pt/...`，与实际 `run_id/a55/latest_pt`、`run_id/a55/best_pt` 落盘路径不一致；等价核因 pre/post 同字面而不暴露。｜mvp152_r3.py:349,363-369,1071-1093｜跑 stub main，读取 `run_summary["A55"]`，与实际 torch.save 目标逐一 samefile/存在性对表。
N｜3｜新引入｜`RunContext(prestrc=...)` 在构造时只改全局 PRESTRC，但 cell_alpha/es_cell 已在模块 import 时由原 PRESTRC 装载，登记路径可能与实际依赖来源不一致。｜mvp152_r3.py:60-66,344-358,440-442,520｜以两个含不同 cell_alpha 实现的目录先后构造 RunContext(prestrc=...)，核 ca/esc 的 `__file__`、sys.modules 与登记 PRESTRC。
N｜4｜新引入｜`_resolve_paths` 对显式注入执行 `rs.discard(G)`，导致先显式构造一次后，再构造无参 RunContext 时全局 OUT 等既非 None 又不在已解析登记集，条件不命中而沿用上次显式路径，破坏缺省每运行独立。｜mvp152_r3.py:351-369｜先 `RunContext(out=tmpA)`，再 `RunContext()`，核第二次 OUT 是否仍 tmpA 而非 WORK_DIR/run_*。
N｜5｜泄漏点｜j1 出调已恢复选定状态，但执行中仍瞬态改写 step/folded/mode/rows_delta/carrier_3，且 ContrastProbes 类 docstring 仍写「只读探测·不改训练域」，严格字面边界未闭合。｜mvp152_r3.py:775-776,791-897｜在 j1 内以写钩记录 holder/buffer 写事件，并对照类 docstring 与调用前后状态。
N｜6｜余盲区｜`all_equal=true` 仍建立在递归删资源/路径键、float repr、JSON sort_keys 上，被剔键类型/值异常不可见；且 `s3 遥测形状失配 pre/post 同崩` 被计 bit_equal=True（raw=False），该计数是「同崩」不是行为等价。｜equiv_r3.py:223-275,381-382,691-706｜仅改 post 的 wall_s 类型、disk_b 值或注入重复 JSON 键重跑；另核该例 bit_equal 语义。
N｜7｜余盲区｜G3 六情景只比较 run_summary 的 G3 子树及事件序列，未逐位比较 CELL_NULL、G4、ES_CELL、A55、完整文件集、progress 与 stdout，8/8 不等于分支全产物等价。｜equiv_r3.py:384-401｜每情景保存完整 tree/run_summary/progress/stdout，按统一剔键与有意差异口径全量对表。
N｜8｜余盲区｜失败面仍缺 CPU_FULL_LOAD_INFEASIBLE；训练面未分项 Inf loss、非有限 buffer 梯度、G3 非有限、ES 硬判死、CELL-NULL killed、best_arm 两臂与写盘失败。｜equiv_r3.py:468-510；tests/test_r3.py:112-168,225-302｜分别缩 cgroup/内存上限、注入 Inf 与梯度非有限、stub esc.run_all 各判死组合、翻转 G1/G2 CE 与写盘失败并核异常和产物。
N｜9｜入包前余缺｜包布局冒烟仅复制单候选文件、prestrc 与真实 prereg，配 stub transformers 和伪底座字节，不是源码归档安装后的真实包 import/依赖/入口/清单冒烟。｜equiv_r3.py:611-640；stubkit_r3.py:71-77,118-126；mvp152_r3.py:1-16｜构建源码归档，在干净环境安装后以真实包依赖执行 import/启动链，并核 MANIFEST、README 命令与产物路径。
N｜10｜余盲区｜JsonlWriter 异常关闭/并发、空/退化词表、跨 torch 版本、CPU 预检在真实非 Linux/不同 cgroup 变体、中断续跑及完整 main 性能均未核。｜equiv_r3.py:155-211,645-682；mvp152_r3.py:453-473｜按对应平台、并发、异常、词表与中断场景补案头或实机测试，并记录口径承诺。
P｜1｜G3 s3 混合遥测缺陷及不等长/等长两态测试｜否｜本轮 A.27 明确 0 机制面扩改；案头可复现但须另立机制面改动，实机核列队492。
P｜2｜ES/CELL-NULL 判死、best_arm 两臂、写盘失败、CPU 预检不可行、Inf/梯度/G3 非有限、中断续跑｜是｜均可由 stub/fault 注入在案头补测。
P｜3｜强化 strip 存在性/类型值、浮点存储位级、JSON 重复键对表，并扩 G3 分支全产物比较｜是｜均属 equiv_r3 核自身，无须真实底座。
P｜4｜修正 A55 run_summary 路径、prestrc 注入语义、显式/缺省混合构造的 OUT 残留，并明确 j1「只读」边界｜是｜均有确定代码落点与案头复现径；是否改机制口径须主控另定。
P｜5｜真包安装/import、文件清单/MANIFEST/README/CI、干净环境冒烟｜是（入包工程面）｜本地可构建归档做安装冒烟，但须真实包文件与入包窗执行，当前仅单文件布局模拟。
P｜6｜真实 Qwen/safetensors/tokenizer、真实 prereg 读数、CUDA hooks/反向/显存、跨族独立复算｜须实机｜stub 结构上不能提供这些证据，归队492实机腿。
P｜7｜真实 wall/disk/盘满/长时资源、非 Linux/procfs/cgroup 变体、跨 torch/CUDA 版本及完整 main/GPU 计时｜须实机｜需相应宿主、平台或设备环境。
P｜8｜JsonlWriter 异常关闭/并发、空/退化词表及更多 CPU 边界｜是（并发语义先定口径）｜可在 CPU 案头补测；并发与异常关闭是否承诺须主控先定。
V｜有条件可｜案头已证面可作为 A.28 收敛判定的有限原料进入主控复核，但 131/131 不等于全分支/全产物/真实读数等价；须至少明列 N1–N10、必列 s3 缺陷与未闭余缺，真实底座、GPU、资源和跨族硬锚另列实机腿，本行不构成收敛定谳。
X｜R｜kimi:24｜遗漏｜把「rec 深拷贝已修」判为整条已修，遗漏原条目明列的 buffer/optimizer 共享模型张量面；r3 未 clone trainable 返回对象。｜mvp152_r3.py:309-310,565,581-584
X｜R｜kimi:26｜遗漏/过度保守｜写「无证据·未核」忽略 §一已载补记件实算 len(PIN)=36、剔两提升名=34 及主控采认；至多可说未另做独立重算。｜勘正补记件:60-63；主控回执:33
X｜R｜deepseek:24｜遗漏/过度保守｜同 kimi:26，原料已有实算与采认证据。｜勘正补记件:60-63；主控回执:33
X｜R｜kimi:16｜不成立/表述错｜称「显式 OUT 不复用承诺已核」与 equiv 相反：显式覆写是照用，同 OUT 第二跑 append-only 判死，属 0 隔离如实列。｜equiv_r3.py:425-432
X｜R｜deepseek:挑刺2｜证据不足｜挑刺本身成立，但判「已修」所引仅 stage_req；r3 正文职责句仍写唯一持有者，PIN 已含四项仅落点表自述，K1 原件未回改。｜mvp152_r3.py:103-110,342；勘正补记件:60-63
X｜B｜mvp152_r3.py:899-901｜过度断言/口径混｜§七 j3 matmul_calls=32 含模型前向 16 与额外 `@`16，F_linear_calls=48 含模型 32＋额外 16；不是「matmul_calls=32 其中 @16＋F.linear16」。docstring 仅额外小矩阵面可一致。｜§七计数表；mvp152_r3.py:899-901
X｜N｜4｜不成立/过度｜「j1 未恢复 RNG 状态」证据不足：j1 内随机均用局部 Generator，模型在 eval 无 dropout，未见改全局 RNG；j1 执行中瞬态改状态与只读字面问题仍成立。｜mvp152_r3.py:816-817,857-858,886
X｜R｜kimi:38｜过度/表述混｜「真包 import/安装冒烟」已列未做是对的；但案头 equiv 只复制单脚本、prestrc 与 prereg 并用 stub，不能称包布局路径闭合到真实包读音。｜equiv_r3.py:611-640
X｜R｜deepseek:38｜遗漏｜§七已有 `pytest rc=0 / 34 passed` 在册读数，退出传播已有该记录；仍缺的是独立干净环境复跑与包内 CI，不是完全无 rc 证据。｜§七 tests_rc.txt；tests/test_r3.py:1-302
X｜P｜kimi:P5｜过度断言｜把「真包安装/import、清单/MANIFEST/README/CI」归为纯案头可完成过宽；本地可做归档安装冒烟，但闭合真实包依赖/清单/入口须入包窗与真实包文件。｜mvp152_r3.py:1-16；equiv_r3.py:611-640