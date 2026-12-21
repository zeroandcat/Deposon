#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kimi 代裁呼 — FA 三出口＋P-1 出口＋跳变形＋素材链（C6/C8/C10② 兑付·鲍勃席 2026-12-05）
凭据红线：key 仅经 env 注入·0 落盘 0 复述 0 回显（本脚本与 ledger 均不含 key）
先 probe 验活（不计 2 试上限·沿先例口径）→主裁呼≤2 试 fail-loud（网关挂起沿先例止损）
材料包先落盘后呼：本呼材料＝材料包_kimi代裁_20261205.md 全文（substring 10/10 PASS 后始呼）
"""
import os, json, time, urllib.request, sys

BASE = os.environ.get("OPENAI_BASE_URL", "")
KEY = os.environ.get("OPENAI_API_KEY", "")
MODEL = "kimi-k3.1-pro"
OUTDIR = "/home/z/my-project/experiments/FA1统计段修正kimi代裁窗_鲍勃_20261205"
MATERIAL = os.path.join(OUTDIR, "材料包_kimi代裁_20261205.md")
LEDGER = os.path.join(OUTDIR, "kimi_ledger_20261205.json")
RESP = os.path.join(OUTDIR, "kimi_resp_20261205.md")

SYSTEM = "你是实验判读代裁位（kimi 代裁·PI 授权·翻案权 PI 保留）。只依据给定在册材料与在册判点定义作判定，不引入外部知识，不改变判点定义，不越权替 PI 作终裁。输出判定+理由+效力边界，按要求的 JSON 格式输出。"

material = open(MATERIAL, encoding="utf-8").read()

def call(payload, tag, timeout=600):
    req = urllib.request.Request(
        BASE + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY},
        method="POST",
    )
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = json.loads(r.read().decode("utf-8", "replace"))
        dt = round(time.time() - t0, 1)
        ch = body.get("choices", [{}])[0]
        msg = ch.get("message", {})
        content = msg.get("content")
        rc = ch.get("finish_reason")
        usage = body.get("usage", {})
        rec = {"tag": tag, "http": 200, "dt_s": dt, "finish": rc, "usage": usage,
               "resp_id": body.get("id", ""), "content_len": len(content) if content else 0,
               "content": content}
        return rec
    except Exception as e:
        return {"tag": tag, "http": "ERR", "dt_s": round(time.time() - t0, 1),
                "err": "%s: %s" % (type(e).__name__, str(e)[:300])}

def dump(ledger):
    json.dump(ledger, open(LEDGER, "w"), ensure_ascii=False, indent=1)

ledger = []

# --- probe（验活·不计 2 试上限·沿先例）---
p = call({"model": MODEL, "messages": [{"role": "user", "content": "KIMI-PROBE-OK 请原样返回这四个词。"}],
          "temperature": 0, "max_tokens": 2048}, "probe", timeout=180)
ledger.append(p); dump(ledger)
print("PROBE", json.dumps({k: v for k, v in p.items() if k != "content"}, ensure_ascii=False), flush=True)
if p.get("http") != 200 or (p.get("content") and "KIMI-PROBE-OK" not in p["content"]):
    print("PROBE-FAIL fail-loud（通路未验活·0 主裁呼·0 代答）", flush=True)
    sys.exit(20)

# --- 主裁呼 ≤2 试 ---
payload = {"model": MODEL, "messages": [{"role": "system", "content": SYSTEM},
                                         {"role": "user", "content": material}],
           "temperature": 0, "max_tokens": 12000}
ok = None
for i in (1, 2):
    r = call(payload, "try%d" % i)
    ledger.append(r); dump(ledger)
    print("TRY%d" % i, json.dumps({k: v for k, v in r.items() if k != "content"}, ensure_ascii=False), flush=True)
    if r.get("http") == 200 and r.get("finish") == "stop" and r.get("content"):
        ok = r
        break
    if i == 1 and r.get("finish") == "length":
        payload["max_tokens"] = 24000
        print("RETRY-WITH-LARGER-MAX_TOKENS（finish=length 扩容·计入第 2 试·沿先例口径）", flush=True)

if ok:
    open(RESP, "w", encoding="utf-8").write(ok["content"])
    print("KIMI-OK content_len=%d resp_id=%s" % (len(ok["content"]), ok.get("resp_id")), flush=True)
    sys.exit(0)
print("KIMI-UNREACHED fail-loud（2 试用尽·0 无限重试·0 代答）", flush=True)
sys.exit(21)
