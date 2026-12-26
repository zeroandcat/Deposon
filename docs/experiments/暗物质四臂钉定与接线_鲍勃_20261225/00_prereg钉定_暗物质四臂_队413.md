# 00_prereg钉定_暗物质四臂_队413（钉定落地件·**候队414 dsh 复核·未生效·生效以回执_主控_队414验收 后主控定谳为准**）

> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7·显式席名署名·预注册/运行器属席）｜队413·暗物质四臂 prereg 钉定落地＋接线件＋统计骨架窗·第 623 例（编立序·执行序≠例号序如实注·PI 一行可翻〔A.46〕）｜2026-12-25（Asia/Shanghai·T00＝任务书触发 07:50:42）｜纯案头 CPU 0 点火 0 SSH 0 下载 0 卡时 0 模型调用 0 定时〔A20〕。
> **令源（verbatim·回执_主控_队412验收_20261225.md §三·`385a026268c43fe2`/39）**＝「成包生效采认（结构面）…→**生效**；**0 预填位不在本条**（逐位钉定见 2–4）；队412 原包 0 触＝后续钉定/接线一律另立新目录新件。」＋§三.2–5 阈值钉定／R5／R2／R3 条（下表逐位承引）＋README A.30 前后链主动排程制＋A.45。
> **权属**＝钉定落地/接线/统计骨架＝鲍勃行使〔A.9/A.35/A.36/A.47〕·**阈值定谳与生效采认归主控〔A.45〕（复核腿＝队414）·本件 0 自宣生效 0 入管道 0 点火**·R4／层位释义＝PI〔A.47〕·点火另窗（队415）·翻案权 PI〔A.46〕·追认攒批。0 外部物理实在性主张·涉 memory＝habit〔A.23〕·0 自称 SOTA。

## 〇 取用件指纹表（〔实算〕sha256 前 16 位·落笔前实算·全 MATCH·只读 0 触）

| 件 | sha256_16 | 对表 |
|---|---|---|
| GOAL.md／README.md（窗始磁盘实读·两本 0 触） | `8c9d6a77fb7dbf3a`／`14202a63538e69c0`（120／150 行） | 窗末复算见 K1 |
| ①回执_主控_队412验收_20261225.md | `385a026268c43fe2` | 任务书载值 ✓·39 行·§三 定谳＝钉定值唯一真源 |
| ②队412 包 MANIFEST.sha256 | `0d0f77b7caf279d2` | 任务书载值 ✓·`sha256sum -c` **8/8 OK** 后方取用·全包只读 0 触 |
| ②增段件 dark_reg412_ledger.py／01 迹冻结／02 判据门／03 估时件 | `55a9ba3c39cd5eef`／`0a66cd04fa86ba6f`／`afe3361a3ae2d334`／`044890fe2ed1c99a` | 任务书载值 ✓（增段件＝运行器加载前指纹核对象） |
| ③冻结运行器 run_pr_contrast237.py | `f775ef05d5ae2d52` | 任务书载值 ✓·L282–L291／L331 直读·承形不承值·0 触 |
| ④队365 散件包 MANIFEST.sha256 | `871af013d154c0e1` | 任务书载值 ✓·`-c` 5/5 OK·臂 C `2c05556f3f4295af`／臂 D `143d1dd5258e0546` 只读＝量纲与判死线形题源 |

## 一 主控钉定值逐位表（值面＝回执 §三 逐字取值·0 改写 0 补值）

| # | 位 | 钉定值（verbatim） | 溯源（回执 §三 条位） | 落账位（prereg 行） |
|---|---|---|---|---|
| P-01 | n（seeds） | `n=20`＝在册 0.6B NL 段 n=20 惯例 | §三.2 第 1 条 | `n` |
| P-02 | base_seed | `base_seed=20251225`＋F-05 连续整数形制 | §三.2 第 1 条 | 键名两读并注（§四 U-1） |
| P-03 | r 网格 | `r_grid={0.10,0.20,0.30,0.40,0.50}`（g=5·等距·上界 0.5＝「部分转」读法·0 过半） | §三.2 第 2 条 | `r_grid` |
| P-04 | L 约束 | 「输入序列长 L 须 ≥20（最小点 k≥2）否则该跑 fail-loud 停」 | §三.2 第 2 条 | 落位两读并注（§四 U-2）·运行器 `L_MIN=20` 硬核 rc7 |
| P-05 | τ_jump | `tau_jump=0.50`（d=1−cos∈[0,2]·相邻表示 cos 相似 0.5 分界） | §三.2 第 3 条 | `tau_jump` |
| P-06 | δ | `delta=0.05`（形乙配对差 Δ 的 90% CI 落入 (−0.05,+0.05) 即等价→两径分离主张判死·**主控自择值·候队414 复核位**） | §三.2 第 4 条 | `delta` |
| P-07 | jump_form | **形乙（mean d）为主读出量→F1（TOST·同 seed×r 配对）**；**形甲（跳跃步占比·τ=0.50）→F3（趋势·随机径对 r）**；**F2 方向形弃用**（「优」方向无锚）；F4 机械帽恒在＝每读出量↔唯一形〔D-D3〕 | §三.2 第 5 条 | `jump_form`＋`forms`（D-D1 增列候选落位） |
| P-08 | 统计口径原则 | 以 seed 为独立单位（F1：按 seed 聚合 Δ 后 CI；F3：seed 内 Spearman ρ_i 单样本检验取显著正值·α=0.05）→落统计件归队413·候队414 复核 | §三.2 第 6 条 | `stat_unit`／`trend_stat`／`f1_stat` |
| P-09 | R5 正式运行口径 | 模型自身表示空间内取「输入嵌入矩阵行」（甲-1）；末层隐状态列备选 | §三.3 | `R5`·运行器 `embed_rows_lookup`（机面位 0 实现） |
| P-10 | R2 另量读出位 | 设为诊断读出位 `output_hit_count`（CPU 字符串匹配・不入判死线读出量・阈值 0 预填）；R1 仍为 B1 唯一承载 | §三.4 | `R2_diag`（`threshold=null`＝0 预填） |
| P-11 | R3 | 两读席侧自择钉甲（「随机」＝选取随机） | §三.5 | `R3` |

**承引沿（队412 包已采认·值面 0 改）**＝`rounding="half_up"`〔F-03〕・`sampler="stdlib.random.Random(Mersenne Twister)"`〔F-04〕・`step_unit="序列内 token 位置"`〔F-08〕・`pair_id` 每 (seed, r 点) 一对〔F-11〕・`signal_source`∈{prompt_text／plugin_event／other_model}〔F-06·R4 读法归 PI 未钉〕。

## 二 `prereg` 行 JSON 草案（＝同目录 `prereg_draft_413.json`·运行器缺省加载·**未生效**）

```json
{
  "n": 20,
  "base_seed": 20251225,
  "seed_rule": "seeds＝base_seed 起连续整数 base_seed+i（i=0…n−1）〔队412 迹冻结 F-05·回执 §三.2〕",
  "r_grid": [0.10, 0.20, 0.30, 0.40, 0.50],
  "L_min": 20,
  "tau_jump": 0.50,
  "delta": 0.05,
  "jump_form": "形乙（mean d）为主读出量→F1（TOST·同 seed×r 配对）；形甲（跳跃步占比·τ=0.50）→F3（趋势·随机径对 r）；F2 方向形弃用；F4 机械帽恒在",
  "forms": {"mean_d": "F1 等价界（TOST）·主读出量", "frac_jump": "F3 趋势形·随机径对 r", "direction": "F2 方向形·弃用（「优」方向无锚）",
            "F4": "机械帽恒在·非假设判死（fail-loud 停·rc≠0）", "rule_D_D3": "每读出量↔唯一形"},
  "step_unit": "序列内 token 位置",
  "rounding": "half_up",
  "sampler": "stdlib.random.Random(Mersenne Twister)",
  "pair_id_rule": "每 (seed, r 点) 一对·随机径 run 与诱导径 run 共用〔队412 迹冻结 F-11〕",
  "stat_unit": "以 seed 为独立单位",
  "trend_stat": "seed 内 Spearman ρ_i 单样本检验取显著正值·α=0.05",
  "f1_stat": "按 seed 聚合 Δ 后 90% CI（t 分布）·完全落入 (−delta, +delta) 即等价→两径分离主张判死",
  "R5": "模型自身表示空间内取「输入嵌入矩阵行」（甲-1）；末层隐状态列备选",
  "R3": "「随机」＝选取随机（席侧自择钉甲）",
  "R2_diag": {"readout": "output_hit_count", "role": "诊断读出位", "method": "CPU 字符串匹配", "in_fatality_readout": false,
              "threshold": null, "threshold_note": "阈值 0 预填＝未钉（非取值 0）"},
  "R1": "B1 唯一承载（独立检出器）",
  "signal_source_domain": ["prompt_text", "plugin_event", "other_model"],
  "signal_source_tiny": "prompt_text"
}
```

（原文件另含 `_status`／`_source`／`_signal_source_tiny_note` 三注键；`signal_source_tiny`＝仅 tiny 干跑验路径用·**非 R4 取值主张**。）

## 三 机械门落位（运行器 `run_dark413.py` 实读·tiny 直证见 K1 rc 表）

| 门 | 落位 | 负例 rc |
|---|---|---|
| 缺钉拒落账（C-D4／D-D1／D-D2） | `write_prereg`：NEED 8 键任一缺→`RegError`·prereg 行不落账·读数段不进入 | 7 |
| L≥20 约束 | `run_pair` 首行 `L < L_MIN(20)`→`RegError`·该跑 fail-loud 停（scope_init 行 0 落） | 7 |
| 篡改链断（D-D2） | `Ledger.recover`→`ledger chain break at line N` | 7 |
| 诱导径 R4 未钉（B-D4 承形） | `signal_gen413.select_induced`→`R4Unpinned` | 7 |
| 非零退出未授权重跑（F-12） | `guard_run_ledger`→`blocked` 事件 | 7 |

## 四 回执未载位＝席侧仅列候选读法 2 读并注（0 擅定）

| # | 位 | 候选甲 | 候选乙 | 现态 |
|---|---|---|---|---|
| U-1 | base_seed 落账键名 | `prereg.base_seed`（队412 迹冻结 §三「增列候选·`base_seed`」） | prereg 行不设键·仅逐跑 `state_write.select.seed` 落账 | 草案按甲写入·运行器原样透传·**未钉** |
| U-2 | L≥20 约束落账位 | `prereg.L_min=20`（可链序证先钉） | 不入 prereg 行·仅运行器常量硬核 | 两读并行（草案含 `L_min`＋运行器常量）·**未钉** |
| U-3 | `pair_id` 格式串 | `s{seed 序号:02d}_r{r×100:02d}`（如 `s00_r10`） | 直接嵌 seed 整数（如 `s20251225_r10`） | tiny 按甲·**仅格式·规则 F-11 已采认** |
| U-4 | Δ 方向（诱导−随机 vs 随机−诱导） | 诱导−随机 | 随机−诱导 | 等价判定与方向无关·tiny 按甲·**未钉** |
| U-5 | F1 聚合方式 | 按 seed 对 g 个 r 点取算术均值 \barΔ_s | 其他权重 | 按「按 seed 聚合」最简读法·**候队414 复核** |

## 五 PI 释义位（知情不阻塞〔A.34〕·去向＝PI〔A.47〕）

R4「诱导」信号源三读取哪一读＋「暗物质态」层位＋R6／R7＝仍候 PI 一行；未达＝诱导径段拒进（rc7）·有卡窗先跑随机径段（回执 §三.6）。

—— 鲍勃-实验分析师｜队413｜2026-12-25｜**候队414 dsh 复核·未生效**·阈值定谳与生效归主控〔A.45〕·翻案权 PI〔A.46〕
