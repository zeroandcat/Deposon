#!/bin/bash
# ab1b1_waiter_m1_20261207.sh — AB1-B1 补臂排队器（承 ab1_waiter 体例·鲍勃-实验分析师·2026-12-07）
# busy 面＝fa5_run/deepen_r33/run_chain_fa5 词面＋GPU 双样空载阈值 2000MiB（间隔 30s）·12h 上界弃点
# 0 触在航链 0 电源动作（点火动作=调 B1 链脚本·链内自带保险）
set -u
RUNS=/root/autodl-tmp/runs
LOG=$RUNS/ab1b1_waiter_20261207.log
ts(){ date '+%F %T.%3N'; }
log(){ echo "[$(ts)] $*" >> "$LOG"; }
MAX_WAIT=43200
START=$(date +%s)
log "WAITER-START ab1b1 pid=$$ queue=FA2(fa5_run 五臂扩臂·前队)→AB1-B1补臂 max_wait=43200s busy面=fa5_run/deepen_r33/run_chain_fa5词面+GPU双样≥2000MiB ts=$(date '+%F %T.%3N')"
while true; do
  NOW=$(date +%s)
  if [ $((NOW-START)) -ge $MAX_WAIT ]; then log "WAITER-TIMEOUT 12h 上界弃点（0 点火·留痕候下窗）"; exit 12; fi
  if ps aux | grep -E 'fa5_run|deepen_r33|run_chain_fa5' | grep -v grep > /dev/null 2>&1; then
    sleep 60
    continue
  fi
  MU1=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)
  if [ "${MU1:-99999}" -ge 2000 ]; then sleep 30; continue; fi
  sleep 30
  MU2=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)
  if [ "${MU2:-99999}" -ge 2000 ]; then sleep 30; continue; fi
  log "FRONT-QUEUE-CLEAR fa5词面0+GPU双样空载 ${MU1:-NA}/${MU2:-NA}MiB ts=$(date '+%F %T.%3N')"
  break
done
log "GPU-IDLE-CHECK ok → IGNITE-AB1-B1（run_chain_ab1b1_20261207.sh·链内自带 GPU复检+floor闸+preflight核）"
bash "$RUNS/run_chain_ab1b1_20261207.sh" >> "$RUNS/ab1b1_chain_nohup_20261207.out" 2>&1
RC=$?
log "IGNITE-DONE rc=$RC waiter_exit ts=$(date '+%F %T.%3N')"
