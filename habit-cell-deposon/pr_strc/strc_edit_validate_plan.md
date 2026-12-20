# strc_edit_validate_plan — 队62 结构级预魔改·三候选形验证预案与回滚面（staging 预置件·候选态）

> **席**：爱丽丝-算法架构师（显式席名）｜**窗**：队62 结构级预魔改（另两机）行使窗 `6b22bafe125be8853b6e7bf0`
> **令源**：PI 1217 00:17:20 帧「而后另两机结构级预魔改」（帧存 `0dce8a3684944d8c`〔实算〕/15 行·0 释义）
> **预置态声明**：本件与三形 patch（strc_edit_patch_a/b/c.diff）与三形目标稿（strc_edit_a/b/c_v1.py）皆为**候选态预置产物**＝预备面·**0 本窗应用 0 本窗行使 0 实触模型本体 0 烧卡 0 训练**（PR_STRC §二 候选态沿·队55 J2 axes_diff=0 承录沿维持）。行使面（结构编辑应用＋训练验证）＝**三门前置**：①有卡实锚〔B8〕②候选形择断候 PI 一行〔A.21 权属域〕③乙形另加 canon 释义前置门（DESIGN L58 语义重钉·释义权 PI）——0 抢跑。

---

## §一 三形 patch 预置摘要（基座＝strc_ignite_v1.py 队55 行使器形态 sha16 `7290eb020a87ad53`/9,984B/193 行）

| 形 | patch 件 | 目标稿 | 行数(基→稿) | 结构键白名单族 | 键面新增预期 | 主干布局 | J3 调用链径 |
|---|---|---|---|---|---|---|---|
| 甲·外挂模块注册形 | strc_edit_patch_a.diff（130 行） | strc_edit_a_v1.py（244 行） | 193→244 | `habit_struct_rig.` | HabitStructRigA 七模块承载位（sca_carrier/cue/ledger/reward/formation/telemetry/tape·nn.Module 属性挂载） | **不变**（0 插主干层·DESIGN T4 沿） | face_probe 外挂调用·每 20 步·调用点行号＋in/out shape 段档 |
| 乙·主干内插层形 | strc_edit_patch_b.diff（124 行） | strc_edit_b_v1.py（238 行） | 193→238 | `habit_inject.` | HabitInjectLayerB（gate/norm/state·register_forward_hook 注入 layers[-1] 输出） | **变化**（forward 链注入·布局变化如实注） | hook 调用计数实录·每 20 步呈报 |
| 丙·结构化状态参数形 | strc_edit_patch_c.diff（104 行） | strc_edit_c_v1.py（218 行） | 193→218 | `habit_carrier_state`＋`habit_carrier_step`（精确键 2 位） | register_buffer 双 buffer（H′ 四件对位状态向量＋logical_time 时钟·0 新参数） | **不变**（buffer 面·最小结构位） | buffer 写点实录·每 10 步 |

- **canon 锚（三形通用·守正对表〔A.27〕）**：DESIGN T4 第二段6「新增 habit 状态单独列键，不以改键方式满足该判值」＋第一段1「新架构附加状态不得混入底座参数键集」（`9ad9c408ffb90a70` verbatim 沿）·底座 311 键段 `!= 311` kill 硬线保留于三稿（base_311_gate_kept 静态核 31/31 达·seg_SELFCHK_static.json）。
- **KEYMIX 语义改形（结构面重钉·如实注）**：base 的 KEYMIX 谓词「新键非空即 kill」系训变面（0 结构编辑）语义；三稿已改形为结构面语义＝**新增结构键 ⊆ 白名单族 ∧ 新增键 ∩ 底座 311 键段 = ∅ ∧ 底座键段 0 缺（gone=0）**·白名单外新增键仍 kill（PR_STRC §六 ES-STRC-KEYMIX 硬线在结构面下的承续形·判据增补权 PI·追认攒批候 PI）。
- **optimizer 分立（预置保守形）**：甲/乙两稿结构段参数 **0 进 optimizer**（base_params 分立径·H′3「habit 不进入 autograd/optimizer、不回写参数」沿承·语义重钉如实注候 PI）；丙稿 buffers 0 进 parameters（键面新增＝buffer 面）。耦合强化形（结构段入训练环）＝候选分支·候 PI/行使窗值面·本预置稿 0 预答。
- **乙形 canon 张力如实注（0 代释·释义权 PI）**：DESIGN L58「不插入主干层」＋T3-补段只读观察口系外置形判据；乙形主干内插＝布局变化面·**行使前置门＝PI 释义一行（L58/T3 语义重钉）**·三稿窗头 verbatim 注·0 择断 0 行使。

## §二 自洽性验证（本窗已行使·案头/本地·非实机面）

| 验证 | 径 | 结果 |
|---|---|---|
| 语法校验 | `python3 -m py_compile` 三稿 | a/b/c 全 OK |
| patch 生成 | `diff -u base_strc_ignite_v1.py strc_edit_${s}_v1.py`（工具生成·行号保证） | 130/124/104 行 |
| patch 原生应用 | `patch -p0 -s < strc_edit_patch_${s}.diff`（队54 patch(1) 原生核先例径） | **rc=0 ×3** |
| 逐位恒比对 | `cmp` 应用后生成件 ↔ 目标稿 | **rc=0 ×3（byte-identical）** |
| 静态语义核 | AST parse＋31 项断言（executed=True 落位/白名单族在稿/WORK 域专属/J3 dump 存在/形内特征位/311 硬线保留/ES 四族武装保留/预置态声明） | **31/31 OK**（seg_SELFCHK_static.json） |

- **基线副本守恒**：base_strc_ignite_v1.py 系窗域副本·sha16 `7290eb020a87ad53`〔实算 02:14〕与队55 冻结原件逐位恒（append-only·在册原件 0 触）；验证用副本 vfy_a/b/c/ 系临时工作域·产物留档 0 触在册件。

## §三 行使窗验证预案（STRC-J1–J6 挂载·值面 0 预填位如实标注·候卡实锚后行使）

| # | 判据 | 行使窗径（本预置稿就绪位） | 卡依赖 | 值面态 |
|---|---|---|---|---|
| J1 | 键面增量实录 | 行使前底座 311 键三轴底册冻结（队55 `machine_strc_j1_base_axes.json` `121d9039d29c4460` 可作对位源·机上对位源在域时行使窗重冻结）→行使后 state_dict 全键面 diff：底座段逐位恒等（键名/形状/dtype 三轴 0 改名 0 改形 0 混入）＋新增结构键单独列键 | 否（头解析） | 对位源值面 0 预填·行使窗冻结 |
| J2 | 数值级 diff 锚 | 产物头解析 keys/shapes/dtype diff 锚面（strc_j2_product_diff.json 形沿·structural_edit_executed=True 实录） | 否 | 行使窗实录 |
| J3 | 结构调用链实录 | 三形各径调用点行号级 verbatim 段档（strc_j3_callchain.json·甲 face_probe 调用点＋shape／乙 hook 计数／丙 buffer 写点）＋一次最小行使走通实录 | **是** | 行使窗实录 |
| J4 | 底座隔离硬线 | 底座文件 sha256 行使前后恒等断言（BASEDRIFT·队55 形沿 `f47f71177f32bcd1` IDENTICAL 形制） | 否 | 行使窗实录 |
| J5 | 实机验证面〔A.31 皆乙〕 | 结构编辑行使＋最小实机走通于有卡机面（候 PI 重开令〔B2〕·B8 到卡 order=1·0 抢跑） | **是** | 候卡实锚 |
| J6 | 证据三件套 | 段档＋MANIFEST＋回执（K1/K2 硬序·指纹〔实算〕） | 否 | 行使窗产出 |

- **卡依赖段总标注**：J3 最小走通＋J5＝需卡件·积压承载（条件承录族沿「结构级魔改机面行使件」位·B8 到卡 order=1 复入 0 抢跑〔A.31/B8〕）；J1/J2/J4 头解析面 0 需 GPU compute（stdlib 只读径·队48 seg_M3 形沿）·可随行使窗无卡段先行。
- **ES-STRC 四族武装（三稿已预置）**：KEYMIX（结构面重钉语义·§一）／BASEDRIFT（底座 sha 恒等 kill）／NONFINITE（每 10 步 loss+grad isfinite·保留）／WALL+DISK（墙帽 600s＋df gate 10G·载体现测值面候行使窗钉定 0 预填·PR_MGD14 §三 形沿）。KILLED_FROZEN 界沿承（触发即封存·0 掩盖）。

## §四 回滚面（三重·与死同行〔六准则〕·PR_STRC §七 形沿）

1. **写面白名单域**（主回滚保证）：三稿 WORK 域＝`/root/autodl-tmp/runs/strcedit62_{a,b,c}_20261217/`（新建·与 models/·kimi_agent 域 0 交叠）→底座件 0 写 0 触→弃置行使产物域即底座天然零污染；本窗 staging 上盘域＝`/root/autodl-tmp/runs/strcpre62_20261217/`（新建白名单域·单 tar.gz 件·0 解包 0 应用）。
2. **行使前冻结快照**：底座文件 sha＋state_dict 三轴底册（J1）→回滚＝弃置行使产物域（append-only 保证·队55 先例形·指纹先录后弃＋弃置审计＋限制声明〔队55 §五 kimi 挑刺修补径采纳面沿〕）。
3. **结构组件可卸载注册形**（候选）：甲＝del model.habit_struct_rig 属性卸载径／乙＝_hook_handle.remove()＋del model.model.habit_inject／丙＝buffers 随模型对象生命周期（0 持久化到底座文件）——逆注册径值面候行使窗钉定（0 预填·如实注候选）。
- **证伪面对称**：STRC-J1 逆用＝行使后底座 311 键段恒等 ∧ 新增结构键面 0 实录 → 结构编辑位未达成·如实申报证伪（fail-loud·0 粉饰）→定性候选随证伪态呈 PI（定性权 PI·PR_STRC §八 沿）。

## §五 staging 就绪态与上盘径（L-006）

- **staging 包**：strc_edit_patches_20261217.tar.gz（三形 patch＋三形目标稿＋本预案件＋gen_edit_shapes.py 生成器＋seg_SELFCHK_static.json）·上传目标域＝新机(:21730) `/root/autodl-tmp/runs/strcpre62_20261217/`。
- **上盘径〔L-006〕**：SSH 1 试（paramiko·凭据群史最新帧行 PI 1217 00:02:35 回捞·即用即弃·env 单呼注入·0 落盘 0 复述 0 回显）→ mkdir 白名单域 → SFTP 上传 → 双端 sha256 逐位核（MATCH 断言）→ **0 解包 0 应用 0 行使**（远端只落包件·模型本体域 0 触）。
- **AUTHFAIL 收口**：SSH AUTHFAIL→两读悬置收口 0 重试（fail-loud 如实录）。
- **0 应用声明**：本窗上盘＝候选态产物 staging 就绪·行使窗（B8 到卡＋形择断＋乙形释义三门齐）到时解包行使·本窗 0 解包 0 应用。

## §六 权属位（候 PI 族·一行即裁·0 席侧定谳）

1. **候选形择断权**＝PI（甲/乙/丙三形择断·或行使窗值面钉定〔PR_STRC §二 沿〕）；
2. **乙形释义前置门**＝PI（DESIGN L58/T3 语义重钉·0 代释）；
3. **KEYMIX 结构面语义改形追认**＝PI（判据增补权〔A.21〕·三稿预置改形·追认攒批）；
4. **optimizer 分立预置保守形追认**＝PI（结构段 0 进训练环·耦合强化形候选分支）；
5. **上盘行使追认**＝PI（夜授权域〔A.2〕＋无卡机预魔改沿〔B.8〕自择行使·甲读并注＝0 上盘候选维持·翻案权 PI）；
6. **行使窗编立条件**＝有卡实锚〔B8〕＋形择断一行（＋乙形若择则释义一行）→order=1 复入 0 抢跑。

---

—— 爱丽丝-算法架构师｜2026-12-17 02:1x（Asia/Shanghai）｜队62 结构级预魔改窗·staging 预置件（候选态·0 应用·自洽验证 31/31＋patch/cmp 双核 rc=0×3）｜0 实触模型本体 0 烧卡 0 训练·机面仅 TCP 1 试＋上盘候选径｜预置态产物指纹随 K1 §台账
