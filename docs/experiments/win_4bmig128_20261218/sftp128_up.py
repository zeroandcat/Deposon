#!/usr/bin/env python3
# sftp128_up.py — 上盘 mig_verify_4b128.py（b64 载体·双端 sha 门〔L-006〕·队124 sftp124 形沿）
import os, json, time, base64, hashlib, paramiko

host = os.environ["MHOST"]; port = int(os.environ.get("MPORT", "22")); pwd = os.environ["MPASS"]
rec = {"seg": "C128_up", "ts": time.strftime("%Y-%m-%d %H:%M:%S %z"), "tries": 1}
cli = paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(host, port=port, username="root", password=pwd, timeout=20, banner_timeout=20,
            auth_timeout=20, look_for_keys=False, allow_agent=False)
sftp = cli.open_sftp()
b64 = open("mig_verify_4b128.py.b64").read()
sftp.put("mig_verify_4b128.py.b64", "/root/autodl-tmp/mig_verify_4b128.py.b64")
_, out, _ = cli.exec_command("base64 -d /root/autodl-tmp/mig_verify_4b128.py.b64 > /root/autodl-tmp/mig_verify_4b128.py && sha256sum /root/autodl-tmp/mig_verify_4b128.py | cut -c1-16 && stat -c %s /root/autodl-tmp/mig_verify_4b128.py")
r = out.read().decode().split()
rec["sha_remote"] = r[0]; rec["remote_bytes"] = int(r[1])
lh = hashlib.sha256(open("mig_verify_4b128.py","rb").read()).hexdigest()[:16]
rec["sha_local"] = lh; rec["match"] = (rec["sha_remote"] == lh)
cli.close()
json.dump(rec, open("seg_C128_up.json","w"), indent=1)
print(json.dumps(rec))
