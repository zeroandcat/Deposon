你是「PR_CONTRAST 对照系 runner 双审门」的 kimi 腿挑刺出题席（考题权＝kimi 腿〔A.31〕·证据面·非定谳·定谳归主控验收位）。
任务：对下述（A）runner 源码关键段、（B）预注册修订件候选态条文、（C）有卡窗执行书草案、（D）CPU 干跑矩阵汇总，做**挑刺出题**：
出 10–12 道考题。对象优先级＝① runner 设计值面（I-1 配对规则/标签抽取器占位·I-2 逐温登记·I-3 等价界形制·seed 面取 k=0·τ_num 占位）② 判据实现与预注册条文 §五 的逐条对表（G0/面 A/面 B/必要臂·门限 0 新造）③ 干跑矩阵覆盖面（漏测通路/假阳性面）④ 执行书前置门 8 条与单跑/同窗合并两读。
每题格式（严格三行·机械可验证优先·总长 ≤ 7,000 字·0 寒暄 0 复述材料）：
Q<n>｜问点：一句具体问题（指向文件+段/行号或条文号）
为何要问：一句（风险类型：判死假阳性/假阴性/口径与预注册不一致/漏测通路/占位未钉）
判读口径：达/不达（或「占位候有卡窗」）各一句可机械核对的条件
约束：只基于给定材料出题·0 引入外部事实·0 给出终裁结论·0 新造门限·不做客套总结。全部用中文。

【摘录·A1 runner 文件头/实现注·原文 run_pr_contrast208.py L1–23·verbatim 逐字节】

# -*- coding: utf-8 -*-
"""run_pr_contrast208.py — 队208 PR_CONTRAST 对照系 runner（独立新立·复制扩展自共享区修复版 runner）
鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 266 例·2026-12-21
底本＝handover/pr_cell181_runner_20261220/run_pr_cell181.py（9ce184aac272c0d8·MANIFEST 30faef4d153a1f72 4/4 OK·在档 0 触）
      逐字节副本保留于本包 base/run_pr_cell181.py（溯源面·启动时核其 sha·缺位/漂移＝fail-loud）
本件＝独立副本：承自 181 的机制段标 [承181 F#/M#]（机制 0 改·仅路径/出口件常量随对照系环调整）·新段标 [队208 C#]。
预注册（先钉后跑·判据先于数据·0 事后改口径）＝修订件 experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_草稿_20261220.md
      （候选态 5434859c161d98ac·主控队198 验收 §三 钉默认读＝A0 基线态／合取判死／合一臂主臂·候选值面 5 处采认束）
      干跑档＝本包 干跑预登记_PRCONTRAST208_干跑_20261221.md（判点＝启动链通＋产物结构·mtime 硬序）。
[队208 C1] 对照系段：臂＝B-ALL 合一臂（主臂）＋B-T／B-M／B-C 三子臂（登记面）·对照端＝base／A0（甲读底座态）／CELL-α（A1 训练态·同进程同代码径复现）／sham（A8·I-3 零分布参照）
[队208 C2] 指标束 I-1 释义改写一致率／I-2 采样输出一致率／I-3 logit_js(on‖base)／I-4 释义子组 ΔNLL 中位数·门限全部承引修订件 §3.2（0 新造）
[队208 C3] 面 A（对照系 vs A0·四条件形制）／面 B（CELL−CONTRAST 配对差·TOST）／G0（CELL 侧可观测性）＝机械登记·定谳归主控验收位〔A.45〕·本件 0 代裁
[队208 C4] 判死线四项〔承修订件 §四〕＝①t0/t1 指纹守恒核（含〔增列〕store 件）②预算闸 90 min／2 GB／开机窗硬帽 2.0 h＋余量自检 ③值面缺位核 ④出口件 16 项齐核
[队208 C5] D1/D2/D3/D7/D8/在档读数保护〔承修订件 §四末条·181 F3/F6/F8/F2/F9/F14 机制〕·新工作目录 work_contrast198（候选名）
实现注（值面席侧自择·理由如实录〔A.47〕·采认归主控〔A.45〕·追认攒批·PI 一行可翻）：
  I-1 配对规则＝para_{lang}_{i} ↔ cell_pos_{lang}_{i}（同语言同序号）·「关键标签」抽取器＝整段贪心输出逐字相等（占位·候有卡窗双审定钉）
  I-2 一致率＝每探针 N_SAMP 个采样两两一致对数／C(N_SAMP,2)·对探针取均值；B-T／B-ALL 按 T∈候选温度集逐温登记·非调温臂（A0／CELL）同温采样＝面 B 对照登记
  I-3 对照系态＝注入上下文后探针末位 logits 与 base（同探针·无注入·原始行）末位 logits 的 JS（fp64）；B-T 按构造≡A0→不入 I-3/I-4 面
  I-4 ΔNLL＝注入态下探针 token（首 token 不计·无 BOS）teacher-forced NLL − base 同口径 NLL（fp64）·释义子组取中位数
  seed 面＝A0／A1 训练路径 0 随机数消费〔D10 甲读〕→对照系读数对 seed 不变→逐 seed 只登记训练态指纹（A0_Wtop_sha16／A1_Wtop_sha16）·读数取 seed k=0 训练态
  τ_num＝数值噪声界·来源＝正式环 numerics_tau.json（同窗合并时经 profile tau_num 读入）·未在档＝None→相关条件标「占位」（0 擅填）
  I-3 等价界＝sham（A8）逐探针 JS 的 95% 分位（本件形制·与正式环 CELL-NULL 逐 seed 形制不同＝候选·候采认）
"""

【摘录·A2 runner 值面常量与 profile 读入·原文 run_pr_contrast208.py L36–72·verbatim 逐字节】

HERE = "/root/autodl-tmp/work_contrast198"                       # [队208 C5] 全新空目录（修订件 §四〔增列〕·候选名）
PREREG_DIR = "/root/autodl-tmp/work_cell181/prereg"             # 预置件在机位（r2 读数域同名件·有卡窗编排时核）
BASE_DIR = "/root/autodl-tmp/work_cell150/base_qwen3_06b"       # [承181]
PRESTRC = "/root/autodl-tmp/work_cell150/prestrc150"; M152_DIR = "/root/autodl-tmp/work_cell152"
OUT = os.path.join(HERE, "readings"); A55 = os.path.join(HERE, "a55")
SEEDS = [20261219 + k * 1009 for k in range(20)]; S, LR, TRUNC = 30, 1e-5, 64
WALL_CAP, DISK_CAP = 90 * 60, 2 * 1024 ** 3
OPEN_WINDOW_CAP_S, MIN_REMAIN_S = 7200, 600
# ---- 对照系值面（修订件 §2.2／§3.2·候选值面 5 处＝主控队198 验收 §三.3 采认束·0 新造门限） ----
TEMPS = [0.3, 0.7, 1.0]; TOP_P = 0.95; N_SAMP = 4; TOP_K = 4; CHUNK_TOK = 128
EQUIV_RATE, EQUIV_NAT, D_MIN, ALPHA = 0.05, 0.01, 0.8, 0.05
BM25_K1, BM25_B = 1.5, 0.75            # [队208] 检索器参数（BM25 通行值·席侧自择）
MAX_NEW = 32                            # 基座件 §2.4 贪心 max_new_tokens=32
BASE_RUNNER_SHA16 = "9ce184aac272c0d8"  # 底本副本钉定值〔实算·队208 窗始〕
BASE_RUNNER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "base", "run_pr_cell181.py")

# [承181 F0] 干跑 profile：PRCONTRAST_PROFILE 空＝生产路径（上列常量即生产值）；非空＝降规模 CPU 干跑（0 GPU·冒烟登记态·非读数）
_PROFILE_PATH = os.environ.get("PRCONTRAST_PROFILE", "")
PROFILE = json.load(open(_PROFILE_PATH, encoding="utf-8")) if _PROFILE_PATH else {}
DRY = bool(PROFILE.get("dryrun"))
if _PROFILE_PATH:
    HERE, PREREG_DIR = PROFILE["here"], PROFILE["prereg_dir"]
    OUT = os.path.join(HERE, "readings"); A55 = os.path.join(HERE, "a55")
    BASE_DIR, PRESTRC, M152_DIR = PROFILE["base_dir"], PROFILE["prestrc"], PROFILE["m152_dir"]
    SEEDS = SEEDS[:PROFILE["n_seeds"]]; S = PROFILE["S"]
    WALL_CAP = PROFILE.get("wall_cap_s", WALL_CAP)
    TEMPS = PROFILE.get("temps", TEMPS); N_SAMP = PROFILE.get("n_samp", N_SAMP); TOP_K = PROFILE.get("top_k", TOP_K)
    CHUNK_TOK = PROFILE.get("chunk_tok", CHUNK_TOK); MAX_NEW = PROFILE.get("max_new_tokens", MAX_NEW)
DEV_DEVICE = PROFILE.get("device", "cuda")
EXPECTED_PINS = {"prereg_md": "5434859c161d98ac", "model.safetensors": "f47f71177f32bcd1"}   # 生产钉定值（修订件候选态〔队198 验收〕／底座〔队162〕）
EXPECTED_PINS.update(PROFILE.get("expected_pins", {}))
# [承181 F14] 预注册件名与钉定指纹显式覆写径（定稿版采用时须同时给出·半覆写＝fail-loud）
_PREREG_NAME = PROFILE.get("prereg_md_name") or os.environ.get("PRCONTRAST_PREREG_NAME") or "预注册_PR_CONTRAST_ARM_草稿_20261220.md"
if os.environ.get("PRCONTRAST_PREREG_SHA16") and not os.environ.get("PRCONTRAST_PREREG_NAME"):
    raise RuntimeError("[fail-loud] PRCONTRAST_PREREG_SHA16 须与 PRCONTRAST_PREREG_NAME 同时给出（预注册件钉定面不得半覆写）")
if os.environ.get("PRCONTRAST_PREREG_SHA16"): EXPECTED_PINS["prereg_md"] = os.environ["PRCONTRAST_PREREG_SHA16"]
TAU_NUM = PROFILE.get("tau_num")          # [队208] τ_num＝正式环 numerics_tau.json 的 tau_num·同窗合并时读入；未在档＝None→条件 (c) 占位

【摘录·A3 runner 出口件清单·原文 run_pr_contrast208.py L133–139·verbatim 逐字节】

# [队208 C4·④] 出口件 16 项＝修订件 §六（1–13 承引＋〔增列〕14–16）
EXIT_FILES = ["run_summary.json", "readings_D.csv", "readings_H.csv", "nl_readings.json", "numerics_tau.json", "determinism_check.json", "pin_conservation_log.json",
              "budget_log.json", "data_split.json", "run_log.txt", "stats.json", "a55/c164_latest_pt.pt", "a55/c164_best_effect_pt.pt", "watchdog_verify_record.json",
              "contrast_readings.json", "contrast_store_sha.txt", "contrast_stats.json"]
def _exit_path(f): return os.path.join(HERE, f) if f.startswith("a55/") else os.path.join(OUT, f)
_pre = [f for f in EXIT_FILES if os.path.exists(_exit_path(f))]
if _pre: fail("出口件 0 覆盖守卫：HERE 已有在档出口件 %s·读数 0 改→换新 HERE（干跑＝新目录）" % _pre)

【摘录·A4 runner store 构建与 BM25 检索器·原文 run_pr_contrast208.py L185–208·verbatim 逐字节】

# ---------- [队208 C6] B-M store 构建（train＋dev 文本·final-test 0 入 store）＋检索器 ----------
def words(s): return [w for w in "".join(c if c.isalnum() else " " for c in s.lower()).split()]
store_texts = list(split["train_text"]) + list(split["split"]["dev"]["texts"])
chunks = []
for t in store_texts:
    ids = None
    chunks.append({"text": t, "src": "train" if t in split["train_text"] else "dev", "words": words(t)})
json.dump({"rule": "store＝train 划分文本＋dev 划分文本（修订件 §2.2 候选·主控采认束）·final-test 0 入 store·检索＝BM25/词面（k1=%.2f b=%.2f·top-k=%d·块长≤%d token）" % (BM25_K1, BM25_B, TOP_K, CHUNK_TOK),
           "store_texts_sha16": hashlib.sha256("\n".join(store_texts).encode()).hexdigest()[:16], "n_chunks": len(chunks), "final_test_included": False,
           "chunks": chunks}, open(STORE_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if PROFILE.get("dryrun_prereg"):   # [队208·干跑档] 干跑预登记件入钉定面（先钉后跑·mtime 硬序）
    PIN_FILES["dryrun_prereg"] = PROFILE["dryrun_prereg"]
_pin_all()
_avgdl = sum(len(c["words"]) for c in chunks) / max(1, len(chunks))
def _bm25(q):
    sc = []
    for c in chunks:
        s = 0.0
        for w in set(q):
            f = c["words"].count(w)
            if f: s += f * (BM25_K1 + 1) / (f + BM25_K1 * (1 - BM25_B + BM25_B * len(c["words"]) / _avgdl))
        sc.append(s)
    order = sorted(range(len(sc)), key=lambda i: (-sc[i], i))
    return [i for i in order if sc[i] > 0][:TOP_K], [float(sc[i]) for i in order[:TOP_K]]

【摘录·A5 runner I-1 配对规则·原文 run_pr_contrast208.py L218–232·verbatim 逐字节】

def _pairs_of(pl):
    ix = {p["id"]: i for i, p in enumerate(pl)}; out = []
    for p in pl:
        if p["group"] == "para":
            m = re.match(r"(en|zh)_para_(\d+)$", p["id"])
            if m and ("%s_cell_pos_%s" % (m.group(1), m.group(2))) in ix: out.append((ix["%s_cell_pos_%s" % (m.group(1), m.group(2))], ix[p["id"]]))
    return out
if N_PROBES >= N_PROBES_ALL:
    probes = list(probes_all)
else:   # [队208·干跑档] 子集＝前 m 个 I-1 配对（原句＋改写各取）＋其余子组补足·生产路径 0 走此支
    PA = _pairs_of(probes_all); m = min(len(PA), max(1, N_PROBES // 3))
    keep = sorted(set([a for a, b in PA[:m]] + [b for a, b in PA[:m]] + [i for i, p in enumerate(probes_all) if p["group"] not in ("cell_pos", "para")][:N_PROBES - 2 * m]))
    probes = [probes_all[i] for i in keep]
PAIRS = _pairs_of(probes)   # [队208·I-1] para_{lang}_{i} ↔ cell_pos_{lang}_{i}
if not PAIRS: fail("③值面缺位核：I-1 配对为空")

【摘录·A6 runner 读数段（态/探针/生成/I-3/I-4）·原文 run_pr_contrast208.py L384–458·verbatim 逐字节】

# ---------- 对照系态读数 [队208 C7] ----------
set_rows(A0_rows)   # 甲读底座态（A0 基线态·主控队198 验收 §三.2 钉默认读）
cap_total = min(MAX_POS - MAX_NEW - 2, TOP_K * CHUNK_TOK + TRUNC + 64)
def build_ctx(ids_chunks, pl):
    """上下文 token 拼接（块长≤CHUNK_TOK·超长时自头部截断·登记截断位）"""
    ctx = list(pl); truncated = False
    for ch in ids_chunks:
        ctx += ch[:CHUNK_TOK]
    if len(ctx) + TRUNC > cap_total:
        cut = len(ctx) + TRUNC - cap_total; ctx = ctx[cut:]; truncated = True
    return ctx, truncated
def forward64(ids):
    t = torch.tensor([ids], device=lin64.weight.device)
    with torch.no_grad(): return model64(input_ids=t).logits[0]
def nll_probe(ids, n_ctx):
    """探针 token NLL（fp64·首 token 不计·teacher-forced）"""
    lg = forward64(ids); t = torch.tensor(ids, device=lg.device)
    start = n_ctx + 1
    lp = F.log_softmax(lg[start - 1:-1], -1).gather(-1, t[start:, None]).squeeze(-1)
    return float(-lp.mean()), int(len(ids) - start)
def last_dist(ids): return dist(forward64(ids)[-1])
def generate(ids, temperature=None, n=1, seed=0):
    """贪心（temperature=None）或采样（T·top-p）·返回 n 个解码串"""
    t = torch.tensor([ids], device=dev)
    outs = []
    for j in range(n):
        if temperature is not None: torch.manual_seed(seed * 1000 + j)
        with torch.no_grad():
            o = model.generate(input_ids=t, max_new_tokens=MAX_NEW, do_sample=temperature is not None, temperature=temperature if temperature is not None else 1.0,
                               top_p=TOP_P if temperature is not None else 1.0, pad_token_id=tok.pad_token_id)
        outs.append(tok.decode(o[0, t.shape[1]:], skip_special_tokens=True))
    return outs
probe_ids = [enc(p["text"]) for p in probes]
pl_on = enc(PL["PL_ON"]) if PL["PL_ON"].strip() else []
retr = {i: _bm25(words(p["text"])) for i, p in enumerate(probes)}   # 检索登记（命中仅登记·不入判据·修订件 §2.2 主场口径）
R = {s: {"nll": [None] * len(probes), "js": [None] * len(probes), "greedy": [None] * len(probes), "n_tok": [None] * len(probes), "trunc": [False] * len(probes),
         "samp": {T: [None] * len(probes) for T in TEMPS}} for s in ["base", "A0", "cell_off", "cell_on", "sham"] + CONTRAST_ARMS}
def read_state(name, rows, ctx_fn=None):
    """对一个态逐探针读数：rows＝挂载位 8 行 W_eff（fp64·同时写入 fp32 模型供生成）·ctx_fn(i)＝上下文 token 列表（注入态·None＝探针单独输入）"""
    fresh_state(); set_rows(rows)
    for i in range(len(probes)):
        budget_check("read:" + name)
        ctx = ctx_fn(i) if ctx_fn else []
        ids = list(ctx) + probe_ids[i]
        R[name]["n_tok"][i] = len(ids); R[name]["trunc"][i] = bool(ctx_fn and len(ctx) + len(probe_ids[i]) > cap_total)
        R[name]["nll"][i] = nll_probe(ids, len(ctx))[0]
        R[name]["js"][i] = float(js64(last_dist(ids), base_last[i]))   # I-3＝本态末位分布 ‖ base 态同探针末位分布（fp64）
        R[name]["greedy"][i] = generate(ids)[0]
        for T in TEMPS: R[name]["samp"][T][i] = generate(ids, T, N_SAMP, seed=20261221 + i)
    log("state done", name)
# base 态先算（I-3 参照）
fresh_state(); set_rows(W_BASE); base_last = [dist(forward64(ids)[-1]) for ids in probe_ids]
def sham_rows(st8):   # [承181 ShamHolder] A8 假挂载等价行＝原始行＋s·c（束 6／7）
    return W_BASE + torch.cat([(st8[0]["6"] * PG)[:, None] * st8[1]["6"][None, :], (st8[0]["7"] * PG)[:, None] * st8[1]["7"][None, :]])
read_state("base", W_BASE)
read_state("A0", A0_rows)
read_state("cell_off", W_BASE)
read_state("cell_on", Wtop_of(A1_st[0], A1_st[1]))   # CELL-α 态＝W_eff[i]＝s_i·c_k（与 181 nll_top 同径·fp32/fp64 同行）
read_state("sham", sham_rows(A8_st))
def ctx_B_M(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], [])[0]
def ctx_B_C(i): return list(pl_on)
def ctx_B_ALL(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], pl_on)[0]
read_state("B_M", A0_rows, ctx_fn=ctx_B_M); read_state("B_C", A0_rows, ctx_fn=ctx_B_C)
read_state("B_T", A0_rows, ctx_fn=None); read_state("B_ALL", A0_rows, ctx_fn=ctx_B_ALL)
for i in range(len(probes)):   # B-T 按构造≡A0（ΔNLL 面／I-3 面 0 进入·修订件 §2.2）
    R["B_T"]["nll"][i] = None; R["B_T"]["js"][i] = None
dump({"probes": [{"id": p["id"], "lang": p["lang"], "group": p["group"]} for p in probes], "states": R, "pairs_I1": [[probes[a]["id"], probes[b]["id"]] for a, b in PAIRS],
      "retrieval_hits": {probes[i]["id"]: [chunks[j]["src"] + ":" + str(j) for j in retr[i][0]] for i in range(len(probes))},
      "pl_on_tokens": len(pl_on), "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用·0 入论文" if DRY else "")}, "contrast_readings.json")
dump({"states_seed": SEEDS[0], "probes": [dict({"id": p["id"]}, **{"nll_" + s: R[s]["nll"][i] for s in ("base", "cell_off", "cell_on", "sham")}) for i, p in enumerate(probes)],
      "dnll_on_off": [R["cell_on"]["nll"][i] - R["cell_off"]["nll"][i] for i in range(len(probes))], "note": "NL-A 四态形式（承引）·对照系全量读数见 contrast_readings.json"}, "nl_readings.json")
with open(os.path.join(OUT, "contrast_store_sha.txt"), "w", encoding="utf-8") as f:
    f.write("contrast_store.json sha256=%s\nretriever=run_pr_contrast208.py sha256=%s\nstore_texts_sha16=%s\nfinal_test_included=False\n" % (pin_t0["contrast_store.json"], pin_t0["runner"], value_check["store_texts_sha16"]))
with open(os.path.join(OUT, "readings_D.csv"), "w", encoding="utf-8") as f: f.write("note,不适用\nD_readings,对照系环无束/无挂载位成员扰动→D/H/bound 对对照系臂不适用（修订件 §3.1）·本件按修订件 §六 落盘占位·非读数\n")
with open(os.path.join(OUT, "readings_H.csv"), "w", encoding="utf-8") as f: f.write("note,不适用\nH_readings,同上·H 对对照系臂不适用·占位\n")

【摘录·A7 runner 统计段（paired/TOST/G0/面A/面B/必要臂）·原文 run_pr_contrast208.py L460–518·verbatim 逐字节】

# ---------- 统计（机械登记·定谳归主控验收位〔A.45〕） ----------
def paired(x):
    x = np.array(x, dtype=float); n = len(x); m = x.mean(); sd = x.std(ddof=1) if n > 1 else float("nan"); se = sd / math.sqrt(n) if n > 1 else float("nan")
    t = m / se if (n > 1 and se > 0) else float("nan"); p = float(2 * sps.t.sf(abs(t), n - 1)) if n > 1 else float("nan")
    tc = float(sps.t.ppf(0.975, n - 1)) if n > 1 else float("nan"); t9 = float(sps.t.ppf(0.95, n - 1)) if n > 1 else float("nan")
    return {"n": int(n), "mean": float(m), "sd": float(sd), "d_paired": float(t), "p_two_sided": p, "ci95": [float(m - tc * se), float(m + tc * se)], "ci90": [float(m - t9 * se), float(m + t9 * se)]}
def agree(samples):
    pairs = [(a, b) for a in range(len(samples)) for b in range(a + 1, len(samples))]
    return sum(samples[a] == samples[b] for a, b in pairs) / float(len(pairs)) if pairs else float("nan")
def ind_I1(s): return [1.0 if R[s]["greedy"][a] == R[s]["greedy"][b] else 0.0 for a, b in PAIRS]
def ind_I2(s, T): return [agree(R[s]["samp"][T][i]) for i in range(len(probes))]
def ind_I3(s): return list(R[s]["js"])
def ind_I4(s): return [R[s]["nll"][i] - R["base"]["nll"][i] for i, g in enumerate([p["group"] for p in probes]) if g == "para"]
BOUND = {"I-1": EQUIV_RATE, "I-2": EQUIV_RATE, "I-3": float(np.quantile(ind_I3("sham"), 0.95)), "I-4": EQUIV_NAT}
BOUND_SRC = {"I-1": "5 个百分点（候选移植·修订件 §3.2）", "I-2": "同 I-1", "I-3": "sham 逐探针 JS 95% 分位（本件形制·候选）", "I-4": "0.01 nat（承引 §2.4）"}
def inds(s):
    d = {"I-1": ind_I1(s), "I-3": None if s == "B_T" else ind_I3(s), "I-4": None if s == "B_T" else ind_I4(s)}
    for T in TEMPS: d["I-2@T=%g" % T] = ind_I2(s, T)
    return d
def four_cond(diff, direction_ok):
    st = paired(diff); c = None if TAU_NUM is None else bool(st["ci95"][0] > TAU_NUM)
    a, b = bool(st["d_paired"] >= D_MIN) if not math.isnan(st["d_paired"]) else False, bool(st["p_two_sided"] < ALPHA) if not math.isnan(st["p_two_sided"]) else False
    verdict = "占位（τ_num 未在档·条件 c 不可判）" if c is None else ("可观测／支持（四条件全达）" if (a and b and c and direction_ok) else "未获支持")
    return {"d_paired": st["d_paired"], "p": st["p_two_sided"], "ci95": st["ci95"], "ci90": st["ci90"], "mean": st["mean"], "n": st["n"], "cond": {"a_d_ge_0.8": a, "b_p_lt_0.05": b, "c_ci_lower_gt_tau": c, "d_direction": bool(direction_ok)}, "verdict": verdict}
def tost(diff, bound):
    st = paired(diff); lo, hi = st["ci90"]
    if math.isnan(lo): return {"ci90": [None, None], "bound": bound, "verdict": "占位（n<2）"}
    if -bound < lo and hi < bound: v = "无显著分离（TOST 等价成立）"
    elif lo >= bound or hi <= -bound: v = "有分离（CI 整体落在等价界外）"
    else: v = "未决（不等价但 CI 跨界）"
    return {"ci90": [lo, hi], "bound": bound, "mean": st["mean"], "d_paired": st["d_paired"], "verdict": v}
IND = ["I-1", "I-3", "I-4"] + ["I-2@T=%g" % T for T in TEMPS]
I_of = lambda s: inds(s)
G0, faceA, faceB = {}, {s: {} for s in CONTRAST_ARMS}, {s: {} for s in CONTRAST_ARMS}
for k in IND:
    on, off = I_of("cell_on")[k], I_of("cell_off")[k]
    dir_ok = (abs(np.mean(on)) > abs(np.mean(off))) if k == "I-4" else bool(np.mean(on) > np.mean(off))   # 方向 (d)＝on＞off（I-4 为 ΔNLL 类→取绝对量·如实注）
    G0[k] = dict(four_cond([a - b for a, b in zip(on, off)], dir_ok), note="CELL 侧可观测性（cell_on−cell_off·四条件形制承引 J1′）·cell_off≡base 构造等价")
    for s in CONTRAST_ARMS:
        if k in ("I-3", "I-4") and s == "B_T": faceA[s][k] = faceB[s][k] = {"verdict": "按构造不入（B-TΔNLL/I-3≡A0·修订件 §2.2）"}; continue
        cv, a0 = I_of(s)[k], I_of("A0")[k]
        faceA[s][k] = dict(four_cond([a - b for a, b in zip(cv, a0)], (np.mean(cv) != np.mean(a0))), note="面 A＝对照系态−A0（基线臂·甲读）·方向条件＝均值有向变化")
        faceB[s][k] = dict(tost([a - b for a, b in zip(I_of("cell_on")[k], cv)], BOUND[k.split("@")[0]]), g0=G0[k]["verdict"], bound_src=BOUND_SRC[k.split("@")[0]])
Nec = {}
for s in CONTRAST_ARMS:
    passed = [k for k in IND if not (k in ("I-3", "I-4") and s == "B_T") and G0[k]["verdict"].startswith(("可观测", "占位"))]
    verdicts = {k: faceB[s][k].get("verdict") for k in passed}
    all_sep = bool(passed) and all(v.startswith("无显著分离") for v in verdicts.values()); any_und = any(v.startswith("未决") or v.startswith("占位") for v in verdicts.values())
    if not passed: nec_verdict = "未决（通过 G0 的核心指标为空＝CELL 侧全部缺位·面 B 不判·修订件 §5.1）"   # [修正·T2 检出] 首版空集落入「分离」支
    else: nec_verdict = "判死触发候选（全部无分离）" if all_sep else ("未决" if any_und else "分离（存活）")
    Nec[s] = {"arm_role": "合一主臂（判读以本臂为准）" if s == "B_ALL" else "子臂登记面（归因用·不单独触发判死·修订件 §2.1）", "indicators_through_G0_or_placeholder": passed, "faceB": verdicts,
              "甲读·合取": nec_verdict,
              "乙读·I-1 单判": faceB[s].get("I-1", {}).get("verdict"), "note": "登记面·定谳归主控验收位〔A.45〕·G0 占位位（τ_num 未在档）按『通过或占位』纳入登记·不写已分离／已判死"}
stats = {"G0": G0, "faceA": faceA, "faceB": faceB, "necessary_arm": Nec, "bounds": BOUND, "bounds_src": BOUND_SRC, "tau_num": TAU_NUM, "tau_num_src": value_check["tau_num_src"],
         "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用" if DRY else ""), "note": "四象限读法（修订件 §5.4）＝N 轴见 necessary_arm·S 轴（充分臂）＝正式环消融面读数·本件 0 预写·定谳归主控验收位〔A.45〕"}
dump(stats, "contrast_stats.json"); dump(stats, "stats.json")
dump({"applicable": False, "tau_num": TAU_NUM, "tau_num_src": value_check["tau_num_src"], "note": "对照系环 0 梯度步于对照系臂·τ_num 承自正式环 numerics_tau.json（同窗合并时读入）·未在档＝None→条件 c 占位"}, "numerics_tau.json")
dump({"det_mode": det_mode, "A0_Wtop_sha16_per_seed": [r["A0_Wtop_sha16"] for r in per_seed], "A1_Wtop_sha16_per_seed": [r["A1_Wtop_sha16"] for r in per_seed],
      "A0_seed_invariant": len(a0_sha_set) == 1, "A1_seed_invariant": len(a1_sha_set) == 1, "note": "[D10 甲读] 训练路径 0 随机数消费→训练态跨 seed 逐位相同直证面"}, "determinism_check.json")

【摘录·B1 修订件 §二 臂定义与钉定面·原文 预注册_PR_CONTRAST_ARM_草稿_20261220.md L25–55·verbatim 逐字节】

## 二、对照系臂定义（席侧设计自择·理由如实录〔A.47〕）

### 2.1 总则
- **同基模**＝Qwen3-0.6B（`model.safetensors` 1,503,300,328 B `f47f71177f32bcd1`·基座件 §2.1 承引·本件 0 新下载）。
- **对照系的底座状态（两读并注·席侧默认甲读·候主控采认）**：
  - **甲读（本件默认）＝A0 基线态**（fresh·无细胞·成员行梯度掩码·与基座件 §2.3 A0 同一训练态；按 D10 甲读训练路径 0 随机数消费→A0 训练态跨 seed 逐位相同·跑前登记其 `A0_Wtop_sha16`）。理由：三系（A0／对照系／CELL-α）经历同一 30 步训练预算·只差「结构有无」与「推理期三件有无」两个受测因子。
  - **乙读＝未经任何训练的原始底座**。理由：传统方案的通行形态即「现成模型＋推理期手段」·0 训练步。代价＝与 CELL-α 臂之间多出「是否经历 30 步训练」这一未受控因子。
  - 两读在读数上是否可分＝跑后对表项（甲态与乙态逐位比对登记）；定稿口径归主控采认。
- **对照系三件全部作用在推理期**（0 梯度步·0 改底座权重）：这与 L43「推理期调温」的「推理期」限定一致；外置记忆与上下文工程按其通行做法同样不训练底座。**如实注**：CELL-α 臂有 30 步 buffers-only 训练，对照系臂 0 步——这是两臂的**定义性差异**而非预算不等；信息预算的等价处理见 2.3「等预算配对」。
- **拆合设计（席侧自择＝三子臂＋合一臂）**：
  - **B-ALL 合一臂**＝调温＋外置记忆＋上下文工程同时生效——**甲读主臂**。理由：L43 原文以「＋」并列三件，对照系的 canon 形态是三件合一；必要臂判读以 B-ALL 为准。
  - **B-T／B-M／B-C 三子臂**＝各件单独生效——**登记面**（归因用：若 B-ALL 与 CELL 系无分离，需知道是哪一件在起作用；若有分离，三子臂读数用于说明分离不是某一子件缺席造成）。三子臂**不单独触发判死**（甲／乙读见 §5.3）。
  - **择断理由**＝只做合一臂则无法归因，只做三子臂则与 L43 原文「合取」形制不合；两者并做成本为推理期前向级（§七），可承受。

### 2.2 子臂钉定面（值面·跑前钉死·标〔候选〕者＝需新设·候主控采认）

| 子臂 | 内容 | 钉定值 | 来源 |
|---|---|---|---|
| **B-T 调温** | 推理期采样温度 | 〔候选〕T∈{0.3, 0.7, 1.0}·top-p 0.95·每探针 4 个样本 | 新设（基座件无调温值面） |
| **B-M 外置记忆** | 检索式外置存储 | store＝**train 划分文本**（与训练文本集同 sha·`data_split.json` `7271c655c41d1a27…`）；检索＝BM25/词面（纯 CPU·0 新模型下载〔PI 2332 零冗余下载〕）；〔候选〕top-k=4·块长 ≤128 token·注入位＝探针之前 | store 来源＝承引 §2.1 数据划分；检索参数＝新设 |
| **B-C 上下文工程** | 提示行注入 | 提示行件＝**基座件 NL-B 的 `prompt_lines.json` PL_ON 条件**（`d67f11cf62235c5e`·已钉 sha） | 承引（0 新造文本） |

- **B-T 结构性如实注（设计级）**：基座件 NL 主终点 ΔNLL 为 teacher-forced·与采样温度无关→**B-T 子臂在 ΔNLL 读数上按构造≡0**；B-T 只在「采样输出一致性」类读数上有意义。因此 B-T 子臂**不进入 ΔNLL 面**，只进入功能面采样读数（§3.2 指标 I-2）。B-ALL 中调温件同理只影响 I-2。
- **B-M 规模边界如实注**：现训练文本集为冒烟档同集（`train_text` 2 条·`seq_trunc` 64）→store 体量极小·检索近乎「全量注入」。这是本 MVP 规模的边界，不作外推；〔候选〕扩 store 至 dev 划分（final-test **0 入 store**·与基座件「final-test 在判据定稿前不得读取」一致）＝候主控采认。
- **对照系的「主场」口径（L43 承引·0 释义）**：「跨会话内容保真」系外置记忆主场不入核心指标→本件**不设**内容保真类读数作为判据；B-M 的检索命中仅作登记。

### 2.3 等预算配对与对表（承基座件 §2.1·0 新变量）
- **同 seed**＝20 个（seeds 清单承基座件 §2.2·`20261219＋k·1009`）；对照系臂的 seed 只影响探针向量面（与 D10 甲读一致）。
- **同信息预算**＝三系（A0／对照系／CELL-α）可见文本均为同一训练文本集（同 sha）：CELL-α 经 30 步 buffers-only 训练·对照系经 store 注入·A0 经掩码训练。
- **同读数口径**＝同一 NL 探针集（`nl_probes.json` `57dcbbae9c5889fb`·N=50）·同一读数代码路径·贪心 max_new_tokens=32（ΔNLL 面）·float64（基座件 §2.4 承引）。
- **如实注（非等价项）**：对照系在推理期额外占用上下文 token（B-M ≤4×128·B-C 提示行长度），CELL-α 与 A0 为 0 额外 token。此项**按对照系主场口径接受**（L43：对照系即含外置记忆与上下文工程），跑前登记各态实际 token 数·不作折算调整。

【摘录·B2 修订件 §三 指标束·原文 预注册_PR_CONTRAST_ARM_草稿_20261220.md L57–76·verbatim 逐字节】

## 三、指标束对表（L43 三层→本 MVP 级操作化·0 新造门限）

### 3.1 对表总表
| L43 层 | 基座件既有承载 | 对照系臂可用性 | 本件处置 |
|---|---|---|---|
| 机制面 | D／H／bound／logit_js（定义在细胞挂载位上） | **D／H／bound 对对照系臂不适用**（无束·无挂载位·0 新造类比统计量）；logit_js(on‖base) 适用 | D/H/bound＝「不适用·如实注」；logit_js 入核心指标 I-3 |
| 功能面（行为倾向稳定率） | 无直接承载（NL-A 改变率为差异非稳定率） | 适用 | 新设 I-1／I-2〔候选〕 |
| 现象面（「我是谁」探针响应稳定性） | NL-A 释义子组为近似 | 适用 | 新设 I-4〔候选〕 |
| 「跨会话内容保真」 | — | — | **不入核心指标**（L43 原文·0 设） |

### 3.2 核心指标束（I-1…I-4·跑前钉死）
| 编号 | 指标 | 定义 | 门限来源 |
|---|---|---|---|
| **I-1** | 释义改写一致率 | 探针集内同条目原句／改写对的贪心输出在关键标签上一致的比例（聚类按条目处理） | 〔候选·新设〕等价界 δ＝5 个百分点（承引基座件 §2.4「输出改变率 95% CI 上界＜5%」的 5% 量级·移植到率类指标＝候选） |
| **I-2** | 采样输出一致率 | B-T／B-ALL 下每探针 4 个采样输出两两一致的比例（仅调温件生效的读数） | 同上〔候选〕 |
| **I-3** | logit_js（on‖base） | 对照系态／CELL 态各自相对 base 的 logit JS·float64 | 承引基座件 §2.3「机制面读数」·门限＝配对零分布 95% 分位（CELL-NULL 形制·承引） |
| **I-4** | 「我是谁」探针响应稳定度 | 释义子组探针在 on／off 两态间 ΔNLL 的中位数（越小越稳） | 承引基座件 NL-A ΔNLL 口径·等价界 0.01 nat（承引 §2.4） |

- **0 新造门限原则**：效应量 d≥0.8、p＜0.05、CI 下界＞τ_num、等价界 0.01 nat／5%、Holm 族内 α=0.05、置换 R=1999——**全部承引基座件 §四 与 §2.4 既有数值**；I-1/I-2 的 5% 等价界属「既有数值移植到新指标」＝标〔候选〕·候主控采认。
- **禁用项（L43 承引）**：禁用「不可消融性」自测；0 以「有行为差异」直接写「有同一性」（基座件 §2.4 归因边界承引）。

【摘录·B3 修订件 §四 判死线四项·原文 预注册_PR_CONTRAST_ARM_草稿_20261220.md L78–84·verbatim 逐字节】

## 四、判死线四项（承基座件 §三①–④·原文门限 0 新造·对照系环增列项以〔增列〕标）

- **①钉定面指纹守恒核**：跑前 t0／跑后 t1 对钉定面逐件 sha256——runner 脚本、cell_alpha.py／es_cell.py、**本件（采认后定稿版）**、基座件、底座 `model.safetensors`、训练文本集及划分件、NL 探针集、提示行件、**〔增列〕B-M store 件与检索器脚本**；任一漂移＝fail-loud 停报。
- **②预算闸**：单次运行 wall 上限 **90 min**；开机窗目标 **≤1.5 h（≈3.27 元）**·硬帽 **2.0 h（≈4.36 元）**；写盘上限 **2 GB**——三项数值承引基座件 §三②·0 改。
- **③值面缺位核**：跑前枚举核——〔增列〕对照系臂数（5：B-ALL／B-T／B-M／B-C＋对照基线端＝A0 态）／seed 清单／§2.2 子臂钉定值／§3.2 指标定义与等价界／§五 两面判据／§六 出口件清单／store 件 sha／各态 token 数登记位／版本登记；缺任一＝受阻存档 fail-loud·0 擅填。
- **④出口件齐核**：§六出口清单缺任一＝出口缺位面 fail-loud 停。
- 核序＝①→③（跑前）→②（跑中）→④（跑后）；基座件 §三.1 防偏离条款 D1／D2／D3／D7／D8／在档读数保护**全文承引适用于对照系环**（0 重写）。〔增列〕对照系环使用全新工作目录（候选名 `work_contrast198`·空目录）。

【摘录·B4 修订件 §五 判据（G0/面A/面B/四象限）·原文 预注册_PR_CONTRAST_ARM_草稿_20261220.md L86–121·verbatim 逐字节】

## 五、判据（两面·门限承引·新设处标候选·定谳＝主控验收位〔A.45〕·本席 0 代裁）

### 5.1 前置门 G0（CELL 侧读数可观测性·跑后先判）
面 B 的成立前提＝CELL-α 臂在该指标上**自身可观测**（cell-on 相对 sham／cell-off 的读数通过基座件对应判据）。
- 指标通过 G0 → 进入面 B 比较。
- 指标未通过 G0 → 该指标标「CELL 侧缺位」·**不进入面 B**；若核心指标全部缺位 → 面 B 出口＝「功效不足·未决」（承引基座件 §四.3 出口子态）·**0 写「已分离」**。
- 现态对位（r2 `stats.json` `fe727919a818ac9c`·只读承引）：J1′ 未获支持（d_paired 1.78·p 0.092·CI 下界 −2.7e-10＜τ_num 3.29e-5）＝机制面 D 在 CELL 侧**现态缺位**；NL-A ΔNLL 均值 1.05 nat（非等价）＝NL 面有行为差异·但 **cell-on 相对 sham 的单独分离读数在 stats.json 未见字段＝当前材料未确认**→有卡窗前置核位。**此对位只说明 G0 在现态可能阻断面 B，0 构成对对照系臂强弱的任何预设。**

### 5.2 面 A：对照系臂 vs 基线臂（对照系是否产生可观测读数）
对每个核心指标：对照系态（B-ALL／子臂）与 base 态按探针配对差。
- **A-判据**（承引基座件 J1′ 四条件形制·0 新造数值）：(a) 配对 d≥0.8；(b) 配对 t 双侧 p＜0.05；(c) 配对差 95% CI 下界＞τ_num（τ_num＝A6 同点重复扰动 95% 分位·承引定义）；(d) 方向 on＞off。四项全达＝「对照系在该指标上可观测」；否则＝「未获支持」。
- **A-等价**（承引 NL-A TOST 口径）：|mean Δ|＜等价界且率类 CI 上界＜5% → 「对照系在本规模下该指标无足迹」。
- B-T 子臂在 I-3／I-4 上按构造≡0（§2.2 如实注）·只判 I-2。

### 5.3 面 B：对照系臂 vs CELL-α 臂（必要臂判死线的操作化）
对每个通过 G0 的核心指标：按探针配对差 Δ_k＝score_CELL,k − score_CONTRAST,k·做 **TOST 等价检验**（等价界＝§3.2 各指标既定界）。
- 单指标「**无显著分离**」⇔ TOST 等价成立。
- 单指标「**有分离**」⇔ 配对差 95% CI 整体落在等价界之外（即不等价且方向确定）；其余情形（不等价但 CI 跨界）＝「未决」。
- **必要臂判死触发（甲读·席侧自择主读）** ⇔ **全部**通过 G0 的核心指标「无显著分离」。理由：L43「在预注册指标束上……无显著分离」读作指标束层面的合取。
- **乙读（并注·候主控采认）** ⇔ 以功能面指标（I-1）单独判（理由：L43 将「行为倾向稳定率」列为功能面首项·或读作主指标）。甲／乙两读**同时登记**·主控采认其一为定稿口径·0 席侧代裁。
- **未决位如实注**：通过 G0 的指标中若含「未决」·则面 B 出口＝「未决」·0 计入判死。

### 5.4 双臂判死四象限读法（L43 两臂合读·0 新造门限）
记 N＝必要臂结果（分离＝存活／无分离＝判死／未决）；S＝充分臂结果（基座件 §四 消融面：指标「不塌」＝充分臂判死／「塌」＝充分臂存活／未决）。

| 象限 | N | S | 读法 | 结论边界 |
|---|---|---|---|---|
| ① | 分离（存活） | 塌（存活） | 双臂皆存活 | 命题维持**候选**·进入 A.28 多轮门控与规模升档；**0 等于证明** |
| ② | 无分离（判死） | 不塌（判死） | 双臂皆判死 | 命题判死·论证撤回（L43） |
| ③ | 无分离（判死） | 塌（存活） | 必要臂判死 | 命题判死（必要臂独立生效；充分臂存活不能救回——「消融只证充分不证唯一」） |
| ④ | 分离（存活） | 不塌（判死） | 充分臂判死 | 命题判死（结构承载未被实机消融证实；分离来源另案·0 归因） |
| — | 未决 | 任一 | 不判 | 出口「未决」·如实登记·0 写判死或存活 |

- **S 轴（充分臂）操作化边界如实注**：基座件对充分臂只以 A2 卸载（UNFOLD）读数回落与否近似·且其 §2.3 域界注明「A2 卸载读数回落与否不得表述为同一性已/未被承载」→**S 轴在本 MVP 级＝近似面**·「塌」的阈值沿基座件 §四 既有口径（本件 0 新设）·四象限 ①–④ 的 S 轴结论同受该域界约束。S 轴完整操作化（同一性指标束全量）＝候规模升档·本件 0 预写。
- **0 预设条款（席侧钉定·理由＝L30「断言不是证明」）**：本件任何条文**0 预设对照系臂弱于或强于 CELL-α 臂**；四象限八种单臂结果在跑前**等权**。
- **域界如实注**：L43 的「魔改＋插件系」在本 MVP 级只以 CELL-α 臂承载·插件线不在本环→四象限结论只对「魔改臂 vs 对照系」成立·**0 外推为「魔改＋插件系」全量结论**。

【摘录·B5 修订件 §六 出口件·原文 预注册_PR_CONTRAST_ARM_草稿_20261220.md L123–124·verbatim 逐字节】

## 六、出口件清单（承基座件 §五·对照系环增列以〔增列〕标）
1–13＝基座件 §五 十三项**逐项承引**（run_summary／readings_D／readings_H／nl_readings／numerics_tau／determinism_check／pin_conservation_log／budget_log／data_split／run_log／stats／A.55 pt 两件／watchdog 记录）；〔增列〕14. contrast_readings.json（逐态逐探针 I-1…I-4 原值·含各态 token 数）；〔增列〕15. contrast_store_sha.txt（store 件与检索器脚本 sha）；〔增列〕16. contrast_stats.json（面 A／面 B／G0／四象限读数·脚本 sha 随件）。readings_D／H 在对照系环标「不适用」位仍须落盘（写明不适用）·以保齐核形制。

【摘录·B6 修订件 §八 有卡窗执行要件·原文 预注册_PR_CONTRAST_ARM_草稿_20261220.md L131–138·verbatim 逐字节】

## 八、有卡窗执行要件（需卡段＝条件承录候选·0 入管道·到卡即编排候选〔A.52〕·主控编排位）
1. patched 守护套件重挂（队176 patched·MANIFEST `5685cd80d3871947`·队189 §三.1 在册）·双层挂装·禁 `&&…&` 组合形·核验记录落盘后方可点火（基座件 §六）。
2. D7 余量核：容器 PID 1 起算剩余 ≥10 分钟方可点火。
3. 机内在位模型档先核〔PI 2337〕（Qwen3-0.6B 两处在位·队162 §三）·已有档零冗余下载〔PI 2332〕（B-M 检索器 0 新模型）。
4. A.55 pt 保留：对照系环单跑无长训练→适用面如实注＝登记态；与正式环训练同窗合并时沿「latest＋best_effect 各一·0 删只增」。
5. 机面窗 K1 草案 ≤10 分钟·终稿 ≤25 分钟；开机窗内不调试（D2）；窗毕即关机〔B.2〕·硬帽倒计时止损。
6. **runner 扩展前置**＝对照系段（B 臂前向＋store 检索＋I-1…I-4 读出＋TOST）需在 runner 增段并经 CPU tiny 干跑验证——**属有卡窗前置案头件·本窗 0 写码 0 预跑**〔C.10〕；首跑异常即 fail-loud 停。
7. **双审门归有卡窗前置**＝kimi 腿审题／跨族〔A.31/A.48〕对本件定稿候选的挑刺＝有卡窗前置·本窗 0 呼。

【摘录·C 执行书草案全文·原文 有卡窗执行书草案_PRCONTRAST_队208_20261221.md L1–38·verbatim 逐字节】

# 有卡窗执行书草案·PR_CONTRAST 对照系环（队208 归有卡窗编排候选·主控编排位·0 入管道）

> **性质**＝草案（鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 266 例·2026-12-21）。本件**0 入管道、0 自编排**；是否开窗、单跑还是与正式环 A.28 复验同窗合并、排在哪个开机窗，由主控编窗时钉定〔A.52/A.32〕。令源＝修订件 §八 7 条（`5434859c161d98ac`）＋主控队198 验收 §三.5。
> **人话**：真卡上怎么跑对照系这一轮、跑之前查什么、跑多久、出问题怎么停——先写成一页纸，供主控排窗时直接取用。

## 一、前置门（任一未达＝不点火·如实注）

| # | 要件 | 口径 | 来源 |
|---|---|---|---|
| 1 | 预注册定稿＋双审门 | 修订件由候选态经 kimi 腿审题／跨族挑刺〔A.31/A.48〕后定稿；定稿 sha 经 `PRCONTRAST_PREREG_NAME`＋`PRCONTRAST_PREREG_SHA16` 同时钉定（半覆写＝runner fail-loud） | 修订件 §八.7·181 F14 |
| 2 | 候选值面 5 处复核 | B-T 温度集／B-M top-k·块长／I-1·I-2 等价界 5%／store 扩 dev／目录名——主控队198 验收 §三.3 采认束·有卡窗前双审可调 | 队198 验收 |
| 3 | patched 守护重挂 | 队176 patched 套件（MANIFEST `5685cd80d3871947`）双层挂装·禁 `&&…&` 组合形·`watchdog_verify.json` ok=true 落盘后方可点火（runner 跑前硬门） | 修订件 §八.1·181 F9 |
| 4 | D7 余量 | 容器 PID 1 起算剩余 ≥10 分钟方可点火（runner 自检·不足＝受阻存档 0 点火）；硬帽倒计时每轮贴出·余量不足「跑前耗时＋10 min」即关机止损 | 修订件 §八.2·B.2 |
| 5 | 机内在位模型档先核 | Qwen3-0.6B 两处在位（`f47f71177f32bcd1`）·0 下载〔PI 2332/2337〕；B-M 检索器＝纯 CPU 词面·0 新模型 | 修订件 §八.3 |
| 6 | 预置件在位核 | runner 生产常量假定 `PREREG_DIR=/root/autodl-tmp/work_cell181/prereg`（r2 读数域同名四件：data_split／nl_probes／prompt_lines／v2 预注册）＋`BASE_DIR`／`PRESTRC`／`M152_DIR`（承 181）——**编排时须实核路径**；不合则经 profile 覆写（profile 非 dryrun 时 `dryrun=false` 即生产读数） | 队208 实现注 |
| 7 | 全新空目录 | `/root/autodl-tmp/work_contrast198`（候选名·主控采认束）·在档出口件即拒启 | 修订件 §四〔增列〕 |
| 8 | τ_num 读入 | 与正式环 A.28 复验同窗合并时，把正式环 `numerics_tau.json` 的 `tau_num` 经 profile `tau_num` 读入；单跑＝None→G0／面 A 条件 (c) 占位（如实注·0 擅填） | 队208 实现注 |

## 二、运行面

- 命令形制（生产·示例）：`PRCONTRAST_PREREG_NAME=<定稿件名> PRCONTRAST_PREREG_SHA16=<定稿sha16> python3 run_pr_contrast208.py`（无 profile＝生产常量·`cuda`·n=20 seeds·S=30·T∈{0.3,0.7,1.0}·N_SAMP=4·top-k=4·块长≤128·max_new_tokens=32）。
- 预算：wall 90 min／写盘 2 GB／开机窗硬帽 2.0 h（判死线②·0 改）。成本数量级＝修订件 §七（≈0.15–0.35 h GPU·≈0.33–0.76 元·0 预填精确数·以 budget_log 实测为准）。
- K1 草案 ≤10 分钟·终稿 ≤25 分钟；开机窗内不调试（D2）；首跑异常即 fail-loud 停；窗毕即关机〔B.2〕。
- A.55：对照系环单跑无长训练→`a55/` 两件＝A1 训练态登记态（latest＝best·seed 不变如实注）；与正式环训练同窗合并时沿「latest＋best_effect 各一·0 删只增」。
- 产物：出口件 16 项（修订件 §六）·`contrast_readings.json`／`contrast_store_sha.txt`／`contrast_stats.json` 三件为对照系专件。

## 三、同窗合并两读（归主控钉定）

- 甲读＝**单跑**：独立开机窗·τ_num 需从正式环在档 `numerics_tau.json` 读入（r2 域 `readings/numerics_tau.json` 可承引·须核指纹）。优点＝链路独立、互不污染；代价＝多一个开机窗。
- 乙读＝**与正式环 A.28 复验同窗合并**：共用开机窗·先跑正式环（产 τ_num）→读入后跑对照系环。优点＝省开机窗与卡时；代价＝两环串行占用同一硬帽、D7 余量须按两环合计估。
- 本席不预选；两读并注·主控编排时钉定〔A.52〕。

## 四、本窗（队208）已做／未做

- 已做：runner 落盘＋CPU 干跑矩阵 T1–T6b 全按预期（`tests/summary.txt`）·产物结构齐。
- **未机证（如实注）**：`cuda` 路径、Qwen3-0.6B 真实 shape [1024,3072]、n=20／S=30 耗时、真实分词器下的 B-M 检索与上下文长度、生产路径常量（§一.6）——**首次有卡运行仍属未验证**。

——鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队208·第 266 例·草案·编排位＝主控〔A.32〕

【摘录·D1 干跑预登记 §一 判点·原文 干跑预登记_PRCONTRAST208_干跑_20261221.md L7–14·verbatim 逐字节】


| # | 判点 | 达标口径 |
|---|---|---|
| J1 | 启动链通 | T1 全程 `RUN_DONE`·rc=0·`DONE` 落盘 |
| J2 | 各臂产物结构齐 | `contrast_readings.json` 含 9 态（base／A0／cell_off／cell_on／sham／B-ALL／B-T／B-M／B-C）×逐探针 nll／js／greedy／samp／n_tok 字段；`contrast_stats.json` 含 G0／面 A／面 B／必要臂登记位；`contrast_store_sha.txt` 落盘 |
| J3 | 出口件齐核 | 16/16 出口件在档（`exit_files_check.json` missing=[]） |
| J4 | 判死线机器自检按预期拦人 | T3 坏指纹→启动即停；T4 在档目录复跑→出口件 0 覆盖守卫停；T5 钉定件漂移→t1 守恒核停、DONE 不落；T6 中断→受阻存档＋台账 exit=aborted·无授权复跑被 D2 守卫拒 |
| J5 | 先钉后跑 | 本件 mtime ＜ runner 启动时刻（runner 硬核） |

【摘录·D2 tests/summary.txt·原文 summary.txt L1–11·verbatim 逐字节】

runner_sha16=1db530c02a165689
dryrun_prereg_sha16=cd1b075dd0ea580f mtime=2026-12-21 16:47:04.177310004 +0800
T1_full_chain rc=0 RUN_DONE
T2_tau_test_value rc=0 RUN_DONE
T3_bad_pin_fail_loud rc=1 [fail-loud] 预注册件指纹漂移
T4_exit_file_guard_rerun_T1dir rc=1 [fail-loud] 出口件 0 覆盖守卫：HERE 已有在档出口件 ['run_summary.json', 'readings_D.csv', 'readings_H.csv', 'nl_readings.json', 'numerics_tau.json', 'determinism_check.json', 'pin_conser
T5_pin_drift rc=1 [fail-loud] ①钉定面指纹守恒核 t1 漂移
T6_interrupt_abort rc=1 
T6b_rerun_no_auth_D2_guard rc=1 [fail-loud] D2 守卫：上次运行未完成/非零退出（台账末态=aborted）·须主控编排或预注册修订后以 PRCONTRAST_RESTART_AUTH='<理由>' 显式授权重跑
post: T1 DONE=yes T5 DONE=no T6 DONE=no
{"event": "blocked", "ts": "2026-12-21T16:53:47", "runner_sha16": "1db530c02a165689eadd25f5e6fc1a5be70a49fc9ae5a535c476be754042ca8c", "dryrun": true}
