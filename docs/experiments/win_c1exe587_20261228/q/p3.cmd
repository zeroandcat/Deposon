sh
BASE=/root/autodl-tmp/c1exe587_20261228
tail -12 $BASE/ctl587/chain_log.txt
for f in firststep smoke confirm; do [ -f "$BASE/ctl587/${f}_rc.txt" ] && echo "RC $f=$(cat $BASE/ctl587/${f}_rc.txt)"; done
[ -f "$BASE/ctl587/chain587_rc.txt" ] && echo "CHAIN_RC=$(cat $BASE/ctl587/chain587_rc.txt)"
[ -f "$BASE/ctl587/confirm_stdout.log" ] && tail -4 "$BASE/ctl587/confirm_stdout.log"
