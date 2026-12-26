#!/usr/bin/env python3
# [队417 增段件·鲍勃·候选态·生效采认归主控〔A.45〕·0 自宣生效 0 点火] 底本＝队393 修订候选 run_c1_validity393.py `80ad8a1d883e6124`（只读·另立新件）。
#  增段（主控 [A.45] 钉定＝回执_主控_队405验收 §三.4 逐字承引）＝(i) 态生产 build_states→c1_states_a8_417.build_states_v2（A1 之后同 seed 同 steps 增训 A8 加性式 sham 束·A1 态 0 改）
#  ＋出口 states 件升版 c1_states_v2（携 A1＋A8）；(ii) 读出段／D_model 参照／a6 子进程回读取 A1 视图（B.a1_view／B.state_a1·两格式兼容）；
#  (iii) A4 δ 件生成器随窗落盘（states_a4_delta.pt·seed+11·EPS＝1e-2 实读登记·212 件 L48）。判据/门值/判死线/τ_num/CP/预算冻结/n_unit 0 触。
# 以下头注＝队393 原文。
# [队393 修订候选·鲍勃·生效采认归主控〔A.45〕·0 自宣生效] 冻结件 run_c1_validity378.py `f76a6e7866870af9` 的修订候选（冻结件 0 触）。
#  改动三类＝(a) Machine 新建后挂载分词器〔runner_patch393.mount_tokenizer·形制沿 r337 L575〕＋复验口 --tokenizer-path；
#  (b) 未捕获异常路径同样闭合 exit_rc.json；(c) 底本引用 r336→r337 `8a5b57fc057e6d8f`〔内存态改指·371 件 0 触〕。
#  以下头注＝队378 原文（其中「run_pr_outlook336.py `8050a367d4df27cf`」一行已由 (c) 改指 r337·原句留档）。逐件 diff 见窗域 *_393.diff。
# -*- coding: utf-8 -*-
"""队378｜C1 运行器＝A6 三变体子进程复用落盘态文件（鲍勃-实验分析师·纯案头落码·CPU tiny 干跑≠真机验证）

关系如实列：
  * 底本＝队371 运行器 run_c1_validity371.py `688357a532d6ce48`（只读·启动核指纹·漂移 rc=2）：load_freeze／state_indices／
    readout_unit／tau_num_of／A6_VARIANTS／ADD_TOL **经 import 复用·0 复制改写**；底本之下再承 run_pr_outlook336.py `8050a367d4df27cf`
    （371 件内核指纹）。判据口径／门值／判死线／τ_num 配方／CP 同式 **0 改**（主控 [A.45] 钉定 (α)(β)·回执_主控_队371验收 §三.3–4）。
  * 本件唯一改动＝A6 子进程两环境变体（CUBLAS_WORKSPACE_CONFIG＝:4096:8／:16:8）**免重训重缓存**：
      父进程＝训练冻结态→落盘 states.pt（冻结态 S／C＋CACHE dev0 张量＋逐单元 D_model 参照）→逐 probe×态读出；
      子进程＝载模型→核 states.pt sha16→回读落盘态→只算 D_model→a6_child.json。
    现码径（371 件）＝子进程各自重训重缓存＝上界 8,432.4 s 超单窗硬门 7,200 s（S2 §二）→本件为「优化落地」件。
  * **扰动覆盖面如实列（相对现码径收窄）**＝落盘态文件由父进程在基线环境生成→子进程扰动仅作用于 D_model 读出段
    （perturbed_states／logits_last／norm64／lmw64 matmul／dist／js64）；冻结态训练段与 fp64 缓存段（x／y／hpre）取基线值＝0 扰动。
    需全链扰动（训练＋缓存同在扰动环境）时＝回退取用 371 件现码径（在档 0 覆盖）·本件 0 替代该读法。
  * n 口径＝probe×冻结态单元数（冻结件 n_unit·拟定 8×10＝80）；判死线阈值 0.80／0.05 **0 改**。
  * 出口 rc 必落文件〔队352 教训〕＝<out>/exit_rc.json（子进程＝<out>/a6_<变体>/exit_rc.json·父进程汇总入 run_summary）。
  * 后端：`--backend synthetic`＝CPU tiny 干跑（本地随机初始化 tiny Qwen3 结构·合成文本·出口件标 dryrun_non_reading·非读数）；
    `--backend cuda`＝真机面（须有卡窗首步 smoke 照队372 原书·本机无卡＝rc=2·0 冒充）。
  * 运行中 0 硬帽派生自停〔A.59〕；规划门仅点火前（--enforce-plan-gate·rc=3）。
  * 生效自宣 0＝判定与生效定谳归主控验收位〔A.45〕。
出口：rc=0 读出件落盘；rc=2 受阻 fail-loud；rc=3 规划门。本地脚本名 0 与标准库同名。
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BASE393_DIR = os.path.join(os.path.dirname(HERE), "运行器修订候选_队393_鲍勃_20261224")   # [队417] 队393 包只读复用位
_sb = importlib.util.spec_from_file_location("c1_states_a8_417", os.path.join(HERE, "c1_states_a8_417.py"))   # [队417] 态生产增段件
B = importlib.util.module_from_spec(_sb); _sb.loader.exec_module(B)
_sp = importlib.util.spec_from_file_location("runner_patch393", os.path.join(BASE393_DIR, "runner_patch393.py"))   # [队393] 共用补丁函数件
P = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(P)
PRE371_DIR = os.path.join(P.BASE_ROOT, "生效前置_队371_20261224")   # [队393·目录迁移锚位]
RUN371_FILE = os.path.join(PRE371_DIR, "run_c1_validity371.py")
RUN371_SHA16 = "688357a532d6ce48"
RC_DONE, RC_FAIL, RC_GATE = 0, 2, 3
STATE_FILE = "states_c1.pt"
STATE_FORMAT = "c1_states_v1"          # v1＝仅 A1（历史键位·a6 子进程回读兼容）
STATE_FORMAT_V2 = B.STATE_FORMAT_V2   # [队417] v2＝携 A1＋A8


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def load_runner371():
    got = sha16(RUN371_FILE) if os.path.exists(RUN371_FILE) else None
    if got != RUN371_SHA16:
        fail("底本运行器(371)指纹漂移/缺位 %s!=%s（%s）" % (got, RUN371_SHA16, RUN371_FILE))
    spec = importlib.util.spec_from_file_location("runner371_readonly", RUN371_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write_rc(out, rc, note=""):
    """出口 rc 落文件〔队352 教训〕。"""
    if out:
        os.makedirs(out, exist_ok=True)
        P.note_running(out) if rc == "running" else None   # [队393 (b)] 段级 running 态登记
        with open(os.path.join(out, "exit_rc.json"), "w", encoding="utf-8") as f:
            json.dump({"rc": rc, "note": note, "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, f, ensure_ascii=False)


def dump_states(path, seeds, states, cache, d_ref):
    import torch
    torch.save({"format": STATE_FORMAT, "seeds": list(seeds),
                "states": {int(s): [states[s][0], states[s][1]] for s in seeds},
                "cache": {k: cache[k] for k in ("ids", "x", "y", "hpre", "T")},
                "D_model_ref": d_ref}, path)


def run(a):
    R = load_runner371()
    R337 = P.repoint_336_to_337(R)   # [队393 (c)] 底本引用 r336→r337（内存态·371 件 0 触）
    payload = R.load_freeze()
    if abs(a.eps - payload["eps"]) > 1e-15:
        fail("--eps 与冻结件 eps 不合（口径 0 改）%r vs %r" % (a.eps, payload["eps"]))
    if (a.max_states or a.steps != 30) and a.backend != "synthetic":
        fail("降态/降步仅限 synthetic 干跑")
    sk = R.load_runner336().load_skeleton()
    out = a.out or os.path.join(HERE, "dryrun_非读数", "c1_%s_%d" % (a.backend, int(time.time())))
    os.makedirs(out, exist_ok=True)
    write_rc(out, "running")
    sfile = os.path.join(out, STATE_FILE)
    t_all = time.time()
    M = R.load_runner336().Machine(a, open(os.path.join(out, "run_log.txt"), "a", encoding="utf-8"))
    tokrec = P.mount_tokenizer(M, a, a.tokenizer_path)   # [队393 (a)] Machine 新建后·首次 cache_seq／ids_of 之前挂载分词器
    asg = M.assign_default()
    chk = {"kappa_star_is_1.0": sk.A9["kappa_star"] == 1.0, "gate_mult_is_10": sk.A9["gate_mult"] == 10.0,
           "cp_known_k0_n40": abs(sk.cp_interval(0, 40)[1] - (1 - 0.025 ** (1 / 40))) < 1e-9,
           "probe_p07_g_zero": payload["probes"][7]["g_u"] == 0.0, "n_probes_is_8": payload["n_probes"] == 8}
    if a.a6_child:
        # ---- 子进程：回读落盘态·只算 D_model（免重训重缓存） ----
        if not (a.states_file and a.states_sha16):
            fail("--a6-child 须给 --states-file/--states-sha16")
        got = sha16(a.states_file)
        if got != a.states_sha16:
            fail("落盘态文件指纹不合 %s!=%s" % (got, a.states_sha16))
        st_all = M.torch.load(a.states_file, map_location=M.dev, weights_only=False)
        if st_all.get("format") not in (STATE_FORMAT, STATE_FORMAT_V2):
            fail("落盘态文件格式不符 %r" % st_all.get("format"))
        M.CACHE["dev0"] = {k: (v.to(M.dev) if M.torch.is_tensor(v) else v) for k, v in st_all["cache"].items()}
        if not all(chk.values()):
            fail("自检不达 %s" % chk)
        rows, maxdiff = [], 0.0
        for s in st_all["seeds"]:
            S_, C_ = B.state_a1(st_all, s)   # [队417] v1/v2 两读兼容取 A1 态
            for p in payload["probes"]:
                u = M.torch.tensor(p["u_eff"], dtype=M.torch.float64)
                dv = M.D_model(S_, C_, asg, u)[0]
                rows.append({"probe": p["id"], "D_model": dv})
                maxdiff = max(maxdiff, abs(dv - st_all["D_model_ref"]["%s|%s" % (s, p["id"])]))
        roundtrip = {"max_abs_diff_vs_parent_ref": maxdiff,
                     "bitwise_equal_synthetic": (maxdiff == 0.0) if a.backend == "synthetic" else None}
        if a.backend == "synthetic" and maxdiff != 0.0:
            fail("落盘态回读等价自检不达（CPU tiny 须逐位合）maxdiff=%r" % maxdiff)
        R.load_runner336().jdump({"a6_child": True, "format": st_all.get("format"), "states_file_sha16": a.states_sha16,
                                  "env": {k: os.environ.get(k) for k in ("CUBLAS_WORKSPACE_CONFIG",)},
                                  "n_rows": len(rows), "seeds": st_all["seeds"], "selfcheck": chk, "tokenizer_mount": tokrec, "roundtrip": roundtrip, "rows": rows},
                                 os.path.join(out, "a6_child.json"))
        print("rc=0 a6_child rows=%d roundtrip_maxdiff=%r out=%s" % (len(rows), maxdiff, out))
        return RC_DONE
    # ---- 父进程 ----
    if os.path.exists(os.path.join(out, "run_summary.json")):
        fail("出口件 0 覆盖守卫：run_summary.json 已在档 %s" % out)
    if a.backend == "cuda" and not math.isnan(a.plan_remain_s) and a.enforce_plan_gate and a.plan_remain_s < a.plan_upper_s:
        fail("规划门：物理余量 %.0f s＜估时上限 %.0f s→0 点火" % (a.plan_remain_s, a.plan_upper_s), code=RC_GATE)
    if not all(chk.values()):
        fail("自检不达 %s" % chk)
    M.cache_seq("dev0", M.texts["dev"][0])
    seeds, states = B.build_states_v2(R.load_runner336(), M, a, payload, R.state_indices)   # [队417] A1 之后同 seed 同 steps 增训 A8（seeds 口径＝371 state_indices 原函数）
    st_a1 = B.a1_view(states)                                                 # [队417] 读出段／参照取 A1 视图（＝v1 时代同位）
    # 落盘态＝冻结态 S／C＋CACHE dev0 张量＋逐单元 D_model 参照（基线环境·父进程算）
    d_ref = {}
    for s in seeds:
        for p in payload["probes"]:
            d_ref["%s|%s" % (s, p["id"])] = M.D_model(st_a1[s][0], st_a1[s][1], asg, M.torch.tensor(p["u_eff"], dtype=M.torch.float64))[0]
    t_sv = time.time()
    B.dump_states_v2(sfile, seeds, states, M.CACHE["dev0"], d_ref)   # [队417] 出口升版 c1_states_v2（携 A1＋A8）
    sv_s = time.time() - t_sv
    ssha = sha16(sfile)
    dfile = os.path.join(out, B.DELTA_FILE); B.dump_delta(dfile, seeds, M.LIN.weight.shape[1]); dsha = sha16(dfile)   # [队417] A4 δ 件随窗落盘（n_in＝挂载位实读）
    rows = []
    for s in seeds:
        for p in payload["probes"]:
            r = R.readout_unit(R.load_runner336(), M, st_a1[s], asg, p, with_a6=True)
            r["seed"] = s
            rows.append(r)
    # A6 子进程环境变体：回读落盘态·只算 D_model
    child_rc = {}
    for name, spec in R.A6_VARIANTS:
        if spec["mode"] != "subproc":
            continue
        env = dict(os.environ); env.update(spec["env"])
        cout = os.path.join(out, "a6_" + name)
        cmd = [sys.executable, os.path.abspath(__file__), "--backend", a.backend, "--a6-child", "--out", cout,
               "--states-file", sfile, "--states-sha16", ssha]
        if a.tokenizer_path:   # [队393 (a)] 子进程同径挂载
            cmd += ["--tokenizer-path", a.tokenizer_path]
        if a.backend == "cuda":
            cmd += ["--model-path", a.model_path, "--model-sha16", a.model_sha16, "--data-dir", a.data_dir,
                    "--load-dtype", a.load_dtype, "--fp64-mode", a.fp64_mode]
        cp = subprocess.run(cmd, env=env, capture_output=True, text=True)
        rcf = os.path.join(cout, "exit_rc.json")
        rc_file = json.load(open(rcf, encoding="utf-8"))["rc"] if os.path.exists(rcf) else None
        child_rc[name] = {"returncode": cp.returncode, "exit_rc_file": rc_file}
        if cp.returncode != 0 or rc_file != RC_DONE:
            fail("A6 子进程 %s rc=%s（rc 文件=%s）：%s" % (name, cp.returncode, rc_file, (cp.stderr or "")[-300:]))
        child = json.load(open(os.path.join(cout, "a6_child.json"), encoding="utf-8"))
        if child["env"] != spec["env"] or child["states_file_sha16"] != ssha or child["n_rows"] != len(rows):
            fail("A6 子进程 %s 回单核不合（env／states sha／行数）" % name)
        cmap, i = {}, 0
        for sd in child["seeds"]:
            for p in payload["probes"]:
                cmap[(str(sd), p["id"])] = child["rows"][i]["D_model"]; i += 1
        for r in rows:
            dv = cmap[(str(r["seed"]), r["probe"])]
            r["A6"][name].update({"D_variant": dv, "abs_delta_D": abs(dv - r["D_model_base"]), "env": child["env"],
                                  "roundtrip_max_abs_diff_vs_parent_ref": child["roundtrip"]["max_abs_diff_vs_parent_ref"],
                                  "note": ("env_only_cpu（CPU 域仅验代码路径·0 扰动效应·须与基线逐位合）" if a.backend == "synthetic"
                                           else "cuda 环境变体·仅读出段扰动（落盘态取基线环境值）")})
            if a.backend == "synthetic" and r["A6"][name]["abs_delta_D"] != 0.0:
                fail("CPU tiny 复用等价自检不达：%s abs_delta_D=%r（须＝0）" % (name, r["A6"][name]["abs_delta_D"]))
    for r in rows:
        r["A6_max_abs_delta_D"] = max(v["abs_delta_D"] for v in r["A6"].values())
    n = len(rows)
    k_int = sum(1 for r in rows if r["injection_gate_hit"])
    k_add = sum(1 for r in rows if r["additive_false_detection"])
    lo_int, hi_int = sk.cp_interval(k_int, n); lo_add, hi_add = sk.cp_interval(k_add, n)
    n_ctrl = [r for r in rows if r["zero_injection_control"]]
    summ = {"item": "C1 有效性门·逐 probe 读出（队378 A6 复用落盘态件）", "backend": a.backend, "dryrun_non_reading": a.backend == "synthetic",
            "readings": "dryrun_非读数" if a.backend == "synthetic" else "readings", "runner_sha16": sha16(os.path.abspath(__file__)),
            "state_format": STATE_FORMAT_V2,
            "a8_delta_segment_队417": {"n_states_with_A8": sum(1 for s in seeds if states[s].get("A8") is not None), "n_states": len(seeds),
                                      "delta_file": B.DELTA_FILE, "delta_file_sha16": dsha, "a4_eps": B.A4_EPS, "delta_n_in": int(M.LIN.weight.shape[1])},
            "runner371_sha16": RUN371_SHA16, "runner337_sha16": R.RUN336_SHA16, "tokenizer_mount": tokrec, "freeze_file_sha16": R.FREEZE_SHA16,
            "freeze_payload_sha16": R.FREEZE_PAYLOAD_SHA16, "selfcheck": chk, "n_states": len(seeds), "seeds": seeds,
            "n_probes": payload["n_probes"], "n_unit": n, "n_unit_planned": payload["n_unit"]["value"],
            "n_unit_rule": "n＝probe×冻结态单元数（主控 [A.45] 钉定·回执_主控_队371验收 §三.3）", "kappa_star": sk.A9["kappa_star"],
            "gate_mult": sk.A9["gate_mult"], "eps": a.eps,
            "a6_reuse": {"mode": "subproc_reuse_states_file", "state_file": STATE_FILE, "state_file_sha16": ssha,
                         "state_file_bytes": os.path.getsize(sfile), "state_save_s": round(sv_s, 3), "child_rc": child_rc,
                         "perturbation_scope": "读出段（D_model）·训练段与 fp64 缓存段取基线环境落盘值＝0 扰动·全链扰动读法回退 371 件现码径"},
            "rates_cp95": {"n": n, "injection_k": k_int, "injection_cp95": [lo_int, hi_int], "additive_false_k": k_add,
                           "additive_false_cp95": [lo_add, hi_add], "zero_injection_control_n": len(n_ctrl),
                           "zero_injection_control_silent_k": sum(1 for r in n_ctrl if r["control_gate_silent"]),
                           "verdict": None, "note": "判定（检出率 CP 下界＞0.80∧additive 假检出上界＜0.05∧A6/A7 validity）归主控〔A.45〕·本件 0 自宣"},
            "plan_gate_pre_ignition": {"plan_upper_s_default": a.plan_upper_s, "enforced": bool(a.enforce_plan_gate),
                                       "note": "预算冻结值由有卡窗 smoke 后写入（S2 §三）·运行中 0 硬帽派生自停〔A.59〕"},
            "wall_s_total": round(time.time() - t_all, 3), "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "exit": {"status": "done", "rc": RC_DONE}}
    R.load_runner336().jdump(rows, os.path.join(out, "c1_validity_per_probe.json"))
    R.load_runner336().jdump(summ, os.path.join(out, "run_summary.json"))
    print("rc=0 dry=%s n_unit=%d k_int=%d k_add=%d child_rc=%s out=%s wall=%.2fs" % (M.dry, n, k_int, k_add, child_rc, out, summ["wall_s_total"]))
    return RC_DONE


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="synthetic", choices=["synthetic", "cuda"])
    ap.add_argument("--out", default="")
    ap.add_argument("--steps", type=int, default=30, help="S（主档 30·仅干跑可降）")
    ap.add_argument("--eps", type=float, default=1e-2)
    ap.add_argument("--fp64-mode", default="layerwise", choices=["layerwise", "cpu"])
    ap.add_argument("--load-dtype", default="bf16", choices=["bf16", "fp32"])
    ap.add_argument("--model-path", default=""); ap.add_argument("--model-sha16", default=""); ap.add_argument("--data-dir", default="")
    ap.add_argument("--max-states", type=int, default=0, help="仅干跑可降冻结态数（0＝冻结件全量）")
    ap.add_argument("--a6-child", action="store_true", help="内部：子进程 A6 环境变体·回读落盘态只算 D_model")
    ap.add_argument("--states-file", default=""); ap.add_argument("--states-sha16", default="")
    ap.add_argument("--tokenizer-path", default="", help="[队393 复验专用口] 仅 synthetic：本地 tokenizer 件目录·走真实 ids_of／cache_seq 路径（非读数）")
    ap.add_argument("--plan-remain-s", type=float, default=float("nan"))
    ap.add_argument("--plan-upper-s", type=float, default=6819.2,
                    help="规划面估时上限（budget_arith378.json 保守读法 6,819.2 s＝主控钉定 5,619.2＋2×子进程启动段上界 600·仅点火前）")
    ap.add_argument("--enforce-plan-gate", action="store_true")
    a = ap.parse_args()
    rc, note = RC_FAIL, ""
    try:
        rc = run(a)
    except SystemExit as e:
        rc = int(e.code) if isinstance(e.code, int) else RC_FAIL
        note = "fail-loud（见 stderr）"
    except BaseException as e:   # [队393 (b)] 未捕获异常路径同样闭合出口件（traceback 落 log·非零 rc）
        rc, note = P.handle_uncaught(a.out, "run_log.txt", e)
    P.close_stale_running(rc, note)   # [队393 (b)] 段级 running 态一并闭合
    write_rc(a.out, rc, note)
    sys.exit(rc)


if __name__ == "__main__":
    sys.exit(main())
