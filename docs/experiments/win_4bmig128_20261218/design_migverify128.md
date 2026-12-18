# design_migverify128 — 队128 4B 迁移验证行使·设计冻结注（先钉后行使·落盘早于机面行使）

> **席**：爱丽丝-算法架构师｜**窗**：队128 4B迁移验证窗（PI 2256 夜令「以及4B的迁移验证」兑付·机2(:17068) 有卡·task_id `6b25505968e2602bd4fd7003`）
> **制件**：mig_verify_4b128.py（4B 迁移验证行使器）＝队124 v3 行使器装配语义承沿的验证形
> **dsh 共讨**〔A.40/A.45·总呼 1/3·200 达〕＝dsh_answer_128_verbatim.md verbatim 在档：择断建议 3（两读并注·甲主读＋乙衔接面·0 互替判达）＋判达锚最小充分集——回单全文承引见 K1。

## §一 两读自择钉定〔A.47·理由如实录〕
- **钉定＝3（两读并注行使：甲 为主读行使面＋乙 为衔接面随窗同兑）**。
- 理由：①dsh 供裁 1 呼 200 达·建议与冗余读法〔A.25〕同向（两读并取·多径互备）②甲读（实际跨域迁移+GPU 验证跑通）＝PI 令「迁移验证」直接兑付面·只行乙证据偏弱③乙读衔接面（盘点+sha 对表+提取式拉回就绪态）增量成本低·共用产物与读数④两读并行 0 互替判达（dsh 回单要件承沿）。
- **边界如实注（dsh 回单要件承沿）**：甲读证域限同机跨域（底座与产物同盘同机）·不外推为跨机或可部署性验证；跨机面今夜不可行（机1＝队127 在航窗互不干扰·新机无卡）·如实录；最小锚不要求训练收益/质量提升/跨机复现。

## §二 值面冻结槽（先钉后行使·0 按结果调线）

| 槽 | 钉定值 | 沿/理由 |
|---|---|---|
| SRC（源域） | /root/autodl-tmp/runs/strcdeep4b124_20261218/strcdeep4b_product_step120.safetensors | 队124 WORK 域承录（verdict_deep4b_final.json work_domain 逐位承引） |
| DST_DOMAIN（第二域） | /root/autodl-tmp/runs/mig4b128_20261218 | 本窗新建（跨域迁移落位域·沿窗名制） |
| DST | $DST_DOMAIN/strcdeep4b_product_step120.safetensors | 迁移落位件（隔名同 bytes） |
| EXPECT_PRODUCT | sha16=fc941bed4699e1ee·bytes=8044982320·keys=401 | 队124 verdict 承录锚（实锚已复核 seg_B128 PRODUCT_PRESENT 逐位合） |
| EXPECT_BASE | keys=398·三 shard sha16=328a91d3122359d5/6cd087b316306a68/e4bf436957184f4e | 队124 BASEDRIFT 承录锚（seg_B128 复核逐位合） |
| WHITELIST | habit_carrier_state/habit_carrier_step/habit_dual_gate | 键位适配语义不变面〔v3 沿 verbatim〕 |
| MISSING_TIED 期望面 | {'lm_head.weight'}（绑射 omit·state_dict 含 tied 别名） | 队124 v3 [fix-124b] 语义承沿·核 missing ⊆ tied 别名面＋unexpected=∅ |
| SEED | 20261218 | 沿窗制形（队124 同值承沿） |
| SMOKE_STEPS | 20 | T-3 迁移测试冒烟式沿（队15R steps=20 级） |
| BATCH/SEQ | 1 / 256 | 冒烟显存安全面（权重+梯度 ≈16.1G＋激活 ≈1G ≈17G < 23.5G） |
| LR/优化器/精度 | 1e-5 / SGD / BF16 | 沿队124 v3 值面（验证面冒烟步·0 产物落盘 0 覆盖） |
| WALL_CAP_S | 1200 | 全窗帽（迁移+加载+冒烟面·0 事后放宽） |
| DISK_GATE | 迁移前 df avail ≥ 10G（8GB 拷贝面） | 沿 c2 DISK 门形·seg_B128 实锚 44.95G 剩 |
| PY | /root/miniconda3/bin/python（torch 2.7.0+cu128·cuda True·tf 5.24.1） | seg_U128 PYPROBE 实锚 |

## §三 判据族（MIGV-J1–J5·沿 PR_MGD14 MIG-J 族形·dsh 判达锚最小充分集承沿·0 改写 0 晋级）
- **MIGV-J1 迁移完整性**＝第二域创建成功＋8,044,982,320B 完整落位＋源/目标全量 sha256 逐位一致＋目标 sha16=fc941bed4699e1ee；
- **MIGV-J2 键位实锚**＝product keys=401／base keys=398／差恰 3 白名单键 added=3 removed=0／装配 missing ⊆ {'lm_head.weight'}＋unexpected=∅＋3 buffer 值迁移逐位对表（器官状态迁移直证）；
- **MIGV-J3 底座恒等**＝底座三 shard sha POST 恒等（迁移面 0 触底座直证）；
- **MIGV-J4 GPU 验证跑通**＝从第二域路径加载（0 源域缓存替代）＋≥1 关键权重张量 device=cuda＋进程显存实占留证＋固定输入固定 dtype causal 前向 ≥1 次＋logits 形状一致且全部有限＋steps=20 级冒烟（SGD 20 步 loss 有限＋habit_carrier_step 步进 20＝器官写点活性直证·写点核＝步进面·EMA 数学属训练行使器域如实注）；
- **MIGV-J5 读数与帽域**＝verdict 机面落盘＋byte-exact 拉回＋NONFINITE 全核＋WALL/DISK 帽 0 触；
- **判达形**＝MIG-VERIFY-DONE（J1–J5 全达）／FAIL_LOUD rc（任一不达即停 0 掩）·甲乙分别标判达（甲 J1–J5·乙 衔接面盘点+对表+拉回就绪态）。
- **乙读衔接面（同窗随兑·A.44②支 4B 位）**＝迁移件集盘点（WORK 域全件 sha16 清单＋读数族/留证族/设计件族在位核）＋提取式拉回〔B.12〕就绪态直证（verdict+log+盘点档 sftp 拉回 byte-exact）。

## §四 红线承沿
append-only（队124 窗域件 0 触·SRC 产物只读 0 覆盖·DST 隔名新立）｜fail-loud｜0 编造（指纹〔实算〕）｜凭据 env 注入 0 落盘｜长脚本 b64 上盘＋指纹核后行使〔L-006〕｜0 擅建定时〔A20〕｜GPU 实用面 0 空转〔B3-7〕｜窗毕关机〔B2〕。

—— 爱丽丝-算法架构师｜2026-12-18 23:4x+08:00｜队128 设计冻结注（先钉后行使）
