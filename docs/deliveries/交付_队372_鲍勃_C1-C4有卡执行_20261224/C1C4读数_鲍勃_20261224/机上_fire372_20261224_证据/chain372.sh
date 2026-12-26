#!/bin/bash
# 队372 一次性后台点火链〔A.60〕：S0 不读冒烟 → C1 → C2 六段（0 运行中硬帽〔A.59〕·首败即停 fail-loud·0 重试）
F=/root/autodl-tmp/fire372_20261224
O=/root/autodl-tmp/c1c4out_372
E=/root/autodl-tmp/exp_g3_318/预注册修订_不遗憾_鲍勃_20261223
PY=/root/miniconda3/bin/python3
MP=/root/autodl-tmp/models/Qwen3-0.6B
MS=f47f71177f32bcd1
DD=/root/autodl-tmp/exp_g3_318/PR_展望06B4B_预注册_G3适配A8对位_鲍勃_20261223/g3data319
mkdir -p "$O"
L="$F/chain_log.txt"
log(){ echo "$(date '+%F %T') $*" >> "$L"; }
smi(){ nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; }
avail(){ df -B1 /root/autodl-tmp | tail -1 | awk '{print $4}'; }
gate(){ # GPU 0 他进程 + 盘面门 Avail−预计写入(4 GiB) ≥2 GiB
  local u a; u=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1); a=$(avail)
  if [ "$u" -ge 1024 ]; then log "GATE_FAIL gpu_used_MiB=$u"; return 1; fi
  if [ $((a - 4294967296)) -lt 2147483648 ]; then log "GATE_FAIL avail=$a"; return 1; fi
  log "GATE_OK gpu_used_MiB=$u avail_B=$a"; return 0; }
run_item(){ # name cwd cmdfile...
  local n=$1 c=$2; shift 2
  gate || { echo 9 > "$F/${n}_rc.txt"; return 9; }
  log "PRE_SMI $n $(smi)"; sleep 1; log "PRE_SMI $n $(smi)"; sleep 1; log "PRE_SMI $n $(smi)"
  log "IGN $n"
  ( cd "$c" && "$@" ) > "$F/${n}_stdout.log" 2>&1 < /dev/null
  local rc=$?; echo $rc > "$F/${n}_rc.txt"
  log "EXIT $n rc=$rc POST_SMI $(smi)"; sleep 2; log "POST_SMI $n $(smi)"
  return $rc; }
body(){
log "CHAIN_START pid=$!"
# S0 不读冒烟（模型 cuda 载入＋单次前向计时·0 读数落盘）
gate || { log "CHAIN_ABORT gate"; return 9; }
T0=$(date +%s.%N)
$PY - <<'PYEOF' > "$F/s0_smoke.log" 2>&1
import time,torch
from transformers import AutoModelForCausalLM,AutoTokenizer
t=time.time();tok=AutoTokenizer.from_pretrained('/root/autodl-tmp/models/Qwen3-0.6B')
m=AutoModelForCausalLM.from_pretrained('/root/autodl-tmp/models/Qwen3-0.6B',torch_dtype=torch.bfloat16).to('cuda').eval()
print('load_s',round(time.time()-t,3),'NL',m.config.num_hidden_layers,'peak_MiB',torch.cuda.max_memory_allocated()/2**20)
for i in range(3):
    ids=tok('carrier rows bind here',return_tensors='pt').input_ids.to('cuda');torch.cuda.synchronize();t=time.time()
    with torch.no_grad(): m(ids)
    torch.cuda.synchronize();print('fwd_s',i,round(time.time()-t,4),'n_tokens',ids.shape[1])
PYEOF
S0=$?; echo $S0 > "$F/s0_rc.txt"; log "S0 rc=$S0 wall=$(echo "$(date +%s.%N) - $T0" | bc)"
[ $S0 -eq 0 ] || { log "CHAIN_STOP s0"; return 9; }
# C1
run_item c1 "$E/生效收口_队378_20261224" $PY run_c1_validity378.py --backend cuda --out "$O/c1" --model-path $MP --model-sha16 $MS --data-dir $DD
RC=$?; log "C1 rc=$RC"
[ $RC -eq 0 ] || { log "CHAIN_STOP c1"; return 9; }
# C2 六段（3 臂×2 档）
for arm in all_ones noisy_step b4_carrier_rand; do for tier in 30 100; do
  n="c2_${arm}_S${tier}"
  run_item $n "$E/C2增段_b4_队379_20261224" $PY run_c2_cross379.py --backend cuda --arm $arm --tier $tier --out "$O/c2/${arm}_S${tier}" --model-path $MP --model-sha16 $MS --data-dir $DD
  RC=$?; log "$n rc=$RC"
  [ $RC -eq 0 ] || { log "CHAIN_STOP $n"; break 2; }
done; done
  return 0
}
body; CR=$?
log "CHAIN_END chain_rc=$CR"
# 链毕最大空转窗口 W=1,800 s〔A.60③〕后自动关机〔B.2〕·HOLD 文件在位即不关机
for i in $(seq 1 180); do [ -e "$F/HOLD" ] && { log "SHUTDOWN_HOLD file present"; exit 0; }; sleep 10; done
[ -e "$F/HOLD" ] && { log "SHUTDOWN_HOLD file present"; exit 0; }
log "PRE_SHUTDOWN"; sync; echo "$(date '+%F %T')" > "$F/shutdown_ts.txt"; sync
bash /usr/bin/shutdown
