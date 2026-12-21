# 爱丽丝_kimi_agent服务器部署与dsh挂载_20261216（队49·机面部署行使件）

> **席**：爱丽丝-算法架构师（显式席名·机窗运维＋kimi 腿径＋dsh 插件线域〔README §2.1〕）｜**窗**：队49 kimi agent 服务器部署与 dsh 挂载行使窗 `6b228649125be8853b6e5757`（PI 2020 直令插队头·order1·PI 2045 帧令源增补承转）
> **令源一·PI 1216 20:20:09 帧 verbatim**（帧存 handover/PI_帧存_20261216_2020_服务器部署kimi_agent帧.md `0a4b7321990714c2`〔实算〕/11 行·0 释义）：**「在服务器上部署kimi agent，如挂载kimi的dsh，来辅助实机结构级魔改实现」**
> **令源二·PI 1216 20:45:20 帧 verbatim**（帧存 handover/PI_帧存_20261216_2045_kimi与魔改模型共置服务器帧.md `ae56bca819ee17ae`〔实算〕/8 行·0 释义·「服务器」域澄清/补充帧）：**「kimi与待结构级魔改模型共处同一服务器，以便辅助实机魔改」**
> **两读并注承转（0 销沿〔A21〕·释义权 PI·翻案权 PI）**＝2020 帧甲 部署令读／乙 C-26 主机环境实体化读·两读不互斥；2045 帧甲 当下定向读（机1·底座 0.6B 在机）／乙 常设共置约束读·两读不互斥（甲系乙当下落位）。本窗行使＝甲读行使面（共置域＝机1）＋乙读面挂载就绪态验证；PR_STRC 生效门 0 触 0 抢跑〔B8 双门序维持〕。
> **目的对位核〔A.34〕**＝要达成＝服务器机面 kimi agent 运行时部署＋dsh 外置 harness 挂载（与待结构级魔改模型同机共置）→实机结构级魔改实现的机侧辅助能力面就绪；以何判达＝①门核三合 0 预填〔B.9〕＋共置域事实核验 ②部署实录（安装/配置/启动/验证逐段）③凭据接入验活 probe 200 实锚 ④dsh 挂载可用性验证（C-26 位承转）⑤辅助面自检清单 ⑥纪律面（0 结构编辑 0 训练 0 GPU compute 0 点火）＋⑦部署共置验证＋⑧guard 三腿重挂（2049 直转位）。
> **底本**＝队48 三件（爱丽丝_结构级魔改实机验证准备 `796d3462cb537cf8`〔实算〕/125 行＋回执两件）＋队46 供料 ans_merged `e5bb4607f1a399cf`（候选态·部署面 0 双写仅承引）＋队9 C-26 验收回执 `17aa7dbbaac97b4d`〔实算〕/63 行＋repos/dsh-plugin-deposon（branch alice/phantom-dualbind-20261212·tip `47cb040`·git status 0 行实锚）＋积压真源 `3907fbffb9a5fb1a`〔实算沿〕。

---

## §一 刷新再认（窗开首步·磁盘实读 0 凭记忆）

- GOAL.md 窗开磁盘实读＝**v3.326**·70 显示行（§4.2 机1 有卡空载当轮实锚＋watchdog 双腿在挂＋guard 三腿随亡未重挂如实注·§4.4 贴出面全读）；
- README.md 窗开磁盘实读＝**v7.320**·136 显示行（§2.2 权责矩阵＋§三.1 全量条款实读）；
- 落笔时点复算＝GOAL sha16 `d5a00aa758f42525`〔实算〕/69 行（wc 口径）＋README sha16 `208fd2b35397ce22`〔实算〕/135 行（wc 口径）＝窗开↔落笔版本行对位 0 漂移（README 显示/ wc 行数 1 行口径差如实注·尾行换行符口径·0 内容差）；
- 行数自检＝两本 ≤ 上限 ✓·本窗 0 触两本（主控写位）。

## §二 门核三合实锚＋共置域事实核验（0 预填〔B.9〕·seg_A/B1/B2/C/M0 直录）

| 合 | 实锚 | 逐分 |
|---|---|---|
| TCP 1 试 | **OPEN** | connect.nmb1.seetacloud.com:41995·155ms（seg_A 21:08:55） |
| SSH | **REACHABLE** | paramiko 1 试即合 0 AUTHFAIL（seg_B 21:08:59） |
| nvidia-smi | **RTX 4090 空载** | Driver 580.76.05·CUDA 13.0·0MiB/24564MiB·util 0%·12W·compute procs 空（seg_B1 全形＋GPROC 双证） |
| 门附 | 代际恒 | hostname `autodl-container-75c54eac1e-9cd3893b`｜机面 date 21:08:59 +0800｜**PID1 Wed Dec 16 19:33:57 2026↔队48 门核代际恒**＝窗间 0 重启直证｜df /=69%·df tmp=71%·mem 合 |
| 共置域事实核 | **MODEL_PRESENT** | /root/autodl-tmp/models/ 仅 Qwen3-0.6B 一域·du -sb＝1,519,213,339B（seg_C 21:08:59）＝2045 帧共置域（待结构级魔改模型所在机）事实核验达·缺位即 fail-loud 门 0 触发 |

## §三 部署行使实录（安装/配置/启动/验证逐段·0 预填·seg_D–L 直录）

### a. 资产四源首查（部署形态定位）

1. repos/dsh-plugin-deposon（**主源·仓尖 47cb040 实锚**）＝mcp/ 面＝dsh 插件 mcp 实例（habit harness proper·stdio JSON-RPC 2024-11-05＋thermo_cli 命令面＋selftest_mcp 自测面）；依赖闭包实查＝mcp_server→thermo_core/executor_config/phantom_limb＋irreversible_executor（cryptography 硬依赖·AESGCM）；
2. repos/ 其他域＝无 kimi agent 运行时资产（如实录 0 强凑）；
3. handover/ 队9 C-26 承录＝dsh 插件线行使先例（答面判读 14/14·真实 dsh 宿主面行使积压位〔候宿主环境〕·dsh CLI 桌面侧不在 PATH 沿）＋C-26 pack 四件指纹（thermo_core `c6cca72307528988`＋phantom_limb 三件 `c1c666d288b97efc`/`91c1748e4bca1f4b`/`8625f2497c854769`〔均实算〕）；
4. agents/ 窗域＝win_ck26dsh（先例器械形）＋win_kimicoop（kimi 腿 runner 形制沿·model kimi-k3.1-pro/temp 0.3/max_tokens 20000/2000 先例沿）＋win_strcprep（SSH 驱动形制沿·队48 先例）。

### b. 部署形态自择（值面自择·理由如实录〔A.1〕·追认攒批候 PI）

- **kimi agent 形**＝机侧 agent face（kimi_agent.py·teamorouter 径·env 单呼注入·probe/ask 两模式·0 常驻 daemon 0 凭据落盘）——择断理由＝凭据红线「值 0 落盘」→常驻 daemon 无值不可活性·按需 env 注入形为唯一合规活性形；与 PI 2020 帧「部署 agent」甲读相容（运行时面就绪＋验活 200＋辅助问询径全通即能力面就绪）；
- **dsh 挂载形**＝dsh 插件 mcp 面 byte-exact 上盘（12 件·repos/dsh-plugin-deposon mcp/ 仓尖 47cb040 全闭包）＋命令面/自测面/manifest 完好性面就位——C-26 乙读「主机环境实体化」落位＝机1 即真实宿主面·挂载就绪态即 C-26 位承转兑现面（0 销沿〔A21〕）；
- 「服务器」域两读择断＝**机1(:41995) 单域行使·新机(:21730) 0 触**（2045 帧甲读定向＝共置域事实锚 seg_C 达·乙读常设约束不废＝随模型迁移随迁承续候 PI 释义·新机面归队51 域 0 并触防冲突）。

### c. 上盘行使（SFTP 直传＋双端指纹核后行使〔L-006 同保证〕·seg_D/D2/E3）

- 部署域新立＝/root/autodl-tmp/kimi_agent_20261216/{dsh_mount,agent,logs}（写面白名单·与 runs/、models/、strcprep 域 0 交叠）；
- **12 件上盘全合**＝dsh_mount 10 件（mcp_server `021731f29adf721a`／thermo_core `c6cca72307528988`／executor_config `c9fedd64762bb1a1`／phantom_limb `c1c666d288b97efc`＋zh `91c1748e4bca1f4b`＋en `8625f2497c854769`／thermo_cli `6837ed8191aca85b`／selftest_mcp `cf629c1a4ea0b53b`／README `8166014ae17e90aa`／irreversible_executor `aab2108a63701cf8`〔均实算·双端逐位合〕）＋agent/kimi_agent.py `d3f567285ac58ecc`〔实算〕＋DEPLOY_NOTE.md `39f072073e5384b6`〔实算〕＝**11/11 首传全合＋1 件即诊即修补传合**（§d）；
- **C-26 pack 交叉恒等**＝thermo_core＋phantom_limb 三件 sha16 与 C-26 验收回执 §一.3 pack 四件逐位同〔实算交叉〕＝机面挂载↔桌面 pack 同源 byte-identity；
- 机面 manifest＝`sha256sum -c logs/deployment_manifest.sha256` 全 OK rc=0（seg_D2·E7 重生成后 12 件全 OK·manifest 拉回在档 `c2d705b291e3e31d`〔实算〕）。

### d. fail-loud 即诊即修 2 位（如实录·自错即诊即修）

1. **seg_E1 selftest 首行使 rc=3**＝`执行器硬依赖 cryptography 缺失（No module named 'irreversible_executor'）`——诊＝上盘闭包漏 irreversible_executor.py（mcp/ 面执行器代硬依赖面）→修＝补传 byte-exact 合（seg_E3 `aab2108a63701cf8`〔实算〕）＋cryptography 本机在位实锚 42.0.5（seg_E4·0 pip 动作）→**重行使 rc=1＝29/30 断言**（seg_E5·§e）；
2. **seg_E2 belief 误传参**＝`thermo_cli.py belief zh` 形制误用（belief 无语言位参）→修＝正形 `belief` 裸调 rc=0＋brief rc=0（seg_E6）＝命令面 3/3 绿（audit SELF-CONSISTENT rc=0＋belief rc=0＋brief rc=0）。

### e. dsh 挂载验证（判达④·可用性实录）

- **命令面 3/3 绿**＝audit --json→`SELF-CONSISTENT` tick=0 E⁰=0 守恒核 rc=0（空账本初始化态·账本位 logs/ledger.jsonl）＋belief 幻肢信念块打印 rc=0＋brief「在场 0 条·账本自洽」rc=0（seg_E2/E6）；
- **MCP 面自测＝SELFTEST-FAIL · 29/30 断言**（seg_E5·1.7s·0 网络 0 计费 0 GPU）＝失败位单点＝`[6-透射+幻肢回射]`（透射行首渲染序断言）·**同字节数本地桌面复现逐位同**（本席侧 repos 同仓尖 47cb040 byte-exact 复跑 29/30 同断言失败〔实算·2026-12-16 21:1x〕）＝**仓尖候选前沿代确定性行为·环境无关·非挂载缺陷**（勘正候选如实呈·判读权 PI/验收位；与 C-26 T00a「钉定代↔前沿代画线」承录沿同构注）；29 面含段零本体直调＋三段自测＋换模不丢＋热力学五/六/七段＋era 握手/依赖探测段全 PASS；
- **MCP spawn 面**＝selftest 内启动真实 stdio mcp_server 实例多轮（initialize 握手＋write/read/settle 全通·29 断言内含）＝挂载活性达；
- **C-26 位承转注**＝真实 dsh 宿主面＝机1 实体化达（挂载就绪态）·C-26 积压位〔候宿主环境〕处置候 PI 追认·0 销沿〔A21〕。

### f. kimi 凭据接入验活（判达③·seg_F 直录）

- 凭据径＝群史最新帧行回捞（PI 1216 00:02:37 夜授权帧原帧·teamorouter 径 URL/KEY「不变」承录沿）＋watchdog 41995 专用钥（PI 1216 09:59:25 原帧）＝即用即弃·env 单呼注入·0 硬编码 0 落盘 0 复述 0 回显；
- **机侧 probe 实锚＝PROBE_DONE ok=True http=200 finish=stop wall=4.8s**（seg_F 21:09:15·probe_log：prompt 25 tok/completion 7 tok/content 2B「OK」）＝**机1→teamorouter→kimi-k3.1-pro 全径 200 达**·判达③达；
- KH 锚预门＝WD_KEY sha256-12 实算 `a52aacd462c9`↔GOAL §4.3 承录锚**逐位合**（seg_M0·值 0 出境仅 12 位摘要）；
- 呼账＝kimi probe 1 呼（总呼门 1/3·0 重试）＋报信腿 test 呼 0（队48 已验·本窗 0 再呼）＝**总呼门 0 超形**。

### g. 部署共置验证（判达⑦·2045 帧·seg_G）

- 同机对位实录＝`HOST=autodl-container-75c54eac1e-9cd3893b` 单机双域并存：/root/autodl-tmp/kimi_agent_20261216（229,450B＋agent 4,338B＋logs 6,061B·seg_L du 实锚）↔ /root/autodl-tmp/models/Qwen3-0.6B（1,519,213,339B）＝**kimi agent＋dsh 挂载＋待结构级魔改模型同机共存达**；
- 与队48 底座 311 锚并存位＝models/Qwen3-0.6B 头解析 keys=311·BF16 系队48 实锚承录沿〔796d3462cb537cf8 §三b〕·本窗 **0 重解析 0 双写**（仅共置位 du/在位核·PRO 0 触模型域写面）。

### h. guard 三腿重挂＋watchdog 双腿 0 双挂核（判达⑧·2049 直转位·seg_H1–H7）

- 挂前态＝guard 三腿探针 0 命中（seg_H1·19:33:57 代际随亡承录沿合）＋ensure 脚本在位（`/root/autodl-tmp/runs/ensure_watchstack_v1.sh` 4513B·12-09 代沿）；
- **幂等 ensure 径单行使**＝`WD_ACTION=alarm WD_SEQ_MAX=0 bash ensure_watchstack_v1.sh`→**ENSURE_RC=0·ensure-summary guard=armed monitor=armed watchdog=armed fail_n=0**（seg_H2 21:09:22·与队14 形制 `979189e0863e9c95` §2.2 同径对表合·0 双挂 0 改套件）；
- 三腿逐 pid＝fuse_breaker_v44 pid 5508＋local_monitor_v1 pid 5593＋watchdog2_v1 pid 5630（seg_H5）·**alarm 档 verbatim 实锚**＝fuse-start 行 `f7_action=alarm`＋`official=/usr/bin/shutdown`（径在位 **0 呼**）＋monitor-start/wd-start 行 `action=alarm`×2（seg_H7 log 头直录·21:09:16–21:09:20 三腿 verbatim）＝**alarm 档 0 自动关机动作形·电源红线结构保障〔B.2〕**；
- watchdog 双腿 0 双挂核＝报信 daemon pid 2376（etime 46:52→递增）＋wd 机面/链面腿 pid 2494（45:10→递增）全程单实例恒（seg_M0/H4/I2·callout.log 尾＝BASELINE n=2＋TEST-CALLOUT 20:24:23 done http=200 队48 沿·本窗 0 新呼）；
- 挂后如实注＝local_monitor 首轮 `ALERT DISK-LOW O_avail=17G（< 20G·log 面·0 动作）`（seg_H7·guard armed 运转直证·盘面余量如实报·0 掩盖）。

## §四 辅助面自检（部署终态 vs 结构级魔改行使辅助能力清单·判达⑤）

| # | 辅助能力位 | 终态 | 锚 |
|---|---|---|---|
| 1 | 机侧 kimi 问询径（结构方案/代码审读辅助） | 就绪（kimi_agent.py ask 面·probe 200 背书·env 单呼协议在 DEPLOY_NOTE） | seg_F＋seg_L |
| 2 | dsh mcp 面（habit 账本外置·魔改行使过程留痕面候用） | 挂载就绪（命令面 3/3 绿＋MCP spawn 活性 29/30·前沿代断言差如实注） | seg_E |
| 3 | 完好性自检径（跨窗可复查） | manifest sha256sum -c 12/12 OK rc=0 | seg_D2/E7 |
| 4 | 守护面（guard 三腿 alarm 档＋watchdog 双腿） | armed×3＋双腿恒·0 双挂 | seg_H |
| 5 | 底座对位锚（311 键/BF16） | 承录沿并存·0 双写（队48 实锚·本窗 0 重解析） | seg_C/G |
| 6 | STRC-J1–J6 判据挂载位 | 队48 准备面承录沿 0 触 0 双写（行使面候 PR_STRC 生效门〔B8〕） | §底本 |
| 7 | 0 双写申报 | 本窗对队48/C-26/队46 承录面全 0 双写（C-26 位承转注 §三e·ans_merged 0 触） | §六 |

## §五 纪律自查（如实录·自错即诊即修 2 位见 §三d）

| 项 | 态 | 实录 |
|---|---|---|
| 刷新再认 | ✓ | §一·磁盘实读两本·0 凭记忆 |
| 门核三合/共置核 | ✓ | §二·0 预填·MODEL_PRESENT 门 |
| B2/E.5 | ✓ | 0 开关机 0 电源动作（窗毕机1 处置呈 PI 一行·§六）·alarm 档 0 关机动作形 |
| B8 双门序 | ✓ | PR_STRC 生效门 0 触·0 结构编辑 0 训练 0 点火（本窗＝辅助工具面） |
| GPU | ✓ | 全程 0 GPU compute（终核 compute procs 空·0%·0MiB·12.38W·seg_I1）·selftest 系 stdlib 0 网络 0 计费 |
| 凭据 | ✓ | 四值（SSH_PW_M1/WD_KEY_M1/OPENAI_BASE_URL/OPENAI_API_KEY）env 单呼注入·seg redact（seg_F command_template）·**窗域值面扫检 rg 真值片段 0 命中（exit=1〔实算〕）**·名面命中均 env 名/redact 形如实核 |
| A20 | ✓ | 0 建 0 删平台定时（guard/报信/wd 系本地自治腿·随窗沿） |
| C.12 | ✓ | 他席私区 0 触（窗域＝本席私区·共享区只读承引） |
| append-only | ✓ | 在册件 0 触（两本/帧存/底本/仓 0 触·git status 0 行实锚）·机面写面限新域＋guard 原生域 |
| fail-loud | ✓ | §三d 两位即诊即修当轮闭环·0 掩盖 |
| 0 编造 | ✓ | 指纹凡注〔实算〕落笔前实算（§七）·0 释义 0 代裁·kimi 供料 0 采信为定谳 |
| K1/K2 硬序 | ✓ | 本件先落盘→回执后落盘→群讯末位 |

## §六 候 PI 族（一行即裁·追认攒批·翻案权 PI·0 席侧定谳）

1. **部署面行使追认行**＝机1 部署终态＋dsh 挂载就绪＋kimi probe 200＋guard 三腿重挂 alarm 档＋watchdog 双腿恒（全实录 §二–三）·追认；
2. **部署形态自择行**＝kimi agent 形＝env 单呼注入按需行使形（0 常驻 daemon·0 凭据落盘·理由 §三b 如实录·甲读行使面）；「服务器」域择断＝机1 单域·新机 0 触（2045 甲读定向·乙常设约束承续候释义）·追认/翻案权 PI；
3. **C-26 位承转处置行**＝真实 dsh 宿主面实体化达（机1 挂载就绪态）·C-26 积压位〔候宿主环境〕处置候追认·0 销沿〔A21〕；
4. **selftest 29/30 知悉/勘正候选行**＝失败位单点 `[6-透射+幻肢回射]`·仓尖 47cb040 候选前沿代确定性行为·本地桌面 byte-exact 同源复现·非挂载缺陷·修面候插件线正式化域（判读权 PI/验收位）；
5. **机1 空载处置位再呈（承队48 §一百一十七②沿·0 双写只指针）**＝甲 PR_STRC 生效令→行使窗 B8 即插燃卡／乙 关机令·一行即裁·0 席侧擅动〔E.5〕；
6. 勘正候选＝README 行数 wc 135 vs 窗开显示 136（尾行换行符口径差·0 内容差·勘正权 PI）。

## §七 指纹台账（全实算 sha256_16·落笔前实算·0 自嵌）

| # | 件 | sha16 | 对表 |
|---|---|---|---|
| 1 | handover/PI_帧存_20261216_2020_服务器部署kimi_agent帧.md | `0a4b7321990714c2` | ↔ 两本承录合 ✓ |
| 2 | handover/PI_帧存_20261216_2045_kimi与魔改模型共置服务器帧.md | `ae56bca819ee17ae` | ↔ 两本承录合 ✓ |
| 3 | handover/爱丽丝_结构级魔改实机验证准备_20261216.md（队48 K1） | `796d3462cb537cf8` | 本窗复算逐位合 ✓（承录沿 0 触） |
| 4 | handover/回执_主控_C26dsh实机验证门控窗验收_20261216.md | `17aa7dbbaac97b4d` | 本窗复算逐位合 ✓ |
| 5 | GOAL.md（刷新再认·落笔时点复算） | `d5a00aa758f42525`/69 行 | 窗开实读 v3.326 对位 ✓ |
| 6 | README.md（同上） | `208fd2b35397ce22`/135 行 | 窗开实读 v7.320 对位 ✓ |
| 7 | repos/dsh-plugin-deposon 仓尖 | `47cb040`（git rev-parse 全值 `47cb0408c495d6c07dc93722ff5b9b8579b686fa`〔实算〕·status 0 行） | 上盘源 ✓ |
| 8 | 窗域 seg_A–L 22 件 | 逐件 sha16 见 seg 族实算（`47e12bb7c9c174b0`/`0af669d2e4245de6`/`ad759e7a23c217f8`/`ec123e01e6d53dc1`/`5235fc03bf2fd2a0`/`f260771e27c74119`/`6281e1f903d79fab`/`055e08c5064c05d3`/`c41445d0143186f3`/`05b6f27619d13bb3`/`5354410638ab2acd`/`6a4448666d53fe39`/`422841f54ee1bb82`/`97a24a7aca5e4b14`/`74337f62f8a5c800`/`90de0d4b1f43f177`/`07ddfb4235476d0a`/`dd722c475f6f80c7`/`5dbb99cb3c8aa9af`/`9507fc3b0574f8e7`/`87ccd7c198949ee5`/`8bb2c96fbb156cde`/`bf270b9f72c292c6`/`e55a1068f9da6d9e`/`b94e1f2ab7bd9cb2`/`ff0f1fc09403f789`/`673e911fed79c622`〔均实算〕） | 全段实录 ✓ |
| 9 | driver_kimidepl.py＋driver_fix.py＋kimi_agent.py＋DEPLOY_NOTE.md | `dab34ba485887950`＋`fc4e1050fed1ed94`＋`d3f567285ac58ecc`＋`39f072073e5384b6`〔均实算〕 | 器械与部署件 ✓ |
| 10 | selftest_mcp_machine.log＋deployment_manifest_machine.sha256 | `22444f158c7f6b78`＋`c2d705b291e3e31d`〔均实算〕 | 机面回拉件 ✓ |
| 11 | 机面上盘 12 件 | §三c 逐件〔实算·双端合〕 | C-26 pack 交叉恒等 ✓ |
| 12 | 本件（K1） | 0 自嵌·落盘后实算随 K2 承录 | — |

—— 爱丽丝-算法架构师｜2026-12-16 21:0x–21:1x（Asia/Shanghai）｜队49 kimi agent 服务器部署与 dsh 挂载行使窗（机1 门核三合＋共置域核＋部署实录＋dsh 挂载验证＋kimi probe 200＋guard 三腿重挂＋watchdog 双腿恒·0 开关机 0 点火 0 结构编辑 0 训练 0 GPU compute·凭据即用即弃 0 落盘·A20 0 建 0 删·C.12 沿）｜产出件随回执发群（K2 硬序）｜生效/点火/关机/释义/C-26 处置/翻案权 PI·本件 0 自嵌
