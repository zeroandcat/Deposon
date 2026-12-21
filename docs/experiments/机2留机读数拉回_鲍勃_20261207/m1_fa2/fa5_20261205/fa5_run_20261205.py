#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fa5_run_20261205.py — FA2 五臂扩臂窗运行件（鲍勃-实验分析师·2026-12-05 执行窗）
================================================================================
预注册：PR_FA2_20261205_正式（钉定面 D11–D16 见正式件·判点 P4/P5 机械值 0 自判·判定权 PI）
基座：fa_run_20261204.py 修复版 sha16 2f56a448e4d2fe7e（0 触·本件系新立扩展件·同接口）
骨架：four_arm_skeleton_20261203.py sha16 ff54cd808c66c2e7（0 触）
臂：FA-D「等预算评分剪枝」（FA-A 谱系基座＋open_set 容量上限剪枝·D11）
    FA-E「审计无捷径」（FA-BASE 谱系基座＋审计价值面 replay 核验通道·D12）
配对基面：/root/autodl-tmp/runs/fa1_20261204/out/readings_FA-A.json（51cd8b7c577e60ae）
          /root/autodl-tmp/runs/fa1_20261204/out/readings_FA-BASE.json（01ac1b82aa4c5a5c）
红线：判点出口判定权 PI（本件只产机械统计值 0 自判）｜fail-loud｜0 编造｜先钉后跑 0 重钉
凝子层挂接：机面 /root/autodl-tmp/p3_repo_1127/mcp/mcp_server.py 本体层原样 import 直调
            （CONDENSATE_LEDGER 隔离位＝fa5 独立账本·0 触 fa1 账本）
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math, os, random, re, statistics, sys, time, traceback

RUN_DIR = "/root/autodl-tmp/runs/fa5_20261205"
OUT_DIR = os.path.join(RUN_DIR, "out")
MCP_SRV = "/root/autodl-tmp/p3_repo_1127/mcp/mcp_server.py"
MODEL_DIR = "/root/autodl-tmp/models/Qwen3-0.6B"
FA1_DIR = "/root/autodl-tmp/runs/fa1_20261204/out"
FA1_READINGS = {
    "FA-A": (os.path.join(FA1_DIR, "readings_FA-A.json"), "51cd8b7c577e60ae"),
    "FA-BASE": (os.path.join(FA1_DIR, "readings_FA-BASE.json"), "01ac1b82aa4c5a5c"),
}
GLOBAL_SEED = 20261204
STAT_SEED = 20261205
N_QUESTIONS = 500
MAX_CALLS_PER_Q = 16          # D14 等token预算沿 D3 谱系 0 改值
MAX_NEW_TOKENS = 64
K_CANDIDATES = 3
DEPTH_CAP = 6
KERNEL_SIGMA = 1.0
KERNEL_PRUNE_SIM = 0.98
PRUNE_KEEP = 4                # D11 FA-D open_set 容量上限（束宽≥K=3·K+1 余量·文献值径）
ARMS = ["FA-D", "FA-E"]
BOOTSTRAP_B = 2000

def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

def log(msg):
    line = "[%s] %s" % (time.strftime("%F %T"), msg)
    print(line, flush=True)
    try:
        with open(os.path.join(RUN_DIR, "chain_ledger.log"), "a") as f:
            f.write(line + "\n")
    except OSError:
        pass  # 台账面尽力写·stdout（nohup log）为真源·0 阻链

# ----------------------------------------------------------------------------
# 题集（D13：与 FA1 同源同 seed 洗牌·qid 集恒等断言 fail-loud）
# ----------------------------------------------------------------------------
_NUM_RE = re.compile(r"-?\d[\d,]*\.?\d*")

def _load_gsm8k():
    import urllib.request
    sources = [
        ("github_raw_test.jsonl",
         "https://raw.githubusercontent.com/openai/grade-school-math/master/grade_school_math/data/test.jsonl"),
        ("hf_mirror_gsm8k_main_test",
         "https://hf-mirror.com/datasets/openai/gsm8k/resolve/main/main/test-00000-of-00001.parquet"),
    ]
    raw_path = os.path.join(RUN_DIR, "gsm8k_test.raw")
    for name, url in sources:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "fa5-window/1.0"})
            with urllib.request.urlopen(req, timeout=120) as r, open(raw_path, "wb") as f:
                f.write(r.read())
            sz = os.path.getsize(raw_path)
            if sz < 10000:
                raise RuntimeError("too small: %d B" % sz)
            if name.endswith(".jsonl"):
                items = []
                with open(raw_path) as f:
                    for line in f:
                        d = json.loads(line)
                        q = d["question"].strip()
                        a = d["answer"].split("####")[-1].strip()
                        items.append({"qid": len(items), "question": q, "answer": a})
            else:
                import pyarrow.parquet as pq
                t = pq.read_table(raw_path)
                items = []
                for q, a in zip(t.column("question").to_pylist(), t.column("answer").to_pylist()):
                    items.append({"qid": len(items), "question": q.strip(),
                                  "answer": str(a).split("####")[-1].strip()})
            os.remove(raw_path)
            return items, name
        except Exception as e:
            log("ALERT source %s failed: %s" % (name, e))
            continue
    log("ALERT both primary sources failed——FA2 配对基面要求与 FA1 同源（github_raw_test.jsonl）·备径禁用（D13 fail-loud）")
    sys.exit(9)

# ----------------------------------------------------------------------------
# 归一化/等价判据（承 fa_run D8 原式·0 改）
# ----------------------------------------------------------------------------
def normalized_hash(s: str) -> str:
    norm = re.sub(r"\s+", " ", s).strip().lower()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()

def extract_answer(text: str):
    m = None
    for m in re.finditer(r"####\s*(-?[\d,]+\.?\d*)", text):
        pass
    if m:
        return m.group(1)
    nums = _NUM_RE.findall(text)
    return nums[-1].replace(",", "") if nums else None

def grade(pred, expect):
    if pred is None:
        return False
    def norm(x):
        x = str(x).replace(",", "").replace("$", "").strip()
        try:
            f = float(x)
            return int(f) if f == int(f) else f
        except ValueError:
            return x
    return norm(pred) == norm(expect)

# ----------------------------------------------------------------------------
# FA1 读数配对基面 preflight（D13·不符 fail-loud 0 跑 0 静默降级）
# ----------------------------------------------------------------------------
def preflight_fa1_base(n_used):
    base = {}
    for arm, (path, want) in FA1_READINGS.items():
        if not os.path.exists(path):
            log("ALERT FA1 readings missing: %s——D13 fail-loud（0 跑）" % path)
            sys.exit(9)
        got = sha16(path)
        if got != want:
            log("ALERT FA1 readings sha16 mismatch %s: got %s want %s——D13 fail-loud（0 跑）" % (path, got, want))
            sys.exit(9)
        with open(path) as f:
            d = json.load(f)
        recs = d["readings"]
        base[arm] = {r["qid"]: r for r in recs}
        log("FA1-BASE-OK %s sha16=%s n=%d" % (arm, got, len(recs)))
    return base

# ----------------------------------------------------------------------------
# 凝子场本体层挂接（原样·0 新造机制·fa5 独立隔离账本）
# ----------------------------------------------------------------------------
def load_condensate(ledger_path):
    os.environ["CONDENSATE_LEDGER"] = ledger_path
    spec = importlib.util.spec_from_file_location("condensate_field_fa5", MCP_SRV)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["condensate_field_fa5"] = mod
    spec.loader.exec_module(mod)
    return mod

# ----------------------------------------------------------------------------
# 模型后端（D1 谱系：greedy·bf16·cuda:0·逐字承 fa_run 原式）
# ----------------------------------------------------------------------------
class Backend:
    def __init__(self):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.torch = torch
        self.tok = AutoTokenizer.from_pretrained(MODEL_DIR)
        try:
            self.model = AutoModelForCausalLM.from_pretrained(
                MODEL_DIR, dtype=torch.bfloat16).to("cuda:0")
        except TypeError:
            self.model = AutoModelForCausalLM.from_pretrained(
                MODEL_DIR, torch_dtype=torch.bfloat16).to("cuda:0")
        self.model.eval()
        self.torch.manual_seed(GLOBAL_SEED)

    def probe_first_tokens(self, ids, k):
        torch = self.torch
        with torch.no_grad():
            out = self.model(input_ids=ids, use_cache=False)
        logits = out.logits[0, -1, :]
        topk = torch.topk(logits, k).indices.tolist()
        return topk

    def continue_step(self, ids, forced_first=None):
        torch = self.torch
        tok = self.tok
        if forced_first is not None:
            ids = torch.cat([ids, torch.tensor([[forced_first]], device=ids.device)], dim=1)
        kw = dict(input_ids=ids, do_sample=False, num_beams=1, max_new_tokens=MAX_NEW_TOKENS,
                  output_scores=True, output_hidden_states=True, return_dict_in_generate=True,
                  pad_token_id=tok.eos_token_id or tok.pad_token_id)
        with torch.no_grad():
            try:
                out = self.model.generate(**kw)
            except TypeError:
                kw.pop("output_hidden_states")
                out = self.model.generate(**kw)
        seq = out.sequences[0]
        gen_ids = seq[ids.shape[1]:]
        text = tok.decode(gen_ids, skip_special_tokens=True)
        cut = text.find("\n")
        if cut != -1:
            text = text[:cut]
        scores = out.scores
        probs = []
        for i, sc in enumerate(scores):
            p = torch.softmax(sc[0], dim=-1)
            probs.append(float(p[gen_ids[i]].item()))
        n_used = min(len(probs), len(tok.encode(text, add_special_tokens=False)) or len(probs))
        conf = sum(probs[:n_used]) / max(1, n_used)
        emb = None
        hs = getattr(out, "hidden_states", None)
        if hs:
            try:
                vecs = [hs[t][-1][0, -1, :].float() for t in range(len(hs))]
            except (TypeError, IndexError):
                vecs = [hs[t][0, -1, :].float() for t in range(len(hs))]
            emb = torch.stack(vecs).mean(dim=0)
            emb = torch.nn.functional.normalize(emb, dim=0)
        return {"text": text, "gen_ids": gen_ids, "conf": conf, "n_tokens": int(gen_ids.shape[0]),
                "emb": emb, "full_text": tok.decode(gen_ids, skip_special_tokens=True)}

# ----------------------------------------------------------------------------
# 搜索状态（fa_run State 扩展：parent_seq 支路回溯位·FA-E replay 用）
# ----------------------------------------------------------------------------
class State:
    __slots__ = ("text", "depth", "conf", "seq", "emb", "terminal", "answer", "parent_seq")
    def __init__(self, text, depth, conf, seq, emb=None, parent_seq=None):
        self.text = text; self.depth = depth; self.conf = conf
        self.seq = seq; self.emb = emb; self.terminal = False
        self.answer = extract_answer(text) if ("####" in text) else None
        self.parent_seq = parent_seq

def kernel_sim(a, b, sigma):
    import torch
    d2 = float(torch.sum((a - b) ** 2).item())
    return math.exp(-d2 / (2 * sigma * sigma))

def run_question(arm, q, backend, cf=None):
    """单题 FA-D/FA-E 配对执行（骨架接口扩展实装）。返回逐题读数。"""
    rec = {"qid": q["qid"], "arm": arm, "correct": False, "wall_s": 0.0, "calls": 0,
           "forward_probes": 0, "prompt_tokens": 0, "completion_tokens": 0,
           "verifier_calls": 0, "transpo_l1_hits": 0, "transpo_l2_hits": 0,
           "false_merge_candidates": 0, "early_stop_triggers": 0, "kernel_gated": 0,
           "condensate_writes": 0, "condensate_reads": 0, "budget_exhausted": False,
           "score_pruned": 0, "answer": None, "expected": q["answer"],
           "depth_reached": 0, "build_seconds": 0.0,
           "audit_expandability": None, "audit_path_nodes": 0, "audit_recovered": 0,
           "audit_replay_seconds": 0.0, "audit_ledger_entries": 0, "audit_read_calls": 0}
    t0 = time.perf_counter()
    use_cond = (arm == "FA-E")            # D12：FA-E＝FA-BASE 谱系（凝子层全量·审计承载面）
    use_prune = (arm == "FA-D")           # D11：FA-D＝FA-A 谱系＋评分剪枝
    tok, model = backend.tok, backend.model
    base_prompt = ("You are a careful math solver. Solve the problem step by step. "
                   "Write each short step on its own line. End with the final numeric answer "
                   "on its own line in the exact format:\n#### <number>\n\nProblem: %s\n" % q["question"])
    expanded = []
    all_states = {}
    seq = 0
    root = State("", 0, 1.0, seq); seq += 1
    open_set = [(-1.0, root.seq, root)]
    best_answer, best_conf, best_seq, pool_seq = None, -1.0, None, None
    import heapq
    while open_set and rec["calls"] < MAX_CALLS_PER_Q:
        neg, _, st = heapq.heappop(open_set)
        if st.terminal or (st.text and st.answer):
            continue
        mem_block = ""
        if use_cond and cf is not None and st.text:
            t_r = time.perf_counter()
            raw = cf.read_entries("q%d|" % q["qid"])
            rendered = []
            def _unwrap(x):
                if isinstance(x, str):
                    rendered.append(x)
                elif isinstance(x, dict):
                    rendered.append("%s: %s" % (x.get("key", "?"), x.get("text", "")))
                elif isinstance(x, (list, tuple)):
                    for y in x:
                        _unwrap(y)
                else:
                    rendered.append(str(x))
            _unwrap(raw)
            rec["condensate_reads"] += 1
            rec["build_seconds"] += time.perf_counter() - t_r
            if rendered:
                mem_block = "Memory of your progress so far:\n%s\n" % "\n".join(rendered)
        prompt = base_prompt + mem_block + (("Your steps so far:\n%s\n" % st.text) if st.text else "")
        ids = tok.encode(prompt, return_tensors="pt").to("cuda:0")
        rec["prompt_tokens"] += int(ids.shape[1])
        topk = backend.probe_first_tokens(ids, K_CANDIDATES)
        rec["forward_probes"] += 1
        cands = []
        for ft in topk:
            if rec["calls"] >= MAX_CALLS_PER_Q:
                rec["budget_exhausted"] = True
                break
            r = backend.continue_step(ids, forced_first=ft)
            rec["calls"] += 1
            rec["completion_tokens"] += r["n_tokens"]
            step_text = r["text"].strip()
            if not step_text:
                continue
            cands.append((st.text + step_text + "\n", r, step_text))
        kept = []
        for full, r, step_text in cands:
            if full.count("\n") > DEPTH_CAP + 1:
                continue
            emb = r.get("emb")
            if emb is None:
                dup = False
            else:
                dup = False
                for e in expanded:
                    if kernel_sim(emb, e, KERNEL_SIGMA) >= KERNEL_PRUNE_SIM:
                        dup = True
                        break
            if dup:
                rec["kernel_gated"] += 1
                continue
            kept.append((full, r, step_text, emb))
        for full, r, step_text, emb in kept:
            ns = State(full, st.depth + 1, r["conf"], seq, emb, parent_seq=st.seq); seq += 1
            all_states[ns.seq] = ns
            rec["depth_reached"] = max(rec["depth_reached"], ns.depth)
            if emb is not None:
                expanded.append(emb)
            if ns.answer and r["conf"] > best_conf:
                best_answer, best_conf, best_seq = ns.answer, r["conf"], ns.seq
            if use_cond and cf is not None:
                t_w = time.perf_counter()
                cf.write_entry("q%d|d%d|%d" % (q["qid"], ns.depth, ns.seq), step_text)
                rec["condensate_writes"] += 1
                rec["build_seconds"] += time.perf_counter() - t_w
            heapq.heappush(open_set, (-(st.conf * 0.5 + r["conf"] * 0.5), ns.seq, ns))
            if ns.answer:
                ns.terminal = True
        # —— FA-D 评分剪枝（D11：open_set 容量上限·超限按在役优先级保留前 KEEP·余者永久剪除）——
        if use_prune and len(open_set) > PRUNE_KEEP:
            kept_set = heapq.nsmallest(PRUNE_KEEP, open_set)
            rec["score_pruned"] += len(open_set) - len(kept_set)
            open_set = kept_set
            heapq.heapify(open_set)
    if rec["calls"] >= MAX_CALLS_PER_Q and open_set:
        rec["budget_exhausted"] = True
    if best_answer is None:
        pool = max((s for s in all_states.values() if s.text), key=lambda s: s.conf, default=None)
        if pool is not None:
            best_answer = extract_answer(pool.text)
            pool_seq = pool.seq
    rec["answer"] = best_answer
    rec["correct"] = grade(best_answer, q["answer"])
    rec["wall_s"] = time.perf_counter() - t0
    # —— FA-E 审计价值面 replay（D12：本地确定性·0 模型调用 0 占预算·复核耗时单列不入 wall_s）——
    if arm == "FA-E" and cf is not None:
        t_a = time.perf_counter()
        try:
            raw = cf.read_entries("q%d|" % q["qid"])
            rec["audit_read_calls"] = 1
            key_set = set()
            cnt = 0
            def _collect(x):
                nonlocal cnt
                if isinstance(x, dict):
                    cnt += 1
                    k = x.get("key")
                    if k:
                        key_set.add(str(k))
                elif isinstance(x, (list, tuple)):
                    for y in x:
                        _collect(y)
            _collect(raw)
            rec["audit_ledger_entries"] = cnt
            path_seq = best_seq if best_seq is not None else pool_seq
            nodes = []
            s = all_states.get(path_seq) if path_seq is not None else None
            while s is not None:
                nodes.append(s)
                s = all_states.get(s.parent_seq) if s.parent_seq is not None else None
            rec["audit_path_nodes"] = len(nodes)
            recovered = 0
            for s in nodes:
                key = "q%d|d%d|%d" % (q["qid"], s.depth, s.seq)
                if key in key_set:
                    recovered += 1
            rec["audit_recovered"] = recovered
            rec["audit_expandability"] = round(recovered / len(nodes), 4) if nodes else None
        except Exception as e:
            log("ALERT audit-replay qid=%d %s: %s（如实录·0 静默降级·判读权 PI）" % (q["qid"], type(e).__name__, e))
            rec["audit_replay_error"] = "%s: %s" % (type(e).__name__, str(e)[:200])
        rec["audit_replay_seconds"] = round(time.perf_counter() - t_a, 4)
    return rec

# ----------------------------------------------------------------------------
# 统计工具（fa_run §统计 逐字承·0 改）
# ----------------------------------------------------------------------------
def mcnemar_exact(b_ok_a_bad, a_ok_b_bad):
    from math import comb
    n = b_ok_a_bad + a_ok_b_bad
    if n == 0:
        return 1.0
    k = min(b_ok_a_bad, a_ok_b_bad)
    p = sum(comb(n, i) for i in range(0, k + 1)) / 2 ** n * 2
    return min(1.0, p)

def boot_ci(samples, stat, b=BOOTSTRAP_B, seed=STAT_SEED):
    rng = random.Random(seed)
    vals = []
    n = len(samples)
    for _ in range(b):
        s = [samples[rng.randrange(n)] for _ in range(n)]
        vals.append(stat(s))
    vals.sort()
    return [vals[int(0.025 * b)], vals[int(0.975 * b) - 1]]

def pctl(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1) + 0.5))]

# ----------------------------------------------------------------------------
# 主链（双臂串行·逐题配对·fail-loud）
# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--limit", type=int, default=0, help="smoke 预检题数（0＝正式 500·隔离输出沿 fa1 体例）")
    ap.add_argument("--tag", default="", help="smoke 输出后缀（隔离位·不混正式读数）")
    args = ap.parse_args()
    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    smoke = args.limit > 0
    tag = args.tag or ("smoke" if smoke else "")
    os.makedirs(OUT_DIR, exist_ok=True)
    t_start = time.time()
    log("%sCHAIN-START fa5 pid=%d arms=%s prereg=PR_FA2_20261205_正式 base=fa_run_20261204@2f56a448e4d2fe7e(0触) "
        "skeleton=ff54cd808c66c2e7 pins=D11..D16见正式件 seed=%d statseed=%d n=%d budget=%dcalls x %dtok "
        "prune_keep=%d 场地=机1-4090-0.6B%s" %
        ("SMOKE-" if smoke else "", os.getpid(), ",".join(arms), GLOBAL_SEED, STAT_SEED,
         args.limit if smoke else N_QUESTIONS, MAX_CALLS_PER_Q, MAX_NEW_TOKENS, PRUNE_KEEP,
         " smoke_limit=%d" % args.limit if smoke else ""))
    fa1_base = preflight_fa1_base(args.limit if smoke else N_QUESTIONS)
    # 题集（同源同 seed·qid 恒等断言）
    items, src = _load_gsm8k()
    if src != "github_raw_test.jsonl":
        log("ALERT source=%s != FA1 在册源 github_raw_test.jsonl——D13 fail-loud（0 跑）" % src)
        sys.exit(9)
    rng = random.Random(GLOBAL_SEED)
    rng.shuffle(items)
    qs = items[:args.limit] if smoke else items[:N_QUESTIONS]
    qids = {q["qid"] for q in qs}
    for arm, m in fa1_base.items():
        fa1_qids = set(m.keys())
        miss = qids - fa1_qids
        if miss:
            log("ALERT qid set mismatch vs FA1/%s: %d missing——D13 fail-loud（0 跑）" % (arm, len(miss)))
            sys.exit(9)
    log("questions source=%s total=%d selected=%d qid_pairing=OK" % (src, len(items), len(qs)))
    # 凝子场（FA-E 独用·fa5 独立隔离账本·0 触 fa1 账本）
    cf = load_condensate(os.path.join(RUN_DIR, "condensate_ledger_fa5.jsonl"))
    log("condensate field hooked: mcp_server=%s ledger=fa5隔离位" % sha16(MCP_SRV))
    import torch
    backend = Backend()
    log("model loaded: %s torch=%s cuda=%s" % (MODEL_DIR, torch.__version__, torch.cuda.is_available()))
    all_recs = {}
    summaries = {}
    for arm in arms:
        log("ARM-START %s" % arm)
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.empty_cache()
        recs = []
        t_arm = time.perf_counter()
        for i, q in enumerate(qs):
            try:
                r = run_question(arm, q, backend, cf if arm == "FA-E" else None)
            except Exception as e:
                log("ALERT fail-loud arm=%s qid=%s %s: %s" % (arm, q["qid"], type(e).__name__, e))
                traceback.print_exc()
                log("CHAIN-ABORT fail-loud（PR §四：不解释性续跑）")
                sys.exit(9)
            recs.append(r)
            if (i + 1) % 50 == 0:
                acc = sum(x["correct"] for x in recs) / len(recs)
                log("PROGRESS %s %d/%d acc_so_far=%.3f calls_total=%d score_pruned=%d" %
                    (arm, i + 1, len(qs), acc, sum(x["calls"] for x in recs),
                     sum(x["score_pruned"] for x in recs)))
        arm_wall = time.perf_counter() - t_arm
        vram = torch.cuda.max_memory_allocated() / (1 << 20)
        acc = sum(x["correct"] for x in recs) / len(recs)
        walls = [x["wall_s"] for x in recs]
        s = {"arm": arm, "n": len(recs), "accuracy": acc,
             "wall_median_s": statistics.median(walls), "wall_p95_s": pctl(walls, 0.95),
             "wall_mean_s": statistics.mean(walls), "arm_wall_s": arm_wall,
             "vram_peak_mib": round(vram, 1),
             "calls": sum(x["calls"] for x in recs), "forward_probes": sum(x["forward_probes"] for x in recs),
             "prompt_tokens": sum(x["prompt_tokens"] for x in recs),
             "completion_tokens": sum(x["completion_tokens"] for x in recs),
             "kernel_gated": sum(x["kernel_gated"] for x in recs),
             "condensate_writes": sum(x["condensate_writes"] for x in recs),
             "condensate_reads": sum(x["condensate_reads"] for x in recs),
             "score_pruned": sum(x["score_pruned"] for x in recs),
             "budget_exhausted_questions": sum(1 for x in recs if x["budget_exhausted"]),
             "answer_null": sum(1 for x in recs if x["answer"] is None),
             "build_seconds_total": round(sum(x["build_seconds"] for x in recs), 3),
             "audit_replay_seconds_total": round(sum(x["audit_replay_seconds"] for x in recs), 3),
             "audit_ledger_entries": sum(x["audit_ledger_entries"] for x in recs)}
        all_recs[arm] = recs
        summaries[arm] = s
        with open(os.path.join(OUT_DIR, "readings_%s%s.json" % (arm, "_" + tag if tag else "")), "w") as f:
            json.dump({"arm": arm, "source": src, "seed": GLOBAL_SEED, "readings": recs}, f,
                      ensure_ascii=False)
        log("ARM-DONE %s acc=%.4f median=%.3fs p95=%.3fs vram=%.0fMiB calls=%d budget_q=%d "
            "gated=%d cond_w=%d cond_r=%d score_pruned=%d null=%d replay_s=%.1f" %
            (arm, acc, s["wall_median_s"], s["wall_p95_s"], vram, s["calls"],
             s["budget_exhausted_questions"], s["kernel_gated"], s["condensate_writes"],
             s["condensate_reads"], s["score_pruned"], s["answer_null"],
             s["audit_replay_seconds_total"]))
    # —— 判点机械值（0 自判·出口判定权 PI）——
    jd = {"note": "机械统计值·出口判定权 PI·0 自判（PR_FA2 正式件 §三）·0 阈值预填",
          "P4_FA-D_vs_FA1-FA-A": {}, "P5_FA-E_audit_face": {}, "P5_FA-E_vs_FA1-FA-BASE": {}}
    if not smoke:
        d_recs = all_recs.get("FA-D"); e_recs = all_recs.get("FA-E")
        if d_recs:
            a_m = fa1_base["FA-A"]
            pair = [(r, a_m[r["qid"]]) for r in d_recs if r["qid"] in a_m]
            d_ok = [1.0 if r["correct"] else 0.0 for r, _ in pair]
            a_ok = [1.0 if a["correct"] else 0.0 for _, a in pair]
            d_wall = [r["wall_s"] for r, _ in pair]
            a_wall = [a["wall_s"] for _, a in pair]
            da = [d_ok[i] - a_ok[i] for i in range(len(pair))]
            n11 = sum(1 for i in range(len(pair)) if d_ok[i] and not a_ok[i])
            n10 = sum(1 for i in range(len(pair)) if a_ok[i] and not d_ok[i])
            jd["P4_FA-D_vs_FA1-FA-A"] = {
                "n_paired": len(pair),
                "acc_FA-D": round(sum(d_ok) / len(pair), 4), "acc_FA1-FA-A": round(sum(a_ok) / len(pair), 4),
                "acc_diff_D_minus_A": round(sum(da) / len(da), 4),
                "acc_diff_ci95_boot": [round(x, 4) for x in boot_ci(da, statistics.mean)],
                "d_ok_a_bad": n11, "a_ok_d_bad": n10,
                "mcnemar_p_two_sided": round(mcnemar_exact(n11, n10), 6),
                "wall_median_FA-D_s": round(statistics.median(d_wall), 4),
                "wall_median_FA1-FA-A_s": round(statistics.median(a_wall), 4),
                "wall_median_ratio_A_over_D": round(statistics.median(a_wall) / statistics.median(d_wall), 4)
                    if statistics.median(d_wall) else None,
                "calls_FA-D": summaries["FA-D"]["calls"],
                "calls_FA1-FA-A_in_册": "统排回执/GOAL v2.238 在册（A 臂 calls=7962·0 预填替算）",
                "score_pruned_total": summaries["FA-D"]["score_pruned"],
                "budget_exhausted_FA-D": summaries["FA-D"]["budget_exhausted_questions"],
                "answer_null_FA-D": summaries["FA-D"]["answer_null"],
                "prune_keep": PRUNE_KEEP,
            }
        if e_recs:
            ev = [x["audit_expandability"] for x in e_recs if x["audit_expandability"] is not None]
            rv = [x["audit_replay_seconds"] for x in e_recs]
            writes = summaries["FA-E"]["condensate_writes"]
            entries = summaries["FA-E"]["audit_ledger_entries"]
            jd["P5_FA-E_audit_face"] = {
                "expandability_mean": round(statistics.mean(ev), 4) if ev else None,
                "expandability_median": round(statistics.median(ev), 4) if ev else None,
                "expandability_n_valid": len(ev), "expandability_n_null": len(e_recs) - len(ev),
                "audit_replay_seconds_total": round(sum(rv), 3),
                "audit_replay_seconds_median": round(statistics.median(rv), 4),
                "ledger_entries_total": entries, "condensate_writes_total": writes,
                "ledger_completeness_ratio": round(entries / writes, 4) if writes else None,
                "audit_read_calls_total": sum(x["audit_read_calls"] for x in e_recs),
                "note": "审计价值面单列·与准确率分列 0 混总分（kimi 边界 verbatim 承）",
            }
            b_m = fa1_base["FA-BASE"]
            pair = [(r, b_m[r["qid"]]) for r in e_recs if r["qid"] in b_m]
            e_ok = [1.0 if r["correct"] else 0.0 for r, _ in pair]
            b_ok = [1.0 if a["correct"] else 0.0 for _, a in pair]
            n11 = sum(1 for i in range(len(pair)) if e_ok[i] and not b_ok[i])
            n10 = sum(1 for i in range(len(pair)) if b_ok[i] and not e_ok[i])
            jd["P5_FA-E_vs_FA1-FA-BASE"] = {
                "n_paired": len(pair),
                "acc_FA-E": round(sum(e_ok) / len(pair), 4), "acc_FA1-FA-BASE": round(sum(b_ok) / len(pair), 4),
                "acc_diff_E_minus_BASE": round(sum(e_ok[i] - b_ok[i] for i in range(len(pair))) / len(pair), 4),
                "e_ok_base_bad": n11, "base_ok_e_bad": n10,
                "mcnemar_p_two_sided": round(mcnemar_exact(n11, n10), 6),
                "wall_median_ratio_BASE_over_E": round(
                    statistics.median([a["wall_s"] for _, a in pair]) /
                    statistics.median([r["wall_s"] for r, _ in pair]), 4)
                    if statistics.median([r["wall_s"] for r, _ in pair]) else None,
                "note": "配置等值机械对表（同谱系基座·差异面如实录 0 归因·判定权 PI）",
            }
        with open(os.path.join(OUT_DIR, "judgment_inputs_fa2.json"), "w") as f:
            json.dump(jd, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT_DIR, "summary_arms%s.json" % ("_" + tag if tag else "")), "w") as f:
        json.dump({"summaries": summaries, "judgment_inputs": jd,
                   "source": src, "elapsed_s": round(time.time() - t_start, 1)}, f,
                  ensure_ascii=False, indent=1)
    log("CHAIN-DONE fa5 elapsed=%.0fs out=%s" % (time.time() - t_start, OUT_DIR))

if __name__ == "__main__":
    main()
