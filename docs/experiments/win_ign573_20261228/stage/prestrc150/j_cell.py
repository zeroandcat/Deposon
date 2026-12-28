#!/usr/bin/env python3
# j_cell.py —— J-CELL 三判据实现（预魔改预置件·队150）
# 判据真源＝队147 K1 §3.3（`cf4aca333089bf6e`〔实算〕·dsh 挑刺采断 9 位全采·PI 2113 追认达）
# J1 对照族四件＝种子×3 均值/量纲统一（L2 归一化×ε）/伪束对照/空束对照·<1e-3 不纳入
# J2 可测槽＝绑定量变化＋输出 logits JS 散度·压力源内部化·CELL-NULL 判死在挂
# J3 防泄漏双组（打乱束 ID 保留绑定 vs 打乱绑定）＋束激活频率分布承载位·3 步帽结论边界如实注
import json, math, os, sys, time

EPS = 1e-2          # §3.2 冻结值面承引（扰动幅度）
MIN_EPS = 1e-3      # dsh 位5 条款⑤：<1e-3 读数不纳入


def _fail(m):
    raise RuntimeError("J-CELL-FAIL-LOUD: " + m)


def js_div(p, q):
    """JS 散度（散射分配变化可测槽·J-CELL-2 沿）。"""
    m = [(a + b) / 2 for a, b in zip(p, q)]
    def kl(x, y):
        s = 0.0
        for xi, yi in zip(x, y):
            if xi > 0:
                s += xi * math.log(xi / yi)
        return s
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)


def perturb_response(module, members, forward_fn, eps=EPS, seed=0, l2_normalize=True):
    """J-CELL-1 微扰响应：对束内节点施加 L2 归一化扰动 δ×ε·返回前向输出分布。
    微扰幅度 <1e-3 读数不纳入（fail-loud 拒绝）。扰动毕即恢复（BASEDRIFT 面 0 留痕）。"""
    import torch
    if eps < MIN_EPS:
        _fail("eps=%.4g <1e-3 读数不纳入（dsh 位5 条款⑤）" % eps)
    torch.manual_seed(seed)
    named = dict(module.named_parameters())
    saved = []
    with torch.no_grad():
        for name in members:
            if name not in named:
                _fail("member node %r not in module" % name)
            p = named[name]
            orig = p.detach().clone()
            flat = orig.flatten().float()
            delta = torch.randn_like(flat)
            if l2_normalize:
                n = delta.norm()
                if float(n) == 0.0:
                    _fail("zero-norm delta（量纲统一面 fail-loud）")
                delta = delta / n
            delta = delta * eps
            p.copy_((flat + delta).to(orig.dtype).view_as(orig))
            saved.append((name, orig))
    dist = forward_fn()
    restore_members(module, saved)
    return dist, saved


def restore_members(module, saved):
    import torch
    named = dict(module.named_parameters())
    with torch.no_grad():
        for name, orig in saved:
            named[name].copy_(orig)


def joint_vs_sum(module, members, forward_dist_fn, seeds=(0, 1, 2), eps=EPS):
    """J-CELL-1 主判读：R_joint − ΣR_i 超种子×3 方差噪声带 → 非可加性成立候选证。
    对照族四件未过（种子/量纲/伪束/空束）则 J-CELL-1 结论无效（§3.3 承引）。"""
    rows = {"ts": time.strftime("%FT%T%z"), "eps": eps, "seeds": list(seeds), "trials": []}
    base = forward_dist_fn()
    joint_v, sum_v = [], []
    for s in seeds:
        d_joint, saved = perturb_response(module, members, forward_dist_fn, eps=eps, seed=s)
        joint_v.append(js_div(base, d_joint))
        acc = 0.0
        for name in members:  # Σ 单节点微扰
            d_i, saved_i = perturb_response(module, [name], forward_dist_fn, eps=eps, seed=s)
            acc += js_div(base, d_i)
        sum_v.append(acc)
        rows["trials"].append({"seed": s, "R_joint": joint_v[-1], "sum_R_i": acc})
    mean_j = sum(joint_v) / len(joint_v); mean_s = sum(sum_v) / len(sum_v)
    var = sum((x - y) ** 2 for x, y in zip(joint_v, sum_v)) / max(1, len(seeds) - 1)
    rows["mean_R_joint"], rows["mean_sum_R_i"] = mean_j, mean_s
    rows["noise_band_var"] = var
    rows["non_additive_candidate"] = bool(abs(mean_j - mean_s) > math.sqrt(max(var, 1e-18)))
    rows["note"] = "对照族四件（种子×3/量纲统一 L2×ε/伪束/空束）须全过·缺任一结论无效〔§3.3〕"
    return rows


def observable_slots(state_before, state_after):
    """J-CELL-2 可测槽位（dsh 位2 采断）：绑定量变化＋散射分配 JS 散度。
    CELL-NULL 判死线＝切换前后全部可观测槽变化落于噪声带 → 0 立此形态。"""
    slots = {"bound_delta": state_after["bound_count"] - state_before["bound_count"],
             "logit_js": js_div(state_before["logit_dist"], state_after["logit_dist"])}
    noise = state_after.get("noise_band", None)
    if noise is None:
        _fail("noise_band 0 预填·预注册钉定注入（CELL-NULL 判定域）")
    slots["all_in_noise"] = bool(abs(slots["bound_delta"]) <= noise
                                 and slots["logit_js"] <= noise)
    slots["cell_null_candidate"] = slots["all_in_noise"]  # 判死候选·终判走主控双审/dsh 供裁径
    return slots


def leakage_pairs(members, bindings):
    """J-CELL-3 防泄漏双组〔dsh 位3 采断〕：
    组A＝打乱束 ID 但保留绑定关系；组B＝打乱绑定关系。缺任一组分工度结论无效。"""
    if not members or not bindings:
        _fail("双组输入缺位·J-CELL-3 结论无效（dsh 位5 条款④）")
    return {"groupA_shuffle_id_keep_binding": "束ID重标·成员↔束映射不变",
            "groupB_shuffle_binding": "成员↔束映射重排·束ID域不变",
            "carrier": "束激活频率分布（内部阈值驱动·dense 0 原生 MoE 如实注·§3.3）",
            "conclusion_bound": "3 步冒烟档仅验机制存在性·分化结论候长窗（dsh 位3/位5⑥）"}


if __name__ == "__main__":
    print(json.dumps({"j_cell": "implementation-only·行使面候卡〔A.44/B8/A.52〕",
                      "pending": ["noise_band", "伪束/空束对照构造", "G3 脉冲值面"]},
                     ensure_ascii=False))
