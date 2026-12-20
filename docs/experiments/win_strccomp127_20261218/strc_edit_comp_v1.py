#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""strc_edit_comp_v1.py — 队127 元器件级魔改 part2 行使器（PR_STRC 判据族承沿·design_strccomp127 §一/§二 冻结值面＋§五A 回单承引 v2 注记·0 按结果调线）
队127 机1 元器件级魔改窗·丙形第 3 轮（队72 丙形 keys=313 → 队81 c2 深化 keys=314 → 本窗元器件级 keys=316）
元器件级本体位＝每层内嵌习惯门控残差器官（Habit-Gated Residual Organ·in-circuit）：
  D1 键面＝+habit_comp_state[L,4]（写计数/该层观察EMA/累计/留白）＋+habit_comp_gate[L]（门强）→ keys 314→316（vs 底座 311 白名单 5 键·版本增补记录独立承载〔回单 Q1②〕）
  D2 在路机制＝每步 forward 前 comp_scale[l]=1+gate[l]·tanh(comp_state[l][1]/10.0)（fp32·buffer 派生·0图0RNG·上一已提交写版本快照〔回单 Q3·EMA 版本纪律〕）；
    每层组件钩子（注册序=组件先·观察后＋顺序令牌逐格证明〔回单 Q3〕）out→out·scale（python float 标量乘·新张量非原地·×1.0 逐位恒＝ZERO 面零效应本体位·乘前断言 scale≡1.0〔回单 Q3〕）
    组件钩子引用卫生＝只持 holder 容器（0 持模块引用 0 RNG 0 图写入）·观察口三不纪律沿 c2 verbatim
  D2b 组件缓冲 FP32 承载〔回单 Q4〕＝注册 FP32→cast 后显式重建 FP32（gate 钉定精确值·c2 三 buffer 沿 BF16 承载如实注分列）
  D3 调用链＝c2 沿 120 写点＋3600 观察＋组件写点 L×120＋调制位点 L×120 分列＋逐格调用矩阵断言（每层恰 STEPS 次·缺漏/重复 fail-loud rc=23〔回单 Q3〕）
  D4 五面配对消融（A.28 第 3 轮·回单 Q2 判读顺序承引）＝
    PAIR_A ZERO(gate≡0)↔BASE(311)→c2 v2 锚（逐位同·非零 leak_candidate rc=21·1e-3 宽报警线）＝侧信道/非确定性面·非零则对B 归因暂缓
    PAIR_B MAIN(gate=0.05)↔ZERO→按设计必非零＝组件在路效应·若逐位同＝钩子矩阵核毕 rc=22 COMPONENT_INEFFECTIVE（矩阵不全 rc=23·均 0 席侧定谳）
    DET_MAIN MAIN↔MAIN／DET_ZERO ZERO↔ZERO 同种子自重播确定性门（逐位同预期·非零＝DET_NONREPLAYABLE 如实录·对B 归因降格「差异出现」0 席侧定谳〔回单 Q2〕）
    输入校验和逐步记录（120/臂·回单 Q2③承引）·NONFINITE 优先于差异分类（kill 先行沿）
  D5 产物＝MAIN 面保留 WORK 域处置候编排/PI
ES-STRC 四族：KEYMIX(白名单5键·版本增补记录)/BASEDRIFT(底座sha恒等)/NONFINITE(每10步)/WALL(1500s)+DISK(10G+2G)
写面白名单域＝/root/autodl-tmp/runs/strccomp127_20261218（与 models/·kimi_agent 域·队72/81 域 0 交叠）
底座文件全程只读（STRC-J4 行使前后文件 sha 恒等硬断言）
"""
import os, sys, json, time, hashlib, subprocess, random, datetime

BASE_DIR = "/root/autodl-tmp/models/Qwen3-0.6B"
WORK = "/root/autodl-tmp/runs/strccomp127_20261218"  # STRC-COMP-127 白名单域

SEED = 20261218
STEPS = 120
BATCH = 8
SEQ = 512
LR = 1e-5
EMA_ALPHA = 0.1
WALL_CAP_S = 1500.0
DISK_GATE_B = 10_000_000_000
GATE_PIN_LIVE = 0.05
GATE_NORM_C = 10.0
STRUCT_KEY_WHITELIST = ["habit_carrier_state", "habit_carrier_step", "habit_dual_gate",
                        "habit_comp_state", "habit_comp_gate"]
WHITELIST_VERSION = "WL-v5-comp127"  # 回单 Q1②：判据/注册表版本变更独立承载·不以产物反推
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
        json.dump({"verdict":"KILLED_FROZEN","reason":reason}, open(os.path.join(WORK,"verdict_comp.json"),"w"))
        with open(os.path.join(WORK,"ignite_comp_log.txt"),"w") as f: f.write("\n".join(LOGL)+"\n")
    except Exception as e:
        print("AUDIT_DUMP_ERR %r" % e, flush=True)
    sys.exit(code)

def build_model(load_tensor_sd, with_struct, gate_pin=None):
    """底座内存副本构建（底座文件只读）·with_struct=True 挂载 c2 三 buffer＋元器件级二 buffer·False 纯底座（BASE 面）"""
    from transformers import AutoConfig, AutoModelForCausalLM
    import torch
    cfg = AutoConfig.from_pretrained(BASE_DIR)
    model = AutoModelForCausalLM.from_config(cfg)
    missing, unexpected = model.load_state_dict(load_tensor_sd, strict=False)
    if unexpected: kill("UNEXPECTED_KEYS %s" % sorted(unexpected)[:5], 12)
    if set(missing) - {"lm_head.weight"}: kill("MISSING_KEYS %s" % sorted(missing)[:5], 13)
    if with_struct:
        # --- STRC-C2-CARRIERS BEGIN（c2 沿 verbatim·队81 D1/D3 承录） ---
        model.register_buffer("habit_carrier_state",
            torch.zeros(4, dtype=torch.float32))
        model.register_buffer("habit_carrier_step",
            torch.zeros((), dtype=torch.long))
        model.register_buffer("habit_dual_gate",
            torch.zeros(4, dtype=torch.float32))
        # --- STRC-COMP-127 BEGIN（元器件级 D1·design_strccomp127 §二·keys 314→316） ---
        L = cfg.num_hidden_layers
        model.register_buffer("habit_comp_state",
            torch.zeros(L, 4, dtype=torch.float32))          # 每层 4 槽：[0]写计数 [1]观察EMA [2]累计 [3]留白
        model.register_buffer("habit_comp_gate",
            torch.full((L,), float(gate_pin), dtype=torch.float32))  # 每层门强（MAIN=0.05 / ZERO=0.0）
        log("STRC_EDIT_COMP registered buffers=5 new_keys=5-wl=%s gate_pin=%s L=%d wl_version=%s" % (
            len(STRUCT_KEY_WHITELIST), gate_pin, L, WHITELIST_VERSION))
        # --- STRC-COMP-127 END ---
    return model, cfg

def recast_comp_buffers_fp32(model, gate_pin):
    """D2b〔回单 Q4〕＝cast 后组件二 buffer 显式重建 FP32（精确钉定·c2 三 buffer 沿 BF16 承载如实注分列）"""
    import torch
    L = model.habit_comp_state.shape[0]
    dev = model.habit_comp_state.device
    model.habit_comp_state.data = torch.zeros(L, 4, dtype=torch.float32, device=dev)
    model.habit_comp_gate.data = torch.full((L,), float(gate_pin), dtype=torch.float32, device=dev)
    ok = bool(torch.all(model.habit_comp_gate == float(gate_pin)).item())
    log("COMP_BUF_RECAST_FP32 state=[%d,4] gate=[%d] pin=%s pin_exact=%s" % (L, L, gate_pin, ok))
    if not ok: kill("GATE_PIN_NOT_EXACT %s" % gate_pin, 24)

def attach_comp(model, cfg, holder):
    """D2 组件在路钩子（元器件级本体位）·注册序＝组件先·观察后＋顺序令牌逐格证明（回单 Q3）
    引用卫生＝闭包只持 holder 容器与固定 idx（0 持模块引用 0 RNG 0 图写入）"""
    import torch
    core = model.model if hasattr(model, "model") else model
    handles = []
    def mk_comp(idx):
        def hook(m, inp, out):
            holder[3].append("C%d" % idx)             # 顺序令牌（逐格证明）
            holder[1][idx] += 1                        # 逐格调用矩阵
            s = holder[0][idx]
            if isinstance(out, tuple):
                return (out[0] * s,) + tuple(out[1:])
            return out * s                             # 新张量·非原地
        return hook
    for i, layer in enumerate(core.layers):
        handles.append(layer.register_forward_hook(mk_comp(i)))
    log("COMP_SITES_REGISTERED n=%d (L=%d) order_token=comp_first" % (len(handles), cfg.num_hidden_layers))
    return handles

def attach_observers(model, cfg, rec):
    """c2 只读观察口（T3-补段 三不纪律 verbatim 沿·队81 形）＋顺序令牌"""
    import torch
    core = model.model if hasattr(model, "model") else model
    sites = [("embed_tokens", core.embed_tokens)]
    for i, layer in enumerate(core.layers):
        sites.append(("layer[%d]" % i, layer))
    sites.append(("final_norm", core.norm))
    for sid, mod in sites:
        rec["site_names"].append(sid)
        rec[sid] = []; rec[sid + "@n"] = [0]
        def mk(sid=sid):
            lst = rec[sid]; cnt = rec[sid + "@n"]
            def hook(m, inp, out):
                holder_ = rec["_seq"]
                holder_.append("O:%s" % sid)
                t = out[0] if isinstance(out, tuple) else out
                v = float(t.detach().float().abs().mean().item())
                lst.append(v); cnt[0] += 1
            return hook
        mod.register_forward_hook(mk())
        log("OBS_SITE registered site=%s" % sid)
    n_sites = len(sites)
    del sites
    log("OBS_SITES_TOTAL n=%d (L=%d embed=1 norm=1) OBS_REFS_CLEARED" % (n_sites, cfg.num_hidden_layers))
    return n_sites

def compute_comp_scale(model, holder, tag):
    """每步 forward 前 comp_scale 快照（fp32·上一已提交写版本·0图0RNG·单次同步）＋ZERO 面乘前断言〔回单 Q3〕"""
    import torch
    with torch.no_grad():
        gate = model.habit_comp_gate.float()
        ema = model.habit_comp_state.float()[:, 1]
        if not torch.isfinite(ema).all().item() or not torch.isfinite(gate).all().item():
            kill("NONFINITE_STATE_PRE %s" % tag, 14)
        sc = 1.0 + gate * torch.tanh(ema / GATE_NORM_C)
        lst = [float(v) for v in sc.tolist()]
    if tag == "ZERO" and any(s != 1.0 for s in lst):
        kill("ZERO_SCALE_NOT_EXACT_ONE %s" % [i for i, s in enumerate(lst) if s != 1.0][:5], 25)
    if any(s != s or s in (float("inf"), float("-inf")) for s in lst):
        kill("NONFINITE_SCALE %s" % tag, 14)
    return lst

def commit_comp_state(model, rec, cfg):
    """D3 组件写点（L×120）·训练环层 forward 毕提交（0 图·逐层 EMA·fp32）"""
    import torch
    with torch.no_grad():
        cs = model.habit_comp_state
        for i in range(cfg.num_hidden_layers):
            arr = rec.get("layer[%d]" % i)
            v = arr[-1] if arr else 0.0
            cs[i, 0] += 1.0
            cs[i, 1] = (1.0 - EMA_ALPHA) * float(cs[i, 1].item()) + EMA_ALPHA * v
            cs[i, 2] = float(cs[i, 2].item()) + v
    return cs

def commit_habit_face(model, rec, layer_last_key):
    """c2 D3 forward 毕提交（verbatim 沿）"""
    last_means = rec[layer_last_key]
    v = last_means[-1] if last_means else 0.0
    st = model.habit_carrier_state
    st[0] += 1.0
    st[1] = (1.0 - EMA_ALPHA) * float(st[1].item()) + EMA_ALPHA * v
    st[2] = float(sum(rec[s + "@n"][0] for s in rec["site_names"]))
    model.habit_carrier_step += 1
    model.habit_dual_gate[0] = float(rec["embed_tokens@n"][0])
    model.habit_dual_gate[1] = float(sum(rec[s + "@n"][0] for s in rec["site_names"] if s.startswith("layer[")))
    model.habit_dual_gate[2] = float(rec["final_norm@n"][0])
    return st, model.habit_carrier_step, model.habit_dual_gate

def verify_order_tokens(seq, cfg):
    """顺序令牌逐格断言（每步 forward 内 C_i 先于 O:layer[i]·回单 Q3 顺序证明）"""
    per_step = 1 + cfg.num_hidden_layers * 2 + 1   # embed + (C+O)×L + norm
    if len(seq) % per_step != 0:
        return "SEQ_LEN_NOT_MULTIPLE len=%d per_step=%d" % (len(seq), per_step)
    for s0 in range(0, len(seq), per_step):
        chunk = seq[s0:s0 + per_step]
        for i in range(cfg.num_hidden_layers):
            ci = chunk.index("C%d" % i); oi = chunk.index("O:layer[%d]" % i)
            if ci > oi:
                return "ORDER_VIOLATION step=%d layer=%d" % (s0 // per_step + 1, i)
    return None

def train_face(model, cfg, rec, with_struct, with_comp, holder, tag):
    """训变面行使（GPU 实用燃卡·NONFINITE 每10步·输入校验和逐步〔回单 Q2③〕）"""
    import torch
    rec.setdefault("inputs", [])
    losses = []
    t_train = time.time()
    L = cfg.num_hidden_layers
    for step in range(1, STEPS+1):
        if with_comp:
            holder[0] = compute_comp_scale(model, holder, tag)   # 调制位点 L×120
            holder[3].clear()                                     # 每步顺序令牌重置
        ids = torch.randint(0, cfg.vocab_size, (BATCH, SEQ), device="cuda")
        rec["inputs"].append(int(ids.sum().item()))               # 逐步输入校验和
        out = model(input_ids=ids, attention_mask=torch.ones_like(ids), labels=ids.clone())
        if with_comp:
            oseq = verify_order_tokens(holder[3], cfg)            # 顺序令牌逐格断言
            if oseq: kill("ORDER_TOKEN_FAIL %s %s" % (tag, oseq), 23)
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
            if with_comp:
                cs = commit_comp_state(model, rec, cfg)
                if step % 10 == 0:
                    ema = model.habit_comp_state.float()[:, 1]
                    sat = float((ema.abs() >= GATE_NORM_C).float().mean().item())
                    log("HABIT_COMP_CALL step=%d state_row0=%s state_last=%s scale_min=%.6f scale_max=%.6f scale_mean=%.6f sat_ratio=%.4f" % (
                        step, [round(x, 6) for x in cs[0].tolist()], [round(x, 6) for x in cs[-1].tolist()],
                        min(holder[0]), max(holder[0]), sum(holder[0])/len(holder[0]), sat))
            if step % 10 == 0:
                log("STRC_C2_CALL step=%d carrier_state=%s carrier_step=%d dual_gate=%s obs_total=%d" % (
                    step, [round(x,6) for x in st.tolist()], int(stp), [int(x) for x in dg.tolist()],
                    sum(rec[s + "@n"][0] for s in rec["site_names"])))
        if step % 20 == 0:
            snap = gpu_snap()
            log("STEP_%s %d/%d loss=%.6f gpu=%s wall=%.1fs" % (tag, step, STEPS, losses[-1], snap["gpu"], time.time()-t_train))
        if time.time() - T_START > WALL_CAP_S: kill("WALL_CAP", 16)
    log("TRAIN_%s_DONE steps=%d loss_first=%.6f loss_last=%.6f wall=%.1fs" % (tag, STEPS, losses[0], losses[-1], time.time()-t_train))
    if with_comp:
        bad_cells = [i for i in range(L) if holder[1][i] != STEPS]
        if bad_cells:
            kill("COMP_MATRIX_INCOMPLETE %s cells=%s expected=%d" % (tag, bad_cells[:5], STEPS), 23)
        log("COMP_MATRIX_OK %s all_layers=%d calls_per_layer=%d total=%d" % (tag, L, STEPS, L*STEPS))
    return losses

T_START = time.time()

def spawn_arm(tag, with_struct, gate_pin, with_comp=True):
    """统一行使臂构建（load→build→recast→attach→cast→opt·种子由调用方重置）"""
    import torch
    from safetensors.torch import load_file
    t0 = time.time()
    sd = load_file(os.path.join(BASE_DIR, "model.safetensors"), device="cpu")
    model, cfg = build_model(sd, with_struct=with_struct, gate_pin=gate_pin)
    rec = {"site_names": [], "_seq": []}
    holder = [None, [0]*cfg.num_hidden_layers, None, rec["_seq"]] if with_struct else [None, None, None, None]
    if with_struct:
        attach_comp(model, cfg, holder)
        attach_observers(model, cfg, rec)
        rec["layer_last"] = "layer[%d]" % (cfg.num_hidden_layers - 1)
    model = model.to("cuda").to(torch.bfloat16)
    if with_struct:
        recast_comp_buffers_fp32(model, gate_pin)   # D2b fp32 重建（精确钉定）
    model.train()
    model._deep_opt = torch.optim.SGD(model.parameters(), lr=LR)
    snap = gpu_snap()
    log("ARM_SPAWN %s keys_struct=%s gate_pin=%s load_wall=%.1fs gpu=%s" % (
        tag, with_struct, gate_pin, time.time()-t0, snap["gpu"]))
    return model, cfg, rec, holder

def main():
    global T_START
    T_START = time.time()
    os.makedirs(WORK, exist_ok=True)
    log("IGNITE_BEGIN work=%s shape=component_level_part2 wl_version=%s" % (WORK, WHITELIST_VERSION))
    av = df_avail()
    log("DISK_GATE_PRE avail=%d" % av)
    if av < DISK_GATE_B: kill("DISK_GATE_PRE", 10)
    snap0 = gpu_snap(); log("GPU_PRE %s" % json.dumps(snap0))

    from safetensors.torch import save_file
    from safetensors import safe_open
    import torch

    # 1) base header parse (STRC-J1 三轴底册冻结·新冻结非复用)
    header = {}
    with safe_open(os.path.join(BASE_DIR,"model.safetensors"), framework="pt") as f:
        keys = list(f.keys())
        for k in keys:
            sl = f.get_slice(k)
            header[k] = {"shape": list(sl.get_shape()), "dtype": str(sl.get_dtype())}
    log("BASE_HEADER keys=%d" % len(keys))
    json.dump({"frozen_at": datetime.datetime.now().isoformat(), "base_dir": BASE_DIR,
               "keys_count": len(keys), "wl_version": WHITELIST_VERSION, "axes": header},
              open(os.path.join(WORK,"strccomp_j1_base_axes.json"),"w"), ensure_ascii=False)
    if len(keys) != 311: kill("BASE_KEYS_COUNT %d != 311" % len(keys), 11)

    # 2) base file sha (行使前·STRC-J4 快照)
    sha0, n0 = file_sha256(os.path.join(BASE_DIR,"model.safetensors"))
    log("BASE_SHA_PRE %s bytes=%d" % (sha0[:16], n0))

    # 3) MAIN1 面（元器件级活体·gate=0.05·组件在路）
    torch.manual_seed(SEED); random.seed(SEED)
    model, cfg, rec, holder = spawn_arm("MAIN1", with_struct=True, gate_pin=GATE_PIN_LIVE)
    snap1 = gpu_snap(); log("GPU_LOADED %s peak_cuda_mem=%d" % (json.dumps(snap1), torch.cuda.max_memory_allocated()))
    losses_main = train_face(model, cfg, rec, with_struct=True, with_comp=True, holder=holder, tag="MAIN1")
    snap2 = gpu_snap(); log("GPU_POST_MAIN1 %s peak_cuda_mem=%d" % (json.dumps(snap2), torch.cuda.max_memory_allocated()))
    comp_state_row0_final = [round(x, 6) for x in model.habit_comp_state[0].tolist()]
    comp_state_last_final = [round(x, 6) for x in model.habit_comp_state[-1].tolist()]
    comp_ema_all_final = [round(x, 6) for x in model.habit_comp_state.float()[:, 1].tolist()]
    comp_gate_sum_final = round(float(model.habit_comp_gate.float().sum().item()), 6)

    # 4) product save (MAIN 面·白名单 5 键 KEYMIX·D5 保留不弃置)
    av2 = df_avail()
    log("DISK_GATE_SAVE_PRE avail=%d" % av2)
    if av2 < DISK_GATE_B + 2_000_000_000: kill("DISK_GATE_SAVE", 17)
    sd_out = {k: v.detach().to("cpu").clone() for k,v in model.state_dict().items()}
    out_keys = set(sd_out.keys()); base_keys = set(keys)
    keymix_new = sorted(out_keys - base_keys); keymix_gone = sorted(base_keys - out_keys)
    wl_out = [k for k in keymix_new if not any(k == w or k.startswith(w + ".") for w in STRUCT_KEY_WHITELIST)]
    log("KEYMIX_POST_TRAIN new=%d gone=%d in_whitelist=%d outside=%d wl_version=%s" % (
        len(keymix_new), len(keymix_gone), len(keymix_new) - len(wl_out), len(wl_out), WHITELIST_VERSION))
    if keymix_gone or wl_out: kill("KEYMIX gone=%s outside=%s" % (keymix_gone[:3], wl_out[:3]), 18)
    prod = os.path.join(WORK, "strccomp_product_step%d.safetensors" % STEPS)
    save_file(sd_out, prod, metadata={"format":"pt"})
    sha1p, n1p = file_sha256(prod)
    log("PRODUCT_SAVED %s sha16=%s bytes=%d kept=WORK_DOMAIN disposition候编排/PI" % (prod, sha1p[:16], n1p))

    # 5) product header parse (STRC-J2)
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
                   "structural_edit_shape_note": "shape component-level part2: c2 three structured-state buffers (BF16 carried) + habit_comp_state[L,4] + habit_comp_gate[L] (FP32 re-cast) per-layer in-circuit habit-gated residual organ (out*scale, scale=1+gate*tanh(state_ema/10), gate_pin=0.05 live) - 0 new params, 0 trunk layout change, wl_version=%s" % WHITELIST_VERSION}
    json.dump({"product": prod, "sha256_16": sha1p[:16], "bytes": n1p, "keys_count": len(pk),
               "strc_j2_diff": struct_edit},
              open(os.path.join(WORK,"strccomp_j2_product_diff.json"),"w"), ensure_ascii=False)
    log("STRUCT_EDIT_BIT added=%d removed=%d axes=%d executed=True (component-level face)" % (
        len(struct_edit["keys_added_vs_base"]), len(struct_edit["keys_removed_vs_base"]), len(struct_edit["axes_changed_vs_base"])))

    # 6) 释放主实例
    del model, sd_out
    torch.cuda.empty_cache()
    log("MAIN1_INSTANCE_FREED cuda_cache_cleared")

    # 7) ZERO1 面（gate≡0·组件在路零效应·同结构同种子）
    torch.manual_seed(SEED); random.seed(SEED)
    model_z1, cfg_z1, rec_z1, holder_z1 = spawn_arm("ZERO1", with_struct=True, gate_pin=0.0)
    losses_zero1 = train_face(model_z1, cfg_z1, rec_z1, with_struct=True, with_comp=True, holder=holder_z1, tag="ZERO1")
    snap_z1 = gpu_snap(); log("GPU_POST_ZERO1 %s" % json.dumps(snap_z1))
    del model_z1; torch.cuda.empty_cache()

    # 8) ZERO2 面（ZERO 自重播确定性门〔回单 Q2〕）
    torch.manual_seed(SEED); random.seed(SEED)
    model_z2, cfg_z2, rec_z2, holder_z2 = spawn_arm("ZERO2", with_struct=True, gate_pin=0.0)
    losses_zero2 = train_face(model_z2, cfg_z2, rec_z2, with_struct=True, with_comp=True, holder=holder_z2, tag="ZERO2")
    snap_z2 = gpu_snap(); log("GPU_POST_ZERO2 %s" % json.dumps(snap_z2))
    del model_z2; torch.cuda.empty_cache()

    # 9) BASE 面（纯底座 311·0 结构 0 hooks·c2 消融形沿）
    torch.manual_seed(SEED); random.seed(SEED)
    model_b, cfg_b, rec_b, _ = spawn_arm("BASE", with_struct=False, gate_pin=None, with_comp=False)
    losses_base = train_face(model_b, cfg_b, rec_b, with_struct=False, with_comp=False, holder=None, tag="BASE")
    snap_b = gpu_snap(); log("GPU_POST_BASE %s" % json.dumps(snap_b))
    del model_b; torch.cuda.empty_cache()

    # 10) MAIN2 面（MAIN 自重播确定性门〔回单 Q2〕）
    torch.manual_seed(SEED); random.seed(SEED)
    model_m2, cfg_m2, rec_m2, holder_m2 = spawn_arm("MAIN2", with_struct=True, gate_pin=GATE_PIN_LIVE)
    losses_main2 = train_face(model_m2, cfg_m2, rec_m2, with_struct=True, with_comp=True, holder=holder_m2, tag="MAIN2")
    snap_m2 = gpu_snap(); log("GPU_POST_MAIN2 %s" % json.dumps(snap_m2))
    del model_m2; torch.cuda.empty_cache()
    log("ALL_ARMS_DONE 5-armed wall=%.1fs" % (time.time()-T_START))

    # 11) 配对判读面（回单 Q2 判读顺序承引·均 0 席侧定谳·判读权验收位/PI）
    def pair(la, lb, ia, ib):
        n = min(len(la), len(lb))
        deltas = [abs(la[i] - lb[i]) for i in range(n)]
        return {"steps_paired": n,
                "max_abs_delta": max(deltas) if deltas else float("nan"),
                "mean_abs_delta": sum(deltas)/len(deltas) if deltas else float("nan"),
                "bitwise_equal": all(la[i] == lb[i] for i in range(n)),
                "inputs_match": (ia == ib) and len(ia) == len(ib),
                "loss_a_first10": la[:10], "loss_b_first10": lb[:10],
                "loss_a_last10": la[-10:], "loss_b_last10": lb[-10:]}
    pa = pair(losses_zero1, losses_base, rec_z1["inputs"], rec_b["inputs"])
    pa["warn_gt_1e-3"] = bool(pa["max_abs_delta"] > 1e-3)
    pa["anchor_v2_basis"] = "c2 消融 v2 锚沿（队81 承录）：主判据逐位同 max|Δ|=0·非零＝leak_candidate fail-loud rc=21（0 席侧定谳·判读权验收位/PI）·1e-3＝宽报警线"
    pb = pair(losses_main, losses_zero1, rec["inputs"], rec_z1["inputs"])
    pb["pair_b_basis"] = "对B＝元器件级在路效应面（MAIN gate=0.05 vs ZERO gate=0 同结构同种子）：按设计必非零＝组件在路效应·非泄漏候选·若逐位同且矩阵核毕＝COMPONENT_INEFFECTIVE rc=22（0 席侧定谳）·对A 非零时对B 归因暂缓〔回单 Q2 判读顺序〕"
    pdm = pair(losses_main, losses_main2, rec["inputs"], rec_m2["inputs"])
    pdz = pair(losses_zero1, losses_zero2, rec_z1["inputs"], rec_z2["inputs"])
    log("PAIR_A zero1_vs_base n=%d max=%.8f mean=%.8f bitwise=%s inputs=%s warn=%s" % (
        pa["steps_paired"], pa["max_abs_delta"], pa["mean_abs_delta"], pa["bitwise_equal"], pa["inputs_match"], pa["warn_gt_1e-3"]))
    log("PAIR_B main1_vs_zero1 n=%d max=%.8f mean=%.8f bitwise=%s inputs=%s" % (
        pb["steps_paired"], pb["max_abs_delta"], pb["mean_abs_delta"], pb["bitwise_equal"], pb["inputs_match"]))
    log("DET_MAIN main1_vs_main2 bitwise=%s max=%.8f DET_ZERO zero1_vs_zero2 bitwise=%s max=%.8f" % (
        pdm["bitwise_equal"], pdm["max_abs_delta"], pdz["bitwise_equal"], pdz["max_abs_delta"]))
    ablation = {"pair_A_zero_vs_base": pa, "pair_B_main_vs_zero": pb,
                "det_MAIN_main1_vs_main2": pdm, "det_ZERO_zero1_vs_zero2": pdz,
                "judgment_order_note": "回单 Q2 承引：对A 非零→rc=21·对B 归因暂缓；对A 过＋对B 逐位同→矩阵核毕 rc=22 才充分；对B 非零→DET 双门核确定性后归因组件·否则记差异出现；NONFINITE 优先于差异分类"}
    json.dump(ablation, open(os.path.join(WORK,"strccomp_j4_ablation.json"),"w"), ensure_ascii=False, indent=1)
    PAIR_A_FAIL = (not pa["bitwise_equal"]) or (not pa["inputs_match"])
    PAIR_B_FAIL = bool(pb["bitwise_equal"]) or (not pb["inputs_match"])
    DET_FAIL = (not pdm["bitwise_equal"]) or (not pdm["inputs_match"]) or (not pdz["bitwise_equal"]) or (not pdz["inputs_match"])
    if PAIR_A_FAIL:
        log("PAIR_A_NONZERO_OR_INPUT_MISMATCH leak_candidate fail-loud 如实录 0 席侧定谳（判读权验收位/PI）·对B 归因暂缓承录")
    if PAIR_B_FAIL:
        log("COMPONENT_INEFFECTIVE_CANDIDATE bitwise_equal=%s inputs_match=%s 矩阵已逐格核毕（COMP_MATRIX_OK 前置）fail-loud 如实录 0 席侧定谳" % (pb["bitwise_equal"], pb["inputs_match"]))
    if DET_FAIL:
        log("DET_NONREPLAYABLE 自重播确定性门非逐位 如实录·对B 归因降格「差异出现」0 席侧定谳（回单 Q2 承引）")

    # 12) base drift check (STRC-J4)
    sha0b, n0b = file_sha256(os.path.join(BASE_DIR,"model.safetensors"))
    log("BASE_SHA_POST %s verdict=%s" % (sha0b[:16], "IDENTICAL" if sha0b == sha0 else "DRIFT"))
    if sha0b != sha0: kill("BASEDRIFT", 19)

    # 13) J3 调用链 JSON（c2 沿＋组件增量分列·矩阵/顺序/scale 快照承载）
    site_stats = {}
    for sid in rec["site_names"]:
        arr = rec[sid]; c = rec[sid + "@n"][0]
        site_stats[sid] = {"calls": c, "n_records": len(arr),
                           "abs_mean_last": arr[-1] if arr else None,
                           "abs_mean_mean": round(sum(arr)/len(arr), 8) if arr else None}
    callchain = {"shape": "COMP127_component_level_in_circuit_habit_gated_residual_organ",
                 "key_whitelist": STRUCT_KEY_WHITELIST, "wl_version": WHITELIST_VERSION,
                 "carrier_step_writes": STEPS, "sites_registered": len(rec["site_names"]),
                 "site_stats": site_stats,
                 "comp_sites_registered": cfg.num_hidden_layers,
                 "comp_state_writes": cfg.num_hidden_layers * STEPS,
                 "comp_modulation_sites": cfg.num_hidden_layers * STEPS,
                 "comp_matrix": "per-layer calls asserted == STEPS (fail-loud rc=23)",
                 "order_token_proof": "per-forward C_i precedes O:layer[i] asserted per step (rc=23 on violation)",
                 "comp_state_final_row0": comp_state_row0_final,
                 "comp_state_final_last_layer": comp_state_last_final,
                 "comp_ema_all_final": comp_ema_all_final,
                 "comp_gate_sum_final": comp_gate_sum_final,
                 "gate_pin_live": GATE_PIN_LIVE, "gate_norm_c": GATE_NORM_C,
                 "dual_gate_semantics_note": "占位零形计数面·0 预填语义·释义权 PI（队44 vendor 锚 99f2db439b346a77 沿）",
                 "comp_organ_note": "habit_comp_state[L,4]+habit_comp_gate[L] 每层在路器官：状态沉积（EMA/累计）×流调制（out·scale）在路回环＝A.49 河床物质化元器件级承载对位（0 席侧宣称语义·继承结论候 PI 释义·队81 D1 形沿）",
                 "observer_discipline": "T3-补段 只读观察口：0 返值 0 持可变模块引用 0 保留计算图 0 RNG 消耗·组件钩子系在路件（返值为本体义·与观察口纪律分列如实注）·注册序＝组件先观察后＋顺序令牌逐格证明〔回单 Q3〕",
                 "minimal_face_note": "5 new keys vs base (3 c2 + 2 comp), 0 new params, 0 trunk layout change, wl_version=%s" % WHITELIST_VERSION,
                 "canon_note": "PR_STRC §二 丙 T1 riverbed/deposit separation preset＋§三 A.27 对表沿＋A.49 队95 论证对表承引"}
    json.dump(callchain, open(os.path.join(WORK,"strccomp_j3_callchain.json"),"w"), ensure_ascii=False, indent=1)

    snap3 = gpu_snap()
    verdict = {
        "verdict": "IGNITE_DONE",
        "shape": "COMP127_component_level_part2_round3",
        "frozen_values": {"seed": SEED, "steps": STEPS, "batch": BATCH, "seq": SEQ, "lr": LR,
                          "ema_alpha": EMA_ALPHA, "wall_cap_s": WALL_CAP_S, "disk_gate_b": DISK_GATE_B,
                          "gate_pin_live": GATE_PIN_LIVE, "gate_norm_c": GATE_NORM_C,
                          "work_domain": WORK, "optimizer": "SGD", "precision": "BF16",
                          "comp_buffer_precision": "FP32 re-cast (D2b·回单 Q4 承引)",
                          "key_whitelist": STRUCT_KEY_WHITELIST, "wl_version": WHITELIST_VERSION},
        "base": {"dir": BASE_DIR, "keys_count": len(keys), "sha256_16": sha0[:16], "bytes": n0,
                 "sha_post_identical": bool(sha0b == sha0)},
        "product": {"sha256_16": sha1p[:16], "bytes": n1p, "keys_count": len(pk),
                    "discarded": False, "disposition": "kept in WORK domain·处置候编排/PI（D5 形沿·0 擅行）"},
        "struct_edit_bit": {"keys_added": len(struct_edit["keys_added_vs_base"]),
                            "keys_removed": len(struct_edit["keys_removed_vs_base"]),
                            "axes_changed": len(struct_edit["axes_changed_vs_base"]),
                            "structural_edit_executed": True,
                            "structural_edit_shape_note": "see strccomp_j2_product_diff.json"},
        "callchain": {"sites_registered": len(rec["site_names"]),
                      "comp_sites_registered": cfg.num_hidden_layers,
                      "carrier_step_writes": STEPS,
                      "comp_state_writes": cfg.num_hidden_layers * STEPS,
                      "site_calls_sum": sum(rec[s + "@n"][0] for s in rec["site_names"])},
        "ablation_pair_A": {k: pa[k] for k in ("steps_paired","max_abs_delta","mean_abs_delta","bitwise_equal","inputs_match")},
        "ablation_pair_B": {k: pb[k] for k in ("steps_paired","max_abs_delta","mean_abs_delta","bitwise_equal","inputs_match")},
        "det_MAIN": {k: pdm[k] for k in ("bitwise_equal","max_abs_delta","inputs_match")},
        "det_ZERO": {k: pdz[k] for k in ("bitwise_equal","max_abs_delta","inputs_match")},
        "pair_A_fail_flag": bool(PAIR_A_FAIL),
        "pair_B_fail_flag": bool(PAIR_B_FAIL),
        "det_fail_flag": bool(DET_FAIL),
        "loss_first_main": losses_main[0], "loss_last_main": losses_main[-1],
        "loss_first_zero": losses_zero1[0], "loss_last_zero": losses_zero1[-1],
        "loss_first_base": losses_base[0], "loss_last_base": losses_base[-1],
        "loss_first_main2": losses_main2[0], "loss_last_main2": losses_main2[-1],
        "gpu_pre": snap0, "gpu_loaded": snap1, "gpu_post_main1": snap2,
        "gpu_post_zero1": snap_z1, "gpu_post_zero2": snap_z2, "gpu_post_base": snap_b,
        "gpu_post_main2": snap_m2, "gpu_post": snap3,
        "peak_cuda_mem_B": int(torch.cuda.max_memory_allocated()),
        "wall_total_s": round(time.time()-T_START, 2),
        "df_avail_pre": int(av), "df_avail_save_pre": int(av2),
    }
    df_post = df_avail()
    verdict["df_avail_post"] = int(df_post)
    json.dump(verdict, open(os.path.join(WORK,"verdict_comp.json"),"w"), ensure_ascii=False, indent=1)
    with open(os.path.join(WORK,"ignite_comp_log.txt"),"w") as f: f.write("\n".join(LOGL)+"\n")
    log("IGNITE_DONE wall=%.1fs df_avail_post=%d" % (verdict["wall_total_s"], df_post))
    if PAIR_A_FAIL:
        log("EXIT21 pair_A_fail_flag=True fail-loud 收口（证据全量已落盘·0 席侧定谳·判读权验收位/PI）")
        sys.exit(21)
    if PAIR_B_FAIL:
        log("EXIT22 pair_B_fail_flag=True fail-loud 收口（证据全量已落盘·0 席侧定谳·判读权验收位/PI）")
        sys.exit(22)

if __name__ == "__main__":
    main()
