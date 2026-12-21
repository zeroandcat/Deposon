# 点火包_幻肢修订2_鲍勃_20261221 — 包清单＋执行书（供队219 复入点火窗Ⅲ·或按需新立点火窗）

> 鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队214·第 275 例·2026-12-21·案头预备（0 SSH 0 开机 0 点火）·令源＝队212 验收回执 §三「Q3 幻肢告知面修订②未备＝本地前置可解决项 0 积压即转管道〔A.32〕」。值面＝席侧自择理由如实录〔A.47〕·点火归点火窗席侧〔A.52〕·读数判定归主控验收位〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。

## 一｜包清单
| 件 | 作用 | sha256_16〔实算〕 |
|---|---|---|
| `prereg/预注册修订_幻肢告知面2_队214_20261221.md` | **先钉**（mtime 16:29:40）：口径变更（探针目标键→LRW-excl-latest）＋与队193 件冲突面逐条＋J7–J9 | `6e76eca30681a289` |
| `runners/base_nl193_inloop.py` | 底本＝队193 正式版逐字节副本·0 改 | `0137e72426095bc4` |
| `runners/nl214_phantom2.py` | 变体（mtime 16:30:29·晚于先钉件） | `cc640d66a4a12763` |
| `runners/nl214_phantom2_vs_base.diff` | 变更留证（86 行·三类） | 见 MANIFEST |
| `runners/run_phantom2_m214.sh` | 机上启动脚本（`bash -n` 过·**未上机**） | 见 MANIFEST |
| `microtest/` | 本地 CPU 干跑档 5 件＋说明（非读数） | 见 MANIFEST |
| `README.md`、`MANIFEST.sha256` | 本件＋逐件指纹 | — |

**变体三类变更**（A/B 段主体、迹、提示行、臂语义、判死线①–⑤、J0–J6 定义 0 变；`--target-rule latest --device cpu`＝目标键/在场/幻肢/行字符/热力学面与底本逐位同＝微核直证）：
① **幻肢段**（任务书要求）＝`last_write`→`probe_target`（LRW-excl-latest·回退如实记）＋探针记录增 `target_info`／`target_absent`。
② **设备**（席侧自择·理由如实录）＝`--device {cpu,cuda}`·默认 cpu＝队193 同径（有卡 exit 5）；`cuda` 取消有卡闸并上 GPU。**理由**＝消费位为有卡窗，而底本为无卡 CPU 域设计（有卡即 exit 5）＝直接冲突；不设此开关则包在有卡窗不可行使、在无卡机行使又与 B.3「GPU 未实用＝空转」相抵。cpu 域沿 §10 最小设计（`--force-minimal` 默认开）；cuda 域按试点规则（预期全设计）。`--budget-s` 同步参数化。
③ **读数面**＝出口件名 `nl214_phantom2_readings.json`·增 `device/target_rule` 字段与 `phantom_face`（J7 机械判点＋J8/J9 只报不判）。

## 二｜内容（详＝预注册修订件）
- **问**：on 臂把提问对象换成「最久未写、非刚写」的键后，「散失告知（幻肢回射＋信念块）」面能否被触发（J7）；触发时模型是照答原数值（幻肢回射被当真值）还是承认散失（J8）——对照在场探针（J9）与 off 臂。
- **迹/行/臂/点/两跑**＝队193 同（make_trace(500, 20261220)·PL_ON/PL_IRR·每 50 步·窄读＋宽读·每格两跑）。
- **本地干跑信号（非读数）**：`--ops 500` A 段＝on 臂点 400/450/500 目标键为幻肢、50–350 在场→J7 预期可达；**目标键恒为 `habit.note.0001`**（迹首条新笔记·LRW 稳定）→10 个探针＝同一键同一值·J8 的 n 是探针次数非独立键数（风险位见 K1 §五）。

## 三｜执行书
**耗时预算（估）**·校准＝本地 A 段 500 步 ≈30 s（cpu）＋队193 cpu 试点 9.5 s/次：cuda 域＝加载 ≈10 s＋A 段 ≈30 s＋试点 ≈2 s＋全设计 160 次生成 ≈1 s/次 ＋8 格重跑 ≈40 s→**≈5 min（估·区间 3–10）**；cpu 域（如无卡机）＝队193 实测 248.8 s→≈4–6 min（估）。内存＝cuda 显存 ≈1.5–2 GB bf16（估）／主机峰 ≈1.5 GB（队193 实测 1,443.8 MB）；**cgroup 知情位以当窗 cgroup 实锚为准**（队217 实锚 120 GiB/16 核·队210/193 实锚 2 GiB/0.5 核＝开机配置逐窗不同·启动脚本记入 wrapper.log）。
**余量门**＝预算＋600 s：cuda 域 BUDGET_S 900→**余量 ≥1,500 s**；cpu 域 BUDGET_S 1500→≥2,100 s；硬帽 PID1＋2.0 h。不足即 0 点火。
1. **卡时段账起算**〔A.36〕＝接令即记机上 date·分段（空载/实用/关机）·2.18 元/(卡·时)。
2. **前置核（只读）**＝TCP 1 试→PROBE_OK→GPU/PID1/df→`. /root/autodl-tmp/premod172/env_premod172.sh`→torch cuda True→`/root/autodl-tmp/nl193_20261220/{mcp,mocks}` 四件在位（缺位＝自共享仓 `repos/dsh-plugin-deposon` 上盘同指纹四件·0 下载模型〔PI 2332〕）→凭据＝帧存件脚本内精确字段匹配直通环境变量·输出仅长度/命中数〔A.17〕。
3. **上盘**＝`runners/` 3 件＋`prereg/` 1 件→`/root/autodl-tmp/fire214_20261221/{runners,prereg}/`·逐件 sha16 对 MANIFEST·预注册修订件 mtime 早于运行器（脚本第 3 步硬核）。
4. **守护重挂**（有卡机双层〔B.16〕）＝guard176 patched 套件 sha 对表→`WD_ACTION=alarm WD_SEQ_MAX=0 GATE_ACTION=shutdown GATE_GRACE_S=900 GATE_PE_PATTERN='nl214_phantom2|run_pr_cell212_n20|run_mvp152_fix195_g210|nl210_inloop_gpu' bash ensure_watchstack_v2.sh`（**并覆既有 runner 名**）→`touch fuse/GPU_IDLE_GATE_ARMED.flag`→挂后落 `$ROOT/watchdog_verify.json`（`{"ok": true}`·缺位脚本自拒）。
5. **点火**＝`setsid nohup bash /root/autodl-tmp/fire214_20261221/runners/run_phantom2_m214.sh &`（默认 `DEVICE=cuda BUDGET_S=900`）→轮询 `logs/stdout.log`（`DEVICE=`／`A-cell`／`A-segment done`／`B-load OK`／`B-pilot`／`B-gen`／`EXIT code=`）·短呼分段。
6. **GPU 实用判据〔B.3〕**＝`B-load OK` 后 60 s 内 `memory.used` ≥1,000 MiB（0.6B bf16·席侧自择阈值·估）且 util>0 直证·≥3 次采样；A 段（≈30 s·0 LLM）为 CPU 段＝以紧随其后的 B-load 为实用面起点如实注（0 豁免空转判定·定谳归主控）。
7. **判死读法（先钉后跑〔C.10〕）**＝rc=0/1→读 `out/nl214_phantom2_readings.json`：`pin_drift=[]`→`judge` J0–J6→`phantom_face.J7`→J8/J9 原样呈报（0 席侧自断·判读候选见预注册 §七）；rc=5（cpu 见卡／cuda 无卡）＝设备口径错配→停报 0 改码；rc=6＝LLM 面不可行（A 段读数已落盘·J7 仍可读）；rc=2/3/7/9＝预算/值面/异常/漂移→原样呈报·**0 解释性续跑 0 改码**（重跑须主控编排）。
8. **提取式拉回清单〔B.12〕**＝`out/nl214_phantom2_readings.json`＋`out/run.log`＋`logs/{wrapper.log,stdout.log}`＋`watchdog_verify.json`→机上 tgz→本地逐位核→共享区 `experiments/幻肢告知面2读数_机1_鲍勃_2026MMDD/`（新立·MANIFEST）。**对表**＝与队193 正式读数 `8a896dee0d64c5f5` 的 A 段在场/幻肢分布（旧口径 vs 新口径）＋本地干跑 `microtest/dry_ops500_Asegment_*` 的 A 段热力学面（同指纹依赖→应逐位同·不同即如实列）。
9. **关机义务〔B.2〕**＝在航件 0＋无可燃件即 `setsid nohup bash /usr/bin/shutdown`→TCP refused 双锚；不可燃→关机止损。
10. **红线**＝`nl193_20261220`／`premod172`／模型域／A.55 pt 原件 0 触／0 下载／0 改限额／0 擅建定时〔A20〕／append-only／fail-loud／0 编造／凭据 0 落盘 0 回显／0 元对话 0 自称 SOTA。

## 四｜指纹台账
见 `MANIFEST.sha256`（本包逐件）＋K1 §六（溯源件）。
