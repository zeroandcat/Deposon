sh
BASE=/root/autodl-tmp/c1exe587_20261228
tar czf $BASE/out587_pull.tgz -C $BASE out587
tar czf $BASE/ctl587_pull.tgz -C $BASE ctl587
sha256sum $BASE/out587_pull.tgz $BASE/ctl587_pull.tgz | cut -c1-16
ls -l $BASE/out587_pull.tgz $BASE/ctl587_pull.tgz | awk '{print $5, $9}'
