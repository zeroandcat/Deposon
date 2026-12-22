#!/bin/bash
# seg_uu243.sh — 队243 机1(:41995) apt update → -s 模拟审单 → 保守升级实施（0 dist-upgrade 0 full-upgrade·预置排除规则〔A.47〕）
# 排除规则（席侧自择·理由如实录）：内核/linux-*/nvidia*/libnvidia*/cuda*/cudnn*/libnccl*/grub*/shim* 面 0 改
# ＝内核/驱动/CUDA 栈/premod172 依赖面与平台预置 held 面不动；allow 面升级前再经 -s install --only-upgrade
# 模拟核 0 新装 0 删（保守侧兜底〔A.25〕）方实施；held 沿 apt 机制 0 动。
set -u
D=/root/autodl-tmp/uu243_20261221
echo "T0=$(date '+%F %T')"
echo "== held (pre-u&u) =="; apt-mark showhold 2>/dev/null
echo "== apt-get update (timeout 240s·1 试) =="
timeout 240 apt-get update > "$D/apt_update.out" 2>&1; RC_UP=$?
echo "APT_UPDATE_RC=$RC_UP"
echo "GETHIT=$(grep -cE '^(Get|Hit):' "$D/apt_update.out")"
grep -E '^(Err|W):' "$D/apt_update.out" | head -8
echo "== apt-get -s upgrade (simulate·审单) =="
apt-get -s upgrade > "$D/apt_sim_upgrade.out" 2>&1; RC_SIM=$?
echo "APT_SIM_RC=$RC_SIM"
echo "INST_COUNT=$(grep -c '^Inst ' "$D/apt_sim_upgrade.out")"
grep -E '^(E:|W:)' "$D/apt_sim_upgrade.out" | head -8
tail -4 "$D/apt_sim_upgrade.out"
echo "== Inst full list (pkg old -> new) =="
grep '^Inst ' "$D/apt_sim_upgrade.out" | awk '{print $2, $3, "->", $4}' | tr -d '[]()' | sort
echo "== 审单择断（预置排除规则） =="
grep '^Inst ' "$D/apt_sim_upgrade.out" | awk '{print $2}' | sort -u > "$D/inst_list.txt"
grep -vE '^(linux-|nvidia|libnvidia|cuda|cudnn|libnccl|grub|shim)' "$D/inst_list.txt" > "$D/allow_list.txt" || true
grep -E '^(linux-|nvidia|libnvidia|cuda|cudnn|libnccl|grub|shim)' "$D/inst_list.txt" > "$D/exclude_list.txt" || true
echo "INST_TOTAL=$(wc -l < "$D/inst_list.txt") ALLOW=$(wc -l < "$D/allow_list.txt") EXCLUDED=$(wc -l < "$D/exclude_list.txt")"
echo "-- excluded (0 改面) --"; cat "$D/exclude_list.txt" 2>/dev/null
echo "-- allow (候选升级面) --"; cat "$D/allow_list.txt" 2>/dev/null
if [ "$RC_UP" -ne 0 ]; then
  echo "APT_UPGRADE_SKIPPED RC_UP=$RC_UP (fail-loud·update 失败 0 实施)"
  : > "$D/apt_upgrade.out"; : > "$D/apt_sim_allow.out"
elif [ ! -s "$D/allow_list.txt" ]; then
  echo "APT_UPGRADE_SKIPPED ALLOW=0 (可升级面空或全属排除面·0 实施·0 dist-upgrade)"
  : > "$D/apt_upgrade.out"; : > "$D/apt_sim_allow.out"
else
  echo "== apt-get -s install --only-upgrade <allow> (二次模拟核 0 新装 0 删) =="
  DEBIAN_FRONTEND=noninteractive apt-get -s install --only-upgrade $(cat "$D/allow_list.txt" | tr '\n' ' ') > "$D/apt_sim_allow.out" 2>&1; RC_SA=$?
  echo "SIM_ALLOW_RC=$RC_SA NEW=$(grep -c "^Inst" "$D/apt_sim_allow.out") REMV=$(grep -c "^Remv" "$D/apt_sim_allow.out")"
  grep -E '^(E:|W:)' "$D/apt_sim_allow.out" | head -5
  NEWC=$(grep -c '^Inst ' "$D/apt_sim_allow.out"); REMVC=$(grep -c '^Remv ' "$D/apt_sim_allow.out")
  if [ "$RC_SA" -eq 0 ] && [ "$REMVC" -eq 0 ]; then
    echo "== apt-get -y install --only-upgrade <allow> (实施·noninteractive·timeout 600s) =="
    DEBIAN_FRONTEND=noninteractive timeout 600 apt-get -y install --only-upgrade $(cat "$D/allow_list.txt" | tr '\n' ' ') < /dev/null > "$D/apt_upgrade.out" 2>&1; RC_DO=$?
    echo "APT_UPGRADE_RC=$RC_DO"
    tail -6 "$D/apt_upgrade.out"
  else
    echo "APT_UPGRADE_SKIPPED (二次模拟 RC_SA=$RC_SA REMV=$REMVC 非 0·保守 0 实施)"
    : > "$D/apt_upgrade.out"
  fi
fi
echo "T1=$(date '+%F %T')"
