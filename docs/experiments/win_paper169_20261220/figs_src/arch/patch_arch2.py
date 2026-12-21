import hashlib
p="make_arch169_paper_en.py"; s=open(p,encoding="utf-8").read()
R=[('"loss.backward() -> optimizer step (C3 numeric regime)"','"loss.backward() -> optimizer step (standard training)"'),
('s.t(bx0 + 8, 442, "Pressure governor (ALG-CELL-4)"','s.t(bx0 + 8, 442, "Pressure governor"'),
('s.t(bx0 + 8, 574, "Credit ledger (ALG-CELL-5)"','s.t(bx0 + 8, 574, "Credit ledger"'),
('"  observe; thermo_core read-only",','"  observed read-only by the core bookkeeping",'),
('"  0 new dimension (3+1+1); C3 regime (W-5)",','"  0 new dimension added; inherited numeric regime",'),
('("G2 folded mount", "ALG-CELL-1/2, k = 2")','("G2 folded mount", "folded modulation, k = 2")'),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:50]); s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s); print("ok", hashlib.sha256(s.encode()).hexdigest()[:16])
