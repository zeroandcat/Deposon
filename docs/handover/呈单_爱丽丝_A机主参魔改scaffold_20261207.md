# 呈单_爱丽丝_A机主参魔改scaffold_20261207（候选态·呈单不实装）

> **席**：爱丽丝-算法架构师｜**窗**：Qwen-35B-A3B 权重拉取窗·扩围④（PI 12-06 23:48:26 令＋00:22:33「A机即转无卡」声明＋00:33:10 扩面令「配置A机含模型及量化或主参魔改·如果量化魔改足矣则考虑降容省预算」兑付·主控任务书扩围③④⑤）
> **性质**：**候选态呈单——0 实装 0 动已验代码 0 点火**（无卡态·GPU 面全候 PI 有卡令）｜逐分时戳留痕｜append-only 新立件｜0 编造（承引值全沿在册件·0 预填）｜**判读/释义/钉定/点火/降容/预算权全归 PI·0 代裁**
> 承引底本＝PR_35B 正式件 `6c083c7159de0cd7`＋钉定面补录 `c04c3fe3a881b763`〔②③⑤钉定值维持 0 重钉〕＋爱丽丝_A800单卡35B支持性求证 `e2e6d665bdd4b73b`＋阿兰_GPU平台备选调研候裁单 `5aa914c650f0b72b`＋新机双机核验回执（12-07 00:1x）

---

## §一 现态面（本窗实测·A 机 westc:38845·无卡模式）

| 项 | 实测 | 承引/差异注 |
|---|---|---|
| 栈 | Python 3.12.3＋torch 2.7.0+cu128（CUDA 构建）＋**transformers 5.26.0（本窗装·CPU 侧）**＋safetensors 0.8.0＋modelscope 1.36.3＋git/git-lfs | 35B 双门槛 CPU 侧全齐（≥3.11 ✓／≥2.6 CUDA ✓／≥5.26 ✓）；**GPU 门槛＝无卡态不可验·如实列候有卡令** |
| 底座（在拉） | /root/autodl-tmp/Qwen4-35B-A3B＝Qwen/Qwen4-35B-A3B BF16 全仓 55 件·黄金对表口径＝**113,675,757,281 B**（钉定面补录 reconcile 先例·manifest↔实存 55/55 ALL-PASS 口径承引） | 摩尔机先例路径＝/root/autodl-tmp/models/Qwen4-35B-A3B（符号链接态）——**A 机是否沿同构组织·0 擅建·候 PI 一行**（软链属文件面操作·仍以呈单呈之防 competing 口径） |
| 训练生态 | LLaMA-Factory 在机（/root/LLaMA-Factory·镜像内置）＋accelerate 缺位（12-06 摩尔机先例同态·「不盲装」承录） | 执行窗装否候令 |
| 机面 | 2× RTX 4090 48G（有卡态·核验窗实录）＝总显存 ~96GiB；现无卡模式 | 与摩尔机 MUSA 栈面差异如实注＝**A 机为 CUDA 栈**（12-06 栈手术教训「torch_musa 公网无通道」在 A 机不适用·栈面风险面结构性降低·0 判读只录事实差） |

## §二 主参魔改 scaffold 候选结构面（四层·全部候选态·0 实装）

**魔改目标语义承录（0 释义）**：PR_35B 窗验收唯一标准 verbatim＝「qwen架构魔改至符合设计二象全双绑的外置deposon-memory层期望」（PI 12-04 14:41:57 帧·GOAL §二⑰ 承录）·「模型与底座全双绑」＝读法甲两清单框架（35B-① 承位）。

1. **config 层（候选）**：Qwen4MoeForConditionalGeneration 架构参数面（num_hidden_layers／num_experts 系／hidden_size／intermediate_size／GQA 头面）＋deposon-memory 外置层挂接位（架构设计件 `d2a3b1c2a74237f9` 差距表 K-A…K-G 对位）——改动值系 35B-②③⑤ 钉定值域＋K 系钉定权 PI·**本窗 0 预填 0 代拟**。
2. **权重手术层（候选·纯 CPU 可预演面）**：safetensors 33 分片按 target config 抽层/抽专家/张量映射（index.json weight_map 重写＋shard 重组）——CPU 可行（safetensors 纯 CPU 读写·本窗 verify_shards.py 已备读侧）；**手术脚本 0 编写实装·候 PI 令**（呈单态）。
3. **绑定面（候选）**：binding_face_a/b 两清单（configs 面·读法甲）＝「模型·底座各自两清单·两份绑定面」——沿钉定面补录 §二承位·清单生成候执行窗。
4. **执行面（候选·需 GPU）**：LLaMA-Factory 径／deepen_r33 已验代码径（**0 动红线域**·新增面限编排/wrapper/配置面候选沿 PR_CONT §四先例）＋执行形态先例承录＝双卡手工流水切分＋梯度搬迁 CPU＋SGD-momentum CPU 态（12-06 摩尔机择优实录·CUDA 栈面可否沿用/改优·候有卡门核）。

## §三 CPU 可预演面 vs 需 GPU 面（如实列·候有卡令）

| 面 | 无卡态（现） | 有卡态（候 PI 令） |
|---|---|---|
| 底座完整性（verify_shards.py·index+header+sha256 抽核） | **可执行·本窗已备** | — |
| GGUF 转换（量化面·§四） | **CPU 可行径·已呈单**（执行与否候令） | — |
| config 读取/结构静态面 | 可执行 | — |
| 权重手术 CPU 预演（分片重组演算） | 理论可行·**0 实装候令** | 手术后真值核 |
| 前向验证／CUDA kernel 构建／smoke 20×3／训练点火 | **不可（0 GPU 类操作红线）** | **全候有卡令·PI 一行即启门核** |

## §四 量化面 CPU 可行径（扩围③·呈单态）

- **径 a·官方 FP8 权重直拉**：Qwen/Qwen4-35B-A3B-FP8 官方量化版在架（56.05 GiB·核验窗实算）——modelscope/hf 径现成·增量拉取与否候 PI（**非转换·系另一仓**·0 擅拉）。
- **径 b·GGUF 转换（CPU）**：llama.cpp convert_hf_to_gguf.py＋Qwen4 MoE 支持承录（A800 求证件〔L1〕「官方 GGUF/llama.cpp day-0」）＋unsloth GGUF 量化版第三方仓多件在架（核验窗 §五①）——本窗 **0 clone 0 转换**（llama.cpp ~百 MB 级＋转换 CPU 数小时级·且属「量化魔改」实质动作·候 PI 一行）。
- **径 c·bitsandbytes 4-bit（QLoRA 侧）**：兼容性 AMBER 注承录（「Bitsandbytes 对 MoE 4-bit QLoRA 支持不完善」〔L3〕·Qwen4 支持态 0 直证）——装否候有卡窗。
- 权重完整性准备件＝/root/verify_shards.py 已落机（index+header+sha256 抽核·纯读 0 GPU·语法自检过）✓。

## §五 降容证据面一行（扩围⑤·呈 PI·0 代裁 0 擅降容）

沿 A800 单卡求证件 `e2e6d665bdd4b73b` GREEN 径＝**INT4 量化 32–38 GB（GREEN）／QLoRA 4-bit 34–44 GB（GREEN 显存面＋兼容 AMBER 注）／FP8 61–66 GB（GREEN·边界余量注·A800 Ampere 无 FP8 核→存储反量化算 bf16·引擎支持面 0 实测注）**；对照 bf16 全量 117–122 GB（RED）／LoRA 主参 73–78 GB（AMBER 边界态）。**对 A 机现役 2×4090 48G（96GiB）口径**＝全量微调不可·INT4/QLoRA 单卡可容·FP8 双卡可容。单价面沿调研单 `5aa914c650f0b72b`（4090-48G×2＝0.0475 元/GB·时性价比首档·A800 80G ¥5.59/时档在录·B 机 3090 已弃承录）。**降容与否/量化魔改足矣与否/预算权＝PI 亲裁·本窗 0 降容动作 0 代裁。**

## §六 候 PI 位（一行即裁·0 催）

1. 底座落位组织：A 机沿摩尔机先例建 models/ 符号链接与否（0 擅建·呈单态）。
2. 官方 FP8 量化仓增量拉取与否（56.05 GiB·数据盘余量足）。
3. GGUF 转换窗（llama.cpp clone＋convert·CPU 数小时级·0.1 元/时）启否。
4. 权重手术脚本实装令（CPU 预演态）。
5. 有卡窗令：GPU 门槛验证＋35B 装载冒烟＋魔改训练窗（PR_35B 钉定值域承位·②③⑤ 0 重钉沿）。
6. 降容三径（INT4/QLoRA/FP8）择向·量化魔改足矣与否——降容省预算判断权 PI。

——爱丽丝-算法架构师｜2026-12-07 05:5x（Asia/Shanghai）｜Qwen35B 拉取窗扩围④⑤伴生呈单（主件回执 handover/爱丽丝_Qwen35BA3B拉取回执_20261207.md 随下载毕后落）｜0 实装·0 动已验代码·0 GPU 类操作·凭据 0 落盘 0 复述｜显式席名
