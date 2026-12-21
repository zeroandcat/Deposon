p="make_figs169_paper_en.py"; s=open(p,encoding="utf-8").read()
R=[
('"(e) greedy output change rate (max_new_tokens=32, do_sample=False)\\nbars = Clopper-Pearson 95% CI (computed for this figure; n=50; not registered by the runner)"',
 '"(e) greedy output change rate (32 new tokens, greedy)\\nbars = Clopper-Pearson 95% CI (n=50; computed here, not registered)"'),
("""label=f"pre-registered 5% line (criterion: 95% CI upper bound of the change rate < 5%; registered on_vs_off upper bound = {st['NL_A']['change_rate_ci95_upper']:.4f})\"""",
 """label=f"pre-registered 5% line (95% CI upper bound of the change rate < 5%; registered on_vs_off bound = {st['NL_A']['change_rate_ci95_upper']:.4f})\""""),
('e.set_ylabel("greedy-decoding output change rate (unequal strings / 50, from 0)")', 'e.set_ylabel("greedy output change rate (unequal strings / 50)")'),
('d.set_title("(d) NL-C mechanism interventions on the cell-on state (registered values; no inference)", loc="left")', 'd.set_title("(d) NL-C interventions on the cell-on state (registered)", loc="left")'),
('d.set_xlabel("ΔNLL = NLL(intervened state) - NLL(cell-on) [nat per probe; diamond = mean ± 95% CI; n=50]")', 'd.set_xlabel("ΔNLL = NLL(intervened) - NLL(cell-on) [nat/probe; diamond = mean ± 95% CI; n=50]")'),
('f"raw mean NLL {raw.mean():.4f} nat; relative {m:+.4f} ± {h:.4f}"', 'f"mean NLL {raw.mean():.4f}; rel. {m:+.4f} ± {h:.4f}"'),
("""c.set_title(f"(c) NL-B prompt-line controls (cell-on state; three conditions)\\nPL_IRR_token_match={nl['PL_IRR_token_match']} (registered token counts on the axis labels)", loc="left")""",
 """c.set_title(f"(c) NL-B prompt-line controls (cell-on state)\\nPL_IRR_token_match={nl['PL_IRR_token_match']} (token counts on axis labels)", loc="left")"""),
('"(a) Ablation arms, D readings: n=20 arms (dots = per-probe values; diamond = mean ± 95% CI) + A5/A6/A7/A9 point estimates (stars; no n=20 CI)\\nA9 registered detected=',
 '"(a) Ablation arms: D readings for n=20 arms (dots = per-probe; diamond = mean ± 95% CI) + A5/A6/A7/A9 point estimates (stars)\\nA9 registered detected='),
(' (D_int >= 10·tau_num and |D_add| <= tau_num; runner readout, verbatim)", loc="left")', ' (D_int >= 10·tau_num and |D_add| <= tau_num; runner readout)", loc="left")'),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:60]); s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s); print("patched ok")
