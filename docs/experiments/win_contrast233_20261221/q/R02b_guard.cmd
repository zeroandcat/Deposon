sh
R=/root/autodl-tmp/runs; cd $R
echo DATE2 $(date "+%F %T")
echo DATE $(date '+%F %T')
echo PRE_LEGS; ps -eo pid,lstart,args | grep -E '[f]use_breaker|[l]ocal_monitor|[w]atchdog2|[g]pu_idle_gate|[w]d_machine|[w]d_chain' | cut -c1-140
WD_ACTION=alarm WD_SEQ_MAX=0 GATE_ACTION=shutdown GATE_GRACE_S=900 GATE_PE_PATTERN='run_pr_contrast236' bash ensure_watchstack_v2.sh 2>&1 | tail -8; echo ENSURE_RC=$?
sleep 3
echo POST_LEGS; ps -eo pid,lstart,args | grep -E '[f]use_breaker|[l]ocal_monitor|[w]atchdog2|[g]pu_idle_gate' | cut -c1-150
ls fuse | grep -E 'ARMED|DISARM|ALERT|FAILED|REQUEST'
tail -n 1 fuse/gpu_idle_gate.log | cut -c1-220
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
