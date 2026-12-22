# 鲍勃_队258_r2运行器修订与CPU干跑_20261222（队258·K1·第 361 例）

> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7·显式席名署名·预注册/判死线体例席）｜窗＝队258 A.28 第 2 轮运行器修订落码＋CPU 干跑＋R-PS3 成因核＋直证核 CPU 段（第 361 例·纯案头窗·0 需卡 0 机面 0 卡时 0 定时）｜接令 2026-12-22T10:12:13+08:00｜窗域＝`agents/6af676c5ba1be9017e5fe8c7/win_r2runner258_20261222/`（MANIFEST.sha256）｜产出包＝`experiments/PR_CELL_r2_runner_鲍勃_20261222/`（MANIFEST.sha256）｜K1 先落盘→K2 后群讯（硬序）→Deliverable＝K1 发群｜落码与成因核＝席侧行使·判据值面以修订件为准·定谳归主控〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。

## 一行结论
**窗完成（success·案头件态呈主控验收）**＝①第 2 轮运行器独立新件 `run_pr_cell_r2_258.py`（`b01c1a48fcb2f41c`/955·底本 n20 运行器 `419cfd61e7d1fe9d` 原件 0 改）＝修订件 R2-1…R2-10＋§五.5 逐条落码（逐处标 `[队258 …]`·对位表见 §四）；②CPU tiny 干跑 rc=0 全链冒烟＝20/20 出口件齐（§五·非读数·仅结构直证）；③**R-PS3 成因核**＝候选主因定位为 numpy 孪生 joint 项因子 fp32 舍入（原码 `un=u.numpy()`·机制复现 19/20＞1e-6 与第 1 轮同形）＋tiny 尺度下 JS 形式 fp64 绝对噪声底（尺度注）→ 运行器 numpy 孪生已修 fp64＋新增 longdouble 参考实现与复测记录＋**点火前复测脚本 `rps3_precheck_258.py`**（G3·机面定门）；④训练方差注入直证核 CPU 段三件全达（40/40 digest 互异·相对距离 min 3.85e-3＞1e-6·同 seed 重生成逐位一致）＋tiny 训练态 digest 3/3 互异；⑤估时复核＝草案 ≈27 min 维持（CPU 干跑无 GPU 标定力·差异如实列 §八）；⑥dsh 供裁 0 呼（无疑义位需供裁）。**需主控择断位 3 处见 §九**（R-PS3 门清否归机面复测／运行内复测是否设 fail-loud／τ_num 分解两读）。

## 二｜令源与刷新再认（窗始磁盘实读·指纹〔实算〕）
- **令源 verbatim**＝PI 2026-12-22 08:21:34 输入帧「17068已有卡重启，41995已无卡重启，卡时可遇不可求，论文线需要的应做尽做，继续在辅助下完善与预注测」＋队255 K1 §五 残项①＋主控验收定谳（回执 `b7da989a82c14d63`/19：判死封闭采「两档 CI 上界取 max」／τ_num fp64 径不采登记／探针面板 K=8 不采登记）→本窗按定谳落码。
- 两本窗始（10:15:41）＝GOAL.md v3.602 `8fbab8344218451b`/96＋README.md v7.595 `91eea90664436cae`/135（mtime 10:11:39）＝**两本 0 触**（窗末同指纹·见 §十）。
- 先核件（指纹全合·0 不符）＝修订件 `d41ddd50df20c812`/183 ✓｜执行书草案 `55f712feb6b97f73`/49 ✓｜队255 K1 `61864f5d4b0b19a4`/73 ✓｜回执 `b7da989a82c14d63`/19 ✓｜底本 runner `419cfd61e7d1fe9d` ✓｜power255.py `64a4fa65f4591ed2` ✓｜第 1 轮读数域 `readings_D.csv` `4950215dd97e3faa`／`stats.json` `fe727919a818ac9c`／`numerics_tau_per_seed.json` `0ca6c78a4e6b13d7`／`numerics_tau.json` `de638b4f09875b87`／域 MANIFEST `9beddb801de18786` ✓（0 改）｜v2 `a22dd1fedb521630`／n20 修订件 `5f09c50c5cb77cda` ✓（0 改）。
- 盘面＝overlay 30G／余 16G／46%；运行身份 uid z（0 root 件落位·§九⑩）。

## 三｜目的对位核（任务书【一】①–⑥）
| # | 目的 | 行使与产出 | 达否 |
|---|---|---|---|
| ① | 运行器修订落码 | 变体生成器 `make_variant258.py`（锚点精确匹配 count==1 否则 fail-loud·33 处编辑·标签台账 `edits258_tags.json`）→ `experiments/PR_CELL_r2_runner_鲍勃_20261222/run_pr_cell_r2_258.py`（`b01c1a48fcb2f41c`/955）＋`run_pr_cell_r2_258_vs_n20.diff`（280 行）＋包 README＋MANIFEST（38 件）。原 runner／修订件／第 1 轮读数域 0 改 | 达 |
| ② | CPU 干跑 | tiny profile（3 seed·S=3/S_EXT=5·R=19·50 探针·CPU）全链 rc=0·20/20 出口件齐·结构核见 §五·干跑件入包 `dryrun_非读数/` 并标「非读数·仅结构直证」 | 达 |
| ③ | R-PS3 成因核 | 第 1 轮读数回捞（0 改原件）→成因定位件 `rps3_cause_result.json`（现象→候选成因逐条→分解→尺度注·§六）；点火前复测脚本 `rps3_precheck_258.py`（机面 G3 定门）；第 2 轮值面 0 预写 | 达（CPU 段·门清否归机面） |
| ④ | 直证核 CPU 段 | `noise_gen_check_258.py` 三件全达（§七）＋tiny 训练态 digest 三件（运行器内 `seed_training_variance.json`） | 达 |
| ⑤ | 估时复核 | 草案 ≈27 min 维持·CPU 干跑 wall 21.1 s 仅结构直证·差异如实列（§八·0 改草案） | 达 |
| ⑥ | dsh 供裁 | 0 呼（落码/成因核无疑义位；需主控择断 3 位走验收位〔A.45〕） | 达（0 呼如实注） |

## 四｜落码逐条对位表（修订件条文→落码位→干跑直证；行号＝`run_pr_cell_r2_258.py`）
| 条 | 钉定（修订件） | 落码 | 干跑直证 |
|---|---|---|---|
| R2-1 | 步缓冲初值 `s_init=1+σ·g`·σ=1e-2·g 取 `Generator(cpu).manual_seed(seed)` fp64·两臂同一预生成张量·carrier 0 触·确定性块（不支持的确定性算子＝fail-loud） | L435–445 `step_noise(seed)` 缓存按 seed 一次生成 `randn(2,4,float64)`·L441 `inject_step_noise` 仅 step（A0 无 step 不适用）·L480 调用·L305 确定性块生产径 strict 失败即 fail-loud（干跑档降级登记）·RNG 消耗清单入 run_summary | det_mode=strict；`noise_object_shared_A1_A8`=true；A1_ce 逐 seed 互异而 A0_ce 逐 seed 同值（噪声仅入 step 臂） |
| R2-2 | SEEDS2 n=40＝`20261222+k·1009` | L57 | 干跑取前 3（profile `n_seeds=3`）；生产缺省核 `n_seeds=40`（L496）；40 seed 首/末 20261222／20300573（§七） |
| R2-3 | 固定探针 u0＝`uvec(SEEDS2[0])`；A4 δ 取 `Generator(SEEDS2[0]+11)`；逐 seed 探针登记面 | L484 `U0`·L534 主判据 `u=U0`·L537–541 A4 固定 δ＋登记面 δ_ps·L549–550 `D_true_per_seed_probe/D_sham_per_seed_probe` | `J1_prime_per_seed_probe` 块出数·`verdict_consistent_with_main` 字段在位 |
| R2-4 | S=30 主档＋S=100 延展（A1/A8）；A4@S=100＝登记面；冒烟锚 S=3＝MVP-V1 包布局登记项 | 原 S/S_EXT 0 改·`J1x.four_conditions_met` 以登记面 A4 值评 (d)·L701–727 `run_smoke_anchor` 子进程（`PRCELL_MVP_V1_DIR`·生产缺位 fail-loud）→`smoke_anchor_s3.json` | `J1_S100` 四条件出数；冒烟锚干跑＝结构占位（applicable=false·§九⑥） |
| R2-5 | J-CELL-1 机械核：非中心 t 反演 CI·两档上界取 max＜0.5·三态·未收敛/sd=0 fail-loud | L887–902 `d_ci_nct`／`j_cell_block`／`J_CELL_1`（含近似式登记·单档登记读法） | `J_CELL_1.verdict=underdetermined`（非读数）·`d_ci95=[-1.66,0.77]`·残差门 1e-6 在码 |
| R2-6 | τ_num 口径 0 改；`tau_num_decomposition.json`＋`tau_num_fp64`（0 入判据）；R-PS3 复测记录 | L706–712 分解件·L639–650 `D_a7_ref`（longdouble 参考）·L657–660 seed0 块 rel_diff 三值·L686–687 逐 seed·L699 `r_ps3_retest` 块 | 分解件出数；`pass_le_1e-6=false`（tiny 尺度·§六） |
| R2-7 | 出口件增列：`J_CELL_1`／`seed_training_variance.json`／`tau_num_decomposition.json`／`J1_prime_per_seed_probe`／`smoke_anchor_s3.json`；原 17 项形制不变 | L182–183 EXIT_FILES 17→20 | 20/20 齐（`exit_files_check.json` missing=[]） |
| R2-8 | 主机内存峰 ≤ cgroup `memory.max`×90%（跑前读入 run_summary） | L115–149 `read_mem_limit`（v2→v1→MemTotal 退路·生产均不可读 fail-loud）／`mem_gate`（memory.peak／VmHWM）入 `budget_check` | limit 4 GiB（cgroup v1）·peak 0.42 GiB·登记在 run_summary |
| R2-9 | 余量门 ≥6,000 s 方点火；降项序跑前钉；wall 90 min／盘 2 GB 0 改 | L60 `MIN_REMAIN_S_PROD=6000`·L61–62 降项序常量入 run_summary·`HERE` 另立 `fire258_r2_20261222` | 干跑 profile 降 60 s；生产缺省 6,000 |
| R2-10 | `paired()` 新键 `d_eff`／`t_paired`·旧键保留；`criterion_source` 指修订件名＋sha16；机械判定以新键为准 | L847–848·L862–866 `four_cond` 以 `d_eff` 判 (a)·L75–85 判据源钉定（生产径换件即 fail-loud） | `J1_prime` 同含 `d_eff=-0.491`／`t_paired=d_paired=-0.850`；`criterion_source`＝修订件名·`d41ddd50df20c812` |
| §五.5 | (i) 训练张量 fp64 digest 种数＝n；(ii) 相对 L2 距离 min＞1e-6；(iii) 同 seed 重训 digest 逐位一致；任一不达 fail-loud 停 | L446–453 `train_tensor_digest`（step 8 值＋carrier 逐成员行 8 行）·L556–585 直证核块（不达即 fail）·L598／L692 A6 同 seed 重复核硬门 | tiny：A1_S30／A1_S100 digest 3/3 互异·pairwise_min 0.0156·A6 digest 3/3 相等·`all_pass=true` |

## 五｜CPU 干跑（非读数·仅结构直证·0 入 experiments 读数面 0 入论文）
- 配置＝`dryrun/profile_r2_258.json`（`724b1d1959f2c4f3`）：tiny 底座 `52aaa00875a129d8`·桩分词器·CPU·3 seed·S=3／S_EXT=5·R=19·50 探针·判据源＝修订件副本（`d41ddd50df20c812`·cp -p 保全 mtime 硬序）。
- **rc=0 直证**＝外层 wall 21.1 s（进程内 `budget_log.wall_s`=15.1 s·status done·pin t1 conserved=true）；`RUN_DONE` 行含 `J_CELL_1_verdict`；台账 start→exit done。
- 结构核＝出口件 20/20｜`stats.json` 含 `J1_prime{d_eff,t_paired,d_paired}`／`S100.four_conditions_met`／`J_CELL_1{d_hat,d_ci95,d_ci95_approx,t,n,supported_S30,supported_S100,verdict}`／`J1_prime_per_seed_probe`｜`seed_training_variance.json` all_pass｜`tau_num_decomposition.json` 三节｜`smoke_anchor_s3.json` 占位｜`readings_D.csv` 5 臂×3 seed＋登记面键在 per_seed｜run_summary `r2_design` 块（判据源钉定／σ／RNG 清单／确定性块／资源闸／降项序／实际项序）。
- 分段 wall（秒·粗）＝启动＋fp64 缓存 8｜主环 3 seed 3｜A5–A9 逐 seed ≤1｜NL 5（nll→greedy）｜其余 <1。
- 守卫复核＝同目录重跑 → `出口件 0 覆盖守卫` fail-loud rc=1（`overwrite_guard_test.log`）；**观察**＝该守卫触发于 atexit 注册之前→台账留悬 start（原 runner 形制·0 改·§九⑨）。
- 防误用＝包内 `dryrun_非读数/` 命名＋README 声明；所有干跑值（d、CI、verdict）**均为 tiny 档结构占位·非第 2 轮读数**。

## 六｜R-PS3 成因核（点火硬前置·修订件 R2-6）
1. **现象（第 1 轮在档·0 改·`numerics_tau_per_seed.json`）**＝A7 torch fp64 vs numpy fp64 逐 seed 相对差 min 3.56e-08（seed 20263237）／median 1.37e-05／max 1.55e-04（seed 20268282）·19/20＞1e-6；|D_torch| 范围 4.54e-07–1.44e-04。
2. **候选成因逐条**：
   - ①**因子精度（定位为主因）**＝原 numpy 孪生 `un = u0.numpy()` 为 float32→joint 项 `(1+EPS*un)` 在 float32 舍入（1 附近 ulp 1.19e-7→因子绝对误差≤6e-8→u 相对误差≤6e-6→D 按 ε²·φ(u) 同阶放大）；单成员项 `(1+EPS*eye*un[i])` 经 float64 数组运算为 fp64→joint 与 single 项精度不一致。**机制复现**（proxy Wt/x＋第 1 轮 20 个真实 u 向量·`rps3_cause_result.json` b 节）＝相对差 min 6.6e-07／median 2.03e-05／max 2.52e-04·19/20＞1e-6＝与第 1 轮同形同量级（非第 1 轮值复算·真模型状态本地不在位 0 下载）。
   - ②**算法选择（JS 形式）**＝`log(p/m)` 在 p≈m 时比值舍入→每项绝对误差≈p·eps（~1e-17）·与 D 尺度无关→D 极小时相对差放大。tiny 态分解（c 节·在档训练态 a55 latest）：torch vs longdouble 参考 5.18e-06；numpy fp64 vs 参考 1.41e-06；稳定 log1p 形式 9.40e-07；fp32 因子原 bug 形 7.27e-06。**尺度注**（d 节）：|D| 2.95e-11→2.94e-15 时相对差 5.2e-06→1.2e-02（∝1/|D|）。
   - ③**归约顺序**＝fsum 精确归约与 BLAS gemv 结果逐位同（V6=V2）→本尺度 0 贡献；④**TF32**＝不适用（D 读出全程 fp64·训练 fp32 且 TF32 关）。
3. **第 2 轮可判读法（落码）**＝numpy 孪生改取 `u.double().numpy()`（互核件实现修正·判据 0 改）；新增 `D_a7_ref` longdouble 参考实现（0 复用 torch 读出代码）；seed0 原块与逐 seed 登记 `rel_diff_torch_vs_ref`／`rel_diff_torch_vs_numpy`；`r_ps3_retest` 块记 `pass_le_1e-6`（登记·0 入判据）。
4. **复测记录（CPU tiny·确定性配置 strict）**＝`pass_le_1e-6=false`：seed0 块 torch vs 参考 2.44e-06·逐 seed max 5.18e-06（torch vs numpy 8.31e-06）——**成因＝tiny 态 |D|≈1e-11 由②的绝对噪声底主导（非代码缺陷）**；按第 1 轮 |D|≥4.5e-07 外推该底≈1e-10 以下（未机证）。
5. **门判定与去向**＝「相对差 ≤1e-6 方清门」须在真模型量级复测→**`rps3_precheck_258.py`（机面点火前·G3）**：底座态×u0 三实现互核·≤1e-6 → rc=0·否则 rc=2（0 点火）；CPU tiny 核该脚本通路＝rc=2 路径 exercised（`precheck_tiny_result.json`·|D|=1.52e-11·torch vs 参考 5.95e-06·fp32 原形 4.93e-05）。**CPU 段结论＝成因定位达·门未在 CPU 清（不可清·尺度所限）·清门归队256 机面复测**（§九①②）。

## 七｜训练方差注入直证核·CPU 段
- **噪声发生器三件**（`noise_gen_check_258.py`→`noise_gen_check_result.json`）：(i) 40 seed `s_init` fp64 digest 互异 40/40；(ii) 逐对相对 L2 距离 min 3.851e-03／max 2.822e-02＞1e-6；(iii) 同 seed 重生成 digest 逐位一致 40/40；附核＝A1/A8 同 seed 取同一张量对象（id 相等）·初值域 [0.9624, 1.0341]（语义偏移≤4%·≤1% 量级注见修订件 R2-1「σ 取值如实注」）。
- **tiny 训练态三件**（运行器 `seed_training_variance.json`·§五.5 口径）：A1_S30／A1_S100／A8_S30 终态 digest 3/3 互异；`pairwise_min_distance`=0.01562（＞1e-6）；A6 同 seed 重训 digest 3/3 相等（硬门在码）；`all_pass=true`。
- 同卡双跑段（§五.5 iii 后半）＝归队256 机面（A6 块硬门自动行使）。

## 八｜估时复核（草案 0 改）
- 草案 ≈27 min（区间 20–40）＝第 1 轮 wall 808.7 s（n=20）线性外推 ×2。第 2 轮相对第 1 轮新增开销＝逐 seed 探针登记面（2×D_model/seed）＋digest＋longdouble 参考（逐 seed 1 次）＋噪声生成＝毫秒级/seed（CPU tiny 实测量级·估＜1 min 总）；冒烟锚子进程≈14 s（队254 实测）＋模型重载；J_CELL_1 反演毫秒级。**结论＝草案 ≈27 min 维持·0 改**。
- CPU 干跑 wall 21.1 s 与草案无可比性（tiny 模型·3 步·0 GPU）＝仅结构直证；差异如实列：①冒烟锚子进程径未在 CPU 计时；②新增登记面开销为估（未机证）；③余量门 6,000 s 对 27 min 估时余量充足。

## 九｜偏离与疑问清单（呈主控〔A.45〕·0 席侧改判据）
1. **R-PS3 门**＝CPU 段复测未达 ≤1e-6（尺度主导·§六.4）；清门归队256 机面 `rps3_precheck_258.py`（建议增列为队256 G3 工具件）；真模型量级下预期达（外推·未机证）。
2. **运行内 `r_ps3_retest` 是否设 fail-loud**＝现＝登记面（R-PS3 在 n20 修订件＝登记·修订件 R2-6 的硬门位＝点火前）；两读＝甲 维持登记（点火前 precheck 已定门）／乙 运行内＞1e-6 亦 fail-loud。
3. **τ_num 分解两读**＝修订件 R2-6「二者较大者＝τ_num」之分布读法（逐 seed q95）与「取法 0 改＝seed0 原块」并存；本包判据 τ_num 取 seed0 原块（0 改），分布读法入 `tau_num_decomposition.json` 登记面。
4. **(a) 判定键**＝第 1 轮 runner `four_conditions_met` 以 `d_paired`（实为配对 t）≥0.8 判 (a)（队225 检出位①在册）；第 2 轮按 R2-10 以 `d_eff`（原文式 mean/sd）为准＝更严；第 1 轮在档读数 0 改·论文引用分轮陈述。
5. **`tau_num_fp64` 范围**＝读出全链 fp64/longdouble·训练 dtype 仍 fp32（fp64 训练重算未实现：4090 fp64 吞吐≈1/64·2×30 步估＞40 min 超预算）；如需训练侧 fp64＝另立修订（0 本窗钉）。
6. **冒烟锚子进程径**＝CPU 段未冒烟（MVP-V1 底座指纹门＝真模型 `f47f71177f32bcd1`·tiny 不可过）→队256 机面首跑核；生产须配 `PRCELL_MVP_V1_DIR`（缺位 fail-loud）。
7. **A4 登记形制**＝R2-3 字面「δ 同取 `Generator(SEEDS2[0]+11)`」→`D_pseudo` 全 seed 同值（readings_D.csv A4_pseudo 逐 seed 行同值·登记面注）；第 1 轮径保留于 `D_pseudo_per_seed_probe`。
8. **确定性 strict**＝生产径不支持即 fail-loud（R2-1 字面·第 1 轮 GPU 实测 strict 达）；干跑档允许降级登记（本次未触发）。
9. **覆盖守卫观察**＝守卫触发留悬 start 台账（原 runner 形制·0 改）→同目录合法重跑须 `PRCELL_RESTART_AUTH`；生产径换新 HERE 即免。
10. **席侧自错与属主**＝生成器锚点/字面量多次试错＋首版 §五.5 块次序错与参考实现返回错（干跑即暴露·均当轮修·0 外溢·终版 1 次 rc=0）；Write 工具落 root 属主 1 件（生成器初版）经私区 cp/mv 中转成 z 属主（队255 教训兑付·包内 root 件 0）。
11. **dsh 供裁**＝0 呼（拿不准位 1–3 走主控验收位·非技术疑难）。

## 十｜指纹台账（〔实算〕sha256 前 16 位／行数·窗末 10:4x）
| 件 | 指纹 |
|---|---|
| GOAL.md v3.602／README.md v7.595（窗始＝窗末·0 触） | `8fbab8344218451b`/96／`91eea90664436cae`/135 |
| 修订件／执行书草案／队255 K1／回执 | `d41ddd50df20c812`/183／`55f712feb6b97f73`/49／`61864f5d4b0b19a4`/73／`b7da989a82c14d63`/19 |
| 底本 runner（0 改）／v2／n20 修订件 | `419cfd61e7d1fe9d`／`a22dd1fedb521630`／`5f09c50c5cb77cda` |
| 第 1 轮读数域（0 改） | readings_D `4950215dd97e3faa`／stats `fe727919a818ac9c`／tau_per_seed `0ca6c78a4e6b13d7`／tau `de638b4f09875b87`／MANIFEST `9beddb801de18786` |
| 包 `experiments/PR_CELL_r2_runner_鲍勃_20261222/` MANIFEST | `08181e34de219932`（37 件·pycache 临时件已清·窗末复核 37/37 OK） |
| run_pr_cell_r2_258.py／diff／README | `b01c1a48fcb2f41c`/955／`b15dc525797e457b`/280／`e7357ef1730eb4e6`/23 |
| rps3_precheck_258.py／rps3_cause_258.py／rps3_cause_result.json／noise_gen_check_258.py | `30575ac9544a079f`／`81ff386fff2287bd`／`7af0649e642730ce`／`5c0a42420fb0563e` |
| 窗域 make_variant258.py／edits258_tags.json／profile_r2_258.json | `67d34eff20938afa`／`2416ab6810c2f4a7`／`724b1d1959f2c4f3` |
| 窗域 dryrun_stdout.log／dryrun_stderr.log／overwrite_guard_test.log | `4aead9f2fa00a097`／`47ff5a372f17bf9f`／`aa8b34d4682fd68b` |
| 窗域 precheck_tiny_result.json／noise_gen_check_result.json | `c54a2bc6599b8e36`／`058ed1d6af209520` |

## 红线自查
fail-loud（锚点 count≠1 即停·守卫 rc=1 复核）｜append-only（修订件/原 runner/第 1 轮读数域/v2/n20 修订件 0 改·独立新包）｜0 编造（指纹落笔前实算·第 2 轮读数与结论 0 预写·干跑值标非读数）｜凭据 0 落盘 0 回显（帧存件 0 触·强形扫检 54 件见窗域 `CREDSCAN_结果.txt`＝P1–P5 0 命中·P6 2 命中＝干跑 a55 两件 .pt 二进制张量字节序列·逐件核非凭据）｜0 擅建定时〔A20〕｜C.12（私区中转·临时件清理）｜两本 0 触｜0 元对话 0 自称 SOTA〔A.36〕｜刷新再认（磁盘实读 v3.602/v7.595）｜机内在位模型档 0 触 0 下载〔PI 2332〕｜0 机面 0 点火 0 卡时。

---
*鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·2026-12-22 10:4x（Asia/Shanghai）·队258（第 361 例）·落码与成因核席侧行使·定谳归主控验收位〔A.45〕·追认攒批·PI 一行可翻〔A.46〕*
