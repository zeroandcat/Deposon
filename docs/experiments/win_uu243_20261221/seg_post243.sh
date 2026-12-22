#!/bin/bash
# seg_post243.sh — 队243 机1(:41995) 升级后快照（只读·premod172 门复跑·A.55 pt/模型档 stat 复核·cuda 对读）
set -u
D=/root/autodl-tmp/uu243_20261221
echo "T0=$(date '+%F %T') HOST=$(hostname)"
echo "== dpkg post vs pre =="
dpkg -l > "$D/dpkg_post.txt"
echo "PRE_SHA=$(sha256sum "$D/dpkg_pre.txt" | cut -c1-16) LINES=$(wc -l < "$D/dpkg_pre.txt")"
echo "POST_SHA=$(sha256sum "$D/dpkg_post.txt" | cut -c1-16) LINES=$(wc -l < "$D/dpkg_post.txt")"
if cmp -s "$D/dpkg_pre.txt" "$D/dpkg_post.txt"; then echo "DPKG_DIFF=NONE"; else echo "DPKG_DIFF=PRESENT"; diff "$D/dpkg_pre.txt" "$D/dpkg_post.txt" | head -30; fi
echo "== apt list --upgradable (post) =="; apt list --upgradable 2>/dev/null | grep -vc '^Listing'
echo "== apt-get -s upgrade (post) =="; apt-get -s upgrade 2>/dev/null | tail -1
echo "== held (post) =="; apt-mark showhold 2>/dev/null; echo "HELD_COUNT=$(apt-mark showhold 2>/dev/null | wc -l)"
echo "== df (post) =="; df -k / /root/autodl-tmp 2>/dev/null | awk 'NR>1{print $1,$4,$5,$6}'
echo "== nvidia (post·expect No devices) =="; nvidia-smi 2>&1 | head -1; echo "NVDEV=$(ls /dev/nvidia[0-9]* 2>/dev/null | wc -l)"
echo "== premod172 gate (post) =="
cd /root/autodl-tmp/premod172 && echo "OK=$(sha256sum -c BUNDLE_MANIFEST.sha256 2>&1 | grep -c ': OK$') NONOK=$(sha256sum -c BUNDLE_MANIFEST.sha256 2>&1 | grep -vc ': OK$')"
. /root/autodl-tmp/premod172/env_premod172.sh 2>/dev/null || true
python3 - <<'PY'
import torch, importlib.metadata as md
print("torch", torch.__version__, "cuda", torch.cuda.is_available(), "ndev", torch.cuda.device_count())
for p in ("transformers","accelerate","scipy","tokenizers","safetensors","numpy"):
    try: print(p, md.version(p))
    except Exception: print(p, "ABSENT")
PY
echo "== model/A.55 pt stat (post·0 content read) =="
for f in /root/autodl-tmp/models/Qwen3-0.6B/model.safetensors /root/autodl-tmp/work_cell150/base_qwen3_06b/model.safetensors /root/autodl-tmp/work_cell150/a55_best_pt/m152_best_effect.pt /root/autodl-tmp/work_cell150/latest_pt/*.pt /root/autodl-tmp/work_cell152/pt/*.pt; do
  [ -f "$f" ] && stat -c '%s %Y %n' "$f" || echo "ABSENT $f"
done
echo "== apt lists mtime =="; ls -l --time-style=+%F_%T /var/lib/apt/lists 2>/dev/null | awk 'NR>1{print $6}' | sort | uniq -c | sort -rn | head -3
echo "== apt history tail (post) =="; tail -5 /var/log/apt/history.log 2>/dev/null
echo "== uu243 dir listing =="; ls -la "$D"
echo "T1=$(date '+%F %T')"
