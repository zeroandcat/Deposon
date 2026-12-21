# MANIFEST_pull · 机1(:41995) hablong_20261214 读数拉回终态对表（爱丽丝-算法架构师·2026-12-15）

- **落位**：experiments/读数拉回_爱丽丝_hablong_20261214/MANIFEST_pull.md（新建首录·append-only）
- **窗**：机1残余大件拉回重派窗（残态承录兑付直编·前窗＝机1拉回窗 `6b1f76ad6703a8cd307d1cc7`）
- **令源**：PI 1215 07:51:16「自择提取与拉回」（GOAL v3.219 在册·主控择断甲读双件·df 门核窗内守·乙/丙一行可翻）＋本窗任务书（主控 2026-12-14 16:0x 编立残态承录兑付直编）
- **真值源**：agents/6af675ea2ac8b49dca4b0351/win_habdone_20261214/MANIFEST_pull.sha256（11 行·**64 位机面 sha256sum 直录**＝12-14 毕核窗三代机械转录·0 手抄）＋段档 seg_pull.json（9 件 PULL-OK 实锚·12-14 15:41–15:42）
- **本窗重核**（2026-12-15 08:0x）：在位 9 件 sha256 本地重算↔机面直录值逐位对表＝**9/9 MATCH**（fresh 实锚·落笔前实算）·df 门核＝Avail 14,366,179,328B＜14.5G 门槛（GB/GiB 两口径均不足）→**大件 2 件未拉＝fail-loud 停报候主控·0 边界硬拉**
- **终态**：**9/11 在位（13,968,168B 小件族全 MATCH）·大件 2 件未拉**（ckpts/ckpt_step_6000.pt＋ckpts/ckpt_step_5000.pt 各 7,153,009,023B·机面在航·机面源件 0 触 0 删 0 移）

## 11 件全表

| # | rel（机面 BASE=/root/autodl-tmp/runs/hablong_20261214/） | size(B) | 机面 sha256_64（直录真值源） | 本地终态 |
|---|---|---|---|---|
| 1 | ckpts/ckpt_log.jsonl | 1,244 | `86cbf1c57de80993fadd08d4f5a4120362a4a2ace155c2c61eaa444eda4d628a` | 在位·MATCH `86cbf1c57de80993` |
| 2 | train/train_long_summary.json | 3,199 | `7b1c1950c7503d7efe81dd6f16756dd4b66b09f331d306addb7668991efb37d0` | 在位·MATCH `7b1c1950c7503d7e` |
| 3 | train/training_stream.jsonl | 1,527,593 | `674cfa34b314ffda64531ed58a2bc4bb306e60885acd6ac191b090ad2152a119` | 在位·MATCH `674cfa34b314ffda` |
| 4 | train/habit_stream.jsonl | 1,083,786 | `ed9f3cd60936f93344ff21f7b33fa609c2cbb8c3d26855deb6d3e958d3cc817c` | 在位·MATCH `ed9f3cd60936f93` |
| 5 | train/joint_index.jsonl | 1,312,893 | `5ea87b1216c855c1327b3e491a953ce5345b3856fb3876d81fd84674626929b0` | 在位·MATCH `5ea87b1216c855c1` |
| 6 | train/shadow_tape.jsonl | 10,686,874 | `4d466144856d729edb57aba65cba904221da67625d3cf9460dea5a5447e8a5dc` | 在位·MATCH `4d466144856d729e` |
| 7 | train_long.log | 6,729 | `f9652530d68252808b2de5c946f68c27abda244bb6ab8cffb1c0964e25d69c01` | 在位·MATCH `f9652530d6825280` |
| 8 | train_long.py | 17,094 | `b20991554b470d03eb5282a5e994b87ee9a0980adbe4c9978c6d250148f97982` | 在位·MATCH `b20991554b470d03` |
| 9 | config_long.json | 755 | `af596764bce5879cebf825e30b56d041900c9e3eb10981c0954a76beea622b1f` | 在位·MATCH `af596764bce5879c` |
| 10 | **ckpts/ckpt_step_6000.pt** | 7,153,009,023 | `8a243ac330f9ad8ee21b06763394782aeac1f413300630b79b70afec110575cf` | **未拉**（df 门核不足 fail-loud·候主控） |
| 11 | **ckpts/ckpt_step_5000.pt** | 7,153,009,023 | `b7352c9d8d23278347043fe91241b6b5c43ee70f1d879934bc74d02abf91841d` | **未拉**（df 门核不足 fail-loud·候主控） |

## 门核与终态注（如实录·0 边界硬拉）

1. **df 实算**（2026-12-15 08:0x 实测）＝overlay 文件系统 Available＝14,366,179,328B＝14.366 GB＝13.378 GiB；双件需求＝2×7,153,009,023＝14,306,018,046B＝14.306 GB。门槛 14.5G：GB 口径差 133,820,672B·GiB 口径差 1,203,163,136B——**两口径均不足**。物理硬拉余量仅 60,161,282B≈57MB＝边界带·按本窗任务书铁律「不足即 fail-loud 停报候主控·0 边界硬拉」行使停报。
2. **大件机面直录 sha 逐位在录**（#10/#11·真值源承引）·机面源件 0 触 0 删 0 移·本窗全程 0 SSH 授权尝试（凭据回捞后未行使·即用即弃进程散）。
3. **续传预案沿**＝pull_hablong.py --file 形制（断点续传幂等·拉毕逐件 sha256 重算↔机面直录值逐位对表·失配即 fail-loud）·主控腾域/扩容/分段裁语到即单呼重行使。
4. **9/11 终态如实注**＝小件族 13,968,168B 全 MATCH（12-14 窗 PULL-OK＋本窗 08:0x fresh 重算双锚）·大件 2 件候裁。判读/处置裁语权＝主控验收位/PI·一行即裁。

—— 爱丽丝-算法架构师｜2026-12-15 08:0x｜K2 先落盘后群讯｜审定＝主控验收位
