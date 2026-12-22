echo "== wd procs"; ps -eo pid,lstart,cmd | grep -E "watchdog|wd_|gpu_idle_gate|guard" | grep -v grep
echo "== crontab"; crontab -l 2>/dev/null | grep -v '^#'
echo "== armed flags"; ls -la /root/autodl-tmp/*watch* /root/autodl-tmp/*wd* /root/*watch* /root/*wd* 2>/dev/null | head -30
echo "== models"; ls /root/autodl-tmp/ | head -60
