#!/usr/bin/env bash
# run_seg3.sh — T3-3 seg3 扩步续燃运行器启动脚本（机上·队290 成包件·草案）
# 纪律：本脚本 0 自主判定可燃性——前置门 G0–G7 全归执行书（handover/鲍勃_队290_T3-3seg3有卡执行书草案_20261223.md）；
# 门核全达后方调用；凭据 0 入件；写面限配置 out 白名单域（禁写域含 smoke/out 与 seg2/out）；日志落包内 launch_log/。
# run_id 点火日自动钉（配置占位形 RUN-MIGSEG3-<点火日>）；余量门＜1,200 s＝运行器 fail-loud 0 点火。
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
export T33_CONFIG="${T33_CONFIG:-$HERE/config_seg3.json}"
PY="${PY:-/root/miniconda3/bin/python3}"
mkdir -p "$HERE/launch_log"
LOG="$HERE/launch_log/seg3_run.$(date +%Y%m%dT%H%M%S).log"
nohup "$PY" "$HERE/mig_seg3.py" > "$LOG" 2>&1 &
echo "LAUNCHED pid=$! log=$LOG cfg=$T33_CONFIG"
