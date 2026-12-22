cd /root/autodl-tmp/gpu254_20261222/x && n=0; bad=0; while read h f; do a=$(sha256sum "$f" | cut -c1-16); if [ "$a" = "$h" ]; then n=$((n+1)); else bad=$((bad+1)); echo "MISMATCH $f"; fi; done < ../up254.sha16; echo "OK=$n BAD=$bad"
[ -e /root/autodl-tmp/nl193_20261220 ] || cp -rp nl193_20261220 /root/autodl-tmp/
[ -e /root/autodl-tmp/fire214_20261221 ] || cp -rp fire214_20261221 /root/autodl-tmp/
cd /root/autodl-tmp/runs && for f in ensure_watchstack_v2.sh gpu_idle_gate_v1.sh wd_machine_face_v2.sh wd_chain_face_v2.sh; do [ -e $f ] || cp -p /root/autodl-tmp/gpu254_20261222/x/runs/$f .; done
ls -la fuse_breaker_v44.sh local_monitor_v1.sh watchdog2_v1.sh ensure_watchstack_v2.sh gpu_idle_gate_v1.sh | awk '{print $5,$6,$7,$8,$9}'
sha256sum fuse_breaker_v44.sh local_monitor_v1.sh watchdog2_v1.sh | cut -c1-16
sha256sum /root/autodl-tmp/nl193_20261220/mcp/* /root/autodl-tmp/nl193_20261220/mocks/* | cut -c1-16
