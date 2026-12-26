#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队417｜C3 运行器 fold 增段件 run_c417.py（鲍勃-实验分析师·底本＝队382 run_c3_score382.py `2d0cb7d4f1635992` 另立新件·原件 0 触·CPU tiny 干跑≠真机验证·生效采认归主控〔A.45〕·0 自宣生效 0 点火）

增段三类（主控 [A.45] 钉定＝回执_主控_队405验收 §三 逐字承引·A4 在册定义／判死线口径 0 改）：
  (a) FOLDS 增 `pseudo`＝读裸 δ 行张量状态件（format=c417_delta_v1·δ 形 8×d_in·挂载＝W[0:8]+δ·0 经 [S,C] 形变）〔§三.3 径 (a)〕；
  (b) 状态件读段增 A8 态位：states 件升版 c1_states_v2（states {seed:{"A1":[S,C],"A8":[S,C]}}）·sham(additive) 取 A8 态·缺 A8 态即 fail-loud rc 停〔§三.4 钉①〕；
      c1_states_v1 仅携 A1＝additive 读 v1 → fail-loud（0 冒用）。
  (c) NL-C 三算子按回执 §三.1 甲读落码位：ablate＝逐束消融（ablate_bundle·按束置零）／恢复＝卸载 ablate 回 cell-on 核逐位同（restore·末态须与 cell-on 态逐位同·否则 rc=2 存档 fail-loud＝U-06 判死线机械位）／swap 承 C3 生效件 L22（swap_bundles 原算子 0 改）。
      乙读「clamp-rescue＝ablate 后回填」不采＝本件 0 增回填算子；原 zero_step／clamp_step 算子位保留 0 删（0 改判死线口径）。
以下头注＝队382 原文（其中 FOLDS 取值域句已由 (a) 扩展·原句留档）。

令源（verbatim·逐字引 0 转述）＝D-04（`handover/查理_队330_kimi-dsh后续设计与实验指示清单_20261223.md` `8607722f6ae4f2cd`/62·L33）＋P-04 L12
（`6db2481beb46a684`/25）「评分＝对数似然择优（承 runner 既有 teacher-forced NLL 径·0 新依赖）」＋主控 [A.45] 钉定（回执_主控_队380验收 §三 (1)–(6)·
经队381 协议件 §一 逐字承引）＋回执_主控_队381验收_20261224 §三.2–3 增钉 2 位（席侧 0 改值）：
  (a) 主量口径钉甲＝候选条件 NLL 求和取最小者（P-04 逐字口径·承 runner 既有 teacher-forced NLL 求和径·预注册偏离最小）；
  (b) 乙读＝按候选 token 数长度归一·作预注册敏感性附读数（同次运行一并落盘·不入主量判死线·0 换主量）。
流程（逐臂→逐段）：①先调 held-out 交集核增段 run_c3_heldout381.py（`9d1d6556efb9bdfa`·root 属主件只读复用·rc≠0 即 fail-loud 停·0 评分）
  →②题集／冻结件／臂模型 sha 门→③逐题逐候选 teacher-forced 条件 NLL（主量＝求和·附读数＝按候选 token 数长度归一）·逐题落原始 NLL＋择优标签＋
  对答案键→④统计段承 P-04（准确率＋Clopper–Pearson 95%・逐题配对 McNemar 臂间配对・δ_practical 5pp 等价界 TOST 对表）机械列出 0 解读
  →⑤生成面段＝评审 50 题×2 基准贪心解码 max_new_tokens=32 输出落盘供评判器（接口与并发 ≤2 硬参·本件 0 评判器调用）。
臂挂载语义（承 336 件 `8050a367d4df27cf` train_arm folded 形制·只读对位·0 改源件）：臂清单件逐臂给 fold＝pristine（base）／replace（A1 真束式：成员行＝
  s_i·c_k）／additive（A8 sham 式：pristine 成员行＋s_i·c_k）；状态文件＝c1_states_v1 形制（states {seed: [S, C]}）·sha 门。NL-C ablate／swap／
  clamp-rescue 的算子→臂映射在册未指名＝本件仅提供机械算子位（transform 字段）·语义映射归臂清单件（主控钉）·0 席侧补造。
CPU 与 GPU 同一入口：--device auto 自判（cuda 可达即 cuda·否则 cpu）；synthetic 后端＝本地随机初始化 tiny Qwen3 结构＋字节桩分词器（0 下载 0 权重）。
分段续跑形制〔A.55〕：一段＝一臂×一基准·段目录 <out>/<arm>/<bench>/·段出口件 c3_seg.json 0 覆盖守卫·--resume 跳过已成段·--combine 汇总（sha 核·
  缺段／指纹不合 rc=2）；规划门仅点火前（--enforce-plan-gate·rc=3）·运行中 0 硬帽派生自停〔A.59〕。
出口：rc=0 段读出件／汇总件落盘＋exit_rc.json〔队352 教训〕；rc=2 受阻 fail-loud；rc=3 规划门。本地脚本名 0 与标准库同名。
"""
import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_ROOT = os.path.dirname(HERE)
HELDOUT_FILE = os.path.join(EXP_ROOT, "预注册修订_不遗憾_鲍勃_20261223", "C3题集兑付_队381_20261224", "run_c3_heldout381.py")   # [队417] 件迁新目录→绝对锚位改指（sha 门 0 改·root 属主件只读复用沿）
HELDOUT_SHA16 = "9d1d6556efb9bdfa"
RC_DONE, RC_FAIL, RC_GATE = 0, 2, 3
SEG_FORMAT = "c3_seg_v1"
JUDGE_MAX_CONCURRENCY = 2
MAX_NEW_TOKENS = 32                 # 主控钉定 (4)·max_new_tokens 钉甲沿 32 同源（0 新造参数）
DELTA_PRACTICAL = 0.05              # D2 件 δ_practical＝5 个百分点（准确率差·pp）
SINGLE_WINDOW_GATE_S = 7200.0
DEFAULT_PROMPT_SUFFIX = "\nAnswer:"  # 席侧拟定格式值（题干＋后缀＝提示；候选＝「 」＋候选文本）·各臂同式·待主控采认
FOLDS = ("pristine", "replace", "additive", "pseudo")   # [队417 (a)] 增 pseudo（原三项 0 改）
STATE_FORMAT_V1, STATE_FORMAT_V2 = "c1_states_v1", "c1_states_v2"   # [队417 (b)] v2＝携 A1＋A8 两态
DELTA_FORMAT = "c417_delta_v1"                                 # [队417 (a)] 裸 δ 行张量状态件
BASE382_DIR = os.path.join(EXP_ROOT, "预注册修订_不遗憾_鲍勃_20261223", "C3运行器成包_队382_20261224")   # budget_arith382.json 只读复用位


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def write_rc(out, rc, note=""):
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "exit_rc.json"), "w", encoding="utf-8") as f:
            json.dump({"rc": rc, "note": note, "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, f, ensure_ascii=False)


def jdump(obj, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- 前置门
def gate_heldout(tasksets, frozen_dir, pins_file, out_json):
    """①held-out 交集核增段（子进程·只读复用）·rc≠0 透传停（0 评分）。"""
    got = sha16(HELDOUT_FILE) if os.path.exists(HELDOUT_FILE) else None
    if got != HELDOUT_SHA16:
        fail("held-out 增段指纹漂移/缺位 %s!=%s" % (got, HELDOUT_SHA16))
    cmd = [sys.executable, HELDOUT_FILE, "--out", out_json, "--frozen-dir", frozen_dir]
    if pins_file:
        cmd += ["--pins-file", pins_file]
    for t in tasksets:
        cmd += ["--taskset", t]
    cp = subprocess.run(cmd, capture_output=True, text=True)
    if cp.returncode != RC_DONE:
        fail("held-out 交集核 rc=%d（透传停·0 评分）：%s%s" % (cp.returncode, cp.stdout[-200:], cp.stderr[-300:]))
    rep = json.load(open(out_json, encoding="utf-8"))
    return {"rc": cp.returncode, "verdict": rep.get("verdict"), "report_sha16": sha16(out_json), "runner_sha16": got}


def load_bench(spec):
    """题集门：sha16 不符 rc=2；答案键 ∈ 候选标签逐题核。"""
    if sha16(spec["file"]) != spec["sha16"]:
        fail("题集指纹不合 %s（在册 %s）" % (spec["file"], spec["sha16"]))
    rows = [json.loads(l) for l in open(spec["file"], encoding="utf-8") if l.strip()]
    for r in rows:
        if r["answer_label"] not in [c["label"] for c in r["choices"]]:
            fail("答案键 ∉ 候选标签 qid=%s" % r["qid"])
    idx = None
    if spec.get("review_index_file"):
        ri = json.load(open(spec["review_index_file"], encoding="utf-8"))
        bm = [b for b in ri["benchmarks"] if b["id"] == spec["id"]]
        if len(bm) != 1 or bm[0]["taskset_sha16"] != spec["sha16"] or len(bm[0]["review_qids"]) != 50:
            fail("评审索引不合 bench=%s" % spec["id"])
        idx = bm[0]["review_qids"]
    return rows, idx


def load_arm(arm):
    """臂模型 sha 门：状态文件 sha 不符 rc=2；fold=pristine 无需状态文件。"""
    rec = {"arm": arm["name"], "fold": arm["fold"], "transform": arm.get("transform") or "none"}
    if arm["fold"] not in FOLDS:
        fail("fold 取值越界 %s" % arm["fold"])
    if arm["fold"] == "pristine":
        return rec, None
    if arm["fold"] == "pseudo":   # [队417 (a)] A4 伪束＝裸 δ 行张量状态件门（缺件／sha 不符 rc=2）
        if not (arm.get("delta_file") and arm.get("delta_sha16")):
            fail("臂 %s（pseudo）缺 δ 状态件／sha 钉位" % arm["name"])
        got = sha16(arm["delta_file"])
        if got != arm["delta_sha16"]:
            fail("臂 δ 状态文件 sha 不符 %s（在册 %s）rc=2" % (got, arm["delta_sha16"]))
        if arm.get("seed") is None:
            fail("臂 %s（pseudo）须钉 seed（δ 仅依 seed+11 生成）" % arm["name"])
        rec["delta_file_sha16"] = got
        return rec, ("delta", arm["delta_file"], arm.get("seed"))
    if not (arm.get("states_file") and arm.get("states_sha16")):
        fail("臂 %s 缺状态文件／sha 钉位" % arm["name"])
    got = sha16(arm["states_file"])
    if got != arm["states_sha16"]:
        fail("臂模型状态文件 sha 不符 %s（在册 %s）rc=2" % (got, arm["states_sha16"]))
    rec["states_file_sha16"] = got
    return rec, (arm["states_file"], arm.get("seed"))


def apply_transform(S_, C_, spec, archive_dir=None):
    """NL-C 机械算子位（transform＝list[dict]）。[队417 (c)] 增 ablate_bundle（逐束消融＝该束 step 置零→成员行贡献为 0）／restore（卸载 ablate 回 cell-on 核·
    bundle 缺省＝全束）·含 restore 的臂末态须与 cell-on 态逐位同·否则 rc=2＋存档 fail-loud（U-06 判死线机械位·回执_主控_队405验收 §三.1 甲读）。
    原算子 zero_step／swap_bundles／clamp_step 0 改保留（clamp_step≠restore·乙读不采）。"""
    import torch
    S2 = {k: v.clone() for k, v in S_.items()}
    C2 = {k: v.clone() for k, v in C_.items()}
    ks = sorted(S2, key=int)
    for op in spec or []:
        if op["op"] == "zero_step":
            S2[str(op["bundle"])] = torch.zeros_like(S2[str(op["bundle"])])
        elif op["op"] == "swap_bundles":
            S2[ks[0]], S2[ks[1]] = S_[ks[1]].clone(), S_[ks[0]].clone()
        elif op["op"] == "clamp_step":
            S2[str(op["bundle"])] = S2[str(op["bundle"])].clamp(max=float(op["value"]))
        elif op["op"] == "ablate_bundle":
            S2[str(op["bundle"])] = torch.zeros_like(S2[str(op["bundle"])])
        elif op["op"] == "restore":
            tg = [str(op["bundle"])] if op.get("bundle") is not None else list(S2)
            for b in tg:
                S2[b] = S_[b].clone(); C2[b] = C_[b].clone()
        else:
            fail("transform 算子未定义 %s" % op["op"])
    if any(op["op"] == "restore" for op in (spec or [])):
        bad = [k for k in S2 if not (torch.equal(S2[k], S_[k]) and torch.equal(C2[k], C_[k]))]
        if bad:
            rec = {"verdict": "FAIL-LOUD", "rule": "U-06 判死线：恢复后须与 cell-on 核逐位同", "bundles_not_restored": bad, "transform": spec}
            if archive_dir:
                jdump(rec, os.path.join(archive_dir, "nlc_restore_fail_loud.json"))
            fail("NL-C 恢复非逐位同（束 %s 仍处消融态）＝U-06 判死线机械位 fail-loud 存档 rc=2" % bad)
    return S2, C2


def mount(model, torch, fold, state):
    """挂载态（336 件 folded 形制对位）：LIN＝末层 mlp.down_proj·成员行 0:8·键按数值序＝行指派同构。"""
    lin = dict(model.named_modules())["model.layers.%d.mlp.down_proj" % (model.config.num_hidden_layers - 1)]
    lin._forward_hooks.clear(); lin._forward_pre_hooks.clear()
    lin.forward = torch.nn.Linear.forward.__get__(lin)
    if fold == "pristine":
        return {"mount": "pristine", "rows": 0}
    if fold == "pseudo":   # [队417 (a)] A4＝Wbase_top + δ（212 件 L434–436 在册定义·0 经 [S,C] 形变）
        delta = state
        W = lin.weight
        if tuple(delta.shape) != (8, W.shape[1]):
            fail("δ 形状与挂载位不合 %s（须 (8, %d)）" % (tuple(delta.shape), W.shape[1]))

        def pseudo_fwd(x, _d=delta):
            return torch.nn.functional.linear(x, torch.cat([(W.detach()[0:8] + _d.to(W.dtype)), W.detach()[8:]], 0), lin.bias)
        lin.forward = pseudo_fwd
        return {"mount": "pseudo", "rows": 8, "delta_norm_rows": [float(delta[i].double().norm()) for i in range(8)]}
    S_, C_ = state
    ks = sorted(S_, key=int)
    W = lin.weight
    if len(ks) != 2 or any(tuple(S_[k].shape) != (4,) for k in ks) or any(tuple(C_[k].shape) != (W.shape[1],) for k in ks):
        fail("状态形状与挂载位不合（须 2 束×step(4)×carrier(%d)）" % W.shape[1])

    def folded(x, _h={"ks": ks}):
        add = torch.cat([(S_[k][:, None].to(W.dtype) * C_[k][None, :].to(W.dtype)) for k in _h["ks"]], 0)
        top = W.detach()[0:8] + add if fold == "additive" else add
        return torch.nn.functional.linear(x, torch.cat([top.to(W.dtype), W.detach()[8:]], 0), lin.bias)
    lin.forward = folded
    return {"mount": fold, "rows": 8, "bundles": ks}


# ---------------------------------------------------------------- 模型面（CPU/GPU 同一入口·--device 自判）
class Scorer:
    def __init__(self, a):
        import torch
        self.torch = torch
        dev = a.device if a.device != "auto" else ("cuda" if torch.cuda.is_available() else "cpu")
        if a.backend == "synthetic":
            from transformers import Qwen3Config, Qwen3ForCausalLM
            cfg = Qwen3Config(vocab_size=257, hidden_size=16, intermediate_size=32, num_hidden_layers=2,
                              num_attention_heads=2, num_key_value_heads=1, head_dim=8, max_position_embeddings=512)
            torch.manual_seed(0)
            self.model = Qwen3ForCausalLM(cfg).eval().to(dev)
            self.tok = None
            reg = {"model": "本地随机初始化 tiny Qwen3 结构·非读数·0 权重下载", "tokenizer": "字节桩（utf-8 字节＋1·0 下载）"}
        else:
            from transformers import AutoModelForCausalLM, AutoTokenizer
            mfs = sorted(f for f in os.listdir(a.model_path) if f.endswith(".safetensors"))
            got = {f: sha16(os.path.join(a.model_path, f)) for f in mfs}
            if a.model_sha16 not in got.values():
                fail("底座权重指纹漂移/缺位 %s" % got)
            dt = {"bf16": torch.bfloat16, "fp32": torch.float32}[a.load_dtype]
            if dev == "cpu" and dt == torch.bfloat16:
                dt = torch.float32
            self.model = AutoModelForCausalLM.from_pretrained(a.model_path, torch_dtype=dt).to(dev).eval()
            self.tok = AutoTokenizer.from_pretrained(a.model_path, local_files_only=True)
            reg = {"model": a.model_path, "model_sha16": got, "load_dtype": a.load_dtype}
        for p in self.model.parameters():
            p.requires_grad_(False)
        self.dev = dev
        self.reg = dict(reg, device=dev, dryrun_non_reading=a.backend == "synthetic")

    def ids(self, s):
        if self.tok is None:
            return [b + 1 for b in s.encode("utf-8")]
        return self.tok(s, add_special_tokens=False)["input_ids"]

    def split_ids(self, prompt, cand, max_len):
        """提示 ids／候选 ids（整串分词后按提示长度切·边界合并时候选＝整串尾部）；超长＝提示左截（保留后缀与候选）·计数披露。"""
        p, full = self.ids(prompt), self.ids(prompt + cand)
        n_c = max(1, len(full) - len(p))
        c = full[len(full) - n_c:]
        p = full[:len(full) - n_c]
        trunc = 0
        if len(p) + len(c) > max_len:
            trunc = len(p) + len(c) - max_len
            p = p[trunc:]
        return p, c, trunc

    def cond_nll(self, prompt, cand, max_len):
        torch = self.torch
        p, c, trunc = self.split_ids(prompt, cand, max_len)
        ids = torch.tensor([p + c], dtype=torch.long, device=self.dev)
        with torch.no_grad():
            lg = self.model(input_ids=ids).logits[0]
        lp = torch.log_softmax(lg[len(p) - 1:-1].float(), -1).gather(-1, ids[0, len(p):, None]).squeeze(-1)
        return float(-lp.sum()), float(-lp.mean()), len(c), trunc

    def generate(self, prompt, max_len):
        torch = self.torch
        ids = torch.tensor([self.ids(prompt)[-max_len:]], dtype=torch.long, device=self.dev)
        pad = self.tok.pad_token_id if self.tok is not None else 0
        with torch.no_grad():
            out = self.model.generate(input_ids=ids, max_new_tokens=MAX_NEW_TOKENS, do_sample=False, pad_token_id=pad)
        new = out[0, ids.shape[1]:].tolist()
        text = bytes(max(0, t - 1) for t in new).decode("utf-8", "replace") if self.tok is None else self.tok.decode(new)
        return {"new_tokens": len(new), "text": text, "possibly_truncated": len(new) >= MAX_NEW_TOKENS}


# ---------------------------------------------------------------- 统计段（承 P-04·机械列出 0 解读）
def cp_interval(k, n, conf=0.95):
    from scipy.stats import beta
    a_ = (1 - conf) / 2
    return [0.0 if k == 0 else float(beta.ppf(a_, k, n - k + 1)), 1.0 if k == n else float(beta.ppf(1 - a_, k + 1, n - k))]


def mcnemar_exact(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def paired_diff(x, y, conf):
    """配对准确率差 x−y：d̂＝(b−c)/n·SE＝sqrt((b+c−(b−c)²/n)/n²)·t 区间（n−1）。"""
    from scipy.stats import t as tdist
    n = len(x)
    b = sum(1 for i in range(n) if x[i] and not y[i])
    c = sum(1 for i in range(n) if y[i] and not x[i])
    d = (b - c) / n
    se = math.sqrt(max(b + c - (b - c) ** 2 / n, 0.0)) / n
    h = float(tdist.ppf(1 - (1 - conf) / 2, n - 1)) * se
    return {"n": n, "discordant_b": b, "discordant_c": c, "diff": d, "ci_level": conf, "ci": [d - h, d + h],
            "mcnemar_exact_p": mcnemar_exact(b, c)}


def stats_block(per_arm, primary_pair):
    out = {"per_arm": {}, "pairs": {}, "delta_practical": DELTA_PRACTICAL,
           "rule": "承 P-04：有足迹＝差 95% CI 整体落在 ±δ 外；无足迹／等价＝TOST（90% CI 全落 ±δ 内）；其余未决。本件机械列出 0 解读·判定归主控〔A.45〕"}
    for arm, v in per_arm.items():
        for metric in ("correct_sum", "correct_len"):
            k = sum(r[metric] for r in v)
            out["per_arm"].setdefault(arm, {})[metric] = {"k": k, "n": len(v), "acc": k / len(v), "cp95": cp_interval(k, len(v))}
    arms = list(per_arm)
    for i in range(len(arms)):
        for j in range(i + 1, len(arms)):
            x, y = per_arm[arms[i]], per_arm[arms[j]]
            by = {(r["bench"], r["qid"]): r for r in y}
            if any((r["bench"], r["qid"]) not in by for r in x):
                continue
            for metric in ("correct_sum", "correct_len"):
                xs = [int(r[metric]) for r in x]
                ys = [int(by[(r["bench"], r["qid"])][metric]) for r in x]
                pd = paired_diff(xs, ys, 0.95)
                l9, h9 = paired_diff(xs, ys, 0.90)["ci"]
                lo, hi = pd["ci"]
                pd["tost90_ci"] = [l9, h9]
                pd["equiv_within_delta"] = (l9 > -DELTA_PRACTICAL) and (h9 < DELTA_PRACTICAL)
                pd["footprint_outside_delta"] = (lo > DELTA_PRACTICAL) or (hi < -DELTA_PRACTICAL)
                pd["undecided"] = not pd["equiv_within_delta"] and not pd["footprint_outside_delta"]
                out["pairs"]["%s-%s|%s" % (arms[i], arms[j], metric)] = pd
    if primary_pair and all(p in per_arm for p in primary_pair):
        out["primary_pair"] = list(primary_pair)
    if "base" in per_arm and "cell-off" in per_arm:
        by = {(r["bench"], r["qid"]): r for r in per_arm["cell-off"]}
        mm = sum(1 for r in per_arm["base"] if (r["bench"], r["qid"]) not in by or r["correct_sum"] != by[(r["bench"], r["qid"])]["correct_sum"])
        out["p04_base_vs_cell_off"] = {"label_mismatch_n": mm, "bitwise_equal": mm == 0,
                                       "note": "P-04 判死线「base≠cell-off 逐位→fail-loud」·本件机械列·触发与否归主控"}
    return out


def judge_budget(n_arms, n_bench=2, n_review=50, n_judges=2):
    return {"formula": "臂数×基准数×50×2 评判器（D4 补 §一·上限值）", "n_arms": n_arms, "total_call_cap": n_arms * n_bench * n_review * n_judges,
            "max_concurrency": JUDGE_MAX_CONCURRENCY, "judge_time_est": "不估（读数窗 smoke 后定·钉定 (5)）", "calls_made_this_file": 0}


# ---------------------------------------------------------------- 段执行
def run_segment(a, bench, arm_rec, state):
    out = os.path.join(a.out, arm_rec["arm"], bench["id"])
    if os.path.exists(os.path.join(out, "c3_seg.json")):
        if a.resume:
            print("skip(已成段) %s" % out)
            return RC_DONE
        fail("出口件 0 覆盖守卫：c3_seg.json 已在档 %s" % out)
    os.makedirs(out, exist_ok=True)
    write_rc(out, "running")
    if a.backend != "synthetic" and a.enforce_plan_gate and not math.isnan(a.plan_remain_s) and a.plan_remain_s < a.plan_upper_s:
        fail("规划门：物理余量 %.0f s＜段估时上限 %.0f s→0 点火" % (a.plan_remain_s, a.plan_upper_s), code=RC_GATE)
    t0 = time.time()
    S = Scorer(a)
    load_s = time.time() - t0
    mnt = mount(S.model, S.torch, arm_rec["fold"], state)
    rows, n_trunc = [], 0
    for r in bench["rows"]:
        prompt = r["question"] + a.prompt_suffix
        cands = []
        for c in r["choices"]:
            n_sum, n_len, n_tok, tr = S.cond_nll(prompt, " " + c["text"], a.max_len)
            n_trunc += int(tr > 0)
            cands.append({"label": c["label"], "nll_sum": n_sum, "nll_len": n_len, "n_tok": n_tok})
        ps = min(cands, key=lambda d: d["nll_sum"])["label"]
        pl = min(cands, key=lambda d: d["nll_len"])["label"]
        rows.append({"bench": bench["id"], "qid": r["qid"], "answer_label": r["answer_label"], "n_candidates": len(cands), "cands": cands,
                     "pick_sum": ps, "pick_len": pl, "correct_sum": ps == r["answer_label"], "correct_len": pl == r["answer_label"],
                     "pick_disagree": ps != pl})
    t_score = time.time() - t0
    gen = []
    if a.gen and bench["review_qids"]:
        rq = set(bench["review_qids"])
        for r in bench["rows"]:
            if r["qid"] in rq:
                g = S.generate(r["question"] + a.prompt_suffix, a.max_len)
                gen.append({"qid": r["qid"], "answer_label": r["answer_label"], **g})
    seg = {"format": SEG_FORMAT, "item": "C3 评分段读出（队382·主量＝候选条件 NLL 求和取最小〔主控钉甲〕·附读数＝按候选 token 数长度归一〔乙〕）",
           "arm": arm_rec, "bench": {"id": bench["id"], "file_sha16": bench["sha16"], "n": len(bench["rows"]),
                                    "n_review": len(bench["review_qids"] or [])},
           "register": S.reg, "mount": mnt, "scoring": {"prompt_suffix": a.prompt_suffix, "cand_prefix": " ", "add_special_tokens": False,
                                                        "max_len": a.max_len, "n_questions_truncated": n_trunc, "backend": a.backend,
                                                        "dryrun_non_reading": a.backend == "synthetic"},
           "generation": {"max_new_tokens": MAX_NEW_TOKENS, "do_sample": False, "n": len(gen), "n_possibly_truncated": sum(g["possibly_truncated"] for g in gen),
                          "judge_interface": judge_budget(len(a.arms)), "note": "生成面不入主量判死线·评判器 0 调用·仅接口"},
           "n_correct_sum": sum(r["correct_sum"] for r in rows), "n_correct_len": sum(r["correct_len"] for r in rows),
           "n_pick_disagree": sum(r["pick_disagree"] for r in rows),
           "plan_gate_pre_ignition": {"plan_upper_s": a.plan_upper_s, "enforced": bool(a.enforce_plan_gate), "single_window_gate_s": SINGLE_WINDOW_GATE_S},
           "load_s": round(load_s, 3), "wall_s_total": round(time.time() - t0, 3), "t_score_s": round(t_score, 3),
           "runner_sha16": sha16(os.path.abspath(__file__)), "heldout": a.heldout_rec,
           "exit": {"status": "done", "rc": RC_DONE}}
    jdump(rows, os.path.join(out, "c3_per_question.json"))
    if a.gen:
        jdump(gen, os.path.join(out, "c3_generation.json"))
    jdump(seg, os.path.join(out, "c3_seg.json"))
    write_rc(out, RC_DONE, "seg done")
    print("rc=0 dry=%s arm=%s bench=%s n=%d acc_sum=%d acc_len=%d wall=%.2fs out=%s" % (
        a.backend == "synthetic", arm_rec["arm"], bench["id"], len(rows), seg["n_correct_sum"], seg["n_correct_len"], seg["wall_s_total"], out))
    return RC_DONE


def combine(a):
    segs, per_arm, files, held = {}, {}, {}, None
    for arm in a.arms:
        per_arm[arm["name"]] = []
        for b in a.benches:
            f = os.path.join(a.out, arm["name"], b["id"], "c3_seg.json")
            if not os.path.exists(f):
                fail("缺段 %s（0 以剩余段出结论）" % f)
            s = json.load(open(f, encoding="utf-8"))
            if s["format"] != SEG_FORMAT or s["runner_sha16"] != sha16(os.path.abspath(__file__)) or s["bench"]["file_sha16"] != b["sha16"]:
                fail("段件格式／运行器指纹／题集指纹不合 %s" % f)
            if json.load(open(os.path.join(os.path.dirname(f), "exit_rc.json")))["rc"] != RC_DONE:
                fail("段 exit_rc≠0 %s" % f)
            held = held or s["heldout"]
            if s["heldout"] != held:
                fail("各段 held-out 记录不一致")
            files[f] = sha16(f)
            rows = json.load(open(os.path.join(os.path.dirname(f), "c3_per_question.json"), encoding="utf-8"))
            per_arm[arm["name"]].extend(rows)   # 配对键＝(bench, qid)·两基准 qid 命名空间分列
    p = os.path.join(a.out, "c3_summary.json")
    if os.path.exists(p):
        fail("出口件 0 覆盖守卫：c3_summary.json 已在档")
    summ = {"format": "c3_summary_v1", "item": "C3 评分汇总（机械列出 0 解读·判定与生效归主控〔A.45〕）", "seg_files_sha16": files,
            "heldout": held, "primary_pair": list(a.primary_pair), "stats": stats_block(per_arm, tuple(a.primary_pair)),
            "judge_interface": judge_budget(len(a.arms)), "runner_sha16": sha16(os.path.abspath(__file__)),
            "dryrun_non_reading": a.backend == "synthetic", "verdict": None, "final": None}
    jdump(summ, p)
    print("rc=0 combine arms=%d out=%s" % (len(a.arms), p))
    return RC_DONE


def parse_benches(specs):
    out = []
    for s in specs:
        if "=" not in s:
            fail("--bench 形制 id=file|sha16[|review_index]")
        bid, rest = s.split("=", 1)
        p = rest.split("|")
        if len(p) not in (2, 3):
            fail("--bench 形制 id=file|sha16[|review_index]")
        out.append({"id": bid, "file": p[0], "sha16": p[1], "review_index_file": p[2] if len(p) == 3 else None})
    return out


def run(a):
    if not (a.arms_manifest and a.out):
        fail("须给 --arms-manifest 与 --out")
    man = json.load(open(a.arms_manifest, encoding="utf-8"))
    a.arms, a.benches = man["arms"], parse_benches(a.bench)
    if not a.plan_upper_s:
        a.plan_upper_s = float(json.load(open(os.path.join(BASE382_DIR, "budget_arith382.json"), encoding="utf-8"))["segment_upper_s"])   # [队417] 队382 包只读复用
    os.makedirs(a.out, exist_ok=True)
    if a.combine:
        return combine(a)
    a.heldout_rec = gate_heldout([b["file"] for b in a.benches], a.frozen_dir, a.pins_file, os.path.join(a.out, "heldout_report.json"))
    loaded = [load_arm(arm) for arm in a.arms]      # 臂模型 sha 门全量先行（任一不符 rc=2·0 段落盘）
    rc = RC_DONE
    for arm, (rec, state) in zip(a.arms, loaded):
        if state:
            import torch
            if state[0] == "delta":   # [队417 (a)] 裸 δ 行张量状态件
                st = torch.load(state[1], map_location="cpu", weights_only=False)
                if st.get("format") != DELTA_FORMAT:
                    fail("δ 状态文件格式不符 %r（须 %s）" % (st.get("format"), DELTA_FORMAT))
                seed = state[2]
                stt = st["deltas"].get(seed, st["deltas"].get(str(seed)))
                if stt is None:
                    fail("δ 状态文件缺 seed=%s" % seed)
                state = stt
                rec["delta_seed"] = seed; rec["state_kind"] = "delta"
            else:
                st = torch.load(state[0], map_location="cpu", weights_only=False)
                fmt = st.get("format")
                if fmt not in (STATE_FORMAT_V1, STATE_FORMAT_V2):
                    fail("状态文件格式不符 %r（须 %s／%s）" % (fmt, STATE_FORMAT_V1, STATE_FORMAT_V2))
                seed = state[1] if state[1] is not None else sorted(st["states"], key=int)[0]
                stt = st["states"].get(seed, st["states"].get(str(seed)))
                if stt is None:
                    fail("状态文件缺 seed=%s" % seed)
                rec["state_format"] = fmt
                if fmt == STATE_FORMAT_V2:   # [队417 (b)] v2＝{seed:{"A1":[S,C],"A8":[S,C]}}
                    kind = "A8" if arm["fold"] == "additive" else "A1"   # sham(additive) 取 A8 态·cell-on／NL-C 取 A1 态
                    if stt.get(kind) is None:
                        fail("状态文件 v2 缺 %s 态 seed=%s（sham 来源缺位）" % (kind, seed))
                    rec["state_kind"] = kind
                    stt = stt[kind]
                else:
                    if arm["fold"] == "additive":   # v1 仅携 A1（371 build_states 只训 A1）＝sham 无来源
                        fail("sham(additive) 须 A8 态：状态文件 %s 仅携 A1＝缺 A8 态 fail-loud" % fmt)
                    rec["state_kind"] = "A1"
                state = apply_transform(*stt, arm.get("transform"), os.path.join(a.out, arm["name"]))
        for b in a.benches:
            rows, idx = load_bench(b)
            rc = max(rc, run_segment(a, dict(b, rows=rows, review_qids=idx), rec, state))
    return rc


def gen_delta(seed, n_in, eps):
    """[队417 (a)] A4 伪束 δ（在册定义逐字承引＝run_pr_cell212_n20.py L434–436 `419cfd61e7d1fe9d`·0 改义）：
    `manual_seed(seed + 11)`／`delta = EPS * F.normalize(torch.randn(8, n_in, generator=gen, dtype=torch.float64), dim=1)`·EPS＝1e-2（212 件 L48 实读登记）。"""
    import torch
    import torch.nn.functional as F
    gen = torch.Generator(device="cpu").manual_seed(seed + 11)
    return eps * F.normalize(torch.randn(8, int(n_in), generator=gen, dtype=torch.float64), dim=1)


def selftest(a):
    """队417 tiny 全径干跑（CPU 合成小模型·仅验代码路径·tiny 读数仅窗域证据不入读数域）。"""
    d = os.path.join(a.out, "tiny417")
    os.makedirs(d, exist_ok=True)
    import torch
    fd = os.path.join(d, "frozen"); os.makedirs(fd, exist_ok=True)
    pins = {}
    for name in ("train", "dev", "probes"):
        jdump(["tiny frozen text %s" % name], os.path.join(fd, name + ".json"))
        pins[name] = sha16(os.path.join(fd, name + ".json"))
    pf = os.path.join(d, "tiny_pins.json"); jdump(pins, pf)
    benches = []
    for bid in ("A", "B"):
        f = os.path.join(d, "tiny_%s.jsonl" % bid)
        with open(f, "w", encoding="utf-8") as fo:
            for i in range(6):
                fo.write(json.dumps({"qid": i, "question": "tiny held-out question %d about carriers" % i, "answer_label": "B",
                                     "choices": [{"label": "A", "text": "wrong option %d" % i}, {"label": "B", "text": "right option"},
                                                 {"label": "C", "text": "other option"}, {"label": "D", "text": "last option"}]}) + "\n")
        ri = os.path.join(d, "tiny_review_%s.json" % bid)
        jdump({"benchmarks": [{"id": bid, "taskset_sha16": sha16(f), "review_qids": list(range(50))}]}, ri)
        benches += ["--bench", "%s=%s|%s|%s" % (bid, f, sha16(f), ri)]

    def rnd(shape):
        return torch.randn(shape, generator=g, dtype=torch.float64)
    g = torch.Generator().manual_seed(417)
    st = lambda skeys: ({k: 1 + 1e-2 * rnd(4) for k in skeys}, {k: rnd(32) for k in skeys})   # carrier 维＝tiny intermediate_size 32
    A1_7, A8_7, A1_8, A8_8 = st(("1", "2")), st(("6", "7")), st(("1", "2")), st(("6", "7"))
    v2 = os.path.join(d, "tiny_states_v2.pt")
    torch.save({"format": STATE_FORMAT_V2, "seeds": [7, 8], "states": {7: {"A1": A1_7, "A8": A8_7}, 8: {"A1": A1_8, "A8": A8_8}}}, v2)
    v1 = os.path.join(d, "tiny_states_v1.pt")
    torch.save({"format": STATE_FORMAT_V1, "seeds": [7], "states": {7: A1_7}}, v1)
    dl = os.path.join(d, "tiny_delta.pt")
    torch.save({"format": DELTA_FORMAT, "eps": 1e-2, "deltas": {7: gen_delta(7, 32, 1e-2), 8: gen_delta(8, 32, 1e-2)}}, dl)
    s2, s1, sd = sha16(v2), sha16(v1), sha16(dl)
    T_ABL = [{"op": "ablate_bundle", "bundle": "1"}, {"op": "ablate_bundle", "bundle": "2"}]
    ARMS = [("base", "pristine", {}), ("cell-on", "replace", {"states_file": v2, "states_sha16": s2, "seed": 7}),
            ("sham", "additive", {"states_file": v2, "states_sha16": s2, "seed": 7}),
            ("nlc-ablate", "replace", {"states_file": v2, "states_sha16": s2, "seed": 7, "transform": T_ABL}),
            ("nlc-swap", "replace", {"states_file": v2, "states_sha16": s2, "seed": 7, "transform": [{"op": "swap_bundles"}]}),
            ("nlc-restore", "replace", {"states_file": v2, "states_sha16": s2, "seed": 7, "transform": T_ABL + [{"op": "restore"}]}),
            ("A4", "pseudo", {"delta_file": dl, "delta_sha16": sd, "seed": 7})]

    def man(path, patch=None, drop=()):
        arms = []
        for name, fold, extra in ARMS:
            if name in drop:
                continue
            row = dict(name=name, fold=fold, **extra)
            row.update(patch.get(name, {}) if patch else {})
            arms.append(row)
        jdump({"arms": arms}, path)
        return path
    m_ok = man(os.path.join(d, "arms_ok.json"))
    m_noa8 = man(os.path.join(d, "arms_noa8.json"), {"sham": {"states_file": v1, "states_sha16": s1}})       # 负例：v1 仅携 A1＝缺 A8 态
    m_nodelta = man(os.path.join(d, "arms_nodelta.json"), {"A4": {"delta_file": "", "delta_sha16": ""}})        # 负例：缺 δ 件
    m_badsha = man(os.path.join(d, "arms_badsha.json"), {"cell-on": {"states_sha16": "0000000000000000"}})     # 负例：states sha 不符
    m_baddsha = man(os.path.join(d, "arms_baddsha.json"), {"A4": {"delta_sha16": "0000000000000000"}})         # 负例：δ sha 不符
    m_badres = man(os.path.join(d, "arms_badrestore.json"), {"nlc-restore": {"transform": T_ABL + [{"op": "restore", "bundle": "2"}]}})   # 负例：束 1 未恢复
    base = [sys.executable, os.path.abspath(__file__), "--backend", "synthetic", "--frozen-dir", fd, "--pins-file", pf, "--gen"]
    neg1 = os.path.join(d, "tiny_neg_overlap.jsonl")
    with open(neg1, "w", encoding="utf-8") as fo:
        fo.write(json.dumps({"qid": 0, "question": "TINY  FROZEN  TEXT train", "answer_label": "B",
                             "choices": [{"label": "A", "text": "x"}, {"label": "B", "text": "y"}]}) + "\n")

    def nseg(root):
        return sum(1 for dp, _, fs in os.walk(root) for f in fs if f == "c3_seg.json")
    r_pos = subprocess.run(base + benches + ["--arms-manifest", m_ok, "--out", os.path.join(d, "run_pos")], capture_output=True, text=True)
    r_res = subprocess.run(base + benches + ["--arms-manifest", m_ok, "--out", os.path.join(d, "run_pos"), "--resume"], capture_output=True, text=True)
    r_comb = subprocess.run(base + benches + ["--arms-manifest", m_ok, "--out", os.path.join(d, "run_pos"), "--combine"], capture_output=True, text=True)
    negs = [("heldout_passthrough", m_ok, neg1, True), ("missing_A8_state", m_noa8, None, False), ("missing_delta_file", m_nodelta, None, False),
            ("states_sha_mismatch", m_badsha, None, False), ("delta_sha_mismatch", m_baddsha, None, False), ("nlc_restore_not_bitwise", m_badres, None, False)]
    neg_out = {}
    for key, m, nf, held in negs:
        o = os.path.join(d, "run_neg_" + key)
        b = base + (["--bench", "N=%s|%s" % (nf, sha16(nf))] if held else benches)
        r = subprocess.run(b + ["--arms-manifest", m, "--out", o], capture_output=True, text=True)
        neg_out[key] = {"rc": r.returncode, "seg_files_written": nseg(o), "stderr_tail": r.stderr.strip().splitlines()[-1][:200] if r.stderr.strip() else ""}
    arch = os.path.join(d, "run_neg_nlc_restore_not_bitwise", "nlc-restore", "nlc_restore_fail_loud.json")
    # 恢复逐位同数值核直证＝nlc-restore 与 cell-on 逐题 nll_sum 全等（合成径）
    rp = os.path.join(d, "run_pos")
    pq = lambda arm: json.load(open(os.path.join(rp, arm, "A", "c3_per_question.json"), encoding="utf-8"))
    nlls = lambda r: [c["nll_sum"] for c in r["cands"]]
    n_mismatch = sum(1 for x, y in zip(pq("cell-on"), pq("nlc-restore")) if nlls(x) != nlls(y)) if r_comb.returncode == 0 else None
    seg = lambda arm: json.load(open(os.path.join(rp, arm, "A", "c3_seg.json"), encoding="utf-8")) if r_comb.returncode == 0 else {}
    dl_loaded = torch.load(dl, map_location="cpu", weights_only=False)["deltas"]
    delta_chk = {"same_seed_regen_equal": bool(torch.equal(dl_loaded[7], gen_delta(7, 32, 1e-2))),
                 "other_seed_differs": bool(not torch.equal(dl_loaded[7], dl_loaded[8])),
                 "row_norms": [float(x) for x in dl_loaded[7].norm(dim=1)],
                 "eps_registered": 1e-2, "seed_rule": "manual_seed(seed + 11)〔212 件 L435〕"}
    # rc 期望表：sha 门／δ 件门＝载入段全量先行→0 段落盘；缺 A8 态／恢复非逐位同＝运行环段停（承 382 既有形制：前序臂段已落·失败臂 0 段）
    n_full = len(ARMS) * 2
    exp_zero = ("heldout_passthrough", "missing_delta_file", "states_sha_mismatch", "delta_sha_mismatch")
    exp_arm = {"missing_A8_state": "sham", "nlc_restore_not_bitwise": "nlc-restore"}
    neg_ok = all(neg_out[k]["rc"] == 2 and neg_out[k]["seg_files_written"] == 0 for k in exp_zero) and \
        all(neg_out[k]["rc"] == 2 and neg_out[k]["seg_files_written"] < n_full and
            not os.path.exists(os.path.join(d, "run_neg_" + k, arm, "A", "c3_seg.json")) for k, arm in exp_arm.items())
    res = {"schema": "c417_selftest_v1", "runner_sha16": sha16(os.path.abspath(__file__)), "base382_sha16": sha16(os.path.join(BASE382_DIR, "run_c3_score382.py")),
           "negative_expected": {"zero_seg": list(exp_zero), "loop_stage_fail_after_prior_arms": exp_arm, "n_seg_full": n_full},
           "positive": {"rc": r_pos.returncode, "resume_rc": r_res.returncode, "combine_rc": r_comb.returncode, "n_seg": nseg(rp), "n_arms": len(ARMS),
                        "mount_by_arm": {k: seg(k)["mount"] for k, _, _ in ARMS}, "state_kind_by_arm": {k: seg(k)["arm"].get("state_kind") for k, _, _ in ARMS}},
           "negative": neg_out, "nlc_restore_fail_archive_written": os.path.exists(arch),
           "restore_numeric_check": {"nll_sum_mismatch_cellon_vs_restored": n_mismatch, "n_questions": 6, "note": "合成径·逐题 nll_sum 全等＝机械位·判读归主控"},
           "a4_delta_check": delta_chk,
           "pass": r_pos.returncode == 0 and r_res.returncode == 0 and r_comb.returncode == 0 and neg_ok
                   and n_mismatch == 0 and delta_chk["same_seed_regen_equal"] and delta_chk["other_seed_differs"] and os.path.exists(arch)}
    jdump(res, os.path.join(d, "tiny417_selftest_summary.json"))
    print("selftest417 pos=%d resume=%d combine=%d neg=%s restore_mismatch=%s pass=%s" % (
        r_pos.returncode, r_res.returncode, r_comb.returncode, {k: v["rc"] for k, v in neg_out.items()}, n_mismatch, res["pass"]))
    return RC_DONE if res["pass"] else RC_FAIL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="synthetic", choices=["synthetic", "real"])
    ap.add_argument("--device", default="auto", choices=["auto", "cuda", "cpu"])
    ap.add_argument("--arms-manifest", required=False, default="", help="臂清单件：{\"arms\":[{name,fold,states_file,states_sha16,seed,transform,delta_file,delta_sha16}]}")
    ap.add_argument("--bench", action="append", default=[], help="id=file|sha16[|review_index]（可多次）")
    ap.add_argument("--frozen-dir", default="/home/z/my-project/experiments/G3数据件_鲍勃_20261223")
    ap.add_argument("--pins-file", default=None, help="仅 synthetic 冻结件用")
    ap.add_argument("--out", required=False, default="")
    ap.add_argument("--resume", action="store_true", help="续跑：已成段跳过")
    ap.add_argument("--combine", action="store_true", help="汇总模式")
    ap.add_argument("--gen", action="store_true", help="生成面段（评审 50 题×基准·贪心 32 token）")
    ap.add_argument("--primary-pair", nargs=2, default=["cell-on", "sham"], help="C3 主判据配对臂（D-04·cell-on−sham）")
    ap.add_argument("--max-len", type=int, default=512)
    ap.add_argument("--prompt-suffix", default=DEFAULT_PROMPT_SUFFIX)
    ap.add_argument("--model-path", default=""); ap.add_argument("--model-sha16", default="")
    ap.add_argument("--load-dtype", default="bf16", choices=["bf16", "fp32"])
    ap.add_argument("--plan-remain-s", type=float, default=float("nan"))
    ap.add_argument("--plan-upper-s", type=float, default=0.0, help="0＝budget_arith382.json 段上限（规划面拟定值·仅点火前）")
    ap.add_argument("--enforce-plan-gate", action="store_true")
    ap.add_argument("--selftest", action="store_true", help="队417 tiny 全径干跑：五类挂载正径＋负例（缺 A8 态／缺 δ 件／sha 不符／NL-C 恢复非逐位同）＋δ 恒等＋恢复逐位同数值核")
    a = ap.parse_args()
    rc, note = RC_FAIL, ""
    try:
        rc = selftest(a) if a.selftest else run(a)
    except SystemExit as e:
        rc = int(e.code) if isinstance(e.code, int) else RC_FAIL
        note = "fail-loud（见 stderr）"
    write_rc(a.out, rc, note)
    sys.exit(rc)


if __name__ == "__main__":
    sys.exit(main())
