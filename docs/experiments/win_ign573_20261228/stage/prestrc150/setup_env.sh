#!/bin/bash
# setup_env.sh —— 依赖与运行环境预置（队150 预魔改预置件·幂等·sha 门沿）
# E2 要件配套：update & upgrade 由主行使面单列并审·本件只做 python 依赖预置（0 烧卡 0 训练）
set -u
WORK="${CELL150_WORK:-/root/autodl-tmp/work_cell150}"
mkdir -p "$WORK"/{prereg,readings,logs,a55_best_pt,latest_pt}
log="$WORK/logs/setup_env_$(date +%Y%m%d_%H%M%S).log"
# [修正·v2] PY 择径＝机面无卡态 PATH 缺 python3·实锚 /root/miniconda3/bin/python3.12 在档（队150 行使 21:5x 探测）
PY="${CELL150_PY:-}"
[ -z "$PY" ] && PY="$(command -v python3 2>/dev/null || true)"
[ -z "$PY" ] && [ -x /root/miniconda3/bin/python3 ] && PY=/root/miniconda3/bin/python3
[ -z "$PY" ] && { echo "FAIL-LOUD: python3 缺位（PATH/conda 均缺·如实注）"; exit 1; }
PIP="$(dirname "$PY")/pip3"; [ -x "$PIP" ] || PIP="$PY -m pip"
{
  echo "=== setup_env $(date '+%F %T %z') host=$(hostname) PY=$PY ==="
  "$PY" -V || exit 1
  "$PIP" -V || exit 1
  # torch/transformers＝MVP-V1 有卡行使窗预置面（无卡态 0 烧卡·盘面保守侧〔A.25〕：缺则如实录 0 装·
  # GPU 轮大包留有卡行使窗按需预置·0 假绿）
  "$PY" -c "import torch; print('torch', torch.__version__, 'cuda_available', torch.cuda.is_available())" 2>/dev/null \
    || echo "NOTE: torch-absent（有卡行使窗预置·无卡态 0 装·如实注）"
  "$PY" -c "import transformers; print('transformers', transformers.__version__)" 2>/dev/null \
    || echo "NOTE: transformers-absent（有卡行使窗预置·无卡态 0 装·如实注）"
  "$PY" -c "import safetensors, accelerate" 2>/dev/null \
    || echo "NOTE: safetensors/accelerate-absent（同上如实注）"
  # modelscope＝0.6B 拉取依赖（纯 py 小包·本窗拉取面必需·装）
  "$PY" -c "import modelscope" 2>/dev/null || "$PIP" install --no-cache-dir modelscope
  echo "--- compile check ---"
  for f in cell_alpha.py pr_cell_runner.py j_cell.py es_cell.py; do
    "$PY" -m py_compile "$f" && echo "py_compile OK $f" || exit 1
  done
  echo "=== setup_env DONE ==="
} >>"$log" 2>&1
rc=$?
tail -20 "$log"
exit $rc
