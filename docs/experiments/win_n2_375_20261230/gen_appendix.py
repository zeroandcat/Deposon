#!/usr/bin/env python3
# 由 power_n2_recompute.json（复算输出）机械生成附录 md 与 power notebook（0 手填数值）。
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "power_n2_params.json"), encoding="utf-8"))
O = json.load(open(os.path.join(HERE, "power_n2_recompute.json"), encoding="utf-8"))
assert O["status"] == "success", O["status"]
rows = O["rows"]; n40 = [r for r in rows if r["n"] == 40][0]
rc = O["register_table_compare"]; sc = O["selfcheck"]; env = O["environment"]
def tbl(keys):
    h = "| n | " + " | ".join(keys) + " |\n|---:|" + "---:|" * len(keys) + "\n"
    return h + "\n".join("| %d | " % r["n"] + " | ".join("%.4f" % r[k] for k in keys) + " |" for r in rows if r["n"] <= 60)
cols = ["t_star", "P(up<0.5|d=0)", "P(up<0.5|d=0.1)", "P(up<0.5|d=0.2)", "P(up<0.5|d=0.5)", "pow_b(d=0.8)", "pow_b(d=0.5)"]
A = sc["A_mc_kill_reachability_n40_d0"]; B = sc["B_mc_power_b_n40_d0p8"]
md = f"""# N-2｜第 2 轮 power rule 公开可复算附录（定稿候选·队375）

> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7·显式席名署名·统计分析件属席〔A.35/A.47〕）｜队375｜2026-12-30｜**定稿候选·未生效**（采认＝主控〔A.45〕·翻案权 PI〔A.46〕·追认攒批）。
> **令源（verbatim）**＝kimi-k3.1-pro 后续指示 D-06：为第2轮 power rule 补公开可复算附录，列零假设下 $d$ 的分布假设、非中心参数、双侧区间构造、数值例程、容差与从规则到 n=40 的伪代码；若复算不能重现 0.8798 则只标数值核对位并呈主控，不改 n 或 verdict，产出 power notebook 与机器可读参数表（题源＝handover/查理_队330_kimi-dsh后续设计与实验指示清单_20261223.md `8607722f6ae4f2cd`·D-06 行）。
> **底本（只读·0 覆盖）**＝experiments/指示成包_队332_鲍勃_20261224/N-2_power附录_队332_20261224.md `468fdc8cf5c3b60b`/30。
> **数值面声明**＝本件全部数值由同目录 `power_n2_appendix.py` 实算写入 `power_n2_recompute.json` 后机械誊入（0 手填）；第 2 轮读数 0 引用（本附录＝设计输入功效面·非读数）。

## 一、输入表（来源逐件·指纹落笔前实算）

| 件 | sha256 前 16 位 | 角色 |
|---|---|---|
| experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CELL_第2轮修订_队255_20261222.md | `16da55c65a2046e7` | 规则（R2-2）／CI 定义（R2-5）／判死线 真源·L86–92 功效表载 0.8798 |
| agents/6af676c5ba1be9017e5fe8c7/win_pr255_20261222/power255.py | `64a4fa65f4591ed2` | 在册功效脚本（只读对表·本附录脚本 0 import） |
| agents/6af676c5ba1be9017e5fe8c7/win_pr255_20261222/power255_rows.json | `dd31c65047ffe54e` | 在册功效表（对表基准·12 行×7 列） |

**公开冻结位**＝主仓 GitHub `zeroandcat/Deposon` 远端 main 提交 `2e7975b883a2`（队324 推送·回执_主控_队324验收 载值）树内含上述三件镜像（`docs/experiments/…`·镜像件指纹同值〔实算〕）＝第三方仅凭公开件可复算。前置门（公开证据包冻结）＝主控 12-29 14:46 清门·12-30 04:57 派发。

## 二、六项要件（逐项取自在册件·0 新设）

### 1. 零假设下 $d$ 的分布假设
- 统计量：$\\hat d = \\overline{{\\Delta D}}/\\mathrm{{sd}}(\\Delta D)=t_{{obs}}/\\sqrt n$（修订件 R2-5 #2–#4·v2 §四.1 原文式）。
- 假设：逐 seed 配对差 $\\Delta D_i$ 独立同正态（均值 $\\mu$·标准差 $\\sigma$）；$n$＝训练重复数（R2-1：seed＝步缓冲初值噪声注入·$\\sigma_{{init}}=10^{{-2}}$）；探针固定 $u_0=\\mathrm{{uvec}}(\\mathrm{{SEEDS2}}[0])$（R2-3）＝探针方差被固定项吸收、0 入 sd。
- 零假设 $H_0:d_{{true}}=0$：$t_{{obs}}\\sim t_{{n-1}}$（中心 Student t）；一般情形 $t_{{obs}}\\sim\\mathrm{{nct}}(\\nu=n-1,\\,\\delta)$。
- 不外推：$n$ 为固定数据/固定底座下对初始化随机性的重复·非数据抽样重复（修订件 R2-1 统计含义·原样承引）。

### 2. 非中心参数
- $\\delta=d_{{true}}\\sqrt n$·自由度 $\\nu=n-1$。

### 3. 双侧区间构造（甲读·修订件 R2-5 #2 原样）
- $\\delta_L$ 使 $\\mathrm{{nct.cdf}}(t_{{obs}};\\nu,\\delta_L)=0.975$；$\\delta_U$ 使 $\\mathrm{{nct.cdf}}(t_{{obs}};\\nu,\\delta_U)=0.025$；$d_{{CI}}=[\\delta_L/\\sqrt n,\\ \\delta_U/\\sqrt n]$。
- 依据：$\\mathrm{{nct.cdf}}$ 关于 $\\delta$ 单调递减 → 下界＜上界。
- 乙读近似式 $\\hat d\\pm t_{{0.975,n-1}}\\sqrt{{1/n+\\hat d^2/(2n)}}$＝仅登记·0 代判（R2-5 #5）。

### 4. 数值例程
- 库：`scipy.stats.nct`（`cdf`／`ppf`）、`scipy.stats.t`（`ppf`／`rvs`）。参考环境＝scipy {env['scipy']}／numpy {env['numpy']}／Python {env['python']}（在册 power255 载 scipy 1.14.1／numpy 2.1.3）。
- 反演：二分法·区间 $[-50,50]$·300 步（`power_n2_appendix.py::d_ci`）。
- 判死可达临界：$t^*(n)=\\mathrm{{nct.ppf}}(0.025;\\,n-1,\\,0.5\\sqrt n)$；恒等式 $d_{{up}}<0.5\\Leftrightarrow t_{{obs}}\\le t^*(n)$（自检 F 直证·偏差 {sc['F_dual_inversion_at_t_star']['abs_dev']:.1e}）。
- 子项 (b) 功效：$\\mathrm{{pow}}_b(n,d)=1-[F_{{nct}}(t_c;\\nu,d\\sqrt n)-F_{{nct}}(-t_c;\\nu,d\\sqrt n)]$·$t_c=t_{{0.975,\\nu}}$。

### 5. 容差
- 在册表载值＝4 位小数；复算对表容差＝概率尺度绝对差 $\\le 10^{{-4}}$（`power_n2_params.json`）。
- 规则两门（0.80／0.90）在未取整值上比较。
- 跨版本注：nct 数值实现随 scipy 版本可有末位差；本件参考环境如上·复算者须登记自身版本。

### 6. 伪代码（规则 → n）
```
for n in 10, 20, 30, ...:                      # 候选＝10 的整数倍（先于计算钉定）
    t_star = nct.ppf(0.025, df=n-1, nc=0.5*sqrt(n))
    gate1   = nct.cdf(t_star, df=n-1, nc=0.0)          # P(d_up < 0.5 | d_true = 0)   ≥ 0.80
    t_c     = t.ppf(0.975, df=n-1)
    gate2   = 1 - (nct.cdf(t_c, df=n-1, nc=0.8*sqrt(n)) - nct.cdf(-t_c, df=n-1, nc=0.8*sqrt(n)))  # ≥ 0.90
    if gate1 >= 0.80 and gate2 >= 0.90: return n      # 最小 n
```

## 三、复算结果（实算·`power_n2_recompute.json`）

{tbl(cols)}

- 规则最小 n（复算）＝**{O['rule_min_n']}**（与在册 n=40 {'一致' if O['rule_min_n_matches_register'] else '不一致'}）；n=40 复算值 $P(d_{{up}}<0.5\\mid d=0)$＝**{n40['P(up<0.5|d=0)']:.4f}**（在册 0.8798·{'重现' if O['n40_reproduces_0.8798'] else '未重现'}）。
- 全表对表＝{rc['cells']} 单元·最大绝对偏差 {rc['max_abs_dev']:.2e}（容差 {rc['abs_tol']:.0e}）·失配 {len(rc['mismatch'])} 位。
- 数值核对位＝{O['numerical_check_flag'] or '无（0.8798 重现·n 与 verdict 0 触）'}。

## 四、合成径自检（CPU·Monte Carlo·seed 20261230·0 真读数）

| 项 | 内容 | 结果 |
|---|---|---|
| A | n=40·$d=0$：$t\\sim t_{{39}}$ 抽样 {A['reps']} 次·逐点反演上界·$P(d_{{up}}<0.5)$ MC {A['mc']:.4f} vs 解析 {A['analytic']:.4f}·容差 {A['tol']:.4f}（max(5e-3, 4·SE)） | {'PASS' if A['pass'] else 'FAIL'} |
| B | n=40·$d=0.8$：$t\\sim\\mathrm{{nct}}(39,0.8\\sqrt{{40}})$ 抽样 {B['reps']} 次·$P(|t|>t_c)$ MC {B['mc']:.4f} vs 解析 {B['analytic']:.4f} | {'PASS' if B['pass'] else 'FAIL'} |
| C | CI 包含点估计（t_obs = 0.5／2.0／3.578／−1.7·n=20） | {'PASS' if sc['C_ci_contains_point_estimate']['pass'] else 'FAIL'} |
| D | 反演对称性 $d_{{CI}}(-t)=-\\mathrm{{rev}}(d_{{CI}}(t))$ | {'PASS' if sc['D_ci_symmetry']['pass'] else 'FAIL'} |
| E | 恒等式 $P(d_{{up}}<0.5\\mid d=0.5)=\\alpha/2=0.025$·最大偏差 {sc['E_identity_P_up_lt_bound_given_d_eq_bound_equals_alpha_over_2']['max_abs_dev']:.1e} | {'PASS' if sc['E_identity_P_up_lt_bound_given_d_eq_bound_equals_alpha_over_2']['pass'] else 'FAIL'} |
| F | 对偶 $\\delta_U(t^*)=0.5\\sqrt n$ | {'PASS' if sc['F_dual_inversion_at_t_star']['pass'] else 'FAIL'} |
| G | 在册表 12×7 重现 | {'PASS' if sc['G_register_table_reproduced']['pass'] else 'FAIL'} |
| H | 规则最小 n＝40 | {'PASS' if sc['H_rule_min_n_equals_40']['pass'] else 'FAIL'} |

合成自检 rc＝**{O['selfcheck_rc']}**（{sum(1 for c in sc.values() if c['pass'])}/{len(sc)} PASS）。

## 五、如实注
- 本件 0 读数位：第 2 轮读数域 experiments/PR_CELL第2轮读数_鲍勃_20261223/（MANIFEST `410406afa9fa5305`）仅登记指针·verdict／n 0 触 0 引用。
- C1–C3 读数域与 D-06 无对位（指示清单 D-06 重复位自标「无」）＝0 取用。
- 队295 运行器自检「CP 上界 k=0,n=40」＝算术互证位·非本附录（底本 §三 原样承引）。
- 功效表为跑前设计输入（修订件 L156 原注）·非读数·非效果声明〔A.36〕。

## 六、出口件
`power_n2_params.json`（机器可读参数表）｜`power_n2_appendix.py`（可复算脚本）｜`power_n2_recompute.json`（复算输出）｜`power_n2_notebook.ipynb`（power notebook·执行同脚本）｜本件｜MANIFEST.sha256。

---
*鲍勃-实验分析师·2026-12-30·队375（第 566 例·编立序）·定谳归主控〔A.45〕·追认攒批·翻案权 PI〔A.46〕*
"""
open(os.path.join(HERE, "N2_power附录_可复算_队375_20261230.md"), "w", encoding="utf-8").write(md)
nb = {"cells": [
 {"cell_type": "markdown", "metadata": {}, "source": ["# N-2 power notebook（队375）\n", "第 2 轮 power rule 公开可复算·与 power_n2_appendix.py 同径。参数见 power_n2_params.json。"]},
 {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import json, math\n", "from scipy.stats import nct, t as tdist\n", "import numpy as np, scipy\n", "P = json.load(open('power_n2_params.json', encoding='utf-8'))\n", "ALPHA = 1 - P['interval']['confidence']\n", "def t_star(n): return nct.ppf(ALPHA/2, n-1, 0.5*math.sqrt(n))\n", "def p_kill(n, d): return nct.cdf(t_star(n), n-1, d*math.sqrt(n))\n", "def power_b(n, d):\n", "    tc = tdist.ppf(1-ALPHA/2, n-1); nc = d*math.sqrt(n)\n", "    return 1 - (nct.cdf(tc, n-1, nc) - nct.cdf(-tc, n-1, nc))\n", "print(scipy.__version__, np.__version__)"]},
 {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["for n in range(10, 60, 10):\n", "    print(n, round(float(p_kill(n,0.0)),4), round(float(power_b(n,0.8)),4))\n", "print('rule min n =', [n for n in range(10,1000,10) if p_kill(n,0.0)>=0.80 and power_b(n,0.8)>=0.90][:1])"]},
 {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["def d_ci(n, t_obs):\n", "    df=n-1\n", "    def root(p):\n", "        lo,hi=-50.0,50.0\n", "        for _ in range(300):\n", "            mid=(lo+hi)/2\n", "            if nct.cdf(t_obs,df,mid)>p: lo=mid\n", "            else: hi=mid\n", "        return (lo+hi)/2\n", "    return [root(0.975)/math.sqrt(n), root(0.025)/math.sqrt(n)]\n", "print([round(x,4) for x in d_ci(40, 0.5)])"]},
 {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import runpy, sys\n", "runpy.run_path('power_n2_appendix.py', run_name='__main__')"]}],
 "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open(os.path.join(HERE, "power_n2_notebook.ipynb"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("generated")
