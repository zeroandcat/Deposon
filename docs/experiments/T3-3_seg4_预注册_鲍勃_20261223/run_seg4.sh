#!/usr/bin/env bash
# run_seg4.sh — T3-3 seg4 续燃运行器启动脚本（机上·队316 案头件·草案·未生效）
# 纪律：本脚本 0 自主判定可燃性——前置门 G0–G7（含 G4 盘面径＝主控定谳达方清门） 全归执行书（执行书（有卡执行窗草案·待编））；
# 门核全达后方调用；凭据 0 入件；写面限配置 out 白名单域（禁写域含 smoke/out、seg2/out、seg3/out）；日志落包内 launch_log/。
# run_id 点火日自动钉（配置占位形 RUN-MIGSEG4-<点火日>）；余量门＜项估时上限 1,200 s＝运行器 fail-loud 0 点火。
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
export T34_CONFIG="${T34_CONFIG:-$HERE/config_seg4.json}"
PY="${PY:-/root/miniconda3/bin/python3}"
mkdir -p "$HERE/launch_log"
LOG="$HERE/launch_log/seg4_run.$(date +%Y%m%dT%H%M%S).log"
nohup "$PY" "$HERE/mig_seg4.py" > "$LOG" 2>&1 &
echo "LAUNCHED pid=$! log=$LOG cfg=$T34_CONFIG"
