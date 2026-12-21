#!/bin/bash
# run_p1_m210.sh — 队210 点火包 P1（机1 有卡·MVP-V1 GPU 全链路）·供队211·鲍勃·2026-12-21
# 用法：bash run_p1_m210.sh   （机上 nohup setsid 径启动·0 改限额·0 下载·0 触 premod172 缺省输出位）
set -u
. /root/autodl-tmp/premod172/env_premod172.sh
D=/root/autodl-tmp/fire210_20261221/p1; mkdir -p $D/out $D/pt $D/a55/latest_pt $D/a55/best_pt $D/logs
L=$D/logs/wrapper.log
echo "T_LAUNCH $(date '+%F %T %z') host=$(hostname)" > $L
# --- D7 硬帽：PID1+2.0h·点火余量 ≥600 s ---
S=$(date -d "$(ps -o lstart= -p 1)" +%s); NOW=$(date +%s); REM=$((S+7200-NOW))
echo "D7 pid1_start_epoch=$S remaining_s=$REM" >> $L
if [ $REM -lt 600 ]; then echo "ABORT_D7 remaining<600s -> 0 点火" >> $L; exit 3; fi
# --- 前置核 ---
nvidia-smi -L >> $L 2>&1; nvidia-smi --query-gpu=name,driver_version,memory.used,memory.total,utilization.gpu --format=csv >> $L 2>&1
echo "cgroup memory.max=$(cat /sys/fs/cgroup/memory.max) cpu.max=$(cat /sys/fs/cgroup/cpu.max)" >> $L
echo "PRE memory.events=$(tr '\n' ' ' < /sys/fs/cgroup/memory.events)" >> $L
echo "base_sha16=$(sha256sum /root/autodl-tmp/models/Qwen3-0.6B/model.safetensors | cut -c1-16)" >> $L
echo "prereg_sha16=$(sha256sum /root/autodl-tmp/work_cell152/prereg/PR_CELL_1_prereg_m152.json | cut -c1-16)" >> $L
for f in cell_alpha.py es_cell.py; do echo "prestrc150/$f $(sha256sum /root/autodl-tmp/premod172/prestrc150/$f 2>&1 | cut -c1-16)" >> $L; done
( cd /root/autodl-tmp/premod172 && sha256sum -c BUNDLE_MANIFEST.sha256 > $D/logs/bundle_gate.log 2>&1; echo BUNDLE_RC=$? >> $D/logs/bundle_gate.log )
python3 -c "import torch,accelerate,transformers;print('ENV torch',torch.__version__,'cuda',torch.cuda.is_available(),'accelerate',accelerate.__version__,'tf',transformers.__version__)" >> $L 2>&1
# --- 显式四路径（A.55 机1 三件 0 触）---
export MVP152_DEVICE=cuda MVP152_BASE_DIR=/root/autodl-tmp/models/Qwen3-0.6B
export MVP152_PREREG=/root/autodl-tmp/work_cell152/prereg/PR_CELL_1_prereg_m152.json
export MVP152_PRESTRC=/root/autodl-tmp/premod172/prestrc150
export MVP152_OUT=$D/out MVP152_PT_DIR=$D/pt MVP152_A55_LATEST=$D/a55/latest_pt MVP152_A55_BEST=$D/a55/best_pt
# --- GPU 实用采样腿（B.3·15 s×全程·含 cgroup memory.current）---
( while true; do echo "$(date '+%T') $(nvidia-smi --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader 2>/dev/null) cg_mem_cur=$(cat /sys/fs/cgroup/memory.current 2>/dev/null)"; sleep 15; done ) > $D/logs/gpu_samples.log 2>&1 &
SAMP=$!
echo "T_FIRE $(date '+%F %T %z')" >> $L
python3 $D/run_mvp152_fix195_g210.py > $D/logs/stdout.log 2>&1; RC=$?
kill $SAMP 2>/dev/null
echo "RC=$RC" >> $L; echo "POST memory.events=$(tr '\n' ' ' < /sys/fs/cgroup/memory.events)" >> $L
echo "T_END $(date '+%F %T %z')" >> $L
ls -la $D/out $D/pt $D/a55/latest_pt $D/a55/best_pt >> $L 2>&1
exit $RC
