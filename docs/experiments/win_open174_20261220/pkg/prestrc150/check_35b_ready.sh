#!/bin/bash
# check_35b_ready.sh —— 35B 前置备料包核对补全脚本（队150 预魔改预置件）
# 真源＝handover/爱丽丝_35B续行前置备料_20261219.md `31b882f1da83b223`/44（队138 K1·21 件包）
# 位 1 裁语「下次无卡开机先把前置备上」条件随窗兑付·本件＝机面核对面（0 点火 0 安装·只读核）
set -u
WORK="${CELL150_WORK:-/root/autodl-tmp/work_cell150}"
PKG="$WORK/prep138"
# [修正·v2] 清单名实锚＝包内在册名 MANIFEST_prep138.txt（4 字段格式 sha16·bytes·lines·path·队138 K1 §三.5 沿）
MAN="$PKG/MANIFEST_prep138.txt"
log="$WORK/logs/check35b_$(date +%Y%m%d_%H%M%S).log"
{
  echo "=== check_35b_ready $(date '+%F %T %z') host=$(hostname) ==="
  if [ ! -f "$MAN" ]; then
    echo "FAIL-LOUD: MANIFEST 缺位 $MAN（备料包未落位）"; exit 2
  fi
  cd "$PKG"
  bad=0; total=0
  # [修正·v2] 解析＝4 字段（sha16·bytes·lines·path）·# 注释行跳过·sha256sum 前 16 位对比
  while read -r f16 fbytes flines fpath; do
    [ -z "$fpath" ] && continue
    case "$f16" in \#*) continue;; esac
    total=$((total+1))
    if [ ! -f "$fpath" ]; then echo "MISS $fpath"; bad=$((bad+1)); continue; fi
    got=$(sha256sum "$fpath" | awk '{print substr($1,1,16)}')
    if [ "$got" != "$f16" ]; then echo "BAD $fpath got=$got want=$f16"; bad=$((bad+1)); fi
  done < "$MAN"
  echo "checked=$total bad=$bad"
  echo "--- partial 态（_fetch 续断点材料·0 触）---"
  PART=$(find /root/.local/share/strata/components -name "*.part" 2>/dev/null | head -3)
  for p in $PART; do ls -la "$p"; sha256sum "$p" | awk '{print substr($1,1,16), $2}'; done
  echo "--- feed 态 ---"
  find /root/.local/share/strata -maxdepth 3 -name "strata-feed.json*" 2>/dev/null | head -5
  echo "--- strata 态（只读）---"
  (strata --version 2>/dev/null || echo "strata CLI 缺位·如实注")
  (strata update --check 2>/dev/null | head -5 || echo "--check 0 出（网络/CLI 态如实注）")
  if [ "$bad" -gt 0 ]; then echo "FAIL-LOUD: 备料包 bad=$bad"; exit 3; fi
  echo "=== check_35b_ready DONE（核对毕·0 安装 0 点火）==="
} >>"$log" 2>&1
rc=$?
tail -30 "$log"
exit $rc
