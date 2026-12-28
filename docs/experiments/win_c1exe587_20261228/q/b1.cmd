sh
set -u
BASE=/root/autodl-tmp/c1exe587_20261228
REPO=$BASE/repo
E=/root/autodl-tmp/exp_g3_318
echo "==STAGE587-1 ts=$(date '+%F %T')=="
mkdir -p $REPO/experiments $BASE/ctl587 $BASE/out587 "$REPO/experiments/C1确认集预注册冻结候选_鲍勃_20261227" "$REPO/experiments/C1确认集修订冻结候选_鲍勃_20261228/win587"
for d in 运行器修订候选_队393_鲍勃_20261224 运行器修订候选_队429_鲍勃_20261225 预注册修订_不遗憾_鲍勃_20261223 PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223 PR_展望06B4B_预注册_鲍勃_20261223 PR_展望06B4B_预注册_G3适配_鲍勃_20261223; do cp -a "$E/$d" "$REPO/experiments/$d" && echo "CP_OK $d"; done
echo "[pytest补位]"
PY=/root/miniconda3/bin/python3
$PY -m pip install --user pytest --quiet 2>&1 | tail -2
$PY -c "import pytest; print('pytest', pytest.__version__)" 2>&1 | tail -1
echo "==STAGE587-1_END=="
