#!/usr/bin/env python3
# drv128_probe.py — 队128 机2 实锚器（爱丽丝·win_4bmig128_20261218·队70/124 drv 形沿）
# 凭据纪律：值仅经 env 注入（MHOST/MPORT/MPASS）·脚本本体 0 凭据值·即用即弃
# 用法: python3 drv128_probe.py <cmd_file> <out_json>   （EXECTMO 秒超时）
import sys, os, json, time, paramiko

host = os.environ["MHOST"]; port = int(os.environ.get("MPORT", "22")); pwd = os.environ["MPASS"]
cmd_file, out_file = sys.argv[1], sys.argv[2]
cmd = open(cmd_file, encoding="utf-8").read()

cli = paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
t0 = time.time()
rec = {"cmd_file": os.path.basename(cmd_file), "ts_start": time.strftime("%Y-%m-%d %H:%M:%S %z"), "tries": 1}
try:
    cli.connect(host, port=port, username="root", password=pwd,
                timeout=20, banner_timeout=20, auth_timeout=20,
                look_for_keys=False, allow_agent=False)
    rec["connect"] = {"tries": 1, "ok": True, "secs": round(time.time() - t0, 3)}
except Exception as e:
    rec["connect"] = {"tries": 1, "ok": False, "secs": round(time.time() - t0, 3), "err": f"{type(e).__name__}: {e}"}
    json.dump(rec, open(out_file, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("SSH_CONNECT_FAIL", rec["connect"]["err"]); sys.exit(1)
t1 = time.time()
stdin, stdout, stderr = cli.exec_command(cmd, timeout=int(os.environ.get("EXECTMO", "600")))
out = stdout.read().decode("utf-8", "replace")
err = stderr.read().decode("utf-8", "replace")
rc = stdout.channel.recv_exit_status()
rec["exec"] = {"rc": rc, "secs": round(time.time() - t1, 2), "stdout": out, "stderr": err[:4000]}
cli.close()
json.dump(rec, open(out_file, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("EXEC_RC", rc, "out_bytes", len(out))
