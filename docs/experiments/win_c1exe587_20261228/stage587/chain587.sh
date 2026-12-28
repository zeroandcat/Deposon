#!/bin/bash
# chain587.sh — 队587 C1 新确认集有卡执行复入窗链脚本（chain561.sh 底本 `30e90f89783e2bd0`/85 新件·队561 窗域件 0 触）（鲍勃-实验分析师·机2(:17068)·读数登记面·席侧 0 verdict〔A.45〕）
# 形制沿 chain561.sh（nohup setsid 后台一次性链〔A.60〕·逐项 rc 落文件·出口 rc 必落文件〔队352〕·
# 点火前后 nvidia-smi 采样×3〔队254〕·GPU 他进程/盘面门·首败即停 0 补丁 0 重试）。
# [队587 改点如实注]：
#  (i) 底链域＝新 repo 镜像 /root/autodl-tmp/c1exe587_20261228/repo/experiments/（本地仓布局镜像·机器侧 cp 自 exp_g3_318 既有域逐件 sha 对表＋6 件本地上传两端对表·exp_g3_318 在册件 0 触 0 改）；
#  (ii) runner＝转正 run_c1_confirm594.py `790a3bf41ad09a07`（新冻结集 runner·594 修复件·594 启动器 PIN 6 件随链 pin-check 6/6 沿〔定稿件 §四.1〕）；
#  (iii) firststep458.py `38d7b2ccf12a5d5d` 原样行使＝其内部硬编码径指 exp_g3_318 既有域（机2 在位·393/patch429/模型/数据指纹全同·如实注·非读数）；
#  (iv) 规划门＝--enforce-plan-gate 显式启用〔fx586 定稿件 §四.3 采认达〕·门不过 rc=3 fail-closed 不入全量·UPPER=404（51.82×2+300 cuda 实测形制沿〔队508〕）·IDLE_T0＝PID1 新开机 2026-12-29 00:40:50；
#  (v) 新冻结集 4 件对表面＝repo/experiments/C1确认集修订冻结候选_鲍勃_20261228/（S2'＝生效 S2 字节·config_lock'＝单字段 runner_sha16 刷新·runner'＝594·common'＝字节沿·两端 sha 对表为上盘门）；
#  (vi) 0 关机＝闸现态如实注（旧 boot 闸随 ≈00:39 关机消亡·新 boot PID1 00:40:50 0 armed·0 重挂〔注⑤义务沿＝仅核现态〕）＋PI 1229 0043 帧「直到正向成果，拉回以便开源并关机」循环在册·关机动作按 PI 现行令为准如实列不擅断〔现态注Ⅱ〕·本链 0 关机动作。
F=${F:-/root/autodl-tmp/c1exe587_20261228/repo/experiments/C1确认集预注册冻结候选_鲍勃_20261227}
NEW=${NEW:-/root/autodl-tmp/c1exe587_20261228/repo/experiments/C1确认集修订冻结候选_鲍勃_20261228}
C=${C:-/root/autodl-tmp/c1exe587_20261228/ctl587}
O=${O:-/root/autodl-tmp/c1exe587_20261228/out587}
E=${E:-/root/autodl-tmp/c1exe587_20261228/repo}
C393=${C393:-$E/experiments/运行器修订候选_队393_鲍勃_20261224}
C429=${C429:-$E/experiments/运行器修订候选_队429_鲍勃_20261225}
P337=${P337:-$E/experiments/PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223}
PY=${PY:-/root/miniconda3/bin/python3}
MP=${MP:-/root/autodl-tmp/models/Qwen3-0.6B}; MS=${MS:-f47f71177f32bcd1}
DD=${DD:-$P337/g3data319}
IDLE_T0=${IDLE_T0:-2026-12-29 00:40:50}
mkdir -p "$C" "$O"
L="$C/chain_log.txt"
log(){ echo "$(date '+%F %T') $*" >> "$L"; }
sha16f(){ sha256sum "$1" | cut -c1-16; }
x_smi(){ nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; }
x_gpu_used(){ nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1; }
trap 'rc=$?; echo $rc > "$C/chain587_rc.txt"; log "CHAIN_END rc=$rc first_fail=$(cat "$C/first_fail.txt" 2>/dev/null || echo none)"' EXIT
log "CHAIN_START host=$(hostname) pid1=$(ps -o lstart= -p 1) now=$(date '+%F %T') gate_note=旧boot闸消亡_新boot_0_armed"

# 预注册偏离自检＝生效冻结件 4＋新冻结集对表面 4＋runner' 执行副本＋底链件＋首步件（不符即停）
for f in "$F/S2_确认集冻结件_候选_队558_20261227.json:99304b450f381ef4" "$F/config_lock_558.json:098fbebbfd0191dd" \
         "$F/run_c1_confirm558.py:d564f26eedd8ebb6" "$F/frz558_common.py:ecfcab46f0fe904e" \
         "$NEW/S2_确认集冻结件_修订候选_队586_20261228.json:99304b450f381ef4" "$NEW/config_lock_修订候选_队586_20261228.json:a14c2e4c95128a64" \
         "$NEW/run_c1_confirm594.py:790a3bf41ad09a07" "$NEW/frz558_common.py:ecfcab46f0fe904e" \
         "$NEW/win587/run_c1_confirm594.py:790a3bf41ad09a07" \
         "$C393/run_c1_validity393.py:80ad8a1d883e6124" "$C393/runner_patch393.py:5f6dbb7edecf3c67" \
         "$E/experiments/预注册修订_不遗憾_鲍勃_20261223/生效前置_队371_20261224/run_c1_validity371.py:688357a532d6ce48" \
         "$E/experiments/预注册修订_不遗憾_鲍勃_20261223/生效前置_队371_20261224/S1_probe集冻结件_C1C2_队371_20261224.json:da6889b1558496de" \
         "$P337/run_pr_outlook337.py:8a5b57fc057e6d8f" "$P337/run_pr_outlook336.py:8050a367d4df27cf" \
         "$C429/runner_patch429.py:97ace1c7976db73e" "$C429/stats_patch429.py:917c99f73dbcf3ea" \
         "$C/firststep458.py:38d7b2ccf12a5d5d"; do
  p=${f%%:*}; g=$(sha16f "$p"); [ "$g" = "${f##*:}" ] || { log "PIN_FAIL $p $g!=${f##*:}"; echo pin > "$C/first_fail.txt"; exit 10; }
done
log "PINS_OK 18/18 (生效冻结件4＋新集对表面4＋runner'执行副本1＋393域2＋371域2＋337域2＋429域2＋首步件1)"
( cd "$E" && sha256sum -c "$C/repo_stage.sha256" ) > "$C/stage_check.txt" 2>&1; r=$?
n_ok=$(grep -c ': OK$' "$C/stage_check.txt"); n_tot=$(grep -c . "$C/repo_stage.sha256")
[ $r -eq 0 ] && [ "$n_ok" -eq "$n_tot" ] || { log "STAGE_FAIL rc=$r ok=$n_ok/$n_tot"; echo stage > "$C/first_fail.txt"; exit 10; }
log "STAGE_OK -c $n_ok/$n_tot"
for j in dev probes train; do g=$(sha16f "$DD/$j.json"); case "$g" in f3cb185d51464ba0|d95e6f4ed006d398|984683fc4dc7b896) ;; *) log "DATA_PIN_FAIL $j $g"; echo data_pin > "$C/first_fail.txt"; exit 10;; esac; done; log "DATA_PINS_OK 3/3"
g=$(sha16f "$MP/model.safetensors"); [ "$g" = "$MS" ] || { log "MODEL_FAIL $g"; echo model > "$C/first_fail.txt"; exit 11; }
log "MODEL_OK model.safetensors=$MS tokenizer=$(sha16f "$MP/tokenizer.json")（机锚 f47f71177f32bcd1／aeb13307a71acd8f）"
a=$(df -B1 /root/autodl-tmp | tail -1 | awk '{print $4}'); [ $((a - 4294967296)) -ge 2147483648 ] || { log "DISK_FAIL avail=$a"; echo disk > "$C/first_fail.txt"; exit 12; }
log "DISK_OK avail_B=$a"

run_item(){ # name cwd cmd args...
  local n=$1 c=$2; shift 2; local u; u=$(x_gpu_used)
  if [ "$u" -ge 1024 ]; then log "GATE_FAIL $n gpu_used_MiB=$u"; echo "gate_$n" > "$C/first_fail.txt"; echo 9 > "$C/${n}_rc.txt"; return 9; fi
  log "PRE_SMI $n $(x_smi)"; sleep 1; log "PRE_SMI $n $(x_smi)"; sleep 1; log "PRE_SMI $n $(x_smi)"; log "IGN $n"
  local t0; t0=$(date +%s); echo "$t0" > "$C/${n}_t0.txt"
  ( cd "$c" && "$@" ) > "$C/${n}_stdout.log" 2>&1 < /dev/null; local rc=$?; echo $rc > "$C/${n}_rc.txt"
  local t1; t1=$(date +%s); echo "$t1" > "$C/${n}_t1.txt"; RT=$((t1 - t0))
  log "EXIT $n rc=$rc wall_s=$RT POST_SMI $(x_smi)"; sleep 2; log "POST_SMI $n $(x_smi)"; return $rc; }

run_item firststep "$C" $PY "$C/firststep458.py" "$O/firststep_非读数"; rc=$?
[ $rc -eq 0 ] || { log "CHAIN_STOP firststep rc=$rc"; echo firststep > "$C/first_fail.txt"; exit 9; }
log "FIRSTSTEP_OK rc=$rc（cuda 径核·非读数·458 件原样硬编码径＝exp_g3_318 既有域如实注）"

run_item smoke "$C393" env PYTHONDONTWRITEBYTECODE=1 $PY "$NEW/win587/run_c1_confirm594.py" --smoke --max-states 1 --backend synthetic --out "$O/smoke_非读数"; rc=$?
SRC=$($PY -c "import json;print(json.load(open('$O/smoke_非读数/exit_rc.json'))['rc'])" 2>/dev/null)
[ $rc -eq 0 ] && [ "$SRC" = "0" ] || { log "CHAIN_STOP smoke rc=$rc smoke_rc_file=$SRC"; echo smoke > "$C/first_fail.txt"; exit 9; }
log "SMOKE_OK rc=$rc wall_s=$RT smoke_rc_file=$SRC（synthetic 管线 smoke 门过·方入全量 cuda·594 启动器径）"

# 估时重钉＋预算冻结（fx586 定稿件 §四.3 采认达＝--enforce-plan-gate 显式启用·门不过 rc=3 fail-closed；UPPER=404 cuda 实测形制沿〔队508〕）
T0E=$(date -d "$IDLE_T0" +%s); NOW=$(date +%s); SPENT=$((NOW - T0E)); REMAIN=$((7200 - SPENT)); UPPER=404
echo "idle_spent_s=$SPENT remain_s=$REMAIN plan_upper_s=$UPPER plan_upper_formula=51.82*2+300_cuda_measured_队508 smoke_wall_s=$RT enforced=yes_reading=fx586定稿件§四.3_采认达·甲读enforce（561乙读登记不拦截词面让位如实注）" > "$C/budget_freeze.txt"
log "BUDGET_FREEZE idle_spent_s=$SPENT remain_s=$REMAIN plan_upper_s=$UPPER smoke_wall_s=$RT plan_gate=enforce〔fx586§四.3〕"

run_item confirm "$C393" env PYTHONDONTWRITEBYTECODE=1 $PY "$NEW/win587/run_c1_confirm594.py" --smoke-rc-file "$O/smoke_非读数/exit_rc.json" --enforce-plan-gate --plan-remain-s $REMAIN --plan-upper-s $UPPER --backend cuda --out "$O/confirm" --model-path $MP --model-sha16 $MS --data-dir $DD; rc=$?
CRC=$($PY -c "import json;print(json.load(open('$O/confirm/exit_rc.json'))['rc'])" 2>/dev/null)
log "CONFIRM rc=$rc exit_rc_file=$CRC wall_s=$RT provenance=$([ -f "$O/confirm/provenance_confirm583.json" ] && echo present || echo MISSING) summary=$([ -f "$O/confirm/run_summary.json" ] && echo present || echo MISSING) per_probe=$([ -f "$O/confirm/c1_validity_per_probe.json" ] && echo present || echo MISSING) mech=$([ -f "$O/confirm/mechanical_exit_eval558.json" ] && echo present || echo MISSING) ha=$([ -f "$O/confirm/effective_path_hard_anchor583.json" ] && echo present || echo MISSING)"
[ $rc -eq 0 ] || { log "CHAIN_STOP confirm rc=$rc"; echo confirm > "$C/first_fail.txt"; exit 9; }
( cd /root/autodl-tmp/c1exe587_20261228 && find out587 -type f ! -name '*.pt' -exec sha256sum {} + | sort -k2 > "$O/out_machine.sha256"; find out587 -type f -name '*.pt' -exec sha256sum {} + | sort -k2 > "$O/out_machine_pt.sha256" )
log "OUT_SHA lines=$(wc -l < "$O/out_machine.sha256") pt_lines=$(wc -l < "$O/out_machine_pt.sha256")"
log "CHAIN_DONE 0_shutdown=PI_1229_0043_loop_in_force_两读并注（闸死如实注·关机动作不擅断〔现态注Ⅱ〕）"
exit 0
