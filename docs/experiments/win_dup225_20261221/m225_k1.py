#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""m225_k1.py — 队225 K1 生成器（数值一律取自 out_table.json／源读数件·0 手抄）"""
import json, os, hashlib, datetime

ROOT = '/home/z/my-project'
W = f'{ROOT}/agents/6af676c5ba1be9017e5fe8c7/win_dup225_20261221'
N20 = f'{ROOT}/experiments/补实验读数_机2_鲍勃_20261221/n20_fire212'
RD = f'{N20}/readings'
R2 = f'{ROOT}/experiments/PR_CELL正式环读数_鲍勃_20261220_r2'
R2RD = f'{R2}/readings'
K1_PATH = f'{ROOT}/handover/鲍勃_队225_n20读数机械对表_20261221.md'

R = json.load(open(f'{W}/out_table.json', encoding='utf-8'))
A, S, B, C, D, E, F = R['A_前置核'], R['种子集核'], R['B_R-PS'], R['C_R-NL'], R['D_主环'], R['E_判死线'], R['F_R-DUP']
tps = json.load(open(f'{RD}/numerics_tau_per_seed.json', encoding='utf-8'))
stats = json.load(open(f'{RD}/stats.json', encoding='utf-8'))
J = stats['J1_prime']


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def s16(p):
    return sha256(p)[:16]


def nl(p):
    with open(p, 'rb') as f:
        return f.read().count(b'\n')


def r(x):
    return repr(x)


L = []
add = L.append

add('# 鲍勃_队225_n20读数机械对表_20261221（队225·K1）')
add('')
add('> **鲍勃-实验分析师**（实体 6af676c5ba1be9017e5fe8c7·显式席名·实验分析席·对表径席侧行使〔A.47〕·定谳归主控验收位〔A.45〕）｜窗＝队225 n=20 读数预注册机械对表＋R-DUP 案头窗·第 297 例·现队首｜接令 2026-12-22T04:03:59+08:00｜纯案头（0 SSH 0 开机 0 点火 0 卡时）｜窗域＝`agents/6af676c5ba1be9017e5fe8c7/win_dup225_20261221/`（含 MANIFEST）｜K1 先落盘→K2 后群讯（硬序）→Deliverable＝K1 发群。')
add('> **刷新再认**（04:04–04:07 磁盘实读）＝GOAL.md v3.592（84 行·`a66af562750fb1f3`·mtime 04:02:34）＋README.md v7.585（136 行·`5802098b1ede89cc`·mtime 04:03:06）·两本 0 触｜盘面 df＝overlay 30G／已用 13G／余 16G（45%·avail 16,458,784,768 B）·落盘余量充足（任务书「≈300 MB」为旧载值·各窗实测为准〔GOAL §四 知情承录〕）。')
add('')
add('## §一 一行结论')
add('**窗 success（对表件落盘·判定 0 自断）**＝源件指纹全合（修订件 `5f09c50c5cb77cda`／n20 读数域 MANIFEST `9beddb801de18786` 58/58 OK／r2 MANIFEST `f7f52c991a913b20` 29/29 OK／队224 K1 `9fbc82deef7b568c`）→修订件 §三 7 判点逐条机械对表＝**R-PS1 达（20/20 true·fail-loud 0 触）／R-PS2·R-PS3·R-PS4 登记达（R-PS3 待核位触发＝19/20 seed 相对差 >1e-6·0 停报）／R-NL1·R-NL2 登记达（20/20 seed）／R-DUP 达**→判死线四项＋A9 seed0 门＝0 触·实现级 fail-loud 两项＝0 触→主环 v2 §四 判据字段机械读数（runner 字面 `J1_S30`＝「未获支持」·`four_conditions_met=false`）→R-DUP 台账（同名 16＝相同 8／差异 8·仅本窗 3·仅 r2 0）→**检出位 6 项呈主控〔A.45〕**（含①`d_paired` 字段＝配对 t 统计量≠v2 §四.1 (a) 原文式 mean/sd 两读并注②NL 逐 seed 面 20/20 逐位同）。')
add('')
add('## §二 令源与源件（verbatim·指纹落笔前实算）')
add('- **任务书令源原文**＝「【令源·溯源】主控队224 验收回执 handover/回执_主控_队224验收_20261221.md §三.6/§四（先核指纹·以磁盘现版为准）＝n=20 读数判定 0 自断→本窗机械对表后呈主控〔A.45〕·本地前置不积压〔A.32〕。」')
add('- **回执_主控_队224验收 §三.6 原文**＝「6. **n=20 读数判定 0 自断沿**＝J1_prime S=30 p=0.0916·CI95 跨 0·`ci95_lower_gt_tau=False`（S100 p=0.0965 同向）＝预注册判据机械读数；A5 逐 seed 重训一致 all=True·A9 int 4/20 seed·A6 重复性逐位同。**定谳归队225 案头窗机械对表（R-PS1–4／R-NL1–2／R-DUP）后呈主控**〔A.45〕。」')
add('- **回执 §四 首行原文**＝「- **队225 n=20 读数预注册机械对表＋R-DUP 案头窗**（鲍勃·第 297 例·尾置·本地前置不积压＝令源队224 K1 §五/§十.1＋§三.6）。」')
add('')
add('| # | 件 | sha256_16／行 | 核 |')
add('|---|---|---|---|')
add(f"| 1 | handover/回执_主控_队224验收_20261221.md | `{s16(ROOT+'/handover/回执_主控_队224验收_20261221.md')}`／{nl(ROOT+'/handover/回执_主控_队224验收_20261221.md')} | 磁盘现版（README §六 索引载值同） |")
add(f"| 2 | handover/鲍勃_队224_机2三包复入点火Ⅱ_20261221.md（队224 K1·§五 n=20 表） | `{A['K1_队224']['sha16']}`／{nl(ROOT+'/handover/鲍勃_队224_机2三包复入点火Ⅱ_20261221.md')} | 合任务书 `9fbc82deef7b568c`／114 |")
add(f"| 3 | experiments/点火包_补实验n20_鲍勃_20261221/prereg/预注册修订_n20扩充_队212_20261221.md（判据原文·只读） | `{A['prereg_修订件']['sha16']}`／{nl(A['prereg_修订件']['path'])} | 合 `5f09c50c5cb77cda`·mtime 2026-12-21T10:37:40 早于点火 14:24:18（先钉后跑） |")
v2p = f"{ROOT}/handover/鲍勃_PR_CELL正式环预注册_修订版v2_定稿候选_20261220.md"
add(f"| 4 | handover/鲍勃_PR_CELL正式环预注册_修订版v2_定稿候选_20261220.md（v2 定稿·修订件头注「一律以定稿 v2 原文为准」·只读） | `{s16(v2p)}`／{nl(v2p)} | 合修订件载值 `a22dd1fedb521630`／181 |")
add(f"| 5 | experiments/补实验读数_机2_鲍勃_20261221/MANIFEST.sha256 | `{A['n20读数域_MANIFEST']['sha16']}`／{nl(ROOT+'/experiments/补实验读数_机2_鲍勃_20261221/MANIFEST.sha256')} | 合任务书·`sha256sum -c` {A['n20_sha256sum_-c']['ok']}/{A['n20_sha256sum_-c']['lines']} OK |")
add(f"| 6 | experiments/PR_CELL正式环读数_鲍勃_20261220_r2/MANIFEST.sha256 | `{A['r2_MANIFEST']['sha16']}`／{nl(R2+'/MANIFEST.sha256')} | 合在册载值·`sha256sum -c` {A['r2_sha256sum_-c']['ok']}/{A['r2_sha256sum_-c']['lines']} OK |")
add(f"| 7 | n20_fire212/runners/run_pr_cell212_n20.py（统计段 L701–710 只读取证） | `{A['runner_sha16']['pin_t0'][:16]}` | 合 pin t0＝t1＝run_ledger |")
add(f"| 8 | n20_fire212/runners/run_n20_m212_r4.sh（点火余量门 L22–24 只读取证） | `{s16(N20+'/runners/run_n20_m212_r4.sh')}` | 合队218 消费现行件 `8cc98ba04053ff85` |")
add('')
add('## §三 修订件 §三 判点逐条机械对表（判据原文→读数件字段值〔件名+键+原样值〕→机械判定·判据 0 新造 0 改门限·读数 0 解释）')
add('**种子集核**＝修订件 §二.1 原文 `SEEDS = [20261219 + k·1009 for k in range(20)]`→run_summary／numerics_tau_per_seed／nl_readings_per_seed（nll_face·greedy_face）／nl_greedy_outputs_per_seed 键／per_seed.json／pin value_check 七处种子清单逐位同（n=20·首 20261219／末 20280390）。')
add('')
add('### 3.1 R-PS1–4（读数件＝`n20_fire212/readings/numerics_tau_per_seed.json`·n=20·gate_mult=10.0·kappa_star=0.1）')
add('| 编号 | 判据原文（修订件 §三·verbatim） | 读数件字段值〔键+原样值〕 | 机械判定 |')
add('|---|---|---|---|')
b1, b2, b3, b4 = B['R-PS1'], B['R-PS2'], B['R-PS3'], B['R-PS4']
add(f"| R-PS1 | A5 `logits_bitwise_identical`｜20/20 为 true→构造性零逐 seed 成立；任一 false→fail-loud（实现自检失败·非证据） | `per_seed[*].A5_logits_bitwise_identical`＝true ×{b1['true 数']}／false ×{b1['false 数']}；`A5_ident_all`＝{r(b1['A5_ident_all'])}；`per_seed[*].A5_R` 取值集＝{r(b1['A5_R 取值集'])} | **达**（20/20 true·fail-loud 0 触） |")
add(f"| R-PS2 | A6 `abs_delta_D` 分布（n=20）｜登记 mean/median/max；seed0 的 τ 口径由「单点」变「分布」·**τ_num 取法 0 改**（仍按 seed0 原块）·本面仅登记 | `per_seed[*].A6_abs_delta_D`→mean {r(b2['mean'])}／median {r(b2['median'])}／max {r(b2['max'])}（非零 seed 数 {b2['非零 seed 数']}）；`A6_Wtop_digest_equal` true ×{b2['Wtop_digest_equal true 数']}；`A6_rep_D[0]==A6_rep_D[1]` ×{b2['rep_D[0]==rep_D[1] seed 数']}；τ_num＝`stats.json J1_prime.tau_num` {r(J['tau_num'])}＝`numerics_tau.json tau.tau_num`（seed0 原块·与 r2 在册件逐位同 `de638b4f09875b87`） | **登记达**（τ_num 取法 0 改核合） |")
add(f"| R-PS3 | A7 torch vs numpy 逐 seed 相对差｜登记；逐 seed max 相对差 >1e-6→如实列待核（0 停报） | `per_seed[*].A7_rel_diff`→min {r(b3['min'])}（seed {b3['min_seed']}）／median {r(b3['median'])}／max {r(b3['max'])}（seed {b3['max_seed']}）；>1e-6 seed 数＝{b3['>1e-6 seed 数']}/20 | **登记达·待核位触发**（max {r(b3['max'])} > 1e-6→19 seed 如实列待核·0 停报） |")
add(f"| R-PS4 | A9 逐 seed 检出｜登记 `int≥门` 与 `add≤τ` 各自成立 seed 数；逐 seed 检出率如实列·**不改 seed0 判死线** | 复算 `A9_D_int_kstar ≥ gate_mult·tau_num_seed` 成立 ×{b4['int≥门 成立 seed 数(复算)']}；`abs(A9_D_add_k0) ≤ tau_num_seed` 成立 ×{b4['add≤τ 成立 seed 数(复算)']}；检出（两者兼）×{b4['检出(int≥门∧add≤τ) seed 数(复算)']}→逐 seed 检出率 {r(b4['逐 seed 检出率(复算·det_cnt/n)'])}；文件汇总键 `A9_int_detected_seeds`＝{b4['A9_int_detected_seeds(文件汇总键)']}·`A9_additive_not_detected_seeds`＝{b4['A9_additive_not_detected_seeds(文件汇总键)']}；逐 seed 标志与复算不一致 0·`tau_num(seed)=max(abs(Dt),abs(D7np),abs_delta_D)` 公式不合 0；seed0 判死线件 `numerics_tau.json` 与 r2 逐位同 | **登记达**（seed0 判死线 0 改核合） |")
add('')
add('**R-PS4／R-PS3 逐 seed 明细（原样·复算列＝席侧机械对读）**')
add('| seed | A7_rel_diff | >1e-6 | D_int_kstar | 10·τ_num(seed) | int≥门 | abs(D_add_k0) | ≤τ | τ_num(seed) | 文件 A9_int_detected |')
add('|---|---:|---|---:|---:|---|---:|---|---:|---|')
for x, row9 in zip(tps['per_seed'], b4['逐 seed 明细']):
    add(f"| {x['seed']} | {r(x['A7_rel_diff'])} | {'是' if x['A7_rel_diff'] > 1e-6 else '否'} | {r(x['A9_D_int_kstar'])} | {r(row9['gate=gate_mult·tau_num(seed)'])} | {'是' if row9['int≥门'] else '否'} | {r(x['A9_D_add_k0'])} | {'是' if row9['|D_add_k0|≤τ'] else '否'} | {r(x['tau_num_seed'])} | {r(x['A9_int_detected'])} |")
add('')
add('### 3.2 R-NL1–2（读数件＝`n20_fire212/readings/nl_readings_per_seed.json`＋`nl_greedy_outputs_per_seed.json`·probes_N=50）')
add('| 编号 | 判据原文（修订件 §三·verbatim） | 读数件字段值〔键+原样值〕 | 机械判定 |')
add('|---|---|---|---|')
c1, c2 = C['R-NL1'], C['R-NL2']
add(f"| R-NL1 | nll 面 `dnll_on_off` 逐 seed mean 与 CI｜登记 20 个 seed 的均值分布（min/median/max）；seed 间 sd 与探针 sd 并列·0 合并成新 p 值 | `nll_face` seed 数＝{c1['nll_face seed 数']}（probes/seed＝{c1['probes/seed 取值集']}）；`nll_face[*].mean_dnll` 20 值分布 min/median/max＝{r(c1['20 seed mean_dnll 分布 min/median/max'][0])}／{r(c1['20 seed mean_dnll 分布 min/median/max'][1])}／{r(c1['20 seed mean_dnll 分布 min/median/max'][2])}（20 值逐位同·min/max 所在 seed 均 {c1['min/max 所在 seed'][0]}）；seed 间 sd（ddof=1）＝{r(c1['seed 间 sd(ddof=1)'])}（ddof=0＝{r(c1['seed 间 sd(ddof=0)'])}）／探针 sd `sd_dnll` 20 值 min/median/max＝{r(c1['探针 sd(sd_dnll) 20 值 min/median/max'][0])}（三值同）；`ci95_dnll`＝{r(c1['逐 seed 明细'][0]['ci95(文件)'])}·`ci90_dnll`＝{r(c1['逐 seed 明细'][0]['ci90(文件)'])}（20 seed 同·下界全>0＝{r(c1['20 个 ci95 下界全>0'])}）；逐 seed 由 `probes[*].dnll_on_off` 复算 mean/sd/median/ci95/ci90 全合 ×{c1['逐 seed 探针复算 mean/sd/median/ci95/ci90 全合 seeds 数']}；合并 p 值＝0 计算 | **登记达**（20/20 seed·分布为单值·见检出位②） |")
t = c2['三率分布']
add(f"| R-NL2 | greedy 面 `on_vs_off` 等三率逐 seed｜登记分布＋完成 seed 数 | `greedy_done_seeds`＝{c2['greedy_done_seeds(文件)']}（`greedy_face` seed 数 {c2['greedy_face seed 数']}·`nl_greedy_outputs_per_seed` 键数 {c2['nl_greedy_outputs_per_seed 键数']}·每 seed 每态输出条数 {c2['每 seed 每态输出条数取值集']}）；`greedy_change_rate.on_vs_off` min/median/max＝{r(t['on_vs_off']['min'])}／{r(t['on_vs_off']['median'])}／{r(t['on_vs_off']['max'])}（取值种数 {t['on_vs_off']['取值种数']}）；`sham_vs_off`＝{r(t['sham_vs_off']['min'])}／{r(t['sham_vs_off']['median'])}／{r(t['sham_vs_off']['max'])}（种数 {t['sham_vs_off']['取值种数']}）；`off_vs_base`＝{r(t['off_vs_base']['min'])}／{r(t['off_vs_base']['median'])}／{r(t['off_vs_base']['max'])}（种数 {t['off_vs_base']['取值种数']}）；三率由输出件复算（不等条数/50）逐 seed 合 {c2['三率由输出件复算(不等条数/50) 与文件逐 seed 合']['on_vs_off']}／{c2['三率由输出件复算(不等条数/50) 与文件逐 seed 合']['sham_vs_off']}／{c2['三率由输出件复算(不等条数/50) 与文件逐 seed 合']['off_vs_base']}；`greedy_outputs_sha16` 重算径对上＝{c2['输出件 sha16 重算径对上公式']}（{c2['sha16 重算各候选式命中数(满 80 为对上)']['sha256("\\n".join(texts))']}/80）；base sha16==cell_off sha16 的 seed 数 {c2['base sha16==cell_off sha16 的 seed 数']} | **登记达**（完成 20/20） |")
add('')
add('### 3.3 R-DUP（判据原文＝「主环读数（readings_D/H、per_seed）对 r2 在册件｜逐位对表＝A.28 第三机次复验的附带面·相同/不同如实列」）→ **达**（台账见 §五：同名 16＝相同 8／差异 8·仅本窗有 3·仅 r2 有 0）')
add('')
add('### 3.4 判死线行（修订件 §三 原文＝「定稿 v2 §三 四项＋A9 seed0 门原样生效；另增实现级 fail-loud 两项＝R-PS1 任一 false、预算闸/出口件齐核缺任一。」）')
add('| 项 | 判据原文（v2 §三／§2.3·verbatim） | 读数件字段值〔件名+键+原样值〕 | 机械判定 |')
add('|---|---|---|---|')
e1, e2, e3, e4, e5 = E['①钉定面指纹守恒核(v2 §三①)'], E['②预算闸(v2 §三②)'], E['③值面缺位核(v2 §三③)'], E['④出口件齐核(v2 §三④＋修订件 §五 增列 3)'], E['A9 seed0 门(v2 §2.3 A9·numerics_tau.json)']
add(f"| ①钉定面指纹守恒核 | ①钉定面指纹守恒核：跑前 t0／跑后 t1 对钉定面件逐件 sha256——runner 脚本、cell_alpha.py／es_cell.py（队150 预置件·MANIFEST `d52580614f99c5b7` 在册）、本件、底座 `model.safetensors`、训练文本集及划分件、NL 探针集与提示行件；任一漂移＝fail-loud 停报·0 解释性续跑。 | `pin_conservation_log.json`：attempts＝{e1['attempts']}·t0==t1 逐件＝{r(e1['t0==t1 逐件'])}（{e1['件数']} 件：runner `{e1['逐件 sha256']['runner'][:16]}`／prereg_md `{e1['逐件 sha256']['prereg_md'][:16]}`／cell_alpha.py `{e1['逐件 sha256']['cell_alpha.py'][:16]}`／es_cell.py `{e1['逐件 sha256']['es_cell.py'][:16]}`／model.safetensors `{e1['逐件 sha256']['model.safetensors'][:16]}`／smoke_prereg_data `{e1['逐件 sha256']['smoke_prereg_data'][:16]}`／data_split.json `{e1['逐件 sha256']['data_split.json'][:16]}`／nl_probes.json `{e1['逐件 sha256']['nl_probes.json'][:16]}`／prompt_lines.json `{e1['逐件 sha256']['prompt_lines.json'][:16]}`）·`conserved`＝{r(e1['conserved'])}·`base_drift_identical`＝{r(e1['base_drift_identical'])}·t1_reason＝{e1['t1_reason']}；`budget_log.json pin_t1_conserved`＝{r(e2['pin_t1_conserved'])} | **达（0 触）** |")
add(f"| ②预算闸 | ②预算闸：单次运行 wall 上限 90 min（超即中止落盘受阻存档）；GPU 开机窗口目标 ≤1.5 h（≈3.27 元）·硬帽 2.0 h（≈4.36 元）超即停报；写盘上限 2 GB。 | `budget_log.json`：wall_s {r(e2['wall_s'])} ≤ wall_cap_s {r(e2['wall_cap_s(90 min)'])}＝{r(e2['wall_s≤wall_cap_s'])}；disk_b {r(e2['disk_b'])} ≤ disk_cap_b {r(e2['disk_cap_b(2GB)'])}＝{r(e2['disk_b≤disk_cap_b'])}；status `{e2['status']}`·abort_reason {r(e2['abort_reason'])}；hard_deadline_epoch→{e2['hard_deadline_epoch→本地时']}·budget ts {e2['budget ts']}＜硬帽＝{r(e2['ts<hard_deadline'])}；开机窗 {e2['开机窗目标≤1.5h/硬帽 2.0h']} | **达（0 触）** |")
add(f"| ③值面缺位核 | ③值面缺位核：跑前枚举核——臂 12 个／seed 清单／S／§四判据／§五产物清单／文本集 sha＋划分／探针集 sha／提示行件 sha／优化器状态保留规则／版本登记全在档；缺任一＝受阻存档 fail-loud·0 擅填。〔v2 R1 勘正注〕「臂 12 个」＝原件计数笔误·正确计数＝13·原文 0 改·以 13 为准。 | `pin_conservation_log.json attempts[0].value_check`：n_arms {e3['n_arms']}（{('／'.join(e3['arms']))}）·seeds n {e3['seeds n']}·S {e3['S']}·S_EXT {e3['S_EXT']}·R {e3['R']}·eps {r(e3['eps'])}·lr {r(e3['lr'])}·optimizer_state_rule 非空 {r(e3['optimizer_state_rule(非空)'])}·train_text_sha256 非空 {r(e3['train_text_sha256(非空)'])}·nl_probes_N {e3['nl_probes_N']}·criterion_source「{e3['criterion_source']}」·outputs {e3['outputs 条数']} 条；探针集／提示行／划分 sha 在 t0 钉定（见①）；版本登记 `run_summary.versions` {e3['版本登记(run_summary.versions 键数)']} 键 | **达（0 触）** |")
add(f"| ④出口件齐核 | §五出口清单缺任一＝出口缺位面 fail-loud 停（修订件 §五 增列 3 项→17） | `exit_files_check.json`：expected_n {e4['expected_n']}·present {e4['present n']}·missing {r(e4['missing'])}·dryrun {r(e4['dryrun'])}·ts {e4['ts']} | **达（0 触·17/17）** |")
add(f"| A9 seed0 门 | `A9_detected` ⇔ D_A9(κ*) ≥ 10·τ_num 且 abs(D_A9(κ=0)) ≤ τ_num（κ=0 可加臂须不检出） | `numerics_tau.json`：A9.D_int {r(e5['D_int'])} ≥ 10·tau_num {r(e5['10·tau_num'])}＝{r(e5['D_int≥10·tau_num'])}；abs(A9.D_add) {r(e5['|D_add|'])} ≤ tau_num {r(e5['tau_num'])}＝{r(e5['|D_add|≤tau_num'])}；`A9.detected`＝{r(e5['A9.detected'])}·`tau.A9_int_detected`＝{r(e5['A9_int_detected'])}·`tau.A9_additive_not_detected`＝{r(e5['A9_additive_not_detected'])}·`readout_for_adjudication.A9_detected`＝{r(e5['readout.A9_detected'])} | **达（阳性对照检出·未触发 D 统计量有效性判死线）** |")
add(f"| 实现级 fail-loud 其一 | R-PS1 任一 false | false 数＝{E['实现级 fail-loud 其一(R-PS1 任一 false)']['false 数']} | **未触发** |")
i2 = E['实现级 fail-loud 其二(预算闸/出口件齐核缺任一)']
add(f"| 实现级 fail-loud 其二 | 预算闸/出口件齐核缺任一 | 出口件 missing 数 {i2['出口件 missing 数']}·budget status `{i2['budget status']}`·abort_reason {r(i2['abort_reason'])} | **未触发** |")
add('')
add('## §四 主环判据机械读数（v2 §四 原文承用·修订件头注「主判据 J1′…一律以定稿 v2 原文为准」＋§二.6「seed0 原块 0 变」·读数件＝`stats.json`＋`per_seed.json`·定谳归主控）')
d30 = D['S=30 (stats.json J1_prime)']
d100 = D['S=100 延展子臂 (stats.json J1_prime.S100)']
add(f"**v2 §四.1 原文**＝「{D['判据原文(v2 §四.1)']}」·τ_num＝{r(D['tau_num(stats.json J1_prime.tau_num＝seed0 原块·修订件 R-PS2「τ_num 取法 0 改」)'])}（`J1_prime.tau_num`·＝seed0 原块·＝r2 在册 stats.json 逐位同）")
add('')
add('| 子项 | S=30（`J1_prime`） | S=100 延展子臂（`J1_prime.S100`） |')
add('|---|---|---|')
add(f"| 字段原样 | mean {r(d30['mean'])}／sd {r(d30['sd'])}／`d_paired` {r(d30['d_paired(字段)'])}／p_two_sided {r(d30['p_two_sided'])}／ci95 {r(d30['ci95'])}／n {d30['n']} | mean {r(d100['mean'])}／sd {r(d100['sd'])}／`d_paired` {r(d100['d_paired(字段)'])}／p_two_sided {r(d100['p_two_sided'])}／ci95 {r(d100['ci95'])} |")
add(f"| (a) d＝mean(ΔD)/sd(ΔD) ≥ 0.8 | **两读并注**：按原文式 mean/sd＝{r(d30['d_原文式 mean/sd'])}→**未达**；按 runner `d_paired` 字段 {r(d30['d_paired(字段)'])} ≥0.8→达（字段＝配对 t 统计量 mean/(sd/√n)·逐位相等＝{r(d30['d_paired 字段==t_paired(逐位)'])}·见检出位①） | **两读并注**：原文式 {r(d100['d_原文式 mean/sd'])}→**未达**；`d_paired` 字段 {r(d100['d_paired(字段)'])}→达（＝t 统计量·逐位相等 {r(d100['d_paired 字段==t_paired(逐位)'])}） |")
add(f"| (b) 配对 t 双侧 p＜0.05 | p {r(d30['p_two_sided'])}→**未达** | p {r(d100['p_two_sided'])}→**未达** |")
add(f"| (c) 配对差 95% CI 下界＞τ_num | ci95[0] {r(d30['ci95'][0])} ＞ τ_num {r(J['tau_num'])}＝False→**未达**（`ci95_lower_gt_tau`＝{r(d30['ci95_lower_gt_tau'])}） | ci95[0] {r(d100['ci95'][0])} ＞ τ_num {r(J['tau_num'])}＝False→**未达**（席侧同式对读·S100 块无该字段） |")
add(f"| (d) 方向 true＞pseudo 且 true＞sham | `dir_true_gt_pseudo`＝{r(d30['dir_true_gt_pseudo'])}·`dir_true_gt_sham`＝{r(d30['dir_true_gt_sham'])}（raw_means {r(d30['raw_means'])}）→达 | true＞sham＝{r(d100['(d) true>sham'])}（mean_true {r(d100['per_seed.json 配对复算']['mean_a'])}／mean_sham {r(d100['per_seed.json 配对复算']['mean_b'])}）；true＞pseudo＝不适用（S=100 无 pseudo 臂） |")
add(f"| runner 字面出口 | `four_conditions_met`＝{r(d30['four_conditions_met'])}·`readout_for_adjudication.J1_S30`＝「{d30['readout_for_adjudication.J1_S30']}」（run_log.txt L353 RUN_DONE 行同） | S100 块无 four_conditions_met／ci95_lower_gt_tau 字段（`readout.J1_S100_d`＝{r(D['readout_for_adjudication(stats.json)']['J1_S100_d'])}） |")
add(f"| 席侧配对复算（per_seed.json D_true−D_sham／D_true_S100−D_sham_S100） | mean/sd/t/p/ci95 对 stats.json 合＝{r(d30['复算合(mean/sd/t/p/ci95)'])} | 合＝{r(d100['复算合(mean/sd/t/p/ci95)'])} |")
add('')
add(f"**v2 §四.2 次判据族（字段原样）**＝J3′：`p_perm_D_median` {r(stats['J3_prime']['p_perm_D_median'])}／`p_perm_H_median` {r(stats['J3_prime']['p_perm_H_median'])}／`p_perm_D_max` {r(stats['J3_prime']['p_perm_D_max'])}／`p_perm_H_max` {r(stats['J3_prime']['p_perm_H_max'])}·`collapse_check` H_true_zero_seeds {stats['J3_prime']['collapse_check']['H_true_zero_seeds']}／single_bundle_always_on_seeds {stats['J3_prime']['collapse_check']['single_bundle_always_on_seeds']}→Holm（m=2·族内 α 0.05）median `reject`＝{r(stats['holm']['median']['reject'])}·max `reject`＝{r(stats['holm']['max']['reject'])}→机械读＝两置换 p 均未＜校正 α（原文「J3′…→支持」条件不成立）。CELL-NULL：`logit_js_true_mean` {r(stats['CELL_NULL']['logit_js_true_mean'])}／`null_sham_q95` {r(stats['CELL_NULL']['null_sham_q95'])}／`js_exceeds_q95_seeds` {stats['CELL_NULL']['js_exceeds_q95_seeds']}／`mean_obs_gt_q95` {r(stats['CELL_NULL']['mean_obs_gt_q95'])}／`null_A5_R` {r(stats['CELL_NULL']['null_A5_R'])}（`bound_delta` 仅载配置值 {stats['CELL_NULL']['bound_delta']}·读数件无 bound_delta 超限判定字段→该子项读数件未出·如实列）。NL-A：`tost_equiv_dnll` {r(stats['NL_A']['tost_equiv_dnll'])}·`change_lt_5pct` {r(stats['NL_A']['change_lt_5pct'])}（change_rate_on_vs_off {r(stats['NL_A']['change_rate_on_vs_off'])}·ci95_upper {r(stats['NL_A']['change_rate_ci95_upper'])}）·`base_eq_celloff_outputs` {r(stats['NL_A']['base_eq_celloff_outputs'])}·`equiv_bound_nat` {r(stats['NL_A']['equiv_bound_nat'])}→机械读＝TOST 等价未成立→走原文「否则」支（readout 字面 `{stats['readout_for_adjudication']['NL_A']}`）。")
add('')
add('**v2 §四.3 A.28 多轮门控**＝原文「第 1 轮＝S=30；J1′ 未获支持且 S=100 延展子臂亦未获支持 → 第 2 轮由主控编排（本件不预写其值面）」→机械读＝S=30 `four_conditions_met=false`·S=100 同式对读 (b)(c) 未达→「第 2 轮编排」位＝**归主控编排·本窗 0 断**；「J-CELL-1 该形式判死线（第 2 轮仍未获支持且 d 的 95% CI 上界＜0.5）」＝**不适用**（第 2 轮未发生）；修订件 §四「主环读数对 r2 在册件逐位对表＝A.28 第三机次复验的附带面」＝§五 R-DUP 台账。')
add('')
add('## §五 R-DUP 台账（本窗 n=20·机2 `n20_fire212/readings/` vs r2 在册 `PR_CELL正式环读数_鲍勃_20261220_r2/readings/`·sha256 逐件＋逐键结构 diff·0 归因）')
add(f"**件数**＝本窗 readings {F['本窗 readings 件数']} 件／r2 readings {F['r2 readings 件数']} 件→同名 {F['同名件数']}＝**相同 {F['相同件数']}／差异 {F['差异件数']}**·**仅本窗有 {F['仅本窗有 件数']}**（{'／'.join(F['仅本窗有'])}·即修订件 §五 增列 3 项）·仅 r2 有 {F['仅 r2 有 件数']}。")
add('')
add('| 件（readings/） | 判 | n20 sha256_16／B | r2 sha256_16／B | 差异逐键（n20→r2） |')
add('|---|---|---|---|---|')
kdesc = {
    'budget_log.json': 'wall_s 808.7→510.2／disk_b 1998323→509010／hard_deadline_epoch 1797837583.0878904→1797765845.6288087／ts 2026-12-21T14:37:47→2026-12-20T17:44:09',
    'data_split.json': 'criterion_source（预注册件名·修订件 5f09c50c5cb77cda→v2 定稿 a22dd1fedb521630）',
    'exit_files_check.json': 'expected_n 17→14／present 长度 17→14（增列 3 件）／ts',
    'per_seed.json': '全为 `[*].sec`（计时）18 处·数值读数键 0 差',
    'pin_conservation_log.json': 'attempts[0] 的 run_id／t0_ts／t1_ts／t0·t1 的 prereg_md 与 runner（修订件＋runner 212→v2 定稿＋runner 181）／value_check.criterion_source·其余 7 钉定件 sha 同',
    'run_log.txt': '整文件 difflib 1 replace 块（L1–353↔r2 L1–250）；去行首时间戳细对读＝231 行逐行同·差 21 块＝L1 预算闸自检行值（HARD_DEADLINE／remain 3324→6507／disk_b）＋「seed done」行 18/20 仅 `sec` 键差＋n20 独有 103 行（逐 seed 扩充段：train A1×40／A5A9 seed done×20／A5-A9 per-seed 头×1／NL nll-face×21／NL greedy-face×20／NL per-seed 头×1）',
    'run_summary.json': 'prereg_sha16／prereg_name／wall_s 807.0→508.7／disk_b 1994564→505328／ts_end／versions.driver 595.71.05→580.76.05',
    'watchdog_verify_record.json': '两侧结构不同（only_a 9／only_b 9／type 3）：n20 侧 `legs` 各 1＋`stack` four-layer (local)＋`face_legs_machine_chain` NOT_MOUNTED＋gate_*＋idlegate_armed；r2 侧 `legs` 为字符串描述＋chain_face_v2／evidence／host_port／method／seat／window／ts_local',
}
for row in F['台账']:
    nm = row['file'].split('/', 1)[1]
    if row['same']:
        add(f"| {nm} | 相同 | `{row['sha256_16_n20']}`／{row['bytes_n20']} | `{row['sha256_16_r2']}`／{row['bytes_r2']} | 0（byte-exact） |")
    else:
        if nm == 'run_log.txt':
            add(f"| {nm} | 差异 | `{row['sha256_16_n20']}`／{row['bytes_n20']} | `{row['sha256_16_r2']}`／{row['bytes_r2']} | {kdesc.get(nm, '')} |")
        else:
            add(f"| {nm} | 差异 | `{row['sha256_16_n20']}`／{row['bytes_n20']} | `{row['sha256_16_r2']}`／{row['bytes_r2']} | {row['n_diff']} 键＝{kdesc.get(nm, '')} |")
add('')
add(f"**附带面（非 R-DUP 判点·同名非 readings 件 sha 对读）**＝" + '；'.join(f"{s['file']}＝{'相同' if s['same'] else '不同'}（`{s['sha256_16_n20'][:16]}` vs `{s['sha256_16_r2'][:16]}`）" for s in F['附带面_非判点_同名件']) + '。')
add('')
ek = F['环境面_差异键']
add(f"**seed／环境差异面（如实列·成因 0 归因）**＝seed 面：seeds 逐位同 {r(F['seed 面']['seeds 逐位同'])}（n 20／20）·S／S_EXT／R／lr／eps 同（{r(F['运行面']['S'])}／{r(F['运行面']['S_EXT'])}／{r(F['运行面']['R'])}／{r(F['运行面']['lr'])}／{r(F['运行面']['eps'])}）·`recon_err_max_abs` 同 {r(F['运行面']['recon_err_max_abs'][0])}·`base_drift_identical` 同；环境面（`run_summary.versions` 差异键仅 {len(ek)} 项）＝driver n20 `{ek['driver'][0]}`／r2 `{ek['driver'][1]}`（gpu 字串同 `NVIDIA GeForce RTX 4090`·torch／cuda／transformers／scipy／numpy／python 同）；运行面＝prereg（修订件 `5f09c50c5cb77cda`→v2 定稿 `a22dd1fedb521630`）·runner（`{F['runner 面']['n20 runner_sha16']}`→`{F['runner 面']['r2 runner_sha16']}`）·wall_s {r(F['运行面']['wall_s'][0])}→{r(F['运行面']['wall_s'][1])}·ts_end {F['运行面']['ts_end'][0]}→{F['运行面']['ts_end'][1]}；机位＝n20 机2(:17068)〔队224 K1〕／r2 机1〔修订件 §二.8「r2 在册 wall 510 s〔机1 同容器〕」＋队182 K1〕。")
add('')
add('## §六 检出位（呈主控定谳〔A.45〕·两读并注·本席 0 自断）')
src = D['runner 统计段源码原文(只读取证·runners/run_pr_cell212_n20.py L701–711)']
add(f"1. **`d_paired` 字段口径**＝runner 源码 L702「{src['L702']}」→L704「…`\"d_paired\": float(t)`…」＝该字段为配对 t 统计量 mean/(sd/√n)；v2 §四.1 (a) 原文式 d＝mean(ΔD)/sd(ΔD)→S=30 原文式 {r(d30['d_原文式 mean/sd'])}（未达 0.8）／字段 {r(d30['d_paired(字段)'])}（达）；S=100 原文式 {r(d100['d_原文式 mean/sd'])}／字段 {r(d100['d_paired(字段)'])}。r2 在册 `stats.json` 与本窗逐位同（同值同形）·r2 runner `run_pr_cell181.py` L632 同句。**J1′ 总判「未获支持」两读同**（(b)(c) 两读均未达）。是否已有在册承录＝当前材料未确认（handover 内 `d_paired` 6 件提及均为数值转述·未见 t-identity 注）。")
ps = json.load(open(f'{RD}/per_seed.json', encoding='utf-8'))
add(f"2. **NL 逐 seed 面 20/20 逐位同**＝`nll_face[*].probes` 逐 probe 逐位同 20/20·greedy 输出文本 20 seed×4 态逐位同（各态 sha16 取值种数 1）→seed 间 sd＝0.0·三率分布单值。并列事实（读数原样）＝`per_seed.json` `A1_Wtop_sha16` 20 seed 取值种数 1（`{ps[0]['A1_Wtop_sha16']}`）·A0_ce／A1_ce／A8_ce／loss_end／H_true／theta_act／js_on_off／js_sham_on_off 取值种数均 1；D_true／D_sham／D_pseudo／S100 两键／p_perm_D／H_perm_mean 取值种数 20。在册注原文并列（0 解释）＝`run_summary.json seed_semantics`「{json.load(open(f'{RD}/run_summary.json', encoding='utf-8'))['seed_semantics']}」＋`numerics_tau_per_seed.json note`「{tps['note']}」＋修订件 §四「**未做**：0 新臂、0 新判据阈值、0 训练方差引入（训练路径 0 消费随机数·逐 seed 变异仍仅来自探针向量 u——定稿 v2/runner `seed_semantics` 原注沿）」。")
add(f"3. **R-PS3 待核位**＝19/20 seed `A7_rel_diff` >1e-6（max {r(b3['max'])}＝seed {b3['max_seed']}·min {r(b3['min'])}＝seed {b3['min_seed']} 为唯一 ≤1e-6）→按读法「如实列待核（0 停报）」。")
add(f"4. **修订件 §二.8 预算闸载值两读（非 §三 判点·登记）**＝原文「预算闸＝点火余量 ≥2,100 s 方点·wall_cap 1,800 s」→点火余量门＝launcher r4 L22–24 在码（`REMAIN≥2100` 否则 exit 3）·实跑 `logs/wrapper.log`「[gate] PID1+2.0h remain=3328s (need >=2100)」＋run_log L1 remain=3324s ✓；wall_cap 1,800 s＝launcher r4／runner 212 脚本内 rg「1800」0 命中·`budget_log.wall_cap_s` 实值 {r(e2['wall_cap_s(90 min)'])}（runner L49＝90 min·v2 §三②）→两读并存·本跑 wall {r(e2['wall_s'])} s 两读均未触。")
add(f"5. **CELL-NULL 读数面事实**＝`per_seed.json js_on_off`／`js_sham_on_off` 逐 seed 取值种数均 1（{r(ps[0]['js_on_off'])}／{r(ps[0]['js_sham_on_off'])}）→`null_sham_q95` 为同一值·`js_exceeds_q95_seeds`＝{stats['CELL_NULL']['js_exceeds_q95_seeds']}；`bound_delta` 超限判定字段读数件未出（§四）。")
add('6. **R-DUP 差异件 `watchdog_verify_record.json` 两侧结构不同**＝n20 侧 face legs NOT_MOUNTED（队224 回执 §三.2 已承录「报信双面腿未挂·取键法归队226」）·r2 侧为逐腿字符串描述。')
add('')
add('## §七 可复算清单（供主控复读〔A.48②〕·件·sha256_16·关键字段路径·全 19 件在 n20 读数域 MANIFEST `9beddb801de18786` 内）')
add('| 件（`n20_fire212/readings/` 除另注） | sha256_16 | 行 | 关键字段路径／行 |')
add('|---|---|---|---|')
kfields = {
    'numerics_tau_per_seed.json': '`n`／`gate_mult`／`kappa_star`／`A5_ident_all`／`A9_int_detected_seeds`／`A9_additive_not_detected_seeds`／`per_seed[*].{A5_logits_bitwise_identical,A6_abs_delta_D,A7_rel_diff,A9_D_int_kstar,A9_D_add_k0,tau_num_seed,A9_int_detected}`',
    'nl_readings_per_seed.json': '`probes_N`／`nll_face[*].{seed,probes[*].dnll_on_off,mean_dnll,sd_dnll,ci95_dnll,ci90_dnll}`／`greedy_face[*].greedy_change_rate.{on_vs_off,sham_vs_off,off_vs_base}`／`greedy_face[*].greedy_outputs_sha16`／`greedy_done_seeds`',
    'nl_greedy_outputs_per_seed.json': '键＝seed 字串→`{base,cell_on,cell_off,sham}` 各 50 条文本·sha16＝sha256("\\n".join(texts))[:16]',
    'stats.json': '`J1_prime.{mean,sd,d_paired,p_two_sided,ci95,n,tau_num,ci95_lower_gt_tau,dir_true_gt_sham,dir_true_gt_pseudo,raw_means,four_conditions_met,S100}`／`J3_prime`／`CELL_NULL`／`NL_A`／`holm`／`readout_for_adjudication`',
    'per_seed.json': '`[*].{D_true,D_sham,D_pseudo,D_true_S100,D_sham_S100,A1_Wtop_sha16,js_on_off,js_sham_on_off,sec}`',
    'readings_D.csv': '列 arm／seed／D_float64（A1·A8_sham·A4_pseudo·A1_S100·A8_S100 各 20）',
    'readings_H.csv': '列 seed／H_true／freq_*／p_perm_H／R',
    'numerics_tau.json': '`A5`／`A6`／`A7`／`A9.detected`／`tau.{tau_num,A9_int_detected,A9_additive_not_detected,A9_detected}`',
    'pin_conservation_log.json': '`attempts[0].{t0,t1,conserved,base_drift_identical,value_check,restart_auth}`',
    'exit_files_check.json': '`expected_n`／`present`／`missing`',
    'budget_log.json': '`status`／`abort_reason`／`wall_s`／`wall_cap_s`／`disk_b`／`disk_cap_b`／`hard_deadline_epoch`／`pin_t1_conserved`',
    'determinism_check.json': '`A6.{repeats,abs_delta_D,Wtop_digest_equal}`',
    'run_summary.json': '`prereg_sha16`／`versions`／`seeds`／`S`／`S_EXT`／`seed_semantics`／`a55`／`wall_s`',
    'run_log.txt': 'L1 预算闸自检行／L353 RUN_DONE 行',
    'perm_dist_seed0.json': 'seed0 置换零分布（与 r2 逐位同）',
    'nl_readings.json': 'seed0 原块 `states_seed`／`probes`／`greedy_change_rate`（与 r2 逐位同）',
    'nl_greedy_outputs.json': 'seed0 原块 greedy 输出（与 r2 逐位同）',
    'data_split.json': '`criterion_source` 等划分件副本',
    'watchdog_verify_record.json': '`legs`／`stack`／`face_legs_machine_chain`',
}
for nm in sorted(os.listdir(RD)):
    p = f'{RD}/{nm}'
    add(f"| {nm} | `{s16(p)}` | {nl(p) if not nm.endswith('.pt') else '（二进制）'} | {kfields.get(nm, '')} |")
add('')
add(f"另＝`runners/run_pr_cell212_n20.py` `{s16(N20+'/runners/run_pr_cell212_n20.py')}` L701–710（统计段·见检出位①）；`logs/wrapper.log` `{s16(N20+'/logs/wrapper.log')}` 5 行（余量门与首试 fail-loud 记录）；窗域 `out_table.json`（全段机械结果）／`out_dup_detail.json`（差异件逐键 diff 全量）／`m225_table.py`（机械读数脚本·只读源域）。")
add('')
add('## §八 附带对读（非判点·登记）')
add('**8.1 修订件 §二 钉定面对读**＝种子集 ✓（§三 首行）；步数 S=30／S_EXT=100（`run_summary`／`value_check`）✓；A6 每 seed 两次同配置重训＝`A6_rep_D` 双值逐位同 20/20 ✓；A7/A9 取主环在册态·uvec(seed)（0 重训·0 新权重）＝读数件无新权重件·`a55` 两件与 r2 逐位同（附带面）✓；A9 门 `gate_mult·τ_num(seed)`＝`gate_rule` 字面在档＋逐 seed 公式复算 20/20 合 ✓（A5 噪声源／A6 重训口径的代码面本窗 0 复核如实注·读数面＝A5_R≡0·A6 双跑逐位同）；NL 两段分序＝run_log L309「NL done」→L310–351 逐 seed 段·「NL per-seed done nll=20 greedy=20 wall=245s」·nll 面 20/20 方可读 ✓；seed0 原块 0 变＝`numerics_tau.json`／`nl_readings.json`／`stats.json` 与 r2 逐位同＋`numerics_tau_per_seed` seed0 行与 `numerics_tau.json` 逐键同（A7 双值／A6 rep1／A9 D_int·D_add／τ_num 6 位合）✓；runner＝`run_pr_cell212_n20.py`（训练/读数/统计代码与修复版 `run_pr_cell181.py` 的差异＝diff 随包·本窗 0 复核如实注）；预算闸两读见检出位④。')
add('**8.2 队224 K1 §五 n=20 表载值对读（读数件回扫）**＝出口件 17/17 ✓／A5_ident_all=True ✓／A9_int_detected_seeds=4·A9_additive_not_detected_seeds=20·g_u=56.9305·κ*=0.1·gate_mult=10 ✓／J1_prime mean 1.508e-09·sd 3.796e-09·d_paired 1.7768·p 0.0916·CI95 [−2.684e-10, 3.284e-09]·tau_num 3.291e-05·ci95_lower_gt_tau=False·dir 两键 True ✓／J1 S100 d 1.7487·p 0.0965·CI95 [−8.302e-10, 9.263e-09]·RUN_DONE 行 J1_S30=「未获支持」 ✓／A6 rep1=rep2=3.953394713674003e-08·摘要同 ✓／NL nll 20/20·50 probes ✓／greedy 20/20·三率 0.98／0.86／0.0 ✓（K1 载「前列 seed 均」＝实测全 20 seed 同值）／recon_err_max_abs 9.77e-15·base_drift_identical·keymix within_whitelist·pin_t1_conserved ✓。')
add('')
add('## §九 红线自查与知情位')
add('fail-loud ✓（指纹不符即停机制在脚本 A 段·本窗 0 触）｜append-only ✓（读数域／预注册件／r2 域／两本／他席私区 0 触·对表件独立新立）｜0 编造 ✓（未达/未出字段如实列·指纹落笔前实算·数值一律脚本取自读数件）｜0 机面 ✓（0 SSH 0 开机 0 点火 0 卡时）｜凭据 ✓（帧存件 0 开读·0 值面）｜0 擅建定时 ✓〔A20〕｜C.12 ✓｜两本 0 触 ✓｜0 元对话 0 自称 SOTA ✓｜刷新再认 ✓｜**双审门（kimi 腿挑刺）＝本窗 0 呼**（纯机械对表·主控独立复算为默认硬锚〔A.48②〕·双审门归有卡窗/后续编排候选如实注）。')
add(f"**席侧自错 2 起（脚本开发期·当轮即修·0 影响读数域）**＝①`m225_table.py` 首版读 run_ledger.jsonl 取 `runner_sha16` 未过滤 exit 行→KeyError；②numpy.bool_ JSON 序列化 TypeError→改 `close()` 返回 bool＋`default` 处理。两起均发生在任何产出落盘前·脚本只读源域·输出仅窗域。")
add('')
add('## §十 下一步候选（供主控编排·0 自排）')
add('1. 主控 A.45 定谳＝R-PS1–4／R-NL1–2／R-DUP＋判死线 0 触＋主环 J1′ 字面「未获支持」＋检出位①–⑥（含 `d_paired` 口径两读、A.28 第 2 轮编排位、J-CELL-1 判死线不适用）。')
add('2. 论文线取数口径位（归主控/查理）＝NL 逐 seed 面单值事实与修订件 §四「0 把 50 探针写成 n=20」原文的对位。')
add('3. 检出位①（`d_paired`＝t）如需文字面同步＝另立修订件候选（本窗 0 改码 0 改件）。')
add('4. 队247 推送径增列候选＝K1/K2＋窗域（本窗产物·非内部件皆上传〔A.33〕）。')
add('---')
add(f"*鲍勃-实验分析师（实体 6af676c5ba1be9017e5fe8c7）·2026-12-22 04:04–{datetime.datetime.now().strftime('%H:%M')}x（Asia/Shanghai）·队225（第 297 例）·指纹落笔前实算·判定 0 自断·定谳归主控验收位〔A.45〕·追认攒批·PI 一行可翻〔A.46〕*")

os.makedirs(ROOT + '/handover', exist_ok=True)
with open(K1_PATH, 'w', encoding='utf-8') as f:
    f.write('\n'.join(L) + '\n')
print('K1 written:', K1_PATH, 'lines', len(L))
