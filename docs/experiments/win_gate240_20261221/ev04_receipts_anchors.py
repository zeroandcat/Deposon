#!/usr/bin/env python3
# ev04: 回执台账（12-21 主控验收回执系）＋前缀锚复算＋行数口径件·只读·输出仅指纹/行数/件名
import re, os, hashlib, subprocess

ROOT = '/home/z/my-project'
H = os.path.join(ROOT, 'handover')
out = []
books = {b: open(os.path.join(ROOT, b), encoding='utf-8').read() for b in ('GOAL.md', 'README.md')}
rows = []
for f in sorted(os.listdir(H)):
    m = re.match(r'回执_主控_队(\d+)验收_20261221\.md$', f)
    if not m:
        continue
    b = open(os.path.join(H, f), 'rb').read()
    h = hashlib.sha256(b).hexdigest()[:16]
    nl = b.count(b'\n')
    occ = []
    for bn, s in books.items():
        n_ok = n_bad = 0
        bad = set()
        for mm in re.finditer(re.escape(h), s):
            x = re.match(r'`?(?:〔实算〕)?/(\d+)', s[mm.end():mm.end() + 14])
            if not x:
                continue
            if int(x.group(1)) == nl:
                n_ok += 1
            else:
                n_bad += 1
                bad.add(int(x.group(1)))
        occ.append(f'{bn} 合{n_ok}/不合{sorted(bad) if bad else 0}')
    rows.append((int(m.group(1)), h, nl, ' ; '.join(occ)))
out.append('## ev04-a 回执_主控_队N验收_20261221 台账（盘上 sha16 / wc-l 行｜两本所载「指纹/行数」对位）')
out.append(f'件数={len(rows)}')
for q, h, nl, occ in rows:
    out.append(f'队{q}｜`{h}`/{nl}｜{occ}')


def head_hashes(path, ns):
    res = []
    with open(path, 'rb') as fh:
        data = fh.read()
    lines = data.split(b'\n')
    body = lines[:-1] if data.endswith(b'\n') else lines
    for n in ns:
        res.append((n, hashlib.sha256(b'\n'.join(body[:n]) + b'\n').hexdigest()[:16]))
    return data.count(b'\n'), len(body), len(data), res


out.append('')
out.append('## ev04-b 前缀锚复算（head -n N | sha256）')
p = os.path.join(ROOT, 'board/值守看板_The_True_Double_Binding.md')
nl, phys, nb, hs = head_hashes(p, [1201, 1124, 1081, 1068, 1051, 1041, 974, 922, 903])
out.append(f'看板｜sha16={hashlib.sha256(open(p,"rb").read()).hexdigest()[:16]}｜wc-l={nl} 物理行={phys} bytes={nb}')
out.append('看板前缀锚: ' + ' ; '.join(f'前{n}行 `{h}`' for n, h in hs))
p = os.path.join(H, '主控_候条件积压清单_20261208.md')
nl, phys, nb, hs = head_hashes(p, [290, 291, 293, 294, 295, 327, 328, 329, 330, 331, 332])
out.append(f'积压清单｜sha16={hashlib.sha256(open(p,"rb").read()).hexdigest()[:16]}｜wc-l={nl} 物理行={phys} bytes={nb}（末行无换行符={not open(p,"rb").read().endswith(b"\n")}）')
out.append('积压清单前缀锚: ' + ' ; '.join(f'前{n}行 `{h}`' for n, h in hs))

out.append('')
out.append('## ev04-c 行数口径件（wc-l vs 物理行·末行无换行符）')
idx = __import__('json').load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ev02_idx.json')))['idx']
for h in ['a456657bf9e30b05', 'fe222ca7d0b0ebcb', '0622f45c3187557f', '766ba8e2e0ce5280', '6721aca011466bea', 'd44243372c9f4a66', '2f2b838f338c9706']:
    for rel, size, nl in idx.get(h, []):
        if size > 60 * 1024 * 1024:
            continue
        d = open(os.path.join(ROOT, rel), 'rb').read()
        out.append(f'`{h}`｜wc-l={d.count(b"\n")} 物理行={d.count(b"\n") + (0 if d.endswith(b"\n") else 1)}｜{rel}')

open('ev04_receipts_anchors.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
