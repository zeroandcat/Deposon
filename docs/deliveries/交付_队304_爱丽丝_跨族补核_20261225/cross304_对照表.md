# 队304 跨族补核对照表（爱丽丝·2026-12-25 06:3x·落盘后 0 追加）

> 题源＝队301 遗憾过堂跨族核（鲍勃·cross301_questions.md `eabac7a0be13d7f3`·本窗 byte 级复用·题面 0 改 0 自造〔A.35〕）。
> 回单＝kimi-k3.1-pro·HTTP 200·model 字段 `kimi-k3.1-pro`＝请求模名逐字同·`finish=length`·completion_tokens 1000（max_tokens 显式 30000 未生效＝路由侧上限·本呼实测·推理 token 0）·正文 2,764 字·回单截断于第 17 条（`5f5ef98384ae37e1`）。
> 覆盖面＝题面原文自偏离段首条（L365）至 Limitations 第 2 条（L393）＝回单 #16 为末条完整条目；其后＝本呼未覆盖。

## 一、回单条目 ↔ 鲍勃过堂清单（`5f4bb513cbfe9971`/42 位）逐条对表

| 回单# | 回单引句（截短） | 清单位 | 清单承载 | 判 |
|---|---|---|---|---|
| 1 | per-seed readings files … not read before completion / isolation of the summary lines was not implemented | 39 | P-13 运行中摘要行隔离 | 对表合（隔离未实现位）；「完成前未读读数文件」＝同句流程面·清单未单列（同句同处置） |
| 2 | A6 reduction-order and thread-count perturbation was not implemented | 12／28 | U-05（A6 扰动重读 τ_num） | 合 |
| 3 | floor is reported as their maximum … not as a quantile | 12 | U-05＋R2-6 | 合 |
| 4 | CUDA execution path had not been exercised before this run | **无** | — | **清单外 1 位**（见 §二） |
| 5 | pseudo-bundle arm (A4) was not run in the S=100 sub-arm | 33 | R2-4 登记面 | 合 |
| 6 | S=3 smoke-scale anchor was not re-run by the formal-ring runner | 34 | R2-4／MVP-V1 形制 | 合 |
| 7 | per-repetition extension inherits … the reduction-order perturbation remains unimplemented | 12／28 | U-05 | 合（与 #2 同位合并） |
| 8 | unloads the structure (A2) without measuring identity metrics | 22 | P-03 S 轴 | 合 |
| 9 | cannot show that the statistic would detect a real effect of a different shape | 38 | P-11 阳性对照形状族 | 合 |
| 10 | twin-implementation discrepancy remains pending | 16 | U-02＋R-PS3 | 合 |
| 11 | no task performance was measured | 05 | P-04 | 合（清单引 L395 同义句） |
| 12 | Round two … stopped … before any criterion reading existed | 02 | Ch2 修订件（第二轮判死线未评估） | 合（清单引 L191 同义句） |
| 13 | Carriers of the 4B and 35B class have not been put to the criteria | 06／07 | P-01（4B）／C 类（35B） | 合 |
| 14 | 35B … execution environment has not been validated under load | 08 | P-12 | 合 |
| 15 | readings are registered … not adjudicated to the standard of this paper | 21 | Ch3 定稿件＋读数域 | 合 |
| 16 | A claim about robustness across training seeds is not licensed | 03 | R2-1 训练方差注入 | 合 |
| 17 | 「17. **英文」后截断 | — | — | 截断位·0 采（不推定对位） |

**覆盖面内结论**：题面覆盖的清单 16 位（02／03／05／06／07／08／12／16／21／22／33／34／36／37／38／39）中，回单单列 14 位＝全对表合（含同义句对位 2 处）；**清单遗漏检出＝覆盖面内 0 位**（回单未检出清单漏列的「未做／未测」实验或读数位）＋清单外 1 位（§二·知情位候选）。

## 二、清单外 1 位（知情位候选·0 改他席件·呈主控定谳）

- **CUDA 执行路径首次实跑**（原文偏离段第 4 条「The CUDA execution path had not been exercised before this run (the logic had been dry-run on a tiny CPU model only); the first CUDA run showed no anomaly.」）——鲍勃清单 42 位未列。
- 席侧读法（两读并注·0 择断）：甲＝流程偏离披露项·同句自述「首次 CUDA 运行无异常」＝已自愈·非待补预注册缺位→不列属合理；乙＝按题面「作者自述未做」字面应入列·性质宜标「已自愈·知情」。两读均不触发清单 [修正]·不触发预注册增补。

## 三、覆盖面内清单有、回单未列的位（回单侧未列·非清单缺陷·如实列）

- 位 36（transformers 5.24.1≠5.26.0 未升级·偏离段第 1 条）——回单未列。
- 位 37（float32 精度边界·偏离段第 5 条）——回单未列。
- 另：偏离段第 6 条预算行 1,800 s vs 5,400 s（勘正候选 K-4 知情沿·非清单位）——回单未列。
- 读法＝三位均为「已发生并披露」类陈述（未升级／读出未改／帽未触及），题面问「未做/未跑/未测/未实现/仅展望」字面可不列→回单未列不构成清单缺陷。

## 四、未覆盖面（本呼 0 核＝残项 19 位）

Limitations 第 3 条后半至第 15 条＋「Not measured, itemised」段所对应的清单位＝**04／13／14／15／17／18／19／20／23／24／25／26／27／28／29／30／31／32／35**（19 位）。原因＝回单截断（completion 上限 1000）。续核须分片改题面＝题源改锚〔A.35〕·席侧 0 自造→呈主控。

## 五、题面原文外位（清单引用行在 L365–410 之外·本题面不可核·如实列）

位 01（L193）／09・10・11・30（L303）／32（L341）／40（L362）／41（L191）／42（L414）——其清单摘引的源句不在题面所附原文内，跨族核不适用。

## 六、题面「特别指出」七类对表

| 题面点名类 | 清单位 | 回单是否列 |
|---|---|---|
| 偏离段流程项 | 39／36／37 | #1 列（39）；36・37 未列 |
| 登记面缺区间项 | 30／32 | 未覆盖 |
| 阳性对照形状 | 38 | #9 列 |
| 分词器 chat 模板 | 14 | 未覆盖 |
| 随机数据顺序 | 18 | 未覆盖 |
| 充分臂同一性指标 | 22 | #8 列 |
| 35B 环境验证 | 08 | #14 列 |
