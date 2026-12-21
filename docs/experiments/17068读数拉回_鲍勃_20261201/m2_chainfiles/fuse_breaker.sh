#!/bin/bash
# fuse_breaker.sh — 过载熔断器 v3（独立备份面·鲍勃席·PI 2026-12-01 13:12:59「请设置熔断」令）
# [v3 修订@2026-12-01_1408] v2（d6923eba…）机2 SELFTEST 暴露第二缺陷：F2 的 LATEST 仅取 chain_ledger.log
#   →训练在航而链账本级事件停更（armA 训练推进中 ledger_age=3070s 实测）→F2 恒真误报。v3 LATEST 改取
#   链目录族活跃输出全集（arm*/smoke* 子目录 jsonl+log＋chain_ledger.log·取最新 mtime）——训练/冒烟
#   推进中 age 小→F2=0；真卡死（全部停更）→age≥900s→F2=1。机1 验证面（F1/F3/空轮）承 v2 实证；
#   v2 F3 修订（guard 日志聚合新鲜度）0 改承继。
# [v2 修订@2026-12-01_135x] v1（c69a2c6a889626ea…）SELFTEST 空轮 F3 误报实锤：GAGE 经 ps args 提取
#   脚本名+find maxdepth2 定位→命中 runs 根 guard 脚本副本（非日志）→GAGE=脚本 mtime age（16884/16958s
#   实测）→F3 恒真误报。v1 部署拦截·作废留痕（机侧件已清）。v2 GAGE＝本机最新 guard 日志聚合新鲜度
#   （ls -t runs/*/guard_*.log head-1）——任一现役 guard 在写→age 小→F3=0；全部停更→age≥180s→F3=1。
#   v1 其余判定/动作/解除面 0 改。
# 目的语（PI 13:14:12 逐字）：「否则过载卡死无法正常防空转」——防过载卡死致防空转失效的熔断机制。
# 定位：guard（防空转主面）失能时的独立备份监测面——0 动已验代码（guard_*.sh/run_chain_*.sh/driver/
#       criteria/selftest/ckpt/账本/读数全 0 触）·动作域限【监测/报警/限流/停新启】类·
#       开关机动作 0 含（关机权唯 PI·PI 13:12:59 令未含关机授权·0 擅装 0 擅关）。
# ── 三项载明 ──────────────────────────────────────────────
# 【1 触发条件】（双连击确认·连续 2 采样征真方记事件·防误报）
#   F1 GUARD-DOWN   ：本机无任何在航 guard_*.sh 进程 ＝防空转主面不在航（崩溃/被杀/未挂）
#   F2 STALL        ：链/训练进程在航但其链目录最新输出 mtime age ≥ 900s（>guard STALL 600s 一档·
#                     不重叠·backup 级；机2 实测 probe 阶段输出 age 波动至 ~274s·900s 档防误报）
#   F3 GUARD-STUCK  ：guard 进程在航但其日志 age ≥ 180s（周期 60s×3＝guard 被过载卡死/饿死征·核心征）
#   F4 IDLE-ORPHAN  ：链/训练全无＋GPU<5%＋无 guard 在航 连续 ≥10 采样（10min）＝防空转最终失效态
#                     （guard 已 SHUTDOWN 而机未关·空转烧预算进行时）→ 升 LEVEL2
#   判据注：load average 不作触发判据（容器共享宿主内核·/proc/loadavg 含宿主噪声·本窗实测
#           机1 空载 18.69/机2 训练中 17.53 无区分度·如实注）。
# 【2 触发动作】（域内：监测/报警/限流/停新启）
#   监测：fuse/fuse_breaker.log 每 60s 心跳采样逐行留痕（时戳+四征读数）·事件行含征型+快照
#   报警：fuse/FUSE_ALERT_LEVEL1.flag / FUSE_ALERT_LEVEL2.flag 挂旗（旗内=时戳+征型+读数快照·
#         声明性信号·巡检/各席可实读）·LEVEL2＝「停新启」闸（约定：旗在＝本席及各席 0 新点火·
#         声明性·硬拦截如需候 PI）·全程 0 shutdown 0 poweroff 0 reboot 0 kill 0 pkill（字面自检）
# 【3 解除径】
#   LEVEL1：征消失连续 5 采样 → 自动写 RECOVER 行并撤 LEVEL1 旗（瞬态自愈·限报警类）
#   LEVEL2：0 自动解除——唯 PI 明示一行后删旗（机侧径：rm fuse/FUSE_ALERT_LEVEL2.flag·
#           解除主体/时戳须在 fuse log 记 CLEAR 行）
# ── 部署面 ────────────────────────────────────────────────
# 位置：/root/autodl-tmp/runs/fuse_breaker.sh ＋ /root/autodl-tmp/runs/fuse/（日志/旗·自建）
# 挂载：nohup setsid bash fuse_breaker.sh（60s 周期·单实例防双发：fuse-start 已在日志则退）
# 自证：FUSE_SELFTEST=1 bash fuse_breaker.sh（注入四征假条件干跑·旗写 SELFTEST_* 位·毕后自清）
set -u
O=/root/autodl-tmp/runs/fuse
LOG=$O/fuse_breaker.log
INTV=60; STALL_S=900; GAGE_S=180; IDLE_N=10
SELFTEST="${FUSE_SELFTEST:-0}"
mkdir -p "$O"
log(){ echo "[$(date '+%F %T')] $*" >> "$LOG"; }
if [ "$SELFTEST" = "1" ]; then
  log "SELFTEST-START pid=$$ mode=inject"
else
  if [ -f "$LOG" ] && grep -q 'fuse-start' "$LOG"; then
    log "ALERT double-instance fuse-start 已存在——退出（单实例防双发）"; exit 9
  fi
  log "fuse-start pid=$$ intv=${INTV}s stall=${STALL_S}s gage=${GAGE_S}s idle_n=${IDLE_N} host=$(hostname 2>/dev/null | cut -c1-30)"
fi
IDLE=0; RECOV=0; START=$(date +%s)
while true; do
  sleep "$INTV"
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
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_STALL:-0}" = "1" ] && AGE=$((STALL_S + 60))
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_STUCK:-0}" = "1" ] && GAGE=$((GAGE_S + 60))
  [ "$SELFTEST" = "1" ] && [ "${FUSE_TEST_IDLE:-0}" = "1" ] && { CHN=""; TRN=""; GRD=""; G=0; GM=0; }
  F1=0; F2=0; F3=0
  [ -z "$GRD" ] && F1=1
  { [ -n "$CHN" ] || [ -n "$TRN" ]; } && [ "$AGE" -ge "$STALL_S" ] && F2=1
  [ -n "$GRD" ] && [ "$GAGE" -ge "$GAGE_S" ] && F3=1
  FLAG1=$O/FUSE_ALERT_LEVEL1.flag
  [ "$SELFTEST" = "1" ] && FLAG1=$O/SELFTEST_LEVEL1.flag
  log "sample elapsed=${ELA}min guard=${GRD:+yes} chain=${CHN:+yes} train=${TRN:+yes} gpu=[${G:-?}%,${GM:-?}MiB] ledger_age=${AGE}s guard_log_age=${GAGE}s F1=$F1 F2=$F2 F3=$F3"
  # —— 触发判定（双连击）——
  HIT=$(( F1 + F2 + F3 ))
  if [ "$HIT" -gt 0 ]; then
    RECOV=0
    if [ ! -f "$FLAG1" ]; then
      printf 'ts=%s pid=%d hit=F%d snapshot=[guard=%s chain=%s train=%s gpu=%s%%,%sMiB ledger_age=%ss guard_log_age=%ss] level=1 action=ALERT+LOG(域内监测/报警/限流停新启声明面)\n' \
        "$TS" "$$" $(( F1==1?1:(F2==1?2:3) )) "${GRD:+yes}" "${CHN:+yes}" "${TRN:+yes}" "${G:-?}" "${GM:-?}" "$AGE" "$GAGE" > "$FLAG1"
      log "ALERT LEVEL1 F${F1}${F2}${F3} hit=first -> 挂旗 $(basename "$FLAG1")（0 关机 0 杀进程·关机权 PI）"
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
  # —— F4 升级判定（防空转最终失效态·LEVEL2）——
  FLAG2=$O/FUSE_ALERT_LEVEL2.flag
  [ "$SELFTEST" = "1" ] && FLAG2=$O/SELFTEST_LEVEL2.flag
  if [ -z "$CHN" ] && [ -z "$TRN" ] && [ -z "$GRD" ] && [ "${G:-99}" -lt 5 ]; then
    IDLE=$((IDLE+1))
    if [ "$IDLE" -ge "$IDLE_N" ] && [ ! -f "$FLAG2" ]; then
      printf 'ts=%s pid=%d cond=IDLE-ORPHAN snapshot=[gpu=%s%%,%sMiB idle_n=%s] level=2 action=ALERT-LEVEL2(防空转最终失效态·停新启闸·0自动解除·解除权PI)\n' \
        "$TS" "$$" "${G:-?}" "${GM:-?}" "$IDLE" > "$FLAG2"
      log "ALERT LEVEL2 IDLE-ORPHAN x${IDLE} -> 挂旗 FUSE_ALERT_LEVEL2.flag（停新启闸·0 自动解除·解除权 PI·0 关机）"
    fi
  else
    IDLE=0
  fi
  [ "$SELFTEST" = "1" ] && { log "SELFTEST-ROUND-DONE"; break; }
done
