#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队558｜C1 确认集预注册冻结候选·公共常量与机械核式（鲍勃·冻结件编制候选位·候选态 0 生效·0 席席 verdict〔A.45〕）

钉定值唯一真源＝回执_主控_队557验收_20261227.md §二②（`ec14a76262bd80e7`/62〔实算〕）·逐位抄录·0 席侧改值。
本件只做「跑前机械件」＝16 坐标表生成／主侧奇偶规则／CP 区间／独立性核式／自检已知值；g_u 须模型前向＝有卡窗首步机械核（本件 0 估）。
本地脚本名 0 与标准库同名。
"""
import hashlib
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- 钉定值（回执_主控_队557验收 §二② 逐字·changed 须＝0）----
KAPPA_STAR = 1.0                        # V-κ
GATE_MULT = 5                           # V-g（甲读·乙读 10 并注不采）
TAU_FLOOR = 3.5095840082497322e-09      # V-f（F1 冻结校准值·确认集 0 重算 C 定门）
EPS = 0.01                              # V-e（S1 冻结件 payload.eps 载值 0 改·κ–ε 绑定断裂披露见冻结件 §五）
N_INJ = N_ADD = N_ZERO = 80             # V-n
ALLOW_MISS = 8                          # V-n 允许漏检 8 ⇔ k_inj ≥ 72
ALLOW_FALSE = 0                         # V-n 允许假检 0
ALLOW_OVERGATE = 0                      # V-n 允许越门 0
LOWER_DEADLINE = 0.80                   # 判死线（原样继承）
UPPER_DEADLINE = 0.05                   # 判死线（原样继承·E-zero 读法乙）
N_GPOS = 8                              # g_u＞0 坐标数
N_ZERO_CTRL = 8                         # zero 控制坐标数（单坐标型）
N_COORDS = 16
N_STATES = 10
GEN_SEED_START = 20270101               # probe gen_seed 起点（连续）
MAX_REDRAW_PER_PROBE = 50               # zero 重抽上限／probe
MAX_REDRAW_TOTAL = 400                  # zero 重抽总上限
COS_LIMIT = 0.999                       # 坐标余弦集合内＋跨 S1 上限（严格＜）
BOOT_B = 10000                          # 条文 b：cluster bootstrap (i)·B=10,000
BOOT_SEED = 20270201                    # 条文 b：重抽 seed 跑前冻结
PERM_R = 1999                           # 独立性诊断置换次数（骨架 R=1999 承引）
PERM_SEED = 20270202                    # 置换 seed 跑前冻结
PERM_ALPHA = 0.05
A6_KILL = True                          # 总体通过式第四项：A6/A7 任一 zero-control 越门 kill 独立保留

# ---- S1（校准集）参照值（机械核对象·只读）----
S1_FREEZE_FILE = os.path.join(os.path.dirname(HERE), "预注册修订_不遗憾_鲍勃_20261223", "生效前置_队371_20261224",
                              "S1_probe集冻结件_C1C2_队371_20261224.json")
S1_FREEZE_SHA16 = "da6889b1558496de"
S1_STATES_SHA16 = "6c366ba2fb0fd7e8"
S1_RUNNER393_SHA16 = "80ad8a1d883e6124"     # 校准运行器（393 系文件）
S1_LAUNCHER508_SHA16 = "591ac5f6d0d322f2"   # 校准启动器 run_grid508.py
SEEDS2_RULE = "[20261222+k*1009 for k in range(40)]"   # 骨架 run_pr_outlook295.py `eb72b753e5817f5e` SEEDS2


def seeds2():
    return [20261222 + k * 1009 for k in range(40)]


STATE_SEEDS = seeds2()[1::4]            # V-i：state seed＝SEEDS2[1::4]（S1 用 [0::4]）
S1_STATE_SEEDS = seeds2()[0::4]

# ---- 16 坐标 mask 型分层配额（V-p）----
MASKS_GPOS = [  # 全掩码／半掩码／交错／成对 每型 ≥2 坐标
    ("FULL",  [1, 1, 1, 1, 1, 1, 1, 1]), ("FULL",  [1, 1, 1, 1, 1, 1, 1, 1]),
    ("HALF",  [1, 1, 1, 1, 0, 0, 0, 0]), ("HALF",  [0, 0, 0, 0, 1, 1, 1, 1]),
    ("INTL",  [1, 0, 1, 0, 1, 0, 1, 0]), ("INTL",  [0, 1, 0, 1, 0, 1, 0, 1]),
    ("PAIR",  [1, 1, 0, 0, 1, 1, 0, 0]), ("PAIR",  [0, 0, 1, 1, 0, 0, 1, 1]),
]
MASKS_ZERO = [("ZERO", [1 if j == i else 0 for j in range(8)]) for i in range(8)]   # 单坐标型 8 坐标


def sha16_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()[:16]


def sha16_text(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def canon(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def load_s1_freeze():
    """S1 冻结件 verbatim 载入（指纹核先行·漂移即 fail-loud）。"""
    got = sha16_file(S1_FREEZE_FILE)
    if got != S1_FREEZE_SHA16:
        raise SystemExit("FAIL-LOUD rc=2: S1 冻结件指纹漂移 %s!=%s" % (got, S1_FREEZE_SHA16))
    d = json.load(open(S1_FREEZE_FILE, encoding="utf-8"))
    if sha16_text(canon(d["payload"])) != d["payload_sha16"]:
        raise SystemExit("FAIL-LOUD rc=2: S1 冻结件 payload sha 不合")
    return d["payload"]


def main_side(idx1):
    """主侧指定规则（主控钉）＝按冻结坐标表序号奇偶：奇数位 raw／偶数位 unit（机械·0 数据依赖）。"""
    return "raw" if idx1 % 2 == 1 else "unit"


def cos_fn(a, b):
    num = sum(x * y for x, y in zip(a, b))
    den = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(x * x for x in b))
    return num / den if den > 0 else 0.0


def build_coords(s1_payload=None, redraw_log=None):
    """16 坐标表生成（跑前机械）＝gen_seed 自 20270101 起连续·余弦规则违反即换下一 gen_seed 留痕。
    g_u 不在本件估（须模型前向·有卡窗首步机械核）：表内 g_u=None·arm 由坐标族预标（g_u 实测≤0→换 seed 留痕·归有卡窗首步）。
    zero 控制 g_u=0 接受谓词与重抽上限在运行器首步执行（本件仅落规则与上限常量）。"""
    import torch
    s1 = s1_payload or load_s1_freeze()
    log = redraw_log if redraw_log is not None else []
    s1_vecs = [p["u_eff"] for p in s1["probes"]]
    s1_raw = [(p["u"] if p["normalization"] == "raw" else [x * p["u_raw_norm"] for x in p["u"]]) for p in s1["probes"]]   # S1 生成向量（mask 前·raw 尺度）
    gen_seeds, rows, nxt = [], [], GEN_SEED_START
    fam = [("Q", i + 1, m, "gpos") for i, (t, m) in enumerate(MASKS_GPOS)] + \
          [("Z", i + 1, m, "zero") for i, (t, m) in enumerate(MASKS_ZERO)]
    for i, (pre, j, mask, arm) in enumerate(fam):
        idx1 = i + 1
        while True:
            u = torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(nxt)).tolist()
            # 余弦读法甲（主读·重抽判据）＝生成向量 u（mask 前·「坐标向量」）：集合内 vs 已纳坐标・跨 S1 vs S1 生成向量
            # 读法乙（u_eff·mask 后）仅列示 0 作重抽判据：单坐标型控制与 S1 P07（活跃坐标 0）同轴必共线＝结构性命中（indep_check558 ⑤ 两读并注）
            cands = [r["u_raw"] for r in rows] + s1_raw
            mx = max([abs(cos_fn(u, c)) for c in cands] or [0.0])
            if mx < COS_LIMIT:
                break
            log.append({"coord": idx1, "gen_seed": nxt, "max_abs_cos": mx, "reason": "cos>=0.999"})
            nxt += 1
        nrm = math.sqrt(sum(x * x for x in u))
        gen_seeds.append(nxt)
        rows.append({"idx": idx1, "id": "%s%02d" % (pre, j), "family": pre, "mask_type": MASKS_GPOS[i][0] if arm == "gpos" else "ZERO",
                     "arm_planned": arm, "gen_seed": nxt, "ctx_key": "dev0", "mask": mask, "n_active": sum(mask),
                     "u_raw": u, "u_unit": [x / nrm for x in u], "u_raw_norm": nrm,
                     "main_side": main_side(idx1), "paired_side": "unit" if main_side(idx1) == "raw" else "raw",
                     "g_u": None, "g_u_status": "跑前机械核待有卡窗首步（本件 0 估）"})
        nxt += 1
    return rows, gen_seeds, log


def cp_interval(k, n, alpha=0.05):
    """Clopper–Pearson 95% 双侧（scipy beta·与骨架 cp_interval 同式）。"""
    from scipy.stats import beta
    lo = 0.0 if k == 0 else float(beta.ppf(alpha / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(1 - alpha / 2, k + 1, n - k))
    return [lo, hi]


def verdict_terms(k_inj, n_inj, k_add, n_add, k_zero, n_zero, a6_kill, inj_ci=None, add_ci=None, zero_ci=None):
    """总体通过式（候选Ⅲ 01″ §二 (1d) 逐字承引·四项合取·任一未达或不可判→not established）。"""
    if n_inj <= 0 or n_add <= 0 or n_zero <= 0:
        return {"pass": None, "status": "statistic validity not established", "reason": "不可判（分母≤0）"}
    ci_i = inj_ci or cp_interval(k_inj, n_inj)
    ci_a = add_ci or cp_interval(k_add, n_add)
    ci_z = zero_ci or cp_interval(k_zero, n_zero)
    terms = {"E-inj 下界>0.80": ci_i[0] > LOWER_DEADLINE, "E-add 上界<0.05": ci_a[1] < UPPER_DEADLINE,
             "E-zero 越门上界<0.05": ci_z[1] < UPPER_DEADLINE, "A6/A7 未触发 kill": not a6_kill}
    ok = all(terms.values())
    return {"pass": ok, "status": "pass" if ok else "statistic validity not established",
            "terms": terms, "ci": {"inj": ci_i, "add": ci_a, "zero": ci_z},
            "counts_ok": {"miss<=8": (n_inj - k_inj) <= ALLOW_MISS, "false<=0": k_add <= ALLOW_FALSE, "overgate<=0": k_zero <= ALLOW_OVERGATE}}


def independence_diag(hit_matrix, r=PERM_R, seed=PERM_SEED):
    """独立性诊断（确认运行后·揭盲前·出口判定前）＝逐 g_u>0 probe 命中率离散度置换检验（统计量＝max-min 逐 probe 率·R=1999·seed 冻结）。
    hit_matrix＝[[0/1,...] per probe × state]；不可估（probe<2 或全同）→ triggered=None（fail-closed：出口按不可判）。"""
    import random
    if len(hit_matrix) < 2:
        return {"triggered": None, "reason": "不可估（probe<2）"}
    rates = [sum(r_) / len(r_) for r_ in hit_matrix]
    obs = max(rates) - min(rates)
    flat = [x for row in hit_matrix for x in row]
    if len(set(flat)) < 2:
        return {"triggered": None, "reason": "不可估（全同命中）", "obs": obs}
    rng = random.Random(seed)
    cnt = 0
    for _ in range(r):
        rng.shuffle(flat)
        rr = [sum(flat[i * len(hit_matrix[0]):(i + 1) * len(hit_matrix[0])]) / len(hit_matrix[0]) for i in range(len(hit_matrix))]
        if max(rr) - min(rr) >= obs:
            cnt += 1
    p = (cnt + 1) / (r + 1)
    return {"triggered": p < PERM_ALPHA, "p": p, "obs": obs, "R": r, "seed": seed, "statistic": "max-min probe hit rate (permutation)"}


def cluster_bootstrap(hit_matrix, b=BOOT_B, seed=BOOT_SEED):
    """条文 b：触发后区间估计量冻结＝cluster bootstrap (i)·按 probe 重抽·B=10,000·百分位 95% 区间＋区间半宽。"""
    import random
    rng = random.Random(seed)
    k = len(hit_matrix)
    boots = []
    for _ in range(b):
        idx = [rng.randrange(k) for _ in range(k)]
        h = [x for i in idx for x in hit_matrix[i]]
        boots.append(sum(h) / len(h))
    boots.sort()
    lo, hi = boots[int(0.025 * b)], boots[int(0.975 * b) - 1]
    return {"ci95": [lo, hi], "half_width": (hi - lo) / 2, "B": b, "seed": seed, "method": "cluster bootstrap (i) by probe·percentile"}


def selfcheck():
    """自检已知值（CP 界＝回执_主控_队557验收 §一.1 主控实算 4 位小数）。"""
    chk = {"kappa_star_is_1.0": KAPPA_STAR == 1.0, "gate_mult_is_5": GATE_MULT == 5,
           "tau_floor_frozen_F1": TAU_FLOOR == 3.5095840082497322e-09,
           "L(72,80)=0.8124": round(cp_interval(72, 80)[0], 4) == 0.8124, "L(71,80)=0.7972": round(cp_interval(71, 80)[0], 4) == 0.7972,
           "U(0,80)=0.0451": round(cp_interval(0, 80)[1], 4) == 0.0451, "U(1,80)=0.0677": round(cp_interval(1, 80)[1], 4) == 0.0677,
           "n_all_80": (N_INJ, N_ADD, N_ZERO) == (80, 80, 80),
           "state_seeds_disjoint_S1": not (set(STATE_SEEDS) & set(S1_STATE_SEEDS)),
           "allow_counts_8_0_0": (ALLOW_MISS, ALLOW_FALSE, ALLOW_OVERGATE) == (8, 0, 0)}
    chk["all"] = all(chk.values())
    return chk


CONFIG_LOCK_FIELDS = ["KAPPA_STAR", "GATE_MULT", "TAU_FLOOR", "EPS", "N_INJ", "N_ADD", "N_ZERO", "ALLOW_MISS", "ALLOW_FALSE",
                      "ALLOW_OVERGATE", "LOWER_DEADLINE", "UPPER_DEADLINE", "GEN_SEED_START", "COS_LIMIT", "BOOT_B", "BOOT_SEED",
                      "PERM_R", "PERM_SEED", "STATE_SEEDS", "MAIN_SIDE_RULE", "DENOM_RULE", "EPS_READING"]
MAIN_SIDE_RULE = "按冻结坐标表序号奇偶：奇数位 raw／偶数位 unit"
DENOM_RULE = "每 probe×state 仅 1 格入主终点＝n_inj=n_add=80・n_zero=80；配对第二格 0 入主终点分母＝仅作配对层独立列示"
EPS_READING = "甲读：ε 取冻结件值 0 改（0.01）·κ*=1.0 仅作纯合成非可加放大幅度·κ–ε 绑定断裂披露入预注册与出口件"


def config_lock():
    g = globals()
    rec = {f: g[f] for f in CONFIG_LOCK_FIELDS}
    rec["runner_sha16"] = sha16_file(os.path.join(HERE, "run_c1_confirm558.py"))
    rec["freeze_file"] = "S2_确认集冻结件_候选_队558_20261227.json"
    rec["freeze_sha16"] = sha16_file(os.path.join(HERE, rec["freeze_file"])) if os.path.exists(os.path.join(HERE, rec["freeze_file"])) else None
    rec["common_sha16"] = sha16_file(os.path.abspath(__file__))
    return rec


# ================= 队560 接线段（主控钉＝回执_主控_队558验收 §二③④・冻结值 0 改・冻结件 payload 0 触）=================
COS_READING = "甲读（主控钉）：余弦判据向量＝生成向量 u_raw（mask 前）・乙读 u_eff 仅列示 0 作重抽判据"
COSINE_VECTOR = "u_raw"
Z01_ID, Z01_S1_PROBE, Z01_AXIS = "Z01", "P07", 0
Z01_AXIS_DISCLOSURE = "Z01 有效刺激轴＝S1 P07 轴 0（8 个单坐标 zero 控制饱和全部 8 轴＝结构性・换 seed 不解）・态 seed 与 gen_seed 均新"
GU_ACCEPT = {"gpos": "g_u＞0", "zero": "g_u=0.0 精确"}
GU_MEASURE_STATE = "首冻结态（states[seeds[0]]）・M.D_a9(...)['g_u']（371 读出口径同式）"
CONFIG_LOCK_FIELDS = CONFIG_LOCK_FIELDS + ["COS_READING", "COSINE_VECTOR", "Z01_AXIS_DISCLOSURE", "GU_ACCEPT", "GU_MEASURE_STATE",
                                           "MAX_REDRAW_PER_PROBE", "MAX_REDRAW_TOTAL"]


def gen_u_raw(gen_seed):
    """生成向量 u_raw（mask 前）＝torch.randn(8, cpu generator seed)〔与 build_coords 同式〕。"""
    import torch
    return torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(int(gen_seed))).tolist()


def u_eff_of(coord, side):
    base = coord["u_raw"] if side == "raw" else coord["u_unit"]
    return [x * m for x, m in zip(base, coord["mask"])]


def accept_gu(family, g):
    """⑥ g_u 接受谓词：gpos（Q）＝g_u＞0／zero（Z）＝g_u=0.0 精确（None＝未测→拒）。"""
    if g is None:
        return False
    return g > 0 if family == "Q" else (g == 0.0)


def redraw_coord(coord, gen_seed):
    """换下一 gen_seed（u_raw/u_unit/u_raw_norm 重生成・mask/族/主侧 0 改）。"""
    import math
    u = gen_u_raw(gen_seed)
    nrm = math.sqrt(sum(x * x for x in u))
    coord.update({"gen_seed": int(gen_seed), "u_raw": u, "u_unit": [x / nrm for x in u], "u_raw_norm": nrm})


def cos_max_vs(coord, others):
    """甲读余弦最大值＝本坐标 u_raw vs 其余坐标 u_raw＋S1 生成向量（mask 前）。"""
    s1 = load_s1_freeze()
    s1_raw = [(p["u"] if p["normalization"] == "raw" else [x * p["u_raw_norm"] for x in p["u"]]) for p in s1["probes"]]
    return max([abs(cos_fn(coord["u_raw"], c)) for c in [o["u_raw"] for o in others] + s1_raw] or [0.0])


def fail_loud(out, msg, rc=2):
    """fail-loud 出口（exit_rc 落文件〔队352 教训沿〕＋SystemExit(int rc)・exec 域内 0 被 rc=0 吞）。"""
    import sys
    import time
    if out:
        os.makedirs(out, exist_ok=True)
        json.dump({"rc": rc, "note": msg, "t": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, open(os.path.join(out, "exit_rc.json"), "w", encoding="utf-8"), ensure_ascii=False)
    sys.stderr.write("FAIL-LOUD rc=%d: %s\n" % (rc, msg))
    raise SystemExit(rc)


def apply_gu_acceptance(M, states, seeds, payload, out, redraw_log=None):
    """⑥ g_u 接受谓词＋重抽留痕（运行器首步＝build_states 后・states 落盘前）：违谓词→换下一 gen_seed（余弦规则同复核）；
    cap 50/probe・总 400 超限 fail-loud rc=2。payload coords/probes 仅内存态 g_u/u_eff/gen_seed 回填（冻结件文件 0 触）。"""
    T = M.torch
    log = redraw_log if redraw_log is not None else []
    coords, cells = payload["coords"], payload["probes"]
    st = states[seeds[0]]
    asg = M.assign_default()
    kappa = payload["kappa_star"]
    per = {c["id"]: 0 for c in coords}
    for ci, coord in enumerate(coords):
        while True:
            g = M.D_a9(st[0], st[1], asg, T.tensor(u_eff_of(coord, "raw"), dtype=T.float64), kappa)[1]["g_u"]   # 返回 (D_int, m9)・与 371 读出同式
            g = float(g) if g is not None else None
            if accept_gu(coord["family"], g):
                break
            nxt = coord["gen_seed"] + 1
            log.append({"coord": coord["id"], "gen_seed": coord["gen_seed"], "g_u": g,
                        "reason": "g_u<=0" if coord["family"] == "Q" else "g_u!=0", "next_gen_seed": nxt})
            per[coord["id"]] += 1
            if per[coord["id"]] > MAX_REDRAW_PER_PROBE or len(log) > MAX_REDRAW_TOTAL:
                fail_loud(out, "g_u 重抽超限 coord=%s per=%d total=%d" % (coord["id"], per[coord["id"]], len(log)))
            redraw_coord(coord, nxt)
            mx = cos_max_vs(coord, [c for j, c in enumerate(coords) if j != ci])
            if mx >= COS_LIMIT:      # 换后向量仍违余弦上限→继续换（留痕）
                log.append({"coord": coord["id"], "gen_seed": coord["gen_seed"], "max_abs_cos": mx, "reason": "cos>=0.999"})
                continue
        coord["g_u"] = g
        coord["g_u_status"] = "队560 运行器首步实测（%s）" % GU_MEASURE_STATE
        coord["g_u_measured_state_seed"] = seeds[0]
        for cell in cells:
            if cell["coord"] == coord["id"]:
                cell["u_eff"] = u_eff_of(coord, cell["side"])
                cell["gen_seed"] = coord["gen_seed"]
                cell["g_u"] = g
    if out:
        os.makedirs(out, exist_ok=True)
        json.dump({"item": "队560 g_u 接受谓词与重抽留痕", "accept": GU_ACCEPT, "measure_state": GU_MEASURE_STATE,
                   "per_coord_redraws": per, "total_redraws": len(log),
                   "cap": {"per_probe": MAX_REDRAW_PER_PROBE, "total": MAX_REDRAW_TOTAL}, "log": log},
                  open(os.path.join(out, "g_u_acceptance558.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return per, log


def states_postcheck(sfile, ssha, seeds, out, backend="cuda", max_states=0):
    """③ 新 states 落盘后核（先落盘后读出）：sha16≠S1 `6c366ba2fb0fd7e8`＋读出 seeds 与预登记清单一致（synthetic 降态＝前缀）。"""
    import torch
    if ssha == S1_STATES_SHA16:
        fail_loud(out, "新 states sha16 与 S1 同值 %s" % ssha)
    got = torch.load(sfile, map_location="cpu", weights_only=False)
    got_seeds = [int(s) for s in got["seeds"]]
    exp = list(STATE_SEEDS[:max_states]) if (backend == "synthetic" and max_states) else list(STATE_SEEDS)
    if got_seeds != exp or [int(s) for s in seeds] != exp:
        fail_loud(out, "states seeds 与预登记清单不一致 readback=%s prereg=%s" % (got_seeds, exp))
    rec = {"item": "队560 新 states 落盘后核", "states_sha16": ssha, "s1_states_sha16": S1_STATES_SHA16, "neq_s1": True,
           "seeds_readback": got_seeds, "seeds_preregistered": exp, "match": True, "format": got.get("format")}
    if out:
        json.dump(rec, open(os.path.join(out, "states_postcheck558.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return rec
