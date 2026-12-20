# premod172 — 队172 两机无卡预魔改预置件（独立目录·可回滚说明）

- 席＝爱丽丝-算法架构师（实体 6af675ea2ac8b49dca4b0351）·2026-12-20·令源＝PI 11:18:58 帧「另两机虽无卡，也应在有卡窗后预魔改并检查分词器及补全配置…」＋PI 1217 00:17:20 帧「而后另两机结构级预魔改」。
- 本目录＝**纯预置面**（0 实触在位模型本体·0 点火 0 训练 0 烧卡·无卡机免挂 watchdog〔B.16〕）。设计真源＝handover/爱丽丝_魔改主干级实现算法与最小实现验证方案_20261219.md（`cf4aca333089bf6e`/254·CELL-α 候选态·魔改结构终裁 PI 保留）。
- 子目录：
  - `prestrc150/`＝CELL-α/MVP-V1 骨架 8 件＋MANIFEST（v3 终值 `d52580614f99c5b7`·队150 预置件原样 0 改·值面 0 预填＝预注册钉定后注入·缺位 fail-loud）；
  - `pr_strc/`＝PR_STRC 三候选形 patch（a/b/c_v1＝丙形已裁达〔队72〕·c2＝4B 键位适配形〔队124/128〕）＋diff＋验证计划（队62/88 原件 0 改）；
  - `mvpv1/`＝队152 实跑 runner `run_mvp152.py`＋PR-CELL-1 预注册件 `PR_CELL_1_prereg_m152.json`＋队163 正式环预注册件（markdown·原件）——**正式环 runner `run_pr_cell164.py` 未入包（归鲍勃席私区·C.12 0 触·候镜像后补位）**。
- 校验＝`sha256sum -c /root/autodl-tmp/premod172/BUNDLE_MANIFEST.sha256`（在 premod172 目录内执行·22 件应全 OK）＋`python -m py_compile`。
- **可回滚说明**＝本目录独立于模型域（models/·work_cell150/base_qwen3_06b/ 0 触·sha 前后恒等核见 K1）→ 回滚＝`rm -rf /root/autodl-tmp/premod172`（0 影响在位模型/依赖）；同窗补全项（pip accelerate/scipy·.bashrc PATH 行）回滚＝`pip uninstall accelerate scipy`＋删除 .bashrc 末尾 `# premod172` 标记行。
- 红线＝凭据 0 落盘；本包 0 凭据件；开源判据 A.35（权重＋魔改架构·完整 ckpt 0 开源）——双审/测试归队173·开源归队174·本包 0 自断可开源。
