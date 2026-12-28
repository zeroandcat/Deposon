sh
BASE=/root/autodl-tmp/c1exe587_20261228
echo "==MECH=="; cat $BASE/out587/confirm/mechanical_exit_eval558.json
echo "==HA=="; cat $BASE/out587/confirm/effective_path_hard_anchor583.json
echo "==EXIT_RC=="; cat $BASE/out587/confirm/exit_rc.json
echo "==PROV_HEAD=="; head -c 900 $BASE/out587/confirm/provenance_confirm583.json
echo; echo "==SUMMARY=="; cat $BASE/out587/confirm/run_summary.json 2>/dev/null | head -60
echo "==SIZES=="; du -sb $BASE/out587; ls -l $BASE/out587/confirm/*.pt 2>/dev/null
