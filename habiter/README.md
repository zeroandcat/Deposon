# habiter — deposon v6 modified-model line (Qwen3-0.6B habit layer)

Open-source face of the **Deposon modified-model line** ("魔改线"): a machine-checkable
**habit layer** installed on a Qwen3-0.6B base, developed and verified under the Deposon
research program's pre-registration / death-line methodology (prereg-first, fail-loud,
zero fabrication, fingerprint discipline). This directory is the code + documentation
face of the line; the model artifacts (weights) are enumerated here by SHA-256 and are
**not stored in this repository** (see *Weights note* below).

Maintained by the alice seat (algorithm architect) of the Deposon project. Governance
verdicts quoted verbatim in Chinese carry the project-PI's authority; everything else
on this page is descriptive.

## What this line is

Deposon v6 makes multi-step LLM reasoning machine-recheckable by binding reasoning
steps to "condensate states" (凝子态). The habiter line extends this to a **habit
layer**: an iteratively fine-tuned modification of Qwen3-0.6B whose habit-side state
machine (append-ledger "shadow tape", read_memory semantics, boundary events) is
*observable and hash-checkable*, so that training and evaluation claims can be
re-verified bit-for-bit instead of trusted. All rounds ran as **paired dual-arm
experiments**: `baseline_hablong` (pre-modification long-run arm) vs `treatment`
(habiter2 architecture arm), pre-registered before each exercise.

Key properties enforced by the harness (`cr2_eval.py`):

- **Frozen-data read-only consumption** — every consumed evidence file's SHA-256 is
  gated against a frozen manifest before the run starts (fail-loud on mismatch).
- **Base-model direct verification** — three anchors (key count / first weight hash /
  first loss value) must match before any comparison is trusted.
- **Replay-hash closure (J4)** — offline replay of each arm must reproduce the online
  final state hash bitwise.
- **Wall-cap death line** — hard 1800 s ceiling; no threshold tuned after the fact.
- **Prereg-first** — every exercise round is pre-registered (PR_MGD9 → PR_MGD12) and
  the registration timestamp is verified to precede ignition.

## Files in this directory

| File | What it is |
|---|---|
| `cr2_eval.py` | The round-5 C-R2 paired-evaluation driver (verbatim copy of the machine-exercised artifact, SHA-256 `67fb09fe21f949e6…`) |
| `PR_MGD12_C-R2_preregistration_20261215.md` | Pre-registration for round 5 C-R2 (verbatim copy, SHA-256 `001c53eeaee5a367…`; original filename `PR_MGD12_轮5C-R2评测预注册_20261215.md`) |
| `cr2_summary.json` | Round-5 evaluation summary produced on the training machine (SHA-256 `e46454d66b7d3968…`) |
| `LINEAGE.md` | Full lineage: rounds 1–5, preregistration chain, artifacts, acceptance records |
| `ARTIFACTS.sha256` | SHA-256 manifest of the model artifacts (weights + base + eval evidence) |
| `LICENSE` | Apache-2.0 (this directory; see *License* below) |

## Artifacts (enumerated, not stored here)

The trained artifacts were pulled from the training machine and fingerprint-verified
locally (12/12 SHA-256 matches, total 11,056,545,617 B; manifest
`MANIFEST_pull6.sha256` re-verified in the open-source window):

| Artifact | Role | Size (B) | SHA-256 (first 16) |
|---|---|---|---|
| `ckpt_step_1500.pt` | baseline_hablong final checkpoint (round 4) | 2,384,327,351 | `68f7a2f685661574` |
| `ckpt_step_6000.pt` | treatment habiter2 checkpoint (round 5) | 7,153,009,023 | `8a243ac330f9ad8e` |
| `Qwen3-0.6B/` (10 files) | base model (unmodified) | 1,519,209,243 | `model.safetensors f47f71177f32bcd1` |

`ARTIFACTS.sha256` carries the full per-file hashes. One round-5 intermediate
checkpoint (`ckpt_step_5000.pt`) remained on the training machine (disk-quota
constraint at pull time); its pull-back is a separate pending decision and it is
**not** covered by the manifest above.

### Weights note

Git is the wrong carrier for multi-gigabyte weights. The weights are held intact
offline by the project; their public distribution carrier (e.g., Hugging Face /
ModelScope upload, or Git LFS) is a pending project-owner decision and is **not**
exercised by this commit. The base model `Qwen3-0.6B` is publicly available from the
Qwen team. When the derived checkpoints are published, they will be redistributed
under Apache-2.0 (inherited from the base model license) with the notices preserved.

## Provenance & governance (abridged)

- **Pre-registration chain**: PR_MGD9 (round 3) → PR_MGD10 (round 4 long-arm) →
  PR_MGD11 (M1-a habit-layer judging criteria) → PR_MGD12 (round 5 C-R2). Every round:
  register → freeze → ignite → evaluate → pull → double review.
- **Frozen evaluation data**: the round-5 data domain was frozen at 12:41 (+08:00)
  before ignition (frozen manifest `76281a18d410ce14…`, 39 files); the frozen-sha gate
  verified 11/11 consumed files before evaluation started.
- **Round-5 result face (programmatic)**: gate 11/11 · read_memory 3/3 · base anchors
  3/3 (keys=311, loss_first 8.408946990966797) · dual-arm replay closure J4=True ·
  wall 383.6 s < 1800 s cap · verdict `CR2-EVAL-DONE` (2026-12-15T13:35:32+08:00).
  The in-project acceptance is explicitly **programmatic** (0 value-face): whether the
  habit layer is "good" is a separate substantive judgment, deliberately not asserted
  here and not asserted by the harness. The summary's `evidence_boundary` field states
  the non-generalization boundary verbatim.
- **Open-source authority**: project-PI order 2026-12-15 13:14:46, line 1, verbatim:
  「机1双严审验收后即可将魔改模型及底座拉回与关机并开源」 — after the double strict
  review acceptance, pull back the modified model and its base, shut the machine down,
  and open-source. The double-review verdict was reached (program-face acceptance
  closed); this commit exercises the open-source clause on the code + documentation
  face.

## Reproducing the evaluation

`cr2_eval.py` is the exact file that produced `cr2_summary.json`. It expects:

1. a frozen evaluation-data domain (file list + SHA-256s, as in the preregistration),
2. the two arm checkpoints + base model (see *Artifacts*),
3. the preregistration document (PR_MGD12) on file.

It refuses to run on any hash mismatch (fail-loud, exit code 1) and writes a
`cr2_fail.json` marker instead of results. Reading `PR_MGD12_C-R2_preregistration_20261215.md`
alongside `cr2_eval.py` gives the full judging criteria (M1a-J1–J6) and observation
definitions (OBS-D/H/F/E).

## License

This directory (`habiter/`) is licensed under the **Apache License 2.0** — chosen to
match the Qwen3-0.6B base-model license so the derived checkpoints can be redistributed
under a single license. Third-party notice: `Qwen3-0.6B` is © the Qwen team, Apache-2.0;
the derived checkpoints are derivatives of that base. The repository-root MIT License
continues to cover the rest of this repository unchanged.

## Integrity statement

- No credentials, tokens, hostnames, or secrets are contained in this directory;
  a credential/sensitive-face scan (token/key/password/host word-families) was run as
  a hard gate before commit — 0 hits.
- All `[computed]`-style fingerprints on this page were computed from local bytes at
  commit time; the SHA-256 manifest is machine-generated.
- The evaluation summary is reproduced verbatim from the machine-produced artifact;
  no value was edited, added, or "improved".
