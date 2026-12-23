# PR_CELL_r2_runner_鲍勃_20261222 — A.28 第 2 轮运行器包（队258·鲍勃-实验分析师·第 361 例·纯案头）

> 钉定件（判据真源·本包 0 改）＝`experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CELL_第2轮修订_队255_20261222.md`（`d41ddd50df20c812`/183·主控验收达 `b7da989a82c14d63`）。定谳归主控验收位〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。
> **本包＝队256（A.28 第 2 轮有卡执行·条件件）的前置案头件·0 机面 0 卡时 0 定时。第 2 轮读数与结论 0 预写。**

| 件 | 性质 |
|---|---|
| `run_pr_cell_r2_258.py` | 第 2 轮运行器（独立新件·底本 n20 运行器 `419cfd61e7d1fe9d` 原件 0 改）·逐条落码 R2-1…R2-10／§五.5（改动处标 `[队258 …]`） |
| `run_pr_cell_r2_258_vs_n20.diff` | 与底本的 unified diff（审计用） |
| `rps3_precheck_258.py` | **点火前复测（修订件 R2-6 硬前置门 G3）**＝A7 线性读出 torch fp64／numpy fp64／longdouble 参考三实现互核·相对差 ≤1e-6 → rc=0 清门·否则 rc=2（0 点火） |
| `rps3_cause_258.py` → `rps3_cause_result.json` | R-PS3 成因核（现象回捞／成因①机制复现／tiny 态分解／尺度注）·登记面 |
| `noise_gen_check_258.py` | 训练方差注入直证核·噪声发生器 CPU 段三件（40 seed digest 互异／相对距离 min／同 seed 重生成一致） |
| `dryrun_非读数/` | **CPU tiny 干跑件＝非读数·仅结构直证·0 入 experiments 读数面 0 入论文**（`here_r2_258/`＝运行器输出 20 出口件＋台账；`profile_r2_258.json` 副本） |

## 用法（队256·机1/机2·source env 后·G0–G8 全达方点火）
1. `PRCELL_BASE_DIR=/root/autodl-tmp/models/Qwen3-0.6B PRCELL_SMOKE_PREREG=/root/autodl-tmp/work_cell152/prereg/PR_CELL_1_prereg_m152.json python3 rps3_precheck_258.py` → rc=0 方续（G3）。
2. 生产径（无 `PRCELL_PROFILE`）：`python3 run_pr_cell_r2_258.py`＝输出根 `/root/autodl-tmp/fire258_r2_20261222`（全新空目录·脚本 `HERE` 常量）·须 `PRCELL_MVP_V1_DIR=<habit-cell-deposon 包目录>`（冒烟锚 S=3·R2-4）·余量门 ≥6,000 s（R2-9）·watchdog 核验件 armed（队254 形制）·判据源钉修订件（R2-10·生产径 0 许换件）。
3. 拉回＝提取式〔B.12〕至 `experiments/PR_CELL第2轮读数_鲍勃_YYYYMMDD/`（独立新目录·MANIFEST·读数域 0 覆盖）。

## 已知边界（如实列·详见 K1 §六）
- CPU tiny 干跑 `r_ps3_retest.pass_le_1e-6=false`＝tiny 态 |D|≈1e-11 由 JS 形式的 fp64 绝对噪声底主导（尺度注）·非代码缺陷·真模型量级门须以机面 `rps3_precheck_258.py` 复测定（未机证）。
- 冒烟锚子进程径（MVP-V1 包布局）CPU 段未冒烟（MVP 底座指纹门＝真模型 `f47f71177f32bcd1`·tiny 不可过）→队256 机面首跑核。
- `tau_num_fp64`＝读出全链 fp64/longdouble·训练 dtype 仍 fp32（fp64 训练重算未实现）。

## [修正·队275] 2026-12-22 20:2x–20:3x 追加（鲍勃·第 392 例·案头＋CPU 干跑·0 机面）——G3 量级条件化门＋R2-9 余量门口径刷正
- **判据真源刷新**＝修订件追加 §九–§十一 后指纹 `16da55c65a2046e7`/215（修订前 `d41ddd50df20c812`/183·上文承引值保留为沿革·0 删）。主控验收达前＝候选态。
- **新件（旧件 0 覆盖·并列）**：`rps3_precheck_275.py`（G3 量级条件化门：|D_ref|≥1e-8→相对差≤1e-6；否则绝对偏差≤1e-14·原门读数 `pass_le_1e-6` 保留为登记键）／`run_pr_cell_r2_275.py`（R2-9：点火余量门 6,000 s 作废→余量仅记录·唯一余量类硬门＝物理余量＜项估时上限 2,400 s＝跑不完→fail-loud 0 点火·点火后开机窗硬帽 0 作中断依据·生产根 `/root/autodl-tmp/fire275_r2_20261222`·判据源钉 `16da55c65a2046e7`·`r_ps3_retest` 增 `pass_conditioned_rev275` 登记键）／`run_pr_cell_r2_275_vs_258.diff`（审计用）。
- **队276 机面用法（取代上节「用法」第 1–2 步的件名·其余沿）**：① `PRCELL_BASE_DIR=<Qwen3-0.6B 目录> PRCELL_SMOKE_PREREG=<PR_CELL_1_prereg_m152.json> python3 rps3_precheck_275.py` → rc=0 方续（G3）；② 生产径 `python3 run_pr_cell_r2_275.py`（须 `PRCELL_MVP_V1_DIR`·机内先核修订件指纹 `16da55c65a2046e7`＝pin）。余量＝仅记录；物理余量＜2,400 s＝不点火。
- **CPU 干跑直证（非读数·窗域 win_rev275_20261222/）**：复测 tiny 同一点旧件 rc=2／新件 rc=0；运行器三场景＝余量 5,700 s 新件续跑到 DONE（rc=0）／旧件同场景自退（5,700＜6,000·rc=1）／余量 2,000 s＜2,400 s 新件 fail-loud（rc=1·budget_log aborted 落盘）。
- 本包 MANIFEST.sha256 随本追加重生成（旧值 `08181e34de219932`/37 行·0 销·K1 承录）。

## [修正·队276] 2026-12-23 00:4x 追加（鲍勃·机2 有卡窗内先行·U-08 读出修订落码〔原队281 要件承入〕）
- **生产径本体改 `run_pr_cell_r2_276c.py`**（由 `run_pr_cell_r2_275.py` `64682c59be922a14` 纯文本替换生成·`make_variant276.py` 在窗域 win_a28_276_20261223/·审计 diff `run_pr_cell_r2_276_vs_275.diff`＋`run_pr_cell_r2_276b_vs_276.diff`＋`run_pr_cell_r2_276c_vs_276b.diff`）：①`binom_ci_upper` scipy 径 `confidence_level=1-alpha` 显式化（X11 根因）；②二分备径比较方向勘正（canary 检出·底本恒收敛到 k/n）；③新键 `change_rate_ci95_upper_cp95_rev278`＋旧键 `change_rate_ci95_upper` 保留 0 改值（legacy 取值径）＋伴生注键＋`change_lt_5pct_cp95_rev278` 登记键＋`run_summary.json` 登记块 `u08_readout_rev278`。
- `run_pr_cell_r2_276.py`／`run_pr_cell_r2_276b.py`＝中间版本（仅 HERE 常量不同·并列留存·0 删）；判据源 pin `16da55c65a2046e7` 0 变。
- **CPU canary rc=0**（非读数·0 入读数域·窗域 canary_u08_result.json）：k=49,n=50 新键 0.9994937720168847／旧键 0.9871955432988223／边界 k=0、k=n 各 1 例／二分备径同点偏差 7.4e-14。
- **队276 机面用法刷正**：G3 仍 `rps3_precheck_275.py` rc=0 方续；生产径 `python3 run_pr_cell_r2_276c.py`（须 `PRCELL_MVP_V1_DIR`）·prereg 伴生件 3 件齐（含 `prompt_lines.json`）·HERE 内先落 `watchdog_verify.json`（ok:true 实核记录）·余量仅记录（＜2,400 s 不点火）。
- 本包 MANIFEST.sha256 随本追加重生成（旧值 `a3682cdf608e8acf`/69 行·`-c` 69/69 OK 复核后·0 销·K1 承录）。
