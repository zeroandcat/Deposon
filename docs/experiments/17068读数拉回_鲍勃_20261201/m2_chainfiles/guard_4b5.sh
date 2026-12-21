#!/bin/bash
# guard_4b5.sh — 4B 修复重火轮三守护巡航（双保险之一·机2·17068·鲍勃席·PR_4B §五口径承袭）
# 承袭：guard_4b4.sh 基座沿用（PI 12:03 令③·FUSE 360min/IDLE×2/STALL×2/单实例语义 0 改）＋guard_cg2c_v2 jsonl 监听面
# [v5 承接注·2026-12-01 12:4x] guard_4b4 armed IDLE×2→SHUTDOWN 循环活跃·关机未生效病理（12:32-12:35 四连实录·PI 08:29 裁②「下次修复」向维持·修复权 PI）——本窗承接：pkill 留痕后 guard_4b5 armed（先核 armed 后点火·M2 0 单腿）
# [v4 修复注·2026-12-01 11:4x] guard_4b3.sh 两缺陷（本席同窗自纠·沿 guard_cg2c v1→v2 同病理）：
#   ①CHAIN grep '[r]un_chain_4b2.sh'——轮名 4b2≠4b3 实跑名→chain_pid 恒空（本轮改正 [r]un_chain_4b4.sh）
#   ②LATEST 监听面缺 smoke*/*.jsonl＋train_ledgers——4B 冒烟/长臂段 stdout 缓冲致 *.log 陈旧→STALL 误报风险
#     （guard_cg2c v1 同病理实证：armA.log 陈旧 965s→STALL×2→SHUTDOWN 误报循环·09:12:18 kill 留痕）
#     →LATEST 补 smoke*/*.jsonl＋smoke*/train_ledgers/*＋arm*/*.jsonl＋arm*/train_ledgers/*
# 注：关机双保险机制生效性在容器面实证不足（ISSUE→机保持在线先例在册·机2 本窗 09:19 起每 60s SHUTDOWN 循环无效实证）
#     ——本 guard 按 armed 口径照旧挂载·生效性不足如实录（PI 08:29 裁②「下次修复」向·修复权 PI）
set -u
O=/root/autodl-tmp/runs/cg4b5_night_1201
LOG=$O/guard_4b5.log
FUSE_MIN=360      # 硬熔断（4B 短链 wall 估 3-5h＋前置段·6h 保险位·防空转非预算上限·沿 PR_4B §五）
STALL_S=600
log(){ echo "[$(date '+%F %T')] $*" >> "$LOG"; }
if [ -f "$LOG" ] && grep -q 'guard-start' "$LOG"; then log "ALERT double-instance guard-start 已存在——退出（单实例防双发）"; exit 9; fi
log "guard-start cg4b5 pid=$$ fuse=${FUSE_MIN}min stall=${STALL_S}s interval=60s watch=$O"
IDLE=0; STALL=0; START=$(date +%s)
while true; do
  sleep 60
  CHAIN=$(ps -eo args | grep -E '[r]un_chain_4b5.sh' | head -1)
  TRAIN=$(ps -eo args | grep -E '[d]eepen_r33_4b' | head -1)
  G=$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | head -1)
  GM=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)
  LATEST=$(ls -t "$O"/smoke*/*.jsonl "$O"/smoke*/train_ledgers/* "$O"/arm*/*.jsonl "$O"/arm*/train_ledgers/* "$O"/smoke*.log "$O"/arm*.log "$O"/chain_ledger.log 2>/dev/null | head -1)
  AGE=-1
  if [ -n "$LATEST" ] && [ -f "$LATEST" ]; then AGE=$(( $(date +%s) - $(stat -c %Y "$LATEST") )); fi
  ELA=$(( ($(date +%s) - START) / 60 ))
  log "sample elapsed=${ELA}min chain_pid=${CHAIN:+yes} train_pid=${TRAIN:+yes} gpu=[${G:-?} %, ${GM:-?} MiB] latest=$(basename "${LATEST:-none}" 2>/dev/null) age=${AGE}s"
  if [ "$ELA" -ge "$FUSE_MIN" ]; then log "FUSE ${FUSE_MIN}min -> SHUTDOWN（防空转硬熔断）"; shutdown -h now; fi
  if [ -z "$CHAIN" ] && [ -z "$TRAIN" ] && [ "${G:-99}" -lt 5 ]; then
    IDLE=$((IDLE+1))
  else
    IDLE=0
  fi
  if { [ -n "$CHAIN" ] || [ -n "$TRAIN" ]; } && [ "$AGE" -gt "$STALL_S" ]; then
    STALL=$((STALL+1))
  else
    STALL=0
  fi
  if [ "$IDLE" -ge 2 ]; then log "IDLE x2 -> SHUTDOWN（防空转·双连击）"; shutdown -h now; fi
  if [ "$STALL" -ge 2 ]; then log "STALL x2 (age=${AGE}s>${STALL_S}s) -> SHUTDOWN（空转熔断·双连击）"; shutdown -h now; fi
done
