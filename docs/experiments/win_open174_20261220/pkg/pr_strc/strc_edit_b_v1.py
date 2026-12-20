#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""strc_ignite_v1.py — 队55 结构级魔改实机点火行使窗·训变/验证面行使器（值面随窗冻结·0 按结果调线）
队62 结构级预魔改窗·候选形乙 结构编辑行使器候选稿（主干内插层形·PR_STRC §二 乙·预置态 0 本窗应用）
乙形＝主干内插 habit-conditioned 结构组件→键面新增 habit_inject.*＋forward 布局变化（forward hook 注入 layers[-1] 输出）
**canon 张力如实注（0 代释·释义权 PI）**：DESIGN L58「不插入主干层」＋T3-补段 系外置形判据·乙形行使前置门＝PI 释义一行（L58/T3 语义重钉）
patch 编制＝候选预置 0 行使·行使面候卡实锚＋择断＋释义三门前置（0 抢跑〔B8/A.21〕）
ES-STRC 四族武装：KEYMIX/BASEDRIFT/NONFINITE/WALL+DISK（载体现测钉定·PR_STRC §六 0 预填槽本窗钉定）
写面白名单域＝/root/autodl-tmp/runs/strcedit62_b_20261217/（与 models/·kimi_agent 域 0 交叠·预魔改预置稿域形沿）
底座文件全程只读（STRC-J4 行使前后文件 sha 恒等硬断言）·产物指纹先录后弃置（PR_STRC §七 回滚面②）
"""
import os, sys, json, time, hashlib, subprocess, random, datetime

BASE_DIR = "/root/autodl-tmp/models/Qwen3-0.6B"
WORK = "/root/autodl-tmp/runs/strcedit62_b_20261217"  # STRC-EDIT-B 白名单域（PR_STRC §七① 沿·与 models/ 域 0 交叠）

SEED = 20261216
STEPS = 120
BATCH = 8
SEQ = 512
LR = 1e-5
WALL_CAP_S = 600.0
DISK_GATE_B = 10_000_000_000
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
        json.dump({"verdict":"KILLED_FROZEN","reason":reason}, open(os.path.join(WORK,"verdict.json"),"w"))
        with open(os.path.join(WORK,"ignite_log.txt"),"w") as f: f.write("\n".join(LOGL)+"\n")
    except Exception as e:
        print("AUDIT_DUMP_ERR %r" % e, flush=True)
    sys.exit(code)

def main():
    t_start = time.time()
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

    # 1) base header parse (行使前态·STRC-J1 三轴底册冻结)
    header = {}
    with safe_open(os.path.join(BASE_DIR,"model.safetensors"), framework="pt") as f:
        keys = list(f.keys())
        for k in keys:
            sl = f.get_slice(k)
            header[k] = {"shape": list(sl.get_shape()), "dtype": str(sl.get_dtype())}
    log("BASE_HEADER keys=%d" % len(keys))
    json.dump({"frozen_at": datetime.datetime.now().isoformat(), "base_dir": BASE_DIR,
               "keys_count": len(keys), "axes": header},
              open(os.path.join(WORK,"strc_j1_base_axes.json"),"w"), ensure_ascii=False)
    if len(keys) != 311: kill("BASE_KEYS_COUNT %d != 311" % len(keys), 11)

    # 2) base file sha (行使前·STRC-J4 快照)
    sha0, n0 = file_sha256(os.path.join(BASE_DIR,"model.safetensors"))
    log("BASE_SHA_PRE %s bytes=%d" % (sha0[:16], n0))

    # 3) load model (memory copy·底座文件只读 0 写 0 触)
    t0 = time.time()
    sd = load_file(os.path.join(BASE_DIR,"model.safetensors"), device="cpu")
    from transformers import AutoConfig, AutoModelForCausalLM
    cfg = AutoConfig.from_pretrained(BASE_DIR)
    model = AutoModelForCausalLM.from_config(cfg)
    missing, unexpected = model.load_state_dict(sd, strict=False)
    log("LOAD missing=%d unexpected=%d missing_set=%s wall=%.1fs" % (len(missing), len(unexpected), sorted(missing)[:5], time.time()-t0))
    if unexpected: kill("UNEXPECTED_KEYS %s" % sorted(unexpected)[:5], 12)
    if set(missing) - {"lm_head.weight"}: kill("MISSING_KEYS %s" % sorted(missing)[:5], 13)
    # --- STRC-EDIT-B BEGIN（候选形乙·主干内插层形·PR_STRC §二 乙·canon 张力如实注见窗头） ---
    import torch.nn as nn
    class HabitInjectLayerB(nn.Module):
        """habit-conditioned 主干内插组件（乙形·布局变化面）
        张力位如实注：DESIGN L58 外置判据 vs 结构承载形·释义权 PI·行使前置门＝PI 释义一行
        """
        def __init__(self, d_model):
            super().__init__()
            self.habit_inject_gate = nn.Linear(d_model, d_model, bias=False)
            self.habit_inject_norm = nn.LayerNorm(d_model)
            self.habit_inject_state = nn.Parameter(torch.zeros(d_model))
            self._call_count = 0
        def forward(self, module_in, module_out):
            """forward hook 形·layers[-1] 输出注入（hidden_states tuple 或 tensor 双形兼容）"""
            self._call_count += 1
            h = module_out[0] if isinstance(module_out, tuple) else module_out
            g = torch.sigmoid(self.habit_inject_gate(self.habit_inject_norm(h)))
            h2 = h + g * self.habit_inject_state
            return (h2,) + tuple(module_out[1:]) if isinstance(module_out, tuple) else h2

    inj = HabitInjectLayerB(d_model=cfg.hidden_size).to("cuda").to(torch.bfloat16)
    model.model.habit_inject = inj      # 键面新增 habit_inject.*（单独列键·DESIGN T4 沿）
    _hook_handle = model.model.layers[-1].register_forward_hook(inj)   # 主干 forward 链注入（布局变化面）
    log("STRC_EDIT_B registered hook_on=layers[-1] new_key_prefix=habit_inject. canon_tension=NOTE_PI_GATE")
    # --- STRC-EDIT-B END ---
    model = model.to("cuda").to(torch.bfloat16)
    model.train()
    base_params = [p for n, p in model.named_parameters() if not n.startswith("habit_inject.")]
    struct_params = [p for n, p in model.named_parameters() if n.startswith("habit_inject.")]
    opt = torch.optim.SGD(base_params, lr=LR)   # 结构段参数 0 进 optimizer（预置保守形·语义重钉如实注候 PI）
    snap1 = gpu_snap(); log("GPU_LOADED %s peak_cuda_mem=%d" % (json.dumps(snap1), torch.cuda.max_memory_allocated()))

    # 4) train-face exercise (GPU 实用燃卡·ES-STRC-NONFINITE 每10步)
    losses = []
    t_train = time.time()
    for step in range(1, STEPS+1):
        ids = torch.randint(0, cfg.vocab_size, (BATCH, SEQ), device="cuda")
        out = model(input_ids=ids, attention_mask=torch.ones_like(ids), labels=ids.clone())
        loss = out.loss
        if step % 10 == 0 and not torch.isfinite(loss).item(): kill("NONFINITE_LOSS", 14)
        loss.backward()
        if step % 10 == 0:
            bad = [n for n,p in model.named_parameters() if p.grad is not None and not torch.isfinite(p.grad).all().item()]
            if bad: kill("NONFINITE_GRAD %s" % bad[:3], 15)
        opt.step(); opt.zero_grad(set_to_none=True)
        losses.append(float(loss.item()))
        if step % 20 == 0:   # STRC-EDIT-B 调用链实录（J3·hook 计数即主干链实际调用直证）
            log("STRC_B_CALL step=%d hook_calls=%d" % (step, inj._call_count))
        if step % 20 == 0:
            snap = gpu_snap()
            log("STEP %d/%d loss=%.6f gpu=%s wall=%.1fs" % (step, STEPS, losses[-1], snap["gpu"], time.time()-t_train))
        if time.time() - t_start > WALL_CAP_S: kill("WALL_CAP", 16)
    log("TRAIN_DONE steps=%d loss_first=%.6f loss_last=%.6f wall=%.1fs" % (STEPS, losses[0], losses[-1], time.time()-t_train))
    snap2 = gpu_snap(); log("GPU_POST_TRAIN %s peak_cuda_mem=%d" % (json.dumps(snap2), torch.cuda.max_memory_allocated()))

    # 5) product save (白名单域·先 DISK gate)
    av2 = df_avail()
    log("DISK_GATE_SAVE_PRE avail=%d" % av2)
    if av2 < DISK_GATE_B + 2_000_000_000: kill("DISK_GATE_SAVE", 17)
    sd_out = {k: v.detach().to("cpu").clone() for k,v in model.state_dict().items()}
    out_keys = set(sd_out.keys()); base_keys = set(keys)
    # ES-STRC-KEYMIX 结构面重钉（PR_STRC §六·预魔改预置稿语义改形如实注）：
    #   新增结构键必须 ⊆ 白名单族 STRUCT_KEY_WHITELIST ∧ 新增键 ∩ 底座311键段 = ∅（0 混入·DESIGN T4 第一段1 硬线）
    #   ∧ 底座键段 0 缺（gone=0）·白名单外新增键即 kill
    keymix_new = sorted(out_keys - base_keys); keymix_gone = sorted(base_keys - out_keys)
    STRUCT_KEY_WHITELIST = ["habit_inject."]
    wl_out = [k for k in keymix_new if not any(k == w or k.startswith(w + ".") for w in STRUCT_KEY_WHITELIST)]
    log("KEYMIX_POST_TRAIN new=%d gone=%d in_whitelist=%d outside=%d" % (len(keymix_new), len(keymix_gone), len(keymix_new) - len(wl_out), len(wl_out)))
    if keymix_gone or wl_out: kill("KEYMIX gone=%s outside=%s" % (keymix_gone[:3], wl_out[:3]), 18)
    prod = os.path.join(WORK, "strcign_product_step%d.safetensors" % STEPS)
    save_file(sd_out, prod, metadata={"format":"pt"})
    sha1p, n1p = file_sha256(prod)
    log("PRODUCT_SAVED %s sha16=%s bytes=%d" % (prod, sha1p[:16], n1p))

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
                   "structural_edit_shape_note": "shape B: trunk-injected layer (habit_inject.*) - forward hook call-chain logged - layout change noted"}
    json.dump({"product": prod, "sha256_16": sha1p[:16], "bytes": n1p, "keys_count": len(pk),
               "strc_j2_diff": struct_edit},
              open(os.path.join(WORK,"strc_j2_product_diff.json"),"w"), ensure_ascii=False)
    log("STRUCT_EDIT_BIT added=%d removed=%d axes=%d executed=True (shape preset face)" % (
        len(struct_edit["keys_added_vs_base"]), len(struct_edit["keys_removed_vs_base"]), len(struct_edit["axes_changed_vs_base"])))

    # 7) base drift check (STRC-J4·行使后底座文件 sha 恒等硬断言)
    sha0b, n0b = file_sha256(os.path.join(BASE_DIR,"model.safetensors"))
    log("BASE_SHA_POST %s verdict=%s" % (sha0b[:16], "IDENTICAL" if sha0b == sha0 else "DRIFT"))
    if sha0b != sha0: kill("BASEDRIFT", 19)

    # 8) discard product (PR_STRC §七 回滚面②·指纹先录后弃·磁盘守恒)
    os.remove(prod)
    av3 = df_avail()
    log("PRODUCT_DISCARDED rollback_face2 sha16=%s bytes=%d df_avail_post=%d" % (sha1p[:16], n1p, av3))

    snap3 = gpu_snap()
    verdict = {
        "verdict": "IGNITE_DONE",
        "frozen_values": {"seed": SEED, "steps": STEPS, "batch": BATCH, "seq": SEQ, "lr": LR,
                          "wall_cap_s": WALL_CAP_S, "disk_gate_b": DISK_GATE_B, "work_domain": WORK,
                          "optimizer": "SGD", "precision": "BF16"},
        "base": {"dir": BASE_DIR, "keys_count": len(keys), "sha256_16": sha0[:16], "bytes": n0,
                 "sha_post_identical": bool(sha0b == sha0)},
        "product": {"sha256_16": sha1p[:16], "bytes": n1p, "keys_count": len(pk),
                    "discarded": True, "discard_basis": "PR_STRC §七 回滚面②·指纹先录后弃"},
        "struct_edit_bit": {"keys_added": len(struct_edit["keys_added_vs_base"]),
                            "keys_removed": len(struct_edit["keys_removed_vs_base"]),
                            "axes_changed": len(struct_edit["axes_changed_vs_base"]),
                            "structural_edit_executed": True,
                            "structural_edit_shape_note": "see strc_j2_product_diff.json"},
        "loss_first": losses[0], "loss_last": losses[-1],
        "gpu_pre": snap0, "gpu_loaded": snap1, "gpu_post_train": snap2, "gpu_post": snap3,
        "peak_cuda_mem_B": int(torch.cuda.max_memory_allocated()),
        "wall_total_s": round(time.time()-t_start, 2),
        "df_avail_pre": int(av), "df_avail_post": int(av3),
    }
    json.dump({"shape": "B_trunk_injected_layer", "key_whitelist": ["habit_inject."],
               "hook_calls": inj._call_count, "hook_target": "model.model.layers[-1]",
               "canon_tension": "DESIGN L58 trunk-insert tension noted - PI interpretation gate preset (0 exercise)",
               "layout_note": "forward-path injection = layout change face (honestly logged)"},
              open(os.path.join(WORK,"strc_j3_callchain.json"),"w"), ensure_ascii=False, indent=1)
    json.dump(verdict, open(os.path.join(WORK,"verdict.json"),"w"), ensure_ascii=False, indent=1)
    json.dump(verdict, open(os.path.join(WORK,"verdict.json"),"w"), ensure_ascii=False, indent=1)
    with open(os.path.join(WORK,"ignite_log.txt"),"w") as f: f.write("\n".join(LOGL)+"\n")
    log("IGNITE_DONE wall=%.1fs" % verdict["wall_total_s"])

if __name__ == "__main__":
    main()
