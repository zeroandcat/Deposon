date '+PRE %F %T'; pgrep -af "nl214_phantom2|run_mvp152|run_pr_cell" | grep -v pgrep | wc -l; nvidia-smi --query-compute-apps=pid --format=csv,noheader | wc -l
touch /root/autodl-tmp/runs/fuse/GPU_IDLE_GATE_DISARM.flag; rm -f /root/autodl-tmp/runs/fuse/GPU_IDLE_GATE_ARMED.flag
stat -c '%n %s %Y' /root/autodl-tmp/gpu254_20261222/mvp254/pt/*.pt
find /root/autodl-tmp/work_cell181/a55 /root/autodl-tmp/fire210_20261221 /root/autodl-tmp/fire212_20261221/a55 -name "*.pt" -newermt "2026-12-22 08:18:00" 2>/dev/null | wc -l
date '+SHUTDOWN %F %T'; setsid nohup bash /usr/bin/shutdown > /dev/null 2>&1 < /dev/null &
