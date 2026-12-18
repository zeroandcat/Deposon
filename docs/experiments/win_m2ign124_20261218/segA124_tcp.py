#!/usr/bin/env python3
# segA124_tcp.py — 队124 机2 TCP 门核（C.9 口径·1 试·0 重试·0 凭据 0 预填〔B.9〕）
import socket, time, json
recs = []
for host, port, tag in [("connect.nmb1.seetacloud.com", 17068, "机2")]:
    t0 = time.time()
    rec = {"seg": "A_tcp1try", "machine": tag, "host": host, "port": port,
           "ts": time.strftime("%Y-%m-%d %H:%M:%S %z"), "tries": 1, "retry": 0}
    try:
        s = socket.create_connection((host, port), timeout=10)
        rec["result"] = "OPEN"; rec["ms"] = round((time.time()-t0)*1000, 1)
        s.close()
    except Exception as e:
        rec["result"] = type(e).__name__; rec["err"] = str(e); rec["ms"] = round((time.time()-t0)*1000, 1)
    recs.append(rec)
out = "/home/z/my-project/agents/6af675ea2ac8b49dca4b0351/win_m2ign124_20261218/seg_A124_tcp.json"
json.dump(recs, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("SEG_A", json.dumps(recs[0], ensure_ascii=False))
