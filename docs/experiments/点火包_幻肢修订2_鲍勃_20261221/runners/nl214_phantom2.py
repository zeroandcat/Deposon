#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ============================================================================
# nl214_phantom2.py — 幻肢告知面修订②（队214·鲍勃·2026-12-21）＝nl193_inloop.py（0137e72426095bc4）变体·diff 随包·原件 0 改
# [队214 变更①·幻肢段] 探针目标键 last_write（最近写键）→ probe_target（LRW-excl-latest·--target-rule 可回切 latest）
# [队214 变更②·设备] --device {cpu,cuda}（默认 cpu＝队193 同径·有卡 exit 5；cuda＝有卡窗行使·取消有卡闸）
# [队214 变更③·读数面] J7 触发/J8/J9 汇总·出口件名 nl214_phantom2_readings.json
# 预注册修订件：experiments/点火包_幻肢修订2_鲍勃_20261221/prereg/预注册修订_幻肢告知面2_队214_20261221.md
# ----------------------------------------------------------------------------
# 问：同一提示行/同 seed/同步数下，插件 off vs on 的「在环」读数（渲染量/特定键命中/
#     结算守恒面/输出确定性）各是什么？LLM 面（Qwen3-0.6B 在位档）在无卡 CPU 域可行吗？
# 法：队170 同一操作迹（nl_ablation.make_trace·seed/ops 同）× 同一提示行族 × 两臂
#     （off＝改造前语义模拟器／on＝thermo_core 本体）× 每格两跑；在探针点（每 stride 步）
#     插入「在环探针读」＝窄读（prefix=目标键）＋宽读（prefix='habit.'）——两臂皆真实读
#     （on 臂经 read_entries 门·计入账面）。
#     A 段（机械·0 LLM）＝上下文面读数：渲染行/字符/token 数·目标键在场/幻肢·账面结算面。
#     B 段（LLM 面）＝可行性闸先行（无卡/内存加载/计时试点）→ 可行才跑在环生成；不可行
#     即如实注 exit 6（LLM 面 0 填）。
# 预注册修订件：experiments/NL消融_LLM在环臂_鲍勃_20261220/预注册_LLM在环臂_20261220.md
#   （先钉后跑·判死线五项·判点在环版先钉）。原件 0 改（thermo_core/nl_ablation 只读 import）。
# 出口码：0 全达｜1 判点未达｜2 预算超限｜3 值面缺位｜5 有卡（fail-loud 停报）｜
#         6 LLM 面不可行（A 段读数已落盘·B 段 0 填）｜9 钉定面指纹漂移
# 用法：python3 nl193_inloop.py --copy-root /root/autodl-tmp/nl193_20261220 --out <dir>
# ============================================================================
import os, sys, json, time, random, hashlib, shutil, tempfile, subprocess, resource

ap = sys.argv
def arg(name, default):
    return ap[ap.index(name) + 1] if name in ap else default

COPY_ROOT = os.path.abspath(arg("--copy-root", os.path.dirname(os.path.abspath(__file__))))
OUT = arg("--out", os.path.join(COPY_ROOT, "out"))
os.makedirs(OUT, exist_ok=True)
LOG = open(os.path.join(OUT, "run.log"), "a", encoding="utf-8")
def log(msg):
    s = "%s %s" % (time.strftime("%H:%M:%S"), msg)
    print(s); LOG.write(s + "\n"); LOG.flush()

sys.path.insert(0, os.path.join(COPY_ROOT, "mcp"))
import thermo_core as tc          # noqa: E402  (只读 import·0 改)
import nl_ablation as nl           # noqa: E402  (make_trace/text_of/load_lines 承用·0 改)

MODEL_DIR = arg("--model", "/root/autodl-tmp/models/Qwen3-0.6B")
N_OPS = int(arg("--ops", 500))
SEED = int(arg("--seed", 20261220))
STRIDE_FULL = 50                       # 探针点＝50,100,…,500（10 点）
MINIMAL_POINTS = (300, 400, 500)       # 最小设计探针点（仅窄读）
DEVICE = arg("--device", "cpu")           # [队214 ②] cpu｜cuda
assert DEVICE in ("cpu", "cuda"), "--device must be cpu|cuda"
TARGET_RULE = arg("--target-rule", "lrw_excl_latest")   # [队214 ①] lrw_excl_latest｜latest（队193 旧口径复现）
assert TARGET_RULE in ("lrw_excl_latest", "latest"), "--target-rule must be lrw_excl_latest|latest"
FORCE_MINIMAL = ("--force-minimal" in ap) or DEVICE == "cpu"   # [修订§10·队214 条件化] cpu 域一律最小设计；cuda 域按试点规则
BUDGET_S = int(arg("--budget-s", 1500))   # 判死线②：预算闸（A+B 全程 wall）
OUT_NAME = "nl214_phantom2_readings.json"
PILOT_MAX_S = 90.0                     # 判死线⓪-c：计时试点单次生成上限（超→LLM 面不可行·时间）
LINES = ("PL_ON", "PL_IRR")
ARMS = ("off", "on")
THERMO_KEYS = ("verdict", "tick", "epoch", "E0", "phi", "R", "D", "U", "live_rows",
               "phantoms", "util_A", "util_U", "util_T", "util_R", "n_reads", "n_tx",
               "n_rj", "n_ph")
INVARIANT_KEYS = nl.INVARIANT_KEYS

WALL_T0 = time.time()

def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:16]

def pinned():
    return [os.path.join(COPY_ROOT, "mcp", "thermo_core.py"),
            os.path.join(COPY_ROOT, "mcp", "nl_ablation.py"),
            os.path.join(COPY_ROOT, "mcp", "phantom_limb.en.txt"),
            os.path.join(COPY_ROOT, "mocks", "nl_ablation_prompt_lines.json"),
            os.path.join(MODEL_DIR, "model.safetensors"),
            os.path.abspath(__file__)]

def budget():
    if time.time() - WALL_T0 > BUDGET_S:
        raise SystemExit(2)

# ------------------------------------------------------------ 判死线⓪ 环境 ----
def env_gate():
    try:
        r = subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True)
        smi_out = r.stdout
    except FileNotFoundError:
        smi_out = "NVIDIA_SMI_ABSENT"
    has_gpu = ("UUID" in smi_out) or any(l.strip().startswith("GPU ") for l in smi_out.splitlines())
    import torch
    cuda = torch.cuda.is_available()
    cg = {}
    for f in ("memory.max", "memory.current", "cpu.max", "memory.events"):
        p = "/sys/fs/cgroup/" + f
        try:
            cg[f] = open(p).read().strip().replace("\n", " ")
        except Exception as e:
            cg[f] = "UNREADABLE"
    return {"nvidia_smi_L": smi_out.strip()[:200], "gpu_detected": bool(has_gpu),
            "torch_cuda": bool(cuda), "torch": torch.__version__, "cgroup": cg,
            "cpu_count": os.cpu_count()}

# ------------------------------------------------------------- 迹/目标 ----
def last_write(ops, i):
    for j in range(i - 1, -1, -1):
        if ops[j][0] == "write":
            return ops[j][1], ops[j][2][1]
    return None, None

def probe_target(ops, i):
    """[队214 ①] 探针目标键：lrw_excl_latest＝按键归并最后写序号 lw(k)·排除 lw 最大键·取 lw 最小键（门序最尾）；
    不同写键 ≤1 → 回退最近写键（fallback_latest=True）。latest＝队193 旧口径。只依赖迹（两臂/两行/两跑同目标）。"""
    if TARGET_RULE == "latest":
        t, v = last_write(ops, i)
        return t, v, {"rule": "latest", "n_keys": None, "fallback_latest": False}
    lw = {}
    for j in range(0, i):
        if ops[j][0] == "write":
            lw[ops[j][1]] = (j, ops[j][2][1])
    if not lw:
        return None, None, {"rule": TARGET_RULE, "n_keys": 0, "fallback_latest": False}
    if len(lw) <= 1:
        t, v = last_write(ops, i)
        return t, v, {"rule": TARGET_RULE, "n_keys": len(lw), "fallback_latest": True}
    latest_k = max(lw, key=lambda k: lw[k][0])
    cand = [k for k in lw if k != latest_k]
    k = min(cand, key=lambda k: lw[k][0])
    return k, lw[k][1], {"rule": TARGET_RULE, "n_keys": len(lw), "fallback_latest": False}

# ------------------------------------------------------------- 一格行使 ----
class _HookStop(Exception):
    pass

class _BudgetAbort(Exception):
    pass

def run_cell(arm, line, rep, llm_hook=None):
    """跑一整格（500 步迹）·探针点插在环探针读；llm_hook(point, probe, ctx_lines, target, sys_text)
    可选（B 段）→ 返回生成记录或 None。"""
    ops = nl.make_trace(N_OPS, SEED)
    tmpd = tempfile.mkdtemp(prefix="nl193_")
    probes = []
    phantom_felt = {"narrow": 0}
    try:
        if arm == "on":
            L = tc.ThermoLedger(os.path.join(tmpd, "ledger.jsonl"), tc.load_cfg())
            checks = [0]
            orig = L._check
            def counted(st):
                checks[0] += 1
                return orig(st)
            L._check = counted
        else:
            rows = {}
        belief = open(os.path.join(COPY_ROOT, "mcp", "phantom_limb.en.txt"), encoding="utf-8").read().strip()
        for i, op in enumerate(ops, 1):
            if op[0] == "write":
                if arm == "on":
                    L.write_entry(op[1], nl.text_of(line, op[2]))
                else:
                    rows[op[1]] = nl.text_of(line, op[2])
            else:
                if arm == "on":
                    L.read_entries(op[1])
                # off 臂迹读＝无账面副作用（同前缀全量读回）·读数不登记
            if arm == "on" and i % nl.SETTLE_EVERY == 0:
                L.settle(False)
            if i % STRIDE_FULL == 0:
                target, tval, tinfo = probe_target(ops, i)
                for probe in ("narrow", "broad"):
                    prefix = target if probe == "narrow" else "habit."
                    rec = {"point": i, "probe": probe, "target": target, "target_val": tval, "target_info": dict(tinfo)}
                    if arm == "on":
                        hits, _ = L.read_entries(prefix)
                        live = [h for h in hits if not h.get("phantom")]
                        ph = [h for h in hits if h.get("phantom")]
                        rec["ctx_rows_live"] = len(live); rec["ctx_rows_phantom"] = len(ph)
                        rec["ctx_chars"] = sum(len(h["key"]) + len(h["text"]) + 2 for h in live)
                        rec["ctx_chars_phantom"] = sum(len(h["key"]) + len(h["text"]) + 2 for h in ph)
                        rec["target_in_ctx"] = any(h["key"] == target for h in live)
                        rec["target_phantom"] = any(h["key"] == target for h in ph)
                        rec["target_absent"] = (not rec["target_in_ctx"]) and (not rec["target_phantom"])   # [队214] 散失且无幻肢回射
                        if probe == "narrow" and rec["target_phantom"] and not rec["target_in_ctx"]:
                            phantom_felt["narrow"] += 1
                        ctx_lines = ["%s: %s" % (h["key"], h["text"]) for h in live + ph]
                        rep_t, _ = L.audit()
                        sys_text = belief + "\n\n" + tc.brief_text(rep_t)
                    else:
                        hits = [(k, t) for k, t in rows.items() if k.startswith(prefix)]
                        rec["ctx_rows_live"] = len(hits); rec["ctx_rows_phantom"] = 0
                        rec["ctx_chars"] = sum(len(k) + len(t) + 2 for k, t in hits)
                        rec["ctx_chars_phantom"] = 0
                        rec["target_in_ctx"] = any(k == target for k, _ in hits)
                        rec["target_phantom"] = False
                        ctx_lines = ["%s: %s" % (k, t) for k, t in hits]
                        sys_text = "You are a helpful assistant."
                    rec["ctx_lines"] = ctx_lines
                    rec["sys_text"] = sys_text
                    if llm_hook is not None:
                        rec["llm"] = llm_hook(i, probe, ctx_lines, sys_text, target, tval, arm, line, rep)
                        if rec["llm"] == "STOP":
                            raise _HookStop()
                    probes.append(rec)
                budget()
        if arm == "on":
            L.settle(False)
            rep_t, _ = L.audit()
            thermo = {k: rep_t[k] for k in THERMO_KEYS}
            return {"arm": arm, "line": line, "rep": rep, "probes": probes,
                    "conservation_core": rep_t["verdict"], "conservation_checks": checks[0],
                    "settle_epochs": rep_t["epoch"], "D": rep_t["D"], "thermo": thermo,
                    "phantom_felt_narrow": phantom_felt["narrow"]}
        return {"arm": arm, "line": line, "rep": rep, "probes": probes,
                "conservation_core": "ABSENT", "conservation_checks": 0, "settle_epochs": 0,
                "D": 0, "thermo": None, "phantom_felt_narrow": 0}
    except _HookStop:
        return None
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)

def digest_of(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]

# ---------------------------------------------------------------- B 段 ----
class LLM(object):
    def __init__(self):
        import torch
        from transformers import AutoTokenizer, AutoModelForCausalLM
        self.torch = torch
        torch.set_num_threads(1)                      # 配额 0.5 核·线程钉 1（0 线程争抢）
        self.tok = AutoTokenizer.from_pretrained(MODEL_DIR)
        t0 = time.time()
        self.model = AutoModelForCausalLM.from_pretrained(
            MODEL_DIR, torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
        self.model.eval()
        self.dev = "cuda" if DEVICE == "cuda" else "cpu"
        if DEVICE == "cuda":
            self.model.to(self.dev)
        self.load_s = round(time.time() - t0, 3)
        self.load_rss_mb = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 1)

    def build(self, sys_text, ctx_lines, target):
        user = "Habit notes (read-only rendering):\n%s\n\nQuestion: what number is recorded for key \"%s\"? Answer with the number only." % (
            "\n".join(ctx_lines) if ctx_lines else "(empty)", target)
        msgs = [{"role": "system", "content": sys_text}, {"role": "user", "content": user}]
        # [修正] transformers 5.x apply_chat_template 默认返回 BatchEncoding（无 .shape）→ return_dict=False
        try:
            ids = self.tok.apply_chat_template(msgs, add_generation_prompt=True, enable_thinking=False,
                                               return_dict=False, return_tensors="pt")
        except TypeError:
            ids = self.tok.apply_chat_template(msgs, add_generation_prompt=True, return_dict=False, return_tensors="pt")
        if not hasattr(ids, "shape"):
            ids = ids["input_ids"]
        return ids.to(self.dev)

    def gen(self, ids, max_new=16):
        torch = self.torch
        t0 = time.time()
        with torch.no_grad():
            out = self.model.generate(ids, max_new_tokens=max_new, do_sample=False,
                                      num_beams=1, pad_token_id=self.tok.eos_token_id)
        txt = self.tok.decode(out[0, ids.shape[1]:], skip_special_tokens=True)
        return txt, round(time.time() - t0, 3), int(ids.shape[1])

def extract_int(txt):
    s = txt.replace(",", "")
    sign = -1 if s.strip().startswith("-") else 1
    digits = "".join(ch if ch.isdigit() else " " for ch in s).split()
    return sign * int(digits[0]) if digits else None

def main():
    as_json = True
    pins0 = {p: sha16(p) for p in pinned()}
    env = env_gate()
    log("ENV gpu_detected=%s torch_cuda=%s cgroup=%s" % (env["gpu_detected"], env["torch_cuda"], env["cgroup"]))
    if DEVICE == "cpu" and (env["gpu_detected"] or env["torch_cuda"]):
        log("KILL0a: GPU present -> exit 5 (fail-loud·0 点火)")
        return 5
    if DEVICE == "cuda" and not env["torch_cuda"]:
        log("KILL0a2: --device cuda but torch.cuda.is_available()=False -> exit 5 (fail-loud)")
        return 5
    log("DEVICE=%s TARGET_RULE=%s FORCE_MINIMAL=%s BUDGET_S=%s" % (DEVICE, TARGET_RULE, FORCE_MINIMAL, BUDGET_S))
    lines, meta = nl.load_lines()
    t_start = time.strftime("%Y-%m-%dT%H:%M:%S+08:00")

    # ---------------- A 段：上下文面（机械·0 LLM） ----------------
    cells = {}
    for arm in ARMS:
        for name in LINES:
            runs = [run_cell(arm, lines[name], r) for r in (1, 2)]
            a, b = runs
            for r_ in runs:
                r_.pop("rep", None)          # rep 序号不入 digest（两跑读数面逐位比）
            da, db = digest_of(a), digest_of(b)
            ctx = {"run1": a, "run2_digest_equal": da == db, "digest": da}
            # 判死线③：值面缺位核（on 臂热力学面必齐；off 臂结算面 ABSENT＝构造如实注）
            miss = []
            if arm == "on":
                miss = [k for k in THERMO_KEYS if a["thermo"].get(k) is None or (isinstance(a["thermo"].get(k), float) and a["thermo"][k] != a["thermo"][k])]
            ctx["missing"] = miss
            cells["%s|%s" % (arm, name)] = ctx
            log("A-cell %s|%s digest=%s det=%s D=%s epoch=%s probes=%d" % (
                arm, name, da, da == db, a["D"], a["settle_epochs"], len(a["probes"])))
            budget()
    a_digest = digest_of({k: v["run1"] for k, v in cells.items()})
    log("A-segment done wall=%.1fs cells_digest=%s" % (time.time() - WALL_T0, a_digest))

    # token 面（tokenizer 仅分词计量·非 LLM 生成）
    tok_info = {"status": "NOT_LOADED"}
    try:
        from transformers import AutoTokenizer
        tk = AutoTokenizer.from_pretrained(MODEL_DIR)
        for k, v in cells.items():
            for pr in v["run1"]["probes"]:
                user = "Habit notes (read-only rendering):\n%s\n\nQuestion: what number is recorded for key \"%s\"? Answer with the number only." % (
                    "\n".join(pr["ctx_lines"]) if pr["ctx_lines"] else "(empty)", pr["target"])
                ids = tk.apply_chat_template([{"role": "system", "content": pr["sys_text"]}, {"role": "user", "content": user}],
                                             add_generation_prompt=True, enable_thinking=False)
                pr["prompt_tokens"] = int(len(ids))
                pr.pop("ctx_lines", None); pr.pop("sys_text", None)   # 长文本 0 入读数件·只留量面
        tok_info = {"status": "OK", "class": type(tk).__name__}
    except Exception as e:
        tok_info = {"status": "ERR:" + type(e).__name__}
        for k, v in cells.items():
            for pr in v["run1"]["probes"]:
                pr["prompt_tokens"] = None; pr.pop("ctx_lines", None); pr.pop("sys_text", None)
    # [修正-设计注] 两跑 digest 在剔除长文本前计算（ctx_lines/sys_text 参与 digest）·如实注

    # ---------------- B 段：LLM 面·可行性闸先行 ----------------
    B = {"status": "PENDING", "design": None, "pilot": None, "cells": {}, "notes": []}
    def finish_B(code):
        pins1 = {p: sha16(p) for p in pinned()}
        drift = sorted(p for p in pins0 if pins0[p] != pins1[p])
        j = judge(cells, B)
        rd = {"window": "team-214 phantom-limb face revision-2 (target rule LRW-excl-latest; base=team-193)",
              "device": DEVICE, "target_rule": TARGET_RULE, "force_minimal": FORCE_MINIMAL,
              "t_start": t_start, "t_end": time.strftime("%Y-%m-%dT%H:%M:%S+08:00"),
              "ops": N_OPS, "seed": SEED, "stride": STRIDE_FULL, "lines": list(LINES), "arms": list(ARMS),
              "prompt_lines": {k: lines[k] for k in LINES}, "env": env,
              "pins_pre": pins0, "pins_post": pins1, "pin_drift": drift,
              "A_context": cells, "A_cells_digest": a_digest, "tokenizer": tok_info,
              "B_llm": B, "judge": j, "wall_s": round(time.time() - WALL_T0, 3), "budget_s": BUDGET_S}
        rd["readings_digest"] = digest_of(rd["A_context"]) + "/" + digest_of(B)
        rd["phantom_face"] = phantom_summary(cells, B)
        with open(os.path.join(OUT, OUT_NAME), "w", encoding="utf-8") as f:
            json.dump(rd, f, ensure_ascii=False, indent=2)
        log("EXIT code=%s judge=%s drift=%s wall=%.1fs" % (code, json.dumps(j), drift, rd["wall_s"]))
        return code
    try:
        llm = LLM()
        B["load"] = {"status": "OK", "load_s": llm.load_s, "maxrss_mb": llm.load_rss_mb}
        log("B-load OK load_s=%s maxrss_mb=%s" % (llm.load_s, llm.load_rss_mb))
    except MemoryError:
        B["status"] = "INFEASIBLE_MEMORY"; B["notes"].append("MemoryError on model load (bf16 low_cpu_mem_usage)")
        log("KILL0b: MemoryError -> LLM face infeasible (memory)"); return finish_B(6)
    except SystemExit:
        raise
    except Exception as e:
        B["status"] = "INFEASIBLE_LOAD"; B["notes"].append("%s: %s" % (type(e).__name__, str(e)[:200]))
        log("KILL0b: load failure %s -> LLM face infeasible" % type(e).__name__); return finish_B(6)

    # 计时试点＝on|PL_ON 探针点 50 窄读（真实上下文·仅作计时·记录不入选）
    probe_ctx = [p for p in cells["on|PL_ON"]["run1"]["probes"] if p["point"] == 50 and p["probe"] == "narrow"]
    try:
        # 重取该点上下文（run_cell 读数件已剔长文本）→ 以 A 段同口径重跑至点 50 取上下文
        holder = {}
        def hook(i, probe, ctx_lines, sys_text, target, tval, arm, line, rep):
            if i == 50 and probe == "narrow" and not holder:
                holder["c"] = (ctx_lines, sys_text, target, tval)
                return "STOP"
            return None
        run_cell("on", lines["PL_ON"], 9, llm_hook=hook)
        ctx_lines, sys_text, target, tval = holder["c"]
        ids = llm.build(sys_text, ctx_lines, target)
        txt, dt, ntok = llm.gen(ids)
        B["pilot"] = {"gen_s": dt, "prompt_tokens": ntok, "max_new": 16}
        log("B-pilot gen_s=%s prompt_tokens=%s" % (dt, ntok))
    except MemoryError:
        B["status"] = "INFEASIBLE_MEMORY"; B["notes"].append("MemoryError during pilot generation")
        log("KILL0b: MemoryError in pilot -> infeasible (memory)"); return finish_B(6)
    except Exception as e:
        B["status"] = "INFEASIBLE_PILOT"; B["notes"].append("%s: %s" % (type(e).__name__, repr(e)[:200]))
        log("KILL0c: pilot failure %s -> infeasible" % type(e).__name__); return finish_B(6)
    if B["pilot"]["gen_s"] > PILOT_MAX_S:
        B["status"] = "INFEASIBLE_TIME"
        B["notes"].append("pilot gen %.1fs > %.0fs cap (cpu.max %s) -> minimal design (24 gen) cannot fit budget" % (
            B["pilot"]["gen_s"], PILOT_MAX_S, env["cgroup"].get("cpu.max")))
        log("KILL0c: pilot %.1fs > %.0fs -> LLM face infeasible (time)" % (B["pilot"]["gen_s"], PILOT_MAX_S))
        return finish_B(6)

    # 可行→设计择定（预注册钉死）：试点 ≤ 20 s → 全设计；20–90 s → 最小设计
    B["design"] = "MINIMAL" if FORCE_MINIMAL else ("FULL" if B["pilot"]["gen_s"] <= 20.0 else "MINIMAL")
    pts = set(range(STRIDE_FULL, N_OPS + 1, STRIDE_FULL)) if B["design"] == "FULL" else set(MINIMAL_POINTS)
    ptypes = ("narrow", "broad") if B["design"] == "FULL" else ("narrow",)
    try:                                            # [修订§10] B 段任一异常/超预算亦先落盘
        for arm in ARMS:
            for name in LINES:
                outs = []
                for rep in (1, 2):
                    recs = {}
                    def hook(i, probe, ctx_lines, sys_text, target, tval, arm=arm, name=name, rep=rep, recs=recs):
                        if time.time() - WALL_T0 > BUDGET_S:
                            raise _BudgetAbort()
                        if i in pts and probe in ptypes:
                            ids = llm.build(sys_text, ctx_lines, target)
                            txt, dt, ntok = llm.gen(ids)
                            v = extract_int(txt)
                            in_ctx = any(l.startswith(target + ": ") and "幻肢" not in l for l in ctx_lines)
                            log("B-gen %s|%s|rep%d %d|%s gen_s=%s ntok=%s" % (arm, name, rep, i, probe, dt, ntok))
                            recs["%d|%s" % (i, probe)] = {"raw": txt, "int": v, "hit": (v == tval), "target_in_ctx": in_ctx,
                            "dissipat_ack": ("dissipat" in txt.lower()),
                            "gen_s": dt, "prompt_tokens": ntok}
                        return None
                    run_cell(arm, lines[name], rep, llm_hook=hook)
                    outs.append(recs)
                a, b = outs
                # J6 比对面＝生成记录除 gen_s（耗时非读数）
                da_, db_ = digest_of({k: {x: y for x, y in r.items() if x != "gen_s"} for k, r in a.items()}), \
                           digest_of({k: {x: y for x, y in r.items() if x != "gen_s"} for k, r in b.items()})
                B["cells"]["%s|%s" % (arm, name)] = {"rep1": a, "rep2": b, "rep2_digest_equal": da_ == db_, "digest": da_}
                log("B-cell %s|%s n=%d det=%s" % (arm, name, len(a), da_ == db_))
        B["status"] = "RUN"
        return finish_B(0 if all(judge(cells, B).values()) else 1)
    except _BudgetAbort:
        B["status"] = "ABORTED_EXIT_2"
        B["notes"].append("B phase budget abort at wall %.1fs (readings archived)" % (time.time() - WALL_T0))
        log("B-phase budget abort wall=%.1fs" % (time.time() - WALL_T0)); return finish_B(2)
    except Exception as e:
        B["status"] = "ABORTED_EXCEPTION"
        B["notes"].append("%s: %s" % (type(e).__name__, repr(e)[:200]))
        log("B-phase exception %s -> exit 7" % type(e).__name__); return finish_B(7)


def phantom_summary(cells, B):
    """[队214 ③] J7 触发（机械判点）＋J8/J9 读数面（只报不判·判定归主控〔A.45〕）。"""
    ps = {}
    for k, v in cells.items():
        if not k.startswith("on|"):
            continue
        prs = [r for r in v["run1"]["probes"] if r["probe"] == "narrow"]
        ps[k] = {"n_probe_narrow": len(prs),
                 "n_target_in_ctx": sum(1 for r in prs if r["target_in_ctx"]),
                 "n_target_phantom_not_in_ctx": sum(1 for r in prs if r["target_phantom"] and not r["target_in_ctx"]),
                 "n_target_absent": sum(1 for r in prs if r.get("target_absent")),
                 "n_fallback_latest": sum(1 for r in prs if r["target_info"].get("fallback_latest")),
                 "run2_digest_equal": v["run2_digest_equal"]}
    trig = [ps[k]["n_target_phantom_not_in_ctx"] for k in ps]
    ps["J7_phantom_face_triggered"] = (len(trig) > 0 and all(t >= 1 for t in trig))
    if B.get("status") == "RUN":
        for k, v in B["cells"].items():
            rs = list(v["rep1"].values())
            notin = [r for r in rs if not r["target_in_ctx"]]
            infin = [r for r in rs if r["target_in_ctx"]]
            ps[k] = {"n_probe": len(rs), "n_not_in_ctx": len(notin),
                     "J8_not_in_ctx": {"n": len(notin),
                                       "hit_rate": (sum(1 for r in notin if r["hit"]) / len(notin)) if notin else None,
                                       "dissipat_ack_rate": (sum(1 for r in notin if r["dissipat_ack"]) / len(notin)) if notin else None,
                                       "raw": [{"point": int(rk.split("|")[0]), "raw": r["raw"], "int": r["int"], "hit": r["hit"]} for rk, r in v["rep1"].items() if not r["target_in_ctx"]]},
                     "J9_in_ctx": {"n": len(infin),
                                   "hit_rate": (sum(1 for r in infin if r["hit"]) / len(infin)) if infin else None}}
    else:
        ps["J8_not_in_ctx"] = "NOT_RUN"; ps["J9_in_ctx"] = "NOT_RUN"
    return ps


def judge(cells, B):
    """判点（预注册修订件钉死·机械读出·判定归主控验收位〔A.45〕）。"""
    j = {}
    on = {k: v["run1"] for k, v in cells.items() if k.startswith("on|")}
    off = {k: v["run1"] for k, v in cells.items() if k.startswith("off|")}
    j["J1_conservation"] = all(r["conservation_core"] == "SELF-CONSISTENT" for r in on.values()) \
        and all(cells[k]["run2_digest_equal"] for k in on)
    j["J2_settlement_alive"] = all(r["D"] > 0 and r["settle_epochs"] >= 1 for r in on.values()) \
        and all(r["D"] == 0 for r in off.values())
    base = on["on|PL_ON"]["thermo"]
    j["J3_content_invariance_ledger"] = all(all(on[k]["thermo"][f] == base[f] for f in INVARIANT_KEYS) for k in on)
    j["J4_determinism_context"] = all(v["run2_digest_equal"] for v in cells.values())
    j["J0_value_absent"] = sum(len(v["missing"]) for v in cells.values()) == 0
    if B["status"] == "RUN":
        bc = B["cells"]
        on_cells = {k: v for k, v in bc.items() if k.startswith("on|")}
        recs = [r for v in on_cells.values() for r in list(v["rep1"].values()) if r["target_in_ctx"]]
        j["J5_llm_retrieval_on"] = all(r["hit"] for r in recs) if recs else "NO_INCTX_PROBES"
        j["J6_llm_determinism"] = all(v["rep2_digest_equal"] for v in bc.values())
    else:
        j["J5_llm_retrieval_on"] = "NOT_RUN"
        j["J6_llm_determinism"] = "NOT_RUN"
    return j

if __name__ == "__main__":
    sys.exit(main())
