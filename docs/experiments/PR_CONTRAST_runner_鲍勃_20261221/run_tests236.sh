#!/bin/bash
# run_tests236.sh — 队236 修订 runner 干跑复测矩阵（CPU·0 GPU）·T1–T6b 同口径复跑＋T7–T9 新增＋纯函数单元核·rc 汇总 tests236/summary.txt（原 run_tests208.sh／tests/ 0 触）
cd "$(dirname "$0")"; R=run_pr_contrast236.py; RUNNER_SHA=$(sha256sum $R | cut -c1-16); mkdir -p tests236; : > tests236/summary.txt
echo "runner236_sha16=$RUNNER_SHA base208_sha16=$(sha256sum run_pr_contrast208.py | cut -c1-16)" | tee -a tests236/summary.txt
echo "dryrun_prereg_sha16=$(sha256sum 干跑预登记_PRCONTRAST236_干跑_20261221.md | cut -c1-16) mtime=$(stat -c %y 干跑预登记_PRCONTRAST236_干跑_20261221.md)" | tee -a tests236/summary.txt
echo "unit_pure rc=$(python3 tests236/unit_pure236.py > tests236/unit_pure236.log 2>&1; echo $?) $(tail -1 tests236/unit_pure236.log)" | tee -a tests236/summary.txt
mk(){ n=$1; rm -rf dryrun236/here_$n; cp -r dryrun236/work_contrast236 dryrun236/here_$n; cp dryrun236/$n.profile.json dryrun236/here_$n/profile.json; python3 - "$n" <<'PY'
import json,sys,os
n=sys.argv[1]; f='dryrun236/here_'+n+'/profile.json'; p=json.load(open(f)); p["prereg_dir"]=os.path.abspath('dryrun236/here_'+n+'/prereg'); json.dump(p,open(f,'w'),ensure_ascii=False,indent=1)
PY
}
t(){ n=$1; timeout 900 python3 $R > tests236/$n.log 2>&1; rc=$?; echo "$n rc=$rc $(rg -o 'RUN_DONE.{0,400}|\[fail-loud\].{0,160}' tests236/$n.log | tail -1)" | tee -a tests236/summary.txt; }
mk T1; PRCONTRAST_PROFILE=$PWD/dryrun236/here_T1/profile.json t T1_full_chain
mk T2; PRCONTRAST_PROFILE=$PWD/dryrun236/here_T2/profile.json t T2_tau_test_value
mk T3; PRCONTRAST_PROFILE=$PWD/dryrun236/here_T3/profile.json t T3_bad_pin_fail_loud
PRCONTRAST_PROFILE=$PWD/dryrun236/here_T1/profile.json t T4_exit_file_guard_rerun_T1dir
mk T5; PRCONTRAST_TEST_MUTATE_AT=3 PRCONTRAST_TEST_MUTATE_PIN=data_split.json PRCONTRAST_PROFILE=$PWD/dryrun236/here_T5/profile.json t T5_pin_drift
mk T6; PRCONTRAST_TEST_INTERRUPT_AT=15 PRCONTRAST_PROFILE=$PWD/dryrun236/here_T6/profile.json t T6_interrupt_abort
PRCONTRAST_PROFILE=$PWD/dryrun236/here_T6/profile.json t T6b_rerun_no_auth_D2_guard
mk T7; PRCONTRAST_TEST_G0_PLACEHOLDER=1 PRCONTRAST_PROFILE=$PWD/dryrun236/here_T7/profile.json t T7_g0_placeholder_to_undecided
mk T8; PRCONTRAST_PROFILE=$PWD/dryrun236/here_T8/profile.json t T8_tau_file_read
mk T9; PRCONTRAST_PROFILE=$PWD/dryrun236/here_T9/profile.json t T9_tau_file_bad_sha
python3 - <<'PY' | tee -a tests236/summary.txt
import json
for n in ("T1","T7","T8"):
    s=json.load(open("dryrun236/here_%s/readings/contrast_stats.json"%n)); v=json.load(open("dryrun236/here_%s/readings/data_split.json"%n))
    nec={a:s["necessary_arm"][a]["甲读·合取"][:60] for a in s["necessary_arm"]}
    print("post %s nec=%s death_trigger=%s tau_num=%s tau_src=%s passed=%s held=%s holm=%s"%(n,nec,any("判死触发候选" in x for x in nec.values()),v["tau_num"],v["tau_num_src"],s["necessary_arm"]["B_ALL"]["indicators_through_G0"],s["necessary_arm"]["B_ALL"]["g0_placeholder"],s["holm"][:24]))
    print("   G0 verdicts=%s"%{k:x["verdict"][:34] for k,x in s["G0"].items()})
    print("   faceA.B_ALL.I-1 A_equiv=%s | g0_on_vs_sham keys=%d | s1=%s | seed=%s"%(s["faceA"]["B_ALL"]["I-1"]["A_equiv"]["A_equiv"],len(s["G0_cell_on_vs_sham"]),s["s1_bt_equals_a0"]["samp"],s["seed_face"]["seed_invariant"]))
r=json.load(open("dryrun236/here_T1/readings/contrast_readings.json")); print("   T1 retrieval_detail=%s n_zero_hit=%s n_trunc=%s"%(r["retrieval_detail"]["en_para_00"],r["n_zero_hit"],r["n_trunc"]))
p=json.load(open("dryrun236/here_T8/readings/pin_conservation_log.json"))["attempts"][-1]; print("   T8 pin t0 keys=%s conserved=%s"%(sorted(p["t0"]),p["conserved"]))
PY
echo "post: T1 DONE=$(test -f dryrun236/here_T1/DONE && echo yes || echo no) T5 DONE=$(test -f dryrun236/here_T5/DONE && echo yes || echo no) T6 DONE=$(test -f dryrun236/here_T6/DONE && echo yes || echo no) T7 DONE=$(test -f dryrun236/here_T7/DONE && echo yes || echo no) T8 DONE=$(test -f dryrun236/here_T8/DONE && echo yes || echo no) T9 DONE=$(test -f dryrun236/here_T9/DONE && echo yes || echo no)" | tee -a tests236/summary.txt
