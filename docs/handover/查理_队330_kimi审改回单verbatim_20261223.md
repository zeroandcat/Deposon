# 一、cs.AI 对位核

判断基准：primary=`cs.AI` 已钉定。现稿的阴性结论、判死范围与无任务表现声明是清楚的；主要缺口是 AI 问题定位、方法谱系和叙述主线，而非需要改写任何实测读数。

| ID | 位置（tex 行号＋节名/label） | 原文片段（逐字，≤60字符） | 对位问题类型 | 严重度 | 建议（可直接替换文本／明确改法＋理由） |
|---|---|---|---|---|---|
| A01 | L52–53，Title；L46 `pdftitle` | `Candidate Cell Carriers on a 0.6B Language Model` | 题面／分类一致性 | 重要 | 题名可整句替换为 `\title{\bfseries A Pre-Registered Test of a Candidate Habit-Cell Modification in a 0.6B Language Model}`，并同步 `pdftitle={A Pre-Registered Test of a Candidate Habit-Cell Modification in a 0.6B Language Model}`。以 AI 对象、候选结构与预注册检验入题，避免 `Cell Carriers` 在首次出现时像未定义的生物隐喻；不暗示性能收益。 |
| A02 | L72，Introduction／`sec:intro` | `a hypothesis about identity in reasoning systems` | 引言定位／与 cs.AI 读者预期的落差 | 重要 | 将本段末两句替换为 `The present experiments operationalise only non-additivity, division of labour, and output footprints. They do not operationalise identity, test the true-double-binding hypothesis, or establish a durable habit carrier.` 当前哲学动机先于可操作问题，须直接告知 cs.AI 读者本文实际检验什么；这只是收窄主张。 |
| A03 | L74–81，贡献条 | `What this paper contributes.` | 贡献条 | 重要 | 在 enumerate 前插入 `The contribution is a registered falsification procedure and the resulting negative and observability readings for one candidate mount, not an improvement in language-model capability.` 五条现有事实可保留；先给研究产出类型，避免把流程完备度读成方法优越性。 |
| A04 | L130，The candidate structure | `Relation to adapters.` | Related Work 位置与覆盖 | 重要 | 现状不足以让 cs.AI 读者定位本文：仅一段、仅 Houlsby adapter 对照。将段题改为 `\paragraph{Relation to parameter-efficient adaptation and model editing.}`，段末加 `Unlike parameter-efficient adaptation or model-editing methods evaluated by downstream task change, this study asks whether a fixed bundle binding satisfies pre-registered mechanism criteria; no comparative task advantage is claimed.` 另设简短 Related Work，覆盖 parameter sharing/re-parameterisation、adapters、model editing、行为与方差评估；新条一律标「待核引文」，须核题名、作者、年份、DOI/arXiv 与相关原文后才入 bibliography（承 review294 R24 的 cs.AI 对位落实）。 |
| A05 | L76、L211–216，`sec:design-prereg` | `The pre-registration (181 lines) was frozen` | pre-registration 方法论呈现位 | 重要 | 在 L214 首句后插入 `Here, pre-registration denotes a locally frozen, hash-pinned design enforced by the runner before readings existed; it is not presented as an independently timestamped public registration.` 当前哈希与运行史足以描述内部前瞻约束，但不能让读者默认存在公开时间戳；与 F3 的发布待核状态一致。 |
| A06 | L186–204，`sec:design-criteria` | `Criteria fixed before the run` | 形式语言／PAC 式理论定位 | 重要 | 在 itemize 前插入 `These criteria are operational decision rules for this experiment, not PAC-style learning guarantees, theorems about trainability, or bounds over a model class.` 现有 $D$、阈值和置换零假设是可证伪的实验判据，而非 PAC 理论；此句防止形式记号被读成超出数据的理论保证。 |
| A07 | L353–378，`sec:results-qmc2`、`sec:results-phantom` | `A ledger-face registration on a separate probe` | 叙述顺序 | 重要 | 将两条不检验本文 criterion 的旁线移入独立附录，正文各留一段交叉指针；完整保留 J5 未达、两个候选解释均未匹配及范围限制。当前它们插在第2轮主结果之前，中断 cs.AI 读者沿「结构—判据—阴性判定—行为足迹」的定位链（与 review294 R22 同位）。 |
| A08 | L83–100，Inherited design／`sec:canon` | `constructive-mapping words` | 术语可读性／叙述顺序 | 重要 | 节题改为 `\section{Inherited design vocabulary and operational roles}`，开头加 `This vocabulary specifies implementation roles and bookkeeping constraints; it introduces no measured physical or cognitive quantity.` 并将本节压缩为正文半页以内的定义表或移附录。现稿虽已有类似限定，但位置在多个专门术语之后，首次阅读成本过高。 |
| A09 | L70、L102–128，`sec:structure` | `The object is a \emph{candidate} structure` | 术语可读性 | 次要 | 在 L70 首句后加 `Operationally, a cell here denotes one shared carrier buffer plus its binding to a fixed set of existing weight rows; it is not a biological or cognitive claim.` 先给计算对象再讲 inherited canon，cs.AI 读者无需等至 L123 才知道最小结构定义。 |
| A10 | L61–63，Abstract | `We report a pre-registered test` | 摘要 | 次要 | 摘要现状足以定位：候选结构、两轮不支持、限定初始化分布的判死、输出足迹和无任务表现声明均已入摘要；不新增 AI 能力或身份结论。为严格保持实测数值，本轮建议 `摘要维持`，详见第七节。 |
| A11 | L380、L404–406，`sec:results-round2` | `the form is dead under the registered rule` | 与 cs.AI 读者预期的落差 | 次要 | 小标题改为 `\subsection{Second round: the pre-registered death rule is met}`；正文结论保留 `dead`，并始终紧邻 `for this statistic, mount, model, step counts, fixed probe, and round-two initialisation distribution`。这是措辞精确定位，不弱化或扩大阴性判定。 |
| A12 | L68、L76–80，`sec:intro` | `This paper answers with two registered rounds` | 叙述顺序／贡献条 | 次要 | 在 L68 段末加 `Round one varies probe vectors on one trained state; round two uses 40 training repetitions at one fixed probe.` 首轮与第2轮的 estimand 不同，是 cs.AI 读者理解结果的首要设计信息，宜在贡献条之前出现；不改任何数值。 |
| A13 | L440，Discussion／Outlook | `Carriers of the 4B and 35B class` | 分类一致性／局限 | 次要 | 维持 `Outlook, not evidence` 及现有未测边界；不要把 4B continuation mechanics 或未来新机环境验证写成泛化证据。cs.AI 对位应靠当前可检验问题，而非靠未测规模叙事。 |
| A14 | L46、L52–56，标题页 | `pdfauthor={Qihao Yuan}` | 分类一致性／元数据 | 次要 | `pdfauthor` 已与采认名一致，无需改人名；仅在采用 A01 时同步 `pdftitle`。arXiv 投稿界面仍须手动设 primary=`cs.AI`，LaTeX 内不伪造分类字段。 |

# 二、作者信息继承后的一致性核

## (a) 第 54–55 行完整替换

```latex
\author{Qihao Yuan\\[3pt]
{\small School of Chemistry and Life Resources, Renmin University of China}\\[3pt]
{\small Corresponding author: Qihao Yuan}}
```

只使用 F2 采认值；不含邮箱、邮箱占位符、ORCID 或 ORCID 占位符。第 56 行日期不属于本次身份继承项，不改。

## (b) 联动一致性核

| ID | 位置（tex 行号＋节名/label） | 原文片段（逐字，≤60字符） | 问题类型 | 严重度 | 建议（可直接替换文本／明确改法＋理由） |
|---|---|---|---|---|---|
| B01 | L54–55，标题页 | `[Affiliation, e-mail and corresponding-author details` | 作者信息 | 阻断 | 用 (a) 的三行完整替换；通讯作者为同一单作者 Qihao Yuan。删除方括号占位，不在脚注、页眉或致谢另添邮箱／ORCID。 |
| B02 | L46，`hyperref` | `pdfauthor={Qihao Yuan}` | 元数据 | 次要 | 与采认姓名一致，保持原样；不得加入 `pdfemail`、未获 ORCID 或猜测的作者标识。若改题，仅同步 A01 的 `pdftitle`。 |
| B03 | L469，Data and code availability／`sec:data` | `this paper therefore gives no repository address` | 公开仓一致性／F3 核位 | 重要 | 已采认项目仓地址与“无仓址”需对表；可将首两句替换为 `The project repository is located at \url{https://github.com/zeroandcat/Deposon}. The release of the modification module, the runner, the pre-registration, the per-probe readings, the statistics files and the environment record is planned but not yet done; no claim is made that these artefact classes are currently available in that repository.` 仅给已知仓址，不把未核实发布改写为已发布。 |
| B04 | L469 与 L513–518，`sec:data`／`app:artefacts` | `all registered readings and statistics files named` | 发布范围一致性／F3 核位 | 重要 | 附录还列 stopped second-round start、ledger/phantom 等域，L469 括号未尽列。发布前逐类核对仓内实际文件、版本、许可与 manifest；在核实前不得写 `released`、`available at` 或编造仓内路径。未来发布清单至少逐项回答 first round、extension、stopped start、completed round two、ledger/phantom 是否包含。 |
| B05 | L469 段末，`sec:data` | `available from the author on request` | 通讯作者联动 | 次要 | 单作者语境下可保留；若需显式对位，只替换为 `available from the corresponding author on request`，不添加邮箱行。实际上传联系方式由作者方在 arXiv 界面自填。 |
| B06 | L471–474，Use of AI／`sec:ai` | `authorship and responsibility stay with the author` | AI 使用披露／责任归属 | 重要 | 将首句替换为 `AI systems contributed to this work in the following roles, and authorship and responsibility remain with Qihao Yuan as sole and corresponding author.` 其余写作、实验、审阅、编码与 orchestration 披露保留；不得把 AI 列为作者或据此新增共同作者。 |
| B07 | 全稿（未见 Acknowledgements 或 `\thanks`） | `authorship and responsibility stay with the author` | 致谢／作者信息 | 次要 | 当前无独立致谢块，无需为署名继承新增；若作者后续加入，只能写已核实资助、计算资源或致谢对象，不得借此处补邮箱、ORCID 或未采认机构。 |
| B08 | arXiv 上传元数据（稿外操作） | `Qihao Yuan` | 提交元数据 | 重要 | 上传界面作者与通讯作者均按 Qihao Yuan 填，机构与 (a) 一致；邮箱由作者方自填，ORCID 未获则留空。此条不要求在 TeX 中增加任何字段。 |

## (c) 元数据结论

`pdfauthor` 已联动且正确；`pdftitle` 仅在采用 A01 时联动。当前未见其他作者元数据命令。仓址、版本号、许可和具体文件清单均属 F3 核位：本工作区不能证明已发布，本轮不作已发布断言。

# 三、通用审改意见（仅列 review294 未覆盖的新问题）

| ID | 位置（tex 行号＋节名/label） | 原文片段（逐字，≤60字符） | 问题类型 | 严重度 | 建议（可直接替换文本／明确改法＋理由） |
|---|---|---|---|---|---|
| C01 | L464，Not measured／`sec:limits` | `U-02 to U-12 and U-14 to U-17` | 预注册偏离披露 | 重要 | 该集合把 U-08 写成 `Registered but not read`，但 L203、L318 已明确读取并执行 U-08。将相关两项替换为 `\emph{Registered but not read:} the supplementary entries U-02 to U-07 and U-09 to U-12, and U-14 to U-17. \emph{Read in the runs reported here:} U-01, U-04 (its two pinned states), U-08 and U-13.` 只修正登记状态对表，不改判据或读数。 |
| C02 | L367–369，`sec:results-phantom` | `Of 28 such probes` | 论证／表述 | 重要 | 明确 28 是不同 probe 条件数还是 probe×run 观察数，并将三次 miss 逐条映射到 prompt line、step、run；保留 `25`、`28`、`three` 及现有答文，不推测重分组。建议加 `We report unique probe conditions and run-level answers separately; the three misses are enumerated by prompt line, step, and run in the probe table.` 同时补该表。当前“两次运行”和“两步三次 miss”并置，计数单位不够可复核。 |
| C03 | L408、L464，`sec:results-round2`／`sec:limits` | `the A5, A6, A7 and A9 readings` | 数值一致性／表述 | 次要 | Not measured 清单把 A9 全归为无区间点登记，但 L408 已给检测率 CP 区间。将该短语替换为 `the A5, A6 and A7 readings and the per-repetition A9 $D$ readings; the round-two A9 detection-rate interval is reported separately in Section~\ref{sec:results-round2}`。区分配对 $D$ 点值与检测率区间，数值均不动。 |
| C04 | L474，Use of AI／`sec:ai` | `a commercial language model` | 表述 | 次要 | 将 `\emph{Review:} a commercial language model` 改为 `\emph{Review:} commercial language models`，并将 `served as an external adversarial reviewer` 改为 `served as external adversarial reviewers`，与括号内两个模型来源保持数的一致；不新增模型、版本或用途。 |

除上述各项及第一节的 cs.AI 对位项外，本轮未发现 review294 未覆盖的新时态、符号首定义或结论外推问题；上一轮已列的缩写、$R$ 复用和轮次限定问题不在此重复。

# 四、入稿候选 3 位核（work/inject_candidates303.md）

三项可执行候选为 P-06、P-09、P-10；表中 P-08 明确为受阻、不可入稿，不计入这三项。以下“并入”均指以补充登记身份入稿，不替作者改判据、不重述未测结果。

## 候选 1｜P-06：并入（限第2轮读出链登记）

插入位置：L459，Limitations item 14 末尾。读数路径：`work/P-06_rho登记.json` → `seed0_block`、`per_seed_distribution`、`scope_note_verbatim`、`run_state`；交叉回读 `work/numerics_tau_fire300_r2_copy.json` → `A7`、`tau`。轮次归属：第2轮读数的 CPU 补登记；不是第1轮读数，不进入 J1$'$ 或判死判定。

```latex
\paragraph{Supplemental read-out-floor registration, outside adjudication.}
A CPU re-read of the round-two readings gives
$\rho_{\mathrm{seed0}}=0.9999999999981185$ for the ratio of the full-chain float64/longdouble reference floor to the registered criterion floor, and
$\rho_{q95}=1.000000000001517$ for the corresponding 95\% quantile ratio over the 40 repetitions.
Both ratios lie on the $\rho\geq0.1$ side of the registered P-06 rule, which therefore takes its ``no benefit for revising condition (c)'' branch.
The enclosing run is marked aborted; the decomposition had already been written and is used here only as a registration.
Only the read-out chain uses float64/longdouble: training remains float32, and neither $\taunum$ nor any verdict is changed.
```

理由：如实登记 $\rho\approx1$，且不把它写成 float64 训练、判据修订或新的机制证据；`aborted` 状态同步披露。

## 候选 2｜P-09：并入（首轮 NL 补充区间；局限 6 维持）

插入位置：L318 段后；并同步 L318 的“无区间”句与 L464 的 Not measured 清单。读数路径：`work/P-09_NL区间分离读出.json` → `a_NL-B_three_conditions`、`b_cell_on_vs_sham_on`、`c_NL-C_interventions`、`death_line_base_eq_cell_off`。轮次归属：第1轮、同一 trained state 的 50 probes 之 CPU 重读；不是第2轮 40 states 结果，不改写原统计文件。

```latex
\paragraph{Supplemental paired intervals from a CPU re-read.}
For the same 50 round-one probes, the NL-B on-minus-off $\dnll$ means and 95\% paired intervals are
$0.5205$ $[0.4921,0.5488]$ (prompt line on),
$0.3357$ $[0.3125,0.3590]$ (irrelevant prompt), and
$0.4804$ $[0.4499,0.5109]$ (shuffled prompt), in nat.
The paired cell-on-minus-sham-on difference is $-0.006188$ nat, with 95\% CI $[-0.006992,-0.005384]$ and 90\% CI $[-0.006859,-0.005517]$.
The 90\% interval lies within the pre-registered $\pm0.01$ nat bound, so the P-09 TOST branch registers non-separation from sham; the attribution limitation remains unchanged.
For NL-C minus cell-on, the mean differences and 95\% paired intervals, in nat, are
$0.2812$ $[0.2402,0.3222]$ (ablate1),
$0.0063$ $[-0.0130,0.0256]$ (ablate2),
$0.3115$ $[0.2305,0.3926]$ (swap), and
$4.3050\times10^{-6}$ $[3.6508\times10^{-6},4.9592\times10^{-6}]$ (clamp).
These supplemental intervals do not establish task performance or bundle-specific attribution.
```

L318 原句只改为 `NL-B and NL-C are point readings in the original registered statistics; supplemental paired intervals from the CPU re-read are reported below.` L464 的 `NL-B and NL-C effects` 后加 `(in the original statistics file; supplemental paired intervals are reported in Section~\ref{sec:results-nl})`。原稿所有点值保持原样。

理由：P-09 的 TOST 字面成立，不能把“95\% CI 不含零”写成 sham 可分，也不能把等价 bound 内写成 binding 归因成立。四项字段为两次 per-bundle ablation、swap、clamp；候选备忘中的“三干预”不作为字段计数。

## 候选 3｜P-10：并入（独立 CPU ledger 阶梯登记）

插入位置：L356 段末，`sec:results-qmc2`。读数路径：`work/P-10_视界阶梯登记.json` → `ladder`、`repeat_per_point`、`floor_3_256`、`points[*].metrics`、`points[*].vs_h12_baseline`、`in_register_digest_anchors`。轮次归属：独立 CPU ledger 登记，不属于语言模型第1轮或第2轮，不进入任何 J criterion。

```latex
\paragraph{Supplemental horizon ladder on CPU.}
A separate registration covers $h\in\{12,24,30,42,48\}$, with two same-configuration runs per point.
All five points return \textsc{self-consistent}, and each same-point repeat is equal for the full registered reading.
The reflected share $r=0.9411764705882353$ and $\mathrm{util}_R=0.8951048951048951$ are constant across the ladder; relative to $h=12$, both changes are zero, so the $3/256$ gate is not triggered.
Across these five points, $\mathrm{util}_A$ rises from $0.9459007352941177$ to $0.9478860294117647$, phantom-pain share from $0.0011077210097751521$ to $0.0031998448560069813$, selectivity falls from $0.9988922789902248$ to $0.996800155143993$, and read count rises from $267$ to $303$.
These are monotone changes over five registered points, with no confidence-type field; they establish neither asymptotic monotonicity nor linearity.
The $h=12,24,48$ digests match their existing register anchors; $h=30,42$ are new points.
```

理由：完整保留门控量不变、非门控量有限点单调漂移和锚点范围；不沿用“五点全新”的错误范围，也不外推线性。

## 数值核对位

口径：稿内值为展示舍入，JSON 值逐字回读；合理舍入记一致。前 20 项均属第2轮，不把第2轮 JSON 用作第1轮 NL 表的纠错依据。

| ID | 位置 | 稿内值 | JSON 路径与值 | 是否一致 |
|---|---|---|---|---|
| N01 | L392，S=30 | `d=-47.8553` | `stats_fire300_r2_copy.json:J_CELL_1.S30.d_hat = -47.855338204422594` | 一致（舍入） |
| N02 | L392 | `t(39)=-302.664` | `stats...:J1_prime.t_paired = -302.6637338472959` | 一致（舍入） |
| N03 | L392 | mean=`-2.547e-9` | `stats...:J1_prime.mean = -2.5468375525048575e-09` | 一致（舍入） |
| N04 | L392 | sd=`5.322e-11` | `stats...:J1_prime.sd = 5.321950796012741e-11` | 一致（舍入） |
| N05 | L392 | `p=2.34e-67` | `stats...:J1_prime.p_two_sided = 2.335673510804035e-67` | 一致（舍入） |
| N06 | L392 | mean CI=`[-2.564e-9,-2.530e-9]` | `stats...:J1_prime.ci95 = [-2.563857976877403e-09,-2.529817128132312e-09]` | 一致（舍入） |
| N07 | L392 | d CI=`[-58.4242,-37.2647]` | `stats...:J_CELL_1.S30.d_ci95 = [-58.42424503122307,-37.264672213261115]` | 一致（舍入） |
| N08 | L392 | `n=40` | `stats...:J_CELL_1.S30.n = 40` | 一致 |
| N09 | L393，S=100 | `d=-48.0344` | `stats...:J_CELL_1.S100.d_hat = -48.034396288590095` | 一致（舍入） |
| N10 | L393 | `t(39)=-303.796` | `stats...:J1_prime.S100.t_paired = -303.79619660616675` | 一致（舍入） |
| N11 | L393 | mean=`-7.032e-9` | `stats...:J1_prime.S100.mean = -7.031959110129072e-09` | 一致（舍入） |
| N12 | L393 | sd=`1.464e-10` | `stats...:J1_prime.S100.sd = 1.4639424357248384e-10` | 一致（舍入） |
| N13 | L393 | `p=2.02e-67` | `stats...:J1_prime.S100.p_two_sided = 2.0192141056436714e-67` | 一致（舍入） |
| N14 | L393 | mean CI=`[-7.079e-9,-6.985e-9]` | `stats...:J1_prime.S100.ci95 = [-7.078778260602397e-09,-6.985139959655747e-09]` | 一致（舍入） |
| N15 | L393 | d CI=`[-58.6428,-37.4041]` | `stats...:J_CELL_1.S100.d_ci95 = [-58.64281615626282,-37.40413961750237]` | 一致（舍入） |
| N16 | L395、L402 | `tau_num=5.046e-5` | `stats...:J1_prime.tau_num = 5.0464771961150856e-05` | 一致（舍入） |
| N17 | L395，S=30 raw means | true/sham/pseudo=`5.879e-10/3.135e-9/-2.738e-6` | `stats...:J1_prime.raw_means = 5.878778519306056e-10/3.1347154044354635e-09/-2.738266554154087e-06` | 一致（舍入） |
| N18 | L404 | max upper=`-37.2647`；`dead` | `stats...:J_CELL_1.max_ci_upper = -37.264672213261115`；`verdict="dead"` | 一致（舍入及判定） |
| N19 | L408 | `D_int=9.695e-3` | `numerics_tau_fire300_r2_copy.json:A9.D_int = 0.009695173711762407` | 一致（舍入） |
| N20 | L408 | `D_add=4.299e-10` | `numerics...:A9.D_add = 4.299250602759403e-10` | 一致（舍入） |
| N21 | L408 | `g(u)=31.53` | `numerics...:A9.g_u = 31.534111593518883` | 一致（舍入；定义冲突保留） |
| N22 | L410 | JS/q95/40=`0.02193/0.02185/40` | `stats...:CELL_NULL.logit_js_true_mean/null_sham_q95/js_exceeds_q95_seeds = 0.021929605756388266/0.021849870847598322/40` | 一致（舍入） |
| N23 | L410 | J3 p=`0.348/0.3755/1/1` | `stats...:J3_prime.p_perm_D_median/p_perm_D_max/p_perm_H_median/p_perm_H_max = 0.348/0.3755/1.0/1.0` | 一致 |
| N24 | L402，own-probe | d/t/p=`-0.1298/-0.8211/0.4166` | `stats...:J1_prime_per_seed_probe.d_eff/t_paired/p_two_sided = -0.12982097002649604/-0.8210599066723545/0.4166029869025424` | 一致（舍入；仅登记面） |

# 五、后续设计与实验指示清单

以下均为后续指示，不是已有结果；任何新形式独立预注册，不重开或改写已完成第2轮的 `dead`。估时与卡型如写均为「估」，正式 n 与预算须在不读 criterion 的 smoke/power 阶段冻结。

[D-01]（性质：设计）｜0.6B 先冻结 probe 坐标、mask、归一化、$g(u)$ 公式与 A9 完整 $\kappa$ ladder 并保留原 $\kappa^\ast=0.1$，A5/A6/A7/A8/A9 同态复测，逐 probe 注入检测率 95\% CP 下界须 >0.80 且 additive 假检出率 95\% 上界须 <0.05，任一未达即写 `statistic validity not established` 并停止 J1 判读，产出 validity certificate 与逐 probe 表｜`sec:design-D`、`tab:arms`｜重复位：重复于 review294 §五 的 b1／c1
[D-02]（性质：实验）｜0.6B 在冻结状态上执行 reduction-order、thread-count、CUDA/CPU 与独立实现扰动矩阵，分别报告浮点重复误差、A7 代数残差和 read-out 差；A7 实现相对差 >$10^{-6}$ 或 A6 扰动使 additive/zero control 越过预注册检测门即触发 validity kill，不得把 $\taunum$ 称纯数值噪声或继续判死，产出误差分解表｜`tab:self`、Limitations items 7/11｜重复位：重复于 review294 §五 的 b2／c1
[D-03]（性质：实验）｜0.6B 采用 40 training repetitions×8 个冻结 probes×all-ones/noisy-step-buffer 两初始化臂，A1/A4/A8 加 A7/A9 门，S=30 与 S=100 全测，逐初始化逐 probe 执行 J1$'$ 并对 8 probes 用 Holm；仅有效性门通过、两档均不支持且各 $d$ 的 95\% 上界 <0.5 才对该初始化×probe 集写 `dead`，否则写未决或 probe-dependent，产出方差分解和逐 probe 四条件表｜`sec:design-round2`、Discussion Outlook (i)｜重复位：重复于 review294 §五 的 b3／b4／c2
[D-04]（性质：实验）｜0.6B 以 base、cell-off、cell-on、sham、A4 及 NL-C ablate/swap/clamp-rescue 跑 40 个冻结 training seeds，S=30/S=100 均测，任务、held-out 数据、质量指标、解码参数与 $\delta_{\mathrm{practical}}$ 先冻结；binding-specific advantage 仅在 cell-on−sham 配对任务差 95\% CI 下界 >$\delta$ 且 rescue 判据通过时支持，若全部任务 CI 上界 <$\delta$ 且门通过才对该任务集判死，sham 不可分或 rescue 失败只写 attribution not established，产出任务、质量、分离和恢复表｜Limitations items 3/4/6｜重复位：重复于 review294 §五 的 b5／c3
[D-05]（性质：实验）｜由不同执行者在不同软件栈/硬件从公开包重跑 0.6B 的 S=30/S=100 全流程，预注册允许差异清单与统计容差，任一 pin 不合、verdict 不合或读数差超过由不读新 criterion 的 smoke 所冻结容差即 fail-loud 并停止复现声明，产出完整日志、环境锁和差异报告，不把同码确定性跨机当 independent replication｜`sec:results-perseed`、`app:artefacts`｜重复位：重复于 review294 §五 的 b6
[D-06]（性质：分析）｜为第2轮 power rule 补公开可复算附录，列零假设下 $d$ 的分布假设、非中心参数、双侧区间构造、数值例程、容差与从规则到 n=40 的伪代码；若复算不能重现 0.8798 则只标数值核对位并呈主控，不改 n 或 verdict，产出 power notebook 与机器可读参数表｜`sec:design-round2`｜重复位：无
[D-07]（性质：分析）｜将 P-09 的 cell-on−sham-on 配对差、TOST bound 与 NL-C 四干预区间纳入后续 0.6B 归因设计，预注册「90\% CI 全落 ±0.01 nat＝该 bound 下 sham 不可分」与「95\% CI 全落 bound 外＝可分候选」两分支，任何显著但不等价结果不得直接升级为 binding 归因，产出逐 probe 配对表和归因状态机｜`sec:results-nl`、Limitation 6｜重复位：无
[D-08]（性质：设计）｜为 ledger/phantom 旁线另立与主 criterion 隔离的预注册，phantom 实验采用至少 20 条冻结 traces×2 seeds×2 gate configurations×2 prompt lines，每 trace 500 operations、每 50 steps 做 narrow/broad probes、每题至多 16 new tokens，每条件两同配置重复，J5/J7 先作机械门，J8/J9 仅报告；J7 未触发不得解释 phantom，J5 未达如实报告，任何因果措辞须由 gate×context 因子分离支持，产出分层计数表而非速率泛化｜`sec:results-qmc2`、`sec:results-phantom`｜重复位：无
[D-09]（性质：实验）｜4B 先锁定确切权重/hash、mount site、行集合、rank、数据、学习率与 40 training repetitions，S=30/S=100，A0/A1/A2/A4/A7/A8/A9 加 J3 所需臂，固定主 probe 加预注册多 probe 登记，且先通过 D-01 同型有效性门；仅两档均不支持且 $d$ 的预注册 95\% 上界 <0.5 才写该 4B 配置 `dead`，否则未决，产出独立 4B 读数域、机械 verdict 和 NL 表，不与 0.6B 合并｜Discussion Outlook (ii)、Limitations Scale and duration｜重复位：重复于 review294 §五 的 b7／c4
[D-10]（性质：实验）｜4B 在 criterion run 前以 S=1/3/10 三档执行不读 criterion 的显存/吞吐 smoke，冻结是否分批及最终 n 后按 D-09 的 S=30/S=100 一次跑完；资源规划仅作估：24–48 GPU 时、1×A100/H100 80GB（估），若 smoke 门未达则受阻存档而非降 n 或改阈值，产出环境验证记录和预算锁定件｜Discussion Outlook (ii)｜重复位：重复于 review294 §五 的 c4
[D-11]（性质：设计）｜0.6B 与 4B 的后续报告均预注册任务表现、输出质量、初始化、probe 与规模的并列但不合并分析，任何 35B 或新机内容只列展望，须待对应执行环境负载验证后另行预注册，预期产出为分层结果表与未测清单，不预设跨规模结论｜`sec:discussion`、`sec:limits`｜重复位：重复于 review294 §五 的 b7

# 六、arXiv 分类建议

**Primary = cs.AI（已钉定，勿改）。** 本稿以候选 AI 结构的可证伪判据、机制阴性判定与行为足迹为核心，按 A02–A06 收窄定位后与 cs.AI 读者预期可对位。

| 类别 | 建议 | 一句理由／与现草案取舍 |
|---|---|---|
| cs.CL | cross-list 首选 | 实验载体为 Qwen3-0.6B，行为读数含 NLL、greedy outputs 与中英文 probes；保留现草案。 |
| stat.ME | cross-list 次选，可选 | 配对效应量、置换 null、Holm、TOST、CP 与非中心 $t$ 是重要方法面，但统计是判读工具而非新统计方法贡献；若只选一个 cross-list，优先 cs.CL。 |

现草案 `cs.CL；stat.ME` 无需因 primary 钉为 cs.AI 而删除；不建议改回 review294 的 cs.LG primary，也不新增其他类别。

# 七、摘要

**摘要维持。** 现摘要已如实呈现两项机制判据不支持、第2轮特定初始化分布下的判死、输出足迹、无任务表现测量及范围限制；本轮不建议改写，故不提供 abstract 替换环境，也未改动其中任何数值。

REVIEW_DONE
