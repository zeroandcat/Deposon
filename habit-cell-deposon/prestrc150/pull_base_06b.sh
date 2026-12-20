#!/bin/bash
# pull_base_06b.sh —— 甲规格 0.6B 基座拉取预置（队150 预魔改预置件）
# 甲规格＝Qwen3-0.6B 底座（队147 K1 §3.1 `cf4aca333089bf6e` 承引·PI 2113 追认达·MVP-V1 甲读采行）
# 双径＝modelscope（国内快·ms token env 注入即用即弃·真源＝PI 1215 15:12:31 帧）/HF 备径
# 凭据 0 落盘 0 复述 0 回显：token 只经 env 注入·本件 0 记值·AUTHFAIL→两读悬置收口 0 重试
# 下载面 0 烧卡（无卡态可拉取）·落位 WORK 白名单域·models 域 0 触
set -u
WORK="${CELL150_WORK:-/root/autodl-tmp/work_cell150}"
DEST="$WORK/base_qwen3_06b"
# [修正·v2] PY 择径（同 setup_env.sh v2·机面无卡态 PATH 缺 python3·conda python 3.12 在档实锚）
PY="${CELL150_PY:-}"
[ -z "$PY" ] && PY="$(command -v python3 2>/dev/null || true)"
[ -z "$PY" ] && [ -x /root/miniconda3/bin/python3 ] && PY=/root/miniconda3/bin/python3
[ -z "$PY" ] && { echo "FAIL-LOUD: python3 缺位（PATH/conda 均缺·如实注）"; exit 1; }
mkdir -p "$DEST"
MARKER="$DEST/.pull_done"
if [ -f "$MARKER" ]; then echo "KEEP: $MARKER 在档（有效件 0 覆盖）"; exit 0; fi
log="$WORK/logs/pull_06b_$(date +%Y%m%d_%H%M%S).log"
model_id="Qwen/Qwen3-0.6B"
{
  echo "=== pull_base_06b $(date '+%F %T %z') ==="
  if [ -n "${MODELSCOPE_TOKEN:-}" ]; then
    echo "[ms-path] modelscope download"
    "$PY" - "$DEST" <<'PY'
import os, sys
from modelscope import snapshot_download
d = snapshot_download("Qwen/Qwen3-0.6B", local_dir=sys.argv[1])
print("modelscope done:", d)
PY
  elif [ -n "${HF_TOKEN:-}" ]; then
    echo "[hf-path] huggingface download"
    "$PY" - "$DEST" <<'PY'
import os, sys
from huggingface_hub import snapshot_download
snapshot_download("Qwen/Qwen3-0.6B", local_dir=sys.argv[1],
                  token=os.environ.get("HF_TOKEN"))
print("hf done")
PY
  else
    echo "FAIL-LOUD: ms/hf token env 均缺位（凭据回捞面·0 落盘 0 复述 0 回显）"
    exit 9
  fi
  echo "--- files ---"; ls -la "$DEST"
  echo "--- sha256 ---"; (cd "$DEST" && sha256sum -- *.safetensors *.json 2>/dev/null | head -20)
  # [修正·v3] 标记置位门前置核＝权重件存在且非空才 touch（防 v1 式失败残留假标记·fail-loud）
  if [ -s "$DEST/model.safetensors" ]; then
    touch "$MARKER"
    echo "=== pull_base_06b DONE ==="
  else
    echo "FAIL-LOUD: model.safetensors 缺位/空·0 置标记（残留假标记须清理后重跑）"
    rm -f "$MARKER"
    exit 1
  fi
} >>"$log" 2>&1
rc=$?
tail -25 "$log"
exit $rc
