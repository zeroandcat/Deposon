# 队173 群内腿逐题作答件（鲍勃-实验分析师·2026-12-20）

> 考题来源＝外部考题位 kimi-k3.1-pro 回单 `call2_kimi_main_answer.md` `0db03cbb5e8380a8`（verbatim·0 改字·8 题＋2 隐患）。本件＝席侧逐题机械作答，证据全部指向窗域读数件（`T10_out_m1.json`／`T10_out_nm.json`／`T10_tests_*.log`／`A0*_*.log`），0 编造。**答达与否是本席自评，判定面呈主控验收位定谳〔A.45〕。**
> 〔勘正候选·回单用词〕回单 Q2/Q6 两处把 0.6B 底座的 `model.safetensors`／分词器写成「kimi-k3.1-pro」＝考官笔误（材料原文为 Qwen3-0.6B）；按语义作答，回单原件 0 改。

## 一·逐题作答

| 题 | 问什么（摘要） | 机械读出与证据 | 答达自评 |
|---|---|---|---|
| Q1 | T2 的 patch 目标是哪个文件？会不会退化成 T1 的 py_compile？ | 包内 4 个 diff 的目标都是 `base_strc_ignite_v1.py`（a/b/c 各 6 个 hunk，c2 为 5 个、原地改写形），**该基线文件不在包内，也不在模型域**——所以无法直接对原件干跑。替代做法：在副本域用 a 形 diff 反向重建基线（sha16 `7290eb020a87ad53`），再对 4 个 diff 各做 `patch --dry-run`（rc 全 0），然后真实打到临时文件，与包内已发布的 `strc_edit_{a,b,c,c2}_v1.py` 逐字节比对＝**4/4 BYTE_IDENTICAL**，两机同。包内脚本写盘目标静态扫描＝0 条写模型域。**如实承认**：这验证的是补丁集自洽（同一基线、可干净应用、结果与随包文件一致），不验证补丁打到真实模型后的语义正确性。T2 与 T1 的区分＝T1 只看文件哈希与语法，T2 多了「diff 能应用且与成品一致」。 | 达（带边界） |
| Q2 | cgroup memory.max 实值？全量加载是否注定走「不可行」分支？ | 两机 `memory.max=2147483648`（2 GiB）。测试进程加载 torch 后 anon≈650–870 MB，可用≈1.28–1.49 GB；权重 1,503,300,328 B×1.15＋400 MB 余量≈2.15 GB＞可用 → **full_load=SKIP_INFEASIBLE（两机）**，未尝试，因此没有 RSS 峰值。**承认：在这个内存硬顶下全量加载分支从设计上就是不可行，本项无判定力。** 补做的替代项：单张量实载（`model.layers.0.self_attn.q_proj.weight`，[2048,1024] bf16）＋CPU 小算子前向，输出有限（y_finite=true，两机 y_abs_mean 均 0.434115774…），进程峰值 RSS≈725–742 MB。 | 达（如实：全量分支恒跳过） |
| Q3 | 新机有没有回滚验证？.bashrc 回滚覆盖了吗？ | T6 实际在**两机各跑了一遍**：副本内改文件→删副本（两机 copy_removed=true）→原件门复算 22/22 OK、0 NOT_OK→模型域 7 件 sha 全量重算与窗始逐位相同（两机 model_domain_identical=true）。.bashrc：机1 备份 `.bashrc.bak_premod186_20261220`、新机备份 `.bashrc.bak_premod172_20261220`，当前文件＝备份＋末尾 4 行标记块（prefix_identical=true，两机）。**未做**：没有真的执行 `cp 备份 .bashrc` 恢复（红线 0 改 .bashrc），所以「恢复动作本身」只是结构上可证（前缀恒等），不是实跑验证。 | 达（恢复动作未实跑如实注） |
| Q4 | T1–T8 相对 SELFTEST 的新增验证面？CPU 域通过的语义边界？ | 见 §二对照表。**明确声明边界**：本窗全部测试不包含「CELL-α 骨架接真实模型 tensor 做前向/反向」，数值行为面在无卡域 0 覆盖；本窗的「测试通过」只表示预置件完整、自洽、可回滚、分词器与配置在两机可用。它不等于「魔改机制已验证」——后者需要实机消融（MVP-V1 G1–G4），本窗列为需卡项。 | 达 |
| Q5 | runner 引用 pending_fields 的行数？None 时怎么走？本窗有没有调用 runner？ | `run_mvp152.py` 与 `PR_CELL_1_prereg_m152.json` 中「pending_fields」字样＝0 处（预注册件顶层 12 键，无该键；runner 值面直接读 `prereg["frozen_values"]` 等）。runner 缺位即 `fail-loud`（L288–290：预注册件缺位或 mtime 晚于启动即 raise）。**本窗对 runner 做了 1 次可执行性探针（每机 1 次，传 `--help`，runner 无 argparse）**：机1 在加载预注册件时 `FileNotFoundError`——runner 硬编码读 `<脚本目录>/prereg/PR_CELL_1_prereg_m152.json`，而包内把预注册件放在 `mvpv1/` 根下（无 `prereg/` 子目录）；新机更早在 `import cell_alpha` 处 `ModuleNotFoundError`（runner 硬编码 PRESTRC=`/root/autodl-tmp/work_cell150/prestrc150`，新机无此目录）。两次都在任何计算前退出（0 加载 0 训练）。机1 原生布局 `work_cell152/prereg/` 下的预注册件 sha16 `782b156a9e18446a` 与包内件相同。**结论：包内 runner 目前不能从包布局直接启动，只可在机1 原生工作目录布局下运行；本窗 0 实跑训练。** | 达（发现缺陷） |
| Q6 | T5 对 35B Strata 族做了跨版本逐 id 一致吗？ | 没有。T5 范围＝Qwen3-0.6B（两机、跨 transformers 5.24.1↔5.26.0）。35B Strata 族只在新机对其 `tokenizer/` 子目录做了官方 `SHA256SUMS.txt` 复算（5/5 OK）；主目录清单（含 22.6 GB 主件等 8 条）本窗未跑。35B 族跨版本逐 id 一致＝未测。开源文档里的限制声明文本＝**当前材料未载**，需随队174 补写。 | 部分达（范围受限如实注） |
| Q7 | scipy 1.14.1 与 1.18.1 对同一统计计算结果是否一致？ | 两机各跑同一组向量（jensenshannon／entropy／kl_div／wasserstein）：kl_div 与 wasserstein 逐位相同；**jensenshannon 与 entropy 在第 15–16 位小数不同**（如 0.07637851816556712 对 0.07637851816556687）。另：预置包内脚本（runner＋prestrc150 全部 .py）对 scipy 的 import＝0 处。「双版覆盖」的准确含义＝两版都装得上、常见统计量数值一致到 1e-15 量级；**不是**逐位相同，任何按位比对的判据会受影响。 | 达 |
| Q8 | T8 相对 T1＋T7 有没有额外判定力？ | T8 做的事：定位引擎目录 `/root/.local/share/strata/components/engine/0.1.84-linux-x86_64-cuda-cuda13`，12 个文件逐一算 sha16（含 `strata` 主程序 `7266900c11b1ef8c`），读 BUILD.json（version 0.1.84·archs 75;86;89;120·cuda 13.0），确认引擎自带清单 `engine-component.json` 在位。独有字段＝引擎 12 件指纹与 BUILD 元数据（T1/T7 都不含）。但**这些指纹尚未与官方清单逐件对表**（本窗只录了值，对表沿用队187 的 11/11 结论），而且 engine_usable 仍然未证。**承认：T8 是在位核，判定力弱；真正有判定力的是到卡后的引擎 GPU 实启冒烟。** | 部分达（判定力弱如实注） |

## 二·T1–T8 与 SELFTEST 的覆盖对照（Q4 证据）

| 项 | 一句话验证内容 | 相对 SELFTEST 的新增面 |
|---|---|---|
| T1 | 包 22 件＋骨架 8 件 sha 门、9 个 .py 语法编译、预注册 JSON 可解析（两机） | 多机一致性＋机1 首次复算（SELFTEST 仅证明骨架逻辑） |
| T2 | 4 个补丁可干净应用到公共基线，产物与随包成品逐字节一致（两机） | 全新（SELFTEST 不含补丁） |
| T3 | 显式 source 环境件后 python3 在径、HF_ENDPOINT/PREMOD172_HOME 生效；7 个依赖版本实录（两机） | 全新（环境面） |
| T4 | 配置加载（28 层·hidden 1024）、权重头 311 键 bf16、单张量实载＋小算子前向；全量加载因 2 GiB 硬顶跳过 | 部分（真 tensor 触碰是新的，但仅单张量） |
| T5 | 分词器 7 件指纹对队172 载值 7/7；8 句探针两库 0 失配、回环 8/8、special token 14/14 单 id；两机跨版本 id 序列指纹相同 `87534a44ec0d5e8e` | 多机跨版本复算（队172 已做过同类检查） |
| T6 | 副本改动可删、原件门与模型域恒等、.bashrc 备份前缀恒等（两机） | 全新 |
| T7 | 35B 底座 38 件 sha 终值对官方 LFS oid（新机） | 全新 |
| T8 | strata 引擎 12 件指纹与 BUILD 元数据在位（新机） | 全新，但判定力弱 |

## 三·两条隐患的席侧回应

- **H1（开源包缺正式环 runner／包自洽性）**：成立，且本窗实测更具体——包内连 MVP runner 也不能从包布局直接启动（Q5）。去队174 的处置建议＝①补 `mvpv1/prereg/` 目录结构或改 runner 的路径常量；②把 PRESTRC 从硬编码机1 路径改为包内相对路径；③修复版正式环 runner 取共享区 `handover/pr_cell181_runner_20261220/`；④开源包 README 写明「需卡项未验证」清单。
- **H2（测试计划由被审方自设、外部性不足）**：成立。本窗的补救只有一条——考题由外部考官针对测试计划本身出（Q1/Q2/Q4/Q8 都打在计划弱点上，本件逐题如实承认）。测试计划设计未经外部事前审阅，这一点请主控在定谳时计入。

## 四·席侧结论（呈主控定谳·0 自断「可开源」）

无卡 CPU 域可做的测试里：完整性、补丁自洽、配置、分词器回归、可回滚、35B 底座 sha 终值 6 项达标；模型加载冒烟只有小档达（全量分支不可行）；runner 可执行性与开源包自洽性**不达**（Q5/H1）；需卡项（实触消融、训练面、strata 引擎 GPU 实启）全部未测。「魔改完成」中的机制验证部分在本窗没有新增证据。

——鲍勃-实验分析师（6af676c5ba1be9017e5fe8c7）·2026-12-20 22:0x +08:00
