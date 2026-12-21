import os, sys, time, paramiko
host=os.environ["SSH_HOST"]; port=int(os.environ["SSH_PORT"]); pw=os.environ["SSH_PASS"]
tag=os.environ.get("SSH_TAG","")
def log(m): print(m, flush=True)
cli=paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
t0=time.time()
try:
    cli.connect(host, port=port, username="root", password=pw, timeout=20, banner_timeout=20, auth_timeout=20, allow_agent=False, look_for_keys=False)
    log(f"[{tag}] {host}:{port} SSH AUTH rc=0 ({time.time()-t0:.2f}s)")
except Exception as e:
    log(f"[{tag}] {host}:{port} SSH FAIL {type(e).__name__}: {e} ({time.time()-t0:.2f}s)")
    sys.exit(1)
CMDS=[
 ("id/host", "hostname; cat /etc/hostname 2>/dev/null | head -1; id -u; ps -p 1 -o comm="),
 ("uptime", "uptime; date '+%F %T %z'"),
 ("gpu", "nvidia-smi 2>&1 | head -12"),
 ("runs盘", "df -h / /root/autodl-tmp 2>/dev/null | tail -2"),
 ("runs目录", "ls /root/autodl-tmp/runs/ 2>/dev/null | head -40"),
 ("部署面三件stat", "stat -c '%n | %s B | mtime %y' /root/autodl-tmp/runs/run_chain_4b.sh /root/autodl-tmp/runs/guard_4b.sh /root/autodl-tmp/runs/deepen_r33_4b.py 2>&1"),
 ("run_chain_4b指纹", "sha256sum /root/autodl-tmp/runs/run_chain_4b.sh 2>&1"),
 ("preview13部署面", "stat -c '%n | %s B | mtime %y' /root/autodl-tmp/p3_repo_1127/preview13/preview13_congelon_field_v2.py /root/autodl-tmp/p3_repo_1127/preview13/preview13_selfcheck_20261130.json 2>&1 | head -4"),
 ("guard/fuse进程", "ps aux | grep -E 'fuse|guard' | grep -v grep | head -6; echo ---; ls /root/autodl-tmp/runs/*.flag /root/autodl-tmp/*.flag 2>/dev/null | head -8"),
 ("v4部署位", "sha256sum /root/autodl-tmp/fuse_breaker_v4.sh /root/fuse_breaker_v4.sh 2>&1 | head -2; find /root/autodl-tmp -maxdepth 2 -name 'fuse_breaker*' 2>/dev/null | head -6"),
 ("cg4b目录", "ls /root/autodl-tmp/runs/cg4b_night_1201/ /root/autodl-tmp/runs/cg4b5_night_1201/ 2>&1 | head -30"),
]
for name,cmd in CMDS:
    try:
        si,so,se=cli.exec_command(cmd, timeout=25)
        out=so.read().decode(errors="replace").strip(); err=se.read().decode(errors="replace").strip(); rc=so.channel.recv_exit_status()
        log(f"--- [{name}] rc={rc}")
        if out: log(out[:1600])
        if err: log(f"[stderr] {err[:400]}")
    except Exception as e:
        log(f"--- [{name}] EXEC FAIL {type(e).__name__}: {e}")
cli.close(); log(f"[{tag}] session closed")
