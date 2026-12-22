# 点火包_补实验n20_鲍勃_20261221 — 包清单＋执行书（供队211 机1 有卡点火窗）

> 鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队212·第 272 例（执行序在队211 之前＝执行序≠例号序）·2026-12-21·案头预备（0 SSH 0 开机 0 点火）·令源＝PI 10:26:22「论文线暴露出不少可补实验，请做」（帧存件 `e992c9c66e085445`〔主控实算〕）＋承前帧 10:08:29／10:15:18／10:16:59（队210 K1 §一 verbatim）。值面＝席侧自择理由如实录〔A.47〕·点火归队211 席侧〔A.52〕·读数判定归主控验收位〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。

## 一｜包清单
| 件 | 作用 | sha256_16〔实算〕 |
|---|---|---|
| `prereg/预注册修订_n20扩充_队212_20261221.md` | **先钉**：判点/判死线/seed 集/步数/口径变更/与定稿 v2 冲突面 | `5f09c50c5cb77cda` |
| `runners/run_pr_cell212_n20.py` | runner 变体（底本 `run_pr_cell181.py` `9ce184aac272c0d8`·原件 0 改） | `419cfd61e7d1fe9d` |
| `runners/run_pr_cell212_n20.diff` | 变更留证（删行 3＝头注／HERE／EXIT_FILES 三处替换＋三段新增） | 见 MANIFEST |
| `runners/run_n20_m212.sh` | 机上启动脚本（余量门/钉定核/watchdog 硬门/点火） | 见 MANIFEST |
| `README.md`、`MANIFEST.sha256` | 本件＋逐件指纹 | — |

**变体 5 处变更**（训练/读数/统计代码 0 变·seed0 原块 0 变·判死线所在不变）：①输出根目录 `/root/autodl-tmp/work_cell181`→`/root/autodl-tmp/fire212_20261221`（A.55 pt 四路径随 HERE·机1 三件 m152 小 pt 0 删 0 改〔A.55〕）②A5–A9 段后新增逐 seed 块→`readings/numerics_tau_per_seed.json` ③NL 段后新增逐 seed 块（nll 面→greedy 面）→`readings/nl_readings_per_seed.json`＋`readings/nl_greedy_outputs_per_seed.json` ④出口件清单 14→17 ⑤统计段后回填 NL nll 面汇总（复用 `paired`）。
**本地微核**（CPU tiny 干跑档·n_seeds=3·非读数·0 入读数面）＝首跑检出 1 处缺陷（`paired` 定义在 NL 段之后→NameError）→改⑤回填径→复跑 rc=0·RUN_DONE·出口件 17/17·逐 seed 两段落盘（nll 3／greedy 3·每态 50 条）。**GPU 域未实跑**＝候队211。

## 二｜Q1/Q2 内容（详＝预注册修订件）
- **Q1 四臂 A5/A6/A7/A9 逐 seed（n=20）**：A5 噪声生成器取 seed；A6 每 seed 两次同配置重训（S=30）；A7/A9 取主环在册态·`uvec(seed)`。
- **Q2 NL 族逐 seed（n=20）**：每 seed 以其 A1 态为 cell_on／A8 态为 sham；nll 面（50 探针×同列）全 20 seed→greedy 面（四态·32 token）按 seed 逐个落盘。
- **Q3 幻肢告知面修订②**＝**未备**（需改 `last_write` 目标选法＝设计变更·本窗硬时限内未成预注册件·0 入本包·0 补造）。

## 三｜执行书（供队211）
**耗时预算**（标「估」·校准＝r2 在册 wall 510 s·机1 同容器 cgroup 2 GiB／0.5 核）：主环 ≈8.5 min＋A6 重训 40×30 步 ≈2 min＋A7/A9 ≈1 min＋NL nll 面 ≈3 min＋greedy 面 ≈8 min→**合计 ≈22 min（估·区间 18–28）**。主机内存峰 <1 GB（估·同 r2 形）／VRAM ≈2.4 GB fp32（估）。
**余量门**＝项预算 1,320 s＋600 s＝**点火余量 ≥1,920 s**（脚本取整 **≥2,100 s**·wall_cap 1,800 s）·不足即 0 点火。
1. **卡时段账起算**〔A.36〕＝接令即记机上 date·分段（空载/实用/关机）·2.18 元/(卡·时)。
2. **前置核（只读）**＝TCP 1 试→PROBE_OK→GPU/PID1/df→`. /root/autodl-tmp/premod172/env_premod172.sh` 后 scipy 1.14.1／torch cuda True→底座 `/root/autodl-tmp/work_cell150/base_qwen3_06b/model.safetensors` sha16 `f47f71177f32bcd1`（0 下载〔PI 2332〕）→`work_cell181/prereg/` 三件在位→A.55 三件 m152 小 pt 仅 stat·凭据＝帧存件脚本内精确字段匹配直通环境变量·输出仅长度/命中数〔A.17〕。
3. **上盘**＝本包 `runners/` 3 件＋`prereg/` 1 件→`/root/autodl-tmp/fire212_20261221/{runners,prereg}/`·逐件 sha16 对 MANIFEST·预注册修订件 mtime 早于点火。
4. **守护重挂**（有卡机双层〔B.16〕·队210 包 §三.3 同形）＝guard176 patched 四件 sha 对表→`WD_ACTION=alarm WD_SEQ_MAX=0 GATE_ACTION=shutdown GATE_GRACE_S=900 GATE_PE_PATTERN='run_pr_cell212_n20|run_mvp152_fix195_g210|nl210_inloop_gpu' bash ensure_watchstack_v2.sh`（**并覆队210 两 runner**）→`touch fuse/GPU_IDLE_GATE_ARMED.flag`→挂后落 `$ROOT/watchdog_verify.json`（`{"ok": true, ...}`·缺位脚本自拒）。解除＝`touch fuse/GPU_IDLE_GATE_DISARM.flag`。
5. **点火**＝`setsid nohup bash /root/autodl-tmp/fire212_20261221/runners/run_n20_m212.sh &`→轮询 `logs/wrapper.log`＋`logs/stdout.log`（`A5A9 seed done`／`NL nll-face seed done`／`NL greedy-face seed done`／`RUN_DONE`）·短呼分段（队199 网关 504 教训）。
6. **GPU 实用判据〔B.3〕**＝点火后 60 s 内 `memory.used` ≥2,000 MiB 且 util>0 直证·≥3 次采样；**nll 面为 fp64 小算子段·util 可能间歇低位＝以进程在航＋逐 seed 日志推进为实用面佐证如实注**（0 以此豁免空转判定·定谳归主控）。
7. **判死读法（先钉后跑〔C.10〕）**＝rc=0→读 `readings/run_summary.json`＋三件逐 seed 出口件·按预注册修订件 §三 R-PS1–4／R-NL1–2／R-DUP 机械对表（0 席侧自断）；rc≠0→`budget_log.json` abort_reason 原样呈报：预算闸截断＝nll 面须 20/20 方可读·greedy 面按已完成 seed 数如实列 0 外推；A9 seed0 未检出／钉定面漂移／出口件齐核缺位／R-PS1 任一 false＝fail-loud 停报·**0 解释性续跑 0 改码**（重跑须主控编排＋`PRCELL_RESTART_AUTH`）。
8. **与队210 包 P1/P2 的先后**＝队211 席侧自择〔A.52〕；建议本项在 P1 之后、P2 之前或之后按余量门取（本项余量门 2,100 s＞P2 1,500 s）。
9. **提取式拉回清单〔B.12〕**＝`readings/`（17 件）＋`a55/` pt 2 件＋`logs/{wrapper.log,stdout.log}`＋`run_ledger.jsonl`＋`watchdog_verify.json`→机上 tgz→本地逐位核→共享区 `experiments/补实验n20读数_机1_鲍勃_20261221/`（新立·MANIFEST）。**r2 对表（R-DUP）**＝`readings_D.csv`／`readings_H.csv`／`per_seed.json` 对 `experiments/PR_CELL正式环读数_鲍勃_20261220_r2/readings/` 同名件 diff·相同/不同如实列。
10. **关机义务〔B.2〕**＝在航件 0＋无可燃件即 `setsid nohup bash /usr/bin/shutdown`→TCP refused 双锚；不可燃→关机止损。
11. **红线**＝A.55 机1 三件 0 删 0 改／`work_cell181`·`work_cell152`·`premod172` 原件 0 触／0 下载／0 改限额／0 擅建定时〔A20〕／append-only／fail-loud／0 编造／凭据 0 落盘 0 回显／0 元对话 0 自称 SOTA。

## 四｜指纹台账
见 `MANIFEST.sha256`（本包逐件）＋K1 §六（溯源件）。

---
## 五｜[修正] 注（队218·2026-12-22·append-only 追加·§一–§四 原文 0 改·前 6,889 B `5ad566604eb35b19` 恒等）

> 鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队218 n20 启动脚本 r4 案头复核窗（第 282 例·纯案头·0 SSH 0 开机 0 点火）·令源＝主控队224 验收回执 §三.3/§四（handover/回执_主控_队224验收_20261221.md `dd6de33c5d7daac0`/46）＋队224 K1 §四.3（`9fbc82deef7b568c`/114）·定谳归主控验收位〔A.45〕·追认攒批·PI 一行可翻〔A.46〕·详证＝包内 `复核_r4_队218_20261221.md`＋handover/鲍勃_队218_n20启动脚本修订_20261221.md（K1）。

**[修正-1] n=20 启动脚本取 r4·原件 0 用**：§一 包清单第 4 行与 §三 执行书第 3／5 步所载 `runners/run_n20_m212.sh`（sha16 `43970c75a85c5361`）＝**0 用**（包内留证）。原书三缺陷＝①第 0 步准入门 `python3`（L12）早于 `. env_premod172.sh`（L32）→exit 127〔机1 队217 q/052.out 直证〕②余量算式缺 `import time`→NameError〔机2 队224 首启直证〕③16 位前缀喂 `sha256sum -c` 格式不合→exit 4〔机2 队224 直证〕。**n=20 项启动脚本一律取 `runners/run_n20_m212_r4.sh`（sha16 `8cc98ba04053ff85`·消费现行件）**；`run_n20_m212_r2.sh`（`281e66b1437077d8`）／`_r3.sh`（`531940287f622bc9`）＝中间修订留证·0 消费。§三 第 3 步上盘清单随之读作＝`runners/run_pr_cell212_n20.py`（`419cfd61e7d1fe9d`）＋`runners/run_n20_m212_r4.sh`（`8cc98ba04053ff85`）＋`prereg/` 1 件（`5f09c50c5cb77cda`）；§三 第 5 步点火行读作 `setsid nohup bash /root/autodl-tmp/fire212_20261221/runners/run_n20_m212_r4.sh &`。r4 变更面＝仅启动/门控段（头注／source env 前移／`import time`／钉定核改 `sha256sum|cut` 前缀对表·累计 4 处 hunk＝功能行 5＋修订注 3 行）·训练/读数/统计代码与 runner 0 变（累计 diff＝`runners/run_n20_m212_r4_vs_orig.diff` `57810a3b7a57ade5`）·`bash -n` rc0·调用序 PASS（source env L14 先于首 python L16）·原书三缺陷本地机械复现·r4 沙箱全径通 rc=0（机上实跑＝机2 队224 1 次达 RUN_DONE·机1 未实跑）。

**[修正-2] cgroup 知情位沿（开机配置逐窗实锚制）**：§三 耗时预算所载「机1 同容器 cgroup 2 GiB／0.5 核」＝队210 该次开机配置的读数；**有卡开机实锚＝队217 机1 memory.max 120 GiB／cpu 16 核（≠队210 知情位）·队224 机2 同为 120 GiB／16 核**→**预算／内存风险判据以当窗 cgroup 实锚为准**（点火前 `cat /sys/fs/cgroup/memory.max` `cpu.max` 实录·0 推定）。§三 预算读法两读并存＝保守读＝沿用 2 GiB／0.5 核口径的 ≈22 min（区间 18–28）／实测读＝机2 有卡 n=20 实跑 wall 807 s（队224 K1 §三·**非机1 读数·仅作校准参考**）；余量门（点火余量 ≥2,100 s）两读下均不变。

**消费位**＝队219（机1(:41995) 有卡复入点火窗Ⅲ·缩编＝仅 P2＋n=20〔队224 回执 §三.4〕·条件＝机1 平台重开且有卡〔A.37〕·本窗 0 点火）。包 `MANIFEST.sha256`＝L1 刷新为本件新值＋`复核_r4_队218_20261221.md` 追加（刷新前副本 `32331a60e0bc66ac`/13 留窗域·`sha256sum -c` 全 OK）。
