# 点火包_机1有卡_鲍勃_20261221 — 候选筛别表＋成包清单＋执行书（供队211 机1 有卡多项点火窗）

> 鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队210·第 270 例·2026-12-21·案头预备（0 SSH 0 开机 0 点火）·令源＝PI 1221 10:08:29／10:15:18 两帧（verbatim 见 K1 §一）·GPU 现在 机1(:41995)·机2(:17068) 已转无卡。值面＝席侧自择理由如实录〔A.47〕·定谳归主控〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。

## 一｜候选筛别表（溯源→现态→可行/不可行＋理由）
| # | 候选 | 溯源 | 现态 | 判定 | 理由 |
|---|---|---|---|---|---|
| A1 | LLM 在环宽读 LLM 面（队193 候选修订①「有卡窗可行域」） | 回执_主控_队193验收 §三.1/§四（`24df2ad6d53734c5`）·K1 `cd790c7e6f1139ee`·预注册修订 `ff841465f668844b` | 队193 窄读 6/6 持平·宽读 NOT_RUN（CPU 域 SIGKILL）·运行器有卡闸 exit 5 | **可行→成包 P2** | 有卡窗＝回执明列可行域；运行器 3 处机械变体已立（diff 随包）·设计/判点承原件 |
| A2 | 幻肢告知面（候选修订②探针目标改非最近写键） | 同上 §三.2 | 目标键恒最近写→告知面 0 触发 | **不可行（本窗未备）** | 需改 `last_write` 目标选法＝设计变更·0 现场新造〔C.10〕→另编预注册后复入 |
| A3 | 复跑中止先落盘（候选修订③） | 同上 §三.3 | 原件 §10 已具 | 已承用（非独立项） | 随 P2 变体承用 |
| B1 | NL 族 n=20（单状态 seed×50 探针→n=20） | 队184 供料注（GOAL §4.1） | 读数态＝seed×50 探针·非 n=20 | **不可行（未备）** | 需新预注册＋运行器扩展·0 件在册 |
| B2 | 四臂逐 seed 扩充 | 任务书列项 | r2 域 readings_D 已 20 seed×13 臂 | **不可行（未备）** | 扩 seed 值面/预算未钉·需另编预注册 |
| B3 | PR-CELL 正式环 A.28 再复验（第三机次） | 队182 r2（机1）＋队199（机2）A28跨机复验 `a21f44e08e4d35f4` | 两机读数 byte-exact 同 15 件 | **可燃但未成包（低优先·P3 备选）** | runner `9ce184aac272c0d8`＋prereg v2 `a22dd1fedb521630` 在册·≈8.5 min；第三次复验边际低·本窗未立预注册件→队211 0 预跑·如需按队199 §四 形制另钉 |
| C1 | 队195 未验证项 1/2/3/6（实触消融 G1–G4／训练面／全量加载／patch 语义） | README_未验证项_草案 `e25fb2566b51d453`·runner `9d5b3cd704341dfa` | 两机无卡 CPU 预检即退（需 ≈3.28 GB>2 GiB） | **可行→成包 P1（首选）** | 唯一四件全在册现成件（runner/预注册/钉定件/底座）·机1 队152 GPU 先例 11.15 s；加载径补丁 1 处规避 cgroup SIGKILL |
| C2 | 队195 未验证项 4 strata GPU 实启 | 同上 | 引擎在新机(:21730) | **不可行（异机 0 列）** | 机1 无 strata 必需件·0 跨机拷贝 |
| C3 | 队195 未验证项 5 35B 族跨版本分词探针 | 同上 | — | 不列 | 非需卡项 |
| D1 | T3-2 seg2 续燃（迁移实验族） | 爱丽丝_T3迁移测试后续段 `3f836313ae86200f` §T3-2 | seg1 ckpts 2×10.4 GB＋队124 8GB 产物＝机2 随盘·机1 ABSENT（队199 §二）；seg2 预注册件本体未定位 | **不可行（机1 窗）** | 0 跨机拷贝＋预注册件未定位 0 现场新造〔C.10〕→随 机2 有卡窗复入 |
| E1 | 对照系臂（PR_CONTRAST） | 草稿 `5434859c161d98ac`（件名「草稿」）·双审门 kimi 腿前置〔A.31〕 | 草稿态·runner 扩展归队208 未出·双审未行使 | **不可行（0 行使）** | 先钉后跑：未定稿预注册 0 点火 |
| F1 | 新机 strata GPU | — | 异机 | 不列 | 同 C2 |

## 二｜成包清单（按优先序·先短后长·先现成 runner 后新件）
| 序 | 项 | 预注册件 | 运行器 | 耗时估计 | 内存峰值估计（对 cgroup 2 GiB） | GPU 实用判据〔B.3〕 |
|---|---|---|---|---|---|---|
| P1 | MVP-V1 GPU 全链路（G1–G4＋3 步训练＋ES-CELL＋A.55） | `prereg/预注册_点火包P1P2_20261221.md` §一＋在册 `782b156a9e18446a` | `runners/run_mvp152_fix195_g210.py` `93d347dcfe3d716c`（fix195 变体 1 处）＋`run_p1_m210.sh` | ≤3 min（队152 先例 WALL 11.15 s） | 主机 ≈0.6–1.2 GB（直上 GPU·估）／VRAM ≈3 GB | 60 s 内 memory.used ≥2,000 MiB 直证·≥3 次采样 |
| P2 | LLM 在环宽读面全设计（160 次生成） | 同件 §二＋队193 预注册修订 `ff841465f668844b` 承用 | `runners/nl210_inloop_gpu.py` `12c9dec7aa35ea7a`（nl193 变体 3 处）＋`run_p2_m210.sh` | ≤10 min（预算闸 1,500 s） | 主机 ≈1.5–1.9 GB（**逼近上限＝主风险**）／VRAM ≈1.5 GB | 试点起 memory.used ≥1,200 MiB·A 段（CPU 机械段）不计空转判据例外须如实注 |

## 三｜执行书（供队211·逐项机序）
**硬帽读法（D7）**＝PID1 lstart（`ps -o lstart= -p 1`）＋2.0 h；P1 点火余量 ≥600 s；P2 点火余量 ≥1,500 s（＝其预算闸）；不足即 0 点火。**K1 草案 ≤10 分钟／终稿 ≤25 分钟**。
0. **卡时段账起算**〔A.36〕＝接令即记机上 date；全窗分段（空载/实用/关机）·2.18 元/(卡·时)·逐段可溯。
1. **前置核（只读·一次性）**＝TCP 1 试→PROBE_OK→GPU/PID1/df/cgroup/premod172 门 22/22/底座 `f47f71177f32bcd1`/A.55 三件 m152 小 pt 仅 stat（0 删 0 改）/KH 锚 `a52aacd462c9`（队186）·凭据＝帧存件脚本内精确字段匹配直通环境变量·输出仅长度/命中数〔A.17·禁全文/掩蔽/预览〕。
2. **上盘**＝本包 `runners/` 5 件→`/root/autodl-tmp/fire210_20261221/`（p1/p2 分目录·脚本内自建）·逐件 sha16 对表 MANIFEST·预注册件 mtime 早于点火（先钉后跑硬序核）。
3. **守护重挂**（有卡机双层〔B.16〕＋空载闸）＝取 `handover/guard176_patch_20261220/`（ensure v2 `30afadad79d19585`／idle_gate `f24d1d6cb055bf4a`／chain_face_v2 `a5a7ad9687f8c51b`／machine_face_v2 `268d904e465696dc`·机1 版形制沿队178/队182/队199 §三）＝`WD_ACTION=alarm WD_SEQ_MAX=0 GATE_ACTION=shutdown GATE_GRACE_S=900 GATE_PE_PATTERN='run_mvp152_fix195_g210|nl210_inloop_gpu' bash ensure_watchstack_v2.sh`→`touch fuse/GPU_IDLE_GATE_ARMED.flag`（pgrep -fc 正则·两 runner 名并覆）；挂前快照现存腿·机面腿/链面腿键＝1216 0958/0959 帧 watchdog 三机专用钥 41995 行。解除＝`touch fuse/GPU_IDLE_GATE_DISARM.flag`。
4. **点火 P1**＝`setsid nohup bash run_p1_m210.sh &`→轮询 `p1/logs/wrapper.log`（RC 行）·短呼分段（队199 教训：长 exec 触网关 504）。
5. **P1 判死读法**＝rc=0→读 `p1/out/run_summary.json` 机械字段对预注册 J1–J5（0 席侧自断）；rc=137/143 或 host 峰 >1.8 GB→判死③（可自择降级 1 次＝原件 fix195 CPU-先载径·理由如实录）；accelerate/device_map 报错→fail-loud 停报（可同降级）。
6. **点火 P2**＝余量核→`setsid nohup bash run_p2_m210.sh &`→轮询 `p2/logs/wrapper.log`＋`p2/out/run.log`（逐生成行）。
7. **P2 判死读法**＝rc 0/1＝读数已落盘（1＝判点未达·原样呈报）；rc=137→判死（可自择降级 1 次 `--force-minimal`·仅证 GPU 窄读）；rc=2 预算超限／5 CUDA 缺位／9 钉定面漂移→停报。
8. **提取式拉回件清单〔B.12〕**＝`p1/{out/run_summary.json,out/logs/m152_progress.jsonl,out/registry/,out/ledgers/,logs/wrapper.log,logs/stdout.log,logs/gpu_samples.log,logs/bundle_gate.log,pt/*.pt,a55/latest_pt/*.pt,a55/best_pt/*.pt}`＋`p2/{out/nl193_inloop_readings.json,out/run.log,logs/wrapper.log,logs/stdout.log,logs/gpu_samples.log}`→机上 tgz→本地逐位核→共享区 `experiments/机1有卡点火读数_鲍勃_<日期>/`（新立·MANIFEST）。读数判定 0 自断→呈主控〔A.45〕。
9. **关机义务〔B.2〕**＝在航件 0＋无可燃件即 `setsid nohup bash /usr/bin/shutdown`→TCP refused 双锚；**不可燃→关机止损**（队199 §六 形制）；空载闸 10 min 兜底不替代官径。
10. **红线**＝A.55 机1 三件 0 删 0 改（四路径显式另立）／0 下载〔PI 2332〕／0 改限额／0 擅建定时〔A20〕／append-only（premod172、work_cell152/181、nl193_20261220 副本域原件 0 改）／fail-loud／0 编造／凭据 0 落盘 0 回显／0 元对话 0 自称 SOTA。

## 四｜指纹台账〔实算〕
见 `MANIFEST.sha256`（本包逐件）＋K1 §指纹台账（溯源件）。
