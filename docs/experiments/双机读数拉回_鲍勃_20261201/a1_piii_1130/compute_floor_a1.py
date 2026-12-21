#!/usr/bin/env python3
# compute_floor_a1.py — A1 训练面 P-iii 地板计算件（鲍勃-实验分析师 新件·非已验面·0 触已验代码）
# 口径源: 重做案 T-R2（P-iii 噪声地板 = N>=5 独立 GPU 短跑·指标分布地板·vs N3 地板 0.011719 交叉核）
#         AC-80 历史锚 = r32 rep4 vs rep5 最大相对差（loss 1.66e-3 / ce 7.26e-3 / kl 1.49e-3 / grad_norm 2.32e-2·重做案主案 §2 R2）
#         锚统计量 = cmp_ac80.py 原式: max over steps{10,20,30,40} of |a[k]-b[k]|/max(|b[k]|,1e-12)（base=后跑者）
# 两义位材料位（PR_R2-P3T fail-loud 呈报·夜间双审代裁候追认）:
#   读法甲（主口径候选·cmp_ac80 同层镜像）= N 跑全 pairwise（i<j 时序·base=后跑者）每字段 max
#   读法乙（副材料）= pairwise 双向 symmetric max
#   全 pairwise 双向矩阵＋全步逐行落盘（per_step_all）——任一替代口径可事后复推 0 重跑
# 判读权 PI: 三出口判定（重做案 §2 R2）0 自判——本件只出材料位
import json, os, sys, hashlib, itertools

BASE = os.path.dirname(os.path.abspath(__file__))
FIELDS = ['loss', 'ce', 'kl', 'grad_norm']
ANCHOR_STEPS = [10, 20, 30, 40]
AC80_ANCHOR = {'loss': 1.66e-3, 'ce': 7.26e-3, 'kl': 1.49e-3, 'grad_norm': 2.32e-2}
N3_FLOOR = 0.011719


def sha16_file(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]


def rel(a, b, k):
    try:
        return abs(a[k] - b[k]) / max(abs(b[k]), 1e-12)
    except Exception:
        return float('nan')


def main(n):
    runs = []
    for i in range(1, n + 1):
        p = os.path.join(BASE, 'run_%d' % i, 'smoke_train.json')
        st = json.load(open(p, encoding='utf-8'))
        rows = {r['step']: r for r in st['rows']}
        runs.append({'i': i, 'path': os.path.relpath(p, BASE), 'schema': st.get('schema'),
                     'steps': st.get('steps'), 'rows': rows,
                     'smoke_sha16': sha16_file(p),
                     'anchor_vals': {f: {str(s): rows.get(s, {}).get(f) for s in ANCHOR_STEPS} for f in FIELDS}})
    matrix = {f: {} for f in FIELDS}
    floor_a = {f: 0.0 for f in FIELDS}
    floor_b = {f: 0.0 for f in FIELDS}
    for f in FIELDS:
        for i, j in itertools.combinations(range(n), 2):
            common = sorted(set(runs[i]['rows']) & set(runs[j]['rows']))
            per = {str(s): rel(runs[i]['rows'][s], runs[j]['rows'][s], f) for s in common}
            a_vals = [per[str(s)] for s in ANCHOR_STEPS if str(s) in per]
            b_vals = [max(per[str(s)], rel(runs[j]['rows'][s], runs[i]['rows'][s], f)) for s in ANCHOR_STEPS if str(s) in per]
            a_max = max(a_vals) if a_vals else float('nan')
            b_max = max(b_vals) if b_vals else float('nan')
            matrix[f]['%d->%d' % (i + 1, j + 1)] = {'anchor_steps_max_a': a_max,
                                                    'anchor_steps_symmax_b': b_max,
                                                    'per_step_all': per}
            floor_a[f] = max(floor_a[f], a_max)
            floor_b[f] = max(floor_b[f], b_max)
    report = {
        'schema': 'a1_piii_floor_v1', 'n_runs': n, 'fields': FIELDS, 'anchor_steps': ANCHOR_STEPS,
        'per_run': [{'i': r['i'], 'smoke_sha16': r['smoke_sha16'], 'steps': r['steps'],
                     'anchor_vals': r['anchor_vals']} for r in runs],
        'floor_reading_a_primary': floor_a, 'floor_reading_b_material': floor_b,
        'ac80_anchor': AC80_ANCHOR, 'n3_floor_crossnote': N3_FLOOR,
        'cmp_material_only': {f: {'floor_a': floor_a[f], 'anchor': AC80_ANCHOR[f],
                                  'floor_a_ge_anchor': bool(floor_a[f] >= AC80_ANCHOR[f]),
                                  'floor_b': floor_b[f],
                                  'floor_b_ge_anchor': bool(floor_b[f] >= AC80_ANCHOR[f])} for f in FIELDS},
        'pairwise_matrix': matrix,
        'note': '材料位 0 自判——三出口判定权 PI（重做案 §2 R2·PR_R2-P3T）·读法甲=cmp_ac80 同层镜像（pairwise i<j·base=后跑者·max over anchor steps）·读法乙=symmetric max（副材料）·per_step_all=全步双向可复推基面·读数留机待明晨拉回后正式核验面'
    }
    out = os.path.join(BASE, 'floor_report.json')
    json.dump(report, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('FLOOR-REPORT-WRITTEN %s' % out)
    for f in FIELDS:
        print('%-9s floor_a=%.3e floor_b=%.3e anchor=%.3e a_ge=%s b_ge=%s' % (
            f, floor_a[f], floor_b[f], AC80_ANCHOR[f],
            floor_a[f] >= AC80_ANCHOR[f], floor_b[f] >= AC80_ANCHOR[f]))
    print('N3-crossnote max_floor_a=%.3e vs 0.011719' % max(floor_a.values()))
    return 0


if __name__ == '__main__':
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 5))
