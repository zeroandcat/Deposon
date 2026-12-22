#!/usr/bin/env python3
"""队201 全史回捞·ev01 盘点（只读·sha256 全量·帧存件仅按件名登记 0 开读）
扫描域＝handover/experiments/paper/deliverables/board/patrol/shared/upload/呈送*/呈阅*/根级件/本席私区
排除＝repos/ 工作树（仅取 refs 面·ev02）·他席私区〔C.12〕·.git/·帧存件（0 开读）·.env
"""
import hashlib, os, sys, time
ROOT = '/home/z/my-project'
OUT = sys.argv[1]
ME = 'agents/6af67759cef4a126c2173135'
DOMS = ['handover', 'experiments', 'paper', 'deliverables', 'board', 'patrol', 'shared', 'upload',
        '呈送_主控_20261215_问责整改与R3处置', '呈阅_两本结构优化本_20261216', ME]
def sha16(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()[:16]
rows, skipped_frame, skipped_err = [], [], []
t0 = time.time()
def add(p):
    st = os.lstat(p)
    if os.path.basename(p).startswith('PI_帧存') or '帧存' in os.path.basename(p):
        skipped_frame.append((p, st.st_size, int(st.st_mtime))); return
    try:
        s16 = sha16(p)
    except Exception as e:
        skipped_err.append((p, type(e).__name__)); return
    rows.append((os.path.relpath(p, ROOT), s16, st.st_size, int(st.st_mtime)))
for d in DOMS:
    for dp, dns, fns in os.walk(os.path.join(ROOT, d), followlinks=False):
        dns[:] = [x for x in dns if x != '.git']
        for fn in fns:
            if fn == '.env' or fn.endswith('.env'):
                continue
            add(os.path.join(dp, fn))
for fn in sorted(os.listdir(ROOT)):
    p = os.path.join(ROOT, fn)
    if os.path.isfile(p) and not os.path.islink(p) and fn != '.env':
        add(p)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('relpath\tsha16\tsize\tmtime\tclass\n')
    for r in sorted(rows):
        f.write('%s\t%s\t%d\t%d\tHASHED\n' % r)
    for p, sz, mt in sorted(skipped_frame):
        f.write('%s\tFRAMESTORE_NAME_ONLY\t%d\t%d\tFRAMESTORE_NAME_ONLY\n' % (os.path.relpath(p, ROOT), sz, mt))
    for p, e in sorted(skipped_err):
        f.write('%s\tERR_%s\t0\t0\tERR\n' % (os.path.relpath(p, ROOT), e))
print('hashed=%d framestore_name_only=%d err=%d elapsed=%.1fs' % (len(rows), len(skipped_frame), len(skipped_err), time.time() - t0))
