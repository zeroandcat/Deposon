#!/usr/bin/env python3
# dsh_call_128.py — 队128 dsh 共讨调用脚本（队125 dsh_call_qmc125 形沿·A.40/A.45/A.48）
# 凭据 0 落盘 0 复述 0 回显：URL/KEY 经 env 注入（群史 PI 1214 20:37:16 帧真源回捞·即用即弃毕 unset）
# 调用模名＝kimi-k3.1-pro 原名 0 加 -dsh〔A.41④〕·供裁腿（kimi 外部）↔产出位（爱丽丝席）跨族〔A.48〕
# 总呼 1/3·证据面非定谳·0 定谳移转〔A.45/A.47〕
import os, json, sys, time, urllib.request

BASE_URL = os.environ["OPENAI_BASE_URL"].rstrip("/")
KEY = os.environ["OPENAI_API_KEY"]

payload = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dsh_payload_128.json"), encoding="utf-8"))
body = json.dumps({
    "model": "kimi-k3.1-pro",
    "messages": [
        {"role": "system", "content": "你是魔改线迁移验证共讨供裁腿（证据面·非定谳）。请对下述两读择断面做挑刺审读与建议：只给择断建议、理由、判达锚建议；不做终裁定谳；不引入新命名。全部回答用中文。"},
        {"role": "user", "content": payload["question"]}
    ],
    "temperature": 0.2,
    "max_tokens": 4000,
}).encode("utf-8")

req = urllib.request.Request(
    BASE_URL + "/chat/completions",
    data=body,
    headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY},
    method="POST")

rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "model": "kimi-k3.1-pro", "call_no": "1/3",
       "params": {"temperature": 0.2, "max_tokens": 4000}}
t0 = time.time()
try:
    with urllib.request.urlopen(req, timeout=300) as r:
        out = json.loads(r.read().decode("utf-8"))
    ch = out["choices"][0]
    rec["http_status"] = 200
    rec["finish_reason"] = ch.get("finish_reason")
    rec["usage"] = out.get("usage")
    rec["wall_s"] = round(time.time() - t0, 1)
    content = ch["message"]["content"]
    rec["content_bytes"] = len(content.encode("utf-8"))
    rec["ok"] = bool(content and content.strip())
    if rec["ok"]:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dsh_answer_128_verbatim.md"), "w", encoding="utf-8") as f:
            f.write(content)
except Exception as e:
    rec["error"] = repr(e)
    rec["wall_s"] = round(time.time() - t0, 1)
    rec["ok"] = False

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seg_D128_dsh_call.json"), "w", encoding="utf-8") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1)
print("DSH_CALL ok=%s http=%s finish=%s wall=%s bytes=%s" % (
    rec["ok"], rec.get("http_status"), rec.get("finish_reason"), rec.get("wall_s"), rec.get("content_bytes")))
