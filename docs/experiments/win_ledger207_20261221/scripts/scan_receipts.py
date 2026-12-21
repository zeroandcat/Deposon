import os,re,glob,time,json,hashlib,subprocess
H='/home/z/my-project'
W=H+'/agents/6af678a0a4cfe601fbc337d2/win_ledger207_20261221/ev'
def sha16(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()[:16]
cut=time.mktime(time.strptime('2026-12-20 23:15:00','%Y-%m-%d %H:%M:%S'))
recs=[]
for f in sorted(glob.glob(H+'/handover/回执_主控_*验收*.md')):
    if os.stat(f).st_mtime<=cut: continue
    t=open(f,encoding='utf-8').read()
    recs.append((os.path.basename(f),f,t))
# candidate files
cands={}
for pat in ['handover/*.md','shared/*.md','paper/*.tex','paper/post/*','experiments/**/*.md','board/*.md','handover/ledger/*.md']:
    for p in glob.glob(H+'/'+pat,recursive=True):
        if os.path.isfile(p): cands[p]=sha16(p)
out=[]
for name,f,t in recs:
    lines=t.split('\n')
    head=lines[0]
    m=re.search(r'第\s*(\d+)\s*例',head); ex=int(m.group(1)) if m else None
    mq=re.search(r'队(\d+)',head); q=mq.group(1) if mq else None
    s16=set(re.findall(r'(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])',t))
    hit={os.path.relpath(p,H):s for p,s in cands.items() if s in s16}
    # conclusion line
    concl=''
    for ln in lines[1:8]:
        if any(k in ln for k in ['success','受阻','fail-loud','判定','结论','判达']):
            concl=ln.strip()[:160]; break
    out.append(dict(receipt=name,ex=ex,queue=q,sha16=sha16(f),lines=t.count('\n')+1,bytes=os.stat(f).st_size,
                   mtime=time.strftime('%m-%d %H:%M',time.localtime(os.stat(f).st_mtime)),head=head[:120],concl=concl,hits=hit))
json.dump(out,open(W+'/ev02_receipts_scan.json','w'),ensure_ascii=False,indent=1)
for o in out:
    print(o['ex'],o['queue'],o['sha16'],o['lines'],o['mtime'],'|',o['receipt'],'| hits:',len(o['hits']))
    for k,v in sorted(o['hits'].items()): print('    ',v,k)
