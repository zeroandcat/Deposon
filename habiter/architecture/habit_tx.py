#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""habit_tx.py — A28 轮1 A-R1 事务落盘＋Causality 字段族落码＋版本化向前启用（机1 habit-SOTA迭代行使窗·爱丽丝 2026-12-14）

底本＝鲍勃_hablong读数迭代方案_20261214.md §二.1 A-R1（F1 实锚：hablong 6000 记录 causality 字段族全程 null·
  内链仅由 proof.tape_tip_after 序列＋运行时重放承载）＋kimi 双审修正吸收（版本化向前·0 回填 0 改写旧带）。
habsota_core.py（在册 v2 终态 `560ffd5e06dc10e7`）0 触 0 改——本件为**新增模块**·子类扩展：
  · TX_SCHEMA_VERSION = "habsota-tx/1.1"（版本化向前·新带新版本·旧带 v1.0 沿旧协议读·迁移矩阵见 PR_MGD7 §8）
  · TxFormationReducer.submit：canonical_event_hash 计算**前**填 causality.previous_event_hash/previous_tape_tip
    （=上记录 record_hash / 本提交 tip_before·哈希域覆盖＝防篡改面达 甲-6 因果引用完整性形态）
    ·causal_event_refs 语义：合法空 []（训练观察事件无因果引用·kimi Q2 genesis/空引用合法语义）·schema 版本入 header
  · accept：v1.1 形必查 causality 双指针非空（previous_event_hash/previous_tape_tip）·其余沿父校验
  · verify_from_genesis_causal：父校验族全承（规范编码/record_hash 链/logical_time 连续/event_id 唯一/
    状态哈希可重算/tip 链）＋**因果引用完整性三查**（prev_event_hash 连续/prev_tape_tip 连续/causal refs 已提交）
  · TxHabitEventTape：父 commit_transaction 形（tmp→fsync→原子 rename→目录 fsync）0 改语义·增 kill 注入测试钩
    （HABTX_KILLPOINT 环境门控·生产 0 设置＝0 开销·kill 矩阵专用·PR_MGD7 §8 预注册五点）
红线：canon X1–X10/X11（旧带 SEALED 0 触 0 改写·回填 0）/X12（PI slot/B2 0 继承）·写面限行使目录·0 凭据入件。
"""
import json
import os
import time
import hashlib

from habsota_core import (
    FailLoud, FormationReducer, HabitEventTape, GENESIS_TIP, SCHEMA_VERSION,
    canon, chash, ts, compute_canonical_hash, validate_envelope_schema,
    check_habit_context, dual_presence, PHANTOM_DUAL_ASPECTS, PHANTOM_MARKER,
)

TX_SCHEMA_VERSION = "habsota-tx/1.1"

# kill 注入测试钩点（HABTX_KILLPOINT 门控·生产环境恒不设置）
KILL_POINTS = ("after_tmp_write", "after_fsync", "before_rename", "after_rename",
               "recovery_rekill")


def _hook(point, state_dir, commit_idx=0):
    """测试钩：命中点（且 HABTX_KILL_AT 未设或＝当前提交序）写标记文件并挂起
    （harness 于窗口内 SIGKILL）·生产 env 不设置→no-op。"""
    kp = os.environ.get("HABTX_KILLPOINT", "")
    if not kp or kp != point:
        return
    _at = os.environ.get("HABTX_KILL_AT", "")
    if _at and int(_at) != commit_idx:
        return
    sd = state_dir or os.path.dirname(os.path.abspath(
        os.environ.get("HABTX_KILLMARK", "/tmp") ))
    try:
        os.makedirs(sd, exist_ok=True)
        with open(os.environ.get("HABTX_KILLMARK", os.path.join(sd, "mark")), "w") as f:
            f.write("%s idx=%s %s\n" % (point, commit_idx, ts()))
    except OSError:
        pass
    time.sleep(120)


class TxHabitEventTape(HabitEventTape):
    """父类事务形（tmp+fsync+rename）语义 0 改·仅增 kill 注入测试钩（环境门控）＋A-R2 埋点计数器。"""

    def __init__(self, path):
        super().__init__(path)
        self.stats = {"commits": 0, "fsync_file": 0, "fsync_dir": 0, "rename": 0,
                      "bytes_written": 0}

    def commit_transaction(self, expected_tip, committed_record):
        cur = self.tip_hash()
        if cur != expected_tip:
            raise FailLoud("TAPE_TIP_MISMATCH expected=%s cur=%s" % (expected_tip[:16], cur[:16]))
        with open(self.path, "r", encoding="utf-8") as f:
            old_bytes = f.read()
        tmp = self.path + ".tmp.%d.%d" % (os.getpid(), int(time.time() * 1000))
        _idx = self.stats["commits"] + 1
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(old_bytes)
                if not old_bytes.endswith("\n"):
                    f.write("\n")
                new_line = canon(committed_record) + "\n"
                f.write(new_line)
                self.stats["bytes_written"] += len(new_line.encode("utf-8"))
                _hook("after_tmp_write", os.path.dirname(self.path), _idx)
                f.flush()
                os.fsync(f.fileno())
                self.stats["fsync_file"] += 1
                _hook("after_fsync", os.path.dirname(self.path), _idx)
            _hook("before_rename", os.path.dirname(self.path), _idx)
            os.replace(tmp, self.path)
            self.stats["rename"] += 1
            _hook("after_rename", os.path.dirname(self.path), _idx)
            self._fsync_dir()
            self.stats["fsync_dir"] += 1
        except Exception:
            try:
                if os.path.exists(tmp):
                    os.unlink(tmp)
            except OSError:
                pass
            raise
        self.stats["commits"] += 1
        self._records = None
        return True


class TxFormationReducer(FormationReducer):
    """v1.1 形：submit 前填 causality 双指针（canonical hash 域覆盖）·accept 增 v1.1 必查。"""

    def accept(self, envelope, state):
        if envelope.get("header", {}).get("schema_version") == TX_SCHEMA_VERSION:
            c = envelope.get("causality") or {}
            if not c.get("previous_event_hash") or not c.get("previous_tape_tip"):
                return "REJECTED", "TX_CAUSALITY_PTR_MISSING"
        err = validate_envelope_schema(envelope)
        if err:
            if err == "schema_version_mismatch" and \
                    envelope.get("header", {}).get("schema_version") == TX_SCHEMA_VERSION:
                pass  # v1.1 向前版本放行（本 reducer 域内合法·迁移矩阵 PR_MGD7 §8）
            else:
                return "REJECTED", err
        cc = check_habit_context(envelope)
        if not cc["habit_context_present"]:
            return "REJECTED", "CONTEXT_INVALID_PRESENT:" + cc["detail"]
        if not cc["habit_context_shared"]:
            return "REJECTED", "CONTEXT_INVALID_SHARED:" + cc["detail"]
        if not cc["habit_text_empty"]:
            return "REJECTED", "CONTEXT_INVALID_TEXT:" + cc["detail"]
        dp = dual_presence(envelope.get("aspect_notes", {}))
        if not (dp["dual_present"] and dp["aspects_present"] == list(PHANTOM_DUAL_ASPECTS)
                and dp["marker"] == PHANTOM_MARKER and dp["notes_empty"]):
            return "REJECTED", "DUAL_ASPECT_INVALID"
        eid = envelope["header"]["event_id"]
        if not eid:
            return "REJECTED", "EVENT_ID_EMPTY"
        if self.tape.contains_event_id(eid):
            stored = self.tape.stored_hash(eid)
            recomputed = compute_canonical_hash(envelope)
            if stored == recomputed:
                return "IDEMPOTENT_NOOP", None
            return "REJECTED", "EVENT_ID_CONFLICT"
        for ref in envelope["causality"].get("causal_event_refs", []):
            ref_id = ref.get("event_id") if isinstance(ref, dict) else ref
            if ref_id and not self.tape.contains_event_id(ref_id):
                return "REJECTED", "CAUSAL_REF_UNCOMMITTED:" + str(ref_id)[:24]
        if state.get("frozen") and envelope["header"]["event_type"] != "ControlAudit":
            return "REJECTED", "ES4_KILLED_FROZEN"
        return "ACCEPTED_FOR_REDUCTION", None

    def submit(self, envelope, telemetry=None):
        """父逻辑同构复制＋A-R1 落码位：〔S1〕v1.1 版本戳〔S2〕causality 双指针填值（canonical hash 前）。"""
        self._init_cache()
        state = self.carrier.view()
        verdict, err = self.accept(envelope, state)
        if verdict == "IDEMPOTENT_NOOP":
            self.audit.append({"ts": ts(), "verdict": "IDEMPOTENT_NOOP",
                               "event_id": envelope["header"]["event_id"]})
            return {"verdict": "IDEMPOTENT_NOOP", "event_id": envelope["header"]["event_id"]}
        if verdict == "REJECTED":
            self.audit.append({"ts": ts(), "verdict": "REJECTED", "code": err,
                               "event_id": envelope["header"].get("event_id")})
            return {"verdict": "REJECTED", "code": err, "event_id": envelope["header"].get("event_id")}
        working = json.loads(json.dumps(state))
        lt = working["logical_time"] + 1
        envelope["commit_order"]["logical_time"] = lt
        # 〔S1〕schema 版本化向前启用（v1.1·只对新行使生效·旧带 0 触）
        envelope["header"]["schema_version"] = TX_SCHEMA_VERSION
        envelope["header"]["producer_protocol_version"] = TX_SCHEMA_VERSION
        # 〔S2〕A-R1 Causality 字段族落码：canonical hash 计算前填值（哈希域覆盖＝防篡改）
        envelope["causality"]["previous_event_hash"] = self._last_record_hash()
        envelope["causality"]["previous_tape_tip"] = self.tape.tip_hash()
        envelope["header"]["canonical_event_hash"] = compute_canonical_hash(envelope)
        try:
            nxt = self.reduce(working, envelope)
        except FailLoud as e:
            self.audit.append({"ts": ts(), "verdict": "REDUCE_FAIL", "err": str(e)[:120]})
            raise
        sh = chash(nxt)
        tip_before = self.tape.tip_hash()
        rh = HabitEventTape.record_hash(self._last_record_hash(), envelope)
        tip_after = HabitEventTape.tip_hash_step(tip_before, rh, sh)
        record = {
            "envelope": envelope,
            "proof": {"state_hash_before": working.get("last_state_hash"),
                      "state_hash_after": sh, "record_hash": rh, "tape_tip_after": tip_after},
        }
        self.tape.commit_transaction(tip_before, record)
        self.carrier.hold(nxt)
        self._records_cache.append(rh)
        if telemetry is not None:
            telemetry.observe_commit(record, nxt)
        return {"verdict": "COMMITTED", "event_id": envelope["header"]["event_id"],
                "logical_time": lt, "record_hash": rh[:16], "tape_tip_after": tip_after[:16],
                "state_hash_after": sh[:16]}


def verify_from_genesis_causal(tape, reducer):
    """v1.1 崩溃恢复校验族：父族全承＋因果引用完整性三查（甲-6 形态补位·F1 消位域）。"""
    recs = tape._load()
    if not recs or not recs[0].get("genesis"):
        raise FailLoud("TAPE_MISSING_OR_INVALID")
    tip = recs[0]["genesis_tip"]
    prev_rh = GENESIS_TIP
    prev_tip = GENESIS_TIP
    prev_eid = None
    seen_ids = set()
    lt_expected = 0
    causal_null = 0
    state = reducer.empty_state()
    for i, r in enumerate(recs[1:], start=1):
        env = r["envelope"]
        proof = r["proof"]
        eid = env["header"]["event_id"]
        if eid in seen_ids:
            raise FailLoud("REPLAY_EVENT_ID_DUP line=%d" % i)
        seen_ids.add(eid)
        sv = env["header"].get("schema_version")
        if sv == TX_SCHEMA_VERSION:
            c = env.get("causality") or {}
            # 查① previous_event_hash 连续性（=前记录 record_hash·首记录=genesis tip）
            if c.get("previous_event_hash") != prev_rh:
                raise FailLoud("CAUSAL_PREV_EVENT_HASH_MISMATCH line=%d" % i)
            # 查② previous_tape_tip 连续性（=前记录 tape_tip_after·首记录=genesis tip）
            if c.get("previous_tape_tip") != prev_tip:
                raise FailLoud("CAUSAL_PREV_TIP_MISMATCH line=%d" % i)
        else:
            causal_null += 1  # 旧版本记录（迁移矩阵：v1.0 null 合法·沿旧协议语义）
        rh = HabitEventTape.record_hash(prev_rh, env)
        if rh != proof["record_hash"]:
            raise FailLoud("REPLAY_RECORD_HASH_MISMATCH line=%d" % i)
        lt = env["commit_order"]["logical_time"]
        if lt != lt_expected + 1:
            raise FailLoud("REPLAY_LOGICAL_TIME_GAP line=%d" % i)
        lt_expected = lt
        # 查③ causal_event_refs 已提交完整性（含跨记录引用）
        for ref in (env.get("causality") or {}).get("causal_event_refs", []):
            ref_id = ref.get("event_id") if isinstance(ref, dict) else ref
            if ref_id and ref_id not in seen_ids:
                raise FailLoud("CAUSAL_REF_NOT_COMMITTED line=%d ref=%s" % (i, str(ref_id)[:24]))
        verdict, err = reducer.accept(env, state)
        if verdict == "REJECTED":
            raise FailLoud("REPLAY_REJECT line=%d code=%s" % (i, err))
        state = reducer.reduce(state, env)
        sh = chash(state)
        if sh != proof["state_hash_after"]:
            raise FailLoud("REPLAY_STATE_HASH_MISMATCH line=%d" % i)
        tip = HabitEventTape.tip_hash_step(tip, rh, sh)
        if tip != proof["tape_tip_after"]:
            raise FailLoud("REPLAY_TIP_MISMATCH line=%d" % i)
        prev_rh, prev_tip, prev_eid = rh, proof["tape_tip_after"], eid
    return {"ok": True, "records": len(recs) - 1, "tip": tip,
            "replayed_state_hash": chash(state), "schema": "causal_v11",
            "legacy_null_causality_records": causal_null}


def scan_half_records(path):
    """半条记录机械扫检：逐行 json 解析·genesis 外任一行不可解析＝半条 JSON（0 容忍）。"""
    bad = []
    n = 0
    with open(path, "r", encoding="utf-8") as f:
        for ln, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            n += 1
            try:
                json.loads(line)
            except Exception as e:
                bad.append({"line": ln, "err": type(e).__name__})
    return {"lines": n, "bad_lines": bad, "ok": len(bad) == 0}
