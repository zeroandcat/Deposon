#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队371｜C1 运行器增段＝probe 集冻结核＋逐 probe 读出（鲍勃-实验分析师·纯案头落码·CPU tiny 干跑≠真机验证）

关系如实列：
  * 底本＝在册运行器 run_pr_outlook336.py `8050a367d4df27cf`（只读·启动核指纹·漂移 rc=2）：Machine（D_model／D_a9／D_linear／
    perturbed_states／nll_top／train_arm）与常量 κ*＝1.0·gate_mult＝10（骨架 run_pr_outlook295.py A9·经 load_skeleton 指纹核取用）
    **逐字复用·0 复制改写**；判据/门值/判死线/τ 口径/读出式 0 改。
  * 新增（本件）＝①冻结件核（文件 sha16＋payload sha16 双核）②逐 probe·逐冻结态读出单元：
      injection_gate ＝ D_int ≥ gate_mult·τ_num（κ* 臂）      additive_false_detection ＝ |D_add|＞τ_num·(1+1e-9)（与底本 S3 同容差）
      A6 扰动差 ＝ |D_model(扰动环境) − D_model(基线环境)|（变体族见 A6_VARIANTS）
      A7 实现差 ＝ |D_linear(torch fp64) − D_linear(numpy longdouble)|（底本 S3 τ_num 配方逐字承引）
    ③率类 Clopper–Pearson 95%（骨架 cp_interval 复用）④validity certificate 出口形制（读数 0 预填·未跑单元＝null）。
  * 读出单元 n＝probe×冻结态（冻结件 n_unit·拟定）；**C1 判死线的可达性算术见冻结件 cp_arithmetic**（n=8 仅探针数时两门均不可达）。
  * 后端：`--backend synthetic`＝CPU tiny 干跑（本地随机初始化 tiny Qwen3 结构·合成文本·出口件标 dryrun_non_reading·非读数）；
    `--backend cuda`＝真机面（本窗 0 GPU·cuda 不可达 rc=2·0 冒充）。
  * A6 变体＝进程内 threads=1＋子进程环境变体 2 个（CUBLAS_WORKSPACE_CONFIG＝:4096:8／:16:8·须 torch 导入前设→子进程 --a6-child 承载；
    CPU 域该两变体＝仅验代码路径·0 扰动效应·如实标 env_only_cpu）。
出口：rc=0 读出件落盘（判定＝主控〔A.45〕·本件 0 自宣 validity）；rc=2 受阻 fail-loud；rc=3 规划门。
本地脚本名 0 与标准库同名。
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
RUN336_FILE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223", "run_pr_outlook336.py")
RUN336_SHA16 = "8050a367d4df27cf"
FREEZE_FILE = os.path.join(HERE, "S1_probe集冻结件_C1C2_队371_20261224.json")
FREEZE_SHA16 = "da6889b1558496de"
FREEZE_PAYLOAD_SHA16 = "6faf82b2cc59736b"
RC_DONE, RC_FAIL, RC_GATE = 0, 2, 3
A6_VARIANTS = [("threads1", {"mode": "inproc"}), ("cublas_ws_4096x8", {"mode": "subproc", "env": {"CUBLAS_WORKSPACE_CONFIG": ":4096:8"}}),
               ("cublas_ws_16x8", {"mode": "subproc", "env": {"CUBLAS_WORKSPACE_CONFIG": ":16:8"}})]
ADD_TOL = 1e-9   # 底本 S3：abs(D_add) <= tau_num*(1+1e-9)


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def canon(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def load_runner336():
    got = sha16(RUN336_FILE) if os.path.exists(RUN336_FILE) else None
    if got != RUN336_SHA16:
        fail("底本运行器指纹漂移/缺位 %s!=%s（%s）" % (got, RUN336_SHA16, RUN336_FILE))
    spec = importlib.util.spec_from_file_location("runner336_readonly", RUN336_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_freeze():
    if sha16(FREEZE_FILE) != FREEZE_SHA16:
        fail("probe 集冻结件指纹漂移 %s" % sha16(FREEZE_FILE))
    d = json.load(open(FREEZE_FILE, encoding="utf-8"))
    got = hashlib.sha256(canon(d["payload"]).encode("utf-8")).hexdigest()[:16]
    if got != FREEZE_PAYLOAD_SHA16 or got != d["payload_sha16"]:
        fail("冻结件 payload sha 不合 %s" % got)
    return d["payload"]


def state_indices(n_states, seeds):
    """等距取冻结态（冻结件 state_set.rule·跑前钉·非按数据择）。"""
    step = max(1, len(seeds) // n_states)
    return [seeds[i] for i in range(0, len(seeds), step)][:n_states]


def tau_num_of(R, M, st, asg, u):
    """τ_num 三件取最大（底本 S3 段配方逐字承引·口径 0 改）。返回 (tau_num, 分项)。"""
    import numpy as np
    S0, C0 = st
    Wt = M.Wtop_of(S0, C0, asg).cpu().numpy().astype(np.longdouble)
    xx = M.CACHE["dev0"]["x"][-1].cpu().numpy().astype(np.longdouble)
    un = u.to(M.torch.float64).numpy().astype(np.longdouble)

    def _sm(z):
        return np.exp(z - z.max()) / np.exp(z - z.max()).sum()

    def _jsn(p_, q_):
        mm = 0.5 * (p_ + q_)
        return 0.5 * np.sum(p_ * np.log(p_ / mm)) + 0.5 * np.sum(q_ * np.log(q_ / mm))

    o0 = _sm(Wt @ xx)
    rr = [_jsn(_sm((Wt * (1 + M.a.eps * un)[:, None]) @ xx), o0)] + \
         [_jsn(_sm((Wt * (1 + M.a.eps * np.eye(8, dtype=np.longdouble)[i] * un[i])[:, None]) @ xx), o0) for i in range(8)]
    tau_np = abs(float(rr[0] - sum(rr[1:])))
    tau_lin = abs(M.D_linear(S0, C0, asg, u, M.CACHE["dev0"]["x"][-1]))
    d_rep = abs(M.D_model(S0, C0, asg, u)[0] - M.D_model(S0, C0, asg, u)[0])
    return max(tau_lin, tau_np, d_rep), {"tau_additive_twin_torch": tau_lin, "tau_additive_twin_numpy_longdouble": tau_np, "tau_repeat": d_rep}


def readout_unit(R, M, st, asg, probe, with_a6):
    """逐 probe×态读出单元（读数由实跑产生·本函数 0 预填）。"""
    T = M.torch
    u = T.tensor(probe["u_eff"], dtype=T.float64)
    kappa, gm = R.load_skeleton().A9["kappa_star"], R.load_skeleton().A9["gate_mult"]
    d_base = M.D_model(st[0], st[1], asg, u)[0]
    tau, parts = tau_num_of(R, M, st, asg, u)
    D_int, m9 = M.D_a9(st[0], st[1], asg, u, kappa)
    D_add, _ = M.D_a9(st[0], st[1], asg, u, 0.0)
    a6 = {}
    if with_a6:
        for name, spec in A6_VARIANTS:
            if spec["mode"] == "inproc":
                prev = T.get_num_threads()
                T.set_num_threads(1)
                try:
                    dv = M.D_model(st[0], st[1], asg, u)[0]
                finally:
                    T.set_num_threads(prev)
                a6[name] = {"D_variant": dv, "abs_delta_D": abs(dv - d_base), "mode": "inproc"}
            else:
                a6[name] = {"mode": "subproc", "abs_delta_D": None, "note": "由父进程 --a6-child 回填"}
    return {"probe": probe["id"], "D_model_base": d_base, "tau_num": tau, "tau_parts": parts, "g_u": m9["g_u"], "dy_norm": m9["dy_norm"],
            "A9_D_int": D_int, "A9_D_add": D_add, "kappa_star": kappa, "gate_mult": gm, "gate_threshold": gm * tau,
            "injection_gate_hit": bool(D_int >= gm * tau),
            "additive_false_detection": bool(abs(D_add) > tau * (1 + ADD_TOL)),
            "A7_impl_diff_abs": abs(parts["tau_additive_twin_torch"] - parts["tau_additive_twin_numpy_longdouble"]),
            "A6": a6, "A6_max_abs_delta_D": (max(v["abs_delta_D"] for v in a6.values()) if a6 and all(v["abs_delta_D"] is not None for v in a6.values()) else None),
            "zero_injection_control": probe["g_u"] == 0.0,
            "control_gate_silent": (not bool(D_int >= gm * tau)) if probe["g_u"] == 0.0 else None}


def build_states(R, M, a, payload):
    sk = R.sk if hasattr(R, "sk") else R.load_skeleton()
    seeds = state_indices(payload["state_set"]["n_states"], sk.SEEDS2)
    if a.backend == "synthetic" and a.max_states:
        seeds = seeds[:a.max_states]
    train_ids = M.torch.cat([M.ids_of(t) for t in M.texts["train"]], dim=1)
    states = {}
    for sd in seeds:
        st, _, _ = M.train_arm("A1", sd, a.steps, train_ids, 1e-5)
        M.fresh_state()
        states[sd] = st
    return seeds, states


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
    ap.add_argument("--a6-child", action="store_true", help="内部：子进程 A6 环境变体·只落 D_model")
    ap.add_argument("--plan-remain-s", type=float, default=float("nan"))
    ap.add_argument("--plan-upper-s", type=float, default=8432.0, help="规划面估时上限（S2 预算口径件 C1 拟定值 8,432.4 s·仅点火前）")
    ap.add_argument("--enforce-plan-gate", action="store_true")
    a = ap.parse_args()
    if (a.max_states or a.steps != 30) and a.backend != "synthetic":
        fail("降态/降步仅限 synthetic 干跑")
    R = load_runner336()
    payload = load_freeze()
    if abs(a.eps - payload["eps"]) > 1e-15:
        fail("--eps 与冻结件 eps 不合（口径 0 改）%r vs %r" % (a.eps, payload["eps"]))
    sk = R.load_skeleton()
    if a.backend == "cuda" and not math.isnan(a.plan_remain_s) and a.enforce_plan_gate and a.plan_remain_s < a.plan_upper_s:
        fail("规划门：物理余量 %.0f s＜估时上限 %.0f s→0 点火" % (a.plan_remain_s, a.plan_upper_s), code=RC_GATE)
    out = a.out or os.path.join(HERE, "dryrun_非读数", "c1_%s_%d" % (a.backend, int(time.time())))
    os.makedirs(out, exist_ok=True)
    if os.path.exists(os.path.join(out, "run_summary.json")):
        fail("出口件 0 覆盖守卫：run_summary.json 已在档 %s" % out)
    t_all = time.time()
    M = R.Machine(a, open(os.path.join(out, "run_log.txt"), "a", encoding="utf-8"))
    M.cache_seq("dev0", M.texts["dev"][0])
    asg = M.assign_default()
    # 自检（合成径与真机径同跑）：κ* 常量取自骨架冻结源＋CP 已知值＋零注入 g_u=0
    chk = {"kappa_star_is_1.0": sk.A9["kappa_star"] == 1.0, "gate_mult_is_10": sk.A9["gate_mult"] == 10.0,
           "cp_known_k0_n40": abs(sk.cp_interval(0, 40)[1] - (1 - 0.025 ** (1 / 40))) < 1e-9,
           "probe_p07_g_zero": payload["probes"][7]["g_u"] == 0.0, "n_probes_is_8": payload["n_probes"] == 8}
    if not all(chk.values()):
        fail("自检不达 %s" % chk)
    seeds, states = build_states(R, M, a, payload)
    if a.a6_child:
        rows = [{"probe": p["id"], "D_model": M.D_model(states[s][0], states[s][1], asg, M.torch.tensor(p["u_eff"], dtype=M.torch.float64))[0]}
                for s in seeds for p in payload["probes"]]
        R.jdump({"a6_child": True, "env": {k: os.environ.get(k) for k in ("CUBLAS_WORKSPACE_CONFIG",)}, "rows": rows, "seeds": seeds},
                os.path.join(out, "a6_child.json"))
        print("rc=0 a6_child out=%s" % out)
        return 0
    rows = []
    for s in seeds:
        for p in payload["probes"]:
            r = readout_unit(R, M, states[s], asg, p, with_a6=True)
            r["seed"] = s
            rows.append(r)
    # A6 子进程环境变体（env 须 torch 导入前设→子进程承载）
    for name, spec in A6_VARIANTS:
        if spec["mode"] != "subproc":
            continue
        env = dict(os.environ); env.update(spec["env"])
        cmd = [sys.executable, os.path.abspath(__file__), "--backend", a.backend, "--steps", str(a.steps), "--max-states", str(a.max_states),
               "--a6-child", "--out", os.path.join(out, "a6_" + name)]
        if a.backend == "cuda":
            cmd += ["--model-path", a.model_path, "--model-sha16", a.model_sha16, "--data-dir", a.data_dir]
        cp = subprocess.run(cmd, env=env, capture_output=True, text=True)
        if cp.returncode != 0:
            fail("A6 子进程 %s rc=%d：%s" % (name, cp.returncode, (cp.stderr or "")[-300:]))
        child = json.load(open(os.path.join(out, "a6_" + name, "a6_child.json"), encoding="utf-8"))
        idx = [(sd, p["id"]) for sd in child["seeds"] for p in payload["probes"]]
        cmap = {k: v["D_model"] for k, v in zip(idx, child["rows"])}
        for r in rows:
            dv = cmap[(r["seed"], r["probe"])]
            r["A6"][name].update({"D_variant": dv, "abs_delta_D": abs(dv - r["D_model_base"]), "env": child["env"],
                                  "note": "env_only_cpu（CPU 域仅验代码路径·0 扰动效应）" if a.backend == "synthetic" else "cuda 环境变体"})
    for r in rows:
        r["A6_max_abs_delta_D"] = max(v["abs_delta_D"] for v in r["A6"].values())
    # 率类 CP 95%（读数由实跑产生·判定归主控）
    n = len(rows)
    k_int = sum(1 for r in rows if r["injection_gate_hit"])
    k_add = sum(1 for r in rows if r["additive_false_detection"])
    lo_int, hi_int = sk.cp_interval(k_int, n); lo_add, hi_add = sk.cp_interval(k_add, n)
    n_ctrl = [r for r in rows if r["zero_injection_control"]]
    summ = {"item": "C1 有效性门·逐 probe 读出（队371 增段）", "backend": a.backend, "dryrun_non_reading": a.backend == "synthetic",
            "readings": "dryrun_非读数" if a.backend == "synthetic" else "readings", "runner_sha16": sha16(os.path.abspath(__file__)),
            "runner336_sha16": RUN336_SHA16, "freeze_file_sha16": FREEZE_SHA16, "freeze_payload_sha16": FREEZE_PAYLOAD_SHA16,
            "selfcheck": chk, "n_states": len(seeds), "seeds": seeds, "n_probes": payload["n_probes"], "n_unit": n, "n_unit_planned": payload["n_unit"]["value"],
            "kappa_star": sk.A9["kappa_star"], "gate_mult": sk.A9["gate_mult"], "eps": a.eps,
            "rates_cp95": {"n": n, "injection_k": k_int, "injection_cp95": [lo_int, hi_int], "additive_false_k": k_add, "additive_false_cp95": [lo_add, hi_add],
                           "zero_injection_control_n": len(n_ctrl), "zero_injection_control_silent_k": sum(1 for r in n_ctrl if r["control_gate_silent"]),
                           "verdict": None, "note": "判定（检出率 CP 下界＞0.80∧additive 假检出上界＜0.05∧A6/A7 validity）归主控〔A.45〕·本件 0 自宣"},
            "wall_s_total": round(time.time() - t_all, 3), "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "exit": {"status": "done", "rc": 0}}
    R.jdump(rows, os.path.join(out, "c1_validity_per_probe.json"))
    R.jdump(summ, os.path.join(out, "run_summary.json"))
    print("rc=0 dry=%s n_unit=%d k_int=%d k_add=%d out=%s wall=%.2fs" % (M.dry, n, k_int, k_add, out, summ["wall_s_total"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
