sh
BASE=/root/autodl-tmp/c1exe587_20261228
tail -8 $BASE/ctl587/chain_log.txt
for f in confirm; do [ -f "$BASE/ctl587/${f}_rc.txt" ] && echo "RC $f=$(cat $BASE/ctl587/${f}_rc.txt)"; done
[ -f "$BASE/ctl587/chain587_rc.txt" ] && echo "CHAIN_RC=$(cat $BASE/ctl587/chain587_rc.txt)"
[ -f "$BASE/ctl587/confirm_stdout.log" ] && tail -6 "$BASE/ctl587/confirm_stdout.log"
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader 2>/dev/null | head -4
