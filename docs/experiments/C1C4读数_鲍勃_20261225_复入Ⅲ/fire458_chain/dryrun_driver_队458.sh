#!/bin/bash
# DRYRUN 场景驱动器（本地桩·非读数）·用法 run.sh <场景名> [env 赋值...]
S=$1; shift
P=/home/z/my-project/agents/6af676c5ba1be9017e5fe8c7; D=$P/dry_chain458_非读数; X=/home/z/my-project/experiments; WD=$P/win_chain458_20261225
source $D/pins.env; [ "${KEEP:-0}" = 1 ] || rm -rf $D/run_$S; mkdir -p $D/run_$S/empty395 $D/run_$S/verdict_pass
[ -f $D/pass_fixture.exit_rc ] || { echo '{"validity_verdict":"pass"}' > $D/run_$S/verdict_pass/validity_verdict.json; echo '{"rc":0}' > $D/run_$S/verdict_pass/exit_rc.json; }
cp $D/run_$S/verdict_pass/* $D/run_$S/verdict_pass/ 2>/dev/null
env DRYRUN=1 \
  F=$D/run_$S/fire O=$D/run_$S/out C=$D/run_$S/pkg429 PKG_SRC=$D/stage458_upload/运行器修订候选_队429_鲍勃_20261225 \
  C393=$X/运行器修订候选_队393_鲍勃_20261224 C4DIR=$X/C4运行器增段_队394_鲍勃_20261225 C3DIR=$X/C3回填落地_队417_鲍勃_20261225 \
  C3_MANIFEST=$X/C3回填落地_队417_鲍勃_20261225/C3_8臂清单_回填候选_队417.json C3_RUNNER=$X/C3回填落地_队417_鲍勃_20261225/run_c417.py \
  C4_RUNNER=$X/C4运行器增段_队394_鲍勃_20261225/run_c4_confirm394.py \
  C4_VERDICT_FILE=$X/C1有效性门裁定_主控_队395验收_20261225/validity_verdict.json \
  E=$D/exp MP=$D/models/Qwen3-0.6B MS=$MS MP4=$D/models/Qwen3-4B MS4="$MS4" DD=$D \
  O395=$X/C1C4读数_鲍勃_20261225_复入 REUSE_BASIS=$WD/c2_reuse_basis_队395.sha256 FS_PY=$WD/firststep458.py W=${W:-60} "$@" \
  bash $WD/chain458.sh > $D/run_$S/driver.log 2>&1
echo "scenario=$S chain_exit_rc=$? rc_file=$(cat $D/run_$S/fire/chain458_rc.txt 2>/dev/null)"
