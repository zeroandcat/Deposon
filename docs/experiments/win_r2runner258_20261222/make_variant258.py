# -*- coding: utf-8 -*-
"""make_variant258.py — 队258 A.28 第 2 轮运行器变体生成（鲍勃·第 361 例·纯案头）
底本＝experiments/点火包_补实验n20_鲍勃_20261221/runners/run_pr_cell212_n20.py（419cfd61e7d1fe9d·原件 0 改）
产物＝experiments/PR_CELL_r2_runner_鲍勃_20261222/run_pr_cell_r2_258.py（独立新件）＋ run_pr_cell_r2_258_vs_n20.diff
每处改动＝锚点精确匹配（count==1 否则 fail-loud）·逐处标 [队258 R2-x]·对位修订件 R2-1…R2-10／§五.5。
判据阈值四项与 J-CELL-1 原文 0 改；第 2 轮读数与结论 0 预写。
"""
import hashlib, os, sys
SRC = "/home/z/my-project/experiments/点火包_补实验n20_鲍勃_20261221/runners/run_pr_cell212_n20.py"
PKG = "/home/z/my-project/experiments/PR_CELL_r2_runner_鲍勃_20261222"
DST = os.path.join(PKG, "run_pr_cell_r2_258.py")
assert hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16] == "419cfd61e7d1fe9d", "底本指纹不符"
src = open(SRC, encoding="utf-8").read()
E = []   # (anchor, replacement, 标注)
def rep(a, b, tag): E.append((a, b, tag))

# ---- 卷首 ----
rep('"""run_pr_cell212_n20.py — 队212 PR-CELL「n=20 扩充」变体（鲍勃-实验分析师·第 272 例）\n',
    '"""run_pr_cell_r2_258.py — 队258 PR-CELL「A.28 第 2 轮」运行器（鲍勃-实验分析师·第 361 例·纯案头落码）\n'
    '  [队258] 底本＝experiments/点火包_补实验n20_鲍勃_20261221/runners/run_pr_cell212_n20.py（419cfd61e7d1fe9d·原件 0 改）·本件＝独立新件·改动逐处标 [队258 R2-x]。\n'
    '  钉定件＝experiments/PR_CELL对照系臂_预注册修订_鲍勃_20261220/预注册_PR_CELL_第2轮修订_队255_20261222.md（d41ddd50df20c812/183·主控验收达 b7da989a82c14d63）。\n'
    '  R2-1 步缓冲初值噪声按 seed（σ_init=1e-2·配对两臂同一预生成噪声张量·carrier 仍＝成员行均值）｜R2-2 SEEDS2 n=40｜R2-3 固定探针 u0＋逐 seed 探针登记面\n'
    '  R2-4 S=30 主档＋S=100 延展（A4@S=100＝登记面）＋冒烟锚 S=3（MVP-V1 包布局子进程）｜R2-5 J-CELL-1 机械块（非中心 t 反演·两档上界取 max·出口三态）\n'
    '  R2-6 tau_num_decomposition＋fp64 全链对照登记面＋R-PS3 复测记录（numpy 孪生 fp32 因子修→fp64）｜R2-7 出口件增列｜R2-8 cgroup 内存比例化资源闸\n'
    '  R2-9 余量门 6,000 s＋降项序跑前钉｜R2-10 paired() 新键 d_eff／t_paired（旧键 d_paired 保留）·(a) 判定以 d_eff 为准｜§五.5 训练方差注入直证核（digest 互异／量级核／同 seed 重跑一致＝fail-loud）。\n'
    '  判据阈值四项与 J-CELL-1 原文 0 改；第 2 轮读数与结论 0 预写；值面以修订件为准·定谳归主控〔A.45〕。\n'
    '  ---- 以下为队212/队175 原注（承引·0 改） ----\n'
    '  原注首行：run_pr_cell212_n20.py — 队212 PR-CELL「n=20 扩充」变体（鲍勃-实验分析师·第 272 例）\n', "卷首")

# ---- 路径/常量 ----
rep('HERE = "/root/autodl-tmp/fire212_20261221"', 'HERE = "/root/autodl-tmp/fire258_r2_20261222"   # [队258 R2-9] 全新空目录（v2 §三.1 在档读数保护·fire212/work_cell 0 触）', "HERE")
rep('SEEDS = [20261219 + k * 1009 for k in range(20)]\n',
    'SEEDS = [20261222 + k * 1009 for k in range(40)]   # [队258 R2-2] SEEDS2 n=40（首 20261222／末 20300573·与第 1 轮 seeds 0 重合）\n'
    'SIGMA_INIT = 1.0e-2   # [队258 R2-1] 步缓冲初值噪声 σ_init（修订件钉定设计值）\n'
    'PRCELL_PREREG_NAME_PIN = "预注册_PR_CELL_第2轮修订_队255_20261222.md"; PRCELL_PREREG_SHA16_PIN = "d41ddd50df20c812"   # [队258 R2-10] 判据源钉定\n'
    'MIN_REMAIN_S_PROD = 6000   # [队258 R2-9] 点火余量门＝wall 上限 5,400 s＋600 s\n'
    'DOWNGRADE_ORDER = ["①冒烟锚（不入判读）", "②fp64 全链对照与 τ_num 分解（登记面）", "③逐 seed 探针登记面", "④NL 逐 seed 面", "⑤S=100 延展（此时 J-CELL-1 只能出「受限说明」·0 判死）"]   # [队258 R2-9] 跑前钉\n'
    'DOWNGRADE_CORE = "不可降核心＝主档 S=30 的 J1′＋J_CELL_1 机械块＋A3＋R-PS 判点"\n', "SEEDS2")
rep('EXPECTED_PINS = {"prereg_md": "0403b8a7e2dbcec6", "model.safetensors": "f47f71177f32bcd1"}',
    'EXPECTED_PINS = {"prereg_md": PRCELL_PREREG_SHA16_PIN, "model.safetensors": "f47f71177f32bcd1"}   # [队258 R2-10] 判据源指纹缺省＝修订件', "PINS")
rep('_PREREG_NAME = PROFILE.get("prereg_md_name") or os.environ.get("PRCELL_PREREG_NAME") or "鲍勃_PR_CELL正式环预注册_20261220.md"',
    '_PREREG_NAME = PROFILE.get("prereg_md_name") or os.environ.get("PRCELL_PREREG_NAME") or PRCELL_PREREG_NAME_PIN   # [队258 R2-10]', "PREREG_NAME")
rep('if os.environ.get("PRCELL_PREREG_SHA16"): EXPECTED_PINS["prereg_md"] = os.environ["PRCELL_PREREG_SHA16"]\n',
    'if os.environ.get("PRCELL_PREREG_SHA16"): EXPECTED_PINS["prereg_md"] = os.environ["PRCELL_PREREG_SHA16"]\n'
    'if not DRY and (_PREREG_NAME != PRCELL_PREREG_NAME_PIN or EXPECTED_PINS["prereg_md"] != PRCELL_PREREG_SHA16_PIN):   # [队258 R2-10] 生产径判据源 0 许临场换件\n'
    '    raise RuntimeError("[fail-loud] [队258 R2-10] 生产径判据源须钉定修订件（%s·%s）·现=%s·%s" % (PRCELL_PREREG_NAME_PIN, PRCELL_PREREG_SHA16_PIN, _PREREG_NAME, EXPECTED_PINS["prereg_md"]))\n', "PREREG_GUARD")
rep('OPEN_WINDOW_CAP_S, MIN_REMAIN_S = 7200, PROFILE.get("min_remain_s", 600)', 'OPEN_WINDOW_CAP_S, MIN_REMAIN_S = 7200, PROFILE.get("min_remain_s", MIN_REMAIN_S_PROD)   # [队258 R2-9] 余量门 6,000 s（干跑 profile 可降）', "MIN_REMAIN")
rep('len(SEEDS) != PROFILE.get("n_seeds", 20)', 'len(SEEDS) != PROFILE.get("n_seeds", 40)', "N40")

# ---- 资源闸 ----
rep('def budget_check(tag):\n',
    'def mem_gate():   # [队258 R2-8] 主机内存峰 ≤ cgroup memory.max×90%（比例化·跑前读入 run_summary）\n'
    '    lim = MEM_LIMIT[0]\n'
    '    if lim is None: return {"applicable": False, "peak_b": None, "limit_b": None}\n'
    '    peak = None\n'
    '    try:\n'
    '        v = int(open("/sys/fs/cgroup/memory.peak").read().strip())\n'
    '        if v > 0: peak = v; PEAK_SRC.add("cgroup_v2.memory.peak")\n'
    '    except Exception: pass\n'
    '    rss = peak_rss(); peak = rss if peak is None else max(peak, rss)\n'
    '    MEM_PEAK[0] = peak\n'
    '    if peak > 0.9 * lim: fail("预算闸·资源闸 [队258 R2-8] 主机内存峰 %.3f GiB＞memory.max×90%%=%.3f GiB@%s（src=%s·受阻存档）" % (peak / 2**30, 0.9 * lim / 2**30, MEM_LIMIT[2], sorted(PEAK_SRC)))\n'
    '    return {"applicable": True, "peak_b": peak, "limit_b": lim, "ratio": peak / lim}\n'
    'def peak_rss():   # /proc/self/status VmHWM（进程级峰·模型在本进程内＝主体）\n'
    '    try:\n'
    '        for l in open("/proc/self/status"):\n'
    '            if l.startswith("VmHWM:"): return int(l.split()[1]) * 1024\n'
    '    except Exception: pass\n'
    '    return 0\n'
    'def read_mem_limit():   # cgroup v2 memory.max → "max"/缺位时退 /proc/meminfo MemTotal（来源登记）\n'
    '    try:\n'
    '        v = open("/sys/fs/cgroup/memory.max").read().strip()\n'
    '        if v != "max": return int(v), "cgroup_v2.memory.max"\n'
    '    except Exception: pass\n'
    '    try:\n'
    '        v = open("/sys/fs/cgroup/memory/memory.limit_in_bytes").read().strip()\n'
    '        if v not in ("max", "9223372036854771712"): return int(v), "cgroup_v1.memory.limit_in_bytes"\n'
    '    except Exception: pass\n'
    '    try:\n'
    '        for l in open("/proc/meminfo"):\n'
    '            if l.startswith("MemTotal:"): return int(l.split()[1]) * 1024, "MemTotal(cgroup memory.max=max/缺位)"\n'
    '    except Exception: pass\n'
    '    return None, None\n'
    'MEM_LIMIT = [None, None, None]; MEM_PEAK = [0]; PEAK_SRC = set()\n'
    'MEM_LIMIT[0], MEM_LIMIT[2] = read_mem_limit()\n'
    'if MEM_LIMIT[0] is None and not DRY: fail("资源闸 [队258 R2-8]：cgroup memory.max 与 MemTotal 均不可读·闸无法评估·0 点火")\n'
    'def budget_check(tag):\n    mem_gate()\n', "MEMGATE")

# ---- 出口件 ----
rep('"numerics_tau_per_seed.json", "nl_readings_per_seed.json", "nl_greedy_outputs_per_seed.json"]   # [队212] 逐 seed 出口件 3 项',
    '"numerics_tau_per_seed.json", "nl_readings_per_seed.json", "nl_greedy_outputs_per_seed.json",\n'
    '              "tau_num_decomposition.json", "seed_training_variance.json", "smoke_anchor_s3.json"]   # [队212] 逐 seed 出口件 3 项＋[队258 R2-7] 增列 3 项（J_CELL_1／J1_prime_per_seed_probe＝stats.json 键块）', "EXIT_FILES")
rep('"pin_conservation_log.json", "budget_log.json", "data_split.json", "run_log.txt", "stats.json", "a55 pt x2", "watchdog_verify_record.json（§六 挂装核验记录·跑前硬门〔队175 F9〕）"]}',
    '"pin_conservation_log.json", "budget_log.json", "data_split.json", "run_log.txt", "stats.json", "a55 pt x2", "watchdog_verify_record.json（§六 挂装核验记录·跑前硬门〔队175 F9〕）",\n'
    '                           "tau_num_decomposition.json", "seed_training_variance.json", "smoke_anchor_s3.json", "stats.json 键块 J_CELL_1／J1_prime_per_seed_probe（[队258 R2-7]）"]}', "OUTPUTS")

# ---- 确定性块 ----
rep('except Exception as e:\n    torch.use_deterministic_algorithms(True, warn_only=True); det_mode = "warn_only(" + type(e).__name__ + ")"\nlog("det_mode", det_mode)\n',
    'except Exception as e:\n'
    '    if not DRY: fail("[队258 R2-1] 确定性 strict 不支持（%s: %s）→fail-loud 0 续跑" % (type(e).__name__, e))\n'
    '    torch.use_deterministic_algorithms(True, warn_only=True); det_mode = "warn_only(" + type(e).__name__ + ")"; log("det_mode", det_mode, "｜干跑档降级登记·生产径＝fail-loud")\n', "DET")

# ---- R2-1 噪声注入 ----
rep('def train_arm(kind, seed, steps):\n',
    '_NOISE_CACHE = {}   # [队258 R2-1] 按 seed 一次生成并缓存·A1／A8 同 seed 取同一张量对象（0 依赖各臂抽样次序）\n'
    'def step_noise(seed):\n'
    '    if seed not in _NOISE_CACHE:\n'
    '        _NOISE_CACHE[seed] = torch.randn(2, 4, generator=torch.Generator(device="cpu").manual_seed(seed), dtype=torch.float64)   # fp64 正态·[束,成员]\n'
    '    return _NOISE_CACHE[seed]\n'
    'NOISE_OBJ_SEEN = {"A1": {}, "A8": {}}\n'
    'def inject_step_noise(h, kind, seed, cids):   # [队258 R2-1] s_init = 1 + σ_init·g（仅 step·carrier 0 触＝成员行均值）\n'
    '    g = step_noise(seed)\n'
    '    with torch.no_grad():\n'
    '        for j, cid in enumerate(cids): h.cells[cid]["step"].copy_((1.0 + SIGMA_INIT * g[j]).to(h.cells[cid]["step"].dtype).to(h.cells[cid]["step"].device))\n'
    '    NOISE_OBJ_SEEN[kind][seed] = id(g)\n'
    'def train_tensor_digest(st):   # [队258 §五.5] 训练张量＝step 全 8 值＋carrier 逐成员行全 8 行（0 含未训练底座行）·终态转 fp64 后 sha16\n'
    '    ks = sorted(st[0], key=int); step8 = torch.cat([st[0][k] for k in ks]).double().cpu(); car8 = torch.cat([st[1][k][None].expand(4, -1) for k in ks]).double().cpu()\n'
    '    return hashlib.sha256(step8.numpy().tobytes() + car8.numpy().tobytes()).hexdigest()[:16]\n'
    'def train_arm(kind, seed, steps):\n', "NOISE_DEF")
rep('        h.register_cell(cids[0], 0, 3); h.register_cell(cids[1], 4, 7); h.fold(); params = h.trainable()\n',
    '        h.register_cell(cids[0], 0, 3); h.register_cell(cids[1], 4, 7); inject_step_noise(h, kind, seed, cids); h.fold(); params = h.trainable()   # [队258 R2-1] 训练开始前步缓冲初值噪声（A0 无 step buffer·不适用）\n', "NOISE_CALL")
rep('def uvec(seed): return torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(seed + 7))\n',
    'def uvec(seed): return torch.randn(8, generator=torch.Generator(device="cpu").manual_seed(seed + 7))\n'
    'U0 = uvec(SEEDS[0])   # [队258 R2-3] 固定探针 u0＝uvec(SEEDS2[0])（主判据 D 读数统一取·全 seed 同一 u）\n'
    'RNG_REGISTRY = {"seed 注入点": ["步缓冲噪声 torch.Generator(cpu).manual_seed(seed)·randn(2,4) fp64 [队258 R2-1]", "探针 uvec(seed+7)（主判据固定 u0＝uvec(SEEDS2[0])·登记面逐 seed）", "A4 Generator(SEEDS2[0]+11)（R2-3 同取 u0 派生）", "A3 random.Random(seed+99)"], "全局 RNG": "torch.manual_seed(seed)／cuda.manual_seed_all(seed) 调用保留·训练路径 0 消费全局 RNG（model.eval 无 dropout·SGD 无动量·单批定长）"}\n', "U0")

# ---- 主循环 ----
rep('    a1 = assign_default(); u = uvec(seed); c0 = CACHE["dev0"]\n', '    a1 = assign_default(); u = U0; u_ps = uvec(seed); c0 = CACHE["dev0"]   # [队258 R2-3] 主判据固定 u0；u_ps＝逐 seed 探针登记面\n', "MAIN_U")
rep('    gen = torch.Generator(device="cpu").manual_seed(seed + 11)\n    delta = EPS * F.normalize(torch.randn(8, int(LIN.weight.shape[1]), generator=gen, dtype=torch.float64), dim=1).to(dev)',
    '    gen = torch.Generator(device="cpu").manual_seed(SEEDS[0] + 11)   # [队258 R2-3] A4 伪束 δ 同取 Generator(SEEDS2[0]+11)（与 S/训练态无关·全 seed 同值）\n'
    '    delta = EPS * F.normalize(torch.randn(8, int(LIN.weight.shape[1]), generator=gen, dtype=torch.float64), dim=1).to(dev)\n'
    '    gen_ps = torch.Generator(device="cpu").manual_seed(seed + 11); delta_ps = EPS * F.normalize(torch.randn(8, int(LIN.weight.shape[1]), generator=gen_ps, dtype=torch.float64), dim=1).to(dev)   # [队258 R2-3] 登记面（第 1 轮径）', "A4")
rep('    D_pseudo = rj - ri; ref_pseudo = float(ri)\n',
    '    D_pseudo = rj - ri; ref_pseudo = float(ri)\n'
    '    rj_ps = float(js64(dist(logits_last((Wbase_top + delta_ps)[None], c0)[0]), d_base))\n'
    '    ri_ps = sum(float(js64(dist(logits_last((Wbase_top + torch.cat([delta_ps[:i], torch.zeros(1, int(LIN.weight.shape[1]), dtype=torch.float64, device=dev), delta_ps[i + 1:]]))[None], c0)[0]), d_base)) for i in range(8))\n'
    '    D_pseudo_ps = rj_ps - ri_ps\n', "A4_PS")
rep('    ce8 = [ce_top(W_sh, kk)[0] for kk in ("dev0", "dev6", "dev7")]\n',
    '    D_true_ps = D_model(st1[0], st1[1], a1, u_ps)[0]; D_sham_ps = D_model(st8[0], st8[1], a8, u_ps)[0]   # [队258 R2-3] 登记面\n'
    '    ce8 = [ce_top(W_sh, kk)[0] for kk in ("dev0", "dev6", "dev7")]\n', "PS")
rep('    _, st8x, l8x, _ = train_arm("A8", seed, S_EXT); _dy = D_model(st8x[0], st8x[1], a8, u); D_sham_x, ref_sham_x = _dy[0], float(sum(_dy[1][1:]))\n',
    '    _, st8x, l8x, _ = train_arm("A8", seed, S_EXT); _dy = D_model(st8x[0], st8x[1], a8, u); D_sham_x, ref_sham_x = _dy[0], float(sum(_dy[1][1:]))\n'
    '    dg1, dg8, dg1x, dg8x = train_tensor_digest(st1), train_tensor_digest(st8), train_tensor_digest(st1x), train_tensor_digest(st8x)   # [队258 §五.5]\n', "DIGEST")
rep('           "A1_Wtop_sha16": hashlib.sha256(W_on.cpu().numpy().tobytes()).hexdigest()[:16],',
    '           "D_true_per_seed_probe": D_true_ps, "D_sham_per_seed_probe": D_sham_ps, "D_pseudo_per_seed_probe": D_pseudo_ps,   # [队258 R2-3] 登记面\n'
    '           "digest_A1_S30": dg1, "digest_A8_S30": dg8, "digest_A1_S100": dg1x, "digest_A8_S100": dg8x, "noise_obj_id_A1": NOISE_OBJ_SEEN["A1"][seed], "noise_obj_id_A8": NOISE_OBJ_SEEN["A8"][seed],   # [队258 §五.5]\n'
    '           "A1_Wtop_sha16": hashlib.sha256(W_on.cpu().numpy().tobytes()).hexdigest()[:16],', "REC")

# ---- §五.5 直证核（主循环后）----
rep('with open(os.path.join(OUT, "readings_D.csv"), "w", encoding="utf-8") as f:\n',
    '# ---------- [队258 §五.5] 训练方差注入直证核（任一不达＝fail-loud 停·0 续跑）----------\n'
    '_stv_t0 = time.time()\n'
    'def _stv_check(tag, get):\n'
    '    digs = [get(r) for r in per_seed]; n_distinct = len(set(digs)); ids_ok = all(r["noise_obj_id_A1"] == r["noise_obj_id_A8"] for r in per_seed)\n'
    '    steps = {}\n'
    '    for r in per_seed:\n'
    '        k = {"S30": "A1", "S100": "A1"}[tag[-3:]]\n'
    '    return {"n": len(digs), "digest_distinct": n_distinct, "digest_all_distinct": n_distinct == len(digs), "noise_object_shared_A1_A8": ids_ok, "digests": digs}\n'
    '_dS30 = _stv_check("A1_S30", lambda r: r["digest_A1_S30"]); _dS100 = _stv_check("A1_S100", lambda r: r["digest_A1_S100"])\n'
    '_dA8 = {"n": len(per_seed), "digest_distinct": len(set(r["digest_A8_S30"] for r in per_seed)), "digests": [r["digest_A8_S30"] for r in per_seed]}\n'
    'STV = {"design": "[队258 §五.5] 训练方差注入直证核·digest 口径＝step 全 8 值＋carrier 逐成员行全 8 行终态转 fp64 后 sha256[:16]（train_tensor_digest）·量级核＝‖Δstep‖₂/‖step‖₂",\n'
    '       "A1_S30": _dS30, "A1_S100": _dS100, "A8_S30": _dA8, "sigma_init": SIGMA_INIT, "magnitude_gate": 1e-6,\n'
    '       "step8_relative_distance": {"definition": "‖step_k−step_j‖₂/‖step_j‖₂（A1 S=30 终态 step 向量 8 值·逐对）", "min_to_seed0": None, "pairwise_min": None}}\n'
    'dump(STV, "seed_training_variance.json")\n'
    'with open(os.path.join(OUT, "readings_D.csv"), "w", encoding="utf-8") as f:\n', "STV")

# ---- R-PS3：numpy 孪生 fp32 因子修＋fp64 参考＋复测记录 ----
rep('Wt = Wtop_of(st1_0[0], st1_0[1], a1).cpu().numpy(); x = x_ref.cpu().numpy(); un = u0.numpy()\n',
    'def D_a7_ref(S_, C_, assign, u, x):   # [队258 R-PS3] A7 线性读出 fp64 参考实现（numpy longdouble 全程·0 复用 torch 读出代码·归约顺序/算法选择独立）\n'
    '    Wt = Wtop_of(S_, C_, assign).cpu().numpy().astype(np.longdouble); xx = x.cpu().numpy().astype(np.longdouble); un = u.double().numpy().astype(np.longdouble)\n'
    '    def _sm(z): e = np.exp(z - z.max()); return e / e.sum()\n'
    '    def _js(p, q): m = 0.5 * (p + q); return 0.5 * np.sum(p * np.log(p / m)) + 0.5 * np.sum(q * np.log(q / m))\n'
    '    o0 = _sm(Wt @ xx); r = [_sm((Wt * (1 + EPS * un)[:, None]) @ xx)] + [_sm((Wt * (1 + EPS * np.eye(8, dtype=np.longdouble)[i] * un[i])[:, None]) @ xx) for i in range(8)]\n'
    '    rr = [_js(z, o0) for z in r]; return float(rr[0] - sum(rr[1:]))\n'
    'D7ref = D_a7_ref(st1_0[0], st1_0[1], a1, u0, x_ref)\n'
    'Wt = Wtop_of(st1_0[0], st1_0[1], a1).cpu().numpy(); x = x_ref.cpu().numpy(); un = u0.double().numpy()   # [队258 R-PS3 修] 原 u0.numpy()＝float32→(1+EPS·un) 按 fp32 舍入（因子绝对误差≈6e-8→u 相对误差≈6e-6）＝队225 §六③ 19/20 >1e-6 的候选主因·改取 fp64\n', "A7_REF")
rep('A7 = {"D_twin_torch_fp64": Dt, "D_twin_numpy_fp64": float(D7np)}\n',
    'A7 = {"D_twin_torch_fp64": Dt, "D_twin_numpy_fp64": float(D7np), "D_twin_ref_longdouble": D7ref,\n'
    '      "rel_diff_torch_vs_numpy": abs(Dt - float(D7np)) / max(abs(Dt), 1e-300), "rel_diff_torch_vs_ref": abs(Dt - D7ref) / max(abs(D7ref), 1e-300), "rel_diff_numpy_vs_ref": abs(float(D7np) - D7ref) / max(abs(D7ref), 1e-300)}   # [队258 R-PS3] 复测记录（登记·R-PS3＝登记面）\n', "A7_BLOCK")
rep('_Wt = Wtop_of(_st[0], _st[1], a1).cpu().numpy(); _un = _u.numpy()\n',
    '_Wt = Wtop_of(_st[0], _st[1], a1).cpu().numpy(); _un = _u.double().numpy()   # [队258 R-PS3 修] fp32→fp64\n', "A7_PS_FIX")
rep('    _o0 = sm(_Wt @ x); _D7np = jsn(sm(_Wt * (1 + EPS * _un)[:, None] @ x), _o0)',
    '    _D7ref = D_a7_ref(_st[0], _st[1], a1, _u, x_ref)\n'
    '    _o0 = sm(_Wt @ x); _D7np = jsn(sm(_Wt * (1 + EPS * _un)[:, None] @ x), _o0)', "A7_PS_REF")
rep('"A7_D_twin_torch_fp64": _Dt, "A7_D_twin_numpy_fp64": float(_D7np), "A7_rel_diff": abs(_Dt - float(_D7np)) / max(abs(_Dt), 1e-300),',
    '"A7_D_twin_torch_fp64": _Dt, "A7_D_twin_numpy_fp64": float(_D7np), "A7_D_twin_ref_longdouble": _D7ref, "A7_rel_diff": abs(_Dt - float(_D7np)) / max(abs(_Dt), 1e-300), "A7_rel_diff_torch_vs_ref": abs(_Dt - _D7ref) / max(abs(_D7ref), 1e-300),', "A7_PS_REC")
rep('"note": "登记面·定谳归主控验收位〔A.45〕·训练路径 0 消费随机数→逐 seed 变异仅来自探针向量 u（seed_semantics 原注沿）"}, "numerics_tau_per_seed.json")\n',
    '"r_ps3_retest": {"rule": "[队258 R-PS3] 修订件 R2-6：torch fp64 vs fp64 参考实现相对差 ≤1e-6＝复测达（登记·0 入判据）", "seed0_block_rel_diff_torch_vs_ref": A7["rel_diff_torch_vs_ref"], "per_seed_max_rel_diff_torch_vs_ref": max(r["A7_rel_diff_torch_vs_ref"] for r in tau_ps), "per_seed_max_rel_diff_torch_vs_numpy": max(r["A7_rel_diff"] for r in tau_ps), "pass_le_1e-6": bool(A7["rel_diff_torch_vs_ref"] <= 1e-6 and max(r["A7_rel_diff_torch_vs_ref"] for r in tau_ps) <= 1e-6)},\n'
    '      "note": "登记面·定谳归主控验收位〔A.45〕·[队258 R2-1] seed＝训练随机源（步缓冲初值噪声）·逐 seed 变异＝训练方差＋数值噪声"}, "numerics_tau_per_seed.json")\n', "RPS3")

# ---- R2-6 τ_num 分解 + R2-4 冒烟锚（NL 段前）----
rep('# ---------- NL-A/B/C ----------\n',
    '# ---------- [队258 R2-6] tau_num_decomposition（登记面·τ_num 判据取法 0 改＝seed0 原块）----------\n'
    '_a7ps = [abs(r["A7_D_twin_torch_fp64"]) for r in tau_ps]; _a6ps = [r["A6_abs_delta_D"] for r in tau_ps]\n'
    '_q7, _q6 = float(np.quantile(_a7ps, 0.95)), float(np.quantile(_a6ps, 0.95))\n'
    '_Dt64 = D_a7_ref(st1_0[0], st1_0[1], a1, u0, x_ref)   # fp64 全链读出对照（模型 fp64 副本缓存 x/hpre/norm/lm_head＋longdouble 参考·训练 dtype 0 改＝如实注）\n'
    'dump({"criterion_tau_num": TAU["tau_num"], "criterion_form": "0 改＝seed0 原块 max(|A7 torch|,|A7 numpy|,A6|ΔD|)（v2 §四.1(c)·n20 修订件 R-PS2）",\n'
    '      "seed0_block": {"A7_abs_D_torch": abs(Dt), "A7_abs_D_numpy": abs(float(D7np)), "A6_abs_delta_D": A6["abs_delta_D"]},\n'
    '      "per_seed_distribution_registration": {"A7_abs_D_q95": _q7, "A6_abs_delta_q95": _q6, "max_of_two_q95": max(_q7, _q6), "n": len(tau_ps), "note": "修订件 R2-6「二者较大者＝τ_num」之分布读法＝登记面（与判据取法 seed0 原块并存·两读呈主控）"},\n'
    '      "tau_num_fp64": _Dt64, "tau_num_fp64_scope": "读出全链 fp64/longdouble（模型 fp64 副本→norm→lm_head→JS）；训练 dtype 仍 fp32（fp64 训练重算未实现·成本注见 K1）·0 入判据"}, "tau_num_decomposition.json")\n'
    '# ---------- [队258 R2-4] 冒烟锚 S=3 复跑 1 次（MVP-V1 开源包布局·队254 形制·登记项·不入判读）----------\n'
    'def run_smoke_anchor():\n'
    '    mvp = os.environ.get("PRCELL_MVP_V1_DIR", "")\n'
    '    if not mvp:\n'
    '        if not DRY: fail("[队258 R2-4] 冒烟锚：PRCELL_MVP_V1_DIR（开源包 habit-cell-deposon 目录）未配置·0 点火")\n'
    '        return {"applicable": False, "reason": "干跑档未配置 MVP-V1 包（tiny 底座指纹≠f47f71177f32bcd1·MVP 门不可过）·结构占位·非读数", "anchor": None}\n'
    '    entry = os.path.join(mvp, "mvpv1", "run_mvp152_fix195.py")\n'
    '    if not os.path.isfile(entry): fail("[队258 R2-4] 冒烟锚入口缺位 %s" % entry)\n'
    '    od = os.path.join(HERE, "smoke_anchor_s3"); os.makedirs(od, exist_ok=True); outd, ptd = os.path.join(od, "out"), os.path.join(od, "pt")\n'
    '    env = dict(os.environ, MVP152_BASE_DIR=BASE_DIR, MVP152_OUT=outd, MVP152_PT_DIR=ptd, MVP152_DEVICE=DEV_DEVICE, HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")\n'
    '    t0 = time.time(); r = subprocess.run([sys.executable, entry], env=env, capture_output=True, text=True); wall_s = round(time.time() - t0, 2)\n'
    '    with open(os.path.join(od, "stdout.log"), "w", encoding="utf-8") as f: f.write(r.stdout + "\\n--- stderr ---\\n" + r.stderr)\n'
    '    rs_p = os.path.join(outd, "run_summary.json"); m = json.load(open(rs_p, encoding="utf-8")) if os.path.exists(rs_p) else {}\n'
    '    a = {"rc": r.returncode, "wall_s": wall_s, "mvp_entry_sha16": sha_file(entry)[:16], "G1_eval0_ce_end": m.get("G1", {}).get("eval0_ce_end"), "G2_eval0_ce_end": m.get("G2", {}).get("eval0_ce_end"), "ok": m.get("ok"), "out_dir": od}\n'
    '    if r.returncode != 0 or a["G1_eval0_ce_end"] is None: fail("[队258 R2-4] 冒烟锚 MVP-V1 复跑 rc=%s（G1/G2 eval0_ce_end 缺位）·登记项未达·如实注后由席侧判" % r.returncode)\n'
    '    return a\n'
    '_sm_t0 = time.time(); SMOKE = run_smoke_anchor(); SMOKE.update({"design": "[队258 R2-4] 冒烟锚 S=3 复跑 1 次·MVP-V1 开源包布局 3 步帽·队254 形制·连续性对表参照＝队152／队219 P1 G1 6.99968147277832／G2 8.014628410339355·不入判读", "wall_total_s": round(time.time() - _sm_t0, 2)})\n'
    'dump(SMOKE, "smoke_anchor_s3.json"); log("smoke anchor", json.dumps(SMOKE, default=float))\n'
    '# ---------- NL-A/B/C ----------\n', "TAUDEC_SMOKE")

# ---- 统计段 ----
rep('import os, sys, json, math, time, copy, hashlib, random, atexit, threading, _thread, shutil\n', 'import os, sys, json, math, time, copy, hashlib, random, atexit, threading, _thread, shutil, subprocess\n', "IMPORT")
rep('    return {"mean": float(m), "sd": float(sd), "d_paired": float(t), "p_two_sided": p,',
    '    return {"d_eff": float(m / sd) if sd > 0 else float("nan"), "t_paired": float(t), "mean": float(m), "sd": float(sd), "d_paired": float(t), "p_two_sided": p, ', "PAIRED")
rep('J1["four_conditions_met"] = bool(J1["d_paired"] >= 0.8 and J1["p_two_sided"] < 0.05 and J1["ci95_lower_gt_tau"] and J1["dir_true_gt_sham"] and J1["dir_true_gt_pseudo"])\n',
    'def four_cond(P, mt_, ms_, mp_):   # [队258 R2-10] (a) 以 d_eff 为准（机械判定块一律以新键为准）\n'
    '    return bool(P["d_eff"] >= 0.8 and P["p_two_sided"] < 0.05 and P["ci95"][0] > TAU["tau_num"] and mt_ > ms_ and mt_ > mp_)\n'
    'J1["four_conditions_met"] = four_cond(J1, mt, ms, mp)\n'
    'mtx, msx, mpx = (float(np.mean([r[k] for r in per_seed])) for k in ("D_true_S100", "D_sham_S100", "D_pseudo"))\n'
    'J1x.update({"n": n, "tau_num": TAU["tau_num"], "ci95_lower_gt_tau": bool(J1x["ci95"][0] > TAU["tau_num"]), "dir_true_gt_sham": bool(mtx > msx), "dir_true_gt_pseudo": bool(mtx > mpx), "raw_means": {"D_true_S100": mtx, "D_sham_S100": msx, "D_pseudo_registered": mpx},\n'
    '            "four_conditions_met": four_cond(J1x, mtx, msx, mpx)})   # [队258 R2-4] S=100 的 (d) 以登记面 A4 值为 pseudo 参照→可评\n'
    'J1ps = paired([r["D_true_per_seed_probe"] - r["D_sham_per_seed_probe"] for r in per_seed]); mtp, msp, mpp = (float(np.mean([r[k] for r in per_seed])) for k in ("D_true_per_seed_probe", "D_sham_per_seed_probe", "D_pseudo_per_seed_probe"))\n'
    'J1ps.update({"n": n, "four_conditions_met": four_cond(J1ps, mtp, msp, mpp), "raw_means": {"D_true": mtp, "D_sham": msp, "D_pseudo": mpp}})\n', "J1_COND")
rep('dump(stats, "stats.json")\n',
    '# ---------- [队258 R2-5] J-CELL-1 机械判定块（原文 0 改·仅补计算口径）＋出口三态 ----------\n'
    'def d_ci_nct(n_, t_obs, conf=0.95):\n'
    '    """非中心 t 反演：δ_L 使 nct.cdf(t; n−1, δ_L)=0.975·δ_U 使 nct.cdf(t; n−1, δ_U)=0.025·d_CI=[δ_L/√n, δ_U/√n]（power255.py 同式）·未收敛/无根/非有限＝fail-loud"""\n'
    '    from scipy.stats import nct as _nct\n'
    '    df = n_ - 1; a = (1 - conf) / 2; out = []\n'
    '    if not (math.isfinite(t_obs) and n_ >= 2): fail("[队258 R2-5] J-CELL-1：t 非有限或 n<2（值面缺位核受阻）")\n'
    '    for p_ in (1 - a, a):\n'
    '        lo, hi = -50.0, 50.0\n'
    '        for _ in range(300):\n'
    '            mid = (lo + hi) / 2\n'
    '            if _nct.cdf(t_obs, df, mid) > p_: lo = mid\n'
    '            else: hi = mid\n'
    '        d_ = (lo + hi) / 2; resid = abs(float(_nct.cdf(t_obs, df, d_)) - p_)\n'
    '        if not math.isfinite(d_) or abs(d_) >= 49.99 or resid > 1e-6: fail("[队258 R2-5] J-CELL-1：非中心 t 反演未收敛/无根（δ=%.6g·残差 %.3g）·0 代填 0 夹值" % (d_, resid))\n'
    '        out.append(d_ / math.sqrt(n_))\n'
    '    return [float(out[0]), float(out[1])]\n'
    'def j_cell_block(P, mt_, ms_, mp_, tag):\n'
    '    if not (math.isfinite(P["sd"]) and P["sd"] > 0 and math.isfinite(P["d_eff"]) and math.isfinite(P["t_paired"])): fail("[队258 R2-5] J-CELL-1@%s：sd(ΔD)=0 或 d_hat/t 非有限（值面缺位核受阻·0 代填）" % tag)\n'
    '    ci = d_ci_nct(P["n"], P["t_paired"]); tc = float(sps.t.ppf(0.975, P["n"] - 1)); d_ = P["d_eff"]\n'
    '    return {"d_hat": P["d_eff"], "t": P["t_paired"], "n": P["n"], "d_ci95": ci, "d_ci95_approx": [float(d_ - tc * math.sqrt(1 / P["n"] + d_ * d_ / (2 * P["n"]))), float(d_ + tc * math.sqrt(1 / P["n"] + d_ * d_ / (2 * P["n"])))], "supported": P["four_conditions_met"], "raw_means": {"true": mt_, "sham": ms_, "pseudo": mp_}}\n'
    'if not HAS: fail("[队258 R2-5] scipy 缺位·J-CELL-1 机械块无法计算")\n'
    'JC30 = j_cell_block(J1, mt, ms, mp, "S30"); JC100 = j_cell_block(J1x, mtx, msx, mpx, "S100")\n'
    '_still_unsup = bool(not JC30["supported"] and not JC100["supported"]); _max_up = max(JC30["d_ci95"][1], JC100["d_ci95"][1])\n'
    '_verdict = "support" if not _still_unsup else ("dead" if _max_up < 0.5 else "underdetermined")\n'
    'stats["J_CELL_1"] = {"rule": "J-CELL-1 原文 0 改：第 2 轮仍未获支持且 d 的 95% CI 上界＜0.5 → 判死；CI 上界≥0.5 →「功效不足·未决」。机械口径＝修订件 R2-5：仍未获支持＝S=30 与 S=100 均未获支持（甲读）；上界＝max(两档 d_ci95 上界)（主控定谳）；CI＝非中心 t 反演；近似式仅登记",\n'
    '                     "d_hat": JC30["d_hat"], "d_ci95": JC30["d_ci95"], "d_ci95_approx": JC30["d_ci95_approx"], "t": JC30["t"], "n": n, "S30": JC30, "S100": JC100,\n'
    '                     "supported_S30": JC30["supported"], "supported_S100": JC100["supported"], "max_ci_upper": _max_up, "verdict": _verdict, "scipy": scipy.__version__, "registration_single_tier_S30": {"max_upper_S30": JC30["d_ci95"][1], "verdict_S30_only": ("dead" if (not JC30["supported"] and JC30["d_ci95"][1] < 0.5) else ("underdetermined" if not JC30["supported"] else "support"))}}\n'
    'stats["J1_prime_per_seed_probe"] = dict(J1ps, note="[队258 R2-3] 登记面·逐 seed 探针 uvec(seed+7)／A4 Gen(seed+11) 同式读数·0 入判据·两径 verdict 不一致时如实并列 0 择一", verdict_consistent_with_main=(J1ps["four_conditions_met"] == J1["four_conditions_met"]))\n'
    'stats["readout_for_adjudication"].update({"J1_S100": "四条件全达→支持" if J1x["four_conditions_met"] else "未获支持", "J_CELL_1_verdict": _verdict, "J_CELL_1_max_ci_upper": _max_up})\n'
    'dump(stats, "stats.json")\n', "JCELL1")

# ---- run_summary 增键 ----
rep('      "wall_s": round(wall(), 1), "disk_b": disk, "ts_end": now()}\n',
    '      "r2_design": {"prereg_pin": {"name": PRCELL_PREREG_NAME_PIN, "sha16": PRCELL_PREREG_SHA16_PIN, "effective": [_PREREG_NAME, EXPECTED_PINS["prereg_md"]]}, "sigma_init": SIGMA_INIT, "n_seeds": len(SEEDS), "seeds_first_last": [SEEDS[0], SEEDS[-1]], "probe_main": "固定 u0＝uvec(SEEDS2[0])（R2-3 甲读）·登记面＝逐 seed 探针", "A4_delta_generator_seed": SEEDS[0] + 11,\n'
    '                      "rng_consumption_registry": RNG_REGISTRY, "deterministic_block": {"use_deterministic_algorithms": True, "cublas_ws": os.environ.get("CUBLAS_WORKSPACE_CONFIG"), "cudnn_benchmark": False, "tf32": [torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32], "det_mode": det_mode},\n'
    '                      "resource_gate_R2_8": {"memory_limit_b": MEM_LIMIT[0], "limit_src": MEM_LIMIT[2], "peak_b": MEM_PEAK[0], "peak_src": sorted(PEAK_SRC), "ratio_cap": 0.9}, "min_remain_s_gate_R2_9": MIN_REMAIN_S, "wall_cap_s": WALL_CAP, "downgrade_order": DOWNGRADE_ORDER, "downgrade_core": DOWNGRADE_CORE,\n'
    '                      "actual_order": "主环逐 seed（A0/A1/A4/A8/A3置换/S=100）→A5–A9 seed0 原块→A5–A9 逐 seed→tau_num_decomposition→冒烟锚 S=3→NL seed0→NL 逐 seed→统计/J_CELL_1→A.55",\n'
    '                      "training_variance_check": {"A1_S30_digest_distinct": _dS30["digest_distinct"], "noise_object_shared_A1_A8": _dS30["noise_object_shared_A1_A8"], "pairwise_min_distance": STV["step8_relative_distance"]["pairwise_min"]}},\n'
    '      "wall_s": round(wall(), 1), "disk_b": disk, "ts_end": now()}\n', "RS")

# ---- 量级核：需要 step 向量 → 主循环内登记（rec 增键）----
rep('    dg1, dg8, dg1x, dg8x = train_tensor_digest(st1), train_tensor_digest(st8), train_tensor_digest(st1x), train_tensor_digest(st8x)   # [队258 §五.5]\n',
    '    dg1, dg8, dg1x, dg8x = train_tensor_digest(st1), train_tensor_digest(st8), train_tensor_digest(st1x), train_tensor_digest(st8x)   # [队258 §五.5]\n'
    '    step8_A1 = torch.cat([st1[0][k] for k in sorted(st1[0], key=int)]).double().cpu()\n', "STEP8")
rep('           "digest_A1_S30": dg1,', '           "step8_A1_S30": [float(v) for v in step8_A1], "digest_A1_S30": dg1,', "STEP8_REC")
rep('dump(STV, "seed_training_variance.json")\n',
    '_S8 = torch.stack([torch.tensor(r["step8_A1_S30"], dtype=torch.float64) for r in per_seed]); _rel = []\n'
    'for _i in range(len(_S8)):\n'
    '    for _j in range(len(_S8)):\n'
    '        if _i != _j: _rel.append(float((_S8[_i] - _S8[_j]).norm() / _S8[_j].norm()))\n'
    'STV["step8_relative_distance"]["pairwise_min"] = min(_rel); STV["step8_relative_distance"]["min_to_seed0"] = min(float((_S8[_i] - _S8[0]).norm() / _S8[0].norm()) for _i in range(1, len(_S8))) if len(_S8) > 1 else None\n'
    'STV["magnitude_pass_gt_1e-6"] = bool(STV["step8_relative_distance"]["pairwise_min"] > STV["magnitude_gate"]); STV["all_pass"] = bool(_dS30["digest_all_distinct"] and _dS100["digest_all_distinct"] and _dS30["noise_object_shared_A1_A8"] and STV["magnitude_pass_gt_1e-6"])\n'
    'dump(STV, "seed_training_variance.json"); log("§五.5 训练方差注入直证核", json.dumps({k: STV[k] for k in ("all_pass", "magnitude_pass_gt_1e-6")} | {"pairwise_min": STV["step8_relative_distance"]["pairwise_min"], "distinct": _dS30["digest_distinct"]}))\n'
    'if not STV["all_pass"]: fail("[队258 §五.5] 训练方差注入直证核未达（seed 未成为独立训练随机源或实现不可复现）→R2-1 失效·fail-loud 停·0 续跑")\n'
    'dump(STV, "seed_training_variance.json")\n', "MAG")
rep('_stv_check(tag, get):\n    digs', '_stv_check(tag, get):\n    digs', "NOOP1")
rep('    for r in per_seed:\n        k = {"S30": "A1", "S100": "A1"}[tag[-3:]]\n    return', '    return', "STV_CLEAN")

rep('"note": "M4＝同配置两跑·归约顺序分块扰动位未实现（如实注）·digest 互异＝登记态非停报"}\n',
    '"note": "M4＝同配置两跑·归约顺序分块扰动位未实现（如实注）·digest 互异＝登记态非停报"}\n'
    'if not A6["Wtop_digest_equal"]: fail("[队258 §五.5(iii)] 同 seed 重训终态 digest 不一致（seed0 原块 A6）→实现不可复现·R2-1 失效·fail-loud 停·0 续跑")   # [队258 §五.5] 第 2 轮＝同 seed 重复核硬门（第 1 轮登记态规则让位）\n', "A6III")
rep('dump({"design": "[队212 Q1] A5/A6/A7/A9 逐 seed（n=%d）',
    'if not all(r["A6_Wtop_digest_equal"] for r in tau_ps): fail("[队258 §五.5(iii)] 逐 seed 同 seed 重训终态 digest 不一致·seed=%s" % [r["seed"] for r in tau_ps if not r["A6_Wtop_digest_equal"]])   # [队258 §五.5]\n'
    'dump({"design": "[队212 Q1] A5/A6/A7/A9 逐 seed（n=%d）', "A6III_PS")
out = src
for a, b, tag in E:
    if tag == "NOOP1": continue
    c = out.count(a)
    if c != 1:
        print("[fail-loud] 锚点 %s 命中数=%d" % (tag, c)); sys.exit(1)
    out = out.replace(a, b)
os.makedirs(PKG, exist_ok=True)
open(DST, "w", encoding="utf-8").write(out)
print("written", DST, hashlib.sha256(out.encode("utf-8")).hexdigest()[:16], out.count("\n"))
import json; json.dump([t for _, _, t in E if t != "NOOP1"], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "edits258_tags.json"), "w"), ensure_ascii=False)
