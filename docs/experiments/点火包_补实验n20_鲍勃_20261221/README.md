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
