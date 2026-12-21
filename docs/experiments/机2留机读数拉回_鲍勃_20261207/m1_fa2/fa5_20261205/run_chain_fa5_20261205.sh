#!/bin/bash
# run_chain_fa5_20261205.sh — FA2 五臂扩臂窗链编排（鲍勃-实验分析师·2026-12-05）
# 体例＝fa1_launcher_20261204.sh（a2f4fc66f71c43b8）沿·FA1「双臂全 smoke」教训承
# 链末自动关机＝双保险之一（第一保险·尝试面留痕·在册先例报错不达效征如实注）；guard armed＝第二保险（0 触）
set -u
RUNS=/root/autodl-tmp/runs
DIR=$RUNS/fa5_20261205
PY=/root/miniconda3/bin/python
LEDGER=$DIR/chain_ledger.log
log(){ echo "[$(date '+%F %T')] $*" >> "$LEDGER"; }
mkdir -p "$DIR/out"
# —— CHAIN-START 前 GPU 复检（0 重叠占卡·非空载 fail-loud 弃点留痕）——
MU=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)
log "GPU-CHECK chain-start mem_used=${MU:-NA}MiB（阈值 2000MiB）"
if [ "${MU:-99999}" -ge 2000 ]; then
  log "ALERT GPU 非空载（${MU}MiB）CHAIN-ABORT 弃点不点火（0 重叠占卡·候下窗如实报）"
  exit 13
fi
log "LAUNCHER-START pid=$$ runtime=$(sha256sum "$DIR/fa5_run_20261205.py" | cut -c1-16)"
# —— smoke（FA-D,FA-E 双臂全 smoke·n=3·FA1 B/C 臂无 smoke 缺口教训承）——
"$PY" "$DIR/fa5_run_20261205.py" --limit 3 --tag smoke >> "$DIR/chain_nohup.log" 2>&1
RC_S=$?
log "SMOKE-EXIT rc=$RC_S"
if [ "$RC_S" -ne 0 ]; then
  log "CHAIN-ABORT smoke rc=$RC_S fail-loud（0 关机·留场候查·guard F7 第二保险在防）"
  exit 9
fi
for A in FA-D FA-E; do
  if [ ! -s "$DIR/out/readings_${A}_smoke.json" ]; then
    log "CHAIN-ABORT smoke readings_${A}_smoke.json 缺失 fail-loud（0 关机·留场候查）"
    exit 9
  fi
done
log "SMOKE-PASS FA-D,FA-E 双臂 readings 落盘（隔离位·不混正式读数）"
# —— 正式（500×2 臂串行）——
log "CHAIN-START fa5 formal arms=FA-D,FA-E n=500 budget=16calls x 64tok seed=20261204 statseed=20261205"
"$PY" "$DIR/fa5_run_20261205.py" >> "$DIR/chain_nohup.log" 2>&1
RC=$?
log "CHAIN-EXIT rc=$RC"
if [ "$RC" -eq 0 ]; then
  log "CHAIN-DONE fa5 双臂全毕·读数留机（out/ 判点材料位齐·判定权 PI·拉回窗后置沿 00:29 制·0.6B 面 0 开源）"
  sleep 60
  sync
  log "SHUTDOWN-ATTEMPT chain-end (sleep60->sync->shutdown·第一保险·读数留机候拉回窗)"
  shutdown -h now || poweroff || halt
else
  log "CHAIN-FAILED rc=$RC fail-loud（0 关机·留场候查·guard F7 第二保险在防）"
fi
