#!/bin/bash
# run_chain_a1.sh — A1 训练面 P-iii N=5 独立短跑链（机1·后台实验制·链末自动关机＝双保险之二·A2-a 60s 窗基准）
# 红线: 0 动已验代码原件（本目录为上传副本·指纹核后使用）·逐分时戳留痕·fail-loud·判读权 PI 0 自判
PY=/root/miniconda3/bin/python3.12
BASE=/root/autodl-tmp/a1_piii_1130
LED=$BASE/chain_ledger.log
N=5
ts(){ date '+%F %T.%3N'; }
echo "[$(ts)] CHAIN-START a1_piii N=$N pid=$$ PR=PR_R2-P3T_20261130_0403" >> $LED
$PY -c "import torch,sys,json;print(json.dumps({'python':sys.version.split()[0],'executable':sys.executable,'torch':torch.__version__,'cuda_available':torch.cuda.is_available(),'device_count':torch.cuda.device_count() if torch.cuda.is_available() else -1,'gpu':(torch.cuda.get_device_name(0) if torch.cuda.is_available() else None),'cryptography':__import__('cryptography').__version__},ensure_ascii=False))" > $BASE/env_probe.json 2>$BASE/env_probe.stderr.log
echo "[$(ts)] ENV-PROBE rc=$? ->env_probe.json" >> $LED
echo "[$(ts)] T05-RECHECK START（C5-a 随路补验·先于训练·结果留机）" >> $LED
$PY $BASE/t05_recheck.py $BASE/horizon_slot_calc_v1.py > $BASE/t05_stdout.log 2>&1
echo "[$(ts)] T05-RECHECK rc=$?" >> $LED
for i in $(seq 1 $N); do
  echo "[$(ts)] RUN-$i START deepen_r33 --arm C --smoke-steps 40（独立进程·内置 seed 0 改）" >> $LED
  $PY $BASE/deepen_r33.py --arm C --out $BASE/run_$i --smoke-steps 40 --exec-dir $BASE/mcp > $BASE/run_$i.stdout.log 2> $BASE/run_$i.stderr.log
  rc=$?
  echo "[$(ts)] RUN-$i END rc=$rc" >> $LED
  if [ $rc -ne 0 ]; then
    echo "[$(ts)] CHAIN-FAIL run=$i rc=$rc —— fail-loud 带完整读数停报·不解释性续跑·不继续余跑" >> $LED
    echo "DEEPEN-R33-FAIL code=$rc run=$i" >> $LED
    exit $rc
  fi
done
echo "[$(ts)] FLOOR-COMPUTE START（compute_floor_a1.py N=$N·材料位·判读权 PI）" >> $LED
$PY $BASE/compute_floor_a1.py $N > $BASE/floor_stdout.log 2>&1
echo "[$(ts)] FLOOR-COMPUTE rc=$?" >> $LED
echo "[$(ts)] CHAIN-DONE 训练面 N=$N 全毕·读数留机（run_1..run_$i/smoke_train.json＋floor_report.json）" >> $LED
echo "[$(ts)] 链末自动关机（双保险之二·A2-a 60s 缓冲·尾数据落盘确认）armed" >> $LED
sleep 60
echo "[$(ts)] SHUTDOWN-ISSUE chain-end insurance" >> $LED
shutdown -h now >> $LED 2>&1
rc=$?
if [ $rc -ne 0 ]; then echo "[$(ts)] SHUTDOWN-FAIL rc=$rc 关机失败不吞错（fail-loud·guard 双保险之一兜底）" >> $LED; fi
exit $rc
