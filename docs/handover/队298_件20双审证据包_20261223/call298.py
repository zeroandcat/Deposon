#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""call298.py — 队298 双审腿呼（爱丽丝·teamorouter 直呼·形制沿 xverify263.py〔A.17〕·调用模名原名〔A.41④〕）
凭据径＝PI 1223 0000 帧存件（指纹门 933878324a467adb）`export OPENAI_BASE_URL=`／`export OPENAI_API_KEY=` 行首精确正则各须唯一命中
→内存→同进程请求头。输出仅 url_len/key_len/命中数/首字符布尔。值 0 打印 0 落盘 0 argv。帧存件禁任何读取/打印〔A.17〕。
呼账＝每腿 1 呼（首呼即 probe 验活：HTTP 200∧回单 model 字段逐字＝请求模名＝验活达）·两腿合计 2·备 1·总呼≤3。
回单 model 字段与请求模名逐字对表〔队252 K1 §3.3〕·不一致 fail-loud 停呼记事件链。回单全文 verbatim 落盘（0 摘编）。
用法：python3 call298.py <model原名> <tag> <max_tokens> <timeout_s>
产物：ev/<tag>_resp.md（verbatim）＋ ev/<tag>_log.json（0 值面·回显守卫后落盘）
"""
import json, os, re, sys, time, hashlib, urllib.request, urllib.error
from collections import Counter

MODEL, TAG, MAXT, TMO = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
W = os.path.dirname(os.path.abspath(__file__))
QUIZ = "/home/z/my-project/handover/爱丽丝_队298_件20三位双审问单_20261223.md"
FRAME = "/home/z/my-project/handover/PI_帧存_20261223_0000_夜授权续授与无题主题帧.md"
FRAME_SHA16 = "933878324a467adb"
raw = open(FRAME, "rb").read()
if hashlib.sha256(raw).hexdigest()[:16] != FRAME_SHA16: print("[fail-loud] 帧存件指纹门不符"); sys.exit(2)
L = raw.decode("utf-8").split("\n"); del raw
u = [re.sub(r"^\s*export OPENAI_BASE_URL=", "", l).strip().strip('"').strip("'") for l in L if re.match(r"^\s*export OPENAI_BASE_URL=", l)]
k = [re.sub(r"^\s*export OPENAI_API_KEY=", "", l).strip().strip('"').strip("'") for l in L if re.match(r"^\s*export OPENAI_API_KEY=", l)]
if not (len(u) == 1 and len(k) == 1):
    print("[fail-loud] 帧存字段命中 url=%d key=%d" % (len(u), len(k))); sys.exit(2)
BASE, KEY = u[0].rstrip("/"), k[0]; del u, k, L
print("cred url_hits=1/1 key_hits=1/1 url_len=%d key_len=%d first_is_alnum=%s" % (len(BASE), len(KEY), KEY[0].isalnum()))
content = open(QUIZ, encoding="utf-8").read()
payload = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": content}], "temperature": 0.2, "max_tokens": MAXT, "stream": True}).encode()
req = urllib.request.Request(BASE + "/chat/completions", data=payload, method="POST", headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY})
rec = {"tag": TAG, "call_site": "teamorouter", "call_no": "leg-first-call-is-probe", "model_requested": MODEL,
       "quiz_file": os.path.basename(QUIZ), "quiz_sha16": hashlib.sha256(content.encode()).hexdigest()[:16],
       "max_tokens": MAXT, "temperature": 0.2, "stream": True, "ts_start": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
t0 = time.time(); txt = ""; fin = None; usage = None; nch = 0; models = Counter(); rid = None
try:
    with urllib.request.urlopen(req, timeout=TMO) as r:
        rec["http"] = r.status
        for rawline in r:
            line = rawline.decode("utf-8", "replace").strip()
            if not line.startswith("data:"): continue
            data = line[5:].strip()
            if data == "[DONE]": break
            try: ev = json.loads(data)
            except ValueError: continue
            nch += 1
            if ev.get("model"): models[ev["model"]] += 1
            rid = ev.get("id") or rid
            for c in ev.get("choices", []):
                txt += (c.get("delta") or {}).get("content") or ""; fin = c.get("finish_reason") or fin
            usage = ev.get("usage") or usage
    rec.update(n_chunks=nch, finish=fin, usage=usage, resp_chars=len(txt), resp_sha16=hashlib.sha256(txt.encode()).hexdigest()[:16], resp_id=rid)
except urllib.error.HTTPError as e:
    rec.update(http=e.code, error="HTTPError", body_head=e.read()[:200].decode("utf-8", "replace"))
except Exception as e:
    rec.update(error="%s: %s" % (type(e).__name__, str(e)[:200]))
rec["model_fields"] = dict(models)
rec["model_field_match"] = bool(models) and (len(models) == 1 and MODEL in models)
rec["probe_alive"] = (rec.get("http") == 200) and rec["model_field_match"]
rec["sec"] = round(time.time() - t0, 1); rec["ts_end"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
if txt and rec["model_field_match"]: open(os.path.join(W, "ev", TAG + "_resp.md"), "w", encoding="utf-8").write(txt)
elif txt: open(os.path.join(W, "ev", TAG + "_resp.MODEL_MISMATCH.md"), "w", encoding="utf-8").write(txt)
s = json.dumps(rec, ensure_ascii=False)
if KEY in s or BASE in s:
    s = s.replace(KEY, "<masked>").replace(BASE, "<masked>"); rec["cred_in_output"] = True
open(os.path.join(W, "ev", TAG + "_log.json"), "w", encoding="utf-8").write(s); print(s)
sys.exit(0 if rec.get("model_field_match") and not rec.get("error") and txt else 3)
