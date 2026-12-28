#!/usr/bin/env python3
"""recheck601.py — 队601 暗物质 I-2 甲径 候选 A（词面重合）复形/实现 有卡最小核验（真机·真 tokenizer·真词面）
smoke 口径：n=3 seed × g=5 r（r_grid/k/n/L/seed_rule 全沿生效域 prereg_land547 冻结键·0 改 0 调参）·0 重跑现行冻结集·0 改生效域。
取用件（只读·指纹门）：signal_gen588.py 8f83f6eda185de2a（候选 A 选取函数逐字调用）・dark_reg412_ledger.py 55a9ba3c39cd5eef（账本只读加载）・signal_gen547.py（生效域·仅取 build_prompt_template 信号文本 verbatim）。
候选 B（嵌入余弦）0 触主臂；候选 C（信号导出排列）仅作阴性/零假设对照随跑·如实列。模型权重 0 加载（候选 A 仅需 tokenizer）。
判读/判死门采认/候选序切换/生效/A.28 收敛判定归主控〔A.45〕·本件 0 定谳 0 判死 0 判生。
"""
import importlib.util, json, os, random, sys, time, hashlib, math
import torch
from transformers import AutoTokenizer
H0 = time.time(); ts = time.strftime("%Y-%m-%dT%H:%M:%S%z")
MD = sys.argv[1]; RD = sys.argv[2]
def sha16(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
def load(name, path, expect):
    got = sha16(path)
    if got != expect: print("FAIL-LOUD 指纹不符 %s %s != %s" % (name, got, expect)); sys.exit(91)
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
mf = {f: sha16(os.path.join(MD, f)) for f in ("model.safetensors", "tokenizer.json")}
if mf["model.safetensors"] != "f47f71177f32bcd1" or mf["tokenizer.json"] != "aeb13307a71acd8f":
    print("FAIL-LOUD 机内模型档指纹不符", mf); sys.exit(92)
sg = load("signal_gen588", os.path.join(RD, "signal_gen588.py"), "8f83f6eda185de2a")
reg = load("dark_reg412_ledger", os.path.join(RD, "dark_reg412_ledger.py"), "55a9ba3c39cd5eef")
s47 = load("signal_gen547", os.path.join(RD, "signal_gen547.py"), sys.argv[3])
pre = json.load(open(os.path.join(RD, "prereg_land547.json"), encoding="utf-8"))
L = int(pre["interface_I1_I2"]["L_formal"]); R = [float(x) for x in pre["r_grid"]]; B = int(pre["base_seed"])
SEEDS = [B + i for i in range(3)]
tk = AutoTokenizer.from_pretrained(MD)
special = set(tk.all_special_ids); pool = [i for i in range(len(tk)) if i not in special]
class RealTok(object):
    """候选 A 真机适配器：信号词面＝信号文本经真 tokenizer 切分的逐 token 词面；单位词面＝单位 token id 解码词面。"""
    def __init__(self, words): self.w = words
    def has_word(self, w): return True
    def id_word(self, t): return tk.decode([t], clean_up_tokenization_spaces=False)
out = {"ts": ts, "model_files": mf, "tokenizer_len": len(tk), "n_special": len(special), "pool_size": len(pool), "L": L, "seeds": SEEDS, "r_grid": R,
       "seeds_rule_check": SEEDS == [B + i for i in range(3)], "model_weight_loaded": False, "cuda_available": torch.cuda.is_available(),
       "transformers": __import__("transformers").__version__, "torch": torch.__version__}
led = reg.Ledger(os.path.join(RD, "reg_ledger601.jsonl"), "recheck601")
sg.pin("prompt_text")
rows = []
for s in SEEDS:
    tokens = sorted(random.Random("tok|%d" % s).sample(pool, L)); units = ["pos:%d" % i for i in range(L)]
    for r in R:
        k = reg.k_of(r, L); rnd, _ = reg.select_random(units, k, s); pair = "p601-%d-%02d" % (s, int(round(r * 100)))
        sig = s47.build_prompt_template("prompt_text", r, k)              # 生效域信号模板 verbatim（R4 甲读）
        ids = tk(sig, add_special_tokens=False).input_ids; words = [tk.decode([i], clean_up_tokenization_spaces=False) for i in ids]
        tok = RealTok(words)
        sig_id_set = set(ids); score_id = [sum(1 for i in ids if i == t) for t in tokens]
        res = {}
        for c in ("A_lex", "C_perm"):
            pid = "%s-%s" % (pair, c)
            pick, ev = sg.select_induced_real(units, k, sig, tokens, tok, c)
            pick2, _ = sg.select_induced_real(units, k, sig, tokens, tok, c)
            reg.init_scope(led, pid, pair, units, ts)
            reg.write_state(led, pid, pair, units, k, r, {"rule": "induced", "units": pick, "evidence": ev}, ts)
            st = reg.replay_state(led, pid, units); reg.access_scan(led, pid, 1, [u for u in units if u not in pick], st)
            a = reg.check_arm_a(led, pid, units); b1 = reg.check_b1(led, pid)
            pos = [int(u[4:]) for u in pick]
            res[c] = {"pick": pick, "ev": ev, "same_as_random": pick == rnd, "det_repeat": pick2 == pick, "a_ok": abs(a["r_count"] * a["N"] - a["k"]) < 1e-12,
                      "b1_ok": bool(b1["b1_ok"]), "hit_positions": [i for i, p in enumerate(pos) if (score_id[p] if c == "A_lex" else 0) > 0]}
        # 候选 A 词面分（与 select_lex 同式·用于 tie/边界诊断·逐 pair 机械计数）
        score = {u: sum(1 for w in words if w == tok.id_word(tokens[i])) for i, u in enumerate(units)}
        srt = sorted(score.values(), reverse=True); kth = srt[k - 1]
        evA = res["A_lex"]["ev"]
        rows.append({"pair": pair, "seed": s, "r": r, "k": k, "signal_text": sig, "signal_sha16": sg.sha16(sig), "signal_n_ids": len(ids), "signal_n_unique_ids": len(sig_id_set),
                     "random": rnd,
                     "A": {"pick": res["A_lex"]["pick"], "select_sha16": evA["select_sha16"], "lex_words": evA["lex_words"], "lex_hit_total_surface": evA["lex_hit_total"],
                           "lex_hit_total_idlevel": int(sum(score_id)), "empty_hit_fallback": evA["empty_hit_fallback"], "same_as_random": res["A_lex"]["same_as_random"],
                           "det_repeat": res["A_lex"]["det_repeat"], "a_ok": res["A_lex"]["a_ok"], "b1_ok": res["A_lex"]["b1_ok"],
                           "tie_at_k": int(sum(1 for v in srt if v == kth)), "max_score": srt[0],
                           "unit_surface_in_signal": [i for i, t in enumerate(tokens) if tok.id_word(t) in words]},
                     "C": {"pick": res["C_perm"]["pick"], "select_sha16": res["C_perm"]["ev"]["select_sha16"], "same_as_random": res["C_perm"]["same_as_random"],
                           "det_repeat": res["C_perm"]["det_repeat"], "a_ok": res["C_perm"]["a_ok"], "b1_ok": res["C_perm"]["b1_ok"]},
                     "A_eq_C": res["A_lex"]["pick"] == res["C_perm"]["pick"]})
# guard 直证
g = {}; sg.reset_pin()
try: sg.select_induced_real(units, 2, sig, tokens, tok, "A_lex"); g["unpinned_nondry"] = "NO_RAISE"
except sg.R4Unpinned: g["unpinned_nondry"] = "R4Unpinned"
_, e = sg.select_induced_real(units, 2, sig, tokens, tok, "A_lex", dryrun=True); g["unpinned_dry_synthetic"] = e["synthetic"]
sg.pin("prompt_text"); _, e = sg.select_induced_real(units, 2, sig, tokens, tok, "A_lex"); g["pinned_nondry_synthetic"] = e["synthetic"]
try: sg.select_induced_real(units, 2, sig, tokens, tok, "D_x"); g["unknown_cand"] = "NO_RAISE"
except ValueError: g["unknown_cand"] = "ValueError"
# 汇总（机械计数·0 判读）
A = [x["A"] for x in rows]; n = len(rows)
summ = {"pairs": n, "A_hit_pairs": sum(1 for a in A if not a["empty_hit_fallback"]), "A_empty_hit_pairs": sum(1 for a in A if a["empty_hit_fallback"]),
        "A_empty_hit_rate": round(sum(1 for a in A if a["empty_hit_fallback"]) / n, 4),
        "A_diff_from_random": sum(1 for a in A if not a["same_as_random"]), "A_same_as_random": sum(1 for a in A if a["same_as_random"]),
        "A_det_repeat": sum(1 for a in A if a["det_repeat"]), "A_a_ok": sum(1 for a in A if a["a_ok"]), "A_b1_ok": sum(1 for a in A if a["b1_ok"]),
        "C_diff_from_random": sum(1 for x in rows if not x["C"]["same_as_random"]), "C_det_repeat": sum(1 for x in rows if x["C"]["det_repeat"]),
        "A_eq_C_pairs": sum(1 for x in rows if x["A_eq_C"]), "A_eq_C_in_empty_hit": sum(1 for x in rows if x["A_eq_C"] and x["A"]["empty_hit_fallback"]),
        "A_eq_C_in_hit": sum(1 for x in rows if x["A_eq_C"] and not x["A"]["empty_hit_fallback"]),
        "random_coincide_prob": {str(k): round(1.0 / math.comb(L, k), 6) for k in sorted({x["k"] for x in rows})},
        "lex_hit_total_surface_sum": sum(a["lex_hit_total_surface"] for a in A), "lex_hit_total_idlevel_sum": sum(a["lex_hit_total_idlevel"] for a in A),
        "signal_n_ids_set": sorted({x["signal_n_ids"] for x in rows}), "unit_surface_in_signal_pairs": sum(1 for a in A if a["unit_surface_in_signal"]),
        "ledger_rows": led.seq}
per_r = {}
for x in rows:
    d = per_r.setdefault(str(x["r"]), {"pairs": 0, "hit_pairs": 0, "select_sha": set(), "diff_rand": 0, "eff": 0, "tie_at_k_gt1": 0})
    d["pairs"] += 1; d["hit_pairs"] += int(not x["A"]["empty_hit_fallback"]); d["select_sha"].add(x["A"]["select_sha16"])
    d["diff_rand"] += int(not x["A"]["same_as_random"]); d["eff"] += int((not x["A"]["empty_hit_fallback"]) and (not x["A"]["same_as_random"]))
    d["tie_at_k_gt1"] += int(x["A"]["tie_at_k"] > 1)
for d in per_r.values(): d["unique_induced_select"] = len(d["select_sha"]); del d["select_sha"]
summ["per_r"] = per_r
summ["unique_induced_select_total"] = len({a["select_sha16"] for a in A})
summ["effective_n_pairs"] = sum(d["eff"] for d in per_r.values())
summ["effective_n_strata"] = sum(1 for d in per_r.values() if d["eff"] > 0)
# 跨 r 嵌套（同 seed·A 选取是否随 k 单调嵌套）
nest = 0; nest_tot = 0
for s in SEEDS:
    prev = None
    for x in sorted([x for x in rows if x["seed"] == s], key=lambda z: z["k"]):
        cur = set(x["A"]["pick"])
        if prev is not None: nest_tot += 1; nest += int(prev <= cur)
        prev = cur
summ["cross_r_nested"] = "%d/%d" % (nest, nest_tot)
# 泄漏核：信号文本不得含暗位（pos:N）或随机臂/诱导臂单位串
sig_all = {x["signal_text"] for x in rows}
summ["leakage_flag"] = bool(any(("pos:" in t) for t in sig_all) or any(any(u in x["signal_text"] for u in x["random"] + x["A"]["pick"]) for x in rows))
summ["signal_texts_distinct"] = len(sig_all)
summ["guard"] = g
# F1 可判性形式诊断（0 模型层结论）
summ["zero_var_formal"] = {"induced_select_const_across_seeds_per_r": {r: d["unique_induced_select"] == 1 for r, d in per_r.items()},
                           "note": "形式输出：某 r 诱导选取跨 seed 恒同＝该 r 诱导臂零方差（伪重复）·非 F1 结论"}
summ["wall_s"] = round(time.time() - H0, 3)
out["summary"] = summ
json.dump(rows, open(os.path.join(RD, "pairs601.json"), "w"), ensure_ascii=False, indent=0)
json.dump(out, open(os.path.join(RD, "recheck601_out.json"), "w"), ensure_ascii=False, indent=1)
json.dump({"state_write_select_first": led.rows("state_write")[0]["select"]}, open(os.path.join(RD, "evidence_sample601.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
print("SAMPLE_EVIDENCE", json.dumps(led.rows("state_write")[0]["select"], ensure_ascii=False, sort_keys=True))
print("ACCESS_ADMITTED_TRUE", sum(1 for x in led.rows("access") if x.get("admitted") is True), "ACCESS_ROWS", len(led.rows("access")))
