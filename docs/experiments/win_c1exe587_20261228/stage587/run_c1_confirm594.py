#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队594｜C1 实机直修修复件（候选态 0 生效·鲍勃·底本 A＝队583 直修候选 `31ebfc13c326afba`/321 只读派生·生效切换/判读/A.28 收敛判定归主控〔A.45〕·修位源＝r2 (i)–(vii)＋dsh 走读回单 ev/lean594_resp.md W1–W6）

底本＝生效冻结件 run_c1_confirm558.py `d564f26eedd8ebb6`（只读派生·生效冻结件 4 件/393 底本/337 底本/链脚本 0 触 0 改〔append-only〕）。
本件相对 558 的唯一改点（修订面列单＝ev/fx583_修订面列单.md·K1 直修缺陷位表）：
  [fx583 D1] 生效读出路径接线修＝R.load_runner336（经 393 L91 repoint＝载 337 底本）透明代理包覆（_M336FX583）：
    load_skeleton() 每次返回的骨架内存态置位 A9["gate_mult"]=config_lock GATE_MULT（5）·393 L97 sk 与逐行读出 L161
    R.load_runner336() 同走此径＝生效路径贯通；337 底本/骨架文件 0 触（纯内存态）·补丁锚位＝393 L97 sk 装载行（repoint 之后）。
  [fx583 D2] τ 下限回写修＝hook _ru558→_ru583：tau_num=max(τ_num, TAU_FLOOR) 回写（pre_floor 留痕）＋gate_threshold=
    gate_mult×tau_eff 现算回写＋injection_gate_hit／additive_false_detection／control_gate_silent 三谓词按 τ_eff 现算回写
    （V-f 预注册口径「τ=max(τ_num, τ_floor)」·ADD_TOL 沿 371 L41；Q 行 τ_eff=τ_num 不变·零探针行 τ_eff=τ_floor）。
  [fx583 D3] 自检改检生效对象＝393 chk gate_mult 项改经 R.load_runner336().load_skeleton()（＝生效读出路径同源装载径）核
    锁值；558 (c)#2「被置位对象显式赋值」patch 移除（自指修正：自检不再检被置位对象·接线断则自检 fail-loud）。
  [fx594 HA] 实效读出路径直读硬锚（r2 §二 HA 扩全词面·队594 W1–W4 行级修法）＝空集守卫（rows>0 且 zero>0·0
    vacuous-pass）＋7 项机械核显式合取（①锁值=config_lock JSON GATE_MULT 直读·0 C 常量回退②阈=乘数×τ_eff 逐行复算
    ③零探针 τ=τ_floor④零探针 pre_floor 全 0⑤零探针阈正向>0⑥全体行 τ 回写一致性⑦三谓词机械复算逐行）·直读失败/
    守卫不达/任一核 False/机械核异常一律落硬锚 JSON＋stderr＋sys.exit(2)；evaluate 后移至 HA 全过后（W6.4）。
非改面＝558 全部其余补丁 (a)(b)(d)(e)(f)(g)(h)(i)／hook 其余段／PAYLOAD_SHA16_WIRED 恒等断言／smoke 门／规划门；
  0 参数改动＝0 调参 0 换 probe/seed/阈值〔队561 §三防循环钉沿·本窗为缺陷修复非参数择优·两读如实注〕。
取用件指纹门（fail-loud）＝生效冻结件 4 件（S2/config_lock/558 底本/common）＋393 底本＋337 底本。
出口：rc=0 读出件落盘（verdict 定谳归主控）；rc=2 受阻 fail-loud；rc=3 规划门。纯案头 CPU 预演〔A.64〕·0 机面 0 点火。
"""
import argparse
import hashlib
import json
import os
import sys
import time

sys.dont_write_bytecode = True   # 在册域 0 新增 pyc〔队561 链形制沿〕

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FRZ558_DIR = os.path.join(REPO, "experiments", "C1确认集预注册冻结候选_鲍勃_20261227")
RUN393_FILE = os.path.join(REPO, "experiments", "运行器修订候选_队393_鲍勃_20261224", "run_c1_validity393.py")
RUN337_FILE = os.path.join(REPO, "experiments", "PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223", "run_pr_outlook337.py")
BASE558 = os.path.join(FRZ558_DIR, "run_c1_confirm558.py")
S2_FREEZE = os.path.join(FRZ558_DIR, "S2_确认集冻结件_候选_队558_20261227.json")
sys.path.insert(0, FRZ558_DIR)
import frz558_common as C   # noqa: E402

RUN393_SHA16 = C.S1_RUNNER393_SHA16
RC_DONE, RC_FAIL, RC_GATE = 0, 2, 3
PAYLOAD_SHA16_WIRED = "58e85709c8ee74df"   # 队560 接线前实算值（S2 冻结件 payload・恒等断言·0 改沿 558）
GM = float(C.GATE_MULT)
TF = float(C.TAU_FLOOR)

# 取用件指纹门（落笔前实算·不符 fail-loud）
PIN = {
    RUN393_FILE: RUN393_SHA16,
    BASE558: "d564f26eedd8ebb6",
    S2_FREEZE: "99304b450f381ef4",
    os.path.join(FRZ558_DIR, "config_lock_558.json"): "098fbebbfd0191dd",
    os.path.join(FRZ558_DIR, "frz558_common.py"): "ecfcab46f0fe904e",
    RUN337_FILE: "8a5b57fc057e6d8f",
}

# 补丁表（393 底本源码上逐项命中数须＝1）。＝558 PAT 沿用 (a)(b)(d)(e)(f)(g)(h)(i)＋[fx583] (c)#1 改/D1 新增/(c)#2 移除/(h) 硬锚扩展
PAT = [  # (旧串, 新串, 说明)
    ('chk = {"kappa_star_is_1.0": sk.A9["kappa_star"] == 1.0, "gate_mult_is_10": sk.A9["gate_mult"] == 10.0,',
     'chk = {"kappa_star_is_1.0": sk.A9["kappa_star"] == 1.0, "gate_mult_effective_is_5": R.load_runner336().load_skeleton().A9["gate_mult"] == %.1f,' % GM,
     "[fx583 D3] selfcheck gate_mult 改检生效路径装载径（558 (c)#1 改）"),
    ('    sk = R.load_runner336().load_skeleton()\n',
     '    # [fx583 D1] 生效读出路径接线修（内存态·337 底本 0 触）：透明代理包覆 R.load_runner336（repoint 后＝载 337）\n'
     '    _lr336_583 = R.load_runner336\n'
     '    class _M336FX583(object):\n'
     '        def __init__(self, inner):\n'
     '            self._inner = inner\n'
     '        def __getattr__(self, name):\n'
     '            return getattr(self._inner, name)\n'
     '        def load_skeleton(self):\n'
     '            skx = self._inner.load_skeleton()\n'
     '            skx.A9["gate_mult"] = %.1f   # [fx583 D1] config_lock GATE_MULT 内存态置位·生效路径贯通\n'
     '            return skx\n'
     '    R.load_runner336 = lambda: _M336FX583(_lr336_583())\n'
     '    sk = R.load_runner336().load_skeleton()\n' % GM,
     "[fx583 D1] R.load_runner336 透明代理（load_skeleton 置位·锚 393 L97·repoint 之后）"),
    ('"probe_p07_g_zero": payload["probes"][7]["g_u"] == 0.0, "n_probes_is_8": payload["n_probes"] == 8}',
     '"s2_n_cells_is_32": len(payload["probes"]) == %d, "s2_n_main_is_16": sum(1 for q in payload["probes"] if q["in_main_endpoint"]) == %d, '
     '"s2_n_probes_field_absent": "n_probes" not in payload}' % (C.N_COORDS * 2, C.N_COORDS), "(f) 自检 S2 格数（沿 558·0 改）"),
    ('"n_probes": payload["n_probes"], "n_unit": n, "n_unit_planned": payload["n_unit"]["value"],',
     '"n_probes": len(payload["probes"]), "n_unit": n, "n_unit_planned": len(payload["probes"]) * len(seeds),', "(f) 汇总字段 S2 口径（沿 558·0 改）"),
    ('    seeds, states = R.build_states(R.load_runner336(), M, a, payload)\n',
     '    seeds, states = R.build_states(R.load_runner336(), M, a, payload)\n'
     '    R._gu_accept558(M, states, seeds, payload, out)   # [队560 ⑥] g_u 接受谓词＋重抽留痕（落盘前·沿 558）\n', "(g) g_u 接受谓词接线位（沿 558·0 改）"),
    ('    ssha = sha16(sfile)\n',
     '    ssha = sha16(sfile)\n'
     '    R._states_postcheck558(sfile, ssha, seeds, out, a.backend, a.max_states)   # [队560 ③] 先落盘后读出核（沿 558）\n', "(g) states 落盘后核（沿 558·0 改）"),
    ('        cmd = [sys.executable, os.path.abspath(__file__), "--backend", a.backend, "--a6-child", "--out", cout,\n',
     '        cmd = [sys.executable, %r, "--child-of-parent", "--backend", a.backend, "--a6-child", "--out", cout,\n' % os.path.abspath(__file__), "(i) A6 子进程经本启动器（随父门控·承接改指与 fx583 接线·沿 558 形制改指本件）"),
    ('def dump_states(path, seeds, states, cache, d_ref):',
     'def dump_states(path, seeds, states, cache, d_ref, probes=None):', "(i) 落盘态携有效 probes·签名（沿 558·0 改）"),
    ('    torch.save({"format": STATE_FORMAT, "seeds": list(seeds),',
     '    torch.save({"format": STATE_FORMAT, "probes_effective": probes, "seeds": list(seeds),', "(i) 落盘态携有效 probes·写入（沿 558·0 改）"),
    ('    dump_states(sfile, seeds, states, M.CACHE["dev0"], d_ref)\n',
     '    dump_states(sfile, seeds, states, M.CACHE["dev0"], d_ref, payload["probes"])\n', "(i) 落盘态携有效 probes·调用（沿 558·0 改）"),
    ('            for p in payload["probes"]:\n                u = M.torch.tensor(p["u_eff"], dtype=M.torch.float64)\n',
     '            for p in (st_all.get("probes_effective") or payload["probes"]):   # [队560] 回读有效 probes（沿 558）\n                u = M.torch.tensor(p["u_eff"], dtype=M.torch.float64)\n', "(i) 子进程回读有效 probes（沿 558·0 改）"),
    ('    n = len(rows)\n',
     '    # [fx594 HA·队594 直修] 空集守卫＋7 项机械核显式合取（r2 §二 HA 扩全·W1–W4 行级修法）·不达 fail-loud rc=2\n'
     '    try:\n'
     '        _rows_n594 = len(rows)\n'
     '        _zero_rows594 = [r for r in rows if r.get("g_u") == 0.0]\n'
     '        _zero_n594 = len(_zero_rows594)\n'
     '        _TF594 = float(_C.TAU_FLOOR)\n'
     '        _lock_path594 = os.path.join(os.path.dirname(os.path.abspath(_C.__file__)), "config_lock_558.json")\n'
     '        try:\n'
     '            with open(_lock_path594, encoding="utf-8") as _f594:\n'
     '                _gm_raw594 = json.load(_f594)["GATE_MULT"]\n'
     '            if isinstance(_gm_raw594, bool) or not isinstance(_gm_raw594, (int, float)):\n'
     '                raise ValueError("GATE_MULT not numeric")\n'
     '            _gm_lock594 = float(_gm_raw594)\n'
     '        except (OSError, KeyError, TypeError, ValueError) as _e594:\n'
     '            _ha594 = {"rows_checked": _rows_n594, "zero_rows_checked": _zero_n594, "config_lock_direct_read": False,\n'
     '                      "config_lock_read_error": type(_e594).__name__ + ":" + str(_e594)[:120],\n'
     '                      "fail": "config_lock JSON GATE_MULT 直读失败·0 回退 C 常量（r2 §二 HA 第①核·W3）"}\n'
     '            json.dump(_ha594, open(os.path.join(out, "effective_path_hard_anchor583.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)\n'
     '            sys.stderr.write("FAIL-LOUD rc=2: [fx594 HA] config_lock 直读失败 %s\\n" % _ha594)\n'
     '            sys.exit(2)\n'
     '        if _rows_n594 == 0 or _zero_n594 == 0:\n'
     '            _ha594 = {"rows_checked": _rows_n594, "zero_rows_checked": _zero_n594,\n'
     '                      "fail": "空集守卫不达（rows_checked>0 且 zero_rows_checked>0）·0 vacuous-pass（W2）"}\n'
     '            json.dump(_ha594, open(os.path.join(out, "effective_path_hard_anchor583.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)\n'
     '            sys.stderr.write("FAIL-LOUD rc=2: [fx594 HA] 空集守卫不达 %s\\n" % _ha594)\n'
     '            sys.exit(2)\n'
     '        _add_tol594 = R.ADD_TOL\n'
     '        _zero_th594 = _gm_lock594 * _TF594\n'
     '        _ha594 = {"gate_mult_effective_is_config_lock": all(r.get("gate_mult") == _gm_lock594 for r in rows),\n'
     '                  "gate_threshold_equals_gm_x_tau": all(abs(r["gate_threshold"] - _gm_lock594 * max(r.get("tau_num_pre_floor", 0.0), _TF594)) <= 1e-30 for r in rows),\n'
     '                  "zero_probe_tau_equals_floor": all(r["tau_num"] == _TF594 for r in _zero_rows594),\n'
     '                  "zero_probe_tau_pre_floor_all_zero": all(r.get("tau_num_pre_floor") == 0.0 for r in _zero_rows594),\n'
     '                  "zero_probe_gate_threshold_positive": (_zero_th594 > 0.0) and all(r["gate_threshold"] > 0.0 and abs(r["gate_threshold"] - _zero_th594) <= 1e-30 for r in _zero_rows594),\n'
     '                  "all_rows_tau_writeback_consistent": all(r["tau_num"] == max(r.get("tau_num_pre_floor", 0.0), _TF594) and r.get("tau_floor_applied") == max(r.get("tau_num_pre_floor", 0.0), _TF594) for r in rows),\n'
     '                  "all_rows_three_predicates_consistent": all(\n'
     '                      (r["injection_gate_hit"] == bool(r["A9_D_int"] >= r["gate_threshold"]))\n'
     '                      and (r["additive_false_detection"] == bool(abs(r["A9_D_add"]) > max(r.get("tau_num_pre_floor", 0.0), _TF594) * (1.0 + _add_tol594)))\n'
     '                      and ((r.get("control_gate_silent") is None) if r["g_u"] != 0.0 else (r["control_gate_silent"] == (not bool(r["A9_D_int"] >= r["gate_threshold"]))))\n'
     '                      for r in rows),\n'
     '                  "rows_checked": _rows_n594, "zero_rows_checked": _zero_n594,\n'
     '                  "config_lock_direct_read": True, "gm_lock_value_source": "config_lock_558.json GATE_MULT 直读",\n'
     '                  "tau_floor_source": "_C.TAU_FLOOR", "add_tol_source": "R.ADD_TOL（371 L41 同源）"}\n'
     '        if not (_ha594["gate_mult_effective_is_config_lock"] and _ha594["gate_threshold_equals_gm_x_tau"]\n'
     '                and _ha594["zero_probe_tau_equals_floor"] and _ha594["zero_probe_tau_pre_floor_all_zero"]\n'
     '                and _ha594["zero_probe_gate_threshold_positive"] and _ha594["all_rows_tau_writeback_consistent"]\n'
     '                and _ha594["all_rows_three_predicates_consistent"]):\n'
     '            json.dump(_ha594, open(os.path.join(out, "effective_path_hard_anchor583.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)\n'
     '            sys.stderr.write("FAIL-LOUD rc=2: [fx594 HA] 实效读出路径直读硬锚不达 %s\\n" % _ha594)\n'
     '            sys.exit(2)\n'
     '        json.dump(_ha594, open(os.path.join(out, "effective_path_hard_anchor583.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)\n'
     '    except Exception as _e594x:\n'
     '        _ha594 = {"rows_checked": len(rows) if isinstance(rows, list) else None,\n'
     '                  "fail": "HA 机械核异常收敛 rc=2（W6.2）", "error_type": type(_e594x).__name__, "error_head": str(_e594x)[:160]}\n'
     '        try:\n'
     '            json.dump(_ha594, open(os.path.join(out, "effective_path_hard_anchor583.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)\n'
     '        except Exception:\n'
     '            pass\n'
     '        sys.stderr.write("FAIL-LOUD rc=2: [fx594 HA] 异常收敛 %s: %s\\n" % (type(_e594x).__name__, str(_e594x)[:160]))\n'
     '        sys.exit(2)\n'
     '    ev558 = R._evaluate558(rows, payload, seeds, out)   # [队594·W6.4] evaluate 后移＝HA 全过后方执行\n'
     '    n = len(rows)\n', "[fx594 HA] 直读硬锚＝空集守卫＋7 项机械核显式合取（r2 §二 HA 扩全·队594 W1–W4）＋config_lock 直读（W3）＋异常收敛（W6.2）＋evaluate 后移（W6.4）·不达 fail-loud rc=2"),
    ('"verdict": None,', '"verdict": None, "mechanical_exit_eval558": ev558,', "(h) 机械出口入汇总（沿 558·0 改）"),
]

_FX583_PATCH_DROPPED = "558 (c)#2「sk.A9[\"gate_mult\"]=%.1f 显式赋值（asg 行前）」本件移除＝D3 自指修正（置位唯一径＝D1 生效路径代理）" % GM


def sha16(path):
    return C.sha16_file(path)


def pin_check():
    bad = []
    for p, s in PIN.items():
        try:
            got = sha16(p)
        except OSError:
            got = None
        if got != s:
            bad.append("%s %s!=%s" % (os.path.basename(p), got, s))
    return bad


def verify_patches():
    """案头直证：393 系运行器源码上逐补丁命中数须＝1（含 fx583 改点）。"""
    bad = pin_check()
    if bad:
        sys.stderr.write("FAIL-LOUD rc=2: 取用件指纹门不达 %s\n" % bad)
        return 2
    src = open(RUN393_FILE, encoding="utf-8").read()
    rep = {d: src.count(o) for o, _, d in PAT}
    ok = all(v == 1 for v in rep.values())
    print("verify-patches rc=%d hits=%s dropped=%s" % (0 if ok else 2, rep, _FX583_PATCH_DROPPED))
    return 0 if ok else 2


def config_lock_check():
    """配置锁：运行器常量 vs 预登记 config_lock_558.json（任一字段改动即该集转探索性·沿 558·0 改）。"""
    p = os.path.join(FRZ558_DIR, "config_lock_558.json")
    if not os.path.exists(p):
        return {"locked": None, "status": "exploratory", "reason": "config_lock 缺位"}
    lock = json.load(open(p, encoding="utf-8"))
    now = C.config_lock()
    diff = [k for k in C.CONFIG_LOCK_FIELDS if lock.get(k) != now.get(k)]
    return {"locked": not diff, "status": "confirmatory" if not diff else "exploratory", "changed_fields": diff}


def smoke_gate(rc_file):
    """条文 e：首步 smoke 门（rc=0 方入全量·沿 558·0 改）。"""
    if not rc_file or not os.path.exists(rc_file):
        return False, "smoke rc 文件缺位"
    rc = json.load(open(rc_file, encoding="utf-8")).get("rc")
    return rc == RC_DONE, "smoke rc=%s" % rc


def evaluate(rows, payload=None, seeds=None, out=None):
    """机械出口（沿 558 逐字·0 改＝主终点分母＝主侧格·V-p／四项合取・独立性诊断→触发则 cluster bootstrap (i)・不可检/不可估→fail-closed）。
    verdict 定谳归主控〔A.45〕・本函数仅机械四项合取输出・席侧 0 自宣。"""
    main = [r for r in rows if r.get("in_main_endpoint")]
    gpos = [r for r in main if r["family"] == "Q"]
    zero = [r for r in main if r["family"] == "Z"]
    if not gpos or not zero:   # 族空＝不可判→fail-closed（0 除守卫）
        return {"status": "statistic validity not established", "reason": "不可判（主侧格族空）→fail-closed", "counts": {"n_main_cells": len(main), "n_rows": len(rows)}, "verdict_authority": "机械输出・定谳归主控验收位〔A.45〕"}
    a6_kill = any(r["A6"].get("killed") for r in main) if C.A6_KILL else False
    probes = sorted({r["probe"] for r in gpos})
    hm = [[1 if r["injection_gate_hit"] else 0 for r in gpos if r["probe"] == p] for p in probes]
    diag = C.independence_diag(hm)
    diag.update({"position": "确认运行后・揭盲前・出口判定前", "input": "逐 g_u>0 probe 主侧格命中矩阵",
                 "on_trigger": "cluster bootstrap (i)·B=%d·seed=%d" % (C.BOOT_B, C.BOOT_SEED)})
    inj_ci = add_ci = zero_ci = None
    if diag.get("triggered"):
        inj_ci = C.cluster_bootstrap(hm)["ci95"]
        add_ci = C.cluster_bootstrap([[1 if r["additive_false_detection"] else 0 for r in gpos if r["probe"] == p] for p in probes])["ci95"]
        zero_ci = C.cluster_bootstrap([[0 if r["control_gate_silent"] else 1 for r in zero if r["probe"] == p] for p in sorted({r["probe"] for r in zero})])["ci95"]
    elif diag.get("triggered") is None:
        rec = {"status": "statistic validity not established", "reason": "独立性诊断不可检/不可估→fail-closed", "independence_diag": diag,
               "counts": {"n_main_cells": len(main), "n_rows": len(rows)}, "verdict_authority": "机械输出・定谳归主控验收位〔A.45〕"}
        if out:
            json.dump(rec, open(os.path.join(out, "mechanical_exit_eval558.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return rec
    k_inj = sum(1 for r in gpos if r["injection_gate_hit"])
    k_add = sum(1 for r in gpos if r["additive_false_detection"])
    k_zero = sum(1 for r in zero if not r["control_gate_silent"])
    v = C.verdict_terms(k_inj, len(gpos), k_add, len(gpos), k_zero, len(zero), a6_kill, inj_ci, add_ci, zero_ci)
    z_no = [r for r in zero if not str(r.get("coord", r["probe"])).startswith(C.Z01_ID)]
    k_no = sum(1 for r in z_no if not r["control_gate_silent"])
    v.update({"independence_diag": diag, "interval_method": "cluster bootstrap (i)" if inj_ci else "pooled CP",
              "counts": {"k_inj": k_inj, "k_add": k_add, "k_zero": k_zero, "n": [len(gpos), len(gpos), len(zero)]},
              "n_main_cells": len(main), "n_rows": len(rows), "state_seeds": [int(s) for s in seeds] if seeds else None,
              "e_zero_two_columns": {"with_Z01": {"k_overgate": k_zero, "n": len(zero), "role": "主终点（N_ZERO=%d 不变）" % C.N_ZERO,
                                                  "cp95_pooled": C.cp_interval(k_zero, len(zero)) if len(zero) else None, "ci_used": zero_ci},
                                     "without_Z01_sensitivity": {"k_overgate": k_no, "n": len(z_no), "role": "敏感性列・0 入判据",
                                                                 "cp95_pooled": C.cp_interval(k_no, len(z_no)) if len(z_no) else None}},
              "cosine_criterion": {"reading": C.COS_READING, "vector": C.COSINE_VECTOR, "limit": C.COS_LIMIT,
                                   "reading_b_note": "乙读 u_eff 命中 1 对＝Z01×S1 P07｜cos｜=1.0＝结构性・仅披露 0 作重抽判据"},
              "z01_axis_disclosure": C.Z01_AXIS_DISCLOSURE, "g_u_accept": C.GU_ACCEPT, "g_u_measured_state": C.GU_MEASURE_STATE,
              "disclosure": {"kappa_eps_binding_break": C.EPS_READING, "expected_exit": "预期出口可能为 statistic validity not established（fail-closed）"},
              "verdict_authority": "机械四项合取输出・定谳归主控验收位〔A.45〕・席侧 0 自宣"})
    if out:
        json.dump(v, open(os.path.join(out, "mechanical_exit_eval558.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify-patches", action="store_true")
    ap.add_argument("--pin-check", action="store_true")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--child-of-parent", action="store_true", help="A6 子进程＝随父门控（smoke 门由父进程行使）")
    ap.add_argument("--smoke-rc-file", default="")
    ap.add_argument("--enforce-plan-gate", action="store_true")
    ap.add_argument("--plan-remain-s", type=float, default=float("nan"))
    ap.add_argument("--plan-upper-s", type=float, default=1200.0)
    a, rest = ap.parse_known_args()
    if a.verify_patches:
        return verify_patches()
    bad = pin_check()
    if bad:
        sys.stderr.write("FAIL-LOUD rc=2: 取用件指纹门不达 %s\n" % bad)
        return RC_FAIL
    if a.pin_check:
        print("pin-check rc=0 6/6 MATCH（S2/config_lock/558底本/common/393底本/337底本）")
        return 0
    chk = C.selfcheck()
    if not chk["all"]:
        sys.stderr.write("FAIL-LOUD rc=2: selfcheck 不达 %s\n" % chk)
        return RC_FAIL
    lock = config_lock_check()
    if lock.get("locked") is not True or lock.get("status") != "confirmatory":
        sys.stderr.write("FAIL-LOUD rc=2: [fx594 W6.1] confirmatory 锁门不达（%s）·禁确认性判读\n" % lock)
        return RC_FAIL
    if not a.smoke and not a.child_of_parent:
        ok, note = smoke_gate(a.smoke_rc_file)
        if not ok:
            sys.stderr.write("FAIL-LOUD rc=2: smoke 门未过（%s）·全量 0 入\n" % note)
            return RC_FAIL
    if a.enforce_plan_gate and a.plan_remain_s < a.plan_upper_s:
        sys.stderr.write("规划门 rc=3：余量 %.0f s＜上限 %.0f s\n" % (a.plan_remain_s, a.plan_upper_s))
        return RC_GATE
    src = open(RUN393_FILE, encoding="utf-8").read()
    for o, n, d in PAT:
        if src.count(o) != 1:
            sys.stderr.write("FAIL-LOUD rc=2: 补丁 %s 命中数≠1\n" % d)
            return RC_FAIL
        src = src.replace(o, n)
    # (a)(b)(d)＋[fx583 D1/D2]：以 371 模块属性改指在 load_runner371 返回后执行（内存态·0 文件触）
    hook = (
        "    R = load_runner371()\n"
        "    R.FREEZE_FILE = %r; R.FREEZE_SHA16 = %r; R.FREEZE_PAYLOAD_SHA16 = %r\n"
        "    _si = R.state_indices; R.state_indices = lambda n, seeds: %r\n"
        "    _orig_ru = R.readout_unit\n"
        "    def _ru583(Rr, M, st, asg, p, with_a6=True):\n"
        "        r = _orig_ru(Rr, M, st, asg, p, with_a6)\n"
        "        r['tau_num_pre_floor'] = r.get('tau_num')\n"
        "        _tau_eff = max(r.get('tau_num', 0.0), %r)   # [fx583 D2] V-f τ=max(τ_num, τ_floor)\n"
        "        r['tau_num'] = _tau_eff                      # [fx583 D2] 回写 τ_num（pre_floor 留痕）\n"
        "        r['tau_floor_applied'] = _tau_eff\n"
        "        r['gate_threshold'] = r['gate_mult'] * _tau_eff   # [fx583 D2] 阈＝乘数×τ 现算回写（乘数＝生效路径骨架值·D1 接线＝锁值）\n"
        "        r['injection_gate_hit'] = bool(r['A9_D_int'] >= r['gate_threshold'])   # [fx583 D2] 谓词现算回写\n"
        "        r['additive_false_detection'] = bool(abs(r['A9_D_add']) > _tau_eff * (1 + R.ADD_TOL))   # [fx583 D2] ADD_TOL 沿 371 L41\n"
        "        r['control_gate_silent'] = (not r['injection_gate_hit']) if r['g_u'] == 0.0 else None   # [fx583 D2] 零探针谓词现算回写\n"
        "        for _k in ('family', 'in_main_endpoint', 'arm_planned', 'side', 'coord'):   # [队558] S2 格字段透传（沿 558）\n"
        "            r[_k] = p.get(_k)\n"
        "        return r\n"
        "    R.readout_unit = _ru583\n"
        "    _bs = R.build_states\n"
        "    def _bs558(Rr, M, a, pl):\n"
        "        pl.setdefault('state_set', {'n_states': pl['n_states'], 'rule': 'SEEDS2[1::4]（队558 (b)·内存态）'})\n"
        "        return _bs(Rr, M, a, pl)\n"
        "    R.build_states = _bs558\n"
        "    R._gu_accept558 = lambda M, st, sd, pl, o: _C.apply_gu_acceptance(M, st, sd, pl, o)\n"
        "    R._states_postcheck558 = _C.states_postcheck\n"
        "    R._evaluate558 = evaluate\n"
        "    R._C558 = _C\n"
        "    R._fx583 = {'D1': 'load_runner336 proxy wire', 'D2': 'tau writeback + predicate recompute', 'D3': 'selfcheck effective path', 'HA': 'row-level hard anchors'}\n"
    ) % (S2_FREEZE, sha16(S2_FREEZE), json.load(open(S2_FREEZE, encoding="utf-8"))["payload_sha16"], C.STATE_SEEDS, TF)
    key = "    R = load_runner371()\n"
    if src.count(key) != 1:
        sys.stderr.write("FAIL-LOUD rc=2: hook 位命中数≠1\n")
        return RC_FAIL
    src = src.replace(key, hook)
    _ps = json.load(open(S2_FREEZE, encoding="utf-8"))["payload_sha16"]
    if _ps != PAYLOAD_SHA16_WIRED:   # 冻结值 1 值 0 改＝接线前后 payload_sha16 恒等断言（沿 558）
        sys.stderr.write("FAIL-LOUD rc=2: S2 payload_sha16 接线前后变动 %s!=%s\n" % (_ps, PAYLOAD_SHA16_WIRED))
        return RC_FAIL
    out = rest[rest.index("--out") + 1] if "--out" in rest else os.path.join(HERE, "dryrun_非读数", "c1_confirm583_%d" % int(time.time()))
    os.makedirs(out, exist_ok=True)
    prov = {"item": "队594 C1 实机直修修复件（候选态 0 生效·底本 A 只读派生）", "base583_sha16": "31ebfc13c326afba", "base558_sha16": "d564f26eedd8ebb6",
            "runner393_sha16": RUN393_SHA16, "s2_freeze_sha16": sha16(S2_FREEZE), "patches": [d for _, _, d in PAT],
            "dropped": _FX583_PATCH_DROPPED,
            "hook": "(a) 冻结件改指 S2 (b) state_indices→SEEDS2[1::4] (d→fx583 D2) τ 回写＋谓词现算 (f) 自检/汇总 S2 口径 (g) ③⑥ (h) evaluate＋HA 硬锚 (i) dump_states/probes (fx583 D1) load_runner336 代理",
            "fx583": {"D1": "R.load_runner336 透明代理·load_skeleton 置位 GATE_MULT（生效路径贯通·337 底本 0 触）",
                      "D2": "tau_num=max(pre,floor) 回写＋gate_threshold=gm×tau_eff 现算回写＋三谓词 τ_eff 现算回写",
                      "D3": "chk gate_mult 项经 R.load_runner336().load_skeleton() 核生效路径（自指修正·(c)#2 移除）",
                      "HA": "空集守卫＋7 项机械核显式合取（①锁值=config_lock JSON 直读②阈逐行复算③④零探针 τ/pre_floor⑤零探针阈正向⑥全体行 τ 回写⑦三谓词逐行复算）＋config_lock 直读失败 rc=2＋异常收敛 rc=2·不达 rc=2"},
            "payload_sha16": json.load(open(S2_FREEZE, encoding="utf-8"))["payload_sha16"], "cos_reading": C.COS_READING,
            "z01_axis_disclosure": C.Z01_AXIS_DISCLOSURE, "config_lock": lock, "selfcheck": chk,
            "mode": "smoke" if a.smoke else ("a6_child" if a.child_of_parent else "full"),
            "launcher_sha16": sha16(os.path.abspath(__file__)), "common_sha16": C.sha16_file(os.path.join(FRZ558_DIR, "frz558_common.py")), "confirmatory_gate": "fx594 W6.1 rc=2 门",
            "note": "0 调参 0 换 probe/seed/阈值（队561 §三防循环钉沿·缺陷修复非参数择优·两读如实注）；readings 字段随 config_lock.status", "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    json.dump(prov, open(os.path.join(out, "provenance_confirm583.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.argv = [RUN393_FILE] + rest
    rc = RC_FAIL
    try:
        exec(compile(src, RUN393_FILE, "exec"), {"__name__": "__main__", "__file__": RUN393_FILE, "_C": C, "evaluate": evaluate})
    except SystemExit as e:
        if e.code is None:
            rc = RC_DONE
        elif isinstance(e.code, int):
            rc = e.code
        else:
            sys.stderr.write("FAIL-LOUD rc=2: [fx594 W6.3] 非整数 SystemExit 映射 RC_FAIL（%r）\n" % (e.code,))
            rc = RC_FAIL
    prov.update({"rc": rc, "t_end": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
    json.dump(prov, open(os.path.join(out, "provenance_confirm583.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return rc


if __name__ == "__main__":
    sys.exit(main())
