sh
set -e
cd /root/autodl-tmp/gpu254_20261222
sha256sum up254.tgz | cut -c1-16
mkdir -p x && tar xzf up254.tgz -C x
cd x && sha256sum -c ../up254.sha16 2>&1 | grep -vc ': OK$' || true
sha256sum -c ../up254.sha16 2>&1 | grep -c ': OK$'
[ -e /root/autodl-tmp/nl193_20261220 ] || cp -rp nl193_20261220 /root/autodl-tmp/
[ -e /root/autodl-tmp/fire214_20261221 ] || cp -rp fire214_20261221 /root/autodl-tmp/
cd /root/autodl-tmp/runs && for f in ensure_watchstack_v2.sh gpu_idle_gate_v1.sh wd_machine_face_v2.sh wd_chain_face_v2.sh; do [ -e $f ] || cp -p /root/autodl-tmp/gpu254_20261222/x/runs/$f .; done
ls -la fuse_breaker_v44.sh local_monitor_v1.sh watchdog2_v1.sh ensure_watchstack_v2.sh gpu_idle_gate_v1.sh | awk '{print $5,$6,$7,$8,$9}'
sha256sum fuse_breaker_v44.sh local_monitor_v1.sh watchdog2_v1.sh | cut -c1-16
