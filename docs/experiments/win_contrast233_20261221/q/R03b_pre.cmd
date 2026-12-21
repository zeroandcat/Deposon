sh
D=/root/autodl-tmp/contrast233_20261221
date '+%F %T'
sha256sum $D/run_pr_contrast236.py $D/base/run_pr_cell181.py $D/profile233.json /root/autodl-tmp/work_cell181/prereg/预注册_PR_CONTRAST_ARM_定稿_队236_20261221.md | cut -c1-16,65-
H=/root/autodl-tmp/work_contrast198; mkdir -p $H && ls -la $H
R=/root/autodl-tmp/runs
. /root/autodl-tmp/premod172/env_premod172.sh 2>/dev/null
python3 - <<'PY'
import json,os,subprocess,time
R="/root/autodl-tmp/runs"; names=["fuse_breaker_v44","local_monitor_v1","watchdog2_v1","gpu_idle_gate_v1"]
ps=subprocess.run(["ps","-eo","args"],capture_output=True,text=True).stdout
legs={n:(n+".sh" in ps) for n in names}
armed=os.path.exists(R+"/fuse/GPU_IDLE_GATE_ARMED.flag")
log=open(R+"/fuse/gpu_idle_gate.log").read().splitlines()[-1]
ok=all(legs.values()) and armed and "armed=yes" in log and "action=shutdown" in log
rec={"ok":bool(ok),"ts":time.strftime("%F %T"),"legs_local":legs,"gate_armed_flag":armed,"gate_last_log":log[:260],
     "face_legs":{"machine_face":"NOT_MOUNTED","chain_face":"NOT_MOUNTED","note":"报信双面腿未挂·沿队224 K1 §四.2 形制如实列"},
     "basis":"ps 实探四层进程＋ARMED.flag＋gate 日志末行实读生成·0 伪造"}
json.dump(rec,open("/root/autodl-tmp/work_contrast198/watchdog_verify.json","w"),ensure_ascii=False,indent=1)
print("VERIFY_OK" if ok else "VERIFY_FAIL", legs, armed)
PY
cat $H/watchdog_verify.json | head -12
. /root/autodl-tmp/premod172/env_premod172.sh 2>/dev/null
cat > $D/preflight233.py <<'PY'
import os,sys,time,json
os.environ["HF_HUB_OFFLINE"]="1"; os.environ["TRANSFORMERS_OFFLINE"]="1"
import torch
t=time.time()
B="/root/autodl-tmp/work_cell150/base_qwen3_06b"; P="/root/autodl-tmp/work_cell150/prestrc150"; M="/root/autodl-tmp/work_cell152"
sys.path.insert(0,P); sys.path.insert(0,M)
from transformers import AutoTokenizer, AutoModelForCausalLM
tok=AutoTokenizer.from_pretrained(B,local_files_only=True)
print("tok ok vocab",len(tok))
m=AutoModelForCausalLM.from_pretrained(B,torch_dtype=torch.float32,local_files_only=True).to("cuda").eval()
L=dict(m.named_modules())["model.layers.%d.mlp.down_proj"%(m.config.num_hidden_layers-1)]
print("cuda",torch.cuda.is_available(),"dev",next(m.parameters()).device,"lin_shape",tuple(L.weight.shape),"layers",m.config.num_hidden_layers,"tf32",torch.backends.cuda.matmul.allow_tf32)
import cell_alpha as ca, run_mvp152 as m152
print("imports ok ca/m152")
import scipy; print("scipy",scipy.__version__)
x=torch.randint(0,100000,(1,8),device="cuda"); t2=time.time()
with torch.no_grad(): o=m(x)
print("fwd ok %.2fs"%(time.time()-t2),"logits",tuple(o.logits.shape),"peak_MiB",torch.cuda.max_memory_allocated()>>20)
print("PREFLIGHT_OK wall=%.1fs"%(time.time()-t))
PY
python3 $D/preflight233.py 2>&1 | tail -12; echo PREFLIGHT_RC=$?
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
cat /sys/fs/cgroup/memory.events 2>/dev/null | grep oom_kill
