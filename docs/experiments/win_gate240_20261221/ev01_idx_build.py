#!/usr/bin/env python3
# ev01: 只读指纹索引（sha256 全量·行数＝wc -l 口径＝换行符计数·0 内容输出）
import os, sys, json, hashlib, time
ROOT='/home/z/my-project'
SCOPES=['handover','board','experiments','paper','patrol','deliverables','shared','upload','download',
        'agents/6af67759cef4a126c2173135']
SELF='agents/6af67759cef4a126c2173135/win_gate240_20261221'
TEXT_EXT=('.md','.txt','.tsv','.csv','.json','.py','.sh','.tex','.log','.yaml','.yml','.toml','.xml','.html','.svg')
MAXNL=8*1024*1024
t0=time.time(); idx={}; n=0; nb=0
def add(p,rel):
    global n,nb
    try:
        h=hashlib.sha256()
        with open(p,'rb') as f:
            first=f.read(1<<20); h.update(first); rest=None
            nl=first.count(b'\n') if len(first)<=MAXNL else None
            size=len(first)
            while True:
                chunk=f.read(1<<22)
                if not chunk: break
                h.update(chunk); size+=len(chunk)
                if nl is not None and size<=MAXNL: nl+=chunk.count(b'\n')
                else: nl=None if nl is not None else nl
        key=h.hexdigest()[:16]
        idx.setdefault(key,[]).append([rel,size,nl]); n+=1; nb+=size
    except Exception as e:
        idx.setdefault('ERR',[]).append([rel,0,str(e)[:40]])
for sc in SCOPES:
    base=os.path.join(ROOT,sc)
    if not os.path.isdir(base): continue
    for dp,dn,fn in os.walk(base):
        if dp.startswith(os.path.join(ROOT,SELF)): continue
        for f in fn:
            p=os.path.join(dp,f)
            if os.path.islink(p) or not os.path.isfile(p): continue
            add(p,os.path.relpath(p,ROOT))
for f in sorted(os.listdir(ROOT)):
    p=os.path.join(ROOT,f)
    if os.path.isfile(p) and not os.path.islink(p): add(p,f)
out={'built':time.strftime('%F %T'),'files':n,'bytes':nb,'secs':round(time.time()-t0,1),'idx':idx}
json.dump(out,open('ev02_idx.json','w'),ensure_ascii=False)
print('files',n,'bytes',nb,'secs',round(time.time()-t0,1),'keys',len(idx),'ERR',len(idx.get('ERR',[])))
