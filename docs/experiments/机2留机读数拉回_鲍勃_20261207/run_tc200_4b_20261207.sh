#!/bin/bash
# run_tc200_4b_20261207.sh — 200 步短链训练＋cap 落盘（GPU/实模型格三件之②③·机2 4B 面·爱丽丝-算法架构师·2026-12-07）
# 任务源：PI 12-05 13:55 批裁 D4-2 承位＋主控 12-07 00:4x 编排 GPU格首窗（机窗已开·PI 00:25:15「机1机2已有卡开机」＋门核双机 GPU 双样空载 00:56/00:57 实证）
# 预注册：G4-A 案＝fc74e10 提交（PI 2026-11-27 23:04:09 裁决 case A + 200 steps/pt + budget gate <=15 GPU-h）
#         ＋C2/C3 回执 §3 GPU/实模型格在册口径（--train-steps legal 200 过 --horizon fail-loud 闸·200 步短链实际训练生效＋train_steps_cap 落盘全链面）
#         判点 0 重钉 0 擅改（沿 C2/C3 回执在册口径）：J1 CLI 法律面（rc≠4）｜J2 链完成度（rc=0＋DEEPEN-R33-DONE＋train_summary/reading_pkg 落盘·承 T2/T3 语义）
#         ｜J3 cap 落盘（deepen_config.json train_steps_cap=200＋ledger row 1 sha）｜J4 训练生效机械面（nan_free/loss 有限/viol=0·如实录 0 阈值预填）
#         增值核录（非判点）：与 FB1-4B armA（同 manifest caefd442d88f8f7c 同 SEED 同臂 v3/honest/p1）前缀对表
# 纪律：0 电源动作（0 开机 0 关机·链毕 0 关机——本窗多件编排共用机·关机权 PI）｜0 触在册账面（cg4b~cg4b7/fb1_4b/ab1_4b 0 触·OUT 新立）｜已验代码 0 字节触（D4B sha16 双测）
#       ｜先钉后跑（判点先钉本件头·CHAIN-START prereg 字段留痕）｜逐分留痕（chain_ledger.log＋nohup out）｜读数留机候拉回窗｜私版读数 0 开源
set -u
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
RUNS=/root/autodl-tmp/runs
R=/root/autodl-tmp/p3_repo_1127
M=$R/mcp
PY=/root/miniconda3/bin/python
O=$RUNS/tc200_4b_night_1207
CRIT=$R/cfg/criteria_v3_config_frozen_v1.2.1.json
R32=$RUNS/deepen_r32.py
D4B=$R/harness/deepen_r33_4b.py
D4B_SHA=79794c67253d2902
MAN=$RUNS/fb1_4b_night_1205/manifest/manifest.json
MAN_SHA=caefd442d88f8f7c
LOG=$O/chain_ledger.log
FLOOR_G=12
H=12
TS_N=200
ts(){ date '+%F %T.%3N'; }
mkdir -p "$O"
log(){ echo "[$(ts)] $*" >> "$LOG"; }

# ---- GPU 空载复检（门核双样沿·≥2000MiB 即 fail-loud 弃点 0 重叠占卡）----
MU=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)
AV=$(df --output=avail -BG /root/autodl-tmp | tail -1 | tr -dc '0-9')
log "CHAIN-START tc200-4b pid=$$ train_steps=$TS_N(G4-A案 200步/点·fc74e10) arm=A(现役 v3/honest/p1·native 无 wrapper 无 g 轴差) horizon=$H manifest承袭=fb1_4b_night_1205($MAN_SHA·同SEED同臂对表源·0重冻) prereg=G4-A(fc74e10·PI 2026-11-27 23:04:09)+C2C3回执§3 判点J1-J4先钉本件头 场地=机2(17068·4B载机) budget_gate(G4-A)<=15GPUh wall预期~1.5h(在册早停参照 cg4b7 armA to=170 wall 5002s·0承诺) 链毕0关机(0电源动作·多件编排共用机) gpu_mem_used_at_start=${MU}MiB avail=${AV}G"
if [ "${MU:-99999}" -ge 2000 ]; then log "ALERT GPU 非空载（${MU}MiB≥2000MiB）fail-loud 弃点不点火（0 重叠占卡·候下窗）"; exit 11; fi
if [ "${AV:-0}" -lt "$FLOOR_G" ]; then log "ALERT 盘 floor ${AV}G<${FLOOR_G}G fail-loud 弃点（防爆仓·沿 AB1 链在册闸值 0 擅改）"; exit 12; fi

# ---- preflight（deps＋资产在位＋钉指纹双测＋manifest 核）----
SHA_NOW=$(sha256sum "$D4B" | cut -c1-16)
[ "$SHA_NOW" = "$D4B_SHA" ] || { log "ALERT 驱动指纹漂移 fail-loud 停: $SHA_NOW ≠ $D4B_SHA"; exit 1; }
DEPS=$("$PY" -c 'import pyarrow,transformers,torch,cryptography;print("ok",torch.cuda.is_available(),cryptography.__version__)' 2>&1)
log "preflight deps=$DEPS"
case "$DEPS" in ok\ True*) ;; *) log "ALERT deps 预检失败 fail-loud 停（$DEPS）"; exit 10;; esac
for f in "$CRIT" "$R32" "$D4B" "$M/irreversible_executor.py" "$M/thermo_core.py" "$M/selftest_organ_v3.py" /root/autodl-tmp/models/Qwen3-4B/config.json /root/autodl-tmp/materials/d1_llm_aggrefact/nina_dev.parquet /root/autodl-tmp/runs/4b_w3/ckpt_500.pt "$R/harness/deepen_r33.py" "$R/preview13/preview13_congelon_field_v2.py" "$MAN"; do
  [ -s "$f" ] || { log "ALERT 前置件缺失 fail-loud 停: $f"; exit 1; }
done
log "preflight 资产在位 12 件 ✓＋驱动指纹双测 ✓"

# ---- calib 照跑留痕（FB1/AB1 先例·H*=12 实测）----
CALIB=$O/calib.json
( cd "$R" && "$PY" harness/deepen_r33_4b.py --mode calib --out "$CALIB" --criteria "$CRIT" --exec-dir "$M" ) > "$O/calib.log" 2>&1
log "calib rc=$? $( [ -s "$CALIB" ] && echo done || echo MISSING)"

# ---- 200 步短链点火（native --arm A·J1 CLI 法律面＝过 --horizon 闸即入训练）----
D=$O/armA_tc200
( cd "$R" && "$PY" harness/deepen_r33_4b.py --arm A --train-steps "$TS_N" --out "$D" --horizon "$H" --manifest "$MAN" --criteria "$CRIT" --exec-dir "$M" --selftest "$M/selftest_organ_v3.py" --r32 "$R32" ) > "$O/armA_tc200.log" 2>&1
RC=$?
log "ARM-A-TC200 rc=$RC"
if [ $RC -eq 0 ]; then
  log "CHAIN-DONE tc200-4b rc=0（J2 链完成度材料位：train_summary/deepen_config/reading_pkg 落盘候拉回核·J3 cap 落盘位=deepen_config.json train_steps_cap 候直读·读数留机候拉回窗）"
else
  log "ALERT 链非 0 退 rc=$RC（退出码契约 Q-10·fail-loud 如实录·0 解释性续跑）"
fi
log "=== TC200-DONE (0 电源动作·0 关机·机留 BENCHMARK 在航) ==="
