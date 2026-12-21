# 拉回清单·0.6B AB1-B1 链毕 B.12 提取式（爱丽丝-算法架构师·2026-12-11）

- **窗**：0.6B链毕B9核窗·B12读数拉回（挂列件 `6b1b4646b35e070256803c5e`·PI 11:00:20 三机态令到令·机1 :41995 有卡重开后行使）
- **源机**：机1 :41995（connect.nmb1 径·PI 2026-12-10 00:02:35 帧凭据回捞·env 同调用注入·真值 0 落盘 0 复述 0 回显）
- **拉回径**：SSH base64 读面（L-006 沿·0 SFTP 写面·0 stdin 注入·全单行命令链·机面命令行避链谱系词面〔glob 化编制〕）
- **对表**：逐件机面 sha256sum ↔ 本地解码后 sha256 双算对表＝**19/19 MATCH 0 差**
- **落位根**：`/home/z/my-project/experiments/读数拉回_爱丽丝_0.6B_AB1-B1_20261211/`
- **段档**：`agents/6af675ea2ac8b49dca4b0351/win_07_b9chaindone_b12pull_20261211/`（seg1–6＋driver.py `f73937da90933e2f`＋parse_pulls.py `4f53cd11c66dc9a0`）
- **母档**：`_pull_manifest.json`＝`a829686a56b8132c`〔实算〕（19 件全 sha256 全值·bad=[]）
- **回执**：`handover/回执_爱丽丝_0.6B链毕B9核窗B12读数拉回_20261211.md`

## 一、拉回件 19 件（总量 2,267,872B·机面↔本地逐位合·核心件全 sha256·余件 sha16 全值见母档）

| # | 机面路径 | B | sha256 | 本地落位 |
|---|---|---|---|---|
| 1 | ab1_06_night_1205/chain_ledger.log | 4,347 | `40d5c8d6fdf5248eabe7e5bf9a6a67c548752cb302ef92a033bb5b159f863b3e` | ab1_06_night_1205/ |
| 2 | ab1_06_night_1205/AB1-B1.log | 7,716 | `fd0ba323026c07f9c8d28e70a473636694354857fcc389179e52b447dd90be38` | ab1_06_night_1205/ |
| 3 | ab1_06_night_1205/ab1_b1_summary.json | 295 | `e41ee7fdb42f3594dc7dfe5f90adf82b9e3ac8b113701cb044000cbcf2153bb5` | ab1_06_night_1205/ |
| 4 | arm_AB1-B1/ab1_config_ab1.json | 826 | `77702bd44bf8e825922d859bf8d46bf192a937498a9982bed0399e8a31d5a0ee` | ab1_06_night_1205/arm_AB1-B1/ |
| 5 | arm_AB1-B1/deepen_config.json | 6,474 | `9dfd6ee54c3b8f3a449431c9d7965b5354c4f7807a423dff5e693c8ea6508c0b` | 同上 |
| 6 | arm_AB1-B1/deepen_ledger.jsonl | 3,257 | `8dea617602a6e02d000578784cb7f17cc89aa7cd6ad25f536aaea8688e46d8b3` | 同上 |
| 7 | arm_AB1-B1/ab1_cost_face.json | 3,589 | `856682b53b9b25374bc474c121bc5aaf510a7f191c3a354555acf560b0406254` | 同上 |
| 8 | arm_AB1-B1/gates_250.json | 707 | `d1065082e64be202…`〔sha16·全值母档〕 | 同上 |
| 9 | arm_AB1-B1/gates_500.json | 710 | `24a2d5ce4a0a85c0…`〔同上〕 | 同上 |
| 10 | arm_AB1-B1/probe_ledger.jsonl | 298,313 | `623bc7969997a313…`〔同上〕 | 同上 |
| 11 | arm_AB1-B1/probe_ledger.pool | 432 | `cb22f23be665abaa…`〔同上〕 | 同上 |
| 12 | arm_AB1-B1/reading_pkg_AB1-B1.json | 143,658 | `97956f368cb7a42f5775f2db07ed6ef84c2d0dc85923b7021a67d5b7a37da2df` | 同上 |
| 13 | arm_AB1-B1/train_ev_stats.jsonl | 1,707,420 | `42fdff69237c1133…`〔同上〕 | 同上 |
| 14 | arm_AB1-B1/train_log.jsonl | 9,792 | `0e929ae682f0dc5a…`〔同上〕 | 同上 |
| 15 | arm_AB1-B1/train_summary.json | 4,662 | `9be7fffc8bdcda64b78192cb5f423b63f70f6e507aadeced93071ccf0595977d` | 同上 |
| 16 | fuse/fuse_breaker.log（0817 代际） | 25,525 | `8857b12974b4dda7…`〔同上〕 | guard_fuse_0817gen/ |
| 17 | fuse/local_monitor.log（0817 代际） | 24,094 | `e5b16ac4794a05aa…`〔同上〕 | guard_fuse_0817gen/ |
| 18 | fuse/watchdog2.log（0817 代际） | 15,979 | `efab6b3dae1e63d5…`〔同上〕 | guard_fuse_0817gen/ |
| 19 | chain_nohup_ab1b1_20261211.out | 149 | `d7ff8f7d4892f321…`〔同上〕 | nohup_out/ |

## 二、ckpt 6 件指纹（**本体留机·0 拉回·0 触 0 删**·机面 sha256sum 实算 11:55:52）

| 件 | B | sha256 | 归属 |
|---|---|---|---|
| runs/m1_first/m1_cache.pt | 21,037 | `ef4d638a4f9c684a69cf6b5fd1543e2f035f242d1bbf4f715d9b4229e9962c2f` | 基线 3 件之一 |
| runs/w1/R1/chargeQ.pt | 2,812,727 | `38bcaf3b4d926655256c8c0afe418cd47a3ab5db69f7398dd5112b3e3f310455` | 基线 3 件之一 |
| runs/deepen_v1/ckpt_resume_950.pt | 2,384,305,913 | `4f246a71e7dc7a6ba4bda587ae2f0ea824100dec149619d9bf4223c39c98e291` | 基线 3 件之一（本链 warm-start 源） |
| arm_AB1-B1/ckpt_500.pt | 1,503,365,006 | `362b01dea088dea48dcf7b7d9431c26ba1bb1f0e41e4ec9e84b772ace1741ff3` | **本链新增**（mtime 09:06） |
| arm_AB1-B1/ckpt_610.pt | 1,503,365,006 | `b813642ad7bf206e8a62641816b73f79a56eeb2effd89d42f3737bbee0a76d80` | **本链新增**（mtime 09:15） |
| arm_AB1-B1/ckpt_resume_610.pt | 2,384,306,681 | `b804a1d2151a79a6effa8c333f6c1e333f9737ca6e0515721ce0f5211a65f687` | **本链新增**（mtime 09:15） |

计数对表＝**基线 3 件恒等 0 删 0 触＋本链新增 3 件如实录**（`*.pt` 全扫 find 径·机面直读）。

## 三、大件留机列清单（B.12 提取式制·0 整体拉回·0 触）

- ckpt 6 件（§二·合计 ≈7.78GB）
- arm_AB1-B1/train_ledgers/＝**2,440 件·11,178,336B**（样名 s0001_e0/s0001_e1/s0001_e2/s0001_e3…）
- arm_AB1-B1/batch_plan.json 102,266B（预注册输入面·未拉回）
- arm_AB1-B1/mem_family_plan.json 168,253B（预注册输入面·未拉回）
- 其余 runs 域资产（cg2d_night_1203 基面/前链 A1/C1 域等）0 触 0 动

## 四、face-map 本地对表（ab1_b1_summary.json faces ↔ 本地实算·4/4 逐位合）

| 面 | faces sha16（机面账） | 本地实算前缀 | 判 |
|---|---|---|---|
| ab1_config_ab1.json | `77702bd44bf8e825` | `77702bd44bf8e825`… | MATCH |
| ab1_cost_face.json | `856682b53b9b2537` | `856682b53b9b2537`… | MATCH |
| train_summary.json | `9be7fffc8bdcda64` | `9be7fffc8bdcda64`… | MATCH |
| reading_pkg_AB1-B1.json | `97956f368cb7a42f` | `97956f368cb7a42f`…（全 64 位＝deepen_ledger seq6 reading_pkg_sha 逐位合） | MATCH |

## 五、旗面 verbatim（机面只读 cat·0 触）

- `FUSE_SHUTDOWN_REQUEST.flag`（286B·mtime **2026-12-11 09:48**）：`ts=2026-12-11 09:48:39 ts_epoch=1796953719 pid=2354 instance=41995 cond=SHUTDOWN-REQUEST-V2 reason=L2-F001SP0 seq=1/2 note=V2旗触发·席侧API执行(值守哨/巡检轮联动径·env单呼凭据·用毕弃·breaker侧0凭据0直调·旗清权=席侧·机读契约 instance/ts_epoch)`
- `FUSE_ALERT_LEVEL2.flag`（123B·mtime 03:15 恒·首击锁存）：`ts=2026-12-11 03:15:12 pid=3456 cond=LEVEL2 snapshot=[F4=0 F5=0 F6=1 F2P=0 gpu=0 seen_chain=1] level=2 action=ALERT-LEVEL2`
- LEVEL1 两枚（12-10 14:49 208B＋12-01 v4gen1 变体名 234B）沿态恒等；find `*.flag` 径 3 枚 / fuse 域 ls 径 4 枚（变体名后缀差异·两读如实并注·0 删）

—— 爱丽丝-算法架构师｜2026-12-11｜B.12 提取式拉回毕·判定权/翻案权全归 PI·0 席侧判读
