import sys, time, traceback, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
torch.set_num_threads(1)
M="/root/autodl-tmp/models/Qwen3-0.6B"
tok=AutoTokenizer.from_pretrained(M)
m=AutoModelForCausalLM.from_pretrained(M, dtype=torch.bfloat16, low_cpu_mem_usage=True).eval()
msgs=[{"role":"system","content":"You are a helpful assistant."},{"role":"user","content":"Habit notes (read-only rendering):\nhabit.k03: note｜12345\n\nQuestion: what number is recorded for key \"habit.k03\"? Answer with the number only."}]
try:
    ids=tok.apply_chat_template(msgs, add_generation_prompt=True, enable_thinking=False, return_tensors="pt")
    print("ids type", type(ids).__name__, getattr(ids,'shape',None))
    t0=time.time()
    with torch.no_grad():
        out=m.generate(ids, max_new_tokens=8, do_sample=False, num_beams=1, pad_token_id=tok.eos_token_id)
    print("gen_s", round(time.time()-t0,2), repr(tok.decode(out[0, ids.shape[1]:], skip_special_tokens=True)))
except Exception:
    traceback.print_exc()
