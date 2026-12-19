#!/bin/bash
# wdog_chain_m152.sh — 队152 链面腿 watchdog（链＝PR-CELL-1 四格实跑＋收尾工·爱丽丝席 2026-12-20）
# 双层制〔B.16〕链面腿：chain-done 报信＋链静默告警＋寿命帽。凭据 env 注入（LOOP_X_API_KEY）0 硬编码 0 落盘。
set -u
LOG=/root/autodl-tmp/work_cell152/readings/logs/m152_progress.jsonl
DONE=/root/autodl-tmp/work_cell152/DONE
STAMP=/root/autodl-tmp/runs/callout_v3/m152_chain_state
mkdir -p "$(dirname "$STAMP")" 2>/dev/null || true
INTV="${CINTV:-60}"; STALL="${CSTALL:-900}"; LIFETIME="${CLIFE:-5400}"
EP="${LOOP_EVENT_URL:-https://agentmore.chatglm.cn/chatglm/agent-api/loop/event/trigger}"
[ -f "$STAMP" ] || echo "0" > "$STAMP"
START=$(date +%s); DONE_SENT=0; STALL_SENT=0
log(){ echo "[$(date '+%F %T')] $*" >> /root/autodl-tmp/runs/callout_v3/m152_chain.log; }
post(){
  local msg="$1"
  [ -n "${LOOP_X_API_KEY:-}" ] || { log "UNARMED key 缺（0 外呼）"; return 1; }
  curl -sS -m 10 -X POST "$EP" -H 'Content-Type: application/json' \
    -H "X-API-Key: $LOOP_X_API_KEY" \
    -d "{\"gid\":\"$LOOP_EVENT_GID\",\"message\":\"$msg\"}" >/dev/null 2>&1 \
    && log "POST_OK $msg" || log "POST_FAIL $msg"
}
log "chain-wd-start pid=$$ intv=${INTV}s stall=${STALL}s life=${LIFETIME}s"
while true; do
  NOW=$(date +%s)
  if [ -f "$DONE" ] && [ "$DONE_SENT" = "0" ]; then
    post "[机1] 队152 链毕报信：MVP-V1 四格实跑毕 run_summary 落盘 evt=m152-chain-done ts=$(date '+%T')"
    DONE_SENT=1
  fi
  MT=$(stat -c %Y "$LOG" 2>/dev/null || echo 0)
  if [ "$MT" -gt 0 ] && [ $((NOW - MT)) -gt "$STALL" ] && [ "$STALL_SENT" = "0" ] && [ "$DONE_SENT" = "0" ]; then
    post "[机1] 队152 watchdog 告警：链静默>$((STALL/60))min（m152_progress 无更新）evt=m152-chain-stall ts=$(date '+%T')"
    STALL_SENT=1
  fi
  if [ $((NOW - START)) -gt "$LIFETIME" ]; then
    post "[机1] 队152 watchdog 告警：链面腿寿命帽 $(($LIFETIME/60))min 到（链未毕·如实报）evt=m152-chain-life ts=$(date '+%T')"
    log "LIFETIME-EXIT"
    exit 1
  fi
  sleep "$INTV"
done
