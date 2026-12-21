# 回执·爱丽丝·全线update&upgrade窗（PI 1211 20:59:24 帧 verbatim「全线update & upgrade」直令兑付·双无卡机面）

> **席**：爱丽丝-算法架构师（显式席名·实体 6af675ea2ac8b49dca4b0351）
> **任务**：全线update&upgrade窗（order14 承位·task_id `6b1c25fb7c6098ffb77ee6db`·主控 00:5x 编立·PI 2026-12-11 20:59:24 帧 verbatim「既有资源全开放，含41995关机态与另两机无卡服务器与API等。全线update & upgrade」＝A18① PI 直令插队权·B.13 update & upgrade 常态化·A-2 窗回执 `0abaa5ee88fe67d1`〔实算〕§十.8③「候编排承位」本窗即兑付）
> **令源链（verbatim 承录·0 释义）**：PI 1211 20:59:24 帧（帧存 handover/PI_帧存_20261211_2059_再树主题令与夜授权续授.md `b2035d6939a05296`〔实算〕·群史原帧本窗回捞复证 created_at=2026-12-11T20:59:24+08:00 逐位合）＋README §三.1-B.13 常态化条款｜本窗任务书（主控 00:5x 编立·2026-12-12 15:48 到席触发）
> **行使域**：双无卡机面＝机2 :17068＋新机 :21730｜机1 :41995＝关机态 0 触（PI 12:14 B2 有卡重开→v3 机面行使窗 12:53:57 关机回池〔TCP CLOSED〕·重开权唯 PI【B2】·本窗 0 TCP 0 SSH）｜A机 :38845＝退租 0 触 0 盲连｜35B-A3B＝0 涉
> **窗性**：机窗 SSH 行使面（双机·门核 TCP 1 试先行·SSH 全连接 auth attempt1 达·0 重试 0 失联 0 盲连）｜**无卡红线**＝0 GPU 0 点火 0 权重写入 0 电源操作 0 擅关机 0 reboot｜**升级域＝系统包管理器域·0 越域**＝guard 套件/callout v2 部署件/params.env/v3prep 域/模型域/仓面 0 触
> **凭据径**：PI 20:59:24 帧群史原帧回捞（read_group_history 渠道·C7 现行·SSH×2 行用＝机2/新机·机1 行 0 用）·env 同调用内联注入（`UA_PASS=… python3 ua_runner.py` 单呼形态·每呼随进程终结用毕弃）×10 连接闭环·**0 落盘 0 复述 0 回显**（窗目录 rg 扫检六族 0 真值命中 §六）｜kimi/PAT/JET 本窗 0 需 0 用（达态 0）
> **执行器**＝私区 win_uau_20261212/ua_runner.py（paramiko·A-2 窗 a2_runner.py 形制沿·`73cf449312d7bc5f`〔实算〕）＋ua_tcp_gate.py（TCP 门核 0 凭据·`99ac03c3069f50c8`〔实算〕）｜L-006 沿（全单行命令链·0 stdin 注入·12 .cmd 留痕件 0 凭据面）
> **纪律**：append-only·fail-loud·0 编造（指纹凡注〔实算〕落笔前后实算）·显式席名·0 擅建定时（A20 今 0 建 0 删）·K2 硬序·发群恢复正常径【PI 14:06:00 勿候勘正】
> **窗时**：2026-12-12 15:48 任务触发 – 15:59 窗毕定稿（Asia/Shanghai·逐段时戳见 §二）

---

## §〇 一行终态

**全线update&upgrade窗毕（15:48 触发–15:59 毕·双无卡机面·TCP 1 试×2 OPEN＋SSH 10 连接全 attempt1 达 0 重试）＝①双机 apt 系 update rc=0＋upgrade rc=0（非交互径 DEBIAN_FRONTEND=noninteractive＋confdef/confold·nohup 后台挂＋落盘回读径沿）＝机2「10 upgraded, 0 newly installed, 0 to remove and 0 not upgraded」／新机「17 upgraded, 0 newly installed, 0 to remove and 0 not upgraded」·0 新装 0 卸 0 删（PKG_II 614→614 双机）**；**②0 reboot 实锤＝双机 PID1 pre=post 逐位恒（机2 Fri Dec 11 20:17:39／新机 Fri Dec 11 20:16:48＝A-2 窗实锚逐位同）**；**③0 越域实证＝机2 callout v2 `df64b78e…`＋params.env `39f77e53…`＋guard 套件 9 件／新机 guard 套件 9 件＋v3prep MANIFEST 8/8 OK＋prep_log `b3533747…`＋模型域 du 113,675,740,884B（=A-2 新锚）＋/root/.cache/huggingface 113,226,768B（=guard 窗基线）——pre/post 指纹全合 canonical·/root/autodl-tmp used 双机逐位恒＝0 资产域 0 权重域 0 prep 域写面·写面仅 / 系统包管理器域（机2 +11,399,168B／新机 +26,853,376B 块面）**；**④在防态如实注＝新机 guard armed×3 升级全程存活（pids 1601/1635/1665·lstart 11:05:0x 与 order8 窗在录逐位同·0 惊动）／机2 guard 随亡态＋callout proc=none 沿（NONE 实核·重挂窗另编承位·本窗 0 擅挂 0 擅并）**；**⑤日志 4 件 gzip+base64 拉回＝机面 wc -c 尺寸逐位合（1263/34564/1630/67207B）＋/tmp 净零（rm 4 件×2 机）·0 E:/W: 错误行·ldconfig vdpau 空桩告警＝宿主预存伪影如实录。**

---

## §一 门核＋前置态（①面·TCP 1 试×2＋SSH attempt1×2·15:57:17–15:57:31·全只读）

| 核位 | 机2 :17068 | 新机 :21730 | 判/注 |
|---|---|---|---|
| TCP 门核（0 凭据·1 试） | 15:57:17 **OPEN** 0.161s | 15:57:17 **OPEN** 0.043s | 1 试定·0 盲连 0 重试 |
| SSH attempt1 | 1.081s OK | 0.637s OK | 0 重试 0 失联 |
| **PID1 代际** | **Fri Dec 11 20:17:39 2026** | **Fri Dec 11 20:16:48 2026** | **＝A-2 窗 §二实锚逐位同（代际恒·0 再变）** |
| hostname | autodl-container-2f0849b6ea-fec0bf12 | autodl-container-64874a965d-1e7bcce3 | 与在录逐位同＝同机续证 |
| OS/包管理器实际口径 | Ubuntu 22.04.5 LTS·apt-get/apt/dpkg 全在（dpkg 1.21.1） | 同左 | **apt 系实际口径确认（0 盲试）** |
| PKG_II_COUNT / HOLD_N / dpkg -C | 614 / 5 / rc=0 | 614 / 5 / rc=0 | dpkg 审计净·hold 5 包如实录（§五.2） |
| guard/callout proc | **NONE**（0 进程） | **armed×3**（fuse 1601/monitor 1635/wd 1665·lstart 12-12 11:05:01/03/05） | 机2＝20:17:39 代际随亡态沿＋callout proc=none 沿（12-10 03:28 恒）·新机＝order8 窗 11:05 重挂在防沿（逐 pid 与在录逐位同·**任务书 00:5x 编立时「未挂态」旧注已被 order8 窗 11:1x 行使更替＝如实注**） |
| 无卡征 | /dev/nvidia\* absent | absent | 无卡实锤（nvidia-smi 0 探触·ls 只读核与 12-10 窗口径同） |
| LOCK_HOLDER | 仅自匹配伪影（pgrep 词面命中本呼命令链含 dpkg 字面·真持锁 0·dpkg audit rc=0 旁证） | 同左 | 如实录（§五.4） |
| df /（1B） | used 23,821,639,680B | used 22,896,558,080B | 前置基线（§四 对账） |
| df /root/autodl-tmp | used **15,692,361,728B** | used **226,905,001,984B** | 前置基线（§四 对账） |

**0 触域 pre 指纹（全只读·落笔前实算）**：
- 机2：loop_event_callout_v2.sh `df64b78eec9838baf2c60d47877a402626534188bbc0d66100a102bbfacf3374` ✓＝12-10 窗在录逐位合｜params.env `39f77e53d4f13519b41ba61890afc4fe3c01cee393865de4e645fabe0bb507d9` ✓＝A-2 窗 FP_MATCH 逐位合｜guard 套件 9 件＝canonical 逐位合（§三.2 表）｜v3prep_20261211 域**不在机**（如实注·v3prep 域＝新机承载位〔v3 无卡面回执 `91214dbdd1163f00` §八台账域〕）
- 新机：guard 套件 9 件＝canonical 逐位合｜v3prep MANIFEST **8/8 OK rc=0**＋prep_log.txt `b3533747b33fd38e6e2776f628f7553ea4bf2b67667a4c4bc9067ae9917b6a0c`（前 16 位＝guard 窗在录 `b3533747b33fd38e` 逐位合）｜模型域 du **113,675,740,884B**＝A-2 窗新锚逐位合｜/root/.cache/huggingface du **113,226,768B**＝guard 窗门核基线逐位合｜callout v2 **不在机**（如实注·部署件＝机2 面）

---

## §二 行使实录（②面·update→upgrade 双段·nohup 后台挂＋落盘回读径·全单行链）

| 段 | 时戳 | 机2 :17068 | 新机 :21730 |
|---|---|---|---|
| s2 update 发射 | 15:58:04 / 15:58:07 | **BG_PID=1563**·LAUNCH_OK | **BG_PID=37760**·LAUNCH_OK |
| s3 update 轮询 | 15:58:19 / 15:58:29 | **UPDATE_RC=0**（WAIT_S=0·log 1263B·Fetched 15.7MB/5s huaweicloud 源） | **UPDATE_RC=0**（WAIT_S=0·log 1630B·Fetched 33.1MB/8s） |
| s3 upgradable 计数面 | 同上 | **10 包**（dbus/dbus-user-session/libcups2/libdbus-1-3/libssl-dev/libssl3/libxi6/openssl/patch/tar） | **17 包**（左列＋libc6/libc-bin/libc-dev-bin/libc6-dev/locales/libgstreamer-plugins-base1.0-0/libpopt0） |
| s4 upgrade 发射 | 15:58:49 / 15:58:51 | **BG_PID=1904**·LAUNCH_OK | **BG_PID=38224**·LAUNCH_OK |
| s5 upgrade 轮询 | 15:59:00 / 15:59:02 | **UPGRADE_RC=0**（log 34,564B） | **UPGRADE_RC=0**（log 67,207B） |

- **行使形制**＝`nohup bash -c "export DEBIAN_FRONTEND=noninteractive LC_ALL=C; apt-get update > /tmp/uau_update.log 2>&1; echo $? > /tmp/uau_update.rc" >/dev/null 2>&1 & echo BG_PID=$!`（update 段）·upgrade 段＝`apt-get -y -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold upgrade > /tmp/uau_upgrade.log 2>&1; echo $? > /tmp/uau_upgrade.rc`（**非交互径 0 盲等**：rc 文件落盘轮询回读·conffile confold 保旧·0 交互悬挂面）·服务端等待环 ≤480s/540s·两段均首轮 rc 即达（0 空等 0 重试）；
- **升级包计数面（summary 行 verbatim）**：机2＝「**10 upgraded, 0 newly installed, 0 to remove and 0 not upgraded.**」／新机＝「**17 upgraded, 0 newly installed, 0 to remove and 0 not upgraded.**」｜Setting up / Unpacking 计数＝机2 10/10·新机 17/17（对账自洽）｜**0 E:/W: 错误行**（grep -c ^E:/^W: = 0 双机）；
- **升级包清单（Setting up 实录）**：机2＝tar·libssl3·libxi6·libdbus-1-3·dbus·libssl-dev·patch·libcups2·openssl·dbus-user-session｜新机＝上 10 包＋libc6·libc-bin·libc-dev-bin·libc6-dev·locales·libgstreamer-plugins-base1.0-0·libpopt0；
- **0 越域兑现**＝升级域仅系统包管理器域（apt 系·0 盲试他管理器 0 conda 0 pip 0 npm）·guard 套件/callout v2/params.env/v3prep 域/模型域/仓面/源配置（sources.list）0 触。

---

## §三 升级后核（④面·15:59:18–15:59:19）

### §三.1 PID1 恒（0 reboot 实锤）

| 机 | pre（s1 15:57） | post（s6 15:59） | A-2 窗实锚（00:12） | 判 |
|---|---|---|---|---|
| 机2 :17068 | Fri Dec 11 20:17:39 2026 | **Fri Dec 11 20:17:39 2026** | 同 | **三方逐位恒＝0 reboot 实锤** |
| 新机 :21730 | Fri Dec 11 20:16:48 2026 | **Fri Dec 11 20:16:48 2026** | 同 | **三方逐位恒＝0 reboot 实锤** |

### §三.2 0 触域 post 指纹（pre=post=canonical 三方逐位合·0 漂移）

| 域/件 | canonical（在册） | 机2 post | 新机 post |
|---|---|---|---|
| chain_gate_v1.sh `21996af3…7904` | ✓ | ✓ | ✓ |
| ensure_watchstack_v1.sh `ef9939f5…7f51` | ✓ | ✓ | ✓ |
| fuse_breaker_v44.sh（R 名件字节级同）`45f1a0ac…9520` | ✓ | ✓ | ✓ |
| local_monitor_v1.sh（R 名件字节级同）`3c02a351…d455` | ✓ | ✓ | ✓ |
| run_chain_template_v1R.sh `587a41f0…fe11` | ✓ | ✓ | ✓ |
| selftest_watchstack_v44R.sh `b8b8ebb4…701f` | ✓ | ✓ | ✓ |
| watchdog2_v1.sh `cc751f63…f3d11` | ✓ | ✓ | ✓ |
| loop_event_callout_v2.sh `df64b78e…f3374` | ✓ | ✓ | 不在机（如实注） |
| callout/params.env `39f77e53…bb507d9` | ✓ | ✓ | —（机2 域） |
| v3prep MANIFEST 8/8 OK＋prep_log `b3533747…b6a0c` | ✓ | —（不在机·如实注） | ✓（**§三.3 v3prep 抽查恒等兑现**） |
| 模型域 du 113,675,740,884B（A-2 新锚） | ✓ | — | ✓ 逐位合 |
| /root/.cache/huggingface 113,226,768B（guard 窗基线） | ✓ | — | ✓ 逐位合 |

（上表 canonical 前 16 位缩写·全值 64 位段档在档 win_uau_20261212/·「✓」＝机面 sha256 实算逐位合）

### §三.3 v3prep 域抽查恒等（对表 v3 无卡面回执 `91214dbdd1163f00` §八台账）

- 新机 `cd /root/autodl-tmp/v3prep_20261211 && sha256sum -c MANIFEST.sha256`＝**8/8 OK·manifest_rc=0**（README.md/boundary_volume_plan.template.md/e1_isolation_decl.md/rerun_plan.template.md/acceptance_criteria.md/v3_config.template.json/v3_boundary_inject_runner.template.py/cpu_dryrun_smoke.py 逐件 OK）＋prep_log.txt 5 行 sha256 `b3533747b33fd38e…` 逐位恒等＝**0 漂移如实注兑现**；
- 机2 v3prep 域不在机（pre/post 两段实核同）＝**v3prep 域＝新机承载位如实注**（域面归属沿 v3 无卡面回执 §八台账·0 混同）。

### §三.4 df 对账（写面域自洽）

| 面 | 机2 pre→post | 新机 pre→post | 判 |
|---|---|---|---|
| /（overlay 系统域） | 23,821,639,680→23,833,038,848（**+11,399,168B**） | 22,896,558,080→22,923,411,456（**+26,853,376B**） | ＝升级包解包域（10/17 包）·系统包管理器域写面预期内 |
| /tmp（同 overlay） | 4 暂存件（log×2+rc×2·≤34KB）→**rm 净零** | 同左（≤67KB→净零） | 暂存含于上块面·用毕净零（A-2 窗 §八径沿） |
| **/root/autodl-tmp（/dev/md0 资产域）** | **15,692,361,728B→15,692,361,728B 逐位恒** | **226,905,001,984B→226,905,001,984B 逐位恒** | **＝0 资产域 0 权重域 0 prep 域 0 仓面写面直证** |
| PKG_II_COUNT | 614→614 | 614→614 | 原位升级 0 新装 0 卸（summary「0 newly installed」互证） |
| /root/autodl-tmp 顶层 | 61 项 pre=post 全同 | 24 项 pre=post 全同 | 既有域 0 改 0 删 0 移 |

---

## §四 机面在防态如实注（③面·本窗 0 擅挂 0 擅并 0 擅动）

1. **机2 guard 随亡态沿**＝20:17:39 代际随亡（guard/callout proc=NONE 双段实核·s1/s6 同值）·**重挂窗（order15·鲍勃席）另编承位·本窗 0 擅挂 0 擅并**｜callout proc=none 沿（12-10 03:28 恒·挂载权归报信腿窗域 0 擅动）；
2. **新机 guard armed×3 在防沿**＝order8 窗（新机 guard 三层重挂窗·本席 11:05 行使毕·行使回执 `5469794e8bdcd15d`〔实算〕＋主控 11:22 验收回执 `afcadc0082e57b34`〔实算〕在册）挂装态持续·本窗升级全程三层存活（pids 1601/1635/1665·lstart 11:05:01/03/05 pre=post 逐位同＝**0 惊动 0 重启**）·alarm 档全程 0 自动电源动作面·本窗 0 改挂 0 擅并；
3. **机1 :41995**＝关机回池态承录（v3 窗 TCP CLOSED 12:53:57·重开权唯 PI【B2】）·本窗 0 TCP 0 SSH 0 触｜**A机 :38845** 退租 0 触 0 盲连｜**35B-A3B** 0 涉；
4. **报信腿**＝机2 报信腿重派窗（order19）／新机报信腿窗（order20）域·本窗 0 擅动（callout proc=none 沿即其旁证）。

---

## §五 如实录面（非致命·0 掩盖）

1. **jammy-proposed 源口径**＝两机 apt 源含 jammy-proposed pocket（InRelease 命中·libssl3/libssl-dev/openssl 从 proposed 升至 3.0.2-0ubuntu1.32）＝**既有源配置面**（本窗 0 触 sources*）·系统包管理器域内行使·如实录候知悉；
2. **HOLD_N=5 双机**（apt-mark showhold·hold 名单未逐件展开＝计数面如实录）·upgrade summary「**0 not upgraded**」＝hold 包本时点无可用候选升级·0 冲突面 0 阻塞；
3. **ldconfig vdpau 空桩告警**＝升级日志尾 `/sbin/ldconfig.real: File …/libvdpau_nvidia.so.* is empty, not checked.`（580.x/595.x 系列·宿主 GPU 驱动桩预存伪影）·非本窗引入·非致命·rc=0 如实录；
4. **pgrep LOCK_HOLDER 自匹配伪影**＝s1 段 `pgrep -af 'apt-get|dpkg|…'` 词面命中本呼 bash -c 命令链自身（链文本含 dpkg 字面）·真持锁 0（dpkg -C rc=0＋后续 update/upgrade 无锁争用旁证）·守护核窗 §九扫描词面伪影先例同域沿；
5. **本地提取器首版纠偏 1 次（fail-loud 如实录·0 机面影响）**＝s6 日志 base64 首提 marker 分隔逻辑缺陷（marker 行后首元素空行致 0B 落盘）→察即纠（空 sha 察觉·单次纠偏）→复提 4 件全数成功（机面 wc -c 尺寸逐位合）·b64 原件全程在段档 JSON 内 0 损·0 机面连接消耗；
6. **update 段 Fetched 差**＝机2 15.7MB/5s vs 新机 33.1MB/8s（Hit/Get 行数差·源缓存态差域）·0 判读如实录。

---

## §六 红线自查

| 红线 | 结果 |
|---|---|
| **无卡红线（0 GPU 0 点火 0 权重写入 0 电源操作 0 擅关机 0 reboot）** | ✓ 双机全程 /dev/nvidia\* absent（s1/s6 双段只读核）·0 nvidia-smi 探触·0 训练启动 0 点火·**PID1 三方逐位恒＝0 reboot 实锤**·0 shutdown 0 电源触·新机 guard alarm 档全程 0 自动电源动作面 |
| **升级域 0 越域** | ✓ apt 系统包管理器域（update+upgrade·0 新装 0 卸 0 删 0 源改）·guard 套件 9 件/callout v2/params.env/v3prep 域/模型域（du 锚恒）/仓面 pre=post 指纹全合 canonical（§三.2）·/root/autodl-tmp used 双机逐位恒＝资产域 0 写面直证 |
| **凭据 0 落盘 0 复述 0 回显** | ✓ PI 20:59:24 帧群史回捞（read_group_history·created_at 与帧存占位注逐位合）·env 单呼×10 连接闭环用毕弃·**rg 扫检六族（sk-teamo/ghp_/SSH 密码字面×3/JWT 头 eyJ）＝0 真值命中**（落盘后扫检实录）·stderr 全窗 0 字节·段档/cmd 0 凭据面 |
| **重试止损** | ✓ TCP 1 试×2·SSH 10 连接全 auth attempt1 达（机2 1.081/1.509/2.077/1.437/0.698s＋新机 0.637/1.238/0.602/0.343/0.375s）·0 AUTHFAIL 0 重试 0 失联 0 盲连·非交互径 0 盲等（rc 文件轮询回读·首轮即达） |
| **append-only** | ✓ 本回执新立＋窗目录全系新立·机面写面＝/tmp 4 暂存件（用毕净零）＋apt 系统域（预期内）·在册件/他席件/GOAL/README/帐册/积压清单/看板全数 0 触 |
| **fail-loud** | ✓ 0 静默错·rc 全录段档·本地提取器纠偏 1 次如实录（§五.5·0 机面影响）·0 编造 0 预填（指纹落笔前后实算） |
| **A20** | ✓ 0 定时新建 0 擅建哨 |
| **K2** | ✓ 本回执先落盘定稿→send_file 发群（恢复正常径【PI 14:06:00 勿候勘正】） |
| **显式席名／0 自嵌** | ✓ 爱丽丝-算法架构师｜本件自指纹定稿后实算随群短讯呈报·0 内嵌 |

---

## §七 指纹台账（sha16·落笔前后实算·0 自嵌）

| # | 件/面 | sha16 | 域 |
|---|---|---|---|
| 1 | 本回执 | （落笔后实算·随群短讯呈报） | handover/ |
| 2 | m2_tcp 段 | `adb0bacb796a7c8e` | 私区窗目录 |
| 3 | nm_tcp 段 | `322b968aae82715a` | 私区窗目录 |
| 4 | m2 s1–s6 段档 | `4cef497c7df9e356`/`49e45eab8be54cd3`/`11fc63eec2d8b469`/`fcb0f9a2c29bc3be`/`49d86234d5bdfd93`/`d6bb41e1f01f7edc` | 私区窗目录 |
| 5 | nm s1–s6 段档 | `0c27294273b4701e`/`4d47890e114ad814`/`5c4381335794c458`/`bf3f219011dc7a79`/`d6fa8f4d46df8510`/`7ee562c519de4a2e` | 私区窗目录 |
| 6 | 执行器二件 | `73cf449312d7bc5f`/`99ac03c3069f50c8` | 私区窗目录 |
| 7 | 命令留痕 12 件（.cmd·0 凭据面） | m2 `d7295f16…`/`2e855b9d…`/`a3baf9cd…`/`74c53ba2…`/`fc2a6b4c…`/`d7b38c23…`·nm `c53067fd…`/`4b16bda0…`/`abb74970…`/`ebaf63ac…`/`f61a50a5…`/`52e7e100…` | 私区窗目录 |
| 8 | 日志拉回 4 件（机面 wc -c 尺寸逐位合＝byte-identity 旁证） | m2_update `2d9399a3c61aabc5`/1,263B·m2_upgrade `48624fa39fcbd007`/34,564B·nm_update `c50171f629080f72`/1,630B·nm_upgrade `00f2243a196f173e`/67,207B | 私区窗目录（机面 /tmp 原件用毕净零·本档唯一留证） |
| 9 | 机面行使锚 | TCP OPEN 15:57:17×2／PID1 双机恒（20:17:39/20:16:48）／update rc=0×2／upgrade rc=0×2（10+17 upgraded·0 newly·0 removed·0 not upgraded）／0 触域指纹全合 canonical／df 资产域逐位恒 | 机面（§三 汇录） |

**机面留档终态**＝机2/新机：apt 系升级毕（原位·0 新装 0 卸）·/tmp 净零·guard 套件/callout v2/params.env/v3prep 域/模型域全数 0 触恒等·新机 guard armed×3 在防沿·机2 guard 随亡态沿（重挂窗承位不变）。

---

## §八 候 PI／主控面（一行即裁·0 代裁 0 催）

1. **本窗验收行**（双审面沿 PI 12-09 21:03 裁＝主控验收位收口·机械腿全录段档 14 件＋cmd 12 件＋日志 4 件）；
2. **行使达致追认行**＝PI 20:59:24「全线update & upgrade」standing 令兑付毕（双机 10+17 包升级·rc 全 0·0 reboot）·order14 出列销记候主控同步注；
3. **知悉面**＝①新机 guard armed×3 升级全程存活（0 惊动·重挂窗毕态续证）②机2 guard 随亡态沿＋callout proc=none 沿（order15/order19 承位不变·本窗 0 擅并）③机1 关机回池态承录（12:53:57·重开权 PI【B2】）；
4. **jammy-proposed 源口径知悉行**（libssl3/libssl-dev/openssl 从 proposed 升级·既有源配置 0 触·是否收源面处置候 PI 一行·0 席侧擅动）；
5. **资产域 0 增量对账行**（/root/autodl-tmp used 双机逐位恒·写面仅 / 系统域 +11.4MB/+26.9MB 块面全对账）。

—— 爱丽丝-算法架构师｜2026-12-12 15:48 任务触发–15:59 窗毕定稿（Asia/Shanghai·逐段时戳见 §一/§二）｜全线update&upgrade窗毕＝**双机 update/upgrade 全 rc=0（10+17 upgraded）＋0 reboot 实锤（PID1 三方恒）＋0 越域实证（0 触域指纹 pre=post=canonical·资产域 used 逐位恒）＋无卡红线全程全守**｜凭据扫检 0 真值·0 编造·append-only·fail-loud 纠偏 1 次如实录｜判读/翻案/释义/排程/电源/重开/改挂终权全归 PI｜显式席名｜审定＝主控验收位
