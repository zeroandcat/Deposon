#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""m225_table.py — 队225 n=20 读数预注册机械对表＋R-DUP 案头窗·机械读数脚本
性质＝纯案头·只读源域（读数域/预注册件/r2 域 0 触）·输出仅落窗域 OUT/
纪律＝判据 0 新造 0 改门限·读数 0 解释 0 调参重跑·未达 0 填·指纹〔实算〕
"""
import json, csv, hashlib, os, sys, statistics, math, difflib, subprocess, datetime
from scipy import stats as st

ROOT = '/home/z/my-project'
N20 = f'{ROOT}/experiments/补实验读数_机2_鲍勃_20261221/n20_fire212'
RD = f'{N20}/readings'
R2 = f'{ROOT}/experiments/PR_CELL正式环读数_鲍勃_20261220_r2'
R2RD = f'{R2}/readings'
PREREG = f'{ROOT}/experiments/点火包_补实验n20_鲍勃_20261221/prereg/预注册修订_n20扩充_队212_20261221.md'
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def sha16(p):
    return sha256(p)[:16]

def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)

def dump(name, obj):
    def _default(o):
        if hasattr(o, 'item'):
            return o.item()
        return str(o)
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, default=_default)

def close(a, b, rel=1e-9, abs_=1e-300):
    if a == b:
        return True
    return bool(abs(a - b) <= rel * max(abs(a), abs(b)) + abs_)

RESULT = {'ts': datetime.datetime.now().astimezone().isoformat(timespec='seconds')}
FAIL = []

# ---------------------------------------------------------------- A. 前置核（fail-loud）
A = {}
exp = {
    'K1_队224': (f'{ROOT}/handover/鲍勃_队224_机2三包复入点火Ⅱ_20261221.md', '9fbc82deef7b568c'),
    'prereg_修订件': (PREREG, '5f09c50c5cb77cda'),
    'n20读数域_MANIFEST': (f'{ROOT}/experiments/补实验读数_机2_鲍勃_20261221/MANIFEST.sha256', '9beddb801de18786'),
}
for k, (p, e) in exp.items():
    got = sha16(p)
    A[k] = {'path': p, 'sha256': sha256(p), 'sha16': got, 'expect': e, 'match': got == e}
    if got != e:
        FAIL.append(f'{k} 指纹不符 {got}≠{e}')
r2m = sha16(f'{R2}/MANIFEST.sha256')
A['r2_MANIFEST'] = {'path': f'{R2}/MANIFEST.sha256', 'sha16': r2m, 'expect': 'f7f52c991a913b20（GOAL/README 在册载值·对读）', 'match': r2m == 'f7f52c991a913b20'}
if r2m != 'f7f52c991a913b20':
    FAIL.append(f'r2 MANIFEST 指纹≠在册载值 {r2m}')
for tag, d in (('n20', f'{ROOT}/experiments/补实验读数_机2_鲍勃_20261221'), ('r2', R2)):
    r = subprocess.run(['sha256sum', '-c', 'MANIFEST.sha256'], cwd=d, capture_output=True, text=True)
    lines = r.stdout.strip().splitlines() if r.stdout.strip() else []
    ok = sum(1 for x in lines if x.endswith(': OK'))
    A[f'{tag}_sha256sum_-c'] = {'rc': r.returncode, 'lines': len(lines), 'ok': ok, 'non_ok': [x for x in lines if not x.endswith(': OK')][:10],
                               'stderr': r.stderr.strip()[:200]}
    if r.returncode != 0 or ok != len(lines) or len(lines) == 0:
        FAIL.append(f'{tag} MANIFEST -c 非 OK {len(lines)-ok}')
# runner / prereg 钉定对读
pin = load(f'{RD}/pin_conservation_log.json')
att = pin['attempts'][0]
A['runner_sha16'] = {'local_runners_copy': sha256(f'{N20}/runners/run_pr_cell212_n20.py'), 'pin_t0': att['t0']['runner'], 'pin_t1': att['t1']['runner'],
                     'run_ledger': [json.loads(x)['runner_sha16'] for x in open(f'{N20}/run_ledger.jsonl', encoding='utf-8') if x.strip() and 'runner_sha16' in json.loads(x)]}
A['prereg_full_sha'] = {'disk': sha256(PREREG), 'pin_t0': att['t0']['prereg_md'], 'pin_t1': att['t1']['prereg_md'],
                        'readings_prereg_copy': sha256(f'{N20}/prereg/预注册修订_n20扩充_队212_20261221.md'),
                        'run_summary_prereg_sha16': load(f'{RD}/run_summary.json')['prereg_sha16']}
A['pin_t0_eq_t1'] = (att['t0'] == att['t1'])
A['pin_n_files'] = len(att['t0'])
A['pin_conserved'] = att['conserved']
A['pin_base_drift_identical'] = att['base_drift_identical']
A['pin_attempts'] = len(pin['attempts'])
A['prereg_先钉后跑_mtime'] = {'prereg_mtime': datetime.datetime.fromtimestamp(os.path.getmtime(PREREG)).isoformat(timespec='seconds'),
                             'run_start': att['run_id'], 't0_ts': att['t0_ts']}
if not (A['pin_t0_eq_t1'] and att['conserved'] and att['base_drift_identical']):
    FAIL.append('pin 守恒核字段非全真')
if not (A['prereg_full_sha']['disk'] == A['prereg_full_sha']['pin_t0'] == A['prereg_full_sha']['pin_t1'] == A['prereg_full_sha']['readings_prereg_copy']
        and A['prereg_full_sha']['disk'].startswith(A['prereg_full_sha']['run_summary_prereg_sha16'])):
    FAIL.append('prereg 钉定 sha 不合')
if not (A['runner_sha16']['local_runners_copy'] == A['runner_sha16']['pin_t0'] and set(A['runner_sha16']['run_ledger']) == {A['runner_sha16']['pin_t0']}):
    FAIL.append('runner sha 不合')
RESULT['A_前置核'] = A
if FAIL:
    RESULT['FAIL_LOUD'] = FAIL
    dump('out_FAIL.json', RESULT)
    print('FAIL-LOUD:', FAIL)
    sys.exit(2)

# 载入读数
rs = load(f'{RD}/run_summary.json')
tps = load(f'{RD}/numerics_tau_per_seed.json')
tau0 = load(f'{RD}/numerics_tau.json')
nl = load(f'{RD}/nl_readings_per_seed.json')
nl0 = load(f'{RD}/nl_readings.json')
go = load(f'{RD}/nl_greedy_outputs_per_seed.json')
ps = load(f'{RD}/per_seed.json')
stats = load(f'{RD}/stats.json')
exitc = load(f'{RD}/exit_files_check.json')
budget = load(f'{RD}/budget_log.json')
det = load(f'{RD}/determinism_check.json')
SEEDS = [20261219 + k * 1009 for k in range(20)]
seeds_rs = rs['seeds']
seeds_ps = [x['seed'] for x in tps['per_seed']]
seeds_nl = [x['seed'] for x in nl['nll_face']]
seeds_gf = [x['seed'] for x in nl['greedy_face']]
seeds_go = [int(k) for k in go.keys()]
seeds_main = [x['seed'] for x in ps]
RESULT['种子集核'] = {'公式': 'SEEDS=[20261219+k·1009 for k in range(20)]（修订件 §二.1）', 'n': len(SEEDS), '首/末': [SEEDS[0], SEEDS[-1]],
                 'run_summary': seeds_rs == SEEDS, 'per_seed(numerics_tau_per_seed)': seeds_ps == SEEDS, 'nl nll_face': seeds_nl == SEEDS,
                 'nl greedy_face': seeds_gf == SEEDS, 'nl_greedy_outputs keys': seeds_go == SEEDS, 'per_seed.json(主环)': seeds_main == SEEDS,
                 'value_check.seeds': att['value_check']['seeds'] == SEEDS}
if not all(v for k, v in RESULT['种子集核'].items() if isinstance(v, bool)):
    FAIL.append('种子集不一致')
    RESULT['FAIL_LOUD'] = FAIL
    dump('out_FAIL.json', RESULT)
    print('FAIL-LOUD:', FAIL)
    sys.exit(2)

# ---------------------------------------------------------------- B. R-PS1–4（numerics_tau_per_seed.json）
P = tps['per_seed']
n = len(P)
gm, ks = tps['gate_mult'], tps['kappa_star']
a5 = [x['A5_logits_bitwise_identical'] for x in P]
a5r = [x['A5_R'] for x in P]
a6 = [x['A6_abs_delta_D'] for x in P]
a6w = [x['A6_Wtop_digest_equal'] for x in P]
a6rep_eq = [x['A6_rep_D'][0] == x['A6_rep_D'][1] for x in P]
a7 = [x['A7_rel_diff'] for x in P]
a7_over = [(x['seed'], x['A7_rel_diff']) for x in P if x['A7_rel_diff'] > 1e-6]
a7_mx = max(P, key=lambda x: x['A7_rel_diff'])
a7_mn = min(P, key=lambda x: x['A7_rel_diff'])
rows9 = []
for x in P:
    tn = x['tau_num_seed']
    int_ge = x['A9_D_int_kstar'] >= gm * tn
    add_le = abs(x['A9_D_add_k0']) <= tn
    tn_calc = max(abs(x['A7_D_twin_torch_fp64']), abs(x['A7_D_twin_numpy_fp64']), x['A6_abs_delta_D'])
    rows9.append({'seed': x['seed'], 'D_int_kstar': x['A9_D_int_kstar'], 'gate=gate_mult·tau_num(seed)': gm * tn, 'int≥门': int_ge,
                  'D_add_k0': x['A9_D_add_k0'], '|D_add_k0|≤τ': add_le, 'tau_num_seed': tn, 'tau_num(seed)=max(|Dt|,|D7np|,abs_delta_D)': tn_calc,
                  'tau 公式合': tn == tn_calc, 'recorded_A9_int_detected': x['A9_int_detected'], 'recorded_A9_additive_not_detected': x['A9_additive_not_detected'],
                  'recomputed_detected(int≥门 ∧ add≤τ)': bool(int_ge and add_le), 'g_u': x['A9_g_u']})
int_cnt = sum(1 for r in rows9 if r['int≥门'])
add_cnt = sum(1 for r in rows9 if r['|D_add_k0|≤τ'])
det_cnt = sum(1 for r in rows9 if r['recomputed_detected(int≥门 ∧ add≤τ)'])
flag_mismatch = [r['seed'] for r in rows9 if r['recorded_A9_int_detected'] != r['recomputed_detected(int≥门 ∧ add≤τ)']]
addflag_mismatch = [r for r in rows9 if r['recorded_A9_additive_not_detected'] != r['|D_add_k0|≤τ']]
B = {
    '件': 'n20_fire212/readings/numerics_tau_per_seed.json',
    'n(文件)': tps['n'], 'n(per_seed 实长)': n, 'gate_mult': gm, 'kappa_star': ks,
    'R-PS1': {'字段': 'per_seed[*].A5_logits_bitwise_identical（＋汇总键 A5_ident_all）', 'true 数': sum(1 for v in a5 if v is True), 'false 数': sum(1 for v in a5 if v is False),
           'A5_ident_all': tps['A5_ident_all'], 'A5_R 取值集': sorted(set(a5r))},
    'R-PS2': {'字段': 'per_seed[*].A6_abs_delta_D', 'mean': statistics.fmean(a6), 'median': statistics.median(a6), 'max': max(a6), 'min': min(a6),
           '非零 seed 数': sum(1 for v in a6 if v != 0.0), 'Wtop_digest_equal true 数': sum(1 for v in a6w if v is True),
           'rep_D[0]==rep_D[1] seed 数': sum(1 for v in a6rep_eq if v)},
    'R-PS3': {'字段': 'per_seed[*].A7_rel_diff', 'min': a7_mn['A7_rel_diff'], 'min_seed': a7_mn['seed'], 'max': a7_mx['A7_rel_diff'], 'max_seed': a7_mx['seed'],
           'median': statistics.median(a7), '>1e-6 seed 数': len(a7_over), '>1e-6 seeds': a7_over, '门限原文': '1e-6（修订件 §三 R-PS3）'},
    'R-PS4': {'字段': 'per_seed[*].A9_int_detected／A9_additive_not_detected（＋汇总键 A9_int_detected_seeds／A9_additive_not_detected_seeds）',
           'int≥门 成立 seed 数(复算)': int_cnt, 'add≤τ 成立 seed 数(复算)': add_cnt, '检出(int≥门∧add≤τ) seed 数(复算)': det_cnt,
           'A9_int_detected_seeds(文件汇总键)': tps['A9_int_detected_seeds'], 'A9_additive_not_detected_seeds(文件汇总键)': tps['A9_additive_not_detected_seeds'],
           '逐 seed 检出率(复算·det_cnt/n)': det_cnt / n, '逐 seed 标志与复算不一致 seeds': flag_mismatch, 'add 标志与复算不一致 seeds': addflag_mismatch,
           'tau_num(seed) 公式不合 seeds': [r['seed'] for r in rows9 if not r['tau 公式合']],
           'int≥门 成立 seeds': [r['seed'] for r in rows9 if r['int≥门']],
           'tau_num(seed) 分布 min/median/max': [min(r['tau_num_seed'] for r in rows9), statistics.median([r['tau_num_seed'] for r in rows9]), max(r['tau_num_seed'] for r in rows9)],
           '逐 seed 明细': rows9},
    'seed0 原块对读(numerics_tau.json·修订件 §二.6「seed0 原块 0 变」)': {
           'A7 torch': [tau0['A7']['D_twin_torch_fp64'], P[0]['A7_D_twin_torch_fp64'], tau0['A7']['D_twin_torch_fp64'] == P[0]['A7_D_twin_torch_fp64']],
           'A7 numpy': [tau0['A7']['D_twin_numpy_fp64'], P[0]['A7_D_twin_numpy_fp64'], tau0['A7']['D_twin_numpy_fp64'] == P[0]['A7_D_twin_numpy_fp64']],
           'A6 rep1 D': [tau0['A6']['repeats'][0]['D'], P[0]['A6_rep_D'][0], tau0['A6']['repeats'][0]['D'] == P[0]['A6_rep_D'][0]],
           'A9 D_int': [tau0['A9']['D_int'], P[0]['A9_D_int_kstar'], tau0['A9']['D_int'] == P[0]['A9_D_int_kstar']],
           'A9 D_add': [tau0['A9']['D_add'], P[0]['A9_D_add_k0'], tau0['A9']['D_add'] == P[0]['A9_D_add_k0']],
           'tau_num': [tau0['tau']['tau_num'], P[0]['tau_num_seed'], stats['J1_prime']['tau_num'], tau0['tau']['tau_num'] == P[0]['tau_num_seed'] == stats['J1_prime']['tau_num']]},
}
RESULT['B_R-PS'] = B

# ---------------------------------------------------------------- C. R-NL1–2（nl_readings_per_seed.json／nl_greedy_outputs_per_seed.json）
nf = nl['nll_face']
means, sds, ci_lo, ci_hi = [], [], [], []
nl_rows = []
for e in nf:
    pr = e['probes']
    v = [q['dnll_on_off'] for q in pr]
    m = statistics.fmean(v)
    sd1 = st.tstd(v)
    dfree = len(v) - 1
    tcrit95 = st.t.ppf(0.975, dfree)
    tcrit90 = st.t.ppf(0.95, dfree)
    half95 = tcrit95 * sd1 / math.sqrt(len(v))
    half90 = tcrit90 * sd1 / math.sqrt(len(v))
    means.append(e['mean_dnll'])
    sds.append(e['sd_dnll'])
    ci_lo.append(e['ci95_dnll'][0])
    ci_hi.append(e['ci95_dnll'][1])
    nl_rows.append({'seed': e['seed'], 'probes_N': len(pr), 'mean_dnll(文件)': e['mean_dnll'], 'mean_dnll(探针复算)': m, 'mean 合': close(m, e['mean_dnll']),
                    'sd_dnll(文件)': e['sd_dnll'], 'sd_dnll(ddof=1 复算)': sd1, 'sd 合': close(sd1, e['sd_dnll']),
                    'median(文件)': e['median_dnll'], 'median(复算)': statistics.median(v), 'median 合': close(statistics.median(v), e['median_dnll']),
                    'max_abs(文件)': e['max_abs_dnll'], 'max_abs(复算·max|dnll|)': max(abs(x) for x in v),
                    'ci95(文件)': e['ci95_dnll'], 'ci95(t 复算)': [m - half95, m + half95], 'ci95 合': close(m - half95, e['ci95_dnll'][0]) and close(m + half95, e['ci95_dnll'][1]),
                    'ci90(文件)': e['ci90_dnll'], 'ci90(t 复算)': [m - half90, m + half90], 'ci90 合': close(m - half90, e['ci90_dnll'][0]) and close(m + half90, e['ci90_dnll'][1]),
                    'mean_dnll_sham': e['mean_dnll_sham'], 'mean_js_on_last': e['js_dummy'] if 'js_dummy' in e else e['mean_js_on_last']})
gf = nl['greedy_face']
rates = {k: [g['greedy_change_rate'][k] for g in gf] for k in ('on_vs_off', 'sham_vs_off', 'off_vs_base')}
sha_formula = None
sha_ok = {k: 0 for k in ('base', 'cell_on', 'cell_off', 'sham')}
sha_try = {}
rate_re = {'on_vs_off': [], 'sham_vs_off': [], 'off_vs_base': []}
sha_eq_bo = []
for g in gf:
    s = str(g['seed'])
    txt = go[s]
    for st_ in ('base', 'cell_on', 'cell_off', 'sham'):
        if len(txt[st_]) != nl['probes_N']:
            FAIL.append(f'greedy 输出条数≠probes_N seed={s} state={st_}')
    rate_re['on_vs_off'].append(sum(1 for a, b in zip(txt['cell_on'], txt['cell_off']) if a != b) / len(txt['cell_on']))
    rate_re['sham_vs_off'].append(sum(1 for a, b in zip(txt['sham'], txt['cell_off']) if a != b) / len(txt['sham']))
    rate_re['off_vs_base'].append(sum(1 for a, b in zip(txt['cell_off'], txt['base']) if a != b) / len(txt['cell_off']))
    sha_eq_bo.append(g['greedy_outputs_sha16']['base'] == g['greedy_outputs_sha16']['cell_off'])
    for st_ in ('base', 'cell_on', 'cell_off', 'sham'):
        cands = {
            'sha256("\\n".join(texts))': hashlib.sha256('\n'.join(txt[st_]).encode('utf-8')).hexdigest()[:16],
            'sha256(json.dumps(texts,ensure_ascii=False))': hashlib.sha256(json.dumps(txt[st_], ensure_ascii=False).encode('utf-8')).hexdigest()[:16],
            'sha256(json.dumps(texts))': hashlib.sha256(json.dumps(txt[st_]).encode('utf-8')).hexdigest()[:16],
            'sha256("".join(texts))': hashlib.sha256(''.join(txt[st_]).encode('utf-8')).hexdigest()[:16],
        }
        rec = g['greedy_outputs_sha16'][st_]
        for nm, hv in cands.items():
            sha_try[nm] = sha_try.get(nm, 0) + (1 if hv == rec else 0)
for nm, c in sha_try.items():
    if c == len(gf) * 4:
        sha_formula = nm
rate_match = {k: [close(a, b) for a, b in zip(rate_re[k], rates[k])] for k in rates}
C = {
    '件': 'n20_fire212/readings/nl_readings_per_seed.json（＋nl_greedy_outputs_per_seed.json）',
    'probes_N(文件)': nl['probes_N'],
    'R-NL1': {'字段': 'nll_face[*].mean_dnll／sd_dnll／ci95_dnll／ci90_dnll（逐探针键 probes[*].dnll_on_off）',
           'nll_face seed 数': len(nf), 'probes/seed 取值集': sorted(set(r['probes_N'] for r in nl_rows)),
           '20 seed mean_dnll 分布 min/median/max': [min(means), statistics.median(means), max(means)],
           'min/max 所在 seed': [nf[means.index(min(means))]['seed'], nf[means.index(max(means))]['seed']],
           'seed 间 sd(ddof=1)': st.tstd(means), 'seed 间 sd(ddof=0)': st.tstd(means, ddof=0),
           '探针 sd(sd_dnll) 20 值 min/median/max': [min(sds), statistics.median(sds), max(sds)],
           '20 个 ci95 下界全>0': all(x > 0 for x in ci_lo),
           '逐 seed 探针复算 mean/sd/median/ci95/ci90 全合 seeds 数': sum(1 for r in nl_rows if r['mean 合'] and r['sd 合'] and r['median 合'] and r['ci95 合'] and r['ci90 合']),
           '合并 p 值': '0 计算（读法原文「0 合并成新 p 值」）', '逐 seed 明细': nl_rows},
    'R-NL2': {'字段': 'greedy_face[*].greedy_change_rate{on_vs_off,sham_vs_off,off_vs_base}（＋greedy_done_seeds）',
           'greedy_face seed 数': len(gf), 'greedy_done_seeds(文件)': nl['greedy_done_seeds'], 'nl_greedy_outputs_per_seed 键数': len(go),
           '每 seed 每态输出条数取值集': sorted(set(len(go[str(g['seed'])][st_]) for g in gf for st_ in ('base', 'cell_on', 'cell_off', 'sham'))),
           '三率分布': {k: {'min': min(v), 'median': statistics.median(v), 'max': max(v), '取值集(升序·前 12)': sorted(set(v))[:12], '取值种数': len(set(v)),
                          '逐 seed 原样': [[g['seed'], g['greedy_change_rate'][k]] for g in gf]} for k, v in rates.items()},
           '三率由输出件复算(不等条数/50) 与文件逐 seed 合': {k: sum(1 for x in rate_match[k] if x) for k in rates},
           'base sha16==cell_off sha16 的 seed 数': sum(1 for x in sha_eq_bo if x),
           '输出件 sha16 重算径对上公式': sha_formula, 'sha16 重算各候选式命中数(满 80 为对上)': sha_try},
    'seed0 原块对读(nl_readings.json·stats.NL_A·修订件 §二.6)': {
           'nll_face[0].seed': nf[0]['seed'],
           'mean_dnll': [nl_rows[0]['mean_dnll(文件)'], stats['NL_A']['mean_dnll'], nl_rows[0]['mean_dnll(文件)'] == stats['NL_A']['mean_dnll']],
           'median_dnll': [nl_rows[0]['median(文件)'], stats['NL_A']['median_dnll'], nl_rows[0]['median(文件)'] == stats['NL_A']['median_dnll']],
           'max_abs_dnll': [nl_rows[0]['max_abs(文件)'], stats['NL_A']['max_abs_dnll'], nl_rows[0]['max_abs(文件)'] == stats['NL_A']['max_abs_dnll']],
           'ci95': [nl_rows[0]['ci95(文件)'], stats['NL_A']['ci95_dnll'], nl_rows[0]['ci95(文件)'] == stats['NL_A']['ci95_dnll']],
           'ci90': [nl_rows[0]['ci90(文件)'], stats['NL_A']['ci90_dnll'], nl_rows[0]['ci90(文件)'] == stats['NL_A']['ci90_dnll']],
           'greedy on_vs_off': [gf[0]['greedy_change_rate']['on_vs_off'], stats['NL_A']['change_rate_on_vs_off'], gf[0]['greedy_change_rate']['on_vs_off'] == stats['NL_A']['change_rate_on_vs_off']]},
}
RESULT['C_R-NL'] = C

# ---------------------------------------------------------------- D. 主环判据机械读数（v2 §四原文承用·修订件头注「主判据 J1′…一律以定稿 v2 原文为准」＋§二.6）
def paired(a, b):
    d = [x - y for x, y in zip(a, b)]
    m = statistics.fmean(d)
    sd = st.tstd(d)
    n_ = len(d)
    t = st.ttest_rel(a, b)
    half = st.t.ppf(0.975, n_ - 1) * sd / math.sqrt(n_)
    return {'n': n_, 'mean': m, 'sd': sd, 'd_原文式(mean/sd)': m / sd, 't_paired(mean/(sd/√n))': m / (sd / math.sqrt(n_)), 'p_two_sided(float)': float(t.pvalue),
            'ci95': [m - half, m + half], 'mean_a': statistics.fmean(a), 'mean_b': statistics.fmean(b)}

Dt = [x['D_true'] for x in ps]
Ds = [x['D_sham'] for x in ps]
Dp = [x['D_pseudo'] for x in ps]
Dt1 = [x['D_true_S100'] for x in ps]
Ds1 = [x['D_sham_S100'] for x in ps]
j30 = paired(Dt, Ds)
j100 = paired(Dt1, Ds1)
tau = stats['J1_prime']['tau_num']
J = stats['J1_prime']
# runner 源码原文（只读取证·runners/run_pr_cell212_n20.py L701–704）
src_lines = open(f'{N20}/runners/run_pr_cell212_n20.py', encoding='utf-8').read().splitlines()
RUNNER_SRC = {'L%d' % (i + 1): src_lines[i].strip() for i in range(700, 710)}
rowsD = list(csv.DictReader(open(f'{RD}/readings_D.csv', encoding='utf-8')))
csvD = {(r['arm'], int(r['seed'])): float(r['D_float64']) for r in rowsD}
csv_cons = {arm: sum(1 for x in ps if csvD[(arm, x['seed'])] == x[key]) for arm, key in (('A1', 'D_true'), ('A8_sham', 'D_sham'), ('A4_pseudo', 'D_pseudo'), ('A1_S100', 'D_true_S100'), ('A8_S100', 'D_sham_S100'))}
Dm = {
    '判据原文(v2 §四.1)': 'J1′＝同时满足 (a) d＝mean(ΔD)/sd(ΔD)≥0.8；(b) 配对 t 双侧 p<0.05；(c) 配对差 95% CI 下界＞τ_num（τ_num＝A7 可加孪生|D| 95% 分位与 A6 扰动|ΔD| 95% 分位之较大者）；(d) 方向 true＞pseudo 且 true＞sham。四项全达＝支持；否则＝未获支持。',
    'runner 统计段源码原文(只读取证·runners/run_pr_cell212_n20.py L701–711)': RUNNER_SRC,
    'tau_num(stats.json J1_prime.tau_num＝seed0 原块·修订件 R-PS2「τ_num 取法 0 改」)': tau,
    'S=30 (stats.json J1_prime)': {
        'mean': J['mean'], 'sd': J['sd'], 'd_paired(字段)': J['d_paired'], 'p_two_sided': J['p_two_sided'], 'ci95': J['ci95'], 'n': J['n'], 'ci95_lower_gt_tau': J['ci95_lower_gt_tau'],
        'dir_true_gt_sham': J['dir_true_gt_sham'], 'dir_true_gt_pseudo': J['dir_true_gt_pseudo'], 'raw_means': J['raw_means'], 'four_conditions_met': J['four_conditions_met'],
        'readout_for_adjudication.J1_S30': stats['readout_for_adjudication']['J1_S30'],
        'd_原文式 mean/sd': j30['d_原文式(mean/sd)'], 't_paired mean/(sd/√n)': j30['t_paired(mean/(sd/√n))'], 'd_paired 字段==t_paired(逐位)': J['d_paired'] == j30['t_paired(mean/(sd/√n))'],
        '(a) 按原文式 d≥0.8': j30['d_原文式(mean/sd)'] >= 0.8, '(a) 按 runner d_paired 字段≥0.8': J['d_paired'] >= 0.8,
        '(b) p<0.05': J['p_two_sided'] < 0.05, '(c) ci95 下界>tau_num': J['ci95'][0] > tau,
        '(d) true>pseudo': J['raw_means']['D_true'] > J['raw_means']['D_pseudo'], '(d) true>sham': J['raw_means']['D_true'] > J['raw_means']['D_sham'],
        'per_seed.json 配对复算': j30,
        '复算合(mean/sd/t/p/ci95)': [close(j30['mean'], J['mean']), close(j30['sd'], J['sd']), close(j30['t_paired(mean/(sd/√n))'], J['d_paired']), close(j30['p_two_sided(float)'], J['p_two_sided']),
                                 close(j30['ci95'][0], J['ci95'][0]), close(j30['ci95'][1], J['ci95'][1])]},
    'S=100 延展子臂 (stats.json J1_prime.S100)': {
        'mean': J['S100']['mean'], 'sd': J['S100']['sd'], 'd_paired(字段)': J['S100']['d_paired'], 'p_two_sided': J['S100']['p_two_sided'], 'ci95': J['S100']['ci95'],
        'd_原文式 mean/sd': j100['d_原文式(mean/sd)'], 't_paired mean/(sd/√n)': j100['t_paired(mean/(sd/√n))'], 'd_paired 字段==t_paired(逐位)': J['S100']['d_paired'] == j100['t_paired(mean/(sd/√n))'],
        '(a) 按原文式 d≥0.8': j100['d_原文式(mean/sd)'] >= 0.8, '(a) 按 runner d_paired 字段≥0.8': J['S100']['d_paired'] >= 0.8,
        '(b) p<0.05': J['S100']['p_two_sided'] < 0.05, '(c) ci95 下界>tau_num(席侧同式对读·S100 块无该字段)': J['S100']['ci95'][0] > tau,
        '(d) true>pseudo': '不适用（S=100 无 pseudo 臂·per_seed.json 无 D_pseudo_S100 键·stats S100 块无该字段）', '(d) true>sham': j100['mean_a'] > j100['mean_b'],
        '注': 'runner S100 块无 four_conditions_met／ci95_lower_gt_tau／pseudo 字段·上列 (a)(b)(c)(d-真>假) 为席侧按 v2 §四.1 同式机械对读·定谳归主控',
        'per_seed.json 配对复算': j100,
        '复算合(mean/sd/t/p/ci95)': [close(j100['mean'], J['S100']['mean']), close(j100['sd'], J['S100']['sd']), close(j100['t_paired(mean/(sd/√n))'], J['S100']['d_paired']), close(j100['p_two_sided(float)'], J['S100']['p_two_sided']),
                                 close(j100['ci95'][0], J['S100']['ci95'][0]), close(j100['ci95'][1], J['S100']['ci95'][1])]},
    'readings_D.csv 对 per_seed.json 逐 seed 逐位合数/20': csv_cons,
    'J3_prime(stats.json)': stats['J3_prime'],
    'CELL_NULL(stats.json)': stats['CELL_NULL'],
    'NL_A(stats.json)': stats['NL_A'],
    'holm(stats.json)': stats['holm'],
    'readout_for_adjudication(stats.json)': stats['readout_for_adjudication'],
}
RESULT['D_主环'] = Dm

# ---------------------------------------------------------------- E. 判死线四项＋A9 seed0 门＋实现级 fail-loud 两项（修订件 §三 判死线行原文）
hd = budget['hard_deadline_epoch']
end_dt = datetime.datetime.fromisoformat(budget['ts']).astimezone()
E = {
    '判死线原文(修订件 §三)': '定稿 v2 §三 四项＋A9 seed0 门原样生效；另增实现级 fail-loud 两项＝R-PS1 任一 false、预算闸/出口件齐核缺任一。',
    '①钉定面指纹守恒核(v2 §三①)': {'件/键': 'pin_conservation_log.json attempts[0].t0/t1/conserved/base_drift_identical', 'attempts': len(pin['attempts']), 't0==t1 逐件': A['pin_t0_eq_t1'],
                          '件数': A['pin_n_files'], 'conserved': att['conserved'], 'base_drift_identical': att['base_drift_identical'], 't1_reason': att['t1_reason'],
                          '逐件 sha256': att['t1']},
    '②预算闸(v2 §三②)': {'件/键': 'budget_log.json wall_s/wall_cap_s/disk_b/disk_cap_b/status/abort_reason/hard_deadline_epoch', 'wall_s': budget['wall_s'], 'wall_cap_s(90 min)': budget['wall_cap_s'],
                     'wall_s≤wall_cap_s': budget['wall_s'] <= budget['wall_cap_s'], 'disk_b': budget['disk_b'], 'disk_cap_b(2GB)': budget['disk_cap_b'], 'disk_b≤disk_cap_b': budget['disk_b'] <= budget['disk_cap_b'],
                     'status': budget['status'], 'abort_reason': budget['abort_reason'], 'pin_t1_conserved': budget['pin_t1_conserved'],
                     'hard_deadline_epoch→本地时': datetime.datetime.fromtimestamp(hd).astimezone().isoformat(timespec='seconds'), 'budget ts': budget['ts'], 'ts<hard_deadline': end_dt.timestamp() < hd,
                     '开机窗目标≤1.5h/硬帽 2.0h': '全程 13:19:42→14:40:09＝1.341 h（队224 K1 §六 承引值·本窗 0 机面 0 复测）'},
    '③值面缺位核(v2 §三③)': {'件/键': 'pin_conservation_log.json attempts[0].value_check', 'n_arms': att['value_check']['n_arms'], 'arms': att['value_check']['arms'],
                       'seeds n': len(att['value_check']['seeds']), 'S': att['value_check']['S'], 'S_EXT': att['value_check']['S_EXT'], 'R': att['value_check']['R'], 'eps': att['value_check']['eps'], 'lr': att['value_check']['lr'],
                       'optimizer_state_rule(非空)': bool(att['value_check']['optimizer_state_rule']), 'train_text_sha256(非空)': bool(att['value_check']['train_text_sha256']),
                       'nl_probes_N': att['value_check']['nl_probes_N'], 'criterion_source': att['value_check']['criterion_source'], 'outputs 条数': len(att['value_check']['outputs']),
                       '探针集/提示行/划分 sha(在 t0 钉定)': {k: att['t0'][k] for k in ('data_split.json', 'nl_probes.json', 'prompt_lines.json')},
                       '版本登记(run_summary.versions 键数)': len(rs['versions'])},
    '④出口件齐核(v2 §三④＋修订件 §五 增列 3)': {'件/键': 'exit_files_check.json expected_n/present/missing', 'expected_n': exitc['expected_n'], 'present n': len(exitc['present']), 'missing': exitc['missing'],
                          'missing 数': len(exitc['missing']), 'dryrun': exitc['dryrun'], 'ts': exitc['ts']},
    'A9 seed0 门(v2 §2.3 A9·numerics_tau.json)': {'件/键': 'numerics_tau.json A9.detected／tau.A9_int_detected／tau.A9_additive_not_detected／tau.A9_detected', 'D_int': tau0['A9']['D_int'], 'tau_num': tau0['tau']['tau_num'],
                            '10·tau_num': 10 * tau0['tau']['tau_num'], 'D_int≥10·tau_num': tau0['A9']['D_int'] >= 10 * tau0['tau']['tau_num'], '|D_add|': abs(tau0['A9']['D_add']), '|D_add|≤tau_num': abs(tau0['A9']['D_add']) <= tau0['tau']['tau_num'],
                            'A9.detected': tau0['A9']['detected'], 'A9_int_detected': tau0['tau']['A9_int_detected'], 'A9_additive_not_detected': tau0['tau']['A9_additive_not_detected'],
                            'readout.A9_detected': stats['readout_for_adjudication']['A9_detected']},
    '实现级 fail-loud 其一(R-PS1 任一 false)': {'false 数': B['R-PS1']['false 数']},
    '实现级 fail-loud 其二(预算闸/出口件齐核缺任一)': {'出口件 missing 数': len(exitc['missing']), 'budget status': budget['status'], 'abort_reason': budget['abort_reason']},
}
RESULT['E_判死线'] = E

# ---------------------------------------------------------------- F. R-DUP（readings/ 同名件 vs r2 在册 readings/）
def walk(a, b, path, out, cap):
    if len(out) >= cap:
        return
    if type(a) != type(b) and not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        out.append({'path': path, 'a': a, 'b': b, 'kind': 'type'}); return
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append({'path': f'{path}/{k}', 'a': None, 'b': b[k], 'kind': 'only_b'}); continue
            if k not in b:
                out.append({'path': f'{path}/{k}', 'a': a[k], 'b': None, 'kind': 'only_a'}); continue
            walk(a[k], b[k], f'{path}/{k}', out, cap)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append({'path': f'{path}[len]', 'a': len(a), 'b': len(b), 'kind': 'len'}); return
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f'{path}[{i}]', out, cap)
    else:
        if not (a == b or (isinstance(a, float) and isinstance(b, float) and a == b)):
            out.append({'path': path, 'a': a, 'b': b, 'kind': 'value'})

def toplevel_summary(diffs):
    c = {}
    for d in diffs:
        k = d['path'].split('/', 2)[1] if d['path'].startswith('/') and '/' in d['path'][1:] else d['path']
        c[k] = c.get(k, 0) + 1
    return dict(sorted(c.items(), key=lambda kv: -kv[1]))

names_n = sorted(os.listdir(RD))
names_r = sorted(os.listdir(R2RD))
common = [x for x in names_n if x in names_r]
only_n = [x for x in names_n if x not in names_r]
only_r = [x for x in names_r if x not in names_n]
CAP = 20000
ledger, detail = [], {}
for nm in common:
    pa, pb = f'{RD}/{nm}', f'{R2RD}/{nm}'
    sa, sb = sha256(pa), sha256(pb)
    row = {'file': f'readings/{nm}', 'sha256_16_n20': sa[:16], 'sha256_16_r2': sb[:16], 'bytes_n20': os.path.getsize(pa), 'bytes_r2': os.path.getsize(pb), 'same': sa == sb}
    if sa != sb:
        diffs = []
        if nm.endswith('.json'):
            try:
                walk(load(pa), load(pb), '', diffs, CAP)
            except Exception as ex:  # noqa
                diffs = [{'path': '', 'kind': 'parse_error', 'a': str(ex)[:120], 'b': ''}]
        elif nm.endswith('.jsonl'):
            la, lb = open(pa, encoding='utf-8').read().splitlines(), open(pb, encoding='utf-8').read().splitlines()
            for i, (x, y) in enumerate(zip(la, lb)):
                if x != y:
                    diffs.append({'path': f'L{i+1}', 'a': x, 'b': y, 'kind': 'line'})
        elif nm.endswith('.csv'):
            la, lb = open(pa, encoding='utf-8').read().splitlines(), open(pb, encoding='utf-8').read().splitlines()
            ha, hb = la[0].split(','), lb[0].split(',')
            if ha != hb:
                diffs.append({'path': 'header', 'a': ha, 'b': hb, 'kind': 'header'})
            for i, (x, y) in enumerate(zip(la[1:], lb[1:])):
                if x != y:
                    ca, cb = x.split(','), y.split(',')
                    diffs.append({'path': f'row{i+1}:{ca[0]}/{ca[1]}', 'a': x, 'b': y, 'kind': 'row',
                                  'cells': [[ha[j], ca[j], cb[j]] for j in range(min(len(ca), len(ha))) if j < len(cb) and ca[j] != cb[j]]})
        else:
            la, lb = open(pa, encoding='utf-8').read().splitlines(), open(pb, encoding='utf-8').read().splitlines()
            sm = difflib.SequenceMatcher(None, la, lb, autojunk=False)
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag != 'equal':
                    diffs.append({'path': f'L{i1+1}-{i2}/r2 L{j1+1}-{j2}', 'kind': tag, 'a': la[i1:i2][:40], 'b': lb[j1:j2][:40]})
        row['n_diff'] = len(diffs)
        row['truncated'] = len(diffs) >= CAP
        row['top_keys'] = toplevel_summary(diffs) if nm.endswith('.json') else None
        row['kinds'] = {k: sum(1 for d in diffs if d['kind'] == k) for k in sorted(set(d['kind'] for d in diffs))}
        detail[nm] = {'n_diff': len(diffs), 'top_keys': row['top_keys'], 'diffs': diffs}
    ledger.append(row)
F = {'对象': 'n20_fire212/readings/（本窗 n=20·机2）vs PR_CELL正式环读数_鲍勃_20261220_r2/readings/（r2 在册）',
     '本窗 readings 件数': len(names_n), 'r2 readings 件数': len(names_r), '同名件数': len(common),
     '相同件数': sum(1 for r in ledger if r['same']), '差异件数': sum(1 for r in ledger if not r['same']), '仅本窗有 件数': len(only_n), '仅本窗有': only_n,
     '仅 r2 有 件数': len(only_r), '仅 r2 有': only_r, '台账': ledger}
# 附带面（非 R-DUP 判点）：同名非 readings 件 sha 对读
side = []
for rel in ('DONE', 'run_ledger.jsonl', 'watchdog_verify.json', 'prereg/data_split.json', 'prereg/nl_probes.json', 'prereg/prompt_lines.json', 'a55/c164_latest_pt.pt', 'a55/c164_best_effect_pt.pt'):
    pa, pb = f'{N20}/{rel}', f'{R2}/{rel}'
    if os.path.exists(pa) and os.path.exists(pb):
        sa, sb = sha256(pa), sha256(pb)
        side.append({'file': rel, 'sha256_16_n20': sa[:16], 'sha256_16_r2': sb[:16], 'same': sa == sb, 'bytes_n20': os.path.getsize(pa), 'bytes_r2': os.path.getsize(pb)})
F['附带面_非判点_同名件'] = side
rs2 = load(f'{R2RD}/run_summary.json')
F['环境面_run_summary.versions_n20'] = rs['versions']
F['环境面_run_summary.versions_r2'] = rs2['versions']
F['环境面_差异键'] = {k: [rs['versions'].get(k), rs2['versions'].get(k)] for k in sorted(set(rs['versions']) | set(rs2['versions'])) if rs['versions'].get(k) != rs2['versions'].get(k)}
F['运行面'] = {k: [rs.get(k), rs2.get(k)] for k in ('prereg_sha16', 'prereg_name', 'wall_s', 'disk_b', 'ts_end', 'S', 'S_EXT', 'R', 'lr', 'eps', 'recon_err_max_abs', 'base_drift_identical')}
F['运行面_键序'] = ['n20', 'r2']
F['seed 面'] = {'seeds 逐位同': rs['seeds'] == rs2['seeds'], 'n': [len(rs['seeds']), len(rs2['seeds'])]}
F['runner 面'] = {'n20 runner_sha16': A['runner_sha16']['pin_t0'][:16], 'r2 runner_sha16': [json.loads(x)['runner_sha16'][:16] for x in open(f'{R2}/run_ledger.jsonl', encoding='utf-8') if x.strip() and 'runner_sha16' in json.loads(x)][0]}
RESULT['F_R-DUP'] = F
dump('out_dup_detail.json', detail)
RESULT['ts_end'] = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
dump('out_table.json', RESULT)
print('OK  A✓ 种子集✓ R-PS: ident_true=%d a6nz=%d a7>1e-6=%d a9 int=%d add=%d det=%d | R-NL: nll=%d greedy=%d done=%s sha_formula=%s | J30 合=%s J100 合=%s | R-DUP same=%d diff=%d onlyN=%d onlyR=%d' % (
    B['R-PS1']['true 数'], B['R-PS2']['非零 seed 数'], len(a7_over), int_cnt, add_cnt, det_cnt, len(nf), len(gf), nl['greedy_done_seeds'], sha_formula,
    all(Dm['S=30 (stats.json J1_prime)']['复算合(mean/sd/t/p/ci95)']), all(Dm['S=100 延展子臂 (stats.json J1_prime.S100)']['复算合(mean/sd/t/p/ci95)']),
    F['相同件数'], F['差异件数'], len(only_n), len(only_r)))
if FAIL:
    print('FAIL:', FAIL)
    sys.exit(3)
