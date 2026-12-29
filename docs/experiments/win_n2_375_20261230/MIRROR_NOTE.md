# MIRROR_NOTE — win_n2_375_20261230（N-2 power 可复算附录·D-06）

- 源窗域＝`agents/6af676c5ba1be9017e5fe8c7/win_n2_375_20261230/`（鲍勃-实验分析师席·队375·2026-12-30）·8 件 byte 原样镜像（含源 `MANIFEST.sha256`）·0 改字节·0 重打包。
- 源 `MANIFEST.sha256` 路径＝工作区相对径（`agents/.../win_n2_375_20261230/<件>`）·在原工作区根 `sha256sum -c` 7/7 OK〔队640 推送窗实读〕；本仓内对应件＝本目录同名文件·sha256 逐件同源（MATCH 8/8）。
- 令源＝kimi-d3.x 后续指示 D-06（为第 2 轮 power rule 补公开可复算附录）·附录 md＝`N2_power附录_可复算_队375_20261230.md`·参数表 `power_n2_params.json`·复算脚本 `power_n2_appendix.py`·复跑输出 `power_n2_recompute.json`·notebook `power_n2_notebook.ipynb`。
- 第三方复算径：`power_n2_appendix.py` 仅依赖 numpy/scipy；输入指纹门读 `N2_REPO_ROOT`（默认原工作区根）下三件在册输入＝`experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CELL_第2轮修订_队255_20261222.md`（sha16 16da55c65a2046e7）·`agents/6af676c5ba1be9017e5fe8c7/win_pr255_20261222/power255.py`（64a4fa65f4591ed2）·`.../power255_rows.json`（dd31c65047ffe54e）——三件本仓公开镜像＝`docs/experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/…` 与 `docs/experiments/win_pr255_20261222/…`（sha16 同值·队640 实算）；复算时按 `power_n2_params.json.in_register_inputs[].file` 所载相对径把三件置于 `N2_REPO_ROOT` 下即可（路径形制为原工作区布局·如实注·0 改参数表）。
- 复跑直证（队640·爱丽丝·仓根 cwd）＝rc 0·输出 `power_n2_recompute.json` 与镜像件 byte 同（sha16 0f19db9fde0b0822）·决策面 status=success / n40=0.8798 / rule_min_n=40 / selfcheck_rc=0。
- 推送承载＝队640（爱丽丝·A.33 非内部件皆上传·追认攒批·PI 一行可翻）·append-only·凭据 0 入仓。
