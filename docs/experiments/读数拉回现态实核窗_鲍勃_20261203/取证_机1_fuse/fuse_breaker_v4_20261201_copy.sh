#!/bin/bash
# fuse_breaker.sh — 过载熔断器 v4（独立备份面·鲍勃席·PI 2026-12-01 13:12:59「请设置熔断」令
#   ＋14:30:07 关机动作面加装令＋18:37:58「双机防空转机制修复与改进…过载含意并读」＋
#   18:40:05「防空转机制正常生效无bug」令）
# [v4 修订@2026-12-01_19xx] 承 v3.1 staged 底本（LEVEL2→关机动作面·本地指纹 d33925192de2baa9）
#   ＋17068 过载取证面（回执 426d0e1025419efc §三）征型覆盖补强·判读改派执行席＋kimi 双审
#   （PI 18:38:47 帧）：
#   A. GPU_IDLE 统一判据：G 读数缺失（无卡代际/驱动不可得）视为空载——v3 原语义 ${G:-99} 下
#      空读数永不满足 <5 →无卡态 IDLE 类判据全失效（v3 已知缺陷·本窗如实列）；v4＝G 空或
#      G<5 均判空载（有卡训练中 G 高→不判·无卡拉回/案头窗空载可判）。非数字异常输出不判
#      （保守·2>/dev/null 防噪）。
#   B. SEENCHAIN 生命旗：熔断器 armed 后曾见链/训练进程即置 1（生命周期不清零）——IDLE 类
#      LEVEL2 关机判据统一加 SEENCHAIN=1 前提，防「链未点火点间隙」误触发关机（guard 先挂
#      后点火 ≤30min 点火红线为合法态·v3 F4 无此前提＝缺陷如实列）。取舍载明：armed 晚于
#      链毕部署（SEENCHAIN=0）时 F4/F5/F6 不触发——F1 报警面在·部署时序异常态如实注。
#   C. F5 IDLE-ISSUE-FAST（新增·17068 实证征型直接覆盖面）：guard 在航＋链/训练全无＋GPU
#      空载＋SEENCHAIN＋最新 guard 日志含 SHUTDOWN 尝试行（guard 已判空转并试关机而机仍
#      在线＝链毕关机 ISSUE 征·17068 16:25–16:36 guard「IDLE x2→SHUTDOWN」循环 ×11 实证）
#      →连续 ≥5 采样（5min）→LEVEL2→关机动作面。
#   D. F6 IDLE-SLOW（新增·兜底面）：guard 在航＋链/训练全无＋GPU 空载＋SEENCHAIN（不要求
#      SHUTDOWN 行·覆盖 guard IDLE 判据自身失效/僵死不写事件行等态）→连续 ≥15 采样
#      （15min）→LEVEL2→关机动作面。
#   E. F2-PERSIST（新增·PI 13:14:12「过载卡死」目的语直接覆盖面）：F2 STALL 连续 ≥10 采样
#      （链/训练进程在航而输出停滞 ≥900s 且持续 10min+＝训练僵死·GPU 可忙而零产出＝最恶性
#      过载卡死征）→LEVEL2→关机动作面。F2 基判据首触发仍走 LEVEL1 报警（承 v3）·持续升级
#      为增量径。
#   F. shutdown_action 序列增补 sysrq 尾径（容器无 systemd 前证四回谱系：11-29 一回/11-30 两回/
#      12-01 12:49 第三回＋18:18:14 机1 第 4 回·shutdown/poweroff/halt 走 systemd rc=1 实证
#      回执 426d0e1025419efc §四）→ echo o > /proc/sysrq-trigger 内核级尾径（被禁则 rc/err
#      留痕·序列有界单次）。
#   G. SELFTEST 注入面扩展（仅 SELFTEST 生效·真实态恒默认）：FUSE_TEST_GRDUP（guard 在航
#      注入）/FUSE_TEST_CHAIN（链/训练在航注入）/FUSE_TEST_GPU（G 读数注入）/FUSE_TEST_GSHUT
#      （guard SHUTDOWN 行成立注入）/FUSE_TEST_SEEN（SEENCHAIN 置 1 注入）/FUSE_TEST_IDLE5_N/
#      IDLE6_N/STALLP_N（阈值注入）/FUSE_TEST_INTV（采样间隔加速·干跑用）/FUSE_TEST_DIR
#      （fuse 目录覆写·干跑用）——0 触真值面沿 v3 哲学；SELFTEST 毕自动清 SELFTEST_* 旗
#      （v3 为部署步人工清·v4 内置自清 0 残留）。
#   承继对表：F1/F2/F3 基判据与 LEVEL1 动作面承 v3 `7d4264987f1e447c` 逐条 0 改；F4 承 v3.1
#   关机动作面（判据增 SEENCHAIN 前提＋GPU_IDLE 统一·防误报增强非语义放宽）；双连击防误报
#   原则沿 v3（IDLE 类另加采样数窗）；v1 GAGE/v2 LATEST 拦截教训沿（GAGE/LATEST 取径 0 改）；
#   解除径承 v3（LEVEL1 自愈 5 采样/LEVEL2 0 自动解除唯 PI）。授权链：PI 14:30:07（关机动作
#   面）＋18:37:58（修复改进＋关机授权）·0 擅扩。
# [v3.1 修订@2026-12-01_14xx]（承）PI 14:30:07 关机动作面加装·详上 F 项与 shutdown_action。
# [v3 修订@2026-12-01_1408]（承）LATEST 改取链目录族活跃输出全集·详 fuse_breaker_v3_reference.sh。
# [v2 修订@2026-12-01_135x]（承）GAGE＝最新 guard 日志聚合新鲜度·详同上。
# 目的语（PI 13:14:12 逐字）：「否则过载卡死无法正常防空转」——防过载卡死致防空转失效的熔断机制。
# 定位：guard（防空转主面）失能/失效时的独立备份监测面——0 动已验代码（guard_*.sh/run_chain_*.sh/
#       driver/criteria/selftest/ckpt/账本/读数全 0 触）·动作域＝【监测/报警/限流/停新启】＋
#       【LEVEL2 关机动作面（PI 14:30:07＋18:37:58 明示授权·LEVEL2 各径·单次/旗生命周期）】。
# ── 三项载明 ──────────────────────────────────────────────
# 【1 触发条件】（双连击/采样数窗确认·防误报）
#   F1 GUARD-DOWN    ：本机无任何在航 guard_*.sh 进程 ＝防空转主面不在航（崩溃/被杀/未挂）→LEVEL1
#   F2 STALL         ：链/训练进程在航但其链目录最新输出 mtime age ≥ 900s（>guard STALL 600s 一档
#                      不重叠·backup 级）→LEVEL1；连续 ≥10 采样（STALLP）→LEVEL2（F2-PERSIST）
#   F3 GUARD-STUCK   ：guard 进程在航但其日志 age ≥ 180s（周期 60s×3＝guard 被过载卡死/饿死征）
#                      →LEVEL1（持续升级面由 F2-PERSIST/F6 吸收·guard 冻＋训练僵死＝F2-PERSIST 先至；
#                      guard 冻＋空载＝F6 15min 兜底）
#   F4 IDLE-ORPHAN   ：链/训练全无＋GPU 空载（GPU_IDLE）＋无 guard 在航＋SEENCHAIN 连续 ≥10 采样
#                      （10min）＝防空转最终失效态（guard 已死而机未关·空转烧预算）→LEVEL2
#   F5 IDLE-ISSUE    ：guard 在航＋链/训练全无＋GPU 空载＋SEENCHAIN＋最新 guard 日志含 SHUTDOWN
#                      尝试行 连续 ≥5 采样（5min）＝链毕关机 ISSUE 征（17068 实证征型）→LEVEL2
#   F6 IDLE-SLOW     ：guard 在航＋链/训练全无＋GPU 空载＋SEENCHAIN 连续 ≥15 采样（15min）＝
#                      guard 存活空转兜底（不要求 SHUTDOWN 行）→LEVEL2
#   GPU_IDLE 判据＝G 读数缺失 或 G<5（无卡/驱动不可得态视为空载·A 项）；非数字异常输出不判。
#   判据注：load average 不作触发判据（容器共享宿主内核噪声·实测无区分度·v3 裁承）；内存/CPU
#   饱和与显存面不作直接触发判据（容器共享宿主 free 无容器独占视角·23G 显存常驻系训练正常态·
#   未实证基线直接判据误报风险高＝v1 GAGE/v2 LATEST 教训沿）——僵死/饱和征以 F2（输出停滞）与
#   F5/F6（空载）间接覆盖·宿主级全冻超出容器内监测能力边界·如实注。
# 【2 触发动作】
#   LEVEL1（域内：监测/报警/限流/停新启·承 v3 0 改）：
#     监测：fuse/fuse_breaker.log 每 60s 心跳采样逐行留痕（时戳+征读数·v4 增 gpu_idle/seen_chain/
#           guard_shut/I4/I5/I6/SP 状态位）·事件行含征型+快照
#     报警：fuse/FUSE_ALERT_LEVEL1.flag 挂旗（旗内=时戳+征型+读数快照·声明性信号·巡检/各席可实读）
#   LEVEL2（防空转最终失效态·PI 14:30:07＋18:37:58 授权关机动作面）：
#     挂旗 fuse/FUSE_ALERT_LEVEL2.flag（声明性·0 自动解除·解除权 PI）＋关机动作序列：
#     sync → shutdown -h now → poweroff → halt -p → sysrq-o（与 guard/链末保险同径对表病理谱系＋
#     内核级尾径·rc/err 逐条全录 fuse log·SHUTDOWN-ACTION-START/DONE 事件行·**单次执行/旗生命
#     周期**＝旗在不再重执行·**0 重试循环**·若机仍在线＝log 心跳续行即未生效证迹·fail-loud
#     面向巡检/PI）。
# 【3 解除径】（承 v3 0 改）
#   LEVEL1：征消失连续 5 采样 → 自动写 RECOVER 行并撤 LEVEL1 旗（瞬态自愈·限报警类）
#   LEVEL2：0 自动解除——唯 PI 明示一行后删旗（机侧径：rm fuse/FUSE_ALERT_LEVEL2.flag·
#           解除主体/时戳须在 fuse log 记 CLEAR 行）
# ── 部署面 ────────────────────────────────────────────────
# 位置：/root/autodl-tmp/runs/fuse_breaker.sh ＋ /root/autodl-tmp/runs/fuse/（日志/旗·自建）
# 挂载：nohup setsid bash fuse_breaker.sh（60s 周期·单实例防双发：fuse-start 已在日志则退；
#       代际更换径＝旧代际进程停→日志归档→新代际挂载·v2→v3 先例承继）
# 自证：FUSE_SELFTEST=1 bash fuse_breaker.sh（注入假条件干跑·旗写 SELFTEST_* 位·毕后自动自清；
#       FUSE_TEST_ROUNDS=N 多轮·FUSE_TEST_IDLE_N/IDLE5_N/IDLE6_N/STALLP_N 阈值注入·
#       FUSE_TEST_INTV 采样加速·FUSE_TEST_DIR 目录覆写·仅 SELFTEST 生效）
set -u
O_DEF=/root/autodl-tmp/runs/fuse
LOG=""
INTV=60; STALL_S=900; GAGE_S=180; IDLE_N=10; IDLE5_N=5; IDLE6_N=15; STALLP_N=10
SELFTEST="${FUSE_SELFTEST:-0}"
# v4 SELFTEST 注入面（真实态恒取默认·0 改判定语义）
IDLE_N_T="${FUSE_TEST_IDLE_N:-$IDLE_N}"
IDLE5_T="${FUSE_TEST_IDLE5_N:-$IDLE5_N}"
IDLE6_T="${FUSE_TEST_IDLE6_N:-$IDLE6_N}"
STALLP_T="${FUSE_TEST_STALLP_N:-$STALLP_N}"
ROUNDS_N="${FUSE_TEST_ROUNDS:-1}"
TEST_INTV="${FUSE_TEST_INTV:-$INTV}"
O="$O_DEF"
if [ "$SELFTEST" = "1" ] && [ -n "${FUSE_TEST_DIR:-}" ]; then O="$FUSE_TEST_DIR"; fi
LOG=$O/fuse_breaker.log
RN=0
mkdir -p "$O"
log(){ echo "[$(date '+%F %T')] $*" >> "$LOG"; }
if [ "$SELFTEST" = "1" ]; then
  log "SELFTEST-START pid=$$ mode=inject rounds=$ROUNDS_N idle_n_t=$IDLE_N_T idle5_t=$IDLE5_T idle6_t=$IDLE6_T stallp_t=$STALLP_T intv=${TEST_INTV}s dir=$O"
else
  if [ -f "$LOG" ] && grep -q 'fuse-start' "$LOG"; then
    log "ALERT double-instance fuse-start 已存在——退出（单实例防双发）"; exit 9
  fi
  log "fuse-start pid=$$ intv=${INTV}s stall=${STALL_S}s gage=${GAGE_S}s idle_n=${IDLE_N} idle5_n=${IDLE5_N} idle6_n=${IDLE6_N} stallp_n=${STALLP_N} ver=v4 host=$(hostname 2>/dev/null | cut -c1-30)"
fi
IDLE=0; IDLE5=0; IDLE6=0; STALLP=0; SEENCHAIN=0; RECOV=0; START=$(date +%s)
# LEVEL2 关机动作（v3.1 加装·PI 14:30:07 授权径；v4 增 sysrq 尾径·PI 18:37:58 修复改进令）
shutdown_action(){
  local trig="$1"
  if [ "$SELFTEST" = "1" ]; then
    log "SELFTEST-SIM shutdown-action trig=$trig sync/shutdown/poweroff/halt/sysrq 序列模拟毕（0 真关机验证·SELFTEST 模拟态）"
    return 0
  fi
  log "SHUTDOWN-ACTION-START trig=$trig seq=sync,shutdown,poweroff,halt,sysrq（LEVEL2 关机动作·PI 14:30:07/18:37:58 授权·单次/旗生命周期·0 重试循环）"
  sync; log "SHUTDOWN-ACTION sync rc=$?"
  local out rc
  out=$(shutdown -h now 2>&1); rc=$?; log "SHUTDOWN-ACTION shutdown rc=$rc err=[$out]"
  sleep 8
  out=$(poweroff 2>&1); rc=$?; log "SHUTDOWN-ACTION poweroff rc=$rc err=[$out]"
  sleep 5
  out=$(halt -p 2>&1); rc=$?; log "SHUTDOWN-ACTION halt rc=$rc err=[$out]"
  sleep 5
  out=$(sh -c 'echo o > /proc/sysrq-trigger' 2>&1); rc=$?; log "SHUTDOWN-ACTION sysrq-o rc=$rc err=[$out]"
  log "SHUTDOWN-ACTION-DONE trig=$trig（有界序列毕·机若仍在线＝心跳续行为未生效证迹·0 重试·LEVEL2 旗维持·解除权 PI）"
}
while true; do
  sleep "$TEST_INTV"
  TS=$(date '+%F %T')
  # —— 征读数（全只读）——
  GRD=$(ps -eo args 2>/dev/null | grep -E '[g]uard_.*\.sh' | head -1)
  CHN=$(ps -eo args 2>/dev/null | grep -E '[r]un_chain_.*\.sh' | head -1)
  TRN=$(ps -eo args 2>/dev/null | grep -E '[d]eepen_r33' | head -1)
  G=$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits 2>/dev/null | head -1)
  GM=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | head -1)
  RUNS=/root/autodl-tmp/runs
  LATEST=$(ls -t /root/autodl-tmp/runs/*/arm*/*.jsonl /root/autodl-tmp/runs/*/arm*/*.log /root/autodl-tmp/runs/*/smoke*/*.jsonl /root/autodl-tmp/runs/*/smoke*/*.log /root/autodl-tmp/runs/*/chain_ledger.log 2>/dev/null | head -1)
  [ -z "$LATEST" ] && LATEST=$(ls -t /root/autodl-tmp/runs/*/guard_*.log 2>/dev/null | head -1)
  AGE=-1
  [ -n "$LATEST" ] && [ -f "$LATEST" ] && AGE=$(( $(date +%s) - $(stat -c %Y "$LATEST") ))
  GLOG=$(ls -t /root/autodl-tmp/runs/*/guard_*.log 2>/dev/null | head -1)
  GAGE=-1
  [ -n "$GLOG" ] && [ -f "$GLOG" ] && GAGE=$(( $(date +%s) - $(stat -c %Y "$GLOG") ))
  ELA=$(( ($(date +%s) - START) / 60 ))
  # SELFTEST 注入（只改判定输入·0 触真值面）
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_GRDDOWN:-0}" = "1" ] && GRD=""
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_GRDUP:-0}" = "1" ] && GRD="INJECT-guard_4b5.sh"
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_CHAIN:-0}" = "1" ] && { CHN="INJECT-run_chain_4b5.sh"; TRN="INJECT-deepen_r33"; }
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_STALL:-0}" = "1" ] && AGE=$((STALL_S + 60))
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_STUCK:-0}" = "1" ] && GAGE=$((GAGE_S + 60))
  [ "$SELFTEST" = "1" ] && [ -n "${FUSE_TEST_GPU:-}" ] && G="$FUSE_TEST_GPU"
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_IDLE:-0}" = "1" ] && { CHN=""; TRN=""; GRD=""; G=0; GM=0; }
  # GSHUT＝最新 guard 日志含 SHUTDOWN 尝试行（v4·F5 判据输入；SELFTEST 注入优先·0 触真值面）
  GSHUT=0
  if [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_GSHUT:-0}" = "1" ]; then
    GSHUT=1
  elif [ -n "$GLOG" ] && [ -f "$GLOG" ] && grep -q 'SHUTDOWN' "$GLOG" 2>/dev/null; then
    GSHUT=1
  fi
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_SEEN:-0}" = "1" ] && SEENCHAIN=1
  # 生命旗（armed 后曾见链/训练进程·生命周期不清零）
  { [ -n "$CHN" ] || [ -n "$TRN" ]; } && SEENCHAIN=1
  # GPU_IDLE 统一判据（v4·A 项：G 缺失或 G<5 均判空载·非数字异常输出不判；
  #   v4.1 增：nvidia-smi 无设备明确输出（No devices*/not found·机1 无卡代际实测形态）＝确定性
  #   无设备信号非抖动→判空载——否则非数字文本走保守不判径＝无卡代际 IDLE 类漏报（机侧
  #   SELFTEST r1 实测暴露·19:00））
  GPU_IDLE=0
  if [ -z "$G" ]; then
    GPU_IDLE=1
  elif echo "$G" | grep -qiE 'no devices|not found|no working'; then
    GPU_IDLE=1
  elif [ "${G:-0}" -lt 5 ] 2>/dev/null; then
    GPU_IDLE=1
  fi
  F1=0; F2=0; F3=0
  [ -z "$GRD" ] && F1=1
  { [ -n "$CHN" ] || [ -n "$TRN" ]; } && [ "$AGE" -ge "$STALL_S" ] && F2=1
  [ -n "$GRD" ] && [ "$GAGE" -ge "$GAGE_S" ] && F3=1
  # —— 计数面（F2-PERSIST/F4/F5/F6 采样数窗）——
  if [ "$F2" = "1" ]; then STALLP=$((STALLP+1)); else STALLP=0; fi
  if [ -z "$CHN" ] && [ -z "$TRN" ] && [ -z "$GRD" ] && [ "$GPU_IDLE" = "1" ] && [ "$SEENCHAIN" = "1" ]; then
    IDLE=$((IDLE+1))
  else
    IDLE=0
  fi
  if [ -n "$GRD" ] && [ -z "$CHN" ] && [ -z "$TRN" ] && [ "$GPU_IDLE" = "1" ] && [ "$SEENCHAIN" = "1" ] && [ "$GSHUT" = "1" ]; then
    IDLE5=$((IDLE5+1))
  else
    IDLE5=0
  fi
  if [ -n "$GRD" ] && [ -z "$CHN" ] && [ -z "$TRN" ] && [ "$GPU_IDLE" = "1" ] && [ "$SEENCHAIN" = "1" ]; then
    IDLE6=$((IDLE6+1))
  else
    IDLE6=0
  fi
  FLAG1=$O/FUSE_ALERT_LEVEL1.flag
  [ "$SELFTEST" = "1" ] && FLAG1=$O/SELFTEST_LEVEL1.flag
  log "sample elapsed=${ELA}min guard=${GRD:+yes} chain=${CHN:+yes} train=${TRN:+yes} gpu=[${G:-NA}%,${GM:-NA}MiB] gpu_idle=${GPU_IDLE} seen_chain=${SEENCHAIN} guard_shut=${GSHUT} ledger_age=${AGE}s guard_log_age=${GAGE}s F1=$F1 F2=$F2 F3=$F3 I4=$IDLE I5=$IDLE5 I6=$IDLE6 SP=$STALLP"
  # —— 触发判定（双连击/采样数窗）——
  HIT=$(( F1 + F2 + F3 ))
  if [ "$HIT" -gt 0 ]; then
    RECOV=0
    if [ ! -f "$FLAG1" ]; then
      printf 'ts=%s pid=%d hit=F%d snapshot=[guard=%s chain=%s train=%s gpu=%s%%,%sMiB ledger_age=%ss guard_log_age=%ss] level=1 action=ALERT+LOG(域内监测/报警/限流停新启声明面)\n' \
        "$TS" "$$" $(( F1==1?1:(F2==1?2:3) )) "${GRD:+yes}" "${CHN:+yes}" "${TRN:+yes}" "${G:-?}" "${GM:-?}" "$AGE" "$GAGE" > "$FLAG1"
      log "ALERT LEVEL1 F${F1}${F2}${F3} hit=first -> 挂旗 $(basename "$FLAG1")（LEVEL1 面 0 关机 0 杀进程）"
    else
      log "ALERT LEVEL1 持续（旗已在·双连击记 continue）"
    fi
  else
    if [ -f "$FLAG1" ]; then
      RECOV=$((RECOV+1))
      if [ "$RECOV" -ge 5 ]; then
        log "RECOVER 征消失连续${RECOV}采样 -> 撤 LEVEL1 旗（瞬态自愈·解除径第1款）"; rm -f "$FLAG1"; RECOV=0
      fi
    else
      RECOV=0
    fi
  fi
  # —— LEVEL2 升级判定（F4/F5/F6/F2-PERSIST·v3.1 加装关机动作面·v4 判据面扩展）——
  FLAG2=$O/FUSE_ALERT_LEVEL2.flag
  [ "$SELFTEST" = "1" ] && FLAG2=$O/SELFTEST_LEVEL2.flag
  THRESH=$IDLE_N; [ "$SELFTEST" = "1" ] && THRESH=$IDLE_N_T
  T5=$IDLE5_N; [ "$SELFTEST" = "1" ] && T5=$IDLE5_T
  T6=$IDLE6_N; [ "$SELFTEST" = "1" ] && T6=$IDLE6_T
  TP=$STALLP_N; [ "$SELFTEST" = "1" ] && TP=$STALLP_T
  if [ ! -f "$FLAG2" ]; then
    L2TRIG=""
    if [ "$IDLE" -ge "$THRESH" ]; then L2TRIG="F4"
    elif [ "$IDLE5" -ge "$T5" ]; then L2TRIG="F5"
    elif [ "$IDLE6" -ge "$T6" ]; then L2TRIG="F6"
    elif [ "$STALLP" -ge "$TP" ]; then L2TRIG="F2P"
    fi
    if [ -n "$L2TRIG" ]; then
      printf 'ts=%s pid=%d cond=%s snapshot=[guard=%s chain=%s train=%s gpu_idle=%s seen_chain=%s guard_shut=%s I4=%s I5=%s I6=%s SP=%s] level=2 action=ALERT-LEVEL2+SHUTDOWN-ACTION(防空转最终失效态·PI 14:30:07/18:37:58 授权径·0自动解除·解除权PI)\n' \
        "$TS" "$$" "$L2TRIG" "${GRD:+yes}" "${CHN:+yes}" "${TRN:+yes}" "$GPU_IDLE" "$SEENCHAIN" "$GSHUT" "$IDLE" "$IDLE5" "$IDLE6" "$STALLP" > "$FLAG2"
      log "ALERT LEVEL2 $L2TRIG -> 挂旗 FUSE_ALERT_LEVEL2.flag＋关机动作面执行（PI 14:30:07/18:37:58 授权·0 自动解除·解除权 PI）"
      shutdown_action "$L2TRIG"
    fi
  else
    log "ALERT LEVEL2 持续（旗在·动作已毕不再重执行·0 重试·机在线=心跳续行证迹）"
  fi
  [ "$SELFTEST" = "1" ] && { RN=$((RN+1)); if [ "$RN" -ge "$ROUNDS_N" ]; then log "SELFTEST-ROUND-DONE rounds=$RN"; rm -f "$O/SELFTEST_LEVEL1.flag" "$O/SELFTEST_LEVEL2.flag" 2>/dev/null; log "SELFTEST-DONE SELFTEST_* 旗面自清毕（0 残留·真值面 0 触）"; break; fi; }
done
