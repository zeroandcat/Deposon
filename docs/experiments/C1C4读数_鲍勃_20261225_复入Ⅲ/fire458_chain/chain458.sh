#!/bin/bash
# 队458 链脚本修订件 chain458.sh（鲍勃-实验分析师·纯案头 CPU 域成件·生效采认归主控〔A.45〕·0 自宣生效 0 入管道 0 点火）
# 底本＝chain429.sh `0e2a7fbcbb48db12`（只读 0 触·另立新件）·形制沿 chain429/chain395/chain372（nohup setsid … </dev/null >/dev/null 2>&1 后台一次性链〔A.60〕·逐项 rc 落文件·首败即停 0 补丁 0 重试）
# [队458 修订 6 处·对位回执_主控_队430验收 §二.3–5／回执_主控_队429验收 §二.1]
#  (a) C2 段调用对象改指 run_c2_cross429.py（底本 L57 误调 run_c2_cross393.py）·直接调用＝回执_主控_队429验收 §二.1 原文「采认启动器径（run_via429.py＋runner_patch429.py・stats_patch429.py・run_c2_cross429.py・chain429.sh）
#      ＝队430 有卡窗起 C1/C2/C4 一律经启动器径取用」·run_via429.py 头注「C2 请用 run_c2_cross429.py」（该件 L50 直接引用 runner_patch429.py＝0 经 run_via429 改指）
#  (b) 补 C3 段（仅清单件逐臂 ignitable=true 臂·清单件内逐臂读·0 臂即跳过如实登记·0 硬编码臆补）与 C4 段（--c1-verdict-file 硬门＝validity_verdict=pass ∧ 同目录 exit_rc.json rc=0 方续·否则该条目拒点火如实列·0 阻断其余条目）
#  (c) 补「C2 四段已落盘 0 重跑」逻辑＝判据源＝队395 读数域 MANIFEST（ec4f67f084cbcb59）机械抽取件 c2_reuse_basis_队395.sha256·机上队395 输出位逐件 sha256 全中即跳过＋写复用登记行 reuse_registry.txt（0 重跑 0 覆盖）
#  (d) 补上盘段＝429 修订包→机上独立新目录（在位即 0 覆盖仅核）＋两端 sha256 逐件对表（本端钉值＝回执_主控_队429验收 载值·机端 -c 全 OK 方续）＋在位模型档先核〔PI 2337·0 下载〕
#  (e) 首步余量门守卫〔A.59/A.60〕＝PID1 起算空转已耗＞7,200 s 即出口 rc=8·0 点火 0 关机（关机与否留席侧窗内判定）；另沿底本 A.59 甲读＝已耗空转＋链毕预留 W＞7,200 s 同拒
#  (f) 出口 rc 必落文件 chain458_rc.txt（trap EXIT）＋后台脱离形制沿〔队353/队304/队419 教训〕·首败即停 0 补丁 0 重试
# 配套件＝firststep458.py `38d7b2ccf12a5d5d`（底本 firststep395.py·取用件改指启动器径钉值·chain429.sh L47 所引 firststep429.py 在档 0 件＝队458 新检出）＋c2_reuse_basis_队395.sha256＋c3_ignitable_filter458.py＋c4_verdict_gate458.py
# C1 段＝沿底本经 run_via429 内存态改指（队430 条目「C1 run_via429→run_c1_validity393·修订版 cp 自检在位」·0 重跑跳过逻辑仅施于 C2 四段）；C3＝run_c417.py 直接调用（回执_主控_队429验收 §二.1 启动器径清单＝C1/C2/C4·C3 不在其列·照录 0 自择）
# 运行中 0 硬帽〔A.59〕·判读/C2 verdict/生效采认归主控〔A.45〕·翻案权 PI〔A.46〕
# DRYRUN=1＝本地桩模式（0 模型 0 GPU 0 SSH：外部命令与运行器调用走桩·路径由环境变量覆写·仅验代码路径与出口件形制·0 读数）
DRYRUN=${DRYRUN:-0}
F=${F:-/root/autodl-tmp/fire458_20261225}
O=${O:-/root/autodl-tmp/c1c4out_458}
E=${E:-/root/autodl-tmp/exp_g3_318/预注册修订_不遗憾_鲍勃_20261223}
C=${C:-/root/autodl-tmp/exp_g3_318/运行器修订候选_队429_鲍勃_20261225}           # 429 修订包机上独立新目录
C393=${C393:-/root/autodl-tmp/exp_g3_318/运行器修订候选_队393_鲍勃_20261224}
C4DIR=${C4DIR:-/root/autodl-tmp/exp_g3_318/C4运行器增段_队394_鲍勃_20261225}
C3DIR=${C3DIR:-/root/autodl-tmp/exp_g3_318/C3回填落地_队417_鲍勃_20261225}
PKG_SRC=${PKG_SRC:-/root/autodl-tmp/stage458_upload/运行器修订候选_队429_鲍勃_20261225}  # 席侧 scp 上盘落位（链内 cp -a 至 $C）
O395=${O395:-/root/autodl-tmp/c1c4out_395}                                          # 队395 机上输出位（复用判据核对位）
REUSE_BASIS=${REUSE_BASIS:-$F/c2_reuse_basis_队395.sha256}
C3_MANIFEST=${C3_MANIFEST:-$C3DIR/C3_8臂清单_回填候选_队417.json}
C3_RUNNER=${C3_RUNNER:-$C3DIR/run_c417.py}
C4_RUNNER=${C4_RUNNER:-$C4DIR/run_c4_confirm394.py}
C4_VERDICT_FILE=${C4_VERDICT_FILE:-$F/validity_verdict.json}                       # 主控生成裁定件上盘位（新裁定件归主控）
PY=${PY:-/root/miniconda3/bin/python3}
MP=${MP:-/root/autodl-tmp/models/Qwen3-0.6B}
MS=${MS:-f47f71177f32bcd1}
MP4=${MP4:-/root/autodl-tmp/models/Qwen3-4B}
MS4=${MS4:-"328a91d3122359d5 6cd087b316306a68 e4bf436957184f4e"}                 # run_c4_confirm394.py L92 在册三分片（排序序）·DRYRUN 桩径方可覆写
DD=${DD:-/root/autodl-tmp/exp_g3_318/PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223/g3data319}
W=${W:-1800}
IDLE_GATE=7200
# 本端钉值（sha256 前 16 位·＝回执_主控_队429验收／队393／队394 验收载值·落笔前实算）
PKG_MAN_SHA16=26d49fa898568f01
P429_RUNVIA=999810fadf64dcfb; P429_PATCH=97ace1c7976db73e; P429_STATS=917c99f73dbcf3ea; P429_C2=2b44b413cff1592b
P393_C1=80ad8a1d883e6124; PC4=2c37545eabacbabc
FS_PY=${FS_PY:-$F/firststep458.py}; FS_SHA16=38d7b2ccf12a5d5d
HERE=$(cd "$(dirname "$0")" && pwd)
HELP_C3=${HELP_C3:-$HERE/c3_ignitable_filter458.py}; HELP_C4=${HELP_C4:-$HERE/c4_verdict_gate458.py}
PYH=$PY; [ "$DRYRUN" = 1 ] && PYH=python3

mkdir -p "$F" "$O"
L="$F/chain_log.txt"
log(){ echo "$(date '+%F %T') $*" >> "$L"; }
x_smi(){ if [ "$DRYRUN" = 1 ]; then echo "${DRYRUN_SMI:-1, 0}"; else nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; fi; }
x_gpu_used(){ if [ "$DRYRUN" = 1 ]; then echo "${DRYRUN_GPU_USED:-1}"; else nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1; fi; }
x_avail(){ if [ "$DRYRUN" = 1 ]; then echo "${DRYRUN_AVAIL:-47176724480}"; else df -B1 /root/autodl-tmp | tail -1 | awk '{print $4}'; fi; }
x_pid1_epoch(){ if [ "$DRYRUN" = 1 ]; then echo $(( $(date +%s) - ${DRYRUN_IDLE:-3600} )); else date -d "$(ps -o lstart= -p 1)" +%s; fi; }
x_sleep(){ [ "$DRYRUN" = 1 ] || sleep "$1"; }
x_shutdown(){ if [ "$DRYRUN" = 1 ]; then log "DRYRUN_SHUTDOWN_STUB $(date '+%F %T')" > "$F/shutdown_ts.txt"; else bash /usr/bin/shutdown; fi; }
sha16f(){ sha256sum "$1" | cut -c1-16; }
py_run(){ # name cmdfile args...（DRYRUN＝桩·rc 取 DRYRUN_RC_<大写名>·默认 0）
  local n=$1; shift
  if [ "$DRYRUN" = 1 ]; then echo "DRYRUN_STUB $n argv_n=$#" > "$F/${n}_stdout.log"; local v; eval "v=\${DRYRUN_RC_$(echo $n | tr a-z A-Z):-0}"; return $v; fi
  "$@" > "$F/${n}_stdout.log" 2>&1 < /dev/null
}
gate(){ # GPU 0 他进程 + 盘面门 Avail−预计写入(4 GiB) ≥2 GiB（底本同式）
  local u a; u=$(x_gpu_used); a=$(x_avail)
  if [ "$u" -ge 1024 ]; then log "GATE_FAIL gpu_used_MiB=$u"; return 1; fi
  if [ $((a - 4294967296)) -lt 2147483648 ]; then log "GATE_FAIL avail=$a"; return 1; fi
  log "GATE_OK gpu_used_MiB=$u avail_B=$a"; return 0; }
run_item(){ # name cwd cmdfile args...（rc 落文件·前后 nvidia-smi 采样）
  local n=$1 c=$2; shift 2
  gate || { echo 9 > "$F/${n}_rc.txt"; return 9; }
  log "PRE_SMI $n $(x_smi)"; x_sleep 1; log "PRE_SMI $n $(x_smi)"; x_sleep 1; log "PRE_SMI $n $(x_smi)"
  log "IGN $n"
  if [ "$DRYRUN" = 1 ]; then py_run "$n" "$@"; else ( cd "$c" && "$@" ) > "$F/${n}_stdout.log" 2>&1 < /dev/null; fi
  local rc=$?; echo $rc > "$F/${n}_rc.txt"
  log "EXIT $n rc=$rc POST_SMI $(x_smi)"; x_sleep 2; log "POST_SMI $n $(x_smi)"
  return $rc; }
stop_chain(){ local n=$1 rc=$2; log "CHAIN_STOP $n rc=$rc"; echo "$n" > "$F/first_fail.txt"; return $rc; }

# (d) 上盘段：429 修订包→机上独立新目录＋两端 sha256 逐件对表
stage_upload(){
  log "UPLOAD_START src=$PKG_SRC dst=$C"
  if [ -e "$C/MANIFEST.sha256" ]; then log "UPLOAD_DST_IN_PLACE $C（在位·0 覆盖·仅核）"
  else
    [ -d "$PKG_SRC" ] || { log "UPLOAD_FAIL staged_src_missing $PKG_SRC"; return 10; }
    mkdir -p "$(dirname "$C")" && cp -a "$PKG_SRC" "$C" || { log "UPLOAD_FAIL cp"; return 10; }
    log "UPLOAD_COPIED $PKG_SRC -> $C"
  fi
  local got; got=$(sha16f "$C/MANIFEST.sha256")
  [ "$got" = "$PKG_MAN_SHA16" ] || { log "UPLOAD_FAIL manifest_sha16 local=$PKG_MAN_SHA16 machine=$got"; return 10; }
  ( cd "$C" && sha256sum -c MANIFEST.sha256 ) > "$F/upload_check.txt" 2>&1; local r=$?
  local n_tot n_ok; n_tot=$(grep -c . "$C/MANIFEST.sha256"); n_ok=$(grep -c ': OK$' "$F/upload_check.txt")
  echo "manifest_sha16_local=$PKG_MAN_SHA16 manifest_sha16_machine=$got check_rc=$r ok=$n_ok total=$n_tot" > "$F/upload_summary.txt"
  [ $r -eq 0 ] && [ "$n_ok" -eq "$n_tot" ] && [ "$n_ok" -gt 0 ] || { log "UPLOAD_FAIL sha256 -c rc=$r ok=$n_ok/$n_tot"; return 10; }
  local f p
  for f in run_via429.py:$P429_RUNVIA runner_patch429.py:$P429_PATCH stats_patch429.py:$P429_STATS run_c2_cross429.py:$P429_C2; do
    p=${f%%:*}; got=$(sha16f "$C/$p"); [ "$got" = "${f##*:}" ] || { log "UPLOAD_FAIL pin $p $got!=${f##*:}"; return 10; }
  done
  [ -f "$C393/run_c1_validity393.py" ] || { log "UPLOAD_FAIL 393 包缺位 $C393"; return 10; }
  got=$(sha16f "$C393/run_c1_validity393.py"); [ "$got" = "$P393_C1" ] || { log "UPLOAD_FAIL pin run_c1_validity393.py $got!=$P393_C1"; return 10; }
  [ -f "$FS_PY" ] || { log "UPLOAD_FAIL 首步配套件缺位 $FS_PY"; return 10; }
  got=$(sha16f "$FS_PY"); [ "$got" = "$FS_SHA16" ] || { log "UPLOAD_FAIL pin firststep458.py $got!=$FS_SHA16"; return 10; }
  [ -f "$HELP_C3" ] && [ -f "$HELP_C4" ] && [ -f "$REUSE_BASIS" ] || { log "UPLOAD_FAIL 配套件缺位 helper/basis"; return 10; }
  log "UPLOAD_OK -c $n_ok/$n_tot pins=6 helper=3"; return 0; }

# (d) 在位模型档先核〔PI 2337·0 下载〕：0.6B 分片含 MS·4B 三分片排序序＝在册
stage_model(){
  local f got hits=0; [ -d "$MP" ] || { log "MODEL_FAIL missing $MP"; return 11; }
  for f in "$MP"/*.safetensors; do [ -e "$f" ] || { log "MODEL_FAIL no safetensors $MP"; return 11; }; got=$(sha16f "$f"); [ "$got" = "$MS" ] && hits=$((hits+1)); done
  [ $hits -ge 1 ] || { log "MODEL_FAIL 0.6B 分片无一命中 $MS"; return 11; }
  [ -d "$MP4" ] || { log "MODEL_FAIL missing $MP4"; return 11; }
  local lst; lst=$(cd "$MP4" && for f in *.safetensors; do sha16f "$f"; done | tr '\n' ' ' | sed 's/ $//')
  [ "$lst" = "$MS4" ] || { log "MODEL_FAIL 4B 三分片 '$lst' != '$MS4'"; return 11; }
  log "MODEL_OK 0.6B hit=$hits 4B=$lst"; return 0; }

# (c) C2 四段已落盘判据：队395 读数域 MANIFEST 抽取件·机上 $O395 逐件 sha256 全中方命中
reuse_hit(){ # seg e.g. all_ones_S30 → 0 命中 / 1 未中
  local seg=$1 rows n ok=0 p
  rows=$(grep -v '^#' "$REUSE_BASIS" | awk -v s="c2/$seg/" '$2 ~ "^"s {print}')
  n=$(printf '%s\n' "$rows" | grep -c .)
  [ "$n" -gt 0 ] || { log "REUSE_MISS $seg basis_rows=0"; return 1; }
  while read -r h p; do [ -n "$p" ] || continue; if [ -f "$O395/$p" ] && [ "$(sha256sum "$O395/$p" | cut -d' ' -f1)" = "$h" ]; then ok=$((ok+1)); else log "REUSE_MISS $seg file=$p"; fi; done <<< "$rows"
  [ "$ok" -eq "$n" ] || { log "REUSE_MISS $seg ok=$ok/$n"; return 1; }
  log "REUSE_HIT $seg files=$n/$n"; return 0; }

body(){
  log "CHAIN_START pid=$$ dryrun=$DRYRUN"
  stage_upload; local rc=$?; [ $rc -eq 0 ] || return $rc
  stage_model; rc=$?; [ $rc -eq 0 ] || return $rc
  { echo "# 队458 预算冻结登记 $(date '+%F %T')"; echo "n_unit=80（冻结件）"; echo "C1 plan_upper_s=6819.2（run_c1_validity393 默认＝budget_arith378.json 保守读法）"; echo "C2 段上限＝budget_arith379.json 原样："; cat "$E/C2增段_b4_队379_20261224/budget_arith379.json"; echo; echo "链毕等待 W=${W}s"; echo "all_ones 臂＝回执_主控_队429验收 §二.2 候选 (c) 采认＝维持现设计・报告口径 n_eff=1（d/p/CI 不定・仅可描述读数）・预注册正文 0 改"; } > "$F/budget_freeze.txt"
  # (e) 首步余量门守卫〔A.59/A.60〕：PID1 起算·空转计时单开机轮口径
  local P1 NOW IDLE; P1=$(x_pid1_epoch); NOW=$(date +%s); IDLE=$((NOW-P1))
  echo "pid1_epoch=$P1 now=$NOW idle_consumed_s=$IDLE W=$W idle_plus_W=$((IDLE+W)) gate=$IDLE_GATE" > "$F/plan_gate_pre_ignition.txt"
  if [ $IDLE -gt $IDLE_GATE ]; then log "CHAIN_ABORT idle_gate idle=$IDLE>$IDLE_GATE (0 点火 0 关机·留席侧窗内判定)"; echo "idle_gate idle=$IDLE" > "$F/idle_gate_blocked.txt"; return 8; fi
  if [ $((IDLE+W)) -gt $IDLE_GATE ]; then log "CHAIN_ABORT reserve_gate idle+W=$((IDLE+W))>$IDLE_GATE (A.59 甲读·0 点火 0 关机)"; echo "reserve_gate idle+W=$((IDLE+W))" > "$F/idle_gate_blocked.txt"; return 8; fi
  gate || { log "CHAIN_ABORT gate"; return 9; }
  # 首步同运行器调用序 cuda 径核（配套件 firststep458.py·非读数）
  local T0 FW; T0=$(date +%s.%N)
  run_item firststep "$F" $PY "$FS_PY" "$O/firststep_nonreading"; rc=$?
  FW=$(echo "$(date +%s.%N) - $T0" | bc 2>/dev/null); [ -n "$FW" ] || FW=NA; log "FIRSTSTEP rc=$rc wall=$FW"
  [ $rc -eq 0 ] || return $(stop_chain firststep 9)
  # C1（启动器径·run_via429 内存态改指 runner_patch429·队430 条目照录）
  run_item c1 "$C" $PY "$C/run_via429.py" --runner "$C393/run_c1_validity393.py" --provenance-out "$O/c1" --backend cuda --out "$O/c1" --model-path $MP --model-sha16 $MS --data-dir $DD; rc=$?
  log "C1 rc=$rc provenance_429.json=$([ -f "$O/c1/provenance_429.json" ] && echo present || echo MISSING)"
  [ $rc -eq 0 ] || return $(stop_chain c1 9)
  # C2 六段（(a) 改指 run_c2_cross429.py·(c) 四段已落盘即跳过·b4 两段无判据行＝必跑·首败即停）
  local arm tier n; rm -f "$F/first_fail.txt"
  for arm in all_ones noisy_step b4_carrier_rand; do for tier in 30 100; do
    n="c2_${arm}_S${tier}"
    if reuse_hit "${arm}_S${tier}"; then
      echo "$(date '+%F %T') REUSE $n basis=队395读数域MANIFEST(ec4f67f084cbcb59) out=$O395/c2/${arm}_S${tier} action=skip(0 重跑 0 覆盖)" >> "$F/reuse_registry.txt"
      log "REUSE $n registered"; continue
    fi
    run_item $n "$C" $PY "$C/run_c2_cross429.py" --backend cuda --arm $arm --tier $tier --out "$O/c2/${arm}_S${tier}" --model-path $MP --model-sha16 $MS --data-dir $DD
    rc=$?; log "$n rc=$rc"
    [ $rc -eq 0 ] || return $(stop_chain $n 9)
  done; done
  # C3（(b) 仅清单件逐臂 ignitable=true 臂·0 臂＝跳过如实登记·非拒点火）
  if [ -f "$C3_MANIFEST" ] && [ -f "$C3_RUNNER" ] && [ -f "$HELP_C3" ]; then
    log "C3_MANIFEST $C3_MANIFEST sha16=$(sha16f "$C3_MANIFEST")"
    $PYH "$HELP_C3" "$C3_MANIFEST" "$F/c3_ignitable_subset.json" > "$F/c3_filter_summary.json" 2> "$F/c3_filter_err.txt"; rc=$?
    if [ $rc -ne 0 ]; then log "C3_REFUSED filter_rc=$rc"; echo "filter_rc=$rc" > "$F/c3_refused.txt"
    else
      local ni; ni=$($PYH -c 'import json,sys; print(json.load(open(sys.argv[1]))["n_ignitable"])' "$F/c3_filter_summary.json")
      if [ "$ni" -eq 0 ]; then log "C3_SKIP ignitable_arms=0 (清单件逐臂实读·0 臂可点火·0 硬编码)"
      else
        local extra=(); [ -n "${C3_FROZEN_DIR:-}" ] && extra=(--frozen-dir "$C3_FROZEN_DIR")
        run_item c3 "$C3DIR" $PY "$C3_RUNNER" --backend real --arms-manifest "$F/c3_ignitable_subset.json" --out "$O/c3" --model-path $MP --model-sha16 $MS --load-dtype bf16 "${extra[@]}"; rc=$?
        log "C3 rc=$rc ignitable_arms=$ni"; [ $rc -eq 0 ] || return $(stop_chain c3 9)
      fi
    fi
  else log "C3_REFUSED manifest/runner/helper missing"; echo "manifest_or_runner_or_helper missing" > "$F/c3_refused.txt"; fi
  # C4（(b) --c1-verdict-file 硬门＝validity_verdict=pass ∧ 同目录 exit_rc.json rc=0·否则拒点火如实列·0 阻断其余条目）
  local c4go=1 why=""
  [ -f "$C4_RUNNER" ] || { c4go=0; why="runner missing $C4_RUNNER"; }
  if [ $c4go -eq 1 ]; then
    $PYH "$HELP_C4" "$C4_VERDICT_FILE" > "$F/c4_gate.json" 2> "$F/c4_gate_err.txt"; rc=$?
    if [ $rc -ne 0 ]; then c4go=0; why="c1_verdict_gate rc=$rc $(head -c 300 "$F/c4_gate.json" 2>/dev/null)"; else log "C4_GATE_PASS verdict_file=$C4_VERDICT_FILE"; fi
  fi
  local SF=""; if [ $c4go -eq 1 ]; then SF="$O/c1/states_c1.pt"; [ -f "$SF" ] || { c4go=0; why="states file missing $SF"; }; fi
  if [ $c4go -eq 0 ]; then log "C4_REFUSED $why"; echo "$(date '+%F %T') C4_REFUSED $why" > "$F/c4_refused.txt"; echo 4 > "$F/c4_rc.txt"
  else
    local SS vt vu; SS=$(sha16f "$SF")
    if [ "$DRYRUN" = 1 ]; then vt=${DRYRUN_VRAM_TOTAL:-24564}; vu=${DRYRUN_VRAM_USED:-1}; else vt=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | head -1); vu=$(x_gpu_used); fi
    run_item c4 "$C4DIR" $PY "$C/run_via429.py" --runner "$C4_RUNNER" --provenance-out "$O/c4" --backend cuda --out "$O/c4" --model-path $MP4 --model-sha16 ${MS4%% *} --data-dir $DD --states-file "$SF" --states-sha16 $SS --c1-verdict-file "$C4_VERDICT_FILE" --vram-total-mib $vt --vram-used-mib $vu
    rc=$?; log "C4 rc=$rc states_sha16=$SS vram_total=$vt vram_used=$vu provenance_429.json=$([ -f "$O/c4/provenance_429.json" ] && echo present || echo MISSING)"
    [ $rc -eq 0 ] || return $(stop_chain c4 9)
  fi
  return 0
}
CR=0
fin(){ echo $CR > "$F/chain458_rc.txt"; log "CHAIN_EXIT rc=$CR"; }
trap fin EXIT
body; CR=$?
FF=$(cat "$F/first_fail.txt" 2>/dev/null)
if [ -n "$FF" ] && [ -f "$F/${FF}_rc.txt" ]; then CR=$(cat "$F/${FF}_rc.txt"); fi   # [队429①] 首败 rc 文件实读
log "CHAIN_END chain_rc=$CR first_fail=${FF:-none}"
if [ $CR -eq 8 ]; then exit 8; fi   # (e) 余量门受阻＝0 点火 0 关机·关机与否留席侧窗内判定
# 链毕最大空转窗口 W〔A.60③〕后自动关机〔B.2〕·HOLD 文件在位即不关机（拉回在途）
for i in $(seq 1 $((W/10))); do [ -e "$F/HOLD" ] && { log "SHUTDOWN_HOLD file present"; exit $CR; }; x_sleep 10; done
[ -e "$F/HOLD" ] && { log "SHUTDOWN_HOLD file present"; exit $CR; }
log "PRE_SHUTDOWN"; sync; echo "$(date '+%F %T')" > "$F/shutdown_ts.txt"; sync
x_shutdown
exit $CR
