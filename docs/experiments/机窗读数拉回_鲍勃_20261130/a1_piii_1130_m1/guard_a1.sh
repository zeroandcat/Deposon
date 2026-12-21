#!/bin/bash
# guard_a1.sh — A1 窗守护巡航 guard（双保险之一·空转自动关机·60s 窗基准〔A2-a〕·逐分采样留痕）
# 逻辑: 每 60s 采样（链/训练进程存活＋GPU 利用率＋工作目录进度 mtime）→
#   IDLE（链＋训练进程全无·双连击 2×60s）→ 关机；STALL（进程在但进度 >600s 无推进·双连击）→ 关机；
#   FUSE（总时长 >120 min 硬熔断）→ 关机。全部留痕·关机失败不吞错。
BASE=/root/autodl-tmp/a1_piii_1130
LOG=$BASE/guard_a1.log
ts(){ date '+%F %T.%3N'; }
START=$(date +%s)
IDLE_HITS=0; STALL_HITS=0
echo "[$(ts)] GUARD-ARMED pid=$$ watch=$BASE" >> $LOG
while true; do
  sleep 60
  NOW=$(date +%s); EL=$((NOW-START))
  CH=$(pgrep -f "run_chain_a1.sh" | head -1)
  TR=$(pgrep -f "deepen_r33.py --arm C" | head -1)
  GPU=$(nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader 2>/dev/null | head -1)
  PROG=$(find $BASE -type f \( -name "*.jsonl" -o -name "*.json" -o -name "*.log" \) -newermt "@$((NOW-7200))" 2>/dev/null | wc -l)
  LATEST=$(ls -t $BASE/chain_ledger.log $BASE/run_*.stdout.log $BASE/run_*.stderr.log 2>/dev/null | head -1)
  if [ -n "$LATEST" ]; then AGES=$(stat -c %Y "$LATEST" 2>/dev/null); AGE=$((NOW-${AGES:-NOW})); else AGE=0; fi
  echo "[$(ts)] sample elapsed=${EL}s chain_pid=${CH:-none} train_pid=${TR:-none} gpu=[$GPU] latest=$LATEST age=${AGE}s" >> $LOG
  if [ $EL -gt 7200 ]; then
    echo "[$(ts)] GUARD-FUSE elapsed=${EL}s >7200s（120min 硬熔断）→ shutdown" >> $LOG
    sleep 5; shutdown -h now; exit 0
  fi
  if [ -z "$CH" ] && [ -z "$TR" ]; then
    IDLE_HITS=$((IDLE_HITS+1))
    echo "[$(ts)] idle-hits=$IDLE_HITS（链＋训练进程全无）" >> $LOG
    if [ $IDLE_HITS -ge 2 ]; then
      echo "[$(ts)] GUARD-IDLE ×2 → shutdown（守护巡航自动关机·双保险之一·60s 窗基准）" >> $LOG
      sleep 5; shutdown -h now; exit 0
    fi
  else
    IDLE_HITS=0
    if [ $AGE -gt 600 ]; then
      STALL_HITS=$((STALL_HITS+1))
      echo "[$(ts)] stall-hits=$STALL_HITS age=${AGE}s（进程在而最新输出 >600s 无推进）" >> $LOG
      if [ $STALL_HITS -ge 2 ]; then
        echo "[$(ts)] GUARD-STALL ×2 → shutdown（空转熔断·进程在而无推进）" >> $LOG
        sleep 5; shutdown -h now; exit 0
      fi
    else
      STALL_HITS=0
    fi
  fi
done
