#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""队168 架构对比图制备器（戴夫-格式专家·窗域 win_arch168_20261220）

结构面真源（0 转述·0 另起炉灶）：
  - handover/爱丽丝_魔改主干级实现算法与最小实现验证方案_20261219.md（队147 准备案·cf4aca333089bf6e／254：§二 机制定义／§2.4 数据流／§3.3–3.4 判据与判死线／§五 守正对表）
  - handover/爱丽丝_队152_MVP-V1实机行使窗_20261220.md（队152 K1·94038747cf042a2d／99·含队165 勘正注现值 105 行：MVP-V1 实锚 added=5／成员行／调制形制／预注册值面）
  - handover/爱丽丝_架构对比图开源行使_20261216.md（队44 K1 §二 基座公面 config 对表沿）
输出：figures/ 下 svg → pdf（cairosvg）→ png 2×（预览）·同脚本连续运行输出逐位一致（0 时间戳 0 随机）
纪律：0 自称 SOTA·0 元对话·命名承魔改缀 habit-cell-deposon（候选态·PI 1219 2113 帧追认达钉定）·值面（θ/α/β/T/聚类/束数）0 预填·文字宽度门（fitw）越界即 fail-loud
"""
import hashlib, os, sys
# 可复现径：cairo PDF 创建时间取 SOURCE_DATE_EPOCH（钉＝令源帧 PI 2026-12-20 10:43:34 +08:00）·同脚本连续运行输出逐位一致
import datetime as _dt
os.environ["SOURCE_DATE_EPOCH"] = str(int(_dt.datetime(2026, 12, 20, 10, 43, 34,
                                                      tzinfo=_dt.timezone(_dt.timedelta(hours=8))).timestamp()))
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures")
os.makedirs(OUT, exist_ok=True)

# ---------- palette ----------
C_BASE_F, C_BASE_S = "#F3F4F6", "#6B7280"      # 基座既有（0 触）
C_CANON_F, C_CANON_S = "#E8EEF7", "#4F6D8F"    # canon 继承位（既有设计·0 改写〔A.27〕）
C_CELL_F, C_CELL_S = "#FFF1E0", "#D9480F"       # CELL-α 新增/差异位
C_HAR_S, C_HAR_F = "#2563EB", "#EFF6FF"        # 外置 harness 插件（活面·0 触主干）
C_ARROW = "#374151"
C_INK, C_INK2 = "#111827", "#4B5563"
C_LANE_F = {"fwd": "#F0F9FF", "set": "#F5F3FF", "bwd": "#F0FDFA"}
C_LANE_S = {"fwd": "#7DD3FC", "set": "#C4B5FD", "bwd": "#5EEAD4"}
KIND = {"base": (C_BASE_F, C_BASE_S), "canon": (C_CANON_F, C_CANON_S),
        "cell": (C_CELL_F, C_CELL_S), "har": (C_HAR_F, C_HAR_S)}

F_ZH = "Noto Serif SC"
F_EN = "Liberation Sans"
F_MONO = "Sarasa Mono SC"


_FONT_FILES = {
    ("Noto Serif SC", False): "/usr/share/fonts/truetype/noto-serif-sc/NotoSerifSC-Regular.ttf",
    ("Noto Serif SC", True): "/usr/share/fonts/truetype/noto-serif-sc/NotoSerifSC-Bold.ttf",
    ("Liberation Sans", False): "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ("Liberation Sans", True): "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ("Sarasa Mono SC", False): "/usr/share/fonts/truetype/chinese/SarasaMonoSC-Regular.ttf",
    ("Sarasa Mono SC", True): "/usr/share/fonts/truetype/chinese/SarasaMonoSC-Regular.ttf",
}
_FONT_CACHE = {}


def est_w(s, size, bold=False, family=None):
    """字宽实测（PIL ImageFont·按字体族/字重）·CJK 字符按 1em 计·仅用于宽度门与标签底衬"""
    from PIL import ImageFont
    key = (family or F_ZH, bold, size)
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(_FONT_FILES[(family or F_ZH, bold)], int(round(size * 4)))
    f = _FONT_CACHE[key]
    w, run = 0.0, ""
    def flush(run):
        return f.getlength(run) / 4 if run else 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            w += flush(run) + size
            run = ""
        else:
            run += ch
    return w + flush(run)


class SVG:
    def __init__(self, w, h, size_in=None):
        self.w, self.h = w, h
        self.parts = []
        if size_in:   # 论文版式：宽高同比缩放（0 变形）
            wa, ha = f"{size_in:g}in", f"{size_in * h / w:.4f}in"
        else:
            wa, ha = f"{w}px", f"{h}px"
        self.parts.append(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{wa}" height="{ha}" viewBox="0 0 {w} {h}">')
        self.parts.append(
            '<defs>'
            '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{C_ARROW}"/></marker>'
            '<marker id="arrc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{C_CELL_S}"/></marker>'
            '<marker id="arrh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{C_HAR_S}"/></marker>'
            '</defs>')
        self.parts.append(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#FFFFFF"/>')
        self.overflow = []

    def fitw(self, text, size, maxw, tag="", bold=False, family=None):
        """文字宽度门：实测宽 > 容器宽即记录（main 末统一 fail-loud）"""
        w = est_w(text, size, bold, family)
        if w > maxw:
            self.overflow.append((tag, round(w, 1), maxw, text[:40]))

    def rect(self, x, y, w, h, fill, stroke, sw=1.2, rx=8, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def box(self, x, y, w, h, kind="base", rx=8, sw=1.4, dash=None):
        f, s = KIND[kind]
        self.rect(x, y, w, h, f, s, sw, rx, dash)

    def t(self, x, y, s, size=15, anchor="start", weight="normal", fill=C_INK, family=None, italic=False, maxw=None, tag=""):
        fam = family or F_ZH
        it = ' font-style="italic"' if italic else ""
        if maxw is not None:
            self.fitw(s, size, maxw, tag or s[:12], weight == "bold", fam)
        self.parts.append(
            f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{fill}"{it}>{escape(s)}</text>')

    def mono(self, x, y, s, size=13, anchor="start", fill=C_INK, maxw=None, tag=""):
        self.t(x, y, s, size, anchor, "normal", fill, F_MONO, False, maxw, tag)

    def lines(self, x, y, arr, size=14, lh=20, anchor="start", fill=C_INK, weight="normal", family=None, maxw=None, tag=""):
        for i, s in enumerate(arr):
            self.t(x, y + i * lh, s, size, anchor, weight, fill, family, False, maxw, tag)

    def line(self, x1, y1, x2, y2, color=C_ARROW, sw=1.4, dash=None, marker=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = f' marker-end="url(#{marker})"' if marker else ""
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{d}{m}/>')

    def path(self, d, color=C_ARROW, sw=1.4, dash=None, marker=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        m = f' marker-end="url(#{marker})"' if marker else ""
        self.parts.append(f'<path d="{d}" stroke="{color}" stroke-width="{sw}" fill="none"{ds}{m}/>')

    def pill(self, x, y, w, h, text, size=12, weight="normal", maxw=None):
        self.rect(x, y, w, h, "#FFFFFF", C_CELL_S, 1.1, h / 2)
        self.t(x + w / 2, y + h / 2 + size * 0.36, text, size, "middle", weight, maxw=maxw, tag=text[:12])

    def label(self, x, y, text, kind="cell", size=12):
        f, st = KIND[kind]
        w = est_w(text, size, True) + 14
        self.rect(x, y - size - 2, w, size + 9, f, st, 1.0, 4)
        self.t(x + 7, y - 1, text, size, "start", "bold")

    def arrow_down(self, x, y1, y2, color=C_ARROW, marker="arr"):
        self.line(x, y1, x, y2 - 2, color, 1.5, None, marker)

    def lane(self, x, y, w, h, key, title, body, tsize, bsize, family=None):
        self.rect(x, y, w, h, C_LANE_F[key], C_LANE_S[key], 1.3, 8)
        self.t(x + 14, y + h * 0.4, title, tsize, weight="bold", family=family, maxw=w - 28)
        self.t(x + 14, y + h * 0.78, body, bsize, fill=C_INK2, family=family, maxw=w - 28)

    def render(self):
        self.parts.append("</svg>")
        return "\n".join(self.parts) + "\n"


# =====================================================================
# 形一：中文全彩版（svg + pdf + png）
# =====================================================================
def build_zh_full():
    W, H = 1800, 1520
    s = SVG(W, H)
    # ---- header
    s.t(40, 46, "基座原架构 vs CELL-α／MVP-V1 魔改架构对比图（habit-cell-deposon·候选态命名）", 30, weight="bold")
    s.t(40, 78, "结构面真源＝队147 主干级魔改准备案（cf4aca333089bf6e／254 行·§二 机制定义／§2.4 数据流／§五 守正对表）＋队152 K1（94038747cf042a2d／99 行·MVP-V1 实机行使实录）·基座公面 config 对表沿队44 K1 §二", 14.5, fill=C_INK2, maxw=1720, tag="hdr1")
    s.t(40, 100, "CELL-α 设计案＝候选态（魔改结构终裁 PI 保留〔A.46〕）·MVP-V1＝冒烟档（Qwen3-0.6B×3 步帽·机制存在性 only·0 外推训练动态）·读数与判定面见队152 K1／主控验收回执 9b9000236dfc5977·0 自称 SOTA", 14.5, fill=C_INK2, maxw=1720, tag="hdr2")
    lx, ly = 40, 128
    for kind, txt in [("base", "基座既有（0 触）"), ("canon", "Deposon canon 继承位（既有设计·0 改写〔A.27〕）"),
                      ("cell", "CELL-α 新增／差异位"), ("har", "外置 harness 插件线（活面·0 触主干）")]:
        f, st = KIND[kind]
        s.rect(lx, ly - 12, 22, 14, f, st, 1.3, 3, "6 4" if kind == "har" else None)
        s.t(lx + 30, ly, txt, 13.5)
        lx += est_w(txt, 13.5) + 70

    PTOP, PBOT = 150, 1208
    # ================= Panel A =================
    AX, AW = 40, 860
    s.box(AX, PTOP, AW, PBOT - PTOP, "base", rx=12, sw=1.6)
    s.t(AX + 18, PTOP + 30, "Panel A｜基座原架构（Qwen3-0.6B·公面 config·0 魔改）", 20, weight="bold")
    x0, x1 = AX + 50, AX + 450          # 主栈 x=90..490
    cx = (x0 + x1) / 2
    rx0, rx1 = AX + 490, AX + 820       # 右列 x=530..860
    rw = rx1 - rx0 - 28
    s.box(x0, 190, x1 - x0, 56, "har", dash="7 5")
    s.t(cx, 212, "外置 harness 插件线（活面·进程外）", 14.5, "middle", "bold")
    s.t(cx, 233, "调温·外置记忆等表达面辅助·0 触主干", 12.5, "middle", fill=C_INK2)
    s.arrow_down(cx, 246, 266, C_HAR_S, "arrh")
    s.box(x0, 268, x1 - x0, 40)
    s.t(cx, 293, "token 流（分词输入）", 15, "middle", "bold")
    s.arrow_down(cx, 308, 328)
    s.box(x0, 330, x1 - x0, 50)
    s.t(cx, 351, "Embedding（vocab 151,936·hidden 1,024）", 14.5, "middle", "bold")
    s.t(cx, 370, "tie_word_embeddings = true", 12.5, "middle", fill=C_INK2)
    s.arrow_down(cx, 380, 400)
    s.box(x0, 402, x1 - x0, 250, "base", sw=2.0)
    s.t(cx, 428, "主干 Transformer decoder（28 层·bf16）", 16, "middle", "bold")
    s.t(cx, 456, "[ RMSNorm → Attention → RMSNorm → MLP ] × 28", 14, "middle")
    s.lines(x0 + 20, 490, [
        "• GQA：16 query heads／8 KV heads·head_dim 128",
        "• QK-Norm·RoPE θ = 1e6（rope_scaling null）",
        "• MLP：SwiGLU·intermediate 3,072·hidden_act silu",
        "• RMSNorm ε = 1e-6·attention_bias false",
        "• ctx 40,960·dense 因果 pre-norm 解码器",
    ], 13, 25, maxw=x1 - x0 - 40, tag="A-backbone")
    s.t(cx, 638, "各权重节点一对一独立承载·无束级共享参数集", 13, "middle", fill=C_INK2, italic=True, maxw=x1 - x0 - 20)
    s.arrow_down(cx, 652, 672)
    s.box(x0, 674, x1 - x0, 50)
    s.t(cx, 695, "RMSNorm → LM head（tied·vocab 151,936）", 14.5, "middle", "bold")
    s.t(cx, 714, "输出分布 p_logit（此处仅作基线读数位）", 12.5, "middle", fill=C_INK2)
    s.arrow_down(cx, 724, 744)
    s.box(x0, 746, x1 - x0, 40)
    s.t(cx, 771, "logits（输出回读至 harness）", 15, "middle", "bold")
    s.path(f"M {x1} 766 H {x1 + 22} V 218 H {x1 + 2}", C_HAR_S, 1.3, "7 5", "arrh")
    # 右列
    s.box(rx0, 190, rx1 - rx0, 616)
    s.t(rx0 + 14, 216, "基座现态（原架构·0 魔改）", 15.5, weight="bold")
    s.lines(rx0 + 14, 244, [
        "① 参数键 311（state_dict keys）",
        "    无 register_buffer 结构编辑位",
        "② 各权重节点一对一独立承载·",
        "    无束级共享·无折叠态承载参数集",
        "③ 无行使压力状态量·",
        "    无 fold／unfold 状态机",
        "    （切换机制 0 存在）",
        "④ 无信用记账侧账",
        "    （credit 分配仅由 autograd",
        "    梯度隐式承载）",
        "⑤ 0 habit 河道束组织形态·0 细胞域",
        "    （habit 层／守恒账本／散射律结算",
        "      属 Deposon 侧框架件·见 Panel B）",
        "⑥ 训练径：标准 loss.backward() →",
        "    优化器 step（数值域 C3 形沿）",
    ], 13.5, 22, maxw=rw, tag="A-right")
    s.t(rx0 + 14, 604, "差异位（vs Panel B·差异本体绘于右图）", 14.5, weight="bold", fill=C_CELL_S, maxw=rw)
    s.lines(rx0 + 14, 630, [
        "Δ-1 结构编辑位：register_buffer 挂载",
        "      （细胞核 carrier＋step）",
        "Δ-2 束级多对一绑定（细胞质 ↔ 载体）",
        "Δ-3 行使压力驱动枯荣切换（fold／unfold）",
        "Δ-4 信用显式记账面（append-only 侧账）",
        "Δ-5 canon 结算层细胞槽观测",
    ], 13.5, 22, fill=C_CELL_S, maxw=rw, tag="A-diff")
    s.lines(rx0 + 14, 764, [
        "判死线 BASEDRIFT＝底座文件行使前后 sha256",
        "IDENTICAL（队147 §3.4·队152 实锚）",
        "→ 基座件本体恒等·CELL-α 仅旁挂",
    ], 11.5, 15, fill=C_INK2, maxw=rw, tag="A-basedrift")
    # lanes A
    s.lane(x0, 810, rx1 - x0, 56, "fwd", "前向层", "token 流 → 主干（28 层）→ RMSNorm → LM head → logits", 14, 13)
    s.lane(x0, 878, rx1 - x0, 56, "bwd", "反向层", "loss.backward() → C3 形优化器 step（fp32 参数 raw AdamW·数值域沿打磨至臻定稿）", 14, 13)
    s.t(x0, 962, "注：基座不含 Deposon 结算层细胞槽；外置 harness 插件线在 Panel A／B 同一外置·两架构关系不随魔改改变（0 进主干）。", 12.5, fill=C_INK2, maxw=rx1 - x0, tag="A-n1")
    s.t(x0, 984, "基座事实源＝Qwen/Qwen3-0.6B config.json（公面·队44 K1 §二 对表沿·本地副本 sha256_16 660db3b73d788119·队152 复核逐位合）。", 11.5, fill=C_INK2, maxw=rx1 - x0, tag="A-n2")
    s.box(x0, 1006, rx1 - x0, 184, "canon", rx=10)
    s.t(x0 + 14, 1032, "Panel A 对照说明（对比读法）", 14.5, weight="bold")
    s.lines(x0 + 14, 1058, [
        "基座＝公面 Qwen3-0.6B 原架构（无 habit 层／无细胞域／无结构编辑位）；Panel B 的 canon 继承位与 CELL-α 新增位",
        "均系旁挂件，主干逐键不变（BASEDRIFT）——对比读法＝「同主干·异旁挂」。",
        "队147 §五 守正对表：全表 0 处 canon 定义改写（散射律／守恒账本／habit 层／双象器官／",
        "真双绑／抽象维／C-14 可消融判准／影子装载面／数值域 C3 形）。",
        "差异位本体（Δ-1…Δ-5）全部绘于 Panel B 橙色件；本图 0 新增任何结构断言·值面全显式 0 预填候预注册钉定。",
    ], 13, 24, maxw=rx1 - x0 - 28, tag="A-cmp")

    # ================= Panel B =================
    BX, BW = 920, 840
    s.box(BX, PTOP, BW, PBOT - PTOP, "cell", rx=12, sw=1.8)
    s.t(BX + 18, PTOP + 30, "Panel B｜CELL-α／MVP-V1 魔改架构（habit-cell-deposon·主干级魔改·候选态）", 20, weight="bold")
    bx0, bx1 = BX + 30, BX + 410          # 主栈 x=950..1330
    bcx = (bx0 + bx1) / 2
    bw = bx1 - bx0
    cxs0, cxs1 = BX + 470, BX + 810      # 右列 x=1390..1730
    cw = cxs1 - cxs0 - 24
    s.box(bx0, 190, bw, 56, "har", dash="7 5")
    s.t(bcx, 212, "外置 harness 插件线（活面·进程外）", 14.5, "middle", "bold")
    s.t(bcx, 233, "同 Panel A·0 触主干·0 在 autograd 图内", 12.5, "middle", fill=C_INK2)
    s.arrow_down(bcx, 246, 266, C_HAR_S, "arrh")
    s.box(bx0, 268, bw, 40)
    s.t(bcx, 293, "token 流（分词输入）", 15, "middle", "bold")
    s.arrow_down(bcx, 308, 328)
    s.box(bx0, 330, bw, 150, "base", sw=2.0)
    s.t(bcx, 356, "主干 Transformer decoder（28 层）", 15, "middle", "bold")
    s.t(bcx, 381, "0 触·0 新参数·0 主干布局变化", 14, "middle", "bold")
    s.t(bcx, 406, "BASEDRIFT：底座 sha256 行使前后 IDENTICAL", 12.5, "middle", fill=C_INK2, maxw=bw - 20)
    s.t(bcx, 428, "KEYMIX：新增键 ⊆ 白名单·底座 311 键段 0 缺", 12.5, "middle", fill=C_INK2, maxw=bw - 20)
    s.t(bcx, 456, "（同 Panel A 逐键不变·此处不重复展开）", 12.5, "middle", fill=C_INK2, italic=True, maxw=bw - 20)
    s.arrow_down(bcx, 480, 500)
    s.box(bx0, 502, bw, 64, "cell", sw=1.8)
    s.t(bcx, 526, "折叠态细胞活跃位调制（前向经承载面）", 14.5, "middle", "bold")
    s.mono(bcx, 552, "W_eff[i] = s_i · c_k（束内成员行·buffers-only 训练）", 12.5, "middle", maxw=bw - 20, tag="mod")
    s.arrow_down(bcx, 566, 586)
    s.box(bx0, 588, bw, 44)
    s.t(bcx, 616, "RMSNorm → LM head（tied）→ logits", 14.5, "middle", "bold")
    # governor / 状态机 / ledger
    s.box(bx0, 656, bw, 92, "cell", sw=1.6)
    s.t(bx0 + 12, 678, "行使压力驱动器 pressure_governor（ALG-CELL-4）", 14, weight="bold", maxw=bw - 24)
    s.mono(bx0 + 12, 697, "p_t = α·|loss_t − loss_{t−1}|", 11.5, maxw=bw - 24, tag="gov")
    s.mono(bx0 + 12, 712, "+ β·KL(p_logit_t ‖ p_logit_base)", 11.5, maxw=bw - 24)
    s.t(bx0 + 12, 730, "全模型内部可计算态·禁外部标签（违则 CELL-ABORT 判死）", 11.5, fill=C_INK2, maxw=bw - 24, tag="gov2")
    s.t(bx0 + 12, 744, "θ／α／β／迟滞窗 T 值面 0 预填·预注册钉定", 11.5, fill=C_INK2, maxw=bw - 24)
    s.path(f"M {bcx} 632 V 654", C_CELL_S, 1.5, "5 4", "arrc")
    s.box(bx0, 768, bw, 112, "cell", sw=1.6)
    s.t(bx0 + 12, 792, "枯荣交替状态机（ALG-CELL-2／3）", 14, weight="bold")
    s.pill(bx0 + 10, 804, 166, 24, "枯态 FOLDED（束压缩）", 12, "bold", 152)
    s.pill(bx0 + 196, 804, 184, 24, "荣态 UNFOLDED（独立展开）", 12, "bold", 170)
    s.path(f"M {bx0 + 178} 810 H {bx0 + 192}", C_CELL_S, 1.5, None, "arrc")
    s.path(f"M {bx0 + 192} 822 H {bx0 + 182}", C_CELL_S, 1.5, None, "arrc")
    s.t(bx0 + 12, 848, "p_t > θ_hi → unfold（束解除·绑定恢复一对一态·0 删成员记录）", 11.5, fill=C_INK2, maxw=bw - 24, tag="st1")
    s.t(bx0 + 12, 862, "p_t < θ_lo → fold·迟滞窗 T 内换向 ≤1 次", 11.5, fill=C_INK2, maxw=bw - 24, tag="st2")
    s.t(bx0 + 12, 876, "（违则 CELL-OSC 判死候选位）", 11.5, fill=C_INK2, maxw=bw - 24)
    s.box(bx0, 892, bw, 64, "cell", sw=1.6)
    s.t(bx0 + 12, 916, "信用记账 credit_ledger（ALG-CELL-5）", 14, weight="bold")
    s.t(bx0 + 12, 938, "逐节点贡献行＋账面外交互项行·append-only 侧账·与守恒账本耦合", 11.5, fill=C_INK2, maxw=bw - 24)
    # 右列：细胞域
    s.label(cxs0, 330, "细胞域（ALG-CELL 1–3）", "cell", 13)
    s.box(cxs0, 338, cxs1 - cxs0, 72, "cell")
    s.t(cxs0 + 12, 360, "细胞膜 membrane＝束边界键域白名单", 14, weight="bold", maxw=cw)
    s.lines(cxs0 + 12, 382, ["KEYMIX：新增键 ⊆ membrane_keys", "白名单外 0 新增（丙形形制沿）"], 12.5, 17, maxw=cw, tag="memb")
    s.box(cxs0, 422, cxs1 - cxs0, 100, "cell")
    s.t(cxs0 + 12, 444, "细胞核 nucleus＝束级承载参数集", 14, weight="bold", maxw=cw)
    s.lines(cxs0 + 12, 466, [
        "register_buffer 挂载（habit_cell_carrier_<seq>",
        "·[d]·BF16）·0 新参数·0 主干布局变化",
        "MVP-V1 实跑 added = 5 buffers·removed = 0"], 12, 17, maxw=cw, tag="nucl")
    s.box(cxs0, 534, cxs1 - cxs0, 106, "cell")
    s.t(cxs0 + 12, 556, "细胞质 cytoplasm＝束内权重节点", 14, weight="bold", maxw=cw)
    s.lines(cxs0 + 12, 578, [
        "多对一绑定：N 节点 ↔ 1 折叠态承载参数集",
        "C1 = r0..r3／C2 = r4..r7（末层",
        "mlp.down_proj.weight [1024, 3072]）",
        "k = 2·束秩 1（MVP-V1 预注册钉定）"], 12.5, 17, maxw=cw, tag="cyto")
    # arrows 细胞域 → 调制／主干
    s.line(cxs0, 586, bx1 + 2, 552, C_CELL_S, 1.5, "5 4", "arrc")
    s.path(f"M {cxs0} 470 H {bx1 + 26} V 540 H {bx1 + 2}", C_CELL_S, 1.3, "5 4", "arrc")
    # canon 继承位
    s.box(cxs0, 660, cxs1 - cxs0, 308, "canon")
    s.label(cxs0, 662, "canon 继承位（既有设计·0 改写〔A.27〕）", "canon", 12.5)
    s.lines(cxs0 + 12, 688, [
        "• habit 层（河道·沉积·四层闭合）·细胞＝河道束",
        "   组织形态·0 新立层",
        "• 守恒账本 append-only·0 回滚·「细胞灭＝束解除",
        "   ≠ 账本抹除」",
        "• 散射律 T + R + A = 1（P5）·结算层细胞槽只观测",
        "   ·thermo_core 只读（X3 沿）",
        "• 双象器官·真双绑：定义 0 触·细胞化 0 越入",
        "   双器官域·细胞＝束级中间凝聚相候选",
        "   ·0 降格 0 升格",
        "• 抽象维（3+1+1）·0 新立维·数值域 C3 形全沿",
        "• C-14 可消融判准 → CELL-NULL 判死线（切换",
        "   0 可观测量 → 0 立此形态）",
        "• 双绑影子装载面四键校验·细胞域键域与影子域分立",
        "• A.49：全部落存在面·0 越入表达面",
        "   （调温／外置记忆域 0 提议）",
        "   ·双臂判死线＝G1 必要臂＋消融充分臂",
    ], 12.5, 18.5, maxw=cw, tag="canon")
    s.path(f"M {cxs0 + 8} 680 V 922 H {bx1 + 30} V 922 H {bx1 + 2}", C_CELL_S, 1.2, "5 4", "arrc")   # 守恒账本 ↔ 侧账耦合
    s.path(f"M {bx1 + 2} 530 H {bx1 + 16} V 410 H {bx1 + 2}", C_CELL_S, 1.2, "5 4", "arrc")        # 膜白名单 → 主干 KEYMIX 核
    # lanes B
    s.lane(bx0, 972, cxs1 - bx0, 52, "fwd", "前向层", "token 流 → 主干（0 触）→ [折叠态细胞活跃位调制] → 输出 logits", 14, 12.5)
    s.lane(bx0, 1034, cxs1 - bx0, 52, "set", "结算层", "散射分配 T/R/A（只读）→ 细胞槽观测（束激活／熵／记账核）→ 沉积痕 → 河道更新", 14, 12.5)
    s.lane(bx0, 1096, cxs1 - bx0, 52, "bwd", "反向层", "loss.backward() → 细胞显式记账面（贡献行＋账面外交互项）→ C3 形 optimizer step", 14, 12.5)
    s.t(bx0, 1172, "注：结算层系读数采集与账面挂接位·非梯度路径声明（补强件 §2.2.5 沿）·外置层 0 在 autograd 图内·橙色虚线＝队147 §2.3–2.4 关系示意。", 11.5, fill=C_INK2, maxw=cxs1 - bx0, tag="B-n1")
    s.t(bx0, 1194, "结构面以队147 准备案为准·值面（k／θ／α／β／迟滞窗／聚类算法）全显式 0 预填候预注册钉定·本图 0 新增结构断言·读数 0 载入（见队152 K1 §五）。", 11, fill=C_INK2, maxw=cxs1 - bx0, tag="B-n2")

    # ================= 底带 =================
    s.box(40, 1224, 1200, 250, "base", rx=12, sw=1.6)
    s.t(56, 1250, "预注册判据 J-CELL（三条·先钉后跑·值面随 PR-CELL-1 钉定·队147 §3.3）", 15.5, weight="bold")
    s.lines(56, 1276, [
        "J-CELL-1 细胞边界可辨识性：联合微扰响应 ≠ 各节点微扰响应之和（L2 归一化扰动 ×ε=1e-2·种子×3 取均值）·对照族四件＝种子／量纲／伪束／空束·微扰幅度 <1e-3 读数不纳入（bf16 精度界）",
        "J-CELL-2 枯荣交替可观测性：切换必绑定可观测变化＝绑定量变化（buffer 激活节点数）＋散射分配变化（输出 logits JS 散度）·压力源内部化·禁外部标签",
        "J-CELL-3 各司其职分工度：束激活频率分布熵分化＋单束解除（细胞消融）后塌陷模式·防泄漏双组（打乱束 ID 保留绑定 vs 打乱绑定）·dense 承载位 0 原生 MoE 路由·3 步帽仅验机制存在性",
    ], 12.5, 19, maxw=1168, tag="J")
    s.t(56, 1342, "判死线 ES-CELL（五族·KILLED_FROZEN 口径·队147 §3.4）", 15.5, weight="bold")
    s.lines(56, 1368, [
        "KEYMIX（新增键 ⊆ 细胞膜白名单 ∧ ∩ 底座键段 = ∅ ∧ 底座键段 0 缺）｜BASEDRIFT（底座 sha256 IDENTICAL）｜NONFINITE（loss／grad 非有限）｜WALL／DISK（预注册帽）",
        "CELL 族特有：CELL-NULL（切换 0 可观测量 → 0 立此形态·判死优先于存续）｜CELL-ABORT（压力源检出外部标签）｜CELL-OSC（迟滞窗内换向超帽·判死候选位）",
    ], 12.5, 19, maxw=1168, tag="ES")
    s.t(56, 1412, "值面纪律：seed／steps／lr／ε／WALL／DISK 随预注册件落盘钉定·0 结果调线；MVP-V1 实锚（队152 K1 §五）＝seed 20261219·3 步/格·lr 1e-5·SGD·ε 1e-2·种子×3·WALL 45min·DISK 500MB。", 12, fill=C_INK2, maxw=1168, tag="val")
    s.t(56, 1436, "类比边界（队147 §4.4 六条）：折叠态凝子效率增益＝待验性质非设计前提·压力必须来自模型内部可计算状态·节点间交互必须入账否则声明近似·打乱历史标识对照必做·3 步冒烟结论仅限机制存在性。", 12, fill=C_INK2, maxw=1168, tag="bd")

    s.box(1260, 1224, 520, 250, "cell", rx=12, sw=1.5)
    s.t(1276, 1250, "MVP-V1 最小实现验证切片（PR-CELL-1 四格·0.6B×3 步）", 14.5, weight="bold", maxw=488)
    for i, (g, d) in enumerate([("G1 基线", "fresh·无细胞·必要臂"), ("G2 折叠挂载", "ALG-CELL-1/2·k=2·束秩 1"),
                                ("G3 切换一回合", "预置内部状态脉冲"), ("G4 记账核", "G2/G3 记账面读数")]):
        col, row = i % 2, i // 2
        x, y = 1276 + col * 248, 1266 + row * 62
        s.box(x, y, 236, 54, "base", rx=6, sw=1.2)
        s.t(x + 12, y + 22, g, 13.5, weight="bold")
        s.t(x + 12, y + 42, d, 11.5, fill=C_INK2, maxw=212)
    s.t(1276, 1408, "对照族四件（J-CELL-1 灵敏度自证）：种子×3／量纲统一／伪束对照／空束对照", 11.5, fill=C_INK2, maxw=488, tag="ctl")
    s.t(1276, 1430, "A.55 双保留：latest_pt＋a55_best_pt（判据预注册钉定·判不准留列候选 0 删）", 11.5, fill=C_INK2, maxw=488, tag="a55")
    s.t(1276, 1452, "ES-CELL 五族 MVP-V1 实跑 all_ok=True（队152 K1 §五②）·0 判定影响本图", 11.5, fill=C_INK2, maxw=488, tag="es152")
    s.t(40, 1500, "制图＝戴夫-格式专家·队168 架构对比图制备窗（第 210 例·PI 2026-12-20 10:43:34 帧「先制备架构对比图」分句）·独立新立·队44（12-16 世代对比图）系前代际件 0 触·本图＝CELL-α 世代（deposon v6）·候选态·追认攒批·PI 一行可翻〔A.46〕。",
         12, fill=C_INK2, maxw=1720, tag="foot")
    return s.render(), W, H, s.overflow


# =====================================================================
# 形二：英文论文版式（paper-ready·svg + pdf 7in + png）·1px = 0.504pt
# =====================================================================
def build_en_paper():
    W, H = 1000, 922
    s = SVG(W, H, size_in=7.0)
    T, B, S = 11.5, 10.5, 9.5   # title / body / small（pt：5.8／5.3／4.8）
    s.t(14, 24, "Base architecture (Qwen3-0.6B) vs. CELL-a / MVP-V1 (habit-cell-deposon, candidate design)", 15.5, weight="bold", family=F_EN, maxw=972)
    s.t(14, 40, "Structure per team-147 design memo (CELL-a, candidate state; 0 canon rewrite) and team-152 K1 (MVP-V1 smoke run, 3-step cap; mechanism-existence only).", B, fill=C_INK2, family=F_EN, maxw=972)
    s.t(14, 54, "Grey = backbone (untouched); blue = inherited Deposon canon; orange = CELL-a additions; dashed blue = external harness plug-in (identical in A and B).", B, fill=C_INK2, family=F_EN, maxw=972)
    PT, PB = 66, 746
    # ---- Panel A
    AX, AW = 14, 470
    s.box(AX, PT, AW, PB - PT, "base", rx=8, sw=1.3)
    s.t(AX + 10, PT + 18, "A  Base model as released (0 modification)", T, weight="bold", family=F_EN)
    x0, x1 = AX + 16, AX + 226
    cx = (x0 + x1) / 2
    rx0, rx1 = AX + 242, AX + 456
    rw = rx1 - rx0 - 16
    s.box(x0, 92, x1 - x0, 32, "har", dash="5 3")
    s.t(cx, 106, "External harness plug-in", B, "middle", "bold", family=F_EN, maxw=200)
    s.t(cx, 119, "(active face; outside backbone)", S, "middle", fill=C_INK2, family=F_EN, maxw=200)
    s.arrow_down(cx, 124, 142, C_HAR_S, "arrh")
    s.box(x0, 144, x1 - x0, 26)
    s.t(cx, 161, "Tokens", B, "middle", "bold", family=F_EN)
    s.arrow_down(cx, 170, 190)
    s.box(x0, 192, x1 - x0, 26)
    s.t(cx, 209, "Embedding (vocab 151,936; tied)", B, "middle", "bold", family=F_EN, maxw=200)
    s.arrow_down(cx, 218, 238)
    s.box(x0, 240, x1 - x0, 150, "base", sw=1.6)
    s.t(cx, 260, "Transformer decoder (28 layers)", B, "middle", "bold", family=F_EN, maxw=200)
    s.lines(x0 + 10, 280, [
        "[RMSNorm-Attn-RMSNorm-MLP] x 28",
        "GQA 16 Q / 8 KV heads; dim 128",
        "QK-Norm, RoPE theta = 1e6",
        "SwiGLU MLP, intermediate 3,072",
        "RMSNorm 1e-6; ctx 40,960; bf16",
        "311 state-dict keys, one-to-one",
        "(each weight node carried alone)",
    ], B, 17, family=F_EN, maxw=190)
    s.arrow_down(cx, 390, 412)
    s.box(x0, 414, x1 - x0, 26)
    s.t(cx, 431, "RMSNorm -> LM head -> logits", B, "middle", "bold", family=F_EN, maxw=200)
    s.path(f"M {x1} 427 H {x1 + 8} V 108 H {x1 + 2}", C_HAR_S, 1.0, "5 3", "arrh")
    s.lane(x0, 500, rx1 - x0, 36, "fwd", "Forward lane", "tokens -> backbone -> LM head -> logits", B, S, F_EN)
    s.lane(x0, 546, rx1 - x0, 36, "bwd", "Backward lane", "loss.backward() -> optimizer step (C3 numeric regime)", B, S, F_EN)
    s.t(x0, 600, "Base facts: Qwen/Qwen3-0.6B config.json; local copy sha256_16 660db3b73d788119.", S, fill=C_INK2, family=F_EN, maxw=rx1 - x0)
    s.t(x0, 615, "0 habit channel-bundle organisation, 0 cell domain, 0 structure-edit site", S, fill=C_INK2, family=F_EN, maxw=rx1 - x0)
    s.t(x0, 630, "Smoke-scale readings: team-152 K1 / receipt 9b9000236dfc5977 (3 seeds, 3 steps).", S, fill=C_INK2, family=F_EN, maxw=rx1 - x0)
    s.t(x0, 645, "Differences d1-d5 = orange parts in panel B; the base model carries none of them.", S, fill=C_INK2, family=F_EN, maxw=rx1 - x0)
    s.box(x0, 660, rx1 - x0, 84, "canon", rx=6)
    s.t(x0 + 10, 678, "How to read the comparison", B, weight="bold", family=F_EN)
    s.lines(x0 + 10, 694, [
        "Backbone identical across A and B (BASEDRIFT: base file sha256 unchanged);",
        "canon and CELL-a parts are side-mounted only. Reading = same backbone,",
        "different side-mounts; 0 canon definition rewritten (A.27).",
        "Values (k, thresholds, a/b, hysteresis): pre-registered, 0 pre-filled here.",
    ], S, 14, fill=C_INK, family=F_EN, maxw=rx1 - x0 - 20)
    # right column
    s.box(rx0, 92, rx1 - rx0, 252)
    s.t(rx0 + 8, 110, "Base-model state (as released):", B, weight="bold", family=F_EN, maxw=rw)
    s.lines(rx0 + 8, 128, [
        "1) 311 state-dict keys; no",
        "    register_buffer edit site",
        "2) one-to-one weight carrying;",
        "   no bundle-level shared carrier",
        "3) no exercise-pressure state;",
        "   no fold/unfold state machine",
        "4) no explicit credit ledger",
        "    (credit via autograd only)",
        "5) no habit channel-bundle form,",
        "    no cell domain (Deposon-side",
        "    framework parts shown in B)",
        "6) training: standard",
        "   loss.backward() -> optimizer",
    ], B, 15.6, family=F_EN, maxw=rw)
    s.t(rx0 + 8, 372, "Differences vs. panel B (d1-d5):", B, weight="bold", fill=C_CELL_S, family=F_EN, maxw=rw)
    s.lines(rx0 + 8, 389, [
        "d1 buffer-mounted edit site",
        "    (cell nucleus carrier + step)",
        "d2 many-to-one bundle binding",
        "    (cytoplasm <-> carrier)",
        "d3 pressure-driven fold/unfold",
        "d4 explicit credit accounting",
        "d5 cell slots in settlement lane",
    ], B, 15.6, fill=C_CELL_S, family=F_EN, maxw=rw)

    # ---- Panel B
    BX, BW = 500, 486
    s.box(BX, PT, BW, PB - PT, "cell", rx=8, sw=1.5)
    s.t(BX + 10, PT + 18, "B  CELL-a / MVP-V1 (habit-cell-deposon; candidate; trunk-level)", T, weight="bold", family=F_EN, maxw=466)
    bx0, bx1 = BX + 12, BX + 218
    bcx = (bx0 + bx1) / 2
    bw = bx1 - bx0
    cxs0, cxs1 = BX + 236, BX + 472
    cw = cxs1 - cxs0 - 16
    s.box(bx0, 92, bw, 32, "har", dash="5 3")
    s.t(bcx, 106, "External harness plug-in (as in A)", B, "middle", "bold", family=F_EN, maxw=200)
    s.t(bcx, 119, "0 backbone touch; outside autograd", S, "middle", fill=C_INK2, family=F_EN, maxw=200)
    s.arrow_down(bcx, 124, 142, C_HAR_S, "arrh")
    s.box(bx0, 144, bw, 26)
    s.t(bcx, 161, "Tokens", B, "middle", "bold", family=F_EN)
    s.arrow_down(bcx, 170, 190)
    s.box(bx0, 192, bw, 98, "base", sw=1.6)
    s.t(bcx, 210, "Backbone (28 layers): untouched", B, "middle", "bold", family=F_EN, maxw=200)
    s.lines(bx0 + 10, 228, [
        "0 new parameters; 0 layout change",
        "BASEDRIFT: base sha256 identical",
        "KEYMIX: added keys in whitelist;",
        "base 311-key segment intact",
    ], B, 15, family=F_EN, maxw=196)
    s.arrow_down(bcx, 290, 310)
    s.box(bx0, 312, bw, 44, "cell", sw=1.4)
    s.t(bcx, 329, "Folded-cell modulation (forward)", B, "middle", "bold", family=F_EN, maxw=200)
    s.t(bcx, 347, "W_eff[i] = s_i * c_k (buffers-only)", S, "middle", family=F_EN, maxw=200)
    s.arrow_down(bcx, 356, 376)
    s.box(bx0, 378, bw, 26)
    s.t(bcx, 395, "RMSNorm -> LM head -> logits", B, "middle", "bold", family=F_EN, maxw=200)
    s.box(bx0, 426, bw, 60, "cell", sw=1.2)
    s.t(bx0 + 8, 442, "Pressure governor (ALG-CELL-4)", B, weight="bold", family=F_EN, maxw=190)
    s.t(bx0 + 8, 456, "p_t = a*|loss_t - loss_(t-1)|", S, family=F_EN, maxw=190)
    s.t(bx0 + 8, 469, "+ b*KL(p_logit_t || p_logit_base)", S, family=F_EN, maxw=190)
    s.t(bx0 + 8, 481, "internal state only; no labels", 8.6, fill=C_INK2, family=F_EN, maxw=190)
    s.box(bx0, 494, bw, 52, "cell", sw=1.2)
    s.t(bx0 + 8, 509, "Wither/flourish state machine", B, weight="bold", family=F_EN, maxw=190)
    s.pill(bx0 + 8, 518, 92, 20, "FOLDED (low p_t)", 9, "bold", 84)
    s.pill(bx0 + 108, 518, 98, 20, "UNFOLDED (high p)", 8.6, "bold", 90)
    s.path(f"M {bx0 + 102} 522 H {bx0 + 106}", C_CELL_S, 1.1, None, "arrc")
    s.path(f"M {bx0 + 108} 534 H {bx0 + 104}", C_CELL_S, 1.1, None, "arrc")
    s.box(bx0, 558, bw, 46, "cell", sw=1.2)
    s.t(bx0 + 8, 574, "Credit ledger (ALG-CELL-5)", B, weight="bold", family=F_EN, maxw=190)
    s.t(bx0 + 8, 588, "per-node contribution rows +", S, fill=C_INK2, family=F_EN, maxw=196)
    s.t(bx0 + 8, 600, "off-ledger interaction rows", S, fill=C_INK2, family=F_EN, maxw=196)
    s.path(f"M {bcx} 404 V 424", C_CELL_S, 1.3, "4 3", "arrc")                                   # head → governor（输出分布读数）
    s.path(f"M {bx1} 524 H {bx1 + 6} V 334 H {bx1 + 2}", C_CELL_S, 1.1, "4 3", "arrc")         # 状态机 → 调制
    # cell domain
    s.box(cxs0, 192, cxs1 - cxs0, 50, "cell")
    s.t(cxs0 + 8, 207, "Cell membrane = bundle key whitelist", B, weight="bold", family=F_EN, maxw=cw)
    s.lines(cxs0 + 8, 221, ["KEYMIX: added keys in whitelist;", "0 outside (KEYMIX kill line)"], S, 12, family=F_EN, maxw=cw)
    s.box(cxs0, 250, cxs1 - cxs0, 64, "cell")
    s.t(cxs0 + 8, 265, "Cell nucleus = bundle-level carrier", B, weight="bold", family=F_EN, maxw=cw)
    s.lines(cxs0 + 8, 279, ["register_buffer (habit_cell_carrier_*);",
                           "0 new parameters; MVP-V1 run: added = 5,",
                           "buffers, removed = 0"], S, 12, family=F_EN, maxw=cw)
    s.box(cxs0, 322, cxs1 - cxs0, 76, "cell")
    s.t(cxs0 + 8, 337, "Cell cytoplasm = bundle weight nodes", B, weight="bold", family=F_EN, maxw=cw)
    s.lines(cxs0 + 8, 351, ["many-to-one: N nodes <-> 1 carrier;",
                           "C1 = r0..r3, C2 = r4..r7 (last layer",
                           "mlp.down_proj.weight [1024, 3072]);",
                           "k = 2, rank 1 (pre-registered)"], S, 12, family=F_EN, maxw=cw)
    s.line(cxs0, 346, bx1 + 2, 346, C_CELL_S, 1.1, "4 3", "arrc")                        # 细胞质 → 调制（成员行）
    s.path(f"M {cxs0} 290 H {bx1 + 12} V 326 H {bx1 + 2}", C_CELL_S, 1.0, "4 3", "arrc")  # 细胞核 carrier → 调制
    s.line(cxs0, 222, bx1 + 2, 222, C_CELL_S, 1.0, "4 3", "arrc")                         # 膜白名单 → 主干 KEYMIX 核
    # canon
    s.box(cxs0, 410, cxs1 - cxs0, 202, "canon")
    s.t(cxs0 + 8, 426, "Inherited Deposon canon (0 rewrite)", B, weight="bold", family=F_EN, maxw=cw)
    s.lines(cxs0 + 8, 441, [
        "- habit layer (channels, deposition,",
        "  four-layer closure): cells = channel-",
        "  bundle organisation form; 0 new layer",
        "- conservation ledger: append-only; cell",
        "  abolition = bundle release, not erasure",
        "- scattering law T+R+A = 1: cell slots",
        "  observe; thermo_core read-only",
        "- dual-aspect organs, true double binding:",
        "  definitions untouched; cell = bundle-",
        "  level condensed phase (cand.)",
        "  0 new dimension (3+1+1); C3 regime (W-5)",
        "- C-14 ablation canon -> CELL-NULL kill line",
        "- shadow loading surface: cell key domain",
        "  separate from shadow domain",
        "- existence face only (A.49): 0 reach into",
        "  the expression face",
    ], S, 11.5, family=F_EN, maxw=cw)
    s.path(f"M {cxs0 + 6} 486 V 581 H {bx1 + 2}", C_CELL_S, 1.0, "4 3", "arrc")   # 守恒账本 ↔ credit ledger
    # lanes
    s.lane(bx0, 620, cxs1 - bx0, 30, "fwd", "Forward lane", "tokens -> backbone (0 touch) -> folded-cell modulation -> logits", B, S, F_EN)
    s.lane(bx0, 658, cxs1 - bx0, 30, "set", "Settlement lane", "scattering T/R/A (read-only) -> cell slots -> deposition marks", B, S, F_EN)
    s.lane(bx0, 696, cxs1 - bx0, 30, "bwd", "Backward lane", "backward -> explicit cell accounting -> optimizer step", B, S, F_EN)
    s.t(bx0, 738, "Dashed orange arrows follow team-147 §2.3-2.4; 0 new structure asserted; 0 readings loaded.", 8.4, fill=C_INK2, family=F_EN, maxw=cxs1 - bx0)

    # ---- bottom strip
    s.box(14, 756, 972, 150, "base", rx=8, sw=1.2)
    s.t(26, 774, "Pre-registered criteria and kill lines (team-147 §3.3-3.4; values pinned in PR-CELL-1 before the run)", B, weight="bold", family=F_EN, maxw=948)
    s.lines(26, 790, [
        "J-CELL-1 boundary identifiability: joint perturbation response != sum of per-node responses (L2-normalised perturbation x eps = 1e-2, seeds x3;",
        "   controls: seeds / units / pseudo-bundle / empty-bundle; readings < 1e-3 excluded).",
        "J-CELL-2 wither/flourish observability: each switch binds an observable change (bound-node count + logit JS divergence); pressure = internal state only.",
        "J-CELL-3 division of labour: bundle-activation entropy + single-bundle ablation collapse; leak-proof twin controls (shuffle bundle IDs vs shuffle bindings).",
    ], S, 13.2, family=F_EN, maxw=948)
    s.t(26, 846, "ES-CELL kill lines: KEYMIX | BASEDRIFT | NONFINITE | WALL/DISK | CELL-NULL (0 observable change -> form not established) | CELL-ABORT (external label) | CELL-OSC (switch cap).", S, family=F_EN, maxw=948)
    s.t(26, 864, "MVP-V1 minimal slice (PR-CELL-1: Qwen3-0.6B x 3 steps, pre-registered):", B, weight="bold", family=F_EN)
    for i, (g, d) in enumerate([("G1 baseline", "fresh; no cells"), ("G2 folded mount", "ALG-CELL-1/2, k = 2"),
                                ("G3 one switch", "internal state pulse"), ("G4 ledger check", "accounting readings")]):
        x = 26 + i * 236
        s.box(x, 872, 226, 26, "base", rx=5, sw=1.0)
        s.t(x + 8, 889, g, S + 0.3, weight="bold", family=F_EN)
        s.t(x + 112, 889, d, S - 0.4, fill=C_INK2, family=F_EN, maxw=108)
    s.t(14, 914, "Team-168 figure (format seat). Candidate state, ratification batched; PI one-line reversal reserved. 0 superiority claim is made by this figure.", 8.4, fill=C_INK2, family=F_EN, maxw=972)
    return s.render(), W, H, s.overflow


PDF_STAMP = "D:20261220104334+08'00'"   # ＝令源帧 PI 2026-12-20 10:43:34 +08:00（钉定值·非运行时刻）


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def main():
    import cairosvg
    jobs = [("arch_compare_base_vs_cell_alpha_zh", build_zh_full),
            ("arch_compare_base_vs_cell_alpha_en_paper7in", build_en_paper)]
    bad = 0
    ledger = []
    for name, fn in jobs:
        svg, W, H, ov = fn()
        if ov:
            bad += 1
            for tag, w, mx, txt in ov:
                print(f"OVERFLOW[{name}] {tag}: est {w} > {mx} :: {txt}", file=sys.stderr)
        svg_b = svg.encode("utf-8")
        svg_p = os.path.join(OUT, name + ".svg")
        with open(svg_p, "w", encoding="utf-8") as f:
            f.write(svg)
        pdf_p = os.path.join(OUT, name + ".pdf")
        # cairo 1.18 不采 SOURCE_DATE_EPOCH（CreationDate＝运行时刻实测）→ pypdf 重钉元数据＝令源帧时刻·跨运行逐位一致径
        import io
        from pypdf import PdfReader, PdfWriter
        wtr = PdfWriter(clone_from=io.BytesIO(cairosvg.svg2pdf(bytestring=svg_b)))
        wtr.add_metadata({"/CreationDate": PDF_STAMP, "/ModDate": PDF_STAMP,
                          "/Producer": "cairosvg 2.8.2 + pypdf metadata restamp"})
        with open(pdf_p, "wb") as f:
            wtr.write(f)
        png_p = os.path.join(OUT, name + "_preview2x.png")
        cairosvg.svg2png(bytestring=svg_b, write_to=png_p, scale=2)
        for p in (svg_p, pdf_p, png_p):
            b = open(p, "rb").read()
            ledger.append((os.path.basename(p), sha16(b), len(b)))
    for n, h, sz in ledger:
        print(f"{h}  {sz:>9}  {n}")
    if bad:
        sys.exit(2)


if __name__ == "__main__":
    main()
