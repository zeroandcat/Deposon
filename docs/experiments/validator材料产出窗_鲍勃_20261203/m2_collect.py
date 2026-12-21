import os, time, paramiko
host=os.environ["SSH_HOST"]; port=int(os.environ["SSH_PORT"]); pw=os.environ["SSH_PASS"]
cli=paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(host, port=port, username="root", password=pw, timeout=20, allow_agent=False, look_for_keys=False)
CMDS=[
 ("deepen_r33_4b定位", "find /root/autodl-tmp -maxdepth 3 -name 'deepen_r33_4b.py' 2>/dev/null | head -3; find /root/autodl-tmp -maxdepth 3 -name 'deepen_r33.py' 2>/dev/null | head -3"),
 ("deepen_r33_4b_stat", "P=$(find /root/autodl-tmp -maxdepth 3 -name 'deepen_r33_4b.py' 2>/dev/null | head -1); [ -n \"$P\" ] && stat -c '%n | %s B | mtime %y' \"$P\" && sha256sum \"$P\""),
 ("preview13三件全列", "ls -la /root/autodl-tmp/p3_repo_1127/preview13/ 2>/dev/null | head -12"),
 ("v4部署位指纹", "sha256sum /root/autodl-tmp/runs/fuse_breaker.sh /root/autodl-tmp/runs/fuse_breaker_v3gen.sh /root/autodl-tmp/runs/guard_4b5.sh /root/autodl-tmp/runs/run_chain_4b5.sh 2>&1"),
 ("guard_4b5现状", "stat -c '%n | %s B | mtime %y' /root/autodl-tmp/runs/guard_4b5.sh /root/autodl-tmp/runs/run_chain_4b5.sh 2>&1"),
 ("step0 stdout现态", "stat -c '%n | %s B | mtime %y' /root/autodl-tmp/runs/cg4b_night_1201/preview13_selfcheck.log /root/autodl-tmp/runs/cg4b_night_1201/preview13_selfcheck_4b.json /root/autodl-tmp/runs/chain_nohup_m2.out 2>&1"),
 ("chain_nohup字节数", "wc -c /root/autodl-tmp/runs/chain_nohup_m2.out 2>&1"),
 ("自检件机侧指纹", "sha256sum /root/autodl-tmp/runs/cg4b_night_1201/preview13_selfcheck.log /root/autodl-tmp/p3_repo_1127/preview13/preview13_selfcheck_20261130.json 2>&1"),
 ("env资源", "nproc; free -g | head -2"),
]
for name,cmd in CMDS:
    si,so,se=cli.exec_command(cmd, timeout=30)
    out=so.read().decode(errors='replace').strip(); err=se.read().decode(errors='replace').strip(); rc=so.channel.recv_exit_status()
    print(f"--- [{name}] rc={rc}")
    if out: print(out[:1200])
    if err: print(f"[stderr] {err[:300]}")
# SFTP 只读拉取 v4 部署位原件（0 触原位）
try:
    sftp=cli.open_sftp()
    for rp,lp in [("/root/autodl-tmp/runs/fuse_breaker.sh","pull_m2_fuse_breaker_deployed.sh"),
                  ("/root/autodl-tmp/runs/guard_4b5.sh","pull_m2_guard_4b5_deployed.sh")]:
        try:
            sftp.get(rp,lp); print(f"SFTP GET {rp} -> {lp} rc=0")
        except Exception as e: print(f"SFTP GET {rp} FAIL {type(e).__name__}: {e}")
    sftp.close()
except Exception as e: print("SFTP FAIL", type(e).__name__, e)
cli.close(); print("m2 collect done", time.strftime('%H:%M:%S'))
