#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队558｜C1 确认集运行器（候选·鲍勃·冻结采认归主控〔A.45〕·0 自宣生效）

钉定值唯一真源＝回执_主控_队557验收_20261227.md §二②（常量逐位抄入 frz558_common.py·selfcheck 先行）。
形制＝393 系运行器内存态改指启动器（形制沿 run_grid508.py `591ac5f6d0d322f2`·文件 0 触）：
  (a) 冻结件路径/sha 改指 S2 确认集冻结件（候选Ⅲ校准件 0 触）；
  (b) state_indices 等距式〔0::4〕→ SEEDS2[1::4] 十态；
  (c) selfcheck「gate_mult_is_10」→ gate_mult=5 ＋ 骨架 A9.gate_mult 内存态置 5（V-g）；
  (d) 读出行后追加 τ_floor 冻结下限（V-f·τ=max(τ_num, τ_floor)·F1 值 0 重算）与主侧奇偶入主终点规则（V-p）；
  (e) smoke 门（--smoke：1 probe×1 态·rc=0 方入全量：--smoke-rc-file 核）＋配置锁 manifest（任一字段改动即该集转探索性）＋
      独立性诊断（确认运行后・揭盲前・出口判定前）→触发则区间估计量换 cluster bootstrap (i)·B=10,000·seed 冻结。
预算帽＝规划门仅点火前（--enforce-plan-gate·rc=3）·运行中 0 硬帽派生自停〔A.59〕。
出口：rc=0 读出件落盘（verdict 字段＝机械四项合取输出·定谳归主控）；rc=2 受阻 fail-loud；rc=3 规划门。
本件须在有卡窗经 smoke 门后方入全量；本地案头仅验证改指命中数（--verify-patches）。
队560 接线（主控钉＝回执_主控_队558验收 §二③④）：③新 states 落盘后 sha≠S1＋预登记 seeds 读回核；⑥g_u 接受谓词＋换 gen_seed 留痕（cap 50/400 超限 rc=2）；
独立性诊断 evaluate() 接入运行后出口循环（确认运行后・揭盲前・出口判定前・不可估→fail-closed）；余弦甲读常量＋Z01 轴披露＋E-zero 含/不含 Z01 两列。
"""
import argparse
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import frz558_common as C   # noqa: E402

RUN393_FILE = os.path.join(os.path.dirname(HERE), "运行器修订候选_队393_鲍勃_20261224", "run_c1_validity393.py")
RUN393_SHA16 = C.S1_RUNNER393_SHA16
S2_FREEZE = os.path.join(HERE, "S2_确认集冻结件_候选_队558_20261227.json")
RC_DONE, RC_FAIL, RC_GATE = 0, 2, 3
PAYLOAD_SHA16_WIRED = "58e85709c8ee74df"   # 队560 接线前实算值（S2 冻结件 payload・恒等断言）
PAT = [  # (旧串, 新串, 说明)
    ('chk = {"kappa_star_is_1.0": sk.A9["kappa_star"] == 1.0, "gate_mult_is_10": sk.A9["gate_mult"] == 10.0,',
     'chk = {"kappa_star_is_1.0": sk.A9["kappa_star"] == 1.0, "gate_mult_is_5": sk.A9["gate_mult"] == %.1f,' % C.GATE_MULT, "(c) selfcheck gate_mult"),
    ('    asg = M.assign_default()\n',
     '    sk.A9["gate_mult"] = %.1f   # [队558 (c)] V-g 钉定值内存态置位（骨架文件 0 触）·[队560 修正] 位移至自检 chk 之前（558 原位在 chk 后＝自检恒不达）\n'
     '    asg = M.assign_default()\n' % C.GATE_MULT, "(c) 骨架 A9 内存态（队560 位移至 chk 前）"),
    ('"probe_p07_g_zero": payload["probes"][7]["g_u"] == 0.0, "n_probes_is_8": payload["n_probes"] == 8}',
     '"s2_n_cells_is_32": len(payload["probes"]) == %d, "s2_n_main_is_16": sum(1 for q in payload["probes"] if q["in_main_endpoint"]) == %d, '
     '"s2_n_probes_field_absent": "n_probes" not in payload}' % (C.N_COORDS * 2, C.N_COORDS), "(f) 自检 S2 格数（g_u 预填核在⑥接线位＝build_states 后）"),
    ('"n_probes": payload["n_probes"], "n_unit": n, "n_unit_planned": payload["n_unit"]["value"],',
     '"n_probes": len(payload["probes"]), "n_unit": n, "n_unit_planned": len(payload["probes"]) * len(seeds),', "(f) 汇总字段 S2 口径"),
    ('    seeds, states = R.build_states(R.load_runner336(), M, a, payload)\n',
     '    seeds, states = R.build_states(R.load_runner336(), M, a, payload)\n'
     '    R._gu_accept558(M, states, seeds, payload, out)   # [队560 ⑥] g_u 接受谓词＋重抽留痕（落盘前）\n', "(g) g_u 接受谓词接线位"),
    ('    ssha = sha16(sfile)\n',
     '    ssha = sha16(sfile)\n'
     '    R._states_postcheck558(sfile, ssha, seeds, out, a.backend, a.max_states)   # [队560 ③] 先落盘后读出核\n', "(g) states 落盘后核"),
    ('        cmd = [sys.executable, os.path.abspath(__file__), "--backend", a.backend, "--a6-child", "--out", cout,\n',
     '        cmd = [sys.executable, %r, "--child-of-parent", "--backend", a.backend, "--a6-child", "--out", cout,\n' % os.path.abspath(__file__), "(i) A6 子进程经启动器（随父门控・承接改指）"),
    ('def dump_states(path, seeds, states, cache, d_ref):',
     'def dump_states(path, seeds, states, cache, d_ref, probes=None):', "(i) 落盘态携有效 probes（g_u 重抽后）·签名"),
    ('    torch.save({"format": STATE_FORMAT, "seeds": list(seeds),',
     '    torch.save({"format": STATE_FORMAT, "probes_effective": probes, "seeds": list(seeds),', "(i) 落盘态携有效 probes·写入"),
    ('    dump_states(sfile, seeds, states, M.CACHE["dev0"], d_ref)\n',
     '    dump_states(sfile, seeds, states, M.CACHE["dev0"], d_ref, payload["probes"])\n', "(i) 落盘态携有效 probes·调用"),
    ('            for p in payload["probes"]:\n                u = M.torch.tensor(p["u_eff"], dtype=M.torch.float64)\n',
     '            for p in (st_all.get("probes_effective") or payload["probes"]):   # [队560] 回读有效 probes\n                u = M.torch.tensor(p["u_eff"], dtype=M.torch.float64)\n', "(i) 子进程回读有效 probes"),
    ('    n = len(rows)\n',
     '    ev558 = R._evaluate558(rows, payload, seeds, out)   # [队560] 独立性诊断＝确认运行后・揭盲前・出口判定前\n'
     '    n = len(rows)\n', "(h) evaluate 接线位"),
    ('"verdict": None,', '"verdict": None, "mechanical_exit_eval558": ev558,', "(h) 机械出口入汇总（verdict 仍归主控）"),
]


def sha16(path):
    return C.sha16_file(path)


def verify_patches():
    """案头直证：393 系运行器源码上逐补丁命中数须＝1。"""
    if sha16(RUN393_FILE) != RUN393_SHA16:
        sys.stderr.write("FAIL-LOUD rc=2: 393 运行器指纹漂移\n")
        return 2
    src = open(RUN393_FILE, encoding="utf-8").read()
    rep = {d: src.count(o) for o, _, d in PAT}
    ok = all(v == 1 for v in rep.values())
    print("verify-patches rc=%d hits=%s" % (0 if ok else 2, rep))
    return 0 if ok else 2


def config_lock_check():
    """配置锁：运行器常量 vs 预登记 config_lock_558.json（任一字段改动即该集转探索性）。"""
    p = os.path.join(HERE, "config_lock_558.json")
    if not os.path.exists(p):
        return {"locked": None, "status": "exploratory", "reason": "config_lock 缺位"}
    lock = json.load(open(p, encoding="utf-8"))
    now = C.config_lock()
    diff = [k for k in C.CONFIG_LOCK_FIELDS if lock.get(k) != now.get(k)]
    return {"locked": not diff, "status": "confirmatory" if not diff else "exploratory", "changed_fields": diff}


def smoke_gate(rc_file):
    """条文 e：首步 smoke 门（rc=0 方入全量）。"""
    if not rc_file or not os.path.exists(rc_file):
        return False, "smoke rc 文件缺位"
    rc = json.load(open(rc_file, encoding="utf-8")).get("rc")
    return rc == RC_DONE, "smoke rc=%s" % rc


def evaluate(rows, payload=None, seeds=None, out=None):
    """机械出口（主终点分母＝主侧格·V-p／四项合取・独立性诊断＝确认运行后・揭盲前・出口判定前→触发则 cluster bootstrap (i)・不可检/不可估→fail-closed）。
    队560：余弦判据向量＝甲读常量 C.COSINE_VECTOR／Z01 轴披露／E-zero 含·不含 Z01 两列（主终点 n_zero=80 不变・不含列仅敏感性）。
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
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--child-of-parent", action="store_true", help="A6 子进程＝随父门控（smoke 门由父进程行使）")
    ap.add_argument("--smoke-rc-file", default="")
    ap.add_argument("--enforce-plan-gate", action="store_true")
    ap.add_argument("--plan-remain-s", type=float, default=float("nan"))
    ap.add_argument("--plan-upper-s", type=float, default=1200.0)
    a, rest = ap.parse_known_args()
    if a.verify_patches:
        return verify_patches()
    chk = C.selfcheck()
    if not chk["all"]:
        sys.stderr.write("FAIL-LOUD rc=2: selfcheck 不达 %s\n" % chk)
        return RC_FAIL
    lock = config_lock_check()
    if not a.smoke and not a.child_of_parent:
        ok, note = smoke_gate(a.smoke_rc_file)
        if not ok:
            sys.stderr.write("FAIL-LOUD rc=2: smoke 门未过（%s）·全量 0 入\n" % note)
            return RC_FAIL
    if a.enforce_plan_gate and a.plan_remain_s < a.plan_upper_s:
        sys.stderr.write("规划门 rc=3：余量 %.0f s＜上限 %.0f s\n" % (a.plan_remain_s, a.plan_upper_s))
        return RC_GATE
    if sha16(RUN393_FILE) != RUN393_SHA16 or not os.path.exists(S2_FREEZE):
        sys.stderr.write("FAIL-LOUD rc=2: 393 运行器/S2 冻结件指纹或存在性不合\n")
        return RC_FAIL
    src = open(RUN393_FILE, encoding="utf-8").read()
    for o, n, d in PAT:
        if src.count(o) != 1:
            sys.stderr.write("FAIL-LOUD rc=2: 补丁 %s 命中数≠1\n" % d)
            return RC_FAIL
        src = src.replace(o, n)
    # (a)(b)(d)：以 371 模块属性改指在 load_runner371 返回后执行（内存态·0 文件触）
    hook = (
        "    R = load_runner371()\n"
        "    R.FREEZE_FILE = %r; R.FREEZE_SHA16 = %r; R.FREEZE_PAYLOAD_SHA16 = %r\n"
        "    _si = R.state_indices; R.state_indices = lambda n, seeds: %r\n"
        "    _orig_ru = R.readout_unit\n"
        "    def _ru558(Rr, M, st, asg, p, with_a6=True):\n"
        "        r = _orig_ru(Rr, M, st, asg, p, with_a6)\n"
        "        r['tau_num_pre_floor'] = r.get('tau_num')\n"
        "        r['tau_floor_applied'] = max(r.get('tau_num', 0.0), %r)\n"
        "        for _k in ('family', 'in_main_endpoint', 'arm_planned', 'side', 'coord'):   # [队558] S2 格字段透传（主终点分母用）\n"
        "            r[_k] = p.get(_k)\n"
        "        return r\n"
        "    R.readout_unit = _ru558\n"
    "    _bs = R.build_states\n"
    "    def _bs558(Rr, M, a, pl):\n"
    "        pl.setdefault('state_set', {'n_states': pl['n_states'], 'rule': 'SEEDS2[1::4]（队558 (b)·内存态）'})\n"
    "        return _bs(Rr, M, a, pl)\n"
    "    R.build_states = _bs558\n"
    "    R._gu_accept558 = lambda M, st, sd, pl, o: _C.apply_gu_acceptance(M, st, sd, pl, o)\n"
    "    R._states_postcheck558 = _C.states_postcheck\n"
    "    R._evaluate558 = evaluate\n"
    "    R._C558 = _C\n"
    ) % (S2_FREEZE, sha16(S2_FREEZE), json.load(open(S2_FREEZE, encoding="utf-8"))["payload_sha16"], C.STATE_SEEDS, C.TAU_FLOOR)
    key = "    R = load_runner371()\n"
    if src.count(key) != 1:
        sys.stderr.write("FAIL-LOUD rc=2: hook 位命中数≠1\n")
        return RC_FAIL
    src = src.replace(key, hook)
    _ps = json.load(open(S2_FREEZE, encoding="utf-8"))["payload_sha16"]
    if _ps != PAYLOAD_SHA16_WIRED:   # 冻结值 1 值 0 改＝接线前后 payload_sha16 恒等断言
        sys.stderr.write("FAIL-LOUD rc=2: S2 payload_sha16 接线前后变动 %s!=%s\n" % (_ps, PAYLOAD_SHA16_WIRED))
        return RC_FAIL
    out = rest[rest.index("--out") + 1] if "--out" in rest else os.path.join(HERE, "dryrun_非读数", "c1_confirm558_%d" % int(time.time()))
    os.makedirs(out, exist_ok=True)
    prov = {"item": "队558 确认集运行器改指出处", "runner393_sha16": RUN393_SHA16, "s2_freeze_sha16": sha16(S2_FREEZE), "patches": [d for _, _, d in PAT],
            "hook": "(a) 冻结件改指 S2 (b) state_indices→SEEDS2[1::4] (d) τ_floor 冻结下限 (f) 自检/汇总 S2 口径 (g) ③⑥ (h) evaluate",
            "payload_sha16": json.load(open(S2_FREEZE, encoding="utf-8"))["payload_sha16"], "cos_reading": C.COS_READING, "z01_axis_disclosure": C.Z01_AXIS_DISCLOSURE, "config_lock": lock, "selfcheck": chk,
            "mode": "smoke" if a.smoke else ("a6_child" if a.child_of_parent else "full"), "launcher_sha16": sha16(os.path.abspath(__file__)), "common_sha16": C.sha16_file(os.path.join(HERE, "frz558_common.py")),
            "note": "运行器与配置指纹预登记＝config_lock_558.json；readings 字段随 config_lock.status", "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    json.dump(prov, open(os.path.join(out, "provenance_confirm558.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.argv = [RUN393_FILE] + rest
    rc = RC_FAIL
    try:
        exec(compile(src, RUN393_FILE, "exec"), {"__name__": "__main__", "__file__": RUN393_FILE, "_C": C, "evaluate": evaluate})
    except SystemExit as e:
        rc = e.code if isinstance(e.code, int) else RC_DONE
    prov.update({"rc": rc, "t_end": time.strftime("%Y-%m-%dT%H:%M:%S%z")})
    json.dump(prov, open(os.path.join(out, "provenance_confirm558.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return rc


if __name__ == "__main__":
    sys.exit(main())
