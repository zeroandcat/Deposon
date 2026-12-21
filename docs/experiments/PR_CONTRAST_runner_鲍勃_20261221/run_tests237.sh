#!/bin/bash
# run_tests237.sh — 队237 修订Ⅲ runner 干跑矩阵（CPU·0 GPU）·T1–T12（判点＝干跑预登记_PRCONTRAST237 J1–J7）·rc 汇总 tests237/summary.txt（原 run_tests236.sh／tests236/ 0 触）
cd "$(dirname "$0")"; R=run_pr_contrast237.py; RUNNER_SHA=$(sha256sum $R | cut -c1-16); mkdir -p tests237; : > tests237/summary.txt
echo "runner237_sha16=$RUNNER_SHA base236_sha16=$(sha256sum run_pr_contrast236.py | cut -c1-16) python=$(python3 --version 2>&1)" | tee -a tests237/summary.txt
echo "dryrun_prereg_sha16=$(sha256sum 干跑预登记_PRCONTRAST237_干跑_20261221.md | cut -c1-16) mtime=$(stat -c %y 干跑预登记_PRCONTRAST237_干跑_20261221.md)" | tee -a tests237/summary.txt
echo "unit_pure rc=$(python3 tests237/unit_pure237.py > tests237/unit_pure237.log 2>&1; echo $?) $(tail -1 tests237/unit_pure237.log)" | tee -a tests237/summary.txt
mk(){ n=$1; rm -rf dryrun237/here_$n; cp -r dryrun237/work_contrast237 dryrun237/here_$n; cp dryrun237/$n.profile.json dryrun237/here_$n/profile.json; python3 - "$n" <<'PY'
import json,sys,os
n=sys.argv[1]; f='dryrun237/here_'+n+'/profile.json'; p=json.load(open(f)); p["prereg_dir"]=os.path.abspath('dryrun237/here_'+n+'/prereg'); json.dump(p,open(f,'w'),ensure_ascii=False,indent=1)
PY
}
t(){ n=$1; timeout 900 python3 $R > tests237/$n.log 2>&1; rc=$?; echo "$n rc=$rc $(rg -o 'RUN_DONE.{0,300}|\[fail-loud\].{0,160}' tests237/$n.log | tail -1)" | tee -a tests237/summary.txt; }
# 信号路径：后台起 runner→待首个逐态件落盘（states/state_base.json）即送达信号→等进程退出→记 rc 与出口件
sig(){ n=$1; sig=$2; mk $n; PRCONTRAST_PROFILE=$PWD/dryrun237/here_$n/profile.json python3 $R > tests237/$n.log 2>&1 & pid=$!
  for i in $(seq 1 600); do test -f dryrun237/here_$n/readings/states/state_base.json && break; sleep 0.2; done; sleep 0.3
  kill -$sig $pid; t0=$(date +%s); while kill -0 $pid 2>/dev/null && [ $(( $(date +%s) - t0 )) -lt 60 ]; do sleep 0.2; done
  wait $pid; rc=$?; echo "$n sig=$sig rc=$rc states_at_signal=$(ls dryrun237/here_$n/readings/states/ 2>/dev/null | rg -c '^state_') exit=$(tail -1 dryrun237/here_$n/run_ledger.jsonl | cut -c1-200)" | tee -a tests237/summary.txt; }
mk T1; PRCONTRAST_PROFILE=$PWD/dryrun237/here_T1/profile.json t T1_full_chain
mk T2; PRCONTRAST_PROFILE=$PWD/dryrun237/here_T2/profile.json t T2_budget_overrun_no_stop
mk T3; PRCONTRAST_PROFILE=$PWD/dryrun237/here_T3/profile.json t T3_bad_pin_fail_loud
sig T4 TERM
sig T5 INT
mk T6; PRCONTRAST_PROFILE=$PWD/dryrun237/here_T6/profile.json t T6_tau_file_read
mk T7; PRCONTRAST_PROFILE=$PWD/dryrun237/here_T7/profile.json t T7_tau_file_bad_sha
mk T8; PRCONTRAST_TEST_MUTATE_AT=3 PRCONTRAST_TEST_MUTATE_PIN=data_split.json PRCONTRAST_PROFILE=$PWD/dryrun237/here_T8/profile.json t T8_pin_drift
PRCONTRAST_PROFILE=$PWD/dryrun237/here_T1/profile.json t T9_exit_file_guard_rerun_T1dir
PRCONTRAST_PROFILE=$PWD/dryrun237/here_T4/profile.json t T10_rerun_after_signal_no_auth_D2_guard
mk T11; PRCONTRAST_TEST_INTERRUPT_AT=12 PRCONTRAST_PROFILE=$PWD/dryrun237/here_T11/profile.json t T11_interrupt_main_abort
mk T12; PRCONTRAST_TEST_G0_PLACEHOLDER=1 PRCONTRAST_PROFILE=$PWD/dryrun237/here_T12/profile.json t T12_g0_placeholder_to_undecided
python3 tests237/post_check237.py | tee -a tests237/summary.txt
echo "post: DONE flags T1=$(test -f dryrun237/here_T1/DONE && echo yes || echo no) T2=$(test -f dryrun237/here_T2/DONE && echo yes || echo no) T4=$(test -f dryrun237/here_T4/DONE && echo yes || echo no) T5=$(test -f dryrun237/here_T5/DONE && echo yes || echo no) T6=$(test -f dryrun237/here_T6/DONE && echo yes || echo no) T12=$(test -f dryrun237/here_T12/DONE && echo yes || echo no)" | tee -a tests237/summary.txt
echo "df_after=$(df -h / | tail -1)" | tee -a tests237/summary.txt
