#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队429｜运行器修订共用补丁函数（鲍勃-实验分析师·纯案头 CPU 域·修订候选·生效采认归主控〔A.45〕·0 自宣生效）

[队429 增改·底本＝runner_patch393.py `5f6dbb7edecf3c67`（393 件 0 触）·以下 (a)(b)(c) 三类说明＝队393 原文逐字留档]
  (d) cp_interval 内存态改指：凡经本件取得的 r337 模块对象·其 load_skeleton() 返回的骨架模块在内存态把 cp_interval 改指
      stats_patch429.cp_interval429（下界反演正确式·`917c99f73dbcf3ea`）·骨架 295 文件 0 触·上界与骨架既有式同值·判据/阈值 0 改。
      调用方＝run_c2_cross429.py（直接引用本件）／393 系运行器（run_c1_validity393／run_c3_score393／run_c2_cross393）与
      C4 增段 run_c4_confirm394 经 run_via429.py 内存态改指（0 改原文件·出处见 provenance_429.json）。

三运行器修订件（run_c1_validity393／run_c2_cross393／run_c3_score393）同径引用·冻结生效件（371／378／379／382）与 r336 原件 0 触。

改动三类（供料注口径）：
  (a) mount_tokenizer＝`Machine` 新建后、首次 `cache_seq`／`ids_of` 之前挂载分词器·形制沿 r337 L575
      （r336 L563＋12 行偏移）＝`AutoTokenizer.from_pretrained(model_path, local_files_only=True)`·挂载前 model-sha16 对表·
      r337 底本 0 改（挂载位在修订运行器侧）。
      复验专用口 `--tokenizer-path`（仅 `--backend synthetic`）：以本地 tokenizer 件走 r337 L252 非 dry 分支同式
      （`self.tok(s, truncation=True, max_length=64, return_tensors="pt")`）·token id 仅在 tiny 径按 tiny 词表投影
      （`id % (V_tiny−1) + 1`·V_tiny＝97）以适配随机初始化 tiny 模型＝非读数·cuda 径 0 投影。
  (b) 出口件闭合＝未捕获异常路径同样写 `exit_rc.json`（returncode＋traceback 落 run_log.txt·非零 rc 退出）·
      段级 `running` 态随顶层出口一并闭合〔队352／队372 教训〕·子进程径同径（同一 main 出口段）。
  (c) repoint_336_to_337＝内存态把 371 模块对象的 `load_runner336`／`RUN336_SHA16` 改指 r337 件
      `8a5b57fc057e6d8f`（队392 生效采认件·d_ci_nct 修正）·371 文件 0 触·改指前核原钉＝`8050a367d4df27cf`。
判据/门值/κ*/gate_mult/容差/判死线/阈值/预算冻结规程 0 改。本地脚本名 0 与标准库同名。
"""
import hashlib
import importlib.util
import json
import os
import sys
import time
import types

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_ROOT = os.path.dirname(HERE)
BASE_ROOT = os.path.join(EXP_ROOT, "预注册修订_不遗憾_鲍勃_20261223")
RUN337_FILE = os.path.join(EXP_ROOT, "PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223", "run_pr_outlook337.py")
RUN337_SHA16 = "8a5b57fc057e6d8f"
R336_SHA16_ORIG = "8050a367d4df27cf"
RC_FAIL = 2
CI_KNOWN = {"n": 40, "t": 6.440546596217002, "ci": [0.6309003877844179, 1.3971013191282369]}
_ACTIVE = {"out": None}   # 段级 running 态登记（仅内存）
STATS429_FILE = os.path.join(HERE, "stats_patch429.py")   # [队429 (d)]
STATS429_SHA16 = "917c99f73dbcf3ea"
SKEL295_SHA16 = "eb72b753e5817f5e"


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def _load_runner337_base():
    """r337 件（只读·启动核指纹·漂移 rc=2）＝经 import 复用·Machine／paired_prod／d_ci_nct／digest／jdump。"""
    got = sha16(RUN337_FILE) if os.path.exists(RUN337_FILE) else None
    if got != RUN337_SHA16:
        fail("底本运行器(337)指纹漂移/缺位 %s!=%s（%s）" % (got, RUN337_SHA16, RUN337_FILE))
    spec = importlib.util.spec_from_file_location("runner337_readonly", RUN337_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _install_cp429(R337):
    """[队429 (d)] r337 模块对象（内存态）load_skeleton 包装→骨架模块 cp_interval 改指 cp_interval429·文件 0 触·幂等。"""
    if getattr(R337, "_cp429_installed", False):
        return R337
    got = sha16(STATS429_FILE) if os.path.exists(STATS429_FILE) else None
    if got != STATS429_SHA16:
        fail("stats_patch429 指纹漂移/缺位 %s!=%s" % (got, STATS429_SHA16))
    _s = importlib.util.spec_from_file_location("stats_patch429", STATS429_FILE)
    st = importlib.util.module_from_spec(_s); _s.loader.exec_module(st)
    orig = R337.load_skeleton

    def load_skeleton_cp429(_orig=orig, _st=st):
        sk = _orig()
        if not getattr(sk, "_cp429_installed", False):
            if not callable(getattr(sk, "cp_interval", None)) or getattr(sk, "SKEL_SHA16", None) == "NEVER":
                fail("骨架模块形态异常→0 改指")
            sk.cp_interval = _st.cp_interval429
            sk._cp429_installed = {"cp_interval": "cp_interval429（下界反演正确式）", "stats429_sha16": STATS429_SHA16,
                                   "skeleton_file_sha16": sha16(sk.__file__) if os.path.exists(sk.__file__) else None}
        return sk
    R337.load_skeleton = load_skeleton_cp429
    R337._cp429_installed = True
    return R337


def load_runner337():
    """[队429 (d)] =队393 原径取 r337 模块（只读·启动核指纹）＋内存态装 cp_interval429 改指。"""
    return _install_cp429(_load_runner337_base())


def repoint_336_to_337(R371):
    """(c) 371 模块对象（内存态）底本引用 r336→r337·改指前核原钉·371 文件 0 触。返回 r337 模块。"""
    if getattr(R371, "RUN336_SHA16", None) != R336_SHA16_ORIG or not callable(getattr(R371, "load_runner336", None)):
        fail("371 模块原钉与预期不符（RUN336_SHA16=%r）→0 改指" % (getattr(R371, "RUN336_SHA16", None),))
    R337 = load_runner337()
    R371.load_runner336 = load_runner337
    R371.RUN336_SHA16 = RUN337_SHA16
    return R337


def ci_known_value_check(R337):
    """C2 的 CI 位复验＝修订件 d_ci_nct 已知值（n=40·t=6.440546596217002）·不合 rc=2。"""
    ci = R337.d_ci_nct(CI_KNOWN["n"], CI_KNOWN["t"])
    ok = bool(abs(ci[0] - CI_KNOWN["ci"][0]) < 1e-9 and abs(ci[1] - CI_KNOWN["ci"][1]) < 1e-9 and ci[0] < ci[1])
    if not ok:
        fail("CI 区间已知值不合 %r（应 %r）" % (ci, CI_KNOWN["ci"]))
    return {"n": CI_KNOWN["n"], "t": CI_KNOWN["t"], "ci95": list(ci), "ok": ok}


def mount_tokenizer(M, a, tokenizer_path=""):
    """(a) 分词器挂载（Machine 新建后·首次 cache_seq／ids_of 之前）。返回登记记录。"""
    if a.backend != "synthetic":
        if tokenizer_path:
            fail("--tokenizer-path 仅限 synthetic 复验口·cuda 径分词器取自 --model-path")
        if M.dry:
            fail("cuda 径 Machine.dry 为真＝后端口径异常")
        # 挂载前 model-sha16 对表（与 r337 Machine.__init__ L211–214 同式·独立复核）
        mf = sorted(f for f in os.listdir(a.model_path) if f.endswith(".safetensors"))
        got = {f: sha16(os.path.join(a.model_path, f)) for f in mf}
        if a.model_sha16 not in got.values():
            fail("挂载前底座权重指纹漂移/缺位 %s" % got)
        from transformers import AutoTokenizer
        M.tok = AutoTokenizer.from_pretrained(a.model_path, local_files_only=True)   # 形制沿 r337 L575
        return {"mode": "cuda_model_path", "form": "AutoTokenizer.from_pretrained(model_path, local_files_only=True)",
                "model_sha16_matched": a.model_sha16, "ids_projection": None}
    if not tokenizer_path:
        return {"mode": "synthetic_char_hash_stub", "form": "r337 ids_of dry 分支（ord(c)%96+1·[:60]）＝合成文本旁路径·非复验依据",
                "model_sha16_matched": None, "ids_projection": None}
    if not os.path.isdir(tokenizer_path):
        fail("--tokenizer-path 目录缺位 %s" % tokenizer_path)
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(tokenizer_path, local_files_only=True)
    v_tiny = int(M.model.get_input_embeddings().weight.shape[0])
    M.tok = tok

    def ids_of_real(self, s, _tok=tok, _v=v_tiny):
        raw = _tok(s, truncation=True, max_length=64, return_tensors="pt").input_ids    # r337 L252 非 dry 分支同式
        return (raw % (_v - 1) + 1).to(self.dev)                                          # tiny 词表投影（tiny 径专用·非读数）
    M.ids_of = types.MethodType(ids_of_real, M)
    return {"mode": "synthetic_real_tokenizer_path", "form": "self.tok(s, truncation=True, max_length=64, return_tensors='pt')〔r337 L252 同式〕",
            "tokenizer_path": os.path.abspath(tokenizer_path),
            "tokenizer_files_sha16": {f: sha16(os.path.join(tokenizer_path, f)) for f in sorted(os.listdir(tokenizer_path))},
            "v_tiny": v_tiny, "ids_projection": "id % (v_tiny-1) + 1（tiny 径专用·适配随机初始化 tiny 词表·非读数）",
            "model_sha16_matched": None}


# ---- (b) 出口件闭合 ----
def note_running(out):
    """write_rc(out,'running') 时登记段级出口目录（仅内存）。"""
    if out:
        _ACTIVE["out"] = out


def close_stale_running(rc, note):
    """顶层出口闭合时·段级 exit_rc.json 若仍停在 running＝一并闭合（返回被闭合目录列表）。"""
    out = _ACTIVE["out"]
    if not out:
        return []
    p = os.path.join(out, "exit_rc.json")
    closed = []
    try:
        if os.path.exists(p) and json.load(open(p, encoding="utf-8")).get("rc") == "running":
            with open(p, "w", encoding="utf-8") as f:
                json.dump({"rc": rc, "note": "段级出口由顶层出口段闭合：%s" % note, "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, f, ensure_ascii=False)
            closed.append(out)
    except (OSError, ValueError):
        pass
    _ACTIVE["out"] = None
    return closed


def handle_uncaught(a_out, log_name, e, rc_interrupt=130):
    """未捕获异常出口段（main 内 except 分支调用）：traceback 落 run_log.txt→返回 (rc, note)。"""
    import traceback
    tb = traceback.format_exc()
    traceback.print_exc()
    rc = rc_interrupt if isinstance(e, KeyboardInterrupt) else RC_FAIL
    note = "interrupted（KeyboardInterrupt）" if isinstance(e, KeyboardInterrupt) else "uncaught %s: %s" % (type(e).__name__, str(e)[:200])
    if a_out:
        os.makedirs(a_out, exist_ok=True)
        with open(os.path.join(a_out, log_name), "a", encoding="utf-8") as f:
            f.write("\n[队393 出口段·未捕获异常 rc=%d]\n%s\n" % (rc, tb))
    return rc, note
