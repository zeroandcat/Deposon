# -*- coding: utf-8 -*-
# 队207 帐册收账批处理窗（batch-XXVI）·段体生成（查理席·案头·0 机面 0 凭据）
import os, re, json, time, hashlib, subprocess
H = '/home/z/my-project'
W = H + '/agents/6af678a0a4cfe601fbc337d2/win_ledger207_20261221'
def sha16(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()[:16]
def nlines(p):
    return open(p, 'rb').read().count(b'\n')
def mt(p, fmt='%m-%d %H:%M'):
    return time.strftime(fmt, time.localtime(os.stat(p).st_mtime))

# ---------- ev01 窗始锚 ----------
ev01 = [
 ('GOAL.md（v3.569·15:20 版·窗始磁盘实读）', 'GOAL.md'), ('README.md（v7.5xx 窗始版）', 'README.md'),
 ('令源·队201 验收回执 §三.2', 'handover/回执_主控_队201验收_20261221.md'),
 ('令源·队201 K1（§五 L282 行位）', 'handover/阿兰_队201_全史广谱回捞列单_20261221.md'),
 ('先例·批二十四期 K1', 'handover/查理_帐册收账批二十四期_20261218.md'),
 ('先例·批二十四期 K2', 'handover/回执_查理_队122批二十四期收账窗_20261218.md'),
 ('底本① 实验总索引（队197 增后值）', 'handover/ledger/实验总索引.md'),
 ('底本② 帐树实例_现态快照面（队197 补位后值）', 'shared/帐树实例_现态快照面.md'),
 ('底本③ 派工链登记表（队197 补位后值）', 'shared/派工链登记表.md'),
 ('活跃分册（批二十五期终态·wt_ledger 私区）', 'agents/6af678a0a4cfe601fbc337d2/wt_ledger/底账/活跃分册_P134起_2026_11_11.md'),
 ('帐册共享镜像（V34 止态）', 'handover/帐册_共享镜像.md'),
 ('鲜活例案面（批二十四期轮记态）', 'shared/帐树实例_鲜活例案面.md'),
 ('增列·队203 K1 增列③', 'handover/回执_爱丽丝_队203_推送窗_增列③队221_20261221.md'),
 ('增列·主控回执_队203', 'handover/回执_主控_队203验收_20261221.md'),
 ('增列·剪档 270x', 'handover/归档_两本剪档_增补件_20261221_270x.md'),
 ('队204 终裁单 K1（收账进程列）', 'handover/查理_队204_链毕终裁单_20261221.md'),
 ('RAG 指针（0 触·现值实算）', 'handover/底账树_衍生视图_20261202/rag/rag_current.json'),
 ('积压清单真源（0 触）', 'handover/主控_候条件积压清单_20261208.md'),
 ('看板现尖（承引·0 触）', 'board/值守看板_The_True_Double_Binding.md'),
]
with open(W + '/ev/ev01_window_start_anchor.tsv', 'w') as f:
    f.write('件\tsha16\t行数\t字节\tmtime\t路径\n')
    for label, rel in ev01:
        f.write('\t'.join([label, sha16(H + '/' + rel), str(nlines(H + '/' + rel)), str(os.path.getsize(H + '/' + rel)), mt(H + '/' + rel, '%m-%d %H:%M:%S'), rel]) + '\n')
import subprocess
df = subprocess.run(['df', '-h', '/'], capture_output=True, text=True).stdout.strip().split('\n')[-1]
scan = json.load(open(W + '/ev/ev02_receipts_scan.json'))
scan_t = time.strftime('%Y-%m-%d %H:%M', time.localtime(os.stat(W + '/ev/ev02_receipts_scan.json').st_mtime))

# ---------- 逐例收账表 ----------
# （验收例号, 队, 结论）例号＝回执自载·缺载者按 GOAL v3.569 §4.1 条 13 例号链（如实注）
rows = [
 (252, 169, '全新重制稿毕（12 页·可编译）·帐册批二十五期并收·投稿/arXiv 0 行使候 PI 令'),
 (254, 189, '全线门审第七度窗 success 全达致（第 239 例窗）'),
 (256, 190, '看板 V32 续记窗二 success·三项判达皆达'),
 (241, 191, '计划书线承引刷正＋件25 载体落装 success·出列'),
 (267, 192, 'rc.4 真主机不挂载→止损不发＝success（发版未达如实注·缺-4 不销记）'),
 (268, 193, 'LLM 在环消融臂跑通取可复算读数 success·宽读 LLM 面未证如实注'),
 (284, 194, 'QMC2 h18/h36 同点双跑 digest 与队160 在册逐位相等＝「A 相等态」success'),
 (287, 196, '卡时段账补记入账 success·增量账单未在档→条件承录 0 入管道'),
 (288, 197, '论文链五件套三件补位＋引文核验 success·Madaan 实错→队221 勘正'),
 (255, 198, '对照系臂预注册修订草稿候选落盘 success·先钉后跑 0 点火·需卡段条件承录'),
 (257, 199, '机2 有卡实锚与点火 success 全达致·4 项 [修正] 自报'),
 (258, 200, '主题「游击」落位窗 success 全达致'),
 (259, 201, '全史广谱回捞列单 success·四型分拣 43 位·成员排程需求直编'),
 (260, 202, '全线门审第九度 success·度数钉定采认'),
 (291, 203, '推送窗 success＝增列③推送达（主仓 094ae7c→7bcc017）·主干面未行使＝主控丢书所致'),
 (295, 204, '链毕终裁单编制 success 全达致·A 节 8 位候 PI 一行族'),
 (300, 205, '三机 u&u 机面行使 success 部分行使（新机独机 0 升级项）'),
 (301, 206, '看板 V32 续记窗三 success·板 1,264 行新尖'),
 (277, 209, 'rc.4 注入适配与实载复验 success 部分达·npm publish 未达 0 publish 0 tag（回执载第 277 例·GOAL 链 278′ 两值并存）'),
 (269, 210, '机1 有卡点火包预备 success·队211 条件无挂'),
 (276, 211, '机1 多点火窗＝SSH AUTHFAIL→0 点火 0 关机·置 failed 出列'),
 (274, 212, '补实验 n=20 预注册修订＋点火包案头 success'),
 (279, 213, '机1 点火窗受阻 fail-loud（认证类第 2 败）置 failed 出列'),
 (281, 217, '机1 三包复入点火Ⅱ受阻合规判达 success·余量不足关机止损'),
 (286, 220, '出网 IP 提取窗 success·IPv6 出口 2 径不可达如实注'),
 (290, 221, '论文稿书目勘正 success·修订 tex/pdf 落盘'),
 (293, 223, '机2 重开实锚窗受阻 fail-loud 合规判达（认证 1 次·目的 0 达）'),
 (296, 224, '机2 三包复入点火Ⅱ success·P1 rc=0＋n=20 RUN_DONE·14:40 关机'),
]
byq = {o['queue']: o for o in scan}
table = []
for ex, q, concl in rows:
    o = byq[str(q)]
    k1 = k2 = None
    for rel, s in sorted(o['hits'].items()):
        if not rel.startswith('handover/'): continue
        base = os.path.basename(rel)
        if not re.match(r'^(查理|鲍勃|爱丽丝|阿兰|戴夫)_队%d_' % q, base) and not re.match(r'^回执_(查理|鲍勃|爱丽丝|阿兰|戴夫)_队%d_' % q, base): continue
        if base.startswith('回执_') and not base.startswith('回执_主控'):
            if k2 is None: k2 = (rel, s)
        elif not base.startswith('回执_'):
            if k1 is None: k1 = (rel, s)
    def cell(t):
        return ('`%s`/%d 行' % (t[1], nlines(H + '/' + t[0]))) if t else '—（回执载值与盘面 0 合位·如实注）'
    if q == 203:
        cellk1 = '`ecf901de9ab5c58d`/35 行（增列③件·主干面 K1 缺）'
        k2 = None
    else:
        cellk1 = cell(k1)
    table.append('| 第 %d 例 | 队%d | %s | %s | `%s`/%d 行·%s | %s |' % (
        ex, q, cellk1, cell(k2), o['sha16'], nlines(H + '/handover/' + o['receipt']), o['mtime'], concl))
tbl = '\n'.join(table)
pending = '未毕/未验收 0 预写＝管道 pending 11 件（队207 本窗→222→214→208→215→216→218→225→226→227→219·GOAL v3.569 §4.1）＝对应窗例号 265/292/275/266/277/278/282/297/298/299/283 一律 0 入账'

# 源件族计
src = [l.rstrip('\n').split('\t') for l in open(W + '/ev/ev03_sources.tsv', encoding='utf-8')][1:]
from collections import Counter
cnt = Counter(r[0] for r in src)
frames = [r for r in src if r[0].startswith('PI帧存')]
frameline = '｜'.join('%s＝`%s`（%s·%s）' % (os.path.basename(r[1]).replace('handover/PI_帧存_', '').replace('.md', ''), r[2], r[5], r[4] + ' B') for r in frames)
clip = ['%sx=`%s`' % (os.path.basename(r[1]).split('_')[-1].replace('.md', ''), r[2]) for r in src if r[0] == '归档剪档']

mir_mtime = mt(H + '/handover/帐册_共享镜像.md', '%m-%d %H:%M:%S')
led_mtime = mt(H + '/agents/6af678a0a4cfe601fbc337d2/wt_ledger/底账/活跃分册_P134起_2026_11_11.md', '%m-%d %H:%M:%S')
t0 = time.mktime(time.strptime('2026-12-20 23:15:37', '%Y-%m-%d %H:%M:%S'))
t1 = time.mktime(time.strptime('2026-12-21 15:24:17', '%Y-%m-%d %H:%M:%S'))
gap_h = (t1 - t0) / 3600

seg = f'''【帐册注记批二十六期·队207 帐册收账批处理窗（batch-XXV 后轮面·查理-论文主笔·帐册执笔席兼收账官位·实体 6af678a0a4cfe601fbc337d2·2026-12-21 15:20→15:3x·案头窗 0 开机 0 GPU 0 SSH 0 机面 0 凭据 0 push）

**令源与底本**：主控任务书【[修正·主控重建]·队207 帐册收账批处理窗（batch-XXVI·第 265 例·尾置）】＋令源底本＝`handover/回执_主控_队201验收_20261221.md` §三.2「帐册镜像止于 batch-XXV·其后轮面未入册→新立队207 帐册收账批处理窗（查理·收账官·尾置）」〔A.22/A.32 直编〕（`c314684c50b7bc36`〔实算〕/43 行）＋队201 K1 §五 L282 行位（`0a4aa4f486e222e4`〔实算〕/140 行）＋README §二 查理＝帐册收账官位。形制先例＝批二十四期 K1/K2（`9efd9caff71373ff`/59＋`f7e417d7fcd0a773`/40〔均实算〕）。任务书原书于队221 验收轮供料注 edit 中整值替换丢失（主控自错）→本轮按队201 §三.2 直编源重建＝0 执行损失如实注。

**〇、四源首查（批期号核·0 臆编）**：S1 帐册现行批期＝**注记批二十五期**（本体 L13338 批头「帐册注记批二十五期」·本体现值 `b22ada2b31fa570b`〔实算〕/13,389 行/6,957,630 B＝队169 K1 #40 承引值逐位合）→本期＝**批二十六期**。S2 镜像现值＝`7cc9e63a67a628cf`〔实算〕/71,153 行/42,503,608 B（V34 段止注 L71151 在档）。S3 三底本＝实验总索引 `a6599dfc03e0d88b`/220 行·快照面 `69e3b7d909130ea6`/39 行·登记表 `88d956efb2ef6918`/43 行〔均实算＝队197 增后值逐位合〕。S4 令源/先例两件指纹见上·两本窗始磁盘实读＝GOAL v3.569 `f048dce6ad5b8af9`/114 行＋README `cb7f4b7c6f878c8d`/133 行（≤120/≤150 硬上限达标·本窗两本 0 触）。

**一、门核两面（达否两面分治·0 代追认 0 销记）**：
- **①-a 编排位＋本窗条件核＝达**：GOAL v3.569 §4.1 队207 现队首（第 265 例·条件空·磁盘实读）＋队201 验收 §三.2 直编行在册＋收账官位＝查理〔README §二〕＋三底本指纹与任务书载值逐位合＝门达。
- **①-b 本窗停更域实态核＝实**：批二十五期段落盘时点＝镜像 mtime {mir_mtime}／本体 {led_mtime}〔实算〕→本窗开窗扫描 {scan_t}＝停更 ≈{gap_h:.1f} h 段·增量域源件 **{len(src)} 件**〔ev03_sources.tsv·mtime > 12-20 23:15·族计＝主控回执 {cnt['主控回执']}／执行回执 {cnt['执行回执']}／handover 件 {cnt['handover件']}／归档剪档 {cnt['归档剪档']}（243x–277x·{clip[0]}→{clip[-1]}）／shared 件 {cnt['shared件']}／experiments 件 {cnt['experiments件']}（7 目录＋顶层 1·非 .md 数据面不入索）／board {cnt['board件']}／PI 帧存 {cnt['PI帧存(仅件名指纹)']}〕·0 漏轮声明限「mtime 口径」。
- **①-c 收账域界两口径如实并列（勘正权 PI·0 席侧重编号）**：任务书承引「第 257 例起至行使时已验收例止」vs 实域从宽＝停更 23:15 后落盘的回执 29 件含第 241/244/252/254/255/256 例六例（mtime 12-20 23:24→12-21 13:10·晚于批二十五期段体 receipts 台账末件队177 22:53 且不在其 56 件内）→本段**从宽收账 29 例**（沿批二十四期「承引域 vs 实域」先例径·0 漏例）。{pending}。

**二、逐例收账表（29 验收例·验收例号以回执自载为准〔缺载者按 GOAL 条 13 链〕·队号→K1/K2/回执指纹〔实算〕→一句结论；K1/K2＝回执载值↔盘面 sha16 对表合位·行数本窗实算；结论以各回执自载为准·本段 0 转述判定）**：

| 验收例 | 队 | K1 | K2 | 回执（sha16/行·mtime） | 一句结论 |
|---|---|---|---|---|---|
{tbl}

**三、PI 帧族（8 件·仅件名＋指纹＋字节〔实算〕·帧存件一律 0 开读〔A.17〕·凭据帧内容 0 抄录 0 复述；兑付去向＝各主控回执自载）**：{frameline}

**四、收账域增列与供料注（任务书增列段·溯源→现态→去向）**：
- **队203 推送窗已出列（第 261 例窗·第 291 例验收达·爱丽丝）**＝主仓 `zeroandcat/Deposon` main `094ae7c`→`7bcc017`→`5a64eeb`〔本窗 git log 直取＝磁盘现态〕·论文线修订稿 `docs/experiments/win_bib221_20261221/post/` 首次入仓为现行稿（修订 tex `55cea0193bfd5dfb`/369＋pdf `b5725c30007d86a5`〔承引 K1 增列③〕）＋handover 增量 56 件镜像（13aded3 后非内部件 48＋供料注 4＋鲍勃在途 8）·余项（win_paper169 其余件／handover 历史未镜像 ≈300 件／积压清单镜像等六位）→**队222 残余镜像补齐推送窗（第 292 例·在管道）**＝K1 增列③ `ecf901de9ab5c58d`/35 行＋主控回执_主控_队203验收_20261221 `f4abd931422efc62`/30 行＋剪档 270x `015802094e492291`/31 行〔均实算〕。**三底本主仓镜像现态＝0 件在仓**（`git ls-files` 按三名 0 命中）→同步/推送归队222·本窗 0 push 如实注。
- **队151「补一行验收注」＝主控已钉乙读＝0 补**（队201 验收 §三.3：随链验收面已承载·甲读不采·本条销记候选；队204 终裁单 A-8 同载）如实注·本段 0 补写。
- **收账进程列**＝队203 推送窗 已出列（291）／队222 残余镜像补齐推送窗 编立在管道（pending）／队204 终裁单 已出列（295·K1 `a9d1892b29ff6a3f`·A 节 8 位候 PI 一行）——任务书载「队204 在管道」为编窗时态·现态已出列如实注。

**五、机面态转承（GOAL v3.569 §4.2 承引·本窗 0 机面触 0 新锚 0 复述旧锚）**＝机1/机2 已关机·新机无卡开机态（队205 14:56 实锚·主控 0 自探）·重开归平台侧〔A.37〕·0 常设定时〔A20〕。

**六、五件套刷新落位（任务书②·先例口径·主写位唯一防双写〔C.11〕·增后指纹与恒等实证见 K1 §四台账·本段 0 自嵌）**：①活跃分册＝批二十六期段 append（增前 `b22ada2b31fa570b`/13,389 行·前缀 head-c 恒等断言先行）②帐册共享镜像＝V35 段照录（增前 `7cc9e63a67a628cf`/71,153 行·照录面 ↔ 本体段 cmp byte-identity）③实验总索引＝**R14 段** append（增前 `a6599dfc03e0d88b`/220 行·前缀恒等·覆盖差集 12-19 01:3x→12-21 15:2x 实验域事件＝R13 段缺位注②「候收账官窗随批增记」兑付）④帐树实例_现态快照面＝**R23 段** append（增前 `69e3b7d909130ea6`/39 行·R22 版＋队197 补位段原态 0 触留于上·R22→R23 推进）⑤派工链登记表＝**R22 段** append（增前 `88d956efb2ef6918`/43 行·R21 版＋补位行 0 触·R21→R22 推进）＋鲜活例案面轮记 append（增前 `965ec0238eaa4035`/42 行）。**径择如实录**＝快照面/登记表件类声明「整块重写·前态留档」vs 任务书红线「append-only·前缀恒等直证」两读→本窗取任务书 append-only 增行径（旧版整块留于上＝前态自留档·0 删行·R 号照推进）＝勘正候选。镜像域＝三底本增后副本落窗域 mirror/（cmp rc=0）·主仓镜像同步归队222。RAG 面 0 触（指针 `a02cefa2cf183b0c`/例号 101 现行·本窗实算核合·再锚候 RAG 执行窗沿例）。

**七、勘正候选与如实注（勘正权 PI·0 席侧定谳·0 编造·缺档 0 补造）**：①收账域界两口径并列（§一①-c）；②例号面两本与回执不逐位对齐（例号载值以回执为准如实注）＝队209 验收回执自载第 277 例 vs GOAL 条 13 链 278′；队193 验收回执自载第 268 例（GOAL 条 13「队193＝244」为窗号）且 268 同时为队209 窗号；队206 窗 264/验收 301/第 268 例双载＝两值并存 0 洗史·勘正权 PI/主控；③队203 主干面未行使＝主控任务书整值替换丢失所致（主控自错）·本窗任务书亦为重建件；④本地 overlay 盘 100%·余 271 MB（任务书「≈300 MB→df 核」·小件落盘可行·如实注·大件写入须先清）；⑤快照面/登记表「整块重写」vs「append-only」两读取 append-only（§六）；⑥K1 合位缺位件如实列于表（回执载值与盘面 0 合位＝件经 [修正] 追加或命名非「队N」式·0 补造）；⑦PI 帧 verbatim 0 抄录（凭据帧在列·A.17）；⑧主控回执行数按 wc -l 口径（末行无换行计数差 ±1 如实注）；⑨批二十五期段体未提交态（wt_ledger dirty=1·队169 blob/commit 未做）本窗处置见 K1 §四。

**八、源件指纹台账指针**＝窗域 `agents/6af678a0a4cfe601fbc337d2/win_ledger207_20261221/ev/ev03_sources.tsv`（{len(src)} 件·sha16＋行数＋字节＋mtime〔实算〕）＋ev01 窗始锚族 {len(ev01)} 件＋ev02 回执扫描 {len(scan)} 件（回执载值↔盘面对表）＋MANIFEST。
'''
open(W + '/ev/seg_b26.md', 'w', encoding='utf-8').write(seg)
json.dump(dict(rows=rows, pending=pending), open(W + '/ev/rows_b26.json', 'w'), ensure_ascii=False)
print('seg lines', seg.count('\n'), 'bytes', len(seg.encode()), 'sha16', sha16(W + '/ev/seg_b26.md'))
print('src', len(src), dict(cnt)); print('df', df)
print(tbl)
