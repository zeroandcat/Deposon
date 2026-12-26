条目1｜盲区｜equiv_r2.py:215–297｜main() 仅跑一组固定输入、一个成功轨迹；G3 的 s1 展开、s2 重折、s3 训练/不训练及展开/重折各条件分支至多覆盖实际命中的一侧，未做分支矩阵覆盖。｜复现径：为 `run_main` 增加分支探针记录 `st1/st2/st3.action`、`opt_step`，再分别构造高低 `theta_hi/theta_lo` 与不同损失序列重跑 pre/post。
条目2｜盲区｜mvp152_r2.py:339–467｜预注册件缺位/指纹漂移/mtime、设备非法/CUDA 不可用、底座缺件/指纹漂移、CPU 预检不可行、fresh CE 非有限等启动失败面均未入 48 例。｜复现径：逐项删件、改一字节、提高 mtime、设非法 `MVP152_DEVICE`、取消 `MVP152_BASE_DIR`、缩小可用内存上限，断言各自 fail-loud 文案及无副作用。
条目3｜盲区｜mvp152_r2.py:480–548｜`W.grad` 缺位、非有限损失/梯度、trainable buffers 数非 4 等训练判死路径未覆盖。｜复现径：stub 中分别令 `W.grad=None`、前向返回 NaN/Inf、少注册一个 buffer，核对 pre/post 异常类型、消息及产物。
条目4｜盲区｜mvp152_r2.py:182–293｜FoldedHolder 仅靠一次 tiny main 间接覆盖；`<8` 行、重复 buffer、hooks 未触发、空束注册及 fold/unfold 独立组合未单测。｜复现径：用独立 tiny `nn.Linear` 分别构造上述状态并直接调用对应方法。
条目5｜盲区｜mvp152_r2.py:886–1004｜ES 硬判死、CELL-NULL killed、`bound_change/jq=None`、A.55 `best_arm` 另一臂及写盘失败未系统覆盖。｜复现径：stub `esc.run_all` 与 G1/G2 末 CE，分别翻转判定并检查收口行为。
条目6｜盲区｜equiv_r2.py:273–281｜文件集以 pre 实际产出为基准，若 pre/post 同时漏掉某个应有产物，`main()[file-set]` 仍可通过；14 件并非独立期望清单。｜复现径：在两侧同时屏蔽一个非后续必需产物的保存，跑核可见文件集仍一致；改为硬编码必需相对路径集再核。
条目7｜盲区｜equiv_r2.py:238–266｜递归剔除键不核存在性、类型和值，资源/路径元数据回归可被隐藏；浮点用 `repr` 也非存储位级比较，JSON 还忽略对象键序及重复键。｜复现径：仅改变 post 的 `wall_s/disk_b` 类型或值后重跑；另以不同 NaN 标量、不同 JSON 键序样本直接调用 `strip/eq` 与 JSON 对表段。
条目8｜盲区｜equiv_r2.py:102–146｜辅助层仅覆盖 CPU 默认浮点环境和列举形状；float16/bfloat16/float64、CUDA、非连续张量、异常值、空/退化词表及不同 torch 版本未覆盖。｜复现径：对同一输入矩阵按 dtype/device/layout 参数化运行 pre/post，并记录异常与逐元素结果。
条目9｜盲区｜equiv_r2.py:139–146｜JsonlWriter 只测新文件、有 header、一次写入；无 header、追加既有文件、多次运行、异常关闭及并发写未覆盖。｜复现径：预置既有 JSONL 后连续构造两个 writer，并分别测试 `header=None`、重复启动和两个写句柄。
条目10｜盲区-不可证｜equiv_r2.py:189–226｜确定性 safetensors 字节只供哈希，`_LM` 权重另由随机初始化产生，故真实 safetensors 解析、Qwen 权重装载、state_dict 映射及真实性指纹均不可证。｜复现径：本 stub 径之外，以真实 Qwen3-0.6B 本地件执行加载前后权重形状、抽查张量及指纹核。
条目11｜盲区-不可证｜equiv_r2.py:149–193｜tiny LM 无 Qwen  attention、归一化、旋转位置、真实层宽及真实 tokenizer，目标 `down_proj` 名称命中不能证明真实模型接线、显存和读数。｜复现径：真实底座上核 `model.layers.-1.mlp.down_proj`、成员行形状、hooks 触发和 tokenizer 截断结果。
条目12｜盲区-不可证｜equiv_r2.py:270–297｜stub 下的 loss、梯度、D/σ、JS/KL、flow/grad_dot、耦合度、切换事件、best_arm 与 ES/CELL-NULL 结果均不能外推为真实模型读数。｜复现径：须在有卡窗用真实底座、真实预注册件重跑，并由跨族独立复算硬锚对表。
条目13｜盲区-不可证｜mvp152_r2.py:364–424｜CUDA 可用性、GPU hooks/反向、跨设备数值、真实显存需求和 CUDA 性能在 CPU 核中不可证。｜复现径：GPU 窗分别跑 G1/G2/G3，保存设备、dtype、梯度及张量摘要并做消融。
条目14｜盲区-不可证｜equiv_r2.py:195–207｜stub 预注册件使用 `lr=0.1`、短文本、`window_T=1` 和占位规则，真实预注册阈值、数据长度、压力标定与顶帽行为不可证。｜复现径：换用指纹钉定的真实 prereg，并固定真实配置逐项核对 frozen_values 和执行轨迹。
条目15｜盲区-不可证｜mvp152_r2.py:933–961｜真实 wall/disk cap、长时间运行、宿主内存变化、盘满及 ES 资源判死均不可由一次 tiny 成功运行证明。｜复现径：独立测试环境注入小 wall/disk cap、盘写错误及资源读数，观察 fail-loud 和产物完整性。
条目16｜盲区｜mvp152_r2.py:358–362｜OUT 下 JSONL 采用追加写且缺运行隔离，重复运行、旧产物混入和中断续跑行为未入核。｜复现径：同一 OUT 连续执行两次，比较 ledger/progress 行数、G4 读数和 run_summary。
条目17｜其他｜timing_table.tsv:4｜pearson 的 1.7293/1.8021 来自双峰耗时中取中位，不能据此断定对象化造成约 1.7 倍回归；完整 main 性能也未测。｜复现径：排序打印 `equiv_report.json` 的七轮 `*_s_all`，增加轮数并分簇报告中位/均值，同时分别基准 main。
条目18｜泄漏点｜mvp152_r2.py:732–803｜ContrastProbes.j1 并非只读：改写 cell step、`folded/mode/rows_delta`，并写空束 carrier，与类 docstring 的严格字面边界不符。｜复现径：在 j1 前后深拷贝 `holder.__dict__` 与五个细胞 buffer，比较调用期间写事件；用属性 setter/Tensor 写钩可逐步定位上述行。
条目19｜泄漏点｜mvp152_r2.py:766–803｜j1 不保存原 folded 状态而无条件恢复为 True，空束 carrier 也无条件清零而非恢复原值；当前 main 因初态恰好避开差异，方法独立复用不安全。｜复现径：在非零 carrier_3、unfolded 初态调用 j1，结束后观察 `folded=True` 且 carrier_3 全零。
条目20｜泄漏点｜mvp152_r2.py:729–803｜j1 的状态恢复无 `try/finally`，任一前向或拷贝异常都会留下扰动后的 step、rows_perturb 模式或 folded 状态。｜复现径：在伪束单成员扰动中令一次 `cur_logits` 抛错，捕获后检查 `holder.mode/rows_delta`。
条目21｜泄漏点｜mvp152_r2.py:186–199｜跨段隐式态还包括 holder 的 hooks 遥测、脉冲/折叠状态、模型 `requires_grad`、optimizer、随机状态和文件写句柄，并非 PIN 中显式 `ctx.*` 名所能完整描述。｜复现径：在 main 各阶段边界打印 holder/model/optimizer/RNG/writer 状态快照。
条目22｜泄漏点｜mvp152_r2.py:569–709｜GridArms.g3 强依赖 G2/J1/J3 留下的 `bufs/opt2/logits_g2end`、细胞注册和 folded 状态，段序是不可见前置条件。｜复现径：完成 setup 后直接调用 `g3()`，或调换 j1/g3 顺序，记录 AttributeError/状态差异。
条目23｜泄漏点｜mvp152_r2.py:872–1004｜AuditStage 内部也有 cell_null→g4/es_cell→finish 的硬序依赖，且读取 G2/G3 与账本文件；类名并未封装这些不变量。｜复现径：分别直接调用 `es_cell()`、`finish()` 或跳过 `cell_null()`，观察缺失属性和旧文件依赖。
条目24｜泄漏点｜mvp152_r2.py:509–567｜`ctx.g1/g2/g3/es_report` 与 `ctx.rec` 内对象互为别名，buffer/optimizer 也共享模型张量；后续原地改会同步改审计记录。｜复现径：检查 `ctx.rec["G2"] is ctx.g2`，再原地改 `ctx.g2["steps"]` 并观察 rec；对 `get_buffer` 与 trainable 列表检查 `data_ptr`。
条目25｜泄漏点｜mvp152_r2.py:21–53｜配置、模块导入路径、`START_TS` 和输出目录为 import 时模块全局态，不在 RunContext 内，多实例/同进程不同配置会互相受限。｜复现径：同进程修改环境变量后构造第二个 RunContext，配置仍取首次 import 值。
条目26｜其他｜gen_r2.py:145–190｜PIN 实为 36 名，含两个提升方法后为 34；且两个方法位于类而非实例 `__dict__`，与“31 个跨段名/全部实例属性”的原述口径不一致。｜复现径：用 `ast.literal_eval` 读取 PIN 集合并计数，再在 setup 后比较 `ctx.__dict__` 与 PIN。
条目27｜其他｜mvp152_r2.py:100–110｜正常未猴子补丁的 eager PyTorch 下，kl 提级保持同一 clamp、除法、log、乘、sum 与左结合浮点表达式，函数边界本身不引入算术次序变化；等价声明仍应限定于相同 torch/device/dtype。｜复现径：运行 `python3 equiv_r2.py`，再对 fp16/bfloat16/fp32/fp64、零/负/NaN/Inf 输入比较 `pre.js_torch` 与 post 的返回值及异常。
条目28｜勘误｜mvp152_r2.py:107–110｜`O(V)` 渐近标注无误，但“三次逐元素扫描”不是准确操作计数：两次 `_kl` 各自还含多次 clamp、除、log、乘和归约。｜复现径：逐行展开 `_kl` 的 Torch 算子调用并计数。
条目29｜勘误｜mvp152_r2.py:334–337｜setup 实际只有一次 fresh-eval 前向，不是“3 次前向”；还含 prereg 哈希及 safetensors/config 哈希，完整时间界应计入这些 I/O。｜复现径：包装 `_LM.forward` 计数，仅调用 `ctx.setup()`。
条目30｜勘误｜mvp152_r2.py:477–567｜g1 每步还计算 8 行 flow；g2 另有起始和结束两次前向，且 interaction 枚举引入成员行对数×遥测量，现标注均不完整。｜复现径：分别包装 forward、backward 和 `ledger_rows_for_step`，按 steps 统计调用及内层循环次数。
条目31｜勘误｜mvp152_r2.py:719–720｜j1 精确前向数应为 `2+|pseeds|·(10+4k)`；当前 k=2、3 seeds 为 56 次，docstring 的乘式既错列每次种子开销又未正确列首尾两次。｜复现径：在 `_LM.forward` 加计数，仅运行 j1，并分别改动 pseeds 数验证公式。
条目32｜勘误｜mvp152_r2.py:813–814｜j3 为 16 次前向加 32 次小矩阵计算，不是 16 次小矩阵乘。｜复现径：两个 8 次循环中分别计数 `yk=...@x.T` 与 `F.linear`。
条目33｜勘误｜mvp152_r2.py:569–570｜g3 无条件前向已为 14 次，含可选展开/重折探测最多 17 次，不是 `≤6·C_fwd`；`≤1·C_bwd` 与代码一致。｜复现径：计数 setup 后 g3 的 1 次锚定、6 次标定、各步训练/评估及末次评估，再构造高/低压力分支。
条目34｜勘误｜mvp152_r2.py:872–873｜cell_null 为一次参考前向加三次重复前向，共 `4·C_fwd`，不是 3 次。｜复现径：包装 `ctx.cur_logits` 计数调用。
条目35｜勘误｜mvp152_r2.py:923–924｜es_cell 还执行一次完整训练前向及梯度范数扫描，不能仅标两次哈希与 OUT 盘扫。｜复现径：在 es_cell 单独包装 `ScatterMetrics.forward_loss` 与 `GradStats.total_grad_norm`。
条目36｜勘误｜mvp152_r2.py:967–968｜finish 的代价还含 G1 候选张量、run_summary 序列化及 stdout，不只是 buffers 字节；宜标为 O(全部落盘对象字节)。｜复现径：分别令 best_arm=G1/G2，统计 `torch.save` 对象和 rec 序列化大小。
条目37｜入包必改｜mvp152_r2.py:463–467｜`runnable_meta.runner` 仍写底本文件名，r2 入包后会形成错误来源登记；改动后等价核须单独登记这一有意元数据差异。｜复现径：运行一次 stub main，读取 `run_summary.json` 的该字段并与 `__file__` 对照。
条目38｜入包必改｜mvp152_r2.py:24–40｜当前实验目录并非包内 `mvpv1` 布局，缺省 PRESTRC/prereg 路径不能直接作为入包运行证明；入包须固定位置、随包 prereg、指纹及真实 import 冒烟。｜复现径：复制到目标包布局后清空全部 `MVP152_*` 路径覆写，仅设 BASE_DIR，执行启动链。
条目39｜入包必改｜mvp152_r2.py:30–37｜OUT/PT_DIR/A55 缺省写入代码目录，安装包只读或多运行共用时会失败/污染；入包应改为显式工作目录或每运行独立目录。｜复现径：将包目录设为只读且不设输出 env，运行至首个写盘步骤。
条目40｜入包必改｜equiv_r2.py:1–12｜MANIFEST 哈希代位不构成测试通过；入包前须有可重复单元/集成测试，至少覆盖 FoldedHolder、失败面、G3 分支矩阵和真实包布局。｜复现径：在干净环境执行测试命令并核对非零退出传播；现有 pytest/CI 是否另有建设＝未核。
条目41｜入包必改｜mvp152_r2.py:2–14｜候选入包须同步更新包文件清单/MANIFEST、运行说明、CPU 探针非生产读数声明及等价核适用范围；现有包 CI 自述内容＝未核。｜复现径：从新源码归档安装，核文件清单、哈希、命令行环境与干净目录冒烟。
条目42｜入包必改｜mvp152_r2.py:398–422｜CPU 档无条件读取 Linux `/proc/meminfo`，若包声明跨平台则须平台门控；当前跨平台支持范围＝未核。｜复现径：在非 Linux 或无 procfs 的隔离环境设 `MVP152_DEVICE=cpu` 启动。
判语：有条件可（条件：先完成真实底座/GPU 窗实机消融与跨族独立复算，补齐分支及失败面测试，并修正入包路径、输出隔离、runner 元数据和测试/清单）｜理由：现有 48 例支持同一 CPU tiny stub 成功轨迹及 kl 提级的有限行为等价，但不能证明真实模型读数、GPU/资源面、完整分支或生产包可运行，且多处 Big-O 与职责边界描述需勘误。