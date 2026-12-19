#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# m152_wmount2.py —— 报信腿＋链面腿重挂（`;` 分离单简单命令后台件形·机2重派窗教训正形）
import os
import sys
import time
import json
import paramiko

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m152_wmount import load_m1_creds, load_m1_loop_key, GID, REMOTE_CHAIN, rrun


def main():
    host, port, pw = load_m1_creds()
    key = load_m1_loop_key()
    out = {'steps': []}
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(host, port=port, username='root', password=pw, timeout=25,
                banner_timeout=25, auth_timeout=25, look_for_keys=False, allow_agent=False)
    # 先查（独立命令）
    txt, rc = rrun(cli, 'ps -eo args | grep "[l]oop_event_callout_v3.sh" | wc -l', 30)
    n_co = int(txt.strip().splitlines()[0] or 0)
    if n_co == 0:
        # 挂装（单简单命令后台件形·`;` 分离）
        cmd = 'LOOP_X_API_KEY=%s LOOP_EVENT_GID=%s nohup setsid bash /root/autodl-tmp/runs/loop_event_callout_v3.sh >/dev/null 2>&1 &' % (key, GID)
        rrun(cli, cmd, 15)
        time.sleep(3)
    txt, rc = rrun(cli, 'ps -eo args | grep "[l]oop_event_callout_v3.sh" | head -1 | cut -c1-70', 30)
    out['steps'].append({'step': 'callout', 'n_before': n_co, 'proc': txt.strip()[:80]})
    txt, rc = rrun(cli, 'ps -eo args | grep "[w]dog_chain_m152.sh" | wc -l', 30)
    n_ch = int(txt.strip().splitlines()[0] or 0)
    if n_ch == 0:
        cmd = 'LOOP_X_API_KEY=%s LOOP_EVENT_GID=%s nohup setsid bash %s >/dev/null 2>&1 &' % (key, GID, REMOTE_CHAIN)
        rrun(cli, cmd, 15)
        time.sleep(3)
    txt, rc = rrun(cli, 'ps -eo args | grep "[w]dog_chain_m152.sh" | head -1 | cut -c1-70', 30)
    out['steps'].append({'step': 'chain', 'n_before': n_ch, 'proc': txt.strip()[:80]})
    # 挂载后报信腿自检（--test 单发 1 呼·v3 脚本内置自检模式·0 state 写面）→ 改：0 test 呼（0 虚发沿·队30「test 呼 0 虚发」先例）
    txt, rc = rrun(cli, 'ps -eo args | grep -E "[f]use_breaker_v44|[l]ocal_monitor_v1|[w]atchdog2_v1|[l]oop_event_callout_v3|[w]dog_chain_m152" | cut -c1-58', 30)
    out['steps'].append({'step': 'final_procs', 'text': txt})
    cli.close()
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
