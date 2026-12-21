# -*- coding: utf-8 -*-
"""patch_runner237_v2.py — 队237 runner 修订Ⅲ 第二遍（双审回单 kimi_main3 最小修补·E15–E18·在 run_pr_contrast237.py 首稿 8d5c562aeabc4ef4 上就地修订·底本 236 仍 0 触）
E15 [kimi Q2-7/Q2-2] 信号出口：归档「已开始」与「已完成」分离（Event）·重复信号等待首次归档完成再 _exit·出口线程 try/finally 必 _exit
E16 [kimi Q1-1] MANIFEST 目录重建抽成 _write_manifest()·出口归档时重建一次（态文件已写/MANIFEST 未更新的窗口被杀→出口自愈）·增 run_id 核
E17 [kimi Q4]   规划面件：estimate_kind／bound_type／authoritative_for_*:false／mid_run_budget_stop 机器可检字段·note 改「非准入/中止/统计依据」
E18 [kimi Q3]   文案：0 mid-run stop 限定为预算/帽类（disk 写盘保护闸除外）"""
import hashlib, os, sys
D = "/home/z/my-project/experiments/PR_CONTRAST_runner_鲍勃_20261221"; F = os.path.join(D, "run_pr_contrast237.py")
src = open(F, encoding="utf-8").read()
assert hashlib.sha256(src.encode("utf-8")).hexdigest().startswith("8d5c562aeabc4ef4"), "首稿指纹不合"
E = []
# E15
E.append(('''_EXIT_LOCK = threading.Lock(); _EXIT_DONE = [False]; EXIT_REASON = [None]   # [队237 b] 出口幂等（atexit／信号处理器共用·锁）
def _archive_once(reason):   # [承181 F3·D1·队237 b 改形] 任何出口＝t1 守恒核＋受阻存档＋台账 exit 事件（_atexit_archive 同体·幂等）
    with _EXIT_LOCK:
        if _EXIT_DONE[0]: return
        _EXIT_DONE[0] = True; EXIT_REASON[0] = reason
    status = "done" if os.path.exists(os.path.join(HERE, "DONE")) else "aborted"''',
'''_EXIT_LOCK = threading.Lock(); _EXIT_DONE = [False]; EXIT_REASON = [None]; _EXIT_FINISHED = threading.Event()   # [队237 b] 出口幂等（atexit／信号处理器共用·锁）
def _archive_once(reason):   # [承181 F3·D1·队237 b 改形] 任何出口＝t1 守恒核＋受阻存档＋台账 exit 事件（幂等）
    with _EXIT_LOCK:
        if _EXIT_DONE[0]: _EXIT_FINISHED.wait(180); return   # [队237 b·kimi Q2-7 修补] 重复信号＝等待首次归档完成（首稿见 DONE 即 _exit 会截断在途归档）
        _EXIT_DONE[0] = True; EXIT_REASON[0] = reason
    try: _archive_body(reason)
    finally: _EXIT_FINISHED.set()
def _archive_body(reason):   # [承181 F3·D1·队237 b 改形] 任何出口＝t1 守恒核＋受阻存档＋台账 exit 事件
    status = "done" if os.path.exists(os.path.join(HERE, "DONE")) else "aborted"'''))
E.append(('''    def _run(): _archive_once("signal:%d" % signum); os._exit(128 + signum)''',
'''    def _run():   # [队237 b·kimi Q2-2 修补] 归档异常亦必 _exit（不留半死进程）
        try: _archive_once("signal:%d" % signum)
        except Exception as _e:
            try: log("[fail-loud] 信号出口归档异常（逐态已读件不受影响）", type(_e).__name__)
            except Exception: pass
        finally: os._exit(128 + signum)'''))
# E16
E.append(('''    dump_atomic(rec, "state_%s.json" % name, "states")
    sd = os.path.join(OUT, "states"); fs = sorted(f for f in os.listdir(sd) if f.startswith("state_") and f.endswith(".json"))
    return dump_atomic({"schema": "states_manifest v1（队237 a·逐态落盘·每态读毕原子更新）", "run_id": RUN_ID, "dryrun": DRY, "n_states_done": len(fs),
                        "files": {f: sha_file(os.path.join(sd, f)) for f in fs}, "ts": now()}, "states_MANIFEST.json", "states")''',
'''    dump_atomic(rec, "state_%s.json" % name, "states")
    return _write_manifest()
def _write_manifest():   # [队237 a·kimi Q1-1 修补] MANIFEST＝目录列举重建（态文件已写/MANIFEST 未更新窗口被杀→出口归档再建一次自愈）·增 run_id 核
    sd = os.path.join(OUT, "states")
    if not os.path.isdir(sd): return None
    fs = sorted(f for f in os.listdir(sd) if f.startswith("state_") and f.endswith(".json")); rids = set()
    for f in fs:
        try: rids.add(json.load(open(os.path.join(sd, f), encoding="utf-8")).get("run_id"))
        except Exception: rids.add("unreadable:" + f)
    return dump_atomic({"schema": "states_manifest v1（队237 a·逐态落盘·每态读毕原子更新·出口归档重建）", "run_id": RUN_ID, "dryrun": DRY, "n_states_done": len(fs),
                        "run_ids_in_states": sorted(str(r) for r in rids), "single_run": rids == {RUN_ID},
                        "files": {f: sha_file(os.path.join(sd, f)) for f in fs}, "ts": now()}, "states_MANIFEST.json", "states")'''))
E.append(('''        try: write_projection("exit")
        except Exception as _pe: log("[warn] 规划面件出口落盘异常", type(_pe).__name__)''',
'''        try: write_projection("exit")
        except Exception as _pe: log("[warn] 规划面件出口落盘异常", type(_pe).__name__)
        try: _write_manifest()   # [队237 a·kimi Q1-1 修补] 出口自愈
        except Exception as _me: log("[warn] 逐态 MANIFEST 出口重建异常", type(_me).__name__)'''))
# E17
E.append(('''        est = {"per_state_mean_s": round(mean_s, 1), "n_states_total": len(STATE_ORDER), "n_states_done": len(done),''',
'''        est = {"estimate_kind": "rolling_mean_extrapolation（已读态均值×9·滚动更新·非仅首态）",
               "bound_type": ("lower_bound_read_time_only（仅首态 base＝最短态时成立·读数耗时下界·训练面/初始化另计）" if len(done) == 1 else "unbounded_heuristic_estimate（多态均值·非上界亦非下界·kimi Q4）"),
               "per_state_mean_s": round(mean_s, 1), "n_states_total": len(STATE_ORDER), "n_states_done": len(done),'''))
E.append(('''               "note": "线性外推＝已读态均值×9 态·规划面知情件·0 早停 0 止损〔队237 c 改形〕·base 为最短态→仅首态时外推＝下界·训练面耗时另计（队233 真卡下界见 K1 §一）"}''',
'''               "note": "线性外推＝已读态均值×9 态·除仅首态外不构成上界或下界·不得作为点火、中止、重试、判死或结果有效性依据〔队237 c 改形·kimi Q4〕·训练面耗时另计（队233 真卡下界见 K1 §一）"}'''))
E.append(('''            "overrun": dict(OVERRUN), "mid_run_stop": False, "ts": now()}''',
'''            "overrun": dict(OVERRUN), "mid_run_stop": False, "mid_run_budget_stop": False,   # 预算/帽类 0 中止（disk 写盘保护闸除外·kimi Q3）
            "authoritative_for_admission": False, "authoritative_for_stop": False, "authoritative_for_statistics": False, "ts": now()}'''))
# E18 文案
E.append(('[队237 c 改形] 预算闸＝0 mid-run stop：', '[队237 c 改形] 预算闸＝预算/帽类 0 mid-run stop（disk 写盘保护闸除外）：'))
E.append(('def budget_check(tag):   # [队237 c 改形] 硬帽/wall＝规划面登记（0 mid-run stop）', 'def budget_check(tag):   # [队237 c 改形] 硬帽/wall＝规划面登记（预算/帽类 0 mid-run stop·disk 写盘保护闸除外）'))
E.append(('''      "signal_exit": "SIGINT/SIGTERM 处理器→幂等出口件（队237 b）", "mid_run_budget_stop": False}''',
          '''      "signal_exit": "SIGINT/SIGTERM 处理器→幂等出口件（队237 b）", "mid_run_budget_stop": False, "mid_run_budget_stop_scope": "硬帽/wall_cap/外推件不作运行中止触发；disk>2GB 写盘保护闸仍 fail-loud（kimi Q3 文案限定）"}'''))
E.append(('''[队237 b] SIGINT/SIGTERM 处理器→出口事件：处理器置 abort_reason→独立线程执行幂等出口（t1 守恒核＋budget_log＋run_ledger exit 事件·与 atexit 共用）→os._exit(128+signum)·逐态已读件＝中断保险''',
          '''[队237 b] SIGINT/SIGTERM 处理器→出口事件：处理器置 abort_reason→独立线程执行幂等出口（t1 守恒核＋budget_log＋run_ledger exit 事件·与 atexit 共用）→os._exit(128+signum)·重复信号等待首次归档完成〔kimi Q2-7 修补〕·逐态已读件＝中断保险（粒度＝完整态·态内逐探针进度不保证·SIGKILL/OOM/断电不覆盖）'''))
out = src
for i, (o, n) in enumerate(E, 15):
    c = out.count(o)
    if c != 1: print("[fail-loud] E%d old 串命中 %d" % (i, c)); sys.exit(1)
    out = out.replace(o, n)
open(F, "w", encoding="utf-8").write(out)
print("OK v2 edits=%d lines=%d sha16=%s" % (len(E), out.count("\n"), hashlib.sha256(out.encode("utf-8")).hexdigest()[:16]))
