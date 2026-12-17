# LINEAGE — habiter modified-model line, rounds 1–5

Full provenance ledger of the modified-model line ("魔改线") whose open-source face
this directory carries. All fingerprints are SHA-256 truncated to 16 hex chars
(`sha256_16`), computed from local bytes; artifact-level hashes live in
`ARTIFACTS.sha256`. Governance documents referenced below live in the project's
internal archive; this page records their identity (name + fingerprint) so any
internal auditor can re-verify byte-for-byte.

## 0. Authority chain (why this directory exists)

- **PI order 2026-12-15 13:14:46** (frame archive `b1107299a4cc7a2d`), line 1, verbatim:
  「机1双严审验收后即可将魔改模型及底座拉回与关机并开源」 — after the double strict
  review acceptance of machine-1 work, pull back the modified model and its base,
  shut the machine down, and open-source.
- **Double strict review acceptance** (2026-12-15 14:2x): in-project leg (mechanical
  five-evidence check) + external kimi leg converged to one verdict — "程序面验收收口"
  (program-face acceptance closed; judgment doc `e009fc5829913663`, acceptance receipt
  `8ee972338b726f8a`) → the open-source clause unlocked.
- **Pull-back acceptance** (2026-12-15 14:4x, receipt `3973523009bbd180`): 12 artifacts
  11,056,545,617 B pulled and verified 12/12 SHA-256 matches (`MANIFEST_pull6.sha256`
  `e1bd62ca39f77e58`); machine shut down (TCP refused 14:41, GPU released).
- **Open-source window** `6b20d43c841a8b944c5ff4a5` (alice seat): inventory → license /
  README / lineage preparation → credential-scan hard gate → this commit (carrier 甲 =
  code + documentation via the three-repo PAT path; npm publish excluded; model-weight
  carrier deliberately left to a separate decision).

## 1. Design lineage (before round 1)

| Document | Role | sha256_16 | Open-source face |
|---|---|---|---|
| 爱丽丝_架构级真双绑魔改设计案_20261208 | architecture-level dual-bind modification design | `8cf354214d9d63f7` | `architecture/DESIGN_architecture_dual_bind_20261208.md` (verbatim copy, v2) |
| 爱丽丝_魔改架构设计_打磨至臻定稿_20261213 | polished-final architecture design (canon-checked) | `28d009867ea32bf8` | `architecture/DESIGN_polished_final_20261213.md` (verbatim copy, v2) |
| 爱丽丝_kimi主决架构设计_habitSOTA魔改与插件_20261214 | kimi-adjudicated final architecture (habit-herald) | `9ad9c408ffb90a70` (77,842 B) | `architecture/DESIGN_habit-herald_kimi_adjudicated_20261214.md` (verbatim copy, v2) |

Canon constraint: all modifications stay inside the Deposon sci-fi physics baseline
(守正创新 canon; PI order 2026-12-13 20:27:30) — the two-organ (双象器官) / true
double-binding designs are inherited, never replaced.

## 2. Exercise rounds (each: preregister → freeze → ignite → evaluate → pull → double review)

| Round | Window | Date | Prereg | Exercise record | Key artifacts |
|---|---|---|---|---|---|
| R1 | 机1魔改实践行使窗 `6b1e72d04e580315d8b9b7a9` | 12-13 | (practice window; PI 1213 18:18:40 frame) | receipt `4fa7ea260fefab8d` | first Qwen3-0.6B modification practice |
| — | habit-SOTA魔改实施行使窗 `6b1ecb3a4e580315d8ba1579` | 12-14 | kimi-主决 architecture (above) | receipt `55c3cf872039dfbe` | habit-herald implementation on machine-1 |
| R2 | 机1habitSOTA迭代轮2行使窗 | 12-14 | (iteration) | receipt `f5c50f2f8a8ee3e5` | habiter2 architecture consolidated |
| R3 | 魔改线轮3行使窗 | 12-15 | PR_MGD9 `cde79bc0fc19d1a2` (`abl_r3_matrix.py` `eea5d48bd456ac06`) | exercise doc `4f113f5466c6d3db` | ablation matrix R3; **double-strict-review pass (R3-J1–J6 all pass)** |
| R4 | 魔改线轮4长臂行使窗 `6b20ab00841a8b944c5fd709` | 12-15 | PR_MGD10 `a3d6369120b4712c` (`abl_r4_longarm.py` `2a6ef5f726f378f1`) | exercise doc `11341c6db7e38690` | long-arm 1500-step run; `ckpt_step_1500.pt` `68f7a2f685661574` |
| R5 | 轮5 C-R2 评测链 | 12-15 | PR_MGD11 `fee591cb411b002d` (criteria) + PR_MGD12 `001c53eeaee5a367` (this dir) | `cr2_eval.py` `67fb09fe21f949e6` | `cr2_summary.json` `e46454d66b7d3968`; verdict `CR2-EVAL-DONE` 13:35:32 |

The R3/R4 ablation drivers (`abl_r3_matrix.py`, `abl_r4_longarm.py`) and their
configs were held in the project evidence archive (fingerprints above) at the first
open-source commit, referenced rather than copied to keep that commit scoped to the
round-5 evaluation face (scope decision recorded in the window receipt; "a later
commit may add them after owner confirmation").

**Fulfilled — v2 supplement (2026-12-16)**: project-PI propositions 2026-12-16
09:46:37 — 「模型及底座开源应包含最新魔改架构」 / 「模型及底座开源不应包含无必要的
训练碎片」 — confirmed the owner side. The v2 commit adds, verbatim and
fingerprint-identical to the archive: the habit-herald implementation
(`architecture/habsota_core.py` `560ffd5e06dc10e7`, `architecture/habit_tx.py`
`450a3b620062d0ca`), the R3 driver + config (`rounds/abl_r3_matrix.py`
`eea5d48bd456ac06` + `rounds/config_r3.json` `e73e2576611388ff`), the R4 driver +
config (`rounds/abl_r4_longarm.py` `2a6ef5f726f378f1` + `rounds/config_r4.json`
`bea32902882032b6`), the R5-ablation harness (`rounds/r5ablate_harness.py`
`de8a78b56d0a29a9`, PR_MGD13 exercise), the pre-registration chain copies
(PR_MGD9 `cde79bc0fc19d1a2` / PR_MGD10 `a3d6369120b4712c` / PR_MGD13
`165dae2f25618808`), and the §1 design chain. The R5-ablation face (PR_MGD13
`165dae2f25618808` + harness, exercise receipt `bee901e02c06ccdb`, window acceptance
`a6baadf27b1538e9`) extends the §2 table above as the round-5 re-verification leg.
PR_MGD11's original (M1-a criteria, `fee591cb411b002d`) was not reachable in the
exercising seat's tree at commit time — honestly noted, fingerprint stands as
recorded; its inclusion remains a separate pending item. The next exercised round
in flight (migration smoke test, PR_MGD14) has no completed record yet and is
deliberately NOT included (0 pre-fill).

## 3. Frozen evaluation-data domain (round 5)

- Frozen at 2026-12-15 12:41 (+08:00), before PR_MGD12 upload (13:26:44) and before
  ignition (13:29:01) — "register-and-freeze first, exercise second" verified
  mechanically from timestamps.
- Frozen manifest: `76281a18d410ce14` / 27,157 B — six domains (S1–S6), 39 files
  present-frozen (34,202,304 B), 3 domains honestly annotated absent (base-model
  local copy, large weights, machine live-state) and later closed by the pull-back
  acceptance.
- The round-5 consumed set (11 files) passed the frozen-sha gate 11/11 before
  evaluation; `read_memory` sealed texts verified 3/3; base-model direct anchors 3/3
  (keys=311 · w_first `50d3e89eaedab9dc` · loss_first 8.408946990966797).

## 4. Artifact ledger (local, verified)

Pulled 2026-12-15 14:23–14:39, verified 12/12 SHA-256 matches in the open-source
window (total 11,056,545,617 B):

- `ckpt_step_1500.pt` — baseline_hablong final (R4), 2,384,327,351 B, `68f7a2f685661574`
- `ckpt_step_6000.pt` — treatment habiter2 (R5; round-5 frozen-domain D11), 7,153,009,023 B, `8a243ac330f9ad8e`
- `Qwen3-0.6B/` — base model, 10 files, 1,519,209,243 B (`model.safetensors f47f71177f32bcd1`; includes upstream `LICENSE`, `README.md`, tokenizer set)

Machine-residual (not pulled, separate pending decision): `ckpt_step_5000.pt`
(R5 intermediate; recorded sha256_16 prefix/suffix `b7352c9d…841d` in the
acceptance receipt; disk-quota constraint documented there).

### Update 2026-12-16 — publication & trim (PI 14:29:58 / 14:34:50 orders)

PI ordered (verbatim): 「ckpt太大了，碎片没必要保持完整吧请处理以腾空间，开源只需要
裁剪出必要断点吧，判读只需要提取出必要字段吧，我说的是开源端与远端仓相应readme与
handoff更新，授权责」＋「本体不开源叫什么开源」. Exercised the same day (alice seat,
window win_ckslim_20261216):

- **Published** on ModelScope `zeroandcat/Deposon_habiter`: the ontology checkpoint
  `ckpt_step_6000.pt` (7,153,009,023 B, remote size byte-exact vs pull manifest) and
  the base `Qwen3-0.6B/` (10 files) — the model+base open-source face.
- **Trimmed locally after judgment-field extraction** (`ckpt_fields.json`, new in
  this directory): the 14 same-step resume-state twins (`ckpt_resume_*.pt`,
  training-state redundancy — theta/rng/ledger family, judgment keys stand in the
  field face) across the five 4B arm chains, and the baseline anchor
  `ckpt_step_1500.pt` (2,384,327,351 B — already excluded from the public manifest
  by the adopted 乙 policy). Freed 4,133,345,549 B. Deleted paths + full SHA-256
  stand recorded in the window ledger; the retained 15 carriers re-verified 15/15
  byte-identical post-trim. The fingerprints above remain the authoritative record
  for all trimmed fragments.

Round-5 evaluation evidence (pulled 13:36–13:37, 12/12 matches): `cr2_summary.json`,
`cr2_console.log`, `cr2_done.marker` (`CR2-EVAL-DONE 2026-12-15T13:35:32+0800`),
watchdog face logs, chain-done post body — the summary face is copied verbatim into
this directory; the console trace (`cr2_console.log`, sha256_16 `29c644e6efa7230d`)
is fingerprinted in `ARTIFACTS.sha256` but not committed (this repository's
`.gitignore` excludes `*.log` by convention), and the rest live in the project
evidence archive.

## 5. What the round-5 numbers mean (and do not mean)

The acceptance is explicitly **program-face only** (0 value-face): the harness and
the reviewers verified that the evaluation ran closed, frozen, anchored, and within
caps — not that the habit layer outperforms anything. `cr2_summary.json` carries
`evidence_boundary` verbatim: the run covers 6000 steps × 3 sealed texts × maxlen 64
and supports stability / convergence / mechanics claims only; no SOTA or
generalization claim is made anywhere in this directory, by design. Substantive
reading of the numbers is a separate, deliberately-unexercised judgment.

## 6. Integrity

- Fingerprints in this file were computed at commit time from local bytes (0 prefilled).
- Credential/sensitive scan over this directory: 0 hits (hard gate, token/key/password/host word-families).
- Round-5 summary and console are byte-identical copies of machine-produced artifacts.

## 7. Structural whitelist line (model-body branch, 2026-12-16/17)

Separate sub-line of the 魔改线: structural whitelist keys registered alongside the
Qwen3-0.6B backbone (PR_STRC preregistration chain, fingerprint `8fad7bc6f9ae6177`
in the project archive), distinct from the habit-layer line above — no overlap of
artifacts, carriers, or checkpoints.

- **R1 (2026-12-17)**: form-C driver, keys 311→313, whitelist additions
  `habit_carrier_state[4]` + `habit_carrier_step[]`; ignition completed 70.2 s.
- **R2 (2026-12-17)**: deepened canonical driver (frozen design values D1–D5),
  keys 313→314, + `habit_dual_gate[4]` (dual-presence gate face, zero-init,
  semantics deliberately unfilled); ignition + 30 read-only observation probes ×
  120 steps (3600 live calls, 130.1 s). Product checkpoint stays internal
  (full-checkpoint policy; machine-side, currently unreachable — recorded, not
  synced, per the mirror rule below).
- **Verification face**: deterministic-domain paired replay bitwise (max|Δ|=0,
  fail-loud exit 21); non-deterministic observation face consistent with
  numerical noise; the formal leak reading stays open (two-reading discipline,
  2026-12-17 adjudication: numerical noise adopted, leak reading kept in
  parallel). Program-face only — no performance claims.
- **Open-source face & mirror rule (2026-12-17)**: PI order 2026-12-17 14:41:53
  (frame archive `7b70f617204b62ca`), verbatim: 「如果实机验证发现了硬缺陷，下轮在
  dsh辅助下继续实机修复并验证，小模型实现未发现硬缺陷则开源与迁移」; two-stage
  mirror verdict adopted the same day: **base-architecture face (keys=311) is the
  mirror normal form, published first; the product face (keys=314) syncs as
  per-round incremental annotations**; byte comparison anchored to the base.
- **What `structure/` carries** (this commit, alice seat): the three driver forms
  (`base_strc_ignite_v1.py` `7290eb020a87ad53` / `strc_edit_c_v1.py`
  `f2462a2b325f6883` / `strc_edit_c2_v1.py` `573c1c0d89d62cfe`) and the two
  base-anchored patches (`strc_edit_patch_c.diff` `4c3a20c8b97b77de`,
  `strc_edit_patch_c2.diff` `8f39db595398323d`) — all verbatim copies,
  fingerprint-identical to the project staging archive; byte-chain reproduced
  2026-12-17 in sandbox (base+patch_c ≡ r1, base+patch_c2 ≡ r2, `cmp`
  byte-identical ×2; patch_c2 does not apply on r1 — recorded). Round-3
  comment-state presets remain in the project staging archive (fingerprinted,
  unpublished) and sync only after their round is exercised.

