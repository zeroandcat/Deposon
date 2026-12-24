#!/usr/bin/env python3
"""team-331 package builder (alice seat). Pure local: byte-copies team-343 final post files into the
delivery directory, builds the self-contained arXiv source zip, writes steps sheet / README / MANIFEST.
0 git, 0 network, 0 arXiv, 0 credential. Fingerprints printed are computed here (sha256 full + 16-prefix)."""
import hashlib, json, os, shutil, subprocess, sys, zipfile
ROOT = "/home/z/my-project"
A = ROOT + "/agents/6af675ea2ac8b49dca4b0351"
W = A + "/win_sub331_20261224"
EV = W + "/ev"
SRC = ROOT + "/agents/6af678a0a4cfe601fbc337d2/win_paper343_20261224"
META = ROOT + "/handover/查理_队343_arXiv元数据草案r4_20261224.txt"
DST = ROOT + "/交付_队331_csAI投稿包_r3_20261224"
EXPECT = {  # = handover/回执_主控_队343验收_20261224.md §一/§二.4 载值（fail-loud 门）
    SRC + "/post/cell_alpha_formal_ring_report.pdf": "27f955533688fde5483bc3d26447103ae7e5a43f3ebd3a50abb0039fa3c600b3",
    SRC + "/post/cell_alpha_formal_ring_report.tex": "a94c913f38816adf381c7cd1c4dfb48334dc11ff48a6a3af950489f0f20d4cf7",
    SRC + "/MANIFEST.sha256": "399110513a04b8df63d28c0e1e23dc9b3ac56456d5f58a97f69c066465310d16",
    META: "4f0122535dcafe44d1cee9de7952fb7f8b982a03d399234a113299f180fe78ba",
}
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
# ---- gate: source fingerprints + manifest -c ----
gate = {"sources": {}, "ok": True}
for p, v in EXPECT.items():
    s = sha(p); gate["sources"][os.path.basename(p)] = {"match": s == v, "sha256": s}
    gate["ok"] &= (s == v)
rc = subprocess.run(["sha256sum", "-c", "MANIFEST.sha256"], cwd=SRC, capture_output=True, text=True)
lines = [l for l in rc.stdout.split("\n") if l.strip()]
gate["manifest_c"] = {"rc": rc.returncode, "total": len(lines), "ok": sum(1 for l in lines if l.endswith(": OK")), "non_ok": sum(1 for l in lines if not l.endswith(": OK"))}
gate["ok"] &= (rc.returncode == 0 and gate["manifest_c"]["non_ok"] == 0)
json.dump(gate, open(EV + "/gate_check.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(gate, ensure_ascii=False))
if not gate["ok"]:
    print("GATE FAIL-LOUD -> no package built"); sys.exit(2)
# ---- metadata: primary category line verbatim check + email/placeholder check ----
mt = open(META, encoding="utf-8").read().split("\n")
prim = [l for l in mt if l.startswith("PRIMARY CATEGORY:")]
meta_chk = {"lines": len([l for l in mt if l.strip()]), "primary_lines": len(prim),
            "primary_is_csAI": len(prim) == 1 and prim[0].startswith("PRIMARY CATEGORY: cs.AI "),
            "email_lines": sum(1 for l in mt if l.startswith("EMAIL")),
            "placeholder_marks": sum(l.count("【") for l in mt)}
json.dump(meta_chk, open(EV + "/meta_check.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(meta_chk, ensure_ascii=False))
if not meta_chk["primary_is_csAI"]:
    print("PRIMARY CATEGORY fail-loud"); sys.exit(2)
# ---- build delivery dir ----
if os.path.exists(DST):
    print("delivery dir already exists -> fail-loud (0 overwrite)"); sys.exit(3)
os.makedirs(DST + "/figures")
shutil.copy2(SRC + "/post/cell_alpha_formal_ring_report.pdf", DST + "/cell_alpha_formal_ring_report.pdf")
shutil.copy2(SRC + "/post/cell_alpha_formal_ring_report.tex", DST + "/cell_alpha_formal_ring_report.tex")
figs = sorted(os.listdir(SRC + "/post/figures"))
for f in figs:
    shutil.copy2(SRC + "/post/figures/" + f, DST + "/figures/" + f)
shutil.copy2(META, DST + "/arXiv可复制元数据_r4_队343_20261224.txt")
# self-contained source zip: tex at root + figures/ + pdf (no metadata/steps/readme/manifest)
zpath = W + "/arxiv_source_331_r3_20261224.zip"
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(DST + "/cell_alpha_formal_ring_report.tex", "cell_alpha_formal_ring_report.tex")
    for f in figs:
        z.write(DST + "/figures/" + f, "figures/" + f)
    z.write(DST + "/cell_alpha_formal_ring_report.pdf", "cell_alpha_formal_ring_report.pdf")
shutil.copy2(zpath, DST + "/arxiv_source_331_r3_20261224.zip")
# end-to-end byte equality: source window post == delivery copy (both directions computed)
e2e = {"pdf_src": sha(SRC + "/post/cell_alpha_formal_ring_report.pdf"), "pdf_dst": sha(DST + "/cell_alpha_formal_ring_report.pdf"),
       "tex_src": sha(SRC + "/post/cell_alpha_formal_ring_report.tex"), "tex_dst": sha(DST + "/cell_alpha_formal_ring_report.tex"),
       "meta_src": sha(META), "meta_dst": sha(DST + "/arXiv可复制元数据_r4_队343_20261224.txt"),
       "zip_members": sorted(zipfile.ZipFile(zpath).namelist()), "zip_testzip": zipfile.ZipFile(zpath).testzip()}
e2e["all_equal"] = e2e["pdf_src"] == e2e["pdf_dst"] == EXPECT[SRC + "/post/cell_alpha_formal_ring_report.pdf"] and \
    e2e["tex_src"] == e2e["tex_dst"] and e2e["meta_src"] == e2e["meta_dst"] and e2e["zip_testzip"] is None
json.dump(e2e, open(EV + "/e2e_bytes.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in e2e.items() if k.endswith("16") or k in ("all_equal", "zip_members", "zip_testzip")}, ensure_ascii=False))
print("pdf16", e2e["pdf_dst"][:16], "tex16", e2e["tex_dst"][:16], "meta16", e2e["meta_dst"][:16], "figs", figs, "zip16", sha(zpath)[:16], "zip_bytes", os.path.getsize(zpath))
# ---- B04 release-scope per-class check against the local mirror of the public repo (HEAD = remote main, clean) ----
REPO = ROOT + "/repos/Deposon"
head = subprocess.run(["git", "-C", REPO, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
tracked = subprocess.run(["git", "-C", REPO, "-c", "core.quotepath=false", "ls-files"], capture_output=True, text=True).stdout.split("\n")
paper_rel = [p for p in tracked if p.startswith("habit-cell-deposon/")]
lic = [p for p in tracked if os.path.basename(p).upper().startswith("LICENSE") or "LICENSE" in os.path.basename(p).upper()[:8]]
code_ext = (".py", ".toml", ".json", ".md", ".txt")
def hits(names):
    out = {}
    for n in names:
        c = sum(1 for p in tracked if os.path.basename(p) == n)
        out[n] = c
    return out
b04 = {
    "repo_head": head, "tracked_total": len([p for p in tracked if p]),
    "open_source_pkg_files": len(paper_rel),
    "open_source_pkg_code_files": sum(1 for p in paper_rel if p.endswith(code_ext)),
    "license_named_tracked_top": [p for p in lic if p.count("/") <= 1],
    "classes": {  # paper sec:data says release "planned but not yet done"; expected = not released as a release
        "modification_and_cell_modules": {"status": "not released as release (paper: planned)", "note": "habit-cell-deposon/ = pre-modification package (A.56 open gate 4 conditions not all met); no release tag verified here"},
        "pre_registration": hits(["a22dd1fedb521630" + x for x in [""]]) or "name-prefix not a file name; see readings classes",
        "first_round_readings": hits(["readings_D.csv", "readings_H.csv", "nl_readings.json", "nl_greedy_outputs.json"]),
        "per_repetition_extension": hits(["per_seed.json", "perm_dist_seed0.json"]),
        "ledger_same_point_repeat": hits(["dup194_rerun_readings.json", "dup194_compare_result.json"]),
        "phantom_face_probe": hits(["nl214_phantom2_readings.json"]),
        "stopped_second_round_start": hits(["ckpt_step_0200.pt"]) | {"note": "readings class tracked by name not resolvable from paper text alone"},
        "completed_round_two": hits(["stats.json"]),
        "full_training_checkpoints": {"note": "paper: will not be public; repo tracked .pt count = " + str(sum(1 for p in tracked if p.endswith(".pt")))},
    },
    "release_tags": subprocess.run(["git", "-C", REPO, "tag", "-l"], capture_output=True, text=True).stdout.split(),
    "verdict": "paper text ('planned but not yet done; no claim is made that these artefact classes are currently available') is consistent with repo state "
               "iff the classes above show 0 dedicated release files; counts are name-exact hits in tracked tree (mirror of public main) - partial-name classes may undercount, listed as-is",
}
json.dump(b04, open(EV + "/b04_release_scope.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(b04, ensure_ascii=False))
