#!/bin/bash
# run_tests208.sh — 队208 干跑测试矩阵（CPU·0 GPU）·各测试独立 HERE·rc 汇总 tests/summary.txt·单次超时闸 900 s（队175/181 run_tests 形制沿）
cd "$(dirname "$0")"; R=run_pr_contrast208.py; RUNNER_SHA=$(sha256sum $R | cut -c1-16); : > tests/summary.txt
echo "runner_sha16=$RUNNER_SHA" | tee -a tests/summary.txt
echo "dryrun_prereg_sha16=$(sha256sum 干跑预登记_PRCONTRAST208_干跑_20261221.md | cut -c1-16) mtime=$(stat -c %y 干跑预登记_PRCONTRAST208_干跑_20261221.md)" | tee -a tests/summary.txt
mk(){ n=$1; rm -rf dryrun/here_$n; cp -r dryrun/work_contrast208 dryrun/here_$n; cp dryrun/$n.profile.json dryrun/here_$n/profile.json; python3 - "$n" <<'PY'
import json,sys,os
n=sys.argv[1]; f='dryrun/here_'+n+'/profile.json'; p=json.load(open(f)); p["prereg_dir"]=os.path.abspath('dryrun/here_'+n+'/prereg'); json.dump(p,open(f,'w'),ensure_ascii=False,indent=1)   # [修正] prereg_dir 指向各测试独立副本（首版沿模板共享→T5 漂移污染模板·队181 T8 同教训）
PY
}
t(){ n=$1; timeout 900 python3 $R > tests/$n.log 2>&1; rc=$?; echo "$n rc=$rc $(rg -o 'RUN_DONE|\[fail-loud\].{0,160}' tests/$n.log | tail -1)" | tee -a tests/summary.txt; }
mk T1; PRCONTRAST_PROFILE=$PWD/dryrun/here_T1/profile.json t T1_full_chain
mk T2; PRCONTRAST_PROFILE=$PWD/dryrun/here_T2/profile.json t T2_tau_test_value
mk T3; PRCONTRAST_PROFILE=$PWD/dryrun/here_T3/profile.json t T3_bad_pin_fail_loud
PRCONTRAST_PROFILE=$PWD/dryrun/here_T1/profile.json t T4_exit_file_guard_rerun_T1dir
mk T5; PRCONTRAST_TEST_MUTATE_AT=3 PRCONTRAST_TEST_MUTATE_PIN=data_split.json PRCONTRAST_PROFILE=$PWD/dryrun/here_T5/profile.json t T5_pin_drift
mk T6; PRCONTRAST_TEST_INTERRUPT_AT=15 PRCONTRAST_PROFILE=$PWD/dryrun/here_T6/profile.json t T6_interrupt_abort
PRCONTRAST_PROFILE=$PWD/dryrun/here_T6/profile.json t T6b_rerun_no_auth_D2_guard
cp dryrun/work_contrast208/prereg/data_split.json dryrun/work_contrast208/prereg/data_split.json.tmp && rm dryrun/work_contrast208/prereg/data_split.json.tmp
echo "post: T1 DONE=$(test -f dryrun/here_T1/DONE && echo yes || echo no) T5 DONE=$(test -f dryrun/here_T5/DONE && echo yes || echo no) T6 DONE=$(test -f dryrun/here_T6/DONE && echo yes || echo no)" | tee -a tests/summary.txt
tail -1 dryrun/here_T6/run_ledger.jsonl | cut -c1-200 | tee -a tests/summary.txt
