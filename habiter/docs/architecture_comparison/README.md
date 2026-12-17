# Architecture comparison — Qwen3-0.6B base vs. the habiter modified-model line

This directory carries the architecture comparison figure for the modified-model line
("habiter"): **what the unmodified base looks like, and what the modified line adds**,
stated as structural facts only. It contains:

| File | What it is |
|---|---|
| `architecture_comparison.svg` | The comparison figure (vector source, English-primary with canon terms) — `23,694` bytes, sha256_16 `45daf4ec4c4b5571` |
| `architecture_comparison.png` | The same figure rendered at 2× (`3520 × 2618`) — sha256_16 `f5bdc3a7fbdb14d0` |
| `architecture_comparison.mmd` | Mermaid graph source of the same comparison (alternative editable source) — sha256_16 `dbbc3ada41630189` |

Panel A compares the **model-body face**: the unmodified base (public config face) vs.
the modified line (treatment arm `habiter2`, checkpoint `ckpt_step_6000`). Panel B is an
appendix showing the **full-line face**: the same model face wrapped by the open-sourced
verification harness, judgment face, and the open-source placement.

## What the figure claims (and does not claim)

- **Structural facts only.** Every structural statement traces to the in-repo
  implementation (`architecture/habsota_core.py`, `architecture/habit_tx.py`), the
  adjudicated design document (`architecture/DESIGN_habit-herald_kimi_adjudicated_20261214.md`),
  or the public base-model config (HF `Qwen/Qwen3-0.6B` @`1c2706d`; the local pull copy of
  `config.json` is sha256 `660db3b73d788119…`, recorded in the round-5 deployment manifest).
- **No performance claims.** The figure and this page make no generalization, benchmark,
  or SOTA claims, consistent with the evaluation evidence boundary recorded verbatim in
  `cr2_summary.json` (sealed-domain mechanics only). "Target-SOTA" style aspirational
  wording is likewise not used here.
- **Two modification faces, honestly separated** (a standing project rule since
  2026-12-16 judges body-modification on structure):
  1. **Trained-weight face** — the weights change through pre-registered training
     (LoRA-state checkpoints; loss anchors recorded in `cr2_summary.json`). This is a
     weight change, not a structural edit of the stack. The byte-composition split of the
     checkpoint (base share vs delta share) is not yet decomposed; a dedicated
     structural-verification exercise is in flight and its verdict is reserved to the
     project owner.
  2. **Habit layer (structure face)** — an event-driven layer *outside* the transformer:
     read-only observation of the backbone, no parameter write-back (`ka_diff = 0`), no
     gradient-path change, no inserted layers. The backbone layer layout is unchanged.

## Inventory used by the figure (module-level, all anchored)

### Base side (public config face)

| Item | Value | Source |
|---|---|---|
| Architecture | `Qwen3ForCausalLM` (dense, causal, pre-norm) | public `config.json` @1c2706d |
| Layers / hidden | 28 / 1,024 | public `config.json` |
| Attention | GQA: 16 query / 8 KV heads, head_dim 128, QK-Norm, RoPE θ=1e6 (no scaling) | public `config.json` + public model card |
| MLP | SwiGLU, intermediate 3,072, silu-gated | public `config.json` (`hidden_act: silu`) |
| Norm | RMSNorm ε=1e-06 | public `config.json` |
| Context / vocab / dtype | 40,960 positions / 151,936 / bfloat16, tied embeddings | public `config.json` |
| Base weights | 10 files, 1,519,209,243 B; `model.safetensors` sha256_16 `f47f71177f32bcd1` | `ARTIFACTS.sha256` |

### Modified side (in-repo implementation + adjudicated design + evaluation records)

| Item | Value | Source (fingerprint sha256_16) |
|---|---|---|
| Habit layer | five-layer one-way reduction + execution feedback loop, transformer-external, event-driven, read-only | `DESIGN_habit-herald…md` §T1 (`9ad9c408ffb90a70`) |
| Seven modules | `HabitStateCarrier` / `CueRegistry` / `RoutineLedger` / `RewardAllocator` / `FormationReducer` (sole committer) / `HabitTelemetry` / `HabitEventTape`; conservation ledger not included | `habsota_core.py` header (`560ffd5e06dc10e7`) |
| Transaction face | `habit_tx.py` TX v1.1 (`habsota-tx/1.1`): causality dual pointers `previous_event_hash`/`previous_tape_tip`, versioned forward, old tapes never rewritten | `habit_tx.py` (`450a3b620062d0ca`) |
| Persistence | `shadow_tape.jsonl` append-only, tmp+fsync+rename atomic generation swap, `record_hash`/`tape_tip` hash chains, genesis replay | `habsota_core.py` 甲-6 |
| Telemetry | H′1 repetition · H′2 automaticity series · H′3 trigger precision · H′4 non-cue rate (mechanical views, no thresholds) | `habsota_core.py` 甲-4 |
| Dual-aspect envelope | 双象 micro/macro aspect sites → one shared `habit_context` root; `dual_presence` 4-key gate unchanged (vendor anchor `99f2db439b346a77`); ⟨幻肢⟩ marker constant; injected text always empty | 甲-3 (`habsota_core.py`) |
| Read-only contract | no parameter write-back, `ka_diff = 0`, no gradient-path change, conservation ledger untouched (canon X3) | design §T1 / §T2 (`9ad9c408ffb90a70`) |
| Failure line | ES4_NONFINITE → `KILLED_FROZEN` (only `ControlAudit` passes while frozen) | 甲-7 (`habsota_core.py`) |
| Training face | pre-registered dual-arm training, 6,000 steps; ckpt save = LoRA state (pre-registered C3, 2026-12-03); carrier keys `{deployed_charge_sha256, gate, state_bf16, step}` | `ckpt_fields.json` (`df333a22ff4c3e07`); C3 via internal evidence ledger |
| Ontology checkpoint | `ckpt_step_6000.pt` — 7,153,009,023 B, sha256_16 `8a243ac330f9ad8e` (published on ModelScope) | `ARTIFACTS.sha256` (`245e8583d59171ba`) |
| Loss anchors | fresh-load 8.408946990966797 (= base anchor: keys 311, `w_first 50d3e89eaedab9dc`) → 9.139322401097161e-07 @ step 6000, both arms | `cr2_summary.json` (`e46454d66b7d3968`) |
| Canonical terms | 双象器官 (two-organ dual-aspect) / true double binding inherited; canon red lines X1–X10 stated in `habsota_core.py` header | 守正创新 canon constraint |

## Regenerating

The figure is generated by a window-archive script (SVG written directly, PNG rendered
via `cairosvg` at 2×). To regenerate byte-identical output you need the archived
generator `gen_diagram.py` (window `win_archcmp_20261216`); the committed `.mmd` file is
the hand-editable source for the graph structure. The SVG is plain SVG 1.1 and renders
with any standard renderer; CJK glyphs use WenQuanYi Zen Hei (any CJK sans works).

## Placement

- Repo face: this directory (`habiter/docs/architecture_comparison/`) — figure + sources + this page.
- Model face: ModelScope `zeroandcat/Deposon_habiter` — the same files under
  `docs/architecture_comparison/`, plus a model-card section referencing them. Current
  placement names are unchanged; model-name suffix candidates remain pending owner decision.
