# PR_MGD9——魔改线轮3行使预注册（A28 轮3·爱丽丝-算法架构师·2026-12-15）

> **先钉后行使**：本件 mtime 先于点火（机面上盘时戳即证）·值面钉定权源＝值面钉定自择授权〔PI 1211 14:56:54 standing〕＋PI 1215 ≈07:59:22「点火，值面自择，先短后长挂守护与监控」令二（帧存 `69639cc14c49d1f0`〔实算〕·值面自择＝轮3 精进项 M1–M5 逐项择断·理由如实录·追认攒批·翻案权 PI）＋PI 1215 09:29:17 卡时优先强化令（`6a28c91d4e12662d`〔实算〕）。任务书「0 值面钉定」旧纪律行由 PI 0759 令覆盖（供料注径〔C.11〕·任务书原文本 0 触）。
> **令源**：PI 0759 点火令（甲读＝魔改线轮3·主控择断行使承录）＋PI 0953/0954 问责帧（有卡空载双轨硬序＝可燃即自主点火·`9392026d53c6fc92`〔实算〕）。
> **底本**：映射件 handover/鲍勃_kimi理论线新释精进映射_20261214.md `0cfeb56bb81726e4`〔实算〕/211 行（§三 M1–M5·§3.6 三合）＋轮2执行席回执 `f5c50f2f8a8ee3e5`〔实算〕＋补拉＋关机窗验收回执 `7b8e83058e317190`〔实算〕§四.2（J-C2 四判据读出面）＋轮1方案件 `b0de45310436507a`〔实算〕（形制先例）＋C-14 判准增补件 `6d6187976223f1fb`〔实算〕＋canon 基线单 `3ece56482ef76e79`〔实算〕。

## §一 值面钉定表（值面自择·逐项择断理由如实录·追认攒批候 PI·一行可翻）

| # | 值面 | 钉定值 | 择断理由（如实录·0 编造） |
|---|---|---|---|
| V1 | 载体形 | 短程消融矩阵（四臂×300 步·纯训练数值域·非长任务非 benchmark 域） | 先短后长窗内序〔PI 0759 帧二第3读·供料注 C.11〕＋卡时优先〔PI 1213 21:25:46＋1215 0929 强化＋0953 问责帧四制①〕＋四臂总墙 ≈10–14min 窗内可毕；benchmark 域（C-R1 冻结 manifest 先行）候长臂轮 0 本窗行使 |
| V2 | 步数域 | 300 步/臂 | J-C2③ first100/last100 机械读出在 300 步域成立＋四臂卡时预算＋ES4 帽域相应缩配（V3） |
| V3 | ES4 五族帽 | TOTAL_WALL 240s/臂·SEG_WALL 240s/臂·GRAD_CONSEC≥5·NONFINITE·DISK gate 27,262,965,760B（写前盘面门） | 300×≈0.4s≈120s＜240s（余量 ≥2×）·GRAD_CONSEC 5 与 DISK 门沿 PR_MGD8/增补件1 值面 0 动 |
| V4 | checkpoint | 仅臂 A 终件（ckpt_every=300·keep=1）；臂 B/C/D 0 ckpt | 盘面门约束（轮2 fail1 先例·gate 25.4GiB vs avail ≈32.7GiB·写一 ckpt 后余量 ＜gate＝多 ckpt 必撞 DISK 门）；判据面以流内指纹承载；臂 A 单终件供独立 sha256 重算（毕核第四据·轮2 缺位补位） |
| V5 | lr 面 | peak 2e-5·warmup 25·floor 0.1·cosine（沿 abl_c2_1k 形） | 数值域已采认域 0 重钉（轮1方案件 §二.2 B-R1 沿·C3/C2 形判准面沿） |
| V6 | **M3-a 修复位** | C2 commit 路径 canonical scaler 正形＝scale→backward→`unscale_`→app 级 **unscaled 域** gnc 检查→`step`（scaler 内建 inf-skip 语义）→**`update` 恒行使**；GRAD_CONSEC 语义改钉＝连续未行使（scaler-skip）步计数 | 轮2 消融臂遥测签名（scale 恒 65536·grad_skip×5·gnc=17·applied 0/1000·权重首＝末 `50d3e89eaedab9dc`〔补拉回执 §四.2〕）与 canonical AMP 语义矛盾＝**app 级 skip 抢占使 scaler.update() 永不行使→scale 恒初值→同一溢出态恒复现→GRAD_CONSEC 恒触**（定因候选·归因定谳权 PI）；修复＝scaler 流正形·纯数值域工程面 0 触 canon 构件（X3 守恒核 0 触·X10 构件定义/计数/口径 0 改写） |
| V7 | **M3-b 回落位** | 权重指纹频域＝full wsum（float64 全参和）仅首/末步＋轻指纹（全参单融合 GPU 和·单次同步）每 25 步；替代逐步全参双呼 wsum（311 参×2 呼×逐参 `.item()` 同步） | 轮2 step_wall 0.3556s vs 轮1 0.2332s vs hablong 锚 0.2051s 回落面（映射件 §3.1 承引）＋`.item()` 逐参同步嫌疑域＋轮2 A-R2 构成表 residual 199.64ms/tape_submit 155.73ms 读出面·纯计时工程域 0 触判值语义（J-C2② 首末对表保真） |
| V8 | **M3-c 矩阵形** | form×commit 二维四臂×300 步＝A（C2fix+R3commit·终件 ckpt）/B（C2legacy 对照·轮2 原路径复现）/C（C3+R3commit）/D（C2fix+R3commit+逐步全参指纹） | 单臂对位无法分离修复增益与开销增益（轮2 消融臂 ES4-HALTED 读出面缺失域）·插件线 P1–P5 组件消融矩阵形转位机域（M3-c 候选形采定·机域矩阵与插件域矩阵两形并存 0 互代〔映射件 §3.4 M3-c〕）·C-14 判准对位＝本矩阵消融对象系**工程路径变体**非 deposon 设计构件（双绑影子/守恒核/幻肢行/记忆层 0 触＝「可消融则偏离」判准 0 违·消融的是数值域 commit 路径选择非 canon 构件） |
| V9 | 臂级/链级 fail 界 | 臂级 ES4 触发＝臂 verdict as-recorded 非链级失败（臂 B GRAD_CONSEC 系**预期对照复现位**）；链级 fail＝载体/装载/IO/盘面门/进程域 | 矩阵行使语义（对照臂复现失败签名＝M3-a 定因证据面）＋fail-loud 如实录 0 掩盖 0 解释性续跑 |
| V10 | habit 层 | 0 开（纯数值域·单变量原则沿 abl_c2_1k 先例） | M1-a habit 持久性判据候长臂轮·本窗 0 越域（映射件 §3.2 M1-a 候选态 0 本窗钉定行使） |
| V11 | 长臂 | ≥1000 步扩步域 0 本窗行使＝轮3 矩阵毕＋双审毕候 PI/主控 | A28 轮间门〔轮1方案件 §二.4〕＋X12（PI slot/B2 机权 0 由轮次收敛自动继承）＋卡时预算 |
| V12 | watchdog 双层 | ①机面腿＝watchdog daemon 2195（300s·GPU/内存每轮必录〔PI 1443〕）核在防 0 重复挂；②链面腿＝watchdog_habiter3_face.sh loop 30s（chain-done 单呼门真呼上限 1＋GPUIDLE/MEMCRIT 本地档征候）本窗挂装随链亡 | B.16 双层必附〔PI 1623/1652 冗余读法采定〕＋PI 0759「挂守护与监控」＋供料注 C.11（order2/3 先行挂装则如实录已武装 0 重复挂） |

## §二 判据预注册（R3-J*·0 事后定标·判读权 PI）

| # | 判据 | 机械口径 | 预期面 |
|---|---|---|---|
| R3-J1 | 臂 A 修复成立面 | applied_true≥150/300（ratio≥0.5 沿 J-C2① 口径）∧ verdict=ARM-DONE ∧ last100_mean＜first100_mean | M3-a 修复面机械证据 |
| R3-J2 | 臂 B 对照复现位 | verdict=ARM-ES4-HALTED kind=GRAD_CONSEC ∧ halt_step≤8 ∧ scale_reading 恒初值 65536.0 ∧ grad_skip 连 5 | 轮2 签名复现＝定因证据面（机械对表·0 归因定谳） |
| R3-J3 | M3-b 回落读出面 | mean(step_wall)(C) vs 0.3556s（轮2 训练臂锚·承引）与 0.2051s（hablong 锚·承引）直录 | 0 阈值判定·口径面读出 |
| R3-J4 | M3-b 频域差隔离 | mean(step_wall)(A) vs mean(step_wall)(D) 差值直录（同 form 同 steps 配对·差值≈逐步全参指纹开销） | 0 阈值判定 |
| R3-J5 | 臂 A 终件独立核 | 机面 sha256sum 重算↔ckpt_log/summary 自录逐位合（毕核第四据补位） | 独立重算＝非自录 |
| R3-J6 | 链级 | 四臂全 exit（含臂 B 预期 halt）∧ chain verdict=R3-MATRIX-DONE ∧ GPU compute 空 ∧ chain_done.marker 在 | 链毕面 |

## §三 红线

写面限 /root/autodl-tmp/runs/habiter3_20261215/＋watchdog_habiter3_20261215/；SEALED 域（habiter2/ablc2/hablong/mg_try/ckpts 旧域）只读 0 触；0 凭据入件；fail-loud；L-006（0 stdin 注入·b64 上盘→机面解码→sha 核→核过方行使）；0 泛化/SOTA 结论（evidence_boundary 沿）；rev4.18 FREEZE 0 触；0 push 0 publish〔A.4〕；0 擅建定时〔A20〕；机2/新机/A机/35B 0 触；X1–X10 对表行使时双腿复核沿（方案件 §canon）。

—— 爱丽丝-算法架构师 · 2026-12-15 · PR_MGD9（先钉后行使·mtime 先于点火·追认攒批候 PI·翻案权 PI）
