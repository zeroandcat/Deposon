import os, time, paramiko
host=os.environ["SSH_HOST"]; port=int(os.environ["SSH_PORT"]); pw=os.environ["SSH_PASS"]; tag=os.environ.get("SSH_TAG","m")
cli=paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(host, port=port, username="root", password=pw, timeout=20, allow_agent=False, look_for_keys=False)
def run(name,cmd,timeout=60):
    si,so,se=cli.exec_command(cmd,timeout=timeout)
    out=so.read().decode(errors='replace').strip(); err=se.read().decode(errors='replace').strip(); rc=so.channel.recv_exit_status()
    print(f"--- [{name}] rc={rc}",flush=True)
    if out: print(out[:1600],flush=True)
    if err: print("[stderr]",err[:300],flush=True)
    return rc,out
print(f"===== {tag} T5 arm 开始 {time.strftime('%F %T %z')} =====",flush=True)
run("旧log态核", "ls -la /root/autodl-tmp/runs/fuse/ 2>/dev/null | head -6; grep -c 'fuse-start' /root/autodl-tmp/runs/fuse/fuse_breaker.log 2>/dev/null || echo no-old-log")
run("归档旧log(脚本复启程序·mv留档0删)", "if [ -f /root/autodl-tmp/runs/fuse/fuse_breaker.log ]; then mv /root/autodl-tmp/runs/fuse/fuse_breaker.log /root/autodl-tmp/runs/fuse/fuse_breaker.log.archived_$(date +%Y%m%d_%H%M%S); echo archived; else echo no-old-log; fi; ls /root/autodl-tmp/runs/fuse/ | head -6")
run("进程净核", "ps aux | grep -E 'fuse_breaker' | grep -v grep | wc -l")
run("T5 armed启动(FUSE_ARMED_IDLE_ACTION=shutdown·V2缺省·nohup setsid后台)", "cd /root/autodl-tmp/runs/guard_v43 && FUSE_ARMED_IDLE_ACTION=shutdown nohup setsid bash fuse_breaker_v43.sh </dev/null >/dev/null 2>&1 & echo started_pid=$!; sleep 6")
run("fuse-start心跳核", "tail -3 /root/autodl-tmp/runs/fuse/fuse_breaker.log; ps aux | grep fuse_breaker | grep -v grep | head -2 | awk '{print $2, $11, $12, $13}'")
run("armed窗口锚", "date '+%F %T %z'")
cli.close(); print(f"===== {tag} T5 arm 毕 {time.strftime('%F %T %z')} =====",flush=True)
