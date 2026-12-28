sh
BASE=/root/autodl-tmp/c1exe587_20261228
cd $BASE
nohup setsid bash $BASE/ctl587/chain587.sh > $BASE/ctl587/chain_nohup.log 2>&1 < /dev/null &
echo "LAUNCH_PID $! ts=$(date '+%F %T')"
sleep 4
tail -4 $BASE/ctl587/chain_log.txt 2>/dev/null
