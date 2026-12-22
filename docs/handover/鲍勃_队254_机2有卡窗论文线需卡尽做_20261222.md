# 鲍勃_队254_机2有卡窗论文线需卡尽做_20261222（队254·K1·第 354 例）

> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7·显式席名署名·实验执行/读数拉回/卡时审计席·点火/调序/留机＝席侧自择理由如实录〔A.47〕·判读定谳归主控验收位〔A.45〕·追认攒批·PI 一行可翻〔A.46〕）｜窗＝队254 机2(:17068) 有卡窗·论文线需卡实验尽做窗·第 354 例｜接令 2026-12-22T08:33:34+08:00｜窗域＝`agents/6af676c5ba1be9017e5fe8c7/win_gpu254_20261222/`（q/01–21 逐条命令与输出·MANIFEST.sha256）｜K1 草案＝本件（窗内一次成稿·机面窗终稿硬时限内落盘·落盘后仅 append 终稿段）。

**令源 verbatim**＝PI 2026-12-22 08:21:34 输入帧「17068已有卡重启，41995已无卡重启，卡时可遇不可求，论文线需要的应做尽做，继续在辅助下完善与预注测」·主控钉定（语意即真意直行使〔A.1〕）＝机2 有卡→论文线需卡实验本窗尽做〔A.52〕；机1 本窗 0 触；「辅助」＝dsh/kimi 供裁辅助位〔A.40/A.45〕；「预注测」＝预注册测试·需改判据/种子/阈值处本窗 0 现改＝归队255。机位＝机2 属 0.6B/4B 论文支撑主实验域〔A.58〕。

## 一行结论
**窗完成（部分达致·如实注）**＝连机达（TCP 1 试→SSH 唯一 1 次认证·0 AUTHFAIL）→守护四层补挂 armed→**候选 b 幻肢修订② 点火达**（rc=1·J7_phantom_face_triggered=true·wall 58.9 s·pin_drift=[]）＋**候选 e 未验证项 1/2/3 的机2 GPU 域补测达**（开源包布局 MVP-V1 全链路 rc=0·G1/G2 CE 与队152/队219 跨机同值·wall 13.6 s）→候选 a①（A4@S=100）＝**按 runner 定义与 S 无关＝0 需卡·两读呈主控**·a②（S=3 冒烟锚）＝**本窗 MVP 读数可作复跑候选·是否满足预注册行归主控判读**→候选 c＝在档读数可答 0 需卡→候选 d/e 余项＝缺在档包/属新机域＝如实列候选 0 现造→项毕关机直证（08:42:21·refused ×5）。dsh/kimi 辅助位本窗 **0 呼**（两项可燃包在档且指纹合·0 适配即燃·无拿不准适配面需供裁；候选 a 的释义两义位＝0 席断·直接呈主控）。卡时＝**1420 s≈0.86 元**（实用 73 s／空转 1347 s·开机→接令 912 s≈0.55 元为最大段）。

## 二｜实锚表〔实锚·机上 date〕
| 项 | 值 | 溯源 |
|---|---|---|
| TCP | OPEN port=17068（本地钟 08:33:49·rtt 101 ms·1 试即止） | `m254.py tcp` |
| 凭据径 | 帧存件 `6d073f19499cc452`（脚本内 sha 门）17068 段命令行下一行原值·自核 len=32／首字符标点 False／ok=True·**0 打印值 0 argv 0 落盘** | serve.log（仅长度/布尔） |
| SSH | AUTH_TRY_1→SSH_OK（本地钟 08:33:53）·**唯一 1 次认证** | serve.log |
| PID1 | `Tue Dec 22 08:18:41 2026`（先于 PI 08:21:34 帧 173 s）→硬帽 10:18:41；点火时余量 6093 s（幻肢·需 ≥1500） | q/01·fire214/logs/wrapper.log |
| GPU | NVIDIA GeForce RTX 4090·24564 MiB·接入时 1 MiB/0% | q/01 |
| cgroup | cpu.max 1600000/100000（16 核）·memory.max 128849018880（120 GiB）·load 6.75 | q/01 |
| df | /root/autodl-tmp 87G·余 33G·63%；/ 余 5.7G | q/01 |
| 模型档先核〔PI 2337〕 | `/root/autodl-tmp/models/Qwen3-0.6B/model.safetensors` sha16 `f47f71177f32bcd1`＝钉定值·**0 下载**〔PI 2332〕 | q/04 |
| torch | 2.7.0+cu128·cuda True（premod172 env source 后） | q/04 |
| 在位读数/随盘族 | fire212_20261221（n20·ledger exit done 12-21 14:37:47·readings 18 件在位）／fire210（P1）／contrast233/238/245 域在位·**0 删 0 改**〔A.55〕；机上既有 pt 本窗新增 0 删（跑后核 work_cell181/a55、fire210、fire212/a55 三域 12-22 08:18 后变动 0 件） | q/03·q/21 |
| premod172 | bundle 在位（env 可 source·torch cuda True）；BUNDLE_MANIFEST 22 件逐核本窗未重做（沿队219/队224 在册核·如实注） | q/04 |
| 两本指纹〔实算〕 | 窗始＝窗末 GOAL `b486efe4faf018c7`/91 行＋README `30905509bde3803f`/135 行同值＝**两本 0 触** | 窗始/窗末 sha256sum |

## 三｜守护态
- 挂前＝重启后**四腿 0 现存**（ps 0 命中·crontab 0 行）；fuse 域留旧 ARMED 旗（12-21 代际）。
- 套件核＝guard176 patched MANIFEST `5685cd80d3871947` 合；本地四件 sha16＝ensure `30afadad79d19585`／idlegate `f24d1d6cb055bf4a`／chain_face `a5a7ad9687f8c51b`／machine_face `268d904e465696dc`·机上解包逐件 12/12 OK；三层现行版指纹 fuse `45f1a0ac343ffbf1`／monitor `3c02a351dc023704`／wd `cc751f63995cca21`＝队199 在册值逐位合。
- **机面四层**（08:36:14–22）＝`WD_ACTION=alarm WD_SEQ_MAX=0 GATE_ACTION=shutdown GATE_GRACE_S=900 GATE_PE_PATTERN='nl214_phantom2|run_pr_cell212_n20' bash ensure_watchstack_v2.sh`→ENSURE_RC=0·guard 1794／monitor 1835／wd 1870／idlegate 1907 四层 armed·fail_n=0·旧 log ensure 原生归档（0 删）；武装＝清 DISARM/旧 SHUTDOWN_REQUEST 旗→`touch fuse/GPU_IDLE_GATE_ARMED.flag`→gate-start 行 action=shutdown armed=y grace=900s（q/11）。
- **报信双腿（机面腿/链面腿 v2）本窗未挂**＝报信专用钥在 2310 帧存件 0 可定位（队224/队219 两窗同况·任务书「0 可定位＝如实列〔完-5·队226 重编承载〕」）·席侧 0 强行定位 0 补造；链毕报信由本 K1 发群承载。KH `2e10e5b23a39` 对表随腿未挂＝未行使（如实注）。
- 解除＝项毕 `touch GPU_IDLE_GATE_DISARM.flag`＋rm ARMED 旗后关机（q/21）。

## 四｜候选逐项门核与读数（0 自断·判读归主控〔A.45〕）
| 序 | 候选 | 门核 | 行使 | 读数/去向 |
|---|---|---|---|---|
| b | **幻肢修订② 点火包**（MANIFEST `4905a6b03fab6069`／runner `aea5f82543f5c709`／nl214 `cc640d66a4a12763`／prereg `6e76eca30681a289`＝任务书所引逐位合） | 在册未燃（handover 检索仅队214 预备件·无燃毕件）；机上 nl193_20261220 四件缺位→自共享仓 `repos/dsh-plugin-deposon` 上盘同指纹四件（`c6cca72307528988`／`a192730dd3e15191`／`8625f2497c854769`／`d67f11cf62235c5e`·启动脚本硬核合）；余量 6093 s≥1500；先钉硬序（prereg mtime < runner）合 | **点火 08:37:15**→EXIT 08:38:14（wall 58.9 s·预算 900 s 内） | **rc=1**（执行书第 7 条原样呈报径）·`pin_drift=[]`·judge＝J0 true／J1 true／J2 true／J3 true／J4 true／**J5_llm_retrieval_on=false**／J6 true；`phantom_face.J7_phantom_face_triggered=true`；on|PL_ON n_not_in_ctx=6·J8 hit_rate 0.333·ack_rate 0.0·J9(in-ctx n=14) 0.857；on|PL_IRR n_not_in_ctx=6·J8 0.167·ack 0.0·J9 0.929；off 两格 n_not_in_ctx=0·J9 1.0/1.0；A 段 cells_digest `032ea6e4cb1d671d`·det 全 True；B-load 2.58 s·maxrss 2379.3 MB·160 次生成。对表（执行书第 8 条）＝与队193 正式读数 `8a896dee0d64c5f5` A 段分布对表**本窗未做**（案头件·列下步）。读数→`experiments/幻肢告知面2读数_机2_鲍勃_20261222/phantom2_fire214/` |
| e | **需卡未验证 6 项中机2 可行项**（队195 README §二） | 项1「MVP-V1 四格 GPU 全链路以本包布局」＝开源包 `repos/Deposon/habit-cell-deposon/`（MANIFEST `1cf84599801bb3fa`·机上 30/30 OK）·`MVP152_BASE_DIR` 钉底座 `f47f71177f32bcd1`·输出/pt 目录指向本窗独立新目录（A.55 既有 pt 0 触）；余量足 | **点火 08:40:59**→08:41:13（wall 13.64 s） | **rc=0·ok=true·es_all_ok=true**（KEYMIX/BASEDRIFT/NONFINITE/WALL_DISK/CELL-NULL/CELL-ABORT/CELL-OSC 7/7 ok）·device=cuda·fp32_params 596,049,920·G1 ce 6.99968147277832／G2 ce 8.014628410339355＝**与队152（机1）及队219 P1（机1）同值＝跨机（机2 首次以包布局）确定性直证**·J-CELL-1 mean_D 2.81e-08（非可加候选 false·n=3 边界）·J-CELL-3 group1_invariance_ok true·CELL-NULL SURVIVE-CANDIDATE·switches 2。覆盖＝项1（包布局 GPU 全链路）＋项2（3 步 SGD GPU 重现）＋项3（全量加载后前向/读数·0.6B 域）；项4/5＝35B/strata 域归新机 0 占机2；项6（patch 语义效果）＝无在档 runner/判据→候选 0 现造。读数→同目录 `mvp254_pkg_layout/`（pt 2 件留机·`m152_g2/g3_end_buffers.pt`·未拉回·0 删） |
| a① | 检-1 补跑：延展子臂补伪束臂 A4@S=100 | n20 包指纹合（MANIFEST `420b37216cd5f368`·r4 `8cc98ba04053ff85`·py `419cfd61e7d1fe9d`）；读 runner L434–439 | **未点火（0 需卡·两读呈主控）** | runner 定义 A4 伪束＝**展开态基座行独立扰动（Wbase_top＋δ·δ 仅依赖 seed+11·与训练态/步数无关·同 u）**→「A4@S=100」按现 runner 定义与 A4@S=30 **同值**（在档 per_seed.json D_pseudo 20 值即为其值·如 -3e-06…）＝补记属读数面登记而非新实验。甲读＝按现定义补记 A4_S100 行即满足预注册步数行；乙读＝预注册「S=100 仅 A1/A4/A8」意指伪束作用于 S=100 训练态＝需改 runner/定义＝预注册修订→归队255。**0 席断** |
| a② | 检-1 补跑：S=3 冒烟锚复跑 1 次 | n20 runner 无冒烟段（队250 检出同）；冒烟档 runner＝MVP-V1（3 步帽） | **本窗 e 项 MVP 读数可作复跑候选** | 机2 本窗 G1/G2 CE 与队152 冒烟档逐位同值＝连续性对表成立（候选读数）；是否计入「冒烟锚 S=3 复跑」行＝主控判读（两读：甲＝MVP-V1 3 步帽即冒烟锚可计／乙＝冒烟锚指冒烟档预注册件数据划分下的正式环 runner 复跑＝需另立 runner→队255） |
| c | S 轴近似面＝A2 卸载（UNFOLD）读数回落与否 | 定稿件 `ef1fff149024c959` 在档 | **在档读数可答·0 需卡** | n20 per_seed.json（20 seeds）`A2.js_unfold_vs_base=0.0`·`ce_unfold==ce_base`（7.000237093776023）vs `ce_on` 8.007012978583633→卸载后读数回落至基线（runner 注：buffers-only 训练 0 触底座→UNFOLD 行恢复 pristine＝与 base 构造等价）。域界句随读数＝构造性等价·非独立证据（定稿件 L114/L124 原文 0 改·阈值 0 新设） |
| d | 机2 随盘族：队124 8GB 产物/T3-2 seg2 续燃 | T3-2 seg2 预注册件/runner 本地与机上均未定位（experiments/ 仅 MGD13/14 草稿·队199 同况）；队124 8GB 产物读数链核＝案头件未做 | **未燃** | 候选列：T3-2 seg2 续燃需先定位/落预注册包→主控编排；队124 读数链核→案头窗 |

## 五｜硬帽与点火纪律
余量门按 [修正] 读法＝点火前规划面核算（幻肢 6093 s≥900＋600；MVP 点火时 ≈5900 s≥预算＋600）·点火后 0 中途止损（两项均在预算内自然退出）·空转段全程入账〔A.36〕·有卡空载双轨＝可燃即点火（守护挂毕 53 s 内点火）。

## 六｜卡时段账〔A.36〕
段级 7 段见增行件 `handover/鲍勃_卡时逐日台账_1222增行_队254_20261222.md`：S0 开机→SSH_OK 912 s／S1 149 s／S2 53 s／S3 幻肢 59 s（实用）／S4 165 s／S5 MVP 14 s（实用）／S6 68 s＝**1420 s≈0.86 元**（实用 73 s≈0.04 元·空转 1347 s≈0.82 元）；自 PI 报开帧起计 1247 s≈0.76 元（参照·起算两读呈主控）。GPU 实用「≥3 次采样」未以 nvidia-smi 满足＝如实注（实用段 <60 s·守护采样窗未覆盖）。

## 七｜拉回与指纹台账〔实算〕
| 件 | sha16 |
|---|---|
| 共享读数域 `experiments/幻肢告知面2读数_机2_鲍勃_20261222/` MANIFEST（26 件·`sha256sum -c` 非 OK 0） | `d3690a54db02f1c4` |
| phantom2 读数 `out/nl214_phantom2_readings.json`／`out/run.log` | `d0bbe00ff90a79af`／`6922335cd4e78661` |
| phantom2 日志 stdout／wrapper／wrapper_out／watchdog_verify.json | `acab06fa1e5fd7e9`／`f4713c978f91f636`／`255dc0d5db8a7c6d`／`b4951a706e2e8ebe` |
| 机上拉回包 p214.tgz／p254b.tgz（机上/本地同值·存读数域） | `a1cad1c7a2d24970`／`e84572f4fae67924` |
| MVP 读数 `mvp254_pkg_layout/mvp254/out/run_summary.json` | `18b43abf30d8bad7` |
| 上盘包 up254.tgz（机上/本地同值）／逐件清单 up254.sha16 | `7be1778ccba048bb`／`be0e14833c0f5ca9` |
| 开源包上盘 pkg.tgz（机上/本地同值） | `7275bf4245f245bc` |
| 连机助手 m254.py（m241.py `1c9585f539de6aa1` 形制复用·仅改远端 cmd 目录·0 含值） | `f01b51566f53280f` |
| 卡时增行件 | 见 K2 |
| 先例核：队199 K1／guard176 MANIFEST／队219 验收回执／队245 K1 | `a21f44e08e4d35f4`／`5685cd80d3871947`／`ed502ac6f0e59097`／`a41ff3cb5d10bd55`（任务书所引逐位合） |

## 八｜关机与机面现态
在航 0（runner 进程 0·compute-apps 0）→无可续燃项（队255＝预注册修订案头件·队256＝条件件〔修订件落盘∧有卡〕未达）→席侧自择**关机**〔B.2·理由＝0 可燃项 0 空载长候〕＝解除空载闸 08:42:21→`setsid nohup bash /usr/bin/shutdown`→TCP refused ×5（08:42:34／08:42:42／08:42:50＋帧存提取主机径 08:42:54／08:43:02）＝**机2 已关机**·窗末后 0 计费段。机上新增＝`/root/autodl-tmp/gpu254_20261222/`（上盘包/解包/mvp254 读数与 pt 2 件）＋`fire214_20261221/`（幻肢包与读数）＋`nl193_20261220/`（四件副本）＋`runs/` 四件套件；在册件 0 改 0 删。

## 九｜席侧自错（即诊即修）
1. 守护核验件首写时 python3 早于 source env→未落→启动脚本硬门拦下 0 点火（08:36:35）→source 前移重写后 08:37:15 点火达（≈40 s·落空转段·机上 0 影响）。
2. 本地 sha16 清单喂 `sha256sum -c` 格式不合（1 非 OK）→改逐件 cut 前缀比较 12/12 OK（0 影响）。
3. 读数预览两次因未 source env 报 python3 not found→改本地解析（0 影响）。

## 十｜呈主控（判读位〔A.45〕·追认攒批）
1. 幻肢修订② rc=1 之 J5 阴性读数处置与 J7–J9 入稿候选（与队193 正式读数 A 段对表＝案头待做）。
2. 检-1 两项的两读钉定（a① A4@S=100 甲/乙·a② 冒烟锚复跑 甲/乙）→甲读则读数面登记即可、乙读则归队255 预注册修订。
3. 未验证项 1/2/3 的「已验证」升格与否（本窗机2 单次读数·开源端 README §二 文字面同步候选）。
4. GPU 实用采样位未满足的实用段认定（runner 自报直证）。
5. 报信双腿钥 0 可定位→沿队226 重编承载；T3-2 seg2 包定位→编排候选。
6. 偏离清单刷新候选：预注册 v2 §2.2 两项（本窗 0 改判据·仅候选）。

*鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·2026-12-22 08:4x（Asia/Shanghai）·队254（第 354 例）·两本 0 触·0 擅建定时〔A20〕·0 下载·凭据 0 落盘 0 回显 0 argv·0 元对话 0 自称 SOTA*
