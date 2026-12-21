#!/usr/bin/env python3
"""validator wrapper — 0 改候选脚本·import judge() 径·仅序列化机械转换（Fraction→num/den 字符串·tuple→list）。
红线：候选文件 0 触·校验逻辑全由候选本体执行·wrapper 不增删任何判据。"""
import sys, json, importlib.util
from fractions import Fraction
V=sys.argv[1]; OUT=sys.argv[2]
spec=importlib.util.spec_from_file_location("cand_validator", V)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
R="/home/z/my-project/experiments/17068读数拉回_鲍勃_20261201/cg4b5_night_1201"
pk={k:json.load(open(f"{R}/arm{k}/reading_pkg_{k}.json",encoding="utf-8")) for k in ("A","B","C")}
rep=mod.judge(pk)  # 候选本体全量校验逻辑
def conv(o):
    if isinstance(o,Fraction): return f"{o.numerator}/{o.denominator}"
    if isinstance(o,tuple): return [conv(x) for x in o]
    if isinstance(o,dict): return {k:conv(v) for k,v in o.items()}
    if isinstance(o,list): return [conv(x) for x in o]
    return o
json.dump(conv(rep), open(OUT,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("criteria_v3_reading_validator(wrapper import 径·0 改候选) ·", "可判读" if rep["judgable"] else "校验不过·不判读")
for k,v in rep["failures"].items():
    for x in v: print(f"  FAIL[{k}] {x}")
for k in ("judgable","n_A","n_C","hits_A","hits_C","diff","band_exact","gate_pass","paired_cells","test","p_exact","p_decimal","alpha","distinguishable","label","G-A3","G-C1","G-B","dual_binding_visible_A","face3_structural_A","negative_result_form","F4_note"):
    if k in rep: print(f"  {k} = {json.dumps(conv(rep[k]),ensure_ascii=False)}")
sys.exit(0 if rep["judgable"] else 1)
