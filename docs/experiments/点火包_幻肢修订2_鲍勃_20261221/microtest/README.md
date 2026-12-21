# microtest/ — 本地 CPU 干跑档（非读数·0 入读数面·2026-12-21 16:30–16:32·本席工作区）

| 件 | 口径 | rc | 要点 |
|---|---|---|---|
| `tiny_ops120_lrw_readings.json`＋`run.log` | 变体·`--ops 120`·lrw_excl_latest·cpu | 6（LLM 面加载失败＝本地无 0.6B 档·设计路径·0 下载） | A 段四格两跑 digest 恒等·J0–J4 达·J7=false（120 步内 LRW 键仍在场） |
| `dry_ops500_Asegment_lrw_readings.json`＋`stdout.log` | 变体·`--ops 500`（正式步数）·A 段干跑 | 6（同上） | **J7=true**：on 臂点 400/450/500 目标键＝幻肢（在场 false）·点 50–350 在场；目标键恒 `habit.note.0001`（见 K1 风险位） |
| `tiny_ops120_base_readings.json` | 底本 `nl193_inloop.py`·`--ops 120` | 6 | 旧口径复现基准 |
| `tiny_ops120_latest-rule_readings.json` | 变体 `--target-rule latest`·`--ops 120` | 6 | 与底本逐格比：目标键/在场/幻肢/行字符数/热力学面**逐位同** ✓（变体新增字段不入比对面） |

stub：模型目录仅置占位件 `model.safetensors`（钉定面占位·非模型·未入包）；依赖四件取共享仓 `repos/dsh-plugin-deposon`（指纹＝预注册 §2）。本地 transformers 5.26.0／torch 2.7.0+cpu（≠机1 5.24.1·以机上当窗为准）。
