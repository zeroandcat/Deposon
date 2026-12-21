# 回执·爱丽丝-算法架构师｜npm publish 收口窗（PI 12-09 13:31:58 npm token 帧兑付）

- 执行席：爱丽丝-算法架构师
- 窗开：2026-12-09 14:37:00（系统帧）·窗毕：2026-12-09 14:5x
- 派工源：主控 13:50:18（token 帧→积压「npm publish 候 token」位令源·1208 候裁单 B 束＋12-09 08:59 批裁沿位＋v616 候 PI 位④）
- 环境面：0 开机 0 GPU 0 SSH 0 机面·纯 registry/git 只读＋npm publish 网络面·node v24.21.0 / npm 11.19.0（与在册 vS-6 窗环境逐位同＝环境验证不变口径）

## 一、凭据径

- 真源＝PI 12-09 帧群史原帧回捞命中：createdAt **2026-12-09T13:31:59+08:00**（任务书作 13:31:58·秒级差如实注·同帧认）·sender＝壳亘域的转轮君（PI）·content 形态＝npm_ 前缀单值·0 文字说明。
- 纪律：env 注入单呼用毕弃（publish 二试同呼内 export→用毕 unset）·0 落盘 0 复述 0 硬编码·0 用旧 token（旧径 11-30 11:41:38 帧已超 C7 轮换期·未用未试）。
- 残留核五面实测 0：env（窗毕 grep 0）／~/.npmrc（仍仅 prefix 行）／npm debug logs（首试＋二试两 log 全树扫 0 命中）／bash history（0 命中）／私区 staging 目录（0 命中）。

## 二、门控核（C-5）

C-5＝双审＋消融过闸〔PI 12-07 08:39 帧 npm publish 残余域定义〕——过闸态在册成立：12-09 13:25:43 窗（回执 `63cf7ce6c437f41a`·主控验收毕 13:28）＝机械腿 M1 36/36＋M2 VERIFIED＋M3 13/13＋selftest 18/0/1×2＋M4 11/11＋kimi 腿 try1 200/145.3s PASS×3→「双审一致·过闸」。本窗 token 帧到即行使·0 抢跑（过闸先于 token 帧成立）。

## 三、对象与版本形态（按在册执行·0 擅择 0 擅发新版）

- 对象＝**dsh-plugin-deposon@0.1.0-preview.15**：tag `v0.1.0-preview.15`（annotated `ca4ac0ec`→版本提交 `7d8ecb1`·12-09 03:1x 窗已推送远端）＋GitHub release id `474206761` 同批〔在册〕。
- 版本面两义如实注：publish 对象按在册执行＝preview.15 release 同批态；**CHANGELOG commit `bdd8884`（docs-only·本地 main HEAD·0 push 候 PI）0 并入本包**（包体源＝tag `7d8ecb1` 树·`bdd8884` 不在其中）——v616 位②「CHANGELOG push」独立候 PI·0 搭车 0 撞车；0 擅发新版（0.0.x／preview.16 等均未动）。

## 四、包体构建（沿通过版打包径）

1. 净室导出：`git archive 7d8ecb1` 只读导出 91 件（staging 私区）↔ 通过版打包件 clean91 tgz（handover/dsh-plugin-deposon-0.1.0-preview.15-clean91-20261208.tgz·335,966 B·sha256 前 16 `c27a66319b494b4d` 在册锚）**diff -rq 逐位恒等 exit 0**。
2. npm pack：入包 83 件·335.1 kB——package.json `files` 白名单（在册件 0 触）npm 径语义滤除 git 面 8 件＝`.dockerignore`／`.github/workflows/ci.yml`／`.github/workflows/publish.yml`／`.gitignore`／`.i18n.yaml`／`HANDOFF.md`／`docker/Dockerfile.runtime`／`tests/test_update_path.mjs`（清单逐件在录）；**0 外溢件**（npm 包有而 clean91 无＝0）·0 pyc·纯净标准沿。
3. tarball：`dsh-plugin-deposon-0.1.0-preview.15.tgz`·**shasum `c4f99088b9889c7a3075a0b4a97532fa5ad77520`**·integrity `sha512-WCW8gVd0cFGKx[...]I9+SV6Coqa8QA==`。

## 五、publish 行使面

- **首试 14:40:54 rc=1**：npm 11 政策闸「prerelease 版本必须显式 --tag」＝0 秒本地拒·非 2FA/OTP 闸·未达 auth 面·0 擅绕题外·debug log 0 凭据残留（留档 ~/.npm/_logs/2026-12-09T06_40_54_379Z-debug-0.log）。
- **二试 14:41:15→14:41:20 rc=0·耗时 5s**：`--tag latest`（在册 A②=a「dist-tag latest 备档」沿册显式行使·npm 政策强制显式化即由本裁承载）→ `+ dsh-plugin-deposon@0.1.0-preview.15`·registry 应答「being processed」。
- **2FA/OTP 闸：未遇**（token 直通＝automation 型·与 PI 12-06 20:1x 候面选项 a「bypass-2fa 粒度 token」形态合向·账号归属实证 `_npmUser zeroandcat`）。

## 六、registry 终态（匿名回读核）

- dist-tags：`{latest: '0.1.0-preview.15'}` ✓
- versions：`['0.0.0-stage', '0.1.0-preview.15']`
- preview.15 shasum＝`c4f99088b9889c7a3075a0b4a97532fa5ad77520`＝本地包**逐位同** ✓·integrity 同值 ✓
- tarball：https://registry.npmjs.org/dsh-plugin-deposon/-/dsh-plugin-deposon-0.1.0-preview.15.tgz
- 包页：https://www.npmjs.com/package/dsh-plugin-deposon
- 时戳：time.created **06:41:20.170Z**（＝publish 完成时刻逐秒同）·time.preview.15 06:43:27.525Z（处理毕）·maintainers `[zeroandcat]`
- 退避轮询实录：14:43:02 首查仍占位态→14:43:47 真版本浮出（处理期 ~2.5 min·45s×2 轮·非快速轮询）。

## 七、0.0.0-stage 占位如实录（npm 侧产物·非本席造）

- 性质：npm staged publishing 处理期占位——description「Temporary package placeholder for staged publishing」·created＝06:41:20.170Z＝本席 publish 时刻逐秒同·maintainer＝zeroandcat·shasum `76ca35d5…`（占位体）。
- 终态仍在 versions 列（npm 未自动清除）·**占位 unpublish 与否候 PI 一行·0 擅动**（publish 范围红线·unpublish 属另一 publish 面动作）。

## 八、两义如实注（判读/翻案权全归 PI）

1. **「publish 放行」读法**：PI 帧仅 token 值·读法依据＝候裁面 token 位（1208 候裁单 B 束 npm ENEEDAUTH＋12-09 08:59 批裁沿位「npm publish 候 token 帧」＋v616 位④）＋C7 每日轮换制沿·主控 13:50:18 读法已呈同径。如 PI 实意＝仅轮换备用→一行即撤 0 追究；**已耗面如实报＝publish 一次成功**（registry 终态 preview.15 在案·撤径＝npm unpublish〔72h 政策窗内可行〕·行使权 PI·0 擅行）。
2. **dist-tag 面**：npm 11 政策强制 prerelease 显式 tag→沿在册 A②=a「dist-tag latest 备档」（11-30 20:07 裁）行使 `--tag latest`·**prerelease 占 latest 的语义张力如实注**（`npm i dsh-plugin-deposon` 直得 prerelease·翻案权 PI·`npm dist-tag` 修正一行即改·0 擅改）。
3. **0.0.0-stage 占位处置**：候 PI 一行（§七）。

## 九、红线自查

- 三 main 0 触：主仓 `30f228d`／私仓 `f11a559`／插件仓本地 HEAD `bdd8884`·origin/main `ed8b27b`（本地远端逐位同）——本窗 0 commit 0 push 0 force。
- tag 0 动：`ca4ac0ec` 本地与远端同值（匿名 ls-remote 回读 rc=0）·release `474206761` 0 动·CHANGELOG 0 动（`bdd8884` 原样本地）。
- v601/v616 已兑付位 0 重做 0 搭车：publish 范围仅 npm 位（v616 位②③⑤⑥及 0.0.0-stage 处置等他候 PI 位 0 并入）。
- 凭据扫检：回执本件写毕复扫 token 模式 0 命中·0 值落盘 0 复述 0 回显；插件仓 dirty=0。
- append-only：本件新立·在册件 0 触；0 编造（各值落笔前实算）。

## 十、私区留证

`agents/6af675ea2ac8b49dca4b0351/npm_publish_staging_20261209/`＝净室导出树 91 件＋clean91_ref＋npm 包 tgz（shasum 同上）·0 凭据·0 机面。

## 十一、候 PI 面（一行即裁）

1. 「publish 放行」读法追认·或仅轮换备用→撤径行使一行（§八.1）；
2. 0.0.0-stage 占位 unpublish 与否（§七）；
3. dist-tag latest 维持或改（§八.2）；
4. npm 包页后续面（readme/metadata 增补等）有无要求（0 擅动）。

——爱丽丝-算法架构师（本件 0 自嵌指纹·0 token 值）
