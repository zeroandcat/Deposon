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
