#!/bin/sh
# ex166_push.sh — 队166：pre refs×3 → fetch prune → 窗域/K1 镜像 cmp → commit → push → post refs×3/dirty → UNSET
# PAT 径＝env GL166_PAT 单呼注入（帧存件文件提取·0 回显）·helper gitcred166.sh（脚本 0 凭据值）
W=/home/z/my-project/agents/6af675ea2ac8b49dca4b0351/win_close127_20261220
SRC=/home/z/my-project/agents/6af675ea2ac8b49dca4b0351/win_strccomp127_20261218
K1="/home/z/my-project/handover/爱丽丝_队127_补窗收口_20261220.md"
R1=/home/z/my-project/repos/Deposon
R2=/home/z/my-project/repos/Deposon-V5-exec
R3=/home/z/my-project/repos/dsh-plugin-deposon
CH="!$W/gitcred166.sh"
[ -n "$GL166_PAT" ] || { echo "GL166_PAT EMPTY - ABORT"; exit 9; }
# --- S0 脱敏件值面终扫（推送前门）---
N=$(cd $SRC && rg -l -e "sk-teamo-[0-9a-f]{20,}" -e "ghp_[A-Za-z0-9]{30,}" -e "eyJ[A-Za-z0-9_-]{20,}" . | wc -l)
N2=$(rg -l -e "sk-teamo-[0-9a-f]{20,}" -e "ghp_[A-Za-z0-9]{30,}" -e "eyJ[A-Za-z0-9_-]{20,}" "$K1" | wc -l)
{ echo "pre-push value-sweep: window hits=$N K1 hits=$N2 T=$(date '+%F %T %z')"; } > $W/ev02_prepush_sweep.txt
[ "$N" -eq 0 ] && [ "$N2" -eq 0 ] || { echo "SWEEP HIT - ABORT" >> $W/ev02_prepush_sweep.txt; exit 8; }
# --- S1 refs pre ×3 ---
: > $W/ev03_refs_pre.txt; : > $W/ev03_net_err.txt
for R in $R1 $R2 $R3; do cd $R || exit 9
  echo "# repo=$(basename $R) local for-each-ref" >> $W/ev03_refs_pre.txt; git for-each-ref >> $W/ev03_refs_pre.txt
  echo "# repo=$(basename $R) ls-remote origin" >> $W/ev03_refs_pre.txt
  git -c credential.helper="$CH" ls-remote origin >> $W/ev03_refs_pre.txt 2>> $W/ev03_net_err.txt; echo "LSREMOTE-RC=$? repo=$(basename $R)" >> $W/ev03_refs_pre.txt
  echo "PRE-DIRTY repo=$(basename $R) n=$(git status --porcelain | wc -l)" >> $W/ev03_refs_pre.txt
done
# --- S2 fetch prune ---
: > $W/ev04_fetch.txt
for R in $R1 $R2 $R3; do cd $R || exit 9; git -c credential.helper="$CH" fetch --prune origin >> $W/ev04_fetch.txt 2>&1; echo "FETCH-RC=$? repo=$(basename $R)" >> $W/ev04_fetch.txt; done
: > $W/ev04_ahead_behind_pre.txt
cd $R1 && echo "Deposon main $(git rev-list --left-right --count main...origin/main)" >> $W/ev04_ahead_behind_pre.txt
cd $R2 && echo "V5-exec main $(git rev-list --left-right --count main...origin/main)" >> $W/ev04_ahead_behind_pre.txt
cd $R3 && echo "plugin alice/phantom-dualbind-20261212 $(git rev-list --left-right --count alice/phantom-dualbind-20261212...origin/alice/phantom-dualbind-20261212)" >> $W/ev04_ahead_behind_pre.txt
# --- S3 镜像落位 byte-identity ---
cd $R1 || exit 9
DST=docs/experiments/win_strccomp127_20261218
[ -e $DST ] && { echo "DST PRE-EXISTS - ABORT (0 覆盖)"; exit 7; }
mkdir -p $DST && cp -p $SRC/* $DST/
{ echo "# ev05 镜像落位 byte-identity 台账（队166·S3·$(date '+%F %T %z')）"; C=0; for f in $SRC/*; do b=$(basename $f); if cmp -s "$f" "$DST/$b"; then C=$((C+1)); else echo "MISMATCH $b"; fi; done; echo "窗域 IDENTICAL 计数=$C/$(ls $SRC | wc -l)"; mkdir -p docs/handover && cp -p "$K1" docs/handover/ && cmp -s "$K1" "docs/handover/$(basename "$K1")" && echo "K1 IDENTICAL rc=0 $(basename "$K1") ($(sha256sum "$K1" | cut -c1-16))" || echo "K1 MISMATCH"; echo "check-ignore:"; git check-ignore -v $DST/* "docs/handover/$(basename "$K1")"; echo "check-ignore-rc=$? (1=0 命中)"; } > $W/ev05_镜像落位byteidentity.txt
# --- S4 commit + push ---
git add $DST "docs/handover/$(basename "$K1")"
{ echo "STAGED=$(git diff --cached --numstat | wc -l) (expect 43=42+1)"; git -c credential.helper="$CH" diff --cached --name-only | sed 's/^/  /'; } > $W/ev06_commit.txt
git -c user.name="爱丽丝-算法架构师" -c user.email="alice@agents.local" commit -q -F $W/ex166_commitmsg.txt >> $W/ev06_commit.txt 2>&1; echo "COMMIT-RC=$? HEAD=$(git rev-parse --short HEAD)" >> $W/ev06_commit.txt
git -c credential.helper="$CH" push origin main > $W/ev07_push.txt 2>&1; echo "PUSH-RC=$?" >> $W/ev07_push.txt
# --- S5 refs post ×3 + dirty ---
: > $W/ev08_refs_post.txt; : > $W/ev08_net_err.txt
for R in $R1 $R2 $R3; do cd $R || exit 9
  echo "# repo=$(basename $R) local for-each-ref" >> $W/ev08_refs_post.txt; git for-each-ref >> $W/ev08_refs_post.txt
  echo "# repo=$(basename $R) ls-remote origin" >> $W/ev08_refs_post.txt
  git -c credential.helper="$CH" ls-remote origin >> $W/ev08_refs_post.txt 2>> $W/ev08_net_err.txt; echo "LSREMOTE-RC=$? repo=$(basename $R)" >> $W/ev08_refs_post.txt
  echo "POST-DIRTY repo=$(basename $R) n=$(git status --porcelain | wc -l)" >> $W/ev08_refs_post.txt
done
: > $W/ev08_ahead_behind_post.txt
cd $R1 && echo "Deposon main $(git rev-list --left-right --count main...origin/main)" >> $W/ev08_ahead_behind_post.txt
cd $R2 && echo "V5-exec main $(git rev-list --left-right --count main...origin/main)" >> $W/ev08_ahead_behind_post.txt
cd $R3 && echo "plugin alice/phantom-dualbind-20261212 $(git rev-list --left-right --count alice/phantom-dualbind-20261212...origin/alice/phantom-dualbind-20261212)" >> $W/ev08_ahead_behind_post.txt
unset GL166_PAT; [ -z "$GL166_PAT" ] && echo "ENV-UNSET-VERIFIED-rc=0 T=$(date '+%F %T %z')" >> $W/ev02_prepush_sweep.txt
echo "PUSH-SEG DONE"
