#!/bin/bash
# wd_chain_face127.sh — 链面腿（队127·B16 双层之二）·终态守候制（修队124 早发缺陷：行使器进程退出且 verdict 在盘才单发 chain-done·0 凭据值·键值仅经 env）
WORK=/root/autodl-tmp/runs/strccomp127_20261218
LOG=$WORK/wd_chain127.log
: > "$LOG"
SENT=0
while true; do
  if [ "$SENT" -eq 0 ] && [ -f "$WORK/verdict_comp.json" ]; then
    PE=$(pgrep -fc "strc_edit_comp_v1.py" 2>/dev/null || echo 0)
    if [ "$PE" -eq 0 ]; then
      V=$(/root/miniconda3/bin/python3 -c "import json;d=json.load(open('$WORK/verdict_comp.json'));print(d.get('verdict'),'wall_s',d.get('wall_total_s'),'keys_added',d.get('struct_edit_bit',{}).get('keys_added'),'pairA_bitwise',d.get('ablation_pair_A',{}).get('bitwise_equal'),'pairB_bitwise',d.get('ablation_pair_B',{}).get('bitwise_equal'),'det_fail',d.get('det_fail_flag'))" 2>/dev/null || echo VERDICT_PARSE_ERR)
      curl -s -X POST "$TURL" -H 'Content-Type: application/json' -H "X-API-Key: $WDKEY" \
        -d "{\"gid\": \"6b0a958d4b9959d6dd42dd91\", \"message\": \"【chain-done·队127 机1 元器件级魔改part2】verdict: $V ·机面行使毕（终态守候制）·席侧 K1/K2 落盘与群讯随行（K2 硬序）。\"}" >> "$LOG" 2>&1
      echo "CHAIN_DONE_POSTED_FINAL_GATE verdict=$V" >> "$LOG"
      SENT=1
    fi
  fi
  if [ "$SENT" -eq 1 ]; then break; fi
  sleep 20
done
