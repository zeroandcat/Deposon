#!/usr/bin/env python3
# sftp124.py — 队79 上盘/拉回驱动器（SFTP＋双端 sha256 门〔L-006 同保证〕·队70 形沿）
# 用法: python3 sftp124.py put <local> <remote> <rec_json>
#       python3 sftp124.py get <remote> <local> <rec_json>
import sys, os, json, time, hashlib, paramiko

host = os.environ["MHOST"]; port = int(os.environ.get("MPORT", "22")); pwd = os.environ["MPASS"]
mode, a, b, recf = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

def sha256f(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

rec = {"mode": mode, "ts": time.strftime("%Y-%m-%d %H:%M:%S %z"), "tries": 1}
cli = paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(host, port=port, username="root", password=pwd,
            timeout=20, banner_timeout=20, auth_timeout=20,
            look_for_keys=False, allow_agent=False)
sftp = cli.open_sftp()
try:
    if mode == "put":
        rec.update({"local": a, "remote": b,
                    "sha_local": sha256f(a), "bytes": os.path.getsize(a)})
        sftp.put(a, b)
        _, out, _ = cli.exec_command(f"sha256sum '{b}'")
        rsha = out.read().decode().split()[0]
        rec["sha_remote"] = rsha
        rec["match"] = (rsha == rec["sha_local"])
    else:
        rec.update({"remote": a, "local": b})
        sftp.get(a, b)
        rec["sha_local_after"] = sha256f(b)
        rec["bytes"] = os.path.getsize(b)
        _, out, _ = cli.exec_command(f"sha256sum '{a}'")
        rec["sha_remote"] = out.read().decode().split()[0]
        rec["match"] = (rec["sha_remote"] == rec["sha_local_after"])
finally:
    sftp.close(); cli.close()
json.dump(rec, open(recf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("SFTP_MODE", mode, "MATCH" if rec.get("match") else "MISMATCH_OR_FAIL", json.dumps({k: rec[k] for k in rec if k in ("remote", "match")}, ensure_ascii=False))
