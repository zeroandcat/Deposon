#!/usr/bin/env python3
"""ev02 载值对表：两本所载 16 位指纹值 ↔ 磁盘实算索引。
只输出：命中计数、未命中值清单（值/两本行号/行首 60 字）。0 打印任何文件内容。"""
import hashlib, os, re, sys, json
ROOT = '/home/z/my-project'
W = os.path.join(ROOT, 'agents/6af67759cef4a126c2173135/win_gate215_20261221/evidence')
SCAN_DIRS = ['handover', 'board', 'experiments', 'agents/6af67759cef4a126c2173135']
MAXB = 64 * 1024 * 1024
idx = {}
nfiles = 0
for d in SCAN_DIRS:
    base = os.path.join(ROOT, d)
    for dp, dn, fn in os.walk(base):
        for f in fn:
            p = os.path.join(dp, f)
            try:
                if os.path.getsize(p) > MAXB:
                    continue
                with open(p, 'rb') as fh:
                    h = hashlib.sha256(fh.read()).hexdigest()[:16]
            except Exception:
                continue
            nfiles += 1
            idx.setdefault(h, []).append(os.path.relpath(p, ROOT))
hexre = re.compile(r'(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])')
out = []
summary = []
unmatched_total = 0
for name in ['GOAL.md', 'README.md']:
    with open(os.path.join(ROOT, name), encoding='utf-8', errors='replace') as fh:
        lines = fh.read().split('\n')
    tot = hit = 0
    un = []
    for i, ln in enumerate(lines, 1):
        for m in hexre.finditer(ln):
            v = m.group(0)
            tot += 1
            if v in idx:
                hit += 1
            else:
                un.append((i, v))
    unmatched_total += len(un)
    summary.append((name, tot, hit, len(un)))
    out.append(f'## {name} 未命中 {len(un)} 处（载值 {tot}·命中 {hit}）')
    for i, v in un:
        out.append(f'{name}:L{i}\t{v}\t{lines[i-1][:60]}')
with open(os.path.join(W, 'ev02_loaded_values.tsv'), 'w', encoding='utf-8') as fh:
    fh.write(f'# ev02 载值对表（扫描 {nfiles} 件·目录 {SCAN_DIRS}·仅 sha256 索引·0 内容输出）\n')
    for s in summary:
        fh.write(f'# {s[0]}: 载值 {s[1]}·命中 {s[2]}·未命中 {s[3]}\n')
    fh.write('\n'.join(out) + '\n')
json.dump(idx, open('/home/z/my-project/agents/6af67759cef4a126c2173135/_idx215.json', 'w'))
print('scanned', nfiles)
for s in summary:
    print(s)
