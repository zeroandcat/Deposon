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
