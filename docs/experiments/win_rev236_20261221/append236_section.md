
---

## 五、[修正·队236 追加]（append-only·2026-12-21 18:4x·鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 317 例·令源＝主控队232 验收回执 §三.2 钉定读法〔R12 甲／R14·J3〕·上文 §一–§四 原文 0 改）

> **人话**：原执行书有两处自相矛盾（τ 单跑到底读不读、出口件数 16 还是 17），消费的 runner 也已被双审门判为「现版 0 可点火」。本节把这几处钉成单一读法，并把消费件换成修订 runner。旧文一字不改，以本节为准。

| # | [修正] 位 | 原文读法（上文·承录 0 改） | 队236 钉定读法（以本节为准） |
|---|---|---|---|
| M1 | §一.8 τ_num 读入（R12 甲） | 「单跑＝None→G0／面 A 条件 (c) 占位」 | **单跑亦经 profile 读入 r2 `numerics_tau.json`**：profile 设 `tau_num_file`＝正式环在档 `readings/numerics_tau.json` 全路径（r2 域件 `de638b4f09875b87`·`tau.tau_num=3.290763910243307e-05`·D 量纲）＋`tau_num_file_sha16`（16 位）→修订 runner 指纹核（不合＝fail-loud 启动即停）→读入 `tau.tau_num`→来源件入钉定面 t0/t1 守恒核。来源件缺位＝先补件再点火·0 擅填。**注〔R4 乙〕**：τ_num 对 I-1…I-4 条件 (c)「不适用」（仅 D 量纲指标适用·当前对照系指标束 0 适用）→读入面＝登记与 D 量纲预留·0 占位（修订 runner G0 0 再出「占位」）。§三 甲读「τ_num 需从正式环在档 numerics_tau.json 读入」与本节同义·§一.8 旧句作废。 |
| M2 | §二 命令形制与消费件 | `python3 run_pr_contrast208.py` | **消费件＝修订 runner `run_pr_contrast236.py`（`bb0b5d8e7bbaab62`·底本 208 `1db530c02a165689` 原件 0 触）**·命令形制：`PRCONTRAST_PREREG_NAME=预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md PRCONTRAST_PREREG_SHA16=ef1fff149024c959 python3 run_pr_contrast236.py`（profile 承 M1：`{"tau_num_file": "<r2 readings/numerics_tau.json>", "tau_num_file_sha16": "de638b4f09875b87", "dryrun": false, "here": "/root/autodl-tmp/work_contrast198", "prereg_dir"/"base_dir"/"prestrc"/"m152_dir": §一.6 实核路径}`·非 dryrun profile 走探针子集＝fail-loud〔S7〕）。修订 runner 默认钉定＝定稿件名＋`ef1fff149024c959`（与双钉同值·半覆写＝fail-loud 沿 181 F14）。 |
| M3 | §一.1 预注册定稿 | 「修订件由候选态经 kimi 腿审题后定稿」 | **已定稿**＝`experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md`（`ef1fff149024c959`/151 行·候选态 `5434859c161d98ac` 0 触）·双审门＝队232 已过（kimi 腿 12 题·达 1／不达 9／占位 2＋S1–S13）→主控 §三.2 钉定读法→定稿件 21 处标〔队236 定稿〕。 |
| M4 | §二 产物「出口件 16 项」＋干跑预登记 J3「16/16」 | 名义 16 | **口径＝17/17 实件**（修订件 §六名义 16＝A.55 pt 两件合一计·runner `EXIT_FILES` 17 项·`exit_files_check.json` expected_n=17）〔队232 §七 顺带核·R14〕。 |
| M5 | §四 干跑矩阵 | T1–T6b（runner 208） | **修订 runner 干跑复测＝`tests236/summary.txt`**（T1–T6b 同口径复跑＋T7 G0 占位→未决＋T8 τ 文件读入＋T9 τ 错指纹 fail-loud＋`unit_pure236.py` 20 判点）·预登记＝`干跑预登记_PRCONTRAST236_干跑_20261221.md`（`ab6d6a0c8742fad1`·先钉后跑）。**封堵直证**＝T1（τ 未在档·I-1 全零地板·与 208 T1 同场景）必要臂 0 出「判死触发候选」（208 T1 的 B_T 曾出）→ I-1＝「不可判（地板守卫）」·I-2＝「全零」·I-4＝「未获支持」·仅 I-3 过 G0→面 B 读数·B_T＝「未决」。 |
| M6 | §四「未机证」清单 | cuda 路径等 5 项未验证 | **维持未机证如实注**＋增列：修订 runner 的 cuda 路径／真实分词器下 label_v1 抽取与 BM25 idf 检索／n=20·S=30 耗时／生产 profile（M2 形制）＝**首次有卡运行仍属未验证**·CPU 干跑全绿≠机证。 |

- **执行前置门同步**：§一 表 #1（定稿＋双钉）·#2（值面 5 处复核→已入定稿件）·#8（τ 读入 M1）按本节为准；其余 #3–#7 不变。
- **本节 0 机面动作**（0 SSH 0 开机 0 点火 0 下载）·干跑读数＝冒烟登记态·0 作判死读数引用。

——鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队236·第 317 例·[修正] 追加段·编排位＝主控〔A.32〕
