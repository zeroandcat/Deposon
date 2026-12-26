# -*- coding: utf-8 -*-
"""prac05b_smoke —— 队441 0.5B 级本地无卡练手件（鲍勃-实验分析师·2026-12-25·候选态·0 自宣结论·读数仅登记）

令源（verbatim·0 释义）：PI 2026-12-25T10:54:24+08:00 帧首句「何不练手于本地或无卡可跑的0.5B？」
底本（只读 0 触）：experiments/habit_cell迭代_r2_爱丽丝_20261225/mvp152_r2.py（5b7c5d88c2f5b738/1025）
做法：等价核 stub（equiv_r2.py 的 _Stub/_Tok 接口形制）→ 真小底座替换（transformers 前向·CPU·本机可跑 dtype）
     → CPU tiny smoke（前向 token 步数 n≤32·单段墙钟 ≤20 min·0 训练 0 反传 0 保存权重·nvidia-smi 0 触）
     → 理论对位机械列（队440 可测位 M1–M5 逐位「可测/未测」·仅列原始数·判读归主控〔A.45〕）
红线：fail-loud（底座指纹漂移/缺件/超时即停 0 硬跑）·append-only（r2 域/模型档 0 写）·权重件 0 入域 0 入仓
用法：python3 prac05b_smoke.py --base-dir <模型目录> --r2 <mvp152_r2.py> --prestrc <prestrc150> --out <readings.json>
"""
import argparse
import ast
import collections
import hashlib
import importlib.util
import json
import os
import resource
import sys
import time
import types

import torch

T0 = time.time()
WALL_CAP_S = 1200.0          # 单段墙钟上限 20 min（练手段·自加载起算）
MAX_TOKENS = 32              # 每次前向序列长上限
N_REPEAT = 16                # 重复前向次数
N_DECODE = 8                 # 贪心解码步数
BASE_SHA16_PIN = "f47f71177f32bcd1"   # r2:38 在册官方 model.safetensors 指纹（队162/172 在册值·只读承引）
STAGE_CLASSES = ("RunContext", "GridArms", "ContrastProbes", "AuditStage")
HELPER_CLASSES = ("IoKit", "ScatterMetrics", "GradStats", "FoldedHolder")


def fail(msg):
    print("[fail-loud] " + msg, flush=True)
    sys.exit(2)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def cur_rss_mb():
    with open("/proc/self/statm") as f:
        return int(f.read().split()[1]) * os.sysconf("SC_PAGE_SIZE") / (1 << 20)


def peak_rss_mb():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


class RealTok:
    """等价核 _Tok 接口形制（__call__(t, truncation, max_length, return_tensors)→.input_ids／__len__）→ 真分词器。"""

    def __init__(self, tok):
        self.tok = tok

    def __call__(self, t, truncation=True, max_length=64, return_tensors=None):
        out = self.tok(t, truncation=truncation, max_length=max_length, return_tensors="pt")
        return types.SimpleNamespace(input_ids=out["input_ids"])

    def __len__(self):
        return len(self.tok)


class RealLM:
    """等价核 _Stub 接口形制（__call__(input_ids=...)→.logits）→ 真小底座前向。"""

    def __init__(self, model):
        self.model = model

    def __call__(self, input_ids=None):
        if input_ids.shape[1] > MAX_TOKENS:
            fail(f"前向序列长 {input_ids.shape[1]}>{MAX_TOKENS}")
        return types.SimpleNamespace(logits=self.model(input_ids=input_ids).logits)


def load_r2_readonly(path):
    spec = importlib.util.spec_from_file_location("mvp152_r2_ro", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["mvp152_r2_ro"] = mod
    spec.loader.exec_module(mod)
    return mod


def build_code_index(mod):
    """r2 类 → 其方法 __code__ 映射（setprofile call 事件计数用·0 改 r2 件）。"""
    idx = {}
    for cname in STAGE_CLASSES + HELPER_CLASSES:
        cls = getattr(mod, cname, None)
        if cls is None:
            continue
        for attr in vars(cls):
            fn = vars(cls)[attr]
            if isinstance(fn, (staticmethod, classmethod)):
                fn = fn.__func__
            if callable(fn) and hasattr(fn, "__code__"):
                idx[fn.__code__] = cname + "." + attr
    return idx


class CallCounter:
    def __init__(self, code_index):
        self.code_index = code_index
        self.by_method = collections.Counter()
        self.by_class = collections.Counter()

    def __call__(self, frame, event, arg):
        if event == "call":
            name = self.code_index.get(frame.f_code)
            if name is not None:
                self.by_method[name] += 1
                self.by_class[name.split(".")[0]] += 1
        return self


def ast_sync_counts(path):
    """队440 M3 静态半位：float()／.item()／.cpu() 调用点 ast 计数（按顶层类/函数分组）。"""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    out = collections.Counter()
    for node in tree.body:
        if isinstance(node, (ast.ClassDef, ast.FunctionDef)):
            owner = node.name
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call):
                    fn = sub.func
                    if (isinstance(fn, ast.Name) and fn.id == "float") or \
                       (isinstance(fn, ast.Attribute) and fn.attr in ("item", "cpu")):
                        out[owner] += 1
    return dict(out), sum(out.values())


def param_digest(p):
    a = p.detach().reshape(-1).contiguous().view(torch.uint8).numpy()
    return hashlib.sha256(memoryview(a)).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-dir", required=True)
    ap.add_argument("--r2", required=True)
    ap.add_argument("--prestrc", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    R = {"window": "队441 练手05B", "seat": "鲍勃-实验分析师", "note": "练手读数仅登记·0 解读·判读归主控",
         "max_tokens_per_forward": MAX_TOKENS, "n_repeat": N_REPEAT, "n_decode": N_DECODE, "wall_cap_s": WALL_CAP_S}

    # ---------- ① 模型档登记（件名/体量/sha256·0 读权重内容作他用） ----------
    files = {}
    for fn in sorted(os.listdir(args.base_dir)):
        p = os.path.join(args.base_dir, fn)
        if os.path.isfile(p):
            files[fn] = {"bytes": os.path.getsize(p), "sha256": sha256_file(p)}
    total_bytes = sum(v["bytes"] for v in files.values())
    if "model.safetensors" not in files:
        fail("底座目录缺 model.safetensors")
    got16 = files["model.safetensors"]["sha256"][:16]
    R["model_files"] = files
    R["model_total_bytes"] = total_bytes
    R["base_sha16_pin"] = BASE_SHA16_PIN
    R["base_sha16_got"] = got16
    if got16 != BASE_SHA16_PIN:
        fail(f"底座指纹漂移 sha16={got16}≠在册钉定 {BASE_SHA16_PIN}")
    if total_bytes > 2 * (1 << 30):
        fail(f"模型档体量 {total_bytes} B 超 2 GB 上限")
    for need in ("config.json", "tokenizer.json", "tokenizer_config.json"):
        if need not in files:
            fail(f"底座目录缺件 {need}")
    print(f"[i] 模型档 {len(files)} 件·{total_bytes} B·sha16={got16}＝在册钉定 OK", flush=True)

    # ---------- ② r2 只读导入（接口形制承引·0 改件） ----------
    if sha256_file(args.r2)[:16] != "5b7c5d88c2f5b738":
        fail("r2 件指纹≠任务书载值 5b7c5d88c2f5b738")
    os.environ["MVP152_PRESTRC"] = args.prestrc
    r2 = load_r2_readonly(args.r2)
    code_index = build_code_index(r2)

    # ---------- ③ 加载（transformers·CPU） ----------
    import torch
    import transformers
    R["torch"] = torch.__version__
    R["transformers"] = transformers.__version__
    R["cuda_available"] = bool(torch.cuda.is_available())
    torch.manual_seed(441)
    rss0 = cur_rss_mb()
    t = time.time()
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(args.base_dir, local_files_only=True)
    R["tokenizer_load_s"] = time.time() - t
    t = time.time()
    model = AutoModelForCausalLM.from_pretrained(args.base_dir, dtype=torch.float32, local_files_only=True)
    model.eval()
    R["model_load_s"] = time.time() - t
    R["rss_before_load_mb"] = rss0
    R["rss_after_load_mb"] = cur_rss_mb()
    R["n_params"] = int(sum(p.numel() for p in model.parameters()))
    R["peak_rss_after_load_mb"] = peak_rss_mb()
    R["dtype"] = str(next(model.parameters()).dtype)
    R["device"] = str(next(model.parameters()).device)
    R["attn_impl"] = str(getattr(model.config, "_attn_implementation", None))
    cfg = model.config.to_dict()
    R["config_keys_sample"] = {k: cfg[k] for k in ("architectures", "hidden_size", "num_hidden_layers", "vocab_size",
                                                  "tie_word_embeddings", "torch_dtype") if k in cfg}
    print(f"[i] 加载毕 load={R['model_load_s']:.1f}s params={R['n_params']} rss={R['rss_after_load_mb']:.0f}MB", flush=True)

    lm = RealLM(model)
    rtok = RealTok(tok)
    # 显存占用：本机 0 GPU → 以 torch 口径登记（0 触 nvidia-smi）
    R["gpu_mem_alloc_mb"] = float(torch.cuda.memory_allocated()) / (1 << 20) if R["cuda_available"] else None
    R["gpu_note"] = "CPU 域·0 GPU·显存占用不适用（登记 RSS）"

    # ---------- ④ stub→真底座替换后的前向 smoke ----------
    prompt = "Habit is a riverbed: it holds the shape of what has passed."
    enc = rtok(prompt, truncation=True, max_length=MAX_TOKENS)
    ids = enc["input_ids"] if isinstance(enc, dict) else enc.input_ids
    R["prompt"] = prompt
    R["prompt_tokens"] = int(ids.shape[1])
    if R["prompt_tokens"] > MAX_TOKENS:
        fail("prompt token 数超上限")

    counter = CallCounter(code_index)
    steps = []          # 每步墙钟
    n_forward = 0
    exceptions = 0
    stage_enter = {c: 0 for c in STAGE_CLASSES}
    t_seg = time.time()
    SM = r2.ScatterMetrics
    try:
        with torch.no_grad():
            sys.setprofile(counter)
            disarmed = 0   # 前向库若卸除 profiler 则逐次重装（如实登记卸除次数）
            # A 预热 1 次（经 r2 ScatterMetrics.forward_loss 同一路径）
            t = time.time(); out, loss = SM.forward_loss(lm, ids); steps.append(("warmup", time.time() - t)); n_forward += 1
            R["warmup"] = {"loss": float(loss), "logits_shape": list(out.shape), "finite": bool(torch.isfinite(out).all())}
            # B 重复前向 N_REPEAT 次
            for i in range(N_REPEAT):
                if sys.getprofile() is None:
                    disarmed += 1; sys.setprofile(counter)
                t = time.time(); out, loss = SM.forward_loss(lm, ids); steps.append(("repeat", time.time() - t)); n_forward += 1
                if time.time() - t_seg > WALL_CAP_S:
                    raise TimeoutError(f"练手段墙钟超限 {WALL_CAP_S}s（B 段第 {i} 步）")
            R["setprofile_disarmed_count"] = disarmed
            # C 贪心解码 N_DECODE 步（上下文截左保末 32 token·经同一适配器）
            gen_ids = []
            cur = ids
            for i in range(N_DECODE):
                t = time.time(); lo = lm(input_ids=cur).logits; nxt = int(lo[0, -1].argmax()); steps.append(("decode", time.time() - t))
                n_forward += 1; gen_ids.append(nxt)
                cur = torch.cat([cur, torch.tensor([[nxt]])], dim=1)
                if cur.shape[1] > MAX_TOKENS:
                    cur = cur[:, -MAX_TOKENS:]
                if time.time() - t_seg > WALL_CAP_S:
                    raise TimeoutError(f"练手段墙钟超限 {WALL_CAP_S}s（C 段第 {i} 步）")
            sys.setprofile(None)
    except TimeoutError as e:
        sys.setprofile(None)
        R["timeout"] = str(e)
        print("[timeout] " + str(e), flush=True)
    R["n_forward_total"] = n_forward
    R["output_token_ids_greedy"] = gen_ids
    R["n_output_tokens"] = len(gen_ids)
    R["n_output_tokens_text"] = tok.decode(gen_ids)
    R["exceptions"] = exceptions
    R["stage_class_entries"] = stage_enter
    rep = [s for k, s in steps if k == "repeat"]
    import statistics
    R["per_step_wall"] = {
        "repeat_mean_s": statistics.mean(rep) if rep else None,
        "repeat_sd_s": statistics.stdev(rep) if len(rep) > 1 else None,
        "warmup_s": next((s for k, s in steps if k == "warmup"), None),
        "decode_mean_s": statistics.mean([s for k, s in steps if k == "decode"]) if any(k == "decode" for k, _ in steps) else None,
        "all": [{"phase": k, "s": s} for k, s in steps]}
    R["smoke_segment_wall_s"] = time.time() - t_seg
    R["rss_after_smoke_mb"] = cur_rmb = cur_rss_mb()
    R["peak_rss_mb"] = peak_rss_mb()
    # 路径覆盖：4 阶段类进入次数（setprofile 实测·0 训练 → 预期 0·如实登记）＋辅助类实测
    R["path_coverage"] = {"stage_classes": {c: counter.by_class.get(c, 0) for c in STAGE_CLASSES},
                          "helper_classes": {c: counter.by_class.get(c, 0) for c in HELPER_CLASSES},
                          "by_method": dict(counter.by_method)}
    print(f"[i] smoke 毕 forward={n_forward} seg={R['smoke_segment_wall_s']:.1f}s peak_rss={R['peak_rss_mb']:.0f}MB", flush=True)

    # ---------- ⑤ 队440 M1 惯性核（零梯度手填·0 反传·逐参数分批·0 保存） ----------
    # 两读并注：「0 训练」红线 vs 机械核需调用 optimizer.step()——席侧钉＝零梯度 step 无参数变更＝机械核非训练·PI/主控一行可翻
    with open("/proc/meminfo") as _f:
        _avail = int([l for l in _f if l.startswith("MemAvailable")][0].split()[1]) / 1024
    R["mem_available_before_M1_mb"] = _avail
    m1 = {"note": "零梯度手填 p.grad=0→SGD step→逐参数位级 sha256 前后对表（分批·0 克隆全模型）·0 反传 0 loss 0 数据 0 保存"}
    t = time.time()
    n_eq = 0; n_param = 0; changed = []
    for name, p in model.named_parameters():
        if not p.requires_grad:
            continue
        d0 = param_digest(p)
        opt = torch.optim.SGD([p], lr=0.01)
        p.grad = torch.zeros_like(p)
        opt.step()
        p.grad = None
        d1 = param_digest(p)
        n_param += 1
        if d0 == d1:
            n_eq += 1
        else:
            changed.append(name)
        if time.time() - t > 600:
            m1["stopped_at"] = name; break
    m1.update({"n_params_checked": n_param, "n_bitwise_equal": n_eq, "changed": changed, "wall_s": time.time() - t,
               "peak_rss_mb": peak_rss_mb()})
    R["M1_inertia"] = m1
    print(f"[i] M1 毕 {n_eq}/{n_param} changed={len(changed)} wall={m1['wall_s']:.1f}s", flush=True)

    # ---------- ⑥ 队440 M3 静态半位：同步点 ast 计数 ----------
    per, tot = ast_sync_counts(args.r2)
    R["M3_ast_sync_calls"] = {"per_owner": per, "total": tot,
                              "pattern": "float() | .item() | .cpu() 调用点（ast.Call）·按顶层类/函数分组·mvp152_r2.py 静态"}
    R["M3_probe_wall_share"] = None

    # ---------- ⑦ 理论对位机械列（仅原始数·0 解读） ----------
    R["theory_alignment_M1_M5"] = {
        "M1": {"status": "可测·已测", "raw": "n_params_checked=%d n_bitwise_equal=%d" % (n_param, n_eq)},
        "M2": {"status": "未测", "reason": "需 loss.backward() 梯度轨迹·本窗 0 反传 0 训练红线"},
        "M3": {"status": "部分可测（静态半位已测·探测 wall 占比未测）", "raw": "ast 同步点总数=%d" % tot,
               "reason_untested": "探测 wall 占比需训练臂对照墙钟·本窗 0 训练"},
        "M4": {"status": "未测", "reason": "需反向产生非有限梯度并进入训练循环·本窗 0 反传 0 训练"},
        "M5": {"status": "未测", "reason": "lr 比到阈值步数需多步训练·本窗 0 训练"},
    }
    tested = sum(1 for v in R["theory_alignment_M1_M5"].values() if v["status"].startswith("可测"))
    partial = sum(1 for v in R["theory_alignment_M1_M5"].values() if v["status"].startswith("部分"))
    R["theory_alignment_counts"] = {"listed": 5, "tested_full": tested, "tested_partial": partial,
                                    "untested": 5 - tested - partial}
    R["total_wall_s"] = time.time() - T0
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(R, f, ensure_ascii=False, indent=1)
    print("[done] " + json.dumps({"n_forward": n_forward, "M1": [n_eq, n_param], "counts": R["theory_alignment_counts"],
                                  "total_wall_s": round(R["total_wall_s"], 1)}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
