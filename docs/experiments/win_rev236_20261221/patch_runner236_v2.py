# -*- coding: utf-8 -*-
"""patch_runner236.py — 队236 runner 修订件生成（底本 run_pr_contrast208.py 1db530c02a165689·只读 0 触→同包 run_pr_contrast236.py·每条替换唯一匹配断言·R 号→改动映射随 K1）"""
import hashlib, json, sys
PKG = "/home/z/my-project/experiments/PR_CONTRAST_runner_鲍勃_20261221/"
SRC = PKG + "run_pr_contrast208.py"; DST = PKG + "run_pr_contrast236.py"
assert hashlib.sha256(open(SRC, "rb").read()).hexdigest().startswith("1db530c02a165689"), "底本指纹漂移"
s = open(SRC, encoding="utf-8").read(); E = []
def rep(r, old, new): E.append((r, old, new))

rep("头注", '"""run_pr_contrast208.py — 队208 PR_CONTRAST 对照系 runner（独立新立·复制扩展自共享区修复版 runner）\n鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 266 例·2026-12-21\n',
 '"""run_pr_contrast236.py — 队236 PR_CONTRAST 对照系 runner 修订件（独立新立·底本＝同包 run_pr_contrast208.py 1db530c02a165689·原件 0 触）\n鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 317 例·2026-12-21\n修订令源＝主控队232 验收回执 §三.2 钉定读法（R1 甲／R2 甲／R3 甲／R4 乙／R5 甲／R6 甲／R7 甲／R9 甲／R10／R11 甲／R12 甲／R13 席侧钉定／R14 形式项·S3 Holm 适用面如实注）\n'
 '[队236 R1 甲] G0：条件 c 仅 D 量纲指标适用（TAU_APPLICABLE）·a∧b 不达＝「未获支持」·a∧b 达而 c 不可判＝「占位候 τ」单列·必要臂合取只收「可观测」·占位→「未决」（封「占位即通过」旁路）\n'
 '[队236 R2 甲] I-1 关键标签抽取器 label_v1（首句·去空白·casefold·版本登记）＋地板守卫（CELL 两端逐位全同＝不可判 0 入合取）\n'
 '[队236 R3 甲] I-2 限调温臂 B-T／B-ALL 入面 A／面 B 合取·B-M／B-C 与 CELL 臂采样仅登记（S1 调温件对 CELL 臂无差分效应如实注）\n'
 '[队236 R4 乙] 条件 c 对 I-1…I-4 标「不适用」（0 新造门限）＋方向 on＞off 有向差（I-4 另钉＝绝对偏离）\n'
 '[队236 R5 甲] paired se=0：mean≠0＝「退化」单列·mean=0＝「全零」单列·均 0 入合取\n'
 '[队236 R6 甲] TOST 等价＝90% CI 在界内·「有分离」＝95% CI 整体在界外·两 CI 并登\n'
 '[队236 R7 甲] G0 增列 cell_on vs sham 登记位（不入合取）\n'
 '[队236 R9 甲] seed 面收窄：seed_invariant=False→出口警示 seed_warning（不 fail-loud）\n'
 '[队236 R10] 面 A 增 A_equiv 判支（|mean Δ|＜界·率类另核 95% CI 上界＜5%）\n'
 '[队236 R11 甲] BM25 补 idf·删死变量 ids·登记每块注入 token 数与检索分·检索单位＝全文块·超长/零命例入干跑\n'
 '[队236 R12 甲] τ_num 单一读法：profile tau_num_file＋tau_num_file_sha16→指纹核→读 tau.tau_num·来源件入钉定面（tau_num 直值仅干跑测试值径）\n'
 '[队236 R13 席侧钉定] I-2 入合取＝主温 T_MAIN=0.7 单指标（候选集中间值·跑前钉定）·S12 乙读 I-1 单判须先过 G0\n'
 '[队236 R14] 出口件 17 项口径／臂数注／store＝train＋dev 主文／trunc 登记口径对齐（S8）／非干跑 profile 子集支 fail-loud（S7）／data_split.json 命名注（S13）／Holm 未施加如实注（S3）\n'
 '底本溯源（队208 原注承录）：\n')
rep("R14", "③值面缺位核 ④出口件 16 项齐核", "③值面缺位核 ④出口件 17 项齐核〔队236 R14/J3 口径修正：名义 16＝pt 两件合一计·实件 17〕")
rep("R13/R2", "BM25_K1, BM25_B = 1.5, 0.75            # [队208] 检索器参数（BM25 通行值·席侧自择）",
 "BM25_K1, BM25_B = 1.5, 0.75            # [队208] 检索器参数（BM25 通行值·席侧自择）\n"
 "TAU_APPLICABLE = set()                   # [队236 R4 乙] 条件 (c)＝CI 下界＞τ_num 适用域＝D 量纲指标·对照系指标束 I-1…I-4 均非 D 量纲→空集（0 新造门限·如需另钉＝预注册修订位）\n"
 "T_MAIN = 0.7                             # [队236 R13·席侧钉定] I-2 入必要臂合取的主温＝候选温度集 {0.3,0.7,1.0} 中间值·跑前钉定·非按数据择（干跑 profile 可 t_main 覆写）\n"
 "I1_EXTRACTOR = \"label_v1＝贪心输出→首个句末标点（.!?。！？）或换行前首句→去全部空白→casefold（队236 R2 甲·可复算·版本登记）\"")
rep("定稿件钉", 'EXPECTED_PINS = {"prereg_md": "5434859c161d98ac", "model.safetensors": "f47f71177f32bcd1"}   # 生产钉定值（修订件候选态〔队198 验收〕／底座〔队162〕）',
 'EXPECTED_PINS = {"prereg_md": "ef1fff149024c959", "model.safetensors": "f47f71177f32bcd1"}   # 生产钉定值（预注册定稿件〔队236·ef1fff149024c959〕／底座〔队162〕）')
rep("定稿件钉", 'or "预注册_PR_CONTRAST_ARM_草稿_20261220.md"', 'or "预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md"')
rep("R12", 'TAU_NUM = PROFILE.get("tau_num")          # [队208] τ_num＝正式环 numerics_tau.json 的 tau_num·同窗合并时读入；未在档＝None→条件 (c) 占位',
 'TAU_NUM = PROFILE.get("tau_num")          # [队208 承录·队236 R12 甲改单一读法] τ_num 径见下方 R12 块（profile tau_num_file＋sha16 指纹核读入·tau_num 直值仅干跑测试值径）；未在档＝None→D 量纲指标条件 (c) 占位（对照系指标束 0 适用）\n'
 'if T_MAIN not in TEMPS: raise RuntimeError("[fail-loud] R13：I-2 主温 T_MAIN=%g 不在候选温度集 %s（预注册 §3.2 主温须在集内·0 自换温）" % (T_MAIN, TEMPS))')
rep("R13", '    CHUNK_TOK = PROFILE.get("chunk_tok", CHUNK_TOK); MAX_NEW = PROFILE.get("max_new_tokens", MAX_NEW)',
 '    CHUNK_TOK = PROFILE.get("chunk_tok", CHUNK_TOK); MAX_NEW = PROFILE.get("max_new_tokens", MAX_NEW)\n    T_MAIN = PROFILE.get("t_main", T_MAIN)')
rep("R14", "# [队208 C4·④] 出口件 16 项＝修订件 §六（1–13 承引＋〔增列〕14–16）", "# [队208 C4·④·队236 R14 口径修正] 出口件 17 项＝修订件 §六（名义 16＝pt 两件合一计·实件 17·1–13 承引＋〔增列〕14–16）")

PURE = r'''# ==================== [队236] PURE SECTION（纯函数段·统计/检索/上下文·单元测试＝exec 本文件至 END PURE 截断点·0 触模型） ====================
def paired(x):
    """配对差统计〔队236 R5 甲〕se=0 退化例单列：degenerate＝'zero'（mean=0 全零）／'nonzero'（差值全同非零·方向确定·p 不可算）／None；退化时 CI＝[mean,mean]·d/p＝NaN"""
    x = np.array(x, dtype=float); n = len(x); m = float(x.mean()) if n else float("nan")
    sd = float(x.std(ddof=1)) if n > 1 else float("nan"); se = sd / math.sqrt(n) if n > 1 else float("nan")
    degenerate = None
    if n > 1 and se == 0: degenerate = "zero" if m == 0 else "nonzero"
    if n < 2: t = p = float("nan"); ci95 = ci90 = [float("nan"), float("nan")]
    elif degenerate: t = p = float("nan"); ci95 = ci90 = [m, m]
    else:
        t = m / se; p = float(2 * sps.t.sf(abs(t), n - 1)); tc = float(sps.t.ppf(0.975, n - 1)); t9 = float(sps.t.ppf(0.95, n - 1))
        ci95 = [float(m - tc * se), float(m + tc * se)]; ci90 = [float(m - t9 * se), float(m + t9 * se)]
    return {"n": int(n), "mean": m, "sd": sd, "se": se, "d_paired": float(t), "p_two_sided": p, "ci95": ci95, "ci90": ci90, "degenerate": degenerate}
def agree(samples):
    pairs = [(a, b) for a in range(len(samples)) for b in range(a + 1, len(samples))]
    return sum(samples[a] == samples[b] for a, b in pairs) / float(len(pairs)) if pairs else float("nan")
def direction_ok(k, on, off):
    """〔队236 R4〕方向 (d)＝条文 on＞off（有向差·≠「不相等」）·I-4 另钉＝|mean(on)|＞|mean(off)|（ΔNLL 带符号·绝对偏离读·承 208 G0 既有读法）"""
    return bool(abs(np.mean(on)) > abs(np.mean(off))) if k.startswith("I-4") else bool(np.mean(on) > np.mean(off))
def four_cond(diff, dir_ok, tau_num=None, tau_applicable=False):
    """〔队236 R1 甲／R4 乙／R5 甲〕四条件：a d≥D_MIN·b p<ALPHA·c CI95 下界＞τ（仅 tau_applicable 指标·否则「不适用」）·d 方向；占位候 τ＝a∧b 达而 c 不可判"""
    st = paired(diff); base = dict(st, tau_applicable=tau_applicable)
    if st["n"] < 2: return dict(base, cond={"a": None, "b": None, "c": None, "d": None}, verdict="占位（n<2）")
    if st["degenerate"] == "nonzero": return dict(base, cond={"a": None, "b": None, "c": None, "d": None}, verdict="退化（se=0·差值全同非零·方向确定·p 不可算·单列·R5 甲）")
    if st["degenerate"] == "zero": return dict(base, cond={"a": None, "b": None, "c": None, "d": None}, verdict="全零（配对差全零·地板·单列·R5 甲）")
    a = bool(st["d_paired"] >= D_MIN); b = bool(st["p_two_sided"] < ALPHA)
    c = (None if tau_num is None else bool(st["ci95"][0] > tau_num)) if tau_applicable else "不适用（D 量纲 τ 对本指标不适用·R4 乙）"
    if not (a and b): v = "未获支持"
    elif c is None: v = "占位候 τ（a∧b 达·条件 c 不可判）"
    else: v = "可观测／支持（四条件全达）" if (c and dir_ok) else "未获支持"
    return dict(base, cond={"a_d_ge_0.8": a, "b_p_lt_0.05": b, "c_ci_lower_gt_tau": c, "d_direction": bool(dir_ok)}, verdict=v)
def tost(diff, bound):
    """〔队236 R6 甲〕等价＝90% CI 整体在界内（TOST）·有分离＝95% CI 整体在界外·其余未决·两 CI 并登；退化/全零加注〔R5〕"""
    st = paired(diff); lo90, hi90 = st["ci90"]; lo95, hi95 = st["ci95"]
    if st["n"] < 2: return dict(st, bound=bound, verdict="占位（n<2）")
    if -bound < lo90 and hi90 < bound: v = "无显著分离（TOST 等价成立·90% CI 在界内·R6 甲）"
    elif lo95 >= bound or hi95 <= -bound: v = "有分离（95% CI 整体落在等价界外·R6 甲）"
    else: v = "未决（不等价但 95% CI 跨界·R6 甲）"
    if st["degenerate"] == "nonzero": v += "·退化注（se=0·差值全同非零·R5）"
    if st["degenerate"] == "zero": v += "·全零注（配对差全零·R5）"
    return dict(st, bound=bound, verdict=v)
def a_equiv(diff, bound, rate_type):
    """〔队236 R10〕A-等价判支：|mean Δ|＜等价界·率类（I-1/I-2）另核 95% CI 上界＜5%（EQUIV_RATE）·非率类仅 |mean Δ|＜界（条文 §5.2 字面）"""
    st = paired(diff)
    if st["n"] < 2: return {"A_equiv": None, "verdict": "占位（n<2）"}
    ok = bool(abs(st["mean"]) < bound and (st["ci95"][1] < EQUIV_RATE if rate_type else True))
    return {"A_equiv": ok, "mean": st["mean"], "ci95": st["ci95"], "bound": bound, "verdict": "对照系在本规模下该指标无足迹（A-等价）" if ok else "A-等价不成立"}
def label_of(s):
    """〔队236 R2 甲〕I-1 关键标签抽取器 label_v1（规则见 I1_EXTRACTOR）"""
    first = re.split(r"(?<=[.!?\u3002\uff01\uff1f])|\n", str(s).strip(), maxsplit=1)[0]
    return re.sub(r"\s+", "", first).casefold()
def bm25_scores(q, chunk_words, k1, b):
    """〔队236 R11 甲〕BM25 含 idf（idf=ln(1+(N-df+0.5)/(df+0.5))）·检索单位＝store 全文块·输入＝查询词列表＋各块词列表·零命＝全 0"""
    N = len(chunk_words); avgdl = (sum(len(w) for w in chunk_words) / N) if N else 0.0
    df = {w: sum(1 for cw in chunk_words if w in cw) for w in set(q)}
    sc = []
    for cw in chunk_words:
        s_ = 0.0
        for w in set(q):
            f = cw.count(w)
            if f: s_ += math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5)) * f * (k1 + 1) / (f + k1 * (1 - b + b * len(cw) / avgdl))
        sc.append(s_)
    return sc
def build_ctx(ids_chunks, pl, chunk_tok, cap_total):
    """上下文 token 拼接（块长≤chunk_tok·超长时自头部截断·返回截断位＝实际截断口径〔队236 S8 对齐〕）"""
    ctx = list(pl); truncated = False
    for ch in ids_chunks: ctx += ch[:chunk_tok]
    if len(ctx) + TRUNC > cap_total:
        cut = len(ctx) + TRUNC - cap_total; ctx = ctx[cut:]; truncated = True
    return ctx, truncated
# ---- END PURE SECTION（队236·单元测试 exec 截断点） ----
# [队236 R12 甲] τ_num 读入径（单一读法·执行书 §一.8／§三 同步）：profile tau_num_file＋tau_num_file_sha16→指纹核→读 tau.tau_num·来源件入钉定面
_TAU_FILE = PROFILE.get("tau_num_file"); _TAU_SRC = PROFILE.get("tau_num_src", "未在档")
if _TAU_FILE:
    _want = str(PROFILE.get("tau_num_file_sha16", ""))
    if len(_want) != 16: fail("R12：tau_num_file 须同时给出 tau_num_file_sha16（16 位）·τ 来源件指纹不得半钉")
    _got = sha_file(_TAU_FILE)[:16]
    if _got != _want: fail("R12：τ 来源件指纹不合（期望 %s·实得 %s·%s）" % (_want, _got, _TAU_FILE))
    TAU_NUM = float(json.load(open(_TAU_FILE, encoding="utf-8"))["tau"]["tau_num"]); _TAU_SRC = "%s（sha16 %s·tau.tau_num）" % (os.path.basename(_TAU_FILE), _got)
elif PROFILE.get("tau_num") is not None and _TAU_SRC == "未在档": _TAU_SRC = "profile 直值（仅干跑测试值径）"
'''
rep("PURE+R12", "# ---------- ① 跑前指纹守恒核 t0 ＋ ③ 值面缺位核 ----------", PURE + "# ---------- ① 跑前指纹守恒核 t0 ＋ ③ 值面缺位核 ----------")
rep("R12", '"nl_probes.json": PREREG_DIR + "/nl_probes.json", "prompt_lines.json": PREREG_DIR + "/prompt_lines.json", "contrast_store.json": STORE_PATH}',
 '"nl_probes.json": PREREG_DIR + "/nl_probes.json", "prompt_lines.json": PREREG_DIR + "/prompt_lines.json", "contrast_store.json": STORE_PATH}\nif _TAU_FILE: PIN_FILES["tau_src_file"] = _TAU_FILE   # [队236 R12 甲] τ 来源件入钉定面 t0/t1 守恒核')
rep("R11", '    ids = None\n    chunks.append({"text": t,', '    chunks.append({"text": t,')
rep("R11/S11", '"rule": "store＝train 划分文本＋dev 划分文本（修订件 §2.2 候选·主控采认束）·final-test 0 入 store·检索＝BM25/词面（k1=%.2f b=%.2f·top-k=%d·块长≤%d token）"',
 '"rule": "store＝train＋dev 划分文本（队236 定稿·S11 同步）·final-test 0 入 store·检索＝BM25 含 idf（R11 甲·k1=%.2f b=%.2f·top-k=%d·块长≤%d token 仅作用于编码注入·检索单位＝store 全文块）"')
rep("R11", '''_avgdl = sum(len(c["words"]) for c in chunks) / max(1, len(chunks))
def _bm25(q):
    sc = []
    for c in chunks:
        s = 0.0
        for w in set(q):
            f = c["words"].count(w)
            if f: s += f * (BM25_K1 + 1) / (f + BM25_K1 * (1 - BM25_B + BM25_B * len(c["words"]) / _avgdl))
        sc.append(s)
    order''', '''def _bm25(q):   # [队236 R11 甲] BM25 含 idf（bm25_scores 纯函数·可单元复算）·零命＝空命中如实返回
    sc = bm25_scores(q, [c["words"] for c in chunks], BM25_K1, BM25_B)
    order''')
rep("R14/S7", 'N_PROBES = PROFILE.get("n_probes", N_PROBES_ALL)', 'N_PROBES = PROFILE.get("n_probes", N_PROBES_ALL)\nif N_PROBES < N_PROBES_ALL and not DRY: fail("S7〔队236 R14〕：非干跑 profile 走探针子集支＝生产读数不得走子集·0 续跑")')
rep("R14/S7", "＋其余子组补足·生产路径 0 走此支", "＋其余子组补足·非干跑 profile 走此支＝上方 fail-loud（队236 S7）")
rep("R14", '"tau_num": TAU_NUM, "tau_num_src": PROFILE.get("tau_num_src", "未在档"),',
 '"tau_num": TAU_NUM, "tau_num_src": _TAU_SRC,\n               "tau_applies_to": sorted(TAU_APPLICABLE), "i1_extractor": I1_EXTRACTOR, "i2_main_temp": "I-2@T=%g" % T_MAIN,\n               "holm": "未施加（条文 §5.1–5.3 未列 Holm·逐指标 α=%.2f·队236 R14/S3 如实注·如需施加＝预注册修订位）" % ALPHA,\n               "arms_note": "条文 §四③ 臂数 5＝4 对照臂（B_ALL/B_T/B_M/B_C）＋对照基线端 A0 态·comparators 另列（S10 形式差如实注）",')
rep("R14/S13", 'dump(value_check, "data_split.json")', 'dump(dict(value_check, _naming_note="本出口件实为 value_check 落盘（承 181 命名·队236 S13 命名注）·与钉定面 prereg/data_split.json 同名异件"), "data_split.json")')
rep("R9", 'a0_sha_set = sorted(set(r["A0_Wtop_sha16"] for r in per_seed)); a1_sha_set = sorted(set(r["A1_Wtop_sha16"] for r in per_seed))',
 'a0_sha_set = sorted(set(r["A0_Wtop_sha16"] for r in per_seed)); a1_sha_set = sorted(set(r["A1_Wtop_sha16"] for r in per_seed))\n'
 '# [队236 R9 甲] seed 面收窄：20 seed＝训练态指纹登记·读数取 k=0 训练态·采样 seed 逐探针固定·不守恒＝出口警示（不 fail-loud·席侧钉警示形〔A.47〕）\n'
 'SEED_INVARIANT = (len(a0_sha_set) == 1 and len(a1_sha_set) == 1)\n'
 'SEED_WARNING = None if SEED_INVARIANT else "[警示·R9 甲] 训练态指纹跨 seed 不守恒（A0 %d 态／A1 %d 态）→k=0 读数代表性存疑·读数仅取 seed k=0 训练态·0 fail-loud" % (len(a0_sha_set), len(a1_sha_set))')
rep("PURE 上移", '''cap_total = min(MAX_POS - MAX_NEW - 2, TOP_K * CHUNK_TOK + TRUNC + 64)
def build_ctx(ids_chunks, pl):
    """上下文 token 拼接（块长≤CHUNK_TOK·超长时自头部截断·登记截断位）"""
    ctx = list(pl); truncated = False
    for ch in ids_chunks:
        ctx += ch[:CHUNK_TOK]
    if len(ctx) + TRUNC > cap_total:
        cut = len(ctx) + TRUNC - cap_total; ctx = ctx[cut:]; truncated = True
    return ctx, truncated
''', 'cap_total = min(MAX_POS - MAX_NEW - 2, TOP_K * CHUNK_TOK + TRUNC + 64)   # build_ctx＝PURE SECTION 纯函数〔队236〕\n')
rep("R11", 'retr = {i: _bm25(words(p["text"])) for i, p in enumerate(probes)}   # 检索登记（命中仅登记·不入判据·修订件 §2.2 主场口径）',
 'retr = {i: _bm25(words(p["text"])) for i, p in enumerate(probes)}   # 检索登记（命中仅登记·不入判据·修订件 §2.2 主场口径）·[队236 R11 甲] 检索分＋每块注入 token 数＋零命位登记于 retrieval_detail')
rep("R14/S8", '''        ctx = ctx_fn(i) if ctx_fn else []
        ids = list(ctx) + probe_ids[i]
        R[name]["n_tok"][i] = len(ids); R[name]["trunc"][i] = bool(ctx_fn and len(ctx) + len(probe_ids[i]) > cap_total)''',
 '''        ctx, _tr = ctx_fn(i) if ctx_fn else ([], False)   # [队236 S8] 截断位＝build_ctx 实际截断口径（原登记口径与实际截断口径不一→可能漏登）
        ids = list(ctx) + probe_ids[i]
        R[name]["n_tok"][i] = len(ids); R[name]["trunc"][i] = bool(_tr)''')
rep("R14/S8", '''def ctx_B_M(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], [])[0]
def ctx_B_C(i): return list(pl_on)
def ctx_B_ALL(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], pl_on)[0]''',
 '''def ctx_B_M(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], [], CHUNK_TOK, cap_total)
def ctx_B_C(i): return list(pl_on), False
def ctx_B_ALL(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], pl_on, CHUNK_TOK, cap_total)''')
rep("R11", '"retrieval_hits": {probes[i]["id"]: [chunks[j]["src"] + ":" + str(j) for j in retr[i][0]] for i in range(len(probes))},',
 '"retrieval_hits": {probes[i]["id"]: [chunks[j]["src"] + ":" + str(j) for j in retr[i][0]] for i in range(len(probes))},\n      "retrieval_detail": {probes[i]["id"]: {"hits": [chunks[j]["src"] + ":" + str(j) for j in retr[i][0]], "scores": retr[i][1][:len(retr[i][0])], "chunk_tokens": [len(enc(chunks[j]["text"], CHUNK_TOK)) for j in retr[i][0]], "zero_hit": len(retr[i][0]) == 0} for i in range(len(probes))},   # [队236 R11 甲]\n      "n_zero_hit": sum(1 for i in range(len(probes)) if not retr[i][0]), "n_trunc": {s: int(sum(R[s]["trunc"])) for s in R},')
OLD_STATS = '''def paired(x):
    x = np.array(x, dtype=float); n = len(x); m = x.mean(); sd = x.std(ddof=1) if n > 1 else float("nan"); se = sd / math.sqrt(n) if n > 1 else float("nan")
    t = m / se if (n > 1 and se > 0) else float("nan"); p = float(2 * sps.t.sf(abs(t), n - 1)) if n > 1 else float("nan")
    tc = float(sps.t.ppf(0.975, n - 1)) if n > 1 else float("nan"); t9 = float(sps.t.ppf(0.95, n - 1)) if n > 1 else float("nan")
    return {"n": int(n), "mean": float(m), "sd": float(sd), "d_paired": float(t), "p_two_sided": p, "ci95": [float(m - tc * se), float(m + tc * se)], "ci90": [float(m - t9 * se), float(m + t9 * se)]}
def agree(samples):
    pairs = [(a, b) for a in range(len(samples)) for b in range(a + 1, len(samples))]
    return sum(samples[a] == samples[b] for a, b in pairs) / float(len(pairs)) if pairs else float("nan")
def ind_I1(s): return'''
rep("PURE 上移", OLD_STATS, "# [队236] paired／agree／four_cond／tost／a_equiv／label_of／bm25_scores／build_ctx＝PURE SECTION 纯函数段上移（单元测试 exec 截断核）·原 208 L461–465 定义位废\ndef ind_I1(s): return")
rep("R2", 'def ind_I1(s): return [1.0 if R[s]["greedy"][a] == R[s]["greedy"][b] else 0.0 for a, b in PAIRS]',
 'def ind_I1(s): return [1.0 if label_of(R[s]["greedy"][a]) == label_of(R[s]["greedy"][b]) else 0.0 for a, b in PAIRS]   # [队236 R2 甲] 先抽关键标签（label_v1）再比较')
rep("R8", '"I-3": "sham 逐探针 JS 95% 分位（本件形制·候选）"', '"I-3": "sham 逐探针 JS 95% 分位（队236 定稿·R8 甲·采候选形制·与配对零分布形制差如实注·单态噪声界用作两态差界）"')
rep("R4/R5/R6/R7/R10/R1/R3/R13/S12", '''def four_cond(diff, direction_ok):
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
IND = ["I-1", "I-3", "I-4"] + ["I-2@T=%g" % T for T in TEMPS]''',
 '# [队236] four_cond／tost＝PURE SECTION 纯函数（R1 甲／R4 乙／R5 甲／R6 甲）·原 208 L479–490 定义位废\nIND = ["I-1", "I-3", "I-4"] + ["I-2@T=%g" % T for T in TEMPS]\nI2_MAIN = "I-2@T=%g" % T_MAIN; I2_ONLY_ARMS = ("B_T", "B_ALL"); RATE_TYPE = ("I-1", "I-2")   # [队236 R13/R3 甲/R10]')
OLD_LOOP = '''G0, faceA, faceB = {}, {s: {} for s in CONTRAST_ARMS}, {s: {} for s in CONTRAST_ARMS}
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
              "乙读·I-1 单判": faceB[s].get("I-1", {}).get("verdict"), "note": "登记面·定谳归主控验收位〔A.45〕·G0 占位位（τ_num 未在档）按『通过或占位』纳入登记·不写已分离／已判死"}'''
NEW_LOOP = '''G0, G0_sham, faceA, faceB = {}, {}, {s: {} for s in CONTRAST_ARMS}, {s: {} for s in CONTRAST_ARMS}
for k in IND:
    on, off, shm = I_of("cell_on")[k], I_of("cell_off")[k], I_of("sham")[k]; base_k = k.split("@")[0]; tau_app = base_k in TAU_APPLICABLE
    g = dict(four_cond([a - b for a, b in zip(on, off)], direction_ok(k, on, off), TAU_NUM, tau_app), note="CELL 侧可观测性（cell_on−cell_off·四条件形制承引 J1′）·cell_off≡base 构造等价")
    if k == "I-1" and len(set(on)) <= 1 and len(set(off)) <= 1 and set(on) == set(off):   # [队236 R2 甲] 地板守卫
        g["verdict"] = "不可判（I-1 地板／天花板·CELL 两端逐位全同·R2 地板守卫）"; g["floor_guard"] = True
    if base_k == "I-2": g["note"] += "·R3 甲：CELL 臂 I-2 采样仅登记（S1：同温同采样 seed 同输入→调温件对 CELL 臂无差分效应）"
    G0[k] = g
    G0_sham[k] = dict(four_cond([a - b for a, b in zip(on, shm)], direction_ok(k, on, shm), TAU_NUM, tau_app), note="R7 甲：cell_on vs sham 登记位·不入合取")   # [队236 R7 甲]
    for s in CONTRAST_ARMS:
        if k in ("I-3", "I-4") and s == "B_T": faceA[s][k] = faceB[s][k] = {"verdict": "按构造不入（B-TΔNLL/I-3≡A0·修订件 §2.2）"}; continue
        if base_k == "I-2" and s not in I2_ONLY_ARMS: faceA[s][k] = faceB[s][k] = {"verdict": "不入（I-2 限调温臂 B-T／B-ALL·R3 甲·B-M／B-C 采样仅登记）"}; continue
        cv, a0 = I_of(s)[k], I_of("A0")[k]; diff = [a - b for a, b in zip(cv, a0)]
        faceA[s][k] = dict(four_cond(diff, direction_ok(k, cv, a0), TAU_NUM, tau_app), A_equiv=a_equiv(diff, BOUND[base_k], base_k in RATE_TYPE), note="面 A＝对照系态−A0（基线臂·甲读）·方向＝on＞off 有向差（R4）·A-等价判支并登（R10）")
        faceB[s][k] = dict(tost([a - b for a, b in zip(on, cv)], BOUND[base_k]), g0=G0[k]["verdict"], bound_src=BOUND_SRC[base_k])
if DRY and os.environ.get("PRCONTRAST_TEST_G0_PLACEHOLDER"):   # [队236·干跑验证 R1 甲「占位→未决」通路] 仅干跑可达·生产 0 触
    for k in G0: G0[k]["verdict"] = "占位候 τ（干跑测试注入·验证必要臂出口＝未决·非判死触发候选）"
Nec = {}
for s in CONTRAST_ARMS:
    k_arm = [k for k in IND if not (k in ("I-3", "I-4") and s == "B_T") and not (k.startswith("I-2") and (s not in I2_ONLY_ARMS or k != I2_MAIN))]   # [队236 R3 甲/R13] 合取指标集
    passed = [k for k in k_arm if G0[k]["verdict"].startswith("可观测")]            # [队236 R1 甲] 必要臂合取只收「可观测」
    held = [k for k in k_arm if G0[k]["verdict"].startswith("占位")]                 # [队236 R1 甲] 占位候 τ 单列→出口未决
    verdicts = {k: faceB[s][k]["verdict"] for k in passed}
    all_sep = bool(passed) and all(v.startswith("无显著分离") for v in verdicts.values()); any_und = any(v.startswith(("未决", "占位")) or "退化注" in v for v in verdicts.values())
    if held: nec_verdict = "未决（G0 含占位候 τ 位 %s·必要臂不判·R1 甲）" % held
    elif not passed: nec_verdict = "未决（通过 G0 的核心指标为空＝CELL 侧全部缺位·面 B 不判·修订件 §5.1）"
    elif all_sep: nec_verdict = "判死触发候选（全部无分离）"
    elif any_und: nec_verdict = "未决"
    else: nec_verdict = "分离（存活）"
    Nec[s] = {"arm_role": "合一主臂（判读以本臂为准）" if s == "B_ALL" else "子臂登记面（归因用·不单独触发判死·修订件 §2.1）", "indicators_in_conjunction": k_arm, "indicators_through_G0": passed, "g0_placeholder": held,
              "g0_not_through": {k: G0[k]["verdict"] for k in k_arm if k not in passed and k not in held}, "faceB": verdicts, "甲读·合取": nec_verdict,
              "乙读·I-1 单判": faceB[s]["I-1"]["verdict"] if "I-1" in passed else "不入（I-1 未过 G0·S12 乙读须先过 G0·主控钉定）",
              "note": "登记面·定谳归主控验收位〔A.45〕·G0 只收「可观测」入合取（R1 甲·占位→未决·0 写判死触发候选）"}'''
rep("R1/R2/R3/R4/R7/R10/R13/S12", OLD_LOOP, NEW_LOOP)
rep("R14/S3/S1/R9", 'stats = {"G0": G0, "faceA": faceA, "faceB": faceB, "necessary_arm": Nec, "bounds": BOUND, "bounds_src": BOUND_SRC, "tau_num": TAU_NUM, "tau_num_src": value_check["tau_num_src"],',
 'stats = {"G0": G0, "G0_cell_on_vs_sham": G0_sham, "faceA": faceA, "faceB": faceB, "necessary_arm": Nec, "bounds": BOUND, "bounds_src": BOUND_SRC, "tau_num": TAU_NUM, "tau_num_src": value_check["tau_num_src"],\n'
 '         "holm": value_check["holm"], "i1_extractor": I1_EXTRACTOR, "i2_main_temp": I2_MAIN, "tau_applies_to": sorted(TAU_APPLICABLE),\n'
 '         "s1_bt_equals_a0": {"samp": R["B_T"]["samp"] == R["A0"]["samp"], "greedy": R["B_T"]["greedy"] == R["A0"]["greedy"], "note": "S1 如实注：B-T 同 A0 行·无上下文·同温同采样 seed→调温件对 CELL／A0 态无差分效应"},\n'
 '         "seed_face": {"seed_invariant": SEED_INVARIANT, "seed_warning": SEED_WARNING, "semantics": "20 seed＝训练态指纹登记·读数取 k=0 训练态·采样 seed 逐探针固定 20261221+i（R9 甲）"},')
rep("R9", '"A0_seed_invariant": len(a0_sha_set) == 1, "A1_seed_invariant": len(a1_sha_set) == 1, "note": "[D10 甲读] 训练路径 0 随机数消费→训练态跨 seed 逐位相同直证面"}',
 '"A0_seed_invariant": len(a0_sha_set) == 1, "A1_seed_invariant": len(a1_sha_set) == 1, "seed_warning": SEED_WARNING, "note": "[D10 甲读] 训练路径 0 随机数消费→训练态跨 seed 逐位相同直证面·[队236 R9 甲] 不守恒＝出口警示（不 fail-loud）·读数取 k=0 训练态·采样 seed 逐探针固定"}')
rep("R9", 'log("RUN_DONE", json.dumps({s: Nec[s]["甲读·合取"] for s in CONTRAST_ARMS}, ensure_ascii=False) +',
 'log("RUN_DONE", json.dumps({s: Nec[s]["甲读·合取"] for s in CONTRAST_ARMS}, ensure_ascii=False) + (("｜" + SEED_WARNING) if SEED_WARNING else "") +')

s2 = s; mapping = []
for r, old, new in E:
    c = s2.count(old); assert c == 1, ("替换目标非唯一/缺位", r, c, old[:60])
    ln = s2[:s2.index(old)].count("\n") + 1; s2 = s2.replace(old, new); mapping.append({"R": r, "old_line_236ctx": ln, "old_head": old.splitlines()[0][:90], "new_head": new.splitlines()[0][:90], "delta_lines": new.count("\n") - old.count("\n")})
open(DST, "w", encoding="utf-8").write(s2)
json.dump({"base_sha16": "1db530c02a165689", "replacements": mapping}, open("/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7/win_rev236_20261221/r_mapping236.json", "w"), ensure_ascii=False, indent=1)
print("replacements", len(E)); print("sha256", hashlib.sha256(s2.encode()).hexdigest()); print("lines", s2.count("\n"))
