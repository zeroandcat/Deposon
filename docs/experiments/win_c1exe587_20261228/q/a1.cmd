sh
set -u
echo "==ANCHOR587-1 ts=$(date '+%F %T')=="
echo "[S1 PID1] $(ps -p 1 -o lstart= 2>/dev/null)"
echo "[S2 GATE现态]"
for f in /root/GPU_IDLE_GATE_ARMED.flag /root/autodl-tmp/GPU_IDLE_GATE_ARMED.flag /root/ARMED_NOW /root/autodl-tmp/ARMED_NOW; do [ -e "$f" ] && echo "FLAG_EXIST $f $(stat -c '%y' "$f" 2>/dev/null)"; done
find /root/autodl-tmp -maxdepth 2 -iname '*gate*' 2>/dev/null | head -10
find /root -maxdepth 1 -iname '*gate*' 2>/dev/null | head -10
ps aux 2>/dev/null | grep -E '[g]ate|[w]atchdog' | head -6
echo "[S3 GPU样本×3]"
for i in 1 2 3; do nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>/dev/null; echo "--s$i"; sleep 2; done
echo "[S4 GPU计算进程]"; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader 2>/dev/null; echo "[S4rc=$?]"
echo "[S5 盘面]"; df -h / /root/autodl-tmp 2>/dev/null | tail -2
echo "[S6 autodl-tmp域清单]"; ls /root/autodl-tmp/ 2>/dev/null
echo "[S7 torch/pytest布尔]"
python3 -c "import torch; print('torch', torch.__version__, 'cuda', torch.cuda.is_available())" 2>&1 | tail -1
python3 -c "import pytest; print('pytest', pytest.__version__)" 2>&1 | tail -1
echo "==ANCHOR587-1_END ts=$(date '+%F %T')=="
