#!/bin/bash
# run_chain_cg2d.sh — 0.6B-deposon 魔改训练续轮·第三轮 FULL 复火（机1·41995·0.6B 载机·鲍勃席·PR_CONT_20261203_0203 预注册）
# 令源：PI 2026-12-03 01:14:35「双机空转！点火训练！挂防空转！」直兑·承 12-02 07:44:55/07:52:12 原任务书
#       （魔改训练续轮窗·0.6B/4B 真双绑收敛面·判点承 PR_4B/PR_CG2 0 重钉）＋00:09 帧夜间授权（kimi+lean 双审·先斩后奏）
# 续轮定位（kimi+lean 双审代裁·PI 翻案权保留）：第三轮 FULL 复火＝cg2b/cg2c armA 行为分立（145 vs 0/other=256）
#       复现性观察样本·只录机械值 0 预写预期·复现性/根因判读权 PI
# 链体承袭：cg2b/cg2c FULL 语义（CHAIN-START→preflight→calib→freeze-manifest→A→C→B→CHAIN-DONE→链末关机保险·无 smoke 段）
# 纪律：deepen_r33.py/db2b278b 原件 0 动（TOTAL=1000 冻结常量·wm-patience 早停内建）·START_POINT='乙' 在册钉定 0 改
#       私版红线沿（读数留机·0 开源）·horizon 显式传参（rc=4 死因修复承袭）
set -u
RUNS=/root/autodl-tmp/runs
R=/root/autodl-tmp/p3_repo_1127
M=$R/mcp
PY=/root/miniconda3/bin/python
O=$RUNS/cg2d_night_1203
MAN=$O/manifest/manifest.json
CALIB=$O/calib.json
CRIT=$R/cfg/criteria_v3_config_frozen_v1.2.1.json
R32=$RUNS/deepen_r32.py
D33=$R/harness/deepen_r33.py
LOG=$O/chain_ledger.log
FLOOR_G=12
H=12
ts(){ date '+%F %T.%3N'; }
mkdir -p "$O" "$O/manifest"
log(){ echo "[$(ts)] $*" >> "$LOG"; }
log "CHAIN-START cg2d pid=$$ start_point=乙 mix=2:1 arms=A,C,B steps=FULL(1000) horizon=$H prereg=PR_CONT_20261203_0203判点承继0重钉 场地=机1(41995·0.6B载机) 续轮=第三轮复火复现性观察(kimi+lean双审·判读权PI) 0.6B面0开源"

# ---- preflight（承 cg2b/cg2c 语义·deps＋资产在位＋钉指纹）----
DEPS=$("$PY" -c 'import pyarrow,transformers,torch,cryptography;print("ok",torch.cuda.is_available(),cryptography.__version__)' 2>&1)
log "preflight deps=$DEPS"
case "$DEPS" in ok\ True*) ;; *) log "ALERT deps 预检失败 fail-loud 停（$DEPS）"; exit 10;; esac
for f in "$CRIT" "$R32" "$D33" "$M/irreversible_executor.py" "$M/thermo_core.py" "$M/selftest_organ_v3.py" /root/autodl-tmp/models/Qwen3-0.6B/config.json /root/autodl-tmp/materials/d1_llm_aggrefact/nina_dev.parquet /root/autodl-tmp/runs/deepen_v1/ckpt_resume_950.pt; do
  [ -s "$f" ] || { log "ALERT 前置件缺失 fail-loud 停: $f"; exit 10; }
done
log "preflight 钉: driver=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$D33") exec=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$M/irreversible_executor.py") thermo=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$M/thermo_core.py") criteria=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$CRIT") r32=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$R32")"
"$PY" - <<PYEOF > "$O/env_probe.json" 2>&1
import json, platform, torch
print(json.dumps({"python": platform.python_version(), "torch": torch.__version__, "cuda": torch.cuda.is_available(), "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None, "ts": __import__("time").strftime("%F %T")}))
PYEOF
log "preflight env_probe rc=$? gpu=$(nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader,nounits | head -1)"

# ---- step1: calib（先例 H*=12 确定性·0.6B 侧实测留痕）----
( cd "$R" && "$PY" harness/deepen_r33.py --mode calib --out "$CALIB" --criteria "$CRIT" --exec-dir "$M" ) > "$O/calib.log" 2>&1
CRC=$?
log "calib rc=$CRC $(head -c 200 "$CALIB" 2>/dev/null)"
if [ "$CRC" -ne 0 ]; then log "ALERT calib rc=$CRC fail-loud 停链"; exit 8; fi

# ---- step2: freeze-manifest（新轮·--horizon "$H" 显式传参＝rc=4 死因修复承袭·三臂同文件）----
mkdir -p "$O/manifest"
( cd "$R" && "$PY" harness/deepen_r33.py --mode freeze-manifest --out "$MAN" --horizon "$H" --criteria "$CRIT" --exec-dir "$M" ) > "$O/freeze_manifest.log" 2>&1
FRC=$?
log "freeze-manifest rc=$FRC $(head -c 200 "$O/freeze_manifest.log") manifest_sha=$(sha256sum "$MAN" 2>/dev/null | cut -c1-16)"
if [ "$FRC" -ne 0 ] || [ ! -s "$MAN" ]; then log "ALERT freeze-manifest fail-loud 停链"; exit 8; fi

# ---- step3: 三臂 A→C→B FULL 1000（TOTAL=1000 冻结常量·wm-patience 早停内建·Q-10 契约非 0 停链）----
for ARM in A C B; do
  D=$O/arm$ARM
  mkdir -p "$D"
  FG=$(df -BG --output=avail /root/autodl-tmp | tail -1 | tr -dc '0-9')
  if [ "${FG:-0}" -lt "$FLOOR_G" ]; then log "ALERT 盘 floor ${FG}G<${FLOOR_G}G 停链 fail-loud（arm$ARM 未点火）"; exit 8; fi
  log "arm$ARM ignite dir=$D free=${FG}G ts=$(date '+%F %T.%3N')"
  ( cd "$R" && "$PY" harness/deepen_r33.py --arm "$ARM" --out "$D" --horizon "$H" --manifest "$MAN" --criteria "$CRIT" --exec-dir "$M" --selftest "$M/selftest_organ_v3.py" --r32 "$R32" ) > "$O/arm$ARM.log" 2>&1
  RC=$?
  if [ "$RC" -eq 0 ] && tail -5 "$O/arm$ARM.log" | grep -q 'DEEPEN-R33-DONE'; then
    log "arm$ARM DONE rc=0 ts=$(date '+%F %T.%3N')"
  else
    log "ALERT arm$ARM exit=$RC（Q-10 契约）tail=$({ grep -m1 "DEEPEN-R33-FAIL" "$O/arm$ARM.log" || tail -3 "$O/arm$ARM.log"; } | tr '\n' ' ' | cut -c1-220)——停链 fail-loud 候人核"
    exit "$RC"
  fi
done
log "CHAIN-DONE 0.6B 续轮三臂全毕·读数留机（armA/armB/armC 读数包＋账本＋ckpt·判点 C4/C5/C6 材料位齐·0.6B 面 0 开源）"
# ---- 双保险之二：链末自动关机（A2-a 60s 缓冲·尾数据落盘确认）----
log "链末自动关机（双保险之二·A2-a 60s 缓冲·尾数据落盘确认）armed"
sleep 60
sync
log "SHUTDOWN-ISSUE chain-end insurance ts=$(date '+%F %T.%3N')"
shutdown -h now
