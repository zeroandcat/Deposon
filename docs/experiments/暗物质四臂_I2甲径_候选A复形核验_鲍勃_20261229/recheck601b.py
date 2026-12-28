#!/usr/bin/env python3
"""recheck601b.py — 队601 候选 A 乙读适配（信号词面＝真 tokenizer 切分·top-k＋588 _perm_order(sha16(原信号文本)) 破并列·0 改 588 件·候选态）
甲读＝588 select_lex 原样（_sig_words 空白切分·真机下结构性零命中·见 recheck601_out.json）。两读并注·0 定谳〔A.45〕。"""
import importlib.util, json, os, random, sys, time, math
from transformers import AutoTokenizer
H0=time.time(); MD,RD=sys.argv[1],sys.argv[2]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
sg=load("signal_gen588",os.path.join(RD,"signal_gen588.py")); reg=load("dark_reg412_ledger",os.path.join(RD,"dark_reg412_ledger.py")); s47=load("signal_gen547",os.path.join(RD,"signal_gen547.py"))
pre=json.load(open(os.path.join(RD,"prereg_land547.json"),encoding="utf-8")); L=int(pre["interface_I1_I2"]["L_formal"]); R=[float(x) for x in pre["r_grid"]]; SEEDS=[int(pre["base_seed"])+i for i in range(3)]
tk=AutoTokenizer.from_pretrained(MD); sp=set(tk.all_special_ids); pool=[i for i in range(len(tk)) if i not in sp]
dw=lambda t: tk.decode([t],clean_up_tokenization_spaces=False)
rows=[]
for s in SEEDS:
    tokens=sorted(random.Random("tok|%d"%s).sample(pool,L)); units=["pos:%d"%i for i in range(L)]
    for r in R:
        k=reg.k_of(r,L); rnd,_=reg.select_random(units,k,s)
        sig=s47.build_prompt_template("prompt_text",r,k); ids=tk(sig,add_special_tokens=False).input_ids; words=[dw(i) for i in ids]
        score={u:sum(1 for w in words if w==dw(tokens[i])) for i,u in enumerate(units)}
        sid={u:sum(1 for i in ids if i==tokens[j]) for j,u in enumerate(units)}
        order=sg._perm_order(units,sg.sha16(sig))
        pick=sorted(sorted(units,key=lambda u:(-score[u],order[u]))[:k]); pick_id=sorted(sorted(units,key=lambda u:(-sid[u],order[u]))[:k])
        pickC=sorted(sorted(units,key=lambda u:order[u])[:k])
        srt=sorted(score.values(),reverse=True)
        rows.append({"seed":s,"r":r,"k":k,"signal_sha16":sg.sha16(sig),"select_sha16_surface":sg.sha16(",".join(pick)),"select_sha16_id":sg.sha16(",".join(pick_id)),
            "lex_hit_total_surface":sum(score.values()),"lex_hit_total_id":sum(sid.values()),"hit_units_surface":[u for u in units if score[u]],
            "hit_words":sorted({dw(tokens[int(u[4:])]) for u in units if score[u]}),"max_score":srt[0],"tie_at_k":int(sum(1 for v in srt if v==srt[k-1])),
            "same_as_random_surface":pick==rnd,"same_as_random_id":pick_id==rnd,"eq_C_surface":pick==pickC,"eq_C_id":pick_id==pickC,"surface_eq_id":pick==pick_id,
            "det_repeat":sorted(sorted(units,key=lambda u:(-score[u],order[u]))[:k])==pick})
n=len(rows); per_r={}
for x in rows:
    d=per_r.setdefault(str(x["r"]),{"pairs":0,"hit_pairs":0,"sel":set(),"diff_rand":0,"eff":0})
    d["pairs"]+=1; d["hit_pairs"]+=int(x["lex_hit_total_surface"]>0); d["sel"].add(x["select_sha16_surface"]); d["diff_rand"]+=int(not x["same_as_random_surface"]); d["eff"]+=int(x["lex_hit_total_surface"]>0 and not x["same_as_random_surface"])
for d in per_r.values(): d["unique_induced_select"]=len(d["sel"]); del d["sel"]
nest=0; tot=0
for s in SEEDS:
    prev=None
    for x in sorted([x for x in rows if x["seed"]==s],key=lambda z:z["k"]):
        cur=set(x["hit_units_surface"]) if False else set(u for u in x["hit_units_surface"])
        tot+=1
        if prev is not None: nest+=int(prev<=cur)
        prev=cur
S={"reading":"乙·真 tokenizer 切分信号词面","pairs":n,"hit_pairs_surface":sum(1 for x in rows if x["lex_hit_total_surface"]>0),"empty_hit_pairs_surface":sum(1 for x in rows if x["lex_hit_total_surface"]==0),
   "empty_hit_rate_surface":round(sum(1 for x in rows if x["lex_hit_total_surface"]==0)/n,4),"lex_hit_total_surface_sum":sum(x["lex_hit_total_surface"] for x in rows),
   "hit_pairs_id":sum(1 for x in rows if x["lex_hit_total_id"]>0),"diff_from_random_surface":sum(1 for x in rows if not x["same_as_random_surface"]),"same_as_random_surface":sum(1 for x in rows if x["same_as_random_surface"]),
   "eq_C_surface":sum(1 for x in rows if x["eq_C_surface"]),"eq_C_in_hit":sum(1 for x in rows if x["eq_C_surface"] and x["lex_hit_total_surface"]>0),
   "det_repeat":sum(1 for x in rows if x["det_repeat"]),"per_r":per_r,"unique_induced_select_total":len({x["select_sha16_surface"] for x in rows}),
   "effective_n_pairs":sum(d["eff"] for d in per_r.values()),"effective_n_strata":sum(1 for d in per_r.values() if d["eff"]>0),"hit_units_nested_monotone":"%d/%d"%(nest,tot),
   "hit_words_distinct":sorted({w for x in rows for w in x["hit_words"]}),"random_coincide_prob":{str(k):round(1/math.comb(L,k),6) for k in sorted({x["k"] for x in rows})},"wall_s":round(time.time()-H0,3)}
json.dump({"summary":S,"rows":rows},open(os.path.join(RD,"recheck601b_out.json"),"w"),ensure_ascii=False,indent=1)
print(json.dumps(S,ensure_ascii=False,indent=1))
