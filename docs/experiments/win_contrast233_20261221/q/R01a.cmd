sh
date '+%F %T'; hostname; ps -o lstart= -p 1; cat /proc/uptime
nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu,driver_version --format=csv,noheader 2>&1 | head -4
echo CG; cat /sys/fs/cgroup/memory.max /sys/fs/cgroup/cpu.max 2>&1
echo DF; df -h / /root/autodl-tmp 2>&1 | tail -2
echo PROCS; ps aux --sort=-%cpu | head -5 | cut -c1-150
echo GPU_PROCS; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader 2>&1
echo LEGS; ps -eo pid,lstart,args | grep -E '[f]use_breaker|[l]ocal_monitor|[w]atchdog2|[g]pu_idle_gate|[w]d_machine|[w]d_chain|[r]un_pr|[r]un_mvp|[p]ython' | cut -c1-150
echo RUNS; ls /root/autodl-tmp/runs 2>&1 | head -30; cd /root/autodl-tmp/runs 2>/dev/null && sha256sum fuse_breaker_v44.sh local_monitor_v1.sh watchdog2_v1.sh ensure_watchstack_v2.sh gpu_idle_gate_v1.sh 2>&1 | cut -c1-16,65-
echo TMP; ls /root/autodl-tmp 2>&1
echo ENV; ls /root/autodl-tmp/premod172 2>&1 | head -5
echo PREREG181; ls -la /root/autodl-tmp/work_cell181/prereg 2>&1; sha256sum /root/autodl-tmp/work_cell181/prereg/* 2>&1 | cut -c1-16,65-
echo BASE; sha256sum /root/autodl-tmp/work_cell150/base_qwen3_06b/model.safetensors 2>&1 | cut -c1-16,65-; ls /root/autodl-tmp/work_cell150/base_qwen3_06b 2>&1 | head -12
echo PRESTRC; sha256sum /root/autodl-tmp/work_cell150/prestrc150/cell_alpha.py /root/autodl-tmp/work_cell150/prestrc150/es_cell.py 2>&1 | cut -c1-16,65-
echo M152; ls /root/autodl-tmp/work_cell152 2>&1 | head -12
echo CONTRAST198; ls -la /root/autodl-tmp/work_contrast198 2>&1 | head
echo TAU; find /root/autodl-tmp -maxdepth 4 -name numerics_tau.json 2>/dev/null | head
echo CONTRAST233; ls -la /root/autodl-tmp/contrast233_20261221 2>&1
