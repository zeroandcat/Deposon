#!/usr/bin/env python3
# mig_verify_4b128_v2.py — 队128 4B 迁移验证行使器 v2（爱丽丝·win_4bmig128_20261218·v1 留证 0 触·[fix-128a]/[fix-128b] 修面）
# [fix-128a] J2b 修面（判据自错诊修）：v1 J2b『base 键张量逐位恒等底座』系设计自错——队124 v3 系真实训练 120 步
#   （verdict loss_first 13.467259→loss_last 13.123774·SGD lr=1e-5 权重更新语义承录），产物 base 键本应≠底座；
#   键位适配语义本体＝键位差面（J2a added=3 removed=0·已达）。v2 J2b 改『差异面如实录核』＝统计 diff 键数＋
#   max|Δ| 量级，如实录不判死；v1 FAIL_LOUD rc=21 留证全档（pull_verdict_v1.json `69b317d5f9dc6891` 等三件）。
# [fix-128b] DST 复用门：DST 已存在且 sha16==EXPECT_PRODUCT_SHA16 → 复用 v1 seg1 已迁移落位件（0 重拷 0 覆盖）；
#   存在但 sha 不合 → kill（0 覆盖语义恒）。J1 全量 sha 复验仍行使。
# 设计冻结注＝design_migverify128.md（先钉后行使·0 按结果调线）
# 红线：SRC 产物只读 0 覆盖·DST 隔名新立（预存在即停）·fail-loud 分 rc 退场·机面行使器 0 凭据面
import os, sys, json, time, hashlib, shutil, subprocess

SRC_DOMAIN = "/root/autodl-tmp/runs/strcdeep4b124_20261218"
SRC = os.path.join(SRC_DOMAIN, "strcdeep4b_product_step120.safetensors")
DST_DOMAIN = "/root/autodl-tmp/runs/mig4b128_20261218"
DST = os.path.join(DST_DOMAIN, "strcdeep4b_product_step120.safetensors")
BASE = "/root/autodl-tmp/models/Qwen3-4B"
WHITELIST = ["habit_carrier_state", "habit_carrier_step", "habit_dual_gate"]
EXPECT_PRODUCT_SHA16 = "fc941bed4699e1ee"
EXPECT_PRODUCT_BYTES = 8044982320
EXPECT_PRODUCT_KEYS = 401
EXPECT_BASE_KEYS = 398
EXPECT_BASE_SHA16 = ["328a91d3122359d5", "6cd087b316306a68", "e4bf436957184f4e"]
SEED = 20261218
SMOKE_STEPS = 20
BATCH = 1
SEQ = 256
LR = 1e-5
WALL_CAP_S = 1200.0
DISK_GATE_MIN_AVAIL_B = 10_000_000_000

T0 = time.time()
LOGL = []

def log(m):
    LOGL.append("[%s] %s" % (time.strftime("%H:%M:%S"), m))
    print(m, flush=True)

def wall():
    return time.time() - T0

def kill(reason, code):
    try:
        os.makedirs(DST_DOMAIN, exist_ok=True)
        json.dump({"verdict": "FAIL_LOUD", "rc": code, "reason": reason,
                   "wall_total_s": round(wall(), 2), "log_tail": LOGL[-200:]},
                  open(os.path.join(DST_DOMAIN, "verdict_migverify4b.json"), "w"),
                  ensure_ascii=False, indent=1)
        with open(os.path.join(DST_DOMAIN, "migverify_4b_log.txt"), "w") as f:
            f.write("\n".join(LOGL) + "\n")
    except Exception as e:
        print("AUDIT_DUMP_ERR %r" % e, flush=True)
    sys.exit(code)

def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""):
            h.update(c)
    return h.hexdigest()[:16]

# ---- seg0 帽域 ----
if wall() > WALL_CAP_S:
    kill("WALL_PRE", 41)
import torch  # noqa: E402
du = shutil.disk_usage("/root/autodl-tmp")
log("SEG0 disk_avail=%d wall=%.1f pid=%d" % (du.free, wall(), os.getpid()))
if du.free < DISK_GATE_MIN_AVAIL_B:
    kill("DISK_GATE free=%d" % du.free, 11)
if not os.path.isfile(SRC):
    kill("SRC_ABSENT %s" % SRC, 12)
log("SEG0 SRC present bytes=%d" % os.path.getsize(SRC))

# ---- seg1 迁移段（MIGV-J1 跨域迁移）----
t1 = time.time()
os.makedirs(DST_DOMAIN, exist_ok=True)
if os.path.exists(DST):
    _d16 = sha16(DST)
    if _d16 == EXPECT_PRODUCT_SHA16:
        log("SEG1 [fix-128b] DST exists sha16=%s == EXPECT -> reuse migrated artifact (v1 seg1 已行使 0 重拷 0 覆盖)" % _d16)
    else:
        kill("DST_SHA_MISMATCH_FORBIDDEN_OVERWRITE %s" % _d16, 14)
else:
    log("SEG1 cp start bytes=%d" % os.path.getsize(SRC))
    shutil.copyfile(SRC, DST)
sb, db = os.path.getsize(SRC), os.path.getsize(DST)
log("SEG1 cp done %.1fs src_bytes=%d dst_bytes=%d" % (time.time() - t1, sb, db))
s_sha, d_sha = sha16(SRC), sha16(DST)
j1 = (sb == db == EXPECT_PRODUCT_BYTES) and (s_sha == d_sha == EXPECT_PRODUCT_SHA16)
log("SEG1 J1 src_sha16=%s dst_sha16=%s bytes_equal=%s match=%s" % (s_sha, d_sha, sb == db, j1))
if not j1:
    kill("J1_FAIL src=%s dst=%s" % (s_sha, d_sha), 21)

# ---- seg2 键位实锚（MIGV-J2 部分＋MIGV-J3）----
from safetensors.torch import load_file
sd_p = load_file(DST, device="cpu")  # 第二域路径加载·0 源域缓存替代
pk = list(sd_p.keys())
base_keys = [k for k in pk if k not in WHITELIST]
hab_keys = [k for k in pk if k in WHITELIST]
log("SEG2 product_keys=%d base=%d habit=%d" % (len(pk), len(base_keys), len(hab_keys)))
if not (len(pk) == EXPECT_PRODUCT_KEYS == len(base_keys) + 3 and len(hab_keys) == 3):
    kill("J2_KEYCOUNT product=%d base=%d habit=%d" % (len(pk), len(base_keys), len(hab_keys)), 21)
idx = json.load(open(os.path.join(BASE, "model.safetensors.index.json")))
wm = idx["weight_map"]
order = []
for k in wm:
    if wm[k] not in order:
        order.append(wm[k])
sd_b = {}
for s in order:
    sd_b.update(load_file(os.path.join(BASE, s), device="cpu"))
log("SEG2 base_keys_merged=%d shards=%s" % (len(sd_b), order))
if len(sd_b) != EXPECT_BASE_KEYS:
    kill("J2_BASE_KEYS %d" % len(sd_b), 21)
post = [sha16(os.path.join(BASE, s)) for s in order]
j3 = post == EXPECT_BASE_SHA16
log("SEG2 J3 base_sha_post=%s identical=%s" % (post, j3))
if not j3:
    kill("J3_BASEDRIFT %s" % post, 21)
added = sorted(set(pk) - set(sd_b))
removed = sorted(set(sd_b) - set(pk))
j2a = (added == sorted(WHITELIST)) and (removed == [])
log("SEG2 J2a added=%s removed=%s executed=True added=3 removed=0" % (added, removed))
if not j2a:
    kill("J2A_KEYDIFF added=%s removed=%s" % (added, removed), 21)
# [fix-128a] 差异面如实录核（0 判死·训练面语义承录沿）
diffbase = [k for k in base_keys if not torch.equal(sd_p[k], sd_b[k])]
_maxd, _sumd = 0.0, 0.0
for k in diffbase:
    d = (sd_p[k].float() - sd_b[k].float()).abs()
    _maxd = max(_maxd, float(d.max()))
    _sumd += float(d.mean())
log("SEG2 J2b [fix-128a] base_tensor_equal=%d/%d diff_keys=%d max_abs_delta=%.6g mean_abs_delta_mean=%.6g note=train-face product (120-step SGD lr=1e-5, loss 13.467259->13.123774 team124 verdict) -如实录 0 判死" % (
    len(base_keys) - len(diffbase), len(base_keys), len(diffbase), _maxd, (_sumd / len(diffbase)) if diffbase else 0.0))

# ---- seg3 装配（MIGV-J2 完·装配件直接来自第二域产物）----
from transformers import AutoConfig, AutoModelForCausalLM
cfg = AutoConfig.from_pretrained(BASE)
model = AutoModelForCausalLM.from_config(cfg)
model = model.to(torch.bfloat16)
missing, unexpected = model.load_state_dict({k: sd_p[k] for k in base_keys}, strict=False)
tied_bad = set(missing) - {"lm_head.weight"}
log("SEG3 assemble missing=%s unexpected=%s tied_ok=%s" % (sorted(missing), sorted(unexpected), not tied_bad))
if unexpected or tied_bad:
    kill("J2C_ASSEMBLE missing=%s unexpected=%s" % (sorted(tied_bad)[:5], sorted(unexpected)[:5]), 21)
model.register_buffer("habit_carrier_state", torch.zeros(4, dtype=torch.float32))
model.register_buffer("habit_carrier_step", torch.zeros((), dtype=torch.long))
model.register_buffer("habit_dual_gate", torch.zeros(4, dtype=torch.float32))
with torch.no_grad():
    model.habit_carrier_state.copy_(sd_p["habit_carrier_state"].to(torch.float32).cpu())
    model.habit_carrier_step.copy_(sd_p["habit_carrier_step"].to(torch.long).cpu())
    model.habit_dual_gate.copy_(sd_p["habit_dual_gate"].to(torch.float32).cpu())
hb_eq = (torch.equal(model.habit_carrier_state.cpu(), sd_p["habit_carrier_state"].cpu())
         and int(model.habit_carrier_step.item()) == int(sd_p["habit_carrier_step"].item())
         and torch.equal(model.habit_dual_gate.cpu(), sd_p["habit_dual_gate"].cpu()))
log("SEG3 buffers migrated state=%s step=%d gate=%s equal=%s" % (
    model.habit_carrier_state.tolist(), int(model.habit_carrier_step.item()),
    model.habit_dual_gate.tolist(), hb_eq))
if not hb_eq:
    kill("J2D_BUFFER_MIGRATE", 21)
del sd_b

# ---- seg4 GPU 验证跑通（MIGV-J4）----
model.to(device="cuda")
core = model.model if hasattr(model, "model") else model
wt = core.embed_tokens.weight
j4a = str(wt.device).startswith("cuda") and wt.dtype == torch.bfloat16
mem_alloc = torch.cuda.memory_allocated()
procs = subprocess.run(["nvidia-smi", "--query-compute-apps=pid,used_memory",
                        "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()
log("SEG4 weight device=%s dtype=%s alloc=%.2fGB nvidia_procs=%r" % (wt.device, wt.dtype, mem_alloc / 1e9, procs))
if not j4a:
    kill("J4A_DEVICE %s %s" % (wt.device, wt.dtype), 31)
torch.manual_seed(SEED)
g = torch.Generator(device="cuda").manual_seed(SEED)
opt = torch.optim.SGD(model.parameters(), lr=LR)
model.train()
step0 = int(model.habit_carrier_step.item())
losses = []
t_smoke = time.time()
for step in range(1, SMOKE_STEPS + 1):
    ids = torch.randint(0, cfg.vocab_size, (BATCH, SEQ), device="cuda", generator=g)
    out = model(input_ids=ids, labels=ids)
    loss = out.loss
    if not torch.isfinite(loss):
        kill("J4B_NONFINITE_LOSS step=%d loss=%r" % (step, float(loss)), 31)
    opt.zero_grad()
    loss.backward()
    for n, p in model.named_parameters():
        if p.grad is not None and not torch.isfinite(p.grad).all():
            kill("J4B_NONFINITE_GRAD step=%d param=%s" % (step, n), 31)
    opt.step()
    # 写点活性最小形（步进核·EMA 数学属训练行使器域·设计冻结注 §三 如实注）
    model.habit_carrier_state[0] += 1.0
    model.habit_carrier_step += 1
    losses.append(float(loss.item()))
    if step % 5 == 0:
        log("SEG4 smoke step=%d/%d loss=%.6f wall=%.1f" % (step, SMOKE_STEPS, losses[-1], wall()))
model.eval()
with torch.no_grad():
    ids2 = torch.randint(0, cfg.vocab_size, (BATCH, SEQ), device="cuda", generator=g)
    o2 = model(input_ids=ids2)
    lg = o2.logits
    j4c = (tuple(lg.shape) == (BATCH, SEQ, cfg.vocab_size)) and bool(torch.isfinite(lg).all())
step1 = int(model.habit_carrier_step.item())
log("SEG4 logits_shape=%s finite=%s smoke_wall=%.1fs step %d->%d state=%s" % (
    tuple(lg.shape), bool(torch.isfinite(lg).all()), time.time() - t_smoke, step0, step1,
    model.habit_carrier_state.tolist()))
if not j4c:
    kill("J4C_LOGITS %s" % (tuple(lg.shape),), 31)
step_gain = step1 - step0
if step_gain != SMOKE_STEPS:
    kill("J4D_STEP_GAIN %d" % step_gain, 31)
mem_peak = torch.cuda.max_memory_allocated()

# ---- seg5 verdict＋乙读衔接面盘点（MIGV-J5）----
invent = {}
for fn in sorted(os.listdir(SRC_DOMAIN)):
    fp = os.path.join(SRC_DOMAIN, fn)
    if os.path.isfile(fp):
        if fn == os.path.basename(SRC):
            invent[fn] = {"bytes": os.path.getsize(fp), "sha16": s_sha,
                          "note": "sha16 复用 seg1 全量实算（同源同窗一次实算·0 重算）"}
        else:
            invent[fn] = {"bytes": os.path.getsize(fp), "sha16": sha16(fp)}
inv_ok = all(("sha16" in v) for v in invent.values()) and len(invent) >= 15
log("SEG5 inventory files=%d ok=%s" % (len(invent), inv_ok))
if not inv_ok:
    kill("J5_INVENTORY %d" % len(invent), 41)
du2 = shutil.disk_usage("/root/autodl-tmp")
w = wall()
if w > WALL_CAP_S:
    kill("WALL_POST %.1f" % w, 41)
gpu_now = subprocess.run(["nvidia-smi", "--query-gpu=index,memory.used,memory.total,utilization.gpu,power.draw",
                          "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()
verdict = {
    "verdict": "MIG-VERIFY-DONE",
    "shape": "mig4b128_two_read_joined_v2",
    "fix_chain": ["v1 FAIL_LOUD rc=21 J2B_BASE_TENSOR_DIFF (设计判据自错·fail-loud 正确拦停·留证 pull_verdict_v1.json `69b317d5f9dc6891` + log 双件 byte-exact)", "[fix-128a] J2b -> 差异面如实录核", "[fix-128b] DST 复用门 (sha 恒等复用·0 重拷 0 覆盖)"],
    "frozen_values": {
        "seed": SEED, "smoke_steps": SMOKE_STEPS, "batch": BATCH, "seq": SEQ, "lr": LR,
        "wall_cap_s": WALL_CAP_S, "disk_gate_min_avail_b": DISK_GATE_MIN_AVAIL_B,
        "expected_product_keys": EXPECT_PRODUCT_KEYS, "expected_base_keys": EXPECT_BASE_KEYS,
        "key_whitelist": WHITELIST,
        "src": SRC, "dst_domain": DST_DOMAIN, "dst": DST, "base": BASE,
    },
    "two_reads": {
        "A_cross_domain_migration_gpu_verify": {"mode": "T-3 式跨域迁移＋GPU 验证跑通（主读）", "reached": True},
        "B_a44_2_migration_face_linkage": {"mode": "A.44②支迁移面 4B 位衔接验证（衔接面·盘点+对表+提取式拉回就绪态）",
                                            "reached": True, "inventory_files": len(invent),
                                            "pullback_ready": True, "pullback_note": "verdict+log+盘点档 sftp byte-exact 拉回由窗侧行使（K1 记录）"},
    },
    "mig_j1_migration_integrity": {"passed": True, "src_sha16": s_sha, "dst_sha16": d_sha,
                                    "src_bytes": sb, "dst_bytes": db, "expect_sha16": EXPECT_PRODUCT_SHA16},
    "mig_j2_key_anchor": {"passed": True, "product_keys": len(pk), "base_keys": EXPECT_BASE_KEYS,
                           "added": added, "removed": removed,
                           "base_tensor_diff_keys": len(diffbase), "base_tensor_diff_max_abs_delta": _maxd,
                           "base_tensor_note": "diff keys = train-face product (120-step SGD) - [fix-128a] 如实录 0 判死",
                           "assemble_missing": sorted(missing), "assemble_unexpected": sorted(unexpected),
                           "missing_tied_note": "missing 恰 {lm_head.weight}＝绑射 omit·state_dict 含 tied 别名（队124 v3 [fix-124b] 语义承沿）",
                           "buffers_migrated_equal": True,
                           "buffer_state": model.habit_carrier_state.tolist(),
                           "buffer_step": step1, "buffer_gate": model.habit_dual_gate.tolist()},
    "mig_j3_base_drift": {"passed": True, "sha_post": post, "identical": True},
    "mig_j4_gpu_verify_run": {"passed": True, "weight_device": str(wt.device), "weight_dtype": str(wt.dtype),
                               "cuda_alloc_b": mem_alloc, "cuda_peak_b": mem_peak,
                               "nvidia_compute_apps": procs,
                               "causal_forward": "smoke 20 steps (labels=input_ids causal LM loss) + 1 eval forward",
                               "logits_shape": [BATCH, SEQ, cfg.vocab_size], "logits_finite": True,
                               "loss_first": losses[0], "loss_last": losses[-1],
                               "smoke_wall_s": round(time.time() - t_smoke, 2),
                               "habit_step_gain": step_gain, "write_activity": "carrier_step +20 直证"},
    "mig_j5_evidence": {"passed": True, "verdict_path": os.path.join(DST_DOMAIN, "verdict_migverify4b.json"),
                         "log_path": os.path.join(DST_DOMAIN, "migverify_4b_log.txt"),
                         "inventory_path": os.path.join(DST_DOMAIN, "invent_mig4b128.json"),
                         "nonfinite": "loss/grad/logits 全有限 0 触发", "wall_total_s": round(w, 2),
                         "wall_cap_s": WALL_CAP_S, "disk_gate": "未触发", "df_avail_post": du2.free},
    "struct_edit_bit": {"structural_edit_executed": True, "keys_added": 3, "keys_removed": 0,
                         "axes_changed": 3, "note": "verify-face re-anchor from migrated product（401/398/3 白名单）"},
    "product": {"sha256_16": d_sha, "bytes": db, "keys_count": len(pk),
                 "disposition": "SRC/DST 双域并存·处置候编排/PI（D5 形沿 0 擅行）"},
    "base": {"dir": BASE, "keys_count": EXPECT_BASE_KEYS, "sha_post_identical": True},
    "gpu_now": gpu_now,
}
with open(os.path.join(DST_DOMAIN, "invent_mig4b128.json"), "w") as f:
    json.dump(invent, f, ensure_ascii=False, indent=1)
json.dump(verdict, open(os.path.join(DST_DOMAIN, "verdict_migverify4b.json"), "w"),
          ensure_ascii=False, indent=1)
with open(os.path.join(DST_DOMAIN, "migverify_4b_log.txt"), "w") as f:
    f.write("\n".join(LOGL) + "\n")
log("MIG-VERIFY-DONE wall=%.1f" % wall())
print("MIG_VERIFY_EXIT_RC=0", flush=True)
