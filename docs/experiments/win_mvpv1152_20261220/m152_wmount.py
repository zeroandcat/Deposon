#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# m152_wmount.py —— 队152 机1 watchdog 双层重挂行使器（爱丽丝席）
# 凭据源（内存内解析·0 落盘 0 回显）：
#   SSH 族＝handover/PI_帧存_20261220_0005_*.md（机1 :41995）
#   LOOP X-API-Key＝handover/PI_帧存_20261216_0958_1008_watchdog三机钥与无卡重启与质询七帧.md 帧2（41995 专用钥·`55c32fe96f706a2e` 真源档）
# 动作＝①ensure_watchstack_v1.sh 幂等自挂（L1 guard/L2 monitor/L3 watchdog2·alarm 档沿机面旧态）
#       ②loop_event_callout_v3.sh 挂装（LOOP_X_API_KEY env 注入·MACHINE=机1:41995 换标形在位）
#       ③链面腿 wdog_chain_m152.sh 上传＋挂装（链＝PR-CELL-1 四格实跑·chain-done/静默告警 POST）
import os
import re
import sys
import time
import json
import paramiko

F0005 = '/home/z/my-project/handover/PI_帧存_20261220_0005_伪学主题与全资源开放与夜授权续授令帧.md'
F0958 = '/home/z/my-project/handover/PI_帧存_20261216_0958_1008_watchdog三机钥与无卡重启与质询七帧.md'
GID = '6b0a958d4b9959d6dd42dd91'   # 非凭据值（帧2 模板词面·队30 行使先例可录）
LOCAL_CHAIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wdog_chain_m152.sh')
REMOTE_CHAIN = '/root/autodl-tmp/runs/wdog_chain_m152.sh'


def load_m1_creds():
    with open(F0005, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()
    for i, ln in enumerate(lines):
        if '41995' in ln and ln.strip().startswith('ssh'):
            for j in range(i + 1, min(i + 4, len(lines))):
                s = lines[j].strip()
                if s and not s.startswith('ssh') and not s.startswith('#'):
                    return 'connect.nmb1.seetacloud.com', 41995, s
    raise RuntimeError('FRAME-CRED-ABSENT: 0005 帧 SSH 族解析空返 fail-loud')


def load_m1_loop_key():
    """帧2（41995 专用watchdog）后续 curl 块内 X-API-Key 值（内存内·0 回显）。"""
    with open(F0958, 'r', encoding='utf-8') as f:
        txt = f.read()
    seg = txt.split('41995专用watchdog', 1)[1]
    seg = seg.split('21730专用watchdog', 1)[0]
    m = re.search(r'X-API-Key:\s*([0-9a-f\-]{36})', seg)
    if not m:
        raise RuntimeError('LOOP-KEY-ABSENT: 0958 帧2 解析空返 fail-loud')
    return m.group(1)


CHAIN_SH = r'''#!/bin/bash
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
'''


def rrun(cli, cmdline, deadline=180):
    ch = cli.get_transport().open_session()
    ch.settimeout(30)
    ch.exec_command(cmdline)
    buf = []
    t0 = time.time()
    while True:
        got = False
        while ch.recv_ready():
            buf.append(ch.recv(65536).decode('utf-8', 'replace')); got = True
        while ch.recv_stderr_ready():
            buf.append('[stderr] ' + ch.recv_stderr(65536).decode('utf-8', 'replace')); got = True
        if ch.exit_status_ready() and not ch.recv_ready() and not ch.recv_stderr_ready():
            break
        if time.time() - t0 > deadline:
            buf.append('[LOCAL-TIMEOUT]')
            ch.close()
            return ''.join(buf), 124
        if not got:
            time.sleep(0.4)
    rc = ch.recv_exit_status()
    ch.close()
    return ''.join(buf), rc


def main():
    host, port, pw = load_m1_creds()
    key = load_m1_loop_key()
    out = {'tag': 'm152_wmount', 'steps': []}
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(host, port=port, username='root', password=pw, timeout=25,
                banner_timeout=25, auth_timeout=25, look_for_keys=False, allow_agent=False)
    # ① ensure 三层栈
    txt, rc = rrun(cli, 'cd /root/autodl-tmp/runs && bash ensure_watchstack_v1.sh 2>&1 | tail -12; echo ENSURE_RC=$?', 240)
    out['steps'].append({'step': 'ensure_stack', 'rc': rc, 'tail': txt[-700:]})
    # ② 报信腿挂装（env 注入）
    txt, rc = rrun(cli,
                   'ps -eo args | grep -q "[l]oop_event_callout_v3.sh" && echo CALLOUT_ALREADY || '
                   'LOOP_X_API_KEY=%s LOOP_EVENT_GID=%s nohup setsid bash /root/autodl-tmp/runs/loop_event_callout_v3.sh >/dev/null 2>&1 & sleep 2; '
                   'ps -eo args | grep "[l]oop_event_callout_v3.sh" | head -1 | cut -c1-60; echo CALLOUT_RC=$?' % (key, GID), 60)
    out['steps'].append({'step': 'callout_mount', 'rc': rc,
                         'tail': txt.replace(key, '***')[-500:]})
    # ③ 链面腿上传＋挂装
    sftp = cli.open_sftp()
    with open(LOCAL_CHAIN, 'w', encoding='utf-8') as f:
        f.write(CHAIN_SH)
    sftp.put(LOCAL_CHAIN, REMOTE_CHAIN)
    sftp.close()
    txt, rc = rrun(cli, 'sha256sum %s | cut -c1-16' % REMOTE_CHAIN, 30)
    chain_sha = txt.strip().splitlines()[0]
    out['steps'].append({'step': 'chain_upload', 'rc': rc, 'sha16': chain_sha})
    txt, rc = rrun(cli,
                   'ps -eo args | grep -q "[w]dog_chain_m152.sh" && echo CHAIN_ALREADY || '
                   'LOOP_X_API_KEY=%s LOOP_EVENT_GID=%s nohup setsid bash %s >/dev/null 2>&1 & sleep 2; '
                   'ps -eo args | grep "[w]dog_chain_m152.sh" | head -1 | cut -c1-60; echo CHAIN_RC=$?' % (key, GID, REMOTE_CHAIN), 60)
    out['steps'].append({'step': 'chain_mount', 'rc': rc,
                         'tail': txt.replace(key, '***')[-500:]})
    # 终态：活腿清点（0 凭据面）
    txt, rc = rrun(cli, 'ps -eo args | grep -E "[f]use_breaker_v44|[l]ocal_monitor_v1|[w]atchdog2_v1|[l]oop_event_callout_v3|[w]dog_chain_m152" | cut -c1-58', 30)
    out['steps'].append({'step': 'final_procs', 'rc': rc, 'text': txt})
    cli.close()
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
