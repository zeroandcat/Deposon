import os, time, paramiko
host=os.environ["SSH_HOST"]; port=int(os.environ["SSH_PORT"]); pw=os.environ["SSH_PASS"]; tag=os.environ.get("SSH_TAG","m")
L43="/home/z/my-project/handover/爱丽丝_guard_v4.3_20261202/"
cli=paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(host, port=port, username="root", password=pw, timeout=20, allow_agent=False, look_for_keys=False)
def run(name,cmd,timeout=420):
    si,so,se=cli.exec_command(cmd,timeout=timeout)
    out=so.read().decode(errors='replace').strip(); err=se.read().decode(errors='replace').strip(); rc=so.channel.recv_exit_status()
    print(f"--- [{name}] rc={rc}",flush=True)
    if out: print(out[:3000],flush=True)
    if err: print("[stderr]",err[:400],flush=True)
    return rc,out
D="/root/autodl-tmp/runs/guard_v43"
run("建部署目录(新立0触)", f"mkdir -p {D} && ls -la {D}")
sftp=cli.open_sftp()
sftp.put(L43+"fuse_breaker_v43.sh", D+"/fuse_breaker_v43.sh")
sftp.put(L43+"selftest_v43.sh", D+"/selftest_v43.sh")
sftp.close(); print("SFTP PUT ×2 rc=0", flush=True)
run("上传指纹核", f"sha256sum {D}/fuse_breaker_v43.sh {D}/selftest_v43.sh")
run("T1 SELFTEST 全矩阵", f"cd {D} && bash selftest_v43.sh {D}/selftest_20261203 2>&1 | tail -30", 420)
run("summary终态", f"tail -8 {D}/selftest_20261203_summary.txt 2>/dev/null; echo ---; ls {D}/selftest_20261203/ 2>/dev/null | head -20")
cli.close(); print(f"{tag} T1 done {time.strftime('%H:%M:%S')}",flush=True)
