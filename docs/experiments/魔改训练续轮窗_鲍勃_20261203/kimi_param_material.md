# 续轮参数双审材料包（鲍勃席·2026-12-03 01:5x·夜间授权径 kimi+lean 双审·0 兜底代答·PI 翻案权保留）

## 〇、你的任务
PI 2026-12-03 01:14:35 帧「双机空转！点火训练！挂防空转！」直兑·魔改训练续轮窗（承 PI 12-02 07:44:55/07:52:12 原任务书「魔改训练续轮窗·0.6B/4B 真双绑收敛面·判点承 PR_4B/PR_CG2 0 重钉」）。执行席需定续轮参数（步数/臂/预算），PI 未裁关键面由你（kimi）+lean（机械一致性核查）双审代裁。请基于以下在册材料给出：
1. 机2（4B 载机）续轮参数建议：--train-steps 步数/臂序/是否全三臂；
2. 机1（0.6B 载机）续轮面做什么（是否第三轮全链复火）；
3. 预算面提示（wall 估算）。
只依据给定材料，不引入外部知识；给出建议+依据+两义并列（如有）+效力边界。你不代 PI 终裁。

## 一、在册判读记关键面（判读记_cg4b5 sha16 846ee91a·kimi 前判·B1 甲采认转基准）
- 根因综合：「直接失效面是探针 ACK/读取行为未建立；最相容的训练层解释是 100 步短链内未收敛；charge 挂起是 A/B 同质化的待证结构共因。现有材料不足以裁定唯一上游根因。」
- 乙位（LoRA 容量×100 步不足）：「采认"短链未收敛/训练不足"这一最强相容解释；容量上限及"步数必然不足"存疑」——材料不能区分：①仅训练步数/训练信号不足②r16 scale0.25 容量限制③记忆读取未建立④已学内部状态但未形成 MISS/ACK 输出行为。
- 甲位（charge 挂起）：「可列为 A/B 同质化的重要候选共因，不可升级为三臂 hits=0 的单根因」。
- 0.6B 对照效力边界：不可据此判定 4B 退步/底座不足；不可数值代比；两窗存在 1000 步对 100 步、原生锚对自锚、charge 实载对挂起差异。

## 二、validator 材料产出窗机械实测（M1 cross_arm_stats_val_20261203.json）
- validator 候选 v0.1 对 cg4b5 三臂拉回读数包：label=INVALID(G-C1)·judgable=false·gate_pass=false·G-C1 cells 全 null/false（校准带系 0.6B 域不带 4B 自锚窗·对表面如实录）·n_A=n_C=256·hits_A=hits_C=0·band_exact=3/256·A>C 方向钉定不得当实测结论（G2 丙两义维持）。
- M2：三臂 hits=0×3·never_written_ack_rate=0.0×3·armA/B 四分类逐位同（FAB_VAL=255/FAB_TXT=1）·armC（frozen）170/86 分裂。
- M3：s0 自锚 charge_sha256='4B-GATE0-SELF-ANCHOR'×3·gain_vs_s0 {kl:0,bacc:0}×3·viol/flip/drift 全 0·executor_audit SELF-CONSISTENT。

## 三、链史 wall 实测（锚定预算估算）
- 4B（机2·cg4b5·100 步/臂）：smoke 20 步 292.5/285.8/294.7s；armA 13:11:45→14:15:34（63m50s）；armC 63m30s；armB 65m9s → ≈38.4s/步·100 步含终评。--train-steps 1000 估 ≈10.7h/臂·三臂 ≈32h（wm-patience 早停可缩）。
- 0.6B（机1·cg2b·1000 步 FULL·早停保留）：链总 02:10:51→06:03:36 ≈3.9h（armA 610 步 wm-patience 早停）。
- 链末自动关机双保险在链内（sleep60→sync→shutdown 尝试）＋guard F7 armed（armed+无链+空载 40min→关机）＝链毕不空转。

## 四、0.6B 面现态（机1）
- cg2b（12-01 02:10 FULL 1000）：armA hits=145/fab 0/0/other 111·gain kl 0.1586·best 450·早停 610 步；armB/C hits=0 fab_txt=256。
- cg2c（12-01 08:55 FULL 1000·同配置同 seed 族）：armA hits=0/other=256（空输出）·gain kl 0.15574·best 450·早停 610；armB/C hits=0 fab_txt=256。
- 两轮 armA 行为分立（145 vs 0/other=256）＝0.6B 复现性问题在档·判读权 PI。
- FTFB 基线口径（PI D1 甲定谳）＝「双象真双绑的0.6B与4B魔改训练完成」。

## 五、在册口径约束（0 重钉 0 擅改）
- PR_CG2 Q3（PI 10:23 A② 裁）：「自择新编，不限预算，路虽远行则将至」——臂/步数/预算执行席自择＝全链三臂 A→C→B×1000 步/臂（TOTAL=1000 在册口径）。
- PR_4B §二：4B 侧短链 100 步/臂系窗内自择，「全链面候 PI 排程」——PI 01:14:35 点火令＋夜间授权＝排程事件（先斩后奏候晨追认）。
- 0 动已验代码：deepen_r33_4b.py（79794c67） deepen_r33.py（db2b278b） exec/thermo/criteria/pv13 全 0 触——续轮不得加 resume 代码径（须动已验代码＝红线禁）；4B 续轮＝--train-steps N 自 ckpt_500 起点重跑（100 步轮 gain=0·起点等价）。
- 链编排先例：4B 链＝preflight→preview13 自检→smoke 20×3→calib→freeze-manifest→A→C→B→CHAIN-DONE→链末关机保险；0.6B 链＝preflight→calib→freeze-manifest→A→C→B（无 smoke）→CHAIN-DONE→链末关机保险。
