# T3-3_runner_鲍勃_20261223（T3-3 扩步续燃 runner 包·队290·第 426 例·案头成包·纯案头 0 点火）

> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7）｜2026-12-23｜**成包性质**＝G7 案头件·供队291 T3-3 扩步需卡执行窗取用；判据定谳、点火排程归主控〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。**0 点火 0 下载 0 连机 0 读数预写**。
> **钉定件（先钉后跑）**＝`experiments/T3-3_扩步_预注册_鲍勃_20261223/预注册_T3-3_扩步续燃_队283_20261223.md`（名＋sha16 `c0d717e95b93642d`·运行器不合即拒跑·定稿态＝回执_主控_队283验收_20261223 §三〔A.45〕两读位 4 位钉甲·散件原文 0 回改）。
> 底本＝队260 `experiments/T3-2_seg2_runner_鲍勃_20261222/mig_seg2.py` `ffe50c824da7649e`/513（在档件 0 触·只读取用）。

## 一｜包布局与机上落位
| 件 | 作用 |
|---|---|
| `mig_seg3.py` | 扩步续燃行使器（seg2 行使器最小改动径·审计 diff＝窗域 `win_t3pkg290_20261223/mig_seg3_vs_seg2.diff`） |
| `config_seg3.json` | **生产配置**（机2 路径·bf16·cuda·码件在册指纹·续燃起点在册值·预注册件 sha16 门·E1–E7·R1′） |
| `run_seg3.sh` | 机上启动脚本（nohup 后台长任务制·日志 `launch_log/`） |
| `config_seg3_tiny.json`＋`smoke/` | **CPU tiny 结构冒烟**＝`make_tiny_fixture_290.py`（夹具生成·钉定值实算写入）＋冒烟 stdout/rc＋`smoke_tiny_out/`（DONE 径）＋`smoke_tiny_out_halted_esdisk_20G/`（HALTED 径留证）＋`negative_gates.txt`——**非读数·仅结构直证** |
| `MANIFEST.sha256` | 全包指纹清单（包目录内 `sha256sum -c`） |

机上落位＝`/root/autodl-tmp/migtest_20261216/seg3/`（PR_MGD14 冻结槽写面白名单域内新子域）＋预注册件副本置 `seg3/prereg/`（与生产配置 `path_candidates` 对位）；out＝`seg3/out/`。

## 二｜钉定值逐项落码（散件 §三 E1–E7／R1′–R3′·余量门·出口三态）
| # | 散件钉定值（主控钉甲） | 落码位 | 冒烟直证 |
|---|---|---|---|
| E1 | 续燃起点 `ckpt_step_0400.pt`·10,408,394,920 B·step=400／run_id=`RUN-MIGSEG2-20261222`／carrier_sha=`560ffd5e06dc10e7` | 配置 `resume.expect_*`＋运行器在位/字节/字段核 | 负向门 ckpt_missing／ckpt_bytes／ckpt_field 全 rc=2 |
| E2 | N=400（全局 401→800） | 配置 `start_step=400`·`steps=400` | 冒烟 steps=4 同形（start 400→404） |
| E3 | lr 调度重钉（warmup 5＋余弦至 floor 0.1×2e-5） | `lr_at()` 定义域＝本段步序（函数形 0 改） | 逐字沿袭（diff 0 触函数体） |
| E4 | ES-WALL seg 600 s／total 1,200 s（≤2,400 s 口径·0 事后放宽） | 配置 `es4` | 冒烟配置同值 600/1,200 |
| E5 | 只写末步 1 件 `ckpt_step_0800.pt`·0 轮转 0 删 | 配置 `ckpt_every=400`（i%N==0 ∧ i==N 同步＝1 件）＋文件名全局步 | 冒烟 `ckpts=1`（`ckpt_step_0404.pt`） |
| E6 | 写域 `seg3/out`·禁写域增列 | 配置 `paths.out`＋`forbidden_out`=[`smoke/out`, `seg2/out`]＋out 非新守卫 | 负向门 forbidden_out／out_not_fresh rc=2 |
| E7 | `HAB-migseg3`／`RUN-MIGSEG3-<点火日>`／新 tape 新 out | 配置 `habit_id`＋`run_id` 占位形→运行器点火日自动钉 | 冒烟 habit `HAB-migseg3-smoke`（SMOKE_ONLY） |
| R1′ | 恢复保真哈希 `e373223c64ff9cb5`·不等 fail-loud | 配置 `resume.expect_wsum_sha16`＋运行器机械等值核 | 冒烟 wsum_match=True；负向门 wsum rc=2 |
| R2′ | ckpt 整件 sha16＋载入耗时＝登记面 0 预填 | 运行器一律实算登记（`resume_check.ckpt_sha16/_wall_s`）；`expect_sha16=null`＝0 比对 | 冒烟登记 7308f6c959c596a7；负向门 ckpt_sha（钉值不合）rc=2 |
| R3′ | 续燃首步 loss 登记面·对 seg2 `loss_last` 0.008358 仅并列 0 阈值 | summary `loss_first_seg3`＋`seg2_loss_last_reference` | 冒烟两键在位 |
| 余量门 | 物理余量＜项估时上限 1,200 s→停报 0 点火（队275 口径） | 运行器 ⓪b：HARD_DEADLINE（PID1＋7,200 s 缺省／配置钉定／SMOKE 覆写） | 负向门 headroom rc=2 |
| 出口三态 | DONE rc=0／HALTED rc=1／ABORTED rc=2 | 沿 seg2 形制·verdict `MIG-SEG3-DONE`／`MIG-SEG3-ES4-HALTED` | 三径直证（§四） |
| G4 降项② | `ckpt_write=false`＝0 ckpt 仅读数出口件 | 运行器 `CKPT_WRITE` 开关 | 冒烟 rc=0·`ckpts=0`·出口件 7/7 |

## 三｜相对 seg2 行使器的改动面（逐处·其余逐行沿袭 0 改形·diff 行数见 MANIFEST 旁审计件）
| # | 改动 | 说明 |
|---|---|---|
| ① | 头注＋配置入口（`T33_CONFIG`／`config_seg3.json`） | 案头成包件自述 |
| ② | 名面 seg2→seg3 机械替换（键名 `seg3_step`／`loss_first_seg3`·verdict·probe·`ES4_SEG3` 标签） | 0 逻辑变 |
| ③ | `run_id` 点火日自动钉＋`CKPT_WRITE`＋余量门配置读取＋`DISK_GATE_ENABLED` | E7／E5／余量门／冒烟盘门开关 |
| ④ | 余量门 ⓪b（写面守卫前·0 读数产生） | 队275 [修正] §十 口径·`run_pr_cell_r2_288.py` 同形函数 |
| ⑤ | R2′：整件 sha16 一律实算＋耗时登记·比对仅在被钉定时 | 补 seg2「耗时未录」缺位 |
| ⑥ | ckpt 写面加 `CKPT_WRITE` 条件；summary `ckpt_write` 取配置值＋`seg2_loss_last_reference`＋`headroom` | R3′ 并列登记·降项序② |
| ⑦ | DISK 门加开关（生产 true） | 仅冒烟配置可关；冒烟 DONE 径用 1 GiB 门（SMOKE_ONLY）·HALTED 径用生产 20 GiB 门 |
| — | **0 改形**＝`lr_at()` 函数体／`wsum_trainable()`／param_subset 选法／ckpt 五键 schema／ES4 停段径／因果带验证／habit 事务带 | 机械学承沿 |

## 四｜CPU tiny 结构冒烟结果（非读数·仅结构直证）
- 夹具＝tiny Qwen3（hidden 32／2 层／vocab 512·seed 290）＋tiny 分词器＋三句固定文本＋seg2 同 schema 五键 tiny 起点 ckpt（`step=400`·`run_id=RUN-MIGSEG2-20261222`）；码件夹具＝共享仓只读副本（`habit_tx.py` `450a3b620062d0ca`＝在册同值；`habsota_core.py` 仓现版 `5630b58c53738944`≠机2 在位版 `560ffd5e06dc10e7`——本机 0 命中在位版·冒烟代用并如实钉其指纹；生产配置仍钉在位版）。
- **DONE 径**：`SMOKE_RC=0`·`MIG_SEG3_DONE steps=4 end_step=404 causal=True ckpts=1 ckpt_write=True`·`PREREG_PINNED …c0d717e95b93642d`·`HEADROOM …remain=7193s item_est_upper=1200s`·`resume wsum_match=True`·出口件 7/7＋`ckpts/ckpt_step_0404.pt`（E5 只写末步直证）。
- **HALTED 径留证**：盘门取生产值 20 GiB→本机盘余 16,087,957,504 B＜gate→`ES4_HALTED kind=DISK step=400`·rc=1·verdict `MIG-SEG3-ES4-HALTED`（判死径机械成立）。
- **负向门 11 项逐个触发**（`smoke/negative_gates.txt`）：预注册 sha 不合／预注册缺位／码件指纹不合／ckpt 缺位／字节数不合／字段不合（step 400≠399）／整件 sha 钉值不合／恢复保真不等／禁写域／out 非新／余量不足——**全部 rc=2 `FAIL_LOUD`**。另 `ckpt_write=false` 降项序②径 rc=0·`ckpts=0`。
- **边界**：冒烟不验证 4B 载体显存、10.4 GB ckpt 载入与 sha 实算耗时、CUDA 数值面与归约序（在档 0 读数·未确认·0 预填）。

## 五｜门值 ↔ 被测量级对表（队273 教训·干跑门值须与被测量级对表）
| 判据／门 | 门值量级（生产） | 被测量在册量级 | 裕度 | 结论 |
|---|---|---|---|---|
| ES-WALL seg_wall | 600 s | seg1/seg2 每 200 步 81.77／71.95 s→N=400 ≈144–164 s | ≈3.7× | 同量级可辨·门不压被测量 |
| 余量门 | 1,200 s | 项估时 ≈150–170 s＋载入/sha 段（未确认） | ≈7× | 口径对表合（≤2,400 s） |
| ES-DISK | 20 GiB | 写后盘余推算 ≈12.2 G（机2 已关机·未实锚） | **低于 gate** | 量级失配位→靠 G4 降项序处置·非门可达（末件写于循环末·中途不触发） |
| R1′ 哈希 | 精确相等 | sha16 精确值 | 无量级 | 无量级问题 |
| 冒烟 tiny | — | tiny 4 步 ≈11 s | — | 仅结构直证·门值行为与生产同形（600/1,200 s 帽未触属预期） |

## 六｜已知风险位（如实列）
1. 10.4 GB ckpt 载入＋整件 sha256 实算耗时未确认（计入 total_wall 1,200 s·seg_wall 自载入后起算）。
2. 机2 盘面：推算 ≈22.6 G→写末 ckpt 10.4 GB 后 ≈12.2 G＜20G gate→**G4 降项序选用先呈报主控·0 自降**（执行书草案 §二 G4）。
3. R1′ CUDA 归约序若致伪差→fail-loud 停·判读归主控（队260 风险位 3 承沿）。
4. `run_id` 点火日自动钉＝运行器启动日；若跨日重启＝新 out 域新 run（out 非新守卫拒复用）。

---
*鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·2026-12-23 05:1x（Asia/Shanghai）·队290·T3-3 runner 包·案头成包*
