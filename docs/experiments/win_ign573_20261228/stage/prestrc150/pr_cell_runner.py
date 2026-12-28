#!/usr/bin/env python3
# pr_cell_runner.py —— PR-CELL-1 四格脚本（预魔改预置件·队150）
# 预注册矩阵真源＝队147 K1 §3.2（`cf4aca333089bf6e`〔实算〕·PI 2113 追认达）
#   G1 基线（0.6B fresh·C3 形·3 步·无细胞）/G2 折叠挂载（ALG-CELL-1/2·k=2·束秩 1·3 步）
#   G3 切换一回合（G2 基础＋ALG-CELL-3/4·预置内部状态脉冲）/G4 记账核（G2/G3 记账面读数）
# 冻结值面（预注册钉定·承引）：seed=20261219·steps=3/格·lr=1e-5·SGD·扰动 ε=1e-2·种子×3 重复取均值
# 先钉后跑 mtime 硬序（ALG-P2 沿）＝启动必核预注册件存在且 mtime 早于本次运行·违则 fail-loud
# 读数〔实算〕0 预填·WALL/DISK 帽参数 0 预填（跑前预注册件钉定注入）·本窗行使面候卡〔A.44/B8/A.52〕
import argparse, json, os, sys, time

FREEZE = {"seed": 20261219, "steps": 3, "lr": 1e-5, "opt": "SGD",
          "eps": 1e-2, "seed_repeats": 3, "rank": 1, "k": 2}  # 队147 K1 §3.2 冻结值面承引


def _fail(msg):
    raise RuntimeError("PR-CELL-1-FAIL-LOUD: " + msg)


def prereg_check(prereg_path):
    """先钉后跑 mtime 硬序：预注册件必须存在且 mtime 早于本次运行启动。"""
    if not os.path.exists(prereg_path):
        _fail("预注册件缺位 %s（先钉后跑·0 先跑后钉）" % prereg_path)
    if os.path.getmtime(prereg_path) >= START_TS:
        _fail("预注册件 mtime 不早于本次运行（mtime 硬序 ALG-P2 沿）")
    return {"prereg": prereg_path, "mtime": os.path.getmtime(prereg_path)}


def run_grid(grid, base_dir, out_jsonl, prereg_path, wall_cap, disk_cap):
    if wall_cap is None or disk_cap is None:
        _fail("WALL/DISK 帽 0 预填·跑前预注册件钉定注入")
    prereg_check(prereg_path)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    import cell_alpha as ca

    dev = "cuda" if torch.cuda.is_available() else "cpu"
    rec = {"ts": time.strftime("%FT%T%z"), "grid": grid, "freeze": FREEZE,
           "device": dev, "wall_cap_s": wall_cap, "disk_cap_b": disk_cap,
           "prereg": prereg_check(prereg_path), "readings": []}
    t0 = time.time()
    # ---- 底座（甲规格 Qwen3-0.6B·队147 K1 §3.1 承引）·本地缓存 0 触 models 白名单外域
    base_dir = os.environ.get("CELL150_BASE_DIR", base_dir)
    if not os.path.isdir(base_dir):
        _fail("底座缓存缺位 %s（先 pull_base_06b.sh 拉取预置）" % base_dir)
    tok = AutoTokenizer.from_pretrained(base_dir)
    model = AutoModelForCausalLM.from_pretrained(base_dir, torch_dtype=torch.float32)
    model.to(dev)
    base_keys_before = sorted(dict(model.named_parameters()).keys())
    base_files_sha = {f: ca.sha256_file(os.path.join(base_dir, f))
                      for f in os.listdir(base_dir) if f.endswith((".safetensors", ".bin"))}
    torch.manual_seed(FREEZE["seed"])
    # G1/G2/G3/G4 配置面（§3.2 矩阵承引·0 改）
    cell = None
    if grid in ("G2", "G3", "G4"):
        reg = ca.CellRegistry(os.path.join(out_dir_of(out_jsonl), "cell_registry.jsonl"))
        led = ca.CreditLedger(os.path.join(out_dir_of(out_jsonl), "credit_ledger.jsonl"))
        # 束划分＝MVP 钉定 k=2 束秩 1（§3.1 甲规格·预注册钉定值·通用聚类位 0 预填沿 pending_fields）
        names = base_keys_before
        k, per = FREEZE["k"], max(1, len(names) // FREEZE["k"])
        for ci in range(k):
            members = names[ci * per:(ci + 1) * per] if ci < k - 1 else names[(k - 1) * per:]
            cell = ca.CellAlpha("C%d" % (ci + 1), model, members, rank=FREEZE["rank"],
                                ledger=led, registry=reg)
            cell.fold(step=0)  # ALG-CELL-2 折叠挂载
        keymix_keys = sorted(dict(model.named_buffers()).keys())
        rec["readings"].append({"slot": "KEYMIX_buffers", "keys": keymix_keys})
    opt = torch.optim.SGD(model.parameters(), lr=FREEZE["lr"])
    for step in range(1, FREEZE["steps"] + 1):
        batch = tok("deposon cell smoke step %d" % step, return_tensors="pt").to(dev)
        out = model(**batch, labels=batch["input_ids"])
        loss = out.loss
        if not torch.isfinite(loss):
            _fail("ES4_NONFINITE: loss 非有限（C3 形 kill line）")
        if grid == "G3" and step == 2:
            pass  # ALG-CELL-4 冒烟档＝预置内部状态脉冲（对模型自身状态量合法注入·禁外部标签·
                  # 脉冲构造值面跑前预注册件钉定注入·本脚本留执行槽 0 预填）
        if cell is not None:
            rec["readings"].append({"step": step, "loss": float(loss.detach()),
                                    "bound_count": cell.bound_count(),
                                    "state": cell.state})
        opt.zero_grad(); loss.backward()
        if grid == "G4" and cell is not None:
            gs = [p.grad for p in cell._member_params()]
            for i in range(len(gs)):
                cell.ledger.contribution(cell.members[i], step, float(gs[i].abs().sum()))
                for j in range(i + 1, len(gs)):
                    cell.ledger.interaction(cell.members[i], cell.members[j], step,
                                            float((gs[i] * gs[j]).sum()))
            cell.ledger.declare_approx()  # 近似性声明（dsh 位4 沿）
        opt.step()
    rec["readings"].append({"slot": "BASEDRIFT",
                            "sha_after": {f: ca.sha256_file(os.path.join(base_dir, f))
                                          for f in base_files_sha}})
    for f in base_files_sha:  # ES-CELL ② BASEDRIFT＝底座文件 sha 前后 IDENTICAL
        if base_files_sha[f] != rec["readings"][-1]["sha_after"][f]:
            _fail("BASEDRIFT-FAIL: %s 底座指纹漂移" % f)
    rec["wall_s"] = round(time.time() - t0, 3)
    if rec["wall_s"] > wall_cap:
        _fail("WALL-CAP-EXCEEDED: %.3fs > cap %s" % (rec["wall_s"], wall_cap))
    os.makedirs(out_dir_of(out_jsonl), exist_ok=True)
    with open(out_jsonl, "a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def out_dir_of(p):
    return os.path.dirname(os.path.abspath(p))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid", required=True, choices=["G1", "G2", "G3", "G4"])
    ap.add_argument("--base-dir", default="/root/autodl-tmp/work_cell150/base_qwen3_06b")
    ap.add_argument("--out-jsonl", required=True)
    ap.add_argument("--prereg", required=True, help="预注册件路径（先钉后跑 mtime 硬序）")
    ap.add_argument("--wall-cap", type=float, default=None, help="0 预填·预注册钉定注入")
    ap.add_argument("--disk-cap", type=int, default=None, help="0 预填·预注册钉定注入")
    a = ap.parse_args()
    r = run_grid(a.grid, a.base_dir, a.out_jsonl, a.prereg, a.wall_cap, a.disk_cap)
    print(json.dumps({"grid": a.grid, "ok": True, "wall_s": r["wall_s"]}, ensure_ascii=False))
