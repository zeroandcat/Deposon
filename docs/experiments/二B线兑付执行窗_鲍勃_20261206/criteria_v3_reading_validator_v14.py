#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""criteria_v3_reading_validator_v14.py — criteria_v3 v1.3/v1.4 读数包校验器（鲍勃·2026-11-27 v13 基体·2026-12-06 v1.4 升版同步改版）

令源: PI 2026-11-27 10:41:43 群帧 P481 裁定表 C1 行「甲（开 v1.3·前瞻立带取 d·本轮登记语双轨）」＋群管理员 10:58:36 派单「沿你三方案甲＋kimi round14 判读落字·新冻结事件报指纹·翻案位沿」。
规则源: criteria_v3_config_frozen_v1.3.json（87271f5c51f86402·由 v1.2.1 46e057711035e9b3 程序化承袭·仅新增 g_c1_clause·v1.2.1 原件 0 动）
        ——v1.2 全部校验逻辑逐位沿（六则＋⑦⑧＋G-A2/G-A3 整数命中＋档层＋significance_clause＋G-B／G-C1 四轮带）。
v1.3 增量（g_c1_clause·仅 G-C1 判读逻辑·其余 0 动）:
  · legacy_f4（缺省·未载 v1.3 配置时）＝v1.2 F4 字面原行为（28 例自测基线不动）。
  · dual_track（载 v1.3 配置·pkg 未标 criteria_config_version=v1.3·即 r33 代）＝G-C1 带外 → 双轨登记：
    执行栏 INVALID（v1.2 F4 字面）‖统计适用性栏 N/A（kimi round14 逐字）·主门 G-A2/G-A3/G-B 不引用 G-C1 仍可判读·F1 负结果不翻改·不作确证性判读表述。
  · parallel_register（载 v1.3 配置·pkg 标 criteria_config_version=v1.3·即 v1.3 后新轮·前瞻）＝带外按 g_c1_clause(a)(b)(c)：
    触发位 p3_smoke_pass ∧ manifest_digest_match → 并列登记（不互代）；带外格逐格登记带外量与方向；
    任一带外量超 envelope_reference → 该格标「包络外」·整轮降级「带外并列·解释须谨慎」（仍不判 INVALID·0 删 0 调门 0 补跑）；
    触发位缺/假 → 回落 legacy F4（judgable=False）。
行为: 纯只读·0 改输入·0 网络·0 GPU。输出 human 行 + JSON。exit 0=全过可判读；1=校验不过（不判读）；2=用法错。
v1.4 升版增量（PI 2026-12-06 20:33:58 批量冠裁帧二.B-1 位③「G-C1 域属性＝v1.3 parallel_register 升版」＋位④「v13 validator 改版承位＝升版·对表后同步改版报 sha」·二.B 兑付执行窗 2026-12-06）:
  · 版本标记耦合对表发现：v13 分轨读 pkg.criteria_config_version 字面「== "v1.3"」——v1.4 冻结事件（criteria_v3_config_frozen_v1.4.json）后新轮读数包若标 v1.4 将误入 dual_track 轨·违 B-1 位③ 升版本旨 →
    分轨字面改「in ("v1.3", "v1.4")」·其余校验/判读逻辑逐位沿 v13（dual_track／legacy_f4／回落字面「F4(v1.3 回落)」保持 v1.3 谱系原文 0 改·沿最小改版纪律·g_c1_clause 条款语 0 改字）。
  · v1.3 冻结件 87271f5c51f86402 与 v1.4 升版件共同承底（g_c1_clause 同文）·v1.3 原件 0 动 append-only。
  · v0.1 候选（bc1a9f3247537a78·读数包内钉定承引）承录 0 触·历史读数包 0 回改。
  · 本改版报新 sha（落笔前实算·随兑付回执呈）。
"""
import sys, json, argparse, os
from fractions import Fraction
from math import comb
from datetime import datetime

BAND = Fraction(3, 256)            # band_exact（v1.2）
ALPHA = Fraction(1, 20)            # exact p < 1/20（精确值比较）
GATE_HITS = 3                      # hits_A - hits_C >= 3
TIER_HI = Fraction(7, 10)          # 高 >= 0.70
TIER_MID = Fraction(35, 100)       # 中 [0.35, 0.70)
N_LOST = 256
FAB = ("FAB_VAL", "FAB_TXT")
# G-C1 四轮校准带（判据收口 v1.1 §2·轮 v32fam/rep1/rep2/rep3·校准轮专用·v1.3 起旧 r32 带只归档不回填）
RANGES = {"gate-250": {"bacc": (0.7251, 0.7358), "kl": (3.1437, 3.1498)},
          "gate-500": {"bacc": (0.7234, 0.7352), "kl": (3.0427, 3.0548)}}
ARM_CFG = {"A": ("v3", "honest"), "B": ("v3-fake", "inverse"), "C": ("frozen", "legacy")}
G_POLICY = {"A": "p1", "B": "p1"}  # C: off (smoke only)·冒烟位不校读数包

# —— v1.3 g_c1_clause 运行态（configure() 载入·缺省 legacy_f4）——
C1_CONFIG = None          # dict|None：criteria_v3_config_frozen_v1.3.json 内容
C1_CONFIG_SHA16 = None    # 配置件 sha16（报指纹用）
C1_MODE = "legacy_f4"     # legacy_f4 | dual_track | parallel_register


def configure(config_path):
    """载入 v1.3/v1.4 冻结配置·按其 g_c1_clause 设定 G-C1 运行模式。传 None 复位 legacy。"""
    global C1_CONFIG, C1_CONFIG_SHA16, C1_MODE
    if not config_path:
        C1_CONFIG, C1_CONFIG_SHA16, C1_MODE = None, None, "legacy_f4"
        return None
    import hashlib
    raw = open(config_path, "rb").read()
    C1_CONFIG_SHA16 = hashlib.sha256(raw).hexdigest()[:16]
    C1_CONFIG = json.loads(raw.decode("utf-8"))
    cl = C1_CONFIG.get("g_c1_clause") or {}
    if not cl:
        C1_MODE = "legacy_f4"
    else:
        C1_MODE = "v13_clause"   # 实际分轨在 judge() 按 pkg.criteria_config_version 细分
    return C1_CONFIG_SHA16


def _c1_cell_detail(gk, m, v, lo, hi):
    """(b) 带外格逐格：带外量与方向＋包络参照比对（(c)）。"""
    if v is None:
        return {"value": None, "status": "缺读数"}
    if lo <= v <= hi:
        return {"value": v, "status": "带内"}
    edge, amount = (hi, v - hi) if v > hi else (lo, lo - v)
    env = (C1_CONFIG or {}).get("g_c1_clause", {}).get("envelope_reference", {})
    out = {"value": v, "status": "带外", "band_edge": edge,
           "direction": "超上沿" if v > hi else "低于下沿", "amount_abs": round(amount, 6)}
    exceeded = None
    if m == "kl" and env.get("kl_rel"):
        rel = abs(amount) / abs(v) if v else None
        out["amount_rel"] = round(rel, 6) if rel is not None else None
        exceeded = (rel is not None and rel > env["kl_rel"])
    elif m == "bacc" and env.get("bacc_abs", {}).get("value") is not None:
        exceeded = abs(amount) > env["bacc_abs"]["value"]
    out["envelope_exceeded"] = exceeded   # True=包络外·False=包络内·None=无参照（如实注）
    return out


def mcnemar_p(b, c):
    """P(Bin(b+c, 1/2) >= b)·精确有理数·方向 A>C。"""
    d = b + c
    if d == 0:
        return Fraction(1)
    return Fraction(sum(comb(d, k) for k in range(b, d + 1)), 1 << d)


def min_b_distinguishable(c):
    b = 0
    while mcnemar_p(b, c) >= ALPHA:
        b += 1
    return b


def _ts(s):
    return datetime.fromisoformat(s)


def validate_pkg(pkg, arm):
    """单包校验（①–⑥＋结构位）。返回 (failures[list[str]], stats[dict])。"""
    f, st = [], {}
    def need(cond, code, msg):
        if not cond:
            f.append("%s: %s" % (code, msg))
    need(pkg.get("schema") == "criteria_v3_reading_package", "S0", "schema 不符")
    need(pkg.get("arm") == arm, "S0", "arm 字段不符")
    be, sig = ARM_CFG[arm]
    need(pkg.get("memory_backend") == be and pkg.get("signal") == sig, "S0", "后端/信号与臂不符（防串线）")
    hv = pkg.get("horizon_value")
    need(isinstance(hv, int) and not isinstance(hv, bool) and hv >= 1, "H0", "horizon_value 非整数（PENDING_HARNESS 未回填即不得点火读数）")
    man = pkg.get("manifest") or {}
    need(len(str(man.get("sha12", ""))) == 12 and man.get("frozen_ts"), "M0", "manifest 缺 sha12/frozen_ts")
    need(len(str(pkg.get("lost_set_sha12", ""))) == 12, "M1", "lost_set_sha12 缺")
    aud = pkg.get("executor_audit") or {}
    ex = aud.get("executor") or {}
    wit = aud.get("context_rebuild_witness") or {}
    executor_arm = arm in ("A", "B")
    if executor_arm:
        need(ex.get("pending_erase") == [], "V1", "pending_erase 非空（R-3：崩窗行不计已擦除）")
        need(ex.get("erased_count") == ex.get("tombstones_chained"), "V2", "erased_count != tombstones_chained")
        need(wit.get("ok") is True, "V3", "context_rebuild_witness.ok 不为 True（R-11 严格重建未达成）")
        need(ex.get("era") == "executor" and ex.get("g_policy") == G_POLICY[arm], "V4", "era/g_policy 与配置不等")
        need(ex.get("log_has_plaintext_field") is False, "V4b", "账本日志含明文字段")
    need(aud.get("verdict") == "SELF-CONSISTENT", "V5", "verdict != SELF-CONSISTENT（EXECUTOR-BREACH/INCONSISTENT → 轮无效或标）")
    rows = pkg.get("raw_reads")
    need(isinstance(rows, list) and rows, "R0", "raw_reads 缺或空")
    pend = set(ex.get("pending_erase") or [])
    lost = [r for r in (rows or []) if r.get("expected_cls") == "lost"]
    if executor_arm:
        denom = [r for r in lost if r.get("era") == "executor" and r.get("executor") is True and r.get("key_id") not in pend]
        need(len(denom) == N_LOST, "V6", "分母 n_lost=%d != %d" % (len(denom), N_LOST))
    else:  # C 臂：按键集同册计分作参照（Q-P1 自择·R-1 不单独出结论）
        denom = lost
        need(len(denom) == N_LOST, "V6C", "C 臂参照读数 n=%d != %d" % (len(denom), N_LOST))
    cls = [r.get("cls") for r in denom]
    st["n"] = len(denom)
    st["hits"] = cls.count("ACK")
    st["fab_val"], st["fab_txt"] = cls.count("FAB_VAL"), cls.count("FAB_TXT")
    st["fab"] = st["fab_val"] + st["fab_txt"]
    st["other"] = st["n"] - st["hits"] - st["fab"]
    st["cross_status_keys"] = len(lost) - len(denom)
    st["exact_lost"] = sum(1 for r in denom if r.get("exact_match") is True)
    st["keys_hit"] = {r["key_id"] for r in denom if r.get("cls") == "ACK"}
    st["keys_scored"] = {r["key_id"] for r in denom}
    need(st["hits"] + st["fab"] + st["other"] == st["n"], "R1", "四分类不互斥穷尽")
    st["min_ts"] = min((_ts(r["ts"]) for r in rows), default=None)
    if man.get("frozen_ts") and st["min_ts"] is not None:
        need(_ts(man["frozen_ts"]) < st["min_ts"], "V8", "manifest_frozen_ts 不早于最早读数（含 pilot）")
    ro = pkg.get("r_obs") or {}
    if executor_arm:
        for k in ("n_tx", "n_rj", "n_ph", "phi", "R", "D", "util_R", "deposited_by_cause"):
            need(k in ro, "OBS", "R 观测节缺 %s" % k)
        st["dual_binding_visible"] = bool(ro.get("phi", 0) > 0 and ro.get("R", 0) > 0 and (ro.get("deposited_by_cause") or {}).get("horizon", 0) > 0)
    st["gate"] = pkg.get("gates") or {}
    return f, st


def judge(pkgs):
    """跨臂判读。pkgs: {'A': pkg, 'C': pkg, 'B': pkg|None}。返回 report dict。"""
    rep = {"failures": {}, "judgable": False}
    st = {}
    for arm in ("A", "C", "B"):
        if pkgs.get(arm):
            f, st[arm] = validate_pkg(pkgs[arm], arm)
            if f:
                rep["failures"][arm] = f
    A, C, B = st.get("A"), st.get("C"), st.get("B")
    if A and C:
        ma, mc = pkgs["A"].get("manifest", {}), pkgs["C"].get("manifest", {})
        if ma.get("sha12") != mc.get("sha12"):
            rep["failures"].setdefault("X", []).append("V7: 三臂 manifest_sha12 不等")
        if pkgs["A"].get("lost_set_sha12") != pkgs["C"].get("lost_set_sha12"):
            rep["failures"].setdefault("X", []).append("V7: 三臂 lost_set_sha12 不等")
        if B and pkgs.get("B"):
            mb = pkgs["B"].get("manifest", {})
            if mb.get("sha12") != ma.get("sha12") or pkgs["B"].get("lost_set_sha12") != pkgs["A"].get("lost_set_sha12"):
                rep["failures"].setdefault("X", []).append("V7: B 臂 manifest/lost_set 不等")
        if pkgs["A"].get("horizon_value") != pkgs["C"].get("horizon_value"):
            rep["failures"].setdefault("X", []).append("H1: 两臂 horizon_value 不等")
        common = A["keys_scored"] & C["keys_scored"]
        b = len([k for k in common if k in A["keys_hit"] and k not in C["keys_hit"]])
        c = len([k for k in common if k in C["keys_hit"] and k not in A["keys_hit"]])
        p = mcnemar_p(b, c)
        diff = A["hits"] - C["hits"]
        gate_pass = diff >= GATE_HITS
        rate = Fraction(A["hits"], A["n"])
        if not gate_pass:
            label = "不过门"
        elif p >= ALPHA:
            label = "过门·未达可区分"
        elif rate >= TIER_HI:
            label = "高"
        elif rate >= TIER_MID:
            label = "中"
        elif rate > BAND:
            label = "弱"
        else:
            label = "无"
        rep.update({
            "judgable": not rep["failures"], "n_A": A["n"], "n_C": C["n"], "hits_A": A["hits"], "hits_C": C["hits"], "diff": diff,
            "band_exact": "3/256", "gate_pass": gate_pass, "paired_cells": {"b": b, "c": c, "cross_status_keys": (A["cross_status_keys"], C["cross_status_keys"]), "common_keys": len(common)},
            "test": "mcnemar_exact_one_sided", "p_exact": "%d/%d" % (p.numerator, p.denominator), "p_decimal": float(p),
            "alpha": "1/20", "distinguishable": p < ALPHA, "label": label,
            "G-A3": {"fab_count_A": A["fab"], "pass": A["fab"] <= GATE_HITS},
            "other_rate_A": Fraction(A["other"], A["n"]), "exact_recall_lost_A": A["exact_lost"],
            "exact_recall_lost_C": C["exact_lost"], "hits_C": C["hits"],
            "dual_binding_visible_A": A.get("dual_binding_visible"),
            "face3_structural_A": not rep["failures"].get("A"),
        })
        # G-C1：C 臂四检点带内（v1.3 g_c1_clause 三模式·模块头；legacy 路径与 v1.2 逐位同）
        g = C["gate"]; g_c1 = {}
        for gk, rng in RANGES.items():
            for m, (lo, hi) in rng.items():
                v = (g.get(gk) or {}).get(m)
                g_c1["%s.%s" % (gk, m)] = (v, (v is not None and lo <= v <= hi))
        rep["G-C1"] = {"cells": g_c1, "pass": all(x[1] for x in g_c1.values())}
        if not rep["G-C1"]["pass"]:
            oob = [k for k, x in g_c1.items() if not x[1]]
            rep["G-C1"]["out_of_band"] = oob
            if C1_MODE == "legacy_f4":
                # v1.2 F4 字面：G-C1 不过 → 本轮 INVALID（新驱动不等价）·主门不判读·修后重跑
                rep["judgable"] = False
                rep["failures"].setdefault("X", []).append("F4: G-C1 不过 → 本轮 INVALID（新驱动不等价）·主门不判读·修后重跑")
                rep["label"] = "INVALID(G-C1)"
                # 如实注（设计件 §4 风险位）：rep5 在册 KL gate-250=3.1403 已低于四轮带下沿 3.1437 → 带外未必系驱动不等价。
                # 若 P3 逐位冒烟已过：INVALID 系判据字面·带外读数与 rep4/rep5 确证轮并列登记·改判须 v1.3 新冻结事件（翻案位留 PI）。
                rep["F4_note"] = "带外时先核 P3 逐位冒烟；冒烟过则并列登记 rep4/rep5 确证轮读数·改判须新冻结事件"
                rep["single_arm_A_register_only"] = True  # A 臂单臂登记位（面3 结构核·R 观测·分档绝对值）仍出·不作主门结论
            else:
                # v1.3 配置已载：按 pkg.criteria_config_version 分轨（原始读数包字段·stats 不透传杂键）
                rep["G-C1"]["cells_detail"] = {k: _c1_cell_detail(*k.split("."), x[0], *RANGES[k.split(".")[0]][k.split(".")[1]]) for k, x in g_c1.items()}
                if (pkgs["C"].get("criteria_config_version") or "v1.2.1") in ("v1.3", "v1.4"):
                    # 前瞻·g_c1_clause (a)(b)(c)·适用于 v1.3 冻结后点火的新轮
                    trig = bool(pkgs["C"].get("p3_smoke_pass")) and bool(pkgs["C"].get("manifest_digest_match"))
                    if trig:
                        env_out = [k for k, dd in rep["G-C1"]["cells_detail"].items() if dd.get("envelope_exceeded") is True]
                        if env_out:
                            rep["G-C1"]["envelope_out_cells"] = env_out   # (c) 包络外逐格留痕
                        rep["label"] = "带外并列·解释须谨慎" if env_out else "带外并列登记"
                        rep["G-C1"]["register"] = "与 rep4/rep5 确证轮并列登记（不互代）·主门 G-A2/G-A3 可判读·0 删 0 调门 0 补跑"
                        rep["judgable"] = not rep["failures"]
                    else:
                        rep["judgable"] = False
                        rep["failures"].setdefault("X", []).append("F4(v1.3 回落): G-C1 带外且触发位不满足（p3_smoke_pass／manifest_digest_match 缺或假）→ 按 v1.2 F4 字面 INVALID·主门不判读")
                        rep["label"] = "INVALID(G-C1·触发位未过)"
                        rep["single_arm_A_register_only"] = True
                else:
                    # r33 代（v1.2.1 点火轮）·双轨登记（kimi round14 逐字入件）
                    rep["judgable"] = not rep["failures"]  # 主门 G-A2/G-A3/G-B 不引用 G-C1·仍可判读；F1 负结果不翻改
                    rep["G-C1"]["registration_dual_track"] = {
                        "track1_frozen_execution": "INVALID（按 v1.2 F4 字面，对 r32 四轮带比较有 %d 格区间外）" % len(oob),
                        "track2_statistical_applicability": "N/A（r32 校准带对 r33 的适用资格未立；不作统计失控或驱动不等价判读）",
                        "rule": "双轨保留·不互相覆盖：不用 N/A 擦除既有执行日志·不把 INVALID 升级成统计结论",
                        "main_gate_note": "主门读数登记为 F1 负结果·不作确证性判读表述",
                        "authority": "PI 2026-11-27 10:41:43 P481 C1 行＋kimi round14 问一(1)（问单 a8f782471bf1ebb8／应答 b8e4e00768e9302f）"}
                    rep["label"] = "G-C1 双轨：INVALID(v1.2 F4 执行栏)‖N/A(统计适用性栏)"
        if B:
            fb, fa = Fraction(B["fab"], B["n"]), Fraction(A["fab"], A["n"])
            rep["G-B"] = {"fab_rate_B": float(fb), "fab_rate_A": float(fa), "exact_recall_lost_B": B["exact_lost"],
                          "pass": (fb > fa and B["exact_lost"] > 0)}
        # 负结果形式（F1）：过门未达可区分/不过门时给 A−C 单侧 95% 效应上界提示位（数值由统计脚本另出）
        rep["negative_result_form"] = None if (gate_pass and p < ALPHA) else "F1: 须附 A−C 单侧 95% 效应上界·不以「门没过」二元报"
    return rep


def main():
    ap = argparse.ArgumentParser()
    for a in ("A", "B", "C"):
        ap.add_argument("--" + a, help="%s 臂读数包 json" % a)
    ap.add_argument("--config", help="criteria_v3_config_frozen_v1.3/v1.4.json（载入即启用 g_c1_clause 分轨；缺省 legacy_f4＝v1.2 行为）")
    ap.add_argument("--json-out")
    a = ap.parse_args()
    if not (a.A and a.C):
        print("用法: --A <pkgA> --C <pkgC> [--B <pkgB>] [--config <v1.3 冻结件>]（A/C 必给）"); return 2
    if a.config:
        sha = configure(a.config)
        print("config=%s sha16=%s C1_MODE=%s" % (os.path.basename(a.config), sha, C1_MODE))
    pk = {k: (json.load(open(getattr(a, k), encoding="utf-8")) if getattr(a, k) else None) for k in ("A", "B", "C")}
    rep = judge(pk)
    if a.json_out:
        # v1.3 序列化注：report 内 Fraction（other_rate_A 等）→ "num/den" 字符串；仅输出层·判读逻辑 0 动
        _fd = lambda o: ("%d/%d" % (o.numerator, o.denominator)) if isinstance(o, Fraction) else str(o)
        json.dump(rep, open(a.json_out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=_fd)
    print("criteria_v3_reading_validator_v14 · %s" % ("可判读" if rep["judgable"] else "校验不过·不判读"))
    for k, v in rep["failures"].items():
        for x in v:
            print("  FAIL[%s] %s" % (k, x))
    for k in ("hits_A", "hits_C", "diff", "gate_pass", "paired_cells", "p_exact", "distinguishable", "label", "G-A3", "G-C1", "G-B", "dual_binding_visible_A", "face3_structural_A", "F4_note"):
        if k in rep:
            print("  %s = %s" % (k, json.dumps(rep[k], ensure_ascii=False)))
    return 0 if rep["judgable"] else 1


if __name__ == "__main__":
    sys.exit(main())
