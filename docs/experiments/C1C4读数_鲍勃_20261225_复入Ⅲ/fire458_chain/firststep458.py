#!/usr/bin/env python3
# 队458 首步「同运行器调用序 cuda 径核」配套件（底本＝firststep395.py `597ded15bd90f4cb`·只读 0 触·鲍勃·生效采认归主控〔A.45〕）
# = r337 Machine 新建 → mount_tokenizer → ids_of／cache_seq → 单次前向·不读 criterion·独立 out 目录＋不读标记·0 入读数域
# [队458 改 2 处·其余逐字＝底本] ①取用件改指启动器径钉值（回执_主控_队429验收 §二.1·队429 验收载值）＝
#   run_c1_validity393.py `80ad8a1d883e6124`（393 包·经其 load_runner371 取底链）＋runner_patch429.py `97ace1c7976db73e`（429 包·内存态 cp_interval429 改指）
#   〔chain429.sh L47 引用 firststep429.py＝在档 0 件（队458 新检出）→本件补位〕②「队395」窗标改「队458」
# cuda 径专用·本地仅 py_compile 核（0 模型 0 GPU）·指纹不符即 fail-loud rc=2
import argparse, hashlib, importlib.util, json, os, sys, time, traceback

C393 = "/root/autodl-tmp/exp_g3_318/运行器修订候选_队393_鲍勃_20261224"
C429 = "/root/autodl-tmp/exp_g3_318/运行器修订候选_队429_鲍勃_20261225"
PIN = {os.path.join(C393, "run_c1_validity393.py"): "80ad8a1d883e6124", os.path.join(C429, "runner_patch429.py"): "97ace1c7976db73e"}
OUT = sys.argv[1]
MP = "/root/autodl-tmp/models/Qwen3-0.6B"
MS = "f47f71177f32bcd1"
DD = "/root/autodl-tmp/exp_g3_318/PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223/g3data319"


def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:16]


def wrc(rc, note):
    with open(os.path.join(OUT, "exit_rc.json"), "w", encoding="utf-8") as f:
        json.dump({"rc": rc, "note": note, "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, f, ensure_ascii=False)


os.makedirs(OUT, exist_ok=True)
wrc("running", "首步核起跑")
rc = 2
try:
    for fn, s in PIN.items():
        got = sha16(fn)
        if got != s:
            raise RuntimeError("取用件指纹不符 %s %s!=%s" % (fn, got, s))
    sys.path.insert(0, C393)
    spec = importlib.util.spec_from_file_location("runner_patch429", os.path.join(C429, "runner_patch429.py"))
    P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
    spec = importlib.util.spec_from_file_location("run_c1_validity393", os.path.join(C393, "run_c1_validity393.py"))
    C1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(C1)
    R = C1.load_runner371()
    R337 = P.repoint_336_to_337(R)
    sk = R.load_runner336().load_skeleton()
    a = argparse.Namespace(backend="cuda", model_path=MP, model_sha16=MS, data_dir=DD,
                           load_dtype="bf16", fp64_mode="layerwise")
    log = open(os.path.join(OUT, "run_log.txt"), "a", encoding="utf-8")
    t0 = time.time()
    M = R.load_runner336().Machine(a, log)
    t_machine = time.time() - t0
    tokrec = P.mount_tokenizer(M, a, "")
    ids = M.ids_of(M.texts["dev"][0])
    M.cache_seq("dev0", M.texts["dev"][0])
    torch = M.torch
    torch.cuda.synchronize(); t1 = time.time()
    with torch.no_grad():
        M.model(ids)
    torch.cuda.synchronize(); t_fwd = time.time() - t1
    rec = {"window": "队458", "kind": "firststep_cuda_path_check", "non_reading": True, "criterion_read": False,
           "call_order": "r337 Machine 新建 → mount_tokenizer → ids_of → cache_seq → 单次前向",
           "pins": PIN, "r337_sha16": P.RUN337_SHA16, "tokrec": tokrec,
           "has_tok_after_mount": hasattr(M, "tok"), "ids_shape": list(ids.shape),
           "cache_keys": sorted(M.CACHE.keys()), "num_hidden_layers": M.NL, "dev": M.dev,
           "t_machine_s": round(t_machine, 3), "t_fwd_s": round(t_fwd, 4),
           "peak_MiB": round(torch.cuda.max_memory_allocated() / 2 ** 20, 1),
           "kappa_star": sk.A9["kappa_star"], "gate_mult": sk.A9["gate_mult"], "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    with open(os.path.join(OUT, "firststep_rec.json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
    print(json.dumps(rec, ensure_ascii=False))
    rc = 0; note = "首步核达·非读数"
except BaseException as e:
    traceback.print_exc()
    with open(os.path.join(OUT, "run_log.txt"), "a", encoding="utf-8") as f:
        f.write("\n[首步核未捕获异常 rc=2]\n%s\n" % traceback.format_exc())
    note = "uncaught %s: %s" % (type(e).__name__, str(e)[:200])
wrc(rc, note)
sys.exit(rc)
