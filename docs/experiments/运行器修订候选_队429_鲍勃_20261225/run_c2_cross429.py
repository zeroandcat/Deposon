#!/usr/bin/env python3
# [队429 修订候选·鲍勃·缺陷位修订·生效采认归主控〔A.45〕·0 自宣生效] 底本＝run_c2_cross393.py `75860014c9194619`（393 件 0 触）·本件相对底本仅改 2 行＝
#  (1) train_arm_c2 L130 缺陷位（cpu 噪声张量×cuda 载体·队395 真机首证 rc=2）→cn[j].to(ca0.device)〔b4 候选值 σ_c/c_seed 流 0 改〕；
#  (2) 共用补丁件引用 runner_patch393→runner_patch429（内存态使骨架 cp_interval 调用改走 cp_interval429·判据/阈值 0 改）。
#  diff 见窗域 diff/run_c2_cross_429.diff·cuda 径不可案头验证→归队430 首步 cuda 径核。
# [队393 修订候选·鲍勃·生效采认归主控〔A.45〕·0 自宣生效] 冻结件 run_c2_cross379.py `bb2f3a5896cc4cbb` 的修订候选（冻结件 0 触）。
#  改动三类＝(a) Machine 新建后挂载分词器〔runner_patch393.mount_tokenizer·形制沿 r337 L575〕＋复验口 --tokenizer-path；
#  (b) 未捕获异常路径同样闭合 exit_rc.json；(c) 底本引用 r336→r337 `8a5b57fc057e6d8f`（d_ci_nct 修正件）＋CI 已知值自检〔供料注③〕。
#  以下头注＝队379 原文（其中「run_pr_outlook336.py `8050a367d4df27cf`」一行已由 (c) 改指 r337·原句留档）。逐件 diff 见窗域 *_393.diff。
# -*- coding: utf-8 -*-
"""队379｜C2 运行器增段＝训练重复×多探针×初始化交叉（含 b4 carrier initialisation 单独随机化臂）

鲍勃-实验分析师·纯案头落码·CPU tiny 干跑≠真机验证·读数 0 预填·生效自宣 0（判定与生效定谳归主控验收位〔A.45〕）。

关系如实列：
  * 底本链（只读·启动核指纹·漂移 rc=2·0 覆盖）：队378 C1 运行器 run_c1_validity378.py `f76a6e7866870af9` → 队371 运行器
    `688357a532d6ce48`（load_freeze／readout_unit／tau_num_of·经 import 复用）→ run_pr_outlook336.py `8050a367d4df27cf`
    （Machine／paired_prod／d_ci_nct／digest·经 import 复用）→ 骨架 295 `eb72b753e5817f5e`（SEEDS2／J1P／JCELL1／A9·判据值 0 改）。
  * probe 集＝S1 冻结件 `da6889b1558496de`（C1/C2 同集·8 probe·payload sha 双核）。
  * **训练段＝336 件 Machine.train_arm 对位改写（仅初值两行参数化＝step 初值／carrier 初值）·其余逐字**；CPU tiny 自检＝
    noisy 臂与 336 原件同 seed digest 逐位合／all-ones 臂与「step_noise 置零后的 336 原件」digest 合（见 align_check）。
  * 初始化三臂（分开报告·0 合并）：
      all_ones        step 初值＝1（全一·第 1 轮形制）        carrier 初值＝成员行均值（确定）
      noisy_step      step 初值＝1+1e-2·g(seed)〔336 件 L451 同式〕 carrier 初值＝成员行均值（确定）＝在册第 2 轮形制
      b4_carrier_rand step 初值＝1+1e-2·g(seed)（固定同上）     carrier 初值＝均值×(1+1e-2·h(c_seed_r))＝**单独随机化位**
    数据序＝三臂同为在册定序（0 洗牌·P-07 条件件沿）。
  * **b4 臂两值＝候选拟定值·待主控钉·0 生效**：σ_c＝1e-2（承 step-buffer σ_init 同尺度在册先例）；c_seed_r＝B4_CBASE+r（独立流·
    与 SEEDS2／+7／+11／+99 流不相交）。在册 0 锚位如实列（见 C2 件 [增列·队379]）。
  * 两档 S=30／S=100·40 training repetitions（SEEDS2·tiny 干跑可降）·逐 seed 训 A1（真束）与 A8（sham）·逐 probe 读
    D_true／D_sham；D_pseudo 逐 probe 一次（336 件 S2 段同式·与 seed／臂／档无关）。
  * 统计（逐初始化臂×档×probe·J1′ 四条件阈值逐字承骨架·0 改）：Δ_r＝D_true−D_sham·d_hat／p／非中心 t 区间＝336 paired_prod；
    方向＝mean(D_true)＞mean(D_pseudo) ∧＞mean(D_sham)；τ_num＝seed0 A1 态逐 probe（R.tau_num_of）；8 probe Holm（族＝8·逐臂逐档）；
    方差分解＝Δ 的 seed×probe 两向随机效应矩估计（交互与误差同归残差·每单元 1 次 不可分·如实列）。
  * 出口 verdict＝mechanical_candidate（C2 原行判死线机械核·候选态）·final＝None（归主控）；C1 有效性门状态由 --c1-gate 传入
    （默认 unjudged→候选＝未决）。A9／A7 逐 probe 读数（seed0 态）随件落盘。
  * 分段续跑形制（超单窗硬门 7,200 s·budget_arith379.json）：一段＝一臂×一档·`--arm/--tier` 指定·段出口件 0 覆盖守卫·
    `--combine` 汇总 6 段（sha 核·缺段／指纹不合 rc=2·0 以剩余段出结论）。规划门仅点火前（rc=3）·运行中 0 硬帽派生自停〔A.59〕。
出口：rc=0 段读出件／汇总件落盘；rc=2 受阻 fail-loud；rc=3 规划门。本地脚本名 0 与标准库同名。
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location("runner_patch393", os.path.join(HERE, "runner_patch429.py"))   # [队429] 共用补丁函数件（393 件内存态改指版·见头注）
P = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(P)
EXP_ROOT = os.path.dirname(HERE)
RUN378_FILE = os.path.join(P.BASE_ROOT, "生效收口_队378_20261224", "run_c1_validity378.py")   # [队393·目录迁移锚位]
RUN378_SHA16 = "f76a6e7866870af9"
RC_DONE, RC_FAIL, RC_GATE = 0, 2, 3
SEG_FORMAT = "c2_seg_v1"
INIT_ARMS = ("all_ones", "noisy_step", "b4_carrier_rand")
ARM_FACTOR = {"all_ones": {"step_init": "1（全一）", "carrier_init": "成员行均值（确定）", "data_order": "在册定序"},
              "noisy_step": {"step_init": "1+1e-2·g(seed)", "carrier_init": "成员行均值（确定）", "data_order": "在册定序"},
              "b4_carrier_rand": {"step_init": "1+1e-2·g(seed)（固定）", "carrier_init": "均值×(1+1e-2·h(B4_CBASE+r))（单独随机化·候选拟定值）",
                                  "data_order": "在册定序"}}
SIGMA_INIT = 1e-2     # 336 件 train_arm L451 同式
B4_SIGMA_C = 1e-2     # 候选拟定值·待主控钉
B4_CBASE = 990001     # 候选拟定值·待主控钉
PLAN_UPPER_S = {30: 2912.1, 100: 6073.9}   # budget_arith379.json per_segment_upper_s（规划面拟定值·smoke 后重冻结）
SINGLE_WINDOW_GATE_S = 7200.0
SEEDS2 = None


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def load_base():
    got = sha16(RUN378_FILE) if os.path.exists(RUN378_FILE) else None
    if got != RUN378_SHA16:
        fail("底本运行器(378)指纹漂移/缺位 %s!=%s（%s）" % (got, RUN378_SHA16, RUN378_FILE))
    spec = importlib.util.spec_from_file_location("runner378_readonly", RUN378_FILE)
    m378 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m378)
    R = m378.load_runner371()
    return m378, R, P.repoint_336_to_337(R)   # [队393 (c)] 底本引用 r336→r337（内存态·371 件 0 触）


def write_rc(out, rc, note=""):
    """出口 rc 落文件〔队352 教训〕。"""
    if out:
        os.makedirs(out, exist_ok=True)
        P.note_running(out) if rc == "running" else None   # [队393 (b)] 段级 running 态登记
        with open(os.path.join(out, "exit_rc.json"), "w", encoding="utf-8") as f:
            json.dump({"rc": rc, "note": note, "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, f, ensure_ascii=False)


def tensor_sha16(t):
    return hashlib.sha256(t.detach().cpu().numpy().tobytes()).hexdigest()[:16]


def carrier_noise(M, cseed):
    if not hasattr(M, "_cnoise"):
        M._cnoise = {}
    if cseed not in M._cnoise:
        M._cnoise[cseed] = M.torch.randn(2, M.shape[1], generator=M.torch.Generator(device="cpu").manual_seed(cseed), dtype=M.torch.float64)
    return M._cnoise[cseed]


def train_arm_c2(M, kind, seed, steps, train_ids, lr, arm, rep_idx):
    """336 件 Machine.train_arm 对位改写：仅 step／carrier 初值两行按 arm 参数化（A0 径不在本件）·其余逐字。"""
    torch, F = M.torch, M.F
    if arm not in INIT_ARMS or kind not in ("A1", "A8"):
        fail("train_arm_c2 参数越界 kind=%s arm=%s" % (kind, arm))
    M.fresh_state(); torch.manual_seed(seed)
    cids = (6, 7) if kind == "A8" else (1, 2)
    holder = {"kind": kind, "cids": cids, "step": {}, "carrier": {}, "rows": {}}
    g = M.step_noise(seed); W = M.LIN.weight
    cn = carrier_noise(M, B4_CBASE + rep_idx) if arm == "b4_carrier_rand" else None
    init_rec = {}
    for j, cid in enumerate(cids):
        rows = slice(j * 4, j * 4 + 4)
        if arm == "all_ones":   # [队379 对位] 全一初值＝第 1 轮形制（g 不消费）
            st = torch.ones(4, dtype=torch.float32, device=M.dev).clone().requires_grad_(True)
        else:                   # 336 件 L451 同式
            st = (1.0 + SIGMA_INIT * g[j]).to(torch.float32).to(M.dev).clone().requires_grad_(True)
        ca0 = W.detach()[rows].to(torch.float64).mean(0)
        if cn is not None:      # [队379·b4] carrier initialisation 单独随机化（候选拟定值·乘性噪声·独立 seed 流）
            # [队429 修订·缺陷位唯一改动] 队379 增段遗留＝cpu 噪声张量×cuda 载体（队395 真机首证 rc=2）→噪声张量乘前移至载体设备·dtype 沿 ca0（float64）
            ca0 = ca0 * (1.0 + B4_SIGMA_C * cn[j].to(ca0.device))
        ca = ca0.to(torch.float32).clone().requires_grad_(True)
        holder["step"][cid], holder["carrier"][cid], holder["rows"][cid] = st, ca, rows
        init_rec[cid] = {"step0": [float(v) for v in st.detach()], "carrier0_sha16": tensor_sha16(ca.detach().to(torch.float64))}
    # ---- 以下训练段逐字承 336 件 train_arm L455–482 ----
    def folded(x, _h=holder):
        Wr = M.LIN.weight
        add = torch.cat([(_h["step"][c][:, None] * _h["carrier"][c][None, :]).to(Wr.dtype) for c in _h["cids"]], 0)
        if _h["kind"] == "A8":
            top = Wr.detach()[0:8] + add
        else:
            top = add
        return F.linear(x, torch.cat([top, Wr.detach()[8:]], 0), M.LIN.bias)
    M.LIN.forward = folded
    params = list(holder["step"].values()) + list(holder["carrier"].values())
    opt = torch.optim.SGD(params, lr=lr)
    last = None
    for st_i in range(1, steps + 1):
        out = M.model(input_ids=train_ids)
        loss = F.cross_entropy(out.logits[0, :-1].float(), train_ids[0, 1:])
        opt.zero_grad(set_to_none=True); loss.backward()
        with torch.no_grad():
            gn = float(sum(float(p.grad.norm()) for p in params if p.grad is not None))
        if not (math.isfinite(float(loss)) and math.isfinite(gn)):
            fail("%s/%s 非有限 seed=%d step=%d" % (kind, arm, seed, st_i))
        opt.step(); last = float(loss)
    state = ({str(k): holder["step"][k].detach().to(torch.float64).clone() for k in holder["cids"]},
             {str(k): holder["carrier"][k].detach().to(torch.float64).clone() for k in holder["cids"]})
    return state, last, gn, init_rec


def align_check(M, R336, train_ids, steps, seed):
    """CPU tiny 对位自检：本件训练段 noisy 臂＝336 原件 digest 逐位合；all-ones 臂＝336 原件 step_noise 置零后 digest 合。"""
    if not M.dry:
        fail("align_check 仅限 synthetic 干跑")
    ref_n = M.train_arm("A1", seed, steps, train_ids, 1e-5)[0]; M.fresh_state()
    mine_n = train_arm_c2(M, "A1", seed, steps, train_ids, 1e-5, "noisy_step", 0); M.fresh_state()
    orig = M.step_noise
    M.step_noise = lambda s, _t=M.torch: _t.zeros(2, 4, dtype=_t.float64)
    try:
        ref_o = M.train_arm("A1", seed, steps, train_ids, 1e-5)[0]
    finally:
        del M.step_noise
    M.fresh_state()
    mine_o = train_arm_c2(M, "A1", seed, steps, train_ids, 1e-5, "all_ones", 0); M.fresh_state()
    b4 = train_arm_c2(M, "A1", seed, steps, train_ids, 1e-5, "b4_carrier_rand", 0); M.fresh_state()
    b4b = train_arm_c2(M, "A1", seed, steps, train_ids, 1e-5, "b4_carrier_rand", 1); M.fresh_state()
    i_n, i_o, i_b, i_b2 = mine_n[3], mine_o[3], b4[3], b4b[3]
    return {"noisy_aligned_336_digest_equal": R336.digest(ref_n) == R336.digest(mine_n[0]),
            "all_ones_aligned_336_zero_noise_digest_equal": R336.digest(ref_o) == R336.digest(mine_o[0]),
            "all_ones_step0_is_one": all(v == 1.0 for c in i_o for v in i_o[c]["step0"]),
            "b4_step0_same_as_noisy": all(i_b[c]["step0"] == i_n[c]["step0"] for c in i_b),
            "b4_carrier0_differs_from_deterministic": all(i_b[c]["carrier0_sha16"] != i_n[c]["carrier0_sha16"] for c in i_b),
            "b4_carrier0_stream_depends_on_rep": all(i_b[c]["carrier0_sha16"] != i_b2[c]["carrier0_sha16"] for c in i_b)}


def pseudo_per_probe(M, a, probes):
    """D_pseudo 逐 probe（336 件 S2 段 L634–641 同式·仅 u0→逐 probe u_eff）·与 seed／臂／档无关。"""
    T = M.torch
    c0 = M.CACHE["dev0"]; d_base = M.dist(M.logits_last(M.Wbase_top[None], c0)[0])
    out = {}
    for p in probes:
        gen = T.Generator(device="cpu").manual_seed(SEEDS2[0] + 11)
        delta = (a.eps * T.nn.functional.normalize(T.randn(8, M.shape[1], generator=gen, dtype=T.float64), dim=1)).to(M.dev)
        rj = float(M.js64(M.dist(M.logits_last((M.Wbase_top + delta)[None], c0)[0]), d_base))
        ri = 0.0
        for i in range(8):
            dd = T.cat([delta[:i], T.zeros(1, M.shape[1], dtype=T.float64, device=M.dev), delta[i + 1:]])
            ri += float(M.js64(M.dist(M.logits_last((M.Wbase_top + dd)[None], c0)[0]), d_base))
        out[p["id"]] = rj - ri
    return out


def run_segment(a):
    m378, R, R336 = load_base()
    cirec = P.ci_known_value_check(R336)   # [队393·供料注③] C2 CI 位复验＝修订件 d_ci_nct 已知值（不合 rc=2）
    payload = R.load_freeze()
    if abs(a.eps - payload["eps"]) > 1e-15:
        fail("--eps 与冻结件 eps 不合（口径 0 改）%r vs %r" % (a.eps, payload["eps"]))
    sk = R336.load_skeleton()
    global SEEDS2
    SEEDS2 = sk.SEEDS2
    if (a.max_seeds or a.steps != a.tier) and a.backend != "synthetic":
        fail("降 seed／降步仅限 synthetic 干跑")
    out = a.out or os.path.join(HERE, "dryrun_非读数", "%s_S%d_%d" % (a.arm, a.steps, int(time.time())))
    os.makedirs(out, exist_ok=True)
    write_rc(out, "running")
    if os.path.exists(os.path.join(out, "c2_seg.json")):
        fail("出口件 0 覆盖守卫：c2_seg.json 已在档 %s" % out)
    if a.backend == "cuda" and not math.isnan(a.plan_remain_s) and a.enforce_plan_gate and a.plan_remain_s < a.plan_upper_s:
        fail("规划门：物理余量 %.0f s＜段估时上限 %.0f s→0 点火" % (a.plan_remain_s, a.plan_upper_s), code=RC_GATE)
    t_all = time.time()
    M = R336.Machine(a, open(os.path.join(out, "run_log.txt"), "a", encoding="utf-8"))
    tokrec = P.mount_tokenizer(M, a, a.tokenizer_path)   # [队393 (a)] Machine 新建后·首次 cache_seq／ids_of 之前挂载分词器
    asg = M.assign_default()
    seeds = list(sk.SEEDS2)
    if a.backend == "synthetic" and a.max_seeds:
        seeds = seeds[:a.max_seeds]
    chk = {"kappa_star_is_1.0": sk.A9["kappa_star"] == 1.0, "gate_mult_is_10": sk.A9["gate_mult"] == 10.0,
           "cp_known_k0_n40": abs(sk.cp_interval(0, 40)[1] - (1 - 0.025 ** (1 / 40))) < 1e-9,
           "probe_p07_g_zero": payload["probes"][7]["g_u"] == 0.0, "n_probes_is_8": payload["n_probes"] == 8,
           "n_seeds_is_40_or_dryrun": len(seeds) == 40 or a.backend == "synthetic",
           "plan_upper_matches_budget": abs(PLAN_UPPER_S[a.tier] - a.plan_upper_s) < 1e-6, "ci95_known_value": cirec["ok"]}
    M.cache_seq("dev0", M.texts["dev"][0])
    train_ids = M.torch.cat([M.ids_of(t) for t in M.texts["train"]], dim=1)
    al = None
    if a.backend == "synthetic":
        al = align_check(M, R336, train_ids, a.steps, seeds[0])
        chk["training_segment_aligned"] = all(al.values())
    if not all(chk.values()):
        fail("自检不达 %s" % chk)
    pseudo = pseudo_per_probe(M, a, payload["probes"])
    rows, st1 = [], {}
    for r, seed in enumerate(seeds):
        s1, _, _, init1 = train_arm_c2(M, "A1", seed, a.steps, train_ids, 1e-5, a.arm, r); M.fresh_state()
        s8, _, _, init8 = train_arm_c2(M, "A8", seed, a.steps, train_ids, 1e-5, a.arm, r); M.fresh_state()
        if not M.torch.equal(M.LIN.weight.detach(), M.pristine):
            fail("A2 卸载后成员行未逐位恢复 seed=%d" % seed)
        st1[seed] = s1
        rec = {"rep": r, "seed": seed, "init_A1": init1, "init_A8": init8, "digest_A1": R336.digest(s1), "digest_A8": R336.digest(s8), "per_probe": {}}
        for p in payload["probes"]:
            u = M.torch.tensor(p["u_eff"], dtype=M.torch.float64)
            dt = M.D_model(s1[0], s1[1], asg, u)[0]; ds = M.D_model(s8[0], s8[1], asg, u)[0]
            rec["per_probe"][p["id"]] = {"D_true": dt, "D_sham": ds, "D_pseudo": pseudo[p["id"]], "delta": dt - ds}
        rows.append(rec)
        print("SEED %d done" % seed, flush=True)
    keys = ("D_model_base", "tau_num", "A9_D_int", "A9_D_add", "gate_threshold", "injection_gate_hit", "additive_false_detection", "A7_impl_diff_abs")
    validity = []
    for p in payload["probes"]:
        ro = R.readout_unit(R336, M, st1[seeds[0]], asg, p, with_a6=False)
        validity.append(dict([("probe", p["id"])] + [(k, ro[k]) for k in keys]))
    seg = {"format": SEG_FORMAT, "item": "C2 训练重复×多探针×初始化交叉·段读出（队379 增段·含 b4 臂）", "arm": a.arm,
           "arm_factor": ARM_FACTOR[a.arm], "tier": a.tier, "steps": a.steps, "backend": a.backend,
           "dryrun_non_reading": a.backend == "synthetic", "readings": "dryrun_非读数" if a.backend == "synthetic" else "readings",
           "runner_sha16": sha16(os.path.abspath(__file__)), "runner378_sha16": RUN378_SHA16, "runner371_sha16": m378.RUN371_SHA16,
           "runner337_sha16": R.RUN336_SHA16, "skeleton_sha16": R336.SKEL_SHA16, "tokenizer_mount": tokrec, "ci95_known_value": cirec,
           "freeze_file_sha16": R.FREEZE_SHA16, "freeze_payload_sha16": R.FREEZE_PAYLOAD_SHA16,
           "b4_params": ({"sigma_c": B4_SIGMA_C, "c_seed_rule": "B4_CBASE+r·r＝重复序", "c_base": B4_CBASE, "status": "候选拟定值·待主控钉·0 生效"}
                         if a.arm == "b4_carrier_rand" else None),
           "selfcheck": chk, "align_check": al, "seeds": seeds, "n_seeds": len(seeds), "n_probes": payload["n_probes"], "eps": a.eps,
           "kappa_star": sk.A9["kappa_star"], "gate_mult": sk.A9["gate_mult"], "validity_probe_seed0_state": validity, "rows": rows,
           "plan_gate_pre_ignition": {"plan_upper_s": a.plan_upper_s, "enforced": bool(a.enforce_plan_gate), "single_window_gate_s": SINGLE_WINDOW_GATE_S,
                                      "note": "段估时上限＝budget_arith379.json 拟定值·smoke 后先于读数冻结·运行中 0 硬帽派生自停〔A.59〕"},
           "wall_s_total": round(time.time() - t_all, 3), "t_start": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "exit": {"status": "done", "rc": RC_DONE}}
    R336.jdump(seg, os.path.join(out, "c2_seg.json"))
    print("rc=0 dry=%s arm=%s steps=%d n_seeds=%d out=%s wall=%.2fs" % (M.dry, a.arm, a.steps, len(seeds), out, seg["wall_s_total"]))
    return RC_DONE


def holm(pvals):
    m = len(pvals); order = sorted(range(m), key=lambda i: pvals[i]); adj = [None] * m; run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * pvals[i])); adj[i] = run
    return adj


def var_decomp(mat):
    """Δ[r][p] 两向随机效应矩估计（seed 随机·probe 随机·交互⊂残差）。"""
    nr, npr = len(mat), len(mat[0])
    m = sum(sum(r) for r in mat) / (nr * npr)
    mr = [sum(r) / npr for r in mat]; mp = [sum(mat[i][j] for i in range(nr)) / nr for j in range(npr)]
    ms_seed = npr * sum((x - m) ** 2 for x in mr) / (nr - 1)
    ms_probe = nr * sum((x - m) ** 2 for x in mp) / (npr - 1)
    ms_res = sum((mat[i][j] - mr[i] - mp[j] + m) ** 2 for i in range(nr) for j in range(npr)) / ((nr - 1) * (npr - 1))
    raw = {"seed": (ms_seed - ms_res) / npr, "probe": (ms_probe - ms_res) / nr, "residual_interaction_plus_error": ms_res}
    tot = sum(max(v, 0.0) for v in raw.values())
    return {"n_seed": nr, "n_probe": npr, "sigma2_raw": raw, "sigma2_truncated_at_0": {k: max(v, 0.0) for k, v in raw.items()},
            "share": {k: (max(v, 0.0) / tot if tot > 0 else None) for k, v in raw.items()},
            "note": "每单元 1 次→交互方差与误差方差不可分（同归残差）·负分量按 0 截断并留原值"}


def combine(a):
    m378, R, R336 = load_base()
    P.ci_known_value_check(R336)   # [队393·供料注③] CI 位复验
    payload = R.load_freeze(); sk = R336.load_skeleton()
    root = a.out
    segs, files = {}, {}
    for arm in INIT_ARMS:
        for tier in (30, 100):
            f = os.path.join(root, "%s_S%d" % (arm, tier), "c2_seg.json")
            if not os.path.exists(f):
                fail("缺段 %s（6 段须齐·0 以剩余段出结论）" % f)
            s = json.load(open(f, encoding="utf-8"))
            files[os.path.relpath(f, root)] = sha16(f)
            if s.get("format") != SEG_FORMAT or s["arm"] != arm or s["tier"] != tier:
                fail("段件格式/臂/档不合 %s" % f)
            segs[(arm, tier)] = s
    ref = segs[(INIT_ARMS[0], 30)]
    if ref["runner_sha16"] != sha16(os.path.abspath(__file__)):
        fail("段件运行器指纹与现运行器不一致 %s!=%s（0 以异版汇总）" % (ref["runner_sha16"], sha16(os.path.abspath(__file__))))
    steps = {t: segs[(INIT_ARMS[0], t)]["steps"] for t in (30, 100)}
    for k, s in segs.items():
        if (s["runner_sha16"] != ref["runner_sha16"] or s["freeze_file_sha16"] != ref["freeze_file_sha16"] or s["seeds"] != ref["seeds"]
                or s["steps"] != steps[k[1]] or s["exit"]["rc"] != RC_DONE):
            fail("段间运行器／冻结件／seed 集／步数不一致或段 rc≠0 %s" % (k,))
    probes = [p["id"] for p in payload["probes"]]
    arm_tab = {}
    for arm in INIT_ARMS:
        for tier in (30, 100):
            s = segs[(arm, tier)]
            per = {}
            for pid in probes:
                dts = [r["per_probe"][pid]["D_true"] for r in s["rows"]]; dss = [r["per_probe"][pid]["D_sham"] for r in s["rows"]]
                dps = [r["per_probe"][pid]["D_pseudo"] for r in s["rows"]]
                deltas = [x - y for x, y in zip(dts, dss)]
                _m = sum(deltas) / len(deltas)
                if math.sqrt(sum((x - _m) ** 2 for x in deltas) / (len(deltas) - 1)) == 0:   # Δ sd=0 退化（与底本 paired_prod 同判式）（底本 paired_prod 同判）→逐 probe 标记·臂档候选＝未决·呈主控
                    per[pid] = {"n": len(deltas), "stats_unavailable": "Δ sd=0 退化（D_true≡D_sham）·统计面不可计算", "supported_raw": False, "supported_holm": False,
                                "d_ci95_nct": None, "p_two_sided": None, "degenerate": True}
                    continue
                J = R336.paired_prod(deltas)
                v = next(x for x in s["validity_probe_seed0_state"] if x["probe"] == pid)
                mt, ms, mp = sum(dts) / len(dts), sum(dss) / len(dss), sum(dps) / len(dps)
                direction_ok = mt > mp and mt > ms
                conds = {"d_ge_0.8": J["d_hat"] >= sk.J1P["d_min"], "p_lt_0.05": J["p_two_sided"] < sk.J1P["p_max"],
                         "ci_lo_gt_tau": J["d_ci95_nct"][0] > v["tau_num"], "direction_true_gt_pseudo_and_sham": direction_ok}
                per[pid] = {"degenerate": False, "n": J["n"], "d_hat": J["d_hat"], "p_two_sided": J["p_two_sided"], "d_ci95_nct": J["d_ci95_nct"],
                            "mean_D_true": mt, "mean_D_sham": ms, "mean_D_pseudo": mp, "tau_num_seed0": v["tau_num"], "conditions": conds,
                            "supported_raw": all(conds.values()), "a9_gate_hit_seed0": v["injection_gate_hit"],
                            "additive_false_detection_seed0": v["additive_false_detection"], "A7_impl_diff_abs_seed0": v["A7_impl_diff_abs"]}
            deg = [p for p in probes if per[p].get("degenerate")]
            pvals = [per[p]["p_two_sided"] if per[p]["p_two_sided"] is not None else 1.0 for p in probes]
            adj = holm(pvals)
            for pid, ap_ in zip(probes, adj):
                if per[pid].get("degenerate"):
                    continue
                c = dict(per[pid]["conditions"]); c["p_holm_lt_0.05"] = ap_ < sk.J1P["p_max"]
                per[pid]["p_holm"] = ap_; per[pid]["supported_holm"] = all(c.values())
            mat = [[r["per_probe"][pid]["delta"] for pid in probes] for r in s["rows"]]
            arm_tab[(arm, tier)] = {"per_probe": per, "degenerate_probes": deg, "variance_decomp_delta": var_decomp(mat),
                                   "n_supported_raw": sum(per[p]["supported_raw"] for p in probes),
                                   "n_supported_holm": sum(per[p]["supported_holm"] for p in probes),
                                   "all_ci95_upper_lt_0.5": all(per[p]["d_ci95_nct"] is not None and per[p]["d_ci95_nct"][1] < sk.JCELL1["dead_if_ci95_upper_below"] for p in probes)}
    cand = {}
    for arm in INIT_ARMS:
        t30, t100 = arm_tab[(arm, 30)], arm_tab[(arm, 100)]
        if t30["degenerate_probes"] or t100["degenerate_probes"]:
            cand[arm] = "undecided（统计面退化·Δ sd=0·呈主控·tiny 干跑＝非读数）"
        elif a.c1_gate != "pass":
            cand[arm] = "undecided（C1 有效性门 %s→J1 只能未决）" % ("未过" if a.c1_gate == "fail" else "未判")
        elif t30["n_supported_holm"] == 0 and t100["n_supported_holm"] == 0 and t30["all_ci95_upper_lt_0.5"] and t100["all_ci95_upper_lt_0.5"]:
            cand[arm] = "dead（候选·限该初始化×该 probe 集）"
        elif t30["n_supported_holm"] == 8 and t100["n_supported_holm"] == 8:
            cand[arm] = "support（候选·全 probe 两档）"
        elif t30["n_supported_holm"] > 0 or t100["n_supported_holm"] > 0:
            cand[arm] = "not supported, probe-dependent（候选）"
        else:
            cand[arm] = "underpowered, undecided（候选）"
    summ = {"item": "C2 训练重复×多探针×初始化交叉·汇总统计（队379 增段·含 b4 臂）", "format": "c2_cross_v1",
            "dryrun_non_reading": ref["dryrun_non_reading"], "readings": ref["readings"], "runner_sha16": sha16(os.path.abspath(__file__)),
            "seg_files_sha16": files, "freeze_file_sha16": ref["freeze_file_sha16"], "freeze_payload_sha16": ref["freeze_payload_sha16"],
            "steps": steps, "n_seeds": ref["n_seeds"], "probes": probes, "arms": list(INIT_ARMS), "arm_factor": ARM_FACTOR,
            "b4_params": segs[("b4_carrier_rand", 30)]["b4_params"], "c1_gate_status_input": a.c1_gate,
            "criteria_source": "骨架 295 J1P／JCELL1 逐字（d≥0.8·p<0.05·CI 下界＞τ_num·方向）·Holm 族＝8 逐臂逐档·判死线＝C2 件 L12 原行",
            "per_arm_tier": {"%s|S%d" % k: v for k, v in arm_tab.items()},
            "mechanical_candidate_verdict": cand,
            "final_verdict": None, "note": "判定与生效定谳归主控验收位〔A.45〕·本件 0 自宣·候选读法以 Holm 后支持计数为准（raw 计数并列）",
            "t": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "exit": {"status": "done", "rc": RC_DONE}}
    R336.jdump(summ, os.path.join(root, "c2_cross_stats.json"))
    print("rc=0 combine cand=%s out=%s" % (cand, root))
    return RC_DONE


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="synthetic", choices=["synthetic", "cuda"])
    ap.add_argument("--arm", default="noisy_step", choices=list(INIT_ARMS))
    ap.add_argument("--tier", type=int, default=30, choices=[30, 100])
    ap.add_argument("--steps", type=int, default=0, help="步数（0＝档位默认 30／100·仅干跑可降）")
    ap.add_argument("--combine", action="store_true", help="汇总模式：--out 为 6 段根目录")
    ap.add_argument("--c1-gate", default="unjudged", choices=["pass", "fail", "unjudged"], help="C1 有效性门状态（主控定谳后传入·默认未判）")
    ap.add_argument("--out", default="")
    ap.add_argument("--eps", type=float, default=1e-2)
    ap.add_argument("--fp64-mode", default="layerwise", choices=["layerwise", "cpu"])
    ap.add_argument("--load-dtype", default="bf16", choices=["bf16", "fp32"])
    ap.add_argument("--model-path", default=""); ap.add_argument("--model-sha16", default=""); ap.add_argument("--data-dir", default="")
    ap.add_argument("--max-seeds", type=int, default=0, help="仅干跑可降重复数（0＝40）")
    ap.add_argument("--tokenizer-path", default="", help="[队393 复验专用口] 仅 synthetic：本地 tokenizer 件目录·走真实 ids_of／cache_seq 路径（非读数）")
    ap.add_argument("--plan-remain-s", type=float, default=float("nan"))
    ap.add_argument("--plan-upper-s", type=float, default=0.0, help="0＝档位默认（budget_arith379.json 段上限·仅点火前）")
    ap.add_argument("--enforce-plan-gate", action="store_true")
    a = ap.parse_args()
    if not a.steps:
        a.steps = a.tier
    if not a.plan_upper_s:
        a.plan_upper_s = PLAN_UPPER_S[a.tier]
    rc, note = RC_FAIL, ""
    try:
        rc = combine(a) if a.combine else run_segment(a)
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
