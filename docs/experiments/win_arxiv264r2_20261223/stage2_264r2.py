#!/usr/bin/env python3
"""team-264r2 commit-2 stage: refresh own-window mirror (K1 + evidence subset), scan staged delta, 0 commit here."""
import json, os, re, shutil, subprocess
ROOT = "/home/z/my-project"; A = ROOT + "/agents/6af675ea2ac8b49dca4b0351"; W = A + "/win_arxiv264r2_20261223"; EV = W + "/ev"
REPO = ROOT + "/repos/Deposon"; DST = REPO + "/docs/experiments/win_arxiv264r2_20261223"
src = open(A + "/win_push269_20261222/scan269.py").read(); ns = {}
exec("import re\n" + src[src.index("CRED = {"):src.index("def scan_text")], ns)
CRED, EGRESS, TEXT_EXT = ns["CRED"], ns["EGRESS"], ns["TEXT_EXT"]
# K1/K2 handover copies into the window (byte-exact)
for n in ("爱丽丝_队264r2_投稿包与元数据交付_K1_20261223.md", "回执_爱丽丝_队264r2_投稿包与元数据交付_20261223.md"):
    if os.path.exists(ROOT + "/handover/" + n):
        shutil.copy2(ROOT + "/handover/" + n, W + "/" + n)
        shutil.copy2(ROOT + "/handover/" + n, REPO + "/docs/handover/" + n)  # handover 镜像（docs/handover·byte-exact）
# refresh whole evidence subset mirror (scripts with credential/scan role held back per team-269 precedent)
HELD = {"cred264r2.py", "cred264r2_helper.sh", "push264r2.sh", "mirror264r2.py", "remotetree264r2.py"}
stage2 = os.environ.get("STAGE2", "c2")
inc = [f for f in os.listdir(W) if os.path.isfile(W + "/" + f) and f not in HELD and f != "MANIFEST.sha256" or (f == "MANIFEST.sha256" and stage2 == "final")]
inc += ["ev/" + f for f in sorted(os.listdir(EV))]
if os.path.exists(W + "/MANIFEST.sha256") and stage2 == "final": inc.append("MANIFEST.sha256")
for rel in inc:
    p = DST + "/" + rel; os.makedirs(os.path.dirname(p), exist_ok=True); shutil.copy2(W + "/" + rel, p)
note = open(DST + "/MIRROR_NOTE.md", encoding="utf-8").read()
add = (f"\n- [{stage2}] 刷新＝K1/K2 回执副本＋ev 证据（门前核/编译日志/镜像清单/暂存扫描/commit1/推送日志/三方直证）；留置＝凭据载体 3（cred264r2.py／helper／push264r2.sh）＋扫描脚本 2（mirror264r2.py／remotetree264r2.py）〔value-free-script 规则·队269 先例〕＋build/ 中间件。\n")
if f"[{stage2}]" not in note: open(DST + "/MIRROR_NOTE.md", "a", encoding="utf-8").write(add)
subprocess.run(["git", "-C", REPO, "add", "-A", "-f", "--"] + ["docs/handover/" + n for n in ("爱丽丝_队264r2_投稿包与元数据交付_K1_20261223.md", "回执_爱丽丝_队264r2_投稿包与元数据交付_20261223.md") if os.path.exists(REPO + "/docs/handover/" + n)] + ["docs/experiments/win_arxiv264r2_20261223"], check=True)
names = [n for n in subprocess.run(["git", "-C", REPO, "diff", "--cached", "--name-only", "--diff-filter=AM"], capture_output=True, text=True).stdout.split("\n") if n]
st = subprocess.run(["git", "-C", REPO, "status", "--porcelain"], capture_output=True, text=True).stdout.splitlines()
tot, ip, lines, frame = {}, {}, [], []
for n in names:
    if "PI_帧存_" in n or "PI_批量" in n: frame.append(n)
    if os.path.splitext(n)[1].lower() not in TEXT_EXT: continue
    t = subprocess.run(["git", "-C", REPO, "show", ":" + n], capture_output=True).stdout.decode("utf-8", "ignore")
    for k, rx in CRED.items():
        c = len(rx.findall(t))
        if c: tot[k] = tot.get(k, 0) + c; lines.append(f"CRED {k} x{c} {n}")
    for k, rx in EGRESS.items():
        c = len(rx.findall(t))
        if c: ip[k] = ip.get(k, 0) + c; lines.append(f"IP {k} x{c} {n}")
out = dict(staged_AM=len(names), status_deletions=len([l for l in st if l[:2].strip() == "D"]), frame_named_staged=frame, cred_form_totals=tot, egress_ip_totals=ip, files=len(names))
open(EV + f"/staged_scan_{stage2}.json", "w").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n" + "\n".join(lines) + "\n")
print(json.dumps(out, ensure_ascii=False)); print("\n".join(names))
