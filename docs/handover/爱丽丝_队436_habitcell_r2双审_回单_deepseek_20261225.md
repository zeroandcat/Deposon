挑刺1｜针对kimi条目31｜不成立｜“当前为56次前向”漏算空束直接 `ctx.model` 一次：j1 固定为初始 `cur_logits` 1＋伪束基准 `cur_logits` 1＋空束直接模型前向1，加每 seed 真束9＋伪束9；k=2、3 seeds 时总前向57（56次 `cur_logits`＋1次直接模型前向）。｜依据 mvp152_r2.py:725,738–750,767–783,801；equiv_r2.py:197–199
挑刺2｜针对kimi条目21｜过度断言｜`opt2`、`summary_log`、`bufs`、`model` 已在PIN/跨段名中；未显式的是optimizer内部state、文件句柄内部、RNG、requires_grad、holder hooks遥测等，不能笼统称optimizer/写句柄“并非PIN显式名”。｜依据 gen_r2.py:150–187
挑刺3｜针对kimi条目22｜过度断言｜g3不读取J-CELL-3特有输出；硬依赖是G2留下的 `bufs/opt2/logits_g2end/cells` 与J1末置 `folded=True`，J3只需不破坏这些状态。｜依据 mvp152_r2.py:569–709,796,813–862
挑刺4｜针对kimi条目23｜过度断言｜g4不读取 `noise_band/bound_change/jq`；它只读账本文件与 `ctx.g2`，在账本/G2就绪时可在cell_null前执行；硬序主要是cell_null→es_cell→finish及G2→g4。｜依据 mvp152_r2.py:895–921
挑刺5｜针对kimi条目19｜遗漏｜j1真束段未设置/校验 `folded=True`；若初态unfolded，`_fold_forward`忽略细胞，真束step扰动不进入前向，D会退化；不仅是结束无条件恢复True的问题。｜依据 mvp152_r2.py:208–224,725–758,796
挑刺6｜针对kimi条目35｜遗漏｜es_cell本体只计算一次 `sha_after`；`sha_before`来自 `ctx.base_sha` 缓存，故docstring“2·哈希”本身也不准确，另缺训练前向与梯度范数。｜依据 mvp152_r2.py:928–932,944–945
挑刺7｜针对整体｜遗漏｜`main()[stdout-final]` 只解析并比较 `out_a/out_b` 的最后一行JSON；未核stdout额外行、空行、告警文本，也未核stderr。｜依据 equiv_r2.py:235,297
挑刺8｜针对整体｜遗漏｜kimi条目16提重复OUT未入核，但未指出 `run_main` 每次在新建临时root下运行，天然绕开同一OUT追加与旧文件混入，当前核不能暴露该风险。｜依据 equiv_r2.py:215–235,270–272
挑刺9｜针对kimi条目28｜过度断言｜docstring括号“m＋两次kl”按三阶段口径无误，Big-O `O(V)`与调用结构亦无误；宜称“算子级计数未展开”，不宜称“不准确操作计数”。｜依据 mvp152_r2.py:100–110
挑刺10｜针对整体｜遗漏｜文件集比较只取pre实际产出的相对路径，且未比较目录结构/空目录；kimi条目6只提漏产物，未提目录面。｜依据 equiv_r2.py:273–281

条目1｜盲区｜equiv_r2.py:215–297｜main()只跑一组固定PREREG、固定种子、固定stub模型与固定文本，未记录/断言G3三分支及展开/重折组合命中，未做分支矩阵覆盖。｜复现径：读 `run_summary.json` 的 `G3.steps/switch_events`；再参数化theta与损失序列分别重跑pre/post
条目2｜盲区｜mvp152_r2.py:339–467｜启动fail-loud面未入48例：预注册缺位/指纹漂移/mtime、非法DEVICE、CUDA不可用、BASE_DIR缺位/缺件/指纹漂移、CPU预检不可行、fresh CE非有限。｜复现径：逐项删件、改一字节、提高mtime、设非法env，比较pre/post异常文案与副作用
条目3｜盲区｜mvp152_r2.py:480–548｜训练判死路径未覆盖：`W.grad`缺位、NaN/Inf loss/grad、trainable buffers数非4、hooks未触发导致ledger fail。｜复现径：stub注入 `W.grad=None`、前向NaN/Inf、少注册buffer，比较异常类型/文案/产物
条目4｜盲区｜mvp152_r2.py:176–314｜FoldedHolder的 `<8行`、重复buffer、空束注册、独立fold/unfold、hooks遥测缺失等边界/异常未单测。｜复现径：独立tiny `nn.Linear` 构造各状态并直接调用对应方法
条目5｜盲区｜mvp152_r2.py:886–1004｜ES硬判死、CELL-NULL killed、`bound_change/jq=None`、best_arm两臂、写盘失败未系统覆盖。｜复现径：stub `esc.run_all` 与G1/G2末CE翻转，核收口行为
条目6｜盲区｜equiv_r2.py:273–281｜文件集以pre实际产出为唯一基准，未硬编码期望文件清单；两侧同时漏产物仍可通过；目录结构不比较。｜复现径：两侧同时屏蔽一个非后续必需产物的保存后跑核；改为硬编码必需相对路径集再核
条目7｜盲区｜equiv_r2.py:238–266,282–297｜`strip` 递归删键不核存在性/类型/值；JSON用 `sort_keys=True` 忽略键序/重复键；float用 `repr` 非存储位级；stdout只比较最后一行JSON，不核额外行/stderr。｜复现径：只改post的 `wall_s` 类型/值或额外print后跑核；直接调用 `strip/eq` 与JSON对表段
条目8｜盲区｜equiv_r2.py:102–146｜辅助层仅CPU默认dtype/布局和列举形状；fp16/bf16/fp64、非连续、NaN/Inf、空/退化词表、不同torch版本未覆盖。｜复现径：按dtype/device/layout参数化运行pre/post，记录异常与逐元素结果
条目9｜盲区｜equiv_r2.py:139–146｜JsonlWriter只测新文件、有header、一次写入；无header、追加既有文件、重复构造、异常关闭、并发未测。｜复现径：预置JSONL后连续构造writer，分别测试 `header=None`、追加、重复启动
条目10｜盲区｜equiv_r2.py:215–235,270–272｜`run_main` 每次新建临时root，未测同一OUT重复运行、旧JSONL混入、中断续跑；而JsonlWriter以追加模式写。｜复现径：固定同一OUT连续执行两次，比较ledger/progress行数与G4读数
条目11｜盲区｜equiv_r2.py:299–337｜计时只测三个辅助函数且pearson七轮呈双峰；完整main、对象化构造/方法调用开销、GPU计时未测。｜复现径：排序打印 `*_s_all`，增加轮数，另对main分段计时
条目12｜盲区-不可证｜equiv_r2.py:189–226｜确定性占位safetensors字节只供哈希，`_LM` 权重由随机初始化产生而不读取safetensors；真实Qwen加载、state_dict映射、真实指纹不可证。｜复现径：真实底座窗加载并抽查张量/指纹；未核
条目13｜盲区-不可证｜equiv_r2.py:149–193｜tiny LM无Qwen attention/RMSNorm/RoPE/真实层宽/tokenizer；真实 `down_proj` 接线、hooks、显存与读数不可证。｜复现径：真实底座上核模块名、hooks触发、tokenizer截断；未核
条目14｜盲区-不可证｜equiv_r2.py:195–207,270–297｜stub PREREG使用 `lr=0.1`、短文本、`window_T=1`、占位theta/coupling规则；其loss/梯度/D/σ/JS/KL/flow/切换/ES不能外推真实预注册读数。｜复现径：换指纹钉定真实prereg重跑；未核
条目15｜盲区-不可证｜mvp152_r2.py:364–424,933–961｜CUDA可用性、GPU hooks/反向、跨设备数值、真实显存/CUDA性能，以及真实wall/disk cap、盘满、长时资源判死不可由CPU tiny成功轨迹证明。｜复现径：GPU窗与资源注入窗；未核
条目16｜盲区-不可证｜mvp152_r2.py:410–422｜CPU预检读取 `/proc/meminfo` 与cgroup路径；非Linux/无procfs、不同cgroup版本行为未核。｜复现径：非Linux或无procfs隔离环境设CPU启动；未核
条目17｜泄漏点｜mvp152_r2.py:725–807｜ContrastProbes.j1非只读：真束复制cell step，伪束改 `folded=False/mode/rows_delta`，空束改carrier_3；虽多数恢复，但违反类docstring“只读探测·不改训练域”字面。｜复现径：调用前后深拷贝 `holder.cells` 五个buffer与 `folded/mode/rows_delta`
条目18｜泄漏点｜mvp152_r2.py:725–758,796–803｜j1隐含要求初始 `folded=True`，结束无条件设True；carrier_3无条件清零而非恢复原值；初态unfolded或c3非零时方法独立复用不安全。｜复现径：以 `folded=False`、c3非零初态调用j1，核结束状态与D
条目19｜泄漏点｜mvp152_r2.py:729–803｜j1恢复无 `try/finally`；任一前向/拷贝异常会留下step扰动、`rows_perturb`模式或folded状态。｜复现径：在伪束单成员扰动时令 `cur_logits` 抛错，捕获后查holder状态
条目20｜泄漏点｜mvp152_r2.py:186–199,509–567,957–962｜隐式共享态超出PIN名字：holder hooks遥测/脉冲/folded、model.requires_grad、optimizer内部state、RNG、JsonlWriter句柄；`ctx.rec` 与 `ctx.g1/g2/g3/es_report` 为别名，后改同步。｜复现径：阶段边界打印holder/model/opt/RNG/writer快照；检查 `ctx.rec["G2"] is ctx.g2`
条目21｜泄漏点｜mvp152_r2.py:569–709｜GridArms.g3硬依赖G2/J1前置：`ctx.opt2/ctx.bufs/ctx.logits_g2end`、细胞注册、`folded=True`；setup后直接g3会缺属性或状态退化。｜复现径：setup后直接调用g3，或调换j1/g3，记录异常与状态差
条目22｜泄漏点｜mvp152_r2.py:872–1004｜AuditStage类名未封装硬序：cell_null设 `noise_band/bound_change/jq` 供es_cell；es_cell设 `es_report/cellnull_killed` 供finish；g4另依赖账本与g2。｜复现径：跳过cell_null直接es_cell，或直接finish，记录AttributeError/旧文件依赖
条目23｜泄漏点｜mvp152_r2.py:21–53,334–467｜配置/路径/`START_TS`/OUT/PT/A55/DEVICE为import时模块全局态，不在RunContext；同进程多实例或后改env不重载会共享首次值。｜复现径：import后改env再构造第二RunContext，观察仍用旧值
条目24｜泄漏点｜gen_r2.py:150–190｜PIN为36名，剔除提升方法后34，与K1原述“31个跨段名”口径不一致；`cur_logits/read_jsonl` 为类方法，不在实例 `__dict__`，不能称全部挂实例属性。｜复现径：`ast.literal_eval` 计PIN；setup后比 `ctx.__dict__`
条目25｜其他｜mvp152_r2.py:100–110｜在未猴子补丁、同torch/device/dtype的eager执行下，`_kl` 提级保持clamp/除法/log/乘/sum与左结合式；数值等价声明应限定此条件，跨dtype/device/编译未证。｜复现径：跑 `equiv_r2.py`；另对fp16/bf16/fp64、NaN/Inf比较；未核跨版本
条目26｜勘误｜mvp152_r2.py:334–337｜setup docstring“3次前向”错：setup只调用一次fresh-eval前向；另含prereg/base哈希与加载I/O。｜复现径：包装 `_LM.forward` 计数，仅调用 `ctx.setup()`
条目27｜勘误｜mvp152_r2.py:477–515｜g1 docstring未计每步8行flow求和；主项 `steps·(C_fwd+C_bwd)+1次评估` 外还有遥测读取/求和。｜复现径：包装forward/backward并统计flow循环
条目28｜勘误｜mvp152_r2.py:514–567｜g2 docstring未计起始一次前向、结束一次评估前向、interaction的成员行对数×遥测；`ledger_rows_for_step` 内贡献/交互双循环。｜复现径：计数forward与 `ledger_rows_for_step` 内循环
条目29｜勘误｜mvp152_r2.py:719–720｜j1次数不准：实际总前向= `3+|pseeds|·(10+4k)`；k=2、3 seeds时57（56次 `cur_logits`＋空束1次直接模型前向）。docstring `2+k·4+1+8` 每seed多1且未列固定项。｜复现径：在 `_LM.forward` 计数仅运行j1；改pseeds数
条目30｜勘误｜mvp152_r2.py:813–814｜j3实际16次前向＋32次小矩阵运算（第一次8×2次 `@`，第二次8×2次 `F.linear`），非“16·小矩阵乘”。｜复现径：计数两个8次循环内的 `@` 与 `F.linear`
条目31｜勘误｜mvp152_r2.py:569–570｜g3无条件前向14次、含可选探测最多17次，非 `≤6·C_fwd`；`≤1·C_bwd` 与代码一致。｜复现径：包装forward计数并构造高/低压力分支
条目32｜勘误｜mvp152_r2.py:872–873｜cell_null为参考1次＋重复3次=4次前向，非3次。｜复现径：包装 `ctx.cur_logits` 计数
条目33｜勘误｜mvp152_r2.py:923–924｜es_cell除OUT盘扫还做一次训练前向＋总梯度范数；且本体只算一次 `sha_after`，`sha_before` 为缓存，非两次哈希。｜复现径：包装 `forward_loss/total_grad_norm/sha256_file`
条目34｜勘误｜mvp152_r2.py:967–968｜finish不只buffers字节：还保存best_obj、g2_buffers_snap、latest、序列化rec、print；宜标 `O(全部落盘/序列化对象字节)`。｜复现径：分别令best_arm=G1/G2，统计 `torch.save` 对象与rec长度
条目35｜入包必改｜mvp152_r2.py:463–467｜`runnable_meta.runner` 仍为 `run_mvp152_fix195.py`；入包后来源登记错误，且改字面会破坏现等价核对表，须登记有意差异或调整剔除/预期。｜复现径：stub跑main读 `run_summary.json`，与 `__file__` 对照
条目36｜入包必改｜mvp152_r2.py:24–40｜实验目录非包内 `mvpv1` 布局，PRESTRC/prereg缺省不能直接入包；须固定包位置、随包prereg与指纹、真实import冒烟。｜复现径：复制到包布局后清空全部 `MVP152_*` 路径仅设BASE_DIR跑启动链
条目37｜入包必改｜mvp152_r2.py:30–37｜OUT/PT_DIR/A55缺省写HERE代码目录，只读安装或多运行共用会失败/污染；入包应显式工作目录或每运行独立目录。｜复现径：包目录只读且不设输出env，运行至首个写盘步骤
条目38｜入包必改｜equiv_r2.py:1–12,339–351｜MANIFEST哈希代位不是测试通过；入包前须可重复单测/集成测覆盖FoldedHolder、失败面、G3分支、真实包布局。现有pytest/CI是否另有建设未核。｜复现径：干净环境执行测试命令并核非零退出传播；未核
条目39｜入包必改｜mvp152_r2.py:2–14｜候选入包须更新文件清单/MANIFEST、运行说明、CPU探针非生产读数声明、等价核适用范围；现有包CI自述内容未核。｜复现径：新源码归档安装后核清单/哈希/env/干净目录冒烟；未核
条目40｜入包必改｜mvp152_r2.py:398–422｜CPU档依赖Linux `/proc`与cgroup路径；若包声明跨平台须平台门控；当前跨平台支持范围未核。｜复现径：非Linux或无procfs隔离环境设 `MVP152_DEVICE=cpu` 启动；未核
条目41｜入包必改｜mvp152_r2.py:463–467；equiv_r2.py:238–266｜若修 `runner` 字面，必须在等价核中处理该元数据差异（剔除或设预期），否则48例会新增不等。｜复现径：改runner后跑 `equiv_r2.py`，定位 `run_summary` 差异
判语：不可｜理由：现有48例只支持同一CPU tiny stub成功轨迹与kl提级的有限数值等价；分支/失败面、真实底座、GPU/资源面、入包布局与测试套件未核，且 `runnable_meta`、多处Big-O和j1边界状态需修正，未达A.28收敛判定所需实机消融与跨族独立硬锚条件。