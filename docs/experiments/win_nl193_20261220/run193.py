#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run193.py — 队193 机1 机面径（鲍勃·2026-12-20）
形制＝队182 runner 沿（paramiko·凭据仅脚本内精确字段匹配直通内存·输出仅标签/长度/命中数·0 打印值 0 落盘 0 回显）
〔队188 第 3 起教训·禁任何全文/掩蔽/预览读取帧存件〕
用法:
  python3 run173.py <m1|nm> probe
  python3 run173.py <m1|nm> exec "<remote shell command>"
  python3 run173.py <m1|nm> put <local> <remote>
  python3 run173.py <m1|nm> get <remote> <local>
  python3 run173.py <m1|nm> putscript <local_b64_or_text> <remote>   (长脚本 b64 落盘径〔L-006〕: local 为脚本原文)
"""
import sys, os, re, time, hashlib, base64
import paramiko

FRAME = "/home/z/my-project/handover/PI_帧存_20261220_0005_伪学主题与全资源开放与夜授权续授令帧.md"
PORTS = {"m1": 41995, "nm": 21730}

def parse(tag):
    port = PORTS[tag]
    with open(FRAME, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"ssh -p %d root@(\S+)\n(\S+)\n" % port, text)
    print("CRED_PARSE hits=%d" % (1 if m else 0))
    if not m:
        sys.exit(2)
    return m.group(1), m.group(2)

def connect(tag):
    host, pwd = parse(tag)
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    t0 = time.time()
    try:
        cli.connect(host, port=PORTS[tag], username="root", password=pwd, timeout=20, banner_timeout=20,
                    auth_timeout=20, look_for_keys=False, allow_agent=False)
    except Exception as e:
        print("SSH_CONNECT_FAIL rc=1 elapsed=%.2fs err=%s" % (time.time() - t0, type(e).__name__)); sys.exit(1)
    print("SSH_CONNECT_OK elapsed=%.2fs" % (time.time() - t0))
    return cli

def main():
    tag, mode = sys.argv[1], sys.argv[2]
    if tag not in PORTS:
        print("usage: m1|nm"); sys.exit(2)
    if mode == "probe":
        cli = connect(tag)
        cmd = ("echo PROBE_OK; hostname; cat /proc/1/stat | awk '{print \"PID1_START_TICK=\" $22}'; "
               "if command -v nvidia-smi >/dev/null 2>&1; then nvidia-smi --query-gpu=name,memory.used,utilization.gpu "
               "--format=csv,noheader 2>&1 | sed 's/^/GPU: /' | head -3; echo NVIDIA_SMI_RC=$?; else echo NVIDIA_SMI_ABSENT; fi; "
               "ls /dev/nvidia* 2>/dev/null | wc -l | sed 's/^/DEV_NVIDIA_N=/'; "
               "echo MEMMAX=$(cat /sys/fs/cgroup/memory.max 2>/dev/null) MEMCUR=$(cat /sys/fs/cgroup/memory.current 2>/dev/null); "
               "df -k /root/autodl-tmp / | tail -n +2 | awk '{print \"DF \" $1, $2, $3, $4, $5}'; date '+%F %T %z'")
        _, out, err = cli.exec_command(cmd, timeout=60)
        print(out.read().decode("utf-8", "replace").strip())
        cli.close(); return
    if mode == "exec":
        cli = connect(tag)
        _, out, err = cli.exec_command(sys.argv[3], timeout=int(os.environ.get("T193_EXEC_TIMEOUT", "1800")))
        rc = out.channel.recv_exit_status()
        sys.stdout.write(out.read().decode("utf-8", "replace"))
        e = err.read().decode("utf-8", "replace")
        if e.strip(): sys.stdout.write("\n[STDERR]\n" + e)
        print("\n[RC]=%d" % rc)
        cli.close(); return
    if mode in ("put", "get"):
        cli = connect(tag); sftp = cli.open_sftp()
        if mode == "put": sftp.put(sys.argv[3], sys.argv[4])
        else: sftp.get(sys.argv[3], sys.argv[4])
        h = hashlib.sha256(open(sys.argv[3] if mode == "put" else sys.argv[4], "rb").read()).hexdigest()[:16]
        print("%s_OK local_sha16=%s" % (mode.upper(), h))
        cli.close(); return
    if mode == "putscript":
        # L-006：脚本 b64 落盘远端 + 指纹核后行使；argv[3]=本地脚本路径 argv[4]=远端路径
        raw = open(sys.argv[3], "rb").read()
        b64 = base64.b64encode(raw).decode("ascii")
        sha = hashlib.sha256(raw).hexdigest()
        cli = connect(tag)
        _, out, err = cli.exec_command("echo '%s' | base64 -d > '%s' && sha256sum '%s'" % (b64, sys.argv[4], sys.argv[4]), timeout=60)
        o = out.read().decode("utf-8", "replace").strip()
        print("PUTSCRIPT remote_sha_match=%s" % ("1" if o.startswith(sha) else "0"))
        cli.close(); return
    print("usage: probe|exec|put|get|putscript"); sys.exit(2)

if __name__ == "__main__":
    main()
