#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""call232.py — 队232 kimi 腿供裁呼叫（probe / main·SSE 流式·凭据仅 env 注入·0 落盘 0 回显 0 argv）
形制沿 win_prqmcquiz4_20261216/quiz_runner_stream.py 与 probe_runner4.py（SSE 保活·先例）·仅改窗域路径与参数：
  main：temperature 0.3／max_tokens 16000（主控下限·先例 20000 取 526.6s/19,603 completion 近 600s 网关切→收敛到下限·防 length 耗尽与超时两读并注）
用法：python3 call232.py probe | python3 call232.py main TAG MODEL REQFILE ANSFILE LOGFILE MAXTOK"""
import json, os, time, urllib.request, sys
W = "/home/z/my-project/agents/6af675ea2ac8b49dca4b0351/win_gate232_20261221"
def _env():
    BASE = os.environ.get("OPENAI_BASE_URL"); KEY = os.environ.get("OPENAI_API_KEY")
    if not BASE or not KEY:
        print("ENV_MISSING", flush=True); sys.exit(2)
    return BASE.rstrip("/"), KEY
def probe():
    BASE, KEY = _env(); MODEL = os.environ.get("DSH_MODEL", "kimi-k3.1-pro")
    rec = {"tag": "gate232-probe", "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "model": MODEL, "http_status": None, "ok": False}
    payload = json.dumps({"model": MODEL, "temperature": 0.3, "max_tokens": 2000, "messages": [{"role": "user", "content": "请只回复两个字符：OK"}]}).encode("utf-8")
    req = urllib.request.Request(BASE + "/chat/completions", data=payload, method="POST", headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=240) as r:
            body = json.loads(r.read().decode("utf-8")); ch = body["choices"][0]
            content = ch["message"].get("content") or ""
            rec.update({"http_status": 200, "finish_reason": ch.get("finish_reason"), "usage": body.get("usage"), "wall_s": round(time.time() - t0, 1), "content_bytes": len(content.encode("utf-8")), "content_is_OK": content.strip() == "OK"})
            rec["ok"] = bool(content.strip())
    except Exception as e:
        rec["error"] = repr(e)[:300]; rec["wall_s"] = round(time.time() - t0, 1)
    json.dump(rec, open(os.path.join(W, "kimi_probe_log.json"), "w"), ensure_ascii=False, indent=1)
    print("PROBE_DONE ok=%s http=%s wall=%s" % (rec["ok"], rec.get("http_status"), rec.get("wall_s")), flush=True)
def main():
    tag, model, reqf, ansf, logf, maxtok = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6], int(sys.argv[7])
    BASE, KEY = _env()
    rec = {"tag": tag, "model": model, "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "mode": "sse-stream", "http_status": None, "ok": False,
           "params": {"temperature": 0.3, "max_tokens": maxtok, "stream": True, "request_bytes": os.path.getsize(os.path.join(W, reqf))}}
    payload = json.dumps({"model": model, "temperature": 0.3, "max_tokens": maxtok, "stream": True,
                          "messages": [{"role": "user", "content": open(os.path.join(W, reqf), encoding="utf-8").read()}]}).encode("utf-8")
    req = urllib.request.Request(BASE + "/chat/completions", data=payload, method="POST", headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY, "Accept": "text/event-stream"})
    t0 = time.time(); chunks = 0; parts = []; finish = None; usage = None; first = None; rawp = os.path.join(W, logf.replace(".json", "_raw.log"))
    raw = open(rawp, "w", encoding="utf-8")
    try:
        with urllib.request.urlopen(req, timeout=1500) as r:
            rec["http_status"] = r.status
            for line in r:
                s = line.decode("utf-8", errors="replace").rstrip("\r\n"); raw.write(s + "\n")
                if not s.startswith("data:"): continue
                d = s[5:].strip()
                if not d or d == "[DONE]": continue
                try: ev = json.loads(d)
                except Exception: continue
                chunks += 1
                if first is None: first = round(time.time() - t0, 2)
                chs = ev.get("choices") or []
                if chs:
                    p = (chs[0].get("delta") or {}).get("content")
                    if p: parts.append(p)
                    if chs[0].get("finish_reason"): finish = chs[0]["finish_reason"]
                if ev.get("usage"): usage = ev.get("usage")
        content = "".join(parts)
        rec.update({"chunks": chunks, "first_chunk_s": first, "finish_reason": finish, "usage": usage, "wall_s": round(time.time() - t0, 1), "content_bytes": len(content.encode("utf-8"))})
        rec["ok"] = bool(content.strip()) and finish == "stop"
        if content.strip():
            tmp = os.path.join(W, ansf + ".tmp"); open(tmp, "w", encoding="utf-8").write(content); os.replace(tmp, os.path.join(W, ansf))
    except Exception as e:
        rec.update({"error": repr(e)[:300], "chunks": chunks, "first_chunk_s": first, "finish_reason": finish, "content_bytes_partial": len("".join(parts).encode("utf-8")), "wall_s": round(time.time() - t0, 1)})
    raw.close(); json.dump(rec, open(os.path.join(W, logf), "w"), ensure_ascii=False, indent=1)
    print("STREAM_DONE tag=%s ok=%s chunks=%s finish=%s content_bytes=%s wall=%s" % (tag, rec["ok"], chunks, finish, rec.get("content_bytes"), rec.get("wall_s")), flush=True)
if __name__ == "__main__":
    {"probe": probe, "main": main}[sys.argv[1]]()
