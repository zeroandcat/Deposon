#!/usr/bin/env bash
# run_phantom2_m214.sh — 队214 幻肢告知面修订②·机1(:41995) 有卡窗启动脚本（供队219 复入点火窗Ⅲ·或按需新立点火窗）·鲍勃-实验分析师·2026-12-21
# 形制沿队212 包 r4 教训（队217/218/224）：①source env 前移至任何 python 调用之前 ②sha 对表用 sha256sum|cut 前缀比较 ③算余量先 import time
set -euo pipefail
ROOT=/root/autodl-tmp/fire214_20261221
SRC_COPY=/root/autodl-tmp/nl193_20261220            # 队193 副本域（mcp/ mocks/ 四件只读取用·原件 0 改）；缺位即 fail-loud（可由操作席自共享仓 repos/dsh-plugin-deposon 上盘同指纹四件）
MODEL_DIR=/root/autodl-tmp/models/Qwen3-0.6B
PREREG_NAME=预注册修订_幻肢告知面2_队214_20261221.md
PREREG_SHA16=6e76eca30681a289
RUNNER_SHA16=cc640d66a4a12763
BUDGET_S=${BUDGET_S:-900}                            # cuda 域预算闸（估 5 min·区间 3–10）；cpu 域改 1500
DEVICE=${DEVICE:-cuda}                               # 有卡窗＝cuda；无卡机/无卡态＝cpu（BUDGET_S 1500）
mkdir -p "$ROOT"/{prereg,runners,logs,out}
. /root/autodl-tmp/premod172/env_premod172.sh        # ① 先 source（队217 直证：python3 早于 source→exit 127）
# 0) 余量门＝预算＋600 s（硬帽＝PID1＋2.0 h）
REMAIN=$(python3 - <<'PY'
import os,time
p=open("/proc/1/stat").read().rsplit(") ",1)[1].split(); up=float(open("/proc/uptime").read().split()[0])
print(int(time.time()-up+int(p[19])/os.sysconf("SC_CLK_TCK")+7200-time.time()))
PY
)
NEED=$((BUDGET_S+600))
echo "[gate] PID1+2.0h remain=${REMAIN}s (need >=${NEED}) DEVICE=${DEVICE} BUDGET_S=${BUDGET_S}" | tee -a "$ROOT/logs/wrapper.log"
[ "$REMAIN" -ge "$NEED" ] || { echo "[fail-loud] 余量不足·0 点火" | tee -a "$ROOT/logs/wrapper.log"; exit 3; }
# 1) 钉定面核（上盘件 sha·0 合即停）
cd "$ROOT"
[ "$(sha256sum runners/nl214_phantom2.py | cut -c1-16)" = "$RUNNER_SHA16" ] || { echo "[fail-loud] runner sha 不合" | tee -a logs/wrapper.log; exit 4; }
[ "$(sha256sum "prereg/$PREREG_NAME" | cut -c1-16)" = "$PREREG_SHA16" ] || { echo "[fail-loud] 预注册修订件 sha 不合" | tee -a logs/wrapper.log; exit 4; }
mkdir -p copy_root/mcp copy_root/mocks
for f in mcp/thermo_core.py:c6cca72307528988 mcp/nl_ablation.py:a192730dd3e15191 mcp/phantom_limb.en.txt:8625f2497c854769 mocks/nl_ablation_prompt_lines.json:d67f11cf62235c5e; do
  src=${f%%:*}; want=${f##*:}
  [ -e "$SRC_COPY/$src" ] || { echo "[fail-loud] $SRC_COPY/$src 缺位" | tee -a logs/wrapper.log; exit 4; }
  cp -p "$SRC_COPY/$src" "copy_root/$src"
  [ "$(sha256sum "copy_root/$src" | cut -c1-16)" = "$want" ] || { echo "[fail-loud] $src sha 不合" | tee -a logs/wrapper.log; exit 4; }
done
[ "$(sha256sum "$MODEL_DIR/model.safetensors" | cut -c1-16)" = "f47f71177f32bcd1" ] || { echo "[fail-loud] 模型档 sha 不合（0 下载〔PI 2332〕）" | tee -a logs/wrapper.log; exit 4; }
# 2) 硬门：守护挂装核验记录（有卡机双层〔B.16〕）ok:true 缺位即 0 点火
python3 -c "import json,sys; sys.exit(0 if json.load(open('$ROOT/watchdog_verify.json')).get('ok') is True else 1)" || { echo "[fail-loud] watchdog_verify.json 缺位/未达·0 点火" | tee -a logs/wrapper.log; exit 5; }
# 3) 预注册件 mtime 先于点火
[ "prereg/$PREREG_NAME" -ot "runners/nl214_phantom2.py" ] || { echo "[fail-loud] 先钉硬序不合" | tee -a logs/wrapper.log; exit 4; }
# 4) cgroup 实锚入日志（知情位＝以当窗实锚为准）
{ echo "[cgroup] memory.max=$(cat /sys/fs/cgroup/memory.max 2>/dev/null) cpu.max=$(cat /sys/fs/cgroup/cpu.max 2>/dev/null)"; nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader; } | tee -a logs/wrapper.log
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false
# 5) 点火
setsid nohup python3 "$ROOT/runners/nl214_phantom2.py" --copy-root "$ROOT/copy_root" --model "$MODEL_DIR" --device "$DEVICE" --budget-s "$BUDGET_S" --out "$ROOT/out" > "$ROOT/logs/stdout.log" 2>&1 < /dev/null &
echo "[fire] pid=$! ts=$(date -Is)" | tee -a "$ROOT/logs/wrapper.log"
sleep 60; tail -n 5 "$ROOT/logs/stdout.log" | cut -c1-200
