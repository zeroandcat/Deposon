#!/usr/bin/env bash
# run_n20_m212_r4.sh — 队224 r4（原件 run_n20_m212.sh 0 改·diff 随包）·队212 补实验 n=20 扩充·机1(:41995) 有卡启动脚本（供队211）·鲍勃-实验分析师·2026-12-21
# 形制沿队182（r2 首次跑通）：输出根目录另立 fire212_20261221（A.55 四路径随 HERE·机1 work_cell181/work_cell152/premod172 原件 0 触）
set -euo pipefail
ROOT=/root/autodl-tmp/fire212_20261221
SRC_PREREG=/root/autodl-tmp/work_cell181/prereg          # 只读取用（cp -p·原件 0 改）
PREREG_NAME=预注册修订_n20扩充_队212_20261221.md
PREREG_SHA16=5f09c50c5cb77cda                            # 〔实算〕本包 prereg/ 件 sha256 前 16 位
RUNNER_SHA16=419cfd61e7d1fe9d                            # 〔实算〕run_pr_cell212_n20.py sha256 前 16 位
mkdir -p "$ROOT"/{prereg,runners,logs}
# [r4·队224 最小修订③] 16 位前缀喂 sha256sum -c 在本机 coreutils 判格式不合（14:23:5x 原书缺陷③·exit 4·0 点火）→改 sha256sum|cut 前缀对表·比较语义不变
# [r3·队224 最小修订②] 余量算式 -c 缺 import time（原书缺陷②·14:23 首启 NameError 0 点火）→补 import time·其余 0 改
# [r2·队224 最小修订] 前移 source env 至任何 python 调用之前（原件 python3 在 source 前调用→exit 127·队218/队224 定位）·其余 0 改
. /root/autodl-tmp/premod172/env_premod172.sh
# 0) 预算闸自检（硬帽＝PID1＋2.0 h；余量 ≥2,100 s 方点火·不足即退出 0 点火）
PID1_EP=$(python3 - <<'PY'
import os,time
p=open("/proc/1/stat").read().rsplit(") ",1)[1].split(); up=float(open("/proc/uptime").read().split()[0])
print(time.time()-up+int(p[19])/os.sysconf("SC_CLK_TCK"))
PY
)
REMAIN=$(python3 -c "import time; print(int($PID1_EP+7200-time.time()))")
echo "[gate] PID1+2.0h remain=${REMAIN}s (need >=2100)" | tee -a "$ROOT/logs/wrapper.log"
[ "$REMAIN" -ge 2100 ] || { echo "[fail-loud] 余量不足·0 点火" | tee -a "$ROOT/logs/wrapper.log"; exit 3; }
# 1) 钉定面核（上盘件 sha·0 合即停）
cd "$ROOT"
[ "$(sha256sum runners/run_pr_cell212_n20.py | cut -c1-16)" = "$RUNNER_SHA16" ] || { echo "[fail-loud] runner sha 不合" | tee -a logs/wrapper.log; exit 4; }
[ "$(sha256sum "prereg/$PREREG_NAME" | cut -c1-16)" = "$PREREG_SHA16" ] || { echo "[fail-loud] 预注册修订件 sha 不合" | tee -a logs/wrapper.log; exit 4; }
[ -e "$SRC_PREREG/data_split.json" ] && [ -e "$SRC_PREREG/nl_probes.json" ] && [ -e "$SRC_PREREG/prompt_lines.json" ] || { echo "[fail-loud] work_cell181/prereg 三件缺位" | tee -a logs/wrapper.log; exit 4; }
cp -p "$SRC_PREREG"/{data_split.json,nl_probes.json,prompt_lines.json} "$ROOT/prereg/"
# 2) 硬门：watchdog 挂装核验记录（队176 四层栈重挂后落 $ROOT/watchdog_verify.json·ok:true）缺位即 0 点火
python3 -c "import json,sys; sys.exit(0 if json.load(open('$ROOT/watchdog_verify.json')).get('ok') is True else 1)" || { echo "[fail-loud] watchdog_verify.json 缺位/未达·0 点火" | tee -a logs/wrapper.log; exit 5; }
# 3) 预注册件 mtime 先于点火（runner 内另有硬序核）
export PRCELL_PREREG_NAME="$PREREG_NAME" PRCELL_PREREG_SHA16="$PREREG_SHA16"
# 4) 环境（队173/队186 实锚：premod172 显式 source·transformers 5.24.1／accelerate 1.16.0／scipy 1.14.1）
. /root/autodl-tmp/premod172/env_premod172.sh
python3 -c "import scipy, torch; print('[env] scipy', scipy.__version__, 'torch', torch.__version__, 'cuda', torch.cuda.is_available())" | tee -a logs/wrapper.log
# 5) 点火（setsid nohup·日志分段·短呼轮询）
setsid nohup python3 "$ROOT/runners/run_pr_cell212_n20.py" > "$ROOT/logs/stdout.log" 2>&1 < /dev/null &
echo "[fire] pid=$! ts=$(date -Is)" | tee -a "$ROOT/logs/wrapper.log"
sleep 60; tail -n 5 "$ROOT/logs/stdout.log" | cut -c1-200
