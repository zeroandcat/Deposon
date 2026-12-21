#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""承位 A-a·静态数值审计包·散射公式三实现对拍（C7② 案头位 A-a 派程即办·PI 2026-12-03 23:24:53 批量裁决帧兑付窗）
- 承位意见源：kimi 轮2 d2 实验线 E-1（静态数值审计包）＋训练线 T-3（公式单元测试门槛）同位合流·handover/鲍勃_kimi意见承接案头窗_20261203.md §五 A-a
- 冻结面：三套公式面逐字冻结于本文件（冻结版本＝在盘在册载体·指纹见 output JSON source_carriers 段·0 擅改）
  · face_main（正文面）：载体＝件3 指控转写位（handover/回执_鲍勃_KIMI追问轮2_三外审追问_20261203.md 行 833·sha16 057b6da2d6293d09）
    ＝「[t,r,a]=(1,g_c,g_a)/(1+g_c+g_a)」；源文档 §2.3 公式位系图片提取空缺（handover/令源_凝子统一场论_文本提取_20261130.md
    行 526-535·行 528 公式空位如实注·sha16 a9b6ae6c3f261e61）——正文面载体链如实注·0 臆补
  · face_code（代码面）：载体＝源文档 §4.3 统一代码框架 UnifiedCongelon.scatter（同件行 584·逐字转写·含 1e-6 epsilon 与归一化分支）
  · face_vis（可视化面）：载体＝源文档 §五 可视化代码（同件行 588·T=1/(1+GC)*exp(-GA*GC*0.3); R=GC/(1+GC)*exp(-GA); A=clip(1-T-R,0,1)·逐字转写）
- 对拍测试点（E-1 口径·固定＋种子钉定随机＋边界/极限/跨分支连续性·种子 20261203 先钉于本件 0 事后改）：
  ①固定网格 ②η 点 (1,1) ③g_a=0 跳变探针 ④封闭极限守恒 ⑤g_a→∞ 渐近 ⑥跨分支连续性（g_a→0+ 侧）
- 输出纪律：只标「一致/不一致」（逐点逐面对）＋机械值登记；0 自动改写行为判点·0 接训练·0 判读 0 释义（三套面孰对孰错判定权 PI）
- 红线：纯案头本地 CPU 秒级·0 开机 0 GPU 0 SSH 0 网络 0 消耗·0 动已验代码（本件独立新立·源件 0 触只读）
"""
import json, math, random, hashlib, os, time

SEED = 20261203          # 先钉·0 事后改
OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "承位A-a_审计读数_audit_scatter3impl_readings_20261203.json")

# ---------------------------------------------------------------- 冻结载体指纹（先算后写·0 预填）
def fp16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]

SRC_DOC = "/home/z/my-project/handover/令源_凝子统一场论_文本提取_20261130.md"
SRC_R2  = "/home/z/my-project/handover/回执_鲍勃_KIMI追问轮2_三外审追问_20261203.md"
CARRIERS = {
    "face_main_carrier": {"path": SRC_R2, "line_anchor": "行833", "sha16": fp16(SRC_R2),
                          "note": "正文面载体＝件3指控转写位·源文档公式位图片提取空缺（行528空位）如实注"},
    "face_code_carrier": {"path": SRC_DOC, "line_anchor": "行584", "sha16": fp16(SRC_DOC),
                          "note": "§4.3 统一代码框架 UnifiedCongelon.scatter 逐字转写"},
    "face_vis_carrier": {"path": SRC_DOC, "line_anchor": "行588", "sha16": fp16(SRC_DOC),
                         "note": "§五 可视化代码逐字转写（简化模型注承原注释）"},
}

# ---------------------------------------------------------------- 三套公式面（冻结实现·0 擅改）
def face_main(g_c, g_a):
    """正文面：[t,r,a] = (1, g_c, g_a)/(1+g_c+g_a)·该面分量本身已为概率归一（和恒 1）"""
    s = 1.0 + g_c + g_a
    t, r, a = 1.0 / s, g_c / s, g_a / s
    return {"T": t, "R": r, "A": a}

def face_code(g_c, g_a, detuning=0.0):
    """代码面：源文档 §4.3 UnifiedCongelon.scatter 逐字转写（g_eff 失谐·分支·归一化·1e-6 epsilon 原样）"""
    resonance_factor = 1.0 / (1.0 + detuning ** 2)
    g_eff = g_c * resonance_factor
    t = 1.0 / (1.0 + g_eff) if g_a == 0 else 1.0 - g_eff / (g_eff + g_a + 1e-6)
    r = g_eff / (1.0 + g_eff) if g_a == 0 else g_eff * math.exp(-g_a) / (1.0 + g_eff)
    total = t ** 2 + r ** 2
    if total > 1.0:
        t /= math.sqrt(total); r /= math.sqrt(total); a = 0.0
    else:
        a = math.sqrt(1.0 - total) if g_a > 0 else 0.0
    return {"T": t ** 2, "R": r ** 2, "A": a ** 2, "_t": t, "_r": r, "_a": a}

def face_vis(g_c, g_a):
    """可视化面：源文档 §五 逐字转写（简化模型注承原注释·0.3 系数原样）"""
    T = 1.0 / (1.0 + g_c) * math.exp(-g_a * g_c * 0.3)
    R = g_c / (1.0 + g_c) * math.exp(-g_a)
    A = max(0.0, min(1.0, 1.0 - T - R))
    return {"T": T, "R": R, "A": A}

# ---------------------------------------------------------------- 比对纪律：只标一致/不一致
TOL = 1e-9   # 相对容差·先钉
def mark(x, y):
    if x == y:
        return "一致"
    denom = max(abs(x), abs(y), 1e-300)
    return "一致" if abs(x - y) / denom <= TOL else "不一致"

def cmp_point(g_c, g_a, detuning=0.0):
    vals = {}
    vals["face_main(正文)"] = face_main(g_c, g_a)
    vals["face_code(代码)"] = {k: v for k, v in face_code(g_c, g_a, detuning).items() if not k.startswith("_")}
    vals["face_vis(可视化)"] = face_vis(g_c, g_a)
    pairs = {}
    for comp in ("T", "R", "A"):
        pairs[f"{comp}:正文vs代码"] = mark(vals["face_main(正文)"][comp], vals["face_code(代码)"][comp])
        pairs[f"{comp}:正文vs可视化"] = mark(vals["face_main(正文)"][comp], vals["face_vis(可视化)"][comp])
        pairs[f"{comp}:代码vs可视化"] = mark(vals["face_code(代码)"][comp], vals["face_vis(可视化)"][comp])
    return {"g_couple": g_c, "g_aether": g_a, "detuning": detuning,
            "values": vals, "pairwise_marks": pairs,
            "point_verdict": ("互斥（三面两两全不一致）" if all(v == "不一致" for v in pairs.values())
                              else "存在一致对" if any(v == "一致" for v in pairs.values()) else "部分不一致")}

# ---------------------------------------------------------------- 测试点集
def main():
    t0 = time.time()
    rng = random.Random(SEED)               # 种子先钉·确定性
    readings = {"meta": {
        "package": "承位A-a 静态数值审计包·散射公式三实现对拍",
        "seat": "鲍勃-实验分析师", "seed": SEED, "tol_rel": TOL,
        "window": "PI 2026-12-03 23:24:53 批量裁决帧兑付窗·C7② 案头四位 A-a",
        "ran_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "discipline": "只标一致/不一致＋机械值登记·0 自动改写行为判点·0 接训练·0 判读 0 释义（判定权 PI）",
        "source_carriers": CARRIERS,
    }}

    # ① 固定网格（resonance detuning=0）
    grid = [cmp_point(g_c, g_a)
            for g_c in (0.1, 0.5, 1.0, 2.0, 5.0)
            for g_a in (0.0, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0)]
    # ①b 种子钉定随机点（log-uniform·E-1「随机」轴·确定性）
    rand = []
    for _ in range(10):
        g_c = round(10 ** rng.uniform(-1, 0.7), 6)   # 0.1 ~ ~5
        g_a = round(10 ** rng.uniform(-6, 1.0), 6)   # 1e-6 ~ 10（含跨分支近 0+ 侧）
        rand.append(cmp_point(g_c, g_a))
    # ② η 点 (1,1)
    eta = cmp_point(1.0, 1.0)
    # ③ g_a=0 跳变探针（g_c=1·振幅面 t 对照）
    j0, jp = face_code(1.0, 0.0)["_t"], face_code(1.0, 1e-6)["_t"]
    jm0, jmp = face_main(1.0, 0.0)["T"] ** 0.5, face_main(1.0, 1e-6)["T"] ** 0.5
    jv0, jvp = face_vis(1.0, 0.0)["T"] ** 0.5, face_vis(1.0, 1e-6)["T"] ** 0.5
    jump = {
        "probe": "g_a: 0 → 1e-6（g_c=1·振幅面 t）",
        "face_code(代码)": {"t(g_a=0)": j0, "t(g_a=1e-6)": jp,
                            "mark": "有跳变" if abs(j0 - jp) > 1e-3 else "无跳变"},
        "face_main(正文)": {"t(g_a=0)": jm0, "t(g_a=1e-6)": jmp,
                            "mark": "有跳变" if abs(jm0 - jmp) > 1e-3 else "无跳变"},
        "face_vis(可视化)": {"t(g_a=0)": jv0, "t(g_a=1e-6)": jvp,
                             "mark": "有跳变" if abs(jv0 - jvp) > 1e-3 else "无跳变"},
    }
    # ④ 封闭极限守恒（g_a=0·T+R+A=1）
    conserve = {}
    for name, fn in [("face_main(正文)", face_main),
                     ("face_code(代码)", lambda g, a: {k: v for k, v in face_code(g, a).items() if not k.startswith("_")}),
                     ("face_vis(可视化)", face_vis)]:
        v = fn(1.0, 0.0)
        s = v["T"] + v["R"] + v["A"]
        conserve[name] = {"sum": round(s, 12), "mark": "守恒" if abs(s - 1.0) <= TOL else "不守恒"}
    # ⑤ g_a→∞ 渐近（g_c=1·透射概率趋势登记）
    asy = {}
    for name, fn in [("face_main(正文)", face_main),
                     ("face_code(代码)", lambda g, a: {k: v for k, v in face_code(g, a).items() if not k.startswith("_")}),
                     ("face_vis(可视化)", face_vis)]:
        v50, v100 = fn(1.0, 50.0), fn(1.0, 100.0)
        asy[name] = {"T(g_a=50)": v50["T"], "T(g_a=100)": v100["T"],
                     "trend_mark": "趋0" if v100["T"] < v50["T"] and v100["T"] < 1e-6
                                   else ("趋1" if v100["T"] > 0.9 else "其他")}
    # ⑥ 跨分支连续性（代码面 g_a→0+ 微步扫描·振幅 t）
    cont, prev = [], None
    for ga in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1):
        t = face_code(1.0, ga)["_t"]
        cont.append({"g_a": ga, "t": t,
                     "step_mark": "—" if prev is None else ("连续" if abs(t - prev) < 0.05 else "非连续小步")})
        prev = t

    readings["panel1_fixed_grid"] = {"n_points": len(grid), "points": grid}
    readings["panel2_random_seed_pinned"] = {"n_points": len(rand), "points": rand}
    readings["panel3_eta_point"] = eta
    readings["panel4_ga0_jump_probe"] = jump
    readings["panel5_closed_limit_conservation"] = conserve
    readings["panel6_asymptotic_ga_inf"] = asy
    readings["panel7_cross_branch_continuity_code_face"] = cont

    def count_marks(panels):
        c = {"一致": 0, "不一致": 0}
        for p in panels:
            for m in p["pairwise_marks"].values():
                c[m] += 1
        return c
    readings["summary_counts_only"] = {
        "fixed_grid_pairwise": count_marks(grid),
        "random_pairwise": count_marks(rand),
        "eta_point_pairwise": eta["pairwise_marks"],
        "note": "本汇总只计「一致/不一致」标记数·0 胜负判定 0 释义·三套面取舍/修正权 PI",
    }
    readings["meta"]["wall_s"] = round(time.time() - t0, 2)

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(readings, f, ensure_ascii=False, indent=1)
    print("WROTE", OUT_PATH)
    print("fixed_grid marks:", readings["summary_counts_only"]["fixed_grid_pairwise"])
    print("random marks:", readings["summary_counts_only"]["random_pairwise"])
    print("eta verdict:", eta["point_verdict"])
    print("jump marks:", {k: v["mark"] for k, v in jump.items() if k.startswith("face")})
    print("conservation:", {k: v["mark"] for k, v in conserve.items()})
    print("asymptotic trend:", {k: v["trend_mark"] for k, v in asy.items()})

if __name__ == "__main__":
    main()
