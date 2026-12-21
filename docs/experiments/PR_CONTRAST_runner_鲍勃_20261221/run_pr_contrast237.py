# -*- coding: utf-8 -*-
"""run_pr_contrast237.py — 队237 PR_CONTRAST 对照系 runner 修订Ⅲ（独立新立·底本＝同包 run_pr_contrast236.py bb0b5d8e7bbaab62·原件 0 触）
鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 320 例·2026-12-21
令源＝主控队233 验收回执 §三.4/§四（逐态落盘＋信号处理器＋预算闸）＋PI 1221 11:51:04 帧「点火后不受硬门约束毕竟已不空转」＋PI 1221 19:33:02 帧「硬帽读法…点火后不计…毕竟已非空转」
＋队237 任务书 [修正·PI 1221 19:33 帧兑付]（主控·Workflow 2·帧存 handover/PI_帧存_20261221_1933_卡链与硬帽点火后不计帧.md）
[队237 a] 逐态落盘：每态读毕即原子写 readings/states/state_<态>.json（tmp＋fsync＋os.replace）＋states_MANIFEST.json（逐件 sha256）·全态毕仍落 contrast_readings.json（承 236·增 states_manifest 引用键）
[队237 b] SIGINT/SIGTERM 处理器→出口事件：处理器置 abort_reason→独立线程执行幂等出口（t1 守恒核＋budget_log＋run_ledger exit 事件·与 atexit 共用）→os._exit(128+signum)·重复信号等待首次归档完成〔kimi Q2-7 修补〕·逐态已读件＝中断保险（粒度＝完整态·态内逐探针进度不保证·SIGKILL/OOM/断电不覆盖）
[队237 c 改形] 预算闸＝预算/帽类 0 mid-run stop（disk 写盘保护闸除外）：硬帽（HARD_DEADLINE）／wall_cap 余量与越界＝规划面登记（首态实测→线性外推全态落 budget_projection.json·越界一次性 log）·0 早停 0 止损；disk 2GB 闸维持 fail-loud（写盘保护·非帽/余量类·0 回退）；点火前余量下限自检改规划面知情（执行书 §六 同步）
[队237 d] R1–R14 封堵保持 0 回退：PURE SECTION／G0／面 A／面 B／必要臂合取／EXIT_FILES 17 项／值面常量＝逐字承 236（diff 台账逐条对表 K1 §三）·τ_num 读入沿 R12 甲
---- 以下＝承 run_pr_contrast236.py 头注（原文承录·[队237] 段为准） ----
run_pr_contrast236.py — 队236 PR_CONTRAST 对照系 runner 修订件（独立新立·底本＝同包 run_pr_contrast208.py 1db530c02a165689·原件 0 触）
鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 317 例·2026-12-21
修订令源＝主控队232 验收回执 §三.2 钉定读法（R1 甲／R2 甲／R3 甲／R4 乙／R5 甲／R6 甲／R7 甲／R9 甲／R10／R11 甲／R12 甲／R13 席侧钉定／R14 形式项·S3 Holm 适用面如实注）
[队236 R1 甲] G0：条件 c 仅 D 量纲指标适用（TAU_APPLICABLE）·a∧b 不达＝「未获支持」·a∧b 达而 c 不可判＝「占位候 τ」单列·必要臂合取只收「可观测」·占位→「未决」（封「占位即通过」旁路）
[队236 R2 甲] I-1 关键标签抽取器 label_v1（首句·去空白·casefold·版本登记）＋地板守卫（CELL 两端逐位全同＝不可判 0 入合取）
[队236 R3 甲] I-2 限调温臂 B-T／B-ALL 入面 A／面 B 合取·B-M／B-C 与 CELL 臂采样仅登记（S1 调温件对 CELL 臂无差分效应如实注）
[队236 R4 乙] 条件 c 对 I-1…I-4 标「不适用」（0 新造门限）＋方向 on＞off 有向差（I-4 另钉＝绝对偏离）
[队236 R5 甲] paired se=0：mean≠0＝「退化」单列·mean=0＝「全零」单列·均 0 入合取
[队236 R6 甲] TOST 等价＝90% CI 在界内·「有分离」＝95% CI 整体在界外·两 CI 并登
[队236 R7 甲] G0 增列 cell_on vs sham 登记位（不入合取）
[队236 R9 甲] seed 面收窄：seed_invariant=False→出口警示 seed_warning（不 fail-loud）
[队236 R10] 面 A 增 A_equiv 判支（|mean Δ|＜界·率类另核 95% CI 上界＜5%）
[队236 R11 甲] BM25 补 idf·删死变量 ids·登记每块注入 token 数与检索分·检索单位＝全文块·超长/零命例入干跑
[队236 R12 甲] τ_num 单一读法：profile tau_num_file＋tau_num_file_sha16→指纹核→读 tau.tau_num·来源件入钉定面（tau_num 直值仅干跑测试值径）
[队236 R13 席侧钉定] I-2 入合取＝主温 T_MAIN=0.7 单指标（候选集中间值·跑前钉定）·S12 乙读 I-1 单判须先过 G0
[队236 R14] 出口件 17 项口径／臂数注／store＝train＋dev 主文／trunc 登记口径对齐（S8）／非干跑 profile 子集支 fail-loud（S7）／data_split.json 命名注（S13）／Holm 未施加如实注（S3）
底本溯源（队208 原注承录）：
底本＝handover/pr_cell181_runner_20261220/run_pr_cell181.py（9ce184aac272c0d8·MANIFEST 30faef4d153a1f72 4/4 OK·在档 0 触）
      逐字节副本保留于本包 base/run_pr_cell181.py（溯源面·启动时核其 sha·缺位/漂移＝fail-loud）
本件＝独立副本：承自 181 的机制段标 [承181 F#/M#]（机制 0 改·仅路径/出口件常量随对照系环调整）·新段标 [队208 C#]。
预注册（先钉后跑·判据先于数据·0 事后改口径）＝修订件 experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_草稿_20261220.md
      （候选态 5434859c161d98ac·主控队198 验收 §三 钉默认读＝A0 基线态／合取判死／合一臂主臂·候选值面 5 处采认束）
      干跑档＝本包 干跑预登记_PRCONTRAST208_干跑_20261221.md（判点＝启动链通＋产物结构·mtime 硬序）。
[队208 C1] 对照系段：臂＝B-ALL 合一臂（主臂）＋B-T／B-M／B-C 三子臂（登记面）·对照端＝base／A0（甲读底座态）／CELL-α（A1 训练态·同进程同代码径复现）／sham（A8·I-3 零分布参照）
[队208 C2] 指标束 I-1 释义改写一致率／I-2 采样输出一致率／I-3 logit_js(on‖base)／I-4 释义子组 ΔNLL 中位数·门限全部承引修订件 §3.2（0 新造）
[队208 C3] 面 A（对照系 vs A0·四条件形制）／面 B（CELL−CONTRAST 配对差·TOST）／G0（CELL 侧可观测性）＝机械登记·定谳归主控验收位〔A.45〕·本件 0 代裁
[队208 C4] 判死线四项〔承修订件 §四〕＝①t0/t1 指纹守恒核（含〔增列〕store 件）②预算闸 90 min／2 GB／开机窗硬帽 2.0 h＋余量自检 ③值面缺位核 ④出口件 17 项齐核〔队236 R14/J3 口径修正：名义 16＝pt 两件合一计·实件 17〕
[队208 C5] D1/D2/D3/D7/D8/在档读数保护〔承修订件 §四末条·181 F3/F6/F8/F2/F9/F14 机制〕·新工作目录 work_contrast198（候选名）
实现注（值面席侧自择·理由如实录〔A.47〕·采认归主控〔A.45〕·追认攒批·PI 一行可翻）：
  I-1 配对规则＝para_{lang}_{i} ↔ cell_pos_{lang}_{i}（同语言同序号）·「关键标签」抽取器＝整段贪心输出逐字相等（占位·候有卡窗双审定钉）
  I-2 一致率＝每探针 N_SAMP 个采样两两一致对数／C(N_SAMP,2)·对探针取均值；B-T／B-ALL 按 T∈候选温度集逐温登记·非调温臂（A0／CELL）同温采样＝面 B 对照登记
  I-3 对照系态＝注入上下文后探针末位 logits 与 base（同探针·无注入·原始行）末位 logits 的 JS（fp64）；B-T 按构造≡A0→不入 I-3/I-4 面
  I-4 ΔNLL＝注入态下探针 token（首 token 不计·无 BOS）teacher-forced NLL − base 同口径 NLL（fp64）·释义子组取中位数
  seed 面＝A0／A1 训练路径 0 随机数消费〔D10 甲读〕→对照系读数对 seed 不变→逐 seed 只登记训练态指纹（A0_Wtop_sha16／A1_Wtop_sha16）·读数取 seed k=0 训练态
  τ_num＝数值噪声界·来源＝正式环 numerics_tau.json（同窗合并时经 profile tau_num 读入）·未在档＝None→相关条件标「占位」（0 擅填）
  I-3 等价界＝sham（A8）逐探针 JS 的 95% 分位（本件形制·与正式环 CELL-NULL 逐 seed 形制不同＝候选·候采认）
"""
import os, sys, json, math, time, copy, hashlib, atexit, threading, _thread, shutil, re, signal   # [队237 b] signal
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
from datetime import datetime
import torch, torch.nn.functional as F
import numpy as np
try:   # [承181 F2·D8]
    import scipy; from scipy import stats as sps
except Exception as _e:
    raise RuntimeError("[fail-loud] scipy 缺位（%s: %s）·按 requirements 装齐后重跑·0 无 scipy 续跑" % (type(_e).__name__, _e))

T_START = time.time()
HERE = "/root/autodl-tmp/work_contrast198"                       # [队208 C5] 全新空目录（修订件 §四〔增列〕·候选名）
PREREG_DIR = "/root/autodl-tmp/work_cell181/prereg"             # 预置件在机位（r2 读数域同名件·有卡窗编排时核）
BASE_DIR = "/root/autodl-tmp/work_cell150/base_qwen3_06b"       # [承181]
PRESTRC = "/root/autodl-tmp/work_cell150/prestrc150"; M152_DIR = "/root/autodl-tmp/work_cell152"
OUT = os.path.join(HERE, "readings"); A55 = os.path.join(HERE, "a55")
SEEDS = [20261219 + k * 1009 for k in range(20)]; S, LR, TRUNC = 30, 1e-5, 64
WALL_CAP, DISK_CAP = 90 * 60, 2 * 1024 ** 3
OPEN_WINDOW_CAP_S, MIN_REMAIN_S = 7200, 600
# ---- 对照系值面（修订件 §2.2／§3.2·候选值面 5 处＝主控队198 验收 §三.3 采认束·0 新造门限） ----
TEMPS = [0.3, 0.7, 1.0]; TOP_P = 0.95; N_SAMP = 4; TOP_K = 4; CHUNK_TOK = 128
EQUIV_RATE, EQUIV_NAT, D_MIN, ALPHA = 0.05, 0.01, 0.8, 0.05
BM25_K1, BM25_B = 1.5, 0.75            # [队208] 检索器参数（BM25 通行值·席侧自择）
TAU_APPLICABLE = set()                   # [队236 R4 乙] 条件 (c)＝CI 下界＞τ_num 适用域＝D 量纲指标·对照系指标束 I-1…I-4 均非 D 量纲→空集（0 新造门限·如需另钉＝预注册修订位）
T_MAIN = 0.7                             # [队236 R13·席侧钉定] I-2 入必要臂合取的主温＝候选温度集 {0.3,0.7,1.0} 中间值·跑前钉定·非按数据择（干跑 profile 可 t_main 覆写）
I1_EXTRACTOR = "label_v1＝贪心输出→首个句末标点（.!?。！？）或换行前首句→去全部空白→casefold（队236 R2 甲·可复算·版本登记）"
MAX_NEW = 32                            # 基座件 §2.4 贪心 max_new_tokens=32
BASE_RUNNER_SHA16 = "9ce184aac272c0d8"  # 底本副本钉定值〔实算·队208 窗始〕
BASE_RUNNER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "base", "run_pr_cell181.py")

# [承181 F0] 干跑 profile：PRCONTRAST_PROFILE 空＝生产路径（上列常量即生产值）；非空＝降规模 CPU 干跑（0 GPU·冒烟登记态·非读数）
_PROFILE_PATH = os.environ.get("PRCONTRAST_PROFILE", "")
PROFILE = json.load(open(_PROFILE_PATH, encoding="utf-8")) if _PROFILE_PATH else {}
DRY = bool(PROFILE.get("dryrun"))
if _PROFILE_PATH:
    HERE, PREREG_DIR = PROFILE["here"], PROFILE["prereg_dir"]
    OUT = os.path.join(HERE, "readings"); A55 = os.path.join(HERE, "a55")
    BASE_DIR, PRESTRC, M152_DIR = PROFILE["base_dir"], PROFILE["prestrc"], PROFILE["m152_dir"]
    SEEDS = SEEDS[:PROFILE["n_seeds"]]; S = PROFILE["S"]
    WALL_CAP = PROFILE.get("wall_cap_s", WALL_CAP)
    TEMPS = PROFILE.get("temps", TEMPS); N_SAMP = PROFILE.get("n_samp", N_SAMP); TOP_K = PROFILE.get("top_k", TOP_K)
    CHUNK_TOK = PROFILE.get("chunk_tok", CHUNK_TOK); MAX_NEW = PROFILE.get("max_new_tokens", MAX_NEW)
    T_MAIN = PROFILE.get("t_main", T_MAIN)
DEV_DEVICE = PROFILE.get("device", "cuda")
EXPECTED_PINS = {"prereg_md": "ef1fff149024c959", "model.safetensors": "f47f71177f32bcd1"}   # 生产钉定值（预注册定稿件〔队236·ef1fff149024c959〕／底座〔队162〕）
EXPECTED_PINS.update(PROFILE.get("expected_pins", {}))
# [承181 F14] 预注册件名与钉定指纹显式覆写径（定稿版采用时须同时给出·半覆写＝fail-loud）
_PREREG_NAME = PROFILE.get("prereg_md_name") or os.environ.get("PRCONTRAST_PREREG_NAME") or "预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md"
if os.environ.get("PRCONTRAST_PREREG_SHA16") and not os.environ.get("PRCONTRAST_PREREG_NAME"):
    raise RuntimeError("[fail-loud] PRCONTRAST_PREREG_SHA16 须与 PRCONTRAST_PREREG_NAME 同时给出（预注册件钉定面不得半覆写）")
if os.environ.get("PRCONTRAST_PREREG_SHA16"): EXPECTED_PINS["prereg_md"] = os.environ["PRCONTRAST_PREREG_SHA16"]
TAU_NUM = PROFILE.get("tau_num")          # [队208 承录·队236 R12 甲改单一读法] τ_num 径见下方 R12 块（profile tau_num_file＋sha16 指纹核读入·tau_num 直值仅干跑测试值径）；未在档＝None→D 量纲指标条件 (c) 占位（对照系指标束 0 适用）
if T_MAIN not in TEMPS: raise RuntimeError("[fail-loud] R13：I-2 主温 T_MAIN=%g 不在候选温度集 %s（预注册 §3.2 主温须在集内·0 自换温）" % (T_MAIN, TEMPS))
_HARD_RAW = os.environ.get("HARD_DEADLINE", "0")

def _pid1_start_epoch():   # [承181 F6·D7]
    with open("/proc/1/stat") as f: parts = f.read().rsplit(") ", 1)[1].split()
    with open("/proc/uptime") as f: up = float(f.read().split()[0])
    return time.time() - up + int(parts[19]) / os.sysconf("SC_CLK_TCK")
if DRY:
    HARD_DEADLINE = T_START + float(PROFILE["hard_deadline_s"]); HD_SRC = "干跑 profile hard_deadline_s"
elif float(_HARD_RAW) > 0:
    HARD_DEADLINE = float(_HARD_RAW); HD_SRC = "env HARD_DEADLINE"
else:
    try: HARD_DEADLINE = _pid1_start_epoch() + OPEN_WINDOW_CAP_S; HD_SRC = "容器 PID1 启动＋2.0h（自动推导）"
    except Exception as e: HARD_DEADLINE = None; HD_SRC = "不可推导（%s）·规划面如实列〔队237 c 改形〕" % (e,)   # [队237 c 改形] 原＝fail-loud 0 点火→改规划面登记（0 准入闸）
WHITELIST = ["habit_cell_carrier_1", "habit_cell_step_1", "habit_cell_carrier_2", "habit_cell_step_2", "habit_cell_carrier_3",
             "habit_cell_carrier_6", "habit_cell_step_6", "habit_cell_carrier_7", "habit_cell_step_7"]
ARMS = ["B_ALL", "B_T", "B_M", "B_C"]                     # [队208 C1] 对照系臂（合一主臂＋三子臂）·对照端 base/A0/cell_off/cell_on/sham 另列
CONTRAST_ARMS = ["B_ALL", "B_M", "B_C", "B_T"]

def now(): return datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()
def fail(m): raise RuntimeError("[fail-loud] " + m)
def dump(o, n):
    p = os.path.join(OUT, n); os.makedirs(OUT, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: json.dump(o, f, ensure_ascii=False, indent=1, default=float)
    return p
def log(*a):
    s = "[%s] %s" % (now(), " ".join(str(x) for x in a)); print(s, flush=True)
    with open(os.path.join(OUT, "run_log.txt"), "a", encoding="utf-8") as f: f.write(s + "\n")
def wall(): return time.time() - T_START
def disk_now():
    d = 0
    for r, _, fs in os.walk(HERE):
        for fn in fs:
            try: d += os.path.getsize(os.path.join(r, fn))
            except OSError: pass
    return d
STATE_ORDER = ["base", "A0", "cell_off", "cell_on", "sham", "B_M", "B_C", "B_T", "B_ALL"]   # [队237 a/c] 对照系态读数序（承 236 read_state 调用序·0 变）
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
        est = {"estimate_kind": "rolling_mean_extrapolation（已读态均值×9·滚动更新·非仅首态）",
               "bound_type": ("lower_bound_read_time_only（仅首态 base＝最短态时成立·读数耗时下界·训练面/初始化另计）" if len(done) == 1 else "unbounded_heuristic_estimate（多态均值·非上界亦非下界·kimi Q4）"),
               "per_state_mean_s": round(mean_s, 1), "n_states_total": len(STATE_ORDER), "n_states_done": len(done),
               "extrapolated_total_read_s": round(mean_s * len(STATE_ORDER), 1), "extrapolated_remaining_s": round(rem_s, 1), "elapsed_s": round(wall(), 1),
               "projected_end_past_wall_cap": bool(wall() + rem_s > WALL_CAP),
               "note": "线性外推＝已读态均值×9 态·除仅首态外不构成上界或下界·不得作为点火、中止、重试、判死或结果有效性依据〔队237 c 改形·kimi Q4〕·训练面耗时另计（队233 真卡下界见 K1 §一）"}
        if HARD_DEADLINE:
            est["hard_deadline_ts"] = datetime.fromtimestamp(HARD_DEADLINE).strftime("%Y-%m-%dT%H:%M:%S"); est["remain_at_projection_s"] = round(HARD_DEADLINE - time.time())
            est["projected_end_past_hard_deadline"] = bool(time.time() + rem_s > HARD_DEADLINE)
    return {"schema": "budget_projection v1（队237·规划面知情件·非判据）", "run_id": RUN_ID, "dryrun": DRY, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC,
            "wall_cap_s": WALL_CAP, "open_window_cap_s": OPEN_WINDOW_CAP_S, "state_order": STATE_ORDER, "state_times_s": per, "extrapolation": est,
            "overrun": dict(OVERRUN), "mid_run_stop": False, "mid_run_budget_stop": False,   # 预算/帽类 0 中止（disk 写盘保护闸除外·kimi Q3）
            "authoritative_for_admission": False, "authoritative_for_stop": False, "authoritative_for_statistics": False, "ts": now()}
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
                        "files": {f: sha_file(os.path.join(sd, f)) for f in fs}, "ts": now()}, "states_MANIFEST.json", "states")
def budget_check(tag):   # [队237 c 改形] 硬帽/wall＝规划面登记（预算/帽类 0 mid-run stop·disk 写盘保护闸除外）·disk 2GB 维持 fail-loud（写盘保护·0 回退）
    _budget_note(tag)
    d = disk_now()
    if d > DISK_CAP: fail("预算闸 disk>2GB@%s" % tag)
    return d

# ==================== [队236] PURE SECTION（纯函数段·统计/检索/上下文·单元测试＝exec 本文件至 END PURE 截断点·0 触模型） ====================
def paired(x):
    """配对差统计〔队236 R5 甲〕se=0 退化例单列：degenerate＝'zero'（mean=0 全零）／'nonzero'（差值全同非零·方向确定·p 不可算）／None；退化时 CI＝[mean,mean]·d/p＝NaN"""
    x = np.array(x, dtype=float); n = len(x); m = float(x.mean()) if n else float("nan")
    sd = float(x.std(ddof=1)) if n > 1 else float("nan"); se = sd / math.sqrt(n) if n > 1 else float("nan")
    degenerate = None
    if n > 1 and se == 0: degenerate = "zero" if m == 0 else "nonzero"
    if n < 2: t = p = float("nan"); ci95 = ci90 = [float("nan"), float("nan")]
    elif degenerate: t = p = float("nan"); ci95 = ci90 = [m, m]
    else:
        t = m / se; p = float(2 * sps.t.sf(abs(t), n - 1)); tc = float(sps.t.ppf(0.975, n - 1)); t9 = float(sps.t.ppf(0.95, n - 1))
        ci95 = [float(m - tc * se), float(m + tc * se)]; ci90 = [float(m - t9 * se), float(m + t9 * se)]
    return {"n": int(n), "mean": m, "sd": sd, "se": se, "d_paired": float(t), "p_two_sided": p, "ci95": ci95, "ci90": ci90, "degenerate": degenerate}
def agree(samples):
    pairs = [(a, b) for a in range(len(samples)) for b in range(a + 1, len(samples))]
    return sum(samples[a] == samples[b] for a, b in pairs) / float(len(pairs)) if pairs else float("nan")
def direction_ok(k, on, off):
    """〔队236 R4〕方向 (d)＝条文 on＞off（有向差·≠「不相等」）·I-4 另钉＝|mean(on)|＞|mean(off)|（ΔNLL 带符号·绝对偏离读·承 208 G0 既有读法）"""
    return bool(abs(np.mean(on)) > abs(np.mean(off))) if k.startswith("I-4") else bool(np.mean(on) > np.mean(off))
def four_cond(diff, dir_ok, tau_num=None, tau_applicable=False):
    """〔队236 R1 甲／R4 乙／R5 甲〕四条件：a d≥D_MIN·b p<ALPHA·c CI95 下界＞τ（仅 tau_applicable 指标·否则「不适用」）·d 方向；占位候 τ＝a∧b 达而 c 不可判"""
    st = paired(diff); base = dict(st, tau_applicable=tau_applicable)
    if st["n"] < 2: return dict(base, cond={"a": None, "b": None, "c": None, "d": None}, verdict="占位（n<2）")
    if st["degenerate"] == "nonzero": return dict(base, cond={"a": None, "b": None, "c": None, "d": None}, verdict="退化（se=0·差值全同非零·方向确定·p 不可算·单列·R5 甲）")
    if st["degenerate"] == "zero": return dict(base, cond={"a": None, "b": None, "c": None, "d": None}, verdict="全零（配对差全零·地板·单列·R5 甲）")
    a = bool(st["d_paired"] >= D_MIN); b = bool(st["p_two_sided"] < ALPHA)
    c = (None if tau_num is None else bool(st["ci95"][0] > tau_num)) if tau_applicable else "不适用（D 量纲 τ 对本指标不适用·R4 乙）"
    if not (a and b): v = "未获支持"
    elif c is None: v = "占位候 τ（a∧b 达·条件 c 不可判）"
    else: v = "可观测／支持（四条件全达）" if (c and dir_ok) else "未获支持"
    return dict(base, cond={"a_d_ge_0.8": a, "b_p_lt_0.05": b, "c_ci_lower_gt_tau": c, "d_direction": bool(dir_ok)}, verdict=v)
def tost(diff, bound):
    """〔队236 R6 甲〕等价＝90% CI 整体在界内（TOST）·有分离＝95% CI 整体在界外·其余未决·两 CI 并登；退化/全零加注〔R5〕"""
    st = paired(diff); lo90, hi90 = st["ci90"]; lo95, hi95 = st["ci95"]
    if st["n"] < 2: return dict(st, bound=bound, verdict="占位（n<2）")
    if -bound < lo90 and hi90 < bound: v = "无显著分离（TOST 等价成立·90% CI 在界内·R6 甲）"
    elif lo95 >= bound or hi95 <= -bound: v = "有分离（95% CI 整体落在等价界外·R6 甲）"
    else: v = "未决（不等价但 95% CI 跨界·R6 甲）"
    if st["degenerate"] == "nonzero": v += "·退化注（se=0·差值全同非零·R5）"
    if st["degenerate"] == "zero": v += "·全零注（配对差全零·R5）"
    return dict(st, bound=bound, verdict=v)
def a_equiv(diff, bound, rate_type):
    """〔队236 R10〕A-等价判支：|mean Δ|＜等价界·率类（I-1/I-2）另核 95% CI 上界＜5%（EQUIV_RATE）·非率类仅 |mean Δ|＜界（条文 §5.2 字面）"""
    st = paired(diff)
    if st["n"] < 2: return {"A_equiv": None, "verdict": "占位（n<2）"}
    ok = bool(abs(st["mean"]) < bound and (st["ci95"][1] < EQUIV_RATE if rate_type else True))
    return {"A_equiv": ok, "mean": st["mean"], "ci95": st["ci95"], "bound": bound, "verdict": "对照系在本规模下该指标无足迹（A-等价）" if ok else "A-等价不成立"}
def label_of(s):
    """〔队236 R2 甲〕I-1 关键标签抽取器 label_v1（规则见 I1_EXTRACTOR）"""
    first = re.split(r"(?<=[.!?\u3002\uff01\uff1f])|\n", str(s).strip(), maxsplit=1)[0]
    return re.sub(r"\s+", "", first).casefold()
def bm25_scores(q, chunk_words, k1, b):
    """〔队236 R11 甲〕BM25 含 idf（idf=ln(1+(N-df+0.5)/(df+0.5))）·检索单位＝store 全文块·输入＝查询词列表＋各块词列表·零命＝全 0"""
    N = len(chunk_words); avgdl = (sum(len(w) for w in chunk_words) / N) if N else 0.0
    df = {w: sum(1 for cw in chunk_words if w in cw) for w in set(q)}
    sc = []
    for cw in chunk_words:
        s_ = 0.0
        for w in set(q):
            f = cw.count(w)
            if f: s_ += math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5)) * f * (k1 + 1) / (f + k1 * (1 - b + b * len(cw) / avgdl))
        sc.append(s_)
    return sc
def build_ctx(ids_chunks, pl, chunk_tok, cap_total):
    """上下文 token 拼接（块长≤chunk_tok·超长时自头部截断·返回截断位＝实际截断口径〔队236 S8 对齐〕）"""
    ctx = list(pl); truncated = False
    for ch in ids_chunks: ctx += ch[:chunk_tok]
    if len(ctx) + TRUNC > cap_total:
        cut = len(ctx) + TRUNC - cap_total; ctx = ctx[cut:]; truncated = True
    return ctx, truncated
# ---- END PURE SECTION（队236·单元测试 exec 截断点） ----
# [队236 R12 甲] τ_num 读入径（单一读法·执行书 §一.8／§三 同步）：profile tau_num_file＋tau_num_file_sha16→指纹核→读 tau.tau_num·来源件入钉定面
_TAU_FILE = PROFILE.get("tau_num_file"); _TAU_SRC = PROFILE.get("tau_num_src", "未在档")
if _TAU_FILE:
    _want = str(PROFILE.get("tau_num_file_sha16", ""))
    if len(_want) != 16: fail("R12：tau_num_file 须同时给出 tau_num_file_sha16（16 位）·τ 来源件指纹不得半钉")
    _got = sha_file(_TAU_FILE)[:16]
    if _got != _want: fail("R12：τ 来源件指纹不合（期望 %s·实得 %s·%s）" % (_want, _got, _TAU_FILE))
    TAU_NUM = float(json.load(open(_TAU_FILE, encoding="utf-8"))["tau"]["tau_num"]); _TAU_SRC = "%s（sha16 %s·tau.tau_num）" % (os.path.basename(_TAU_FILE), _got)
elif PROFILE.get("tau_num") is not None and _TAU_SRC == "未在档": _TAU_SRC = "profile 直值（仅干跑测试值径）"
# ---------- ① 跑前指纹守恒核 t0 ＋ ③ 值面缺位核 ----------
os.makedirs(OUT, exist_ok=True)
# [承181 F8·D2] 非零退出即停守卫
LEDGER = os.path.join(HERE, "run_ledger.jsonl")
RESTART_AUTH = os.environ.get("PRCONTRAST_RESTART_AUTH", "")
_ev = [json.loads(l) for l in open(LEDGER, encoding="utf-8") if l.strip()] if os.path.exists(LEDGER) else []
_starts = [e for e in _ev if e["event"] == "start"]; _exits = [e for e in _ev if e["event"] == "exit"]
if len(_starts) > len(_exits) or (_exits and _exits[-1]["status"] != "done"):
    if not RESTART_AUTH:
        with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "blocked", "ts": now(), "runner_sha16": sha_file(os.path.abspath(__file__)), "dryrun": DRY}) + "\n")
        fail("D2 守卫：上次运行未完成/非零退出（台账末态=%s）·须主控编排或预注册修订后以 PRCONTRAST_RESTART_AUTH='<理由>' 显式授权重跑" % (_exits[-1]["status"] if _exits else "running"))
RUN_ID = "%s-%d" % (now(), os.getpid())
with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "start", "run_id": RUN_ID, "ts": now(), "runner_sha16": sha_file(os.path.abspath(__file__)), "restart_auth": RESTART_AUTH or None, "dryrun": DRY, "profile": os.path.basename(_PROFILE_PATH) or None}) + "\n")
# [队208 C4·④·队236 R14 口径修正] 出口件 17 项＝修订件 §六（名义 16＝pt 两件合一计·实件 17·1–13 承引＋〔增列〕14–16）
EXIT_FILES = ["run_summary.json", "readings_D.csv", "readings_H.csv", "nl_readings.json", "numerics_tau.json", "determinism_check.json", "pin_conservation_log.json",
              "budget_log.json", "data_split.json", "run_log.txt", "stats.json", "a55/c164_latest_pt.pt", "a55/c164_best_effect_pt.pt", "watchdog_verify_record.json",
              "contrast_readings.json", "contrast_store_sha.txt", "contrast_stats.json"]
def _exit_path(f): return os.path.join(HERE, f) if f.startswith("a55/") else os.path.join(OUT, f)
_pre = [f for f in EXIT_FILES if os.path.exists(_exit_path(f))]
if _pre: fail("出口件 0 覆盖守卫：HERE 已有在档出口件 %s·读数 0 改→换新 HERE（干跑＝新目录）" % _pre)
if os.path.isdir(os.path.join(OUT, "states")) or os.path.exists(os.path.join(OUT, "budget_projection.json")): fail("出口件 0 覆盖守卫：HERE 已有逐态已读件/规划面件〔队237 a/c 增列·同一守卫〕·换新 HERE")
_remain = (HARD_DEADLINE - time.time()) if HARD_DEADLINE else None   # [队237 c 改形] 余量＝规划面如实列·原「未钉定→0 点火」「余量＜600 s→0 点火」两闸改知情 log（点火前规划面＝执行书 §六·点火后跑完该项为止）
if HARD_DEADLINE is None: log("[规划面] 开机窗硬帽不可推导（src=%s）·如实列·0 准入闸〔队237 c 改形〕" % HD_SRC)
elif _remain < MIN_REMAIN_S: log("[规划面] 开机窗硬帽余量 %.0f s＜%d s（src=%s）·规划面知情·0 不点火闸〔队237 c 改形〕" % (_remain, MIN_REMAIN_S, HD_SRC))
ABORT = {"reason": None}
_pceh = sys.excepthook
def _excepthook(t, v, tb):
    ABORT["reason"] = "%s: %s" % (t.__name__, str(v)[:300]); _pceh(t, v, tb)
sys.excepthook = _excepthook
_EXIT_LOCK = threading.Lock(); _EXIT_DONE = [False]; EXIT_REASON = [None]; _EXIT_FINISHED = threading.Event()   # [队237 b] 出口幂等（atexit／信号处理器共用·锁）
def _archive_once(reason):   # [承181 F3·D1·队237 b 改形] 任何出口＝t1 守恒核＋受阻存档＋台账 exit 事件（幂等）
    with _EXIT_LOCK:
        if _EXIT_DONE[0]: _EXIT_FINISHED.wait(180); return   # [队237 b·kimi Q2-7 修补] 重复信号＝等待首次归档完成（首稿见 DONE 即 _exit 会截断在途归档）
        _EXIT_DONE[0] = True; EXIT_REASON[0] = reason
    try: _archive_body(reason)
    finally: _EXIT_FINISHED.set()
def _archive_body(reason):   # [承181 F3·D1·队237 b 改形] 任何出口＝t1 守恒核＋受阻存档＋台账 exit 事件
    status = "done" if os.path.exists(os.path.join(HERE, "DONE")) else "aborted"
    try:
        if status == "aborted" and not ABORT["reason"]: ABORT["reason"] = "未捕获中断（SystemExit/信号·非零退出）"
        pc = pin_t1_check(reason + ":" + status) if "pin_t1_check" in globals() else {"conserved": None}
        try: write_projection("exit")
        except Exception as _pe: log("[warn] 规划面件出口落盘异常", type(_pe).__name__)
        try: _write_manifest()   # [队237 a·kimi Q1-1 修补] 出口自愈
        except Exception as _me: log("[warn] 逐态 MANIFEST 出口重建异常", type(_me).__name__)
        try: _sd = os.path.join(OUT, "states"); _st = sorted(f for f in os.listdir(_sd) if f.startswith("state_") and f.endswith(".json")) if os.path.isdir(_sd) else []
        except OSError: _st = []
        dump({"status": status, "abort_reason": ABORT["reason"], "exit_reason": reason, "wall_s": round(wall(), 1), "wall_cap_s": WALL_CAP, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC,
              "disk_b": disk_now(), "disk_cap_b": DISK_CAP, "pin_t1_conserved": pc["conserved"], "dryrun": DRY,
              "overrun": dict(OVERRUN), "state_times_s": {s: round(v, 1) for s, v in STATE_TIMES.items()}, "states_on_disk": _st,   # [队237 a/b/c] 出口登记
              "ts": now()}, "budget_log.json")
    finally:
        with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "exit", "run_id": RUN_ID, "ts": now(), "status": status, "reason": ABORT["reason"], "exit_reason": reason}) + "\n")
atexit.register(lambda: _archive_once("atexit"))
def _signal_exit(signum, frame):   # [队237 b] SIGINT/SIGTERM 处理器：置 reason→独立线程执行幂等出口→os._exit（主线程即便在生成路径亦由线程落出口件）
    ABORT["reason"] = "信号 %d（SIGINT/SIGTERM·席侧或外部中止·逐态已读件在档＝中断保险·队237 b）" % signum
    try: log("[signal]", ABORT["reason"])
    except Exception: pass
    def _run():   # [队237 b·kimi Q2-2 修补] 归档异常亦必 _exit（不留半死进程）
        try: _archive_once("signal:%d" % signum)
        except Exception as _e:
            try: log("[fail-loud] 信号出口归档异常（逐态已读件不受影响）", type(_e).__name__)
            except Exception: pass
        finally: os._exit(128 + signum)
    threading.Thread(target=_run, daemon=True).start()
signal.signal(signal.SIGTERM, _signal_exit); signal.signal(signal.SIGINT, _signal_exit)
_WD_STOP = threading.Event()
def _deadline_watchdog():   # [承181 F6b·队237 c 改形] 原＝越帽/越 wall→interrupt_main 中止；现＝越界一次性登记＋规划面件刷新·0 中止
    while not _WD_STOP.wait(15):
        _budget_note("watchdog")
        if OVERRUN["hard_deadline"] or OVERRUN["wall_cap"]:
            try: write_projection("watchdog")
            except Exception: pass
threading.Thread(target=_deadline_watchdog, daemon=True).start()
log("规划面自检", "HARD_DEADLINE=%s src=%s remain=%s wall_cap=%ss disk_b=%d%s" % (HARD_DEADLINE, HD_SRC, ("%.0fs" % _remain) if _remain is not None else "n/a", WALL_CAP, disk_now(), ("｜干跑档·冒烟登记态·非读数") if DRY else ""))

# [队208 C4·①] 钉定面（修订件 §四①）：runner／底本副本／预注册件／cell_alpha／es_cell／底座／划分件／探针集／提示行件／〔增列〕store 件（下方建 store 后补入）
STORE_PATH = os.path.join(HERE, "contrast_store.json")   # 〔增列〕B-M store 件（跑前由 train＋dev 文本构建·final-test 0 入）
PIN_FILES = {"runner": os.path.abspath(__file__), "base_runner_181": BASE_RUNNER, "prereg_md": os.path.join(PREREG_DIR, _PREREG_NAME),
             "cell_alpha.py": PRESTRC + "/cell_alpha.py", "es_cell.py": PRESTRC + "/es_cell.py",
             "model.safetensors": BASE_DIR + "/model.safetensors", "data_split.json": PREREG_DIR + "/data_split.json",
             "nl_probes.json": PREREG_DIR + "/nl_probes.json", "prompt_lines.json": PREREG_DIR + "/prompt_lines.json", "contrast_store.json": STORE_PATH}
if _TAU_FILE: PIN_FILES["tau_src_file"] = _TAU_FILE   # [队236 R12 甲] τ 来源件入钉定面 t0/t1 守恒核
pin_t0 = {}
def _pin_all():
    global pin_t0
    pin_t0 = {k: sha_file(v) for k, v in PIN_FILES.items() if os.path.exists(v)}
    return pin_t0
if not os.path.exists(BASE_RUNNER): fail("底本副本缺位 %s（溯源面·0 补造）" % BASE_RUNNER)
if sha_file(BASE_RUNNER)[:16] != BASE_RUNNER_SHA16: fail("底本副本指纹漂移（期望 %s）" % BASE_RUNNER_SHA16)
split = json.load(open(PREREG_DIR + "/data_split.json", encoding="utf-8"))
probes_all = json.load(open(PREREG_DIR + "/nl_probes.json", encoding="utf-8"))["probes"]
PL = json.load(open(PREREG_DIR + "/prompt_lines.json", encoding="utf-8"))
if hashlib.sha256("\n".join(split["train_text"]).encode()).hexdigest() != split["train_text_sha256"]: fail("训练文本集 sha 不合")

# ---------- [队208 C6] B-M store 构建（train＋dev 文本·final-test 0 入 store）＋检索器 ----------
def words(s): return [w for w in "".join(c if c.isalnum() else " " for c in s.lower()).split()]
store_texts = list(split["train_text"]) + list(split["split"]["dev"]["texts"])
chunks = []
for t in store_texts:
    chunks.append({"text": t, "src": "train" if t in split["train_text"] else "dev", "words": words(t)})
json.dump({"rule": "store＝train＋dev 划分文本（队236 定稿·S11 同步）·final-test 0 入 store·检索＝BM25 含 idf（R11 甲·k1=%.2f b=%.2f·top-k=%d·块长≤%d token 仅作用于编码注入·检索单位＝store 全文块）" % (BM25_K1, BM25_B, TOP_K, CHUNK_TOK),
           "store_texts_sha16": hashlib.sha256("\n".join(store_texts).encode()).hexdigest()[:16], "n_chunks": len(chunks), "final_test_included": False,
           "chunks": chunks}, open(STORE_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if PROFILE.get("dryrun_prereg"):   # [队208·干跑档] 干跑预登记件入钉定面（先钉后跑·mtime 硬序）
    PIN_FILES["dryrun_prereg"] = PROFILE["dryrun_prereg"]
_pin_all()
def _bm25(q):   # [队236 R11 甲] BM25 含 idf（bm25_scores 纯函数·可单元复算）·零命＝空命中如实返回
    sc = bm25_scores(q, [c["words"] for c in chunks], BM25_K1, BM25_B)
    order = sorted(range(len(sc)), key=lambda i: (-sc[i], i))
    return [i for i in order if sc[i] > 0][:TOP_K], [float(sc[i]) for i in order[:TOP_K]]

pin_t0 = {k: sha_file(v) for k, v in PIN_FILES.items()}
if pin_t0["prereg_md"][:16] != EXPECTED_PINS["prereg_md"]: fail("预注册件指纹漂移")
if pin_t0["model.safetensors"][:16] != EXPECTED_PINS["model.safetensors"]: fail("底座指纹漂移")
if pin_t0["cell_alpha.py"][:16] != "a567c77d8eea50ec" or pin_t0["es_cell.py"][:16] != "82f4fa78ea567fea": fail("预置件指纹漂移")
if os.path.getmtime(PIN_FILES["prereg_md"]) >= T_START: fail("预注册件 mtime 硬序")
if "dryrun_prereg" in PIN_FILES and os.path.getmtime(PIN_FILES["dryrun_prereg"]) >= T_START: fail("干跑预登记件 mtime 硬序（先钉后跑〔C.10〕）")
N_PROBES_ALL = len(probes_all)
N_PROBES = PROFILE.get("n_probes", N_PROBES_ALL)
if N_PROBES < N_PROBES_ALL and not DRY: fail("S7〔队236 R14〕：非干跑 profile 走探针子集支＝生产读数不得走子集·0 续跑")
def _pairs_of(pl):
    ix = {p["id"]: i for i, p in enumerate(pl)}; out = []
    for p in pl:
        if p["group"] == "para":
            m = re.match(r"(en|zh)_para_(\d+)$", p["id"])
            if m and ("%s_cell_pos_%s" % (m.group(1), m.group(2))) in ix: out.append((ix["%s_cell_pos_%s" % (m.group(1), m.group(2))], ix[p["id"]]))
    return out
if N_PROBES >= N_PROBES_ALL:
    probes = list(probes_all)
else:   # [队208·干跑档] 子集＝前 m 个 I-1 配对（原句＋改写各取）＋其余子组补足·非干跑 profile 走此支＝上方 fail-loud（队236 S7）
    PA = _pairs_of(probes_all); m = min(len(PA), max(1, N_PROBES // 3))
    keep = sorted(set([a for a, b in PA[:m]] + [b for a, b in PA[:m]] + [i for i, p in enumerate(probes_all) if p["group"] not in ("cell_pos", "para")][:N_PROBES - 2 * m]))
    probes = [probes_all[i] for i in keep]
PAIRS = _pairs_of(probes)   # [队208·I-1] para_{lang}_{i} ↔ cell_pos_{lang}_{i}
if not PAIRS: fail("③值面缺位核：I-1 配对为空")
value_check = {"arms": ARMS, "n_arms": len(ARMS), "comparators": ["base", "A0", "cell_off", "cell_on", "sham"], "seeds": SEEDS, "S": S, "lr": LR,
               "temps": TEMPS, "top_p": TOP_P, "n_samp": N_SAMP, "top_k": TOP_K, "chunk_tok": CHUNK_TOK, "bm25": [BM25_K1, BM25_B], "max_new_tokens": MAX_NEW,
               "equiv_rate": EQUIV_RATE, "equiv_nat": EQUIV_NAT, "d_min": D_MIN, "alpha": ALPHA, "tau_num": TAU_NUM, "tau_num_src": _TAU_SRC,
               "tau_applies_to": sorted(TAU_APPLICABLE), "i1_extractor": I1_EXTRACTOR, "i2_main_temp": "I-2@T=%g" % T_MAIN,
               "holm": "未施加（条文 §5.1–5.3 未列 Holm·逐指标 α=%.2f·队236 R14/S3 如实注·如需施加＝预注册修订位）" % ALPHA,
               "arms_note": "条文 §四③ 臂数 5＝4 对照臂（B_ALL/B_T/B_M/B_C）＋对照基线端 A0 态·comparators 另列（S10 形式差如实注）",
               "store_texts_sha16": hashlib.sha256("\n".join(store_texts).encode()).hexdigest()[:16], "train_text_sha256": split["train_text_sha256"],
               "optimizer_state_rule": split["optimizer_state_rule"], "n_probes": len(probes), "n_pairs_I1": len(PAIRS),
               "criterion_source": "修订件 §3.2／§五（%s·%s）" % (_PREREG_NAME, EXPECTED_PINS["prereg_md"]), "outputs": EXIT_FILES}
if value_check["n_arms"] != 4 or len(SEEDS) < 1 or not PAIRS: fail("③值面缺位核：臂/seed/配对")
# [承181 F3·D1] pin 日志 append-only
PCL_PATH = os.path.join(OUT, "pin_conservation_log.json")
_old = json.load(open(PCL_PATH, encoding="utf-8")) if os.path.exists(PCL_PATH) else {}
pcl = {"schema": "v2-append-only(承181 F3)", "attempts": _old.get("attempts", [])}
ATTEMPT_NO = len(pcl["attempts"]) + 1
pcl["attempts"].append({"attempt_no": ATTEMPT_NO, "run_id": RUN_ID, "t0": pin_t0, "t0_ts": now(), "value_check": value_check, "restart_auth": RESTART_AUTH or None, "dryrun": DRY})
json.dump(pcl, open(PCL_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
dump(dict(value_check, _naming_note="本出口件实为 value_check 落盘（承 181 命名·队236 S13 命名注）·与钉定面 prereg/data_split.json 同名异件"), "data_split.json")
_PIN_T1_DONE = [False]
def pin_t1_check(reason):
    pin_t1 = {k: sha_file(v) for k, v in PIN_FILES.items()}
    conserved = (pin_t1 == pin_t0); base_ok = (pin_t1["model.safetensors"] == pin_t0["model.safetensors"])
    if not _PIN_T1_DONE[0]:
        _PIN_T1_DONE[0] = True
        pcl["attempts"][-1].update({"t1": pin_t1, "t1_ts": now(), "conserved": conserved, "base_drift_identical": base_ok, "t1_reason": reason})
        json.dump(pcl, open(PCL_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
        log("pin t1 守恒核", "conserved=%s base_drift_identical=%s reason=%s" % (conserved, base_ok, reason))
    return {"t1": pin_t1, "conserved": conserved, "base_drift_identical": base_ok}
if DRY and os.environ.get("PRCONTRAST_TEST_MUTATE_PIN"):   # 仅干跑验证「任一漂移即停」·生产不可达
    def _mutate():
        time.sleep(float(os.environ.get("PRCONTRAST_TEST_MUTATE_AT", "10"))); _p = PIN_FILES[os.environ["PRCONTRAST_TEST_MUTATE_PIN"]]
        open(_p, "ab").write(b"\n# dryrun-drift-test\n"); log("DRY-TEST 钉定件人为漂移", _p)
    threading.Thread(target=_mutate, daemon=True).start()
if DRY and os.environ.get("PRCONTRAST_TEST_INTERRUPT_AT"):   # 仅干跑验证「interrupt_main→非零退出→受阻存档→D2 守卫」通路·生产不可达
    def _intr():
        time.sleep(float(os.environ["PRCONTRAST_TEST_INTERRUPT_AT"])); log("DRY-TEST interrupt_main 注入"); _thread.interrupt_main()
    threading.Thread(target=_intr, daemon=True).start()
# [承181 F9] watchdog 挂装核验记录硬门；干跑档＝占位件
_wdp = os.path.join(HERE, "watchdog_verify.json")
if PROFILE.get("require_watchdog_verify", True):
    if not (os.path.exists(_wdp) and json.load(open(_wdp, encoding="utf-8")).get("ok") is True): fail("watchdog 挂装核验记录缺位/未达（%s）·0 点火" % _wdp)
    shutil.copyfile(_wdp, os.path.join(OUT, "watchdog_verify_record.json"))
else:
    dump({"applicable": False, "ok": None, "reason": "干跑档·CPU 域 0 机面 0 watchdog 挂装·出口件的干跑占位（非核验记录·不作挂装证据）"}, "watchdog_verify_record.json")

# ---------- 精度/确定性口径 [承181] ----------
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False; torch.backends.cudnn.benchmark = False
if DEV_DEVICE == "cuda" and not torch.cuda.is_available(): fail("cuda unavailable")
dev = DEV_DEVICE
sys.path.insert(0, PRESTRC); sys.path.insert(0, M152_DIR)
import cell_alpha as ca
import run_mvp152 as m152
from transformers import AutoTokenizer, AutoModelForCausalLM
if PROFILE.get("tokenizer_stub"):   # [承181 F0] 仅干跑 profile·桩分词器
    import importlib.util as _ilu; _sp = _ilu.spec_from_file_location("dryrun_tok_stub", PROFILE["tokenizer_stub"]); _sm = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_sm); tok = _sm.StubTokenizer()
else:
    tok = AutoTokenizer.from_pretrained(BASE_DIR, local_files_only=True)
    tok.pad_token = tok.eos_token if tok.pad_token is None else tok.pad_token
def load_model():
    torch.manual_seed(0)
    return AutoModelForCausalLM.from_pretrained(BASE_DIR, torch_dtype=torch.float32, local_files_only=True).to(dev).eval()
model = load_model()
NL = model.config.num_hidden_layers
LNAME = "model.layers.%d.mlp.down_proj" % (NL - 1)
LIN = dict(model.named_modules())[LNAME]
_LS = tuple(PROFILE.get("lin_shape", (1024, 3072)))
assert tuple(LIN.weight.shape) == _LS, "挂载位 shape 非 %s" % (_LS,)
MAX_POS = int(getattr(model.config, "max_position_embeddings", 40960))
BASE_KEYS = sorted(dict(model.named_buffers()).keys())
det_mode = "strict"
try:
    torch.use_deterministic_algorithms(True)
    LIN.weight.requires_grad_(True)
    with torch.no_grad(): pass
    ids_t = tok("probe", return_tensors="pt").input_ids.to(dev)
    out = model(input_ids=ids_t).logits; out.sum().backward(); LIN.weight.grad = None; LIN.weight.requires_grad_(False)
except Exception as e:
    torch.use_deterministic_algorithms(True, warn_only=True); det_mode = "warn_only(" + type(e).__name__ + ")"
log("det_mode", det_mode)
model64 = copy.deepcopy(model).double()   # [承181 M1] fp64 副本（读数径）
for p in model64.parameters(): p.requires_grad_(False)
lin64 = dict(model64.named_modules())[LNAME]
W_BASE = lin64.weight.detach()[0:8].clone()   # 原始行（base 态）
def dist(p): return F.softmax(p.double(), dim=-1)
def js64(p, q):
    p = p.clamp_min(1e-300); q = q.clamp_min(1e-300); m = 0.5 * (p + q)
    kl = lambda a, b: (a * (a / b).log()).sum(-1)
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)
def enc(s, maxlen=TRUNC): return tok(s, truncation=True, max_length=maxlen, return_tensors="pt").input_ids[0].tolist()
def set_rows(W):   # [队208] 挂载位 8 行写入 fp32 模型与 fp64 副本（A0 态／原始行切换）
    with torch.no_grad():
        LIN.weight[0:8].copy_(W.float().to(dev)); lin64.weight[0:8].copy_(W.to(lin64.weight.device))

# ---------- 训练面 [承181·fp32·FoldedHolder] ----------
PCTX = {"cell_structure": {"membrane_keys_whitelist": WHITELIST}}
SEEN_ADDED = set()
class ShamHolder(m152.FoldedHolder):   # [承181] A8 假挂载
    def _fold_forward(self, x):
        W = self.lin.weight
        if self.folded:
            rows = [(self.cells[c]["step"] * self.pulse_gain).unsqueeze(1) * self.cells[c]["carrier"].unsqueeze(0) for c in (6, 7)]
            with torch.no_grad(): Weff = W.detach().clone()
            return F.linear(x, torch.cat([W.detach()[0:8] + torch.cat(rows, 0), W.detach()[8:]], 0), self.lin.bias)
        return F.linear(x, W, self.lin.bias)
def fresh_state():
    for p in model.parameters(): p.requires_grad_(False)
    LIN._forward_hooks.clear(); LIN._backward_hooks.clear(); LIN._forward_pre_hooks.clear()
    for n in list(dict(model.named_buffers()).keys()):
        if n.startswith("habit_cell_"): SEEN_ADDED.add(n); del model._buffers[n]
    LIN.forward = torch.nn.Linear.forward.__get__(LIN)
def train_arm(kind, seed, steps):
    fresh_state(); torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
    h = ShamHolder(model, PCTX, None, {}) if kind == "A8" else m152.FoldedHolder(model, PCTX, None, {})
    h.pristine_backup_rows()
    if kind == "A0":
        LIN.weight.requires_grad_(True); params = [LIN.weight]
    else:
        cids = (6, 7) if kind == "A8" else (1, 2)
        h.register_cell(cids[0], 0, 3); h.register_cell(cids[1], 4, 7); h.fold(); params = h.trainable()
    opt = torch.optim.SGD(params, lr=LR); losses, gns = [], []
    for st in range(1, steps + 1):
        out, loss = m152.forward_loss(model, train_ids); opt.zero_grad(set_to_none=True); loss.backward()
        with torch.no_grad():
            if kind == "A0":
                LIN.weight.grad[8:, :] = 0.0; g = float(LIN.weight.grad[0:8].norm())
            else:
                g = m152.total_grad_norm([b.grad for b in params if b.grad is not None])
            if not (math.isfinite(float(loss)) and math.isfinite(g)): fail("%s 非有限 seed=%d step=%d" % (kind, seed, st))
            opt.step()
        losses.append(float(loss)); gns.append(g)
        if st % 10 == 0: budget_check("train"); log("train", kind, seed, st, "loss=%.6f" % losses[-1])
    state = None
    if kind != "A0":
        state = ({str(k): h.cells[k]["step"].detach().double().clone() for k in h.cells if not h.cells[k]["empty"]},
                 {str(k): h.cells[k]["carrier"].detach().double().clone() for k in h.cells if not h.cells[k]["empty"]})
    return h, state, losses, gns
train_ids = torch.cat([torch.tensor([enc(t)], device=dev) for t in split["train_text"]], dim=1)
log("train_len", int(train_ids.shape[1]))
def Wtop_of(S_, C_): return torch.stack([S_["1"][j] * C_["1"] for j in range(4)] + [S_["2"][j] * C_["2"] for j in range(4)])
# ---------- 主循环：逐 seed 训练 A0／A1／A8 并登记训练态指纹 [队208·seed 面] ----------
per_seed = []; A0_rows = A1_st = A8_st = None; loss_log = {}; PG = None
for k, seed in enumerate(SEEDS):
    budget_check("seed"); t0 = time.time()
    h0, _, l0, _ = train_arm("A0", seed, S); W_a0 = LIN.weight[0:8].detach().double().clone(); h0.restore_pristine_rows()   # [修正·首跑检出] A0 训练作用于 fp32 模型行（fp64 副本 0 变）→须取 fp32 行转 fp64
    _, st1, l1, g1 = train_arm("A1", seed, S)
    h8, st8, l8, g8 = train_arm("A8", seed, S); PG = float(h8.pulse_gain)   # [承181] runner 路径 pulse_gain＝FoldedHolder 缺省值·登记
    fresh_state(); set_rows(W_BASE)
    if k == 0: A0_rows, A1_st, A8_st = W_a0, st1, st8; loss_log = {"A0_loss_end": l0[-1], "A1_loss_end": l1[-1], "A8_loss_end": l8[-1], "grad_norm_A1_end": g1[-1], "grad_norm_A8_end": g8[-1]}
    rec = {"seed": seed, "A0_Wtop_sha16": hashlib.sha256(W_a0.cpu().numpy().tobytes()).hexdigest()[:16],
           "A1_Wtop_sha16": hashlib.sha256(Wtop_of(st1[0], st1[1]).cpu().numpy().tobytes()).hexdigest()[:16],
           "A1_loss_end": l1[-1], "A0_loss_end": l0[-1], "sec": round(time.time() - t0, 1)}
    per_seed.append(rec); log("seed done", json.dumps(rec))
a0_sha_set = sorted(set(r["A0_Wtop_sha16"] for r in per_seed)); a1_sha_set = sorted(set(r["A1_Wtop_sha16"] for r in per_seed))
# [队236 R9 甲] seed 面收窄：20 seed＝训练态指纹登记·读数取 k=0 训练态·采样 seed 逐探针固定·不守恒＝出口警示（不 fail-loud·席侧钉警示形〔A.47〕）
SEED_INVARIANT = (len(a0_sha_set) == 1 and len(a1_sha_set) == 1)
SEED_WARNING = None if SEED_INVARIANT else "[警示·R9 甲] 训练态指纹跨 seed 不守恒（A0 %d 态／A1 %d 态）→k=0 读数代表性存疑·读数仅取 seed k=0 训练态·0 fail-loud" % (len(a0_sha_set), len(a1_sha_set))

# ---------- 对照系态读数 [队208 C7] ----------
set_rows(A0_rows)   # 甲读底座态（A0 基线态·主控队198 验收 §三.2 钉默认读）
cap_total = min(MAX_POS - MAX_NEW - 2, TOP_K * CHUNK_TOK + TRUNC + 64)   # build_ctx＝PURE SECTION 纯函数〔队236〕
def forward64(ids):
    t = torch.tensor([ids], device=lin64.weight.device)
    with torch.no_grad(): return model64(input_ids=t).logits[0]
def nll_probe(ids, n_ctx):
    """探针 token NLL（fp64·首 token 不计·teacher-forced）"""
    lg = forward64(ids); t = torch.tensor(ids, device=lg.device)
    start = n_ctx + 1
    lp = F.log_softmax(lg[start - 1:-1], -1).gather(-1, t[start:, None]).squeeze(-1)
    return float(-lp.mean()), int(len(ids) - start)
def last_dist(ids): return dist(forward64(ids)[-1])
def generate(ids, temperature=None, n=1, seed=0):
    """贪心（temperature=None）或采样（T·top-p）·返回 n 个解码串"""
    t = torch.tensor([ids], device=dev)
    outs = []
    for j in range(n):
        if temperature is not None: torch.manual_seed(seed * 1000 + j)
        with torch.no_grad():
            o = model.generate(input_ids=t, max_new_tokens=MAX_NEW, do_sample=temperature is not None, temperature=temperature if temperature is not None else 1.0,
                               top_p=TOP_P if temperature is not None else 1.0, pad_token_id=tok.pad_token_id)
        outs.append(tok.decode(o[0, t.shape[1]:], skip_special_tokens=True))
    return outs
probe_ids = [enc(p["text"]) for p in probes]
pl_on = enc(PL["PL_ON"]) if PL["PL_ON"].strip() else []
retr = {i: _bm25(words(p["text"])) for i, p in enumerate(probes)}   # 检索登记（命中仅登记·不入判据·修订件 §2.2 主场口径）·[队236 R11 甲] 检索分＋每块注入 token 数＋零命位登记于 retrieval_detail
R = {s: {"nll": [None] * len(probes), "js": [None] * len(probes), "greedy": [None] * len(probes), "n_tok": [None] * len(probes), "trunc": [False] * len(probes),
         "samp": {T: [None] * len(probes) for T in TEMPS}} for s in ["base", "A0", "cell_off", "cell_on", "sham"] + CONTRAST_ARMS}
def read_state(name, rows, ctx_fn=None):
    """对一个态逐探针读数：rows＝挂载位 8 行 W_eff（fp64·同时写入 fp32 模型供生成）·ctx_fn(i)＝上下文 token 列表（注入态·None＝探针单独输入）"""
    fresh_state(); set_rows(rows); _t_state = time.time()   # [队237 a/c] 态计时
    for i in range(len(probes)):
        budget_check("read:" + name)
        ctx, _tr = ctx_fn(i) if ctx_fn else ([], False)   # [队236 S8] 截断位＝build_ctx 实际截断口径（原登记口径与实际截断口径不一→可能漏登）
        ids = list(ctx) + probe_ids[i]
        R[name]["n_tok"][i] = len(ids); R[name]["trunc"][i] = bool(_tr)
        R[name]["nll"][i] = nll_probe(ids, len(ctx))[0]
        R[name]["js"][i] = float(js64(last_dist(ids), base_last[i]))   # I-3＝本态末位分布 ‖ base 态同探针末位分布（fp64）
        R[name]["greedy"][i] = generate(ids)[0]
        for T in TEMPS: R[name]["samp"][T][i] = generate(ids, T, N_SAMP, seed=20261221 + i)
    log("state done", name)
    STATE_TIMES[name] = time.time() - _t_state   # [队237 a/c] 逐态原子落盘＋规划面件刷新（每态读毕·0 止损）
    _write_state(name, STATE_TIMES[name]); write_projection("state:" + name)
    log("state flushed", name, "%.1fs" % STATE_TIMES[name])
# base 态先算（I-3 参照）
fresh_state(); set_rows(W_BASE); base_last = [dist(forward64(ids)[-1]) for ids in probe_ids]
def sham_rows(st8):   # [承181 ShamHolder] A8 假挂载等价行＝原始行＋s·c（束 6／7）
    return W_BASE + torch.cat([(st8[0]["6"] * PG)[:, None] * st8[1]["6"][None, :], (st8[0]["7"] * PG)[:, None] * st8[1]["7"][None, :]])
read_state("base", W_BASE)
read_state("A0", A0_rows)
read_state("cell_off", W_BASE)
read_state("cell_on", Wtop_of(A1_st[0], A1_st[1]))   # CELL-α 态＝W_eff[i]＝s_i·c_k（与 181 nll_top 同径·fp32/fp64 同行）
read_state("sham", sham_rows(A8_st))
def ctx_B_M(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], [], CHUNK_TOK, cap_total)
def ctx_B_C(i): return list(pl_on), False
def ctx_B_ALL(i): return build_ctx([enc(chunks[j]["text"], CHUNK_TOK) for j in retr[i][0]], pl_on, CHUNK_TOK, cap_total)
read_state("B_M", A0_rows, ctx_fn=ctx_B_M); read_state("B_C", A0_rows, ctx_fn=ctx_B_C)
read_state("B_T", A0_rows, ctx_fn=None); read_state("B_ALL", A0_rows, ctx_fn=ctx_B_ALL)
for i in range(len(probes)):   # B-T 按构造≡A0（ΔNLL 面／I-3 面 0 进入·修订件 §2.2）
    R["B_T"]["nll"][i] = None; R["B_T"]["js"][i] = None
dump({"probes": [{"id": p["id"], "lang": p["lang"], "group": p["group"]} for p in probes], "states": R, "pairs_I1": [[probes[a]["id"], probes[b]["id"]] for a, b in PAIRS],
      "retrieval_hits": {probes[i]["id"]: [chunks[j]["src"] + ":" + str(j) for j in retr[i][0]] for i in range(len(probes))},
      "retrieval_detail": {probes[i]["id"]: {"hits": [chunks[j]["src"] + ":" + str(j) for j in retr[i][0]], "scores": retr[i][1][:len(retr[i][0])], "chunk_tokens": [len(enc(chunks[j]["text"], CHUNK_TOK)) for j in retr[i][0]], "zero_hit": len(retr[i][0]) == 0} for i in range(len(probes))},   # [队236 R11 甲]
      "n_zero_hit": sum(1 for i in range(len(probes)) if not retr[i][0]), "n_trunc": {s: int(sum(R[s]["trunc"])) for s in R},
      "pl_on_tokens": len(pl_on), "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用·0 入论文" if DRY else ""),
      "states_manifest": "readings/states/states_MANIFEST.json（队237 a·逐态落盘件索引·本件＝全态汇编）", "state_times_s": {s: round(v, 1) for s, v in STATE_TIMES.items()}}, "contrast_readings.json")
dump({"states_seed": SEEDS[0], "probes": [dict({"id": p["id"]}, **{"nll_" + s: R[s]["nll"][i] for s in ("base", "cell_off", "cell_on", "sham")}) for i, p in enumerate(probes)],
      "dnll_on_off": [R["cell_on"]["nll"][i] - R["cell_off"]["nll"][i] for i in range(len(probes))], "note": "NL-A 四态形式（承引）·对照系全量读数见 contrast_readings.json"}, "nl_readings.json")
with open(os.path.join(OUT, "contrast_store_sha.txt"), "w", encoding="utf-8") as f:
    f.write("contrast_store.json sha256=%s\nretriever=run_pr_contrast208.py sha256=%s\nstore_texts_sha16=%s\nfinal_test_included=False\n" % (pin_t0["contrast_store.json"], pin_t0["runner"], value_check["store_texts_sha16"]))
with open(os.path.join(OUT, "readings_D.csv"), "w", encoding="utf-8") as f: f.write("note,不适用\nD_readings,对照系环无束/无挂载位成员扰动→D/H/bound 对对照系臂不适用（修订件 §3.1）·本件按修订件 §六 落盘占位·非读数\n")
with open(os.path.join(OUT, "readings_H.csv"), "w", encoding="utf-8") as f: f.write("note,不适用\nH_readings,同上·H 对对照系臂不适用·占位\n")

# ---------- 统计（机械登记·定谳归主控验收位〔A.45〕） ----------
# [队236] paired／agree／four_cond／tost／a_equiv／label_of／bm25_scores／build_ctx＝PURE SECTION 纯函数段上移（单元测试 exec 截断核）·原 208 L461–465 定义位废
def ind_I1(s): return [1.0 if label_of(R[s]["greedy"][a]) == label_of(R[s]["greedy"][b]) else 0.0 for a, b in PAIRS]   # [队236 R2 甲] 先抽关键标签（label_v1）再比较
def ind_I2(s, T): return [agree(R[s]["samp"][T][i]) for i in range(len(probes))]
def ind_I3(s): return list(R[s]["js"])
def ind_I4(s): return [R[s]["nll"][i] - R["base"]["nll"][i] for i, g in enumerate([p["group"] for p in probes]) if g == "para"]
BOUND = {"I-1": EQUIV_RATE, "I-2": EQUIV_RATE, "I-3": float(np.quantile(ind_I3("sham"), 0.95)), "I-4": EQUIV_NAT}
BOUND_SRC = {"I-1": "5 个百分点（候选移植·修订件 §3.2）", "I-2": "同 I-1", "I-3": "sham 逐探针 JS 95% 分位（队236 定稿·R8 甲·采候选形制·与配对零分布形制差如实注·单态噪声界用作两态差界）", "I-4": "0.01 nat（承引 §2.4）"}
def inds(s):
    d = {"I-1": ind_I1(s), "I-3": None if s == "B_T" else ind_I3(s), "I-4": None if s == "B_T" else ind_I4(s)}
    for T in TEMPS: d["I-2@T=%g" % T] = ind_I2(s, T)
    return d
# [队236] four_cond／tost＝PURE SECTION 纯函数（R1 甲／R4 乙／R5 甲／R6 甲）·原 208 L479–490 定义位废
IND = ["I-1", "I-3", "I-4"] + ["I-2@T=%g" % T for T in TEMPS]
I2_MAIN = "I-2@T=%g" % T_MAIN; I2_ONLY_ARMS = ("B_T", "B_ALL"); RATE_TYPE = ("I-1", "I-2")   # [队236 R13/R3 甲/R10]
I_of = lambda s: inds(s)
G0, G0_sham, faceA, faceB = {}, {}, {s: {} for s in CONTRAST_ARMS}, {s: {} for s in CONTRAST_ARMS}
for k in IND:
    on, off, shm = I_of("cell_on")[k], I_of("cell_off")[k], I_of("sham")[k]; base_k = k.split("@")[0]; tau_app = base_k in TAU_APPLICABLE
    g = dict(four_cond([a - b for a, b in zip(on, off)], direction_ok(k, on, off), TAU_NUM, tau_app), note="CELL 侧可观测性（cell_on−cell_off·四条件形制承引 J1′）·cell_off≡base 构造等价")
    if k == "I-1" and len(set(on)) <= 1 and len(set(off)) <= 1 and set(on) == set(off):   # [队236 R2 甲] 地板守卫
        g["verdict"] = "不可判（I-1 地板／天花板·CELL 两端逐位全同·R2 地板守卫）"; g["floor_guard"] = True
    if base_k == "I-2": g["note"] += "·R3 甲：CELL 臂 I-2 采样仅登记（S1：同温同采样 seed 同输入→调温件对 CELL 臂无差分效应）"
    G0[k] = g
    G0_sham[k] = dict(four_cond([a - b for a, b in zip(on, shm)], direction_ok(k, on, shm), TAU_NUM, tau_app), note="R7 甲：cell_on vs sham 登记位·不入合取")   # [队236 R7 甲]
    for s in CONTRAST_ARMS:
        if k in ("I-3", "I-4") and s == "B_T": faceA[s][k] = faceB[s][k] = {"verdict": "按构造不入（B-TΔNLL/I-3≡A0·修订件 §2.2）"}; continue
        if base_k == "I-2" and s not in I2_ONLY_ARMS: faceA[s][k] = faceB[s][k] = {"verdict": "不入（I-2 限调温臂 B-T／B-ALL·R3 甲·B-M／B-C 采样仅登记）"}; continue
        cv, a0 = I_of(s)[k], I_of("A0")[k]; diff = [a - b for a, b in zip(cv, a0)]
        faceA[s][k] = dict(four_cond(diff, direction_ok(k, cv, a0), TAU_NUM, tau_app), A_equiv=a_equiv(diff, BOUND[base_k], base_k in RATE_TYPE), note="面 A＝对照系态−A0（基线臂·甲读）·方向＝on＞off 有向差（R4）·A-等价判支并登（R10）")
        faceB[s][k] = dict(tost([a - b for a, b in zip(on, cv)], BOUND[base_k]), g0=G0[k]["verdict"], bound_src=BOUND_SRC[base_k])
if DRY and os.environ.get("PRCONTRAST_TEST_G0_PLACEHOLDER"):   # [队236·干跑验证 R1 甲「占位→未决」通路] 仅干跑可达·生产 0 触
    for k in G0: G0[k]["verdict"] = "占位候 τ（干跑测试注入·验证必要臂出口＝未决·非判死触发候选）"
Nec = {}
for s in CONTRAST_ARMS:
    k_arm = [k for k in IND if not (k in ("I-3", "I-4") and s == "B_T") and not (k.startswith("I-2") and (s not in I2_ONLY_ARMS or k != I2_MAIN))]   # [队236 R3 甲/R13] 合取指标集
    passed = [k for k in k_arm if G0[k]["verdict"].startswith("可观测")]            # [队236 R1 甲] 必要臂合取只收「可观测」
    held = [k for k in k_arm if G0[k]["verdict"].startswith("占位")]                 # [队236 R1 甲] 占位候 τ 单列→出口未决
    verdicts = {k: faceB[s][k]["verdict"] for k in passed}
    all_sep = bool(passed) and all(v.startswith("无显著分离") for v in verdicts.values()); any_und = any(v.startswith(("未决", "占位")) or "退化注" in v for v in verdicts.values())
    if held: nec_verdict = "未决（G0 含占位候 τ 位 %s·必要臂不判·R1 甲）" % held
    elif not passed: nec_verdict = "未决（通过 G0 的核心指标为空＝CELL 侧全部缺位·面 B 不判·修订件 §5.1）"
    elif all_sep: nec_verdict = "判死触发候选（全部无分离）"
    elif any_und: nec_verdict = "未决"
    else: nec_verdict = "分离（存活）"
    Nec[s] = {"arm_role": "合一主臂（判读以本臂为准）" if s == "B_ALL" else "子臂登记面（归因用·不单独触发判死·修订件 §2.1）", "indicators_in_conjunction": k_arm, "indicators_through_G0": passed, "g0_placeholder": held,
              "g0_not_through": {k: G0[k]["verdict"] for k in k_arm if k not in passed and k not in held}, "faceB": verdicts, "甲读·合取": nec_verdict,
              "乙读·I-1 单判": faceB[s]["I-1"]["verdict"] if "I-1" in passed else "不入（I-1 未过 G0·S12 乙读须先过 G0·主控钉定）",
              "note": "登记面·定谳归主控验收位〔A.45〕·G0 只收「可观测」入合取（R1 甲·占位→未决·0 写判死触发候选）"}
stats = {"G0": G0, "G0_cell_on_vs_sham": G0_sham, "faceA": faceA, "faceB": faceB, "necessary_arm": Nec, "bounds": BOUND, "bounds_src": BOUND_SRC, "tau_num": TAU_NUM, "tau_num_src": value_check["tau_num_src"],
         "holm": value_check["holm"], "i1_extractor": I1_EXTRACTOR, "i2_main_temp": I2_MAIN, "tau_applies_to": sorted(TAU_APPLICABLE),
         "s1_bt_equals_a0": {"samp": R["B_T"]["samp"] == R["A0"]["samp"], "greedy": R["B_T"]["greedy"] == R["A0"]["greedy"], "note": "S1 如实注：B-T 同 A0 行·无上下文·同温同采样 seed→调温件对 CELL／A0 态无差分效应"},
         "seed_face": {"seed_invariant": SEED_INVARIANT, "seed_warning": SEED_WARNING, "semantics": "20 seed＝训练态指纹登记·读数取 k=0 训练态·采样 seed 逐探针固定 20261221+i（R9 甲）"},
         "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用" if DRY else ""), "note": "四象限读法（修订件 §5.4）＝N 轴见 necessary_arm·S 轴（充分臂）＝正式环消融面读数·本件 0 预写·定谳归主控验收位〔A.45〕"}
dump(stats, "contrast_stats.json"); dump(stats, "stats.json")
dump({"applicable": False, "tau_num": TAU_NUM, "tau_num_src": value_check["tau_num_src"], "note": "对照系环 0 梯度步于对照系臂·τ_num 承自正式环 numerics_tau.json（同窗合并时读入）·未在档＝None→条件 c 占位"}, "numerics_tau.json")
dump({"det_mode": det_mode, "A0_Wtop_sha16_per_seed": [r["A0_Wtop_sha16"] for r in per_seed], "A1_Wtop_sha16_per_seed": [r["A1_Wtop_sha16"] for r in per_seed],
      "A0_seed_invariant": len(a0_sha_set) == 1, "A1_seed_invariant": len(a1_sha_set) == 1, "seed_warning": SEED_WARNING, "note": "[D10 甲读] 训练路径 0 随机数消费→训练态跨 seed 逐位相同直证面·[队236 R9 甲] 不守恒＝出口警示（不 fail-loud）·读数取 k=0 训练态·采样 seed 逐探针固定"}, "determinism_check.json")

# ---------- A.55／t1 守恒核／版本／预算 ----------
os.makedirs(A55, exist_ok=True)
def ptobj(st): return {("S" + k): v.detach().cpu().clone() for k, v in st[0].items()} | {("C" + k): v.detach().cpu().clone() for k, v in st[1].items()}
torch.save(ptobj(A1_st), os.path.join(A55, "c164_latest_pt.pt")); torch.save(ptobj(A1_st), os.path.join(A55, "c164_best_effect_pt.pt"))
pc = pin_t1_check("normal_end")
if not pc["conserved"]: fail("①钉定面指纹守恒核 t1 漂移")
added = sorted((set(dict(model.named_buffers()).keys()) - set(BASE_KEYS)) | SEEN_ADDED); keymix_ok = len(added) > 0 and all(a in WHITELIST for a in added)
import transformers, subprocess
ver = {"torch": torch.__version__, "cuda": torch.version.cuda, "transformers": transformers.__version__, "gpu": torch.cuda.get_device_name(0) if dev == "cuda" else ("cpu(dryrun)" if DRY else "cpu"),
       "driver": subprocess.run(["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip() if dev == "cuda" else "n/a",
       "scipy": scipy.__version__, "numpy": np.__version__, "python": sys.version.split()[0], "dryrun": DRY, "dryrun_tag": ("干跑档·冒烟登记态·非读数·0 作判死读数引用·0 入论文" if DRY else ""),
       "hard_deadline_src": HD_SRC, "attempt_no": ATTEMPT_NO, "det_mode": det_mode}
disk = budget_check("end")
rs = {"prereg_sha16": pin_t0["prereg_md"][:16], "prereg_name": _PREREG_NAME, "base_runner_181_sha16": pin_t0["base_runner_181"][:16], "versions": ver, "seeds": SEEDS, "S": S, "lr": LR,
      "contrast_values": {k: value_check[k] for k in ("temps", "top_p", "n_samp", "top_k", "chunk_tok", "equiv_rate", "equiv_nat", "tau_num")},
      "per_seed": per_seed, "loss_log_seed0": loss_log, "keymix": {"added_buffers": added, "within_whitelist": keymix_ok}, "base_drift_identical": pc["base_drift_identical"],
      "a55": {"latest": "a55/c164_latest_pt.pt（A1 训练态·对照系环无长训练→适用面登记态·修订件 §八.4）", "best": "a55/c164_best_effect_pt.pt（同态·训练态 seed 不变→latest＝best·如实注）"},
      "seed_semantics": "[D10 甲读·主控采] 对照系读数对 seed 不变→逐 seed 仅登记训练态指纹·读数取 seed k=0 态·配对单位＝探针（I-1＝配对对）",
      "token_note": {"pl_on_tokens": len(pl_on), "ctx_cap_total": cap_total, "n_tok_per_state_probe0": {s: R[s]["n_tok"][0] for s in R}},
      "wall_s": round(wall(), 1), "disk_b": disk, "ts_end": now(),
      "state_times_s": {s: round(v, 1) for s, v in STATE_TIMES.items()}, "budget_projection": "budget_projection.json（规划面知情件·0 止损触发·队237 c 改形）",   # [队237 a/c]
      "signal_exit": "SIGINT/SIGTERM 处理器→幂等出口件（队237 b）", "mid_run_budget_stop": False, "mid_run_budget_stop_scope": "硬帽/wall_cap/外推件不作运行中止触发；disk>2GB 写盘保护闸仍 fail-loud（kimi Q3 文案限定）"}
if not keymix_ok: fail("KEYMIX 白名单外 buffer")
dump(rs, "run_summary.json")
dump({"status": "running→done", "wall_s": rs["wall_s"], "wall_cap_s": WALL_CAP, "disk_b": disk, "disk_cap_b": DISK_CAP, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC, "dryrun": DRY, "ts": now()}, "budget_log.json")
_present = [f for f in EXIT_FILES if os.path.exists(_exit_path(f))]; _missing = [f for f in EXIT_FILES if f not in _present]
dump({"expected_n": len(EXIT_FILES), "present": _present, "missing": _missing, "dryrun": DRY, "ts": now()}, "exit_files_check.json")
if _missing: fail("④出口件齐核：缺位 %s" % _missing)
open(os.path.join(HERE, "DONE"), "w").write(now() + "\n")
log("RUN_DONE", json.dumps({s: Nec[s]["甲读·合取"] for s in CONTRAST_ARMS}, ensure_ascii=False) + (("｜" + SEED_WARNING) if SEED_WARNING else "") + ("｜干跑档·冒烟登记态·非读数·0 作判死读数引用" if DRY else ""))
