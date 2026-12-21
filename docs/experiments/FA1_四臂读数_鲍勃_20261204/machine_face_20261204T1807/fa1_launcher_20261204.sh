#!/bin/bash
# fa1_launcher_20261204.sh — FA1 执行窗后台挂（鲍勃-实验分析师·2026-12-04）
# 链末自动关机双保险之一（第一保险）；guard v4.3R armed＝第二保险
set -u
cd /root/autodl-tmp/runs/fa1_20261204
PY=/root/miniconda3/bin/python
echo "[$(date '+%F %T')] LAUNCHER-START pid=$$ runtime=$(sha256sum fa_run_20261204.py | cut -c1-16)" >> chain_ledger.log
"$PY" fa_run_20261204.py --arms FA-BASE,FA-A,FA-B,FA-C >> chain_nohup.log 2>&1
RC=$?
echo "[$(date '+%F %T')] CHAIN-EXIT rc=$RC" >> chain_ledger.log
if [ "$RC" -eq 0 ]; then
  echo "[$(date '+%F %T')] SHUTDOWN-ATTEMPT chain-end (sleep60->sync->shutdown·第一保险·读数留机候拉回窗)" >> chain_ledger.log
  sleep 60
  sync
  shutdown || poweroff || halt
else
  echo "[$(date '+%F %T')] CHAIN-FAILED rc=$RC fail-loud（0 关机·留场候查·guard F7 第二保险在防）" >> chain_ledger.log
fi
