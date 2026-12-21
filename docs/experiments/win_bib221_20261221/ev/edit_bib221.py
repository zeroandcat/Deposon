#!/usr/bin/env python3
"""队221 论文稿书目勘正：精确串替换，每处断言唯一命中；正文措辞/读数 0 动，仅书目条目＋候-4 两处 \\cite 插入（注释行独立成行）。"""
import hashlib
SRC = "/home/z/my-project/agents/6af678a0a4cfe601fbc337d2/win_bib221_20261221/pre/cell_alpha_formal_ring_report.tex"
DST = "/home/z/my-project/agents/6af678a0a4cfe601fbc337d2/win_bib221_20261221/post/cell_alpha_formal_ring_report.tex"
PRE_SHA = "c6ce281ddebe3d88b2a0b30c9bcc8e4993a2958790acf4e14cee0ac83d826099"
raw = open(SRC, "rb").read()
assert hashlib.sha256(raw).hexdigest() == PRE_SHA, "pre sha mismatch -> fail-loud"
s = raw.decode("utf-8")
T = "% [修正·队221]"
R = []
def rep(old, new, tag):
    global s
    n = s.count(old)
    assert n == 1, f"{tag}: count={n} != 1 -> fail-loud"
    s = s.replace(old, new)
    R.append(tag)

# 候-1（必改）：L338 madaan2024 首作者首字母 A.→L.＋标注句刷正为已核
rep("\\bibitem{madaan2024} A.~Madaan et al. Quantifying variance in evaluation benchmarks. \\emph{arXiv:2406.10229}, 2024. Identifier as cited in the methodological check recorded in the pre-registration; not re-verified for this manuscript.",
    T + " madaan2024: first-author initial A. -> L. (arXiv 2406.10229 record: first author Lovish Madaan, 8 authors, 2024-06-14); not-re-verified sentence replaced by Verified.\n"
    "\\bibitem{madaan2024} L.~Madaan et al. Quantifying variance in evaluation benchmarks. \\emph{arXiv:2406.10229}, 2024. Verified.",
    "候-1 madaan2024")
assert s.count("\\bibitem{madaan2024}") == 1 and "A.~Madaan" not in s

# 候-2（甲读·主控队197 验收钉定）：维持报告自署 Qwen Team·标注细化（乙读备而不发·记录于 K1）
rep("\\bibitem{qwen3} Qwen Team. Qwen3 technical report. \\emph{arXiv:2505.09388}, 2025. Bibliographic record verified.",
    T + " qwen3: team byline kept (reading A, pinned by controller in queue-197 acceptance); annotation refined = title/id/year verified, authorship as report byline (arXiv record: 60 named authors, first An Yang); reading B not applied\n"
    "\\bibitem{qwen3} Qwen Team. Qwen3 technical report. \\emph{arXiv:2505.09388}, 2025. Title, identifier and year verified; authorship given as the report's own team byline (the arXiv record lists 60 named authors, first author An Yang).",
    "候-2 qwen3")

# 附-候：Houlsby 页码（PMLR v97 官方卷页 97:2790–2799 实核）
rep("\\bibitem{houlsby2019} N.~Houlsby, A.~Giurgiu, S.~Jastrzebski, B.~Morrone, Q.~de~Laroussilhe, A.~Gesmundo, M.~Attariyan, S.~Gelly. Parameter-efficient transfer learning for NLP. \\emph{Proceedings of the 36th International Conference on Machine Learning}, PMLR 97, 2019. Verified.",
    T + " houlsby2019: pages added (PMLR v97 official page 97:2790-2799, verified)\n"
    "\\bibitem{houlsby2019} N.~Houlsby, A.~Giurgiu, S.~Jastrzebski, B.~Morrone, Q.~de~Laroussilhe, A.~Gesmundo, M.~Attariyan, S.~Gelly. Parameter-efficient transfer learning for NLP. \\emph{Proceedings of the 36th International Conference on Machine Learning}, PMLR 97:2790--2799, 2019. Verified.",
    "附候 houlsby2019")

# 候-3：pytorch 文档条补版本号＋URL（2.7 版页 2026-12-21 实核可达·含 CUBLAS_WORKSPACE_CONFIG；/stable 本席复测 404 故不引）
rep("\\bibitem{pytorch} PyTorch documentation, ``Reproducibility'' (notes on randomness; the deterministic-algorithms switch and the cuBLAS workspace configuration variable). pytorch.org. Determinism settings follow the documented procedure.",
    T + " pytorch: version 2.7 (= major version of the run's torch 2.7.0+cu128) and versioned URL added (2026-12-21: docs/2.7 page reachable, title 'Reproducibility - PyTorch 2.7 documentation', contains CUBLAS_WORKSPACE_CONFIG; /stable/notes/randomness.html returned 404 from this host, not cited)\n"
    "\\bibitem{pytorch} PyTorch documentation, ``Reproducibility'' (notes on randomness; the deterministic-algorithms switch and the cuBLAS workspace configuration variable). Version 2.7 (the torch version of the run), \\url{https://docs.pytorch.org/docs/2.7/notes/randomness.html}. Determinism settings follow the documented procedure. Versioned page verified.",
    "候-3 pytorch")

# 候-4：holm1979／pytorch 正文首现句补 \cite（仅插入引用标记·措辞 0 动；注释行独立成行·置于段首/条首之前）
rep("\nEach arm trains for $S=30$ steps (an extension sub-arm for $S=100$) with SGD at learning rate $10^{-5}$ on one fixed text batch, in float32 with TF32 disabled and deterministic algorithms on. The training path consumes no random numbers",
    "\n" + T + " L108: deterministic-algorithms first mention, \\cite{pytorch} inserted (wording unchanged)\n"
    "Each arm trains for $S=30$ steps (an extension sub-arm for $S=100$) with SGD at learning rate $10^{-5}$ on one fixed text batch, in float32 with TF32 disabled and deterministic algorithms on~\\cite{pytorch}. The training path consumes no random numbers",
    "候-4 pytorch cite")
rep("\n\\item \\textbf{J3$'$ (division of labour).} Supported only if the restricted permutation $p$ for the paired $D$ difference and the permutation $p$ for the drop of the bundle-activation entropy $H$ both fall below the Holm-adjusted level, and no gate collapse",
    "\n" + T + " L163: Holm first mention, \\cite{holm1979} inserted (wording unchanged)\n"
    "\\item \\textbf{J3$'$ (division of labour).} Supported only if the restricted permutation $p$ for the paired $D$ difference and the permutation $p$ for the drop of the bundle-activation entropy $H$ both fall below the Holm-adjusted level~\\cite{holm1979}, and no gate collapse",
    "候-4 holm1979 cite")
assert s.count("\n" + T) == 6 and s.count("\\bibitem{") == 8

open(DST, "wb").write(s.encode("utf-8"))
print("replacements:", R)
print("lines:", s.count("\n"))
print("post sha256:", hashlib.sha256(s.encode()).hexdigest())
