F=/root/autodl-tmp/fire430_20261225; mkdir -p "$F"
P1=$(date -d "$(ps -o lstart= -p 1)" +%s); NOW=$(date +%s); IDLE=$((NOW-P1))
{ echo "队430 空转门登记（PID1 起算〔A.59/A.60〕）"; echo "ts=$(date '+%F %T %z')"; echo "pid1=$(ps -o lstart= -p 1)"; echo "idle_consumed_s=$IDLE gate_s=7200 over_s=$((IDLE-7200))"; echo "verdict=IDLE_GATE_EXCEEDED → 0 点火 0 上盘 0 取用"; echo "429 包在机位=/root/autodl-tmp/exp_g3_318/运行器修订候选_队429_鲍勃_20261225 缺位（0 上盘·门先于上盘）"; } > "$F/idle_gate_blocked.txt"
cat "$F/idle_gate_blocked.txt"
echo "PYPROC=$(ps -eo cmd | grep -E 'run_c[0-9]|run_via|chain[0-9]' | grep -v grep | wc -l)"
echo "SMI_END $(date +%T) $(nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader)"
df -B1 /root/autodl-tmp | tail -1
echo "PRE_SHUTDOWN $(date '+%F %T')"; sync; echo "$(date '+%F %T')" > "$F/shutdown_ts.txt"; sync
nohup bash -c 'sleep 1; bash /usr/bin/shutdown' >/dev/null 2>&1 &
echo "SHUTDOWN_ISSUED $(date '+%F %T')"
