# design_strcdeep4b124 — 队124 乙腿 4B 键位适配制件·设计冻结注（先钉后行使 mtime 链·落盘早于机面行使）

> **席**：爱丽丝-算法架构师｜**窗**：队124 机2 有卡续行使窗（PI 2030 直令「17068已有卡开机，卡时优先」＋队110 ③位兑付承转乙腿·卡时优先〔A.52〕）
> **制件**：strc_edit_c2_4b_v1.py（4B 键位适配行使器）＝队81 c2 深化稿 `573c1c0d89d62cfe`〔实算〕/352 行的 4B 键位适配形
> **底本溯源链**〔A.35〕＝PR_STRC `8fad7bc6f9ae6177`/142＋c2 稿 `573c1c0d89d62cfe`/352＋patch c2 `8f39db595398323d`＋0.6B J1 axes `d8e14380d1e75b4f`（311 键三轴）＋队105 K1 `9e91740f489de16f`〔实算〕/99（§四乙 398 vs 311 keys 实录·Qwen3-4B 基座留盘承录）＋PI 1046 帧 `8706e13af342e06c`〔实算〕/14（魔改线新向·下一步 Qwen 内部底层架构魔改）＋队93 第 3 轮编排案四段供料（3D 底座先行）＝真源链齐
> **先钉后行使 mtime 链**：本件＋制件落盘（21:0x）早于机面上盘/行使时刻（随 K1 实录）·值面冻结 0 按结果调线

## §一 值面冻结槽（4B 适配钉定·理由如实录·追认攒批·翻案权 PI）

| 槽 | 钉定值 | 适配理由（0.6B→4B） |
|---|---|---|
| BASE_DIR | /root/autodl-tmp/models/Qwen3-4B | 队105 承录在机在盘（三 shard 8,044,981,000B·0 下载复用） |
| 键位硬线 | 398（EXPECTED_BASE_KEYS·fail-loud 11） | 队105 load 实录承录锚 398/398＝**键位适配本体**（0.6B 311 硬线让位·白名单 3 键语义不变面） |
| SEED | 20261218 | 沿窗制形（队81 seed=窗日 20261217 沿） |
| STEPS | 120 | 沿 c2 段级沿（调用链 120 写点对位） |
| BATCH | 4 | 4B 显存安全面钉定：bf16 权重+梯度 ≈16.1G＋logits/激活 ≈4-5G ≈21G < 24564MiB（batch8 预估 ≈25G 超帽 OOM 风险·0 事后放宽） |
| SEQ | 512 | 沿 c2 |
| LR | 1e-5 | 沿 c2 |
| EMA_ALPHA | 0.1 | 沿 c2 |
| WALL_CAP_S | 1500 | 4B load/save 面放大约 8×（0.6B c2 wall 130.1s 沿→4B 预估 ≈500-700s·×2 余量径 PR_MGD14 §三 形沿） |
| DISK_GATE | 10G＋SAVE 12G | 沿 c2 形（机2 /root/autodl-tmp 队105 承录 50G 剩≫帽） |
| 优化器/精度 | SGD / BF16 | 沿 c2 |
| 产物处置 | 保留 WORK 域不弃置（D5 形沿·处置候编排/PI） | 沿队81 D5 待裁位形·0 擅行；8GB 产物留盘 50G 面足 |

## §二 D1–D5 与判据承沿（0 改写·键位适配域如实标注）

- **D1** 三 buffer（habit_carrier_state[4] FP32＋habit_carrier_step I64＋habit_dual_gate[4] FP32）＝队81 c2 沿 verbatim·keys 398→401·0 新参数 0 主干布局变化；
- **D2** 只读观察口 38 位（embed＋36 层＋norm·4B 36 层对位 0.6B 28 层——层数随 cfg 自适 0 硬编码）＝T3-补段 三不纪律沿；
- **D3** 调用链 per-step 120 写点＋state[1]=末层 EMA(α=0.1)＝c2 沿；
- **D4** 同种子重播底座新实例配对消融＝判据 v2 锚沿（逐位同 max|Δ|=0·非零 fail-loud rc=21·0 席侧定谳·判读权 PI/验收位/dsh 供裁〔A.45〕·1e-3 宽报警线如实录）——4B 位非逐位两读如实呈（队81 D4 v2 EXIT21 先例沿·甲 数值噪声／乙 泄漏候选·A.28 收敛判定面随验收）；
- **D5** 产物保留 WORK 域＝队81 形沿（处置候编排/PI）；
- **STRC-J1/J2/J3/J4＋ES-STRC 四族**（KEYMIX 白名单 3 键／BASEDRIFT 三 shard sha 恒等组／NONFINITE 每 10 步／WALL 1500s＋DISK）＝PR_STRC 判据族承沿 0 改写。

## §三 键位适配制件域说明（398 vs 311 的适配位）

1. 多 shard 载入＝index.json weight_map 有序合并（0 硬编码文件名·A1）；
2. 键位硬线换锚＝311→398（队105 承录·A2·本位即「4B 键位适配」语义本体）；
3. 观察口层数自适＝cfg.num_hidden_layers 自取（4B 36 层 vs 0.6B 28 层·A2 键位适配伴随面）；
4. 白名单 3 键语义不变面＝habit_carrier_state/step＋habit_dual_gate 顶层级键名逐字沿（键位适配≠键名改·结构编辑落点语义面恒）；
5. BASEDRIFT 三 shard sha 恒等组（单文件→三文件·A6）。

—— 爱丽丝-算法架构师｜2026-12-18 21:0x+08:00｜队124 乙腿 4B 键位适配制件设计冻结注（先钉后行使·0 按结果调线）

## §四 [fix-124] 值面修面承录（A.1 自错即诊即修·append-only·v1 留证 0 触）

- **触发**＝v1（batch4）MAIN face backward 段 CUDA OOM 判死（21:2x·torch.OutOfMemoryError 实录：已分配 22.19GiB＋请求 1.16GiB > 23.52GiB·traceback 全文＝seg_F124_poll3 stdout＋nohup_4b_v1_crash.log byte-exact 拉回 `pull 证 seg_G124_pull_v1log.json`）；
- **修面**＝v2 `827d23028dad3134`〔实算〕/398 行＝BATCH 4→2 重钉（16.1G 权重+梯度＋≈1.9G logits/CE＋≈2.2G 激活 ≈20.2G < 23.52G·3G+ headroom）＋PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True 碎片面修面（OOM 报错原文建议径）；
- **v1 留证**＝nohup_4b_v1_crash.log（4,659B）＋strcdeep4b_j1_base_axes_v1crash.json（50,772B）机面隔名＋本地 byte-exact 拉回（seg_G124_pull_v1log/pull_v1j1 双 MATCH）·v1 崩溃前底座三 shard sha PRE 已实录↔队105 承录逐位合（328a91d3122359d5/6cd087b316306a68/e4bf436957184f4e·BASEDRIFT 无虞＝崩溃点在显存段·底座 0 写）；
- **先钉后行使链 mtime 如实录**＝[修正] 修面注 append 遇 root:root 权限阻（21:2x·Operation not permitted 留证）·v2 上盘（seg_C124_up_v2 MATCH 21:26:5x）先于本 §四 落盘（21:2x Write 径）＝修面冻结链实际由 v2 件头注释承载（BATCH 修面理由＋OOM 留证路径 verbatim 在 v2 件内·先于点火 21:27:03 上盘）·本 §四 系事后补录档·0 内容差·如实录 0 掩。

## §五 [fix-124b] tied 别名修面承录（A.1 自错即诊即修·append-only·v2 留证 0 触）

- **触发**＝v2 KEYMIX 判死（21:30:52·`new=4 gone=0 in_whitelist=3 outside=1 outside=['lm_head.weight']`·verdict_deep4b_v2_keymixkill.json 留证）＝**键位适配伴随面缺位**：0.6B 行 ckpt 显含 lm_head.weight（0.6B J1 轴册 `d8e14380d1e75b4f` 311 键含 lm_head 直证）而 4B ckpt 绑射 omit（4B J1 轴册 398 键 0 含 lm_head 直证·`pull_strcdeep4b_j1_base_axes.json`）·state_dict() 却含 tied 别名 → KEYMIX new=4；
- **修面**＝v3 `57d91e7cca2f46cd`〔实算〕/402 行＝落盘前 tied 别名剔除（`lm_head.weight ∉ base ∧ tie_word_embeddings=True` 双条件门·0.6B 行语义 product＝base＋3 白名单键恒·0 判据改写·KEYMIX 白名单 3 键语义不变面）；
- **键位适配语义注**＝本修面位系「4B 键位适配制件域」本体伴随位（绑射差＝0.6B 311↔4B 398 键位差构成面之一：层数 28→36 ＋88 键·lm_head 显→omit −1 键·embed/norm 同名）·非判据调线；
- **v2 留证**＝nohup_4b_v2_keymixkill.log（5,670B）＋verdict_deep4b_v2_keymixkill.json（83B）机面隔名留证·MAIN 面 120 步全绿（wall 33.4s·GPU util 峰 85%·376.85W）在 v2 log 留证＝MAIN 面键位适配已直证毕·判死点仅在落盘 KEYMIX 门；
- **先钉后行使链**＝v3 修面注（本 §五·Write 径 21:3x）与 v3 上盘（seg_C124_up_v3 MATCH 21:34:5x）近乎同时·v3 件内 [fix-124b] 注释先于点火 21:35:04 上盘＝冻结链由 v3 件头承载·0 按结果调线。
