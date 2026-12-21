#!/bin/bash
# run_chain_4b5.sh — 4B-deposon 构造＋训练·修复重火轮三（机2·17068·4B 载机·鲍勃席·PR_4B 判点承继 0 重钉）
# 令源：PI 2026-12-01 12:03:28「授权driver内存面修复」（甲令）＋12:03:38「立即执行」——修复重火轮三
#       承袭：PI 08:29:31 裁⑤修复重排程系＋主控 08:34:57 统派编排＋00:29 后台实验制/双保险令
# 链体逐字承袭：run_chain_4b.sh（af28b8fe 体例·PR_4B §二步数钉定：冒烟 20×3＋短链 100 步/臂）
# 死因与修复点（PARSE-FAIL 径·PI 08:29 裁⑤）：
#   死因＝preview13_congelon_field_v2.py __main__ 不接 argv（run_selfcheck() 无参调用·JSON 走 stdout）——
#        cg4b 链 step0 以 `> selfcheck.log 2>&1` 捕获 stdout·却以 json.load(open('$O/preview13_selfcheck_4b.json')) 解析
#        ＝解析位文件恒不存在→PARSER-FAIL（rc=0 ok_all=PARSE-FAIL 02:08:56.927 链账实证·自检本体 JSON ok_all=true 完好在 log）
#   修复＝链侧 file plumbing 最小修复：stdout→"$O/preview13_selfcheck_4b.json" 落盘（stderr 分离 .err）·json→log 副本保审计连续性
#        ——0 动已验代码（preview13 脚本原件 0 触· deepen_r33_4b/exec/criteria/ckpt 族 0 触）
# round 分立：新轮目录 cg4b5_night_1201——0 触 cg4b/cg4b2/cg4b3/cg4b4 四轮账面（失败轮账面在机留证）
# 纪律：私版红线沿（PI 23:12:06·产物镜像 0 开源 0 publish 0 公网 push·读数留机·拉回窗对表）
set -u
# [死因3修复@2026-12-01 11:4x·鲍勃席·链面env plumbing·0 动已验代码] cg4b3 smokeA 09:16:53 OOM 实证：
#   LoraWrap.forward L627 (x@A.t())@B.t() fp32 delta 需 822MiB·进程已用 23.31GiB（21.26GiB tensors＋1.59GiB reserved-unallocated 碎片池）·free 仅 199.75MiB
#   → PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True（PyTorch 官方建议·碎片池回收）·判点/步数/horizon/臂序 0 改·driver v2 0 触
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
RUNS=/root/autodl-tmp/runs
R=/root/autodl-tmp/p3_repo_1127
M=$R/mcp
PY=/root/miniconda3/bin/python
O=$RUNS/cg4b5_night_1201
MAN=$O/manifest/manifest.json
CALIB=$O/calib.json
CRIT=$R/cfg/criteria_v3_config_frozen_v1.2.1.json
R32=$RUNS/deepen_r32.py
D4B=$R/harness/deepen_r33_4b.py
LOG=$O/chain_ledger.log
FLOOR_G=12
H=12
SMOKE_STEPS=20
TRAIN_STEPS=100
ts(){ date '+%F %T.%3N'; }
mkdir -p "$O" "$O/manifest"
log(){ echo "[$(ts)] $*" >> "$LOG"; }
log "CHAIN-START cg4b5 pid=$$ arms=A,C,B steps=short($TRAIN_STEPS/臂)+smoke($SMOKE_STEPS) horizon=$H prereg=PR_4B_20261201_0205判点承继0重钉 场地=机2(17068·4B载机)私版=不开源 修复1=自检JSON落盘位错位file-plumbing(cg4b2实证ok_all=True) 修复2=driver_v2_ed_tern合成式去.t()L775 修复3=expandable_segments(env-plumbing·碎片回收不足) 修复4=driver_v3_mem前向per-episode分块(PI12:03:28授权·driver 79794c67253d2902·v2备份在机·diff全文呈报PR_4B-PATCH1_20261201_1241·结构性OOM根因修复)"

# ---- preflight（承袭 run_chain_4b 语义·deps＋资产在位＋钉指纹）----
DEPS=$("$PY" -c 'import pyarrow,transformers,torch,cryptography;print("ok",torch.cuda.is_available(),cryptography.__version__)' 2>&1)
log "preflight deps=$DEPS"
case "$DEPS" in ok\ True*) ;; *) log "ALERT deps 预检失败 fail-loud 停（$DEPS）"; exit 10;; esac
for f in "$CRIT" "$R32" "$D4B" "$M/irreversible_executor.py" "$M/thermo_core.py" "$M/selftest_organ_v3.py" /root/autodl-tmp/models/Qwen3-4B/config.json /root/autodl-tmp/materials/d1_llm_aggrefact/nina_dev.parquet /root/autodl-tmp/runs/4b_w3/ckpt_500.pt "$R/harness/deepen_r33.py" "$R/preview13/preview13_congelon_field_v2.py"; do
  [ -s "$f" ] || { log "ALERT 前置件缺失 fail-loud 停: $f"; exit 10; }
done
log "preflight 钉: driver4b=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$D4B") 源件r33=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$R/harness/deepen_r33.py") exec=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$M/irreversible_executor.py") thermo=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$M/thermo_core.py") criteria=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$CRIT") r32=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$R32") pv13=$("$PY" -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest()[:16])' "$R/preview13/preview13_congelon_field_v2.py")"
"$PY" - <<PYEOF > "$O/env_probe.json" 2>&1
import json, platform, torch
print(json.dumps({"python": platform.python_version(), "torch": torch.__version__, "cuda": torch.cuda.is_available(), "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None, "ts": __import__("time").strftime("%F %T")}))
PYEOF
log "preflight env_probe rc=$? gpu=$(nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader,nounits | head -1)"

# ---- step0: preview13 P1–P5 4B 尺度实例化自检（判点 P1_4B–P5_4B·PR_4B §三）----
# [修复注 cg4b2·PARSE-FAIL 死因] preview13 __main__ 不接 argv·JSON 走 stdout——本步 stdout→json 落盘（stderr 分离）
# ·json→log 副本保审计连续性·0 动已验代码
"$PY" "$R/preview13/preview13_congelon_field_v2.py" > "$O/preview13_selfcheck_4b.json" 2> "$O/preview13_selfcheck.err"
PRC=$?
cp "$O/preview13_selfcheck_4b.json" "$O/preview13_selfcheck.log" 2>/dev/null || true
POK=$("$PY" -c "import json;d=json.load(open('$O/preview13_selfcheck_4b.json'));print(d.get('ok_all',False))" 2>/dev/null || echo PARSE-FAIL)
log "preview13-selfcheck rc=$PRC ok_all=$POK"
if [ "$PRC" -ne 0 ] || [ "$POK" != "True" ]; then log "ALERT preview13 P 自检 fail-loud 停链（rc=$PRC ok_all=$POK）"; exit 8; fi

# ---- step1: 冒烟三臂 --smoke-steps 20（判点 S1_4B·fail-loud 先证后冻·wall/VRAM 实测留痕）----
for ARM in A C B; do
  SD=$O/smoke$ARM
  mkdir -p "$SD"
  log "smoke$ARM ignite dir=$SD ts=$(date '+%F %T.%3N')"
  ( cd "$R" && "$PY" harness/deepen_r33_4b.py --arm "$ARM" --out "$SD" --horizon "$H" --smoke-steps "$SMOKE_STEPS" --exec-dir "$M" ) > "$O/smoke$ARM.log" 2>&1
  SRC=$?
  if [ "$SRC" -eq 0 ] && tail -5 "$O/smoke$ARM.log" | grep -q 'SMOKE'; then
    log "smoke$ARM DONE rc=0 wall_s=$("$PY" -c "import json;d=json.load(open('$SD/smoke_train.json'));print(d.get('wall_s'))" 2>/dev/null || echo '?')"
  else
    log "ALERT smoke$ARM exit=$SRC fail-loud 停链（冒烟不齐不进短链）tail=$({ grep -m1 "DEEPEN-R33-FAIL" "$O/smoke$ARM.log" || tail -3 "$O/smoke$ARM.log"; } | tr '\n' ' ' | cut -c1-220)"
    exit "$SRC"
  fi
done

# ---- step2: calib（夜链先例 H*=12 确定性·4B 侧实测留痕）----
( cd "$R" && "$PY" harness/deepen_r33_4b.py --mode calib --out "$CALIB" --criteria "$CRIT" --exec-dir "$M" ) > "$O/calib.log" 2>&1
CRC=$?
log "calib rc=$CRC $(head -c 200 "$CALIB" 2>/dev/null)"
if [ "$CRC" -ne 0 ]; then log "ALERT calib rc=$CRC fail-loud 停链"; exit 8; fi

# ---- step3: freeze-manifest（新轮·--horizon "$H" 显式传参＝CG2 链 rc=4 死因修复承袭·三臂同文件）----
mkdir -p "$O/manifest"
( cd "$R" && "$PY" harness/deepen_r33_4b.py --mode freeze-manifest --out "$MAN" --horizon "$H" --criteria "$CRIT" --exec-dir "$M" ) > "$O/freeze_manifest.log" 2>&1
FRC=$?
log "freeze-manifest rc=$FRC $(head -c 200 "$O/freeze_manifest.log") manifest_sha=$(sha256sum "$MAN" 2>/dev/null | cut -c1-16)"
if [ "$FRC" -ne 0 ] || [ ! -s "$MAN" ]; then log "ALERT freeze-manifest fail-loud 停链"; exit 8; fi

# ---- step4: 三臂 A→C→B 短链 --train-steps $TRAIN_STEPS（Q-10 契约·非 0 停链）----
for ARM in A C B; do
  D=$O/arm$ARM
  mkdir -p "$D"
  FG=$(df -BG --output=avail /root/autodl-tmp | tail -1 | tr -dc '0-9')
  if [ "${FG:-0}" -lt "$FLOOR_G" ]; then log "ALERT 盘 floor ${FG}G<${FLOOR_G}G 停链 fail-loud（arm$ARM 未点火）"; exit 8; fi
  log "arm$ARM ignite dir=$D free=${FG}G ts=$(date '+%F %T.%3N')"
  ( cd "$R" && "$PY" harness/deepen_r33_4b.py --arm "$ARM" --out "$D" --horizon "$H" --train-steps "$TRAIN_STEPS" --manifest "$MAN" --criteria "$CRIT" --exec-dir "$M" --selftest "$M/selftest_organ_v3.py" --r32 "$R32" ) > "$O/arm$ARM.log" 2>&1
  RC=$?
  if [ "$RC" -eq 0 ] && tail -5 "$O/arm$ARM.log" | grep -q 'DEEPEN-R33-DONE'; then
    log "arm$ARM DONE rc=0 ts=$(date '+%F %T.%3N')"
  else
    log "ALERT arm$ARM exit=$RC（Q-10 契约）tail=$({ grep -m1 "DEEPEN-R33-FAIL" "$O/arm$ARM.log" || tail -3 "$O/arm$ARM.log"; } | tr '\n' ' ' | cut -c1-220)——停链 fail-loud 候人核"
    exit "$RC"
  fi
done
log "CHAIN-DONE 4B 三臂短链全毕·读数留机（smoke×3＋armA/armB/armC 读数包＋账本＋ckpt·判点 T2_4B/T3_4B 材料位齐·私版读数 0 开源）"
# ---- 双保险之二：链末自动关机（A2-a 60s 缓冲·尾数据落盘确认）----
log "链末自动关机（双保险之二·A2-a 60s 缓冲·尾数据落盘确认）armed"
sleep 60
sync
log "SHUTDOWN-ISSUE chain-end insurance ts=$(date '+%F %T.%3N')"
shutdown -h now
# [cg4b3 修复注·2026-12-01 09:1x] cg4b2 轮（PARSE-FAIL file-plumbing 修复轮·ok_all=True 实证毕）于 smokeA 段现本窗第二死因：
# deepen_r33_4b.py v1（331bcaa5079eb20f）L775 ed_tern 合成式 W+(B@A).t() 对 out×in 形 W 维失配（q_proj 4096×2560 实证）
# → RuntimeError 2560 vs 4096 → DEEPEN-R33-FAIL code=10 fail-loud 停链（链账 09:01:27 在档）。
# 修复＝driver v2（一行：去 .t()·以 LoraWrap.forward 代数 B@A≡(out×in)＝W 形为准·ED 语义 0 变·py_compile 过）
# ——v1 已备份 harness/deepen_r33_4b_v1_331bcaa5079eb20f.py.bak·diff 逐分留痕·0 触 deepen_r33 原件/执行器/criteria/ckpt。
# 新轮目录 cg4b3_night_1201（0 触 cg4b_night_1201/cg4b2_night_1201 账面）。判点承 PR_4B 0 重钉。

# [cg4b5 修复注·2026-12-01 12:4x·鲍勃席·PI 12:03:28 甲令] cg4b4 轮（expandable_segments 轮）smokeA 11:51:39 现本窗第四死因：
#   结构性 CUDA OOM 复死（同点同量 822.00MiB·free 597.75MiB·碎片回收 +398MiB 仍缺 224.25MiB）——
#   根因＝mem 批 4 episode 批式前向（padded mx≈44.3k token·up_proj LoRA mul 单次 (mx,9728)bf16＝822MiB·traceback caret 实证）
#   ＋36 层层界激活驻留 ≈7.8GB＋双模常驻 → 超 23.52GiB 卡面（cg4b3/cg4b4 两轮量化闭合·dtype 已 bf16 无可再化）。
#   修复＝driver v3：mem 前向 per-episode 分块（逐 episode checkpoint 前向→cat 还原 hs_m [4,L,2560]·驻留→≈1.9GB·单次→≈206MiB）
#   ——PI 12:03:28 授权 driver 内存面·分块候选自择（bf16 化不可适用如实注）·diff 全文＋逐分时戳＝PR_4B-PATCH1_20261201_1241 先呈后行。
#   v2 已备份 harness/deepen_r33_4b_v2_09e2a67fe7654eb6.py.bak·双端 sha 逐位核·py_compile rc=0·判点承 PR_4B 0 重钉。
#   新轮目录 cg4b5_night_1201（0 触 cg4b/cg4b2/cg4b3/cg4b4 账面）。修复3=PYTORCH_CUDA_ALLOC_CONF 维持（无害且有益·env plumbing 0 撤）。
# [cg4b4 修复注·2026-12-01 11:4x·鲍勃席] cg4b3 轮（driver v2 ed_tern 修复轮）smokeA 现本窗第三死因：
#   CUDA OOM（L627 LoraWrap.forward fp32 delta 822MiB vs free 199.75MiB＋1.59GiB reserved-unallocated 碎片池·真死因；
#   链账 tail -2 截到的 SavedTensorHooks INTERNAL ASSERT 系 OOM unwinding 次生 cleanup 征·非独立死因——本轮 ALERT tail 改 grep DEEPEN-R33-FAIL 主征）。
#   修复＝链面 env plumbing：export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True（PyTorch 官方建议）·0 动已验代码·driver/执行器/criteria/ckpt 0 触。
#   新轮目录 cg4b4_night_1201（0 触 cg4b_night_1201/cg4b2_night_1201/cg4b3_night_1201 账面）。判点承 PR_4B 0 重钉。
