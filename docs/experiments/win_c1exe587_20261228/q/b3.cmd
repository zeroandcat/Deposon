sh
set -u
BASE=/root/autodl-tmp/c1exe587_20261228
REPO=$BASE/repo
NEW=$REPO/experiments/C1确认集修订冻结候选_鲍勃_20261228
PY=/root/miniconda3/bin/python3
echo "==STAGE587-2 ts=$(date '+%F %T')=="
cp "$NEW/run_c1_confirm594.py" "$NEW/win587/run_c1_confirm594.py"
echo "[win587副本sha16] $(sha256sum "$NEW/win587/run_c1_confirm594.py" | cut -c1-16)"
echo "[两端对表 sha16]"
for f in \
 "$REPO/experiments/C1确认集预注册冻结候选_鲍勃_20261227/S2_确认集冻结件_候选_队558_20261227.json" \
 "$REPO/experiments/C1确认集预注册冻结候选_鲍勃_20261227/config_lock_558.json" \
 "$REPO/experiments/C1确认集预注册冻结候选_鲍勃_20261227/run_c1_confirm558.py" \
 "$REPO/experiments/C1确认集预注册冻结候选_鲍勃_20261227/frz558_common.py" \
 "$NEW/S2_确认集冻结件_修订候选_队586_20261228.json" \
 "$NEW/config_lock_修订候选_队586_20261228.json" \
 "$NEW/run_c1_confirm594.py" \
 "$NEW/frz558_common.py" \
 "$BASE/ctl587/firststep458.py" \
 "$BASE/ctl587/chain587.sh"; do echo "$(sha256sum "$f" | cut -c1-16) $f"; done
echo "[runner' pin-check]"
env PYTHONDONTWRITEBYTECODE=1 $PY "$NEW/win587/run_c1_confirm594.py" --pin-check 2>&1 | tail -2
echo "[runner' verify-patches]"
env PYTHONDONTWRITEBYTECODE=1 $PY "$NEW/win587/run_c1_confirm594.py" --verify-patches 2>&1 | tail -2
echo "[repo manifest 重建]"
( cd $REPO && find . -type f | sort | xargs sha256sum > $BASE/ctl587/repo_stage.sha256 )
wc -l $BASE/ctl587/repo_stage.sha256
echo "==STAGE587-2_END=="
