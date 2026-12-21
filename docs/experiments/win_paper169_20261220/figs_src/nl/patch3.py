p="make_figs169_paper_en.py"; s=open(p,encoding="utf-8").read()
R=[
('bars = Clopper-Pearson 95% CI (n=50; computed here, not registered)", loc="left")', 'bars = Clopper-Pearson 95% CI (n=50; computed here, not registered)", loc="left", fontsize=8.0)'),
('d.set_xlabel("ΔNLL = NLL(intervened) - NLL(cell-on) [nat/probe; diamond = mean ± 95% CI; n=50]")', 'd.set_xlabel("ΔNLL = NLL(intervened) - NLL(cell-on) [nat/probe; diamond = mean ± 95% CI; n=50]", fontsize=8.2)'),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:60]); s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s); print("ok")
