#!/bin/bash
# seg_pre243.sh — 队243 机1(:41995) u&u 前快照（只读·0 apt 0 pip·模型档/A.55 pt 仅 stat 0 内容触）
set -u
D=/root/autodl-tmp/uu243_20261221
mkdir -p "$D"
echo "T0=$(date '+%F %T') HOST=$(hostname)"
echo "== now/PID1 =="; date '+%F %T %z'; ps -o lstart=,args= -p 1
echo "== nvidia (expect No devices) =="; nvidia-smi 2>&1 | head -2; echo "NVSMI_RC=${PIPESTATUS[0]}"; echo "NVDEV=$(ls /dev/nvidia[0-9]* 2>/dev/null | wc -l)"
echo "== cgroup =="; cat /sys/fs/cgroup/memory.max 2>/dev/null; cat /sys/fs/cgroup/cpu.max 2>/dev/null
echo "== mem =="; free -g 2>/dev/null | head -2
echo "== df =="; df -k / /root/autodl-tmp 2>/dev/null | awk '{print $1,$2,$3,$4,$5,$6}'
echo "== dpkg snapshot =="; dpkg -l > "$D/dpkg_pre.txt"; echo "LINES=$(wc -l < "$D/dpkg_pre.txt") SHA16=$(sha256sum "$D/dpkg_pre.txt" | cut -c1-16)"
echo "== apt held =="; apt-mark showhold 2>/dev/null; echo "HELD_COUNT=$(apt-mark showhold 2>/dev/null | wc -l)"
echo "== apt sources (hosts only) =="; grep -rhoE "https?://[^/ ]+" /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null | sort | uniq -c
echo "== os =="; . /etc/os-release && echo "$PRETTY_NAME"
echo "== model stat (0 content read·对表在册 1,503,300,328 B) =="
for f in /root/autodl-tmp/models/Qwen3-0.6B/model.safetensors /root/autodl-tmp/work_cell150/base_qwen3_06b/model.safetensors; do
  [ -f "$f" ] && stat -c '%s %Y %n' "$f" || echo "ABSENT $f"
done
echo "== A.55 pt stat (0 content read·0 删 0 触) =="
for f in /root/autodl-tmp/work_cell150/a55_best_pt/m152_best_effect.pt /root/autodl-tmp/work_cell150/latest_pt/*.pt /root/autodl-tmp/work_cell152/pt/*.pt; do
  [ -f "$f" ] && stat -c '%s %Y %n' "$f" || echo "NOGLOB $f"
done
echo "== premod172 gate (pre) =="
if [ -d /root/autodl-tmp/premod172 ]; then
  cd /root/autodl-tmp/premod172
  echo "OK=$(sha256sum -c BUNDLE_MANIFEST.sha256 2>&1 | grep -c ': OK$') NONOK=$(sha256sum -c BUNDLE_MANIFEST.sha256 2>&1 | grep -vc ': OK$')"
else
  echo "PREMOD172_ABSENT"
fi
. /root/autodl-tmp/premod172/env_premod172.sh 2>/dev/null || true
which python3
python3 - <<'PY'
import torch, importlib.metadata as md
print("torch", torch.__version__, "cuda", torch.cuda.is_available(), "ndev", torch.cuda.device_count())
for p in ("transformers","accelerate","scipy","tokenizers","safetensors","numpy"):
    try: print(p, md.version(p))
    except Exception: print(p, "ABSENT")
PY
echo "== pip list count (0 pip action) =="; python3 -m pip list 2>/dev/null | wc -l
echo "== apt history tail (pre) =="; tail -3 /var/log/apt/history.log 2>/dev/null
echo "T1=$(date '+%F %T')"
