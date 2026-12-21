sh
H=/root/autodl-tmp/work_contrast198; D=/root/autodl-tmp/contrast233_20261221
date '+%F %T'; ps -o pid,stat,etime,args -p 4203 | cut -c1-100
kill -TERM 4203; echo TERM_RC=$?
for i in $(seq 1 20); do ps -p 4203 >/dev/null 2>&1 || break; sleep 2; done
if ps -p 4203 >/dev/null 2>&1; then echo STILL_AFTER_TERM; kill -KILL 4203; echo KILL_RC=$?; sleep 2; fi
ps -p 4203 >/dev/null 2>&1 && echo STILL_RUNNING || echo PROC_GONE
echo LEDGER_LINES $(wc -l < $H/run_ledger.jsonl); ls $H/readings | tr '\n' ' '; echo
echo LOGTAIL; tail -n 3 $D/fire233.log | cut -c1-200
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
cd /root/autodl-tmp && tar czf $D/contrast233_pull_final.tgz work_contrast198 contrast233_20261221/fire233.log contrast233_20261221/profile233.json contrast233_20261221/preflight233.py contrast233_20261221/contrast233_pull.tgz && sha256sum $D/contrast233_pull_final.tgz | cut -c1-16,65-
ps -eo pid,etime,args | grep -E '[r]un_pr|[p]ython3 ' | cut -c1-100
