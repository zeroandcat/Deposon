sh
H=/root/autodl-tmp/work_contrast198
date '+%F %T'
grep -E 'state done|fail-loud|预算闸|det_mode|train_len' $H/../contrast233_20261221/fire233.log | tail -n 8 | cut -c1-200
tail -n 1 $H/../contrast233_20261221/fire233.log | cut -c1-200
ps -eo pid,etime,args | grep '[r]un_pr_contrast236' | cut -c1-80
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
ls $H | tr '\n' ' '; echo
