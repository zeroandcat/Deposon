# habiter — deposon v6 modified-model line (Qwen3-0.6B habit layer)

Open-source face of the **Deposon modified-model line** ("魔改线"): a machine-checkable
**habit layer** installed on a Qwen3-0.6B base, developed and verified under the Deposon
research program's pre-registration / death-line methodology (prereg-first, fail-loud,
zero fabrication, fingerprint discipline). This directory is the code + documentation
face of the line — **including the modified architecture itself** (`architecture/`, v2
supplement) and its exercised round chain (`rounds/`, v2 supplement). The **ontology
checkpoint** (`ckpt_step_6000.pt`, treatment terminal) and the Qwen3-0.6B base are
**published on the ModelScope mirror**
[`zeroandcat/Deposon_habiter`](https://www.modelscope.cn/models/zeroandcat/Deposon_habiter)
(2026-12-16, PI order: 「本体不开源叫什么开源」); training fragments are trimmed per the
same order (see *Artifacts* and *Weights note* below).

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

## The modified architecture (habit-herald)

The line's modified architecture is the **habit-herald habit layer** — a five-layer
one-way reduction with an execution feedback loop, sitting *outside* the transformer
stack (event-driven, read-only observation of the backbone, no parameter write-back)
per the kimi-adjudicated design (`architecture/DESIGN_habit-herald_kimi_adjudicated_20261214.md`).
Its implementation is included verbatim:

- `architecture/habsota_core.py` — the habit layer's seven modules
  (`HabitStateCarrier` / `CueRegistry` / `RoutineLedger` / `RewardAllocator` /
  `FormationReducer` (sole state-transition committer) / `HabitTelemetry` /
  `HabitEventTape`), with dual-aspect (双象) machine checks, atomic persistence
  (tmp+fsync+rename, `record_hash`/`tape_tip` chaining, genesis replay), and the
  conservation ledger left untouched. The `dual_presence` four-key check is carried
  verbatim from the vendor preview segment (anchor `99f2db439b346a77`).
- `architecture/habit_tx.py` — the habit transaction / append-ledger "shadow tape"
  read-memory semantics layer.
- `architecture/DESIGN_*.md` — the design chain, copied verbatim (2026-12-08
  architecture-level dual-bind design → 2026-12-13 polished-final → 2026-12-14
  kimi-adjudicated habit-herald final). Canon constraint (守正创新): the two-organ
  (双象器官) / true-double-binding designs are inherited, never replaced; the
  X1–X10 canon red lines are stated in `habsota_core.py`'s header verbatim.

## Round chain (exercised drivers + preregistrations)

`rounds/` carries the machine-exercised ablation/evaluation drivers and their
pre-registrations, all verbatim copies fingerprint-identical to the project
evidence archive:

| File | Round / role |
|---|---|
| `rounds/PR_MGD9_round3_preregistration_20261215.md` | R3 pre-registration |
| `rounds/abl_r3_matrix.py` + `rounds/config_r3.json` | R3 ablation-matrix driver |
| `rounds/PR_MGD10_round4_longarm_preregistration_20261215.md` | R4 long-arm pre-registration |
| `rounds/abl_r4_longarm.py` + `rounds/config_r4.json` | R4 long-arm driver (1500 steps) |
| `rounds/PR_MGD13_r5_ablation_preregistration_20261215.md` | R5 real-machine ablation re-verification pre-registration |
| `rounds/r5ablate_harness.py` | R5 ablation re-verification harness (PR_MGD13 exercise) |

(The round-5 C-R2 evaluation face — `cr2_eval.py` + `PR_MGD12` — remains at this
directory's top level, unchanged from the first open-source commit. PR_MGD11's
original lives in the project archive; its fingerprint is recorded in `LINEAGE.md`.)

## Structural whitelist line (`structure/`)

The model-body branch of the line: a three-key whitelist (`habit_carrier_state[4]`,
`habit_carrier_step[]`, `habit_dual_gate[4]`) registered alongside the Qwen3-0.6B
backbone and exercised under the ES-STRC four-arm gates (KEYMIX / BASEDRIFT /
NONFINITE / WALL+DISK), base file read-only throughout. Two rounds exercised
(2026-12-17: 311→313→314). Published per the two-stage mirror rule (2026-12-17
governance verdict): the **base-architecture face (keys=311)** is the mirror
normal form; the **product face (keys=314)** syncs as per-round incremental
annotations, reconstructible from the base via the two base-anchored patches —
byte-chain re-verified 2026-12-17 (`cmp` byte-identical ×2). No trained
checkpoint is published for this branch (full-checkpoint policy, 0 placeholders).
See `structure/README.md` for the chain, gates, and out-of-box path.

## Files in this directory

| File | What it is |
|---|---|
| `architecture/` | The modified architecture itself (habit-herald habit layer code + design chain, v2 supplement — see above) |
| `rounds/` | The exercised round chain: R3/R4/R5-ablation drivers, configs, pre-registrations (v2 supplement — see above) |
| `structure/` | The structural whitelist line: base/r1/r2 exercise forms + base-anchored patches + manifest (2026-12-17 supplement — see above) |
| `cr2_eval.py` | The round-5 C-R2 paired-evaluation driver (verbatim copy of the machine-exercised artifact, SHA-256 `67fb09fe21f949e6…`) |
| `PR_MGD12_C-R2_preregistration_20261215.md` | Pre-registration for round 5 C-R2 (verbatim copy, SHA-256 `001c53eeaee5a367…`; original filename `PR_MGD12_轮5C-R2评测预注册_20261215.md`) |
| `cr2_summary.json` | Round-5 evaluation summary produced on the training machine (SHA-256 `e46454d66b7d3968…`) |
| `LINEAGE.md` | Full lineage: rounds 1–5, preregistration chain, artifacts, acceptance records |
| `ARTIFACTS.sha256` | SHA-256 manifest of the model artifacts (weights + base + eval evidence) |
| `ckpt_fields.json` | Judgment-field face of all checkpoint carriers (step/identity/role per artifact + training-chain rotation log + binary key structure) — the trim's companion record |
| `LICENSE` | Apache-2.0 (this directory; see *License* below) |

## Artifacts (ontology published · fragments trimmed)

The trained artifacts were pulled from the training machine and fingerprint-verified
locally (12/12 SHA-256 matches, total 11,056,545,617 B; manifest
`MANIFEST_pull6.sha256` re-verified in the open-source window). Per the PI
ckpt-slim-down order (2026-12-16 14:29, 「碎片没必要保持完整…请处理以腾空间」), the
fragment face was trimmed after judgment-field extraction (`ckpt_fields.json`):

| Artifact | Role | Size (B) | SHA-256 (first 16) | Public face |
|---|---|---|---|---|
| `ckpt_step_6000.pt` | **ontology checkpoint** — treatment habiter2 terminal (round 5) | 7,153,009,023 | `8a243ac330f9ad8e` | **Published** (ModelScope) |
| `Qwen3-0.6B/` (10 files) | base model (unmodified, Apache-2.0) | 1,519,209,243 | `model.safetensors f47f71177f32bcd1` | **Published** (ModelScope, `Qwen3-0.6B/`) |
| `ckpt_step_1500.pt` | baseline_hablong final checkpoint (round 4) | 2,384,327,351 | `68f7a2f685661574` | Excluded from public manifest (adopted policy); local copy slimmed 2026-12-16 after field extraction — fingerprint stands as the record |

`ARTIFACTS.sha256` carries the full per-file hashes. Round-5 intermediate
checkpoints (`ckpt_step_1000…5000`) were rotated in place by the training driver and
never pulled (`ckpt_step_5000.pt` machine-residual remains a separate pending
decision, machine now shut down — **not** covered by any public manifest, never
published).

### Weights note

The public distribution carrier is the ModelScope model repo
**[`zeroandcat/Deposon_habiter`](https://www.modelscope.cn/models/zeroandcat/Deposon_habiter)**.
Published 2026-12-16 under the PI orders 「开源只需要裁剪出必要断点」 and
「本体不开源叫什么开源」:

- `ckpt_step_6000.pt` — the ontology checkpoint (treatment terminal, round-5 frozen
  domain D11), 7,153,009,023 B, SHA-256 `8a243ac330f9ad8e…`, uploaded and
  size-verified against the local pull manifest;
- `Qwen3-0.6B/` — the unmodified base model (10 files, upstream Apache-2.0 notices
  preserved verbatim).

Not published: intermediate checkpoints (rotated), the baseline anchor
`ckpt_step_1500.pt` (out of the public manifest per the adopted 乙 policy; local copy
slimmed 2026-12-16 after judgment-field extraction), training logs, and resume-state
twins. Judgment after the trim relies on the extracted field face
(`ckpt_fields.json`: per-artifact step/identity/role + the training-chain rotation
log) plus the manifests — no fragment binary re-read is required. The derived
checkpoints are redistributed under Apache-2.0 (inherited from the base-model
license) with upstream notices preserved.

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
- **v2 supplement authority**: project-PI propositions 2026-12-16 09:46:37, verbatim:
  「模型及底座开源应包含最新魔改架构」 (the open-source model+base face should include
  the latest modified architecture) and 「模型及底座开源不应包含无必要的训练碎片」
  (…and should not include unnecessary training fragments). The v2 supplement commit
  adds `architecture/` + `rounds/` under proposition 1; under proposition 2 the
  directory carries code + documentation only — no intermediate checkpoints, logs,
  or other training by-products (see `LINEAGE.md` for the fragment-classification
  ledger of the offline weight carrier).
- **Publication & trim authority**: project-PI orders 2026-12-16 14:29:58 / 14:34:50,
  verbatim: 「ckpt太大了，碎片没必要保持完整吧请处理以腾空间，开源只需要裁剪出必要断点
  吧，判读只需要提取出必要字段吧，我说的是开源端与远端仓相应readme与handoff更新，授权责」
  and 「本体不开源叫什么开源」. Exercised 2026-12-16: the ontology checkpoint and base
  published on ModelScope; the fragment face (resume-state twins + the out-of-manifest
  baseline anchor) slimmed locally after judgment-field extraction
  (`ckpt_fields.json`).
- **Structural-line open-source & mirror authority**: project-PI order 2026-12-17
  14:41:53, verbatim: 「如果实机验证发现了硬缺陷，下轮在dsh辅助下继续实机修复并验证，
  小模型实现未发现硬缺陷则开源与迁移」 — the small-model implementation surfaced no
  hard defect (the ablation two-reading was adjudicated to the numerical-noise
  reading on 2026-12-17, leak reading kept in parallel), so the open-source &
  migration clause unlocked and this `structure/` supplement exercises it. The
  two-stage mirror rule (base keys=311 normal form first; product keys=314 as
  per-round incremental annotations; byte comparison anchored to the base) follows
  the same-day governance verdict adopting the mirror-path proposal.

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
  a hard gate before c