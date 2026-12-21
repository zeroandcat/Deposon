import os,re,glob,time,json,hashlib
H='/home/z/my-project'; W=H+'/agents/6af678a0a4cfe601fbc337d2/win_ledger207_20261221/ev'
cut=time.mktime(time.strptime('2026-12-20 23:15:00','%Y-%m-%d %H:%M:%S'))
scan=time.strftime('%Y-%m-%d %H:%M:%S')
def sha16(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()[:16]
rows=[]
for root in ['handover','handover/ledger','shared','paper','board','experiments','deliverables']:
    for p in glob.glob(H+'/'+root+'/**/*',recursive=True):
        if not os.path.isfile(p): continue
        st=os.stat(p)
        if st.st_mtime<=cut: continue
        if '/win_' in p: continue
        rel=os.path.relpath(p,H)
        if rel.startswith('agents/'): continue
        if os.path.basename(p).startswith('PI_帧存_'):
            cat='PI帧存(仅件名指纹)'; nl='-'
        else:
            try:
                with open(p,'rb') as f: nl=f.read().count(b'\n')
            except: nl='?'
            if rel.startswith('handover/回执_主控'): cat='主控回执'
            elif rel.startswith('handover/回执_') or '/回执_' in rel: cat='执行回执'
            elif rel.startswith('handover/归档_'): cat='归档剪档'
            elif rel.startswith('handover/'): cat='handover件'
            elif rel.startswith('shared/'): cat='shared件'
            elif rel.startswith('paper/'): cat='paper件'
            elif rel.startswith('board/'): cat='board件'
            elif rel.startswith('deliverables/'): cat='deliverables'
            else: cat='experiments件'
        rows.append((cat,rel,sha16(p),nl,st.st_size,time.strftime('%m-%d %H:%M',time.localtime(st.st_mtime))))
rows.sort(key=lambda r:(r[0],r[1]))
with open(W+'/ev03_sources.tsv','w') as f:
    f.write('类别\t件\tsha16\t行数\t字节\tmtime\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
from collections import Counter
c=Counter(r[0] for r in rows)
print('scan',scan,'total',len(rows),dict(c))
# non-md heavy files in experiments
print('experiments non-md:',sum(1 for r in rows if r[0]=='experiments件' and not r[1].endswith('.md')))
print('top-level handover count:',sum(1 for r in rows if r[1].startswith('handover/') and r[1].count('/')==1))
