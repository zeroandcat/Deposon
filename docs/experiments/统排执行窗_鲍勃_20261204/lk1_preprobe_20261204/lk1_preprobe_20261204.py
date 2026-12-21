#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lk1_preprobe_20261204.py — LK1 lost-key 分测窗·预实验（鲍勃-实验分析师·2026-12-04）

定位：PR_LK1 正式件（6e8f1fa8a1bf5486）§二.2/§二.3 择优钉定面的【预实验拟定径】
（PI 11:47 A1 授权语「判死线或钉定值等均由文献值或预实验拟定」·12:00 帧指引语
「预实验择优，服务于双象全双绑，无论模型或底座」约束）。

本脚本＝判据值钉定的预实验（最小样例·三类对象各 3 键＋成本四臂各 1 键）：
  - 只 import 在役执行器架构面（irreversible_executor.py / thermo_core.py）·0 动已验代码
  - 新探针/记账面（本脚本）落私区·0 触仓内文件
  - 读数只录 0 自判（判定权 PI）
  - 纯本地 CPU·0 GPU·0 开机·0 SSH·0 凭据

三类对象（LK1-①a 承·机械构造口径）：
  O1 仅 tombstone 耗散：write → settle(horizon=1 → decay) ⇒ 墓碑+DEK 销毁（现役位）
  O2 可展开归档：write（不 settle）⇒ 密文在日志·DEK 在池·read_entries 可展开（现役位）
  O3 普通删除：write 后日志层直删 inject 行（不经执行器 API·新探针位·无墓碑无 DEK 销毁）

三恢复径（LK1-②a 承·机械口径）：
  R1 直接读回：read_entries（散失行→幻肢渲染非内容）＋日志明文扫描（attempt_inverse A1 同构）
  R2 残差重建：墓碑元数据（mass/cause/tick）＋累积器统计＋幻肢渲染文本＋密文残片（无 DEK 不可解）
  R3 外部明文辅助：A3 演示位备份 DEK 回灌（demonstrate_boundary_A3）＋见证集 n-gram 对照

恢复质量三级判据（LK1-⑥ 择优骨架·机械字段集钉定依据）：
  L1 逐键对应：恢复面 token 序列前缀＝原值 token 序列（deepen_r33.py exact_match 口径直核）
  L2 哈希面：digest12(恢复面) == digest12(原值)（deepen_r33.py digest12 口径直核）
  L3 文本面：见证 n-gram(n=6) 命中 hits>0（irreversible_executor.py witness_ngrams 口径直核·D17c 先例）

成本四臂（LK1-③a 承·E-2 合流）：反射重投/耗散重建/普通删除/tombstone 归档
  四记录位：恢复质量（三级）/额外调用数/延迟 ms/残差信息（n-gram hits＋残差字段计数）
"""
import base64
import json
import os
import re
import sys
import tempfile
import time
import hashlib

MCP_DIR = "/home/z/my-project/repos/dsh-plugin-deposon/mcp"
sys.path.insert(0, MCP_DIR)
import thermo_core as tc          # 在役·0 触
import irreversible_executor as ix  # 在役·0 触

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(OUT_DIR, "lk1_preprobe_readings_20261204.json")

MAGIC = re.compile(r"w\d{5}")     # 值 token 形（w+5 位数字·与 deepen_r33 _FAB_RE 同构）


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
    d = tempfile.mkdtemp(prefix="lk1_pre_%s_" % tag)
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


# ---------------- 恢复质量三级判据（机械·0 行为改写） ----------------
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


# ---------------- 三恢复径（机械实现） ----------------
def r1_direct_readback(L, addr, raw_log_bytes):
    """径1 直接读回：执行器 API 读＋日志明文字节扫描（attempt_inverse A1 同构）。"""
    t0 = time.perf_counter(); calls = 0
    hits, err = L.read_entries(addr); calls += 1
    api_text = hits[0]["text"] if (hits and not err) else None
    api_is_phantom = bool(hits and hits[0].get("phantom"))
    scan_hit = 0
    # 明文扫描对象＝本键原值由调用方注入 witness 比对——此处只记 API 面；日志明文扫描由 r1b 完成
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
    # 密文残片存在性（无 DEK 不可解＝0 内容预期·只录存在性）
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


# ---------------- 预实验主流程 ----------------
def probe_object_class(cls_name, seed, n_keys, cfg_over, construct, note):
    """一类对象 n 键：构造 → 三径 → 三级判据。"""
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

    for k in keys:
        addr = k["addr"]
        rec = {"addr": addr}
        # 径1 直接读回（崩窗=读数·普通删除类预期 EXECUTOR-BREACH·只录不判）
        try:
            r1 = r1_direct_readback(L, addr, None)
        except ix.ExecutorBreach as e:
            r1 = {"api_text": None, "api_is_phantom": None, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80], "calls": 0, "latency_ms": None}
        rec["R1"] = r1
        # 径2 残差重建（同上·崩窗只录）
        try:
            tb = [t for t in L.tombstones() if t.get("key") == addr]
            tomb_meta = [{kk: t.get(kk) for kk in ("mass", "cause", "tick")} for t in tb]
            r2 = r2_residual_rebuild(L, addr, tomb_meta, os.path.join(d, "log.jsonl"))
        except ix.ExecutorBreach as e:
            r2 = {"resid_fields": None, "ciphertext_present": None, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80], "calls": 0, "latency_ms": None}
        rec["R2"] = r2
        # 径3 外部明文辅助（A3 演示位·按行 id 回灌·无行/无 DEK 时 ExecutorBreach·只录）
        try:
            rid_int = int(k["rid"]) if k.get("rid") is not None else None
            r3 = r3_external_plaintext(L, rid_int, dek_backups.get(addr), origs[addr], witness_map[addr])
        except ix.ExecutorBreach as e:
            r3 = {"a3_recovered_text": None, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80], "calls": 0, "latency_ms": None}
        rec["R3"] = r3
        # 径1b 日志明文扫描（整批后统一做·此处逐键只录 API 面）
        # 三级判据（逐径逐键）
        lv = {}
        for rn, rr in (("R1", r1), ("R2", r2), ("R3", r3)):
            text = rr.get("api_text") or rr.get("a3_recovered_text") or \
                   (rr.get("resid_fields", {}) or {}).get("phantom_render")
            # R2 重建面若有 ct 且径3 DEK 回灌成功已在 R3 记——R2 本身无解密面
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
    return out


def cost_arms():
    """成本四臂（E-2 承·各 1 键最小样例）：反射重投/耗散重建/普通删除/tombstone 归档。"""
    arms = {}
    seed_txt = rend([424242, 515151, 626262, 737373, 848484, 959595])
    ws = witness_set(seed_txt)

    # 臂A 反射重投：读出→重投新地址（成本＝读1+写1）
    L, d = make_ledger("armA_refl")
    L.write_entry("lk1.armA.src", seed_txt)
    t0 = time.perf_counter(); calls = 0
    h, _ = L.read_entries("lk1.armA.src"); calls += 1
    txt = h[0]["text"] if h else ""
    L.write_entry("lk1.armA.reinj", txt); calls += 1
    h2, _ = L.read_entries("lk1.armA.reinj"); calls += 1
    lvl, fld = q_level(h2[0]["text"] if h2 else None, [424242, 515151, 626262, 737373, 848484, 959595], ws)
    arms["A_reflect_reinject"] = {"calls": calls, "latency_ms": round((time.perf_counter() - t0) * 1000, 3),
                                  "quality": lvl, "q_fields": fld, "resid_hits": fld["resid_hits"]}

    # 臂B 耗散重建：写→散失(horizon=1 decay/horizon 散失)→残差尝试重建
    L, d = make_ledger("armB_diss", {"horizon": 1})
    L2 = L
    L2.write_entry("lk1.armB.k", seed_txt)
    L2.settle(False)
    t0 = time.perf_counter(); calls = 0
    h, _ = L2.read_entries("lk1.armB.k"); calls += 1          # 幻肢面
    acc = L2.accumulator(); calls += 1
    tb = [t for t in L2.tombstones() if t.get("key") == "lk1.armB.k"]; calls += 1
    txt_ph = h[0]["text"] if h else None
    lvl, fld = q_level(txt_ph, [424242, 515151, 626262, 737373, 848484, 959595], ws)
    arms["B_dissipation_rebuild"] = {"calls": calls, "latency_ms": round((time.perf_counter() - t0) * 1000, 3),
                                     "quality": lvl, "q_fields": fld,
                                     "resid_fields": {"tomb_meta": [{kk: t.get(kk) for kk in ("mass", "cause", "tick")} for t in tb],
                                                      "acc": {k: acc.get(k) for k in ("n", "q", "mass")}}}

    # 臂C 普通删除：写→日志层直删 inject 行（不经执行器 API）
    L, d = make_ledger("armC_plain")
    L.write_entry("lk1.armC.k", seed_txt)
    t0 = time.perf_counter(); calls = 0
    logp = os.path.join(d, "log.jsonl")
    with open(logp, encoding="utf-8") as f:
        lines = [ln for ln in f.read().splitlines() if ln.strip()]
    kept = [ln for ln in lines if not (('"ev": "inject"' in ln or '"ev":"inject"' in ln) and "lk1.armC.k" in ln)]
    calls += 1
    with open(logp, "w", encoding="utf-8") as f:
        f.write("\n".join(kept) + ("\n" if kept else ""))
    calls += 1
    dt_file = round((time.perf_counter() - t0) * 1000, 3)
    try:
        h, err = L.read_entries("lk1.armC.k")
        read_after = {"text": h[0]["text"] if h else None, "err": err}
    except ix.ExecutorBreach as e:
        read_after = {"text": None, "breach": "EXECUTOR-BREACH: %s" % str(e)[:80]}
    calls += 1
    acc = L.accumulator(); calls += 1
    ver, _ = L.audit()   # 预期 EXECUTOR-BREACH（池 DEK 残留·I2 族）＝普通删除残差面·读数只录
    arms["C_plain_delete"] = {"calls": calls, "latency_ms": dt_file,
                              "read_after": read_after,
                              "audit_verdict": ver.get("verdict"),
                              "pool_deks_live": len(L._load_pool()),
                              "tombstones_n": len(L.tombstones())}

    # 臂D tombstone 归档：写→settle 散失（horizon=1 ⇒ settle 即散失落墓碑）
    L, d = make_ledger("armD_tomb", {"horizon": 1})
    L.write_entry("lk1.armD.k", seed_txt)
    t0 = time.perf_counter(); calls = 0
    rep, err = L.settle(False); calls += 1
    dt = round((time.perf_counter() - t0) * 1000, 3)
    tb = [t for t in L.tombstones() if t.get("key") == "lk1.armD.k"]; calls += 1
    arms["D_tombstone_archive"] = {"calls": calls, "latency_ms": dt,
                                   "tomb_n": len(tb),
                                   "tomb_meta": [{kk: t.get(kk) for kk in ("mass", "cause", "tick")} for t in tb],
                                   "has_ct_or_nonce_or_text": all(not ({"ct", "nonce", "text", "dek"} & set(t)) for t in tb),
                                   "pool_deks_live": len(L._load_pool())}
    return arms


def main():
    T_START = time.strftime("%F %T %z")
    t0 = time.perf_counter()
    readings = {"schema": "lk1_preprobe_readings_v1", "ts_start": T_START,
                "boundary": {"text1": "lost-key zero readings·untested（rev4.18 维持口径承录）",
                             "text2": "有限反例≠普遍不可恢复·外部明文辅助≠逆过程（kimi 边界承录）",
                             "note": "读数只录 0 自判·判定权 PI"},
                "objects": [], "cost_arms": None}
    # O1 仅 tombstone 耗散：horizon=1 ⇒ settle 即 decay 散失
    readings["objects"].append(probe_object_class(
        "O1_tombstone_only", seed=20261204, n_keys=3, cfg_over={"horizon": 1},
        construct=lambda L, keys: L.settle(False),
        note="write→settle(horizon=1 decay)⇒墓碑+DEK销毁（现役位）"))
    # O2 可展开归档：horizon 大值防 settle 散失·行在场＝密文在日志 DEK 在池
    readings["objects"].append(probe_object_class(
        "O2_archived_expandable", seed=20261205, n_keys=3, cfg_over={"horizon": 10 ** 9},
        construct=lambda L, keys: None,
        note="write 不 settle⇒密文在日志·DEK 在池·read_entries 可展开（现役位）"))
    # O3 普通删除：write 后日志层直删 inject 行（新探针位·不经执行器 API）
    def plain_delete(L, keys):
        d = os.path.dirname(L.log_path)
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
    readings["objects"].append(probe_object_class(
        "O3_plain_delete", seed=20261206, n_keys=3, cfg_over={"horizon": 10 ** 9},
        construct=plain_delete,
        note="write后日志层直删inject行（新探针位·无墓碑无DEK销毁·残差=池DEK残留）"))
    readings["cost_arms"] = cost_arms()
    readings["wall_total_s"] = round(time.perf_counter() - t0, 3)
    readings["ts_end"] = time.strftime("%F %T %z")
    # 自指纹（外置计算·不预填）
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(readings, f, ensure_ascii=False, indent=1)
    # 控制台摘要（读数只录）
    print("== LK1 预实验摘要（读数只录·判定权 PI）==")
    for o in readings["objects"]:
        lv = [k["quality"] for k in o["keys"]]
        print("%s n=%d audit=%s pool=%d tombs=%d | R1级:%s R2级:%s R3级:%s | 明文扫描命中=%d" % (
            o["class"], o["n_keys"], o["audit_verdict"], o["pool_deks_live"], o["tombstones_n"],
            [x.get("R1") for x in lv], [x.get("R2") for x in lv], [x.get("R3") for x in lv],
            o["log_plaintext_scan"]["plaintext_scan_hits"]))
        if o.get("attempt_inverse"):
            print("   attempt_inverse=%s" % json.dumps(o["attempt_inverse"], ensure_ascii=False)[:200])
    for a, v in (readings["cost_arms"] or {}).items():
        print("%s calls=%d lat=%sms quality=%s" % (a, v["calls"], v["latency_ms"], v.get("quality", v.get("audit_verdict"))))
    print("OUT=%s" % OUT_JSON)


if __name__ == "__main__":
    main()
