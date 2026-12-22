#!/bin/bash
# run_p2_m210.sh — 队210 点火包 P2（机1 有卡·LLM 在环宽读面·全设计）·供队211·鲍勃·2026-12-21
set -u
. /root/autodl-tmp/premod172/env_premod172.sh
D=/root/autodl-tmp/fire210_20261221/p2; mkdir -p $D/out $D/logs
R=/root/autodl-tmp/nl193_20261220; L=$D/logs/wrapper.log
echo "T_LAUNCH $(date '+%F %T %z') host=$(hostname)" > $L
S=$(date -d "$(ps -o lstart= -p 1)" +%s); NOW=$(date +%s); REM=$((S+7200-NOW))
echo "D7 pid1_start_epoch=$S remaining_s=$REM" >> $L
if [ $REM -lt 1500 ]; then echo "ABORT_D7 remaining<1500s(P2 预算闸) -> 0 点火" >> $L; exit 3; fi
nvidia-smi --query-gpu=name,driver_version,memory.used,memory.total --format=csv >> $L 2>&1
echo "cgroup memory.max=$(cat /sys/fs/cgroup/memory.max) cpu.max=$(cat /sys/fs/cgroup/cpu.max)" >> $L
echo "PRE memory.events=$(tr '\n' ' ' < /sys/fs/cgroup/memory.events)" >> $L
# 钉定面四件（队193 预注册 §2）前置核
for p in mcp/thermo_core.py:c6cca72307528988 mcp/nl_ablation.py:a192730dd3e15191 mcp/phantom_limb.en.txt:8625f2497c854769 mocks/nl_ablation_prompt_lines.json:d67f11cf62235c5e; do
  f=${p%%:*}; w=${p##*:}; a=$(sha256sum $R/$f | cut -c1-16); echo "PIN $f $a expect=$w $([ "$a" = "$w" ] && echo MATCH || echo MISMATCH)" >> $L
  [ "$a" = "$w" ] || { echo "ABORT_PIN_MISMATCH $f" >> $L; exit 9; }
done
echo "base_sha16=$(sha256sum /root/autodl-tmp/models/Qwen3-0.6B/model.safetensors | cut -c1-16)" >> $L
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false
( while true; do echo "$(date '+%T') $(nvidia-smi --query-gpu=utilization.gpu,memory.used,power.draw --format=csv,noheader 2>/dev/null) cg_mem_cur=$(cat /sys/fs/cgroup/memory.current 2>/dev/null)"; sleep 15; done ) > $D/logs/gpu_samples.log 2>&1 &
SAMP=$!
echo "T_FIRE $(date '+%F %T %z') design=auto(pilot<=20s->FULL)" >> $L
cd $D && python3 $D/nl210_inloop_gpu.py --copy-root $R --out $D/out > $D/logs/stdout.log 2>&1; RC=$?
kill $SAMP 2>/dev/null
echo "RC=$RC" >> $L; echo "POST memory.events=$(tr '\n' ' ' < /sys/fs/cgroup/memory.events)" >> $L
echo "T_END $(date '+%F %T %z')" >> $L; ls -la $D/out >> $L 2>&1
exit $RC
