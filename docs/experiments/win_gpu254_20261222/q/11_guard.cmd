cd /root/autodl-tmp/runs && date '+T0 %F %T'
WD_ACTION=alarm WD_SEQ_MAX=0 GATE_ACTION=shutdown GATE_GRACE_S=900 GATE_PE_PATTERN='nl214_phantom2|run_pr_cell212_n20' bash ensure_watchstack_v2.sh; echo ENSURE_RC=$?
touch fuse/GPU_IDLE_GATE_DISARM.flag 2>/dev/null; rm -f fuse/GPU_IDLE_GATE_DISARM.flag fuse/FUSE_SHUTDOWN_REQUEST.flag; touch fuse/GPU_IDLE_GATE_ARMED.flag
sleep 3
ps -eo pid,lstart,args | grep -E "fuse_breaker|local_monitor|watchdog2|gpu_idle_gate" | grep -v grep | cut -c1-150
tail -n 2 fuse/gpu_idle_gate.log fuse/watchdog2.log fuse/ensure.log | cut -c1-200
mkdir -p /root/autodl-tmp/fire214_20261221/logs
