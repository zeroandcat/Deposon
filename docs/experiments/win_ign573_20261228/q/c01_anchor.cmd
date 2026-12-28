sh
set -s
echo "==PID1=="; ps -p 1 -o pid,lstart,comm --no-headers
echo "==UPTIME=="; uptime; nproc
echo "==CGROUP=="; cat /sys/fs/cgroup/cpu.max 2>/dev/null; cat /sys/fs/cgroup/memory.max 2>/dev/null
echo "==GPU1=="; date '+%F %T.%N'; nvidia-smi --query-gpu=name,memory.total,memory.used,utilization.gpu --format=csv,noheader
sleep 2; echo "==GPU2=="; date '+%F %T.%N'; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
sleep 2; echo "==GPU3=="; date '+%F %T.%N'; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
echo "==GPUAPPS=="; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader; echo "GPUAPPS_END"
echo "==DISK=="; df -h / /root/autodl-tmp 2>/dev/null | sed 1d
echo "==PY=="; ls -l /root/miniconda3/bin/python3 2>/dev/null; /root/miniconda3/bin/python3 -c "import torch,sys;print('py',sys.version.split()[0],'torch',torch.__version__,'cuda_avail',torch.cuda.is_available())" 2>&1
echo "==PYTEST=="; /root/miniconda3/bin/python3 -c "import pytest;print('pytest',pytest.__version__)" 2>&1 | head -1
echo "==TGTDIR=="; ls -la /root/autodl-tmp/ign573_20261228 2>&1 | head -3
echo "==MODELS=="; ls /root/autodl-tmp/models/Qwen3-0.6B | head -12; stat -c '%y %s %n' /root/autodl-tmp/models/Qwen3-0.6B/model.safetensors
echo "==PREMOD=="; ls /root/autodl-tmp/premod172/ 2>/dev/null
echo "==DONE=="
