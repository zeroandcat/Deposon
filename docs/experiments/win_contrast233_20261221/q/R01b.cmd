sh
sha256sum /root/autodl-tmp/work_cell181/readings/numerics_tau.json /root/autodl-tmp/fire212_20261221/readings/numerics_tau.json | cut -c1-16,65-
. /root/autodl-tmp/premod172/env_premod172.sh 2>/dev/null; cd /root/autodl-tmp/premod172 && sha256sum -c BUNDLE_MANIFEST.sha256 2>&1 | grep -c ': OK$'
which python3; python3 -c "import torch,transformers,scipy,accelerate;print(torch.__version__,torch.cuda.is_available(),transformers.__version__,scipy.__version__,accelerate.__version__)"
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
