. /root/autodl-tmp/premod172/env_premod172.sh
cd /root/autodl-tmp/gpu254_20261222 && mkdir -p pk && tar xzf pkg.tgz -C pk && cd pk/habit-cell-deposon && sha256sum -c MANIFEST.sha256 2>&1 | grep -c ': OK$'; sha256sum -c MANIFEST.sha256 2>&1 | grep -vc ': OK$'
mkdir -p /root/autodl-tmp/gpu254_20261222/mvp254/{out,pt}
date '+MVP_FIRE %F %T'
cd /root/autodl-tmp/gpu254_20261222/pk/habit-cell-deposon && HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 MVP152_BASE_DIR=/root/autodl-tmp/models/Qwen3-0.6B MVP152_DEVICE=cuda MVP152_OUT=/root/autodl-tmp/gpu254_20261222/mvp254/out MVP152_PT_DIR=/root/autodl-tmp/gpu254_20261222/mvp254/pt setsid nohup python3 mvpv1/run_mvp152_fix195.py > /root/autodl-tmp/gpu254_20261222/mvp254/stdout.log 2>&1 < /dev/null &
sleep 25
tail -n 6 /root/autodl-tmp/gpu254_20261222/mvp254/stdout.log | cut -c1-250
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
ls /root/autodl-tmp/gpu254_20261222/mvp254/out
date '+MVP_CHK %F %T'
