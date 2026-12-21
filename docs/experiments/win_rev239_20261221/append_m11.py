#!/usr/bin/env python3
# 队239·执行书尾追 M11（append-only·前缀 9,248 B 恒等核·0 含值）
import hashlib, os, sys, time
BASE = "/home/z/my-project"
REV = os.path.join(BASE, "experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_修订Ⅲ_文字面同步_队239_20261221.md")
EXE = os.path.join(BASE, "experiments/PR_CONTRAST_runner_鲍勃_20261221/有卡窗执行书草案_PRCONTRAST_队208_20261221.md")
PREFIX_B = 9248
PREFIX_SHA16 = "6ea32fe9773a46e4"
OLD_SHA16 = "58d9a9c2f5223db6"
OLD_LINES = 76

def sha16(p, nbytes=None):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        h.update(f.read() if nbytes is None else f.read(nbytes))
    return h.hexdigest()[:16]

rev_sha = sha16(REV)
with open(REV, "rb") as f:
    rev_lines = f.read().count(b"\n")
exe_old = open(EXE, "rb").read()
assert len(exe_old) == 14140, len(exe_old)
assert hashlib.sha256(exe_old).hexdigest()[:16] == OLD_SHA16, "执行书窗前值不符"
assert exe_old.count(b"\n") == OLD_LINES
assert hashlib.sha256(exe_old[:PREFIX_B]).hexdigest()[:16] == PREFIX_SHA16, "前缀失配"
assert exe_old.endswith(b"\n")
assert "M11" not in exe_old.decode("utf-8"), "M11 已在档·拒重复追加"

block = """
---

## 七、[修正·队239 追加]（append-only·2026-12-21 20:5x·鲍勃-实验分析师·实体 6af676c5ba1be9017e5fe8c7·第 323 例·令源＝主控队237 验收回执 §三.1 [A.45 定谳]「判死线② 文字面同步＝须同步·独立新立修订Ⅲ文字面同步件（0 值面）」采乙读·上文 §一–§六 原文 0 改）

> **人话**：预注册定稿件里「超时就停」的文字已经和 runner 实际行为（超时只记录不停）对不上，但定稿件是 runner 指纹钉定的真源、不能动。所以另立一份「修订Ⅲ文字面同步件」把读法写清，并在点火前加一道门：开窗前先核这份同步件的指纹——不在或对不上，就不点火。

| # | [修正] 位 | 原读法（上文·承录 0 改） | 队239 钉定读法（以本节为准） |
|---|---|---|---|
| M11 | §一 前置门（增列·点火前·位＝#1 之后、T_FIRE 之前） | 无（队237 验收前＝修订Ⅲ文字面同步件 0 件） | **开窗前核修订Ⅲ文字面同步件指纹（以队239 K1 为准）·缺位／不符 fail-loud 0 点火**。件＝`experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CONTRAST_ARM_修订Ⅲ_文字面同步_队239_20261221.md`·sha16＝`__SHA16__`（__LINES__ 行·全值与 mtime 见队239 K1 §七）·核法＝`sha256sum` 前 16 位对表＋行数对表·核达记录入窗 K1（全值）。**定稿件双钉 0 变**（`PRCONTRAST_PREREG_NAME=预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md`＋`PRCONTRAST_PREREG_SHA16=ef1fff149024c959`）·修订Ⅲ件 0 入 runner 双钉·0 入 t0/t1 钉定面（由本门独立承载）。同步内容＝判死线② 资源/预算子句运行读法（R1 wall 90 min／R2 开机窗 ≤1.5 h·硬帽 2.0 h＝规划面登记·0 mid-run stop／R5 D7 余量＝规划面知情／R6「硬帽倒计时止损」限点火前）·写盘 2 GB 闸 fail-loud 与统计判死线/等价界/门限/值面逐条 0 变·披露句＝引用本臂读数时须注「资源子句于点火前经修订Ⅲ同步（非值面）」。 |

- **执行前置门同步**：§一 表位序＝#1 → **M11** → #2–#8；M7/M8（§六）读法与修订Ⅲ件 R1/R2/R5/R6 同源·以修订Ⅲ件为预注册文字面真源。
- **本节 0 机面动作**（0 SSH 0 开机 0 点火 0 下载）。

——鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·队239·第 323 例·[修正] 追加段·编排位＝主控〔A.32〕
""".replace("__SHA16__", rev_sha).replace("__LINES__", str(rev_lines))

with open(EXE, "ab") as f:
    f.write(block.encode("utf-8"))
exe_new = open(EXE, "rb").read()
assert exe_new[:len(exe_old)] == exe_old, "前缀字节不恒等"
print("rev_sha16=%s rev_lines=%d" % (rev_sha, rev_lines))
print("exe_prefix_ok=%s" % (hashlib.sha256(exe_new[:PREFIX_B]).hexdigest()[:16] == PREFIX_SHA16))
print("exe_new_sha16=%s exe_new_full=%s exe_new_lines=%d exe_new_bytes=%d mtime=%s" % (
    hashlib.sha256(exe_new).hexdigest()[:16], hashlib.sha256(exe_new).hexdigest(),
    exe_new.count(b"\n"), len(exe_new), time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(os.path.getmtime(EXE)))))
