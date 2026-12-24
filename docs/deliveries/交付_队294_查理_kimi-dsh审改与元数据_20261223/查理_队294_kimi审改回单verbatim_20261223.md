# 一、总评（≤200字：最致命的 3 个问题＋是否已达 arXiv 投稿质量，直说）

未达 arXiv 投稿质量。三项阻断：397行数学定界符缺损，源稿不可交付；“单位向量”与 $g(u)=31.53$ 数学冲突，阳性控制定义须核清；预注册、代码和读数尚未公开且作者信息占位，核心可核验性不足。第2轮主表数值与 JSON 一致，判死范围披露较充分，但机械判据、噪声底及主/登记探针的表述仍须收紧。

# 二、审改意见清单（表格，15–40 条，按严重度降序；每条给：ID｜位置（tex 行号＋节名/label）｜原文片段（逐字，≤50字符）｜问题类型（结构/论证/表述/数值一致性/预注册偏离披露/局限/对表行）｜严重度（阻断/重要/次要）｜建议（给出可直接替换的 LaTeX 英文文本或明确改法＋一句理由）

纪律说明：以下不建议改写、美化或弱化任何实测数值；数值不一致只列入第三部分。未编译，故编译判断仅依据源码静态审查。

| ID | 位置（tex 行号＋节名/label） | 原文片段（逐字） | 问题类型 | 严重度 | 建议 |
|---|---|---|---|---|---|
| R01 | L397，Second round／`sec:results-round2` | `with $d=-47.8553 and $t(39)=-302.664` | 表述 | 阻断 | 仅补定界符：`with $d=-47.8553$ and $t(39)=-302.664$`；两个 `$` 缺失会破坏数学模式并妨碍交付，数值保持原样。 |
| R02 | L141、L171、L403，`sec:design-D`、`tab:arms`、`sec:results-round2` | `$g(u)=31.53~$` | 论证 | 阻断 | 在 L403 后加：`For $\lVert u\rVert_2=1$, the displayed definition gives $g(u)=\tfrac12(1-\sum_i u_i^4)\in[0,\tfrac12]$. The registered value $g(u)=31.53$ is therefore incompatible with the definition as written. We retain the registered reading and leave the probe scaling used by the read-out to be verified; no corrected value is inferred here.` 单位 $L_2$ 向量下原式不可能超过 $1/2$，必须核清实现与定义，不能猜改读数。 |
| R03 | L463，Data and code availability／`sec:data` | `planned but not yet done` | 结构 | 阻断 | 投稿前提供可公开解析的 repository/DOI、许可、冻结预注册与全部修订、统一登记表、runner、逐探针读数、统计文件、manifest 和精确运行命令；至少让审稿人能独立核验哈希与统计。以“预注册”为核心贡献却没有可访问登记文本，证据链未闭合。 |
| R04 | L50，标题页 | `to be completed before submission` | 结构 | 阻断 | 用真实 affiliation、e-mail、corresponding-author details 替换整个方括号占位；arXiv 不应带明显提交占位符。 |
| R05 | L143、L177，`eq:D`、`tab:arms` | `a single-member state carries a probe vector` | 论证 | 重要 | 将 caption 首句替换为：`A9 applies the injected term only in the joint state by construction. The stronger assertion that $g(u)$ itself vanishes in a single-member state would require a one-coordinate mask for $u$; Eq.~(\ref{eq:D}) instead describes perturbing one member by the full $\varepsilon u$, so that assertion is not made here.` “一个 member”不等于“一个坐标”；注入仅入 joint 可由设计成立，但不能由错误的 $g$ 消失理由支撑。 |
| R06 | L393、L397，`tab:j1r2`、`sec:results-round2` | `do not decide here how condition (b)` | 论证 | 重要 | L393 改为：`Condition (b), $p<0.05$: met as written at both step counts, although the mean difference is negative; direction is assessed separately by condition (d).` L397 相应改为：`Read literally as registered, condition (b) is met at both step counts. We do not reinterpret it post hoc as a positive-direction test; J1$'$ remains not supported because conditions (a), (c) and (d) fail.` 两档 $p<0.05$，不能再把该子条件写成未决；总判定仍是不支持。 |
| R07 | L397，`sec:results-round2` | `without one being preferred` | 论证 | 重要 | 段末替换为：`The own-probe registration does not meet condition (b) ($p=0.4166$) and is likewise not supported; under Section~\ref{sec:design-round2}, it remains report-only and does not replace the pre-registered fixed-probe adjudication.` L204 已明确 fixed probe 入判、own probe 仅登记，不能写成二者地位相同。 |
| R08 | L148–150、L239–240、L417，`sec:design-D`、`tab:self`、`sec:deviations` | `numerical floor` | 论证 | 重要 | 保留 $\taunum$ 公式、阈值和全部读数，在 L150 后加：`Because both the softmax and $\js$ are nonlinear, additivity of the twin's row outputs does not by itself imply $D_{\mathrm{twin}}=0$. The twin residual may therefore contain deterministic algebraic non-additivity as well as finite-precision or read-out error. A6 repeats an unchanged configuration and estimates neither reduction-order nor thread-count sensitivity. We retain $\taunum$ exactly as pre-registered, but interpret it as an operational self-check floor, not as a pure numerical-noise estimate or a 95\% quantile.` 并把全稿解释性称呼统一为 `registered operational floor $\taunum$`；A7 残差不必然全是数值噪声。 |
| R09 | L397–401、L433，`sec:results-round2`、`sec:discussion` | `the effect size is about $-$47.86` | 论证 | 重要 | 在 L397 floor 比较后加：`The large absolute $d$ results from standardising a very small absolute mean difference by a very small paired standard deviation at one fixed probe; it is not a large absolute effect. The non-central-$t$ interval is expressed in the same standard-deviation units. Neither the large absolute $d$ nor the small two-sided $p$-value licenses a claim of a large absolute effect, and no mechanism is attributed to the negative sign.` L401 再加：`The adjudication also uses the fixed-probe read-out and training variation supplied only through the initial step-buffer noise; it does not decide a design crossing training repetitions with multiple probe vectors.` 保留 `dead`，只澄清标准化量与绝对量级。 |
| R10 | L409、L420、L422，`sec:results-round2`、`sec:deviations` | `Two items of deviation 6, executed.` | 预注册偏离披露 | 重要 | 标题改为 `\paragraph{Two items of deviation 6, registered in round two.}`；L420 的 `Both were executed in round two` 改为 `In round two, A4 was included as a registered face without a separate run, and the smoke anchor was re-run in the MVP-V1 package layout.` 同段和 L458 明说 A4 未单独运行，“executed”自相矛盾。 |
| R11 | L57，Abstract | `The design was pinned before the run:` | 表述 | 重要 | 改为 `The first-round design was pinned before the run:`；当前句随后只写 20 probes/one state，而全文另有第2轮 40 training repetitions/fixed probe，须限定轮次。 |
| R12 | L473，Conclusion／`sec:conclusion` | `the non-additivity effect size is $d=0.40$` | 数值一致性 | 重要 | 改为 `in round one, the non-additivity effect size is $d=0.40$`；结论先给首轮 $d$、后给第2轮判死，不标轮次易误读为统一效应量。 |
| R13 | L433、L441、L473，`sec:discussion`、`sec:limits`、`sec:conclusion` | `about $2\times10^{4}$ times below` | 数值一致性 | 重要 | 三处只补步骤范围，写成 `about $2\times10^{4}$ times below the numerical floor at $S=30$`（或沿用 R08 的 operational-floor 术语）；L397 明确 $S=100$ 对应另一倍数，概括句不能覆盖两档。不得改动倍数读数。 |
| R14 | L443，Limitations item 3／`sec:limits` | `Single trained state on the natural-language face.` | 局限 | 重要 | 标题改为 `\item \textbf{Round-one natural-language face: one trained state; round two: 40 further states.}`；首两句改为 `For round one, the usage readings are 50 probes on one state. Within that round, the same probe set on a second trained state was not run.` 原文先称未跑第二状态，随后又列第2轮 40 个进一步状态，需消除表面冲突。 |
| R15 | L442，Limitations item 2／`sec:limits` | `A claim about robustness across training seeds` | 局限 | 重要 | 改为 `For round one, a claim about robustness across training seeds is not licensed.`；第2轮确有 40 training repetitions，原句不能无轮次覆盖全稿。 |
| R16 | L458，Not measured／`sec:limits` | `randomised data order or initialisation` | 局限 | 重要 | 与 L453 对齐为 `training with randomised data order or randomised carrier initialisation`；第2轮已经随机化 initial step buffers，原句把已做的初始化随机化也写成未测。 |
| R17 | L173、L287、L313，`tab:arms`、`fig:nl`、`sec:results-nl` | `prompt-line on / length- and token-matched` | 对表行 | 重要 | 明确 NL-B 第四个 `off` 的精确含义、是否为第四条件及对应读数；若只是 cell-off 参照，臂表改为 `cell-on minus cell-off under prompt-line on / matched irrelevant prompt / shuffled prompt`，与正文三个差值和图(c)逐一对齐；若确有第四条件，则补其点登记。目前设计列四项、正文只报三项。 |
| R18 | L279、L405，`sec:results-null`、`sec:results-round2` | `CELL-NULL: the mean logit $\js$ is 0.02193` | 对表行 | 重要 | L405 该句后加：`As in round one, the bound-count component is not evaluated; this is the logit-$\js$ face only, not a complete CELL-NULL verdict.` 以免第2轮结果被读成完整 criterion pass；与 L193、L452 对齐。 |
| R19 | L405、L419，`sec:results-round2`、`sec:deviations` | `full-chain float64 reference implementation` | 表述 | 重要 | 明确 `full-chain` 是否仅指独立 A7 reference、是否包含 final normalisation，以及主判 read-out 是否仍有 float32 边界；可改为 `an independent float64 reference implementation of the additive twin, whose final-normalisation precision is reported separately`，随后按事实补一句精度路径。避免与 deviation 5 的精度边界混淆。 |
| R20 | L204，`sec:design-round2` | `a pre-run power rule` | 论证 | 重要 | 在附录补 power rule 的公式、零假设下 $d$ 的分布假设、非中心参数/双侧区间构造、所用数值例程与容差；并列出从该规则到 $n=40$ 的机械伪代码。当前只给结论概率，读者无法复算样本量，数值本身不改。 |
| R21 | L454，Limitations item 14／`sec:limits` | `a magnitude argument, fixed before round two` | 结构 | 重要 | 将本项主体移到 `sec:design-round2` 的 run-history 段，并绑定可公开核验的冻结时间戳/哈希；Limitations 仅留一句 `The round-two adjudication was informed by a pre-frozen magnitude argument from round one.` 目前它主要是设计史与事后解释，不是局限，且过长削弱局限清单。 |
| R22 | L348–373，`sec:results-qmc2`、`sec:results-phantom` | `outside the formal ring` | 结构 | 重要 | 将两个不检验本文 criterion 的 ledger/phantom probe 移至独立附录，正文只留一段交叉指针；完整保留 J5 未达、两个候选解释均不采用和全部范围限制。主结果连续被两条旁线打断，削弱非可加性主问题。 |
| R23 | L71、L416，`sec:intro`、`sec:deviations` | `fixed $n$ and no interim looks` | 预注册偏离披露 | 重要 | 改为 `fixed $n$ and no interim reads of the per-seed readings files (the run-log summary lines remained visible; deviation 2)`；deviation 2 明说 summary lines 运行中可见且未隔离，`no interim looks` 过强。 |
| R24 | L125，`sec:structure` | `Relation to adapters.` | 结构 | 重要 | 增设简短 Related work，并用可外部核验的文献覆盖 parameter sharing/re-parameterisation、adapter 与结构编辑、语言模型行为评估和方差/等价检验；不补未经核验的引文。当前仅一条 adapter 对照，难以支撑标题级结构贡献的定位。 |
| R25 | L463，`sec:data` | `both runs` | 结构 | 重要 | 改为 `the first-round run, its per-repetition extension, the stopped second-round start, and the completed second-round run`；若 Appendix B 的 ledger/phantom 材料也属发布范围，逐项列入。`both runs` 不能覆盖当前附录登记的全部证据域。 |
| R26 | L298、L313，`tab:nl`、`sec:results-nl` | `median 1.078` | 数值一致性 | 重要 | 只登记为第三部分 N26/N27/N44 的“数值核对位”，回查对应轮次 per-probe/统计源及精度；本审改不给替换值、不改实测读数。 |
| R36 | L305–306，`tab:nl` | `Chinese 1.157` | 数值一致性 | 重要 | 只登记为第三部分 N31 的“数值核对位”，回查对应轮次子组/语言分组源及展示精度；本审改不给替换值、不改实测读数。 |
| R33 | L473，Conclusion／`sec:conclusion` | `departs observably from its own null` | 论证 | 重要 | 替换为 `its mean logit-$\js$ component exceeds the sham-paired null quantile by a small margin, while the bound-count component is not evaluated`；与 L193、L279、L452 的部分 verdict 边界一致，不把 JS 面写成完整 CELL-NULL。 |
| R34 | L407、L443、L473，`sec:results-round2`、`sec:limits`、`sec:conclusion` | `footprint recurs on all 40 trained states` | 预注册偏离披露 | 重要 | 在 `all 40`、`40 of 40`、逐重复 floor 范围等全称句末加精确锚：`(registered in the round-two per-repetition numerics and natural-language files listed in Appendix~\ref{app:artefacts})`；本次唯一 JSON 未含这些逐重复字段，全称声明需指向逐文件域，不能由 aggregate stats 复核。 |
| R37 | L433、L473，`sec:discussion`、`sec:conclusion` | `the death line fixed in advance` | 预注册偏离披露 | 重要 | 在第2轮总结句后补：`The completed round used the pre-registered stepped positive control after the first start stopped at its validity kill line; this validates detection of a strong synthetic injection only, not sensitivity at the training-perturbation scale.` 判死线本身确先冻结，但总结还应并列首次停止与后续 $\kappa$ 修订，避免读者把整条完成轮设计理解为毫无更改。 |
| R27 | L113、L185–196，`fig:arch`、`sec:design-criteria` | `J-CELL-1--3` | 表述 | 次要 | 在 criteria 开头补 `J1$'$ is the operational read-out used by the registered J-CELL-1 decision rule; J3$'$ is the division-of-labour read-out.` 并说明 J-CELL-2 的映射或不进入本文判定的理由；当前编号跳跃且两套名称未显式对齐。 |
| R28 | L57、L141，Abstract、`sec:design-D` | `95\% CI` | 表述 | 次要 | 摘要首次出现分别写 `confidence interval (CI)`、`Jensen--Shannon divergence ($\js$)`、`negative log-likelihood ($\mathrm{NLL}$)`；目前三者在摘要先用，正文仅后定义 JS。 |
| R29 | L105、L136、L194、L303，`fig:arch`、`sec:design-seeds`、`sec:design-criteria`、`tab:nl` | `GQA with 16 query / 8 KV heads` | 表述 | 次要 | 首次出现展开为 `grouped-query attention (GQA)`、`key/value (KV)`、`multilayer perceptron (MLP)`、`stochastic gradient descent (SGD)`、`TensorFloat-32 (TF32)`、`two one-sided tests (TOST)`；保证缩写自足。 |
| R30 | L71、L165、L238、L351，`sec:intro`、`tab:arms`、`tab:self`、`sec:results-qmc2` | `$R=1999$` | 表述 | 次要 | 将 permutation 次数统一记为 `$R_{\mathrm{perm}}=1999$`，并分别定义 A5 的 `$R=0$` 与 ledger 的 `$R$-utilisation`；同一字母跨三种含义易混，数值不动。 |
| R31 | L114、L216、L463，`fig:arch`、`sec:results`、`sec:data` | `Appendix B` | 对表行 | 次要 | 替换为 `Appendix~\ref{app:artefacts}`；避免附录增删后硬编码字母失配。 |
| R32 | L1–29、L135、L191、L477–495，源文件注释 | `[Review candidate 2026-12-22, queue-277]` | 表述 | 次要 | 投稿源包移除内部 queue、agent、中文核验流水注释，只保留可复现构建所需注释；arXiv 会公开源码，内部工作流不应混入交付底本。 |
| R35 | L509–L511，Registered artefacts／`app:artefacts` | `statistics file prefix` | 结构 | 次要 | 在附录末加来源映射句：`For round two, effect sizes and their intervals are read from the \texttt{d\_hat} and \texttt{d\_ci95} fields of the \texttt{J\_CELL\_1} block; the similarly named adjudication-readout key equals the paired $t$ statistic and is not used as an effect-size source.` 防止按键名误取，不改任何文件或实测值。 |

词面核查：底本与第一作初稿均未检出 `memory`，相关概念使用 `habit`；未检出 SOTA 自称。时态以首轮过去时、设计冻结前状态和第2轮完成态分层，按 R11–R16 补足轮次后主结论可保持一致。

# 三、数值核对位（逐条：位置｜稿内值｜JSON 路径与值｜是否一致；至少抽核 12 个数值，含 J-CELL-1 第 2 轮 d、CI、p、verdict、n、S 档）

基准：`work/stats_fire300_r2_copy.json`。合理四舍五入记为一致；本 JSON 未覆盖的稿内读数只标“待核”，不据此判错，也不改值。JSON 的 `NL_A` 块未显式标轮次，故 NL 项只作字段—文本核对，不借此把首轮表格重标为第2轮。

核对汇总：33 项一致或直接派生一致，4 项含不一致（N26、N27、N31、N44），9 项因本 JSON 无对应字段而待核（N34–N42）。不一致只列“数值核对位”，不给替换读数。

| ID | 位置 | 稿内值 | JSON 路径与值 | 是否一致 |
|---|---|---|---|---|
| N01 | L387、L397，S=30 | `d=-47.8553` | `J_CELL_1.S30.d_hat = -47.855338204422594` | 一致（舍入） |
| N02 | L387、L397，S=30 | `t(39)=-302.664` | `J1_prime.t_paired = -302.6637338472959` | 一致（舍入） |
| N03 | L387、L397，S=30 | `p=2.34e-67` | `J1_prime.p_two_sided = 2.335673510804035e-67` | 一致（舍入） |
| N04 | L387，S=30 | `n=40` | `J_CELL_1.S30.n = 40` | 一致 |
| N05 | L387、L397，S=30 | `mean=-2.547e-9` | `J1_prime.mean = -2.5468375525048575e-09` | 一致（舍入） |
| N06 | L387，S=30 | `sd=5.322e-11` | `J1_prime.sd = 5.321950796012741e-11` | 一致（舍入） |
| N07 | L387，S=30 | mean CI `[-2.564e-9,-2.530e-9]` | `J1_prime.ci95 = [-2.563857976877403e-09,-2.529817128132312e-09]` | 一致（舍入） |
| N08 | L387、L393，S=30 | d CI `[-58.4242,-37.2647]` | `J_CELL_1.S30.d_ci95 = [-58.42424503122307,-37.264672213261115]` | 一致（舍入） |
| N09 | L390、L397，S=30/S=100 | `tau_num=5.046e-5` | `J1_prime.tau_num = 5.0464771961150856e-05` | 一致（舍入） |
| N10 | L390，S=30 | true/sham/pseudo=`5.879e-10 / 3.135e-9 / -2.738e-6` | `J_CELL_1.S30.raw_means = 5.878778519306056e-10 / 3.1347154044354635e-09 / -2.738266554154087e-06` | 一致（舍入） |
| N11 | L388、L397，S=100 | `d=-48.0344` | `J_CELL_1.S100.d_hat = -48.034396288590095` | 一致（舍入） |
| N12 | L388，S=100 | `t(39)=-303.796` | `J1_prime.S100.t_paired = -303.79619660616675` | 一致（舍入） |
| N13 | L388、L397，S=100 | `p=2.02e-67` | `J1_prime.S100.p_two_sided = 2.0192141056436714e-67` | 一致（舍入） |
| N14 | L388，S=100 | `n=40` | `J_CELL_1.S100.n = 40` | 一致 |
| N15 | L388，S=100 | mean/sd=`-7.032e-9 / 1.464e-10` | `J1_prime.S100.mean / sd = -7.031959110129072e-09 / 1.4639424357248384e-10` | 一致（舍入） |
| N16 | L388，S=100 | mean CI `[-7.079e-9,-6.985e-9]` | `J1_prime.S100.ci95 = [-7.078778260602397e-09,-6.985139959655747e-09]` | 一致（舍入） |
| N17 | L388，S=100 | d CI `[-58.6428,-37.4041]` | `J_CELL_1.S100.d_ci95 = [-58.64281615626282,-37.40413961750237]` | 一致（舍入） |
| N18 | L390，S=100 | true/sham/pseudo=`-3.228e-9 / 3.804e-9 / -2.738e-6` | `J_CELL_1.S100.raw_means = -3.22793953629365e-09 / 3.804019573835421e-09 / -2.738266554154087e-06` | 一致（舍入） |
| N19 | L399，J-CELL-1 | max upper=`-37.2647`；verdict=`dead` | `J_CELL_1.max_ci_upper = -37.264672213261115`；`verdict = "dead"` | 一致（舍入；判定一致） |
| N20 | L399，单 S=30 读法 | verdict=`dead` | `J_CELL_1.registration_single_tier_S30.verdict_S30_only = "dead"` | 一致 |
| N21 | L397，own-probe 登记 | d/t/p=`-0.1298 / -0.8211 / 0.4166` | `J1_prime_per_seed_probe.d_eff / t_paired / p_two_sided = -0.12982097002649604 / -0.8210599066723545 / 0.4166029869025424` | 一致（舍入） |
| N22 | L397，own-probe 登记 | CI=`[-3.61e-9,1.52e-9]`；n=40 | `J1_prime_per_seed_probe.ci95 = [-3.607998244625668e-09,1.5245648620781967e-09]`；`n=40` | 一致（舍入） |
| N23 | L405，J3' | p=`0.348 / 0.3755 / 1 / 1` | `J3_prime.p_perm_D_median / p_perm_D_max / p_perm_H_median / p_perm_H_max = 0.348 / 0.3755 / 1.0 / 1.0` | 一致 |
| N24 | L405，J3' | H=`0.5623`；collapse/single-on 均无 | `J3_prime.H_true_mean = 0.5623351446188083`；两项 count 均 `0` | 一致（舍入） |
| N25 | L405，CELL-NULL | JS/q95/exceed=`0.02193 / 0.02185 / 40` | `CELL_NULL.logit_js_true_mean / null_sham_q95 / js_exceeds_q95_seeds = 0.021929605756388266 / 0.021849870847598322 / 40` | 一致（舍入） |
| N26 | L298、L313，NL-A | mean=`+1.050`；95% CI=`[0.927,1.173]` | `NL_A.mean_dnll = 1.0504664015949474`；`ci95_dnll = [0.9271974123951573,1.1737353907947374]` | mean/lower 一致（舍入）；**upper=`1.173` 不一致：数值核对位，仅列不改**；轮次/精度来源待核 |
| N27 | L298，NL-A | median=`1.078` | `NL_A.median_dnll = 1.079141137072268` | **不一致：数值核对位，仅列不改**；轮次/精度来源待核 |
| N28 | L298，NL-A | max absolute=`2.083` | `NL_A.max_abs_dnll = 2.083463879201476` | 一致（舍入） |
| N29 | L300、L313、L407，greedy change | rate=`0.98 (49/50)`；corrected upper=`0.9995 / 0.999494` | `NL_A.change_rate_on_vs_off = 0.98`；`change_rate_ci95_upper_cp95_rev278 = 0.9994937720168847` | 一致（两种精度均正确舍入；49/50 由稿内计数） |
| N30 | L309、L313，旧键披露 | old upper=`0.987` | `NL_A.change_rate_ci95_upper = 0.9871955432988223` | 一致（舍入；旧键与修正键已区分） |
| N31 | L305–306，NL-A | cell-pos/neg/para/cross/heldout=`1.024 / 1.252 / 1.108 / 0.907 / 0.959`；en/zh=`0.943 / 1.157` | `NL_A.subgroup_mean_dnll = 1.0238768845 / 1.2528782817 / 1.1084834535 / 0.9075377026 / 0.9595556857`；`lang_mean_dnll = 0.9431984970 / 1.1577343062` | cell-pos/para/en 一致（舍入）；**cell-neg/cross/heldout/zh 不一致：数值核对位，仅列不改**；轮次/精度来源待核 |
| N32 | L313，NL-B | PL_ON/IRR/SHUF=`0.520 / 0.336 / 0.480` | `NL_A.NLB_mean_dnll_on_minus_off = 0.5204862545 / 0.3358728594 / 0.4802932938` | 一致（舍入） |
| N33 | L397、L433，派生倍数 | S30=`1.98e4`；S100=`7.18e3` | 由 `J1_prime.tau_num / abs(J1_prime.mean)` 及 S100 同式派生 | 一致（约数；L433/L441/L473 的泛写须按 R13 限定 S30） |
| N34 | L403，round-two A9 | `g(u)=31.53`、D_int=`9.695e-3` | 本 JSON 无 `g(u)` 或 `D_int` 字段 | 待核；不构成一致证明，定义矛盾见 R02 |
| N35 | L403、L450，round-two A9 | detected=`36/40`；rate=`0.90`；CP CI=`[0.763363,0.972075]` | 本 JSON 仅 `readout_for_adjudication.A9_detected = true`，无逐重复计数/区间 | 待核，不改 |
| N36 | L407，40-state NL | mean range=`1.043–1.057`；sham=`1.05–1.063`；lower bound >`0.9206` | 本 JSON 无这些范围字段 | 待核，不改 |
| N37 | L378，run facts | wall time=`1604.1 s`；distance=`0.003851`；20/20 files | 本 JSON 无 run-facts 字段 | 待核，不改 |
| N38 | L198，首次停止启动 | `D_int=1.19e-4`；gate `5.05e-4`；tau=`5.05e-5` | 本 JSON 为完成轮统计，无该启动字段 | 待核；不得与完成轮 `9.695e-3 / 5.046e-4 / 5.046e-5` 互推，数值均不改 |
| N39 | L204，设计/功效元数据 | power=`0.8798 at n=40`；seed range=`20261222 to 20300573`；noise scale=`0.01` | JSON 仅有 n/CI/verdict，无这些字段 | 待核，不改 |
| N40 | L405、L451，自检细分 | repeats=`40 of 40`；floor range=`1.60e-7`–`1.12e-4`；reference agreement ≤`8.3e-10`；distribution floor=`6.895e-5`；reference floor=`5.04648e-5` | `J1_prime.tau_num = 5.0464771961150856e-05`；无逐重复/参考实现字段 | 待核；reference floor 与 tau 舍入相符，其余仅指向逐文件域，不改 |
| N41 | L407，第二个 U-04 状态 | `1.052`；95% CI=`[0.9287,1.176]` | JSON 仅单组 `NL_A.mean_dnll / ci95_dnll` | 待核，不改 |
| N42 | L409、L420，smoke anchor | exit=`0`；`17.83 s`；CE=`6.999681 / 8.014628` | JSON 无 smoke 字段 | 待核，不改 |
| N43 | L403，round-two A9 门 | gate=`10\,\taunum=5.046e-4`；detected | `10 × J1_prime.tau_num = 5.0464771961150856e-04`；`readout_for_adjudication.A9_detected = true` | 一致（派生值与布尔字段） |
| N44 | L298，NL-A | 90% CI=`[0.947,1.153]` | `NL_A.ci90_dnll = [0.947625398154779,1.1533074050351158]` | upper 一致（舍入）；**lower=`0.947` 不一致：数值核对位，仅列不改**；轮次/精度来源待核 |
| N45 | L303、L313，NL-A verdict | `not passed`；base/cell-off outputs identical | `NL_A.tost_equiv_dnll = false`；`change_lt_5pct_cp95_rev278 = false`；`base_eq_celloff_outputs = true` | 一致 |
| N46 | L452，CELL-NULL | bound-count difference=`8`；该部分未评价 | `CELL_NULL.bound_delta = 8`；JSON 无 bound-count-vs-q95 verdict 字段 | 一致（数值与“不可评价”边界均一致） |

补充键名核对：JSON `readout_for_adjudication.J1_S100_d = -303.79619660616675` 实际等于 `t_paired`，不是效应量；稿件正确采用 `J_CELL_1.S100.d_hat = -48.034396...`。建议公开数据字典明确该误导键，不能把其值改写成稿内 $d$。第一轮的 $d=0.397/0.391$、A6/A7 和 NL 原始逐探针值不能用这份第2轮 JSON 反证，均须回各自轮次源文件复核。

# 四、第一作初稿数据面比对（现行稿 vs work/first_author_169_cell_alpha_formal_ring_report.tex：数据/数值/结论表述是否一致；不一致处逐条列位置与两稿原文；0 擅改，仅列）

以下“初”指 `work/first_author_169_cell_alpha_formal_ring_report.tex`，“现”指 `pre/cell_alpha_formal_ring_report.tex`。仅列差异与保留项，不替作者改数。

| 主题 | 第一作初稿位置与原文 | 现行稿位置与原文 | 比对结论 |
|---|---|---|---|
| 轮次与最终判定 | 初 L312：`One round of two.`；初 L331：`The honest status of the form is undecided after round one of two` | 现 L448：`Two rounds run; the form is dead under the rule, with a scope.`；现 L473：`Under the initialisation distribution of round two the non-additivity form is dead by its own rule` | 由新增第2轮证据合理更新；现稿限定初始化分布，未外推全一初始化。 |
| d 与 t 的定义 | 初 L31：`non-additivity gives $d=1.78$, $p=0.092$`；初 L227：`Condition (a) $d\ge0.8$: met (1.78).` | 现 L57：`effect size of $d=0.40$ under the pre-registered formula ($t(19)=1.78$, $p=0.092$)`；现 L265：`Condition (a), $d\ge0.8$: not met ($d=0.397$).` | 定义修正且新增 t 列；初稿把 t 当 d。两稿总体 verdict 均 `not supported`，现稿不是弱化阴性结果。 |
| 首轮两档统计 | 初 L221–222：`1.78 / 0.092`、`1.75 / 0.096` | 现 L259–260：`0.397 / 1.777 / 0.0916`、`0.391 / 1.749 / 0.0965` | mean、sd、CI 保留；d/t 拆分且 p 精度提高，结论方向不变。 |
| Greedy CP 上界 | 初 L262：`95\% upper bound 0.987`；初 L275：`the change-rate upper bound is 0.987` | 现 L300：`95\% upper bound 0.9995`；现 L313：`recomputation shows that value to be the upper bound at the 5\% level` | 现稿披露旧键并重算 95% CP 上界；等价判定均为未通过。 |
| CELL-NULL 完整性 | 初 L241：`the registered bound-count difference is 8` | 现 L279：`contain no field that evaluates the bound count against the null quantile`；现 L452：`The bound-count part of CELL-NULL is not evaluated.` | 现稿补齐不可评价部分，未把 JS 部分写成完整通过。 |
| Ledger 线性 | 初 L280：`the dissipated account $D$ rose linearly` | 现 L351：`with two horizons this is a difference between registered points, not an established linearity` | 现稿撤销两点即线性的过推，且把符号改为 `$D_{\mathrm{led}}$`。 |
| Ledger 同点重复 | 初 L280：`with no same-point repeat` | 现 L351：`A same-point repeat of both horizons was later run under a short pre-registered supplement` | 新增证据合理更新；现稿仍限定 two-host determinism、无 reduction-order perturbation。 |
| NL-B 解释强度 | 初 L145：`rules out ``extra context''` | 现 L173：`tests the ``extra context'' explanation` | 现稿从排除解释降为检验解释，与无区间点登记一致。 |
| NLL 与 greedy 计数 | 初 L299：`in the direction of higher NLL, on every probe but one` | 现 L431：`teacher-forced NLL rises on 48 of the 50 probes ... and 49 of 50 greedy outputs change` | 现稿明确两个不同计数，避免混用。 |
| 重复的含义 | 初 L108：`20 probe vectors measured on one and the same trained state` | 现 L378：`The $n=40$ of round two is therefore 40 training repetitions`；现 L442 并列两类方差 | 新增第2轮并未覆盖首轮事实；两类 n 不可合并。 |
| NL 第二训练状态 | 初 L307：`The same probe set on a second trained state was not run.` | 现 L443 仍保留同句，同时写 `Round two registers the same 50 probes on 40 further trained states` | 字面范围残留冲突；现稿表述为首轮 1 状态＋第2轮 40 状态，范围需标清，见 R14，此处不改。 |
| A9 检测范围 | 初 L297：`The positive control shows the statistic can detect an injected interaction of size $4\times10^{-4}$` | 现 L346：`clears ... in 4 of 20 repetitions`；现 L429：`at the seed-0 probe vector`、`3 of 19` | 现稿如实加入探针依赖，未保留泛化检测力表述。 |
| 第2轮 A9 修订 | 初稿无第2轮 | 现 L198：`the injection amplitude is raised to $\kappa^\ast=1$`；现 L403：`it does not show detection of the conduction of the training perturbation` | 新增偏离与意义改变均已披露；首次启动触发 kill line 亦保留。 |
| 偏离数量 | 初 L31：`the four deviations`，但初 L286–290 实列五项 | 现 L415–422 列八项，摘要不再写固定总数 | 初稿自身计数矛盾已消除；新增偏离均有专段。 |
| Median 残留 | 初 L260：`median 1.078` | 现 L298：`median 1.078` | 两稿相同；与本次 R2 JSON 的不一致仅列 N27，不据此擅改首轮值。 |
| Chinese 分组均值 | 初 L268：`Chinese 1.157` | 现 L306：`Chinese 1.157` | 两稿相同；与本次 R2 JSON 的不一致仅列 N31，不据此擅改首轮值。 |
| “executed”新冲突 | 初稿无第2轮执行段 | 现 L409：`Two items of deviation 6, executed.`；同段：`was not separately run` | 现稿内部表述冲突，非两稿实测值差异，见 R10。 |
| 随机初始化未测清单 | 初 L316：`training with randomised data order or initialisation` | 现 L458 保留同语，但现 L204 已有 step-buffer noise | 旧局限未随新设计完全收窄，见 R16；不据此否定第2轮训练重复。 |

未发现初稿独有的原始实测数值、样本量或实质性限制被无说明删除。初稿的五项偏离、NL-B/NL-C 点登记、ledger 读数、架构/tokenizer、数据可用性和未测清单均在现稿保留或扩展；现稿新增的跨机确定性也明确说不是 independent replication。

# 五、完善清单（「不应有遗憾」）分三类逐项具体化：a 投稿前稿内可改｜b 投稿后可补实验｜c 0.6B/4B 相关展望可预注册实验项（每项：假设／臂设计／判据与判死线／估时与卡型／预期产出／建议入稿位置）。c 类若无可信项，如实写明并说明理由；不得编造已有结果。

## a. 投稿前稿内可改

1. **先清阻断**：修 R01 的数学定界符；按 R02/R05 核清 probe 的实际坐标、mask、归一化和 runner 公式，并将定义与读数来源并列；若无法核清，保留注册值并显著标为定义未决，不得自行给修正值。
2. **把机械判定写机械**：按 R06 明写 condition (b) 两档字面满足；按 R07 恢复 fixed-probe 主判与 own-probe 登记面的层级；保留 J1' 不支持与 J-CELL-1=`dead`，不改判据。
3. **统一 floor 解释**：按 R08 将 $\taunum$ 称为 registered operational self-check floor，说明 A7 可能含确定性代数/JS 非可加成分、A6 未扰动 reduction order；不要借此改阈值或重算 verdict。
4. **给大负 d 加近旁解释**：按 R09 说明极小 paired sd 的标准化效应、固定探针与唯一训练随机性来源；禁止把大 $|d|$ 写成大绝对效应。
5. **逐轮限定摘要—讨论—结论**：按 R11–R16 标 round one/round two、S=30/S=100、训练状态数和未测初始化类型；首轮 undecided、第2轮特定初始化分布 dead 都保留。
6. **完成偏离闭环**：按 R10 统一 `registered face` 与 `executed`；按 R23 将 `no interim looks` 收窄到实际文件读取；结论附近保留 stepped A9 只证明 strong synthetic injection 的限制。
7. **对齐设计—图—表—正文**：按 R17/R18/R33 核 NL-B 条件数与 CELL-NULL 的部分 verdict（含结论 L473）；按 R27 对齐 J1'/J-CELL-1/J3' 名称；按 R31 用 `\ref`；按 R34 给 `all 40` 类全称结论加逐文件证据锚，按 R35 给附录补 round-two 字段映射。
8. **公开证据包**：冻结并发布 preregistration、amendments、unified register、runner、环境锁、完整读数、统计脚本、figure 脚本、manifest 与命令；给出非中心 $t$ CI 和 power rule 的可复算说明。当前可复现性只能评为 **partially reproducible**，因为稿内有哈希/环境叙述但公开 artifact 尚缺。
9. **压缩主线**：将 ledger/phantom 两旁线移附录，保留全部阴性读数；Related work 只补经外部元数据核验的文献。当前 8 个 `\bibitem` 的引用键均可在稿内找到，本次未做外部撤稿/元数据核验，不称“已外部验证”。
10. **清洁交付**：补作者信息，展开首用缩写，统一 $R$ 符号与负数数学格式，清除源码内部 queue/核验流水注释；生成一份从公开包可执行的 checksum/statistics 对照表。

## b. 投稿后可补实验

1. **A9/probe 定义审计实验**：公开实际 probe tensor 的 shape、坐标 mask、范数、$g(u)$ 逐值和 runner 公式，在未看新 criterion 读数前冻结；先解决 R02，再谈检测力。
2. **数值稳健性实验**：真正执行 reduction-order、thread-count、CUDA/CPU 与独立实现的扰动矩阵，分别报告浮点重复误差、A7 代数残差和 read-out 差异，不再把同配置 bit-identical 当扰动稳健性。
3. **训练×探针交叉实验**：以新预注册同时跨 training repetitions 与多个 probe vectors，分解训练方差、探针方差和交互；这是新设计，不冒充同形第三轮。
4. **训练随机性扩展**：分别随机化 data order、carrier initialisation、step-buffer initialisation，保持其他条件固定，判断现有 `dead` 的初始化边界是否稳定；任何新结果只按新预注册解释。
5. **任务与归因实验**：增加预注册任务表现、输出质量/流畅度和 cell-vs-sham 的配对差，结合 NL-C ablate-and-restore；没有分离 sham 前仍不得归因 bundle binding。
6. **独立复现**：由不同执行者在不同软件栈/硬件从公开包重跑，公开完整日志与差异；确定性同码跨机不能替代独立 replication。
7. **规模验证顺序**：先 0.6B 有效性门，再 4B；35B 仅在执行环境负载验证后排期，不把 4B continuation mechanics 当泛化证据。

## c. 0.6B/4B 相关展望可预注册实验项

以下全部 **未运行、无结果**，仅为新问题的预注册设计，不重开或改写已完成第2轮的 `dead`。估时是规划估算，不是实测；正式样本量与预算应在不看 criterion 读数的 smoke/power 阶段冻结。

### C1｜0.6B：统计量与阳性控制的有效性门（最高优先级）

- **假设**：在明确且可复算的 probe 坐标/mask/归一化下，预先固定的原尺度合成注入能够跨探针被区分于 additive/zero controls，且 $\taunum$ 各成分可被分别解释。
- **臂设计**：同一批冻结状态上的 A5/A6/A7/A8/A9；预先冻结 probe 集与坐标 mask；A9 使用完整 $\kappa$ ladder 并保留原 $\kappa^\ast=0.1$，不得见失败后临时升幅；A6 加 reduction-order/thread-count 扰动；A7 加独立全链参考实现。
- **判据与判死线**：主判为逐 probe 的 injection gate、additive false-detection、A6 扰动差和 A7 实现差；检测率的 95% CP 下界预注册为必须 >0.80，additive false-detection 的 95% 上界预注册为 <0.05。任一有效性门未过即写 `statistic validity not established`，后续 J1 不得判死，只能未决；定义与 runner 不一致即停止解释。
- **估时与卡型**：约 4–8 GPU 时，1×RTX 4090 24GB；正式估算由不读 criterion 的吞吐 smoke 锁定。
- **预期产出**：probe/g 定义审计表、逐 probe floor 与检测表、A6/A7 误差分解、可供后续实验使用的 validity certificate；不预设会通过。
- **建议入稿位置**：`sec:design-D`、`tab:arms`、Limitations items 7/10/11 之后的 Outlook。

### C2｜0.6B：训练重复×多探针×初始化的交叉新形式

- **假设**：现有 fixed-probe/noisy-step-buffer 下的判定可能依赖训练种子、探针或初始化；交叉设计可区分这些来源，不预设稳健或翻案。
- **臂设计**：40 training repetitions × 8 个预先冻结 probes；all-ones 与 noisy-step-buffer 两个初始化臂分开报告，不合并；A1/A4/A8 加 A7/A9 有效性门，S=30 与 S=100 均测。
- **判据与判死线**：逐初始化、逐 probe 按 J1' 四条件，8 个 probe 的检验用 Holm 控制；只有当 C1 有效性门通过、某初始化臂的所有 probes 在两档均不支持且其 $d$ 的 95% 上界均 <0.5 时，才可对 **该初始化×该 probe 集** 写 `dead`；否则 `underpowered, undecided` 或 `not supported, probe-dependent`，不得外推。
- **估时与卡型**：约 12–24 GPU 时，1×RTX 4090 24GB；以第2轮稿载 1604.1 s 为规模估算参照而非新实测。
- **预期产出**：初始化分层 verdict、seed/probe/交互方差分解、逐 probe 四条件表；阴性也完整发布。
- **建议入稿位置**：Discussion `Outlook, not evidence` (i)，Limitations items 2/8/14。

### C3｜0.6B：任务表现与 binding-specific 归因

- **假设**：cell-on 相对 equal-capacity sham 是否具有可辨识的任务效应，以及 NL-C 能否定位并恢复该效应，均未决；不得预设有益或有害。
- **臂设计**：base、cell-off、cell-on、sham、A4、NL-C ablate/swap/clamp-rescue；40 个冻结 training seeds；任务、held-out 数据、质量指标、解码参数与人工/自动评价协议在看结果前冻结。
- **判据与判死线**：主量为 cell-on 与 sham 的配对任务差及 95% CI，实践阈值 $\delta_{\mathrm{practical}}$ 必须先定；binding-specific advantage 仅在 CI 下界 >$\delta$ 且预注册 rescue 恢复判据通过时支持。若所有预注册任务的 CI 上界 <$\delta$ 且有效性门通过，可写 **该任务集上的 binding-specific advantage dead**； sham 不能分离或 rescue 失败则只写 attribution not established，不判整个结构死。
- **估时与卡型**：约 24–48 GPU 时，1×RTX 4090 24GB，视冻结任务长度在预注册预算中调整；另预留输出质量评审时间。
- **预期产出**：任务效应表、输出质量表、cell-vs-sham 配对区间、NL-C 定位/恢复表；无任务提升也如实报告。
- **建议入稿位置**：Limitations items 3/4/6 与 `Not measured` 的 task/identity 段之后。

### C4｜4B：单模型规模的独立确认，而非泛化证明

- **假设**：同一 CELL-$\alpha$ 判据在一个明确锁定的 4B carrier 上是否得到相同方向的结果尚未知；既有 continuation-mechanics 读数不进入本假设证据。
- **臂设计**：确切 4B 权重与 hash、mount site、行集合、rank、数据和学习率先冻结；A0/A1/A2/A4/A7/A8/A9 与 J3 所需臂；40 training repetitions，S=30/S=100，固定主 probe＋预注册多 probe 登记；C1 同型有效性门先行。
- **判据与判死线**：按 4B 自身预注册重复 J1'/J3'；仅在该模型有效性门通过、两档均不支持且 $d$ 的预注册 95% 上界 <0.5 时写 **该 4B 配置 dead**，否则未决；任何结果均不得外推其他 4B、35B 或不同初始化。
- **估时与卡型**：约 24–48 GPU 时，1×A100/H100 80GB；先用不读 criterion 的显存/吞吐 smoke 决定是否需要分批，正式 run 不中途改 n。
- **预期产出**：4B 配置专用读数域、机械 verdict、A9 有效性与 NL 表，以及与 0.6B 的并列但非合并分析；35B 仍只列展望。
- **建议入稿位置**：Discussion `Outlook, not evidence` (ii) 和 Limitations `Scale and duration`。

# 六、arXiv 分类建议（primary 与 cross-list 候选＋一句理由）

- **Primary: cs.LG**——核心是受控结构修改、训练重复、配对统计与预注册机械判定的机器学习实验，而非宣称已验证的方法优势。
- **Cross-list: cs.CL**——对象与主要行为读数来自 Qwen3-0.6B 的 NLL、greedy outputs 和自然语言 probes。
- **Cross-list 候选: stat.ME**—— paired effect size、置换 null、Holm、等价检验、Clopper–Pearson 与非中心 $t$ 区间构成显著方法面，但不应取代 cs.LG 主类。
- **可选 cross-list: cs.AI**——仅当 ledger/identity/executor 旁线仍占正文显著篇幅时考虑；若按 R22 移附录，cs.CL＋stat.ME 已更贴合。

REVIEW_DONE
