import re, sys, hashlib
src_path = "/home/z/my-project/experiments/架构对比图_基座vsCELL-a_habit-cell-deposon_戴夫_20261220/make_arch168.py"
src = open(src_path, encoding="utf-8").read()
REPL = [
 ('"Structure per team-147 design memo (CELL-a, candidate state; 0 canon rewrite) and team-152 K1 (MVP-V1 smoke run, 3-step cap; mechanism-existence only)."',
  '"Structure per the CELL-a design memo (candidate state; 0 canon rewrite) and the MVP-V1 smoke-scale run record (3-step cap; mechanism-existence only)."'),
 ('"Base facts: Qwen/Qwen3-0.6B config.json; local copy sha256_16 660db3b73d788119."',
  '"Base facts: Qwen3-0.6B config.json (public release); pinned copy sha256_16 660db3b73d788119."'),
 ('"Smoke-scale readings: team-152 K1 / receipt 9b9000236dfc5977 (3 seeds, 3 steps)."',
  '"Smoke-scale pilot readings (3 seeds, 3 steps) are not merged into the formal-ring readings."'),
 ('"different side-mounts; 0 canon definition rewritten (A.27).",',
  '"different side-mounts; 0 canon definition rewritten.",'),
 ('"- existence face only (A.49): 0 reach into",',
  '"- existence face only: 0 reach into",'),
 ('"Dashed orange arrows follow team-147 §2.3-2.4; 0 new structure asserted; 0 readings loaded."',
  '"Dashed orange arrows follow the design memo; 0 new structure asserted; 0 readings loaded."'),
 ('"Pre-registered criteria and kill lines (team-147 §3.3-3.4; values pinned in PR-CELL-1 before the run)"',
  '"Pre-registered criteria and kill lines (values pinned in the pre-registration before the run)"'),
 ('"Team-168 figure (format seat). Candidate state, ratification batched; PI one-line reversal reserved. 0 superiority claim is made by this figure."',
  '"Candidate state: final say on the modified structure is reserved to the principal investigator. 0 superiority claim is made by this figure."'),
]
for a, b in REPL:
    assert src.count(a) == 1, ("not exactly once", a[:60], src.count(a))
    src = src.replace(a, b)
# only EN build, output into paper/figures
assert src.count('jobs = [("arch_compare_base_vs_cell_alpha_zh", build_zh_full),\n            ("arch_compare_base_vs_cell_alpha_en_paper7in", build_en_paper)]') == 1
src = src.replace('jobs = [("arch_compare_base_vs_cell_alpha_zh", build_zh_full),\n            ("arch_compare_base_vs_cell_alpha_en_paper7in", build_en_paper)]',
                  'jobs = [("arch_compare_base_vs_cell_alpha_en_paper7in", build_en_paper)]')
old = 'OUT = os.path.join(HERE, "figures")'
assert src.count(old) == 1
src = src.replace(old, 'OUT = "/home/z/my-project/agents/6af678a0a4cfe601fbc337d2/win_paper169_20261220/paper/figures"')
open("make_arch169_paper_en.py", "w", encoding="utf-8").write(src)
print("src sha16", hashlib.sha256(open(src_path,'rb').read()).hexdigest()[:16], "patched sha16", hashlib.sha256(src.encode()).hexdigest()[:16])
