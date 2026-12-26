#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队417｜C1 侧态生产增段件 c1_states_a8_417.py（鲍勃-实验分析师·增段件·候选态·生效采认归主控〔A.45〕·0 自宣生效 0 点火）

令源（verbatim·回执_主控_队405验收 `0ec25d4eb2783eaa`/46 §三.4）＝「**sham 来源钉 ①**＝C1 态生产增 A8 段（同窗·同 seed·同底座·同 steps 口径·states 件携 A8 态）·②另立 A8
生产窗＝不采；形态门＝C1 窗与 C3 底座钉同一权重件」。
A8 加性式 sham 束·定义原文逐字引源（检到 3 处·0 自造）：
  * 第 2 轮修订件 experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CELL_第2轮修订_队255_20261222.md `16da55c65a2046e7`/215 L78＝
    「同 seed 的 A1（真束）与 A8（sham）使用**同一预生成噪声张量对象**（按 seed 一次生成并缓存·两臂直接取用·0 依赖各臂抽样次序…）；…sham 臂除载体置换外其余超参逐一对等」・L102＝「主档 **S=30**（A0/A1/A4/A8＋…）」
  * 总件 experiments/预注册统一修订_鲍勃_20261222/预注册统一修订件_总件_队278_20261222.md `19208a7647e4b561`/163 L79 U-12＝「披露事实＝sham 为加式 W[i]+s_i·c_k（ShamHolder 继承 FoldedHolder·成员行保留）·真束为替换式（X20）」
  * 实现位＝r337 `8a5b57fc057e6d8f` Machine.train_arm L447–465（`cids = (6, 7) if kind == "A8" else (1, 2)`・`top = Wr.detach()[0:8] + add`〔队318 对位〕）·r337 L642 自身即 `st8 = M.train_arm("A8", seed, a.steps, train_ids, 1e-5); M.fresh_state()`
    → train_arm 内首步 fresh_state＋torch.manual_seed(seed)＋同噪声缓存 step_noise(seed)＝A1 与 A8 配对有效·A8 段置于 A1 之后 0 改 A1 态（增段前后逐位同＝--selftest 核）。
A4 δ 件生成器 gen_delta＝212 件 `419cfd61e7d1fe9d` L434–436 逐字承引（manual_seed(seed + 11)／EPS×normalize(randn(8,n_in))·dim=1）·EPS＝1e-2＝212 件 L48 实读登记（队405 未核位·本窗登记）·与 run_c417.gen_delta 同式（--selftest 跨件对表）。
states 件升版 c1_states_v2（0 冒用 c1_states_v1 键位）：{"format":"c1_states_v2","seeds":[…],"states":{int seed:{"A1":[S,C],"A8":[S,C]}},"cache":…,"D_model_ref":…}·A1 键位＝v1 原样。
两运行器读法同步＝C3 侧 run_c417.py 读 v2（cell-on／NL-C 取 A1·sham 取 A8）；本件 state_a1() 供 C1 读出段/a6 子进程取 A1 视图。
出口：--selftest rc=0 自检达／rc=2 fail-loud。本地脚本名 0 与标准库同名。
"""
import hashlib
import json
import os
import sys

STATE_FORMAT_V2 = "c1_states_v2"
STATE_FORMAT_V1 = "c1_states_v1"
DELTA_FORMAT = "c417_delta_v1"
DELTA_FILE = "states_a4_delta.pt"
A4_EPS = 1e-2      # 212 件 L48 `S, S_EXT, LR, EPS, TRUNC, R = 30, 100, 1e-5, 1e-2, 64, 1999` 实读登记
RC_DONE, RC_FAIL = 0, 2


def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def fail(msg, code=RC_FAIL):
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (code, msg))
    sys.exit(code)


def gen_delta(seed, n_in, eps=A4_EPS):
    """A4 伪束 δ＝212 件 L434–436 在册定义逐字承引（0 改义）。"""
    import torch
    import torch.nn.functional as F
    gen = torch.Generator(device="cpu").manual_seed(seed + 11)
    return eps * F.normalize(torch.randn(8, int(n_in), generator=gen, dtype=torch.float64), dim=1)


def build_states_v2(R, M, a, payload, state_indices):
    """371 build_states（`688357a532d6ce48` L143–154）逐行承引＋A8 段：seeds 口径／train_ids／A1 训练调用 0 改·A1 之后同 seed 同 steps 训 A8。
    state_indices＝371 件同函数（调用方传 R371.state_indices·0 复制改写）。"""
    sk = R.sk if hasattr(R, "sk") else R.load_skeleton()
    seeds = state_indices(payload["state_set"]["n_states"], sk.SEEDS2)
    if a.backend == "synthetic" and a.max_states:
        seeds = seeds[:a.max_states]
    train_ids = M.torch.cat([M.ids_of(t) for t in M.texts["train"]], dim=1)
    states = {}
    for sd in seeds:
        st1, _, _ = M.train_arm("A1", sd, a.steps, train_ids, 1e-5)      # ＝371 L150 原行
        M.fresh_state()                                                   # ＝371 L151 原行
        st8, _, _ = M.train_arm("A8", sd, a.steps, train_ids, 1e-5)      # [队417] A8 加性式 sham 束·同 seed·同 steps·同 lr
        M.fresh_state()                                                   # [队417] 卸载回 pristine
        states[sd] = {"A1": st1, "A8": st8}
    return seeds, states


def a1_view(states):
    """C1 读出段／D_model 参照取 A1 视图（＝v1 时代 states[s] 同位）。"""
    return {s: states[s]["A1"] for s in states}


def state_a1(st_all, s):
    """a6 子进程回读：v1＝{seed:[S,C]}／v2＝{seed:{"A1":[S,C],"A8":[S,C]}} 两读兼容。"""
    ent = st_all["states"][int(s) if int(s) in st_all["states"] else str(s)]
    return ent["A1"] if isinstance(ent, dict) else ent


def dump_states_v2(path, seeds, states, cache, d_ref):
    import torch
    torch.save({"format": STATE_FORMAT_V2, "seeds": list(seeds),
                "states": {int(s): {"A1": [states[s]["A1"][0], states[s]["A1"][1]], "A8": [states[s]["A8"][0], states[s]["A8"][1]]} for s in seeds},
                "cache": {k: cache[k] for k in ("ids", "x", "y", "hpre", "T")},
                "D_model_ref": d_ref}, path)


def dump_delta(path, seeds, n_in, eps=A4_EPS):
    """A4 δ 件（逐 seed·依 seed+11·与训练态/步数无关）。"""
    import torch
    torch.save({"format": DELTA_FORMAT, "eps": eps, "n_in": int(n_in), "seed_rule": "manual_seed(seed + 11)〔212 件 L435〕",
                "deltas": {int(s): gen_delta(s, n_in, eps) for s in seeds}}, path)


def selftest(out):
    """CPU 合成径干跑：桩 M 上 371 build_states（底本只读 import）vs 本件 build_states_v2＝A1 态逐位同·A8 在位·v2 落盘回读·δ 跨件恒等。"""
    import importlib.util
    import torch
    d = os.path.join(out, "tiny_a8"); os.makedirs(d, exist_ok=True)
    R371 = "/home/z/my-project/experiments/预注册修订_不遗憾_鲍勃_20261223/生效前置_队371_20261224/run_c1_validity371.py"
    if sha16(R371) != "688357a532d6ce48":
        fail("底本 371 指纹漂移 %s" % sha16(R371))
    sp = importlib.util.spec_from_file_location("runner371_ro", R371); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)

    class M:   # 桩＝仅 build_states 所触接口（train_arm／fresh_state／ids_of／texts／torch）
        texts = {"train": ["a", "b"]}
        def __init__(self):
            self.calls = []
        def ids_of(self, t):
            return torch.tensor([[1, 2, 3]], dtype=torch.long)
        def fresh_state(self):
            self.calls.append("fresh")
        def train_arm(self, kind, seed, steps, train_ids, lr):
            self.calls.append((kind, seed, steps, int(train_ids.shape[1]), lr))
            g = torch.Generator().manual_seed(seed * 10 + (8 if kind == "A8" else 1))
            S = {str(k): 1 + 1e-2 * torch.randn(4, generator=g, dtype=torch.float64) for k in (("6", "7") if kind == "A8" else ("1", "2"))}
            C = {str(k): torch.randn(6, generator=g, dtype=torch.float64) for k in S}
            return (S, C), [], []
    payload = {"state_set": {"n_states": 3}}
    a = type("A", (), {"backend": "synthetic", "max_states": 2, "steps": 4})()
    m1, m2 = M(), M()
    m1.torch = m2.torch = torch
    Rb = R.load_runner336()                                           # ＝393 件同径（build_states 的 R 形参＝r336/r337 底本模块·非 371 件）
    seeds0, st0 = R.build_states(Rb, m1, a, payload)               # 底本径（只读 import·0 触）
    seeds1, st1 = build_states_v2(Rb, m2, a, payload, R.state_indices)
    a1_equal = seeds0 == seeds1 and all(all(torch.equal(st0[s][i][k], st1[s]["A1"][i][k]) for i in (0, 1) for k in st0[s][i]) for s in seeds0)
    a8_keys = all(sorted(st1[s]["A8"][0]) == ["6", "7"] for s in seeds1)
    calls = lambda m: [c for c in m.calls if c != "fresh"]
    pairing = calls(m1) == [("A1", s, 4, 6, 1e-5) for s in seeds1] and calls(m2) == [c for s in seeds1 for c in (("A1", s, 4, 6, 1e-5), ("A8", s, 4, 6, 1e-5))]
    p = os.path.join(d, "states_c1_v2.pt"); dump_states_v2(p, seeds1, st1, {"ids": 1, "x": 2, "y": 3, "hpre": 4, "T": 5}, {})
    back = torch.load(p, map_location="cpu", weights_only=False)
    roundtrip = back["format"] == STATE_FORMAT_V2 and all(torch.equal(back["states"][int(s)]["A8"][0]["6"], st1[s]["A8"][0]["6"]) for s in seeds1)
    view_ok = all(state_a1(back, s) is back["states"][int(s)]["A1"] and torch.equal(a1_view(st1)[s][1]["2"], st1[s]["A1"][1]["2"]) for s in seeds1)
    dp = os.path.join(d, "states_a4_delta.pt"); dump_delta(dp, seeds1, 6)
    dl = torch.load(dp, map_location="cpu", weights_only=False)["deltas"]
    c417 = "/home/z/my-project/experiments/C3回填落地_队417_鲍勃_20261225/run_c417.py"
    sp2 = importlib.util.spec_from_file_location("run_c417_ro", c417); C417 = importlib.util.module_from_spec(sp2); sp2.loader.exec_module(C417)
    delta_ok = all(torch.equal(dl[int(s)], C417.gen_delta(int(s), 6, 1e-2)) and float(dl[int(s)].norm(dim=1)[0]) == float(1e-2) for s in seeds1) and not torch.equal(dl[int(seeds1[0])], dl[int(seeds1[1])])
    res = {"schema": "c1_states_a8_417_selftest_v1", "self_sha16": sha16(os.path.abspath(__file__)), "base371_sha16": sha16(R371), "c417_sha16": sha16(c417),
           "seeds": seeds1, "n_states": len(seeds1), "steps_stub": 4, "A1_bitwise_equal_vs_371_build_states": a1_equal, "A8_keys_6_7": a8_keys,
           "A8_pairing_same_seed_steps_lr": pairing, "stub_calls": [list(c) if isinstance(c, tuple) else c for c in m2.calls],
           "v2_dump_roundtrip": roundtrip, "a1_view_ok": view_ok, "delta_crossfile_equal_and_eps": delta_ok,
           "states_file_sha16": sha16(p), "delta_file_sha16": sha16(dp), "eps_registered": A4_EPS,
           "pass": a1_equal and a8_keys and pairing and roundtrip and view_ok and delta_ok}
    with open(os.path.join(d, "tiny_a8_selftest_summary.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("selftest_a8 a1_equal=%s a8_keys=%s pairing=%s roundtrip=%s view=%s delta=%s pass=%s" % (a1_equal, a8_keys, pairing, roundtrip, view_ok, delta_ok, res["pass"]))
    return RC_DONE if res["pass"] else RC_FAIL


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--out", default="")
    a = ap.parse_args()
    sys.exit(selftest(a.out) if a.selftest else 0)
