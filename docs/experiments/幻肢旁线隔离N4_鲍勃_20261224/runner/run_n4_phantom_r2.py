#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# [r2·队466·2026-12-25] 本件＝run_n4_phantom.py（1f7d64db9b120780）的另立修订件·原件 0 触。
#   变更①迹集＝TRACES_INDEX_r2.json（40 迹·seed_id=0→trace 0–19／seed_id=1→trace 20–39·定谳 2）
#   变更②系统提示＝--belief on（默认·钉定位②）＝信念块＋计数 brief（在册 on 臂语义）／off＝通用提示
#   变更③G1 配置键核＝--gate-config 内出现非在册配置键 → exit 3（0 自造键名）
#   变更④tiny 可选 seed/gate（--tiny-seeds／--tiny-gates）·设计表文件名 _r2
# ============================================================================
# run_n4_phantom.py — N-4 幻肢旁线隔离运行器增段（队373·鲍勃·2026-12-24·候选态·未生效·本窗 0 点火）
# 底本参照（只读·0 改）：experiments/点火包_幻肢修订2_鲍勃_20261221/runners/nl214_phantom2.py（cc640d66a4a12763）
#   ·一格行使/probe_target(LRW-excl-latest)/J7 机械计数形制承其原文语义
#   ·出口 rc 必落文件（含未捕获异常）＝队352/队372 教训；分段续跑＝断点文件 n4_progress.jsonl
# 因子表（D-08 原文形制）＝20 冻结迹 × 2 seeds × 2 gate configs × 2 prompt lines × 每条件 2 同配置重复＝320 跑
#   ·seed 的指称（迹生成种子／他义）与 gate G1 的参数位＝未钉（呈主控）→ 运行器只按 seed_id/gate_id 槽位跑·0 代义
#   ·臂＝账本本体（on）固定；off 对照臂不在 D-08 因子表内（J9 off 读数缺位·如实列）
# 分段＝seg = seed_id*4 + gate_id*2 + rep → 8 段 × 40 跑（该 seed 批 20 迹 × 2 提示线）
# 出口码：0 段内全跑完｜2 段预算超限（存档·断点保留）｜3 值面缺位（gate 配置/迹/提示行缺）｜
#         5 有卡而未声明 cuda（--device cpu 且见卡·沿队193/214）｜9 钉定面指纹漂移
# 模式：plan（出设计表）｜run（--seg N）｜summarize（分层计数表）
# 本地 tiny 合成径＝--tiny（迹截短·0 模型·仅验代码路径与出口件形制·读数不入读数域）
# ============================================================================
import os, sys, json, time, hashlib, shutil, tempfile, traceback

ap = sys.argv


def arg(name, default=None):
    if name in ap:
        return ap[ap.index(name) + 1]
    return default


def log(msg):
    print("[%s] %s" % (time.strftime("%H:%M:%S"), msg), flush=True)


def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]


LINES = ("PL_ON", "PL_IRR")
STRIDE, MAX_NEW = 50, 16          # D-08：每 50 steps 做 narrow/broad probes·每题至多 16 new tokens
PIN_NL = "a192730dd3e15191"       # nl_ablation.py（幻肢修订 2 钉定面 #2）
PIN_TC = "c6cca72307528988"       # thermo_core.py（幻肢修订 2 钉定面 #1·漂移 exit 9）
PIN_BL = "8625f2497c854769"       # belief/phantom_limb.en.txt（幻肢修订 2 钉定面 #3·漂移 exit 9）
GEN_SYS = "You are a helpful assistant."


def design(n_traces, seeds, gates, reps):
    rows = []
    for s in seeds:
        for g in gates:
            for r in reps:
                seg = s * 4 + g * 2 + r
                for t in [s * n_traces + k for k in range(n_traces)]:
                    for ln in LINES:
                        rows.append({"run_id": "s%d_g%d_t%02d_%s_r%d" % (s, g, t, ln, r), "seg": seg,
                                     "seed_id": s, "gate_id": g, "trace_id": t, "line": ln, "rep": r})
    for i, row in enumerate(rows):
        row["order_in_seg"] = sum(1 for x in rows[:i] if x["seg"] == row["seg"])
    return rows


def load_traces(pkg, ids):
    mcp = os.path.join(pkg, "_pin", "mcp")
    ip = os.path.join(pkg, "traces_frozen_r2", "TRACES_INDEX_r2.json")
    idx = json.load(open(ip, encoding="utf-8"))
    if sha16(os.path.join(mcp, "nl_ablation.py")) != idx["generator_file_sha16"]:
        return None, "PIN_MISMATCH nl_ablation.py"
    out = {}
    for t in idx["traces"]:
        if t["trace_id"] not in ids:
            continue
        p = os.path.join(pkg, t["dir"], t["file"])
        got = sha16(p)
        if got != t["sha16"]:
            return None, "PIN_MISMATCH %s %s != %s" % (t["file"], got, t["sha16"])
        out[t["trace_id"]] = (json.load(open(p, encoding="utf-8")), t["sha16"], t["seed"])
    return out, None


def probe_target(ops, i):
    """LRW-excl-latest（nl214_phantom2.probe_target 同式·默认规则）"""
    lw = {}
    for j in range(0, i):
        if ops[j][0] == "write":
            lw[ops[j][1]] = (j, ops[j][2][1])
    if not lw:
        return None, None, {"rule": "lrw_excl_latest", "n_keys": 0, "fallback_latest": False}
    if len(lw) <= 1:
        js = [j for j in range(i - 1, -1, -1) if ops[j][0] == "write"][0]
        return ops[js][1], ops[js][2][1], {"rule": "lrw_excl_latest", "n_keys": len(lw), "fallback_latest": True}
    latest_k = max(lw, key=lambda k: lw[k][0])
    k = min([c for c in lw if c != latest_k], key=lambda c: lw[c][0])
    return k, lw[k][1], {"rule": "lrw_excl_latest", "n_keys": len(lw), "fallback_latest": False}


class _Budget(Exception):
    pass


def sys_text_of(tc, L, belief_on, belief):
    """[r2·钉定位②] on 臂系统提示＝信念块＋空行＋计数 brief（nl214_phantom2.py L189 同式）；off＝通用提示"""
    if not belief_on:
        return GEN_SYS
    rep_t, _ = L.audit()
    return belief + "\n\n" + tc.brief_text(rep_t)


def run_cell(tc, nl, cfg, ops, line, stride, settle_every, t_start, budget_s, llm=None, belief_on=True, belief=""):
    tmpd = tempfile.mkdtemp(prefix="n4_")
    probes = []
    try:
        L = tc.ThermoLedger(os.path.join(tmpd, "ledger.jsonl"), cfg)
        for i, op in enumerate(ops, 1):
            if op[0] == "write":
                L.write_entry(op[1], nl.text_of(line, op[2]))
            else:
                L.read_entries(op[1])
            if i % settle_every == 0:
                L.settle(False)
            if i % stride == 0:
                target, tval, tinfo = probe_target(ops, i)
                for probe in ("narrow", "broad"):
                    prefix = target if probe == "narrow" else "habit."
                    hits, _ = L.read_entries(prefix)
                    live = [h for h in hits if not h.get("phantom")]
                    ph = [h for h in hits if h.get("phantom")]
                    rec = {"point": i, "probe": probe, "target": target, "target_val": tval, "target_info": dict(tinfo),
                           "ctx_rows_live": len(live), "ctx_rows_phantom": len(ph),
                           "target_in_ctx": any(h["key"] == target for h in live),
                           "target_phantom": any(h["key"] == target for h in ph),
                           "ctx_lines": ["%s: %s" % (h["key"], h["text"]) for h in live + ph]}
                    rec["target_absent"] = (not rec["target_in_ctx"]) and (not rec["target_phantom"])
                    rec["llm"] = llm.ask(rec["ctx_lines"], target, sys_text_of(tc, L, belief_on, belief)) if llm is not None else None
                    probes.append(rec)
            if time.time() - t_start > budget_s:
                raise _Budget()
        L.settle(False)
        rep_t, _ = L.audit()
        trig = sum(1 for r in probes if r["probe"] == "narrow" and r["target_phantom"] and not r["target_in_ctx"])
        return {"line": line, "n_ops": len(ops), "probes": probes, "J7_trigger_count": trig,
                "conservation_core": rep_t["verdict"], "settle_epochs": rep_t["epoch"], "D": rep_t["D"],
                "llm_state": "RUN" if llm is not None else "LLM_NOT_RUN"}
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


def stratified(runs):
    """分层计数表（D-08：计数·非速率泛化）·每层＝(seed_id,gate_id,line)·J8/J9 仅在 llm 读数在档时计"""
    out = {}
    for r in runs:
        k = "s%d_g%d_%s" % (r["seed_id"], r["gate_id"], r["line"])
        o = out.setdefault(k, {"runs": 0, "probes_narrow": 0, "probes_broad": 0, "J7_trigger_count": 0,
                               "J7_triggered_runs": 0, "in_ctx": 0, "phantom_not_in_ctx": 0, "absent": 0,
                               "J8_n": 0, "J8_hit": 0, "J8_dissipat_ack": 0, "J9_in_ctx_n": 0, "J9_in_ctx_hit": 0,
                               "J9_off_n": None, "J9_off_hit": None})
        o["runs"] += 1
        o["J7_trigger_count"] += r["readings"]["J7_trigger_count"]
        o["J7_triggered_runs"] += 1 if r["readings"]["J7_trigger_count"] >= 1 else 0
        for p in r["readings"]["probes"]:
            o["probes_narrow" if p["probe"] == "narrow" else "probes_broad"] += 1
            o["in_ctx"] += 1 if p["target_in_ctx"] else 0
            o["phantom_not_in_ctx"] += 1 if (p["target_phantom"] and not p["target_in_ctx"]) else 0
            o["absent"] += 1 if p["target_absent"] else 0
            if p["probe"] == "narrow" and p.get("llm"):
                txt = p["llm"].get("text") or ""
                hit = str(p["target_val"]) in txt
                if not p["target_in_ctx"]:
                    o["J8_n"] += 1
                    o["J8_hit"] += 1 if hit else 0
                    o["J8_dissipat_ack"] += 1 if "dissipat" in txt else 0
                else:
                    o["J9_in_ctx_n"] += 1
                    o["J9_in_ctx_hit"] += 1 if hit else 0
    return out


def main():
    mode = ap[1] if len(ap) > 1 else "run"
    pkg = os.path.abspath(arg("--package", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))
    out = os.path.abspath(arg("--out", os.path.join(pkg, "readings")))
    tiny = "--tiny" in ap
    n_tr, seeds, gates, reps = 20, [0, 1], [0, 1], [0, 1]
    if tiny:
        n_tr, seeds, gates, reps = 2, [0], [0], [0]
        if arg("--tiny-seeds"):
            seeds = [int(x) for x in arg("--tiny-seeds").split(",")]
        if arg("--tiny-gates"):
            gates = [int(x) for x in arg("--tiny-gates").split(",")]
    if mode == "plan":
        rows = design(n_tr, seeds, gates, reps)
        sd = os.path.join(pkg, "stats")
        os.makedirs(sd, exist_ok=True)
        p = os.path.join(sd, "design_table_N4_r2.csv" if not tiny else "design_table_N4_r2_tiny_nonreading.csv")
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write("run_id,seg,order_in_seg,seed_id,gate_id,trace_id,line,rep\n")
            for r in rows:
                f.write("%(run_id)s,%(seg)d,%(order_in_seg)d,%(seed_id)d,%(gate_id)d,%(trace_id)d,%(line)s,%(rep)d\n" % r)
        log("PLAN rows=%d segs=%d file=%s sha16=%s" % (len(rows), len(set(r["seg"] for r in rows)), p, sha16(p)))
        return 0

    # ---- run / summarize：钉定面与值面 ----
    os.makedirs(out, exist_ok=True)
    erc = os.path.join(out, "exit_rc.json")
    state = {"state": "running", "rc": None, "t_start": time.strftime("%Y-%m-%dT%H:%M:%S")}
    json.dump(state, open(erc, "w"), indent=1)
    rc = 1
    try:
        mcp = os.path.join(pkg, "_pin", "mcp")
        if sha16(os.path.join(mcp, "thermo_core.py")) != PIN_TC or sha16(os.path.join(mcp, "nl_ablation.py")) != PIN_NL:
            rc = 9
            raise RuntimeError("PIN_MISMATCH thermo_core/nl_ablation")
        bp = os.path.join(pkg, "belief", "phantom_limb.en.txt")
        belief_on = arg("--belief", "on") == "on"
        belief = ""
        if belief_on:
            if sha16(bp) != PIN_BL:
                rc = 9
                raise RuntimeError("PIN_MISMATCH phantom_limb.en.txt")
            belief = open(bp, encoding="utf-8").read().strip()
        sys.path.insert(0, mcp)
        import thermo_core as tc  # noqa: E402
        import nl_ablation as nl  # noqa: E402
        lines, _ = nl.load_lines()
        if not all(lines.get(k) for k in LINES):
            rc = 3
            raise RuntimeError("VALUE_MISSING prompt lines")
        rows = design(n_tr, seeds, gates, reps)
        prog = os.path.join(out, "n4_progress.jsonl")
        done = set()
        if os.path.exists(prog):
            for ln in open(prog, encoding="utf-8"):
                d = json.loads(ln)
                if d.get("status") == "done":
                    done.add(d["run_id"])
        if mode == "summarize":
            runs = []
            for ln in open(prog, encoding="utf-8"):
                d = json.loads(ln)
                if d.get("status") == "done":
                    r = dict(next(x for x in rows if x["run_id"] == d["run_id"]))
                    fp = os.path.join(out, "sealed", d["run_id"] + ".json")
                    if sha16(fp) != d["sha16"]:
                        rc = 9
                        raise RuntimeError("PIN_MISMATCH sealed " + d["run_id"])
                    r["readings"] = json.load(open(fp, encoding="utf-8"))
                    runs.append(r)
            sp = os.path.join(out, "stratified_counts.json")
            json.dump({"n_runs": len(runs), "table": stratified(runs), "reading_domain": "TINY_NONREADING" if tiny else "N4"},
                      open(sp, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
            log("SUMMARY runs=%d/%d sha16=%s" % (len(runs), len(rows), sha16(sp)))
            rc = 0 if len(runs) == len(rows) else 2
            return rc
        gcfg = {0: tc.load_cfg()}   # G0＝在册默认；G1＝--gate-config 文件（参数位未钉＝缺位即 exit 3）
        g1 = arg("--gate-config")
        if any(r["gate_id"] == 1 for r in rows):
            if not g1 or not os.path.exists(g1):
                rc = 3
                raise RuntimeError("VALUE_MISSING gate G1 config file (参数位未钉·呈主控)")
            gcfg[1] = dict(gcfg[0])
            g1d = json.load(open(g1, encoding="utf-8"))
            bad = sorted(set(g1d) - set(gcfg[0]))
            if bad:
                rc = 3
                raise RuntimeError("VALUE_MISSING unknown gate keys %s" % bad)
            gcfg[1].update(g1d)
        traces, err = load_traces(pkg, set(r["trace_id"] for r in rows))
        if err:
            rc = 9
            raise RuntimeError(err)
        seg = int(arg("--seg", "0"))
        if arg("--device", "cpu") == "cpu":
            try:
                import torch  # noqa: F401
                if torch.cuda.is_available():
                    rc = 5
                    raise RuntimeError("CUDA_VISIBLE with --device cpu")
            except ImportError:
                pass
        budget_s = float(arg("--budget-s", "3600"))
        max_ops = int(arg("--max-ops", "500"))
        stride, settle = (20, 20) if tiny else (STRIDE, nl.SETTLE_EVERY)
        llm = None
        if arg("--llm", "none") == "cuda":
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            from n4_llm_adapter_r2 import LLM as LLM2  # noqa: E402
            llm = LLM2(arg("--model-dir"), max_new=MAX_NEW)
        t0 = time.time()
        todo = [r for r in rows if r["seg"] == seg and r["run_id"] not in done]
        log("SEG %d todo=%d done_prev=%d device=%s llm=%s tiny=%s belief=%s r2_traces=%d" % (seg, len(todo), len(done), arg("--device", "cpu"), llm is not None, tiny, belief_on, len(traces)))
        os.makedirs(os.path.join(out, "sealed"), exist_ok=True)
        for n, r in enumerate(todo, 1):
            ts = time.time()
            ops, tsha, tseed = traces[r["trace_id"]]
            rd = run_cell(tc, nl, gcfg[r["gate_id"]], ops[:max_ops], r["line"], stride, settle, t0, budget_s, llm)
            rd.update(r)
            rd.update({"trace_sha16": tsha, "gate_cfg_digest16": digest(gcfg[r["gate_id"]]),
                       "wall_s": round(time.time() - ts, 3), "domain": "TINY_NONREADING" if tiny else "N4",
                    "belief": "on" if belief_on else "off", "trace_seed": tseed})
            p = os.path.join(out, "sealed", r["run_id"] + ".json")
            json.dump(rd, open(p, "w", encoding="utf-8"), ensure_ascii=False, sort_keys=True)
            with open(prog, "a", encoding="utf-8") as f:
                f.write(json.dumps({"run_id": r["run_id"], "seg": seg, "status": "done", "rc": 0,
                                    "wall_s": rd["wall_s"], "sha16": sha16(p), "t": time.strftime("%H:%M:%S")}) + "\n")
            log("RUN %d/%d %s J7=%d wall=%.1fs" % (n, len(todo), r["run_id"], rd["J7_trigger_count"], rd["wall_s"]))
        rc = 0
        log("SEG_DONE %d" % seg)
        return rc
    except _Budget:
        log("BUDGET_ABORT 存档·断点保留")
        rc = 2
        return rc
    except Exception:
        traceback.print_exc()
        rc = rc if rc in (3, 5, 9) else 1
        return rc
    finally:
        st = dict(state)
        st.update({"state": "done" if rc == 0 else "aborted", "rc": rc, "t_end": time.strftime("%Y-%m-%dT%H:%M:%S")})
        json.dump(st, open(erc, "w"), indent=1)
        log("EXIT rc=%d -> %s" % (rc, erc))


if __name__ == "__main__":
    rc = 1
    try:
        rc = main()
    except BaseException:
        traceback.print_exc()
        rc = 1
    sys.stdout.flush()
    sys.exit(rc)
