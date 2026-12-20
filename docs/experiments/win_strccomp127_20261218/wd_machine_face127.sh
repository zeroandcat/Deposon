#!/bin/bash
# wd_machine_face127.sh — 机面腿（队127·B16 双层之一）·GPU/内存每轮必录＋停滞守卫（0 凭据值·键值仅经 env）
WORK=/root/autodl-tmp/runs/strccomp127_20261218
LOG=$WORK/wd_face127.log
NOFU=0
: > "$LOG"
while true; do
  TS=$(date '+%F %T')
  G=$(nvidia-smi --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader,nounits 2>/dev/null | head -1)
  M=$(free -b | awk 'NR==2{print $3}')
  P=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader 2>/dev/null | wc -l)
  PE=$(pgrep -fc "strc_edit_comp_v1.py" 2>/dev/null || echo 0)
  echo "[$TS] gpu=$G mem_used=$M compute_procs=$P exercise_procs=$PE" >> "$LOG"
  if [ "$P" -eq 0 ] && [ "$PE" -eq 0 ] && [ ! -f "$WORK/verdict_comp.json" ]; then
    NOFU=$((NOFU+1))
    if [ "$NOFU" -ge 6 ]; then
      curl -s -X POST "$TURL" -H 'Content-Type: application/json' -H "X-API-Key: $WDKEY" \
        -d "{\"gid\": \"6b0a958d4b9959d6dd42dd91\", \"message\": \"【watchdog 机面告警·队127 机1】GPU 无计算进程且行使器进程与 verdict 均缺位连续 6 轮（≈3min）·行使面疑似停滞·值守席实核面候续。\"}" >> "$LOG" 2>&1
      echo "[$TS] GUARD_ALERT_POSTED" >> "$LOG"
      NOFU=0
    fi
  else
    NOFU=0
  fi
  sleep 30
done
