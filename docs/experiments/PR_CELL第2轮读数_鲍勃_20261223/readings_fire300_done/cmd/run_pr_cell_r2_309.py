# -*- coding: utf-8 -*-
"""run_pr_cell_r2_275.py — 队275 PR-CELL「A.28 第 2 轮」运行器·R2-9 余量门口径刷正版（鲍勃-实验分析师·第 392 例·纯案头落码）
  [队299 修·甲读] 底本＝run_pr_cell_r2_290.py（1f0fabd5ca918c93·原件 0 触）·本件＝独立新件·冒烟锚 OOM 修订：①落盘次序＝冒烟锚后置于 NL 面＋stats.json 之后（登记项失败 0 再吞主读数）②冒烟锚起跑前 model/model64/CACHE 卸载至 CPU＋gc＋empty_cache·子进程毕 finally 回载·出口记账仍＝fail-loud→aborted（§5.4 原文 0 改）·判据/判死线/门值/τ 口径/降项序 0 改（鲍勃-实验分析师·第 444 例·纯案头落码）
  [队275 R2-9 修] 底本＝run_pr_cell_r2_258.py（b01c1a48fcb2f41c·原件 0 改）·本件＝独立新件·改动处标 [队275 …]：
    ①点火余量门 6,000 s 作废→余量仅记录（run_log/budget_log/run_summary）②唯一余量类硬门＝物理余量＜项估时上限 2,400 s（跑不完）→fail-loud 0 点火
    ③点火后开机窗硬帽 HARD_DEADLINE 0 作中断依据（budget_check/看门狗分支移除·PI 1933/1947 帧「点火后跑完为止」）·运行中闸＝wall 90 min＋R2-8＋2 GB（0 改）
    [修正·队276 U-08]（底本 run_pr_cell_r2_275.py 64682c59be922a14·由 make_variant276.py 纯文本替换生成·审计 diff run_pr_cell_r2_276_vs_275.diff）＝binom_ci_upper scipy 径 confidence_level 显式化＝1-alpha（X11 根因＝proportion_ci(alpha) 位置参数落入 confidence_level）·新键 change_rate_ci95_upper_cp95_rev278（条目表 U-08 行键名）·旧键 change_rate_ci95_upper 保留 0 改值＋伴生注键·二分备径同口径·判据源 pin 16da55c65a2046e7 0 变（U-08 登记位＝本运行器 rs.u08_readout_rev278＋执行书草案 §八）。
  ④生产输出根改 /root/autodl-tmp/fire276c_r2_20261223〔队276 重启·换新 HERE·原 fire275_r2_20261222〕（全新空目录）⑤判据源钉修订件 [修正·队275] 后指纹⑥r_ps3_retest 增量级条件化门登记键 [队275 G3-修]。
  [队288 U-13]（底本 run_pr_cell_r2_276c.py 2a4b47d36e6f94ca/976·原件 0 触 0 改·本件＝独立新件·纯文本替换生成·审计 diff run_pr_cell_r2_288_vs_276c.diff）＝A9 κ 阶梯重预注册增段（判据源＝预注册统一修订件总件 [修正·队288] §九·追加后指纹 d269cd8b3039c634/120·修订前 2699963c9aaaf902/101·U-13/U-14 采认＝回执_主控_队286验收_20261223 6a4362e8bcb2b3b9）：
    ①A9_LADDER 扩展＝现行四档＋候选档 κ=1.0（五档·U-13 跑前钉死·0 临场改）②κ*（注入臂·门评值档）默认 10ε→1.0（U-13 席侧钉定·两读并注呈主控·κ–ε 绑定语义变化披露＝总件 §九）③gate_mult 现行 10 维持（U-13 两读并注呈主控·重钉候选若裁＝编窗时同步本件常量与判据源钉·0 临场改）④生产径 profile 键 a9_kappa/a9_gate_mult/a9_ladder 覆写→fail-loud（跑前钉死强化·profile 覆写仅限干跑档）⑤判据源钉改总件 [修正·队288] 追加后指纹（生产径 0 许临场换件沿 R2-10）⑥生产输出根改 /root/autodl-tmp/fire288_a9k_r2_20261223（全新空目录·0 覆盖守卫形制沿）。判死线条款继承 v2 §四.3/§四.4（fail-loud 受阻存档出口·未检出即停在 NL 段之前）·D 门数学 0 变·干跑档非读数 0 入 experiments 读数面。
  以下队258 原注承引（0 改）：
  [队258] 底本＝experiments/点火包_补实验n20_鲍勃_20261221/runners/run_pr_cell212_n20.py（419cfd61e7d1fe9d·原件 0 改）·本件＝独立新件·改动逐处标 [队258 R2-x]。
  钉定件＝experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CELL_第2轮修订_队255_20261222.md（d41ddd50df20c812/183·主控验收达 b7da989a82c14d63）。
  R2-1 步缓冲初值噪声按 seed（σ_init=1e-2·配对两臂同一预生成噪声张量·carrier 仍＝成员行均值）｜R2-2 SEEDS2 n=40｜R2-3 固定探针 u0＋逐 seed 探针登记面
  R2-4 S=30 主档＋S=100 延展（A4@S=100＝登记面）＋冒烟锚 S=3（MVP-V1 包布局子进程）｜R2-5 J-CELL-1 机械块（非中心 t 反演·两档上界取 max·出口三态）
  R2-6 tau_num_decomposition＋fp64 全链对照登记面＋R-PS3 复测记录（numpy 孪生 fp32 因子修→fp64）｜R2-7 出口件增列｜R2-8 cgroup 内存比例化资源闸
  R2-9 余量门 6,000 s＋降项序跑前钉｜R2-10 paired() 新键 d_eff／t_paired（旧键 d_paired 保留）·(a) 判定以 d_eff 为准｜§五.5 训练方差注入直证核（digest 互异／量级核／同 seed 重跑一致＝fail-loud）。
  判据阈值四项与 J-CELL-1 原文 0 改；第 2 轮读数与结论 0 预写；值面以修订件为准·定谳归主控〔A.45〕。
  ---- 以下为队212/队175 原注（承引·0 改） ----
  原注首行：run_pr_cell212_n20.py — 队212 PR-CELL「n=20 扩充」变体（鲍勃-实验分析师·第 272 例）
  [队212] 底本＝handover/pr_cell181_runner_20261220/run_pr_cell181.py（9ce184aac272c0d8·原件 0 改）·变更仅 5 处＝①HERE 输出根目录另立 fire212_20261221（A.55 四路径随 HERE·机1 m152 小 pt 0 触）②A5-A9 段后新增逐 seed 块→numerics_tau_per_seed.json ③NL 段后新增逐 seed 块（nll 面→greedy 面）→nl_readings_per_seed.json＋nl_greedy_outputs_per_seed.json ④EXIT_FILES 增 3 项 ⑤统计段后回填 NL nll 面逐 seed 汇总（复用 paired）。seed0 原块/训练/读数/统计代码 0 变·判死线所在不变。预注册修订件＝prereg/预注册修订_n20扩充_队212_20261221.md（env 钉定）。
底本＝队175 修复副本 run_pr_cell175.py（e07c686fc86b53d9·在档 0 触）·本件＝独立副本·队181 改动逐处标 [队181 F#]·判死线四项与判据原文 0 改。
  F11 A9 阳性对照重设计（建议单 O1）＝合成交互项注入对：联合态在挂载位输出端加 Δy=κ·g(u)·ȳ（g(u)=Σ_{i<j}u_i²u_j²·单成员态恒 0）·κ=0 可加臂须不检出／κ*=10ε 注入臂须检出·
      读出与 D_model 同径（fp64 重建→norm→lm_head→JS·base 参照·joint−Σ8 单成员）＋numpy fp64 独立实现互核·检出门跑前钉死·未检出→fail-loud 受阻存档出口（预注册 §四.3/§四.4）
  F12 Holm 校正机械实现（建议单 O2）＝J3′ 两置换 p（m=2）登记面·「m=3」族内 CELL-NULL／NL-A 原件无单一 p 定义→不入族·判据 0 偷换·族定义归修订版定稿
  F13 A5 构造性零臂定位注（建议单 O3）＋seed 注入面如实表述入 run_summary（D10·主控采甲读）
  F14 生产路径指向全新空目录 /root/autodl-tmp/work_cell181（队175 修复版要求）＋预注册件名/指纹可经 env 显式钉定（修订版定稿件采用时用·缺省＝原件 0403b8a7e2dbcec6）
  ---- 以下为队175 原注（承引·0 改） ----
底本＝队164 终版 run_pr_cell164.py（ab6a7eae31bc082d·在档 0 触）·本件＝独立副本·改动逐处标 [队175 F#]·判死线/判据原文 0 改。
  F0 干跑 profile（PRCELL_PROFILE·空＝生产路径常量 0 变）｜F1 A5 崩点根因修复（1-D input_ids 升维＋normal_ 生成器设备）｜F2 scipy import 自检 fail-loud
  F3 pin 日志 append-only＋t1 经 atexit 必落盘（D1）｜F4 readings_D.csv 置换 p 列钉臂＋相对残差列（D10 附观察定位）｜F5 seed 注入面登记（D10）
  F10 A7/A9 线性读出 D 口径（D_linear 原以 joint 为参照且返回 Σ8 项·非 base 参照的 joint−Σ单成员）｜F6 开机窗硬帽 wall 闸自检＋看门狗线程（D7）｜F7 KEYMIX 累计核（原末位核空转）｜F8 非零退出即停台账守卫（D2）｜F9 出口件 13 项齐核＋watchdog 核验记录硬门
预注册（先钉后跑）：/root/autodl-tmp/work_cell164/prereg/鲍勃_PR_CELL正式环预注册_20261220.md（0403b8a7e2dbcec6）
判据先于数据：本件只实现预注册件 §二–§五·0 事后改口径。读数运行时现算·fail-loud·attempt 史 0 洗。
实现注（值面席侧自择·理由如实录·追认攒批）：
  M1 D 类读数 fp64 整段重算径＝末层 down_proj 输入之前的上游与成员行扰动无关→底座 fp64 前向逐句缓存 x/y_full/h_pre；
     扰动态行 0..7 由保存的 s_i/c_k/W_eff 在 fp64 重建·经 final norm+lm_head 重算末位 logits（重建核 max|Δ| 登记于 run_summary）。
  M2 A3 受限置换空间＝行→束指派（4/4）× 束内步值→行指派（各 4!）联合空间·R=1999 有放回·唯一数随件登记。
  M3 NL 四态取 seed k=0 训练态（S=30）；A7/A9 读数用 8 行线性读出层（严格可加/注入交叉耦合）·与主读数同一 D 代码。
  M4 A6 两跑＝同配置重跑（归约顺序分块扰动位未实现→如实注·digest 互异＝登记态）。
  M5 确定性 strict 首试·算子不支持则降 warn_only 并登记（非判据位）。
  队175 注：干跑档（PRCELL_PROFILE 指向 dryrun profile）产出＝「干跑档·非读数·0 入 experiments 读数面」。
"""
import os, sys, json, math, time, copy, hashlib, random, atexit, threading, _thread, shutil, subprocess
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["TRANSFORMERS_OFFLINE"] = "1"
from datetime import datetime
import torch, torch.nn.functional as F
import numpy as np
# [队175 F2·D8] scipy＝统计面（配对 t/CI/置换 p/TOST·预注册 §四）必需依赖→跑前 import 自检 fail-loud（原 try/except 静默降级致统计面缺位）·钉版见 requirements_pr_cell181.txt
try:
    import scipy; from scipy import stats as _sps_selfcheck
except Exception as _e:
    raise RuntimeError("[fail-loud] scipy 缺位（%s: %s）·按 requirements_pr_cell181.txt 装齐后重跑·0 无 scipy 续跑" % (type(_e).__name__, _e))

T_START = time.time()
_HARD_RAW = os.environ.get("HARD_DEADLINE", "0")   # epoch·预算闸硬帽（机面开机窗）·解析见 [队175 F6]
HERE = "/root/autodl-tmp/fire288_a9k_r2_20261223"   # [队288 U-13] 换新 HERE＝运行器出口件 0 覆盖守卫指定径（fire275_r2_20261222 内首启 aborted 伴生件原样留档 0 触 0 删）   # [队275 R2-9 修] 全新空目录（fire258_r2_20261222 内队273 复测件原样留档 0 触）   # [队258 R2-9] 全新空目录（v2 §三.1 在档读数保护·fire212/work_cell 0 触）   # [队212] 输出根目录另立（队181 F14 空目录形制沿·work_cell181 0 触）（队175 修复版要求：目录内已有出口件即拒绝启动·过程登记态读数 work_cell164 0 触）
PREREG_DIR = os.path.join(HERE, "prereg")
OUT = os.path.join(HERE, "readings")
A55 = os.path.join(HERE, "a55")
SMOKE_PREREG = "/root/autodl-tmp/work_cell152/prereg/PR_CELL_1_prereg_m152.json"
BASE_DIR = "/root/autodl-tmp/work_cell150/base_qwen3_06b"
PRESTRC = "/root/autodl-tmp/work_cell150/prestrc150"
SEEDS = [20261222 + k * 1009 for k in range(40)]   # [队258 R2-2] SEEDS2 n=40（首 20261222／末 20300573·与第 1 轮 seeds 0 重合）
SIGMA_INIT = 1.0e-2   # [队258 R2-1] 步缓冲初值噪声 σ_init（修订件钉定设计值）
PRCELL_PREREG_NAME_PIN = "预注册统一修订件_总件_队278_20261222.md"; PRCELL_PREREG_SHA16_PIN = "19208a7647e4b561"   # [修正·队309] 判据源钉刷新＝总件现值 19208a7647e4b561/163（队295 成包窗追加 §十一 登记段·U 号 0 授予·head-139 sha16 c67529929c5a3e75 恒等＝冻结判据/门值/判死线/τ 口径 0 改·登记段追加非判据变更·队295 验收轮主控钉定）·原注承引：[修正·队290] 判据源钉刷新＝总件 [修正·队283] §十 追加后指纹 c67529929c5a3e75/139（队288 原钉 d269cd8b3039c634/120＝现件 head-120·随之漂移·队283 K1 §五-2/§九-3 承引·其余 0 改）
ITEM_EST_UPPER_S_PROD = 2400   # [队275 R2-9 修] 唯一余量类硬门＝物理余量＜项估时上限 2,400 s（修订件 R2-9 估时区间上限 40 min＝跑不完）→fail-loud 0 点火；原点火余量门 6,000 s 作废（余量仅记录·PI 1933/1947 帧）
def _g3c(dt, dr):   # [队275 G3-修] 量级条件化门（登记用·与 rps3_precheck_275.py 同式）
    return (abs(dt - dr) <= 1e-6 * abs(dr)) if abs(dr) >= 1e-8 else (abs(dt - dr) <= 1e-14)
DOWNGRADE_ORDER = ["①冒烟锚（不入判读）", "②fp64 全链对照与 τ_num 分解（登记面）", "③逐 seed 探针登记面", "④NL 逐 seed 面", "⑤S=100 延展（此时 J-CELL-1 只能出「受限说明」·0 判死）"]   # [队258 R2-9] 跑前钉
DOWNGRADE_CORE = "不可降核心＝主档 S=30 的 J1′＋J_CELL_1 机械块＋A3＋R-PS 判点"
S, S_EXT, LR, EPS, TRUNC, R = 30, 100, 1e-5, 1e-2, 64, 1999
WALL_CAP, DISK_CAP = 90 * 60, 2 * 1024 ** 3
# [队175 F0] 干跑 profile：PRCELL_PROFILE 空＝生产路径（上列常量即生产值）；非空＝降规模 CPU 干跑（0 GPU）
_PROFILE_PATH = os.environ.get("PRCELL_PROFILE", "")
PROFILE = json.load(open(_PROFILE_PATH, encoding="utf-8")) if _PROFILE_PATH else {}
DRY = bool(PROFILE.get("dryrun"))   # 干跑档·非读数·0 入 experiments 读数面
if _PROFILE_PATH:
    HERE, PREREG_DIR = PROFILE["here"], PROFILE["prereg_dir"]
    OUT = os.path.join(HERE, "readings"); A55 = os.path.join(HERE, "a55")
    SMOKE_PREREG, BASE_DIR, PRESTRC = PROFILE["smoke_prereg"], PROFILE["base_dir"], PROFILE["prestrc"]
    SEEDS = SEEDS[:PROFILE["n_seeds"]]; S, S_EXT, R = PROFILE["S"], PROFILE["S_EXT"], PROFILE["R"]
    WALL_CAP = PROFILE.get("wall_cap_s", WALL_CAP)
M152_DIR = PROFILE.get("m152_dir", "/root/autodl-tmp/work_cell152")
DEV_DEVICE = PROFILE.get("device", "cuda")
EXPECTED_PINS = {"prereg_md": PRCELL_PREREG_SHA16_PIN, "model.safetensors": "f47f71177f32bcd1"}   # [队258 R2-10] 判据源指纹缺省＝修订件   # 生产钉定值（队163/队162 在册）
EXPECTED_PINS.update(PROFILE.get("expected_pins", {}))
# [队181 F14] 预注册件名与钉定指纹显式覆写径：修订版 v2 定稿件被主控采用时＝env PRCELL_PREREG_NAME＋PRCELL_PREREG_SHA16 同时给出（否则 fail-loud）；缺省＝原件·生产钉定值 0 变
_PREREG_NAME = PROFILE.get("prereg_md_name") or os.environ.get("PRCELL_PREREG_NAME") or PRCELL_PREREG_NAME_PIN   # [队258 R2-10]
if os.environ.get("PRCELL_PREREG_SHA16") and not os.environ.get("PRCELL_PREREG_NAME"):
    raise RuntimeError("[fail-loud] PRCELL_PREREG_SHA16 须与 PRCELL_PREREG_NAME 同时给出（预注册件钉定面不得半覆写）")
if os.environ.get("PRCELL_PREREG_SHA16"): EXPECTED_PINS["prereg_md"] = os.environ["PRCELL_PREREG_SHA16"]
if not DRY and (_PREREG_NAME != PRCELL_PREREG_NAME_PIN or EXPECTED_PINS["prereg_md"] != PRCELL_PREREG_SHA16_PIN):   # [队258 R2-10] 生产径判据源 0 许临场换件
    raise RuntimeError("[fail-loud] [队258 R2-10] 生产径判据源须钉定修订件（%s·%s）·现=%s·%s" % (PRCELL_PREREG_NAME_PIN, PRCELL_PREREG_SHA16_PIN, _PREREG_NAME, EXPECTED_PINS["prereg_md"]))
OPEN_WINDOW_CAP_S, ITEM_EST_UPPER_S = 7200, PROFILE.get("item_est_upper_s", ITEM_EST_UPPER_S_PROD)   # [队275 R2-9 修] 跑不完判据阈（干跑 profile 键 item_est_upper_s 可降·旧键 min_remain_s 作废不读）   # [队258 R2-9] 余量门 6,000 s（干跑 profile 可降）   # [队175 F6·D7] 开机窗硬帽 2.0 h（预注册 §三②）＋跑前余量自检下限 10 min
def _pid1_start_epoch():   # 容器 PID1 启动时刻（/proc/1/stat 第 22 字段 starttime＋uptime）
    with open("/proc/1/stat") as f: parts = f.read().rsplit(") ", 1)[1].split()
    with open("/proc/uptime") as f: up = float(f.read().split()[0])
    return time.time() - up + int(parts[19]) / os.sysconf("SC_CLK_TCK")
if DRY:
    HARD_DEADLINE = T_START + float(PROFILE["hard_deadline_s"]); HD_SRC = "干跑 profile hard_deadline_s"
elif float(_HARD_RAW) > 0:
    HARD_DEADLINE = float(_HARD_RAW); HD_SRC = "env HARD_DEADLINE"
else:
    try: HARD_DEADLINE = _pid1_start_epoch() + OPEN_WINDOW_CAP_S; HD_SRC = "容器 PID1 启动＋2.0h（自动推导·原版 0＝不设即 D7 成因）"
    except Exception as e: raise RuntimeError("[fail-loud] HARD_DEADLINE 未设且容器启动时刻不可得（%s）·预算闸硬帽无法钉定·0 点火" % e)
WHITELIST = ["habit_cell_carrier_1", "habit_cell_step_1", "habit_cell_carrier_2", "habit_cell_step_2", "habit_cell_carrier_3",
             "habit_cell_carrier_6", "habit_cell_step_6", "habit_cell_carrier_7", "habit_cell_step_7"]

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
def mem_gate():   # [队258 R2-8] 主机内存峰 ≤ cgroup memory.max×90%（比例化·跑前读入 run_summary）
    lim = MEM_LIMIT[0]
    if lim is None: return {"applicable": False, "peak_b": None, "limit_b": None}
    peak = None
    try:
        v = int(open("/sys/fs/cgroup/memory.peak").read().strip())
        if v > 0: peak = v; PEAK_SRC.add("cgroup_v2.memory.peak")
    except Exception: pass
    rss = peak_rss(); peak = rss if peak is None else max(peak, rss)
    MEM_PEAK[0] = peak
    if peak > 0.9 * lim: fail("预算闸·资源闸 [队258 R2-8] 主机内存峰 %.3f GiB＞memory.max×90%%=%.3f GiB@%s（src=%s·受阻存档）" % (peak / 2**30, 0.9 * lim / 2**30, MEM_LIMIT[2], sorted(PEAK_SRC)))
    return {"applicable": True, "peak_b": peak, "limit_b": lim, "ratio": peak / lim}
def peak_rss():   # /proc/self/status VmHWM（进程级峰·模型在本进程内＝主体）
    try:
        for l in open("/proc/self/status"):
            if l.startswith("VmHWM:"): return int(l.split()[1]) * 1024
    except Exception: pass
    return 0
def read_mem_limit():   # cgroup v2 memory.max → "max"/缺位时退 /proc/meminfo MemTotal（来源登记）
    try:
        v = open("/sys/fs/cgroup/memory.max").read().strip()
        if v != "max": return int(v), "cgroup_v2.memory.max"
    except Exception: pass
    try:
        v = open("/sys/fs/cgroup/memory/memory.limit_in_bytes").read().strip()
        if v not in ("max", "9223372036854771712"): return int(v), "cgroup_v1.memory.limit_in_bytes"
    except Exception: pass
    try:
        for l in open("/proc/meminfo"):
            if l.startswith("MemTotal:"): return int(l.split()[1]) * 1024, "MemTotal(cgroup memory.max=max/缺位)"
    except Exception: pass
    return None, None
MEM_LIMIT = [None, None, None]; MEM_PEAK = [0]; PEAK_SRC = set()
MEM_LIMIT[0], MEM_LIMIT[2] = read_mem_limit()
if MEM_LIMIT[0] is None and not DRY: fail("资源闸 [队258 R2-8]：cgroup memory.max 与 MemTotal 均不可读·闸无法评估·0 点火")
def budget_check(tag):
    mem_gate()
    # [队275 R2-9 修] 开机窗硬帽运行中分支移除＝点火后跑完为止（PI 1933/1947 帧）·HARD_DEADLINE 仅作点火前跑不完判据与记录基准
    if wall() > WALL_CAP: fail("预算闸 wall>%ss@%s" % (WALL_CAP, tag))
    d = disk_now()
    if d > DISK_CAP: fail("预算闸 disk>2GB@%s" % tag)
    return d
def disk_now():
    d = 0
    for r, _, fs in os.walk(HERE):
        for fn in fs:
            try: d += os.path.getsize(os.path.join(r, fn))
            except OSError: pass
    return d

# ---------- ① 跑前指纹守恒核 t0 ＋ ③ 值面缺位核 ----------
os.makedirs(OUT, exist_ok=True)
# [队175 F8·D2] 非零退出即停守卫：运行台账 append-only·上次未完成/非零退出→0 解释性续跑（须 PRCELL_RESTART_AUTH=<理由> 显式授权·理由入台账）
LEDGER = os.path.join(HERE, "run_ledger.jsonl")
PART2 = bool(os.environ.get("PART2_ONLY"))   # 续跑开关·同受本守卫（PART2 形制本身即 D2 所列·授权方可）
RESTART_AUTH = os.environ.get("PRCELL_RESTART_AUTH", "")
_ev = [json.loads(l) for l in open(LEDGER, encoding="utf-8") if l.strip()] if os.path.exists(LEDGER) else []
_starts = [e for e in _ev if e["event"] == "start"]; _exits = [e for e in _ev if e["event"] == "exit"]
if len(_starts) > len(_exits) or (_exits and _exits[-1]["status"] != "done"):
    if not RESTART_AUTH:
        with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "blocked", "ts": now(), "runner_sha16": sha_file(os.path.abspath(__file__)), "dryrun": DRY}) + "\n")
        fail("D2 守卫：上次运行未完成/非零退出（台账末态=%s·%d 次 start/%d 次 exit）·预注册 §八 0 解释性续跑——须主控编排或预注册修订后以 PRCELL_RESTART_AUTH='<理由>' 显式授权重跑" % (_exits[-1]["status"] if _exits else "running", len(_starts), len(_exits)))
RUN_ID = "%s-%d" % (now(), os.getpid())
with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "start", "run_id": RUN_ID, "ts": now(), "runner_sha16": sha_file(os.path.abspath(__file__)), "part2": PART2, "restart_auth": RESTART_AUTH or None, "dryrun": DRY, "profile": os.path.basename(_PROFILE_PATH) or None}) + "\n")
EXIT_FILES = ["run_summary.json", "readings_D.csv", "readings_H.csv", "nl_readings.json", "numerics_tau.json", "determinism_check.json", "pin_conservation_log.json",
              "budget_log.json", "data_split.json", "run_log.txt", "stats.json", "a55/c164_latest_pt.pt", "a55/c164_best_effect_pt.pt", "watchdog_verify_record.json",
              "numerics_tau_per_seed.json", "nl_readings_per_seed.json", "nl_greedy_outputs_per_seed.json",
              "tau_num_decomposition.json", "seed_training_variance.json", "smoke_anchor_s3.json"]   # [队212] 逐 seed 出口件 3 项＋[队258 R2-7] 增列 3 项（J_CELL_1／J1_prime_per_seed_probe＝stats.json 键块）
def _exit_path(f): return os.path.join(HERE, f) if f.startswith("a55/") else os.path.join(OUT, f)
_pre = [f for f in EXIT_FILES if os.path.exists(_exit_path(f))]
if _pre and not PART2: fail("出口件 0 覆盖守卫：OUT 已有在档出口件 %s·读数 0 改→换新 HERE（干跑＝新目录）" % _pre)
# [队175 F6·D7] 开机窗硬帽 wall 闸跑前自检（原版 HARD_DEADLINE 缺省 0＝不设·WALL_CAP 自脚本起算 90 min>开机窗余量→硬帽超 8m08s 之因）
if not HARD_DEADLINE: fail("预算闸硬帽未钉定·0 点火")
_remain = HARD_DEADLINE - time.time()
REMAIN_S_RECORDED = _remain   # [队275 R2-9 修] 余量仅记录（入 run_summary）·跑不完门移至 atexit 登记之后（fail-loud 亦落受阻存档＋台账闭合·队175 原序＝门前失败无存档）
ABORT = {"reason": None}
_pceh = sys.excepthook
def _excepthook(t, v, tb):
    ABORT["reason"] = "%s: %s" % (t.__name__, str(v)[:300]); _pceh(t, v, tb)
sys.excepthook = _excepthook
def _atexit_archive():   # 任何出口（正常/异常/中断）＝t1 守恒核＋受阻存档＋台账 exit 事件
    status = "done" if os.path.exists(os.path.join(HERE, "DONE")) else "aborted"
    try:
        if status == "aborted" and not ABORT["reason"]: ABORT["reason"] = "未捕获中断（SystemExit/信号·非零退出）"
        pc = pin_t1_check("atexit:" + status) if "pin_t1_check" in globals() else {"conserved": None}
        dump({"status": status, "abort_reason": ABORT["reason"], "wall_s": round(wall(), 1), "wall_cap_s": WALL_CAP, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC,
              "disk_b": disk_now(), "disk_cap_b": DISK_CAP, "pin_t1_conserved": pc["conserved"], "dryrun": DRY, "ts": now()}, "budget_log.json")
    finally:
        with open(LEDGER, "a", encoding="utf-8") as _f: _f.write(json.dumps({"event": "exit", "run_id": RUN_ID, "ts": now(), "status": status, "reason": ABORT["reason"]}) + "\n")
atexit.register(_atexit_archive)
if _remain < ITEM_EST_UPPER_S: fail("[队275 R2-9 修] 预算闸自检：物理余量 %.0f s＜项估时上限 %d s（src=%s）＝跑不完·受阻存档 0 点火（0 自退自跑半截）" % (_remain, ITEM_EST_UPPER_S, HD_SRC))   # [队275 R2-9 修] 唯一余量类硬门
_WD_STOP = threading.Event()
def _deadline_watchdog():   # [队175 F6b] 15 s 一检·越帽→fail-loud 日志＋interrupt_main（非零退出→受阻存档）
    while not _WD_STOP.wait(15):
        if wall() > WALL_CAP:   # [队275 R2-9 修] 仅 wall 上限（开机窗硬帽分支移除·点火后跑完为止）
            ABORT["reason"] = "预算闸 watchdog：wall>%ss（受阻存档）" % WALL_CAP
            log("[fail-loud]", ABORT["reason"]); _thread.interrupt_main(); return
threading.Thread(target=_deadline_watchdog, daemon=True).start()
log("预算闸自检", "HARD_DEADLINE=%s src=%s remain=%.0fs wall_cap=%ss disk_b=%d%s" % (HARD_DEADLINE, HD_SRC, _remain, WALL_CAP, disk_now(), ("｜" + "干跑档·非读数") if DRY else ""))
PIN_FILES = {"runner": os.path.abspath(__file__), "prereg_md": os.path.join(PREREG_DIR, _PREREG_NAME),
             "cell_alpha.py": PRESTRC + "/cell_alpha.py", "es_cell.py": PRESTRC + "/es_cell.py",
             "model.safetensors": BASE_DIR + "/model.safetensors", "smoke_prereg_data": SMOKE_PREREG,
             "data_split.json": PREREG_DIR + "/data_split.json", "nl_probes.json": PREREG_DIR + "/nl_probes.json",
             "prompt_lines.json": PREREG_DIR + "/prompt_lines.json"}
pin_t0 = {k: sha_file(v) for k, v in PIN_FILES.items()}
if pin_t0["prereg_md"][:16] != EXPECTED_PINS["prereg_md"]: fail("预注册件指纹漂移")
if pin_t0["model.safetensors"][:16] != EXPECTED_PINS["model.safetensors"]: fail("底座指纹漂移")
if pin_t0["cell_alpha.py"][:16] != "a567c77d8eea50ec" or pin_t0["es_cell.py"][:16] != "82f4fa78ea567fea": fail("预置件指纹漂移")
if os.path.getmtime(PIN_FILES["prereg_md"]) >= T_START: fail("预注册件 mtime 硬序")
smoke = json.load(open(SMOKE_PREREG, encoding="utf-8"))
split = json.load(open(PREREG_DIR + "/data_split.json", encoding="utf-8"))
probes = json.load(open(PREREG_DIR + "/nl_probes.json", encoding="utf-8"))["probes"]
PL = json.load(open(PREREG_DIR + "/prompt_lines.json", encoding="utf-8"))
if hashlib.sha256("\n".join(split["train_text"]).encode()).hexdigest() != split["train_text_sha256"]: fail("训练文本集 sha 不合")
N_PROBES = len(probes)
if N_PROBES != PROFILE.get("n_probes", 50) or len(SEEDS) != PROFILE.get("n_seeds", 40): fail("③值面缺位核：探针/种子数")
ARMS = ["A0", "A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "NL-A", "NL-B", "NL-C"]
value_check = {"arms": ARMS, "n_arms": len(ARMS), "seeds": SEEDS, "S": S, "S_EXT": S_EXT, "R": R, "eps": EPS, "lr": LR,
               "optimizer_state_rule": split["optimizer_state_rule"], "train_text_sha256": split["train_text_sha256"],
               "nl_probes_N": len(probes), "criterion_source": "预注册件 §四（%s·%s）" % (_PREREG_NAME, EXPECTED_PINS["prereg_md"]),
               "outputs": ["run_summary.json", "readings_D.csv", "readings_H.csv", "nl_readings.json", "numerics_tau.json", "determinism_check.json",
                           "pin_conservation_log.json", "budget_log.json", "data_split.json", "run_log.txt", "stats.json", "a55 pt x2", "watchdog_verify_record.json（§六 挂装核验记录·跑前硬门〔队175 F9〕）",
                           "tau_num_decomposition.json", "seed_training_variance.json", "smoke_anchor_s3.json", "stats.json 键块 J_CELL_1／J1_prime_per_seed_probe（[队258 R2-7]）"]}
if value_check["n_arms"] != 13: fail("臂数")
# [队175 F3·D1] pin 日志 append-only（原覆盖式 dump→重跑/PART2 抹去前次 t0）·每次 start 追加一条 attempt·t1 由 pin_t1_check 回填
PCL_PATH = os.path.join(OUT, "pin_conservation_log.json")
_old = json.load(open(PCL_PATH, encoding="utf-8")) if os.path.exists(PCL_PATH) else {}
pcl = {"schema": "v2-append-only(队175 F3)", "attempts": _old.get("attempts", []), "legacy_v1": {k: _old[k] for k in ("t0", "t0_ts", "value_check") if k in _old}}
ATTEMPT_NO = len(pcl["attempts"]) + 1
pcl["attempts"].append({"attempt_no": ATTEMPT_NO, "run_id": RUN_ID, "t0": pin_t0, "t0_ts": now(), "value_check": value_check, "restart_auth": RESTART_AUTH or None, "dryrun": DRY})
json.dump(pcl, open(PCL_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
dump(value_check, "data_split.json")
_PIN_T1_DONE = [False]
def pin_t1_check(reason):
    """t1 指纹守恒核（①）·幂等·任何出口必落盘；返回 {"t1","conserved","base_drift_identical"}"""
    pin_t1 = {k: sha_file(v) for k, v in PIN_FILES.items()}
    conserved = (pin_t1 == pin_t0); base_ok = (pin_t1["model.safetensors"] == pin_t0["model.safetensors"])
    if not _PIN_T1_DONE[0]:
        _PIN_T1_DONE[0] = True
        pcl["attempts"][-1].update({"t1": pin_t1, "t1_ts": now(), "conserved": conserved, "base_drift_identical": base_ok, "t1_reason": reason})
        json.dump(pcl, open(PCL_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
        log("pin t1 守恒核", "conserved=%s base_drift_identical=%s reason=%s" % (conserved, base_ok, reason))
    return {"t1": pin_t1, "conserved": conserved, "base_drift_identical": base_ok}
if DRY and os.environ.get("PRCELL_TEST_MUTATE_PIN"):   # 仅干跑验证「任一漂移即停」·生产 profile（DRY=False）不可达
    def _mutate():
        time.sleep(float(os.environ.get("PRCELL_TEST_MUTATE_AT", "10"))); _p = PIN_FILES[os.environ["PRCELL_TEST_MUTATE_PIN"]]   # [队181] 延时可配（仅干跑·机器变快时固定 10 s 晚于跑毕＝测试空转）
        open(_p, "ab").write(b"\n# dryrun-drift-test\n"); log("DRY-TEST 钉定件人为漂移", _p)
    threading.Thread(target=_mutate, daemon=True).start()
if DRY and os.environ.get("PRCELL_TEST_INTERRUPT_AT"):   # 仅干跑验证「看门狗 interrupt_main→非零退出→受阻存档」通路·生产不可达
    def _intr():
        time.sleep(float(os.environ["PRCELL_TEST_INTERRUPT_AT"])); log("DRY-TEST interrupt_main 注入"); _thread.interrupt_main()
    threading.Thread(target=_intr, daemon=True).start()
# [队175 F9] 预注册 §六「核验记录落盘后方可点火」→跑前硬门；干跑档＝占位件（非核验记录）
_wdp = os.path.join(HERE, "watchdog_verify.json")
if PROFILE.get("require_watchdog_verify", True):
    if not (os.path.exists(_wdp) and json.load(open(_wdp, encoding="utf-8")).get("ok") is True): fail("watchdog 挂装核验记录缺位/未达（%s）·0 点火" % _wdp)
    shutil.copyfile(_wdp, os.path.join(OUT, "watchdog_verify_record.json"))
else:
    dump({"applicable": False, "ok": None, "reason": "干跑档·CPU 域 0 机面 0 watchdog 挂装·出口件 13 的干跑占位（非核验记录·不作挂装证据）"}, "watchdog_verify_record.json")

# ---------- 精度/确定性口径 ----------
torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False; torch.backends.cudnn.benchmark = False
if DEV_DEVICE == "cuda" and not torch.cuda.is_available(): fail("cuda unavailable")
dev = DEV_DEVICE
sys.path.insert(0, PRESTRC); sys.path.insert(0, M152_DIR)
import cell_alpha as ca
import run_mvp152 as m152
from transformers import AutoTokenizer, AutoModelForCausalLM
if PROFILE.get("tokenizer_stub"):   # [队175 F0] 仅干跑 profile·桩分词器（确定性词哈希·非真实分词器）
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
BASE_KEYS = sorted(dict(model.named_buffers()).keys())
det_mode = "strict"
try:
    torch.use_deterministic_algorithms(True)
    LIN.weight.requires_grad_(True)
    with torch.no_grad(): pass
    ids_t = tok("probe", return_tensors="pt").input_ids.to(dev)
    out = model(input_ids=ids_t).logits; out.sum().backward(); LIN.weight.grad = None; LIN.weight.requires_grad_(False)
except Exception as e:
    if not DRY: fail("[队258 R2-1] 确定性 strict 不支持（%s: %s）→fail-loud 0 续跑" % (type(e).__name__, e))
    torch.use_deterministic_algorithms(True, warn_only=True); det_mode = "warn_only(" + type(e).__name__ + ")"; log("det_mode", det_mode, "｜干跑档降级登记·生产径＝fail-loud")

# ---------- M1 fp64 缓存 ----------
model64 = copy.deepcopy(model).double()
for p in model64.parameters(): p.requires_grad_(False)
lin64 = dict(model64.named_modules())[LNAME]
norm64 = model64.model.norm; lmw64 = model64.get_output_embeddings().weight.detach()
layer64 = model64.model.layers[NL - 1]
Wbase_top = lin64.weight.detach()[0:8].clone()
CACHE = {}
def enc(s): return tok(s, truncation=True, max_length=TRUNC, return_tensors="pt").input_ids
def cache_seq(key, text):
    ids = enc(text).to(dev); cap = {}
    h1 = lin64.register_forward_hook(lambda m, i, o: cap.__setitem__("x", i[0].detach()[0]))
    h2 = layer64.register_forward_hook(lambda m, i, o: cap.__setitem__("hfin", (o[0] if isinstance(o, tuple) else o).detach()[0]))
    with torch.no_grad(): out = model64(input_ids=ids)
    h1.remove(); h2.remove()
    y = F.linear(cap["x"], lin64.weight.detach())
    CACHE[key] = {"ids": ids[0].cpu(), "x": cap["x"], "y": y, "hpre": cap["hfin"] - y, "T": int(ids.shape[1])}
    with torch.no_grad(): rec = lmw64 @ norm64(cap["hfin"][-1])
    CACHE[key]["recon_err"] = float((rec - out.logits[0, -1].double()).abs().max())
    return CACHE[key]
def logits_last(Wtop, c):   # Wtop [B,8,3072] fp64 → [B,V]
    B = Wtop.shape[0]
    yt = torch.einsum("bij,tj->bti", Wtop, c["x"][-1:])
    h = c["hpre"][-1][None] + torch.cat([yt[:, 0], c["y"][-1, 8:][None].expand(B, -1)], dim=1)
    return norm64(h) @ lmw64.T
def dist(p): return F.softmax(p.double(), dim=-1)
def js64(p, q):
    p = p.clamp_min(1e-300); q = q.clamp_min(1e-300); m = 0.5 * (p + q)
    kl = lambda a, b: (a * (a / b).log()).sum(-1)
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)
def assign_default(k1="1", k2="2"): return [(k1, i % 4) if i < 4 else (k2, i % 4) for i in range(8)]
def Wtop_of(S_, C_, assign):
    return torch.stack([S_[assign[i][0]][assign[i][1]] * C_[assign[i][0]] for i in range(8)])
def perturbed_states(S_, C_, assign, u):
    """返回 9 个 Wtop：joint ＋ 8 个单成员·eps 相对扰动（承冒烟档形制）"""
    Sj = {k: v.clone() for k, v in S_.items()}
    for i in range(8): Sj[assign[i][0]][assign[i][1]] = Sj[assign[i][0]][assign[i][1]] * (1 + EPS * float(u[i]))
    Ws = [Wtop_of(Sj, C_, assign)]
    for i in range(8):
        Si = {k: v.clone() for k, v in S_.items()}; Si[assign[i][0]][assign[i][1]] = Si[assign[i][0]][assign[i][1]] * (1 + EPS * float(u[i]))
        Ws.append(Wtop_of(Si, C_, assign))
    return torch.stack(Ws)
def D_model(S_, C_, assign, u, ckey="dev0"):
    c = CACHE[ckey]; L = logits_last(perturbed_states(S_, C_, assign, u), c)
    d0 = dist(logits_last(Wtop_of(S_, C_, assign)[None], c)[0])
    Rr = js64(dist(L), d0)
    return float(Rr[0] - Rr[1:].sum()), [float(x) for x in Rr]
def D_linear(S_, C_, assign, u, x):
    Ws = perturbed_states(S_, C_, assign, u)
    o = F.softmax((Ws @ x).double(), -1); o_base = F.softmax((Wtop_of(S_, C_, assign) @ x).double(), -1); r = js64(o, o_base)   # [队175 F10]
    return float(r[0] - r[1:].sum()), [float(x) for x in r]   # [队175 F10] 原版以 joint 态（o[0]）为参照且返回 r.sum()＝Σ8 项 JS(单成员‖joint)·非预注册 D 定义→改为 base 参照·joint−Σ单成员（与 D_model／numpy 孪生同口径）
def D_batch(S_, C_, assigns, u, ckey="dev0", blk=200):
    """R 个置换的 D 分块批量算（每置换 10 行＝未扰动参照＋joint＋8 单成员）·同一 fp64 重算径"""
    c = CACHE[ckey]; res = []
    for b in range(0, len(assigns), blk):
        A_ = assigns[b:b + blk]; Rn = len(A_)
        Ws = torch.stack([torch.cat([Wtop_of(S_, C_, a)[None], perturbed_states(S_, C_, a, u)]) for a in A_])   # [R,10,8,3072]
        yt = (Ws @ c["x"][-1]).reshape(Rn * 10, 8)
        h = c["hpre"][-1][None] + torch.cat([yt, c["y"][-1, 8:][None].expand(Rn * 10, -1)], 1)
        nh = norm64(h); out = torch.empty(Rn * 10, lmw64.shape[0], dtype=torch.float64, device=dev)
        for i in range(0, Rn * 10, 256): out[i:i + 256] = nh[i:i + 256] @ lmw64.T
        P = F.softmax(out, -1).reshape(Rn, 10, -1)
        Rr = js64(P[:, 1:], P[:, 0:1])            # [R,9]
        res += (Rr[:, 0] - Rr[:, 1:].sum(1)).tolist()
        del Ws, yt, h, nh, out, P
    return res
def H_batch(S_, C_, assigns, ckeys):
    Rn = len(assigns)
    res = []
    for b in range(0, Rn, 500):
      A_ = assigns[b:b + 500]
      Ws = torch.stack([Wtop_of(S_, C_, a) for a in A_])   # [R,8,3072]
      acts = []
      for grp in (0, 4):
        a = []
        for k in ckeys:
            y = torch.einsum("rij,tj->rit", Ws[:, grp:grp + 4], CACHE[k]["x"]); a.append(y.abs().mean((1, 2)))
        acts.append(torch.stack(a, 1))       # [R,len(ckeys)]
      A = torch.cat(acts, 1)                   # [R,16]
      th = A.sort(dim=1).values[:, 7:9].mean(1, keepdim=True)   # 16 值中位数＝排序法（torch.median 无确定性实现·attempt11）
      fr = (A.reshape(len(A_), 2, -1) > th[:, None]).double().mean(2)   # [R,2]
      Hs = -(fr.clamp_min(1e-300) * fr.clamp_min(1e-300).log()).sum(1)
      res += Hs.tolist()
    return res
def H_of(S_, C_, assign, ckeys):
    acts = []
    for cid in sorted(S_.keys()):
        a = []
        for k in ckeys:
            Wk = torch.stack([S_[cid][j] * C_[cid] for j in range(4)]); a.append(float((Wk @ CACHE[k]["x"].T).abs().mean()))
        acts.append(a)
    th = float(np.median(np.array(acts).ravel())); fr = [float(np.mean(np.array(a) > th)) for a in acts]
    return -sum(f * math.log(f) for f in fr if f > 0), fr, th
DEV = ["dev%d" % i for i in range(8)]
for i, t in enumerate(smoke["data"]["eval_set_x8"]): cache_seq("dev%d" % i, t)
recon_max = max(CACHE[k]["recon_err"] for k in CACHE)
log("cache dev done recon_max_abs=%.3e" % recon_max)
if recon_max > 1e-6: fail("fp64 重建核失配 %.3e" % recon_max)
def ce_top(Wtop, ckey):
    c = CACHE[ckey]; h = c["hpre"] + torch.cat([c["x"] @ Wtop.T, c["y"][:, 8:]], dim=1)
    lg = norm64(h) @ lmw64.T; ids = c["ids"].to(dev)
    return float(F.cross_entropy(lg[:-1], ids[1:])), lg
def nll_top(Wtop, ckey):
    c = CACHE[ckey]; h = c["hpre"] + torch.cat([c["x"] @ Wtop.T, c["y"][:, 8:]], dim=1)
    lg = norm64(h) @ lmw64.T; ids = c["ids"].to(dev)
    lp = F.log_softmax(lg[:-1].double(), -1).gather(-1, ids[1:, None]).squeeze(-1)
    return float(-lp.mean())

# ---------- 训练面（fp32·承冒烟档 FoldedHolder·A8 假挂载子类） ----------
PCTX = {"cell_structure": {"membrane_keys_whitelist": WHITELIST}}
registry = None   # 多 seed 多臂重注册→每臂独立态·append-only 登记面改由 run_summary/per_seed.json 承载（attempt6 教训·0 覆盖）
ledgers = {}
class ShamHolder(m152.FoldedHolder):
    def _fold_forward(self, x):
        W = self.lin.weight
        if self.folded:
            rows = [(self.cells[c]["step"] * self.pulse_gain).unsqueeze(1) * self.cells[c]["carrier"].unsqueeze(0) for c in (6, 7)]
            with torch.no_grad(): Weff = W.detach().clone()
            return F.linear(x, Weff, self.lin.bias) if False else F.linear(x, torch.cat([W.detach()[0:8] + torch.cat(rows, 0), W.detach()[8:]], 0), self.lin.bias)
        return F.linear(x, W, self.lin.bias)
SEEN_ADDED = set()   # [队175 F7] KEYMIX 核累计面（原版于 NL 段 fresh_state 删 buffer 后才核→恒空集＝空转）
def fresh_state():
    for p in model.parameters(): p.requires_grad_(False)
    LIN._forward_hooks.clear(); LIN._backward_hooks.clear(); LIN._forward_pre_hooks.clear()   # torch 2.7 无 _full_backward_hooks 槽（attempt1 教训）
    for n in list(dict(model.named_buffers()).keys()):
        if n.startswith("habit_cell_"): SEEN_ADDED.add(n); del model._buffers[n]
    LIN.forward = torch.nn.Linear.forward.__get__(LIN)
_NOISE_CACHE = {}   # [队258 R2-1] 按 seed 一次生成并缓存·A1／A8 同 seed 取同一张量对象（0 依赖各臂抽样次序）
def step_noise(seed):
    if seed not in _NOISE_CACHE:
        _NOISE_CACHE[seed] = torch.randn(2, 4, generator=torch.Generator(device="cpu").manual_seed(seed), dtype=torch.float64)   # fp64 正态·[束,成员]
    return _NOISE_CACHE[seed]
NOISE_OBJ_SEEN = {"A1": {}, "A8": {}}
def inject_step_noise(h, kind, seed, cids):   # [队258 R2-1] s_init = 1 + σ_init·g（仅 step·carrier 0 触＝成员行均值）
    g = step_noise(seed)
    with torch.no_grad():
        for j, cid in enumerate(cids): h.cells[cid]["step"].copy_((1.0 + SIGMA_INIT * g[j]).to(h.cells[cid]["step"].dtype).to(h.cells[cid]["step"].device))
    NOISE_OBJ_SEEN[kind][seed] = id(g)
def train_tensor_digest(st):   # [队258 §五.5] 训练张量＝step 全 8 值＋carrier 逐成员行全 8 行（0 含未训练底座行）·终态转 fp64 后 sha16
    ks = sorted(st[0], key=int); step8 = torch.cat([st[0][k] for k in ks]).double().cpu(); car8 = torch.cat([st[1][k][None].expand(4, -1) for k in ks]).double().cpu()
    return hashlib.sha256(step8.numpy().tobytes() + car8.numpy().tobytes()).hexdigest()[:16]
def train_arm(kind, seed, steps):
    fresh_state(); torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
    # [队175 F5·D10 定位] seed 注入点＝此处＋uvec(seed+7)／A4(seed+11)／A3 random.Random(seed+99)。训练路径 0 消费全局 RNG（carrier＝成员行均值·step＝全 1·train_ids 单批定长·model.eval 无 dropout·SGD 无动量）→训练终值与 seed 无关·D 面 seed 变异仅来自探针向量 u。判据 0 改·如实登记
    h = ShamHolder(model, PCTX, None, {}) if kind == "A8" else m152.FoldedHolder(model, PCTX, None, {})
    h.pristine_backup_rows()
    if kind == "A0":
        LIN.weight.requires_grad_(True); params = [LIN.weight]
    else:
        cids = (6, 7) if kind == "A8" else (1, 2)
        h.register_cell(cids[0], 0, 3); h.register_cell(cids[1], 4, 7); inject_step_noise(h, kind, seed, cids); h.fold(); params = h.trainable()   # [队258 R2-1] 训练开始前步缓冲初值噪声（A0 无 step buffer·不适用）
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
        if st % 25 == 0: budget_check("train"); log("train", kind, seed, st, "loss=%.6f" % losses[-1])
    state = None
    if kind != "A0":
        state = ({str(k): h.cells[k]["step"].detach().double().clone() for k in h.cells if not h.cells[k]["empty"]},
                 {str(k): h.cells[k]["carrier"].detach().double().clone() for k in h.cells if not h.cells[k]["empty"]})
    return h, state, losses, gns
train_ids = torch.cat([enc(t).to(dev) for t in split["train_text"]], dim=1)
log("train_len", int(train_ids.shape[1]))
def uvec(seed): return torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(seed + 7))
U0 = uvec(SEEDS[0])   # [队258 R2-3] 固定探针 u0＝uvec(SEEDS2[0])（主判据 D 读数统一取·全 seed 同一 u）
RNG_REGISTRY = {"seed 注入点": ["步缓冲噪声 torch.Generator(cpu).manual_seed(seed)·randn(2,4) fp64 [队258 R2-1]", "探针 uvec(seed+7)（主判据固定 u0＝uvec(SEEDS2[0])·登记面逐 seed）", "A4 Generator(SEEDS2[0]+11)（R2-3 同取 u0 派生）", "A3 random.Random(seed+99)"], "全局 RNG": "torch.manual_seed(seed)／cuda.manual_seed_all(seed) 调用保留·训练路径 0 消费全局 RNG（model.eval 无 dropout·SGD 无动量·单批定长）"}

# ---------- 主循环 ----------
states = {"A1": {}, "A8": {}}; per_seed = []; Hp0 = Dp0 = None
# PART2 开关读取已上移至台账守卫段（队175 F8）
if PART2:
    per_seed = json.load(open(os.path.join(OUT, "per_seed.json"), encoding="utf-8"))
    pd0 = json.load(open(os.path.join(OUT, "perm_dist_seed0.json"), encoding="utf-8")); Hp0, Dp0 = pd0["H_perm_seed0"], pd0["D_perm_seed0"]
    _, st1_0, _, _ = train_arm("A1", SEEDS[0], S); states["A1"][SEEDS[0]] = st1_0
    _, st8_0, _, _ = train_arm("A8", SEEDS[0], S); states["A8"][SEEDS[0]] = st8_0
    log("PART2 seed0 states retrained")
for k, seed in enumerate(SEEDS if not PART2 else []):
    budget_check("seed"); t0 = time.time()
    h0, _, l0, _ = train_arm("A0", seed, S); h0.restore_pristine_rows()
    ce0 = [ce_top(Wbase_top, kk)[0] for kk in ("dev0", "dev6", "dev7")]
    h1, st1, l1, g1 = train_arm("A1", seed, S); states["A1"][seed] = st1
    a1 = assign_default(); u = U0; u_ps = uvec(seed); c0 = CACHE["dev0"]   # [队258 R2-3] 主判据固定 u0；u_ps＝逐 seed 探针登记面
    _dt = D_model(st1[0], st1[1], a1, u); D_true, ref_true = _dt[0], float(sum(_dt[1][1:])); W_on = Wtop_of(st1[0], st1[1], a1)
    H_true, fr_true, th = H_of(st1[0], st1[1], a1, DEV)
    ce1 = [ce_top(W_on, kk)[0] for kk in ("dev0", "dev6", "dev7")]
    d_base = dist(logits_last(Wbase_top[None], c0)[0])
    js_on_off = float(js64(dist(logits_last(W_on[None], c0)[0]), d_base))
    # A2 卸载＝UNFOLD→行恢复 pristine（buffers-only 训练 0 触底座）→与 base 构造等价·读数如下
    a2 = {"js_unfold_vs_base": float(js64(dist(logits_last(Wbase_top[None], c0)[0]), d_base)), "ce_unfold": ce_top(Wbase_top, "dev0")[0], "ce_on": ce1[0], "ce_base": ce0[0]}
    # A4 伪束（展开态·行独立扰动·L2 归一化×ε）
    gen = torch.Generator(device="cpu").manual_seed(SEEDS[0] + 11)   # [队258 R2-3] A4 伪束 δ 同取 Generator(SEEDS2[0]+11)（与 S/训练态无关·全 seed 同值）
    delta = EPS * F.normalize(torch.randn(8, int(LIN.weight.shape[1]), generator=gen, dtype=torch.float64), dim=1).to(dev)
    gen_ps = torch.Generator(device="cpu").manual_seed(seed + 11); delta_ps = EPS * F.normalize(torch.randn(8, int(LIN.weight.shape[1]), generator=gen_ps, dtype=torch.float64), dim=1).to(dev)   # [队258 R2-3] 登记面（第 1 轮径）   # [队175 F0] 原硬编码 3072＝生产 n_in·改读挂载位 shape（生产值不变）
    rj = float(js64(dist(logits_last((Wbase_top + delta)[None], c0)[0]), d_base))
    ri = sum(float(js64(dist(logits_last((Wbase_top + torch.cat([delta[:i], torch.zeros(1, int(LIN.weight.shape[1]), dtype=torch.float64, device=dev), delta[i + 1:]]))[None], c0)[0]), d_base)) for i in range(8))
    D_pseudo = rj - ri; ref_pseudo = float(ri)
    rj_ps = float(js64(dist(logits_last((Wbase_top + delta_ps)[None], c0)[0]), d_base))
    ri_ps = sum(float(js64(dist(logits_last((Wbase_top + torch.cat([delta_ps[:i], torch.zeros(1, int(LIN.weight.shape[1]), dtype=torch.float64, device=dev), delta_ps[i + 1:]]))[None], c0)[0]), d_base)) for i in range(8))
    D_pseudo_ps = rj_ps - ri_ps
    # A8 假挂载
    h8, st8, l8, g8 = train_arm("A8", seed, S); states["A8"][seed] = st8
    a8 = assign_default("6", "7")
    _ds = D_model(st8[0], st8[1], a8, u); D_sham, ref_sham = _ds[0], float(sum(_ds[1][1:])); W_sh = Wtop_of(st8[0], st8[1], a8)
    D_true_ps = D_model(st1[0], st1[1], a1, u_ps)[0]; D_sham_ps = D_model(st8[0], st8[1], a8, u_ps)[0]   # [队258 R2-3] 登记面
    ce8 = [ce_top(W_sh, kk)[0] for kk in ("dev0", "dev6", "dev7")]
    js_sham = float(js64(dist(logits_last(W_sh[None], c0)[0]), d_base))
    # A3 受限置换（行→束 4/4 × 束内步值 4!）
    rng = random.Random(seed + 99); assigns = []
    for _ in range(R):
        rows = list(range(8)); rng.shuffle(rows); p1 = list(range(4)); rng.shuffle(p1); p2 = list(range(4)); rng.shuffle(p2)
        assign = [None] * 8
        for pos, r in enumerate(rows): assign[r] = ("1", p1[pos]) if pos < 4 else ("2", p2[pos - 4])
        assigns.append(tuple(assign))
    Dp = D_batch(st1[0], st1[1], assigns, u); Hp = H_batch(st1[0], st1[1], assigns, DEV)
    uniq = len(set(Dp))  # 唯一置换数以 D 值去重近似·如实注
    pD = (sum(1 for x in Dp if x >= D_true) + 1) / (R + 1); pH = (sum(1 for x in Hp if x >= H_true) + 1) / (R + 1)
    budget_check("ext")
    _, st1x, l1x, _ = train_arm("A1", seed, S_EXT); _dx = D_model(st1x[0], st1x[1], a1, u); D_true_x, ref_true_x = _dx[0], float(sum(_dx[1][1:]))
    _, st8x, l8x, _ = train_arm("A8", seed, S_EXT); _dy = D_model(st8x[0], st8x[1], a8, u); D_sham_x, ref_sham_x = _dy[0], float(sum(_dy[1][1:]))
    dg1, dg8, dg1x, dg8x = train_tensor_digest(st1), train_tensor_digest(st8), train_tensor_digest(st1x), train_tensor_digest(st8x)   # [队258 §五.5]
    step8_A1 = torch.cat([st1[0][k] for k in sorted(st1[0], key=int)]).double().cpu()
    rec = {"seed": seed, "A0_ce": ce0, "A1_ce": ce1, "A8_ce": ce8, "A1_loss_end": l1[-1], "A8_loss_end": l8[-1], "A0_loss_end": l0[-1],
           "D_true": D_true, "D_sham": D_sham, "D_pseudo": D_pseudo, "D_true_S100": D_true_x, "D_sham_S100": D_sham_x,
           "H_true": H_true, "freq_true": fr_true, "theta_act": th, "p_perm_D": pD, "p_perm_H": pH, "perm_unique_approx": uniq,
           "H_perm_mean": float(np.mean(Hp)), "D_perm_mean": float(np.mean(Dp)), "js_on_off": js_on_off, "js_sham_on_off": js_sham, "A2": a2,
           "grad_norm_A1_end": g1[-1], "grad_norm_A8_end": g8[-1], "sec": round(time.time() - t0, 1),
           "D_true_per_seed_probe": D_true_ps, "D_sham_per_seed_probe": D_sham_ps, "D_pseudo_per_seed_probe": D_pseudo_ps,   # [队258 R2-3] 登记面
           "step8_A1_S30": [float(v) for v in step8_A1], "digest_A1_S30": dg1, "digest_A8_S30": dg8, "digest_A1_S100": dg1x, "digest_A8_S100": dg8x, "noise_obj_id_A1": NOISE_OBJ_SEEN["A1"][seed], "noise_obj_id_A8": NOISE_OBJ_SEEN["A8"][seed],   # [队258 §五.5]
           "A1_Wtop_sha16": hashlib.sha256(W_on.cpu().numpy().tobytes()).hexdigest()[:16],   # [队175 F5] 训练态指纹（seed 无关性直证面）
           "D_ref_scale": {"A1": ref_true, "A8_sham": ref_sham, "A4_pseudo": ref_pseudo, "A1_S100": ref_true_x, "A8_S100": ref_sham_x}}   # [队175 F4] Σ单成员 JS 项＝相对残差参考尺度
    per_seed.append(rec); log("seed done", json.dumps(rec, default=float))
    if k == 0: Hp0, Dp0 = Hp, Dp
if not PART2: dump({"H_perm_seed0": Hp0, "D_perm_seed0": Dp0}, "perm_dist_seed0.json")
# ---------- [队258 §五.5] 训练方差注入直证核（任一不达＝fail-loud 停·0 续跑）----------
_stv_t0 = time.time()
def _stv_check(tag, get):
    digs = [get(r) for r in per_seed]; n_distinct = len(set(digs)); ids_ok = all(r["noise_obj_id_A1"] == r["noise_obj_id_A8"] for r in per_seed)
    steps = {}
    return {"n": len(digs), "digest_distinct": n_distinct, "digest_all_distinct": n_distinct == len(digs), "noise_object_shared_A1_A8": ids_ok, "digests": digs}
_dS30 = _stv_check("A1_S30", lambda r: r["digest_A1_S30"]); _dS100 = _stv_check("A1_S100", lambda r: r["digest_A1_S100"])
_dA8 = {"n": len(per_seed), "digest_distinct": len(set(r["digest_A8_S30"] for r in per_seed)), "digests": [r["digest_A8_S30"] for r in per_seed]}
STV = {"design": "[队258 §五.5] 训练方差注入直证核·digest 口径＝step 全 8 值＋carrier 逐成员行全 8 行终态转 fp64 后 sha256[:16]（train_tensor_digest）·量级核＝‖Δstep‖₂/‖step‖₂",
       "A1_S30": _dS30, "A1_S100": _dS100, "A8_S30": _dA8, "sigma_init": SIGMA_INIT, "magnitude_gate": 1e-6,
       "step8_relative_distance": {"definition": "‖step_k−step_j‖₂/‖step_j‖₂（A1 S=30 终态 step 向量 8 值·逐对）", "min_to_seed0": None, "pairwise_min": None}}
_S8 = torch.stack([torch.tensor(r["step8_A1_S30"], dtype=torch.float64) for r in per_seed]); _rel = []
for _i in range(len(_S8)):
    for _j in range(len(_S8)):
        if _i != _j: _rel.append(float((_S8[_i] - _S8[_j]).norm() / _S8[_j].norm()))
STV["step8_relative_distance"]["pairwise_min"] = min(_rel); STV["step8_relative_distance"]["min_to_seed0"] = min(float((_S8[_i] - _S8[0]).norm() / _S8[0].norm()) for _i in range(1, len(_S8))) if len(_S8) > 1 else None
STV["magnitude_pass_gt_1e-6"] = bool(STV["step8_relative_distance"]["pairwise_min"] > STV["magnitude_gate"]); STV["all_pass"] = bool(_dS30["digest_all_distinct"] and _dS100["digest_all_distinct"] and _dS30["noise_object_shared_A1_A8"] and STV["magnitude_pass_gt_1e-6"])
dump(STV, "seed_training_variance.json"); log("§五.5 训练方差注入直证核", json.dumps({k: STV[k] for k in ("all_pass", "magnitude_pass_gt_1e-6")} | {"pairwise_min": STV["step8_relative_distance"]["pairwise_min"], "distinct": _dS30["digest_distinct"]}))
if not STV["all_pass"]: fail("[队258 §五.5] 训练方差注入直证核未达（seed 未成为独立训练随机源或实现不可复现）→R2-1 失效·fail-loud 停·0 续跑")
dump(STV, "seed_training_variance.json")
with open(os.path.join(OUT, "readings_D.csv"), "w", encoding="utf-8") as f:
    # [队175 F4·D10 附观察定位] 原列 p_perm_D／H_true＝A1 真束绑定的受限置换（A3·预注册 §2.3／§四 J3′）单值·被重复写入五臂行→「同 seed 五臂同值」系列表形制歧义（置换检验本身 0 缺陷·仅 A1 臂有定义）→列名钉臂·非 A1 行留空；并补预注册 §2.2 要求的相对残差列 rel_resid＝|D|/Σ单成员 JS 项（参考尺度席侧自择）
    f.write("arm,seed,D_float64,rel_resid,H_true_A1,p_perm_D_A1_true_binding\n")
    for r in per_seed:
        for arm, key in (("A1", "D_true"), ("A8_sham", "D_sham"), ("A4_pseudo", "D_pseudo"), ("A1_S100", "D_true_S100"), ("A8_S100", "D_sham_S100")):
            f.write("%s,%d,%.17g,%.6g,%.17g,%s\n" % (arm, r["seed"], r[key], abs(r[key]) / r["D_ref_scale"][arm], r["H_true"], ("%.5f" % r["p_perm_D"]) if arm == "A1" else ""))
with open(os.path.join(OUT, "readings_H.csv"), "w", encoding="utf-8") as f:
    f.write("seed,H_true,freq_C1,freq_C2,theta_act,H_perm_mean,p_perm_H,R\n")
    for r in per_seed: f.write("%d,%.17g,%.6f,%.6f,%.17g,%.17g,%.5f,%d\n" % (r["seed"], r["H_true"], r["freq_true"][0], r["freq_true"][1], r["theta_act"], r["H_perm_mean"], r["p_perm_H"], R))
if not PART2: dump(per_seed, "per_seed.json")

# ---------- A5 / A6 / A7 / A9 ----------
# [队175 F1·D6 崩点根因] attempt13/14 rotary「tensor a (16) vs b (128)」＝本段以 1-D input_ids（CACHE[...]["ids"]＝[T]）前向→transformers 5.x 按 (*shape[:-1], -1, head_dim) 拆头维错位（q 尾维＝头数·cos 尾维＝head_dim）·与 SDPA 开关／no_grad 径无关（CPU tiny 复现同形 (4) vs (16)·开 SDPA 开关后同报）→修＝升维 [1,T]。原 L341 SDPA 改径保留（0 影响·如实注其非成因）
torch.backends.cuda.enable_flash_sdp(False); torch.backends.cuda.enable_mem_efficient_sdp(False)
_ids5 = CACHE["dev0"]["ids"].to(dev)[None]   # [1,T]·2-D
fresh_state(); h5 = m152.FoldedHolder(model, PCTX, None, {}); h5.pristine_backup_rows(); h5.register_cell(3, None, None, empty=True)
la = model(input_ids=_ids5).logits.detach().clone()
# [队175 F1b·潜在次生崩点] 原 normal_(generator=CPU Generator) 作用于 cuda 张量→torch 报「Expected a 'cuda' device type for generator but found 'cpu'」（静态定位·CUDA 分支本窗不可机证）→改 CPU 生成后 copy_（两域同径）
_b3 = model.get_buffer("habit_cell_carrier_3")
_b3.copy_(torch.randn(_b3.shape, generator=torch.Generator(device="cpu").manual_seed(1)).to(dev)); lb = model(input_ids=_ids5).logits.detach().clone()
A5 = {"logits_bitwise_identical": bool(torch.equal(la, lb)), "R": 0.0 if torch.equal(la, lb) else None,
      "note": "空束 carrier 不连前向→logits 逐位同＝构造性零·与冒烟档同形制（预注册 §2.3「空束 D 读数」＝D≡0）·非独立证据"}
rep = []
for tag in ("rep1", "rep2"):
    budget_check("A6"); h6, st6, _, _ = train_arm("A1", SEEDS[0], S)
    lg6 = ce_top(Wtop_of(st6[0], st6[1], assign_default()), "dev0")[1]
    rep.append({"tag": tag, "D": D_model(st6[0], st6[1], assign_default(), uvec(SEEDS[0]))[0], "Wtop_sha16": hashlib.sha256(Wtop_of(st6[0], st6[1], assign_default()).cpu().numpy().tobytes()).hexdigest()[:16],
                "logits_sha16": hashlib.sha256(lg6.cpu().numpy().tobytes()).hexdigest()[:16]})
A6 = {"repeats": rep, "abs_delta_D": abs(rep[0]["D"] - rep[1]["D"]), "Wtop_digest_equal": rep[0]["Wtop_sha16"] == rep[1]["Wtop_sha16"],
      "note": "M4＝同配置两跑·归约顺序分块扰动位未实现（如实注）·digest 互异＝登记态非停报"}
if not A6["Wtop_digest_equal"]: fail("[队258 §五.5(iii)] 同 seed 重训终态 digest 不一致（seed0 原块 A6）→实现不可复现·R2-1 失效·fail-loud 停·0 续跑")   # [队258 §五.5] 第 2 轮＝同 seed 重复核硬门（第 1 轮登记态规则让位）
st1_0 = states["A1"][SEEDS[0]]; a1 = assign_default(); x_ref = CACHE["dev0"]["x"][-1].clone(); u0 = uvec(SEEDS[0])
Dt = D_linear(st1_0[0], st1_0[1], a1, u0, x_ref)[0]
# [队181 F11·O1] A9 阳性对照重设计（席侧自择·理由如实录＝K1 §一）。队175 实现＝按另一束步值均值等比缩放 carrier→联合态与各单成员态同比例缩放·D 与可加孪生同值（干跑档 A9_detected=false）。
# 根因＝挂载位行读出对「行乘性」扰动一阶可加（输出＝Σ行贡献）→任何行乘性注入都不产生预注册定义（joint−Σ8 单成员）下的非可加性→注入项必须落在仅联合态才出现的位置。
# 重设计＝合成交互项注入对：联合态在挂载位输出端加 Δy = κ·g(u)·ȳ·其中 g(u)=Σ_{i<j} u_i²u_j²（任一单成员态＝仅一个 u_i≠0→g≡0＝「仅联合扰动才出现」的已知非可加成分）·ȳ＝基态 8 行输出均值向量·κ*=10ε。
#   读出径与 D_model 同（perturbed_states→logits_last→JS·base 参照·joint−Σ8 单成员·fp64）＋numpy fp64 独立实现互核。κ=0 臂＝可加对照（须不检出）／κ* 臂＝注入件（须检出）·检出门跑前钉死（修订版 v2 §2.3 A9）。
# [队288 U-13] κ 阶梯重预注册增段（判据源＝总件 [修正·队288] §九·跑前钉死·0 临场改·门数学 0 变）
if not DRY and (PROFILE.get("a9_kappa") is not None or PROFILE.get("a9_gate_mult") is not None or PROFILE.get("a9_ladder") is not None): fail("[队288 U-13] 生产径 κ*/gate_mult/κ 阶梯 0 许 profile 覆写（U-13 跑前钉死·0 临场改）·值面钉定＝总件 [修正·队288] §九")
A9_KAPPA = float(PROFILE.get("a9_kappa", 1.0)); A9_GATE = float(PROFILE.get("a9_gate_mult", 10.0))   # [队288 U-13] κ*＝1.0（候选档·席侧钉定·两读并注呈主控·κ–ε 绑定语义变化披露＝总件 §九）·gate_mult＝10（现行维持·两读并注呈主控·重钉若裁＝编窗时同步常量）
A9_LADDER = list(PROFILE.get("a9_ladder", [1e-4, 1e-3, 1e-2, 1e-1, 1.0]))   # [队288 U-13] 阶梯＝现行四档＋候选档 κ=1.0（五档·U-13 钉定·检出下限登记面·非判据）·外推参照档 κ≈0.177/线性 κ≈0.42＝总件 §九 如实列（非阶梯成员·0 预填读数）
if DRY and os.environ.get("PRCELL_TEST_A9_KAPPA0"): A9_KAPPA = 0.0   # 仅干跑验证「未检出→判死线 fail-loud」通路·生产不可达
if DRY and os.environ.get("PRCELL_TEST_A9_GATE_MULT"): A9_GATE = float(os.environ["PRCELL_TEST_A9_GATE_MULT"])   # [队288] 仅干跑验证门参数化通路·生产不可达
def g_xtalk(u): return 0.5 * (float((u.double() ** 2).sum()) ** 2 - float((u.double() ** 4).sum()))   # ＝Σ_{i<j} u_i²u_j²
def logits_last_dy(Wtop, c, dy):
    """logits_last 变体：仅 batch 0（联合态）的挂载位 8 行输出加 dy[8]·其余逐行同 logits_last"""
    B = Wtop.shape[0]; yt = torch.einsum("bij,tj->bti", Wtop, c["x"][-1:]).clone(); yt[0, 0] = yt[0, 0] + dy
    h = c["hpre"][-1][None] + torch.cat([yt[:, 0], c["y"][-1, 8:][None].expand(B, -1)], dim=1)
    return norm64(h) @ lmw64.T
def D_a9(S_, C_, assign, u, kappa, ckey="dev0"):
    """A9 合成读出（torch fp64·与 D_model 同径）·返回 D／9 项 JS／注入元数据"""
    c = CACHE[ckey]; g = g_xtalk(u); yb = torch.einsum("ij,j->i", Wtop_of(S_, C_, assign), c["x"][-1]); dy = kappa * g * (yb / 8.0)   # ȳ＝A9 基态（训练态·未扰动）8 行输出均值〔修正：首版误取底座行输出 c["y"]→与 numpy 独立实现 43% 失配·对拍定位〕
    L = logits_last_dy(perturbed_states(S_, C_, assign, u), c, dy); d0 = dist(logits_last(Wtop_of(S_, C_, assign)[None], c)[0])
    Rr = js64(dist(L), d0); Lx = logits_last_dy(Wtop_of(S_, C_, assign)[None], c, dy)
    return float(Rr[0] - Rr[1:].sum()), [float(x) for x in Rr], {"g_u": g, "kappa": kappa, "dy_norm": float(dy.norm()), "js_joint": float(Rr[0]),
            "js_single_sum": float(Rr[1:].sum()), "js_xt_only_vs_base": float(js64(dist(Lx)[0], d0))}
def D_a9_np(S_, C_, assign, u, kappa, ckey="dev0"):
    """numpy fp64 独立实现（互核用·0 复用 torch 读出代码）·同径：行输出→[+dy]→RMSNorm（含 transformers 实现内部的 float32 下转·逐段同形）→lm_head→softmax→JS→D"""
    c = CACHE[ckey]; Wt = Wtop_of(S_, C_, assign).cpu().numpy(); x = c["x"][-1].cpu().numpy(); un = u.double().numpy()
    hpre = c["hpre"][-1].cpu().numpy(); y8 = c["y"][-1, 8:].cpu().numpy(); nw = norm64.weight.detach().cpu().numpy(); eps_n = norm64.variance_epsilon; lm = lmw64.cpu().numpy()
    g = 0.5 * (float((un ** 2).sum()) ** 2 - float((un ** 4).sum())); dy = kappa * g * (Wt @ x) / 8.0
    _sm = lambda z: np.exp(z - z.max()) / np.exp(z - z.max()).sum()
    def _js(p, q):
        m = 0.5 * (p + q); return 0.5 * np.sum(p * np.log(p / m)) + 0.5 * np.sum(q * np.log(q / m))
    def _lg(y8v):
        h = (np.concatenate([y8v, y8]) + hpre).astype(np.float32); h = (h * (1.0 / np.sqrt((h ** 2).mean() + eps_n))).astype(np.float64); return (nw * h) @ lm.T
    b = _sm(_lg(Wt @ x)); L = [_sm(_lg((Wt * (1 + EPS * un)[:, None]) @ x + dy))] + [_sm(_lg((Wt * (1 + EPS * np.eye(8)[i] * un[i])[:, None]) @ x)) for i in range(8)]
    r = [_js(z, b) for z in L]; return float(r[0] - sum(r[1:]))
D9add, r9add, m9add = D_a9(st1_0[0], st1_0[1], a1, u0, 0.0); D9int, r9int, m9int = D_a9(st1_0[0], st1_0[1], a1, u0, A9_KAPPA)
D9int_np = D_a9_np(st1_0[0], st1_0[1], a1, u0, A9_KAPPA); D9add_np = D_a9_np(st1_0[0], st1_0[1], a1, u0, 0.0)
A9_LAD = [("%.0e" % kp, D_a9(st1_0[0], st1_0[1], a1, u0, kp)[0]) for kp in A9_LADDER]
def D_a7_ref(S_, C_, assign, u, x):   # [队258 R-PS3] A7 线性读出 fp64 参考实现（numpy longdouble 全程·0 复用 torch 读出代码·归约顺序/算法选择独立）
    Wt = Wtop_of(S_, C_, assign).cpu().numpy().astype(np.longdouble); xx = x.cpu().numpy().astype(np.longdouble); un = u.double().numpy().astype(np.longdouble)
    def _sm(z): e = np.exp(z - z.max()); return e / e.sum()
    def _js(p, q): m = 0.5 * (p + q); return 0.5 * np.sum(p * np.log(p / m)) + 0.5 * np.sum(q * np.log(q / m))
    o0 = _sm(Wt @ xx); r = [_sm((Wt * (1 + EPS * un)[:, None]) @ xx)] + [_sm((Wt * (1 + EPS * np.eye(8, dtype=np.longdouble)[i] * un[i])[:, None]) @ xx) for i in range(8)]
    rr = [_js(z, o0) for z in r]; return float(rr[0] - sum(rr[1:]))
D7ref = D_a7_ref(st1_0[0], st1_0[1], a1, u0, x_ref)
Wt = Wtop_of(st1_0[0], st1_0[1], a1).cpu().numpy(); x = x_ref.cpu().numpy(); un = u0.double().numpy()   # [队258 R-PS3 修] 原 u0.numpy()＝float32→(1+EPS·un) 按 fp32 舍入（因子绝对误差≈6e-8→u 相对误差≈6e-6）＝队225 §六③ 19/20 >1e-6 的候选主因·改取 fp64
def sm(z): e = np.exp(z - z.max()); return e / e.sum()
def jsn(p, q): m = 0.5 * (p + q); return 0.5 * np.sum(p * np.log(p / m)) + 0.5 * np.sum(q * np.log(q / m))
o0 = sm(Wt @ x); D7np = jsn(sm(Wt * (1 + EPS * un)[:, None] @ x), o0) - sum(jsn(sm(Wt * (1 + EPS * np.eye(8)[i] * un[i])[:, None] @ x), o0) for i in range(8))
A7 = {"D_twin_torch_fp64": Dt, "D_twin_numpy_fp64": float(D7np), "D_twin_ref_longdouble": D7ref,
      "rel_diff_torch_vs_numpy": abs(Dt - float(D7np)) / max(abs(Dt), 1e-300), "rel_diff_torch_vs_ref": abs(Dt - D7ref) / max(abs(D7ref), 1e-300), "rel_diff_numpy_vs_ref": abs(float(D7np) - D7ref) / max(abs(D7ref), 1e-300)}   # [队258 R-PS3] 复测记录（登记·R-PS3＝登记面）
_tau = max(abs(Dt), abs(float(D7np)), A6["abs_delta_D"])
_int_ok = bool(D9int >= A9_GATE * _tau); _add_ok = bool(abs(D9add) <= _tau * (1 + 1e-9))
TAU = {"tau_additive_twin_abs_D": abs(Dt), "tau_additive_twin_abs_D_numpy": abs(float(D7np)), "tau_repeat_abs_delta_D": A6["abs_delta_D"],
       "tau_num": _tau, "A9_positive_control_D": D9int, "A9_int_detected": _int_ok, "A9_additive_not_detected": _add_ok, "A9_detected": bool(_int_ok and _add_ok),
       "A9_gate": {"rule": "A9_detected ⇔ D_A9(κ*) ≥ gate_mult·τ_num 且 |D_A9(κ=0)| ≤ τ_num（U-13〔队288〕总件 §九·跑前钉死·0 临场改·判死线条款继承 v2 §四.3/§四.4）", "gate_mult": A9_GATE, "kappa_star": A9_KAPPA, "g_u": m9int["g_u"]},
       "note": "A6 两跑/A7 单态＝点估计·95 分位以现有点集取最大值如实注"}
dump({"A5": A5, "A6": A6, "A7": A7, "A9": {"design": "队181 F11 合成交互项注入对（κ=0 可加臂／κ* 注入臂）·[队288 U-13] κ*=1.0 候选档·阶梯五档登记面（κ–ε 绑定语义变化披露＝总件 §九）", "D_int": D9int, "D_add": D9add, "D_int_numpy": D9int_np, "D_add_numpy": D9add_np,
       "rel_agree_int": abs(D9int - D9int_np) / max(abs(D9int), 1e-300), "terms_int": {"joint": m9int["js_joint"], "single_sum": m9int["js_single_sum"], "xt_only_vs_base": m9int["js_xt_only_vs_base"]}, "g_u": m9int["g_u"], "dy_norm": m9int["dy_norm"],
       "ladder_D登记面": A9_LAD, "gate": TAU["A9_gate"], "detected": TAU["A9_detected"]}, "tau": TAU}, "numerics_tau.json")
# [队181 F11] 预注册 §四.3「A9 阳性对照未检出→D 统计量有效性判死线触发」＋§四.4「A9 触发＝fail-loud 受阻存档出口（另列）」→按原文实现（队175 版仅登记未停·如实注）；未检出即停在 NL 段之前＝卡时节约
if not TAU["A9_detected"]: fail("U-13〔队288〕§四.3/§四.4（v2 判死线继承）A9 阳性对照未检出（D_int=%.6g·门=%.6g·D_add=%.6g·τ_num=%.6g·κ*=%.3g·阶梯=%s）→D 统计量有效性判死线触发·受阻存档出口（另列）·0 续跑" % (D9int, A9_GATE * _tau, D9add, _tau, A9_KAPPA, ["%.0e" % kp for kp in A9_LADDER]))
dump({"A6": A6, "det_mode": det_mode}, "determinism_check.json")
log("A5-A9 done", json.dumps(TAU))

# ---------- [队212 Q1] A5/A6/A7/A9 逐 seed 扩充（n=20·预注册修订件 §二.4 先钉）----------
# seed0 原块（numerics_tau.json·判死线所在）0 变；本块＝登记面：A6 每 seed 两次同配置重训·A7/A9 取主环在册态（S=30）·uvec(seed)
_ps_t0 = time.time(); tau_ps = []
for _seed in SEEDS:
    budget_check("A5A9_ps")
    fresh_state(); _h5 = m152.FoldedHolder(model, PCTX, None, {}); _h5.pristine_backup_rows(); _h5.register_cell(3, None, None, empty=True)
    _la = model(input_ids=_ids5).logits.detach().clone()
    _b3 = model.get_buffer("habit_cell_carrier_3")
    _b3.copy_(torch.randn(_b3.shape, generator=torch.Generator(device="cpu").manual_seed(_seed)).to(dev)); _lb = model(input_ids=_ids5).logits.detach().clone()
    _a5_ident = bool(torch.equal(_la, _lb))
    _rep = []
    for _tag in ("rep1", "rep2"):
        budget_check("A6_ps"); _h6, _st6, _, _ = train_arm("A1", _seed, S)
        _lg6 = ce_top(Wtop_of(_st6[0], _st6[1], assign_default()), "dev0")[1]
        _rep.append({"tag": _tag, "D": D_model(_st6[0], _st6[1], assign_default(), uvec(_seed))[0],
                     "Wtop_sha16": hashlib.sha256(Wtop_of(_st6[0], _st6[1], assign_default()).cpu().numpy().tobytes()).hexdigest()[:16],
                     "logits_sha16": hashlib.sha256(_lg6.cpu().numpy().tobytes()).hexdigest()[:16]})
    _st = states["A1"][_seed]; _u = uvec(_seed)
    _Dt = D_linear(_st[0], _st[1], a1, _u, x_ref)[0]
    _Wt = Wtop_of(_st[0], _st[1], a1).cpu().numpy(); _un = _u.double().numpy()   # [队258 R-PS3 修] fp32→fp64
    _D7ref = D_a7_ref(_st[0], _st[1], a1, _u, x_ref)
    _o0 = sm(_Wt @ x); _D7np = jsn(sm(_Wt * (1 + EPS * _un)[:, None] @ x), _o0) - sum(jsn(sm(_Wt * (1 + EPS * np.eye(8)[i] * _un[i])[:, None] @ x), _o0) for i in range(8))
    _d9a, _, _ = D_a9(_st[0], _st[1], a1, _u, 0.0); _d9i, _, _m9 = D_a9(_st[0], _st[1], a1, _u, A9_KAPPA)
    _add = abs(_rep[0]["D"] - _rep[1]["D"]); _tau = max(abs(_Dt), abs(float(_D7np)), _add)
    tau_ps.append({"seed": _seed, "A5_logits_bitwise_identical": _a5_ident, "A5_R": 0.0 if _a5_ident else None,
                   "A6_abs_delta_D": _add, "A6_Wtop_digest_equal": _rep[0]["Wtop_sha16"] == _rep[1]["Wtop_sha16"], "A6_rep_D": [_rep[0]["D"], _rep[1]["D"]],
                   "A7_D_twin_torch_fp64": _Dt, "A7_D_twin_numpy_fp64": float(_D7np), "A7_D_twin_ref_longdouble": _D7ref, "A7_rel_diff": abs(_Dt - float(_D7np)) / max(abs(_Dt), 1e-300), "A7_rel_diff_torch_vs_ref": abs(_Dt - _D7ref) / max(abs(_D7ref), 1e-300),
                   "A9_D_add_k0": _d9a, "A9_D_int_kstar": _d9i, "A9_g_u": _m9["g_u"], "tau_num_seed": _tau,
                   "A9_int_detected": bool(_d9i >= A9_GATE * _tau), "A9_additive_not_detected": bool(abs(_d9a) <= _tau * (1 + 1e-9))})
    log("A5A9 seed done", _seed, json.dumps(tau_ps[-1], default=float))
if not all(r["A6_Wtop_digest_equal"] for r in tau_ps): fail("[队258 §五.5(iii)] 逐 seed 同 seed 重训终态 digest 不一致·seed=%s" % [r["seed"] for r in tau_ps if not r["A6_Wtop_digest_equal"]])   # [队258 §五.5]
dump({"design": "[队212 Q1] A5/A6/A7/A9 逐 seed（n=%d）·A6 每 seed 两次同配置重训·A7/A9 取主环在册态·uvec(seed)·seed0 原块见 numerics_tau.json（判死线所在·0 变）" % len(tau_ps),
      "n": len(tau_ps), "gate_rule": TAU["A9_gate"]["rule"], "gate_mult": A9_GATE, "kappa_star": A9_KAPPA,
      "A5_ident_all": all(r["A5_logits_bitwise_identical"] for r in tau_ps), "A9_int_detected_seeds": int(sum(r["A9_int_detected"] for r in tau_ps)),
      "A9_additive_not_detected_seeds": int(sum(r["A9_additive_not_detected"] for r in tau_ps)), "per_seed": tau_ps,
      "r_ps3_retest": {"rule": "[队258 R-PS3] 修订件 R2-6：torch fp64 vs fp64 参考实现相对差 ≤1e-6＝复测达（登记·0 入判据）", "seed0_block_rel_diff_torch_vs_ref": A7["rel_diff_torch_vs_ref"], "per_seed_max_rel_diff_torch_vs_ref": max(r["A7_rel_diff_torch_vs_ref"] for r in tau_ps), "per_seed_max_rel_diff_torch_vs_numpy": max(r["A7_rel_diff"] for r in tau_ps), "pass_le_1e-6": bool(A7["rel_diff_torch_vs_ref"] <= 1e-6 and max(r["A7_rel_diff_torch_vs_ref"] for r in tau_ps) <= 1e-6),
                      "pass_conditioned_rev275": bool(_g3c(A7["D_twin_torch_fp64"], A7["D_twin_ref_longdouble"]) and all(_g3c(r["A7_D_twin_torch_fp64"], r["A7_D_twin_ref_longdouble"]) for r in tau_ps)), "rule_rev275": "[队275 G3-修] 量级条件化门（|D_ref|≥1e-8→相对差≤1e-6；否则绝对偏差≤1e-14）·登记·0 入判据·点火门本体＝rps3_precheck_275.py"},
      "note": "登记面·定谳归主控验收位〔A.45〕·[队258 R2-1] seed＝训练随机源（步缓冲初值噪声）·逐 seed 变异＝训练方差＋数值噪声"}, "numerics_tau_per_seed.json")
log("A5-A9 per-seed done", "n=%d wall=%.0fs" % (len(tau_ps), time.time() - _ps_t0))

# ---------- [队258 R2-6] tau_num_decomposition（登记面·τ_num 判据取法 0 改＝seed0 原块）----------
_a7ps = [abs(r["A7_D_twin_torch_fp64"]) for r in tau_ps]; _a6ps = [r["A6_abs_delta_D"] for r in tau_ps]
_q7, _q6 = float(np.quantile(_a7ps, 0.95)), float(np.quantile(_a6ps, 0.95))
_Dt64 = D_a7_ref(st1_0[0], st1_0[1], a1, u0, x_ref)   # fp64 全链读出对照（模型 fp64 副本缓存 x/hpre/norm/lm_head＋longdouble 参考·训练 dtype 0 改＝如实注）
dump({"criterion_tau_num": TAU["tau_num"], "criterion_form": "0 改＝seed0 原块 max(|A7 torch|,|A7 numpy|,A6|ΔD|)（v2 §四.1(c)·n20 修订件 R-PS2）",
      "seed0_block": {"A7_abs_D_torch": abs(Dt), "A7_abs_D_numpy": abs(float(D7np)), "A6_abs_delta_D": A6["abs_delta_D"]},
      "per_seed_distribution_registration": {"A7_abs_D_q95": _q7, "A6_abs_delta_q95": _q6, "max_of_two_q95": max(_q7, _q6), "n": len(tau_ps), "note": "修订件 R2-6「二者较大者＝τ_num」之分布读法＝登记面（与判据取法 seed0 原块并存·两读呈主控）"},
      "tau_num_fp64": _Dt64, "tau_num_fp64_scope": "读出全链 fp64/longdouble（模型 fp64 副本→norm→lm_head→JS）；训练 dtype 仍 fp32（fp64 训练重算未实现·成本注见 K1）·0 入判据"}, "tau_num_decomposition.json")
# ---------- NL-A/B/C ----------
budget_check("NL")
for i, p in enumerate(probes): cache_seq("nl%02d" % i, p["text"])
pl_tok = {k: len(tok(PL[k]).input_ids) for k in ("PL_ON", "PL_IRR", "PL_SHUF")}
for i in range(N_PROBES):
    for k in ("PL_ON", "PL_IRR", "PL_SHUF"): cache_seq("nl%02d_%s" % (i, k), PL[k] + " " + probes[i]["text"])
st8_0 = states["A8"][SEEDS[0]]
W_on = Wtop_of(st1_0[0], st1_0[1], a1); W_off = Wbase_top; W_sh = Wtop_of(st8_0[0], st8_0[1], assign_default("6", "7"))
W_on_rows = Wtop_of(st1_0[0], st1_0[1], a1)
NLr = {"states_seed": SEEDS[0], "pl_tokens": pl_tok, "PL_IRR_token_match": pl_tok["PL_ON"] == pl_tok["PL_IRR"], "probes": []}
for i, p in enumerate(probes):
    k = "nl%02d" % i; e = {"id": p["id"], "lang": p["lang"], "group": p["group"]}
    for st, W in (("base", W_off), ("cell_off", W_off), ("cell_on", W_on), ("sham", W_sh)): e["nll_" + st] = nll_top(W, k)
    e["dnll_on_off"] = e["nll_cell_on"] - e["nll_cell_off"]; e["dnll_sham_off"] = e["nll_sham"] - e["nll_cell_off"]
    e["js_on_last"] = float(js64(dist(logits_last(W_on[None], CACHE[k])[0]), dist(logits_last(W_off[None], CACHE[k])[0])))
    for cond in ("PL_ON", "PL_IRR", "PL_SHUF"): e["nll_on_" + cond] = nll_top(W_on, "%s_%s" % (k, cond)); e["nll_off_" + cond] = nll_top(W_off, "%s_%s" % (k, cond))
    Wa1 = W_on_rows.clone(); Wa1[0:4] = 0; Wa2 = W_on_rows.clone(); Wa2[4:8] = 0
    e["nll_ablate1"] = nll_top(Wa1, k); e["nll_ablate2"] = nll_top(Wa2, k)
    e["nll_swap"] = nll_top(torch.cat([W_on_rows[4:8], W_on_rows[0:4]]), k)
    e["nll_clamp"] = nll_top(torch.cat([st1_0[1]["1"][None].expand(4, -1), st1_0[1]["2"][None].expand(4, -1)]), k)
    NLr["probes"].append(e)
dump(NLr, "nl_readings.json")
def greedy():
    ids = [CACHE["nl%02d" % i]["ids"] for i in range(N_PROBES)]; L = max(x.shape[0] for x in ids); pad = tok.pad_token_id
    inp = torch.full((N_PROBES, L), pad, dtype=torch.long); att = torch.zeros((N_PROBES, L), dtype=torch.long)
    for i, x in enumerate(ids): inp[i, L - x.shape[0]:] = x; att[i, L - x.shape[0]:] = 1
    with torch.no_grad(): out = model.generate(input_ids=inp.to(dev), attention_mask=att.to(dev), max_new_tokens=32, do_sample=False, pad_token_id=pad)
    return [tok.decode(o, skip_special_tokens=True) for o in out]
gen = {}
fresh_state(); gen["base"] = greedy()
def mount(kind, st, cids):
    fresh_state()
    h = ShamHolder(model, PCTX, None, {}) if kind == "A8" else m152.FoldedHolder(model, PCTX, None, {})
    h.pristine_backup_rows(); h.register_cell(cids[0], 0, 3); h.register_cell(cids[1], 4, 7)
    with torch.no_grad():
        for cid in cids: h.cells[cid]["step"].copy_(st[0][str(cid)].float().to(dev)); h.cells[cid]["carrier"].copy_(st[1][str(cid)].float().to(dev))
    h.fold(); return h
h = mount("A1", st1_0, (1, 2)); gen["cell_on"] = greedy(); h.unfold(); gen["cell_off"] = greedy()
mount("A8", st8_0, (6, 7)); gen["sham"] = greedy()
chg = {k: sum(a != b for a, b in zip(gen[x], gen[y])) / float(N_PROBES) for k, x, y in (("on_vs_off", "cell_on", "cell_off"), ("sham_vs_off", "sham", "cell_off"), ("off_vs_base", "cell_off", "base"))}
with open(os.path.join(OUT, "nl_greedy_outputs.json"), "w", encoding="utf-8") as f: json.dump(gen, f, ensure_ascii=False, indent=1)
NLr["greedy_change_rate"] = chg; NLr["greedy_outputs_sha16"] = {k: hashlib.sha256("\n".join(v).encode()).hexdigest()[:16] for k, v in gen.items()}
dump(NLr, "nl_readings.json"); log("NL done", chg)

# ---------- [队212 Q2] NL 族逐 seed 扩充（n=20·预注册修订件 §二.5 先钉）＝nll 面→greedy 面 ----------
_nl_t0 = time.time(); nl_ps = {"design": "[队212 Q2] NL 族逐 seed（n=%d）·每 seed 以其 A1 态为 cell_on／A8 态为 sham·50 探针同集·seed0 原块见 nl_readings.json（0 变）" % len(SEEDS),
                              "probes_N": N_PROBES, "nll_face": [], "greedy_face": [], "greedy_done_seeds": 0}
for _seed in SEEDS:
    budget_check("NL_ps_nll")
    _st = states["A1"][_seed]; _st8 = states["A8"][_seed]; _Won = Wtop_of(_st[0], _st[1], a1); _Wsh = Wtop_of(_st8[0], _st8[1], assign_default("6", "7"))
    _rows = []
    for i, p in enumerate(probes):
        k = "nl%02d" % i; e = {"id": p["id"], "lang": p["lang"], "group": p["group"]}
        for st, W in (("base", W_off), ("cell_off", W_off), ("cell_on", _Won), ("sham", _Wsh)): e["nll_" + st] = nll_top(W, k)
        e["dnll_on_off"] = e["nll_cell_on"] - e["nll_cell_off"]; e["dnll_sham_off"] = e["nll_sham"] - e["nll_cell_off"]
        e["js_on_last"] = float(js64(dist(logits_last(_Won[None], CACHE[k])[0]), dist(logits_last(W_off[None], CACHE[k])[0])))
        for cond in ("PL_ON", "PL_IRR", "PL_SHUF"): e["nll_on_" + cond] = nll_top(_Won, "%s_%s" % (k, cond)); e["nll_off_" + cond] = nll_top(W_off, "%s_%s" % (k, cond))
        _Wa1 = _Won.clone(); _Wa1[0:4] = 0; _Wa2 = _Won.clone(); _Wa2[4:8] = 0
        e["nll_ablate1"] = nll_top(_Wa1, k); e["nll_ablate2"] = nll_top(_Wa2, k)
        e["nll_swap"] = nll_top(torch.cat([_Won[4:8], _Won[0:4]]), k)
        e["nll_clamp"] = nll_top(torch.cat([_st[1]["1"][None].expand(4, -1), _st[1]["2"][None].expand(4, -1)]), k)
        _rows.append(e)
    nl_ps["nll_face"].append({"seed": _seed, "probes": _rows})   # 汇总字段＝统计段后回填（paired() 定义于统计段·NL 段之后·本地微核 10:39 检出）
    dump(nl_ps, "nl_readings_per_seed.json"); log("NL nll-face seed done", _seed)
_gen_ps = {}
for _seed in SEEDS:
    budget_check("NL_ps_greedy")
    fresh_state(); _g = {"base": greedy()}
    _st = states["A1"][_seed]; _h = mount("A1", _st, (1, 2)); _g["cell_on"] = greedy(); _h.unfold(); _g["cell_off"] = greedy()
    mount("A8", states["A8"][_seed], (6, 7)); _g["sham"] = greedy()
    _c = {kk: sum(a_ != b_ for a_, b_ in zip(_g[x_], _g[y_])) / float(N_PROBES) for kk, x_, y_ in (("on_vs_off", "cell_on", "cell_off"), ("sham_vs_off", "sham", "cell_off"), ("off_vs_base", "cell_off", "base"))}
    nl_ps["greedy_face"].append({"seed": _seed, "greedy_change_rate": _c, "greedy_outputs_sha16": {kk: hashlib.sha256("\n".join(v_).encode()).hexdigest()[:16] for kk, v_ in _g.items()}})
    nl_ps["greedy_done_seeds"] = len(nl_ps["greedy_face"]); _gen_ps[str(_seed)] = _g
    dump(nl_ps, "nl_readings_per_seed.json")
    with open(os.path.join(OUT, "nl_greedy_outputs_per_seed.json"), "w", encoding="utf-8") as f: json.dump(_gen_ps, f, ensure_ascii=False, indent=1)
    log("NL greedy-face seed done", _seed, json.dumps(_c))
log("NL per-seed done", "nll=%d greedy=%d wall=%.0fs" % (len(nl_ps["nll_face"]), nl_ps["greedy_done_seeds"], time.time() - _nl_t0))

# ---------- 统计（登记·定谳归主控） ----------
try:
    from scipy import stats as sps; HAS = True
except Exception: HAS = False
def t_sf(t, df):
    """Student-t 上尾概率（数值积分·无 scipy 备径）"""
    if HAS: return float(sps.t.sf(t, df))
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda x: c * (1 + x * x / df) ** (-(df + 1) / 2)
    N = 20000; h = (t + 60.0) / N
    return float(sum((f(t + i * h) if i in (0, N) else (4 if i % 2 else 2) * f(t + i * h)) for i in range(N + 1)) * h / 3)
def t_ppf(q, df):
    if HAS: return float(sps.t.ppf(q, df))
    lo, hi = 0.0, 100.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if 0.5 - t_sf(mid, df) < q: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def binom_ci_upper_legacy_rev278(k, n, alpha=0.05):
    """[修正·队276 U-08] 旧读出径原样保留＝scipy 在位时 proportion_ci(alpha) 位置参数落入 confidence_level（alpha=0.05→5% 置信水平上界·非 95%）·仅供旧键 change_rate_ci95_upper 取值（0 改值）·二分备径比较方向勘正（底本恒收敛到 k/n）＝与 scipy 径同口径"""
    if HAS:
        try: return float(sps.binomtest(k, n).proportion_ci(alpha).high)
        except Exception: pass
    return binom_ci_upper(k, n, alpha)
def binom_ci_upper(k, n, alpha=0.05):
    """Clopper-Pearson 双侧 (1-alpha) 置信区间上界（二分·无 scipy 备径）｜[修正·队276 U-08] scipy 在位径 confidence_level 显式化＝1-alpha（原 proportion_ci(alpha) 位置参数落入 confidence_level＝X11 根因）·与二分备径同口径"""
    if HAS:
        try: return float(sps.binomtest(k, n).proportion_ci(confidence_level=1 - alpha).high)
        except Exception: pass
    def cdf(p): return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))
    lo, hi = k / n, 1.0
    if k == n: return 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if cdf(mid) > alpha / 2: lo = mid   # [修正·队276 U-08] cdf(p) 单调递减·cdf(mid)>alpha/2 ⇒ 根在 mid 之上→lo 上移（底本方向相反＝恒收敛到 k/n·CPU canary 检出）
        else: hi = mid
    return (lo + hi) / 2
n = len(per_seed)   # [队175 F0] 原 hard-code 20
def paired(x):
    x = np.array(x, dtype=float); m = x.mean(); sd = x.std(ddof=1); se = sd / math.sqrt(len(x)); t = m / se if se > 0 else float("inf")
    p = float(2 * t_sf(abs(t), len(x) - 1)); tc = t_ppf(0.975, len(x) - 1); t9 = t_ppf(0.95, len(x) - 1)
    return {"d_eff": float(m / sd) if sd > 0 else float("nan"), "t_paired": float(t), "mean": float(m), "sd": float(sd), "d_paired": float(t), "p_two_sided": p,  "ci95": [float(m - tc * se), float(m + tc * se)], "ci90": [float(m - t9 * se), float(m + t9 * se)]}
J1 = paired([r["D_true"] - r["D_sham"] for r in per_seed]); J1x = paired([r["D_true_S100"] - r["D_sham_S100"] for r in per_seed])
mt, ms, mp = (float(np.mean([r[k] for r in per_seed])) for k in ("D_true", "D_sham", "D_pseudo"))
J1.update({"n": n, "tau_num": TAU["tau_num"], "ci95_lower_gt_tau": bool(J1["ci95"][0] > TAU["tau_num"]), "dir_true_gt_sham": bool(mt > ms), "dir_true_gt_pseudo": bool(mt > mp),
           "raw_means": {"D_true": mt, "D_sham": ms, "D_pseudo": mp}, "scipy": HAS, "S100": J1x,
           "nonpaired_sens": "双样本敏感性登记略（配对为主判）"})
def four_cond(P, mt_, ms_, mp_):   # [队258 R2-10] (a) 以 d_eff 为准（机械判定块一律以新键为准）
    return bool(P["d_eff"] >= 0.8 and P["p_two_sided"] < 0.05 and P["ci95"][0] > TAU["tau_num"] and mt_ > ms_ and mt_ > mp_)
J1["four_conditions_met"] = four_cond(J1, mt, ms, mp)
mtx, msx, mpx = (float(np.mean([r[k] for r in per_seed])) for k in ("D_true_S100", "D_sham_S100", "D_pseudo"))
J1x.update({"n": n, "tau_num": TAU["tau_num"], "ci95_lower_gt_tau": bool(J1x["ci95"][0] > TAU["tau_num"]), "dir_true_gt_sham": bool(mtx > msx), "dir_true_gt_pseudo": bool(mtx > mpx), "raw_means": {"D_true_S100": mtx, "D_sham_S100": msx, "D_pseudo_registered": mpx},
            "four_conditions_met": four_cond(J1x, mtx, msx, mpx)})   # [队258 R2-4] S=100 的 (d) 以登记面 A4 值为 pseudo 参照→可评
J1ps = paired([r["D_true_per_seed_probe"] - r["D_sham_per_seed_probe"] for r in per_seed]); mtp, msp, mpp = (float(np.mean([r[k] for r in per_seed])) for k in ("D_true_per_seed_probe", "D_sham_per_seed_probe", "D_pseudo_per_seed_probe"))
J1ps.update({"n": n, "four_conditions_met": four_cond(J1ps, mtp, msp, mpp), "raw_means": {"D_true": mtp, "D_sham": msp, "D_pseudo": mpp}})
null = np.array([r["js_sham_on_off"] for r in per_seed]); obs = np.array([r["js_on_off"] for r in per_seed]); q95 = float(np.quantile(null, 0.95))
J3 = {"p_perm_D_median": float(np.median([r["p_perm_D"] for r in per_seed])), "p_perm_H_median": float(np.median([r["p_perm_H"] for r in per_seed])),
      "p_perm_D_max": float(max(r["p_perm_D"] for r in per_seed)), "p_perm_H_max": float(max(r["p_perm_H"] for r in per_seed)),
      "H_true_mean": float(np.mean([r["H_true"] for r in per_seed])), "H_perm_mean": float(np.mean([r["H_perm_mean"] for r in per_seed])),
      "collapse_check": {"H_true_zero_seeds": int(sum(1 for r in per_seed if r["H_true"] == 0.0)), "single_bundle_always_on_seeds": int(sum(1 for r in per_seed if 0.0 in r["freq_true"] or 1.0 in r["freq_true"])),
                         "note": "逐束激活率见 readings_H.csv·塌缩/单束常开须排除后方可作机制证据"}}
def holm(pvals, alpha=0.05):
    """[队181 F12·O2] Holm step-down 校正（族内 α）：按 p 升序·第 r 位（0 起）校正 α_r=min(1, α/(m−r))·单调化·reject=p≤α_r"""
    m = len(pvals); order = sorted(range(m), key=lambda i: pvals[i]); adj = [None] * m; prev = 0.0
    for r_, i in enumerate(order): prev = max(prev, min(1.0, alpha / (m - r_))); adj[i] = prev
    return {"m": m, "p": list(pvals), "alpha_adj": adj, "reject": [bool(pvals[i] <= adj[i]) for i in range(m)]}
CN = {"bound_delta": 8, "logit_js_true_mean": float(obs.mean()), "null_sham_q95": q95, "null_A5_R": A5["R"],
      "null_A5_note": "[队181 F13·O3] A5＝构造性零对照（空 carrier 不连前向→logits 逐位同→R≡0）·臂定位＝实现自检·不计入证据强度·CELL-NULL 零分布以 A8 配对为主", "js_exceeds_q95_seeds": int((obs > q95).sum()), "mean_obs_gt_q95": bool(obs.mean() > q95)}
dn = np.array([e["dnll_on_off"] for e in NLr["probes"]]); pdn = paired(dn)
kchg = int(round(chg["on_vs_off"] * N_PROBES)); hi = binom_ci_upper_legacy_rev278(kchg, N_PROBES, 0.05)   # [修正·队276 U-08] 旧键取值径原样（5% 置信水平上界·登记保留）
hi_cp95 = binom_ci_upper(kchg, N_PROBES, 0.05)   # [修正·队276 U-08] 正确 95% CP 上界（双侧 alpha=0.05·confidence_level=0.95）
NLA = {"mean_dnll": pdn["mean"], "median_dnll": float(np.median(dn)), "max_abs_dnll": float(np.abs(dn).max()), "ci90_dnll": pdn["ci90"], "ci95_dnll": pdn["ci95"], "equiv_bound_nat": 0.01,
       "tost_equiv_dnll": bool(-0.01 < pdn["ci90"][0] and pdn["ci90"][1] < 0.01), "change_rate_on_vs_off": chg["on_vs_off"], "change_rate_ci95_upper": hi, "change_lt_5pct": bool(hi < 0.05),
       "change_rate_ci95_upper_cp95_rev278": hi_cp95,   # [修正·队276 U-08] 新键＝proportion_ci(0.95).high（条目表 U-08 行键名）
       "change_rate_ci95_upper_note_rev278": "旧键 change_rate_ci95_upper＝5% 置信水平上界（scipy proportion_ci(alpha) 位置参数落入 confidence_level·X11）·正确 95% CP 上界见 change_rate_ci95_upper_cp95_rev278；旧键保留 0 改值",
       "change_lt_5pct_cp95_rev278": bool(hi_cp95 < 0.05),   # 登记面伴生键（以新键为准的读法·旧键 change_lt_5pct 0 改）
       "base_eq_celloff_outputs": bool(gen["base"] == gen["cell_off"]),
       "subgroup_mean_dnll": {g: float(np.mean([e["dnll_on_off"] for e in NLr["probes"] if e["group"] == g])) for g in ("cell_pos", "cell_neg", "para", "cross", "heldout")},
       "lang_mean_dnll": {l: float(np.mean([e["dnll_on_off"] for e in NLr["probes"] if e["lang"] == l])) for l in ("en", "zh")},
       "NLB_mean_dnll_on_minus_off": {c: float(np.mean([e["nll_on_" + c] - e["nll_off_" + c] for e in NLr["probes"]])) for c in ("PL_ON", "PL_IRR", "PL_SHUF")},
       "NLC_mean_nll": {c: float(np.mean([e["nll_" + c] for e in NLr["probes"]])) for c in ("cell_on", "ablate1", "ablate2", "swap", "clamp")},
       "note": "TOST 等价＝ΔNLL 90% CI 全落 ±0.01 nat 且改变率 95% CI 上界<5%；p>0.05≠无足迹；归因边界见预注册 §2.4"}
stats = {"J1_prime": J1, "J3_prime": J3, "CELL_NULL": CN, "NL_A": NLA, "holm": {"note": "[队181 F12·O2] Holm 机械实现·族成员＝J3′ 两置换 p（p_perm_D／p_perm_H·m=2）＝登记面；预注册 §四.2 文字「Holm·m=3」之族内 CELL-NULL／NL-A 在原件无单一 p 值定义→不入族·本件 0 偷换判据·族定义归修订版 v2 定稿（R11）；定谳＝主控验收位〔A.45〕",
         "family_alpha": 0.05, "median": holm([J3["p_perm_D_median"], J3["p_perm_H_median"]]), "max": holm([J3["p_perm_D_max"], J3["p_perm_H_max"]])},
         "readout_for_adjudication": {"J1_S30": "四条件全达→支持" if J1["four_conditions_met"] else "未获支持", "J1_S100_d": J1x["d_paired"], "J1_S100_ci95": J1x["ci95"],
                                      "A9_detected": TAU["A9_detected"], "NL_A": "TOST 等价成立（须 base≡cell-off 核达）" if (NLA["tost_equiv_dnll"] and NLA["change_lt_5pct"] and NLA["base_eq_celloff_outputs"]) else "登记 ΔNLL CI/改变率/子组"}}
# ---------- [队258 R2-5] J-CELL-1 机械判定块（原文 0 改·仅补计算口径）＋出口三态 ----------
def d_ci_nct(n_, t_obs, conf=0.95):
    """非中心 t 反演：δ_L 使 nct.cdf(t; n−1, δ_L)=0.975·δ_U 使 nct.cdf(t; n−1, δ_U)=0.025·d_CI=[δ_L/√n, δ_U/√n]（power255.py 同式）·未收敛/无根/非有限/根贴括区边＝fail-loud
    [修正·队309·甲读（主控 A.45 钉定·队295 验收轮）] 数值域修订＝①括区 δ∈[−50,50] 改自适应对称扩界（起始 ±50·夹根条件 cdf(lo)>p_≥cdf(hi) 任一不满足即两界×2·上限 |δ|≤1e9）
    ②内点根校验（根须落于括区内部·贴边〔距界≤0.01·承原 49.99 阈〕/无根/未收敛即 fail-loud·保底语义 0 弱化）·取值理由＝δ=d√n·aborted 登记面 |δ|≈303（队299 复算件 73f43a15f3e77ac4）·1e9 余量>6 个数量级且远超任何物理可及效应量；
    CI95 定义（conf=0.95·两界逐位同径）与判据四条件/门值/τ_num/方向/判死线 0 改（乙读「括区属判据段须预注册修订条目披露」未采·列 PI 一行）"""
    from scipy.stats import nct as _nct
    df = n_ - 1; a = (1 - conf) / 2; out = []
    if not (math.isfinite(t_obs) and n_ >= 2): fail("[队258 R2-5] J-CELL-1：t 非有限或 n<2（值面缺位核受阻）")
    for p_ in (1 - a, a):
        lo, hi = -50.0, 50.0
        while _nct.cdf(t_obs, df, lo) <= p_ or _nct.cdf(t_obs, df, hi) > p_:   # [修正·队309] 自适应对称扩界：夹根条件不满足即两界同乘 2（|t|≫括区可辨时的原 fail-loud 成因）
            lo, hi = lo * 2.0, hi * 2.0
            if abs(lo) > 1e9: fail("[队258 R2-5] J-CELL-1：非中心 t 反演括区扩至 |δ|>1e9 仍无根（t=%.6g·n=%d）·0 代填 0 夹值" % (t_obs, n_))
        b_lo, b_hi = lo, hi
        for _ in range(300):
            mid = (lo + hi) / 2
            if _nct.cdf(t_obs, df, mid) > p_: lo = mid
            else: hi = mid
        d_ = (lo + hi) / 2; resid = abs(float(_nct.cdf(t_obs, df, d_)) - p_)
        if not math.isfinite(d_) or d_ <= b_lo + 0.01 or d_ >= b_hi - 0.01 or resid > 1e-6: fail("[队258 R2-5] J-CELL-1：非中心 t 反演未收敛/无根/根贴括区边（δ=%.6g·括区 [%.6g,%.6g]·残差 %.3g）·0 代填 0 夹值" % (d_, b_lo, b_hi, resid))
        out.append(d_ / math.sqrt(n_))
    return [float(out[0]), float(out[1])]
def j_cell_block(P, mt_, ms_, mp_, tag):
    if not (math.isfinite(P["sd"]) and P["sd"] > 0 and math.isfinite(P["d_eff"]) and math.isfinite(P["t_paired"])): fail("[队258 R2-5] J-CELL-1@%s：sd(ΔD)=0 或 d_hat/t 非有限（值面缺位核受阻·0 代填）" % tag)
    ci = d_ci_nct(P["n"], P["t_paired"]); tc = float(sps.t.ppf(0.975, P["n"] - 1)); d_ = P["d_eff"]
    return {"d_hat": P["d_eff"], "t": P["t_paired"], "n": P["n"], "d_ci95": ci, "d_ci95_approx": [float(d_ - tc * math.sqrt(1 / P["n"] + d_ * d_ / (2 * P["n"]))), float(d_ + tc * math.sqrt(1 / P["n"] + d_ * d_ / (2 * P["n"])))], "supported": P["four_conditions_met"], "raw_means": {"true": mt_, "sham": ms_, "pseudo": mp_}}
if not HAS: fail("[队258 R2-5] scipy 缺位·J-CELL-1 机械块无法计算")
JC30 = j_cell_block(J1, mt, ms, mp, "S30"); JC100 = j_cell_block(J1x, mtx, msx, mpx, "S100")
_still_unsup = bool(not JC30["supported"] and not JC100["supported"]); _max_up = max(JC30["d_ci95"][1], JC100["d_ci95"][1])
_verdict = "support" if not _still_unsup else ("dead" if _max_up < 0.5 else "underdetermined")
stats["J_CELL_1"] = {"rule": "J-CELL-1 原文 0 改：第 2 轮仍未获支持且 d 的 95% CI 上界＜0.5 → 判死；CI 上界≥0.5 →「功效不足·未决」。机械口径＝修订件 R2-5：仍未获支持＝S=30 与 S=100 均未获支持（甲读）；上界＝max(两档 d_ci95 上界)（主控定谳）；CI＝非中心 t 反演；近似式仅登记",
                     "d_hat": JC30["d_hat"], "d_ci95": JC30["d_ci95"], "d_ci95_approx": JC30["d_ci95_approx"], "t": JC30["t"], "n": n, "S30": JC30, "S100": JC100,
                     "supported_S30": JC30["supported"], "supported_S100": JC100["supported"], "max_ci_upper": _max_up, "verdict": _verdict, "scipy": scipy.__version__, "registration_single_tier_S30": {"max_upper_S30": JC30["d_ci95"][1], "verdict_S30_only": ("dead" if (not JC30["supported"] and JC30["d_ci95"][1] < 0.5) else ("underdetermined" if not JC30["supported"] else "support"))}}
stats["J1_prime_per_seed_probe"] = dict(J1ps, note="[队258 R2-3] 登记面·逐 seed 探针 uvec(seed+7)／A4 Gen(seed+11) 同式读数·0 入判据·两径 verdict 不一致时如实并列 0 择一", verdict_consistent_with_main=(J1ps["four_conditions_met"] == J1["four_conditions_met"]))
stats["readout_for_adjudication"].update({"J1_S100": "四条件全达→支持" if J1x["four_conditions_met"] else "未获支持", "J_CELL_1_verdict": _verdict, "J_CELL_1_max_ci_upper": _max_up})
dump(stats, "stats.json")

# [队212 Q2] nll 面逐 seed 汇总回填＝复用统计段 paired()（与 NL-A 同式·0 另写公式）
for _r in nl_ps["nll_face"]:
    _dn = np.array([e["dnll_on_off"] for e in _r["probes"]]); _pd = paired(_dn.tolist())
    _r.update({"mean_dnll": _pd["mean"], "sd_dnll": _pd["sd"], "median_dnll": float(np.median(_dn)), "max_abs_dnll": float(np.abs(_dn).max()), "ci90_dnll": _pd["ci90"], "ci95_dnll": _pd["ci95"],
               "mean_dnll_sham": float(np.mean([e["dnll_sham_off"] for e in _r["probes"]])), "mean_js_on_last": float(np.mean([e["js_on_last"] for e in _r["probes"]]))})
dump(nl_ps, "nl_readings_per_seed.json"); log("NL nll-face summary filled", "n=%d" % len(nl_ps["nll_face"]))

# ---------- [队258 R2-4] 冒烟锚 S=3 复跑 1 次（MVP-V1 开源包布局·队254 形制·登记项·不入判读）----------
# [队299 修·甲读] ①落盘次序＝本块后置于「NL 面＋stats.json（J_CELL_1）＋nll 回填」全部落盘之后＝登记项失败 0 再吞主读数；出口记账仍＝fail-loud→aborted（预注册 §5.4 原文 0 改·乙读「记 flag 照出」未落码＝K1 候选）
# [队299 修·甲读] ②起跑前显存释放＝主进程 model（fp32）／model64（fp64 副本）／CACHE 激活卸载至 CPU＋gc.collect＋empty_cache；子进程毕（含失败径·finally）model/model64 回载 dev
#   ·队289 aborted 成因（证据直读）＝子进程 run_mvp152_fix195.py L388 .to(dev) CUDA OOM·主进程 fp32＋fp64 双模型副本常驻（L300/L311）且全件 0 处 empty_cache/释放
#   ·判据/判死线/门值/τ 口径/降项序 0 改·权重张量仅设备迁移（值逐位不变）·本块之后 0 读数段（仅 A.55 pt 落盘＋t1 文件指纹核）
def _gpu_release_for_smoke():   # [队299] 登记面元数据·0 入判据
    rel = {"applicable": dev == "cuda", "model_to_cpu": False, "model64_to_cpu": False, "cache_tensors_moved": 0}
    if dev != "cuda": return rel
    import gc
    rel["mem_allocated_b_before"] = int(torch.cuda.memory_allocated()); rel["mem_reserved_b_before"] = int(torch.cuda.memory_reserved())
    model.to("cpu"); rel["model_to_cpu"] = True
    model64.to("cpu"); rel["model64_to_cpu"] = True
    for _c in CACHE.values():
        for _k in ("x", "y", "hpre"):
            if isinstance(_c.get(_k), torch.Tensor) and _c[_k].device.type == "cuda": _c[_k] = _c[_k].cpu(); rel["cache_tensors_moved"] += 1
    gc.collect(); torch.cuda.empty_cache()
    rel["mem_allocated_b_after"] = int(torch.cuda.memory_allocated()); rel["mem_reserved_b_after"] = int(torch.cuda.memory_reserved())
    return rel
def _gpu_restore_after_smoke():   # [队299] finally 径·失败亦回载（atexit t1 核＝文件指纹·不依赖设备·回载仅为尾部态与修订前一致）
    if dev == "cuda": model.to(dev); model64.to(dev)
def run_smoke_anchor():
    mvp = os.environ.get("PRCELL_MVP_V1_DIR", "")
    if not mvp:
        if not DRY: fail("[队258 R2-4] 冒烟锚：PRCELL_MVP_V1_DIR（开源包 habit-cell-deposon 目录）未配置·0 点火")
        return {"applicable": False, "reason": "干跑档未配置 MVP-V1 包（tiny 底座指纹≠f47f71177f32bcd1·MVP 门不可过）·结构占位·非读数", "anchor": None}
    entry = os.path.join(mvp, "mvpv1", "run_mvp152_fix195.py")
    if not os.path.isfile(entry): fail("[队258 R2-4] 冒烟锚入口缺位 %s" % entry)
    od = os.path.join(HERE, "smoke_anchor_s3"); os.makedirs(od, exist_ok=True); outd, ptd = os.path.join(od, "out"), os.path.join(od, "pt")
    env = dict(os.environ, MVP152_BASE_DIR=BASE_DIR, MVP152_OUT=outd, MVP152_PT_DIR=ptd, MVP152_DEVICE=DEV_DEVICE, HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    rel = _gpu_release_for_smoke(); log("smoke anchor gpu release [队299]", json.dumps(rel))   # [队299] 起跑前释放（登记）
    try:
        t0 = time.time(); r = subprocess.run([sys.executable, entry], env=env, capture_output=True, text=True); wall_s = round(time.time() - t0, 2)
        with open(os.path.join(od, "stdout.log"), "w", encoding="utf-8") as f: f.write(r.stdout + "\n--- stderr ---\n" + r.stderr)
    finally:
        _gpu_restore_after_smoke()   # [队299] 子进程毕（含 rc≠0 径）回载
    rs_p = os.path.join(outd, "run_summary.json"); m = json.load(open(rs_p, encoding="utf-8")) if os.path.exists(rs_p) else {}
    a = {"rc": r.returncode, "wall_s": wall_s, "mvp_entry_sha16": sha_file(entry)[:16], "G1_eval0_ce_end": m.get("G1", {}).get("eval0_ce_end"), "G2_eval0_ce_end": m.get("G2", {}).get("eval0_ce_end"), "ok": m.get("ok"), "out_dir": od,
         "gpu_release_rev299": rel, "order_rev299": "冒烟锚后置于 NL 面＋stats.json 落盘之后（登记项失败 0 再吞主读数·出口记账仍 fail-loud→aborted·甲读）"}
    if r.returncode != 0 or a["G1_eval0_ce_end"] is None: fail("[队258 R2-4] 冒烟锚 MVP-V1 复跑 rc=%s（G1/G2 eval0_ce_end 缺位）·登记项未达·如实注后由席侧判" % r.returncode)
    return a
_sm_t0 = time.time(); SMOKE = run_smoke_anchor(); SMOKE.update({"design": "[队258 R2-4] 冒烟锚 S=3 复跑 1 次·MVP-V1 开源包布局 3 步帽·队254 形制·连续性对表参照＝队152／队219 P1 G1 6.99968147277832／G2 8.014628410339355·不入判读", "wall_total_s": round(time.time() - _sm_t0, 2)})
dump(SMOKE, "smoke_anchor_s3.json"); log("smoke anchor", json.dumps(SMOKE, default=float))

# ---------- A.55 / t1 守恒核 / 版本 / 预算 ----------
os.makedirs(A55, exist_ok=True)
best = min(per_seed, key=lambda r: r["A1_ce"][2])
def ptobj(st): return {("S" + k): v.detach().cpu().clone() for k, v in st[0].items()} | {("C" + k): v.detach().cpu().clone() for k, v in st[1].items()}
torch.save(ptobj(states["A1"][SEEDS[-1]]), os.path.join(A55, "c164_latest_pt.pt")); torch.save(ptobj(states["A1"][best["seed"]]), os.path.join(A55, "c164_best_effect_pt.pt"))
pc = pin_t1_check("normal_end")   # [队175 F3·D1] t1 跑后守恒核（幂等·atexit 兜底）
if not pc["conserved"]: fail("①钉定面指纹守恒核 t1 漂移")
added = sorted((set(dict(model.named_buffers()).keys()) - set(BASE_KEYS)) | SEEN_ADDED); keymix_ok = len(added) > 0 and all(a in WHITELIST for a in added)   # [队175 F7]
import transformers, subprocess
ver = {"torch": torch.__version__, "cuda": torch.version.cuda, "cudnn": torch.backends.cudnn.version(), "transformers": transformers.__version__, "gpu": torch.cuda.get_device_name(0) if dev == "cuda" else ("cpu(dryrun)" if DRY else "cpu"),
       "driver": subprocess.run(["nvidia-smi", "--query-gpu=driver_version", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip() if dev == "cuda" else "n/a",
       "scipy": scipy.__version__, "numpy": np.__version__, "python": sys.version.split()[0], "dryrun": DRY, "dryrun_tag": ("干跑档·非读数·0 入 experiments 读数面" if DRY else ""),
       "hard_deadline_src": HD_SRC, "restart_auth": RESTART_AUTH or None, "attempt_no": ATTEMPT_NO,
       "cublas_ws": os.environ.get("CUBLAS_WORKSPACE_CONFIG"), "tf32_matmul_cudnn": [torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32], "det_mode": det_mode}
disk = budget_check("end")
rs = {"u08_readout_rev278": {"status": "已落码·队276 窗内先行（原队281 要件承入）", "new_key": "change_rate_ci95_upper_cp95_rev278", "old_key_kept": "change_rate_ci95_upper（5% 置信水平上界·0 改值）", "scipy_path": "proportion_ci(confidence_level=1-alpha).high", "fallback": "二分备径（同口径 95%）", "prereg_pin_unchanged": PRCELL_PREREG_SHA16_PIN},
      "prereg_sha16": pin_t0["prereg_md"][:16], "prereg_name": _PREREG_NAME, "versions": ver, "seeds": SEEDS, "S": S, "S_EXT": S_EXT, "lr": LR, "eps": EPS, "R": R, "optimizer_state_rule": split["optimizer_state_rule"],
      "dtype": {"train": "float32（tf32 关）", "measure_D": "float64 整段重算（M1）", "smoke_measure_dtype_prerun_check": "float32 logits·matmul tf32 False/cudnn tf32 True"},
      "recon_err_max_abs": recon_max, "keymix": {"added_buffers": added, "within_whitelist": keymix_ok}, "base_drift_identical": pc["base_drift_identical"],
      "a55": {"latest": "a55/c164_latest_pt.pt（S=30 末位 seed）", "best": "a55/c164_best_effect_pt.pt（规则＝A1 各 seed final-test CE 最低者·seed=%d）" % best["seed"]},
      "seed_semantics": "[队181 F13·D10 甲读·主控采] 训练路径 0 随机数消费→n=%d＝同一训练态下 %d 个探针向量 uvec(seed+7) 的重复测量·配对 sd 仅反映探针方差（不含训练方差）·判据 0 改",
      "a9_design": {"kappa_star": A9_KAPPA, "gate_mult": A9_GATE, "g_u": TAU["A9_gate"]["g_u"], "rule": TAU["A9_gate"]["rule"]},
      "r2_design": {"prereg_pin": {"name": PRCELL_PREREG_NAME_PIN, "sha16": PRCELL_PREREG_SHA16_PIN, "effective": [_PREREG_NAME, EXPECTED_PINS["prereg_md"]]}, "sigma_init": SIGMA_INIT, "n_seeds": len(SEEDS), "seeds_first_last": [SEEDS[0], SEEDS[-1]], "probe_main": "固定 u0＝uvec(SEEDS2[0])（R2-3 甲读）·登记面＝逐 seed 探针", "A4_delta_generator_seed": SEEDS[0] + 11,
                      "rng_consumption_registry": RNG_REGISTRY, "deterministic_block": {"use_deterministic_algorithms": True, "cublas_ws": os.environ.get("CUBLAS_WORKSPACE_CONFIG"), "cudnn_benchmark": False, "tf32": [torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32], "det_mode": det_mode},
                      "resource_gate_R2_8": {"memory_limit_b": MEM_LIMIT[0], "limit_src": MEM_LIMIT[2], "peak_b": MEM_PEAK[0], "peak_src": sorted(PEAK_SRC), "ratio_cap": 0.9}, "min_remain_s_gate_R2_9": None, "wall_cap_s": WALL_CAP, "item_est_upper_s_gate_R2_9_rev275": ITEM_EST_UPPER_S, "remain_s_recorded": round(REMAIN_S_RECORDED), "remain_is_record_only": True, "hard_deadline_interrupt_after_ignition": False, "downgrade_order": DOWNGRADE_ORDER, "downgrade_core": DOWNGRADE_CORE,
                      "actual_order": "主环逐 seed（A0/A1/A4/A8/A3置换/S=100）→A5–A9 seed0 原块→A5–A9 逐 seed→tau_num_decomposition→NL seed0→NL 逐 seed→统计/J_CELL_1→冒烟锚 S=3〔队299 后置·起跑前显存释放〕→A.55",
                      "training_variance_check": {"A1_S30_digest_distinct": _dS30["digest_distinct"], "noise_object_shared_A1_A8": _dS30["noise_object_shared_A1_A8"], "pairwise_min_distance": STV["step8_relative_distance"]["pairwise_min"]}},
      "wall_s": round(wall(), 1), "disk_b": disk, "ts_end": now()}
if not keymix_ok: fail("KEYMIX 白名单外 buffer")
dump(rs, "run_summary.json")
dump({"status": "running→done", "wall_s": rs["wall_s"], "wall_cap_s": WALL_CAP, "disk_b": disk, "disk_cap_b": DISK_CAP, "hard_deadline_epoch": HARD_DEADLINE, "hard_deadline_src": HD_SRC, "dryrun": DRY, "ts": now()}, "budget_log.json")
# [队175 F9] ④出口件齐核（预注册 §五 13 项·缺任一＝fail-loud 停·DONE 不落）
_present = [f for f in EXIT_FILES if os.path.exists(_exit_path(f))]; _missing = [f for f in EXIT_FILES if f not in _present]
dump({"expected_n": len(EXIT_FILES), "present": _present, "missing": _missing, "dryrun": DRY, "ts": now()}, "exit_files_check.json")
if _missing: fail("④出口件齐核：缺位 %s" % _missing)
open(os.path.join(HERE, "DONE"), "w").write(now() + "\n")
log("RUN_DONE", json.dumps(stats["readout_for_adjudication"]) + ("｜干跑档·非读数·0 入 experiments 读数面" if DRY else ""))
