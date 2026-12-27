# habit-cell-deposon — 预魔改开源包（CELL-α 主干级魔改架构·Qwen3-0.6B 底座）

> 开源窗＝队174（爱丽丝-算法架构师·2026-12-20）·令源＝PI 2026-12-20 11:18:58 帧「…魔改完成且补全配置并通过双审与各项测试后即可开源」·开源门〔A.56〕四项由主控验收位定谳达致（队172/173/195 三窗验收回执）后席侧行使〔A.33/A.34/A.52〕·追认攒批·PI 一行可翻。
>
> **English summary.** Open-source package of the model-side modification line, working name `habit-cell-deposon` (carried from `habit-herald-deposon`): CELL-α architecture code, PR_STRC structure-edit patches, the MVP-V1 runner (fix195 revision), pre-registration files, startup / usage notes and probe readings. **Status: the start-up chain is verified, and §二 items 1–3 were additionally verified once in a single GPU window on machine 2 (readings cross-checked identical to the on-record machine-1 readings); §二 items 4–6 remain unverified** (original GPU-less CPU-host start-up chain: integrity gate → pre-registration fingerprint pin → tokenizer load → full-load feasibility pre-check, honest exit). **Effect faces are NOT verified** — see 「未验证项」 below; nothing in this package is claimed as validated beyond that scope. Weights and full checkpoints are not included. 0 SOTA claim.
> **Append (team-496, 2026-12-28, candidate uptake).** The habit-cell iterative revision **r7 candidate** is now shipped in this package as `mvpv1/mvp152_r7.py` (byte-identical to the reviewed candidate; sha256-16 `c918f1bc19f09af4`) together with its CPU test/equivalence suite, **carrying the open-items list from dual-review gate VI as-is** (see §九). It is a candidate uptake, not a claim of convergence or of verified effect; the previous runner `run_mvp152_fix195.py` stays in the package as the equivalence baseline. Weights / full checkpoints are still not included. 0 SOTA claim.

## 一、包内容清点（32 件＝30 清单件〔含本 README〕＋2 份 MANIFEST〔根与 `prestrc150/`·均不自列〕）〔[修正·队416·12-26] 现数＝37 件＝35 清单件〔含本 README〕＋2 份 MANIFEST（队497 补证入包 5 件后实数·落笔前实算；前口径行原文 0 改＝增补注）〕〔[队496 增补·12-28] 现数＝**43 件＝41 清单件〔含本 README〕＋2 份 MANIFEST**（r7 候选 6 件入包后实数·落笔前实算；前口径原文 0 改）〕

| 目录 / 件 | 内容 | 来源（原件 0 改） |
|---|---|---|
| `mvpv1/run_mvp152_fix195.py` | **本包唯一 runner**（修复版·sha256 `9d5b3cd704341dfa…`·全路径 env 可覆写·0 机器专属绝对路径缺省） | 队195 修复件 |
| `mvpv1/PR_CELL_1_prereg_m152.json` | MVP-V1 预注册件（sha256 前 16 位 `782b156a9e18446a`·runner 启动即核·漂移即 fail-loud） | 队152 原件 |
| `mvpv1/鲍勃_PR_CELL正式环预注册_20261220.md` | PR-CELL 正式环预注册件（markdown 原件·对应正式环 runner **未入本包**） | 队163 原件 |
| `prestrc150/`（9 件＝骨架 8 件＋其 `MANIFEST.sha256`） | CELL-α / MVP-V1 骨架：`cell_alpha.py`（CellRegistry / CreditLedger append-only 面＋ES-CELL 五族）、`es_cell.py`、`j_cell.py`、`pr_cell_runner.py`、`setup_env.sh`、`pull_base_06b.sh`、`check_35b_ready.sh`、`a55_best_pt_README.md`＋其 `MANIFEST.sha256`（8/8） | 队150 预置件 v3 原样 |
| `pr_strc/`（9 件） | PR_STRC 结构编辑 patch 三候选形 a / b / c_v1＋4B 键位形 c2＋4 diff＋验证计划（**丙形 c_v1＝已裁达形**） | 队62 / 88 原件 |
| `fix195/run_mvp152_fix195.diff`＋`修复说明_fix195.md` | 原 runner → 修复版的逐处改动（F1–F5）与修复说明 | 队195 |
| `fix195/readings/pull_41995/`、`pull_21730/`（各 3 件） | 两机启动链探针原始读数（`probe_summary.json`＋`probe_run1.log`＋`m152_progress.jsonl`）——机 1 汇总件字段误标见 §六 | 队195 拉回件原件 |
| `README_ROLLBACK.md` | 预置包（premod172）部署 / 回滚记录件（原预置机口径·见 §五） | 队172 原件 |
| `mvpv1/mvp152_r7.py`〔队496 增补〕 | **r7 迭代修订候选 runner**（字节同候选件·sha256 前 16 位 `c918f1bc19f09af4`·1382 行·`runnable_meta.candidate_round="r7"`）＝候选态入包·非生效自宣·余缺清单见 §九 | experiments/habit_cell迭代_r7修订_爱丽丝_20261227/ 队542 件 |
| `mvpv1/stubkit_r7.py`・`mvpv1/equiv_r7.py`・`mvpv1/equiv_report_r7.json`・`mvpv1/tests/{conftest.py,test_r7.py}`〔队496 增补〕 | r7 候选 CPU 测试套＋行为等价核（pre＝`run_mvp152_fix195.py`）＋等价报告（包布局复跑件）＝非读数面·0 凭据·路径按包布局适配（行内 `[队496 入包适配]` 标注） | 同上·派生适配件 |

- 〔[队496 增补] 现数＝41 件·两份 MANIFEST 不自列〕校验＝包根 `sha256sum -c MANIFEST.sha256`（30 件·两份 MANIFEST 不自列）＋`cd prestrc150 && sha256sum -c MANIFEST.sha256`（8/8）。〔[修正·队416·12-26] 现数＝37 件＝35 清单件〔含本 README〕＋2 份 MANIFEST（队497 补证入包 5 件后实数·落笔前实算；前口径行原文 0 改＝增补注）〕
- **不入包**＝原 runner `run_mvp152.py`（缺陷版：预注册路径读包内不存在的 `prereg/` 子目录＋PRESTRC / BASE_DIR 机 1 硬编码→两机均不能从包布局启动·队173 Q5 检出·已由修复版取代）＋原 `BUNDLE_MANIFEST.sha256`（其清单含原 runner·本包改以根 `MANIFEST.sha256` 为准）。原件在项目内部档 0 触。

## 二、未验证项（项 1–3 已于有卡窗补测·项 4–6 仍未验证）

项 1–3 原因两台验证机无卡、CPU 内存 cgroup 2 GiB 配置而未实测；**已于 2026-12-22 在机2（RTX 4090）有卡窗以本包布局补测一次**，口径见各项标注。项 4–6 仍待补测；本包不对任何面作出效果声明：

1. **实触模型本体的消融读数（MVP-V1 四格 G1–G4）**——**已验证（机2 单窗·与机1 队152/队219 读数跨机同值）**：`mvpv1/` 以本包布局在机2 GPU 全链路实跑 1 次（rc=0·`es_all_ok=true`·7/7 ok·wall 13.64 s）；G1/G2/G3 与判据块读数与机1 队152／队219 在册读数逐位同。原注（队152 runner 为修复前版本、路径配置不同、机制面代码相同）保留。
2. **训练面数值行为**——**已验证（机2 单窗·与机1 队152/队219 读数跨机同值）**：3 步帽内 SGD 训练读数（loss／梯度范数／账面流：每步记账 8 行＋交互 12 行）在机2 GPU 域重现 1 次，与机1 在册读数逐位同。
3. **全量模型加载**——**已验证（机2 单窗·与机1 队152/队219 读数跨机同值）**：0.6B 底座全量加载（fp32 参数 596,049,920）及加载后前向/读数在机2 完成一次（当窗 cgroup 内存上限 120 GiB·无卡两机 2 GiB 预检退出的记录保留为对照）。
4. **strata 推理引擎 GPU 实启**——引擎目录在位（0.1.84·cuda 13）但无卡态从未实启；`engine_usable` 维持未证（到卡首步须核驱动 ≥ 580.65）。
5. **35B 族跨版本分词探针**——35B Strata 分词器族（tiktoken 形）仅做单版本（transformers 5.26.0 机）5/5 官方清单核与 5 句回环；**跨 transformers 版本的逐 id 比对未做**；该族分词器与本包 runner（Qwen3-0.6B 族）**不通用**，范围限制如实注：本包分词器结论仅覆盖 Qwen3-0.6B 族。 **[修正·2026-12-24·队324 增补]** 前句「跨 transformers 版本的逐 id 比对未做」滞后：35B Strata 分词器族跨版本逐 id 比对已达——transformers 5.24.1↔5.26.0・机 1 对本机・N=20 条输入・chat／plain／nospecial 三模式各 equal 20／not_equal 0／error 0・回环 20/20×3（判死线未触发）；读数域＝项目内部档 `experiments/P-328-05_探针修订三臂chat重跑_爱丽丝_20261224/`（MANIFEST `95f35225cfb21de0`・12/12）·验收＝回执_主控_队356验收 C5-1；范围限该两版本与 20 条输入面・0 外推；本节标题与计数行 0 触（项 4/6 仍未验证）；末句「该族与本包 runner 不通用」沿。
6. **patch 的语义正确性**——PR_STRC 三候选形 patch 仅自洽核（干跑 rc=0·打到临时文件与随包成品逐字节一致）；对真实模型的语义效果未验。

（以上 6 项＝队195 起草段逐项原文并入·0 升格为已验证。）
（2026-12-22 更新：项 1–3 按队254 机2 有卡窗读数升格为「已验证（机2 单窗·跨机同值）」·项 4–6 维持未验证·0 升格。）

## 三、已做验证的范围（供对照·非效果声明）

- 预置件完整性：22/22 sha 门＋骨架 8/8（两机）；分词器探针回归（Qwen3-0.6B 族）跨 transformers 5.24.1↔5.26.0 逐 id 一致、decode 回环 0 失配、special token 单 id（队173 T5）。
- **启动链**（队195 修复后）：两机无卡 CPU 域各 1 次探针——预注册件指纹钉定 `782b156a9e18446a` 合→预置件 import OK→分词器加载 OK→全量加载可行性预检如实退出；**仅证 runner 可从包布局启动并进入配置/模型加载阶段**。
- **双版本表述（钉定）**：scipy/transformers 双版本（5.24.1／1.14.1 与 5.26.0／1.18.1）统计面结论＝**「数值一致到 1e-15 量级·非逐位」**（kl_div/wasserstein 逐位同·jensenshannon/entropy 第 15–16 位小数异）。
- 补充承引（队173 T4/T6·非效果面）：配置/tokenizer 加载冒烟与权重头结构读出两机达（全量 CPU 加载不可行如实注）；副本域改动→删副本→原件 sha 门仍 22/22（恢复动作本身未实跑·结构可证）。

## 四、运行前提（开箱须自备）

- 本地 Qwen3-0.6B 底座目录（`model.safetensors` 官方 sha256 前 16 位 `f47f71177f32bcd1`·启动即核）：`export MVP152_BASE_DIR=<目录>`；有卡生产径缺省 `MVP152_DEVICE=cuda`；Python 依赖见 `requirements`（torch/transformers/tokenizers/safetensors/accelerate）。
- **`MVP152_BASE_DIR` 必设**——无缺省值；缺位 / 缺件 / 指纹不符即 fail-loud 退出（0 默认机器专属路径）。
- **权重文件与完整 ckpt 不随本包发布**（开源判据＝权重＋魔改架构·开箱即用；完整 ckpt 不开源）——权重位如实注：底座＝Qwen3-0.6B 官方权重（使用者自备·如上钉定核）；魔改后权重 / 完整 ckpt＝**0 随包 0 占位**；本包＝魔改架构面（代码 / patch / 预注册件 / 说明）。
- runner 包内相对布局＝`mvpv1/` 与 `prestrc150/` 须同级（`PRESTRC` 缺省 `../prestrc150`·`cell_alpha` / `es_cell` 在位核缺位即 fail-loud）；其余可覆写 env：`MVP152_PREREG`／`MVP152_PRESTRC`／`MVP152_OUT`／`MVP152_PT_DIR`／`MVP152_A55_LATEST`／`MVP152_A55_BEST`／`MVP152_DEVICE`。runner 运行期自设 HF 离线（`HF_HUB_OFFLINE=1`／`TRANSFORMERS_OFFLINE=1`）＝0 网络拉取。
- **无卡机启动链探针形**（进入配置/模型加载阶段后如实退出·非读数面）：`cd <包根> && sha256sum -c MANIFEST.sha256 && MVP152_BASE_DIR=<目录> MVP152_DEVICE=cpu python3 mvpv1/run_mvp152_fix195.py`；CPU 全量加载预检不可行时以 `CPU_FULL_LOAD_INFEASIBLE` fail-loud 退出 rc=1＝预期行为（需放宽 cgroup 或换有卡机）。
- 运行环境实测口径（两机·供对照）：Python 3.12／torch 2.7.0+cu128／tokenizers 0.23.3／accelerate 1.16.0；transformers 5.24.1 与 5.26.0 双版。统计面另需 scipy。
- **[队496 增补] r7 候选 runner 包内入口**＝`mvpv1/mvp152_r7.py`（`HERE`＝`mvpv1/`·`PRESTRC` 缺省 `../prestrc150`·预注册件同目录·包布局案头模拟例在 `mvpv1/tests/test_r7.py` 内达）·路径/配置形制沿 fix195（env 覆写族同）；r7 相对 fix195 的改向＝缺省输出转 `MVP152_WORKDIR/run_<id>/` 每运行独立子目录＋每运行拒绝续跑等工程卫生面（逐条见项目内档队496 入包差异落点表）·0 新增运行时依赖。
- **[队496 增补] 测试套/等价核在包布局的运行形**（纯 CPU·需 torch；CI 无 torch＝整套 skip）＝`cd <包根> && python3 -m pytest -q mvpv1/tests`（r3 对照腿 2 例须设 `HABITCELL_R3_FILE` 指向项目内档 `mvp152_r3.py`·缺位 skip）＋`HABITCELL_EXP_ROOT=<含 experiments/ 的工作区根> python3 mvpv1/equiv_r7.py`（r1–r5 对照腿底本＝项目内档·0 随包·缺位即 fail-loud）；本包实测读数见 §九。
- **[队571 增补·2026-12-28] 依赖声明件补位**＝`requirements.txt`（包根新增·上句「Python 依赖见 `requirements`」所指件此前**缺位**＝配置缺位如实注）：运行时 5 项下界声明（torch／transformers／tokenizers／accelerate／safetensors）＋测试项 pytest；读数口径＝机 1 实测 Python 3.12.3／torch 2.7.0+cu128／transformers 5.24.1／tokenizers 0.23.3／accelerate 1.16.0／safetensors 0.8.0（transformers 5.26.0 沿 §三 双版本口径）·机 1 该 python 下 pytest 缺位如实注；分词器检查读数＝机 1 CPU 加载 tokenizer（0 前向）`len(tok)=151669`・特殊 token 14 个・编码冒烟 3 例确定性＋回环 ok・底座指纹钉 `f47f71177f32bcd1` 合（项目内档队571 K1）·**0 效果声明・§二 未验证项 0 升格**。

## 五、机器专属字面注（原件 0 改）

- `pr_strc/*.py`、`prestrc150/*.sh`、`prestrc150/pr_cell_runner.py`、`README_ROLLBACK.md`＝预置 / 部署记录面原件，内含预置机路径常量（`/root/autodl-tmp/…`；`prestrc150/*.sh` 另设 `CELL150_WORK` 环境变量径）——**跨机使用须自行改路径 / 设环境变量**；`mvpv1/run_mvp152_fix195.py` 是唯一全路径 env 可覆写、缺省不含机器专属绝对路径的 runner。
- `README_ROLLBACK.md` 所述「22 件」「`BUNDLE_MANIFEST.sha256`」为原预置包口径（该清单含本包已取代的原 runner）——本包以根 `MANIFEST.sha256` 为准（32 件）。
- `prestrc150/pull_base_06b.sh` 的 token 仅经环境变量注入（`MODELSCOPE_TOKEN`／`HF_TOKEN`）——本包 0 凭据件。

## 六、读数件说明（勘正注·随包理由）

- `fix195/readings/pull_41995/probe_summary.json`（机 1）的 `verdict` 字段「需复核」与 `fail_loud_head` 字段 `{msg}")` **为探针汇总正则误标**（先命中 traceback 源码行 `[fail-loud] {msg}` 字面）——**原件 0 改**；判定以同目录 `probe_run1.log` 末行 `RuntimeError: [fail-loud] CPU_FULL_LOAD_INFEASIBLE …` 与 `m152_progress.jsonl`（四相位）为准＝机 1 实际退出因与新机同形。该勘正经主控队195 验收回执采认。
- `fix195/readings/pull_21730/`（新机）汇总件判定正确（`CPU_FULL_LOAD_INFEASIBLE`）。
- **随包自择理由（席侧）**＝读数件是「启动链通」这一已验证范围结论的原始证据，缺读数则该结论无据；误标面以本注如实说明（另一读＝机 1 汇总件不随包——未取·理由＝原始证据完整性优先）。读数内路径为预置机实际路径（记录面·非运行依赖）。

## 七、canon 守正对表一行〔A.27〕

CELL-α 机制面继承 Deposon canon——散射律 / 守恒账本 / habit 层 / 双象器官 / 真双绑 / 抽象维 0 处定义改写（对表全表＝设计件《爱丽丝_魔改主干级实现算法与最小实现验证方案_20261219》§五·sha256 前 16 位 `cf4aca333089bf6e`）；涉 memory 词面一律 habit。

## 八、命名与呈现

- `habit-cell-deposon`＝`habit-herald-deposon` 承转＋魔改缀（演形自择·PI 1216 2203 帧授权沿·追认攒批·**PI 一行可翻**·翻案权保留）；0 自称 SOTA。
- 开源动作＝席侧行使（PI 11:18 帧授权·条件四项达致后·追认攒批·PI 一行可翻）；双审与测试记录＝队173 K1（外部考题回单＋逐题作答·考题直指的弱点 T2 语义未验 / T4 全量恒跳过 / T8 判定力弱＝本 README §二如实保留）；主控验收回执＝队172 / 173 / 195 三窗。
- **[修正·队497 增补]** 双审回单／逐题作答／T10 读数／env 件原始副本现随包于 `evidence_raw_173_172/`（5 件·件名与字节同项目内部档原件·队497·根 `MANIFEST.sha256` 列入并校验通过；根清单条目 30→35＝§一 清点行与校验行所载「30／32」为增补前口径，原件行 0 触）；`env_premod172.sh` 仅含非密端点与路径字面（§五 机器专属字面注沿）·本包 0 凭据件；**未验证项 0 升格**·0 效果声明。

## 九、r7 迭代修订候选入包注〔队496·爱丽丝·2026-12-28·append-only·0 效果声明·0 SOTA 自称〕

- **状态＝候选态入包（丁支＝r7 候选带门Ⅵ余缺清单直接入包）**：主控 A.28 第 7 轮案头收敛判定＝**不成立**（回执_主控_队554验收_20261228 §二·两腿「有条件可」·令源沿 PI 1228 0112 明晨开源令）→本包 `mvpv1/mvp152_r7.py`＝双审门Ⅵ所审候选件字节同件（sha256 前 16 位 `c918f1bc19f09af4`·1382 行）。**0 自宣生效／0 自宣收敛／0 自宣开源**——A.56 开源门四项成立与否的定谳与开源收口归主控/收口窗（项目内档队566）·本注仅列证据位。
- **修订链（项目内档·只读底本）**＝`run_mvp152_fix195.py`（队195·`9d5b3cd704341dfa`·937 行·仍在包＝等价核 pre 底本·本包「未验证项」口径所附的启动链读数仍属该 runner）→ r2 → r3（`62a61abbf57a9df1`·修订 60 条）→ r4 → r5 → r6 → **r7**；diff 实数（逐轮 `+增/−删` 行·本窗实算）＝fix195→r2 +810/−722・r2→r3 +146/−45・r3→r4 +28/−6・r4→r5 +49/−9・r5→r6 +161/−14・r6→r7 +60/−13・**fix195→r7 合计 +1182/−737（34 hunk）**；改向性质＝工程卫生/元数据/路径/失败面（主控历轮验收口径＝机制面 0 改〔A.27〕·等价核逐位 0 容差直证）。
- **门Ⅵ余缺清单（6 位·候选态·如实注·0 掩饰）**：① **N7 勘误位**＝`mvpv1/mvp152_r7.py:232` 类 docstring「置病实例 close＝仅释放句柄 0 再抛」与 `:294-298` close-only 置病径（原样外抛）自述矛盾——docstring 刷正候选·本窗件 0 改（钉定值须＝字节同件）；② **N2 余盲位**＝`_reload_prestrc`（`:506` 起）提交段回滚后「二次异步中断」覆盖面未声明（限界声明位）；③ **N8 余盲位**＝N4 旧件缺位形态未覆盖（测试面·`mvpv1/tests/test_r7.py` `_bad_prestrc` 坏件例组）；④ **N9 余盲位**＝`:297` 置病实例 close 路径直接赋值覆盖原 `_broken`（无「＋close:」缀记·对照 `:291`）；⑤ **N6**＝跨进程互斥＝维持「声明域外」（0 改判据面）；⑥ **N5**＝回单自报尾段溢出 7 行（`tests/test_r7.py:1358-1372` 引用键尾行越界·实读 1365 行）＝回单自报面·**非候选缺陷**。去向＝差异落点表同落＋开源收口窗对表（项目内档队566）。
- **包布局实测读数（本窗·CPU·2026-12-28·rc〔实读〕）**＝`pytest -q mvpv1/tests`：**86 passed・2 skipped（r3 对照腿缺位 skip）rc=0**／设 `HABITCELL_R3_FILE` 后 **88 passed rc=0**；`equiv_r7.py`（`HABITCELL_EXP_ROOT` 指向项目工作区）：**rc=0・169/169 all_equal・INTENT 37/37**（报告＝`mvpv1/equiv_report_r7.json` 包布局复跑件·计时字段随跑变）。读数仅证「工程等价与负例覆盖」·**0 效果声明·§二 未验证项 0 升格**。
- **跨仓钉定同步**＝插件仓 dsh-plugin-deposon `harness/cell_bridge.py` `RUNNER_SHA16_PIN` r3 `62a61abbf57a9df1`→r7 `c918f1bc19f09af4`（队496 改写·子进程桥指纹门）。
- **权重与完整 ckpt 仍 0 随包 0 占位**〔开源判据沿 §四〕；本包 0 凭据件。
