# -*- coding: utf-8 -*-
"""patch_runner237.py — 队237 runner 修订Ⅲ 生成脚本（底本 run_pr_contrast236.py bb0b5d8e7bbaab62 只读 0 触→独立新立 run_pr_contrast237.py）
逐条替换＝每条 old 串须唯一命中（≠1 即 fail-loud）·0 含值·diff 台账见 K1 §三"""
import hashlib, os, sys
D = "/home/z/my-project/experiments/PR_CONTRAST_runner_鲍勃_20261221"
SRC = os.path.join(D, "run_pr_contrast236.py"); DST = os.path.join(D, "run_pr_contrast237.py")
src = open(SRC, encoding="utf-8").read()
assert hashlib.sha256(src.encode("utf-8")).hexdigest().startswith("bb0b5d8e7bbaab62"), "底本指纹不合"
E = []
# E1 头注
E.append(('"""run_pr_contrast236.py — 队236 PR_CONTRAST 对照系 runner 修订件（独立新立·底本＝同包 run_pr_contrast208.py 1db530c02a165689·原件 0 触）',
'''"""run_pr_contrast237.py — 队237 PR_CONTRAST 对照系 runner 修订Ⅲ（独立新立·底本＝同包 run_pr_contrast236.py bb0b5d8e7bbaab62·原件 0 触）
鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 320 例·2026-12-21
令源＝主控队233 验收回执 §三.4/§四（逐态落盘＋信号处理器＋预算闸）＋PI 1221 11:51:04 帧「点火后不受硬门约束毕竟已不空转」＋PI 1221 19:33:02 帧「硬帽读法…点火后不计…毕竟已非空转」
＋队237 任务书 [修正·PI 1221 19:33 帧兑付]（主控·Workflow 2·帧存 handover/PI_帧存_20261221_1933_卡链与硬帽点火后不计帧.md）
[队237 a] 逐态落盘：每态读毕即原子写 readings/states/state_<态>.json（tmp＋fsync＋os.replace）＋states_MANIFEST.json（逐件 sha256）·全态毕仍落 contrast_readings.json（承 236·增 states_manifest 引用键）
[队237 b] SIGINT/SIGTERM 处理器→出口事件：处理器置 abort_reason→独立线程执行幂等出口（t1 守恒核＋budget_log＋run_ledger exit 事件·与 atexit 共用）→os._exit(128+signum)·逐态已读件＝中断保险
[队237 c 改形] 预算闸＝0 mid-run stop：硬帽（HARD_DEADLINE）／wall_cap 余量与越界＝规划面登记（首态实测→线性外推全态落 budget_projection.json·越界一次性 log）·0 早停 0 止损；disk 2GB 闸维持 fail-loud（写盘保护·非帽/余量类·0 回退）；点火前余量下限自检改规划面知情（执行书 §六 同步）
[队237 d] R1–R14 封堵保持 0 回退：PURE SECTION／G0／面 A／面 B／必要臂合取／EXIT_FILES 17 项／值面常量＝逐字承 236（diff 台账逐条对表 K1 §三）·τ_num 读入沿 R12 甲
---- 以下＝承 run_pr_contrast236.py 头注（原文承录·[队237] 段为准） ----
run_pr_contrast236.py — 队236 PR_CONTRAST 对照系 runner 修订件（独立新立·底本＝同包 run_pr_contrast208.py 1db530c02a165689·原件 0 触）'''))
# E2 import
E.append(('import os, sys, json, math, time, copy, hashlib, atexit, threading, _thread, shutil, re\n',
          'import os, sys, json, math, time, copy, hashlib, atexit, threading, _thread, shutil, re, signal   # [队237 b] signal\n'))
# E3 硬帽不可推导→规划面
E.append(('''    except Exception as e: raise RuntimeError("[fail-loud] HARD_DEADLINE 未设且容器启动时刻不可得（%s）·预算闸硬帽无法钉定·0 点火" % e)''',
          '''    except Exception as e: HARD_DEADLINE = None; HD_SRC = "不可推导（%s）·规划面如实列〔队237 c 改形〕" % (e,)   # [队237 c 改形] 原＝fail-loud 0 点火→改规划面登记（0 准入闸）'''))
# E4 budget_check＋规划面助手（PURE SECTION 内）
E.append(('''def budget_check(tag):
    if HARD_DEADLINE and time.time() > HARD_DEADLINE: fail("预算闸·机面开机窗硬帽到@%s（受阻存档）" % tag)
    if wall() > WALL_CAP: fail("预算闸 wall>%ss@%s" % (WALL_CAP, tag))
    d = disk_now()''',
'''STATE_ORDER = ["base", "A0", "cell_off", "cell_on", "sham", "B_M", "B_C", "B_T", "B_ALL"]   # [队237 a/c] 对照系态读数序（承 236 read_state 调用序·0 变）
STATE_TIMES = {}                       # [队237 c] 态→实测秒
OVERRUN = {"hard_deadline": False, "wall_cap": False}   # [队237 c] 越界登记位（0 止损）
def _budget_note(tag):   # [队237 c 改形] 越硬帽/越 wall＝一次性登记＋log·0 mid-run stop〔PI 1221 11:51:04＋19:33 帧〕
    if HARD_DEADLINE and time.time() > HARD_DEADLINE and not OVERRUN["hard_deadline"]:
        OVERRUN["hard_deadline"] = True
        if os.path.isdir(OUT): log("[规划面] 已越开机窗硬帽@%s（0 止损·点火后跑完该项为止·队237 c 改形）" % tag)
    if wall() > WALL_CAP and not OVERRUN["wall_cap"]:
        OVERRUN["wall_cap"] = True
        if os.path.isdir(OUT): log("[规划面] 已越 wall_cap=%ss@%s（0 止损·点火后跑完该项为止·队237 c 改形）" % (WALL_CAP, tag))
def _projection():   # [队237 c 改形] 首态实测→线性外推全态（规划面知情件·不构成任何早停/止损触发）
    done = [s for s in STATE_ORDER if s in STATE_TIMES]; per = {s: round(STATE_TIMES[s], 1) for s in done}; est = None
    if done:
        mean_s = sum(STATE_TIMES[s] for s in done) / len(done); rem_n = len(STATE_ORDER) - len(done); rem_s = mean_s * rem_n
        est = {"per_state_mean_s": round(mean_s, 1), "n_states_total": len(STATE_ORDER), "n_states_done": len(done),
               "extrapolated_total_read_s": round(mean_s * len(STATE_ORDER), 1), "extrapolated_remaining_s": round(rem_s, 1), "elapsed_s": round(wall(), 1),
               "projected_end_past_wall_cap": bool(wall() + rem_s > WALL_CAP),
               "note": "线性外推＝已读态均值×9 态·规划面知情件·0 早停 0 止损〔队237 c 改形〕·base 为最短态→仅首态时外推＝下界·训练面耗时另计（队233 真卡下界见 K1 §一）"}
        if HARD_DEADLINE:
            est["hard_deadline_ts"] = datetime.fromtimestamp(HARD_DEADLINE).strftime("%Y-%m-%dT%H:%M:%S"); est["remain_at_projection_s"] = round(HARD_DEADLINE - time.time())
            est["projected_end_past_hard_deadline"] = bool(time.time() + rem_s > HARD_DEADLINE)
    return {"schema": "budget_projection v1（队237·规划面知情件·非判据）", "run_id": RUN_ID, "dryrun": DRY, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC,
            "wall_cap_s": WALL_CAP, "open_window_cap_s": OPEN_WINDOW_CAP_S, "state_order": STATE_ORDER, "state_times_s": per, "extrapolation": est,
            "overrun": dict(OVERRUN), "mid_run_stop": False, "ts": now()}
def dump_atomic(o, n, sub=""):   # [队237 a] 原子写（tmp＋fsync＋os.replace）
    d = os.path.join(OUT, sub) if sub else OUT; os.makedirs(d, exist_ok=True)
    p = os.path.join(d, n); tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f: json.dump(o, f, ensure_ascii=False, indent=1, default=float); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, p); return p
def write_projection(tag):
    return dump_atomic(_projection(), "budget_projection.json")
def _write_state(name, sec):   # [队237 a] 逐态落盘＋MANIFEST 原子更新（B-T nll/js 按构造不入·修订件 §2.2·与全量件同口径）
    rec = {"state": name, "run_id": RUN_ID, "runner_sha16": sha_file(os.path.abspath(__file__))[:16], "dryrun": DRY,
           "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用·0 入论文" if DRY else ""), "elapsed_s": round(sec, 1), "ts": now(),
           "probes": [{"id": p["id"], "lang": p["lang"], "group": p["group"]} for p in probes], "read": copy.deepcopy(R[name])}
    if name == "B_T": rec["read"]["nll"] = [None] * len(probes); rec["read"]["js"] = [None] * len(probes)
    dump_atomic(rec, "state_%s.json" % name, "states")
    sd = os.path.join(OUT, "states"); fs = sorted(f for f in os.listdir(sd) if f.startswith("state_") and f.endswith(".json"))
    return dump_atomic({"schema": "states_manifest v1（队237 a·逐态落盘·每态读毕原子更新）", "run_id": RUN_ID, "dryrun": DRY, "n_states_done": len(fs),
                        "files": {f: sha_file(os.path.join(sd, f)) for f in fs}, "ts": now()}, "states_MANIFEST.json", "states")
def budget_check(tag):   # [队237 c 改形] 硬帽/wall＝规划面登记（0 mid-run stop）·disk 2GB 维持 fail-loud（写盘保护·0 回退）
    _budget_note(tag)
    d = disk_now()'''))
# E5 余量自检→规划面
E.append(('''if not HARD_DEADLINE: fail("预算闸硬帽未钉定·0 点火")
_remain = HARD_DEADLINE - time.time()
if _remain < MIN_REMAIN_S: fail("预算闸自检：开机窗硬帽余量 %.0f s＜下限 %d s（src=%s）·受阻存档 0 点火" % (_remain, MIN_REMAIN_S, HD_SRC))''',
'''_remain = (HARD_DEADLINE - time.time()) if HARD_DEADLINE else None   # [队237 c 改形] 余量＝规划面如实列·原「未钉定→0 点火」「余量＜600 s→0 点火」两闸改知情 log（点火前规划面＝执行书 §六·点火后跑完该项为止）
if HARD_DEADLINE is None: log("[规划面] 开机窗硬帽不可推导（src=%s）·如实列·0 准入闸〔队237 c 改形〕" % HD_SRC)
elif _remain < MIN_REMAIN_S: log("[规划面] 开机窗硬帽余量 %.0f s＜%d s（src=%s）·规划面知情·0 不点火闸〔队237 c 改形〕" % (_remain, MIN_REMAIN_S, HD_SRC))'''))
# E6 出口件守卫增逐态目录
E.append(('''if _pre: fail("出口件 0 覆盖守卫：HERE 已有在档出口件 %s·读数 0 改→换新 HERE（干跑＝新目录）" % _pre)''',
'''if _pre: fail("出口件 0 覆盖守卫：HERE 已有在档出口件 %s·读数 0 改→换新 HERE（干跑＝新目录）" % _pre)
if os.path.isdir(os.path.join(OUT, "states")) or os.path.exists(os.path.join(OUT, "budget_projection.json")): fail("出口件 0 覆盖守卫：HERE 已有逐态已读件/规划面件〔队237 a/c 增列·同一守卫〕·换新 HERE")'''))
# E7 出口幂等化＋信号处理器
E.append(('''def _atexit_archive():   # [承181 F3·D1] 任何出口＝t1 守恒核＋受阻存档＋台账 exit 事件
    status = "done" if os.path.exists(os.path.join(HERE, "DONE")) else "aborted"
    try:''',
'''_EXIT_LOCK = threading.Lock(); _EXIT_DONE = [False]; EXIT_REASON = [None]   # [队237 b] 出口幂等（atexit／信号处理器共用·锁）
def _archive_once(reason):   # [承181 F3·D1·队237 b 改形] 任何出口＝t1 守恒核＋受阻存档＋台账 exit 事件（_atexit_archive 同体·幂等）
    with _EXIT_LOCK:
        if _EXIT_DONE[0]: return
        _EXIT_DONE[0] = True; EXIT_REASON[0] = reason
    status = "done" if os.path.exists(os.path.join(HERE, "DONE")) else "aborted"
    try:'''))
E.append(('''        pc = pin_t1_check("atexit:" + status) if "pin_t1_check" in globals() else {"conserved": None}
        dump({"status": status, "abort_reason": ABORT["reason"], "wall_s": round(wall(), 1), "wall_cap_s": WALL_CAP, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC,
              "disk_b": disk_now(), "disk_cap_b": DISK_CAP, "pin_t1_conserved": pc["conserved"], "dryrun": DRY, "ts": now()}, "budget_log.json")
    finally:
        with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "exit", "run_id": RUN_ID, "ts": now(), "status": status, "reason": ABORT["reason"]}) + "\\n")
atexit.register(_atexit_archive)''',
'''        pc = pin_t1_check(reason + ":" + status) if "pin_t1_check" in globals() else {"conserved": None}
        try: write_projection("exit")
        except Exception as _pe: log("[warn] 规划面件出口落盘异常", type(_pe).__name__)
        try: _sd = os.path.join(OUT, "states"); _st = sorted(f for f in os.listdir(_sd) if f.startswith("state_") and f.endswith(".json")) if os.path.isdir(_sd) else []
        except OSError: _st = []
        dump({"status": status, "abort_reason": ABORT["reason"], "exit_reason": reason, "wall_s": round(wall(), 1), "wall_cap_s": WALL_CAP, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC,
              "disk_b": disk_now(), "disk_cap_b": DISK_CAP, "pin_t1_conserved": pc["conserved"], "dryrun": DRY,
              "overrun": dict(OVERRUN), "state_times_s": {s: round(v, 1) for s, v in STATE_TIMES.items()}, "states_on_disk": _st,   # [队237 a/b/c] 出口登记
              "ts": now()}, "budget_log.json")
    finally:
        with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "exit", "run_id": RUN_ID, "ts": now(), "status": status, "reason": ABORT["reason"], "exit_reason": reason}) + "\\n")
atexit.register(lambda: _archive_once("atexit"))
def _signal_exit(signum, frame):   # [队237 b] SIGINT/SIGTERM 处理器：置 reason→独立线程执行幂等出口→os._exit（主线程即便在生成路径亦由线程落出口件）
    ABORT["reason"] = "信号 %d（SIGINT/SIGTERM·席侧或外部中止·逐态已读件在档＝中断保险·队237 b）" % signum
    try: log("[signal]", ABORT["reason"])
    except Exception: pass
    def _run(): _archive_once("signal:%d" % signum); os._exit(128 + signum)
    threading.Thread(target=_run, daemon=True).start()
signal.signal(signal.SIGTERM, _signal_exit); signal.signal(signal.SIGINT, _signal_exit)'''))
# E8 watchdog→规划面登记
E.append(('''def _deadline_watchdog():   # [承181 F6b]
    while not _WD_STOP.wait(15):
        if (HARD_DEADLINE and time.time() > HARD_DEADLINE) or wall() > WALL_CAP:
            ABORT["reason"] = "预算闸 watchdog：%s（受阻存档）" % ("开机窗硬帽 HARD_DEADLINE 到" if HARD_DEADLINE and time.time() > HARD_DEADLINE else "wall>%ss" % WALL_CAP)
            log("[fail-loud]", ABORT["reason"]); _thread.interrupt_main(); return''',
'''def _deadline_watchdog():   # [承181 F6b·队237 c 改形] 原＝越帽/越 wall→interrupt_main 中止；现＝越界一次性登记＋规划面件刷新·0 中止
    while not _WD_STOP.wait(15):
        _budget_note("watchdog")
        if OVERRUN["hard_deadline"] or OVERRUN["wall_cap"]:
            try: write_projection("watchdog")
            except Exception: pass'''))
E.append(('log("预算闸自检", "HARD_DEADLINE=%s src=%s remain=%.0fs wall_cap=%ss disk_b=%d%s" % (HARD_DEADLINE, HD_SRC, _remain, WALL_CAP, disk_now(),',
          'log("规划面自检", "HARD_DEADLINE=%s src=%s remain=%s wall_cap=%ss disk_b=%d%s" % (HARD_DEADLINE, HD_SRC, ("%.0fs" % _remain) if _remain is not None else "n/a", WALL_CAP, disk_now(),'))
# E9 read_state 逐态落盘
E.append(('''    fresh_state(); set_rows(rows)
    for i in range(len(probes)):
        budget_check("read:" + name)''',
'''    fresh_state(); set_rows(rows); _t_state = time.time()   # [队237 a/c] 态计时
    for i in range(len(probes)):
        budget_check("read:" + name)'''))
E.append(('''        for T in TEMPS: R[name]["samp"][T][i] = generate(ids, T, N_SAMP, seed=20261221 + i)
    log("state done", name)''',
'''        for T in TEMPS: R[name]["samp"][T][i] = generate(ids, T, N_SAMP, seed=20261221 + i)
    log("state done", name)
    STATE_TIMES[name] = time.time() - _t_state   # [队237 a/c] 逐态原子落盘＋规划面件刷新（每态读毕·0 止损）
    _write_state(name, STATE_TIMES[name]); write_projection("state:" + name)
    log("state flushed", name, "%.1fs" % STATE_TIMES[name])'''))
# E10 全量件增引用键
E.append(('''      "pl_on_tokens": len(pl_on), "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用·0 入论文" if DRY else "")}, "contrast_readings.json")''',
'''      "pl_on_tokens": len(pl_on), "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用·0 入论文" if DRY else ""),
      "states_manifest": "readings/states/states_MANIFEST.json（队237 a·逐态落盘件索引·本件＝全态汇编）", "state_times_s": {s: round(v, 1) for s, v in STATE_TIMES.items()}}, "contrast_readings.json")'''))
# E11 run_summary 增登记
E.append(('''      "wall_s": round(wall(), 1), "disk_b": disk, "ts_end": now()}''',
'''      "wall_s": round(wall(), 1), "disk_b": disk, "ts_end": now(),
      "state_times_s": {s: round(v, 1) for s, v in STATE_TIMES.items()}, "budget_projection": "budget_projection.json（规划面知情件·0 止损触发·队237 c 改形）",   # [队237 a/c]
      "signal_exit": "SIGINT/SIGTERM 处理器→幂等出口件（队237 b）", "mid_run_budget_stop": False}'''))
out = src
for i, (o, n) in enumerate(E, 1):
    c = out.count(o)
    if c != 1: print("[fail-loud] E%d old 串命中 %d（须唯一）" % (i, c)); sys.exit(1)
    out = out.replace(o, n)
assert not os.path.exists(DST), "DST 已在档（append-only·拒绝覆盖）"
open(DST, "w", encoding="utf-8").write(out)
print("OK edits=%d lines=%d sha16=%s" % (len(E), out.count("\n"), hashlib.sha256(out.encode("utf-8")).hexdigest()[:16]))
