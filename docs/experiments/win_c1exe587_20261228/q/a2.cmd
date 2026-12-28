sh
set -u
PY=/root/miniconda3/bin/python3
echo "==ANCHOR587-2 ts=$(date '+%F %T')=="
echo "[P1 python]"; $PY --version 2>&1; $PY -c "import torch; print('torch', torch.__version__, 'cuda', torch.cuda.is_available())" 2>&1 | tail -1; $PY -c "import pytest; print('pytest', pytest.__version__)" 2>&1 | tail -1; $PY -c "import scipy; print('scipy', scipy.__version__)" 2>&1 | tail -1; $PY -c "import transformers; print('transformers', transformers.__version__)" 2>&1 | tail -1
echo "[P2 exp_g3_318 顶层]"; ls /root/autodl-tmp/exp_g3_318/ | head -40
echo "[P3 关键件定位+指纹]"
find /root/autodl-tmp/exp_g3_318 -maxdepth 3 \( -name 'run_c1_confirm558.py' -o -name 'S2_确认集冻结件_候选_队558*' -o -name 'config_lock_558.json' -o -name 'frz558_common.py' -o -name 'run_c1_validity393.py' -o -name 'runner_patch393.py' -o -name 'runner_patch429.py' -o -name 'stats_patch429.py' -o -name 'run_c1_validity371.py' -o -name 'run_pr_outlook337.py' -o -name 'run_pr_outlook336.py' -o -name 'S1_probe集冻结件_C1C2_队371_20261224.json' -o -name 'firststep458.py' \) 2>/dev/null | sort | while read f; do echo "$(sha256sum "$f" | cut -c1-16) $f"; done
echo "[P4 g3data319]"
find /root/autodl-tmp/exp_g3_318 -maxdepth 3 -type d -name 'g3data319' 2>/dev/null | while read d; do echo "DIR $d"; for j in dev probes train; do [ -f "$d/$j.json" ] && echo "$(sha256sum "$d/$j.json" | cut -c1-16) $j.json $(stat -c%s "$d/$j.json")B"; done; done
echo "[P5 模型档]"
for f in /root/autodl-tmp/models/Qwen3-0.6B/model.safetensors /root/autodl-tmp/models/Qwen3-0.6B/tokenizer.json; do [ -f "$f" ] && echo "$(sha256sum "$f" | cut -c1-16) $f"; done
echo "[P6 stage458_upload]"; ls /root/autodl-tmp/stage458_upload/ 2>/dev/null | head -15
echo "[P7 558冻结域在位核]"
for d in /root/autodl-tmp/exp_g3_318/C1确认集预注册冻结候选_鲍勃_20261227 /root/autodl-tmp/exp_g3_318/experiments/C1确认集预注册冻结候选_鲍勃_20261227; do [ -d "$d" ] && { echo "DIR $d"; ls "$d"; }; done
echo "==ANCHOR587-2_END ts=$(date '+%F %T')=="
