#!/bin/bash
. /root/autodl-tmp/premod172/env_premod172.sh
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false
R=/root/autodl-tmp/nl193_20261220
cd /root/autodl-tmp/premod172 && sha256sum -c BUNDLE_MANIFEST.sha256 > $R/out/bundle_gate.log 2>&1; echo BUNDLE_RC=$? >> $R/out/bundle_gate.log
cd $R
echo "T_LAUNCH $(date '+%F %T %z') design=MINIMAL(forced) env_caps=OMP,MKL,OPENBLAS=1" > $R/out/wrapper.log
echo "PRE memory.events: $(tr '\n' ' ' < /sys/fs/cgroup/memory.events) cpu.max=$(cat /sys/fs/cgroup/cpu.max)" >> $R/out/wrapper.log
python3 nl193_inloop.py --copy-root $R --out $R/out --force-minimal > $R/out/stdout.log 2>&1
echo "RC=$?" >> $R/out/wrapper.log
echo "POST memory.events: $(tr '\n' ' ' < /sys/fs/cgroup/memory.events) peak_memory_current_seen_via_wrapper=n/a" >> $R/out/wrapper.log
echo "T_END $(date '+%F %T %z') nvidia: $(nvidia-smi -L 2>&1 | head -1)" >> $R/out/wrapper.log
