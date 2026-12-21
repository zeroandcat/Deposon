import sys, os, json, time
sys.path.insert(0, '/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/h1cpu_r2')
import sweep1_ledger as sl
pins_ok = all(sl.PINS[k].startswith(v) for k, v in sl.EXPECT.items())
t0 = time.time()
m = sl.run_point({})
wall = time.time() - t0
out = {
  "schema": "sxc2_sentinel_ledger_v1",
  "seat_executor": "主控·皮皮（主题哨 §4.6 执行位）",
  "instrument_seat": "鲍勃-实验分析师（PR_SXC2 承袭）",
  "date": "2026-12-09",
  "mode": "fresh-run N=1 单跑·sweep1_ledger.run_point 直跑径·overrides={} 基线点",
  "digest": m["digest"],
  "anchor": "7c074aebae6bded5",
  "anchor_match": m["digest"] == "7c074aebae6bded5",
  "pins_expect": pins_ok,
  "verdict": m["metrics"]["verdict"],
  "run_wall_s": round(wall, 2),
  "full_reading": m["metrics"],
  "settle_period": m["settle_period"],
}
with open('/home/z/my-project/experiments/SXC2哨读数_主控_20261209_0903/ledger_run1.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("LEDGER digest=%s anchor_match=%s pins_expect=%s run_wall_s=%.2f verdict=%s" % (m["digest"], out["anchor_match"], pins_ok, wall, m["metrics"]["verdict"]))
