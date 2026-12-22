sh
R=/root/autodl-tmp/fire214_20261221
cd $R && ls -la out logs | awk '{print $5,$9}'
cd /root/autodl-tmp && tar czf gpu254_20261222/p214.tgz fire214_20261221/out fire214_20261221/logs fire214_20261221/watchdog_verify.json fire214_20261221/runners fire214_20261221/prereg && sha256sum gpu254_20261222/p214.tgz | cut -c1-16 && stat -c %s gpu254_20261222/p214.tgz
python3 -c "
import json;d=json.load(open('$R/out/nl214_phantom2_readings.json'));print(list(d.keys()));print(json.dumps(d.get('judge'),ensure_ascii=False));print(json.dumps(d.get('phantom_face'),ensure_ascii=False)[:1500])" 2>&1 | cut -c1-2000
