import os, time, paramiko
host=os.environ["SSH_HOST"]; port=int(os.environ["SSH_PORT"]); pw=os.environ["SSH_PASS"]; tag=os.environ.get("SSH_TAG","m")
cli=paramiko.SSHClient(); cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cli.connect(host, port=port, username="root", password=pw, timeout=20, allow_agent=False, look_for_keys=False)
def run(name, cmd, timeout=120):
    si,so,se=cli.exec_command(cmd, timeout=timeout)
    out=so.read().decode(errors='replace').strip(); err=se.read().decode(errors='replace').strip(); rc=so.channel.recv_exit_status()
    print(f"--- [{name}] rc={rc}", flush=True)
    if out: print(out[:2400], flush=True)
    if err: print(f"[stderr] {err[:600]}", flush=True)
    return rc,out
ENVCHK='python3 -c "import torch,transformers,pyarrow,cryptography;print(\'torch\',torch.__version__);print(\'tf\',transformers.__version__);print(\'pa\',pyarrow.__version__);print(\'crypto\',cryptography.__version__);print(\'cuda_avail\',torch.cuda.is_available())" 2>&1 | tail -6'
print(f"===== {tag} update&upgrade 开始 {time.strftime('%H:%M:%S')} =====", flush=True)
run("pre-env验证", ENVCHK, 60)
run("disk-pre", "df -h / | tail -1", 20)
run("apt update", "export DEBIAN_FRONTEND=noninteractive; apt-get update 2>&1 | tail -4", 240)
rc,out=run("apt upgrade", "export DEBIAN_FRONTEND=noninteractive; apt-get upgrade -y -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold 2>&1 | tail -12", 560)
run("disk-post", "df -h / | tail -1", 20)
run("post-env验证", ENVCHK, 60)
run("post-gpu", "nvidia-smi -L 2>&1 | head -2", 20)
cli.close(); print(f"===== {tag} upgrade 完 {time.strftime('%H:%M:%S')} =====", flush=True)
