# T3-2_seg2_runner_鲍勃_20261222（runner 草稿包·队260·第 363 例·案头成包）

> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7）｜2026-12-22｜**草案性质**＝供主控条件承录／有卡执行窗取用；判据定谳、点火排程归主控〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。**0 点火 0 机触 0 读数预写**。
> 配套预注册件＝`experiments/T3-2_seg2_预注册_鲍勃_20261222/预注册_PR_MGD14-continuation-formal-seg2_队260_20261222.md`（`eeb3e46bf7810792`/77·运行器以名＋sha16 钉定·不合即拒跑）。

## 一｜包布局与机上落位
| 件 | 作用 |
|---|---|
| `mig_seg2.py` | 续燃行使器（底本＝seg1 `mig_formal1.py` `16b95b89621ffea2`/401·原件 0 触·最小改动径） |
| `config_seg2.json` | **生产配置**（机2 路径·bf16·cuda·码件在册指纹·续燃起点在册值·预注册件 sha16 门） |
| `run_seg2.sh` | 机上启动脚本（nohup 后台长任务制·日志 `launch_log/`） |
| `config_seg2_tiny.json`＋`smoke/` | **CPU tiny 结构冒烟**＝`make_tiny_fixture.py`（夹具生成）＋冒烟 stdout/rc＋`smoke_tiny_out/`（DONE 径）＋`..._halted_esdisk_20G/`（HALTED 径留证）——**非读数·仅结构直证** |
| `MANIFEST.sha256` | 全包指纹清单（`sha256sum -c`） |

机上落位＝`/root/autodl-tmp/migtest_20261216/seg2/`（PR_MGD14 冻结槽写面白名单域内新子域）＋预注册件副本置 `seg2/prereg/`（与生产配置 `path_candidates` 对位）；out＝`seg2/out/`（seg1 `smoke/out/` 列禁写域·0 触）。

## 二｜相对 seg1 行使器的改动面（逐处·其余逐行沿袭 0 改形）
| # | 改动 | 说明 |
|---|---|---|
| ① | 路径/钉定值改由配置承载（`paths`／`prereg`／`resume`／`code_expect_sha16`／`forbidden_out`） | 生产配置钉 seg1 同值；预注册件 sha16 门＝先钉后跑（队255 R2-10 形制） |
| ② | 续燃恢复段（新） | ckpt 在位/字节数/可选整件 sha16/五键字段核→`load_state_dict(strict=True)`＋`opt.load_state_dict`→恢复保真核（trainable 权重和哈希对 seg1 末步 `weight_hash_after`·机械等值）→`resume_check.json` 先落盘 |
| ③ | 步号＝全局步（`start_step`＋seg2 步序）；lr 调度定义域＝seg2 步序（函数形 0 改） | 预注册件 S2/S3 |
| ④ | `habit_id` 可配置（生产 `HAB-migseg2`）·新 tape·out 域出口件 0 覆盖守卫 | seg1 tape/out 0 触 |
| ⑤ | verdict `MIG-SEG2-DONE`／`MIG-SEG2-ES4-HALTED`；出口件清单 `exit_files_check.json`；模块级门统一 `FAIL_LOUD`＋rc=2 | 出口三态＝DONE rc=0／HALTED rc=1／ABORTED rc=2 |
| ⑥ | `DEVICE` 取自配置（缺省 cuda＝生产行为）；`texts_fixture` 仅冒烟配置使用 | 结构冒烟所需最小开关·生产配置 0 用 |

## 三｜出口件（生产·配置 out 域）
`iter_summary.json`／`training_stream.jsonl`／`habit_stream.jsonl`／`joint_index.jsonl`／`commit_profile.jsonl`／`shadow_tape.jsonl`／`resume_check.json`／`exit_files_check.json`／`ckpts/ckpt_step_0300.pt`、`ckpt_step_0400.pt`（全局步·五键 schema 同 seg1·0 轮转 0 删）／`launch_log/*.log`。

## 四｜CPU tiny 结构冒烟结果（非读数·仅结构直证）
- 夹具＝tiny Qwen3（hidden 32／2 层／vocab 512）＋tiny 分词器＋三句固定文本＋seg1 同 schema 五键 tiny 起点 ckpt（`step=200`）；迁移码件夹具＝共享仓只读副本（`habit_tx.py` `450a3b620062d0ca`＝在册同值；`habsota_core.py` 仓现版 `5630b58c53738944`≠机2 在位版 `560ffd5e06dc10e7`——本机可读范围 0 命中在位版·冒烟以仓现版代用并在冒烟配置如实钉其指纹；生产配置仍钉在位版）。
- **DONE 径**：`SMOKE_RC=0`·`MIG_SEG2_DONE steps=4 end_step=204 causal=True ckpts=2`·`resume wsum_match=True`·出口件 7/7 齐（`smoke/smoke_tiny_out/`）。
- **HALTED 径留证**：首跑沿用 20G 盘门→本地盘余 16G→`ES4_HALTED kind=DISK`·rc=1（判死径机械成立·`smoke/smoke_tiny_out_halted_esdisk_20G/`）；其后冒烟配置盘门改 1 GiB 仅限 SMOKE_ONLY。
- **负向门逐个触发**（`notes`→K1 §三·窗域 `negative_gates.txt`）：预注册 sha 不合／预注册缺位／码件指纹不合／ckpt 缺位／字节数不合／字段不合／恢复保真不等／禁写域／out 非新→全部 rc=2 `FAIL_LOUD`。
- **边界**：冒烟不验证 4B 载体显存、10.4 GB ckpt 载入耗时、CUDA 数值面（在档 0 读数·未确认·0 预填）。

## 五｜已知风险位（如实列）
1. ckpt 载入与整件 sha 耗时未确认（计入 ES-WALL 600 s 墙帽·保守侧）。
2. 机2 盘面：写 2×10.4 GB 后≈12.2 G＜20G gate（队254 实锚 33G 推算）→执行书 G4 降项序跑前钉。
3. 恢复保真核 R1＝席侧增列候选（定义件 0 载）；CUDA 归约序若致伪差→fail-loud 停·判读归主控。
4. 全参形不可行沿（seg1 机械录）·本段仍 param_subset proven form。

---
*鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·2026-12-22 11:2x（Asia/Shanghai）·队260·runner 草稿包*
