sh
date '+%F %T'; ps -eo pid,args | grep -E '[r]un_pr_contrast|[p]ython3 run' | cut -c1-80; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
echo NO_BURNABLE: 本窗在册可燃件仅对照系环（已止损）·队219＝机1 域·机2 无其他钉定可燃件
setsid nohup bash /usr/bin/shutdown >/dev/null 2>&1 < /dev/null & echo SHUTDOWN_ISSUED $(date '+%F %T')
