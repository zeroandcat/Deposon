#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""strc_edit_c2_v1.py — 队81 结构级魔改深化段行使器（PR_STRC-D1 设计件 §五 冻结值面·0 按结果调线）
队81 魔改线深化行使窗·候选形丙 深化段（A.28 门控多轮第 2 轮·队72 丙形首行使沿 keys=313 → 本窗深化 keys=314）
D1 键面扩展＝+habit_dual_gate[4] FP32（双象器官 dual_presence 四键门对位·占位零形·0 预填语义·计数面·释义权 PI）
D2 观察口深化＝forward hooks 只读观察口（T3-补段 三不纪律：0 返值/0 持可变模块引用/0 保留计算图/0 RNG 消耗）
D3 调用链深化＝carrier_step 逐步推进（120 写点）＋carrier_state[1]=末层观察 EMA(α=0.1)·forward 毕提交
D4 消融面＝主行使毕同种子重播底座新实例（0 结构块·keys=311）逐步 loss 配对 max|Δ| 实录（判读锚 ≤1e-3·判读权 PI）
D5 产物处置＝保留 WORK 域不弃置（处置候 PI·§一百五十三⑤ 待裁位 0 触 0 擅行）
ES-STRC 四族武装：KEYMIX(白名单3键)/BASEDRIFT(底座sha恒等)/NONFINITE(每10步)/WALL(900s)+DISK(10G+12G)
写面白名单域＝/root/autodl-tmp/runs/strcdeep81_20261217（与 models/·kimi_agent 域·队72 域 0 交叠）
底座文件全程只读（STRC-J4 行使前后文件 sha 恒等硬断言）
"""
import os, sys, json, time, hashlib, subprocess, random, datetime

BASE_DIR = "/root/autodl-tmp/models/Qwen3-0.6B"
WORK = "/root/autodl-tmp/runs/strcdeep81_20261217"  # STRC-DEEP-81 白名单域

SEED = 20261217
STEPS = 120
BATCH = 8
SEQ = 512
LR = 1e-5
EMA_ALPHA = 0.1
WALL_CAP_S = 900.0
DISK_GATE_B = 10_000_000_000
STRUCT_KEY_WHITELIST = ["habit_carrier_state", "habit_carrier_step", "habit_dual_gate"]
LOGL = []

def log(msg):
    stamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
    line = "[%s] %s" % (stamp, msg)
    LOGL.append(line); print(line, flush=True)

def df_avail(path="/root/autodl-tmp"):
    st = os.statvfs(path)
    return st.f_bavail * st.f_frsize

def gpu_snap():
    try:
        o = subprocess.run(["nvidia-smi","--query-gpu=utilization.gpu,memory.used,memory.total,power.draw,temperature.gpu","--format=csv,noheader,nounits"],capture_output=True,text=True,timeout=15).stdout.strip()
        p = subprocess.run(["nvidia-smi","--query-compute-apps=pid,used_memory","--format=csv,noheader"],capture_output=True,text=True,timeout=15).stdout.strip()
    except Exception as e:
        o = "SNAP_ERR %r" % e; p = ""
    return {"t": round(time.time(),3), "gpu": o, "procs": p}

def file_sha256(path):
    h = hashlib.sha256(); n = 0
    with open(path,"rb") as f:
        while True:
            b = f.read(1<<24)
            if not b: break
            h.update(b); n += len(b)
    return h.hexdigest(), n

def kill(reason, code):
    log("KILLED_FROZEN reason=%s" % reason)
    try:
        json.dump({"verdict":"KILLED_FROZEN","reason":reason}, open(os.path.join(WORK,"verdict_deep.json"),"w"))
        with open(os.path.join(WORK,"ignite_c2_log.txt"),"w") as f: f.write("\n".join(LOGL)+"\n")
    except Exception as e:
        print("AUDIT_DUMP_ERR %r" % e, flush=True)
    sys.exit(code)

def build_model(load_tensor_sd, with_struct):
    """底座内存副本构建（底座文件只读）·with_struct=True 挂载 D1 三 buffer·False 纯底座（消融段）"""
    from transformers import AutoConfig, AutoModelForCausalLM
    import torch
    cfg = AutoConfig.from_pretrained(BASE_DIR)
    model = AutoModelForCausalLM.from_config(cfg)
    missing, unexpected = model.load_state_dict(load_tensor_sd, strict=False)
    if unexpected: kill("UNEXPECTED_KEYS %s" % sorted(unexpected)[:5], 12)
    if set(missing) - {"lm_head.weight"}: kill("MISSING_KEYS %s" % sorted(missing)[:5], 13)
    sites = []
    if with_struct:
        # --- STRC-DEEP-C2 BEGIN（深化段 D1·PR_STRC-D1 §二 D1·keys 313→314） ---
        model.register_buffer("habit_carrier_state",
            torch.zeros(4, dtype=torch.float32))   # H′ 四件对位（队72 沿）·state[1..3] 本窗观察衍生面（D3）
        model.register_buffer("habit_carrier_step",
            torch.zeros((), dtype=torch.long))     # logical_time（甲-5 沿·本窗逐步推进 D3）
        model.register_buffer("habit_dual_gate",
            torch.zeros(4, dtype=torch.float32))   # 双象器官 dual_presence 四键门对位·占位零形·0 预填语义（D1·计数面·释义权 PI）
        log("STRC_EDIT_C2 registered buffers=3 new_keys=[habit_carrier_state, habit_carrier_step, habit_dual_gate]")
        # --- STRC-DEEP-C2 END ---
    return model, cfg, sites

def attach_observers(model, cfg, rec):
    """D2 只读观察口（T3-补段 形制）·闭包仅捕 rec 列表（0 持可变模块引用）·detach 读 0 返值 0 图"""
    import torch
    def mk(sid):
        lst = rec[sid]  # list of floats
        cnt = rec[sid + "@n"]  # list[int] single-elem counter
        def hook(m, inp, out):
            t = out[0] if isinstance(out, tuple) else out
            v = float(t.detach().float().abs().mean().item())  # detach 读·0 图
            lst.append(v); cnt[0] += 1
        return hook
    core = model.model if hasattr(model, "model") else model
    sites = []
    sites.append(("embed_tokens", core.embed_tokens))
    for i, layer in enumerate(core.layers):
        sites.append(("layer[%d]" % i, layer))
    sites.append(("final_norm", core.norm))
    for sid, mod in sites:
        rec["site_names"].append(sid)
        rec[sid] = []; rec[sid + "@n"] = [0]
        mod.register_forward_hook(mk(sid))
        log("OBS_SITE registered site=%s" % sid)
    n_sites = len(sites)
    sites.clear()   # 注册期短引用即清（回单承引·预注册 v2 注记 D2：闭包 0 持模块引用·注册表外 0 长期引用）
    log("OBS_SITES_TOTAL n=%d (L=%d embed=1 norm=1) OBS_REFS_CLEARED" % (n_sites, cfg.num_hidden_layers))
    return n_sites

def commit_habit_face(model, rec, layer_last_key):
    """D3 forward 毕提交（训练环层·forward 流内 0 写模）"""
    last_means = rec[layer_last_key]
    v = last_means[-1] if last_means else 0.0
    st = model.habit_carrier_state
    st[0] += 1.0                                   # 重复计数面（逐步）
    st[1] = (1.0 - EMA_ALPHA) * float(st[1].item()) + EMA_ALPHA * v   # 末层观察 EMA(α=0.1)
    st[2] = float(sum(rec[s + "@n"][0] for s in rec["site_names"]))   # 观察口累计调用数
    # state[3] 留白 0 触（误触发率对位·0 预填语义）
    model.habit_carrier_step += 1                  # logical_time 逐步推进（120 写点）
    model.habit_dual_gate[0] = float(rec["embed_tokens@n"][0])
    model.habit_dual_gate[1] = float(sum(rec[s + "@n"][0] for s in rec["site_names"] if s.startswith("layer[")))
    model.habit_dual_gate[2] = float(rec["final_norm@n"][0])
    # dual_gate[3] 留白 0 触
    return st, model.habit_carrier_step, model.habit_dual_gate

def train_face(model, cfg, rec, with_struct, tag):
    """训变面行使（GPU 实用燃卡·ES-STRC-NONFINITE 每10步）"""
    import torch
    rec.setdefault("inputs", [])
    losses = []
    t_train = time.time()
    for step in range(1, STEPS+1):
        ids = torch.randint(0, cfg.vocab_size, (BATCH, SEQ), device="cuda")
        if step % 10 == 0:
            rec["inputs"].append(int(ids.sum().item()))   # 输入流身份校验和（回单承引·预注册 v2 注记 D4：重播配对直证）
        out = model(input_ids=ids, attention_mask=torch.ones_like(ids), labels=ids.clone())
        loss = out.loss
        if step % 10 == 0 and not torch.isfinite(loss).item(): kill("NONFINITE_LOSS %s step=%d" % (tag, step), 14)
        loss.backward()
        if step % 10 == 0:
            bad = [n for n,p in model.named_parameters() if p.grad is not None and not torch.isfinite(p.grad).all().item()]
            if bad: kill("NONFINITE_GRAD %s %s" % (tag, bad[:3]), 15)
        opt = model._deep_opt
        opt.step(); opt.zero_grad(set_to_none=True)
        losses.append(float(loss.item()))
        if with_struct:
            st, stp, dg = commit_habit_face(model, rec, rec["layer_last"])
            if step % 10 == 0:   # 调用链聚合实录（J3 深化·每10步 log·写点实为每步 120）
                log("STRC_C2_CALL step=%d carrier_state=%s carrier_step=%d dual_gate=%s obs_total=%d" % (
                    step, [round(x,6) for x in st.tolist()], int(stp), [int(x) for x in dg.tolist()],
                    sum(rec[s + "@n"][0] for s in rec["site_names"])))
        if step % 20 == 0:
            snap = gpu_snap()
            log("STEP_%s %d/%d loss=%.6f gpu=%s wall=%.1fs" % (tag, step, STEPS, losses[-1], snap["gpu"], time.time()-t_train))
        if time.time() - T_START > WALL_CAP_S: kill("WALL_CAP", 16)
    log("TRAIN_%s_DONE steps=%d loss_first=%.6f loss_last=%.6f wall=%.1fs" % (tag, STEPS, losses[0], losses[-1], time.time()-t_train))
    return losses

T_START = time.time()

def main():
    global T_START
    T_START = time.time()
    os.makedirs(WORK, exist_ok=True)
    log("IGNITE_BEGIN work=%s" % WORK)
    av = df_avail()
    log("DISK_GATE_PRE avail=%d" % av)
    if av < DISK_GATE_B: kill("DISK_GATE_PRE", 10)
    snap0 = gpu_snap(); log("GPU_PRE %s" % json.dumps(snap0))

    from safetensors.torch import load_file, save_file
    from safetensors import safe_open
    import torch
    torch.manual_seed(SEED); random.seed(SEED)

    # 1) base header parse (行使前态·STRC-J1 三轴底册冻结·新冻结非复用)
    header = {}
    with safe_open(os.path.join(BASE_DIR,"model.safetensors"), framework="pt") as f:
        keys = list(f.keys())
        for k in keys:
            sl = f.get_slice(k)
            header[k] = {"shape": list(sl.get_shape()), "dtype": str(sl.get_dtype())}
    log("BASE_HEADER keys=%d" % len(keys))
    json.dump({"frozen_at": datetime.datetime.now().isoformat(), "base_dir": BASE_DIR,
               "keys_count": len(keys), "axes": header},
              open(os.path.join(WORK,"strcdeep_j1_base_axes.json"),"w"), ensure_ascii=False)
    if len(keys) != 311: kill("BASE_KEYS_COUNT %d != 311" % len(keys), 11)

    # 2) base file sha (行使前·STRC-J4 快照)
    sha0, n0 = file_sha256(os.path.join(BASE_DIR,"model.safetensors"))
    log("BASE_SHA_PRE %s bytes=%d" % (sha0[:16], n0))

    # 3) 主行使段：load model (memory copy·底座文件只读 0 写 0 触)
    t0 = time.time()
    sd = load_file(os.path.join(BASE_DIR,"model.safetensors"), device="cpu")
    log("LOAD_SD wall=%.1fs" % (time.time()-t0))
    model, cfg, _ = build_model(sd, with_struct=True)
    rec = {"site_names": []}
    attach_observers(model, cfg, rec)
    rec["layer_last"] = "layer[%d]" % (cfg.num_hidden_layers - 1)
    model = model.to("cuda").to(torch.bfloat16)
    model.train()
    model._deep_opt = torch.optim.SGD(model.parameters(), lr=LR)   # buffers 0 进 parameters（0 新参数·键面新增＝buffer 面）
    snap1 = gpu_snap(); log("GPU_LOADED %s peak_cuda_mem=%d" % (json.dumps(snap1), torch.cuda.max_memory_allocated()))

    # 4) 主行使训变面（GPU 实用燃卡）
    losses_on = train_face(model, cfg, rec, with_struct=True, tag="MAIN")
    snap2 = gpu_snap(); log("GPU_POST_TRAIN %s peak_cuda_mem=%d" % (json.dumps(snap2), torch.cuda.max_memory_allocated()))

    # 5) product save (白名单域·先 DISK gate·D5 保留不弃置)
    av2 = df_avail()
    log("DISK_GATE_SAVE_PRE avail=%d" % av2)
    if av2 < DISK_GATE_B + 2_000_000_000: kill("DISK_GATE_SAVE", 17)
    sd_out = {k: v.detach().to("cpu").clone() for k,v in model.state_dict().items()}
    out_keys = set(sd_out.keys()); base_keys = set(keys)
    # ES-STRC-KEYMIX 结构面重钉（白名单 3 键·D1 沿队72 语义改形）：
    keymix_new = sorted(out_keys - base_keys); keymix_gone = sorted(base_keys - out_keys)
    wl_out = [k for k in keymix_new if not any(k == w or k.startswith(w + ".") for w in STRUCT_KEY_WHITELIST)]
    log("KEYMIX_POST_TRAIN new=%d gone=%d in_whitelist=%d outside=%d" % (len(keymix_new), len(keymix_gone), len(keymix_new) - len(wl_out), len(wl_out)))
    if keymix_gone or wl_out: kill("KEYMIX gone=%s outside=%s" % (keymix_gone[:3], wl_out[:3]), 18)
    prod = os.path.join(WORK, "strcdeep_product_step%d.safetensors" % STEPS)
    save_file(sd_out, prod, metadata={"format":"pt"})
    sha1p, n1p = file_sha256(prod)
    log("PRODUCT_SAVED %s sha16=%s bytes=%d kept=WORK_DOMAIN disposition候PI" % (prod, sha1p[:16], n1p))

    # 6) product header parse (STRC-J2 数值级 diff 锚)
    ph = {}
    with safe_open(prod, framework="pt") as f:
        pk = list(f.keys())
        for k in pk:
            sl = f.get_slice(k)
            ph[k] = {"shape": list(sl.get_shape()), "dtype": str(sl.get_dtype())}
    axes_new = {k: v for k,v in ph.items() if k not in header or header[k] != v}
    log("PRODUCT_HEADER keys=%d axes_diff_vs_base=%d" % (len(pk), len(axes_new)))
    struct_edit = {"keys_added_vs_base": sorted(set(pk)-set(keys)),
                   "keys_removed_vs_base": sorted(set(keys)-set(pk)),
                   "axes_changed_vs_base": axes_new,
                   "structural_edit_executed": True,
                   "structural_edit_shape_note": "shape C2 deepening: 3 structured-state buffers (habit_carrier_* x2 + habit_dual_gate) - per-step writes + multi-site read-only observation ports - 0 new params, 0 trunk layout change"}
    json.dump({"product": prod, "sha256_16": sha1p[:16], "bytes": n1p, "keys_count": len(pk),
               "strc_j2_diff": struct_edit},
              open(os.path.join(WORK,"strcdeep_j2_product_diff.json"),"w"), ensure_ascii=False)
    log("STRUCT_EDIT_BIT added=%d removed=%d axes=%d executed=True (deepening face)" % (
        len(struct_edit["keys_added_vs_base"]), len(struct_edit["keys_removed_vs_base"]), len(struct_edit["axes_changed_vs_base"])))

    # 7) 释放主实例（消融段前置）
    del model, sd, sd_out
    torch.cuda.empty_cache()
    log("MAIN_INSTANCE_FREED cuda_cache_cleared")

    # 8) D4 消融段：同种子重播底座新实例（0 结构块 0 hooks·keys=311）
    torch.manual_seed(SEED); random.seed(SEED)
    t_ab = time.time()
    sd_ab = load_file(os.path.join(BASE_DIR,"model.safetensors"), device="cpu")
    model_ab, cfg_ab, _ = build_model(sd_ab, with_struct=False)
    model_ab = model_ab.to("cuda").to(torch.bfloat16)
    model_ab.train()
    model_ab._deep_opt = torch.optim.SGD(model_ab.parameters(), lr=LR)
    log("ABLATION_BEGIN fresh_base_instance keys=311 no_struct no_hooks reseed=%d load_wall=%.1fs" % (SEED, time.time()-t_ab))
    rec_ab = {"site_names": [], "inputs": []}
    losses_off = train_face(model_ab, cfg_ab, rec_ab, with_struct=False, tag="ABL")
    snap_ab = gpu_snap(); log("GPU_POST_ABL %s peak_cuda_mem=%d" % (json.dumps(snap_ab), torch.cuda.max_memory_allocated()))

    # 9) D4 配对判读面（预注册 v2 锚：主判据＝逐位同 max|Δ|=0·非零＝fail-loud 出口 rc=21 0 席侧定谳·1e-3＝宽报警线如实录）
    n = min(len(losses_on), len(losses_off))
    deltas = [abs(losses_on[i] - losses_off[i]) for i in range(n)]
    max_d = max(deltas) if deltas else float("nan")
    mean_d = sum(deltas)/len(deltas) if deltas else float("nan")
    bitwise = all(losses_on[i] == losses_off[i] for i in range(n))
    inputs_match = (rec["inputs"] == rec_ab["inputs"]) and len(rec["inputs"]) == len(rec_ab["inputs"])
    warn_1e3 = (max_d > 1e-3)
    log("ABLATION_PAIR n=%d max_abs_delta=%.8f mean_abs_delta=%.8f bitwise_equal=%s inputs_match=%s warn_gt_1e-3=%s" % (
        n, max_d, mean_d, bitwise, inputs_match, warn_1e3))
    ablation = {"steps_paired": n, "max_abs_delta": max_d, "mean_abs_delta": mean_d,
                "bitwise_equal": bool(bitwise), "inputs_match": bool(inputs_match),
                "anchor_v2_basis": "预注册 v2（ask 回单承引·行使前修正·判据增补权 PI 候一行）：主判据＝逐位同 max|Δ|=0·非零＝fail-loud rc=21（0 席侧定谳·判读权 PI/验收位）·1e-3＝宽报警线",
                "warn_gt_1e-3": bool(warn_1e3),
                "inputs_on": rec["inputs"], "inputs_off": rec_ab["inputs"],
                "loss_on_first10": losses_on[:10], "loss_off_first10": losses_off[:10],
                "loss_on_last10": losses_on[-10:], "loss_off_last10": losses_off[-10:]}
    json.dump(ablation, open(os.path.join(WORK,"strcdeep_j4_ablation.json"),"w"), ensure_ascii=False, indent=1)
    ABL_FAIL = (not bitwise) or (not inputs_match)
    if ABL_FAIL:
        log("ABLATION_NONZERO_OR_INPUT_MISMATCH leak_candidate fail-loud 如实录 0 席侧定谳（判读权 PI/验收位）")

    # 10) base drift check (STRC-J4·行使后底座文件 sha 恒等硬断言)
    sha0b, n0b = file_sha256(os.path.join(BASE_DIR,"model.safetensors"))
    log("BASE_SHA_POST %s verdict=%s" % (sha0b[:16], "IDENTICAL" if sha0b == sha0 else "DRIFT"))
    if sha0b != sha0: kill("BASEDRIFT", 19)

    # 11) J3 调用链 JSON（深化面：per-site 计数＋写点 120＋白名单 3 键）
    site_stats = {}
    for sid in rec["site_names"]:
        arr = rec[sid]; c = rec[sid + "@n"][0]
        site_stats[sid] = {"calls": c, "n_records": len(arr),
                           "abs_mean_last": arr[-1] if arr else None,
                           "abs_mean_mean": round(sum(arr)/len(arr), 8) if arr else None}
    callchain = {"shape": "C2_deep_multi_site_readonly_observers",
                 "key_whitelist": STRUCT_KEY_WHITELIST,
                 "carrier_step_writes": STEPS, "sites_registered": len(rec["site_names"]),
                 "site_stats": site_stats,
                 "dual_gate_semantics_note": "占位零形计数面·0 预填语义·释义权 PI（双象器官 dual_presence 四键门对位·队44 vendor 锚 99f2db439b346a77 沿）",
                 "observer_discipline": "T3-补段 只读观察口：0 返值 0 持可变模块引用 0 保留计算图 0 RNG 消耗·提交位＝训练环（forward 流内 0 写模）",
                 "minimal_face_note": "3 new keys, 0 new params, 0 trunk layout change",
                 "canon_note": "PR_STRC §二 丙 T1 riverbed/deposit separation preset＋§三 A.27 对表沿"}
    json.dump(callchain, open(os.path.join(WORK,"strcdeep_j3_callchain.json"),"w"), ensure_ascii=False, indent=1)

    snap3 = gpu_snap()
    verdict = {
        "verdict": "IGNITE_DONE",
        "shape": "C2_deepening_round2",
        "frozen_values": {"seed": SEED, "steps": STEPS, "batch": BATCH, "seq": SEQ, "lr": LR,
                          "ema_alpha": EMA_ALPHA, "wall_cap_s": WALL_CAP_S, "disk_gate_b": DISK_GATE_B,
                          "work_domain": WORK, "optimizer": "SGD", "precision": "BF16",
                          "key_whitelist": STRUCT_KEY_WHITELIST},
        "base": {"dir": BASE_DIR, "keys_count": len(keys), "sha256_16": sha0[:16], "bytes": n0,
                 "sha_post_identical": bool(sha0b == sha0)},
        "product": {"sha256_16": sha1p[:16], "bytes": n1p, "keys_count": len(pk),
                    "discarded": False, "disposition": "kept in WORK domain·处置候 PI（D5·§一百五十三⑤ 待裁位 0 触 0 擅行）"},
        "struct_edit_bit": {"keys_added": len(struct_edit["keys_added_vs_base"]),
                            "keys_removed": len(struct_edit["keys_removed_vs_base"]),
                            "axes_changed": len(struct_edit["axes_changed_vs_base"]),
                            "structural_edit_executed": True,
                            "structural_edit_shape_note": "see strcdeep_j2_product_diff.json"},
        "callchain": {"sites_registered": len(rec["site_names"]),
                      "carrier_step_writes": STEPS,
                      "site_calls_sum": sum(rec[s + "@n"][0] for s in rec["site_names"])},
        "ablation": {k: ablation[k] for k in ("steps_paired","max_abs_delta","mean_abs_delta","bitwise_equal","inputs_match")},
        "ablation_fail_flag": bool(ABL_FAIL),
        "loss_first_main": losses_on[0], "loss_last_main": losses_on[-1],
        "loss_first_abl": losses_off[0], "loss_last_abl": losses_off[-1],
        "gpu_pre": snap0, "gpu_loaded": snap1, "gpu_post_train": snap2,
        "gpu_post_abl": snap_ab, "gpu_post": snap3,
        "peak_cuda_mem_B": int(torch.cuda.max_memory_allocated()),
        "wall_total_s": round(time.time()-T_START, 2),
        "df_avail_pre": int(av), "df_avail_save_pre": int(av2),
    }
    df_post = df_avail()
    verdict["df_avail_post"] = int(df_post)
    json.dump(verdict, open(os.path.join(WORK,"verdict_deep.json"),"w"), ensure_ascii=False, indent=1)
    with open(os.path.join(WORK,"ignite_c2_log.txt"),"w") as f: f.write("\n".join(LOGL)+"\n")
    log("IGNITE_DONE wall=%.1fs df_avail_post=%d" % (verdict["wall_total_s"], df_post))
    if ABL_FAIL:
        log("EXIT21 ablation_fail_flag=True fail-loud 收口（证据全量已落盘·0 席侧定谳·判读权 PI/验收位）")
        sys.exit(21)

if __name__ == "__main__":
    main()
