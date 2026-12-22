#!/usr/bin/env python3
# ev03: 两本载值对表（指纹/行数 vs ev02 索引·只读·输出仅件名/计数/短上下文·0 帧存内容）
import json, re

ROOT = '/home/z/my-project/'
idx = json.load(open('ev02_idx.json'))['idx']
HEX = re.compile(r'(?<![0-9a-fA-F])([0-9a-f]{16})(?![0-9a-fA-F])')
PAIR = re.compile(r'`?(?:〔实算〕)?/(\d+)')

res = {}
for book in ['GOAL.md', 'README.md']:
    lines = open(ROOT + book, encoding='utf-8').read().split('\n')
    toks = {}
    occ = []
    for i, l in enumerate(lines, 1):
        for m in HEX.finditer(l):
            h = m.group(1)
            tail = l[m.end():m.end() + 14]
            mn = PAIR.match(tail)
            N = int(mn.group(1)) if mn else None
            toks.setdefault(h, set()).add(N)
            occ.append((i, h, N, l[max(0, m.start() - 40):m.end() + 24]))
    hit = [h for h in toks if h in idx]
    miss = sorted(set(h for h in toks if h not in idx))
    nmis = []
    nok = 0
    npair = 0
    for (i, h, N, ctx) in occ:
        if N is None or h not in idx:
            continue
        npair += 1
        nls = [e[2] for e in idx[h]]
        if N in nls:
            nok += 1
        else:
            nmis.append((i, h, N, sorted(set(x for x in nls if x is not None)), ctx))
    missocc = [(i, h, N, ctx) for (i, h, N, ctx) in occ if h in set(miss)]
    res[book] = {'lines': len(lines), 'hex_distinct': len(toks), 'hex_hit': len(hit),
                 'hex_miss': len(miss), 'pairs': npair, 'pairs_ok': nok, 'pairs_bad': len(nmis),
                 'miss_occ': missocc, 'nmis': nmis}

json.dump(res, open('ev03_result.json', 'w'), ensure_ascii=False, indent=0)
for b, r in res.items():
    print(b, 'lines', r['lines'], '| hex_distinct', r['hex_distinct'], 'hit', r['hex_hit'], 'miss', r['hex_miss'],
          '| pairs', r['pairs'], 'ok', r['pairs_ok'], 'bad', r['pairs_bad'])
print()
print('=== 行数不符位（指纹命中·/N 与索引 wc-l 不合）===')
for b, r in res.items():
    for (i, h, N, nls, ctx) in r['nmis']:
        print(f'{b} L{i} `{h}`/{N} 索引行数={nls} | …{ctx}…')
