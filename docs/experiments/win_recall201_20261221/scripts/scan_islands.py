#!/usr/bin/env python3
"""队201 全史回捞·ev04 孤岛扫描（只读）
(a) 队号配对：席件（<席>_队N_…）↔ 主控验收回执（回执_主控_队N…）
(b) handover/ 件被引面：件名（或回执件名前缀）在引用语料他件中出现次数（0＝孤岛候选）
(c) 两本 §六/§4.4 所引路径逐件存在性核
"""
import os, re, sys, collections, json
ROOT = '/home/z/my-project'
W = sys.argv[1]
inv = sys.argv[2]
meta = {}
with open(inv, encoding='utf-8') as f:
    next(f)
    for line in f:
        p, s16, sz, mt, cls = line.rstrip('\n').split('\t')
        meta[p] = (int(sz), int(mt), cls)
ho = [p for p in meta if p.startswith('handover/')]
# (a)
seat_re = re.compile(r'^(爱丽丝|查理|阿兰|鲍勃|戴夫)_队(\d+)[A-Za-z]?[_\-]')
rec_re = re.compile(r'^回执_主控_队(\d+)[A-Za-z]?')
seat = collections.defaultdict(list); mainrec = collections.defaultdict(list)
for p in ho:
    b = os.path.basename(p)
    m = seat_re.match(b)
    if m:
        seat[int(m.group(2))].append(b)
    m = rec_re.match(b)
    if m:
        mainrec[int(m.group(1))].append(b)
with open(os.path.join(W, 'evidence', 'ev04a_window_pairs.tsv'), 'w', encoding='utf-8') as f:
    f.write('queue_n\tseat_files\tn_seat\tmain_receipts\tn_main\tpair_class\n')
    for n in sorted(set(seat) | set(mainrec)):
        s, r = seat.get(n, []), mainrec.get(n, [])
        c = 'BOTH' if s and r else ('SEAT_ONLY_NO_MAIN_RECEIPT' if s else 'MAIN_RECEIPT_ONLY_NO_SEAT_FILE')
        f.write('%d\t%s\t%d\t%s\t%d\t%s\n' % (n, ';'.join(s), len(s), ';'.join(r), len(r), c))
# (b)
name_re = re.compile(r'([^\s`´"“”‘’<>（）()【】〔〕《》·｜|＝+＋,，;；:：]{1,160}?\.(?:md|tsv|txt|json|py|tex|bib|pdf|png|log|sha256|csv|svg|sh|jpg|jpeg|html|js|mjs|ts|pt|gguf))')
pre_re = re.compile(r'回执_主控_队\d+[A-Za-z]?[^\s`´"“”‘’<>（）()【】〔〕《》·｜|＝+＋]{0,12}')
EXT_OK = {'.md', '.tsv', '.txt', '.json', '.log', '.sha256', '.tex', '.bib', '.csv'}
DOMS = ['handover', 'paper', 'board', 'patrol', 'deliverables', 'shared',
        '呈送_主控_20261215_问责整改与R3处置', '呈阅_两本结构优化本_20261216']
mentions = collections.Counter()
prefix_mentions = collections.Counter()
nfiles = 0
def feed(data):
    for m in name_re.finditer(data):
        mentions[os.path.basename(m.group(1))] += 1
    for m in pre_re.finditer(data):
        prefix_mentions[m.group(0)] += 1
for d in DOMS:
    for dp, dns, fns in os.walk(os.path.join(ROOT, d)):
        for fn in fns:
            if '帧存' in fn or os.path.splitext(fn)[1].lower() not in EXT_OK or os.path.getsize(os.path.join(dp, fn)) > 30 * 1024 * 1024:
                continue
            nfiles += 1
            try:
                feed(open(os.path.join(dp, fn), 'rb').read().decode('utf-8', errors='replace'))
            except Exception:
                pass
for fn in ('GOAL.md', 'README.md'):
    feed(open(os.path.join(ROOT, fn), 'rb').read().decode('utf-8', errors='replace')); nfiles += 1
# self-mention discount: own filename appears in own title line (1 次)
with open(os.path.join(W, 'evidence', 'ev04b_handover_islands.tsv'), 'w', encoding='utf-8') as f:
    f.write('path\tsize\tmtime\tname_mentions\tnote\n')
    cnt = collections.Counter()
    for p in sorted(ho):
        b = os.path.basename(p)
        if meta[p][2] != 'HASHED':
            cnt['FRAMESTORE_NAME_ONLY(0 判)'] += 1
            f.write('%s\t%d\t%d\t%s\t%s\n' % (p, meta[p][0], meta[p][1], 'NA', 'FRAMESTORE_NAME_ONLY'))
            continue
        m = rec_re.match(b)
        if m:
            key = '回执_主控_' + m.group(0)[len('回执_主控_'):]
            mm = max(mentions[b], prefix_mentions[key])
            note = 'receipt_prefix=' + key
        else:
            mm = mentions[b]; note = ''
        if mm <= 1:
            c = 'ISLAND_CANDIDATE(0 他件引用)'
        elif mm <= 3:
            c = 'LOW_REF(2–3)'
        else:
            c = 'REFERENCED(>=4)'
        cnt[c] += 1
        f.write('%s\t%d\t%d\t%d\t%s\t%s\n' % (p, meta[p][0], meta[p][1], mm, c, note))
# (c)
path_re = re.compile(r'(?:handover|experiments|board|patrol|agents|paper|deliverables|repos|shared|upload)/[^\s`´"“”‘’<>·｜|＝（）()〔〕「」]+')
res = []
for fn in ('README.md', 'GOAL.md'):
    data = open(os.path.join(ROOT, fn), 'rb').read().decode('utf-8', errors='replace')
    for ln, line in enumerate(data.split('\n'), 1):
        for m in path_re.finditer(line):
            raw = m.group(0)
            p = raw.rstrip('/').rstrip(''',.;:、，。；：''')
            p = re.split(r'〔|（|\(|\s', p)[0] if re.search(r'〔|（|\(', p) and not os.path.exists(os.path.join(ROOT, re.split(r'〔|（|\(', p)[0])) else p
            ex = os.path.exists(os.path.join(ROOT, p))
            res.append((fn, ln, raw, p, 'EXISTS' if ex else 'MISSING', 'DIR' if ex and os.path.isdir(os.path.join(ROOT, p)) else 'FILE'))
with open(os.path.join(W, 'evidence', 'ev04c_two_books_paths.tsv'), 'w', encoding='utf-8') as f:
    f.write('book\tline\traw\tnormalized\texist\tkind\n')
    for r in res:
        f.write('\t'.join(map(str, r)) + '\n')
print('corpus_files=%d' % nfiles)
print('pairs:', collections.Counter(('BOTH' if seat.get(n) and mainrec.get(n) else 'SEAT_ONLY' if seat.get(n) else 'MAIN_ONLY') for n in set(seat) | set(mainrec)))
print('islands:', dict(cnt))
print('paths:', collections.Counter((r[0], r[4]) for r in res))
