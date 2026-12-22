#!/usr/bin/env bash
# run_seg2.sh — T3-2 seg2 续燃运行器启动脚本（机上·队260 成包件·草案）
# 纪律：本脚本 0 自主判定可燃性——前置门 G0–G6 全归执行书（handover/鲍勃_队260_T3-2seg2有卡执行书草案_20261222.md）；
# 门核全达后方调用；凭据 0 入件；写面限配置 out 白名单域；日志落包内 launch_log/（机上 autodl-tmp 域）。
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
export T32_CONFIG="${T32_CONFIG:-$HERE/config_seg2.json}"
PY="${PY:-/root/miniconda3/bin/python3}"
mkdir -p "$HERE/launch_log"
LOG="$HERE/launch_log/seg2_run.$(date +%Y%m%dT%H%M%S).log"
nohup "$PY" "$HERE/mig_seg2.py" > "$LOG" 2>&1 &
echo "LAUNCHED pid=$! log=$LOG cfg=$T32_CONFIG"
