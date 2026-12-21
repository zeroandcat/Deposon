# 回执——guard v4.3 ROUNDS 修复窗（A1-a·爱丽丝席·2026-12-03）

- **席**：爱丽丝-算法架构师
- **任务源**：PI 2026-12-03 12:33 批量裁决帧 A 束 A1-a（GOAL v2.189 在册承位：「guard v4.3 ROUNDS 修复窗（爱丽丝·L106 一行改＋selftest 生产态补测·部署候机窗）」·审定＝主控验收位）
- **缺陷底本**：GOAL v2.170 实录——fuse_breaker_v43.sh L106 `ROUNDS="${FUSE_TEST_ROUNDS:-1}"` 无条件默认 → armed 后仅采 1 样自退（生产态保险语义失效）·双机 log/进程实证·部署件指纹 `4cf08e90c5d16961`·T1 SELFTEST 系 SELFTEST 态未暴露
- **窗性**：案头修复窗·0 开机 0 GPU 0 SSH 0 凭据 0 web（全程纯案头·机器重开权唯 PI 遵循）
- **执行时窗**：2026-12-03 16:34–16:4x（Asia/Shanghai）

---

## 一、缺陷底本实核（定位前置·任务书步骤 1）

1. **工作区定位**：Glob/Grep 全树扫 `fuse_breaker_v43.sh` 与 `FUSE_TEST_ROUNDS` 命中面逐件甄别——v4.3 源件副本唯一候选＝`handover/爱丽丝_guard_v4.3_20261202/fuse_breaker_v43.sh`（guard v4.3 设计件/selftest 同目录在册位）。
2. **候选副本指纹实算**＝sha256 前 16 位 `4cf08e90c5d16961` ↔ GOAL v2.170 在册部署件指纹 **逐位合 ✓**（实算 0 预填）。
3. **双机取证件互证**（`experiments/读数拉回现态实核窗_鲍勃_20261203/` 产出·本窗只读引用 0 触）：
   - `guard_v43_L106_机1.txt`／`guard_v43_L106_机2.txt`：两机 L106 实录均为缺陷原样 `ROUNDS="${FUSE_TEST_ROUNDS:-1}"`；
   - 两取证件内嵌 sha256 全长 `4cf08e90c5d16961...` 前缀与本地实算合（机1 件 mtime 12-03 01:06:40／机2 01:05:48）＝双机部署件同源逐位。
4. **缺陷机制面确认**（源件实读）：
   - L106：`ROUNDS="${FUSE_TEST_ROUNDS:-1}"`＝不分子态无条件默认 1；
   - L226：`while [ "$N" -lt "$ROUNDS" ]`＝主循环采样以 ROUNDS 为界；
   - → 生产态（armed·SELFTEST=0）未显式注入旋钮时仅采 1 样即退出循环＝进程自退，F1–F7 判据面全失效（保险语义失效机制面与 v2.170「仅采 1 样自退」实录逐位对合）；
   - **T1 SELFTEST 未暴露机制**＝selftest_v43.sh 既有全部轮（r1–r10c）均显式注入 `FUSE_TEST_ROUNDS=...`（实读 L41–L120 逐轮核实）＋SELFTEST 态收尾显式 ROUND-DONE/exit 0 面——缺陷只蛰伏于生产态默认径；
   - v2.170 应急重挂（0 改脚本）＝`FUSE_TEST_ROUNDS=2400 FUSE_ARMED_IDLE_ACTION=shutdown`（机2 pid 7815／机1 pid 7203）——本修复生产默认沿此实锚口径。

## 二、L106 一行改（修复本体·任务书步骤 2）

**修复后 L106 全行**：

```bash
ROUNDS="${FUSE_TEST_ROUNDS:-$(( SELFTEST == 1 ? 1 : 2400 ))}"  # 【A1-a 修复·2026-12-03·PI 12:33 兑付】默认轮数两态分离：TEST 默认 1 维持·生产态默认 2400（沿 v2.170 重挂实锚口径·armed 后不再无条件回落 1 样自退·旋钮显式注入仍优先·0 改其余语义）
```

**diff 单行留证（unified diff 全文·恰 1 行改动 −1/+1）**：

```diff
--- fuse_breaker_v43.sh.pre	2026-12-03 16:36:35.157064146 +0800
+++ fuse_breaker_v43.sh	2026-12-03 16:36:40.781321772 +0800
@@ -103,7 +103,7 @@
 F7_ACTION="${FUSE_ARMED_IDLE_ACTION:-alarm}" # a 面恒伴随(默认 alarm)|shutdown=b 面显式启用（机侧注入·PI 15:47 C1=b+a 裁毕）
 SEQ_MAX="${FUSE_SEQ_MAX:-2}"                 # 动作全序列有界 ≤2 遍（kimi finding#6）
 VERIFY_N="${FUSE_VERIFY_N:-3}"               # 动作后存活自证复核轮数
-ROUNDS="${FUSE_TEST_ROUNDS:-1}"
+ROUNDS="${FUSE_TEST_ROUNDS:-$(( SELFTEST == 1 ? 1 : 2400 ))}"  # 【A1-a 修复·2026-12-03·PI 12:33 兑付】默认轮数两态分离：TEST 默认 1 维持·生产态默认 2400（沿 v2.170 重挂实锚口径·armed 后不再无条件回落 1 样自退·旋钮显式注入仍优先·0 改其余语义）

 mkdir -p "$O" || { echo "preflight: O dir 不可建 fail-loud" >&2; exit 10; }
 log(){ echo "[$(date '+%F %T')] $*" >> "$LOG"; }
```

**四态行为沙盒预验证**（动源件前先行·0 臆改）：

| 态 | SELFTEST | FUSE_TEST_ROUNDS | 解析值 | 判 |
|---|---|---|---|---|
| A TEST 默认 | 1 | 未注入 | 1 | 原 SELFTEST 语义维持 ✓ |
| B 生产默认 | 0 | 未注入 | 2400 | armed 不回落 1 样 ✓ |
| C 生产＋旋钮 | 0 | 777 | 777 | 旋钮优先·env 兼容 ✓ |
| D TEST＋旋钮 | 1 | 5 | 5 | 旋钮优先·env 兼容 ✓ |

**0 扩声明**：修复面＝L106 单行·diff 恰 −1/+1·超本缺陷 0 扩（F1–F7 判据面/动作面/旗面/SELFTEST 面/退出码契约 0 触）；`bash -n` 语法检查 rc=0。生产默认 2400＝v2.170 应急重挂实锚口径承袭（候选位·沿件内既有「候校准」口径候机侧 T0 校准·INTV=60s 时约 40h 观测窗；PI 若另有裁值沿 `FUSE_TEST_ROUNDS` 旋钮 0 改码即可覆盖）。

## 三、selftest 生产态面补测（任务书步骤 3）

**扩轮**（selftest_v43.sh append 式扩·既有 r1–r11 断言行 0 触·头注补扩轮注记 1 行）：

- **r12_prod_rounds**（4 断言·生产态默认轮数断言）：本体 L106 行 `sed -n '106p'` 直读提取后 `eval` 解析级断言（0 转写·源件直证）——
  1. 本体 L106 两态分离表达式形态（sed 106p 直读·0 转写）；
  2. 生产态（SELFTEST=0·未注入）默认＝2400（armed 后不再无条件回落 1 样）；
  3. TEST 态（SELFTEST=1·未注入）默认＝1（SELFTEST 语义 0 动维持）；
  4. 旋钮显式注入覆盖＝777（env 旋钮兼容·重挂径不变）。
  ※ 生产态本体运行＝机侧待测面（O=/root/... 案头环境不可写·0 假跑 0 编造）——本体行提取 eval 解析级断言＝本窗案头可达的最强实证位，机侧本体运行实证候机窗（与部署面同窗）。
- **r12b_test_default**（1 断言·TEST 态默认 1 轮本体实证）：0 注入纯净默认态本体跑 → `SELFTEST-ROUND-DONE rounds=1` 实证。

**实跑结果（全绿·rc=0 实跑留痕）**：

- 实录件＝`handover/爱丽丝_guard_v4.3_20261202/selftest_v43_案头干跑实录_20261203_A1a修复后.log`（新立件·与 12-02 旧实录并存 0 覆盖·fp16 `5a425ec04134927c`）
- SUMMARY＝**rounds=17 pass=49 fail=0**·退出码 **rc=0**（2026-12-03 16:37:40 实跑·host=bj2-qingyan-claw-v9）
- 新增 5 断言全 PASS；既有 r1–r11 44 断言全 PASS＝修复对 TEST 态 0 语义影响的实证面（r12b 纯默认态 rounds=1 亦即 TEST 态旧行为不变的正面实证）。

**selftest 扩轮 diff**（全文留证私区 `diff_selftest_A1a.txt`·＝头注 +1 行＋r12/r12b 段 +20 行·0 触既有断言）：

```diff
@@ -5,6 +5,7 @@
 # 轮矩阵＝v4 在册 r1–r9 承袭＋v4.3 新增 r2b/r9b（GAGE 注入用法轮）＋r10/r10b/r10c（F7 双动作序列轮·PI 15:47 C1=b+a 裁毕态·C 束闭合窗扩）
 # 两必过定义（机面收尾回执 §八口径承袭）：注入轮断言逐轮命中＋空轮 LEVEL2 全 0 误报 0＋旗面自清
 # ※ 本 harness 案头干跑（无 GPU 本地环境）≠机侧待测面——机侧（有卡窗·部署位）0 预填候窗。
+# ※ 2026-12-03 A1-a 修复窗扩轮（PI 12:33 兑付·爱丽丝席）：新增 r12_prod_rounds（生产态默认轮数解析级断言·本体行提取 eval 0 转写）＋r12b_test_default（TEST 态默认 1 轮本体实证）——承 v2.170 ROUNDS=1 生产态自退缺陷修复（fuse_breaker_v43.sh L106 两态分离）。
@@ -129,6 +130,26 @@
 (r12_prod_rounds／r12b_test_default 两轮共 +20 行——形态断言×1＋生产态 2400／TEST 态 1／旋钮覆盖 777 解析断言×3＋TEST 纯默认态本体轮 rounds=1 断言×1·全文见私区 diff 留证)
```

## 四、指纹台账（sha256 前 16 位·全实算 0 预填·任务书步骤 4）

| 件 | 态 | fp16 |
|---|---|---|
| handover/爱丽丝_guard_v4.3_20261202/fuse_breaker_v43.sh | pre（＝双机部署件指纹逐位合） | `4cf08e90c5d16961` |
| handover/爱丽丝_guard_v4.3_20261202/fuse_breaker_v43.sh | **post（修复件·部署目标件）** | **`713e304f425b85c5`** |
| handover/爱丽丝_guard_v4.3_20261202/selftest_v43.sh | pre | `7758d205e8dc6591` |
| handover/爱丽丝_guard_v4.3_20261202/selftest_v43.sh | post（扩轮后） | `77213978abe467e3` |
| handover/爱丽丝_guard_v4.3_20261202/selftest_v43_案头干跑实录_20261203_A1a修复后.log | 新立 | `5a425ec04134927c` |

留证位（席位私区·`agents/6af675ea2ac8b49dca4b0351/guardv43_rounds_fix_20261203/`）：`fuse_breaker_v43.sh.pre`（fp `4cf08e90c5d16961` 原样）／`selftest_v43.sh.pre`（fp `7758d205e8dc6591` 原样）／`diff_fuse_breaker_A1a.txt`／`diff_selftest_A1a.txt`。

## 五、部署面挂注（候机窗随路双机替换·0 擅开机·任务书步骤 4 后半）

- **部署目标位**（v4.3 在册部署面）：双机 `/root/autodl-tmp/runs/fuse_breaker.sh`（现部署态 fp `4cf08e90c5d16961`＝本修复 pre 态逐位同源·双机取证件互证）。
- **替换件**：修复件 fp16 `713e304f425b85c5`（本窗 post 态·`handover/爱丽丝_guard_v4.3_20261202/fuse_breaker_v43.sh`）。
- **执行窗**：候下一机窗（PI 亲自开机·机器重开权唯 PI）随路双机替换；替换程序＝旧件归档留痕 → 修复件落位 → fp 复核（fuse-start 行 fp16 自录＝部署核位）→ SELFTEST 面机侧核（r12 解析面＋armed 面 log 目视）——0 擅开机 0 SSH 0 远端触碰，本窗机侧动作 0。
- **过渡态如实注**：双机现态＝v2.170 应急重挂 env 旋钮（`FUSE_TEST_ROUNDS=2400`）在防——重挂态与本修复生产默认同口径（2400），过渡窗风险受控；修复件替换后重挂旋钮可留（同值冗余无害）或随路撤（默认即 2400）——撤留候 PI 一行·0 自裁。

## 六、红线自查

| 红线 | 态 |
|---|---|
| fail-loud | 源件本地实算命中（指纹逐位合）·0 命中分支未触发·0 臆改 0 臆建 ✓ |
| 0 动已验代码原则 | 修复面＝PI 12:33 A1-a 已裁授权窗（L106 一行改＋selftest 生产态补测）·授权面内最小改动 ✓ |
| append-only | 回执/实录/私区留证均新立件·在册记录件（GOAL/README/board/既有回执）0 触·源件与 selftest 修改＝授权修复窗内·pre 态副本＋diff 双留证 ✓ |
| 0 编造 0 预填指纹 | 全指纹本窗 sha256sum 实算（前缀 16 位）·0 预填 ✓ |
| 凭据 | 0 接触 0 落盘 0 复述 0 回显 ✓ |
| 显式席名 | 爱丽丝席 ✓ |
| 0 擅开机 0 GPU | 全程纯案头·机器类 0 动作·0 SSH ✓ |

## 七、候 PI／验收位

1. **部署**＝候机窗随路双机替换（§五·0 自排 0 自启·机器重开权唯 PI）。
2. **生产默认 2400 裁值确认**＝沿重挂实锚口径候选位；PI 另裁他值时沿 `FUSE_TEST_ROUNDS` 旋钮覆盖（0 再改码）。
3. **替换后重挂旋钮撤留**候 PI 一行（§五过渡态·0 自裁）。
4. **主控验收位**＝本回执指纹台账独立复算＋diff 单行复核＋selftest 实录 rc=0 复核。

（回执自指纹 0 自嵌·由群短讯回执另行实算呈报）
