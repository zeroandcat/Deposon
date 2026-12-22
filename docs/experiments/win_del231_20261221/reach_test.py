#!/usr/bin/env python3
# 队231 匿名可达性探针：仅 HTTP 状态码·0 凭据·0 下载正文（HEAD）
import sys, urllib.parse, subprocess, json
INV='/home/z/my-project/agents/6af675ea2ac8b49dca4b0351/win_repo188_20261220/inventory_classified.tsv'
tag = sys.argv[1]  # pre / post
rows=[l.rstrip('\n').split('\t') for l in open(INV,encoding='utf-8') if l.strip()][1:]
r1=[(r[1],r[4],r[6]) for r in rows if r[3]=='R1']
sha={'rev5':'2aa30f389777dc0d539deb4d902e636be9b753f7','private/v5preR3':'1b06e9b66561f2d06e3148700d6aa39d6d258991'}
import time
def code(url):
    last='EXC'
    for attempt in range(4):
        try:
            out=subprocess.run(['curl','-sI','-o','/dev/null','-w','%{http_code}','--max-time','30','-A','deposon-audit',url],capture_output=True,text=True,timeout=45)
            last=out.stdout.strip() or 'ERR'
        except Exception as e:
            last='EXC'
        if last not in ('000','ERR','EXC'):
            time.sleep(0.4); return last
        time.sleep(2.0+attempt)
    return last+'(retry4)'
out=[]
# branch-level
for br in ['rev5','private/v5preR3']:
    out.append(f'BRANCH_PAGE {br} https://github.com/zeroandcat/Deposon/tree/{urllib.parse.quote(br)} -> {code("https://github.com/zeroandcat/Deposon/tree/"+urllib.parse.quote(br))}')
    out.append(f'API_BRANCH {br} -> {code("https://api.github.com/repos/zeroandcat/Deposon/branches/"+urllib.parse.quote(br))}')
# R1 paths by branch and by SHA
for br,path,s16 in r1:
    q=urllib.parse.quote(path)
    raw_br=f'https://raw.githubusercontent.com/zeroandcat/Deposon/{urllib.parse.quote(br)}/{q}'
    raw_sha=f'https://raw.githubusercontent.com/zeroandcat/Deposon/{sha[br]}/{q}'
    out.append(f'R1_BY_BRANCH {br} {path} sha256_16={s16} -> {code(raw_br)}')
    out.append(f'R1_BY_SHA {br[:9]} {path} -> {code(raw_sha)}')
# blobs page by sha (sample 2)
for br,path,s16 in r1[:1]+r1[5:6]:
    q=urllib.parse.quote(path)
    out.append(f'BLOB_PAGE_BY_SHA {br[:9]} {path} -> {code("https://github.com/zeroandcat/Deposon/blob/"+sha[br]+"/"+q)}')
# PR list (state=all)
out.append(f'API_PULLS_ALL -> {code("https://api.github.com/repos/zeroandcat/Deposon/pulls?state=all&per_page=100")}')
open(f'reach_{tag}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
for l in out: print(l)
