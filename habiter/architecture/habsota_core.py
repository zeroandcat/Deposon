#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""habsota_core.py — habit-herald 魔改实施·habit 层七模块（机1 habitSOTA魔改实施行使窗·爱丽丝 2026-12-14）

定案件甲域实施（kimi主决窗定案件 9ad9c408ffb90a70·九度追认达 00:37:51）·条款落码 0 值面 0 阈值：
  甲-1 五层单向归约＋执行回馈闭环（transformer 外·事件驱动·对主干只读观察无参数回写）
  甲-2 七模块＝HabitStateCarrier/CueRegistry/RoutineLedger/RewardAllocator/FormationReducer
       （唯一状态迁移提交者）/HabitTelemetry/HabitEventTape·守恒账本不入七模块·「空壁织构」不启用
  甲-3 dual_presence 四键不动（VENDOR 语义面锚 99f2db439b346a77）＋habit_context 根部唯一共享
       ＋三新校验键 habit_context_present/shared/habit_text_empty·守恒核零触
  甲-4 H′ 四件＝重复计数/自动性时序/触发精度/误触发率·event_id 幂等·分母不可用返回未定义
  甲-5 归约循环＝验收→确定性排序(input_sequence)→归约→原子提交→遥测挂钩·logical_time 提交序时钟
  甲-6 持久化＝tmp+fsync+rename 整代原子替换·record_hash/tape_tip 链·genesis 重放验证（fail-loud 不截尾）
  甲-7 训练双流分立（run_id+step_id 关联·不共写事务）＋ES4_NONFINITE 联动（KILLED_FROZEN）
  甲-8 成对评测协议（pair_id/B8 三段/gaps[] 三处同步·不零填充）
红线：canon X1–X10（单绑态 0 设定/象注位漂移 0/守恒核 0 触/回射携数据 0/词面层 0 混用/
  管制词 0/反解器 0/以太混同 0/维度另立 0/容器改写器 0·「空壁织构」不启用）＋A1–A12 挂靠。
"""
import json
import os
import time
import hashlib

SCHEMA_VERSION = "habsota/1.0"
PHANTOM_MARKER = "⟨幻肢⟩"
PHANTOM_ASPECT_MICRO = "micro"
PHANTOM_ASPECT_MACRO = "macro"
PHANTOM_DUAL_ASPECTS = (PHANTOM_ASPECT_MICRO, PHANTOM_ASPECT_MACRO)
GENESIS_TIP = hashlib.sha256("habsota-genesis".encode("utf-8")).hexdigest()

# ---VENDOR-BEGIN (preview.16 candidate c6328150 · mcp/phantom_limb.py 函数段 L43-69 语义面 · sha256_16=99f2db439b346a77) ---
PHANTOM_ASPECT_KEYS = (PHANTOM_ASPECT_MICRO, PHANTOM_ASPECT_MACRO)


def dual_presence(aspect_note):
    """二象双绑面机械校验（必要检查·非充分证·判读权 PI/主控验收位·0 值面判定）。

    四键不动（甲-3·preview.16 已复验接口 0 改写）：dual_present / aspects_present（micro→macro 序）
    / marker ⟨幻肢⟩ / notes_empty。
    """
    notes = aspect_note if isinstance(aspect_note, dict) else {}
    present = [a for a in PHANTOM_ASPECT_KEYS if a in notes]
    return {
        "dual_present": len(present) == len(PHANTOM_ASPECT_KEYS),
        "aspects_present": present,
        "marker": PHANTOM_MARKER,
        "notes_empty": all(
            not isinstance(notes.get(a), str) or notes.get(a) == ""
            for a in PHANTOM_ASPECT_KEYS
        ),
    }
# ---VENDOR-END ---


class FailLoud(Exception):
    """不可恢复机械失败（fail-loud·0 掩盖 0 兜底）"""


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def chash(obj):
    return hashlib.sha256(canon(obj).encode("utf-8")).hexdigest()


def ts():
    return time.strftime("%F %T")


# ─────────────────────────────────────────────────────────────
# 事件协议（甲-5 事件类型注册表·未知类型 REJECTED）
# 每型＝(必需 context 引用, 必需 payload 字段, 状态迁移语义)
# ─────────────────────────────────────────────────────────────
EVENT_TYPES = {
    # cue 协议族
    "CueRegistered":        {"ctx": ("habit_id", "cue_id"), "payload": ("definition_ref",)},
    "CueDefinitionChanged": {"ctx": ("habit_id", "cue_id"), "payload": ("definition_ref",)},
    "CueRetired":           {"ctx": ("habit_id", "cue_id"), "payload": ()},
    # routine 协议族
    "RoutineDeclared":      {"ctx": ("habit_id", "cue_id", "routine_id"), "payload": ("executor_protocol_ref",)},
    "RoutineQualified":     {"ctx": ("habit_id", "cue_id", "routine_id"), "payload": ("qualification_ref",)},
    "RoutineDisqualified":  {"ctx": ("habit_id", "routine_id"), "payload": ("reason_ref",)},
    "RoutineFired":         {"ctx": ("habit_id", "cue_id", "routine_id"), "payload": ()},
    # reward 协议族（不配成能量·不写守恒账本·只读引用）
    "RewardObserved":       {"ctx": ("habit_id", "routine_id"), "payload": ("execution_record_sha",)},
    # H′ 观测族（甲-4）
    "RepetitionObserved":       {"ctx": ("habit_id", "cue_id", "routine_id"), "payload": ()},
    "AutomaticityObservation":  {"ctx": ("habit_id", "cue_id", "routine_id"), "payload": ("repetition_count_at_obs",)},
    "CueTriggerOutcome":        {"ctx": ("habit_id", "cue_id", "routine_id"), "payload": ("outcome_state",)},
    "NonCueTriggerObserved":    {"ctx": ("habit_id", "routine_id"), "payload": ("presented_context_ref",)},
    # 甲-7 观察族（训练/推理只读观察·单写者径提交）
    "TrainingStepObserved": {"ctx": ("habit_id",), "payload": ("run_id", "step_id", "execution_record_sha")},
    "NoCandidateObserved":  {"ctx": ("habit_id",), "payload": ("sealed_output_ref",)},
    # 终止审计族（ES4 KILLED_FROZEN 域内唯一放行·不推进活跃状态语义面）
    "ControlAudit":         {"ctx": ("habit_id",), "payload": ("kill_reason",)},
}

CONTEXT_ALLOWED_KEYS = {"event_id", "habit_id", "cue_id", "routine_id"}


def context_digest(ctx):
    return chash(ctx)


def compute_canonical_hash(envelope):
    """信封规范哈希（幂等判定用·重算不信任声明值——同 ID 异内容须 EVENT_ID_CONFLICT）。
    哈希域排除 header.canonical_event_hash 自身（防自引用漂移）＋commit_order 整域
    （提交序时钟不参与内容哈希）·input_sequence 单列参与。"""
    env2 = {k: v for k, v in envelope.items() if k != "commit_order"}
    env2["header"] = {k: v for k, v in env2.get("header", {}).items()
                      if k != "canonical_event_hash"}
    return chash({
        "envelope_minus_commit_order": env2,
        "input_sequence": (envelope.get("commit_order") or {}).get("input_sequence"),
    })


# ─────────────────────────────────────────────────────────────
# 甲-3 habit_context 三新校验键
# ─────────────────────────────────────────────────────────────
def check_habit_context(envelope):
    """机械校验组 habit_context_present / habit_context_shared / habit_text_empty。

    present ＝ 事件声明属于 habit 回路时根部共享上下文及该事件所需引用齐全；
    shared  ＝ micro/macro 两象解析到同一根部上下文（context_digest 逐位同＋同 shared_source_event_id）；
    text_empty ＝ 注入文本/回射行/幻肢解读文本恒空串·上下文仅协议 ID 与结构字段。
    三键任一假 → 整体 REJECTED（fail-loud·不 ACK 不静默不部分提交）。
    """
    checks = {"habit_context_present": False, "habit_context_shared": False,
              "habit_text_empty": False, "detail": ""}
    etype = envelope.get("header", {}).get("event_type", "")
    spec = EVENT_TYPES.get(etype)
    ctx = envelope.get("habit_context")
    if not isinstance(ctx, dict) or not spec:
        checks["detail"] = "context_missing_or_unknown_type"
        return checks
    if set(ctx.keys()) - CONTEXT_ALLOWED_KEYS:
        checks["detail"] = "context_has_nonstructural_keys:" + ",".join(sorted(set(ctx.keys()) - CONTEXT_ALLOWED_KEYS))
        return checks
    if ctx.get("event_id") != envelope.get("header", {}).get("event_id"):
        checks["detail"] = "context_event_id_mismatch"
        return checks
    if not ctx.get("habit_id"):
        checks["detail"] = "habit_id_missing"
        return checks
    missing = [k for k in spec["ctx"] if not ctx.get(k)]
    if missing:
        checks["detail"] = "context_ref_missing:" + ",".join(missing)
        return checks
    checks["habit_context_present"] = True
    # shared：两象注位各自携带 context_digest 且逐位同＋同源事件
    dbr = envelope.get("dual_binding_refs", {})
    sites = dbr.get("aspect_sites", {}) if isinstance(dbr, dict) else {}
    digests = {a: (sites.get(a) or {}).get("context_digest") for a in PHANTOM_DUAL_ASPECTS}
    root_dig = context_digest(ctx)
    shared_id = dbr.get("shared_source_event_id")
    if all(v == root_dig for v in digests.values()) and shared_id == envelope.get("header", {}).get("event_id"):
        checks["habit_context_shared"] = True
    else:
        checks["detail"] = "aspect_context_conflict_or_foreign_source"
        return checks
    # text_empty：注入文本/回射行/幻肢解读文本恒空串
    inj = envelope.get("injected_text", None)
    refl = envelope.get("reflect_line", None)
    aspects = envelope.get("aspect_notes", {})
    dp = dual_presence(aspects)
    if inj == "" and refl == "" and dp["notes_empty"]:
        checks["habit_text_empty"] = True
    else:
        checks["detail"] = "habit_text_nonempty_in_injection_channel"
        return checks
    return checks


# ─────────────────────────────────────────────────────────────
# 信封 schema 校验（甲-6 字段族·机械面）
# ─────────────────────────────────────────────────────────────
def validate_envelope_schema(envelope):
    need = ["header", "habit_context", "causality", "commit_order", "dual_binding_refs",
            "protocol_payload", "artifact_refs"]
    for k in need:
        if k not in envelope or not isinstance(envelope[k], dict):
            return "schema_field_missing:" + k
    h = envelope["header"]
    for k in ("schema_version", "event_id", "event_type", "producer_protocol_version"):
        if not h.get(k):
            return "header_field_missing:" + k
    if h.get("schema_version") != SCHEMA_VERSION:
        return "schema_version_mismatch"
    if h.get("event_type") not in EVENT_TYPES:
        return "UNKNOWN_OR_INVALID_EVENT"
    payload = envelope["protocol_payload"]
    spec = EVENT_TYPES[h["event_type"]]
    for f in spec["payload"]:
        if f not in payload:
            return "payload_field_missing:" + f
    # RewardObserved 权重域：有限非负数（结构语义·不映射能量·不写守恒核）
    if h["event_type"] == "RewardObserved":
        w = payload.get("weights_delta")
        if not isinstance(w, dict):
            return "weights_delta_missing"
        for k, v in w.items():
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                return "weight_not_numeric:" + k
            if v != v or v in (float("inf"), float("-inf")):
                return "weight_nonfinite:" + k
            if v < 0:
                return "weight_negative:" + k
    if h["event_type"] == "CueTriggerOutcome":
        if payload.get("outcome_state") not in ("correct", "incorrect"):
            return "outcome_state_invalid"
    # 守恒核零触（X3/A8 结构校验·信封内 0 守恒域字段）
    flat = canon(envelope)
    for banned in ("thermo_core", "exergy", "E0_components", "Phi_R_D_U"):
        if banned in flat:
            return "conservation_domain_touch:" + banned
    return None


# ─────────────────────────────────────────────────────────────
# 甲-6 HabitEventTape（tmp+fsync+rename 整代原子替换·genesis 重放验证）
# ─────────────────────────────────────────────────────────────
class HabitEventTape:
    """穿孔纸带沉积层：逻辑 append-only·物理整代原子替换·纸带＝唯一可恢复事实源。"""

    def __init__(self, path):
        self.path = path
        d = os.path.dirname(path)
        if d:
            os.makedirs(d, exist_ok=True)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(canon({"schema_version": SCHEMA_VERSION, "genesis": True,
                               "genesis_tip": GENESIS_TIP}) + "\n")
            self._fsync_dir()
        self._records = None

    def _fsync_dir(self):
        dfd = os.open(os.path.dirname(os.path.abspath(self.path)), os.O_RDONLY)
        try:
            os.fsync(dfd)
        finally:
            os.close(dfd)

    def _load(self):
        recs = []
        with open(self.path, "r", encoding="utf-8") as f:
            for ln in f:
                ln = ln.strip()
                if ln:
                    recs.append(json.loads(ln))
        return recs

    def records(self):
        if self._records is None:
            self._records = self._load()
        return self._records

    def tip_hash(self):
        recs = self.records()
        if len(recs) == 1 and recs[0].get("genesis"):
            return recs[0]["genesis_tip"]
        return recs[-1]["proof"]["tape_tip_after"]

    def contains_event_id(self, eid):
        return any(r["envelope"]["header"]["event_id"] == eid
                   for r in self.records() if not r.get("genesis"))

    def stored_hash(self, eid):
        for r in self.records():
            if not r.get("genesis") and r["envelope"]["header"]["event_id"] == eid:
                return r["envelope"]["header"].get("canonical_event_hash")
        return None

    def commit_transaction(self, expected_tip, committed_record):
        """甲-6 事务：验尖哈希→同目录 tmp→旧字节＋规范新记录→fsync→原子 rename→fsync 目录。"""
        cur = self.tip_hash()
        if cur != expected_tip:
            raise FailLoud("TAPE_TIP_MISMATCH expected=%s cur=%s" % (expected_tip[:16], cur[:16]))
        with open(self.path, "r", encoding="utf-8") as f:
            old_bytes = f.read()
        tmp = self.path + ".tmp.%d.%d" % (os.getpid(), int(time.time() * 1000))
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(old_bytes)
                if not old_bytes.endswith("\n"):
                    f.write("\n")
                f.write(canon(committed_record) + "\n")
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, self.path)
            self._fsync_dir()
        except Exception:
            try:
                if os.path.exists(tmp):
                    os.unlink(tmp)
            except OSError:
                pass
            raise
        self._records = None
        return True

    def verify_from_genesis(self, reducer):
        """崩溃恢复协议：genesis 起逐条验链·停止于首个错误·不截尾不跳过·重放状态哈希可重算。"""
        recs = self._load()
        if not recs or not recs[0].get("genesis"):
            raise FailLoud("TAPE_MISSING_OR_INVALID")
        tip = recs[0]["genesis_tip"]
        prev_rh = GENESIS_TIP
        seen_ids = set()
        lt_expected = 0
        state = reducer.empty_state()
        for i, r in enumerate(recs[1:], start=1):
            env = r["envelope"]
            proof = r["proof"]
            eid = env["header"]["event_id"]
            if eid in seen_ids:
                raise FailLoud("REPLAY_EVENT_ID_DUP line=%d" % i)
            seen_ids.add(eid)
            rh = self.record_hash(prev_rh, env)
            if rh != proof["record_hash"]:
                raise FailLoud("REPLAY_RECORD_HASH_MISMATCH line=%d" % i)
            lt = env["commit_order"]["logical_time"]
            if lt != lt_expected + 1:
                raise FailLoud("REPLAY_LOGICAL_TIME_GAP line=%d" % i)
            lt_expected = lt
            verdict, err = reducer.accept(env, state)
            if verdict == "REJECTED":
                raise FailLoud("REPLAY_REJECT line=%d code=%s" % (i, err))
            state = reducer.reduce(state, env)
            sh = chash(state)
            if sh != proof["state_hash_after"]:
                raise FailLoud("REPLAY_STATE_HASH_MISMATCH line=%d" % i)
            tip = self.tip_hash_step(tip, rh, sh)
            if tip != proof["tape_tip_after"]:
                raise FailLoud("REPLAY_TIP_MISMATCH line=%d" % i)
            prev_rh = rh
        return {"ok": True, "records": len(recs) - 1, "tip": tip, "replayed_state_hash": chash(state)}

    # 哈希链定义（甲-6 CommitProof）
    @staticmethod
    def record_hash(prev_rh, envelope):
        return hashlib.sha256((prev_rh + chash(envelope)).encode("utf-8")).hexdigest()

    @staticmethod
    def tip_hash_step(prev_tip, record_hash, state_hash_after):
        return hashlib.sha256((prev_tip + record_hash + state_hash_after).encode("utf-8")).hexdigest()


# ─────────────────────────────────────────────────────────────
# 甲-2 七模块之一：HabitStateCarrier（伪三进制状态承载·值域回环）
# ─────────────────────────────────────────────────────────────
class HabitStateCarrier:
    """保存/装载/物化 habit 活跃状态；保证值域回环；不做行为判断。"""

    def __init__(self):
        self._state = None

    @staticmethod
    def to_trits(n, width):
        if n < 0:
            raise FailLoud("TRIT_NEGATIVE")
        out = []
        for _ in range(width):
            out.append(n % 3)
            n //= 3
        if n != 0:
            raise FailLoud("TRIT_OVERFLOW")
        return out

    @staticmethod
    def from_trits(trits):
        n = 0
        for t in reversed(trits):
            if t not in (0, 1, 2):
                raise FailLoud("TRIT_INVALID")
            n = n * 3 + t
        return n

    def roundtrip_selfcheck(self):
        """伪三进制值域回环自证（甲-1 状态承载层·0–2^width-1 全域逐值）"""
        for w in (1, 2, 3):
            for n in range(3 ** w):
                if self.from_trits(self.to_trits(n, w)) != n:
                    raise FailLoud("TRIT_ROUNDTRIP_FAIL width=%d n=%d" % (w, n))
        return True

    def hold(self, state):
        self._state = state

    def view(self):
        if self._state is None:
            raise FailLoud("CARRIER_EMPTY_VIEW")
        return self._state

    def load_from(self, state):
        self._state = json.loads(json.dumps(state))


# ─────────────────────────────────────────────────────────────
# 甲-2 纯查询/纯迁移函数族（CueRegistry/RoutineLedger/RewardAllocator·0 旁路写）
# ─────────────────────────────────────────────────────────────
class CueRegistry:
    """登记/匹配为纯查询·不写状态（迁移由 FormationReducer 提交）"""

    @staticmethod
    def transition_registered(state, cue_id, definition_ref, lt):
        cur = state["cue_states"].get(cue_id)
        if cur is not None:
            raise FailLoud("CUE_ALREADY_REGISTERED:" + cue_id)
        state["cue_states"][cue_id] = {"state": "registered", "definition_ref": definition_ref,
                                       "registered_lt": lt, "version_seq": 0, "retired": False}

    @staticmethod
    def transition_definition_changed(state, cue_id, definition_ref):
        cur = state["cue_states"].get(cue_id)
        if cur is None or cur["retired"]:
            raise FailLoud("CUE_NOT_REGISTERED:" + cue_id)
        cur["definition_ref"] = definition_ref
        cur["version_seq"] += 1

    @staticmethod
    def transition_retired(state, cue_id):
        cur = state["cue_states"].get(cue_id)
        if cur is None or cur["retired"]:
            raise FailLoud("CUE_NOT_REGISTERED:" + cue_id)
        cur["retired"] = True

    @staticmethod
    def match(state, etype):
        """确定性匹配：仅返回已登记未退役 cue 引用集（机械面·不产生 firing）"""
        out = []
        for cid in sorted(state["cue_states"].keys()):
            c = state["cue_states"][cid]
            if not c["retired"]:
                out.append({"cue_id": cid, "state": c["state"]})
        return out


class RoutineLedger:
    @staticmethod
    def transition_declared(state, routine_id, cue_id, executor_ref, lt):
        cur = state["routine_states"].get(routine_id)
        if cur is not None:
            raise FailLoud("ROUTINE_ALREADY_DECLARED:" + routine_id)
        cue = state["cue_states"].get(cue_id)
        if cue is None or cue["retired"]:
            raise FailLoud("ROUTINE_CUE_INVALID:" + str(cue_id))
        state["routine_states"][routine_id] = {"state": "declared", "cue_id": cue_id,
                                               "executor_protocol_ref": executor_ref,
                                               "declared_lt": lt, "firing_count": 0}

    @staticmethod
    def transition_qualified(state, routine_id, qualification_ref):
        cur = state["routine_states"].get(routine_id)
        if cur is None or cur["state"] != "declared":
            raise FailLoud("ROUTINE_NOT_DECLARED:" + routine_id)
        cur["state"] = "eligible"
        cur["qualification_ref"] = qualification_ref

    @staticmethod
    def transition_disqualified(state, routine_id, reason_ref):
        cur = state["routine_states"].get(routine_id)
        if cur is None:
            raise FailLoud("ROUTINE_UNKNOWN:" + routine_id)
        cur["state"] = "ineligible"
        cur["disqualify_reason_ref"] = reason_ref

    @staticmethod
    def is_eligible(state, routine_id):
        cur = state["routine_states"].get(routine_id)
        return bool(cur and cur["state"] == "eligible")


class RewardAllocator:
    """回馈配权纯迁移：有限非负权重版本化·0 能量映射·0 守恒账本接触（X3/A8）"""

    @staticmethod
    def pure_transition(reward_states, routine_id, weights_delta, lt):
        cur = reward_states.get(routine_id) or {"weights": {}, "revision": 0}
        w = dict(cur["weights"])
        for k, v in weights_delta.items():
            w[k] = round(w.get(k, 0.0) + float(v), 12)
        return {"weights": w, "revision": cur["revision"] + 1, "last_lt": lt}


# ─────────────────────────────────────────────────────────────
# 甲-2 核心位：FormationReducer（唯一状态迁移提交者·甲-5 主归约循环）
# ─────────────────────────────────────────────────────────────
class FormationReducer:
    def __init__(self, tape, carrier):
        self.tape = tape
        self.carrier = carrier
        self.audit = []

    def empty_state(self):
        return {
            "logical_time": 0,
            "cue_states": {}, "routine_states": {}, "reward_states": {},
            "repetition_index": {}, "automaticity_series": {},
            "trigger_outcome_index": {}, "non_cue_trigger_index": {"count": 0, "firing_total": 0},
            "observation_log": [],
            "frozen": False, "kill_reason": None,
            "last_committed_event_id": None, "last_state_hash": None,
        }

    # —— 甲-5 事件验收 ——
    def accept(self, envelope, state):
        err = validate_envelope_schema(envelope)
        if err:
            return "REJECTED", err
        cc = check_habit_context(envelope)
        if not cc["habit_context_present"]:
            return "REJECTED", "CONTEXT_INVALID_PRESENT:" + cc["detail"]
        if not cc["habit_context_shared"]:
            return "REJECTED", "CONTEXT_INVALID_SHARED:" + cc["detail"]
        if not cc["habit_text_empty"]:
            return "REJECTED", "CONTEXT_INVALID_TEXT:" + cc["detail"]
        # 双绑四键（甲-3·preview.16 面不动·校验失败沿用 fail-loud REJECTED）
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

    # —— 甲-5 确定性归约（纯函数） ——
    def reduce(self, state, envelope):
        etype = envelope["header"]["event_type"]
        ctx = envelope["habit_context"]
        payload = envelope["protocol_payload"]
        lt = envelope["commit_order"]["logical_time"]
        eid = envelope["header"]["event_id"]
        key = "|".join([ctx.get("habit_id", ""), ctx.get("cue_id") or "", ctx.get("routine_id") or ""])
        s = json.loads(json.dumps(state))  # copy_on_write
        if etype == "CueRegistered":
            CueRegistry.transition_registered(s, ctx["cue_id"], payload["definition_ref"], lt)
        elif etype == "CueDefinitionChanged":
            CueRegistry.transition_definition_changed(s, ctx["cue_id"], payload["definition_ref"])
        elif etype == "CueRetired":
            CueRegistry.transition_retired(s, ctx["cue_id"])
        elif etype == "RoutineDeclared":
            RoutineLedger.transition_declared(s, ctx["routine_id"], ctx["cue_id"],
                                              payload["executor_protocol_ref"], lt)
        elif etype == "RoutineQualified":
            RoutineLedger.transition_qualified(s, ctx["routine_id"], payload["qualification_ref"])
        elif etype == "RoutineDisqualified":
            RoutineLedger.transition_disqualified(s, ctx["routine_id"], payload["reason_ref"])
        elif etype == "RoutineFired":
            if not RoutineLedger.is_eligible(s, ctx["routine_id"]):
                raise FailLoud("ROUTINE_NOT_ELIGIBLE:" + ctx["routine_id"])
            s["routine_states"][ctx["routine_id"]]["firing_count"] += 1
            s["non_cue_trigger_index"]["firing_total"] += 1
        elif etype == "RewardObserved":
            s["reward_states"][ctx["routine_id"]] = RewardAllocator.pure_transition(
                s["reward_states"], ctx["routine_id"], payload["weights_delta"], lt)
        elif etype == "RepetitionObserved":
            rep = s["repetition_index"].setdefault(key, {"count": 0, "last_event_id": None})
            rep["count"] += 1
            rep["last_event_id"] = eid
        elif etype == "AutomaticityObservation":
            series = s["automaticity_series"].setdefault(key, [])
            series.append({"observation_seq": len(series), "logical_time": lt,
                           "repetition_count": payload["repetition_count_at_obs"],
                           "source_event_id": eid})
        elif etype == "CueTriggerOutcome":
            idx = s["trigger_outcome_index"].setdefault(key, {"correct": 0, "incorrect": 0,
                                                              "total": 0, "last_event_id": None})
            st = payload["outcome_state"]
            idx[st] += 1
            idx["total"] += 1
            idx["last_event_id"] = eid
        elif etype == "NonCueTriggerObserved":
            s["non_cue_trigger_index"]["count"] += 1
        elif etype == "TrainingStepObserved":
            s["observation_log"].append({"eid": eid, "lt": lt, "run_id": payload["run_id"],
                                         "step_id": payload["step_id"],
                                         "execution_record_sha": payload["execution_record_sha"]})
        elif etype == "NoCandidateObserved":
            s["observation_log"].append({"eid": eid, "lt": lt,
                                         "sealed_output_ref": payload["sealed_output_ref"],
                                         "kind": "no_candidate"})
        elif etype == "ControlAudit":
            s["frozen"] = True
            s["kill_reason"] = payload["kill_reason"]
        else:
            raise FailLoud("UNKNOWN_OR_INVALID_EVENT:" + etype)
        s["logical_time"] = lt
        s["last_committed_event_id"] = eid
        s["last_state_hash"] = chash(s)
        return s

    # —— 甲-5 提交与遥测挂钩（单写者入口） ——
    def submit(self, envelope, telemetry=None):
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

    def _last_record_hash(self):
        return self._records_cache[-1] if self._records_cache else GENESIS_TIP

    _records_cache = None

    def _init_cache(self):
        if self._records_cache is None:
            recs = self.tape.records()
            self._records_cache = ([r["proof"]["record_hash"] for r in recs[1:]]
                                   if len(recs) > 1 else [])

    # —— 甲-8 replay（重放与在线同一归约算法） ——
    def replay_from_tape(self):
        self._init_cache()
        return self.tape.verify_from_genesis(self)

    def main_loop(self, candidate_batch, telemetry=None):
        """单事件流·input_sequence 确定性排序·逐候选择断（甲-5 main_loop）"""
        self._init_cache()
        ordered = sorted(candidate_batch, key=lambda e: e["commit_order"].get("input_sequence", 0))
        results = []
        for env in ordered:
            results.append(self.submit(env, telemetry))
        return results

    # —— 甲-7 ES4 联动 ——
    def freeze(self, kill_reason, habit_id="HAB-0", extra=None):
        """KILLED_FROZEN：仅追加终止审计（不含条目内容）·禁新迁移·不回滚不伪造。
        幂等（kimi 呼2 条款建议落码）：已冻结态重复触发→ALREADY_FROZEN_IDEMPOTENT
        ·不重复追加审计·不推进逻辑时钟·纸带 0 动。"""
        state = self.carrier.view()
        if state.get("frozen"):
            return {"verdict": "ALREADY_FROZEN_IDEMPOTENT",
                    "kill_reason": state.get("kill_reason")}
        env = make_envelope(
            event_type="ControlAudit", habit_id=habit_id,
            payload={"kill_reason": kill_reason, "last_tip": self.tape.tip_hash()[:16],
                     "note_refs": extra or {}},
            causality={"causal_event_refs": [{"event_id": state.get("last_committed_event_id")}
                                             ] if state.get("last_committed_event_id") else []},
            input_sequence=0)
        # freeze 事件本身在未冻结态提交（ControlAudit 例外放行面）
        res = self.submit(env)
        if res["verdict"] != "COMMITTED":
            raise FailLoud("FREEZE_AUDIT_COMMIT_FAIL:" + str(res))
        return res


FormationReducer._records_cache = None


# ─────────────────────────────────────────────────────────────
# 甲-2 HabitTelemetry（H′1–H′4 机械视图·0 阈值 0 判定）
# ─────────────────────────────────────────────────────────────
class HabitTelemetry:
    def __init__(self, reducer):
        self.reducer = reducer
        self.commits = 0

    def observe_commit(self, record, state):
        self.commits += 1

    def _state(self):
        return self.reducer.carrier.view()

    @staticmethod
    def _key(habit_id, cue_id, routine_id):
        return "|".join([habit_id, cue_id or "", routine_id or ""])

    # H′1 重复计数位
    def read_repetition_count(self, habit_id, cue_id, routine_id):
        idx = self._state()["repetition_index"]
        k = self._key(habit_id, cue_id, routine_id)
        rep = idx.get(k)
        return {"count": rep["count"], "last_event_id": rep["last_event_id"]} if rep \
            else {"count": 0, "last_event_id": None}

    # H′2 自动性时序（Δrep/Δlogical_time·分母不可定义返回 undefined 保留原值）
    def read_automaticity_series(self, habit_id, cue_id, routine_id):
        return self._state()["automaticity_series"].get(
            self._key(habit_id, cue_id, routine_id), [])

    def read_formation_deltas(self, habit_id, cue_id, routine_id):
        series = self.read_automaticity_series(habit_id, cue_id, routine_id)
        out = []
        for a, b in zip(series, series[1:]):
            dlt = b["logical_time"] - a["logical_time"]
            drep = b["repetition_count"] - a["repetition_count"]
            out.append({"d_logical_time": dlt, "d_repetition": drep,
                        "formation_velocity": (drep / dlt) if dlt else "undefined"})
        return out

    # H′3 触发精度（correct/(correct+incorrect)·无已判定事件返回 undefined）
    def read_trigger_outcomes(self, habit_id, cue_id, routine_id):
        return self._state()["trigger_outcome_index"].get(
            self._key(habit_id, cue_id, routine_id),
            {"correct": 0, "incorrect": 0, "total": 0, "last_event_id": None})

    def read_trigger_precision(self, habit_id, cue_id, routine_id):
        idx = self.read_trigger_outcomes(habit_id, cue_id, routine_id)
        if idx["total"] <= 0:
            return {"precision": "undefined", "correct": 0, "incorrect": 0, "total": 0}
        return {"precision": idx["correct"] / idx["total"], "correct": idx["correct"],
                "incorrect": idx["incorrect"], "total": idx["total"]}

    # H′4 误触发率（non_cue/firing_total·分母不可用返回 undefined 保留分子分母）
    def read_non_cue_trigger_count(self, habit_id):
        nci = self._state()["non_cue_trigger_index"]
        return {"non_cue_trigger_count": nci["count"], "routine_firing_total": nci["firing_total"]}

    def read_non_cue_trigger_rate(self, habit_id):
        nci = self._state()["non_cue_trigger_index"]
        if nci["firing_total"] <= 0:
            return {"rate": "undefined", "non_cue_trigger_count": nci["count"],
                    "routine_firing_total": nci["firing_total"]}
        return {"rate": nci["count"] / nci["firing_total"], "non_cue_trigger_count": nci["count"],
                "routine_firing_total": nci["firing_total"]}


# ─────────────────────────────────────────────────────────────
# 执行回馈闭环：ExecutorLayer（probe 域 stub·只消费已提交引用·甲-1/甲-7 推理序）
# ─────────────────────────────────────────────────────────────
class ExecutorLayer:
    def __init__(self, out_dir):
        self.out_dir = out_dir
        os.makedirs(out_dir, exist_ok=True)
        self.records_path = os.path.join(out_dir, "exec_records.jsonl")

    def execute(self, committed_event_id, committed_state_hash, protocol_ref):
        record = {"executed_event_id": committed_event_id,
                  "committed_state_hash": committed_state_hash,
                  "executor_protocol_ref": protocol_ref,
                  "executor": "probe_stub_v1", "side_effect": "none_probe_domain",
                  "ts": ts()}
        sha = chash(record)
        with open(self.records_path, "a", encoding="utf-8") as f:
            f.write(canon({"execution_record_sha": sha, "record": record}) + "\n")
        return {"execution_record_sha": sha, "record": record}


# ─────────────────────────────────────────────────────────────
# 信封构造器（甲-6 字段族固定·habit_context 根部唯一·0 注入文本）
# ─────────────────────────────────────────────────────────────
def make_envelope(event_type, habit_id, payload, causality=None, input_sequence=0,
                  cue_id=None, routine_id=None, run_id=None, step_or_request_ref=None,
                  artifact_refs=None, phantom_id=None):
    eid = "EV-%s-%s" % (time.strftime("%H%M%S"), hashlib.sha256(
        (event_type + canon(payload) + str(time.time_ns())).encode("utf-8")).hexdigest()[:12])
    if phantom_id is None:
        phantom_id = "PH-habsota-20261214"
    ctx = {"event_id": eid, "habit_id": habit_id}
    if cue_id is not None:
        ctx["cue_id"] = cue_id
    if routine_id is not None:
        ctx["routine_id"] = routine_id
    cdig = context_digest(ctx)
    env = {
        "header": {"schema_version": SCHEMA_VERSION, "event_id": eid, "event_type": event_type,
                   "canonical_event_hash": None, "producer_protocol_version": SCHEMA_VERSION},
        "habit_context": ctx,
        "causality": {"causal_event_refs": (causality or {}).get("causal_event_refs", []),
                      "external_readonly_refs": (causality or {}).get("external_readonly_refs", []),
                      "previous_event_hash": None, "previous_tape_tip": None},
        "commit_order": {"logical_time": None, "run_id": run_id,
                         "step_or_request_ref": step_or_request_ref,
                         "input_sequence": input_sequence},
        "dual_binding_refs": {"phantom_marker_ref": PHANTOM_MARKER,
                              "aspect_sites": {"micro": {"context_digest": cdig},
                                               "macro": {"context_digest": cdig}},
                              "shared_source_event_id": eid},
        "protocol_payload": payload,
        "artifact_refs": artifact_refs or {"source_artifact_hash": None,
                                           "injected_artifact_hash": None,
                                           "execution_record_sha": None},
        "injected_text": "",
        "reflect_line": "",
        "aspect_notes": {"micro": "", "macro": ""},
        "phantom_id": phantom_id,
    }
    return env
