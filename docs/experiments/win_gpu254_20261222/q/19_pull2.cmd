sh
cd /root/autodl-tmp/gpu254_20261222 && cp mvp254/stdout.log mvp254/out/ 2>/dev/null; mkdir -p guard254 && cp -p /root/autodl-tmp/runs/fuse/gpu_idle_gate.log /root/autodl-tmp/runs/fuse/ensure.log /root/autodl-tmp/runs/fuse/watchdog2.log /root/autodl-tmp/runs/fuse/local_monitor.log guard254/ 2>/dev/null; ls guard254
tar czf p254b.tgz mvp254 guard254 && sha256sum p254b.tgz | cut -c1-16; stat -c %s p254b.tgz
echo "== gate log"; grep -E "08:3[7-9]|08:4[0-1]" /root/autodl-tmp/runs/fuse/gpu_idle_gate.log | cut -c1-200 | head -8
echo "== monitor"; grep -E "08:3[7-9]|08:4[0-1]" /root/autodl-tmp/runs/fuse/local_monitor.log | cut -c1-200 | head -8
python3 -c "import json;print(json.dumps(json.load(open('/root/autodl-tmp/gpu254_20261222/mvp254/out/run_summary.json')),ensure_ascii=False)[:1200])"
ls -la /root/autodl-tmp/gpu254_20261222/mvp254/pt
