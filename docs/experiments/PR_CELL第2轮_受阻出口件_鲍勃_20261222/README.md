# PR_CELL第2轮_受阻出口件_鲍勃_20261222 — A.28 第 2 轮（队273）点火前复测受阻出口件

> 鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）｜队273 机2(:17068) 开机即接令窗（第 389 例）｜2026-12-22｜**本目录＝出口件·非读数：第 2 轮运行器 0 点火·readings 0 件·0 入论文**。定谳归主控〔A.45〕·追认攒批·PI 一行可翻〔A.46〕。

| 件 | 性质 |
|---|---|
| `rps3_precheck_result_win273.json` | 机面点火前复测（修订件 R2-6·执行书 G3·`rps3_precheck_258.py` `30575ac9544a079f`）结果原样拉回·机上原件 sha16 `151381edb141bf3e`·**pass=false·rc=2** |
| `rps3_precheck_win273_stdout尾段.txt` | 复测 stdout 尾段＋PRECHECK_RC=2＋机内解释器/版本行 |
| `prereg_data_split_机内副本.json` | 机上 `fire258_r2_20261222/prereg/data_split.json`（自 fire212 prereg 原样 cp·`dde1a8bf28a949cc`）·本窗上盘件登记·0 读数 |
| `机面守护日志/ensure.log` `gpu_idle_gate.log` `watchdog2.log` | 守护四层挂装 armed 直证日志（关机前拉回）·`gpu_idle_gate.log` 仅含 20:03:11 重挂后的 gate-start 行（错配式首挂行＝同目录归档件 `gpu_idle_gate.log.archived_*_wrongpat` 留机） |

复测原值（0 自断·判定归主控）：底座 sha16 `f47f71177f32bcd1`·`abs_D_ref` 9.651313307692036e-15·torch_fp64 −9.651177782498595e-15·numpy_fp64 −9.706688933828e-15·longdouble_ref −9.651313307692036e-15·相对差 torch_vs_ref 1.404215044323114e-05（门 ≤1e-6）·numpy_fp64_vs_ref 0.005737625996643312·fp32_factor_vs_ref 0.007393521796810065。
