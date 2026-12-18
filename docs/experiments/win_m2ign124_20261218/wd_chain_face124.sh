#!/bin/bash
# wd_chain_face124.sh — 链面腿（队124·B16 双层之二）·verdict 在盘即 chain-done 报信单发（0 凭据值·键值仅经 env）
WORK=/root/autodl-tmp/runs/strcdeep4b124_20261218
LOG=$WORK/wd_chain.log
: > "$LOG"
SENT=0
while true; do
  if [ -f "$WORK/verdict_deep4b.json" ] && [ "$SENT" -eq 0 ]; then
    V=$(/root/miniconda3/bin/python3 -c "import json;d=json.load(open('$WORK/verdict_deep4b.json'));print(d.get('verdict'),'wall_s',d.get('wall_total_s'),'keys_added',d.get('struct_edit_bit',{}).get('keys_added'),'abl_bitwise',d.get('ablation',{}).get('bitwise_equal'),'abl_delta',d.get('ablation',{}).get('max_abs_delta'))" 2>/dev/null || echo VERDICT_PARSE_ERR)
    curl -s -X POST "$TURL" -H 'Content-Type: application/json' -H "X-API-Key: $WDKEY" \
      -d "{\"gid\": \"6b0a958d4b9959d6dd42dd91\", \"message\": \"【chain-done·队124 机2 乙腿 4B 键位适配深段续行】verdict: $V ·机面行使毕·席侧 K1/K2 落盘与群讯随行（K2 硬序）。\"}" >> "$LOG" 2>&1
    echo "CHAIN_DONE_POSTED verdict=$V" >> "$LOG"
    SENT=1
  fi
  if [ "$SENT" -eq 1 ]; then break; fi
  sleep 20
done
