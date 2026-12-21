#!/bin/bash
# run_chain_ab1b1_20261207.sh — AB1-B1 补臂单臂链（PI 12-06 11:11 帧二.B4-10「清并补」裁兑付·鲍勃-实验分析师·2026-12-07）
# 体例＝run_chain_ab1_06_20261205.sh step3 B1 迭代体逐字承（wrapper/驱动/floor/GPU复检/preflight核 0 改口径·0 改已验代码）
# 前链账＝12-05 CHAIN-START 18:17:57 A1 DONE 19:31:08 rc=0→C1 DONE 20:49:25 rc=0→ALERT 盘 floor 11G<12G 停链（B1 未点火）——本链=同 ledger append 延续·补 B1 单臂
# manifest 承袭=cg2d_night_1203（0 重冻·base_pkg=armB reading_pkg_B·PR_AB1 ④a 臂序 A→C→B 之 B 位补齐）
set -u
RUNS=/root/autodl-tmp/runs
R=/root/autodl-tmp/p3_repo_1127
M=$R/mcp
PY=/root/miniconda3/bin/python
O=$RUNS/ab1_06_night_1205
CRIT=$R/cfg/criteria_v3_config_frozen_v1.2.1.json
R32=$RUNS/deepen_r32.py
D33=$R/harness/deepen_r33.py
D33_SHA=db2b278b15e35dd6
WRAPPER=$RUNS/ab1_run_20261205.py
WRAP_SHA=48c7f498758abb18
BASE_MAN=$RUNS/cg2d_night_1203/manifest/manifest.json
BASE_B=$RUNS/cg2d_night_1203/armB/reading_pkg_B.json
LOG=$O/chain_ledger.log
FLOOR_G=12
H=12
ARM=AB1-B1
ts(){ date '+%F %T.%3N'; }
mkdir -p "$O"
log(){ echo "[$(ts)] $*" >> "$LOG"; }

# ---- GPU 空载复检（承原链·0 重叠占卡）----
GPU_MU=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)
log "CHAIN-START ab1-06-B1resume pid=$$ 臂=AB1-B1(v3-fake/inverse/off·同侧信道去散射·PR_AB1 ④a 臂序 B 位补齐) steps=FULL(1000) horizon=$H manifest承袭=cg2d_night_1203 prereg=PR_AB1_20261204_正式(c35680c26a122404)+钉定面补录·补臂径=PI 12-06 11:11 帧二.B4-10「清并补」兑付·前链 A1/C1 rc=0×2 在账(12-05) wrapper=$WRAP_SHA 驱动=$D33_SHA 场地=机1(41995·0.6B载机) gpu_mem_used_at_start=${GPU_MU}MiB 0.6B面0开源"
if [ "${GPU_MU:-99999}" -ge 2000 ]; then
  log "ALERT GPU 非空载（${GPU_MU}MiB≥2000MiB）fail-loud 弃点不点火（0 重叠占卡·候下窗）"
  exit 11
fi

# ---- preflight（承原链语义逐字）----
DEPS=$("$PY" -c 'import pyarrow,transformers,torch,cryptography;print("ok",torch.cuda.is_available(),cryptography.__version__)' 2>&1)
log "preflight deps=$DEPS"
case "$DEPS" in ok\ True*) ;; *) log "ALERT deps 预检失败 fail-loud 停（$DEPS）"; exit 10;; esac
for f in "$CRIT" "$R32" "$D33" "$WRAPPER" "$M/irreversible_executor.py" "$M/thermo_core.py" "$M/selftest_organ_v3.py" /root/autodl-tmp/models/Qwen3-0.6B/config.json /root/autodl-tmp/materials/d1_llm_aggrefact/nina_dev.parquet /root/autodl-tmp/runs/deepen_v1/ckpt_resume_950.pt "$BASE_MAN" "$BASE_B"; do
  [ -s "$f" ] || { log "ALERT 前置件缺失 fail-loud 停: $f"; exit 10; }
done
W_SHA=$(sha256sum "$WRAPPER" | cut -c1-16)
if [ "$W_SHA" != "$WRAP_SHA" ]; then log "ALERT wrapper 指纹漂移 fail-loud: $W_SHA ≠ $WRAP_SHA"; exit 10; fi
D_SHA=$(sha256sum "$D33" | cut -c1-16)
if [ "$D_SHA" != "$D33_SHA" ]; then log "ALERT 驱动指纹漂移 fail-loud: $D_SHA ≠ $D33_SHA（0 改已验代码红线）"; exit 10; fi
log "preflight 钉: driver=$D_SHA wrapper=$W_SHA calib=前链在账(12-05 18:18 rc=0·0 重跑承账) base_manifest_sha=$(sha256sum "$BASE_MAN" | cut -c1-16)"

# ---- B1 单臂点火（承原链 step3 B1 迭代体逐字·calib 承前链账 0 重跑）----
D=$O/arm_$ARM
mkdir -p "$D"
FG=$(df -BG --output=avail /root/autodl-tmp | tail -1 | tr -dc '0-9')
if [ "${FG:-0}" -lt "$FLOOR_G" ]; then log "ALERT 盘 floor ${FG}G<${FLOOR_G}G 停链 fail-loud（$ARM 未点火·删留权 PI 沿二.B4-10 裁语·留证未拉面 0 擅删·呈单候 PI 一行）"; exit 8; fi
log "$ARM ignite dir=$D free=${FG}G ts=$(date '+%F %T.%3N') base_pkg=$BASE_B"
( cd "$R" && "$PY" "$WRAPPER" --arm "$ARM" --driver-path "$D33" --expect-driver-sha16 "$D33_SHA" --out "$D" --horizon "$H" --manifest "$BASE_MAN" --criteria "$CRIT" --exec-dir "$M" --selftest "$M/selftest_organ_v3.py" --r32 "$R32" --base-pkg "$BASE_B" ) > "$O/${ARM}.log" 2>&1
RC=$?
if [ "$RC" -eq 0 ] && tail -5 "$O/${ARM}.log" | grep -q 'DEEPEN-R33-DONE'; then
  log "$ARM DONE rc=0 ts=$(date '+%F %T.%3N')"
else
  log "ALERT $ARM exit=$RC（Q-10 契约）tail=$({ grep -m1 "DEEPEN-R33-FAIL\|AB1-FAIL" "$O/${ARM}.log" || tail -3 "$O/${ARM}.log"; } | tr '\n' ' ' | cut -c1-220)——停链 fail-loud 候人核"
  exit "$RC"
fi

# ---- 链级汇总（B1 位·承原链 step4 体例）----
"$PY" - <<PYEOF > "$O/ab1_b1_summary.json" 2>&1
import json, os, hashlib
O = "$O"
a = "AB1-B1"
d = os.path.join(O, "arm_" + a)
f = {}
for name in ("ab1_config_ab1.json", "ab1_cost_face.json", "train_summary.json", "reading_pkg_%s.json" % a):
    p = os.path.join(d, name)
    if os.path.isfile(p):
        f[name] = hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
print(json.dumps({"chain": "ab1-06-B1resume", "arm": a, "faces": f, "note": "机械值汇编·0 阈值 0 自判（判定权 PI）"}, ensure_ascii=False))
PYEOF
log "ab1_b1_summary rc=$? $(head -c 160 "$O/ab1_b1_summary.json" 2>/dev/null)"
log "CHAIN-DONE ab1-06-B1resume B1 补臂毕·读数留机（arm_AB1-B1 读数包＋config/cost_face·三臂消融齐·判定权 PI·0.6B 面 0 开源）"
# ---- 双保险之二：链末自动关机（A2-a 60s 缓冲·窗末关机沿 PI「关机」裁）----
log "链末自动关机（双保险之二·A2-a 60s 缓冲·尾数据落盘确认·窗末沿 PI 12-06 11:11 帧二.B4-8「关机」裁）armed"
sleep 60
sync
log "SHUTDOWN-ISSUE chain-end insurance ts=$(date '+%F %T.%3N')"
shutdown -h now
