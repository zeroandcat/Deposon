#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assemble_quiz232.py — 队232 kimi 腿问单拼装（字节精确摘录·manifest 登记·0 改源件）
输出 quiz_request.md ＋ build_manifest.json（每摘录 sha256/行号/字节）"""
import os, json, hashlib
W = "/home/z/my-project/agents/6af675ea2ac8b49dca4b0351/win_gate232_20261221"
ROOT = "/home/z/my-project"
RUNNER = ROOT + "/experiments/PR_CONTRAST_runner_鲍勃_20261221/run_pr_contrast208.py"
PREREG = ROOT + "/experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_草稿_20261220.md"
EXEC = ROOT + "/experiments/PR_CONTRAST_runner_鲍勃_20261221/有卡窗执行书草案_PRCONTRAST_队208_20261221.md"
DRYREG = ROOT + "/experiments/PR_CONTRAST_runner_鲍勃_20261221/干跑预登记_PRCONTRAST208_干跑_20261221.md"
SUMM = ROOT + "/experiments/PR_CONTRAST_runner_鲍勃_20261221/tests/summary.txt"
man = {"excerpts": []}
def lines(p): return open(p, encoding="utf-8").read().split("\n")
def block(path, label, a, b):   # 1-based inclusive
    L = lines(path); txt = "\n".join(L[a-1:b])
    assert txt in open(path, encoding="utf-8").read(), "EXCERPT_NOT_BYTE_EXACT " + label
    man["excerpts"].append({"label": label, "file": os.path.basename(path), "lines": "L%d-%d" % (a, b), "bytes": len(txt.encode("utf-8")),
                            "sha256_16": hashlib.sha256(txt.encode("utf-8")).hexdigest()[:16]})
    return "\n【摘录·%s·原文 %s L%d–%d·verbatim 逐字节】\n\n%s\n" % (label, os.path.basename(path), a, b, txt)
head = """你是「PR_CONTRAST 对照系 runner 双审门」的 kimi 腿挑刺出题席（考题权＝kimi 腿〔A.31〕·证据面·非定谳·定谳归主控验收位）。
任务：对下述（A）runner 源码关键段、（B）预注册修订件候选态条文、（C）有卡窗执行书草案、（D）CPU 干跑矩阵汇总，做**挑刺出题**：
出 10–12 道考题。对象优先级＝① runner 设计值面（I-1 配对规则/标签抽取器占位·I-2 逐温登记·I-3 等价界形制·seed 面取 k=0·τ_num 占位）② 判据实现与预注册条文 §五 的逐条对表（G0/面 A/面 B/必要臂·门限 0 新造）③ 干跑矩阵覆盖面（漏测通路/假阳性面）④ 执行书前置门 8 条与单跑/同窗合并两读。
每题格式（严格三行·机械可验证优先·总长 ≤ 7,000 字·0 寒暄 0 复述材料）：
Q<n>｜问点：一句具体问题（指向文件+段/行号或条文号）
为何要问：一句（风险类型：判死假阳性/假阴性/口径与预注册不一致/漏测通路/占位未钉）
判读口径：达/不达（或「占位候有卡窗」）各一句可机械核对的条件
约束：只基于给定材料出题·0 引入外部事实·0 给出终裁结论·0 新造门限·不做客套总结。全部用中文。
"""
parts = [head]
parts.append(block(RUNNER, "A1 runner 文件头/实现注", 1, 23))
parts.append(block(RUNNER, "A2 runner 值面常量与 profile 读入", 36, 72))
parts.append(block(RUNNER, "A3 runner 出口件清单", 133, 139))
parts.append(block(RUNNER, "A4 runner store 构建与 BM25 检索器", 185, 208))
parts.append(block(RUNNER, "A5 runner I-1 配对规则", 218, 232))
parts.append(block(RUNNER, "A6 runner 读数段（态/探针/生成/I-3/I-4）", 384, 458))
parts.append(block(RUNNER, "A7 runner 统计段（paired/TOST/G0/面A/面B/必要臂）", 460, 518))
parts.append(block(PREREG, "B1 修订件 §二 臂定义与钉定面", 25, 55))
parts.append(block(PREREG, "B2 修订件 §三 指标束", 57, 76))
parts.append(block(PREREG, "B3 修订件 §四 判死线四项", 78, 84))
parts.append(block(PREREG, "B4 修订件 §五 判据（G0/面A/面B/四象限）", 86, 121))
parts.append(block(PREREG, "B5 修订件 §六 出口件", 123, 124))
parts.append(block(PREREG, "B6 修订件 §八 有卡窗执行要件", 131, 138))
parts.append(block(EXEC, "C 执行书草案全文", 1, 38))
parts.append(block(DRYREG, "D1 干跑预登记 §一 判点", 7, 14))
parts.append(block(SUMM, "D2 tests/summary.txt", 1, 11))
out = "".join(parts)
open(os.path.join(W, "quiz_request.md"), "w", encoding="utf-8").write(out)
man["request_bytes"] = len(out.encode("utf-8")); man["request_sha256_16"] = hashlib.sha256(out.encode("utf-8")).hexdigest()[:16]
json.dump(man, open(os.path.join(W, "build_manifest.json"), "w"), ensure_ascii=False, indent=1)
print("OK bytes=%d sha16=%s excerpts=%d" % (man["request_bytes"], man["request_sha256_16"], len(man["excerpts"])))
for e in man["excerpts"]: print(e["label"], e["lines"], e["bytes"], e["sha256_16"])
