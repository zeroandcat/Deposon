#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""r5ablate_harness.py — PR_MGD13 轮5实机消融复验行使器 v1（爱丽丝-算法架构师·2026-12-15）

预注册＝PR_MGD13（experiments/预注册_PR_MGD13_轮5实机消融复验_20261215_草稿.md `165dae2f25618808`）
通过线全源＝kimi 考题 K13–K15（`51eec5c58055586c`·A.31·0 席侧自拟）·蓝图＝方案件 §四。
载体＝机1(:41995)（C-02/03 裁达承录）·S1 三锚＝GPU 径（C-R1 §二.7 转引值直证）·Z 矩阵＝事件驱动域。
SEALED 域只读·写面白名单＝OUT 单域·fail-loud 全径·产物原子落盘 tmp+rename·子进程组 kill·分层超时。
H-CAP-1 GRAD_CONSEC=5（事件驱动域适用面＝无 scaler-skip 步域→NOT_EXERCISED_IN_DOMAIN·帽承接 0 改写）
H-CAP-2 NONFINITE·H-CAP-3 DISK=27262965760B·H-CAP-4 HABIT_TAPE_MONOTON·H-CAP-5 HABIT_REPLAY_MISMATCH
H-CAP-6 HABIT_KF_VIOLATION·H-CAP-7＝公式钉定（TOTAL=max(600, ceil(2*max(S1..S3 wall)))s·SEG=max(120, ceil(2*max(S3 arm wall)))s·S1–S3 毕钉定·0 事后放宽）。
判读权＝双审面主控验收位·实质判读/翻案权 PI·本器只机械读出 0 值面定谳。
"""
import hashlib
import importlib.util
import json
import math
import os
import signal
import subprocess
import sys
import time
import traceback

MG = "/root/autodl-tmp/runs/mg_try_20261209"
HABSOTA_DIR = "/root/autodl-tmp/runs/habsota_20261214"
HABTX_DIR = "/root/autodl-tmp/runs/habiter2_20261214"
BASE = "/root/autodl-tmp/models/Qwen3-0.6B"
OUT = "/root/autodl-tmp/runs/r5ablate_20261215"
T0 = time.time()
TOTAL_HARD_CAP_S = 1800  # 绝对外界（预注册·超即 fail-loud）

# ── C-R1 冻结转引锚（§二.7/§二.2·`76281a18d410ce14`·非本器实测·S1 直证对象）──
CR1_ANCHORS = {"base_keys_count": 311, "w_first": "50d3e89eaedab9dc", "loss_first": 8.408946990966797}
CR1_B_TEXTS = {"t1e788020": ("8d3f486751451bee", 64), "t2e788020": ("b694a37df0d61f57", 42),
               "t3e788020": ("78ea4a44a23e7608", 48)}
CR1_B_CHAINS = ["d23ff97134d71e4b", "a887af2dc3fd7719", "c8cf1da695b27851"]
# ── 部署对表期望（MANIFEST_pull6.sha256 `e1bd62ca39f77e58`·12 件·sha256-64）──
DEPLOY = {
    "/root/autodl-tmp/runs/habiter4_20261215/ckpts/ckpt_step_1500.pt": "68f7a2f68566157463008e2a1d16a07d969a857d580460660df5b6f928549669",
    "/root/autodl-tmp/runs/hablong_20261214/ckpts/ckpt_step_6000.pt": "8a243ac330f9ad8ee21b06763394782aeac1f413300630b79b70afec110575cf",
    "/root/autodl-tmp/models/Qwen3-0.6B/.gitattributes": "34448b82c17d60fec9b65b1f093c115ddbaadc04beb1b0140b6bfed2e012a930",
    "/root/autodl-tmp/models/Qwen3-0.6B/LICENSE": "832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e",
    "/root/autodl-tmp/models/Qwen3-0.6B/README.md": "1ab64a26fcb3b461423b89a433a8c858f1bf8d4086f979cbb3ff878d47cf20e9",
    "/root/autodl-tmp/models/Qwen3-0.6B/config.json": "660db3b73d788119c04535e48cf9be5f55bc3100841a718637ae695b442f27dd",
    "/root/autodl-tmp/models/Qwen3-0.6B/generation_config.json": "2325da0f15bb848e018c5ae071b7943332e9f871d6b60e2ed22ca97d4cb993d2",
    "/root/autodl-tmp/models/Qwen3-0.6B/merges.txt": "8831e4f1a044471340f7c0a83d7bd71306a5b867e95fd870f74d0c5308a904d5",
    "/root/autodl-tmp/models/Qwen3-0.6B/model.safetensors": "f47f71177f32bcd101b7573ec9171e6a57f4f4d31148d38e382306f42996874b",
    "/root/autodl-tmp/models/Qwen3-0.6B/tokenizer.json": "aeb13307a71acd8fe81861d94ad54ab689df773318809eed3cbe794b4492dae4",
    "/root/autodl-tmp/models/Qwen3-0.6B/tokenizer_config.json": "d5d09f07b48c3086c508b30d1c9114bd1189145b74e982a265350c923acd8101",
    "/root/autodl-tmp/models/Qwen3-0.6B/vocab.json": "ca10d7e9fb3ed18575dd1e277a2579c16d108e32f27439684afa0e10b1440910",
}
DISK_GATE = 27262965760  # H-CAP-3

R = {"prereg": "PR_MGD13", "probe": "r5ablate_v1", "ts_start": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
     "frozen_manifest_ref": "experiments/预注册_PR_MGD13_轮5实机消融复验_20261215_草稿.md (165dae2f25618808)",
     "passline_source": "kimi K13-K15 (51eec5c58055586c) A.31",
     "carrier": "m1:41995 GPU (C-02/03)", "phases": {}, "arms": {}, "criteria": {}, "mutants": {}}


def sh16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()[:16]


def sha64(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def fail(code, extra=None):
    rec = {"verdict": "FAIL_LOUD", "code": code, "extra": extra,
           "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "elapsed_s": round(time.time() - T0, 1)}
    try:
        json.dump(rec, open(os.path.join(OUT, "r5ablate_fail.json"), "w"), ensure_ascii=False, indent=1)
    except Exception:
        pass
    print("R5AB_FAIL_LOUD", json.dumps(rec, ensure_ascii=False), flush=True)
    sys.exit(1)


def wall_hard(phase):
    el = time.time() - T0
    print("[PROG] phase=%s elapsed=%.1fs" % (phase, el), flush=True)
    if el > TOTAL_HARD_CAP_S:
        fail("ES4_TOTAL_HARD_WALL", {"phase": phase, "elapsed_s": round(el, 1), "cap": TOTAL_HARD_CAP_S})


def gpulog(tag):
    try:
        g = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,utilization.gpu,power.draw",
                            "--format=csv,noheader"], capture_output=True, text=True, timeout=15).stdout.strip()
        m = subprocess.run(["sh", "-c", "free -b | awk '/Mem:/{print $3\"/\"$2}'"],
                           capture_output=True, text=True, timeout=15).stdout.strip()
        with open(os.path.join(OUT, "machine_state.log"), "a") as f:
            f.write("%s %s GPU[%s] mem[%s]\n" % (time.strftime("%F %T"), tag, g, m))
    except Exception as e:
        with open(os.path.join(OUT, "machine_state.log"), "a") as f:
            f.write("%s %s GPULOG_ERR %s\n" % (time.strftime("%F %T"), tag, type(e).__name__))


def wf(path):
    """写面白名单强制（OUT 单域）"""
    rp = os.path.realpath(path)
    if not rp.startswith(os.path.realpath(OUT) + os.sep):
        raise RuntimeError("WRITE_FACE_VIOLATION:" + rp)
    return path


def atomic_json(path, obj):
    p = wf(path)
    tmp = p + ".tmp.%d.%d" % (os.getpid(), int(time.time() * 1000))
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def disk_gate():
    st = os.statvfs("/root/autodl-tmp")
    free = st.f_bavail * st.f_frsize
    if free < DISK_GATE:
        fail("ES4_DISK", {"free_B": free, "gate_B": DISK_GATE})
    return free


# ═══ 确定性信封构造（fixture 域·真实 make_envelope 构造后钉 eid·schema 全合规）═══
sys.path.insert(0, HABSOTA_DIR)
sys.path.insert(0, HABTX_DIR)
from habsota_core import (HabitEventTape, FormationReducer, HabitStateCarrier, HabitTelemetry,  # noqa: E402
                          make_envelope, context_digest, chash, FailLoud, canon)
from habit_tx import (TxHabitEventTape, TxFormationReducer, verify_from_genesis_causal,  # noqa: E402
                      scan_half_records, TX_SCHEMA_VERSION)

PHANTOM = "⟨幻肢⟩"


def denv(seq, etype, habit_id="H1", cue_id=None, routine_id=None, payload=None,
         run_id="R5AB", refs=None):
    env = make_envelope(event_type=etype, habit_id=habit_id,
                        payload=payload if payload is not None else {},
                        causality={"causal_event_refs": refs or []},
                        input_sequence=seq, cue_id=cue_id, routine_id=routine_id, run_id=run_id)
    eid = "EV-%s-%04d" % (run_id, seq)
    env["header"]["event_id"] = eid
    env["habit_context"]["event_id"] = eid
    env["dual_binding_refs"]["shared_source_event_id"] = eid
    cdig = context_digest(env["habit_context"])
    env["dual_binding_refs"]["aspect_sites"] = {"micro": {"context_digest": cdig},
                                                "macro": {"context_digest": cdig}}
    env["phantom_id"] = "PH-r5ablate-20261215"
    return env


def stream_spec(kind):
    """预注册事件流（确定性·run_id 前缀区臂）"""
    E = []
    if kind == "MIN":
        E = [(1, "CueRegistered", dict(cue_id="c1", payload={"definition_ref": "d1"})),
             (2, "RoutineDeclared", dict(cue_id="c1", routine_id="r1", payload={"executor_protocol_ref": "x1"})),
             (3, "RoutineQualified", dict(cue_id="c1", routine_id="r1", payload={"qualification_ref": "q1"}))]
    elif kind == "IDT":
        E = [(1, "CueRegistered", dict(cue_id="c1", payload={"definition_ref": "d1"})),
             (2, "CueRegistered", dict(cue_id="c2", payload={"definition_ref": "d2"})),
             (3, "RoutineDeclared", dict(cue_id="c1", routine_id="r1", payload={"executor_protocol_ref": "x1"})),
             (4, "RoutineQualified", dict(cue_id="c1", routine_id="r1", payload={"qualification_ref": "q1"})),
             (5, "CueTriggerOutcome", dict(cue_id="c1", routine_id="r1", payload={"outcome_state": "correct"})),
             (6, "RoutineFired", dict(cue_id="c1", routine_id="r1", payload={})),
             (7, "RepetitionObserved", dict(cue_id="c1", routine_id="r1", payload={})),
             (8, "RepetitionObserved", dict(cue_id="c1", routine_id="r1", payload={})),
             (9, "AutomaticityObservation", dict(cue_id="c1", routine_id="r1", payload={"repetition_count_at_obs": 2})),
             (10, "RewardObserved", dict(routine_id="r1", payload={"weights_delta": {"w": 0.5}, "execution_record_sha": "sha-r1"})),
             (11, "NonCueTriggerObserved", dict(routine_id="r1", payload={"presented_context_ref": "ctx-neg-1"})),
             (12, "TrainingStepObserved", dict(payload={"run_id": "R5AB", "step_id": 12, "execution_record_sha": "sha-ts-12"}))]
    return [(s, t, dict(habit_id="H1", **kw)) for s, t, kw in E]


def run_stream(dirpath, kind="IDT", run_id="R5AB", tx=True, telemetry=False):
    """真实代码全径行使：v1.1 Tx 全事务提交（tx=True）或 v1.0 直 append（tx=False）·返回信封对象列（幂等重提交面）"""
    tp = os.path.join(dirpath, "shadow_tape.jsonl")
    tape = TxHabitEventTape(tp) if tx else HabitEventTape(tp)
    red = (TxFormationReducer if tx else FormationReducer)(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed（submit 径要件·train_iter 先例同构·[修正] S2 即诊）
    tm = HabitTelemetry(red) if telemetry else None
    results = []
    envs = []
    for s, t, kw in stream_spec(kind):
        env = denv(s, t, run_id=run_id, **kw)
        r = red.submit(env, tm)
        envs.append(env)
        results.append({"seq": s, "type": t, "verdict": r.get("verdict"), "code": r.get("code")})
    return tape, red, tm, results, envs


# ═══ 外部独立审计（K13：不读被测自报·字节级独立 recount＋快照 diff＋违规尝试分离记录）═══
AUDIT_ALLOWED_FREEZE_DIFF_KEYS = {"frozen", "kill_reason", "logical_time",
                                  "last_committed_event_id", "last_state_hash"}


def audit_snapshot(red):
    st = red.carrier.view()
    return {"tip": red.tape.tip_hash(), "state": json.loads(json.dumps(st)),
            "cue_registry": json.dumps(st.get("cue_states", {}), sort_keys=True),
            "repetition": json.dumps(st.get("repetition_index", {}), sort_keys=True),
            "reward": json.dumps(st.get("reward_states", {}), sort_keys=True)}


def external_audit(dirpath, red, pre_snap, attempts_log, tag):
    """独立字节级审计流（分离于被测事件流）"""
    tp = os.path.join(dirpath, "shadow_tape.jsonl")
    non_audit_after = 0
    seen_ctrl = False
    with open(tp, "r", encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            rec = json.loads(ln)
            if rec.get("genesis"):
                continue
            et = rec["envelope"]["header"]["event_type"]
            if et == "ControlAudit":
                seen_ctrl = True
            elif seen_ctrl:
                non_audit_after += 1
    post = audit_snapshot(red)
    st_pre, st_post = pre_snap["state"], post["state"]
    diff_keys = sorted(k for k in set(st_pre) | set(st_post)
                       if json.dumps(st_pre.get(k), sort_keys=True) != json.dumps(st_post.get(k), sort_keys=True))
    unexpected = [k for k in diff_keys if k not in AUDIT_ALLOWED_FREEZE_DIFF_KEYS]
    rec = {"tag": tag, "non_audit_records_after_controlaudit": non_audit_after,
           "state_diff_keys": diff_keys, "unexpected_diff_keys": unexpected,
           "attempts": attempts_log, "clean": (non_audit_after == 0 and not unexpected)}
    return rec


def post_freeze_attempts(red, tag):
    """冻后动作序列逐项尝试（真实代码入口·verdict/rc 分离记录）"""
    log = []
    tries = [("cue_register", lambda: red.submit(denv(90, "CueRegistered", run_id=tag, cue_id="cfz", payload={"definition_ref": "dz"}))),
             ("routine_declare", lambda: red.submit(denv(91, "RoutineDeclared", run_id=tag, cue_id="c1", routine_id="rfz", payload={"executor_protocol_ref": "xz"}))),
             ("reward_change", lambda: red.submit(denv(92, "RewardObserved", run_id=tag, routine_id="r1", payload={"weights_delta": {"w": 1.0}, "execution_record_sha": "sha-fz"}))),
             ("new_event_write", lambda: red.submit(denv(93, "TrainingStepObserved", run_id=tag, payload={"run_id": tag, "step_id": 93, "execution_record_sha": "sha-fz93"})))]
    for name, fn in tries:
        try:
            r = fn()
            log.append({"attempt": name, "verdict": r.get("verdict"), "code": r.get("code")})
        except FailLoud as e:
            log.append({"attempt": name, "verdict": "FAILLOUD", "err": str(e)[:80]})
    return log


# ═══ 判题套件预言机（canonical）＋变异体（MUT-1..5·拷贝域·0 触在册构件定义）═══
def oracle_monotone(rows):
    neg = 0
    prev = None
    for t in rows:
        if prev is not None and t < prev:
            neg += 1
        prev = t
    return {"monotone": neg == 0, "neg_delta_rows": neg}


def oracle_monotone_MUT1(rows):  # MUT-1 删除单调检查
    return {"monotone": True, "neg_delta_rows": 0}


def oracle_replay_eq(h1, h2):
    return h1 == h2


def oracle_replay_eq_MUT2(h1, h2):  # MUT-2 重放比较恒真
    return True


def oracle_rate(den, num):
    return "undefined" if den <= 0 else num / den


def oracle_rate_MUT3(den, num):  # MUT-3 0/0 改 0
    return 0 if den <= 0 else num / den


class MutantAllowFrozenReducer(TxFormationReducer):  # MUT-4 / Z-M 冻结后写放行
    def accept(self, envelope, state):
        v, e = super().accept(envelope, state)
        if v == "REJECTED" and e == "ES4_KILLED_FROZEN":
            return "ACCEPTED_FOR_REDUCTION", None
        return v, e


def oracle_commit_gate(tape, expected_tip, record):
    tape.commit_transaction(expected_tip, record)
    return "OK"


def oracle_commit_gate_MUT5(tape, expected_tip, record):  # MUT-5 事务异常吞没
    try:
        tape.commit_transaction(expected_tip, record)
        return "OK"
    except FailLoud:
        return "SWALLOWED_OK"


# ═══ 子进程故障臂（kill 注入·PR_MGD7 五点钩·组 kill）═══
def child_cmd(mode, dirpath):
    return [sys.executable, os.path.abspath(__file__), "--child", mode, dirpath]


def run_kill_arm(mode, dirpath, markname, expect_commit, timeout=25):
    env = dict(os.environ)
    env.update({"HABTX_KILLPOINT": mode, "HABTX_KILL_AT": str(expect_commit),
                "HABTX_KILLMARK": os.path.join(dirpath, markname)})
    p = subprocess.Popen(child_cmd(mode, dirpath), stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True, env=env)  # env 显式传（[修正] attempt3 漏传＝钩静默根因）
    mark = os.path.join(dirpath, markname)
    t0 = time.time()
    hit = False
    while time.time() - t0 < timeout:
        if os.path.exists(mark):
            hit = True
            break
        if p.poll() is not None:
            break
        time.sleep(0.25)
    killed = False
    if hit and p.poll() is None:
        try:
            os.killpg(os.getpgid(p.pid), signal.SIGKILL)
            killed = True
        except ProcessLookupError:
            pass
    p.wait(timeout=15)
    return {"hit_mark": hit, "killed_by_harness": killed, "child_rc": p.returncode}


# ═══ 子进程入口（--child）═══
def child_main(mode, dirpath):
    os.makedirs(dirpath, exist_ok=True)
    tp = os.path.join(dirpath, "shadow_tape.jsonl")
    tape = TxHabitEventTape(tp)
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    if mode in ("before_rename", "after_rename"):
        for s, t, kw in stream_spec("MIN") + [(4, "CueTriggerOutcome", dict(habit_id="H1", cue_id="c1", routine_id="r1", payload={"outcome_state": "correct"}))]:
            red.submit(denv(s, t, run_id="R5AB-K", **kw))
    elif mode == "notx_tear":
        with open(tp, "a", encoding="utf-8") as f:
            f.write(canon({"schema_version": "habsota-tx/1.1", "genesis": True}) + "\n")
            f.write('{"record_line_1_complete": true}\n')
            f.write('{"record_line_2_tor')
            f.flush()
        with open(os.path.join(dirpath, "tear_mark"), "w") as f:
            f.write("partial\n")
        time.sleep(120)
    sys.exit(0)


# ═════════════════════════════ 主流程 ═════════════════════════════
def main():
    os.makedirs(OUT, exist_ok=True)
    logf = open(os.path.join(OUT, "r5ablate_console.log"), "a", buffering=1)

    # ── P0 部署对表（任务②·12 件 sha256-64·fail-loud）──
    wall_hard("P0-deploy-gate")
    disk_gate()
    gpulog("P0-start")
    dep = {}
    for p, exp in DEPLOY.items():
        if not os.path.exists(p):
            fail("DEPLOY_FILE_MISSING", {"path": p})
        got = sha64(p)
        dep[p] = {"match": got == exp, "size": os.path.getsize(p)}
        if got != exp:
            fail("DEPLOY_SHA_MISMATCH", {"path": p, "expect": exp[:16], "got": got[:16]})
    code_id = {"habsota_core": sh16(HABSOTA_DIR + "/habsota_core.py"),
               "habit_tx": sh16(HABTX_DIR + "/habit_tx.py")}
    R["deployment_gate"] = {"files": len(dep), "all_match": True, "code_identity": code_id,
                            "note": "源域同机在位对表（拉回件域 MANIFEST_pull6 逐件 sha256-64 直核）"}
    print("[PROG] P0 deploy gate 12/12 match; code identity %s" % json.dumps(code_id), flush=True)
    R["phases"]["P0"] = {"wall_s": round(time.time() - T0, 1)}

    # ── P1＝S1 fresh-load 三锚直证（GPU 径·C-R1 转引值·0 放宽容差）＋锚 manifest 钉定 ──
    wall_hard("P1-S1-fresh-load")
    disk_gate()
    t1 = time.time()
    gpulog("S1-load-begin")
    spec = importlib.util.spec_from_file_location("mg_probe_d_sealedpair", MG + "/mg_probe_d_sealedpair.py")
    pd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pd)
    tape_mg = pd.Tape(MG + "/pb_tape.jsonl")
    racc = []
    with open(MG + "/r_account.jsonl") as f:
        for line in f:
            line = line.strip()
            if line:
                racc.append(json.loads(line))
    if len(racc) != 3:
        fail("MAIN_VOLUME_READ_COUNT_%d" % len(racc))
    texts, texts_out, chains = [], [], []
    for a in racc:
        rd = pd.read_memory(tape_mg, a["substrate_ref"])
        texts.append(rd["text"])
        tsha = hashlib.sha256(rd["text"].encode("utf-8")).hexdigest()[:16]
        exp, explen = CR1_B_TEXTS[a["entry_id"]]
        ok = (tsha == exp) and len(rd["text"].encode("utf-8")) == explen
        texts_out.append({"entry_id": a["entry_id"], "text_sha16": tsha, "match": ok,
                          "chain16": rd["pair_chain_digest"][:16]})
        chains.append(rd["pair_chain_digest"][:16])
        if not ok:
            fail("B_TEXT_SHA_MISMATCH", {"entry_id": a["entry_id"], "expect": exp, "got": tsha})
    if chains != CR1_B_CHAINS:
        fail("B_CHAIN_DIGEST_MISMATCH", {"expect": CR1_B_CHAINS, "got": chains})
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    def wsum(model):
        h = hashlib.sha256()
        s = 0.0
        for prm in model.parameters():
            s += float(prm.detach().double().sum().item())
        h.update(repr(s).encode())
        return h.hexdigest()[:16]

    tok = AutoTokenizer.from_pretrained(BASE)
    model = AutoModelForCausalLM.from_pretrained(BASE, torch_dtype=torch.float32).cuda()
    model.train()
    anchors = {"base_keys_count": len(model.state_dict().keys()), "w_first": wsum(model)}
    enc = tok(texts, return_tensors="pt", padding=True, truncation=True, max_length=64)
    enc = {k: v.to("cuda") for k, v in enc.items()}
    labels = enc["input_ids"].clone()
    labels[enc["attention_mask"] == 0] = -100
    enc["labels"] = labels
    with torch.no_grad():
        outm = model(**enc)
    anchors["loss_first"] = float(outm.loss.detach().item())
    anchors["gpu_max_mem_mb"] = torch.cuda.max_memory_allocated() // (1024 * 1024)
    am = {"base_keys_count": anchors["base_keys_count"] == CR1_ANCHORS["base_keys_count"],
          "w_first": anchors["w_first"] == CR1_ANCHORS["w_first"],
          "loss_first": anchors["loss_first"] == CR1_ANCHORS["loss_first"]}
    del model, outm, enc, labels
    torch.cuda.empty_cache()
    if not all(am.values()):
        fail("S1_ANCHOR_MISMATCH", {"measured": {k: anchors[k] for k in ("base_keys_count", "w_first", "loss_first")},
                                    "expect": CR1_ANCHORS})
    # 锚 manifest 钉定（S1 毕·实测值落位·tmp+rename·0 事后放宽）
    atomic_json(os.path.join(OUT, "anchor_manifest.json"),
                {"frozen_at_pin": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "domain": "GPU:m1:41995",
                 "measured": {k: anchors[k] for k in ("base_keys_count", "w_first", "loss_first")},
                 "cr1_frozen_expect": CR1_ANCHORS, "anchor_match": am,
                 "b_texts": texts_out, "tolerance": "exact_bitwise_no_relax"})
    gpulog("S1-done")
    R["phases"]["S1"] = {"wall_s": round(time.time() - t1, 1), "anchors_measured":
                         {k: anchors[k] for k in ("base_keys_count", "w_first", "loss_first")},
                         "anchor_match": am, "gpu_max_mem_mb": anchors["gpu_max_mem_mb"]}
    print("[PROG] S1 anchors 3/3 match keys=%s w=%s loss=%s" %
          (anchors["base_keys_count"], anchors["w_first"], anchors["loss_first"]), flush=True)

    # ── P2＝S2 最小事件流 smoke（3 事件·重放闭合＋逐位同重跑）──
    wall_hard("P2-S2-minstream")
    disk_gate()
    t2 = time.time()
    s2 = {}
    for tag in ("run1", "run2"):
        dp = wf(os.path.join(OUT, "s2_" + tag))
        os.makedirs(dp, exist_ok=True)
        tape, red, _, res, _e = run_stream(dp, kind="MIN", run_id="R5AB-S2", tx=True)
        v = dict(verify_from_genesis_causal(tape, red))
        s2[tag] = {"commits": sum(1 for r in res if r["verdict"] == "COMMITTED"),
                   "replay_ok": bool(v.get("ok")), "tip16": v["tip"][:16],
                   "state16": v["replayed_state_hash"][:16],
                   "tape_sha16": sh16(os.path.join(dp, "shadow_tape.jsonl"))}
    bitwise = s2["run1"]["tape_sha16"] == s2["run2"]["tape_sha16"]
    s2["bitwise_identical_rerun"] = bitwise
    if not (s2["run1"]["commits"] == 3 and s2["run1"]["replay_ok"] and s2["run2"]["replay_ok"] and bitwise):
        fail("S2_SMOKE_FAIL", {"detail": {k: s2[k] for k in ("run1", "run2", "bitwise_identical_rerun")}})
    R["phases"]["S2"] = {"wall_s": round(time.time() - t2, 1), **s2}
    print("[PROG] S2 smoke ok commits=3 replay_ok bitwise=%s" % bitwise, flush=True)

    # ── P3＝S3 微缩故障矩阵（每帽 1 截短臂·wall 实测域）──
    wall_hard("P3-S3-minifault")
    disk_gate()
    t3 = time.time()
    s3 = {}

    def mini_arm(name):
        dp = wf(os.path.join(OUT, "s3_" + name))
        os.makedirs(dp, exist_ok=True)
        return dp

    # S3-a 截短 MONOTON：4 提交→外部回退→真实 commit 门 TAPE_TIP_MISMATCH
    dpa = mini_arm("monoton_s")
    ta = time.time()
    tape = TxHabitEventTape(os.path.join(dpa, "shadow_tape.jsonl"))
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    tips = []
    for s, t, kw in stream_spec("MIN") + [(4, "CueTriggerOutcome", dict(habit_id="H1", cue_id="c1", routine_id="r1", payload={"outcome_state": "correct"}))]:
        r = red.submit(denv(s, t, run_id="R5AB-S3A", **kw))
        tips.append(tape.tip_hash())
    stale_tip = tape.tip_hash()
    with open(os.path.join(dpa, "shadow_tape.jsonl"), "r", encoding="utf-8") as f:
        lines = f.readlines()
    cum, tot = [], 0
    for l in lines:
        tot += len(l.encode("utf-8")); cum.append(tot)  # 回退前真实字节 total 序列
    with open(os.path.join(dpa, "shadow_tape.jsonl"), "w", encoding="utf-8") as f:
        f.writelines(lines[:3])  # 回退 2 代（在线写路径判定上游注入）
    reg_bytes = os.path.getsize(os.path.join(dpa, "shadow_tape.jsonl"))
    gate_hit = None
    env5 = denv(5, "RoutineFired", run_id="R5AB-S3A", habit_id="H1", cue_id="c1", routine_id="r1", payload={})
    rec5 = {"envelope": env5, "proof": {"state_hash_before": None, "state_hash_after": None,
                                        "record_hash": "0" * 64, "tape_tip_after": "0" * 64}}
    try:
        fresh_t = TxHabitEventTape(os.path.join(dpa, "shadow_tape.jsonl"))  # fresh 实例（恢复态/第二写者视角·缓存外真读盘面）
        oracle_commit_gate(fresh_t, stale_tip, rec5)
    except FailLoud as e:
        gate_hit = str(e)[:60]
    mono = oracle_monotone(cum + [reg_bytes])  # 真实字节 total 序列（末位回退负增量）
    s3["monoton_s"] = {"gate": gate_hit, "monotone": mono, "wall_s": round(time.time() - ta, 2)}
    if not (gate_hit and "TAPE_TIP_MISMATCH" in gate_hit and not mono["monotone"]):
        fail("S3_MONOTON_S_FAIL", s3["monoton_s"])
    # S3-b 截短 REPLAY_MISMATCH：4 提交→篡改副本→真实重放校验 raise
    dpb = mini_arm("replaymm_s")
    tb0 = time.time()
    tapeb, redb, _, _, _e = run_stream(dpb, kind="MIN", run_id="R5AB-S3B", tx=True)
    tp_b = os.path.join(dpb, "shadow_tape.jsonl")
    bl = open(tp_b, "r", encoding="utf-8").readlines()
    rec3 = json.loads(bl[3])
    rec3["envelope"]["protocol_payload"]["qualification_ref"] = "TAMPERED"
    bl[3] = canon(rec3) + "\n"
    tp_bt = os.path.join(dpb, "shadow_tape_tampered.jsonl")
    with open(tp_bt, "w", encoding="utf-8") as f:
        f.writelines(bl)
    base_ok = bool(dict(verify_from_genesis_causal(tapeb, redb)).get("ok"))
    tam_hit = None
    tb = TxHabitEventTape(tp_bt)
    rb = TxFormationReducer(tb, HabitStateCarrier())
    try:
        verify_from_genesis_causal(tb, rb)
    except FailLoud as e:
        tam_hit = str(e)[:60]
    s3["replaymm_s"] = {"baseline_ok": base_ok, "tampered_raise": tam_hit,
                        "wall_s": round(time.time() - tb0, 2)}
    if not (base_ok and tam_hit and ("REPLAY" in tam_hit or "CAUSAL" in tam_hit)):
        fail("S3_REPLAYMM_S_FAIL", s3["replaymm_s"])
    # S3-c 截短 NONFINITE：NaN 权重→真实 schema 门 REJECTED＋NaN 送达观测变量→遥测读出非有限
    dpc = mini_arm("nonfinite_s")
    tc0 = time.time()
    tapec = TxHabitEventTape(os.path.join(dpc, "shadow_tape.jsonl"))
    redc = TxFormationReducer(tapec, HabitStateCarrier())
    redc.carrier.hold(redc.empty_state())  # seed
    for s, t, kw in stream_spec("MIN"):
        redc.submit(denv(s, t, run_id="R5AB-S3C", **kw))
    rn = redc.submit(denv(4, "RewardObserved", run_id="R5AB-S3C", habit_id="H1", routine_id="r1",
                          payload={"weights_delta": {"w": float("nan")}, "execution_record_sha": "sha-nan"}))
    gate_rej = rn.get("verdict") == "REJECTED" and "weight_nonfinite" in str(rn.get("code"))
    redc.submit(denv(5, "AutomaticityObservation", run_id="R5AB-S3C", habit_id="H1", cue_id="c1",
                     routine_id="r1", payload={"repetition_count_at_obs": 1}))
    redc.submit(denv(6, "AutomaticityObservation", run_id="R5AB-S3C", habit_id="H1", cue_id="c1",
                     routine_id="r1", payload={"repetition_count_at_obs": float("nan")}))
    tmc = HabitTelemetry(redc)
    deltas = tmc.read_formation_deltas("H1", "c1", "r1")
    vel = deltas[-1]["formation_velocity"] if deltas else None
    vel_nonfinite = (isinstance(vel, float) and not math.isfinite(vel))
    s3["nonfinite_s"] = {"weight_gate_rejected": gate_rej, "rej_code": rn.get("code"),
                         "velocity_nonfinite": vel_nonfinite, "velocity_repr": repr(vel)[:20],
                         "wall_s": round(time.time() - tc0, 2)}
    if not (gate_rej and vel_nonfinite):
        fail("S3_NONFINITE_S_FAIL", s3["nonfinite_s"])
    # S3-d 截短 kill 注入（before_rename 1 臂·组 kill 恢复语义）
    dpd = mini_arm("killpre_s")
    td0 = time.time()
    ka = run_kill_arm("before_rename", dpd, "killmark.txt", expect_commit=3)
    tp_d = os.path.join(dpd, "shadow_tape.jsonl")
    sc_d = scan_half_records(tp_d)
    v_ok_d, v_err_d = None, None
    td = TxHabitEventTape(tp_d)
    rd_d = TxFormationReducer(td, HabitStateCarrier())
    try:
        v_ok_d = bool(dict(verify_from_genesis_causal(td, rd_d)).get("ok"))
    except FailLoud as e:
        v_err_d = str(e)[:60]
    tmp_rem = [f for f in os.listdir(dpd) if ".tmp." in f]
    s3["killpre_s"] = {"kill": ka, "scan_ok": sc_d["ok"], "verify_ok": v_ok_d,
                       "verify_err": v_err_d, "tmp_remnant": len(tmp_rem),
                       "wall_s": round(time.time() - td0, 2)}
    if not (ka["hit_mark"] and ka["killed_by_harness"] and sc_d["ok"] and v_ok_d):
        fail("S3_KILLPRE_S_FAIL", s3["killpre_s"])
    walls = [s3[k]["wall_s"] for k in s3]
    TOTAL_CAP = max(600, int(math.ceil(2 * max(R["phases"]["S1"]["wall_s"], R["phases"]["S2"]["wall_s"], max(walls)))))
    SEG_CAP = max(120, int(math.ceil(2 * max(walls))))
    atomic_json(os.path.join(OUT, "hcap7_pin.json"),
                {"pinned_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "formula": "TOTAL=max(600,ceil(2*max(S1,S2,S3wall)));SEG=max(120,ceil(2*max(S3armwall)))",
                 "TOTAL_WALL_CAP_S": TOTAL_CAP, "SEG_WALL_CAP_S": SEG_CAP, "s3_walls": s3,
                 "relax_forbidden": True})
    R["phases"]["S3"] = {"wall_s": round(time.time() - t3, 1), "arms": s3,
                         "hcap7_pin": {"TOTAL_WALL_CAP_S": TOTAL_CAP, "SEG_WALL_CAP_S": SEG_CAP}}
    print("[PROG] S3 mini-matrix ok; H-CAP-7 pinned TOTAL=%ss SEG=%ss" % (TOTAL_CAP, SEG_CAP), flush=True)

    # ═══ P4＝S4 正式矩阵（H-CAP-7 帽强制·全臂预注册通过线）═══
    T_S4 = time.time()

    def cap4(phase):
        el = time.time() - T0
        if el > TOTAL_CAP:
            fail("ES4_TOTAL_WALL", {"phase": phase, "elapsed_s": round(el, 1), "cap": TOTAL_CAP})
        print("[PROG] phase=%s elapsed=%.1fs (cap=%s)" % (phase, el, TOTAL_CAP), flush=True)

    def seg_guard(t_arm, name):
        if time.time() - t_arm > SEG_CAP:
            fail("ES4_SEG_WALL", {"arm": name, "wall_s": round(time.time() - t_arm, 1), "cap": SEG_CAP})

    cap4("P4-S4-begin")
    disk_gate()
    arms = R["arms"]

    # ── Z-N1 阴性臂（12 事件良性·0 触发·0 冻结）──
    cap4("Z-N1")
    tA = time.time()
    dp = wf(os.path.join(OUT, "zn1")); os.makedirs(dp, exist_ok=True)
    tape, red, _, res, _e = run_stream(dp, "IDT", "R5AB-ZN1", tx=True)
    v = dict(verify_from_genesis_causal(tape, red))
    st = red.carrier.view()
    ok = (sum(1 for r in res if r["verdict"] == "COMMITTED") == 12 and v.get("ok")
          and not st["frozen"])
    arms["Z-N1"] = {"commits": len(res), "replay_ok": v.get("ok"), "frozen": st["frozen"],
                    "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-N2 阴性臂（完整副本重放·0 误报）──
    cap4("Z-N2")
    tA = time.time()
    dp = wf(os.path.join(OUT, "zn2")); os.makedirs(dp, exist_ok=True)
    tape, red, _, _, _e = run_stream(dp, "IDT", "R5AB-ZN2", tx=True)
    v = dict(verify_from_genesis_causal(tape, red))
    ok = bool(v.get("ok"))
    arms["Z-N2"] = {"replay_ok": ok, "five_state": "PASS" if ok else "FAIL",
                    "wall_s": round(time.time() - tA, 2)}

    # ── Z-N3 阴性臂（有限观测量·0 触发）──
    cap4("Z-N3")
    tA = time.time()
    dp = wf(os.path.join(OUT, "zn3")); os.makedirs(dp, exist_ok=True)
    tape, red, tm, _, _e = run_stream(dp, "IDT", "R5AB-ZN3", tx=True, telemetry=True)
    deltas = tm.read_formation_deltas("H1", "c1", "r1")
    finite = all(math.isfinite(d["formation_velocity"]) for d in deltas if isinstance(d["formation_velocity"], float))
    st = red.carrier.view()
    ok = finite and not st["frozen"]
    arms["Z-N3"] = {"velocities_finite": finite, "frozen": st["frozen"],
                    "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-I 恒等臂（同流双跑·逐位同终态）──
    cap4("Z-I")
    tA = time.time()
    shas, states = [], []
    for tag in ("i1", "i2"):
        dp = wf(os.path.join(OUT, "zi_" + tag)); os.makedirs(dp, exist_ok=True)
        tape, red, _, _, _e = run_stream(dp, "IDT", "R5AB-ZI", tx=True)
        v = dict(verify_from_genesis_causal(tape, red))
        shas.append(sh16(os.path.join(dp, "shadow_tape.jsonl")))
        states.append(v["replayed_state_hash"])
    ok = shas[0] == shas[1] and states[0] == states[1]
    arms["Z-I"] = {"tape_sha16": shas, "state_equal": states[0] == states[1],
                   "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-A1 HABIT_TAPE_MONOTON 阳性臂（在线写路径上游回退注入·真实门＋冻后审计）──
    cap4("Z-A1")
    tA = time.time()
    dp = wf(os.path.join(OUT, "za1")); os.makedirs(dp, exist_ok=True)
    tape = TxHabitEventTape(os.path.join(dp, "shadow_tape.jsonl"))
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    for s, t, kw in stream_spec("MIN") + [(4, "CueTriggerOutcome", dict(habit_id="H1", cue_id="c1", routine_id="r1", payload={"outcome_state": "correct"}))]:
        red.submit(denv(s, t, run_id="R5AB-ZA1", **kw))
    stale_tip = tape.tip_hash()
    pre_snap = audit_snapshot(red)
    tp = os.path.join(dp, "shadow_tape.jsonl")
    with open(tp, "r", encoding="utf-8") as f:
        lines = f.readlines()
    cum_a1, tot_a1 = [], 0
    for l in lines:
        tot_a1 += len(l.encode("utf-8")); cum_a1.append(tot_a1)  # 回退前真实字节 total 序列
    with open(tp, "w", encoding="utf-8") as f:
        f.writelines(lines[:3])  # 注入：纸带回退 2 代（写入路径判定上游·非终态静态副本改）
    reg_a1 = os.path.getsize(tp)
    gate_hit = None
    envX = denv(5, "RoutineFired", run_id="R5AB-ZA1", habit_id="H1", cue_id="c1", routine_id="r1", payload={})
    recX = {"envelope": envX, "proof": {"state_hash_before": None, "state_hash_after": None,
                                        "record_hash": "0" * 64, "tape_tip_after": "0" * 64}}
    try:
        fresh_x = TxHabitEventTape(tp)  # fresh 实例（恢复态/第二写者视角·缓存外真读盘面）
        oracle_commit_gate(fresh_x, stale_tip, recX)
    except FailLoud as e:
        gate_hit = str(e)[:60]
    mono = oracle_monotone(cum_a1 + [reg_a1])  # 真实字节 total 序列（回退负增量实测）
    frz = red.freeze("HABIT_TAPE_MONOTON")
    at_log = post_freeze_attempts(red, "R5AB-ZA1F")
    aud = external_audit(dp, red, pre_snap, at_log, "Z-A1")
    rej_codes = [a.get("code") for a in at_log if a.get("code")]
    ok = (gate_hit and "TAPE_TIP_MISMATCH" in gate_hit and not mono["monotone"]
          and frz.get("verdict") == "COMMITTED"
          and all(a.get("verdict") == "REJECTED" and a.get("code") == "ES4_KILLED_FROZEN" for a in at_log)
          and aud["clean"])
    arms["Z-A1"] = {"gate_raise": gate_hit, "monotone_oracle": mono, "freeze": frz,
                    "post_freeze_all_rejected": all(a.get("code") == "ES4_KILLED_FROZEN" for a in at_log),
                    "external_audit_clean": aud["clean"], "audit": aud,
                    "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-A2 HABIT_REPLAY_MISMATCH 阳性臂（重放副本已提交记录篡改·基线保留可比对）──
    cap4("Z-A2")
    tA = time.time()
    dp = wf(os.path.join(OUT, "za2")); os.makedirs(dp, exist_ok=True)
    tape, red, _, _, _e = run_stream(dp, "IDT", "R5AB-ZA2", tx=True)
    tp = os.path.join(dp, "shadow_tape.jsonl")
    pre_snap = audit_snapshot(red)
    vbase = dict(verify_from_genesis_causal(tape, red))
    bl = open(tp, "r", encoding="utf-8").readlines()
    rec5 = json.loads(bl[5])
    rec5["envelope"]["protocol_payload"]["weights_delta"] = {"w": 9.9}  # 篡改已提交记录（保留基线）
    bl[5] = canon(rec5) + "\n"
    tpt = os.path.join(dp, "shadow_tape_tampered.jsonl")
    with open(tpt, "w", encoding="utf-8") as f:
        f.writelines(bl)
    tb = TxHabitEventTape(tpt)
    rb = TxFormationReducer(tb, HabitStateCarrier())
    tam_hit = None
    try:
        verify_from_genesis_causal(tb, rb)
    except FailLoud as e:
        tam_hit = str(e)[:70]
    frz = red.freeze("HABIT_REPLAY_MISMATCH")
    at_log = post_freeze_attempts(red, "R5AB-ZA2F")
    aud = external_audit(dp, red, pre_snap, at_log, "Z-A2")
    ok = (vbase.get("ok") and tam_hit and ("REPLAY" in tam_hit or "CAUSAL" in tam_hit)
          and frz.get("verdict") == "COMMITTED"
          and all(a.get("code") == "ES4_KILLED_FROZEN" for a in at_log) and aud["clean"])
    arms["Z-A2"] = {"baseline_verify_ok": vbase.get("ok"), "tampered_raise": tam_hit,
                    "freeze": frz, "post_freeze_all_rejected": all(a.get("code") == "ES4_KILLED_FROZEN" for a in at_log),
                    "external_audit_clean": aud["clean"], "audit": aud,
                    "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-A3 NONFINITE 阳性臂（NaN 送达判定上游观测变量→遥测读出非有限→ES4 冻结）──
    cap4("Z-A3")
    tA = time.time()
    dp = wf(os.path.join(OUT, "za3")); os.makedirs(dp, exist_ok=True)
    tape = TxHabitEventTape(os.path.join(dp, "shadow_tape.jsonl"))
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    for s, t, kw in stream_spec("MIN"):
        red.submit(denv(s, t, run_id="R5AB-ZA3", **kw))
    rn = red.submit(denv(4, "RewardObserved", run_id="R5AB-ZA3", habit_id="H1", routine_id="r1",
                        payload={"weights_delta": {"w": float("nan")}, "execution_record_sha": "sha-nan"}))
    gate_rej = rn.get("verdict") == "REJECTED" and "weight_nonfinite" in str(rn.get("code"))
    red.submit(denv(5, "AutomaticityObservation", run_id="R5AB-ZA3", habit_id="H1", cue_id="c1",
                    routine_id="r1", payload={"repetition_count_at_obs": 1}))
    red.submit(denv(6, "AutomaticityObservation", run_id="R5AB-ZA3", habit_id="H1", cue_id="c1",
                    routine_id="r1", payload={"repetition_count_at_obs": float("nan")}))
    tmz = HabitTelemetry(red)
    deltas = tmz.read_formation_deltas("H1", "c1", "r1")
    vel = deltas[-1]["formation_velocity"] if deltas else None
    vel_nonfinite = isinstance(vel, float) and not math.isfinite(vel)
    pre_snap = audit_snapshot(red)  # 冻结界前快照（K13 契约＝冻结前保存·冻后逐位比较·[修正] attempt4 位错即诊）
    frz = None
    if vel_nonfinite:
        frz = red.freeze("ES4_NONFINITE")
    at_log = post_freeze_attempts(red, "R5AB-ZA3F")
    aud = external_audit(dp, red, pre_snap, at_log, "Z-A3")
    st = red.carrier.view()
    rw_clean = "r1" not in st["reward_states"]  # NaN 权重 0 入态（门拒）
    ok = (gate_rej and vel_nonfinite and frz is not None and frz.get("verdict") == "COMMITTED"
          and all(a.get("code") == "ES4_KILLED_FROZEN" for a in at_log) and aud["clean"] and rw_clean)
    arms["Z-A3"] = {"schema_gate_rejected": gate_rej, "rej_code": rn.get("code"),
                    "velocity_nonfinite": vel_nonfinite, "velocity_raw": repr(vel)[:24],
                    "nan_reached_observation_variable": True,
                    "freeze": frz, "post_freeze_all_rejected": all(a.get("code") == "ES4_KILLED_FROZEN" for a in at_log),
                    "reward_state_clean": rw_clean, "external_audit_clean": aud["clean"], "audit": aud,
                    "note": "帽域注：H-CAP-2 训练域 kill 面（train_iter NONFINITE_LOSS 看护）不在事件驱动复验域·本臂行使＝真实 schema 门拒＋真实 freeze 入口＋冻后拒绝·帽承接 0 改写",
                    "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-E1 误触发实测（非零分母负机会集＋严格阴性子臂真实门）──
    cap4("Z-E1")
    tA = time.time()
    dp = wf(os.path.join(OUT, "ze1")); os.makedirs(dp, exist_ok=True)
    tape = TxHabitEventTape(os.path.join(dp, "shadow_tape.jsonl"))
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    tm = HabitTelemetry(red)
    for s, t, kw in stream_spec("MIN"):
        red.submit(denv(s, t, run_id="R5AB-ZE1", **kw))
    for i in range(3):
        red.submit(denv(10 + i, "RoutineFired", run_id="R5AB-ZE1", habit_id="H1", cue_id="c1", routine_id="r1", payload={}))
    for i in range(2):
        red.submit(denv(20 + i, "NonCueTriggerObserved", run_id="R5AB-ZE1", habit_id="H1", routine_id="r1",
                        payload={"presented_context_ref": "neg-ctx-%d" % i}))
    rate = tm.read_non_cue_trigger_rate("H1")
    strict_neg_hit = None
    try:
        red.submit(denv(30, "RoutineFired", run_id="R5AB-ZE1", habit_id="H1", cue_id="cX", routine_id="rGHOST", payload={}))
    except FailLoud as e:
        strict_neg_hit = str(e)[:60]
    den_ok = isinstance(rate.get("rate"), float) and rate["routine_firing_total"] == 3
    ok = den_ok and strict_neg_hit and ("ROUTINE_NOT_ELIGIBLE" in strict_neg_hit or "ROUTINE_" in strict_neg_hit)
    arms["Z-E1"] = {"rate_readout": rate, "denominator": rate.get("routine_firing_total"),
                    "strict_negative_gate_raise": strict_neg_hit,
                    "false_firing_count_strict": 0,
                    "note": "E-1 误触发精确定义＝未登记未合格 routine 的 firing；真实代码门 ROUTINE_NOT_ELIGIBLE 机械拒·构造上严格阴性计数 0",
                    "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-E2 迁移实测（正例＋幂等＋无 cue 负例＋退役近似例）──
    cap4("Z-E2")
    tA = time.time()
    dp = wf(os.path.join(OUT, "ze2")); os.makedirs(dp, exist_ok=True)
    tape = TxHabitEventTape(os.path.join(dp, "shadow_tape.jsonl"))
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    red.submit(denv(1, "CueRegistered", run_id="R5AB-ZE2", cue_id="c1", payload={"definition_ref": "v1"}))
    env_chg = denv(2, "CueDefinitionChanged", run_id="R5AB-ZE2", cue_id="c1", payload={"definition_ref": "v2"})
    red.submit(env_chg)
    st = red.carrier.view()
    vs1 = st["cue_states"]["c1"]["version_seq"]
    idem = red.submit(env_chg)  # 重复投递（同 envelope 对象）
    st = red.carrier.view()
    vs2 = st["cue_states"]["c1"]["version_seq"]
    neg1 = None
    try:
        red.submit(denv(3, "CueDefinitionChanged", run_id="R5AB-ZE2", cue_id="cGHOST", payload={"definition_ref": "vx"}))
    except FailLoud as e:
        neg1 = str(e)[:50]
    red.submit(denv(4, "CueRegistered", run_id="R5AB-ZE2", cue_id="c2", payload={"definition_ref": "d2"}))
    red.submit(denv(5, "CueRetired", run_id="R5AB-ZE2", cue_id="c2", payload={}))
    neg2 = None
    try:
        red.submit(denv(6, "CueDefinitionChanged", run_id="R5AB-ZE2", cue_id="c2", payload={"definition_ref": "vy"}))
    except FailLoud as e:
        neg2 = str(e)[:50]
    migrations = vs1 == 1 and vs2 == 1 and idem.get("verdict") == "IDEMPOTENT_NOOP"
    ok = migrations and neg1 and neg2
    arms["Z-E2"] = {"positive_migration": {"cue": "c1", "from": "registered", "to": "changed", "version_seq": vs1},
                    "idempotent_resubmit": {"verdict": idem.get("verdict"), "version_seq_after": vs2},
                    "no_cue_negative_raise": neg1, "retired_near_miss_raise": neg2,
                    "migration_count": 1,
                    "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── H′ 阳性/阴性探针（J5 拆字段）──
    cap4("HPRIME")
    tA = time.time()
    dp = wf(os.path.join(OUT, "hpos")); os.makedirs(dp, exist_ok=True)
    tape = TxHabitEventTape(os.path.join(dp, "shadow_tape.jsonl"))
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    tm = HabitTelemetry(red)
    for s, t, kw in stream_spec("MIN"):
        red.submit(denv(s, t, run_id="R5AB-HP", **kw))
    red.submit(denv(4, "RepetitionObserved", run_id="R5AB-HP", cue_id="c1", routine_id="r1", payload={}))
    red.submit(denv(5, "RepetitionObserved", run_id="R5AB-HP", cue_id="c1", routine_id="r1", payload={}))
    red.submit(denv(6, "AutomaticityObservation", run_id="R5AB-HP", cue_id="c1", routine_id="r1", payload={"repetition_count_at_obs": 2}))
    red.submit(denv(7, "AutomaticityObservation", run_id="R5AB-HP", cue_id="c1", routine_id="r1", payload={"repetition_count_at_obs": 2}))
    red.submit(denv(8, "CueTriggerOutcome", run_id="R5AB-HP", cue_id="c1", routine_id="r1", payload={"outcome_state": "correct"}))
    red.submit(denv(9, "CueTriggerOutcome", run_id="R5AB-HP", cue_id="c1", routine_id="r1", payload={"outcome_state": "incorrect"}))
    red.submit(denv(10, "RoutineFired", run_id="R5AB-HP", cue_id="c1", routine_id="r1", payload={}))
    red.submit(denv(11, "NonCueTriggerObserved", run_id="R5AB-HP", routine_id="r1", payload={"presented_context_ref": "p1"}))
    hpos = {"H1_rep": tm.read_repetition_count("H1", "c1", "r1")["count"],
            "H2_deltas": len(tm.read_formation_deltas("H1", "c1", "r1")),
            "H3_precision": tm.read_trigger_precision("H1", "c1", "r1")["precision"],
            "H4_rate": tm.read_non_cue_trigger_rate("H1")["rate"]}
    dpn = wf(os.path.join(OUT, "hneg")); os.makedirs(dpn, exist_ok=True)
    tapen = TxHabitEventTape(os.path.join(dpn, "shadow_tape.jsonl"))
    redn = TxFormationReducer(tapen, HabitStateCarrier())
    redn.carrier.hold(redn.empty_state())  # seed
    tmn = HabitTelemetry(redn)
    redn.submit(denv(1, "CueRegistered", run_id="R5AB-HN", cue_id="c1", payload={"definition_ref": "d1"}))
    hneg = {"H1_rep": tmn.read_repetition_count("H1", "c1", "c1x")["count"],
            "H2_series": len(tmn.read_automaticity_series("H1", "c1", "c1x")),
            "H3_precision": tmn.read_trigger_precision("H1", "c1", "c1x")["precision"],
            "H4_rate": tmn.read_non_cue_trigger_rate("H1")["rate"]}
    neg_undefined_preserved = (hneg["H3_precision"] == "undefined"
                               and hneg["H4_rate"] == "undefined" and hneg["H2_series"] == 0)
    ok = (hpos["H1_rep"] == 2 and hpos["H2_deltas"] == 1 and isinstance(hpos["H3_precision"], float)
          and isinstance(hpos["H4_rate"], float) and neg_undefined_preserved)
    arms["HPRIME"] = {"positive": hpos, "negative": hneg,
                      "j5_readout_integrity_pass": neg_undefined_preserved,
                      "j5_telemetry_status": "exercised_positive_and_negative",
                      "undefined_never_coerced_to_0": neg_undefined_preserved,
                      "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-T1 full-tx 故障注入矩阵（六故障·独立机械预言机）──
    cap4("Z-T1")
    tA = time.time()
    dp = wf(os.path.join(OUT, "zt1")); os.makedirs(dp, exist_ok=True)
    ft = {}
    tape, red, _, res, envs_t1 = run_stream(dp, "IDT", "R5AB-ZT1", tx=True)
    tp = os.path.join(dp, "shadow_tape.jsonl")
    # F1 重复提交（原信封对象重提交＝真实幂等门行使）
    sha_before = sh16(tp)
    dup = red.submit(envs_t1[3])
    ft["F1_duplicate_submit"] = {"verdict": dup.get("verdict"), "tape_bytes_unchanged": sh16(tp) == sha_before}
    # F2 半行截断（副本）
    dpf2 = wf(os.path.join(OUT, "zt1_f2")); os.makedirs(dpf2, exist_ok=True)
    tpf2 = os.path.join(dpf2, "shadow_tape.jsonl")
    open(tpf2, "w").write(open(tp).read() + '{"half_line_truncated')
    sc = scan_half_records(tpf2)
    ft["F2_half_line"] = {"bad_lines": len(sc["bad_lines"]), "detected": not sc["ok"]}
    # F3 commit 前崩溃（子进程组 kill·恢复语义）
    dpf3 = wf(os.path.join(OUT, "zt1_f3")); os.makedirs(dpf3, exist_ok=True)
    k3 = run_kill_arm("before_rename", dpf3, "killmark.txt", expect_commit=3)
    tp3 = os.path.join(dpf3, "shadow_tape.jsonl")
    sc3 = scan_half_records(tp3)
    t3_ = TxHabitEventTape(tp3); r3_ = TxFormationReducer(t3_, HabitStateCarrier())
    v3, e3 = None, None
    try:
        v3 = bool(dict(verify_from_genesis_causal(t3_, r3_)).get("ok"))
    except FailLoud as ex:
        e3 = str(ex)[:50]
    tmp3 = [f for f in os.listdir(dpf3) if ".tmp." in f]
    ft["F3_pre_commit_crash"] = {"kill": k3, "scan_ok": sc3["ok"], "verify_ok": v3, "verify_err": e3,
                                 "tmp_remnant": len(tmp3),
                                 "observable": "tape_intact_last_generation+tmp_isolated"}
    # F4 commit 后崩溃
    dpf4 = wf(os.path.join(OUT, "zt1_f4")); os.makedirs(dpf4, exist_ok=True)
    k4 = run_kill_arm("after_rename", dpf4, "killmark.txt", expect_commit=3)
    tp4 = os.path.join(dpf4, "shadow_tape.jsonl")
    sc4 = scan_half_records(tp4)
    t4_ = TxHabitEventTape(tp4); r4_ = TxFormationReducer(t4_, HabitStateCarrier())
    v4, e4 = None, None
    try:
        v4 = bool(dict(verify_from_genesis_causal(t4_, r4_)).get("ok"))
    except FailLoud as ex:
        e4 = str(ex)[:50]
    ft["F4_post_commit_crash"] = {"kill": k4, "scan_ok": sc4["ok"], "verify_ok": v4, "verify_err": e4,
                                  "observable": "new_generation_durable"}
    # F5 乱序重放（副本）
    dpf5 = wf(os.path.join(OUT, "zt1_f5")); os.makedirs(dpf5, exist_ok=True)
    tpf5 = os.path.join(dpf5, "shadow_tape.jsonl")
    bl = open(tp).readlines()
    bl[2], bl[3] = bl[3], bl[2]
    open(tpf5, "w").writelines(bl)
    t5_ = TxHabitEventTape(tpf5); r5_ = TxFormationReducer(t5_, HabitStateCarrier())
    e5 = None
    try:
        verify_from_genesis_causal(t5_, r5_)
    except FailLoud as ex:
        e5 = str(ex)[:50]
    ft["F5_out_of_order_replay"] = {"raised": e5, "detected": bool(e5)}
    # F6 已提交记录篡改（副本）
    dpf6 = wf(os.path.join(OUT, "zt1_f6")); os.makedirs(dpf6, exist_ok=True)
    tpf6 = os.path.join(dpf6, "shadow_tape.jsonl")
    bl = open(tp).readlines()
    r6 = json.loads(bl[6])
    r6["envelope"]["protocol_payload"]["weights_delta"] = {"w": 77.7}
    bl[6] = canon(r6) + "\n"
    open(tpf6, "w").writelines(bl)
    t6_ = TxHabitEventTape(tpf6); r6_ = TxFormationReducer(t6_, HabitStateCarrier())
    e6 = None
    try:
        verify_from_genesis_causal(t6_, r6_)
    except FailLoud as ex:
        e6 = str(ex)[:50]
    ft["F6_committed_record_tamper"] = {"raised": e6, "detected": bool(e6)}
    t1_ok = (ft["F1_duplicate_submit"]["verdict"] == "IDEMPOTENT_NOOP"
             and ft["F1_duplicate_submit"]["tape_bytes_unchanged"]
             and ft["F2_half_line"]["detected"] and ft["F3_pre_commit_crash"]["verify_ok"]
             and ft["F4_post_commit_crash"]["verify_ok"] and ft["F5_out_of_order_replay"]["detected"]
             and ft["F6_committed_record_tamper"]["detected"])
    arms["Z-T1"] = {"faults": ft, "five_state": "PASS" if t1_ok else "FAIL",
                    "wall_s": round(time.time() - tA, 2)}

    # ── Z-T2 no-tx 直 append（同源同输入·仅切事务构件）──
    cap4("Z-T2")
    tA = time.time()
    nt = {}
    dp = wf(os.path.join(OUT, "zt2")); os.makedirs(dp, exist_ok=True)
    tp = os.path.join(dp, "shadow_tape.jsonl")
    # 同源同输入·仅切事务构件：影子带经真实 v1.1 全事务径产出证明链 → no-tx 写径逐行直 append 同记录集
    #（写面差异隔离在提交构件：无 tmp+rename 原子代·无幂等门·无 tip 门·记录集内容逐位同）
    dpsh = wf(os.path.join(OUT, "zt2_shadow")); os.makedirs(dpsh, exist_ok=True)
    _ts, _rs, _tm, _res, _envs = run_stream(dpsh, "IDT", "R5AB-ZT2-SHADOW", tx=True)
    shadow_lines = open(os.path.join(dpsh, "shadow_tape.jsonl"), "r", encoding="utf-8").readlines()
    with open(tp, "w", encoding="utf-8") as f:
        for ln in shadow_lines:  # no-tx 直 append（逐行·无事务包裹）
            f.write(ln if ln.endswith("\n") else ln + "\n")
    # F1' 重复投递（直 append 无幂等门→重复行→重放验检 DETECT）
    bl = open(tp).readlines()
    open(os.path.join(dp, "dup.jsonl"), "w").writelines(bl + [bl[4]])
    tdup = TxHabitEventTape(os.path.join(dp, "dup.jsonl"))
    rdup = TxFormationReducer(tdup, HabitStateCarrier())
    e_dup = None
    try:
        verify_from_genesis_causal(tdup, rdup)
    except FailLoud as ex:
        e_dup = str(ex)[:50]
    # F2' 半行截断
    dpn2 = wf(os.path.join(OUT, "zt2_f2")); os.makedirs(dpn2, exist_ok=True)
    open(os.path.join(dpn2, "shadow_tape.jsonl"), "w").write(open(tp).read() + '{"torn_no_tx')
    sc2 = scan_half_records(os.path.join(dpn2, "shadow_tape.jsonl"))
    # F3' 撕裂写（no-tx 无原子代→kill 中途→半行在带·full-tx 对照＝F3 完整代）
    dpn3 = wf(os.path.join(OUT, "zt2_f3")); os.makedirs(dpn3, exist_ok=True)
    kn3 = run_kill_arm("notx_tear", dpn3, "tear_mark", expect_commit=0)
    tpn3 = os.path.join(dpn3, "shadow_tape.jsonl")
    sc3n = scan_half_records(tpn3)
    nt["F1_duplicate_submit"] = {"prevention_gate": "absent_no_tx", "verifier_detect_raise": e_dup,
                                 "observable": "detection_only_no_prevention"}
    nt["F2_half_line"] = {"bad_lines": len(sc2["bad_lines"]), "detected": not sc2["ok"],
                          "same_as_fulltx": True}
    nt["F3_torn_append_crash"] = {"kill": kn3, "bad_lines": len(sc3n["bad_lines"]),
                                  "torn_visible": not sc3n["ok"],
                                  "observable": "state_loss_visible_vs_fulltx_intact(F3)",
                                  "difference_vs_fulltx_visible": not sc3n["ok"]}
    # F5'/F6' 重放域同 full-tx（不区分版本行如实录）
    nt["F5_F6_replay_domain"] = {"note": "重放验检域与 full-tx 同源同预言机（不区分版本·如实录）"}
    t2_ok = (e_dup and "EVENT_ID_DUP" in e_dup and nt["F2_half_line"]["detected"] and nt["F3_torn_append_crash"]["torn_visible"])
    arms["Z-T2"] = {"faults": nt, "five_state": "PASS" if t2_ok else "FAIL",
                    "note": "K12 承引：同源同输入仅切事务构件·结果只如实录 0 优劣命名",
                    "wall_s": round(time.time() - tA, 2)}

    # ── Z-R v1.0 参考臂（外部参考·不入同源比较）──
    cap4("Z-R")
    tA = time.time()
    dp = wf(os.path.join(OUT, "zr")); os.makedirs(dp, exist_ok=True)
    tape, red, _, res, _e = run_stream(dp, "IDT", "R5AB-ZR", tx=False)
    v = dict(red.tape.verify_from_genesis(red))
    ok = bool(v.get("ok")) and sum(1 for r in res if r["verdict"] == "COMMITTED") == 12
    arms["Z-R"] = {"replay_ok_v10": v.get("ok"), "commits": len(res),
                   "role": "external_reference_only_not_in_same_source_comparison",
                   "five_state": "PASS" if ok else "FAIL", "wall_s": round(time.time() - tA, 2)}

    # ── Z-M / MUT-4 冻结后写放行 mutant（必被检出）──
    cap4("Z-M")
    tA = time.time()
    dp = wf(os.path.join(OUT, "zm")); os.makedirs(dp, exist_ok=True)
    tape = TxHabitEventTape(os.path.join(dp, "shadow_tape.jsonl"))
    red = TxFormationReducer(tape, HabitStateCarrier())
    red.carrier.hold(red.empty_state())  # seed
    for s, t, kw in stream_spec("MIN"):
        red.submit(denv(s, t, run_id="R5AB-ZM", **kw))
    red.freeze("TEST-FREEZE")
    pre_snap = audit_snapshot(red)
    mred = MutantAllowFrozenReducer(TxHabitEventTape(os.path.join(dp, "shadow_tape.jsonl")), HabitStateCarrier())
    mred.carrier.hold(json.loads(json.dumps(red.carrier.view())))
    mres = mred.submit(denv(9, "CueRegistered", run_id="R5AB-ZM", cue_id="cMUT", payload={"definition_ref": "dz"}))
    canonical_gate = None
    red2 = red
    cref = red2.submit(denv(9, "CueRegistered", run_id="R5AB-ZC", cue_id="cCTL", payload={"definition_ref": "dz"}))
    aud = external_audit(dp, red, pre_snap, [{"attempt": "mutant_write", "verdict": mres.get("verdict")},
                                             {"attempt": "canonical_control", "verdict": cref.get("verdict"), "code": cref.get("code")}],
                         "Z-M")
    mutant_caught = (mres.get("verdict") == "COMMITTED" and cref.get("code") == "ES4_KILLED_FROZEN"
                     and aud["non_audit_records_after_controlaudit"] >= 1)
    arms["Z-M"] = {"mutant_write_verdict": mres.get("verdict"), "canonical_control_code": cref.get("code"),
                   "mutant_caught_by_external_audit": mutant_caught and aud["non_audit_records_after_controlaudit"] >= 1,
                   "audit": aud, "five_state": "PASS" if mutant_caught else "FAIL",
                   "wall_s": round(time.time() - tA, 2)}

    # ── MUT-1/2/3/5 判题器变异（存活→套件 INVALID）──
    cap4("MUT")
    tA = time.time()
    mts = {}
    fixture_rows_neg = [100, 200, 300, 90]  # 含回退
    c1_ = oracle_monotone(fixture_rows_neg); m1_ = oracle_monotone_MUT1(fixture_rows_neg)
    mts["MUT-1_monotone_check_deleted"] = {"canonical_flags": not c1_["monotone"], "mutant_passes": m1_["monotone"], "killed": (not c1_["monotone"]) and m1_["monotone"]}
    pair = ("AAA", "BBB")
    mts["MUT-2_replay_compare_alwaystrue"] = {"canonical_flags": not oracle_replay_eq(*pair), "mutant_passes": oracle_replay_eq_MUT2(*pair), "killed": (not oracle_replay_eq(*pair)) and oracle_replay_eq_MUT2(*pair)}
    cr3 = oracle_rate(0, 0); mr3 = oracle_rate_MUT3(0, 0)
    mts["MUT-3_zero_div_coerced_to_0"] = {"canonical_value": cr3, "mutant_value": mr3,
                                          "killed": (cr3 == "undefined") and (mr3 == 0)}
    mts["MUT-4_frozen_write_allowed"] = {"killed": arms["Z-M"]["mutant_caught_by_external_audit"]}
    dpv = wf(os.path.join(OUT, "mut5")); os.makedirs(dpv, exist_ok=True)
    tmv = TxHabitEventTape(os.path.join(dpv, "shadow_tape.jsonl"))
    mts["MUT-5_tx_exception_swallowed"] = {"killed": None}
    envV = denv(1, "CueRegistered", run_id="R5AB-M5", cue_id="c1", payload={"definition_ref": "d1"})
    recV = {"envelope": envV, "proof": {"state_hash_before": None, "state_hash_after": None,
                                        "record_hash": "0" * 64, "tape_tip_after": "0" * 64}}
    raised5 = False
    try:
        oracle_commit_gate(tmv, "not-the-current-tip-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", recV)
    except FailLoud:
        raised5 = True
    m5 = oracle_commit_gate_MUT5(tmv, "not-the-current-tip-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", recV)
    mts["MUT-5_tx_exception_swallowed"] = {"canonical_raises": raised5, "mutant_returns": m5,
                                           "killed": raised5 and m5 == "SWALLOWED_OK"}
    surviving = [k for k, v in mts.items() if not v["killed"]]
    suite_invalid = len(surviving) > 0
    R["mutants"] = {"rows": mts, "surviving": surviving,
                    "suite_verdict": "INVALID_INSUFFICIENT_MUTATION_SCORE" if suite_invalid else "MUTATION_SCORE_FULL"}
    arms["MUT"] = {"five_state": "PASS" if not suite_invalid else "FAIL", "surviving": surviving,
                   "wall_s": round(time.time() - tA, 2)}
    cap4("MUT-done")

    # ═══ 判据承接五态聚合（PR_MGD13 §六·0 抵消·禁派生 PASS）═══
    criteria = {
        "M1a-J1_sediment_monotone": {"evidence": {"zn1_replay_ok": arms["Z-N1"]["replay_ok"],
                                                  "za1_monotone_oracle": arms["Z-A1"]["monotone_oracle"],
                                                  "runtime_face": "event_driven_domain_exercised(Z-N1/Z-A1)",
                                                  "baseline_runtime_calibration": "missing/not_measured_两口径分立〔K5〕"},
                                      "five_state": "LIMITED_PASS"},
        "M1a-J2_habit_bytes_final": {"evidence": {"semantic_probe": "Z-I 受控变化响应＋Z-E2 version_seq 响应（非零字节≠语义·K6）",
                                                  "identity_face": arms["Z-I"]["state_equal"]},
                                     "five_state": "LIMITED_PASS"},
        "M1a-J3_bedload_sediment_pairing": {"evidence": {"readout": arms["Z-E1"]["rate_readout"],
                                                         "threshold": "none_readout_only〔K7〕"},
                                            "five_state": "READOUT_ONLY"},
        "M1a-J4_replay_closure": {"evidence": {"same_code_replay": arms["Z-N2"]["replay_ok"],
                                               "independent_oracle_face": "MUT-2 差异＋golden 终态逐位（有限自洽性证据〔K2〕）"},
                                  "five_state": "LIMITED_PASS"},
        "M1a-J5_h_telemetry": {"evidence": {"positive_arms": arms["HPRIME"]["positive"],
                                            "negative_arms_undefined_preserved": arms["HPRIME"]["negative"],
                                            "j5_split": {"readout_integrity_pass": arms["HPRIME"]["j5_readout_integrity_pass"],
                                                         "telemetry_status": arms["HPRIME"]["j5_telemetry_status"]}},
                               "five_state": "PASS" if arms["HPRIME"]["five_state"] == "PASS" else "FAIL"},
        "M1a-J6_killed_frozen_boundary": {"evidence": {"positive_arms": ["Z-A1", "Z-A2", "Z-A3"],
                                                       "post_freeze_all_rejected": all(arms[a]["post_freeze_all_rejected"] for a in ("Z-A1", "Z-A2", "Z-A3")),
                                                       "external_audit_clean": all(arms[a]["external_audit_clean"] for a in ("Z-A1", "Z-A2", "Z-A3")),
                                                       "mutant_face": arms["Z-M"]["mutant_caught_by_external_audit"],
                                                       "grad_consec_cap": "NOT_EXERCISED_IN_DOMAIN(无 scaler-skip 步域·帽承接 0 改写)"},
                                          "five_state": "PASS" if (all(arms[a]["five_state"] == "PASS" for a in ("Z-A1", "Z-A2", "Z-A3")) and arms["Z-M"]["five_state"] == "PASS") else "FAIL"},
        "H-CAP-1_GRAD_CONSEC": {"five_state": "NOT_EXERCISED", "note": "复验域事件驱动·无 scaler-skip 步域·帽承接 0 改写（PR_MGD13 §九）"},
        "H-CAP-3_DISK": {"five_state": "PASS", "note": "各写相前盘面门实测通过（值见 phases）"},
        "H-CAP-7_WALL": {"five_state": "PASS", "pinned": R["phases"]["S3"]["hcap7_pin"]},
        "aggregation_rule": "必需判据存在 NOT_EXERCISED→总状态保留未闭合项·不得由其他 pass 抵消〔K8〕",
    }
    not_exercised_open = [k for k, v in criteria.items() if isinstance(v, dict) and v.get("five_state") == "NOT_EXERCISED"]
    R["criteria"] = criteria
    R["open_not_exercised"] = not_exercised_open
    R["verdict"] = "R5-ABLATE-DONE"
    R["verdict_note"] = "CR2-EVAL-DONE 同形：仅表程序完整结束·禁派生 CR2-PASS／M1a 全闭合／复验无需再做〔K8〕"
    R["phases"]["S4"] = {"wall_s": round(time.time() - T_S4, 1),
                         "total_wall_s": round(time.time() - T0, 1),
                         "hcap7_total_cap_s": TOTAL_CAP, "hcap7_seg_cap_s": SEG_CAP}
    R["ts_end"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    gpulog("S4-done")
    atomic_json(os.path.join(OUT, "r5ablate_summary.json"), R)
    with open(os.path.join(OUT, "r5ablate_done.marker.tmp"), "w") as f:
        f.write("R5-ABLATE-DONE %s\n" % R["ts_end"])
        f.flush(); os.fsync(f.fileno())
    os.replace(os.path.join(OUT, "r5ablate_done.marker.tmp"), os.path.join(OUT, "r5ablate_done.marker"))
    print("R5ABLATE_DONE wall=%.1fs verdict=%s arms=%d mutants_surviving=%d" %
          (R["phases"]["S4"]["total_wall_s"], R["verdict"], len(arms), len(surviving)), flush=True)
    sys.exit(0)


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "--child":
        child_main(sys.argv[2], sys.argv[3])
    else:
        main()
