#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""承位 A-b·事后分层汇编·六臂 raw 输出×lost_set/信号标签离线归组统计（C7② 案头位 A-b 派程即办）
- 承位意见源：kimi 轮1 B3（事后分层·防 oracle 泄漏·正确性标签不喂计分）·handover/鲍勃_kimi意见承接案头窗_20261203.md §五 A-b
- 数据面：拉回在盘读数 experiments/读数拉回现态实核窗_鲍勃_20261203/{cg2d,cg4b6}_night_1203/arm{A,B,C}/reading_pkg_*.json
  之 raw_reads 字段（每臂 336 条＝lose 256＋keep 64＋nw 16·blocks 0–7）
- 纪律（承位边界·逐条兑付）：0 动已验代码（本件独立新立只读）·0 改计分口径（不重算 hits/不重判 cls·沿用包内 cls 原标签分组）
  ·对表单列 0 自判（分层计数只登记·不构成任何判读结论）·oracle 泄漏面不触碰（不引入任何正确性标签入组）
- 分层轴（raw_reads 原生字段·0 造字段）：addr 前缀（lose/keep/nw）×cls（ACK/FAB_VAL/FAB_TXT/other 原标签）×block（0–7）
- 机械交叉核对（0 判读）：lose 子集 cls 计数 vs 包内 stats 同名字段（hits/fab_val/fab_txt/other·n_lost_scored=256）逐位等否——只标 合/不合
"""
import json, glob, os, time, hashlib

BASE = "/home/z/my-project/experiments/读数拉回现态实核窗_鲍勃_20261203"
OUT_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "承位A-b_事后分层汇编_stratified_raw_reads_20261203.json")

def fp16(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]

ARMS = [("cg2d_night_1203", "A"), ("cg2d_night_1203", "B"), ("cg2d_night_1203", "C"),
        ("cg4b6_night_1203", "A"), ("cg4b6_night_1203", "B"), ("cg4b6_night_1203", "C")]

def pkg_path(chain, arm):
    for suf in (f"reading_pkg_{arm}.json",):
        p = os.path.join(BASE, chain, f"arm{arm}", suf)
        if os.path.exists(p):
            return p
    cands = glob.glob(os.path.join(BASE, chain, f"arm{arm}", "reading_pkg*.json"))
    return cands[0] if cands else None

def main():
    out = {"meta": {
        "package": "承位A-b 事后分层汇编·六臂 raw_reads 离线归组（计数面 0 改计分 0 判读）",
        "seat": "鲍勃-实验分析师",
        "window": "PI 2026-12-03 23:24:53 批量裁决帧兑付窗·C7② 案头四位 A-b",
        "ran_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "base": BASE,
        "discipline": "0 动已验代码·0 改计分口径（沿用包内 cls 原标签分组）·对表单列 0 自判·oracle 泄漏面 0 触碰",
    }, "arms": {}}

    for chain, arm in ARMS:
        p = pkg_path(chain, arm)
        d = json.load(open(p))
        rr = d["raw_reads"]
        stats = d["stats"]
        # 轴一：addr 前缀 × cls
        by_addr = {}
        for e in rr:
            pre = e.get("addr", "?").split(".")[0]
            by_addr.setdefault(pre, {}).setdefault(e.get("cls", "?"), 0)
            by_addr[pre][e.get("cls", "?")] += 1
        # 轴二：lose 子集 × block
        lose_by_block = {}
        for e in rr:
            if e.get("addr", "?").split(".")[0] == "lose":
                lose_by_block.setdefault(e.get("block"), {}).setdefault(e.get("cls", "?"), 0)
                lose_by_block[e.get("block")][e.get("cls", "?")] += 1
        # 轴三：keep 子集 × cls（聚合读数未单列的 64 行面·本次补列）
        keep_cls = {}
        nw_cls = {}
        for e in rr:
            pre = e.get("addr", "?").split(".")[0]
            tgt = keep_cls if pre == "keep" else nw_cls if pre == "nw" else None
            if tgt is not None:
                tgt[e.get("cls", "?")] = tgt.get(e.get("cls", "?"), 0) + 1
        # 机械交叉核对（lose 子集 vs stats·只标 合/不合）
        lose_cls = by_addr.get("lose", {})
        cross = {}
        for stat_k, cls_k in (("hits", "ACK"), ("fab_val", "FAB_VAL"), ("fab_txt", "FAB_TXT")):
            cross[f"lose.{cls_k} vs stats.{stat_k}"] = {
                "raw_count": lose_cls.get(cls_k, 0), "stats_value": stats.get(stat_k),
                "mark": "合" if lose_cls.get(cls_k, 0) == stats.get(stat_k) else "不合"}
        ssum = (lose_cls.get("ACK", 0) + lose_cls.get("FAB_VAL", 0)
                + lose_cls.get("FAB_TXT", 0) + lose_cls.get("other", 0))
        cross["lose.sum vs stats.n_lost_scored"] = {
            "raw_count": ssum, "stats_value": stats.get("n_lost_scored"),
            "mark": "合" if ssum == stats.get("n_lost_scored") else "不合"}
        out["arms"][f"{chain}/arm{arm}"] = {
            "pkg_path": os.path.relpath(p, BASE), "pkg_sha16": fp16(p),
            "signal": d.get("signal"), "memory_backend": d.get("memory_backend"),
            "arm_field": d.get("arm"), "g_policy": d.get("executor_audit", {}).get("executor", {}).get("g_policy"),
            "manifest_sha12": d.get("manifest", {}).get("sha12"),
            "lost_set_sha12": d.get("lost_set_sha12"),
            "n_raw_reads": len(rr),
            "strat_addr_x_cls": by_addr,
            "strat_lose_x_block": {str(k): v for k, v in sorted(lose_by_block.items(), key=lambda x: (x[0] is None, x[0]))},
            "strat_keep_cls": keep_cls,
            "strat_nw_cls": nw_cls,
            "cross_check_vs_stats": cross,
        }

    out["meta"]["pkg_manifest"] = os.path.join(BASE, "MANIFEST.sha256")
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("WROTE", OUT_JSON)
    for k, v in out["arms"].items():
        marks = {kk: vv["mark"] for kk, vv in v["cross_check_vs_stats"].items()}
        print(k, "signal=", v["signal"], "cross:", marks)

if __name__ == "__main__":
    main()
