sh
H=/root/autodl-tmp/work_contrast198
date '+%F %T'; ls $H $H/readings 2>/dev/null | tr '\n' ' '; echo
tail -n 6 $H/../contrast233_20261221/fire233.log | cut -c1-260
ps -eo pid,etime,args | grep '[r]un_pr_contrast236' | cut -c1-80
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
tail -n 1 /root/autodl-tmp/runs/fuse/gpu_idle_gate.log | cut -c1-200
