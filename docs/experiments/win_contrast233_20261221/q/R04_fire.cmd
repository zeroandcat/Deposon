sh
D=/root/autodl-tmp/contrast233_20261221
. /root/autodl-tmp/premod172/env_premod172.sh 2>/dev/null
cd $D
echo REMAIN_S_TO_HARD $(( $(date -d '2026-12-21 19:50:21' +%s) - $(date +%s) ))
echo T_FIRE $(date '+%F %T')
PRCONTRAST_PROFILE=$D/profile233.json PRCONTRAST_PREREG_NAME=预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md PRCONTRAST_PREREG_SHA16=ef1fff149024c959 setsid nohup python3 run_pr_contrast236.py > fire233.log 2>&1 < /dev/null &
echo FIRE_PID $!
sleep 45
echo ---; tail -n 25 fire233.log | cut -c1-300
echo ---; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; ps -eo pid,etime,args | grep '[r]un_pr_contrast236' | cut -c1-120
