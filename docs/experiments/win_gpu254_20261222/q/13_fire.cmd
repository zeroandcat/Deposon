R=/root/autodl-tmp/fire214_20261221
. /root/autodl-tmp/premod172/env_premod172.sh
sha256sum $R/runners/nl214_phantom2.py $R/runners/run_phantom2_m214.sh $R/prereg/*.md | cut -c1-16
python3 - <<'PY'
import json,subprocess,time
ps=subprocess.run(['ps','-eo','args'],capture_output=True,text=True).stdout
ok=all(k in ps for k in ['fuse_breaker_v44.sh','local_monitor_v1.sh','watchdog2_v1.sh','gpu_idle_gate_v1.sh'])
import os
armed=os.path.exists('/root/autodl-tmp/runs/fuse/GPU_IDLE_GATE_ARMED.flag')
d={"ok":bool(ok and armed),"ts":time.strftime('%F %T'),"layers":{"guard":"fuse_breaker_v44.sh" in ps,"monitor":"local_monitor_v1.sh" in ps,"watchdog":"watchdog2_v1.sh" in ps,"idlegate":"gpu_idle_gate_v1.sh" in ps},"armed":armed,"gate_action":"shutdown","gate_grace_s":900,"note":"队254 机面四层·报信双腿未挂（专用钥0可定位）"}
json.dump(d,open('/root/autodl-tmp/fire214_20261221/watchdog_verify.json','w'),ensure_ascii=False)
print(d)
PY
date '+FIRE0 %F %T'
cd $R && DEVICE=cuda BUDGET_S=900 setsid nohup bash $R/runners/run_phantom2_m214.sh > $R/logs/wrapper_out.log 2>&1 < /dev/null &
sleep 20
cat $R/logs/wrapper.log | cut -c1-200; tail -n 5 $R/logs/stdout.log 2>/dev/null | cut -c1-200
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
