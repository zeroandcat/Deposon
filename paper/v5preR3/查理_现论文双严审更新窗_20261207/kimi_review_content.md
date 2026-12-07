## Verdict

Major revision required: several formal/reporting inconsistencies remain, and the abstract misstates the executed three-arm test as merely prospective.

## MUST-FIX

- [MUST-FIX] **L34, L497–499** — “A pre-registered three-arm design” is described in the abstract as a future test, but the body reports its execution and registered zero-hit gate failure on 2026-11-27. State the executed negative result; do not present the design as merely forthcoming.
- [MUST-FIX] **L133** — “In finite dimension a Lindblad evolution reaches a steady state” is false without additional assumptions. Stationary-state existence does not imply convergence; unitary dynamics and systems with multiple steady sectors are counterexamples. Distinguish existence, convergence, and uniqueness.
- [MUST-FIX] **L270, L501, L621–622** — “\S\ref{sec:ai-disclosure}” labels an unnumbered `\section*`. A normal `\ref` will inherit the preceding numbered-section counter rather than identify “Use of AI tools”. Use an explicit unnumbered-section hyperlink/name or restructure the sectioning. The same latent problem affects `app:versions` and `sec:reproduction`.
- [MUST-FIX] **L314, L391, L449** — “only through its identifier, record key, mass and exergy” contradicts the tombstone definition, which also includes cause, time, and chain pointer. The E3 bit-identity hypotheses must include every body field, consistently with L314 and the K-in statement at L449.
- [MUST-FIX] **L391, L513** — “five read-only probes” is followed by only four probes at L391. Add the omitted inject-line text-field check listed at L513 or correct the count; also explain the skipped A3 label if the A-numbering is intended to be exhaustive.
- [MUST-FIX] **L314, L428** — “\(1+\log_2(1+G.q/Q_{\mathrm{ref}})\)” uses undefined `G`, `G.q`, and `Q_ref`; `phantomK` is defined only much later. Define their types, meanings, and units at first use. Likewise, `c_P` in “charges \(c_P\) to \(R\)” is undefined.
- [MUST-FIX] **L495** — “It is falsifiable by a run inside the candidate region” does not follow for an existential positive-region hypothesis. A null at one operating point rejects that configuration, not the existence of an effect elsewhere in the region. Specify the sampling grid and region-level decision rule, or narrow the falsification statement.
- [MUST-FIX] **L28, L66, L270–285, L489–501** — “2026-12-03” predates incorporated rulings and text dated 2026-12-05 and 2026-12-06. Update the manuscript date or explicitly separate the rev5 build date from the rev5.1 submission date.

## SUGGEST

- [SUGGEST] **L22–23, L228–301** — “CANDIDATE INCREMENT DRAFT (NOT MERGED)” and the unused open-absorption macro are stale source debris. Remove them from the clean submission source; the Chinese characters are confined to comments, but those comments likewise need not be shipped.
- [SUGGEST] **L457, L471, L522** — “its behavioural effect is not significant” overgeneralises heterogeneous, partly underpowered readings. Use the more precise body formulation: no advantage was detected, equivalence was not established, and H4 lacks a registered precision bound.
- [SUGGEST] **L140–142, L386** — The recurrence premise-failure and no-CPTP-inverse arguments are repeated almost verbatim. Retain one full derivation and cross-reference it to reduce the risk of future divergence.
- [SUGGEST] **L161–185, L606–618** — The extensive ruling, exemption, freeze-regeneration, and delegation chronology obscures the scientific argument. Move process history to a repository record and retain only reproducibility-critical fingerprints and access information.
- [SUGGEST] **L266–285** — “three ghosts” explicitly adds no claim, test, or evidence. Consider removing it from the main text or reducing it to a short narrative remark; its present length is disproportionate to its function.
- [SUGGEST] **L203** — “\(\gcouple \ll 1\), \(\gaether \gg 0\)” does not by itself imply \(\eta\gg1\). Since the ratio is declared determinative, express the limit through an explicit relative scaling rather than potentially insufficient independent magnitude conditions.

## QUERY

- [QUERY] **L131, L135** — “\(O\) maps out of \(\Hreal\)” needs a precise domain/codomain statement. Is \(O\) self-adjoint on \(\Htotal\), with \(P_{\mathrm{aether}}OP_{\mathrm{real}}\) selecting its off-diagonal block? State this explicitly and distinguish it from an observable confined to \(\Hreal\).
- [QUERY] **L471** — “whether that arm and the H4 off-arm are the same run” remains unresolved. Can the predecessor records identify the run/arm mapping behind GSM8K \(0.85\), H4-off \(85.0\%\), and H4-on \(86.0\%\), or should the boundary table carry the same unresolved-arm warning?
- [QUERY] **L497** — “a different primary variable” for A-versus-B is not named. Identify that endpoint, its hypothesis, and its numerical tiering rule; also define the unquantified “weak” and “none” tiers.
- [QUERY] **L307, L457–464** — “a system without an executor is not a complete deposon” coexists with repeated deployment-prototype/deposon language. Clarify whether the audited scattering prototype is a partial deposon, a ledger instantiation, or a complete deposon after executor attachment.
- [QUERY] **L462** — “the layer did not alter the carrier's general behaviour” does not follow from zero scores on 19 probe rungs. What independent general-behaviour comparison supports that clause?
- [QUERY] **L626–627** — “\bibliography{v5preR3_related_work}” cannot be audited without the `.bib` file. Supply it and stable identifiers for verification, especially the numerous 2026 entries and repository/predecessor records; key usage alone does not establish bibliographic accuracy.

## Abstract-compression note

Compression to **≤1900 plain characters is feasible**. Retain compressed versions of sentences 1–2 (definition, allocation law, two parameters, generator-based non-return). Merge sentence 3 into sentence 4 as one short tool-layer/metaphor disclaimer, dropping the full metaphor enumeration. Compress sentence 5 to one sentence covering falsification, readback, and the executor. Merge sentences 6–7, but correct their status: audit residual \(2.2\times10^{-16}\); inherited behavioural negative boundary retained; lost-key prediction untested; **the three-arm test was executed and its main gate failed with zero hits on every arm**. Keep sentence 8 as a compact semicolon-separated statement of all four positions, and reduce sentence 9 to one guarantee-versus-benefit sentence. For arXiv metadata, expand custom macros and remove LaTeX emphasis/commands.