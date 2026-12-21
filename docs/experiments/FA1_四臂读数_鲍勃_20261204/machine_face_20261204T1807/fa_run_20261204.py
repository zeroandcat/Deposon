#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fa_run_20261204.py — FA1 四臂执行窗运行件（鲍勃-实验分析师·2026-12-04 执行窗）
================================================================================
预注册：PR_FA1_20261204_075X_正式（正式件 §一 D1–D10 已钉·判点/负边界承草稿 0 改）
骨架：four_arm_skeleton_20261203.py（sha16 ff54cd808c66c2e7·原件 0 触·本件按其接口实装）
臂：FA-BASE（凝子层全量＋核门控）/ FA-A（核门控）/ FA-B（A＋转置表 L1+L2）/ FA-C（B＋早停）
红线：判点三出口判定权 PI（本件只产机械统计值 0 自判）｜fail-loud｜0 编造｜先钉后跑 0 重钉
凝子层挂接：机面 /root/autodl-tmp/p3_repo_1127/mcp/mcp_server.py 凝子场 harness 本体层
            （write_entry/read_entries 原样 import 直调·CONDENSATE_LEDGER 隔离位·0 新造机制）
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math, os, random, re, statistics, sys, time, traceback

RUN_DIR = "/root/autodl-tmp/runs/fa1_20261204"
OUT_DIR = os.path.join(RUN_DIR, "out")
MCP_SRV = "/root/autodl-tmp/p3_repo_1127/mcp/mcp_server.py"
MODEL_DIR = "/root/autodl-tmp/models/Qwen3-0.6B"
GLOBAL_SEED = 20261204
STAT_SEED = 20261205
N_QUESTIONS = 500
MAX_CALLS_PER_Q = 16          # D3 等token预算：每题每臂 ≤16 次模型调用
MAX_NEW_TOKENS = 64           # D3 每次 ≤64 新token
K_CANDIDATES = 3              # 每次展开候选数（贪心 top-3 首token）
DEPTH_CAP = 6                 # 深度上限（与调用上限双闸）
KERNEL_SIGMA = 1.0            # RBF σ（D1 钉定）
KERNEL_PRUNE_SIM = 0.98       # 核门控剪枝阈值（同题内近重复候选剪枝·钉定）
DELTA_A = 0.10                # D5 等效界（TOST 90% CI ±0.10）
DELTA_B = 0.10                # D6 非劣界
EARLYSTOP_THRESHOLDS = {0: 0.90, 4: 0.85, 8: 0.80}   # D7 深度分层置信阈值（band=depth//4）
BOOTSTRAP_B = 2000
ARMS = ["FA-BASE", "FA-A", "FA-B", "FA-C"]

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
# 题集（D2：GSM8K test 500·seed 洗牌·备径如实登记）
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
            t0 = time.time()
            req = urllib.request.Request(url, headers={"User-Agent": "fa1-window/1.0"})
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
    # 备径：synthetic 种子算术多步题族（D2 钉定依据列备径·负边界9 面如实注）
    rng = random.Random(GLOBAL_SEED)
    items = []
    names = ["桃", "书", "笔", "球", "盒"]
    for i in range(1310):
        n1, n2, n3 = rng.randint(3, 40), rng.randint(2, 20), rng.randint(2, 12)
        op = rng.choice([("+", n1 + n2), ("-", n1 - n2)])
        step1 = op[1]
        total = step1 * n3
        q = "%s有 %d 个%s，先%s %d 个，再把剩下的分成 %d 组，每组多少个？" % (
            names[i % 5], n1, names[(i + 1) % 5], "买入" if op[0] == "+" else "卖出", n2, n3)
        if total <= 0:
            continue
        items.append({"qid": len(items), "question": q, "answer": str(total)})
        if len(items) >= 1310:
            break
    return items, "synthetic_fallback_seed20261204"

# ----------------------------------------------------------------------------
# 归一化/等价判据（D8 钉定）
# ----------------------------------------------------------------------------
def normalized_hash(s: str) -> str:
    norm = re.sub(r"\s+", " ", s).strip().lower()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()

_FACT_RE = re.compile(r"(-?\d[\d,]*\.?\d*)\s*([+\-*/x×÷])\s*(-?\d[\d,]*\.?\d*)\s*=\s*(-?\d[\d,]*\.?\d*)")

def _fnum(s):
    try:
        return float(s.replace(",", ""))
    except ValueError:
        return None

def canonical_factset(text: str):
    """L2 验证器判据：状态文本内已确立算术事实集（规范排序全等）·确定性·本地。"""
    facts = []
    for m in _FACT_RE.finditer(text):
        a, op, b, c = _fnum(m.group(1)), m.group(2), _fnum(m.group(3)), _fnum(m.group(4))
        if None in (a, b, c):
            continue
        op = {"x": "*", "×": "*", "÷": "/"}.get(op, op)
        facts.append((round(a, 6), op, round(b, 6), round(c, 6)))
    return tuple(sorted(facts))

_ANS_HASH_RE = re.compile(r"####\s*(-?[\d,]+\.?\d*)")

def extract_answer(text: str):
    m = None
    for m in _ANS_HASH_RE.finditer(text):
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
# 凝子场本体层挂接（原样·0 新造机制）
# ----------------------------------------------------------------------------
def load_condensate(ledger_path):
    os.environ["CONDENSATE_LEDGER"] = ledger_path
    spec = importlib.util.spec_from_file_location("condensate_field_fa1", MCP_SRV)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["condensate_field_fa1"] = mod
    spec.loader.exec_module(mod)
    return mod

# ----------------------------------------------------------------------------
# 模型后端（D1：greedy·bf16·cuda:0）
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
        """一次前向取首 token 分布（forward_probe·不产新 token·账本单记）。"""
        torch = self.torch
        with torch.no_grad():
            out = self.model(input_ids=ids, use_cache=False)
        logits = out.logits[0, -1, :]
        topk = torch.topk(logits, k).indices.tolist()
        first_prob = float(torch.softmax(logits, dim=-1)[topk[0]].item())
        return topk, first_prob

    def continue_step(self, ids, forced_first=None):
        """贪心续写一步（≤MAX_NEW_TOKENS·行界·带 scores/hidden·嵌入内联免二次前向）。"""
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
        scores = out.scores  # tuple(len(gen), [1, vocab])
        probs = []
        for i, sc in enumerate(scores):
            p = torch.softmax(sc[0], dim=-1)
            probs.append(float(p[gen_ids[i]].item()))
        n_used = min(len(probs), len(tok.encode(text, add_special_tokens=False)) or len(probs))
        conf = sum(probs[:n_used]) / max(1, n_used)
        emb = None
        hs = getattr(out, "hidden_states", None)
        if hs:
            # transformers 5.x generate: hidden_states[step] = tuple(layers)·每步全序列
            # 取末层末位＝该步新 token 的末层隐态（生成段均值池化＋L2 归一化）
            try:
                vecs = [hs[t][-1][0, -1, :].float() for t in range(len(hs))]
            except (TypeError, IndexError):
                vecs = [hs[t][0, -1, :].float() for t in range(len(hs))]
            emb = torch.stack(vecs).mean(dim=0)
            emb = torch.nn.functional.normalize(emb, dim=0)
        return {"text": text, "gen_ids": gen_ids, "conf": conf, "n_tokens": int(gen_ids.shape[0]),
                "emb": emb, "full_text": tok.decode(gen_ids, skip_special_tokens=True)}

# ----------------------------------------------------------------------------
# 搜索状态与四臂组件（骨架接口实装）
# ----------------------------------------------------------------------------
class State:
    __slots__ = ("text", "depth", "conf", "seq", "emb", "terminal", "answer")
    def __init__(self, text, depth, conf, seq, emb=None):
        self.text = text; self.depth = depth; self.conf = conf
        self.seq = seq; self.emb = emb; self.terminal = False
        self.answer = extract_answer(text) if ("####" in text) else None

def kernel_sim(a, b, sigma):
    import torch
    d2 = float(torch.sum((a - b) ** 2).item())
    return math.exp(-d2 / (2 * sigma * sigma))

def band_threshold(depth):
    b = min(max(depth, 0), 8) // 4
    return EARLYSTOP_THRESHOLDS.get(0 if b == 0 else 4 if b == 1 else 8, 0.80)

def run_question(arm, q, backend, cf=None):
    """单题四臂配对执行（骨架 run_paired_question 实装）。返回逐题读数。"""
    rec = {"qid": q["qid"], "arm": arm, "correct": False, "wall_s": 0.0, "calls": 0,
           "forward_probes": 0, "prompt_tokens": 0, "completion_tokens": 0,
           "verifier_calls": 0, "transpo_l1_hits": 0, "transpo_l2_hits": 0,
           "false_merge_candidates": 0, "early_stop_triggers": 0, "kernel_gated": 0,
           "condensate_writes": 0, "condensate_reads": 0, "budget_exhausted": False,
           "answer": None, "expected": q["answer"], "depth_reached": 0, "build_seconds": 0.0}
    t0 = time.perf_counter()
    use_cond = (arm == "FA-BASE")
    use_transpo = arm in ("FA-B", "FA-C")
    use_early = arm == "FA-C"
    tok, model = backend.tok, backend.model
    base_prompt = ("You are a careful math solver. Solve the problem step by step. "
                   "Write each short step on its own line. End with the final numeric answer "
                   "on its own line in the exact format:\n#### <number>\n\nProblem: %s\n" % q["question"])
    l1_tab, l2_tab, outcome = {}, {}, {}
    expanded = []           # 已展开状态嵌入（核门控参照）
    all_states = []         # 备径抽取池（钉定规则：无 #### 时取最优状态全文最后数字）
    seq = 0
    root = State("", 0, 1.0, seq); seq += 1
    open_set = [(-1.0, root.seq, root)]
    best_answer, best_conf = None, -1.0
    import heapq
    while open_set and rec["calls"] < MAX_CALLS_PER_Q:
        neg, _, st = heapq.heappop(open_set)
        if st.terminal or (st.text and st.answer):
            continue
        # —— 转置表（B/C）——
        if use_transpo and st.text:
            h = normalized_hash(st.text)
            if h in l1_tab:
                rec["transpo_l1_hits"] += 1
                if outcome.get(h, {}).get("answer") and outcome[h]["conf"] > best_conf:
                    best_answer, best_conf = outcome[h]["answer"], outcome[h]["conf"]
                continue
            canon = canonical_factset(st.text)
            if canon and canon in l2_tab:
                rec["verifier_calls"] += 1      # L2 验证器判定调用·单列入账（C6⑤承位）
                rec["transpo_l2_hits"] += 1
                oh = l2_tab[canon]
                fa = outcome.get(oh, {}).get("answer")
                if fa and st.answer and not grade(fa, st.answer):
                    rec["false_merge_candidates"] += 1
                if outcome.get(oh, {}).get("answer") and outcome[oh]["conf"] > best_conf:
                    best_answer, best_conf = outcome[oh]["answer"], outcome[oh]["conf"]
                continue
        # —— 早停（C）——
        if use_early and st.depth >= 1:
            thr = band_threshold(st.depth)
            if st.conf >= thr and (st.answer or st.depth >= 3):
                rec["early_stop_triggers"] += 1
                st.terminal = True
                if st.answer and st.conf > best_conf:
                    best_answer, best_conf = st.answer, st.conf
                continue
        # —— 凝子层读（BASE·DR-4 渲染位回读）——
        mem_block = ""
        if use_cond and cf is not None and st.text:
            t_r = time.perf_counter()
            raw = cf.read_entries("q%d|" % q["qid"])
            # 渲染位规范化（DR-4『key: text』行语义·机面实证返回 tuple(list(dict))·递归规范化 0 丢真）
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
        # —— 候选生成（贪心 top-k 首token）——
        topk, _first_prob = backend.probe_first_tokens(ids, K_CANDIDATES)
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
        # —— 核门控（四臂全有·近重复候选剪枝）——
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
        # —— 状态入队/入表/凝子层写 ——
        for full, r, step_text, emb in kept:
            ns = State(full, st.depth + 1, r["conf"], seq, emb); seq += 1
            all_states.append(ns)
            rec["depth_reached"] = max(rec["depth_reached"], ns.depth)
            if emb is not None:
                expanded.append(emb)
            if ns.answer and r["conf"] > best_conf:
                best_answer, best_conf = ns.answer, r["conf"]
            if use_transpo and ns.text:
                h = normalized_hash(ns.text)
                if h not in l1_tab:
                    t_b = time.perf_counter()
                    l1_tab[h] = ns.seq
                    rec["build_seconds"] += time.perf_counter() - t_b
                    outcome[h] = {"answer": ns.answer, "conf": r["conf"]}
                    canon = canonical_factset(ns.text)
                    if canon and canon not in l2_tab:
                        l2_tab[canon] = h
            if use_cond and cf is not None:
                t_w = time.perf_counter()
                cf.write_entry("q%d|d%d|%d" % (q["qid"], ns.depth, ns.seq), step_text)
                rec["condensate_writes"] += 1
                rec["build_seconds"] += time.perf_counter() - t_w
            heapq.heappush(open_set, (-(st.conf * 0.5 + r["conf"] * 0.5), ns.seq, ns))
            if ns.answer:
                ns.terminal = True
    if rec["calls"] >= MAX_CALLS_PER_Q and open_set:
        rec["budget_exhausted"] = True
    if best_answer is None:
        # 钉定抽取规则：无 #### 时取最优已生成状态全文最后数字
        pool = max((s for s in all_states if s.text), key=lambda s: s.conf, default=None)
        if pool is not None:
            best_answer = extract_answer(pool.text)
    rec["answer"] = best_answer
    rec["correct"] = grade(best_answer, q["answer"])
    rec["wall_s"] = time.perf_counter() - t0
    return rec

# ----------------------------------------------------------------------------
# 统计工具（骨架 §5 实装·机械值 0 判读）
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

def paired_ratio_boot(base, arm, stat, b=BOOTSTRAP_B, seed=STAT_SEED):
    rng = random.Random(seed)
    n = len(base)
    vals = []
    for _ in range(b):
        idx = [rng.randrange(n) for _ in range(n)]
        bs = stat([base[i] for i in idx]); as_ = stat([arm[i] for i in idx])
        vals.append(bs / as_ if as_ else float("inf"))
    vals.sort()
    return [vals[int(0.025 * b)], vals[int(0.975 * b) - 1]]

def pctl(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1) + 0.5))]

# ----------------------------------------------------------------------------
# 主链（四臂串行·逐题配对·fail-loud）
# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", default=",".join(ARMS))
    ap.add_argument("--limit", type=int, default=0, help="smoke 预检题数（0＝正式 500·沿训练链 smoke 先例·隔离输出）")
    ap.add_argument("--tag", default="", help="smoke 输出后缀（隔离位·不混正式读数）")
    args = ap.parse_args()
    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    smoke = args.limit > 0
    tag = args.tag or ("smoke" if smoke else "")
    os.makedirs(OUT_DIR, exist_ok=True)
    t_start = time.time()
    log("%sCHAIN-START fa1 pid=%d arms=%s prereg=PR_FA1_20261204_075X_正式 skeleton=ff54cd808c66c2e7 "
        "pins=D1..D10钉定见正式件 seed=%d statseed=%d n=%d budget=%dcalls x %dtok 场地=机1-4090-0.6B%s" %
        ("SMOKE-" if smoke else "", os.getpid(), ",".join(arms), GLOBAL_SEED, STAT_SEED,
         args.limit if smoke else N_QUESTIONS, MAX_CALLS_PER_Q, MAX_NEW_TOKENS,
         " smoke_limit=%d" % args.limit if smoke else ""))
    # 题集
    items, src = _load_gsm8k()
    rng = random.Random(GLOBAL_SEED)
    rng.shuffle(items)
    qs = items[:args.limit] if smoke else items[:N_QUESTIONS]
    log("questions source=%s total=%d selected=%d" % (src, len(items), len(qs)))
    # 凝子场（四臂共用挂接·BASE 独用）
    cf = load_condensate(os.path.join(RUN_DIR, "condensate_ledger.jsonl"))
    log("condensate field hooked: mcp_server=%s ledger=fa1隔离位" % sha16(MCP_SRV))
    # 模型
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
                r = run_question(arm, q, backend, cf if arm == "FA-BASE" else None)
            except Exception as e:
                log("ALERT fail-loud arm=%s qid=%s %s: %s" % (arm, q["qid"], type(e).__name__, e))
                traceback.print_exc()
                log("CHAIN-ABORT fail-loud（PR §九：不解释性续跑）")
                sys.exit(9)
            recs.append(r)
            if (i + 1) % 50 == 0:
                acc = sum(x["correct"] for x in recs) / len(recs)
                log("PROGRESS %s %d/%d acc_so_far=%.3f calls_total=%d" %
                    (arm, i + 1, len(qs), acc, sum(x["calls"] for x in recs)))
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
             "verifier_calls": sum(x["verifier_calls"] for x in recs),
             "transpo_l1_hits": sum(x["transpo_l1_hits"] for x in recs),
             "transpo_l2_hits": sum(x["transpo_l2_hits"] for x in recs),
             "false_merge_candidates": sum(x["false_merge_candidates"] for x in recs),
             "early_stop_triggers": sum(x["early_stop_triggers"] for x in recs),
             "kernel_gated": sum(x["kernel_gated"] for x in recs),
             "condensate_writes": sum(x["condensate_writes"] for x in recs),
             "condensate_reads": sum(x["condensate_reads"] for x in recs),
             "budget_exhausted_questions": sum(1 for x in recs if x["budget_exhausted"]),
             "build_seconds_total": round(sum(x["build_seconds"] for x in recs), 3)}
        all_recs[arm] = recs
        summaries[arm] = s
        with open(os.path.join(OUT_DIR, "readings_%s%s.json" % (arm, "_" + tag if tag else "")), "w") as f:
            json.dump({"arm": arm, "source": src, "seed": GLOBAL_SEED, "readings": recs}, f,
                      ensure_ascii=False)
        log("ARM-DONE %s acc=%.4f median=%.3fs p95=%.3fs vram=%.0fMiB calls=%d budget_q=%d "
            "verifier=%d tpo_l1=%d tpo_l2=%d fm=%d es=%d gated=%d cond_w=%d cond_r=%d" %
            (arm, acc, s["wall_median_s"], s["wall_p95_s"], vram, s["calls"],
             s["budget_exhausted_questions"], s["verifier_calls"], s["transpo_l1_hits"],
             s["transpo_l2_hits"], s["false_merge_candidates"], s["early_stop_triggers"],
             s["kernel_gated"], s["condensate_writes"], s["condensate_reads"]))
    # —— 判点机械值（0 自判·判定权 PI）——
    jd = {"note": "机械统计值·三出口判定权 PI·0 自判（PR_FA1 正式件 §六）",
          "P1_FA-B_vs_BASE": {}, "P2_FA-A_vs_BASE": {}, "P3_FA-C_vs_FA-B": {}}
    def acc_vec(a):
        return [1.0 if x["correct"] else 0.0 for x in all_recs[a]]
    def wall_vec(a):
        return [x["wall_s"] for x in all_recs[a]]
    def paired(pred):
        return pred
    if all(a in all_recs for a in ARMS):
        b, bb, a_, c = wall_vec("FA-BASE"), wall_vec("FA-B"), wall_vec("FA-A"), wall_vec("FA-C")
        ab, bbv, abv = acc_vec("FA-BASE"), acc_vec("FA-B"), acc_vec("FA-A")
        cb, cv = acc_vec("FA-B"), acc_vec("FA-C")
        med_b, med_bb = statistics.median(b), statistics.median(bb)
        jd["P1_FA-B_vs_BASE"] = {
            "speedup_median": round(med_b / med_bb, 4) if med_bb else None,
            "speedup_median_ci95_boot": paired_ratio_boot(b, bb, statistics.median),
            "speedup_p95_base": round(pctl(b, 0.95), 4), "speedup_p95_B": round(pctl(bb, 0.95), 4),
            "speedup_p95_ratio": round(pctl(b, 0.95) / pctl(bb, 0.95), 4) if pctl(bb, 0.95) else None,
            "acc_base": summaries["FA-BASE"]["accuracy"], "acc_B": summaries["FA-B"]["accuracy"],
            "acc_diff_B_minus_base": round(sum(abv) / len(abv) - sum(ab) / len(ab), 4),
            "acc_diff_ci95_boot": [round(x, 4) for x in boot_ci(
                [abv[i] - ab[i] for i in range(len(ab))], statistics.mean)],
            "noninferior_margin_delta_B": DELTA_B,
            "false_merge_candidates": summaries["FA-B"]["false_merge_candidates"],
            "false_merge_rate": round(summaries["FA-B"]["false_merge_candidates"] /
                                      max(1, summaries["FA-B"]["transpo_l2_hits"]), 4),
            "b_ok_base_bad": sum(1 for i in range(len(ab)) if abv[i] and not ab[i]),
            "base_ok_b_bad": sum(1 for i in range(len(ab)) if ab[i] and not abv[i]),
            "mcnemar_p_two_sided": round(mcnemar_exact(
                sum(1 for i in range(len(ab)) if abv[i] and not ab[i]),
                sum(1 for i in range(len(ab)) if ab[i] and not abv[i])), 6),
        }
        da = [abv[i] - ab[i] for i in range(len(ab))]
        ci90 = boot_ci(da, statistics.mean, b=BOOTSTRAP_B)
        jd["P2_FA-A_vs_BASE"] = {
            "acc_base": summaries["FA-BASE"]["accuracy"], "acc_A": summaries["FA-A"]["accuracy"],
            "acc_diff_A_minus_base": round(sum(da) / len(da), 4),
            "paired_diff_ci90_boot": [round(x, 4) for x in ci90],
            "equiv_margin_delta_A": DELTA_A,
            "ci_within_margin_mechanical": bool(ci90[0] >= -DELTA_A and ci90[1] <= DELTA_A),
            "b_ok_a_bad": sum(1 for i in range(len(da)) if ab[i] and not abv[i]),
            "a_ok_b_bad": sum(1 for i in range(len(da)) if abv[i] and not ab[i]),
            "mcnemar_p_two_sided": round(mcnemar_exact(
                sum(1 for i in range(len(da)) if ab[i] and not abv[i]),
                sum(1 for i in range(len(da)) if abv[i] and not ab[i])), 6),
            "wall_median_ratio_BASE_over_A": round(statistics.median(b) / statistics.median(a_), 4),
            "condensate_writes": summaries["FA-BASE"]["condensate_writes"],
            "condensate_reads": summaries["FA-BASE"]["condensate_reads"],
        }
        jd["P3_FA-C_vs_FA-B"] = {
            "acc_B": summaries["FA-B"]["accuracy"], "acc_C": summaries["FA-C"]["accuracy"],
            "acc_diff_C_minus_B": round(sum(cv) / len(cv) - sum(cb) / len(cb), 4),
            "wall_median_B": statistics.median(bb), "wall_median_C": statistics.median(c),
            "wall_median_ratio_B_over_C": round(statistics.median(bb) / statistics.median(c), 4)
                if statistics.median(c) else None,
            "total_completion_tokens_B": summaries["FA-B"]["completion_tokens"],
            "total_completion_tokens_C": summaries["FA-C"]["completion_tokens"],
            "early_stop_triggers": summaries["FA-C"]["early_stop_triggers"],
            "early_stop_rate": round(summaries["FA-C"]["early_stop_triggers"] / len(cv), 4),
            "noninferior_margin_delta_B": DELTA_B,
            "mcnemar_p_two_sided_B_vs_C": round(mcnemar_exact(
                sum(1 for i in range(len(cv)) if cv[i] and not cb[i]),
                sum(1 for i in range(len(cv)) if cb[i] and not cv[i])), 6),
        }
    if not smoke:
        with open(os.path.join(OUT_DIR, "judgment_inputs.json"), "w") as f:
            json.dump(jd, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT_DIR, "summary_arms%s.json" % ("_" + tag if tag else "")), "w") as f:
        json.dump({"summaries": summaries, "judgment_inputs": jd,
                   "source": src, "elapsed_s": round(time.time() - t_start, 1)}, f,
                  ensure_ascii=False, indent=1)
    log("CHAIN-DONE fa1 elapsed=%.0fs out=%s" % (time.time() - t_start, OUT_DIR))

if __name__ == "__main__":
    main()
