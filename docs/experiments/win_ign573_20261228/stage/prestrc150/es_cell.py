#!/usr/bin/env python3
# es_cell.py —— ES-CELL 五族判死线（预魔改预置件·队150）
# 判死线真源＝队147 K1 §3.4（`cf4aca333089bf6e`〔实算〕·丙形 ES-STRC 形制沿·KILLED_FROZEN 口径沿）
# ①KEYMIX＝产物 keys 增量⊆membrane_keys 白名单 ∧ ∩底座键段=∅ ∧ 底座键段 0 缺（细胞膜边界）
# ②BASEDRIFT＝底座文件行使前后 sha256 IDENTICAL　③NONFINITE＝ES4_NONFINITE kill line（C3 形）
# ④WALL/DISK＝预注册帽（值随预注册钉定·0 预填 fail-loud）
# ⑤CELL 族＝CELL-NULL（切换 0 可观测量→0 立此形态）＋CELL-ABORT（压力源检出外部标签→判死）
#   ＋CELL-OSC（迟滞窗内换向超帽→判死候选位·预注册钉）
import json, os, sys, time

KILLED_FROZEN = "KILLED_FROZEN"  # 口径沿（丙形）


def _fail(m):
    raise RuntimeError("ES-CELL-FAIL-LOUD: " + m)


def es_keymix(base_keys, after_keys, membrane_keys):
    added = [k for k in after_keys if k not in base_keys]
    gone = [k for k in base_keys if k not in after_keys]
    overlap = [k for k in added if k in base_keys]
    ok = (all(k in membrane_keys for k in added)) and not gone and not overlap
    return {"es": "KEYMIX", "ok": ok, "added": added, "gone": gone,
            "membrane_keys": list(membrane_keys)}


def es_basedrift(sha_before, sha_after):
    ok = sha_before == sha_after
    return {"es": "BASEDRIFT", "ok": ok}


def es_nonfinite(loss_val, grad_norm_val):
    ok = all(v is not None and float(v) == float(v) and abs(float(v)) != float("inf")
             for v in (loss_val, grad_norm_val))
    return {"es": "NONFINITE", "ok": ok}


def es_wall_disk(wall_s, disk_b, wall_cap, disk_cap):
    if wall_cap is None or disk_cap is None:
        _fail("WALL/DISK 帽 0 预填·预注册钉定注入")
    return {"es": "WALL_DISK",
            "ok": bool(wall_s <= wall_cap and disk_b <= disk_cap),
            "wall_s": wall_s, "disk_b": disk_b,
            "wall_cap": wall_cap, "disk_cap": disk_cap}


def es_cell_null(observable_slots, noise_band):
    """CELL-NULL＝切换前后全部可观测槽变化落于噪声带 → 该 CELL 形态不可证伪且可消融
    → 0 立此形态（kill the design 0 洗数据·队147 K1 §3.3 承引）。"""
    vals = [v for k, v in observable_slots.items() if k.endswith(("_delta", "_js"))]
    if noise_band is None:
        _fail("noise_band 0 预填")
    all_noise = all(abs(v) <= noise_band for v in vals)
    return {"es": "CELL-NULL", "ok": not all_noise,
            "kill_design_candidate": bool(all_noise),
            "verdict": KILLED_FROZEN + "-CANDIDATE" if all_noise else "SURVIVE-CANDIDATE"}


def es_cell_abort(pressure_sources):
    """CELL-ABORT＝压力源检出外部标签 → 判死（dsh 位5 条款②·压力源内部化条款）。"""
    allowed = ("loss_rate", "logit_kl", "internal_pulse")
    bad = [s for s in pressure_sources if s not in allowed]
    return {"es": "CELL-ABORT", "ok": not bad, "external_label_detected": bad}


def es_cell_osc(switch_steps, window_T, cap=1):
    """CELL-OSC＝迟滞窗内换向超帽 → 判死候选位（预注册钉）。"""
    if window_T is None:
        _fail("window_T 0 预填·预注册钉定注入")
    viol = 0
    for a, b in zip(switch_steps, switch_steps[1:]):
        if b - a < window_T:
            viol += 1
    return {"es": "CELL-OSC", "ok": viol <= cap, "violations": viol,
            "window_T": window_T, "cap": cap}


def run_all(ctx):
    """五族全跑：任一 ok=False → fail-loud（KILLED_FROZEN 承载随件）。"""
    rows = [es_keymix(**ctx["keymix"]), es_basedrift(ctx["sha_before"], ctx["sha_after"]),
            es_nonfinite(ctx["loss"], ctx["grad_norm"]),
            es_wall_disk(ctx["wall_s"], ctx["disk_b"], ctx["wall_cap"], ctx["disk_cap"]),
            es_cell_null(ctx["slots"], ctx["noise_band"]),
            es_cell_abort(ctx["pressure_sources"]),
            es_cell_osc(ctx["switch_steps"], ctx["window_T"])]
    bad = [r for r in rows if not r["ok"]]
    return {"ts": time.strftime("%FT%T%z"), "rows": rows,
            "all_ok": not bad, "bad": bad}


if __name__ == "__main__":
    print(json.dumps({"es_cell": "implementation-only·行使面候卡〔A.44/B8/A.52〕"},
                     ensure_ascii=False))
