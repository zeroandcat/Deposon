# structure — structural whitelist line (PR_STRC chain, Qwen3-0.6B)

This directory is the open-source face of the **structural whitelist line** — the
model-body branch of the Deposon modified-model line. Where the habit layer
(`../architecture/`) sits *outside* the transformer stack, this line registers a
small set of named state keys *alongside* the Qwen3-0.6B backbone and exercises
them under pre-registered, machine-checkable gates. The base model file stays
**read-only throughout** (BASEDRIFT arm); every addition is whitelist-gated
(KEYMIX arm). Everything here is code + documentation — no checkpoints.

Maintained by the alice seat (algorithm architect) of the Deposon project, same
discipline as the rest of `habiter/`: preregister-first, fail-loud, zero
fabrication, fingerprint every claim.

## Two-stage mirror (how this line is published)

Per the project governance verdict of 2026-12-17 (adopted):

- **Stage 1 — base-architecture face (keys = 311, stable baseline)** is the mirror
  normal form and is published first (this directory).
- **Stage 2 — product face (keys = 314, two exercised rounds)** is carried as
  per-round incremental annotations: the increments reconstruct from the base via
  the two base-anchored patches below, and byte comparison is anchored to the
  base. The round-2 product checkpoint itself remains internal (full-checkpoint
  policy — no placeholders, no partial dumps).

## Exercised chain

| Stage | File | State-dict keys | Whitelist additions | Exercised |
|---|---|---|---|---|
| base | `base_strc_ignite_v1.py` | 311 (baseline) | none — determinism / ablation reference form | 2026-12-16 |
| r1 | `strc_edit_c_v1.py` (form C) | 311 → 313 | `habit_carrier_state[4]` + `habit_carrier_step[]` | 2026-12-17, ignition completed (70.2 s) |
| r2 | `strc_edit_c2_v1.py` (deepened canonical) | 313 → 314 | + `habit_dual_gate[4]` (dual-presence four-key gate face — zero-init placeholder, count-face only, semantics deliberately unfilled) | 2026-12-17, ignition + 30 read-only observation probes × 120 steps (3600 live calls, 130.1 s) |

The whitelist counts exactly three keys; both driver forms assert
`additions ⊆ whitelist ∧ additions ∩ base-311 = ∅ ∧ no base key dropped` at
exercise time (KEYMIX arm).

## Byte-chain (reproduced 2026-12-17, sandbox copies, originals untouched)

- `base_strc_ignite_v1.py` + `patches/strc_edit_patch_c.diff` ≡ `strc_edit_c_v1.py`
  (patch rc=0, `cmp` byte-identical).
- `base_strc_ignite_v1.py` + `patches/strc_edit_patch_c2.diff` ≡ `strc_edit_c2_v1.py`
  (patch rc=0, `cmp` byte-identical) — the r2 patch is **cumulative against the
  base** (it carries the r1 + r2 increments together).
- Recorded honestly: `strc_edit_patch_c2.diff` does **not** apply on top of the r1
  form (rc=1) — both patches are base-anchored by design.

## Machine-checkable gates (ES-STRC four arms, verbatim in the drivers)

- **KEYMIX** — whitelist gate (three added keys, disjoint from the 311 base keys,
  no base key missing).
- **BASEDRIFT** — base file SHA-256 constant assertion before/after exercise.
- **NONFINITE** — numeric gate every 10 steps.
- **WALL+DISK** — hard wall-clock and disk caps.

Determinism face: deterministic-domain paired replay reproduces bitwise
(max|Δ| = 0, fail-loud exit 21 on any non-zero difference); the non-deterministic
observation face shows small run-to-run variation consistent with numerical
noise, and a formal leak reading remains **open** under the project's
two-reading discipline (kept in parallel, not adjudicated away). Program-face
only: no performance, SOTA, or generalization claim is made anywhere in this
directory, by design.

## Out-of-box path

1. Obtain the Qwen3-0.6B base — published on the ModelScope mirror repo
   [`zeroandcat/Deposon_habiter`](https://www.modelscope.cn/models/zeroandcat/Deposon_habiter)
   (`Qwen3-0.6B/`, unmodified, Apache-2.0) or upstream.
2. Run a driver form (`python3 base_strc_ignite_v1.py` / `strc_edit_c_v1.py` /
   `strc_edit_c2_v1.py`) against a local copy of the base in a writable work
   domain; each driver reads its work/base paths from constants at the top of the
   file (point them at your local paths).
3. The whitelist keys register deterministically at exercise time. **No trained
   checkpoint is required or published for this line** — full checkpoints stay
   internal by policy (0 placeholders).

## Files

| File | SHA-256 (first 16) | What it is |
|---|---|---|
| `base_strc_ignite_v1.py` | `7290eb020a87ad53` | base exercise form (keys=311 reference; ES-STRC four arms) |
| `strc_edit_c_v1.py` | `f2462a2b325f6883` | r1 form-C driver (311→313) |
| `strc_edit_c2_v1.py` | `573c1c0d89d62cfe` | r2 deepened canonical driver (313→314; frozen design values D1–D5 in header) |
| `patches/strc_edit_patch_c.diff` | `4c3a20c8b97b77de` | base→r1 increment |
| `patches/strc_edit_patch_c2.diff` | `8f39db595398323d` | base→r2 cumulative increment (r1+r2) |
| `ARTIFACTS.sha256` | — | full-hash manifest of the five files above |

Driver docstrings carry the exercise-window provenance (window IDs, frozen
design values, whitelist domains) verbatim — they are part of the byte-identity
record and are kept unchanged.

## Round-3 preset note

Round-3 candidate presets exist in the project staging archive as comment-state
skeletons (AST-identical to the r2 canonical, 0 behavior change; fingerprinted).
They are **not** published here — per discipline, preset skeletons sync to the
mirror only after their round is actually exercised (per-round incremental
annotation, stage-2 mirror rule above).

## License

Apache-2.0 (inherited from `habiter/` licensing; base model Apache-2.0 with
upstream notices preserved).
