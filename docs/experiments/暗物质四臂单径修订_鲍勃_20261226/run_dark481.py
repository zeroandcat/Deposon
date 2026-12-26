#!/usr/bin/env python3
"""
[队481 增列·run_dark481.py — 运行器单径入口修订件（底本＝生效底本 run_dark474.py `c58fecea528f46e8` 逐字复制后增列·候选态·未生效·生效采认归主控〔A.45〕）
增列仅限＝CLI `--path-mode {paired,random-only}`（默认 paired）・random-only 段出口形制・tiny 套件增列随机径场景・pins 默认指向 prereg_land481.json・本注。
random-only＝每对仅跑随机径臂（诱导径 0 进 0 调用生成器诱导分支＝R4 guard 不触）・n×g 对数/seed/r_grid/L_formal/阈值 tau_jump·delta/F3 n_perm 逐位 0 改・
出口仅随机径描述统计（mean_d／frac_jump 分布＋B1 行数）・诱导−随机对比字段与 F1/F3 置换位＝random-only 不可列置 null・0 编造。
paired 模式代码径与底本逐字一致（回归＝出口逐字段对表）。其余头注以下＝底本 run_dark474 原文逐字承。]

run_dark474.py — 队474 暗物质四臂机面成包运行器（底本＝生效底本 run_dark467.py `94838840f9ad0dfe` 另立·候选态·未生效·生效采认归主控〔A.45〕）
队474 相对 467 的变更仅限＝pins 默认指向 prereg_land474.json（interface_I1_I2.L_formal=20 落值·真源＝回执_主控_队467验收 §二.2）・chain-id 默认值 dark474・本文件头注释；
统计口径/判据/账面核函数/门序 0 改（467 头注以下逐字承）。L_formal 门之后仍有 R4 未钉 guard（诱导径·PI 释义位〔A.47〕）＝门序如实。

纯案头 CPU 域编制·0 SSH 0 点火 0 上盘 0 下载 0 卡时。协议钉定真源＝同目录 接口协议钉定_I1_I2_队467_20261225.md（I-1／I-2）。
相对 425 的变更（仅机面接口实装·统计口径/判据/阈值/账面核函数 0 改）：
  I-1  机面模式单位 token 序列＝后端词表候选池（去特殊 token）按 rng=random.Random("tok|<seed>") 无放回抽 L 个 id 并升序＝确定性可复现；
       同 seed 块内各 r 点与两径共用同一序列；与随机径选单位流 random.Random(seed) 不同命名空间。
  I-2  v_i＝E[y_i]（R5 甲-1 字面承 prereg R5_supplement：v_i=E[token_id(u_i)]·u_i＝生成序列第 i 位单位）；y＝模型对 ctx 贪心生成 L 个 token；
       ctx＝遮蔽暗态单位后的可见单位输入 token id 序列（顺序保持·0 附加特殊 token）。两径 ctx 不同→y 不同→Δ 可非零。
       生成 token 数 ≠ L（EOS 提前）→该跑 fail-loud rc7（0 补位）。
  机面锚核＝tokenizer.json／model.safetensors sha16・词表长・嵌入矩阵形状对表 prereg interface_I1_I2.machine_anchor·不符即 rc7（真机后端）。
  后端＝`--backend auto`（transformers 真机）或 `--backend stub:<path>`（本机冒烟夹具·仅配 --smoke）；L_formal 未钉→机面正式跑 rc7（--smoke 例外）。
统计件＝生效域 stats425.py `7c669d0ca82b08bf`（只读加载·指纹核）；账面/核函数＝队412 增段件 `55a9ba3c39cd5eef`（只读·指纹核）。
rc＝0 成功／7 fail-loud（RegError・R4Unpinned・机面锚不符・后端缺位・篡改链断）／1 未预期异常。
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import random
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER_REL = os.path.join("..", "暗物质预注册成包_鲍勃_20261225", "dark_reg412_ledger.py")
LEDGER_SHA16 = "55a9ba3c39cd5eef"
STATS_REL = os.path.join("..", "暗物质四臂复核落地_鲍勃_20261225", "stats425.py")
STATS_SHA16 = "7c669d0ca82b08bf"
PINS_DEFAULT = os.path.join(HERE, "prereg_land481.json")
RC_OK, RC_FAIL, RC_UNEXPECTED = 0, 7, 1
sg = None                                   # signal_gen467 模块位（cmd_run 载入）
L_MIN = 20                                   # 回执 §三.2：L 须 ≥20（最小点 k≥2）否则该跑 fail-loud 停
NEED = ("n", "base_seed", "seed_rule", "r_grid", "L_min", "tau_jump", "delta", "jump_form", "step_unit", "rounding", "sampler",
        "f1_stat", "trend_stat", "f3_stat", "R5")                                   # 机械门③〔§二.8〕：全字段非空定值
F3_NEED = ("method", "n_perm", "perm_seed")         # 置换法与种子〔§二.4/§二.8 ③〕


def sha16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]


def sha16_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def load_module(name, path, expect_sha16):
    """只读加载·指纹不符即停（fail-loud）。"""
    got = sha16(path)
    if got != expect_sha16:
        raise RuntimeError("加载件指纹不符 %s（期望 %s·实得 %s）" % (os.path.basename(path), expect_sha16, got))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_reg():
    """加载队412 增段件（只读）·指纹不符即停。"""
    return load_module("dark_reg412_ledger", os.path.normpath(os.path.join(HERE, LEDGER_REL)), LEDGER_SHA16)


def load_backend(spec_str, model_dir, reg):
    """机面后端加载：auto＝transformers 真机；stub:<path>＝冒烟夹具。缺位→RegError（调用方同一 reg 实例·转 rc7）。"""
    if not spec_str:
        raise reg.RegError("machine 模式须给 --backend auto|stub:<path>（后端缺位·拒进）")
    if spec_str.startswith("stub:"):
        path = spec_str[len("stub:"):]
        return load_module("stub_dark_backend467", os.path.abspath(path), sha16(path)), "stub"
    if spec_str != "auto":
        raise reg.RegError("未知后端 %r" % spec_str)
    if not model_dir:
        raise reg.RegError("machine 模式 auto 后端须给 --model-dir")
    return RealBackend(model_dir), "auto"


class RealBackend(object):
    """真机后端（机上行使·本窗未实跑）：Qwen3-0.6B tokenizer＋输入嵌入矩阵行查表＋贪心生成。"""

    def __init__(self, model_dir):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        self.torch, self.dir = torch, model_dir
        self.tk = AutoTokenizer.from_pretrained(model_dir)
        self.md = AutoModelForCausalLM.from_pretrained(model_dir, dtype=torch.float32)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.md = self.md.to(self.device).eval()
        self.E = self.md.get_input_embeddings()
        import transformers
        self.versions = {"backend": "auto", "torch": torch.__version__, "transformers": transformers.__version__,
                         "device": self.device, "dtype": "float32", "model_dir": model_dir,
                         "files": {f: sha16(os.path.join(model_dir, f)) for f in ("tokenizer.json", "model.safetensors")},
                         "vocab_size_tok": len(self.tk), "emb_shape": list(self.E.weight.shape)}

    def vocab_pool(self):
        special = set(self.tk.all_special_ids)
        return [i for i in range(len(self.tk)) if i not in special]

    def generate(self, ctx_ids, n_new):
        t = self.torch
        x = t.tensor([ctx_ids], device=self.device)
        att = t.ones_like(x)
        with t.no_grad():
            out = self.md.generate(x, attention_mask=att, max_new_tokens=n_new, do_sample=False, num_beams=1)
        return [int(v) for v in out[0, x.shape[1]:]]

    def embed_rows(self, ids):
        with self.torch.no_grad():
            return [[float(v) for v in row] for row in self.E.weight[self.torch.tensor(ids, device=self.device)].cpu()]


def pins_missing(pins):
    """机械门③：NEED 全字段非空定值（顶层）＋F3 置换法/次数/种子（嵌套一层）·任一缺即列名。"""
    miss = [k for k in NEED if pins.get(k) in (None, "", [])]
    f3 = pins.get("f3_stat")
    if not isinstance(f3, dict):
        miss.append("f3_stat")
    else:
        miss += ["f3_stat.%s" % k for k in F3_NEED if f3.get(k) in (None, "")]
    return miss


def write_prereg(led, reg, pair_id, pins, ts):
    """prereg 行（链内首行）：机械门③ 全字段非空定值核·任一缺即拒落账 rc7·全量钉定键随 pins 落账。"""
    miss = pins_missing(pins)
    if miss:
        raise reg.RegError("prereg pins missing (0 预填·不得跑): %s" % miss)
    if pins["step_unit"] != "序列内 token 位置":
        raise reg.RegError("prereg.step_unit != 采认草案钉甲「序列内 token 位置」")
    return led.append("prereg", dict({"pair_id": pair_id, "ts": ts}, **{k: pins[k] for k in NEED}))


def a_d2_integer_authority(led, reg, run_id, units, k):
    """机械门④〔§二.6/§二.8〕：A-D2 权威判＝整数。"""
    wr = [r for r in led.rows("state_write") if r["run_id"] == run_id]
    if len(wr) != 1:
        raise reg.RegError("A-D2 整数权威判：state_write 行数 != 1")
    states = reg.replay_state(led, run_id, units)
    ids = wr[0]["unit_ids"]
    dark = int(sum(1 for s in states.values() if s == "暗物质态"))
    if not (dark == int(k) == len(ids) == len(set(ids)) and int(wr[0]["k"]) == int(k)):
        raise reg.RegError("A-D2 整数权威判：暗态数 %d != k %d（或 unit_ids 数/重复不合）" % (dark, int(k)))
    return {"N": len(units), "k": int(k), "dark_count": dark, "authority": "integer", "tolerance": 0}


def guard_run_ledger(path, restart_auth):
    """承形：上次未完成/非零退出→blocked 事件＋拒跑（显式授权除外）。"""
    ev = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()] if os.path.exists(path) else []
    starts = [e for e in ev if e["event"] == "start"]
    exits = [e for e in ev if e["event"] == "exit"]
    if len(starts) > len(exits) or (exits and exits[-1]["status"] != "done"):
        if not restart_auth:
            with open(path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"event": "blocked", "ts": now(), "runner_sha16": sha16(os.path.abspath(__file__))}) + "\n")
            raise RuntimeError("D2 守卫：上次运行未完成/非零退出·须显式授权重跑")


def machine_anchor_check(reg, be, iface):
    """I-1 机内锚核：真机后端文件指纹/词表长/嵌入形状须与 prereg 钉定锚逐一相等（队415 首步登记值）·不符 rc7。"""
    anchor = iface.get("machine_anchor")
    if not anchor:
        raise reg.RegError("prereg interface_I1_I2.machine_anchor 缺位·机面锚无从核")
    v, bad = be.versions, []
    for f, want in anchor["files"].items():
        if v["files"].get(f) != want:
            bad.append("file:%s" % f)
    if v["vocab_size_tok"] != anchor["vocab_size_tok"]:
        bad.append("vocab_size_tok")
    if v["emb_shape"] != anchor["emb_shape"]:
        bad.append("emb_shape")
    if bad:
        raise reg.RegError("机面锚不符（队415 登记值对表失败）：%s" % bad)
    return {"anchor_ok": True, "anchor_bad": []}


def sample_tokens(be, reg, seed, L):
    """I-1：单位 token 序列＝候选池按 Random("tok|<seed>") 无放回抽 L 个 id 升序（确定性可复现）。"""
    pool = be.vocab_pool()
    if len(pool) < L:
        raise reg.RegError("I-1：词表候选池 %d < L=%d" % (len(pool), L))
    return sorted(random.Random("tok|%d" % seed).sample(pool, L)), len(pool)


def generation_step(mode, run_id, tokens, dark_set, units, be, L):
    """生成步。返回 (ctx_units, ctx_token_ids, 生成 token ids)。tiny＝CPU 合成（上下文＝可见单位·生成位＝输入 token 占位·仅验路径）；
    machine＝后端对 ctx 贪心生成 L 个 token（I-2）·生成数 ≠ L 即 fail-loud。"""
    ctx_units = [u for u, t in zip(units, tokens) if u not in dark_set]          # 上下文＝可见单位·暗态单位被遮蔽
    ctx_ids = [t for u, t in zip(units, tokens) if u not in dark_set]
    if mode != "machine":
        return ctx_units, ctx_ids, list(tokens)
    y = be.generate(ctx_ids, L)
    if len(y) != L:
        raise RegErrorHolder["reg"]("I-2：生成 token 数 %d ≠ L=%d（EOS 提前·0 补位）" % (len(y), L))
    return ctx_units, ctx_ids, y


RegErrorHolder = {"reg": None}


def embed_rows_lookup(mode, gen_ids, seed, tag, be, inject):
    """R5 甲-1：v_i＝E[y_i]（输入嵌入矩阵行查表）。tiny＝合成向量（非取值主张）。负例注入（仅验证）＝零范数／NaN／步数 0。"""
    if mode != "machine":
        rng = random.Random("%s|%s" % (seed, tag))
        vecs = [[rng.gauss(0, 1) for _ in range(8)] for _ in gen_ids]
    else:
        vecs = be.embed_rows(gen_ids)
    if inject == "bad-vec-zero":
        vecs = [[0.0] * len(vecs[0])] + vecs[1:]
    elif inject == "bad-vec-nan":
        vecs = [[float("nan")] * len(vecs[0])] + vecs[1:]
    elif inject == "bad-vec-steps0":
        vecs = vecs[:1]
    return vecs


def step_distances(vecs):
    """臂 C：d_i=1−cos(v_i,v_{i+1})·C-D2 核（非有限值／步数 0／零范数→fail-loud）。"""
    ds = []
    for a, b in zip(vecs, vecs[1:]):
        na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(x * x for x in b))
        if na == 0 or nb == 0:
            raise ValueError("C-D2：零范数向量")
        cos = sum(x * y for x, y in zip(a, b)) / (na * nb)
        ds.append(1.0 - cos)
    if not ds or not all(math.isfinite(d) for d in ds):
        raise ValueError("C-D2：步数 0 或非有限值")
    return ds


def run_pair(led, reg, sg, pair_id, seed, r_set, L, pins, mode, signal_real=False, be=None, smoke=False, inject="none", path_mode="paired"):
    if path_mode not in ("paired", "random-only"):
        raise reg.RegError("未知 path_mode %r" % path_mode)
    units = ["pos:%d" % i for i in range(L)]                   # F-07：单位＝序列内 token 位置
    if L < L_MIN:
        raise reg.RegError("L=%d < %d：输入序列长不足（最小点 k≥2 约束）·该跑 fail-loud 停" % (L, L_MIN))
    if mode == "machine":
        tokens, pool_n = sample_tokens(be, reg, seed, L)       # I-1
    else:
        tokens, pool_n = list(range(L)), None                  # tiny 占位序列（仅验路径）
    k = reg.k_of(r_set, L)
    if not (k >= 2 and 0 < k < L):                               # 机械门①〔§二.8〕：N=L・k≥2・0<k<N
        raise reg.RegError("机械门①：k=%d 不满足 k≥2 ∧ 0<k<N（N=%d）·该跑 fail-loud 停" % (k, L))
    ts, out, iface = now(), {}, {"token_pool_n": pool_n, "token_ids_sha16": sha16_text(json.dumps(tokens)),
                                 "token_ids_first5": tokens[:5], "gen_len": L}
    for rule in (("random",) if path_mode == "random-only" else ("random", "induced")):   # 队481：random-only 仅随机径臂
        run_id = "%s-%s" % (pair_id, rule)
        reg.init_scope(led, run_id, pair_id, units, ts)
        if rule == "random":
            sel, sampler = reg.select_random(units, k, seed)
            evidence = {"sampler": sampler, "seed": seed}
        else:
            sel, evidence = sg.select_induced(units, k, evidence_source(pins), r_set,
                                              dryrun=((mode == "tiny" and not signal_real) or smoke),
                                              seed=(("syn-ind|%d" % seed) if smoke else seed))   # 冒烟夹具：合成诱导选取另起命名空间（使两径 ctx 可不同＝验 I-2 数据流非退化·非取值主张）
        reg.write_state(led, run_id, pair_id, units, k, r_set, {"rule": rule, "units": sel, "evidence": evidence}, ts)
        ctx_units, ctx_ids, gen_ids = generation_step(mode, run_id, tokens, set(sel), units, be, L)
        states = reg.replay_state(led, run_id, units)
        reg.access_scan(led, run_id, 1, ctx_units, states)
        a = reg.check_arm_a(led, run_id, units)
        b1 = reg.check_b1(led, run_id)
        if not b1["b1_ok"]:
            raise reg.RegError("B-D1 遮蔽未成立：dark_access=%d" % b1["dark_access"])
        a_int = a_d2_integer_authority(led, reg, run_id, units, k)   # 机械门④ 整数权威判
        d = step_distances(embed_rows_lookup(mode, gen_ids, seed, rule, be, inject))
        iface[rule] = {"ctx_len": len(ctx_ids), "ctx_ids_sha16": sha16_text(json.dumps(ctx_ids)),
                       "gen_ids_sha16": sha16_text(json.dumps(gen_ids)), "gen_ids_first5": gen_ids[:5]}
        out[rule] = {"run_id": run_id, "k": k, "r_count": a["r_count"], "a_d2_integer": a_int, "dark_access": b1["dark_access"],
                     "mean_d": sum(d) / len(d), "frac_jump": sum(1 for x in d if x > pins["tau_jump"]) / float(len(d))}
    if path_mode == "random-only":                             # 队481：诱导径 0 进·对比位不可列置 null
        iface["delta_mean_d_ind_minus_rand"] = None
        return {"pair_id": pair_id, "seed": seed, "r_set": r_set, "L": L, "path_mode": path_mode,
                "pair_ok": None, "rand_ok": True, "iface": iface, "random": out["random"], "induced": None}
    reg.check_pair(led, out["random"]["run_id"], out["induced"]["run_id"])
    iface["delta_mean_d_ind_minus_rand"] = out["induced"]["mean_d"] - out["random"]["mean_d"]
    return {"pair_id": pair_id, "seed": seed, "r_set": r_set, "L": L, "path_mode": path_mode, "pair_ok": True, "iface": iface, **out}


def evidence_source(pins):
    src = pins.get("signal_source_tiny")
    if src not in sg.SIGNAL_SOURCES:
        raise ValueError("signal_source_tiny 不属三读")
    return src


def cmd_run(ap):
    out = os.path.abspath(ap.out)
    os.makedirs(out, exist_ok=True)
    reg = load_reg()
    RegErrorHolder["reg"] = reg.RegError
    global sg
    spec = importlib.util.spec_from_file_location("signal_gen467", os.path.join(HERE, "signal_gen467.py"))
    sg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sg)
    rl = os.path.join(out, "run_ledger.jsonl")
    try:
        guard_run_ledger(rl, ap.restart_auth)
    except RuntimeError as e:                                 # D2 守卫＝fail-loud rc7
        print(json.dumps({"rc": RC_FAIL, "status": "blocked", "reason": "RuntimeError: %s" % str(e)[:200]}, ensure_ascii=False))
        return RC_FAIL
    run_id = "%s-%d" % (now(), os.getpid())
    with open(rl, "a", encoding="utf-8") as f:
        f.write(json.dumps({"event": "start", "run_id": run_id, "ts": now(), "runner_sha16": sha16(os.path.abspath(__file__)),
                            "mode": ap.mode, "dryrun": ap.mode == "tiny", "smoke": ap.smoke, "path_mode": ap.path_mode}) + "\n")
    status, msg = "done", None
    try:
        if ap.smoke and not (ap.mode == "machine" and ap.backend.startswith("stub:")):
            raise reg.RegError("--smoke 仅限 --mode machine＋stub 后端（冒烟夹具）")
        pins = json.load(open(ap.pins, encoding="utf-8"))
        if ap.inject == "missing-pins":
            pins = dict(pins, tau_jump=None)
        if ap.inject == "missing-perm-seed":                      # 机械门③负例：蒙特卡洛置换种子置空
            pins = dict(pins, f3_stat=dict(pins["f3_stat"], perm_seed=None))
        if ap.inject == "bad-signal-source":                      # B-D4 缺登
            pins = dict(pins, signal_source_tiny="unregistered_source")
        led = reg.Ledger(os.path.join(out, "reg_ledger.jsonl"), chain_id=ap.chain_id)
        led.recover()
        if ap.inject == "tamper":                              # 先落一链→改一行→重验链
            write_prereg(led, reg, "p0", pins, now())
            p = led.path
            lines = open(p, encoding="utf-8").read().splitlines()
            row = json.loads(lines[0]); row["delta"] = 0.99
            open(p, "w", encoding="utf-8").write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")
            reg.Ledger(p, chain_id=ap.chain_id).recover()
        led = reg.Ledger(os.path.join(out, "reg_ledger.jsonl"), chain_id=ap.chain_id)
        led.recover()
        rows = led.rows()
        if not rows:
            write_prereg(led, reg, "chain", pins, now())        # 每链 1 行·链首
        reg.check_prereg_first(led)
        be, backend_name, anchor = None, "none", None
        if ap.mode == "machine":
            iface = pins.get("interface_I1_I2") or {}
            be, backend_name = load_backend(ap.backend, ap.model_dir, reg)
            if backend_name == "auto":
                anchor = machine_anchor_check(reg, be, iface)    # 机面锚核（队415 登记值对表）
            if not ap.smoke and iface.get("L_formal") in (None, "", []):
                raise reg.RegError("prereg interface_I1_I2.L_formal 未钉·机面正式跑拒进（[修订] 候选归主控）")
            if not ap.smoke and ap.L != iface.get("L_formal"):
                raise reg.RegError("--L=%d ≠ prereg L_formal=%r" % (ap.L, iface.get("L_formal")))
        r_grid = [float(x) for x in ap.r_grid.split(",")]
        per_seed, t0 = [], time.time()
        for i in range(ap.n_seeds):
            seed = ap.base_seed + i                            # F-05：连续整数
            blk = [run_pair(led, reg, sg, "s%d_r%02d" % (seed, int(round(r * 100))), seed, r, ap.L, pins, ap.mode,
                            ap.signal_real, be, ap.smoke, ap.inject if ap.mode == "machine" else "none",
                            ap.path_mode) for r in r_grid]   # U-3 乙
            per_seed.append({"seed": seed, "path_mode": ap.path_mode, "pairs": blk})
            json.dump(per_seed, open(os.path.join(out, "per_seed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        st = load_module("stats425", os.path.normpath(os.path.join(HERE, STATS_REL)), STATS_SHA16)
        n_req, g_req = int(pins["n"]), len(pins["r_grid"])     # 完整性规则〔§二.3〕
        complete = (len(per_seed) == n_req and len(r_grid) == g_req
                    and all(len(s["pairs"]) == g_req and all(p.get("pair_ok") is True for p in s["pairs"]) for s in per_seed))
        if ap.path_mode == "random-only":                      # 队481：仅随机径描述统计·0 对比推断
            rand_runs = [p["random"] for s_ in per_seed for p in s_["pairs"]]
            rand_ok = [p for s_ in per_seed for p in s_["pairs"] if p.get("rand_ok") is True]
            complete = (len(per_seed) == n_req and len(r_grid) == g_req and len(rand_ok) == n_req * g_req)
            per_r = []
            for j, r in enumerate(r_grid):
                md = [s_["pairs"][j]["random"]["mean_d"] for s_ in per_seed]
                fj = [s_["pairs"][j]["random"]["frac_jump"] for s_ in per_seed]
                per_r.append({"r": r, "n": len(md), "mean_d_mean": sum(md) / len(md), "mean_d_min": min(md), "mean_d_max": max(md),
                              "frac_jump_mean": sum(fj) / len(fj), "frac_jump_min": min(fj), "frac_jump_max": max(fj)})
            stats = {"path_mode": "random-only",
                     "completeness": {"complete": complete, "n": len(per_seed), "g": len(r_grid), "n_required": n_req, "g_required": g_req,
                                      "arms": "random-only（诱导径 0 进）"},
                     "F1": None, "F3": None,
                     "F1_note": "random-only 不可列（诱导−随机对比无诱导臂）＝如实置 null·非读数",
                     "F3_note": "random-only 段口径＝仅随机径描述统计·0 对比推断（分段执行节）＝置换位不可列置 null·非读数",
                     "random_only_descriptive": {"per_r": per_r, "rand_runs": len(rand_runs), "rand_ok": len(rand_ok),
                                                "b1_rows": len(rand_runs), "dark_access_total": sum(x["dark_access"] for x in rand_runs)},
                     "death_line_table": {"F1": None, "F3": None, "raw_counts": {
                         "rand_runs": len(rand_runs), "rand_ok": len(rand_ok),
                         "jump_steps_total": sum(int(round(x["frac_jump"] * (ap.L - 1))) for x in rand_runs),
                         "steps_total": len(rand_runs) * (ap.L - 1)}}}
        else:
            dbar = [sum(p["induced"]["mean_d"] - p["random"]["mean_d"] for p in s["pairs"]) / float(len(r_grid)) for s in per_seed]   # 诱导−随机・等权
            stats = {"completeness": {"complete": complete, "n": len(per_seed), "g": len(r_grid), "n_required": n_req, "g_required": g_req},
                     "F1": st.f1_equiv(dbar, pins["delta"], complete=complete, n_required=n_req, g_required=g_req)}
            f3 = {k_: v for k_, v in pins["f3_stat"].items() if k_ in ("alpha", "method", "n_perm", "n_perm_min", "perm_seed")}
            stats["F3"] = st.f3_perm(r_grid, [[p["random"]["frac_jump"] for p in s["pairs"]] for s in per_seed], complete=complete,
                                     n_required=n_req, g_required=g_req, **f3)
        stats["path_mode"] = ap.path_mode
        stats["F2"] = "弃用（回执_主控_队412验收 §三.2 沿·队414 回执未改）"
        if ap.mode == "tiny":
            stats["_status"] = "tiny 合成读数·仅验代码路径·非取值主张·未生效"
        elif ap.smoke:
            stats["_status"] = "stub 冒烟读数·仅验机面代码路径·非机面读数·非取值主张·未生效"
        else:
            stats["_status"] = "机面读数"
        stats["backend"] = {"name": backend_name, "anchor": anchor, "versions": be.versions if be is not None else None}
        stats["wall_s"] = round(time.time() - t0, 3)
        json.dump(stats, open(os.path.join(out, "stats.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    except (reg.RegError, sg.R4Unpinned, RuntimeError, ValueError) as e:
        status, msg = "aborted", "%s: %s" % (type(e).__name__, str(e)[:200])
    with open(rl, "a", encoding="utf-8") as f:
        f.write(json.dumps({"event": "exit", "run_id": run_id, "ts": now(), "status": status, "reason": msg}) + "\n")
    print(json.dumps({"rc": RC_OK if status == "done" else RC_FAIL, "status": status, "reason": msg}, ensure_ascii=False))
    return RC_OK if status == "done" else RC_FAIL


def cmd_tiny(ap):
    """tiny 全径干跑编排：逐场景子进程实跑·rc 实读。S7 族＝机面路径（stub 夹具冒烟＋负例）。"""
    base = os.path.abspath(ap.out)
    me, py = os.path.abspath(__file__), sys.executable
    stub = ["--mode", "machine", "--backend", "stub:%s" % os.path.abspath(ap.stub)]
    sc = [("S1", "全径 n=3×g=2×两径（合成·L=20）＝完整性未达→F1/F3 仅诊断", ["--n-seeds", "3", "--r-grid", "0.10,0.20"]),
          ("S1b", "全径 n=20×g=5×两径（合成）＝完整性达→F1/F3 确认性出口形制（合成读数非主张）", ["--n-seeds", "20", "--r-grid", "0.10,0.20,0.30,0.40,0.50"]),
          ("S2", "负例·缺钉（tau_jump 置 None）", ["--n-seeds", "1", "--r-grid", "0.10", "--inject", "missing-pins"]),
          ("S3", "负例·L<20（L=15）", ["--n-seeds", "1", "--r-grid", "0.10", "--L", "15"]),
          ("S4", "负例·篡改链（改 delta 后重验链）", ["--n-seeds", "1", "--r-grid", "0.10", "--inject", "tamper"]),
          ("S5", "负例·诱导径真实信号（R4 未钉→R4_UNPINNED 拒进）", ["--n-seeds", "1", "--r-grid", "0.10", "--signal-real"]),
          ("S6", "负例·上次非零退出未授权重跑（D2 守卫）", ["--n-seeds", "1", "--r-grid", "0.10", "--reuse", "S3"]),
          ("S8", "负例·机械门① k<2（L=20・r=0.05→k=1）", ["--n-seeds", "1", "--r-grid", "0.05"]),
          ("S9", "负例·机械门① k=N（L=20・r=1.0→k=20）", ["--n-seeds", "1", "--r-grid", "1.0"]),
          ("S10", "负例·机械门③ 置换种子置空（perm_seed=None）", ["--n-seeds", "1", "--r-grid", "0.10", "--inject", "missing-perm-seed"]),
          ("S11", "负例·B-D4 signal_source 缺登（代码路径）", ["--n-seeds", "1", "--r-grid", "0.10", "--inject", "bad-signal-source"]),
          ("S7", "负例·机面模式后端缺位→拒进", ["--n-seeds", "1", "--r-grid", "0.10", "--mode", "machine"]),
          ("S7b", "负例·机面 stub 非冒烟·prereg L_formal 未钉→拒进", ["--n-seeds", "1", "--r-grid", "0.10"] + stub),
          ("S7f", "负例·机面 stub 非冒烟·L_formal 置 20 的夹具 pins→诱导径 R4 未钉 R4_UNPINNED 拒进", ["--n-seeds", "1", "--r-grid", "0.10", "--pins", os.path.join(base, "_pins_L20.json")] + stub),
          ("S7c", "负例·机面冒烟负例·零范数向量", ["--n-seeds", "1", "--r-grid", "0.10", "--smoke", "--inject", "bad-vec-zero"] + stub),
          ("S7d", "负例·机面冒烟负例·NaN 向量", ["--n-seeds", "1", "--r-grid", "0.10", "--smoke", "--inject", "bad-vec-nan"] + stub),
          ("S7e", "负例·机面冒烟负例·步数 0", ["--n-seeds", "1", "--r-grid", "0.10", "--smoke", "--inject", "bad-vec-steps0"] + stub),
          ("M1", "机面冒烟·stub 后端端到端 n=2×g=2×两径 rc0（非机面读数）", ["--n-seeds", "2", "--r-grid", "0.10,0.30", "--smoke"] + stub),
          ("M2", "机面冒烟·负例·--smoke 配 tiny 模式→拒进", ["--n-seeds", "1", "--r-grid", "0.10", "--smoke"]),
          ("R1", "队481·random-only n=3×g=1（合成·L=20）rc0＝仅随机径统计字段·F1/F3 null", ["--n-seeds", "3", "--r-grid", "0.10", "--path-mode", "random-only"]),
          ("R2", "队481·random-only n=20×g=5（合成）rc0＝完整性达·描述统计出口形制（合成读数非主张）", ["--n-seeds", "20", "--r-grid", "0.10,0.20,0.30,0.40,0.50", "--path-mode", "random-only"]),
          ("R3", "队481·负例·random-only 缺钉（tau_jump 置 None）", ["--n-seeds", "1", "--r-grid", "0.10", "--path-mode", "random-only", "--inject", "missing-pins"]),
          ("R4", "队481·负例·random-only 置换种子置空", ["--n-seeds", "1", "--r-grid", "0.10", "--path-mode", "random-only", "--inject", "missing-perm-seed"]),
          ("R5", "队481·负例·random-only 篡改链", ["--n-seeds", "1", "--r-grid", "0.10", "--path-mode", "random-only", "--inject", "tamper"]),
          ("R6", "队481·负例·random-only L<20（L=15）", ["--n-seeds", "1", "--r-grid", "0.10", "--path-mode", "random-only", "--L", "15"]),
          ("R7", "队481·续跑·上次非零退出未授权重跑（D2 守卫拒）", ["--n-seeds", "1", "--r-grid", "0.10", "--path-mode", "random-only", "--reuse", "R6"]),
          ("R8", "队481·续跑·显式授权重跑→账本 recover rc0", ["--n-seeds", "1", "--r-grid", "0.10", "--path-mode", "random-only", "--restart-auth", "yes", "--reuse", "R6"])]
    os.makedirs(base, exist_ok=True)
    pL = json.load(open(ap.pins, encoding="utf-8"))
    pL["interface_I1_I2"] = dict(pL["interface_I1_I2"], L_formal=20)   # 冒烟夹具（非钉定·非生效）
    json.dump(pL, open(os.path.join(base, "_pins_L20.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    res, t0 = [], time.time()
    for tag, desc, extra in sc:
        d = os.path.join(base, "_%s" % tag.lower()) if "--reuse" not in extra else os.path.join(base, "_" + extra[extra.index("--reuse") + 1].lower())
        p = subprocess.run([py, me, "run", "--pins", ap.pins, "--out", d, "--base-seed", "20251225", "--chain-id", "dark474"]
                           + (extra[:extra.index("--reuse")] if "--reuse" in extra else extra), capture_output=True, text=True)
        last = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
        res.append({"scenario": tag, "desc": desc, "rc": p.returncode, "tail": last[:240],
                    "stderr_tail": p.stderr.strip().splitlines()[-1][:160] if p.stderr.strip() else ""})
    res.append({"scenario": "ST", "desc": "stats425 selftest（生效域件只读加载）", "rc": subprocess.run(
        [py, os.path.normpath(os.path.join(HERE, STATS_REL)), "selftest"], capture_output=True, text=True).returncode})
    exp = {"S1": 0, "S1b": 0, "S2": 7, "S3": 7, "S4": 7, "S5": 7, "S6": 7, "S7": 7, "S7b": 7, "S7f": 7, "S7c": 7, "S7d": 7, "S7e": 7, "M1": 0, "M2": 7,
           "S8": 7, "S9": 7, "S10": 7, "S11": 7, "ST": 0,
           "R1": 0, "R2": 0, "R3": 7, "R4": 7, "R5": 7, "R6": 7, "R7": 7, "R8": 0}
    for r in res:
        r["expected_rc"] = exp[r["scenario"]]
        r["match"] = r["rc"] == r["expected_rc"]
    doc = {"note": "tiny/stub 冒烟读数仅窗域证据·合成信号/合成向量·非取值主张·非机面读数·未生效·0 入读数域",
           "pins_sha16": sha16(ap.pins), "wall_s": round(time.time() - t0, 3), "scenarios": res, "all_match": all(r["match"] for r in res)}
    json.dump(doc, open(os.path.join(base, "tiny_readings_481.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(doc, ensure_ascii=False, indent=1))
    return RC_OK if doc["all_match"] else RC_FAIL


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    sub = a.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--out", required=True)
    r.add_argument("--pins", default=PINS_DEFAULT)
    r.add_argument("--n-seeds", type=int, default=3)
    r.add_argument("--r-grid", default="0.10,0.20")
    r.add_argument("--L", type=int, default=20)
    r.add_argument("--base-seed", type=int, default=20251225)
    r.add_argument("--chain-id", default="dark474")
    r.add_argument("--mode", choices=["tiny", "machine"], default="tiny")
    r.add_argument("--backend", default="")
    r.add_argument("--model-dir", default="")
    r.add_argument("--smoke", action="store_true")
    r.add_argument("--inject", choices=["none", "missing-pins", "missing-perm-seed", "bad-signal-source", "tamper",
                                        "bad-vec-zero", "bad-vec-nan", "bad-vec-steps0"], default="none")
    r.add_argument("--restart-auth", default="")
    r.add_argument("--signal-real", action="store_true")
    r.add_argument("--path-mode", choices=["paired", "random-only"], default="paired")   # 队481 增列·默认 paired＝底本行为
    r.set_defaults(fn=cmd_run)
    t = sub.add_parser("tiny")
    t.add_argument("--out", required=True)
    t.add_argument("--pins", default=PINS_DEFAULT)
    t.add_argument("--stub", default=os.path.join(HERE, "..", "..", "agents", "6af676c5ba1be9017e5fe8c7",
                                                  "win_if467_20261225", "ev", "stub_dark_backend467.py"))
    t.set_defaults(fn=cmd_tiny)
    args = a.parse_args()
    try:
        sys.exit(args.fn(args))
    except Exception as e:                                   # 未预期异常＝fail-loud rc1
        print(json.dumps({"rc": RC_UNEXPECTED, "status": "unexpected", "reason": "%s: %s" % (type(e).__name__, str(e)[:200])}, ensure_ascii=False))
        sys.exit(RC_UNEXPECTED)
