#!/usr/bin/env python3
"""队201 全史回捞·ev03 引用指纹↔盘面全库对表（只读）
引用面（citing corpus）＝handover/＋paper/＋board/＋patrol/＋deliverables/＋shared/＋呈送*/呈阅*/＋根级 md（帧存件 0 开读·二进制 0 读）
被引面（index）＝ev01_inventory.tsv（sha16→路径·basename→路径）
每枚 16 位十六进制引用值分类：
  MATCH_ANCHORED      同行锚定件名在盘且现值逐位合
  LINECOUNT_NOTE      指纹合但引用行数≠盘上行数（表述级）
  APPENDED_AFTER      锚定件在盘·指纹不合·被引件 mtime 晚于引用件（追加后版本·有解）
  MISMATCH_UNEXPLAINED 锚定件在盘·指纹不合·被引件 mtime 不晚于引用件（勘正候选）
  HIT_OTHER_FILE      值在库命中他件而锚定件现值不合（锚定误配候选）
  HIT_NOANCHOR        值在库命中·同行无件名锚（0 判读）
  MISSING_FILE        同行锚定件名全库 0 命中（断链候选）
  PRIVATE_HINT        0 命中·同行含他席私区路径提示（C.12 0 读·不可判）
  FRAMESTORE_HINT     0 命中·同行含帧存件提示（帧存件按名登记 0 开读·不可判）
  UNHIT_NOANCHOR      0 命中·无锚（历史版/机上件/数值巧合·不逐条判读）
"""
import os, re, sys, json, collections
ROOT = '/home/z/my-project'
W = sys.argv[1]
inv = sys.argv[2]
tok_re = re.compile(r'(?<![0-9a-fA-F])[0-9a-f]{16}(?![0-9a-fA-F])')
_run_re = re.compile(r'[^\s`´"“”‘’<>（）()【】〔〕《》·｜|＝+＋,，;；:：]+')
_EXTS = tuple('.' + e for e in 'md|tsv|txt|json|py|tex|bib|pdf|png|log|sha256|csv|svg|sh|jpg|jpeg|html|js|mjs|ts'.split('|'))
class _N:
    def __init__(s, e, g): s._e, s._g = e, g
    def end(s): return s._e
    def start(s): return s._e - len(s._g)
    def group(s, i=1): return s._g
def names_in(line):
    out = []
    for m in _run_re.finditer(line):
        r = m.group(0)
        if len(r) <= len(_EXTS[0]):
            continue
        low = r.lower()
        if low.endswith(_EXTS):
            out.append(_N(m.end(), r[-200:]))
    return out
EXT_OK = {'.md', '.tsv', '.txt', '.json', '.log', '.sha256', '.tex', '.bib', '.csv'}
MAXB = 30 * 1024 * 1024
idx = collections.defaultdict(list)
byname = collections.defaultdict(list)
meta = {}
with open(inv, encoding='utf-8') as f:
    next(f)
    for line in f:
        p, s16, sz, mt, cls = line.rstrip('\n').split('\t')
        meta[p] = (int(sz), int(mt), cls)
        if cls == 'HASHED':
            idx[s16].append(p)
        byname[os.path.basename(p)].append(p)
def pref(paths):
    return sorted(paths, key=lambda p: (0 if p.startswith('handover/') else 1 if not p.startswith('experiments/') else 2, len(p)))
DOMS = ['handover', 'paper', 'board', 'patrol', 'deliverables', 'shared',
        '呈送_主控_20261215_问责整改与R3处置', '呈阅_两本结构优化本_20261216']
corpus = []
for d in DOMS:
    for dp, dns, fns in os.walk(os.path.join(ROOT, d)):
        for fn in fns:
            if '帧存' in fn or 'rag_index' in fn:
                continue
            if os.path.splitext(fn)[1].lower() in EXT_OK:
                p = os.path.join(dp, fn)
                if os.path.getsize(p) <= MAXB:
                    corpus.append(os.path.relpath(p, ROOT))
for fn in os.listdir(ROOT):
    p = os.path.join(ROOT, fn)
    if os.path.isfile(p) and fn.lower().endswith('.md'):
        corpus.append(fn)
corpus.sort()
occ = {}
n_occ = 0
for cf in corpus:
    try:
        with open(os.path.join(ROOT, cf), 'rb') as f:
            data = f.read().decode('utf-8', errors='replace')
    except Exception:
        continue
    print('READ', cf, len(data), flush=True)
    for ln, line in enumerate(data.split('\n'), 1):
        toks = list(tok_re.finditer(line))
        if not toks:
            continue
        names = names_in(line)
        for i, m in enumerate(toks):
            n_occ += 1
            tok = m.group(0).lower()
            prev_end = toks[i - 1].end() if i > 0 else -1
            next_start = toks[i + 1].start() if i + 1 < len(toks) else 10 ** 9
            before = [n for n in names if n.end() <= m.start() and n.end() >= max(prev_end, m.start() - 160)]
            after = [n for n in names if n.start() >= m.end() and n.start() <= min(next_start, m.end() + 100)]
            anchor = before[-1].group(1) if before else (after[0].group(1) if after else '')
            lc = re.match(r'\s*[/／]\s*(\d{1,6})(?!\d)', line[m.end():m.end() + 10])
            e = occ.setdefault(tok, {'files': set(), 'first': None, 'anchors': collections.Counter(), 'lc': set(), 'priv': False, 'frame': False})
            e['files'].add(cf)
            if anchor:
                e['anchors'][os.path.basename(anchor)] += 1
            if lc:
                e['lc'].add(int(lc.group(1)))
            if re.search(r'agents/(?!6af67759cef4a126c2173135)[0-9a-f]{20,}', line):
                e['priv'] = True
            if '帧存' in line:
                e['frame'] = True
            if e['first'] is None:
                e['first'] = (cf, ln, anchor, line.strip()[:160])
def nlines(p):
    if meta.get(p, (0,))[0] > 5 * 1024 * 1024:
        return -2
    try:
        with open(os.path.join(ROOT, p), 'rb') as f:
            return f.read().count(b'\n')
    except Exception:
        return -1
print('CORPUS DONE distinct=%d' % len(occ), flush=True)
rows = []
cls_count = collections.Counter()
for tok, e in occ.items():
    cf, ln, anchor, snip = e['first']
    cm = meta.get(cf, (0, 0, ''))[1]
    anchors = [a for a, _ in e['anchors'].most_common(2)]
    cls = ''; tgt = ''; tgtm = 0; note = ''
    hit = idx.get(tok)
    if hit:
        paths = pref(hit)
        tgt = paths[0]; tgtm = meta[tgt][1]
        apaths = byname.get(os.path.basename(anchor)) if anchor else None
        if apaths:
            if any(meta[p][2] == 'HASHED' and p in hit for p in apaths):
                cls = 'MATCH_ANCHORED'
                lcs = {nlines(p) for p in apaths if p in hit}
                if e['lc'] and not (e['lc'] & lcs):
                    cls = 'LINECOUNT_NOTE'; note = 'cite_lines=%s disk_lines=%s' % (sorted(e['lc']), sorted(lcs))
            else:
                cls = 'HIT_OTHER_FILE'
        else:
            cls = 'HIT_NOANCHOR'
    else:
        if anchors and all(a in byname for a in anchors[:1]) and byname.get(os.path.basename(anchor)):
            apaths = pref(byname[os.path.basename(anchor)])
            cls = 'APPENDED_AFTER' if meta[apaths[0]][1] > cm else 'MISMATCH_UNEXPLAINED'
            tgt = apaths[0]; tgtm = meta[apaths[0]][1]
        elif anchor and os.path.basename(anchor) not in byname:
            cls = 'MISSING_FILE'
        elif e['priv']:
            cls = 'PRIVATE_HINT'
        elif e['frame']:
            cls = 'FRAMESTORE_HINT'
        else:
            cls = 'UNHIT_NOANCHOR'
    cls_count[cls] += 1
    rows.append((cls, tok, anchor, ';'.join(anchors), tgt, ';'.join(pref(idx.get(tok, []))[:3]), str(len(e['files'])), str(cm), str(tgtm), cf, str(ln), note, snip.replace('\t', ' ')))
order = ['MISSING_FILE', 'MISMATCH_UNEXPLAINED', 'HIT_OTHER_FILE', 'LINECOUNT_NOTE', 'APPENDED_AFTER', 'MATCH_ANCHORED', 'HIT_NOANCHOR', 'PRIVATE_HINT', 'FRAMESTORE_HINT', 'UNHIT_NOANCHOR']
rows.sort(key=lambda r: (order.index(r[0]), r[10], r[9], r[1]))
with open(os.path.join(W, 'evidence', 'ev03_ref_tokens.tsv'), 'w', encoding='utf-8') as f:
    f.write('class\ttoken\tfirst_anchor\tanchors\tanchor_path_on_disk\thit_paths\tn_citing_files\tciting_mtime\tanchor_mtime\tfirst_citing_file\tline\tnote\tsnippet\n')
    for r in rows:
        f.write('\t'.join(r) + '\n')
with open(os.path.join(W, 'evidence', 'ev03_summary.json'), 'w', encoding='utf-8') as f:
    json.dump({'corpus_files': len(corpus), 'occurrences': n_occ, 'distinct_tokens': len(occ), 'class_counts': dict(cls_count)}, f, ensure_ascii=False, indent=1)
print('corpus=%d occ=%d distinct=%d' % (len(corpus), n_occ, len(occ)))
for k in order:
    print(k, cls_count.get(k, 0))
