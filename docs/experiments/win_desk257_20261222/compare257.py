#!/usr/bin/env python3
# 队257 案头窗·机械对表脚本（只读·0 改任何在档件·0 含凭据）
# 对表三面：①队254 phantom2 读数 vs 队193 正式读数（A 段逐项）②队254 vs 点火包本地干跑 A 段
# ③队254 MVP(包布局) vs 队219 P1 读数（剔除 ts/wall 后逐位比）
import json, hashlib, os, sys

ROOT = "/home/z/my-project"
F193 = "experiments/NL消融_LLM在环臂_鲍勃_20261220/nl193_inloop_readings.json"
F254 = "experiments/幻肢告知面2读数_机2_鲍勃_20261222/phantom2_fire214/out/nl214_phantom2_readings.json"
FDRY = "experiments/点火包_幻肢修订2_鲍勃_20261221/microtest/dry_ops500_Asegment_lrw_readings.json"
FMVP254 = "experiments/幻肢告知面2读数_机2_鲍勃_20261222/mvp254_pkg_layout/mvp254/out/run_summary.json"
FMVP219 = "experiments/补实验读数_机2_鲍勃_20261221/p1_fire210/p1/out/run_summary.json"

def h16(p):
    return hashlib.sha256(open(os.path.join(ROOT, p), "rb").read()).hexdigest()[:16]

def load(p):
    return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in ("ts", "ts_start", "ts_end", "wall_s")}
    if isinstance(o, list):
        return [strip(x) for x in o]
    return o

def bstats(c):
    out = {}
    for rep in ("rep1", "rep2"):
        rs = list(c[rep].values())
        inc = [r for r in rs if r["target_in_ctx"]]
        nic = [r for r in rs if not r["target_in_ctx"]]
        out[rep] = {"n": len(rs), "hit": sum(r["hit"] for r in rs),
                    "in_ctx_n": len(inc), "in_ctx_hit": sum(r["hit"] for r in inc),
                    "not_in_ctx_n": len(nic), "not_in_ctx_hit": sum(r["hit"] for r in nic),
                    "dissipat_ack": sum(r["dissipat_ack"] for r in rs)}
    return out

def main():
    a, b, m = load(F193), load(F254), load(FDRY)
    print("# 队257 机械对表输出（只读·实算）")
    print("file193", h16(F193), F193)
    print("file254", h16(F254), F254)
    print("dryrun ", h16(FDRY), FDRY)
    print("\n## 面① 254(修订②·机2 cuda) vs 193(正式·机1 cpu)")
    for k in ("ops", "seed", "stride", "lines", "arms", "prompt_lines", "A_cells_digest", "readings_digest", "wall_s", "budget_s"):
        va, vb = a.get(k), b.get(k)
        print(f"{k}: 193={json.dumps(va, ensure_ascii=False)} | 254={json.dumps(vb, ensure_ascii=False)} | {'同' if va == vb else '异'}")
    print("target_rule: 193=latest(旧口径·字段缺省) | 254=", b.get("target_rule"))
    print("device: 193=", a.get("device"), "(env.gpu_detected", a["env"]["gpu_detected"], ") | 254=", b.get("device"), "(gpu_detected", b["env"]["gpu_detected"], ")")
    print("B design: 193=", a["B_llm"]["design"], "| 254=", b["B_llm"]["design"])
    print("judge193", json.dumps(a["judge"]))
    print("judge254", json.dumps(b["judge"]))
    print("\n### A 段逐格")
    for cell in ("off|PL_ON", "off|PL_IRR", "on|PL_ON", "on|PL_IRR"):
        ra, rb = a["A_context"][cell]["run1"], b["A_context"][cell]["run1"]
        row = {"digest": (a["A_context"][cell]["digest"], b["A_context"][cell]["digest"]),
               "D": (ra["D"], rb["D"]), "settle_epochs": (ra["settle_epochs"], rb["settle_epochs"]),
               "conservation_core": (ra["conservation_core"], rb["conservation_core"]),
               "conservation_checks": (ra["conservation_checks"], rb["conservation_checks"]),
               "phantom_felt_narrow": (ra["phantom_felt_narrow"], rb["phantom_felt_narrow"]),
               "run2_digest_equal": (a["A_context"][cell]["run2_digest_equal"], b["A_context"][cell]["run2_digest_equal"]),
               "missing": (a["A_context"][cell]["missing"], b["A_context"][cell]["missing"])}
        print(cell, json.dumps(row, ensure_ascii=False))
        if ra.get("thermo"):
            ta, tb = ra["thermo"], rb["thermo"]
            diffs = {k: (ta[k], tb[k]) for k in ta if ta[k] != tb.get(k)}
            same = [k for k in ta if ta[k] == tb.get(k)]
            print("   thermo 同键:", same)
            print("   thermo 异键:", json.dumps(diffs, ensure_ascii=False))
        # 探针逐位：off 臂 live/chars 行
        pl = []
        for pa, pb in zip(ra["probes"], rb["probes"]):
            keys = ["point", "probe", "target", "target_val", "ctx_rows_live", "ctx_rows_phantom", "ctx_chars", "ctx_chars_phantom", "target_in_ctx"]
            d = {k: (pa.get(k), pb.get(k)) for k in keys if pa.get(k) != pb.get(k)}
            pl.append((pb["point"], pb["probe"], d))
        print("   探针异项(193,254):", json.dumps(pl, ensure_ascii=False))
    print("\n### B 段 LLM 面")
    for src, nm in ((a, "193"), (b, "254")):
        for cell, c in src["B_llm"]["cells"].items():
            print(nm, cell, "digest", c["digest"], json.dumps(bstats(c)))
    pf = b["phantom_face"]
    for k in ("on|PL_ON", "on|PL_IRR", "off|PL_ON", "off|PL_IRR"):
        print("phantom_face", k, json.dumps(pf[k], ensure_ascii=False))
    print("J7", pf["J7_phantom_face_triggered"])
    # J5 复算（runner L484–485 同式）
    recs = [r for v in b["B_llm"]["cells"].values() if True for r in []]
    recs = [r for k, v in b["B_llm"]["cells"].items() if k.startswith("on|") for r in list(v["rep1"].values()) if r["target_in_ctx"]]
    print("J5 复算: in-ctx n=", len(recs), "hit=", sum(r["hit"] for r in recs), "miss=", [(k, rk, r["raw"]) for k, v in b["B_llm"]["cells"].items() if k.startswith("on|") for rk, r in v["rep1"].items() if r["target_in_ctx"] and not r["hit"]])
    print("\n## 面② 254 A 段 vs 点火包本地干跑（dry_ops500_Asegment_lrw）")
    print("A_cells_digest:", m["A_cells_digest"], b["A_cells_digest"], "同" if m["A_cells_digest"] == b["A_cells_digest"] else "异")
    for cell in b["A_context"]:
        dm = m["A_context"][cell]["run1"].get("thermo"); db = b["A_context"][cell]["run1"].get("thermo")
        print(cell, "cell digest", m["A_context"][cell]["digest"], b["A_context"][cell]["digest"], "thermo_equal", dm == db, "pfn", m["A_context"][cell]["run1"]["phantom_felt_narrow"], b["A_context"][cell]["run1"]["phantom_felt_narrow"])
    print("\n## 面③ MVP 包布局(254) vs 队219 P1")
    e, d = load(FMVP254), load(FMVP219)
    print("file254", h16(FMVP254), "| file219", h16(FMVP219))
    for k in ("G1", "G2", "G3", "J_CELL_1", "J_CELL_3", "CELL_NULL_check", "fresh_eval0_ce", "fp32_params", "device", "gpu", "runnable_meta"):
        print(k, "equal(ts/wall stripped)=", strip(e.get(k)) == strip(d.get(k)))
    print("G1 ce", e["G1"]["eval0_ce_end"], d["G1"]["eval0_ce_end"], "| G2 ce", e["G2"]["eval0_ce_end"], d["G2"]["eval0_ce_end"], "| G2 js", e["G2"]["eval0_js_vs_base"], d["G2"]["eval0_js_vs_base"])
    print("wall 254", e["wall_s"], "| wall 219", d["wall_s"], "| ES all_ok", e["ES_CELL"]["all_ok"], d["ES_CELL"]["all_ok"])

if __name__ == "__main__":
    main()
