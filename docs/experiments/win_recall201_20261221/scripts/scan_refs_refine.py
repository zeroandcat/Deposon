#!/usr/bin/env python3
"""ev03b·ev03 二次精核（只读）：带目录的锚定件按路径后缀解析·裸件名按全库同名单解析
在 ev03 基础上把「指纹不符/缺位」细分为可判读类；帧存锚定件一律 FRAMESTORE（0 开读）
"""
import os, sys, collections, time
ROOT = '/home/z/my-project'
W = sys.argv[1]; inv = sys.argv[2]
meta = {}; byname = collections.defaultdict(list); paths = []
with open(inv, encoding='utf-8') as f:
    next(f)
    for line in f:
        p, s16, sz, mt, cls = line.rstrip('\n').split('\t')
        meta[p] = (s16, int(sz), int(mt), cls); paths.append(p)
        byname[os.path.basename(p)].append(p)
def resolve(anchor):
    a = anchor.strip().strip('`').rstrip('/')
    a = a.split('…')[-1].lstrip('/.')
    b = os.path.basename(a)
    if '帧存' in b:
        return 'FRAMESTORE', []
    if '/' in a:
        d = os.path.dirname(a).split('/')[-1]
        cands = [p for p in byname.get(b, []) if ('/' + d + '/') in ('/' + p + '/') or p.endswith(a)]
        return ('SUFFIX' if cands else 'SUFFIX_ABSENT'), cands
    return 'BASENAME', byname.get(b, [])
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(W, 'evidence', 'ev03_ref_tokens.tsv'), encoding='utf-8')]
hdr, body = rows[0], rows[1:]
out = []; cnt = collections.Counter()
for r in body:
    cls, tok, anchor = r[0], r[1], r[2]
    cm = int(r[7]); ncf = int(r[6])
    if cls in ('MATCH_ANCHORED', 'LINECOUNT_NOTE') or not anchor:
        cnt[cls] += 1; out.append(r + [cls]); continue
    kind, cands = resolve(anchor)
    if kind == 'FRAMESTORE':
        c2 = 'FRAMESTORE_ANCHORED'
    elif not cands:
        c2 = 'MISSING_FILE' if kind == 'SUFFIX_ABSENT' and not byname.get(os.path.basename(anchor.split('…')[-1])) else ('BASENAME_ELSEWHERE_ONLY' if kind == 'SUFFIX_ABSENT' else 'MISSING_FILE')
    else:
        hit = [p for p in cands if meta[p][0] == tok]
        if hit:
            c2 = 'MATCH_BY_PATH' if kind == 'SUFFIX' else 'MATCH_BY_BASENAME'
        else:
            newer = any(meta[p][2] > cm for p in cands)
            c2 = 'STALE_APPEND_EXPLAINED' if newer else 'FP_MISMATCH_UNEXPLAINED'
    cnt[c2] += 1; out.append(r + [c2])
with open(os.path.join(W, 'evidence', 'ev03b_ref_tokens_refined.tsv'), 'w', encoding='utf-8') as f:
    f.write('\t'.join(hdr + ['refined_class']) + '\n')
    for r in out:
        f.write('\t'.join(r) + '\n')
for k, v in cnt.most_common():
    print(k, v)
