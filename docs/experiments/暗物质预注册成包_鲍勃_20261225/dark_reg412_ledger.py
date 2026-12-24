#!/usr/bin/env python3
"""dark_reg412_ledger.py — 队412 暗物质四臂预注册·运行器增段件（候选态·0 生效·0 入管道·0 点火）

以队410 reg410_dark_ledger.py（`692140c0e2b8fcde`·形制底本·只读 0 触）形制为底另立新件＝承形不承值。
增段（回执_主控_队410验收 §二.1–4 定谳）＝
  ① `prereg` 行（先钉后跑落账位·含 pair_id／step_unit 增列）→ ② 生成步前 init_scope＋write_state
  ③ 生成步后 access 扫描（R1 独立检出器·B1 违例＝暗态且 admitted 行数）→ ④ r_count 由重放态表实计 0 另写。
本件＝纯 CPU·0 模型前向·0 下载·0 网络。冻结运行器 run_pr_contrast237.py `f775ef05d5ae2d52` 0 触（接入位＝本件由新运行器调用）。
"""
import hashlib
import json
import os
import random

LIGHT, DARK = "光空穴态", "暗物质态"
SIGNAL_SOURCES = ("prompt_text", "plugin_event", "other_model")   # R4 甲/乙/丙三读·取值之一·读法归 PI 0 钉


class RegError(Exception):
    """fail-loud：账面/一致性核不过即抛·调用方记 rc·0 吞错。"""


def _canon(row):
    return json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


class Ledger:
    """append-only hash 链账面（jsonl·逐行 {seq, kind, prev, row_sha, ...payload}）。"""

    def __init__(self, path, chain_id):
        self.path, self.chain_id = path, chain_id
        self.seq, self.prev, self._cache = 0, "0" * 64, None

    def recover(self):
        self.seq, self.prev, n = 0, "0" * 64, 0
        if not os.path.exists(self.path):
            return 0
        with open(self.path, encoding="utf-8") as f:
            for i, line in enumerate(f, 1):
                if not line.strip():
                    continue
                row = json.loads(line)
                body = {k: v for k, v in row.items() if k != "row_sha"}
                got = hashlib.sha256((_canon(body) + "|" + self.chain_id).encode("utf-8")).hexdigest()
                if row["seq"] != self.seq + 1 or row["prev"] != self.prev or row["row_sha"] != got:
                    raise RegError("ledger chain break at line %d" % i)
                self.seq, self.prev, n = row["seq"], row["row_sha"], n + 1
        self._cache = None
        return n

    def append(self, kind, payload):
        row = dict(payload)
        row["seq"], row["kind"], row["prev"] = self.seq + 1, kind, self.prev
        row["row_sha"] = hashlib.sha256((_canon(row) + "|" + self.chain_id).encode("utf-8")).hexdigest()
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(_canon(row) + "\n")
        self.seq, self.prev, self._cache = row["seq"], row["row_sha"], None
        return row

    def rows(self, kind=None):
        if self._cache is None:
            self._cache = []
            if os.path.exists(self.path):
                with open(self.path, encoding="utf-8") as f:
                    self._cache = [json.loads(l) for l in f if l.strip()]
        return [r for r in self._cache if kind is None or r["kind"] == kind]


def k_of(r_set, n, rule="half_up"):
    """k＝round(r_set·N)·取整规则登记值 half_up（回执_主控_队410验收 §二.4 采认）。"""
    if rule != "half_up":
        raise RegError("rounding rule not pinned: %s" % rule)
    return int(r_set * n + 0.5)


def select_random(units, k, seed):
    """臂 B 随机径：seed 伪随机无放回·抽样器标识随行。"""
    rng = random.Random(seed)
    return sorted(rng.sample(sorted(units), k)), "stdlib.random.Random(Mersenne Twister)"


def write_prereg(led, pair_id, pins, ts):
    """prereg 行：先钉后跑落账位。pins 内任一为 None（0 预填）即 fail-loud＝不得进入读数段（C-D4／D-D1／D-D2）。"""
    need = ("tau_jump", "delta", "r_grid", "n", "rounding", "sampler", "jump_form", "step_unit")
    miss = [k for k in need if pins.get(k) in (None, "", [])]
    if miss:
        raise RegError("prereg pins missing (0 预填·不得跑): %s" % miss)
    if pins["step_unit"] != "序列内 token 位置":
        raise RegError("prereg.step_unit != 采认草案钉甲「序列内 token 位置」")
    return led.append("prereg", dict({"pair_id": pair_id, "ts": ts}, **{k: pins[k] for k in need}))


def init_scope(led, run_id, pair_id, units, ts):
    return led.append("scope_init", {"run_id": run_id, "pair_id": pair_id, "ts": ts, "scope_n": len(units),
                                     "unit_ids": sorted(units), "state": LIGHT})


def write_state(led, run_id, pair_id, units, k, r_set, select, ts, rounding="half_up"):
    """rule:"random"→select.sampler/seed；rule:"induced"→select.signal_source 取三读之一（R4 读法归 PI·0 钉）。"""
    if select["rule"] == "random":
        if "sampler" not in select["evidence"] or "seed" not in select["evidence"]:
            raise RegError("B-D3 random path: sampler/seed missing")
    elif select["rule"] == "induced":
        src = select["evidence"].get("signal_source")
        if src not in SIGNAL_SOURCES:
            raise RegError("B-D4 induced path: signal_source unregistered or not in 3 readings: %r" % src)
    else:
        raise RegError("unknown rule %r" % select["rule"])
    return led.append("state_write", {
        "run_id": run_id, "pair_id": pair_id, "ts": ts, "scope_n": len(units), "k": k, "r_set": r_set,
        "rounding": rounding, "unit_ids": select["units"], "from_state": LIGHT, "to_state": DARK,
        "rule": select["rule"], "select": select["evidence"],
    })


def replay_state(led, run_id, units):
    """state(u) 重放＝scope_init 定初态→state_write 定暗态。"""
    states = {}
    for r in led.rows("scope_init"):
        if r["run_id"] == run_id:
            for u in r["unit_ids"]:
                states[u] = r["state"]
    for r in led.rows("state_write"):
        if r["run_id"] != run_id:
            continue
        for u in r["unit_ids"]:
            if u in states:
                states[u] = r["to_state"]
    return {u: states.get(u) for u in units}


def check_arm_a(led, run_id, units):
    """A-D2（r_count·N＝k·r_count 重放实计）＋ A-D4（state(u) 逐位可溯）。"""
    ini = [r for r in led.rows("scope_init") if r["run_id"] == run_id]
    if len(ini) != 1 or ini[0]["unit_ids"] != sorted(units) or ini[0]["scope_n"] != len(units):
        raise RegError("scope_init rows for run != 1 or scope mismatch: %d" % len(ini))
    wr = [r for r in led.rows("state_write") if r["run_id"] == run_id]
    if len(wr) != 1:
        raise RegError("state_write rows for run != 1: %d" % len(wr))
    states = replay_state(led, run_id, units)
    unregistered = sorted(u for u, s in states.items() if s is None)
    if unregistered:
        raise RegError("A-D4 state(u) without ledger row: %d units" % len(unregistered))
    n, k = len(units), int(wr[0]["k"])
    r_count = sum(1 for s in states.values() if s == DARK) / float(n)   # 实计·0 另写
    if not (abs(r_count * n - k) < 1e-12 and len(wr[0]["unit_ids"]) == k == len(set(wr[0]["unit_ids"]))):
        raise RegError("A-D2 r_count*N != k (%r vs %d)" % (r_count * n, k))
    return {"N": n, "k": k, "r_set": wr[0]["r_set"], "r_count": r_count, "rounding": wr[0]["rounding"]}


def check_pair(led, run_r, run_i):
    """B-D2 配对核：同 pair_id／同 U／同 k／同 r_set。"""
    a, b = check_arm_a(led, run_r, _units_of(led, run_r)), check_arm_a(led, run_i, _units_of(led, run_i))
    pr = [r for r in led.rows("scope_init") if r["run_id"] in (run_r, run_i)]
    same_pid = len({r.get("pair_id") for r in pr}) == 1 and pr[0].get("pair_id") is not None
    if not (same_pid and a["N"] == b["N"] and a["k"] == b["k"] and a["r_set"] == b["r_set"]
            and _units_of(led, run_r) == _units_of(led, run_i)):
        raise RegError("B-D2 pairing core failed")
    return {"pair_id": pr[0]["pair_id"], "pair_ok": True}


def _units_of(led, run_id):
    return [r for r in led.rows("scope_init") if r["run_id"] == run_id][0]["unit_ids"]


def access_scan(led, run_id, step, context_units, states):
    """生成步后访问扫描（案 R1 独立检出器·按交集计·不信构建器自报）。"""
    n = 0
    for u in context_units:
        if u in states:
            led.append("access", {"run_id": run_id, "step": step, "unit_id": u, "state": states[u],
                                  "channel": "context_or_label", "admitted": states[u] == DARK})
            n += 1
    return n


def check_b1(led, run_id):
    """B1 遮蔽成立核＝暗态且 admitted 的 access 行数＝0。"""
    viol = [r for r in led.rows("access") if r["run_id"] == run_id and r["state"] == DARK and r["admitted"] is True]
    return {"dark_access": len(viol), "b1_ok": len(viol) == 0}


def check_prereg_first(led):
    """D-D1／D-D2 机械核：prereg 行须先于一切 scope_init／access 行（链序可证）。"""
    rows = led.rows()
    pre = [r["seq"] for r in rows if r["kind"] == "prereg"]
    later = [r["seq"] for r in rows if r["kind"] in ("scope_init", "state_write", "access")]
    if len(pre) != 1 or (later and pre[0] > min(later)):
        raise RegError("prereg row missing or not first")
    return pre[0]
