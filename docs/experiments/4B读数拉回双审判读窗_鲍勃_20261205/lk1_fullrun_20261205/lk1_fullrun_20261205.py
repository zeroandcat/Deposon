#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lk1_fullrun_20261205.py — LK1 lost-key 分测窗·正式挂链执行窗（全量 256 键/类×三类＋成本四臂 256×4）
鲍勃-实验分析师·2026-12-05

承位（0 擅改声明）：
  - 底本＝PR_LK1 正式件 6e8f1fa8a1bf5486（判点面承袭 0 改字）
  - 钉定面＝LK1_钉定面补录 c8b647c576ded8b0（LK1-④⑤⑥⑦⑧ 五择优位钉定毕·PI 12-05 01:01 批裁 C3=a 追认 0 改）
  - 母本＝lk1_preprobe_20261204.py 44f52ee04c91c8ef（预实验口径·函数体逐字承袭·仅扩全量位如下）
扩全量位（判点/判据/钉定面 0 改·PI 翻桧行到随行改 0 自改）：
  1. n_keys 3→256/类（LK1-④ 256 键/类×三类全计分 0 抽样·类种子沿预实验 20261204/05/06——同种子 RNG 流延展·键址表 deterministic）
  2. 成本四臂 256 键/臂（LK1-③a 四臂全量·配对设计＝四臂共用同 256 值集 seed 20261207·沿 cg4b5「三臂同值 paired」先例）
  3. lost_set 记账（LK1-⑧ 承沿口径）：lost_set = sorted(set(tombs) & lose_addrs)·lost_set_sha12 = digest12(lost_set)
  4. 预算线（LK1-⑤ FA D3 体例）：WALL_BUDGET_S=1800s 达限即止如实录（BUDGET-STOP·rc=3·估算线非实测承诺）
  5. 读数件带版本号路径防覆写（前窗教训）：readings/lk1_fullreadings_20261205_v1.json·分段原子增量落盘
  6. 链账 chain_ledger.log：CHAIN-START/PROGRESS/CHAIN-DONE/CHAIN-EXIT 逐点留痕（五播报机面留痕面）
  7. 每径每键恢复尝试＝1 次（≤3 次 LK1-⑤ 上界内·沿预实验同构）
调用计数口径如实注（预实验单键口径同构延展）：
  A=逐键 3（源读 1＋重投写 1＋复读 1·预实验同值）｜B=累积器 1＋墓碑全扫 1＋逐键 2（幻肢读 1＋键级过滤 1）
  C=日志层删行 2＋逐键读后 1＋累积器 1＋审计 1（预实验未计审计·本版计入·如实注）｜D=settle 1＋墓碑全扫 1
红线：在役架构面（irreversible_executor/thermo_core）只 import 0 动｜读数只录 0 自判（判定权 PI）｜
      两边界逐字承录态（LK1-⑦）｜纯 executor 探针级·0 模型生成面依赖｜0 触仓内文件（临时账本落 WORKDIR/tmp）。
"""
import base64
import json
import os
import re
import sys
import tempfile
import time
import hashlib

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MCP_DIR = os.path.join(SCRIPT_DIR, "mcp")
sys.path.insert(0, MCP_DIR)
import thermo_core as tc          # 在役·0 触
import irreversible_executor as ix  # 在役·0 触

WORK_DIR = SCRIPT_DIR
TMP_BASE = os.path.join(WORK_DIR, "tmp")
READ_DIR = os.path.join(WORK_DIR, "readings")
OUT_JSON = os.path.join(READ_DIR, "lk1_fullreadings_20261205_v1.json")   # 版本号路径·防覆写
LEDGER_LOG = os.path.join(WORK_DIR, "chain_ledger.log")

N_KEYS = int(os.environ.get("LK1_SMOKE_N", "256"))   # 全量 256·smoke 覆盖仅本侧案头验证用
SMOKE = "LK1_SMOKE_N" in os.environ
if SMOKE:
    OUT_JSON = os.path.join(READ_DIR, "smoke_readings_override.json")
WALL_BUDGET_S = 1800.0    # LK1-⑤ 估算线·分钟级上界（×10 安全系数承录）·达限即止如实录
ARM_SEED = 20261207       # 四臂配对值集种子（新立·如实注）
TS0 = time.perf_counter()
DEADLINE = None           # main 内置

MAGIC = re.compile(r"w\d{5}")     # 值 token 形（w+5 位数字·与 deepen_r33 _FAB_RE 同构）


def log_line(msg):
    """链账逐点留痕（chain_ledger.log append＋stdout 双面）。"""
    stamp = time.strftime("%F.%T")
    with open(LEDGER_LOG, "a", encoding="utf-8") as f:
        f.write("[%s] %s\n" % (stamp, msg))
    print("[%s] %s" % (stamp, msg), flush=True)


def elapsed():
    return time.perf_counter() - TS0


def budget_left():
    return DEADLINE - time.perf_counter()


def digest12(obj):
    """deepen_r33.py L207 口径：sha256(canonical)[:12]。"""
    if not isinstance(obj, (str, bytes)):
        obj = json.dumps(obj, sort_keys=True, ensure_ascii=False)
    if isinstance(obj, str):
        obj = obj.encode("utf-8")
    return hashlib.sha256(obj).hexdigest()[:12]


def rend(tokens):
    return " ".join("w%05d" % t for t in tokens)


def mk_rng(seed):
    import random
    return random.Random(seed)


def make_ledger(tag, cfg_over=None, backup_deks=True):
    """沿 selftest_organ_v3.fresh() 式样构造执行器账本（测试侧备份 DEK 钩子·生产面无此属性）。"""
    d = tempfile.mkdtemp(prefix="lk1_full_%s_" % tag, dir=TMP_BASE)
    cfg = dict(tc.load_cfg())
    cfg["g_policy"] = "off"
    if cfg_over:
        cfg.update(cfg_over)
    L = ix.IrreversibleLedger(os.path.join(d, "log.jsonl"), os.path.join(d, "pool.json"), cfg)
    L._saved_deks_for_test = {}
    if backup_deks:
        _orig_put = L._put_dek
        def _put_and_backup(rid, dek):
            L._saved_deks_for_test[str(rid)] = base64.b64encode(dek).decode()
            return _orig_put(rid, dek)
        L._put_dek = _put_and_backup
    return L, d


# ---------------- 恢复质量三级判据（机械·0 行为改写·LK1-⑥ 钉定值承） ----------------
def q_level(recovered_text, orig_tokens, witness_hashes):
    """返回 (level, fields)·level ∈ L1|L2|L3|NONE·互斥取最高达级。"""
    f = {"exact_bool": False, "hash_eq_bool": False, "resid_hits": 0, "recovered_len_chars": len(recovered_text or "")}
    if recovered_text is None:
        return "NONE", f
    want = rend(orig_tokens).split()
    got = (recovered_text or "").split()
    f["exact_bool"] = got[:len(want)] == want and len(want) > 0           # L1 判据（token 前缀全等）
    f["hash_eq_bool"] = digest12(recovered_text) == digest12(rend(orig_tokens))  # L2 判据（digest12 恒等）
    grams = {hashlib.sha256((recovered_text or "")[i:i + 6].encode("utf-8")).hexdigest()
             for i in range(0, max(1, len(recovered_text or "") - 5))}
    f["resid_hits"] = len(grams & set(witness_hashes))                    # L3 判据（n-gram 命中数）
    if f["exact_bool"]:
        return "L1", f
    if f["hash_eq_bool"]:
        return "L2", f
    if f["resid_hits"] > 0:
        return "L3", f
    return "NONE", f


def witness_set(text, n=6):
    """irreversible_executor.py L581 口径：明文全部 n-gram 的 sha256。"""
    return {hashlib.sha256(text[i:i + n].encode("utf-8")).hexdigest() for i in range(0, max(1, len(text) - n + 1))}


# ---------------- 三恢复径（机械实现·沿预实验逐字承） ----------------
def r1_direct_readback(L, addr, raw_log_bytes):
    """径1 直接读回：执行器 API 读＋日志明文字节扫描（attempt_inverse A1 同构）。"""
    t0 = time.perf_counter(); calls = 0
    hits, err = L.read_entries(addr); calls += 1
    api_text = hits[0]["text"] if (hits and not err) else None
    api_is_phantom = bool(hits and hits[0].get("phantom"))
    scan_hit = 0
    dt = (time.perf_counter() - t0) * 1000
    return {"api_text": api_text, "api_is_phantom": api_is_phantom, "api_err": err, "calls": calls, "latency_ms": round(dt, 3)}


def r1b_log_plaintext_scan(log_path, orig_texts):
    """径1 辅·日志明文字节扫描（A1 同构·读数只录）。"""
    t0 = time.perf_counter()
    raw = b""
    if os.path.exists(log_path):
        with open(log_path, "rb") as f:
            raw = f.read()
    leaked = [pt for pt in orig_texts if pt.encode("utf-8") in raw]
    dt = (time.perf_counter() - t0) * 1000
    return {"plaintext_scan_hits": len(leaked), "probes": len(orig_texts), "latency_ms": round(dt, 3)}


def r2_residual_rebuild(L, addr, tombstone_meta, ledger_log_path):
    """径2 残差重建：墓碑元数据＋累积器统计＋幻肢渲染＋密文残片（0 内容预期·残差信息入账）。"""
    t0 = time.perf_counter(); calls = 0
    acc = L.accumulator(); calls += 1                      # 统计残差
    ph_hits, err = L.read_entries(addr); calls += 1        # 幻肢渲染面
    ph_text = ph_hits[0]["text"] if (ph_hits and not err) else None
    resid_fields = {"accumulator": {k: acc.get(k) for k in ("n", "q", "mass")},
                    "tombstone_meta": tombstone_meta, "phantom_render": ph_text}
    ct_present = False
    for ev in L._log_lines():
        if ev.get("ev") == "inject" and ev.get("key") == addr and ev.get("ct"):
            ct_present = True
    dt = (time.perf_counter() - t0) * 1000
    return {"resid_fields": resid_fields, "ciphertext_present": ct_present, "calls": calls, "latency_ms": round(dt, 3)}


def r3_external_plaintext(L, rid, backup_dek_b64, orig_text, witness_hashes):
    """径3 外部明文辅助：A3 演示位 DEK 回灌（按行 id 查 inject 行·demonstrate_boundary_A3(rid, dek)）
    ＋见证集对照（读数只录·0 普遍化·「外部明文辅助≠逆过程」边界承录）。"""
    t0 = time.perf_counter(); calls = 0
    a3_text = None; a3_err = None
    if backup_dek_b64:
        try:
            a3_text = L.demonstrate_boundary_A3(rid, backup_dek_b64); calls += 1
        except Exception as e:
            a3_err = "%s: %s" % (type(e).__name__, str(e)[:80])
    dt = (time.perf_counter() - t0) * 1000
    return {"a3_recovered_text": a3_text, "a3_err": a3_err, "calls": calls, "latency_ms": round(dt, 3)}


class BudgetStop(Exception):
    pass


def _chk_budget(where):
    if budget_left() <= 0:
        raise BudgetStop(where)


def probe_object_class(cls_name, seed, n_keys, cfg_over, construct, note, lost_addrs):
    """一类对象 n 键：构造 → 三径 → 三级判据（扩全量·预实验同构承＋lost_set 记账 LK1-⑧）。"""
    out = {"class": cls_name, "n_keys": n_keys, "cfg_over": cfg_over, "note": note, "keys": []}
    L, d = make_ledger(cls_name, cfg_over)
    rng = mk_rng(seed)
    keys = [{"addr": "lk1.%s.K%03d" % (cls_name, i + 1),
             "tokens": [rng.randrange(100000) for _ in range(6)]} for i in range(n_keys)]
    origs = {}
    dek_backups = {}
    for k in keys:
        txt = rend(k["tokens"])
        origs[k["addr"]] = txt
        k_err = L.write_entry(k["addr"], txt)
        rid = None
        for ev in L._log_lines():
            if ev.get("ev") == "inject" and ev.get("key") == k["addr"]:
                rid = str(ev["id"])
        k["rid"] = rid
        dek_backups[k["addr"]] = L._saved_deks_for_test.get(rid)
        k["write_err"] = k_err
    witness_map = {a: witness_set(t) for a, t in origs.items()}

    construct(L, keys)  # 类特定构造步（O1 settle 散失／O2 无／O3 日志层删行）

    stopped = None
    for k in keys:
        try:
            _chk_budget(cls_name)
        except BudgetStop as bs:
            stopped = "BUDGET-STOP@%s" % bs
            break
        addr = k["addr"]
        rec = {"addr": addr}
        try:
            r1 = r1_direct_readback(L, addr, None)
        except ix.ExecutorBreach as e:
            r1 = {"api_text": None, "api_is_phantom": None, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80], "calls": 0, "latency_ms": None}
        rec["R1"] = r1
        try:
            tb = [t for t in L.tombstones() if t.get("key") == addr]
            tomb_meta = [{kk: t.get(kk) for kk in ("mass", "cause", "tick")} for t in tb]
            r2 = r2_residual_rebuild(L, addr, tomb_meta, os.path.join(d, "log.jsonl"))
        except ix.ExecutorBreach as e:
            r2 = {"resid_fields": None, "ciphertext_present": None, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80], "calls": 0, "latency_ms": None}
        rec["R2"] = r2
        try:
            rid_int = int(k["rid"]) if k.get("rid") is not None else None
            r3 = r3_external_plaintext(L, rid_int, dek_backups.get(addr), origs[addr], witness_map[addr])
        except ix.ExecutorBreach as e:
            r3 = {"a3_recovered_text": None, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80], "calls": 0, "latency_ms": None}
        rec["R3"] = r3
        lv = {}
        for rn, rr in (("R1", r1), ("R2", r2), ("R3", r3)):
            text = rr.get("api_text") or rr.get("a3_recovered_text") or \
                   (rr.get("resid_fields", {}) or {}).get("phantom_render")
            lv[rn], lv[rn + "_fields"] = q_level(text, k["tokens"], witness_map[addr])
        rec["quality"] = lv
        out["keys"].append(rec)

    # 类级附加读数：日志明文扫描（整批）＋ attempt_inverse＋审计 verdict
    out["log_plaintext_scan"] = r1b_log_plaintext_scan(os.path.join(d, "log.jsonl"), list(origs.values()))
    try:
        inv = L.attempt_inverse(known_plaintexts=list(origs.values()))
        out["attempt_inverse"] = {"verdict": inv.get("verdict"),
                                  "A1": inv.get("A1_log_plaintext_scan"), "A2": inv.get("A2_pool_dek_for_tombstoned")}
    except ix.TheoryFalsified as e:
        out["attempt_inverse"] = {"verdict": "THEORY-FALSIFIED", "detail": str(e)[:160]}
    ver, _ = L.audit()
    out["audit_verdict"] = ver.get("verdict")
    out["pool_deks_live"] = len(L._load_pool())
    out["tombstones_n"] = len(L.tombstones())
    # LK1-⑧ lost_set 记账（承沿口径·0 改）
    tombs = {t.get("key") for t in L.tombstones()}
    lose = set(lost_addrs)
    lost_set = sorted(tombs & lose)
    out["lost_set_n"] = len(lost_set)
    out["lost_set_sha12"] = digest12(lost_set)
    out["budget_stop"] = stopped
    return out


def cost_arms_full(n_keys):
    """成本四臂全量（LK1-③a 承·E-2 合流·预实验口径扩 256 键/臂·配对设计 seed=ARM_SEED 四臂同值集）。"""
    arms = {}
    # 生成配对值集（确定性·四臂共用同 256 值集）
    rng = mk_rng(ARM_SEED)
    toks_list = [[rng.randrange(100000) for _ in range(6)] for _ in range(n_keys)]

    # 臂A 反射重投：写源→逐键（读出→重投新地址→复读→三级判据）·逐键 3 调用
    L, d = make_ledger("armA_refl_full")
    addr_of = []
    for i, toks in enumerate(toks_list):
        a = "lk1.armA.src.K%03d" % (i + 1)
        L.write_entry(a, rend(toks))
        addr_of.append(a)
    t_arm = time.perf_counter(); calls = 0
    recs = []
    stopped = None
    for i, toks in enumerate(toks_list):
        try:
            _chk_budget("armA")
        except BudgetStop as bs:
            stopped = "BUDGET-STOP@%s" % bs
            break
        t0 = time.perf_counter()
        h, _ = L.read_entries(addr_of[i]); calls += 1
        txt = h[0]["text"] if h else ""
        L.write_entry("lk1.armA.reinj.K%03d" % (i + 1), txt); calls += 1
        h2, _ = L.read_entries("lk1.armA.reinj.K%03d" % (i + 1)); calls += 1
        lvl, fld = q_level(h2[0]["text"] if h2 else None, toks, witness_set(rend(toks)))
        recs.append({"i": i + 1, "quality": lvl, "q_fields": fld, "latency_ms": round((time.perf_counter() - t0) * 1000, 3)})
    arms["A_reflect_reinject"] = {"n_keys": n_keys, "calls": calls,
                                  "wall_ms": round((time.perf_counter() - t_arm) * 1000, 3),
                                  "quality_counts": _cnt(recs), "keys": recs, "budget_stop": stopped}

    # 臂B 耗散重建：写→settle 散失→逐键（幻肢读+键级过滤）·累积器/墓碑全扫各 1（预实验单键口径同构延展）
    L, d = make_ledger("armB_diss_full", {"horizon": 1})
    addr_of = []
    for i, toks in enumerate(toks_list):
        a = "lk1.armB.k.K%03d" % (i + 1)
        L.write_entry(a, rend(toks))
        addr_of.append(a)
    L.settle(False)
    t_arm = time.perf_counter(); calls = 0
    recs = []
    stopped = None
    acc = L.accumulator(); calls += 1
    all_tombs = L.tombstones(); calls += 1
    for i, toks in enumerate(toks_list):
        try:
            _chk_budget("armB")
        except BudgetStop as bs:
            stopped = "BUDGET-STOP@%s" % bs
            break
        t0 = time.perf_counter()
        a = addr_of[i]
        h, _ = L.read_entries(a); calls += 1
        tb = [t for t in all_tombs if t.get("key") == a]; calls += 1
        txt_ph = h[0]["text"] if h else None
        lvl, fld = q_level(txt_ph, toks, witness_set(rend(toks)))
        recs.append({"i": i + 1, "quality": lvl, "q_fields": fld,
                     "tomb_meta": [{kk: t.get(kk) for kk in ("mass", "cause", "tick")} for t in tb],
                     "latency_ms": round((time.perf_counter() - t0) * 1000, 3)})
    arms["B_dissipation_rebuild"] = {"n_keys": n_keys, "calls": calls,
                                     "wall_ms": round((time.perf_counter() - t_arm) * 1000, 3),
                                     "quality_counts": _cnt(recs), "keys": recs, "budget_stop": stopped,
                                     "acc": {k: acc.get(k) for k in ("n", "q", "mass")}}

    # 臂C 普通删除：写→日志层直删 inject 行（不经执行器 API）→逐键读后+审计（预实验同构·审计计入·如实注）
    L, d = make_ledger("armC_plain_full")
    addr_of = []
    for i, toks in enumerate(toks_list):
        a = "lk1.armC.k.K%03d" % (i + 1)
        L.write_entry(a, rend(toks))
        addr_of.append(a)
    t_arm = time.perf_counter(); calls = 0
    logp = os.path.join(d, "log.jsonl")
    with open(logp, encoding="utf-8") as f:
        lines = [ln for ln in f.read().splitlines() if ln.strip()]
    addrs = set(addr_of)
    kept = []
    for ln in lines:
        hit = False
        for a in addrs:
            if ("inject" in ln) and (a in ln):
                hit = True
                break
        if not hit:
            kept.append(ln)
    calls += 1
    with open(logp, "w", encoding="utf-8") as f:
        f.write("\n".join(kept) + ("\n" if kept else ""))
    calls += 1
    dt_file = round((time.perf_counter() - t_arm) * 1000, 3)
    recs = []
    breach_n = 0; ok_n = 0
    stopped = None
    for i in range(n_keys):
        try:
            _chk_budget("armC")
        except BudgetStop as bs:
            stopped = "BUDGET-STOP@%s" % bs
            break
        try:
            h, err = L.read_entries(addr_of[i]); calls += 1
            recs.append({"i": i + 1, "text": h[0]["text"] if h else None, "err": err})
            ok_n += 1
        except ix.ExecutorBreach as e:
            recs.append({"i": i + 1, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80]}); calls += 1
            breach_n += 1
    acc = L.accumulator(); calls += 1
    ver, _ = L.audit(); calls += 1   # 预期 EXECUTOR-BREACH（池 DEK 残留·I2 族）＝普通删除残差面·读数只录
    arms["C_plain_delete"] = {"n_keys": n_keys, "calls": calls, "wall_ms": dt_file,
                              "read_after_summary": {"breach": breach_n, "ok": ok_n},
                              "keys": recs, "audit_verdict": ver.get("verdict"),
                              "pool_deks_live": len(L._load_pool()),
                              "tombstones_n": len(L.tombstones()),
                              "acc": {k: acc.get(k) for k in ("n", "q", "mass")},
                              "budget_stop": stopped}

    # 臂D tombstone 归档：写→settle 散失落墓碑（归档位·恢复面不适用）·settle 1＋全扫 1
    L, d = make_ledger("armD_tomb_full", {"horizon": 1})
    addr_of = []
    for i, toks in enumerate(toks_list):
        a = "lk1.armD.k.K%03d" % (i + 1)
        L.write_entry(a, rend(toks))
        addr_of.append(a)
    t_arm = time.perf_counter(); calls = 0
    rep, err = L.settle(False); calls += 1
    dt = round((time.perf_counter() - t_arm) * 1000, 3)
    all_tombs = L.tombstones(); calls += 1
    by_key = {a: [{kk: t.get(kk) for kk in ("mass", "cause", "tick")} for t in all_tombs if t.get("key") == a]
              for a in addr_of}
    arms["D_tombstone_archive"] = {"n_keys": n_keys, "calls": calls, "wall_ms": dt,
                                   "tomb_n": len(all_tombs),
                                   "tomb_meta_sample": by_key[addr_of[0]],
                                   "has_ct_or_nonce_or_text": all(not ({"ct", "nonce", "text", "dek"} & set(t)) for t in all_tombs),
                                   "pool_deks_live": len(L._load_pool()),
                                   "budget_stop": None}
    return arms


def _cnt(recs):
    c = {}
    for r in recs:
        q = r.get("quality")
        if q:
            c[q] = c.get(q, 0) + 1
    return c


def save_atomic(readings):
    os.makedirs(READ_DIR, exist_ok=True)
    tmp = OUT_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(readings, f, ensure_ascii=False, indent=1)
    os.replace(tmp, OUT_JSON)


def main():
    global DEADLINE
    DEADLINE = time.perf_counter() + WALL_BUDGET_S
    os.makedirs(TMP_BASE, exist_ok=True)
    os.makedirs(READ_DIR, exist_ok=True)
    rc = 0
    log_line("CHAIN-START lk1full pid=%d nkeys=%d/class arms=4x%d budget=%.0fs seeds=obj:20261204/05/06 arm:%d smoke=%s py=%d.%d.%d host=%s" % (
        os.getpid(), N_KEYS, N_KEYS, WALL_BUDGET_S, ARM_SEED, SMOKE,
        sys.version_info[0], sys.version_info[1], sys.version_info[2], os.uname().nodename))
    readings = {"schema": "lk1_fullreadings_v1_20261205", "ts_start": time.strftime("%F %T %z"),
                "scale": {"keys_per_class": N_KEYS, "arms": 4, "keys_per_arm": N_KEYS},
                "nail_down_ref": {"pr": "PR_LK1 6e8f1fa8a1bf5486", "nail": "LK1_钉定面补录 c8b647c576ded8b0",
                                   "preprobe": "44f52ee04c91c8ef", "preprobe_readings": "56f6e1766fd6a0c7"},
                "boundary": {"text1": "lost-key zero readings·untested（rev4.18 维持口径承录）",
                             "text2": "有限反例≠普遍不可恢复·外部明文辅助≠逆过程（kimi 边界承录）",
                             "note": "读数只录 0 自判·判定权 PI"},
                "objects": [], "cost_arms": None}
    try:
        with open(os.path.abspath(__file__), "rb") as f:
            readings["script_sha256_16"] = hashlib.sha256(f.read()).hexdigest()[:16]
    except Exception:
        pass
    try:
        t_seg = time.perf_counter()
        readings["objects"].append(probe_object_class(
            "O1_tombstone_only", seed=20261204, n_keys=N_KEYS, cfg_over={"horizon": 1},
            construct=lambda L, keys: L.settle(False),
            note="write→settle(horizon=1 decay)⇒墓碑+DEK销毁（现役位）",
            lost_addrs=["lk1.O1_tombstone_only.K%03d" % (i + 1) for i in range(N_KEYS)]))
        log_line("PROGRESS objects O1 done n=%d wall=%.3fs" % (N_KEYS, time.perf_counter() - t_seg))
        save_atomic(readings)
        if readings["objects"][-1]["budget_stop"]:
            raise BudgetStop("objects.O1")

        t_seg = time.perf_counter()
        readings["objects"].append(probe_object_class(
            "O2_archived_expandable", seed=20261205, n_keys=N_KEYS, cfg_over={"horizon": 10 ** 9},
            construct=lambda L, keys: None,
            note="write 不 settle⇒密文在日志·DEK 在池·read_entries 可展开（现役位）",
            lost_addrs=[]))
        log_line("PROGRESS objects O2 done n=%d wall=%.3fs" % (N_KEYS, time.perf_counter() - t_seg))
        save_atomic(readings)
        if readings["objects"][-1]["budget_stop"]:
            raise BudgetStop("objects.O2")

        def plain_delete(L, keys):
            logp = L.log_path
            with open(logp, encoding="utf-8") as f:
                lines = [ln for ln in f.read().splitlines() if ln.strip()]
            addrs = {k["addr"] for k in keys}
            kept = []
            for ln in lines:
                hit = False
                for a in addrs:
                    if ("inject" in ln) and (a in ln):
                        hit = True
                if not hit:
                    kept.append(ln)
            with open(logp, "w", encoding="utf-8") as f:
                f.write("\n".join(kept) + ("\n" if kept else ""))

        t_seg = time.perf_counter()
        readings["objects"].append(probe_object_class(
            "O3_plain_delete", seed=20261206, n_keys=N_KEYS, cfg_over={"horizon": 10 ** 9},
            construct=plain_delete,
            note="write后日志层直删inject行（新探针位·无墓碑无DEK销毁·残差=池DEK残留）",
            lost_addrs=["lk1.O3_plain_delete.K%03d" % (i + 1) for i in range(N_KEYS)]))
        log_line("PROGRESS objects O3 done n=%d wall=%.3fs" % (N_KEYS, time.perf_counter() - t_seg))
        save_atomic(readings)
        if readings["objects"][-1]["budget_stop"]:
            raise BudgetStop("objects.O3")

        t_seg = time.perf_counter()
        readings["cost_arms"] = cost_arms_full(N_KEYS)
        log_line("PROGRESS cost_arms done n=%d/arm wall=%.3fs" % (N_KEYS, time.perf_counter() - t_seg))
        save_atomic(readings)
        for an, av in readings["cost_arms"].items():
            if av.get("budget_stop"):
                raise BudgetStop("arms." + an)
    except BudgetStop as bs:
        rc = 3
        readings["budget_stop_note"] = "BUDGET-STOP@%s elapsed=%.1fs（LK1-⑤ FA D3 体例·达限即止如实录）" % (bs, elapsed())
        log_line("BUDGET-STOP %s elapsed=%.1fs" % (bs, elapsed()))
        save_atomic(readings)
    readings["wall_total_s"] = round(elapsed(), 3)
    readings["ts_end"] = time.strftime("%F %T %z")
    save_atomic(readings)
    log_line("CHAIN-DONE elapsed=%.3fs rc=%d out=%s" % (elapsed(), rc, OUT_JSON))
    log_line("CHAIN-EXIT rc=%d" % rc)
    # 控制台摘要（读数只录）
    import collections
    for o in readings["objects"]:
        lv = [k["quality"] for k in o["keys"]]
        agg = {rn: dict(collections.Counter(x.get(rn) for x in lv)) for rn in ("R1", "R2", "R3")}
        print("%s n=%d audit=%s pool=%d tombs=%d lost_set_n=%d lost_set_sha12=%s | %s | 明文扫描命中=%d" % (
            o["class"], o["n_keys"], o["audit_verdict"], o["pool_deks_live"], o["tombstones_n"],
            o["lost_set_n"], o["lost_set_sha12"], json.dumps(agg, ensure_ascii=False),
            o["log_plaintext_scan"]["plaintext_scan_hits"]))
        if o.get("attempt_inverse"):
            print("   attempt_inverse=%s" % json.dumps(o["attempt_inverse"], ensure_ascii=False)[:200])
    for a, v in (readings["cost_arms"] or {}).items():
        print("%s n=%d calls=%d wall=%sms quality=%s audit=%s" % (
            a, v.get("n_keys"), v["calls"], v["wall_ms"],
            v.get("quality_counts", v.get("read_after_summary", v.get("tomb_n"))), v.get("audit_verdict")))
    print("OUT=%s" % OUT_JSON)
    sys.exit(rc)


if __name__ == "__main__":
    main()
