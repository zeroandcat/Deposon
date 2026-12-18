#!/usr/bin/env python3
# sftp128_pull.py — 拉回 v1 判死留证（verdict+log byte-exact·队124 G 段形沿）
import os, json, time, hashlib, paramiko

host = os.environ["MHOST"]; port = int(os.environ.get("MPORT", "22")); pwd = os.environ["MPASS"]
pairs = [("/root/autodl-tmp/runs/mig4b128_20261218/verdict_migverify4b.json", "pull_verdict_v1.json"),
         ("/root/autodl-tmp/runs/mig4b128_20261218/migverify_4b_log.txt", "pull_migverify_v1_log.txt"),
         ("/root/autodl-tmp/nohup_4bmig128.log", "pull_nohup_4bmig128_v1.log")]
rec = {"seg": "G128_pull_v1", "ts": time.strftime("%Y-%m-%d %H:%M:%S %z"), "tries": 1, "items": []}
cli = paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(host, port=port, username="root", password=pwd, timeout=20, banner_timeout=20,
            auth_timeout=20, look_for_keys=False, allow_agent=False)
sftp = cli.open_sftp()
def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()[:16]
for remote, local in pairs:
    sftp.get(remote, local)
    _, out, _ = cli.exec_command("sha256sum '%s' | cut -c1-16" % remote)
    rsha = out.read().decode().split()[0]
    lsha = sha16(local)
    rec["items"].append({"remote": remote, "local": local, "sha_remote": rsha, "sha_local": lsha,
                         "bytes": os.path.getsize(local), "match": rsha == lsha})
cli.close()
rec["all_match"] = all(i["match"] for i in rec["items"])
json.dump(rec, open("seg_G128_pull_v1.json","w"), ensure_ascii=False, indent=1)
print(json.dumps(rec, ensure_ascii=False))
