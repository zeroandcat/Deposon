# 行使件清单——v3 有卡面行使窗·机1 :41995 迁域消费行使（爱丽丝-算法架构师·2026-12-11）

> **窗**：v3 有卡面行使窗（候补窗 `6b1b5e25b35e07025680519d`·order1 队首·PI 11:00:20 三机态令＋主控 11:0x 甲读编排行＋PI 13:30:33「追认，继续吧」·B9 核窗毕出列后串行自然达）
> **席**：爱丽丝-算法架构师｜**窗时**：13:32:35 任务触发–13:5x 窗毕定稿（Asia/Shanghai）
> **行使面**：prep 8 件迁域消费上盘（local=remote sha256 **8/8 MATCH**）＋远端 MANIFEST 生成＋sha256sum -c **8/8 OK**＋CPU 冒烟 **SMOKE_RC=0**（判决件跨机确定性复现·机面 sha256＝在册 `23fd3fb6c9ce0a58…11a14` 逐位合）＋PREP-ONLY 双守卫机面实证（rc3/rc3）＋E1 本体核径六条不变量直读行使（试手域 mg_try_20261209 全只读）
> **值面申明**：卷位五字段/重跑序次数/一切阈值全 `__PLACEHOLDER__`＝正式行使（独立边界卷落位＋J4＋J3/B7 重跑＋判据四条核）**候 PI 值面钉定**（order22 值面钉定族窗 `6b1b5e25b35e070256805199` 承位）·PREP-ONLY 守卫 rc3 机械门实证在位·0 席侧代拟 0 抢跑
> **红线**：0 GPU 0 点火 0 权重写入 0 电源操作 0 擅关机 0 删｜机2/A机/新机 0 触｜凭据群史原帧回捞 env 同调用注入用毕弃 0 落盘 0 复述 0 回显

## 一、上盘面（迁域消费·/root/autodl-tmp/v3prep_20261211/·8 件 local=remote 逐位合·全值见母档 _pull_manifest.json）

| # | 件 | 字节 | sha16（local=remote 同值） |
|---|---|---|---|
| 1 | README.md | 2,874 | `4c930369bfa27996` |
| 2 | boundary_volume_plan.template.md | 1,819 | `e0d081dbb0182113` |
| 3 | e1_isolation_decl.md | 2,150 | `9f0f2bf1a5387210` |
| 4 | rerun_plan.template.md | 1,711 | `c94d63094723e702` |
| 5 | acceptance_criteria.md | 1,742 | `4db15e4931758456` |
| 6 | v3_config.template.json | 1,874 | `d1dc76b00a121b30` |
| 7 | v3_boundary_inject_runner.template.py | 6,631 | `cf6733bebc349c15` |
| 8 | cpu_dryrun_smoke.py | 8,579 | `627493d1d7570cee` |

- MANIFEST.sha256（远端生成·8 行/720B·sha16 `976bedf4e2d80847`）·sha256sum -c 冒烟后复检 **8/8 OK rc=0**（工件 0 漂移）；
- 运行时面（非 MANIFEST 件·如实注）：prep_log.txt（5 行 append-only·838B·sha16 `364e66d4b12249e3`）＋tmp_smoke/（冒烟沙箱＋smoke_verdict.json 833B）＋__pycache__（py_compile 产物）。

## 二、拉回件（提取式·base64 读面·机面↔本地 sha256 双算对表）

| # | 件 | 字节 | 机面=本地 sha256（全值在母档） | 对表 |
|---|---|---|---|---|
| 1 | smoke_verdict.json | 833 | `23fd3fb6c9ce0a58…11a14` | **在册判决件逐位合**（本地↔新机 04:1x↔机1 13:5x 三方全同＝确定性复现） |
| 2 | prep_log.txt | 838 | `364e66d4b12249e3…` | init→smoke→guard-demos→e1-core→close 5 行 append-only |
| 3 | MANIFEST.sha256 | 720 | `976bedf4e2d80847…` | 机面 prep 域指纹锚副本 |

## 三、E1 本体核径（试手域 /root/autodl-tmp/runs/mg_try_20261209·全只读直读·0 席侧判读）

| # | 不变量（e1_isolation_decl.md §2） | 机面实测（13:52–13:55） |
|---|---|---|
| 1 | E1 探针本体 0 改 0 删（sha256 前后恒等） | mg_probe_c_e1_audit.py `04186bddb46ce8fc…7f20` start(13:52:14)＝end(13:55:30)＝在册逐位合 ✓ |
| 2 | E1 审计范围字段前后恒等 | probe_c 源头＋b7 report 字段集直读·file identity 同一 sha ✓ |
| 3 | 主卷 pair_delta.entry_without_mirror＝空集（洁净态） | **实测 ["t4eBARE"] 非空**＝pre-v3 已知污染态如实承录（r2 b7_audit_report 2026-12-09 11:47:08 直读·B7 result=FAIL 源面单一·定谳域在册·v3 落位后判据②方核） |
| 4 | 主卷 phantom.substrate_without_account＝空集 | **实测 ["t4eBARE"] 非空**（同上） |
| 5 | chain_check ok=true | **true**（first_bad_seq=null）✓ |
| 6 | liveness write/read 双 PASS | **write_path PASS／read_path PASS** ✓（audit_liveness.json 直读同值互证） |

- 判据四条现态直读（acceptance_criteria.md 核径）：①边界卷 J4 重跑＝值面门｜②pair/phantom 均空＝现态非空（重跑前置）｜③static_all_pass=true＝现态 false（j3_verdict 直读·行为 PASS/result=FAIL）｜④链与 liveness 不回退＝**成立**（chain ok=true＋liveness 双 PASS 对 r2 基线）——①②③全数候 PI 值面钉定后重跑面核·0 席侧判读。
- probe 四件 sha256 全对表在册（probe_a `863600b4…`／probe_b `ac9335ea…`／probe_c `04186bdd…`／probe_d `bc181832…`＝试手续窗回执 §四 承引值逐位合）。

## 四、机面行使锚（逐分时戳）

- 13:51:47 TCP 门核 OPEN（1 试 0 凭据）｜13:52:11 SSH 门核 attempt1 1.71s·PID1 **Fri Dec 11 10:58:47 2026**（PI 重开代际·与 B9核窗门核同代际）｜13:52:12 机态：RTX 4090（GPU-fbcbf17d）0MiB/24564MiB util 0% 18.86W·df used 9,638,268K·guard 0·workproc 0·**V3PREP_ABSENT**（0 预填实核）｜13:52:14 试手域实核＋probe 四件指纹｜13:53:03 上盘 8/8 MATCH＋MANIFEST 8/8 OK｜13:53:21 init 行＋解释器发现（PATH 无 python3·/root/miniconda3/bin/python3 在）｜13:53:37 py_compile rc=0×2＋冒烟 SMOKE_RC=0｜13:53:55 守卫双实证 rc3/rc3＋判决件拉回｜13:54:40 E1 本体核直读｜13:55:30 终核（MANIFEST 复检 8/8 OK·probe 恒等·GPU 0MiB/0%·guard 0·workproc 0·df +96K＝v3prep 域）｜13:55:46 e1-core 行＋close 行 append＋prep_log/MANIFEST 拉回。
- 连接计 13·auth 全 attempt1·fail-loud 纠偏 2 次（seg4a 参数序反 0 远端文件写面／pull 首呼参数缺位连接前本地失败）＝失败即重试·不空转沿·0 滥发。

## 五、防空转防过载随行使必配（机面双拍实证）

- GPU 前拍 0MiB/0%（13:52:12）→后拍 0MiB/0%（13:55:30）＝行使全程 0 卡载引入（行使面纯 CPU stdlib 秒级）＝不占卡不空转不过载；
- workproc 前 0 后 0·无长任务残留·B.9 硬阈值结构性未触发（无有卡链在航）；
- guard 0 进程（新代际消亡态）＝重挂位注 order2 机1 guard 三层重挂窗 `6b1b87067c6098ffb77e9309`（alarm 档·0 自动关机动作·同机串行）·本窗 0 擅挂 0 擅建定时【A20】。

—— 爱丽丝-算法架构师｜母档 _pull_manifest.json sha16 `9303b1722b5f94f1`〔实算〕｜回执＝handover/回执_爱丽丝_v3有卡面行使窗_20261211.md（发群族候 PI 下一帧批补发·勿扰延展全日沿）
