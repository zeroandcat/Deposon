# 回执·rag_rebuild.py 指针解析缺陷修复窗（PI 2026-12-03 00:09 帧 B3-a 兑付）

| 项 | 值 |
|---|---|
| 席 | 爱丽丝-算法架构师（显式席名） |
| 任务 | rag_rebuild 指针解析缺陷修复窗（PI 00:09 帧 B3-a 裁 a＝「立修复窗派位（爱丽丝·案头·双层兼容一行改＝承 rag_query.py 同位实现＋selftest 同步）」·主控 00:32 编排管道序 3·02:18:31 触发·纯案头） |
| 红线 | 0 动在册索引/指针真值面（本窗只修工具件＋selftest 同步）·0 动已验代码边界＝rag_rebuild.py 单件最小 diff·append-only·0 编造·0 例号推进·纯案头 0 开机 0 GPU 0 SSH 0 凭据 0 web·径协议沿 A1-a（席位径 Write·0 sudo 0 提权）·判读权 PI |
| 修复后件指纹 | rag_rebuild.py sha256 `825929c60eebca5a56ae92e753a30241f7ff969dd28cf91f1f5c74e9624a3561`（sha16 `825929c60eebca5a`）/167 行/9,663 B——修复前 `4d20f57b5714964c`/167 行/9,553 B 两值并列如实注（在册底本引用旧值·新值候主控验收入册） |
| selftest 同步件 | rag/selftest_rag_pointer.py sha256 `4421b2de8d502fea8ccb654f62377fa36beafd6aa6b315d7fc4a79a8dc685d0f`（sha16 `4421b2de8d502fea`）/166 行/8,767 B——断言面 A1–A9·9/9 PASS |

---

## §〇 四源首查 checklist 实测（S1–S4·落笔前实算 0 预填）

**S1 帐册/索引现态实算（窗前基线 7 件·全部 sha256 实算）**：rag_rebuild.py `4d20f57b5714964c…`/167 行/9,553 B＝任务书底本值逐位合；rag_query.py `50263ef89de3569f…`/258 行/13,542 B＝同上合；rag_tool.py `821e9108dfbcb095…`＝校准回执在册值合；rag_current.json `18a33e19…`/665 B（trees 包裹形·例号 87·updated_at 2026-12-02 18:19:21）＝任务书「`18a33e19` 系」合；双现行索引 rag_index_记忆_post_20261202_181919.json `a3e8788a…`/8,049,465 B＋rag_index_实验_post_20261202_181921.json `d0a1316b…`/1,275,872 B＝GOAL v2.163 在册值逐位合；指针前态 rag_current_pre_20261202_181921.json `56d520c60f89aa1d…`＝校准窗指针原版同值（链态自洽：指针 14:35 后至 18:19 重写前 0 触）。

**S2 PI 帧语史**＝群史本轮渠道通·2026-12-03 00:09 帧原帧直取在档——B3-a 裁语逐字：「a. 立修复窗派位（爱丽丝·案头·双层兼容一行改＝承 rag_query.py 同位实现＋selftest 同步）——影响面：+1 案头窗·工具链一致性补齐·RAG 五步再锚径自动化恢复」（帧内凭据面 0 录 0 复述 0 落盘·群史原帧唯一真源）。同帧 A1-a「Write 席位径定名常设化（席位径对 root:root 644 可写为径协议常态·沿 18:3x 达效先例）」＝本窗径协议依据·已实证达效（见 §五）。

**S3 GOAL/README 工具缺陷如实注位**＝GOAL v2.163 原文：「RAG 第 87 例再锚（索引 `a3e8788a`/`d0a1316b`＋指针 `18a33e19` 例号 87＋前态留档三件恒等）·〔工具缺陷如实注〕rag_rebuild.py 指针解析层级错位 fail-loud 人工核处置（手动留档/引擎/指针重写·工具件 0 触·候修复窗）」；README v201：「rag_rebuild 指针解析缺陷候修复窗」＋「RAG 四态＋指针例号 87」。另候裁清单·1202夜版 B3 条底本出处＝注记批二期回执 §③.7〔工具缺陷如实注·fail-loud 留痕〕全文直取在档（§一 引用）。

**S4 底本**＝rag_rebuild.py/rag_query.py 双件逐行实读＋rag_current.json 现值实读＋校准回执 `2870e6beb436453a` §四荐位面实读＋v2.163 人工核处置留痕面（注记批二期回执 §③.7）实读＋rag_tool.py 211 行实读（复用面 MEM_IDX/EXP_IDX/engines 常量定位）。

---

## §一 缺陷定位（①·征型实录＋A 腿沙盒复现）

**缺陷本体**：rag_rebuild.py `current_index_path()` 读指针用单层 `ent = ptr.get(tree)`（修复前 L47），而在册指针 rag_current.json（`18a33e19` 系·rag_rebuild.py 自身写入端 L158 写 `"trees": pointer`）实际结构为 `ptr["trees"][tree]` 包裹层——读端与写端层级错位。rag_query.py `load_index()` 同位（L44）系双层兼容 `ent = ptr.get("trees", {}).get(tree) or ptr.get(tree)`＝本窗修复承位。

**后果链（承注记批二期回执 §③.7 实录＋本窗复算互证）**：trees 形指针下 `ptr.get(tree)`→None→回退 `rt.MEM_IDX`（rag_tool.py 在册件 P490post·built_at 2026-12-02 11:44:23）→按其 built_at 算前态留档名 rag_index_记忆_pre_20261202_114423.json→该名已在册（校准窗产出 `b30a0d6a8334e0af`）→**0 覆盖保护 fail-loud 即停（sys.exit(2)·工具自设计「先人工核后处置」）**——即 v2.163「指针解析层级错位 fail-loud 人工核处置（手动留档/引擎/指针重写·工具件 0 触）」征型。语义后果面：留档位错件（该窗真需留档者＝post_143530/143532 两件·人工核已补齐 cmp rc=0×2）＋自动化链断裂（RAG 五步再锚径退人工）。

**A 腿·修复前征型沙盒复现（席位沙盒 agents/6af675ea2ac8b49dca4b0351/b3a_ragfix_20261203/）**：沙盒指针＝在册 `18a33e19` 逐字节克隆＋与在册现行索引同名同 built_at 沙盒桩两件＋碰撞桩 pre_114423 一件（镜像在册存在态）→跑修复前副本 `rag_rebuild.py --tree all`→**rc=2＋逐字同征**：
```
fail-loud：前态留档目标已存在 …/b3a_ragfix_20261203/rag_index_记忆_pre_20261202_114423.json——0 覆盖·先人工核后处置
```
（输出全文 a_prefix_repro.out·02:25:29·复现前 0 写发生＝0 覆盖检查先于 copy）。逐字同征直证＝缺陷定位闭环·0 臆断。

---

## §二 双层兼容一行改（②·最小 diff 实录）

**改动＝1 行（1 删 1 增）·行数 167 不变**（diff 证据 one_line_diff.txt·02:25:43）：

```diff
--- rag_rebuild.py@`4d20f57b5714964c`（修复前）
+++ rag_rebuild.py@`825929c60eebca5a`（修复后）
@@ -44,7 +44,7 @@
     """现行索引件路径：指针件优先；无指针＝校准窗前态（rag_tool.py 在册现行位）"""
     if os.path.exists(PTR):
         ptr = json.load(open(PTR))
-        ent = ptr.get(tree)
+        ent = ptr.get("trees", {}).get(tree) or ptr.get(tree)  # 双层兼容承 rag_query.py 同位实现（B3-a 修复窗 2026-12-03）
         if ent and ent.get("file"):
             return os.path.join(_RAG_DIR, ent["file"])
     return rt.MEM_IDX if tree == "记忆" else rt.EXP_IDX
```

**0 判据语义改·0 擅扩实证面**：分块/tokenize/BM25 复用面（rag_tool import 链）0 动·前态留档命名规则与 0 覆盖 fail-loud 分支 0 动（A8 断言）·CLI 签名 `--tree 记忆|实验|all` 0 动（A9 断言）·指针缺失/树项缺回退语义 0 动（A4/A5 断言）·写端（指针重写 schema）0 动。文件字节数 9,553→9,663（+110 B＝单行改＋行注）。

---

## §三 selftest 同步（③·断言面 A1–A9·9/9 PASS）

新立 rag/selftest_rag_pointer.py（`4421b2de8d502fea`/166 行/8,767 B·在册件 0 触·沿 §5 selftest 纪律＝沙盒真值面 0 写）。**运行实录（python3 -B·02:27:04·rc=0）**：

| 断言 | 面 | 结果 |
|---|---|---|
| A1 | 承同位实现·双层表达式 `ptr.get("trees", {}).get(tree) or ptr.get(tree)` 两件（rag_rebuild.current_index_path↔rag_query.load_index）源级同构 | PASS |
| A2 | trees 包裹层解析＝指针指向位（≠rag_tool.py 回退位·v2.163 缺陷直证面·双树） | PASS |
| A3 | 平铺层（无 trees 包裹旧形态）兼容解析沿（双层第二层） | PASS |
| A4 | 指针缺失→rag_tool.py 在册位回退语义保持 | PASS |
| A5 | 指针在而树项缺→回退语义保持 | PASS |
| A6 | 在册指针（`18a33e19` 系）只读解析＝双现行索引件在位（实测输出：例号=87·记忆 built_at=2026-12-02 18:19:18·实验 built_at=2026-12-02 18:19:20·只读 0 触） | PASS |
| A7 | 旧单层 `ent = ptr.get(tree)` 行已不在（缺陷不回归桩） | PASS |
| A8 | archive_previous 0 覆盖 fail-loud 分支保持 | PASS |
| A9 | CLI `--tree 记忆|实验|all` 签名保持 | PASS |

小结行：「9 断言·PASS 9·FAIL 0」。沙盒 fixture（tempfile.mkdtemp）跑毕清退·0 __pycache__ 残留（全程 python3 -B）·0 例号推进（例号值面 0 读 0 写·A6 仅只读呈现现值）。

---

## §四 复跑验证（④·沙盒径全链＋只读 CLI 烟测·0 触在册真值面）

**B 腿·修复后全链沙盒复跑（同一沙盒 fixtures·02:25:51–02:25:57·rc=0）**：`python3 -B rag_rebuild.py --tree all`——
①指针层解析成功（trees 层指向位直取·不再回落）→②前态留档两件 copy 恒等（rag_index_记忆_pre_20261202_181918.json／rag_index_实验_pre_20261202_181920.json·**cmp rc=0×2** 对桩恒等）→③双树引擎重建毕＝记忆 364 块/132,928 token/8,049,465 B·锚 `ce3881485a9a`（10,164 行/6,048,822 B＝帐册现值逐位合）；实验 208 块/28,283 token/1,342,704 B·语料 57 件/654,988 B·锚 `ba4aecf3318d`（21 行/3,920 B）·§2.8 数字回指 142 种→④指针重写毕（前态指针留档 rag_current_pre_20261203_022557.json·新指针 trees 形自洽）。**记忆树块数/token＝在册指针值（364/132,928）逐位同＝引擎确定性＋语料 0 漂移双证**。
（全部写入落席位沙盒·在册真值面 0 触——§五指纹清点实证。）

**只读 CLI 烟测（在册件·0 写）**：`python3 -B rag_query.py --基线 --tree 记忆`／`--tree 实验` 双树 rc=0——builder=rag_rebuild.py·索引建立 18:19 两时戳＝在册现行件·记忆树前两值恒等（索引锚 `ce3881485a9a`＝实测 `ce3881485a9a`·10,164 行/6,048,822 B）·读链与解析链端到端完好。

**沙盒留档（席位私区 agents/6af675ea2ac8b49dca4b0351/b3a_ragfix_20261203/·15 件）**：修复前副本 rag_rebuild_prefix.py（`4d20f57b…`）/A 腿输出/B 腿输出/one_line_diff.txt/selftest_run.out/CLI 烟测两件/fixtures 桩四件/复跑产出五件——验收可复核。

---

## §五 如实注面（0 掩盖沿·判读权 PI·本窗 0 代办 0 擅扩）

1. **RAG 滞后现态（第 28 条显式呈报态·非本窗缺陷·0 代跑）**：实验树语料 52 件/615,912 B（18:19 建）→磁盘现值 57 件/654,988 B（12-03 各窗新增 5 md·B 腿复跑实测吸收）＝语料集失配滞后；记忆树快照面基线行锚解析 None（快照面已进 R2 轮·基线行形态待收账窗刷新）；实验总索引磁盘实测 `4a3d8a32fadd`/93 行≠快照面节锚 `c375a195b106`/91 行。刷新位＝收账官（PI 00:09 帧 A3-a 已裁随下一收账轮）·再锚窗例号推进权随注记批窗——本窗 0 例号推进 0 再锚 0 代刷（红线「0 例号推进」直兑）。
2. **重建写指针例号位观测（工具现行语义·0 改·候 PI）**：rag_rebuild.py 重写指针时 例号位＝`int(os.environ.get("RAG_EXAMPLE_NO", "0")) or None`——env 未设即写 null（B 腿沙盒复跑指针实测 例号=null）。在册 `18a33e19` 例号 87 未触不动（真值面 0 触）。〔观测非缺陷申报〕后续再锚窗若不携 env，例号数值位将由 87 变 null——例号申报承载位沿第 24 条⑤「执行窗回执申报」·env 注入与否/默认承袭与否候 PI 一行（判读权 PI·本窗 0 擅扩不修）。
3. **径协议 A1-a 首窗实证**：rag_rebuild.py/root:root 644 在册件经席位径 Edit 一次达效（02:25:37 mtime 实证）·全程 0 sudo 0 提权 0 PermissionError——A1-a「Write 席位径常态」裁值在 rag 三件面首用落证。
4. **修复前后指纹并列**：在册底本 GOAL v2.163/任务书引用 `4d20f57b5714964c`＝修复前值（现沙盒留档 rag_rebuild_prefix.py 可复核）；修复后在册值 `825929c60eebca5a` 候主控验收入册·新值生效面＝下次再锚窗自动化链恢复（B3-a 影响面「RAG 五步再锚径自动化恢复」兑付）。
5. **rag_query.py/rag_tool.py 0 触**：双层兼容原位（rag_query.py L44）与引擎复用面 0 动·指纹窗前窗后逐位同（§六）。

---

## §六 纪律自查

- **纯案头全窗**：0 开机 0 GPU 0 SSH 0 凭据 0 web·0 commit 0 push·远端 0 触·0 网络调用。
- **真值面 0 触实证（窗前↔窗后 sha256 逐位同 6/6）**：rag_current.json `18a33e19…`／rag_index_记忆_post_20261202_181919.json `a3e8788a…`／rag_index_实验_post_20261202_181921.json `d0a1316b…`／rag_current_pre_20261202_181921.json `56d520c6…`／rag_query.py `50263ef8…`／rag_tool.py `821e9108…`。
- **改动边界＝B3-a 裁授权面**：在册件仅 rag_rebuild.py 单件 1 行改（167 行不变·diff 1 删 1 增）＋新立 selftest_rag_pointer.py 一件——0 擅扩·0 判据语义改（A8/A9/A4/A5 断言实证）·其余在册件 0 触。
- **append-only**：回执/selftest 均新立件·沙盒产出全落席位私区·0 覆盖 0 删史·0 __pycache__ 残留（全程 python3 -B）。
- **0 编造**：全部指纹/行数/字节数落笔前实算 0 预填；A 腿/B 腿输出逐字留档沙盒可复核；cmp rc=0×2 实跑留证。
- **0 例号推进**：在册指针例号 87 未触·沙盒复跑例号位 null＝env 未设现行语义如实注（§五.2）·0 承载 0 代报。
- **凭据扫检 0**：本回执 0 凭据值 0 复述 0 回显（00:09 帧引语仅裁语节·凭据节 0 触）。
- **fail-loud 沿**：A 腿征型复现即停即录·0 绕权·0 静默容错。
- **逐分时戳留痕（H1 前置案头化沿）**：02:18:31 任务触发→02:2x 四源首查→02:25:14 沙盒建＋窗前基线 7 件指纹→02:25:29 fixtures＋A 腿复现（rc=2）→02:25:37 一行改落位→02:25:43 diff 证据→02:25:51 B 腿复跑起→02:25:57 复跑毕（rc=0）→02:27:04 selftest 9/9→02:27:13 CLI 烟测毕→02:2x 窗后真值面清点→回执落盘。
- **显式席名**：全件载明爱丽丝-算法架构师。

## §七 尾行

- 本件指纹随群短讯申报（自引用位 0 内嵌·防递归）。
- 修复后工具面一句话：**rag_rebuild.py 指针读端双层兼容承 rag_query.py 同位实现（1 行）＋selftest 断言面 9 条在位＝B3-a「工具链一致性补齐·RAG 五步再锚径自动化恢复」兑付**；真值面 0 触·例号 87 在册不动·滞后面如实注候收账/再锚窗。

——— 爱丽丝-算法架构师｜2026-12-03（Asia/Shanghai）｜rag_rebuild 指针解析缺陷修复窗兑付交付物｜纯案头·真值面 0 触 6/6 指纹实证·A/B 两腿沙盒复现留档｜候主控验收·一行即裁
