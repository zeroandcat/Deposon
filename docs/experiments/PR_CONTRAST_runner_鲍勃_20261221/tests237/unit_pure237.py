# -*- coding: utf-8 -*-
"""unit_pure237.py — 队237 纯函数单元核（承 unit_pure236·exec 修订Ⅲ runner 至 END PURE 截断点·0 触模型·0 profile）·R1/R2/R4/R5/R6/R10/R11 判点"""
import os, sys, math, numpy as np
os.environ.pop("PRCONTRAST_PROFILE", None)
SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "run_pr_contrast237.py")
src = open(SRC, encoding="utf-8").read(); cut = src.index("# ---- END PURE SECTION"); ns = {"__name__": "pure237", "__file__": SRC}
exec(compile(src[:cut], SRC, "exec"), ns)
F, T, AE, L, B, BC = ns["four_cond"], ns["tost"], ns["a_equiv"], ns["label_of"], ns["bm25_scores"], ns["build_ctx"]
ok = []
def chk(name, cond): ok.append((name, bool(cond))); print(("PASS " if cond else "FAIL ") + name)
# R5 甲：se=0 ∧ mean≠0 → 退化单列；se=0 ∧ mean=0 → 全零单列；均 0 归「可观测」
r = F([0.02] * 6, True, 1e-3, True); chk("R5 se=0∧mean≠0→退化·0 入合取", r["verdict"].startswith("退化") and r["degenerate"] == "nonzero" and math.isnan(r["p_two_sided"]))
r = F([0.0] * 6, True, 1e-3, True); chk("R5 se=0∧mean=0→全零·0 入合取", r["verdict"].startswith("全零") and r["degenerate"] == "zero")
# R1 甲：a∧b 不达→未获支持（0 占位）；a∧b 达∧τ 缺位（D 量纲）→占位候 τ；τ 在档→可观测
r = F([0.01, -0.02, 0.03, -0.01, 0.02, 0.0], True, None, True); chk("R1 a∧b 不达∧τ 缺位→未获支持（非占位）", r["verdict"] == "未获支持")
big = [0.9, 1.1, 1.0, 0.95, 1.05, 1.2]; r = F(big, True, None, True); chk("R1 a∧b 达∧c 不可判（D 量纲）→占位候 τ", r["verdict"].startswith("占位候 τ"))
r = F(big, True, 1e-3, True); chk("R1 τ 在档四条件全达→可观测", r["verdict"].startswith("可观测"))
r = F(big, False, 1e-3, True); chk("R4 方向不达→未获支持（方向≠「不相等」）", r["verdict"] == "未获支持")
# R4 乙：非 D 量纲→条件 c 不适用·τ None 亦 0 占位
r = F(big, True, None, False); chk("R4 乙 非 D 量纲→c 不适用·0 占位·可观测", r["cond"]["c_ci_lower_gt_tau"].startswith("不适用") and r["verdict"].startswith("可观测"))
chk("R4 I-4 方向另钉＝绝对偏离", ns["direction_ok"]("I-4", [-3.0, -2.0], [1.0, 2.0]) and not ns["direction_ok"]("I-1", [1.0, 1.0], [1.0, 1.0]))
# R6 甲：等价 90% CI·分离 95% CI·两 CI 并登
r = T([0.001, -0.002, 0.0015, -0.001, 0.0005, 0.0], 0.05); chk("R6 90% CI 在界内→无显著分离", r["verdict"].startswith("无显著分离") and "ci95" in r and "ci90" in r)
r = T(big, 0.05); chk("R6 95% CI 整体在界外→有分离", r["verdict"].startswith("有分离"))
x = [0.02, 0.04, 0.06, 0.03, 0.05, 0.04]; r = T(x, 0.05); chk("R6 90% CI 跨界∧95% CI 跨界→未决（两 CI 并登）", r["verdict"].startswith("未决") and r["ci95"][0] < 0.05 <= r["ci90"][1])
# R10：A-等价 触发／不触发
r = AE([0.004, 0.002, 0.003, 0.001, 0.005, 0.002], 0.05, True); chk("R10 A-等价触发（率类·|mean|<界∧CI 上界<5%）", r["A_equiv"] is True)
r = AE([0.03, 0.06, 0.02, 0.07, 0.04, 0.05], 0.05, True); chk("R10 A-等价不触发（率类 CI 上界≥5%）", r["A_equiv"] is False)
r = AE([0.2, 0.4, 0.1, 0.3, 0.5, 0.25], 0.05, False); chk("R10 A-等价不触发（非率类 |mean|≥界）", r["A_equiv"] is False)
# R2 甲：label_v1 抽取
chk("R2 label_v1 首句·去空白·casefold", L("I am  a habit cell.\nMore text") == "iamahabitcell." and L("我是一个习惯细胞。后续") == "我是一个习惯细胞。" and L("no punct") == "nopunct")
# R11 甲：BM25 含 idf（罕见词得分＞常见词）＋零命＋超长截断
cw = [["the", "cat", "sat"], ["the", "dog", "ran"], ["the", "fish", "swam"], ["the", "bird", "flew"], ["the", "zxqv", "odd"], ["the", "zxqv", "two"]]
s_rare = B(["zxqv"], cw, 1.5, 0.75); s_common = B(["the"], cw, 1.5, 0.75)
chk("R11 BM25 含 idf·罕见词得分＞常见词", max(s_rare) > max(s_common) and s_rare[0] == 0.0 and max(s_common) > 0)
chk("R11 零命例＝全 0 分", all(v == 0.0 for v in B(["qqqqzzzz"], cw, 1.5, 0.75)))
ctx, tr = BC([[1] * 16, [2] * 16, [3] * 16], [9] * 10, 16, 100); chk("R11 超长例→自头部截断·trunc=True·长度=cap-TRUNC", tr and len(ctx) == 100 - ns["TRUNC"])
ctx, tr = BC([[1] * 16], [9] * 5, 16, 100); chk("R11 常规例→trunc=False", (not tr) and len(ctx) == 21)
chk("R14 S8 build_ctx 截断位＝实际截断口径", BC([[1] * 40], [], 16, 1000)[1] is False)
n_fail = [k for k, v in ok if not v]; print("UNIT_PURE236 %s pass=%d/%d" % ("PASS" if not n_fail else "FAIL", len(ok) - len(n_fail), len(ok))); sys.exit(1 if n_fail else 0)
