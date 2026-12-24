#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队371｜C1/C2 probe 集冻结件生成器（鲍勃-实验分析师·纯案头 CPU·0 读数·生成式可复算）

性质＝预注册拟定值·未生效（生效＝主控验收达〔A.45〕·翻案权 PI〔A.46〕）。
* 每个 probe＝{上下文键 ctx_key·扰动向量 u（8 维）·坐标 mask（8 位 0/1）·有效向量 u_eff＝u⊙mask}。
* 生成式＝torch.randn(8, Generator(cpu).manual_seed(seed))（与在册运行器 u0 生成式同形·run_pr_outlook336.py `8050a367d4df27cf` L573）。
  P00＝在册 u0 原形（seed＝SEEDS2[0]+7＝20261229·raw）；P01＝u0 单位化形；P02–P07＝固定 seed 的单位向量×冻结 mask。
* 本件 0 含任何读数；复算径＝`python3 gen_probe_freeze371.py`（stdout 与冻结件 payload 逐字节同）。
* 本地脚本名 0 与标准库同名〔红线〕。
"""
import hashlib
import json
import sys

import torch

SCHEMA = "pre371_c1c2_probe_freeze_v1"
SEEDS2_0 = 20261222                 # 骨架 run_pr_outlook295.py SEEDS2[0]（常量逐字承引）
BASE_SEED = 20261224                # 队371 拟定基（P02–P07）
EPS_IN_ARCHIVE = 1e-2               # 在册运行器 --eps 默认（逐字承引·口径 0 改）
MASKS = [
    ("P00", SEEDS2_0 + 7, "11111111", "raw", "在册 u0 原形（承 run_pr_outlook336 u0·衔接 probe）"),
    ("P01", SEEDS2_0 + 7, "11111111", "unit", "u0 单位化形（‖u‖=1·回应 review294 检出：在册探针‖u‖=3.0487 非单位向量）"),
    ("P02", BASE_SEED + 2, "11110000", "unit", "仅束 1 成员行（rows 0–3）"),
    ("P03", BASE_SEED + 3, "00001111", "unit", "仅束 2 成员行（rows 4–7）"),
    ("P04", BASE_SEED + 4, "10101010", "unit", "交错半稀疏"),
    ("P05", BASE_SEED + 5, "01010101", "unit", "交错半稀疏（互补）"),
    ("P06", BASE_SEED + 6, "11001100", "unit", "成对稀疏"),
    ("P07", BASE_SEED + 7, "10000000", "unit", "单坐标·g_u=0＝零注入对照（门须静默）"),
]


def raw_u(seed):
    return torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(seed))


def build():
    probes = []
    for pid, seed, mask, norm, note in MASKS:
        u_raw = raw_u(seed)
        nrm = float(u_raw.norm())
        u = [float(x) for x in (u_raw / u_raw.norm() if norm == "unit" else u_raw)]
        m = [int(c) for c in mask]
        u_eff = [u[i] * m[i] for i in range(8)]
        g = 0.5 * (sum(x * x for x in u_eff) ** 2 - sum(x ** 4 for x in u_eff))
        probes.append({"id": pid, "gen_seed": seed, "ctx_key": "dev0", "normalization": norm, "u_raw_norm": nrm,
                       "u": u, "mask": m, "u_eff": u_eff, "g_u": g, "n_active": sum(m), "note": note})
    return {"schema": SCHEMA, "n_probes": len(probes), "eps": EPS_IN_ARCHIVE,
            "assign": "Machine.assign_default()（[1,i%4]×4＋[2,i%4]×4·在册运行器逐字承引）",
            "readout_convention": "扰动式＝成员行×(1+eps·u_eff[i])（run_pr_outlook336 perturbed_states 口径 0 改）；A9 注入 g 取 u_eff",
            "state_set": {"n_states": 10, "rule": "SEEDS2[0::4] 等距取 10 态（跑前钉·非按数据择）·拟定·未生效"},
            "n_unit": {"value": 80, "formula": "n_probes(8)×n_states(10)", "status": "拟定·未生效"},
            "cp_arithmetic": {"injection_all_detected_lower_n8": 0.025 ** (1 / 8), "injection_all_detected_lower_n15": 0.025 ** (1 / 15),
                              "additive_zero_false_upper_n8": 1 - 0.025 ** (1 / 8), "additive_zero_false_upper_n71": 1 - 0.025 ** (1 / 71),
                              "additive_zero_false_upper_n72": 1 - 0.025 ** (1 / 72), "lower_n80": 0.025 ** (1 / 80), "upper_n80": 1 - 0.025 ** (1 / 80),
                              "formula": "Clopper–Pearson 95%：k=n 下界＝0.025^(1/n)；k=0 上界＝1−0.025^(1/n)（骨架 cp_interval 同式·案头算术）"},
            "probes": probes}


def canon(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def main():
    payload = build()
    sha = hashlib.sha256(canon(payload).encode("utf-8")).hexdigest()[:16]
    print(json.dumps({"schema": SCHEMA, "generator": "gen_probe_freeze371.py", "payload_sha16": sha, "payload": payload},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
