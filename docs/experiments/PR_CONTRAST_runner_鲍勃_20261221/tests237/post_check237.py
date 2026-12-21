# -*- coding: utf-8 -*-
"""post_check237.py — 队237 干跑矩阵后检（判点 J1–J6 机械核）·[修正·席侧自错] 台账末事件取「exit」事件（首稿取末行·T10 D2 守卫向 T4 目录追加 blocked 事件后 KeyError·矩阵本体 0 重跑·本件＝run_tests237.sh 后检段同文）"""
import json,os,hashlib
H=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
def J(p): return json.load(open(p,encoding='utf-8'))
for n in ("T1","T2","T12","T6"):
    b="dryrun237/here_%s/"%n; s=J(b+"readings/contrast_stats.json"); pj=J(b+"readings/budget_projection.json")
    nec={a:s["necessary_arm"][a]["甲读·合取"][:60] for a in s["necessary_arm"]}
    print("post %s nec=%s death_trigger=%s"%(n,nec,any("判死触发候选" in x for x in nec.values())))
    print("   G0 verdicts=%s"%{k:x["verdict"][:34] for k,x in s["G0"].items()})
    print("   projection: times=%s overrun=%s mid_run_stop=%s extrap=%s"%(pj["state_times_s"],pj["overrun"],pj["mid_run_stop"],{k:v for k,v in (pj["extrapolation"] or {}).items() if k.startswith("projected") or k.startswith("extrapolated")}))
    sd=b+"readings/states/"; m=J(sd+"states_MANIFEST.json"); ok=sum(1 for f,h in m["files"].items() if H(sd+f)==h)
    print("   states: n=%d manifest_ok=%d/%d B_T_nll_none=%s"%(len(m["files"]),ok,len(m["files"]),all(v is None for v in J(sd+"state_B_T.json")["read"]["nll"]) if os.path.exists(sd+"state_B_T.json") else "n/a"))
    if n=="T1":
        r=J(b+"readings/contrast_readings.json"); print("   T1 states_manifest key=%s | s1=%s | seed=%s | A_equiv(B_ALL,I-1)=%s"%(bool(r.get("states_manifest")),s["s1_bt_equals_a0"]["samp"],s["seed_face"]["seed_invariant"],s["faceA"]["B_ALL"]["I-1"]["A_equiv"]["A_equiv"]))
for n in ("T4","T5"):
    b="dryrun237/here_%s/"%n; ev=[e for e in (json.loads(l) for l in open(b+"run_ledger.jsonl") if l.strip()) if e["event"]=="exit"]; bl=J(b+"readings/budget_log.json"); pc=J(b+"readings/pin_conservation_log.json")["attempts"][-1]
    sd=b+"readings/states/"; m=J(sd+"states_MANIFEST.json"); ok=sum(1 for f,h in m["files"].items() if H(sd+f)==h)
    print("post %s exit_event=%s | budget_log status=%s reason=%s states_on_disk=%s | pin_t1=%s conserved=%s | states=%d manifest_ok=%d DONE=%s"%(n,{k:ev[-1][k] for k in ("event","status","reason","exit_reason")},bl["status"],bl["abort_reason"][:30],bl["states_on_disk"],"t1" in pc,pc["conserved"],len(m["files"]),ok,os.path.exists(b+"DONE")))
lg=open("dryrun237/here_T2/readings/run_log.txt",encoding="utf-8").read().split("\n")
print("T2 run_log 规划面越界行=%s | 中止行（硬帽到/wall>）=%s"%([l[21:80] for l in lg if "[规划面] 已越" in l],[l for l in lg if "开机窗硬帽到" in l or "wall>" in l]))
p=json.load(open("dryrun237/here_T6/readings/pin_conservation_log.json"))["attempts"][-1]; print("   T6 pin t0 has tau_src_file=%s conserved=%s"%("tau_src_file" in p["t0"],p["conserved"]))