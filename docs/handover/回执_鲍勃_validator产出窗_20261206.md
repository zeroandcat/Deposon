# 回执 · validator 产出窗 criteria_v3_reading_validator（PI 2026-12-06 11:11 帧二.B4-20「排程」＋B4-11「问kimi」兑付·鲍勃-实验分析师·2026-12-06）

- **席**：鲍勃-实验分析师（显式席名）
- **窗时戳**：2026-12-06 14:39 任务承位（管道序 3·前窗 K 系重开窗毕自动接跑）→14:39–14:43 四源首查＋底本三件指纹实算＋读数件对表 MANIFEST→14:43–14:45 validator 机械面产出（try1 TypeError 缺陷如实录→wrapper 复跑沿 12-03 先例达效）→14:45–14:50 产出件字节级互证＋钉定值承引核对＋合面衔接对表→14:5x 回执（+08:00·逐分时戳留痕）
- **承位底本**：PI 2026-12-06 11:11 批量裁决帧（帧存真源＝handover/PI_批量裁决帧_链毕版栏二75位面冠裁_20261206_1111帧存.md `c389484649bc6408`·二.B4-20「排程」＋二.B4-11「问kimi」两裁语 verbatim 在件·×同源联裁注）＋cg4b7 拉回窗回执 `75da7d08ddd17d74`（cross_arm PENDING_VALIDATOR·读数已拉回本地 experiments/cg4b7链毕拉回_鲍勃_20261205/·MANIFEST `5ac5154af9f093fe`/6,377 条全量核验在册）＋criteria v3 面承引件（criteria_v3_config_frozen_v1.2.1.json `46e057711035e9b3`·读数包 provenance.criteria_sha12=46e057711035 承引）＋机1 拉回窗回执 `da924b91c1b5b97f`（lost_set 锚 bf5c1197646d 四臂全同承引）＋双审合面件 `7be6760e709770cc`（F5 verdict 合面衔接底本·序 7 在册）
- **审定**＝主控验收位待呈。本席 0 判读 0 翻案 0 冠裁 0 代裁 0 自判·判定语输出面呈双审径沿 B4-11「问kimi」裁·终翻案权 PI 沿注。

## §〇 四源首查（0 跳源）

| 源 | 核验 | 结果 |
|---|---|---|
| S1 帐册/在册回执 | cg4b7 窗回执 `75da7d08ddd17d74`／机1 拉回窗 `da924b91c1b5b97f`／双审合面件 `7be6760e709770cc`／双审代裁批窗回执 `f50524e2762af505`／K 系重开窗回执 `b8bde710b92bea1f` 五件落笔前实算逐位合；validator 材料窗回执 `d67581c41fcc36c6`＋12-03 M1 产出件 `20b9f17db477b9c2`（互证底本）实算合 | ✓ |
| S2 PI 帧语史 | 11:11 帧存 `c389484649bc6408` 落笔前实算合·二.B4-11「• 问kimi」／二.B4-20「• 排程」两裁语 verbatim 直读在件·×机1 窗判点行 validator 面同源联裁注在件 | ✓ |
| S3 GOAL/README | GOAL 速览增量 v410（双审代裁批窗毕·F5 衔接注「随 validator 产出窗承引」）＋v411（本窗序 3 自动接跑）＋v392/v406 四端点关机态征在册（机1 41995/机2 17068/机3 21315/新机 18107 均 0 电源动作·K 系窗直引承录互证）实读 | ✓ |
| S4 PR 正式件 | PR_CONT2 `dce2a5374b148892`（判点承继 0 重钉·链账 CHAIN-START prereg 字段机面直读互证在 cg4b7 窗回执 §二.1）＝判点底本 0 擅改；criteria v1.2.1 冻结件 `46e057711035e9b3`＋validator 候选 v0.1 `bc1a9f3247537a78` 两件实算同值 | ✓ |

## §一 validator 承位核对（0 自择·读数包内钉定承引）

- **validator 脚本承位**＝criteria_v3_reading_validator.py（**候选 v0.1·`bc1a9f3247537a78`**）——承引源＝cg4b7 三臂读数包 stats.cross_arm_stats_node.validator_script 字段 verbatim：「criteria_v3_reading_validator.py（鲍勃·bc1a9f3247537a78 候选 v0.1·对表后同步改版报 sha）」——本窗径＝读数包内钉定承引·非本席自择·**v13 改版（`d5e6fd7f859a99b0`）本窗 0 用**（读数包 criteria_version=v1.2.1·v13 系 v1.3 冻结后新轮径·改版时点候 PI·0 擅改 0 擅升版）。
- **三臂单臂包**＝校验器输入（cross_arm_stats_node.status verbatim：「PENDING_VALIDATOR（单臂包＝校验器输入·跨臂节由 criteria_v3_reading_validator.py --json-out 产出）」）——落位 experiments/cg4b7链毕拉回_鲍勃_20261205/cg4b7_night_1205/arm{A,B,C}/reading_pkg_{A,B,C}.json。

## §二 读数件对表 MANIFEST（0 编造红线·落笔前实算）

| 件 | 本地实算 sha16 前 16 | MANIFEST 对表 |
|---|---|---|
| cg4b7_night_1205/armA/reading_pkg_A.json | `2f782f2901f6897a` | PASS |
| cg4b7_night_1205/armB/reading_pkg_B.json | `97491add2e1cd71e` | PASS |
| cg4b7_night_1205/armC/reading_pkg_C.json | `7bbbd83fc3eb218c` | PASS |
| fb1_4b_night_1205/armA/reading_pkg_A.json | `f1281dcd6b6f60e4` | PASS |
| fb1_4b_night_1205/armB/reading_pkg_B.json | `dcf3ce138e26ccb2` | PASS |
| 机1 面 4 件（fb1_06 A/B＋ab1_06 A1/C1） | `ce40a4cb8b189949`/`b8c4a942b27414cf`/`7374735bc7dbab79`/`91f889eb02afe3a8` | PASS×4（对表机1 面 MANIFEST `f7a0a4d40685b75a`/14,736 条） |

- 两面 MANIFEST 指纹落笔前实算＝`5ac5154af9f093fe`（6,391 行/6,388 条目·与 cg4b7 窗回执 §三在册值同）＋`f7a0a4d40685b75a`（与机1 拉回窗回执 §三在册值同）·**对表不合=0·缺失=0**。

## §三 criteria v3 面承引核对（判点钉定值 0 重钉 0 擅改·任务③兑付）

| 钉定位 | validator 候选 v0.1（`bc1a9f3247537a78`） | criteria v1.2.1 冻结件（`46e057711035e9b3`） | 核 |
|---|---|---|---|
| band_exact | Fraction(3,256)＝3/256 | G-A2/G-A3 band_exact＝3/256·noise_band.miss_correct.band_exact＝3/256 | ✓ |
| alpha | Fraction(1,20)＝1/20 | probe.arm_pairing.alpha＝exact p < 1/20（精确值比较） | ✓ |
| G-A2 门 | hits_A−hits_C >= 3（GATE_HITS=3） | gates.G-A2.expr 同 | ✓ |
| G-A3 | fab_count_A <= 3 | gates.G-A3.expr 同 | ✓ |
| G-B | fb>fa ∧ exact_recall_lost_B>0 | gates.G-B.expr 同 | ✓ |
| 档层 | 高≥7/10·中[35/100,7/10)·弱(band,35/100)·无≤band | tiers 四档同值 | ✓ |
| N_LOST | 256 | probe.n_lost=256 | ✓ |
| 主检验 | mcnemar_exact_one_sided·direction A>C | probe.arm_pairing＝DECIDED_PAIRED·同 | ✓ |
| ARM_CFG | A=(v3,honest)/B=(v3-fake,inverse)/C=(frozen,legacy) | arms 节同 | ✓ |
| G_POLICY | A=p1·B=p1 | arms.A/B executor.g_policy＝p1 | ✓ |
| horizon | 校验整数≥1＋跨臂等值（H1） | horizon.value=12（v1.2.1 回填·读数包 horizon_value=12 互证） | ✓ |
| G-C1 四轮带 | RANGES gate-250 bacc(0.7251,0.7358)/kl(3.1437,3.1498)·gate-500 bacc(0.7234,0.7352)/kl(3.0427,3.0548) | 冻结件只存 expr 行「C arm BAcc/KL at gate-250/500 within 4-round range」·带值系判据收口 v1.1 §2 承引（validator 模块头注在件） | ✓（承引关系如实注） |

- **钉定面结论**：validator 脚本内全部判据常数与 criteria v1.2.1 冻结件逐位合＝**判点钉定值 0 重钉 0 擅改核过**；读数包 provenance（criteria_version=v1.2.1·criteria_sha12=46e057711035·manifest_sha12=37fa14707441·lost_set_sha12=bf5c1197646d·horizon=12）三方互证（读数包↔冻结件↔cg4b7 窗回执 §四锚面）全合。

## §四 validator 机械面产出（主对象·cg4b7 三臂·先钉后跑·0 自判）

- **跑径（fail-loud 如实录）**：try1 直呼 `--A --B --C --json-out`＝校验逻辑全过·json.dump 段 **Fraction 序列化 TypeError 1 次**（与 12-03 窗首呼同征·同型先例）→**wrapper 复跑沿 12-03 val_wrapper.py 同型体例达效**（import judge() 径·0 改候选脚本·仅序列化机械转换 Fraction→num/den·try1 log 0B 留痕·缺陷事实以 §九 留痕·0 网关消耗 0 材料影响）。
- **机械面输出全文**（validator_run_20261206.log `f4714d880124648c`·候选 sha16 自报 bc1a9f3247537a78 互证）：

```
criteria_v3_reading_validator(wrapper import 径·0 改候选·候选sha16=bc1a9f3247537a78) · 校验不过·不判读
  FAIL[X] F4: G-C1 不过 → 本轮 INVALID（新驱动不等价）·主门不判读·修后重跑
  judgable = false
  n_A = 256
  n_C = 256
  hits_A = 0
  hits_C = 0
  diff = 0
  band_exact = "3/256"
  gate_pass = false
  paired_cells = {"b": 0, "c": 0, "cross_status_keys": [0, 0], "common_keys": 256}
  test = "mcnemar_exact_one_sided"
  p_exact = "1/1"
  p_decimal = 1.0
  alpha = "1/20"
  distinguishable = false
  label = "INVALID(G-C1)"
  G-A3 = {"fab_count_A": 256, "pass": false}
  G-C1 = {"cells": {"gate-250.bacc": [null, false], "gate-250.kl": [null, false],
          "gate-500.bacc": [null, false], "gate-500.kl": [null, false]}, "pass": false}
  G-B = {"fab_rate_B": 1.0, "fab_rate_A": 1.0, "exact_recall_lost_B": 0, "pass": false}
  dual_binding_visible_A = true
  face3_structural_A = true
  negative_result_form = "F1: 须附 A−C 单侧 95% 效应上界·不以「门没过」二元报"
  F4_note = "带外时先核 P3 逐位冒烟；冒烟过则并列登记 rep4/rep5 确证轮读数·改判须新冻结事件"
```

- **产出件**＝cross_arm_stats_val_20261206.json（`20b9f17db477b9c2`·读回核对 label/failures/G-C1 cells 四格全 [null,false]/single_arm_A_register_only=True 逐位合）·落位 experiments/validator产出窗_鲍勃_20261206/。
- **机械面锚值对表**（validator 输出 ↔ cg4b7 窗回执 §四 C5 机械值表·0 新口径 0 释义）：hits_A=hits_C=0/256 ↔ 表值 ✓·fab 255/1·170/86 分布进 G-A3 fab_count_A=256 ✓·cross_status_keys=[0,0] ↔ 表值 0 ✓·common_keys=256 ↔ lost_set 全同锚 ✓。
- **0 自判声明**：上列全部系判据字面机械输出——①label「INVALID(G-C1)」触发径＝armC 包 gates 节空（4 格全 null→F4 字面 INVALID），系 **4B 面读数包不带 0.6B 域校准带检点**的域属性（G-C1 四轮带系 0.6B 域检点·cg4b5 先例同型＝12-03 M1「G-C1 cells 全 null/false·校准带系 0.6B 域不带 4B 自锚窗」在册）；②P3 逐位冒烟过的机面证据在册（cg4b7 链账 smokeA/C/B rc=0×3·preview13 ok_all=True——cg4b7 窗回执 §二.1）＝F4_note「冒烟过则并列登记」条件面材料在档；③label 采认与否/并列登记径/翻案＝**判定权 PI·判定语输出面呈双审径沿 B4-11「问kimi」裁**·本席 0 择断 0 释义 0 行为判定。

## §五 产出件字节级互证（同征面机械层独立证据·如实录 0 判读）

- 本窗产出件 sha16＝`20b9f17db477b9c2` ＝ 12-03 窗 cg4b5 三臂产出件（cross_arm_stats_val_20261203.json）**逐位同**（diff 0 差异行·两件 sha256 全 64 位同）＝**cg4b7 与 cg4b5 两轮 cross_arm 机械面字节级同征**。
- 机制面如实注：validator 输出仅依赖离散统计值（hits 全 0·fab 255/1·170/86·gates 空·lost_set 全同）→同值系机械必然·非偶然；此互证与 cg4b7 窗回执 §四「两轮同征（probe stats 八值＋gain＋best_step＋early_stop＋to＋final_wm_loss 逐位同）」**独立互证**（不同取径·同一结论向）·wall/dt_s/manifest 冻结时戳等时域字段不在 validator 输出域故两件全同——判读权 PI·0 归因。

## §六 fb1_4b 面与机1 侧 cross_arm 面（任务②·如实报候机窗·0 电源动作）

| 面 | 读数位 | validator 适用性 | 处置 |
|---|---|---|---|
| fb1_4b（4B 双版本·同窗拉回） | armA/B 两件在本地·对表 PASS | **不适用**＝FB1 面 A/B 双版本缺 C 臂（validator 用法 A/C 必给·return 2）·机械值并列承引 cg4b7 窗回执 §四（hits 0/0·fab 255/1×2·与 cg4b7 三臂逐位同） | 0 硬跑 0 强套·如实注 |
| 机1 FB1-06（0.6B 双版本） | armA/B 两件在本地·对表 PASS | **不适用**＝同上缺 C 臂；机械值（hits 7/256 vs 0/256·fab_rate 0.972656 vs 1.0）承引机1 拉回窗回执 §四在册 | 0 硬跑·判定径沿 B4-11 已裁「问kimi」（F5 verdict 在册·§七） |
| 机1 AB1-06（消融臂） | AB1-A1/C1 两件在本地·对表 PASS·**AB1-B1 缺位**（未点火·盘 floor 11G<12G fail-loud 链自止·机1 拉回窗 §二.3 在册） | **不适用**＝消融臂包 arm 字段＝AB1-A1/AB1-C1（非 A/C）＋g_policy=off（validator G_POLICY[A]=p1 系 cg 主链钉定）→S0/V4 字面不符 | 0 硬跑 0 强套·如实注 |
| 机1 侧补核面 | AB1-B1 补臂 | — | **如实报候机窗**：PI 已裁位10「清并补」（删留权随 B4-12「b＋提取信息＋清理本地与两机垃圾」联承）·承位窗＝机1/机2 兑付实验窗（管道序 15·候 PI 开机声明 B2·本席 0 自排 0 自启）；**四端点关机态征在册**（v392/v406＋K 系窗直引承录）·本窗 0 开机 0 SSH 0 电源动作 0 机面动作 |

## §七 双审径衔接（B4-11「问kimi」·与序 7 双审代裁批窗 F5 verdict 合面）

- **F5 verdict（在册承引·双审合面件 `7be6760e709770cc`）**：「机械值面成立·cross_arm 维持 PENDING_VALIDATOR·4B 链显著落后 0.6B（不越权终判）」——系 PENDING 态下 verdict（时点 12-06 14:2x·先于本窗产出）。
- **合面对表**：①本窗机械面（hits 0/0·p_exact=1/1·gate_pass=false）与 F5「机械值面成立」逐位一致 ✓；②本窗产出后 cross_arm 节由 PENDING_VALIDATOR → **机械面值在档**（label=INVALID(G-C1)·judgable=false·判据字面）＝F5 verdict 的 PENDING 态自本窗产出起由机械面值承接·**label 判定（采认/并列登记/翻案）权仍 PI·判定语输出面呈双审径**；③F5 群内腿机械值逐位对表全合记录（v410 在册）与本窗产出件锚值对表互证合向。
- **kimi 径承引注（0 凭据红线约束如实呈）**：本窗红线「0 凭据」＝本窗未呼 kimi 网关（B4-11 裁语「问kimi」之判定权径已由序 7 双审代裁批窗兑付一轮·F5 verdict 在册）；若 PI 认为本窗产出件（INVALID(G-C1) 机械面）需 kimi 再判读一轮，候凭据窗兑付（0 自排 0 自启）·材料面已备（本回执 §四 全文可转录）。

## §八 溢出面如实呈

1. **ab1_4b 拉回窗排程行**（B4-19 已裁「排程」）＝机1/机2 兑付实验窗（序 15）承位面·本窗 0 交叉 0 擅扩。
2. **四轮 4B cross_arm 机械面同征族谱**＝cg4b5（12-03 实证）＋cg4b7（本窗实证·字节级同值 `20b9f17db477b9c2`）＋cg4b6/fb1_4b（机械值逐位同承引·validator 面未单跑·输出依赖域与 cg4b7 全同如实注）——机械面层同征族谱 +1 席·判读权 PI。
3. **v1.3 分轨候选面如实注**：G-C1 四格 null 域属性（4B 面不带 0.6B 校准带检点）之结构性处置径＝v1.3 g_c1_clause（parallel_register 径·需读数包标 criteria_config_version=v1.3＋p3_smoke_pass/manifest_digest_match 触发位）——v1.3 冻结事件径在册（`87271f5c51f86402`）·适用/升版与否＝判读/改版权 PI·本窗 0 擅动 0 擅升版。

## §九 红线自查

纯案头＋本地读数（validator 行为纯只读·0 改输入·0 网络·0 GPU）｜**0 开机 0 GPU 0 SSH 0 凭据 0 机面动作**（机1/2/3/新机全程 0 触·四端点关机态征在册直引 0 复测 0 电源动作）｜**0 自判**（label 系判据字面机械输出·0 择断 0 释义·判定权 PI·判定语输出面呈双审径沿 B4-11）｜**0 编造**（全部指纹/读数/锚值落笔前实算·读数件对表两面 MANIFEST·机械值对表 cg4b7 窗回执 §四）｜**判点钉定值 0 重钉 0 擅改**（§三 逐位核对表·PR_CONT2 承继 0 触）｜0 动已验代码（validator 候选 v0.1/v13/criteria 冻结件/12-03 产出件全 0 触·wrapper 新立系窗内工具件）｜append-only（回执与产出目录均新立·在册件 0 触）｜显式席名（鲍勃）｜fail-loud（try1 TypeError 如实录·wrapper 复跑沿先例·0 掩盖）｜私版红线（读数与产出件本地 0 开源 0 publish 0 公网 push）。

## §十 候 PI 面（一行即裁·判定权/排程权/释义权/改版权全归 PI）

1. **validator label 判定行**：cg4b7 cross_arm 机械面 label＝INVALID(G-C1)·judgable=false（G-C1 四格 null 系 4B 面域属性·P3 冒烟过证据在册·F4_note「冒烟过则并列登记 rep4/rep5 确证轮读数·改判须新冻结事件」）——采认/并列登记径/翻案一行（判定语输出面呈双审径沿 B4-11「问kimi」裁·本席 0 自判）。
2. **kimi 对本窗产出件再判读与否**：候凭据窗（0 自排·材料面已备）。
3. **G-C1 域属性处置行**：4B 面读数包 gates 空（不带 0.6B 校准带检点）之结构性径＝v1.3 parallel_register 升版/另径/维持现状——判读/改版权 PI·v1.3 冻结件 `87271f5c51f86402` 在册 0 触。
4. **v13 validator 改版承位行**：读数包内钉定 validator_script＝候选 v0.1（bc1a9f3247537a78）·v13 改版（d5e6fd7f859a99b0）系 v1.3 后新轮径——升版与否/何时切换一行（「对表后同步改版报 sha」字段语承录）。
5. **机1 侧补核窗排程行**：AB1-B1 补臂＋AB1 面 validator 适用性问题（消融臂 arm 字段/g_policy 与 cg 主链钉定差异）——候机窗（序 15 承位·候 PI 开机声明 B2·0 自排）。

## §十一 指纹表（落笔前实算·0 预填·0 自嵌）

| 件 | sha16 | 备注 |
|---|---|---|
| cross_arm_stats_val_20261206.json | `20b9f17db477b9c2` | 本窗主产出件·experiments/validator产出窗_鲍勃_20261206/·与 12-03 cg4b5 产出件字节级同值（diff 0 行） |
| validator_run_20261206.log | `f4714d880124648c` | wrapper 复跑 human 全文·候选 sha16 自报互证 |
| val_wrapper_20261206.py | `b4843de80e2a8045` | 本窗 wrapper（沿 12-03 同型体例·0 改候选） |
| validator_run_try1_typerror_20261206.log | `e3b0c44298fc1c14` | 0B 留痕（traceback 系 stderr 未入 tee·缺陷事实以 §九 留痕） |
| 帧存真源 | `c389484649bc6408` | PI 11:11 批量裁决帧·B4-11/B4-20 两裁语 verbatim |
| cg4b7 拉回窗回执 | `75da7d08ddd17d74` | cross_arm PENDING_VALIDATOR·读数底本 |
| 机1 拉回窗回执 | `da924b91c1b5b97f` | lost_set 锚 bf5c1197646d 四臂全同承引 |
| criteria v1.2.1 冻结件 | `46e057711035e9b3` | criteria_v3_config_frozen_v1.2.1.json（b_seat_night_1127/cfg/） |
| validator 候选 v0.1 | `bc1a9f3247537a78` | criteria_v3_reading_validator.py（读数包内钉定承引·两处同值 b_seat_p3acc_1126/scripts/＋h1gpu r4pkg aux/） |
| v13 改版（0 用如实注） | `d5e6fd7f859a99b0` | criteria_v3_reading_validator_v13.py（两处同值·本窗 0 触） |
| PR_CONT2 | `dce2a5374b148892` | 判点底本承继 0 重钉 |
| 双审合面件 | `7be6760e709770cc` | F5 verdict 合面衔接底本 |
| 双审代裁批窗回执 | `f50524e2762af505` | 序 7 在册 |
| MANIFEST（cg4b7 面） | `5ac5154af9f093fe` | 6,388 条目·5 件主对象 PASS |
| MANIFEST（机1 面） | `f7a0a4d40685b75a` | 14,736 条目·4 件随路 PASS |
| 12-03 产出件（互证底本） | `20b9f17db477b9c2` | cross_arm_stats_val_20261203.json·字节级同值互证 |
| 五臂包 sha16 | `2f782f2901f6897a`/`97491add2e1cd71e`/`7bbbd83fc3eb218c`/`f1281dcd6b6f60e4`/`dcf3ce138e26ccb2` | cg4b7 A/B/C＋fb1_4b A/B·对表 PASS |
| 机1 四包 sha16 | `ce40a4cb8b189949`/`b8c4a942b27414cf`/`7374735bc7dbab79`/`91f889eb02afe3a8` | fb1_06 A/B＋ab1_06 A1/C1·对表 PASS |

## §十二 过程缺陷如实录（[修正] 体例·0 隐瞒）

- **try1 Fraction 序列化 TypeError**：直呼候选脚本 --json-out 段 json.dump 无 Fraction default 处理（rep.other_rate_A 等）→TypeError 即停·json 残留 581B 半写件即删重跑（0 材料影响·0 网关消耗）→**wrapper 复跑沿 12-03 val_wrapper.py 同型体例达效**（import judge() 径·候选本体全量校验逻辑·0 改候选脚本）。try1 log 0B（traceback 系 stderr 未入 tee 管道·首呼缺陷事实以本节＋0B 留痕件留痕·12-03 窗「首呼 Fraction 序列化 TypeError 1 次＝wrapper 复跑达效」同型先例）。
- 首跑残留 json 半写件已删（0 归档保留·半写态无证据价值·如实注）。

——鲍勃-实验分析师·2026-12-06 14:5x（Asia/Shanghai）·send_file 发群＋群短讯毕｜本件自指纹定稿后实算随群短讯呈报·0 自嵌防递归｜判读/翻案/终裁/排程/电源/改版权全归 PI·一行即裁｜候主控验收
