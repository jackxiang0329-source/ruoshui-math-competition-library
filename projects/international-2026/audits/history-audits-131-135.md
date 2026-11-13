# 2026 全球高中数学竞赛 · 数学、来源与版权复核（第 131—135 轮）

> 所有历史报告无删节归并；认证结论以当前国际项目目录、来源审核与权利状态为准。

- [round131_TFJM_FEM_source_math_reaudit.md](#record-round131-tfjm-fem-source-math-reaudit)
- [round133_failed_actions_and_guard_fix.md](#record-round133-failed-actions-and-guard-fix)
- [round133_ONM2026_8_problems_source_and_rights.md](#record-round133-onm2026-8-problems-source-and-rights)
- [round133_tfjm_20page_archive_preflight.md](#record-round133-tfjm-20page-archive-preflight)
- [round134_github_actions_runner_not_assigned.md](#record-round134-github-actions-runner-not-assigned)
- [round134_tfjm_source_derived_math_examples.md](#record-round134-tfjm-source-derived-math-examples)
- [round135_BWM_2026_8_official_source_and_rights.md](#record-round135-bwm-2026-8-official-source-and-rights)
- [round135_TFJM2026_V2_SHA_locked_19page_strict_certification.md](#record-round135-tfjm2026-v2-sha-locked-19page-strict-certification)

---

<a id="record-round131-tfjm-fem-source-math-reaudit"></a>

## round131_TFJM_FEM_source_math_reaudit.md

*原路径：`international-2026/audits/round131_TFJM_FEM_source_math_reaudit.md`*

# Round131 — 2026 source/math audit: 65 French research leaf items, 40 South African question positions

Official first-party originals visually reviewed from source PDFs, not scraped third-party copies:
- TFJM² 2026 V2 official (12 actual physical pages; version date 2026-01-08; explicit **CC BY-SA 4.0**): https://tfjm.org/wp-content/uploads/2026/01/index.pdf
- FEMSSISA Grade10 official 4-page exam: https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_10_Mathematics_Olympiads-2026.pdf
- FEMSSISA Grade11 official 4-page exam: https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_11_Mathematics_Olympiads-2026.pdf

Reconciled existing **65 TFJM leaf question IDs** and **40 South African source positions** against official question-group/page structure. All 105 rows in `qa/round131_TFJM65_FEM40_priority.csv` are *existing historical records*, not newly translated problems; this is a re-audit at source/issue level and not proof every text line is independent final-certified.

## Concrete source fix: FEMSSISA G10 Q16 axes lost to TeX comment
In `working/FEMSSISA_2026/FEMSSISA_G10_study_draft.tex`, an existing physical source line contained:
`% ... diagrams are not to scale.\n\draw[->]...\draw[->]...`
The characters `\n` are literal backslash+n, **NOT** a line break. Because a percent sign begins a TeX comment, it had swallowed both `\draw` axis commands; the later rectangle was displayed without the original x and y axes. The new text moves both axis commands to real TeX lines (source-only diagram bug fix) and preserves the author's express warning that drawings **are not necessarily to scale**. Q16 conditions `D(0,3)`, `C(3,0)`, rectangle area30 remain unchanged. Historical illustrative polygon area12 does not assert the real area is12.

## Mathematical nonuniqueness in printed South African G11 problems (must not fabricate missing bounds)
- **Q4:** Official printed statement has positive `n` and `623−n` divisible by5,9,11, requests **largest n**. For every integer t≥1 choose `n=623+495t`; then `623−n=−495t` is divisible by 5, 9, and11, and n grows without bound. **There is no finite maximum from printed constraints.** Options suggest a restriction (e.g. requiring 623−n positive) not explicitly written. Preserve source ambiguity.
- **Q12:** Official roots of `ax²+bx+c` are `6±√5`, with no monic or fixed leading coefficient condition. All multiples `a(x²−12x+31)`, `a≠0`, have these roots. Thus `a+b+c=20a` is not uniquely determined; a=1 gives20 and a=−1 gives−20. Do **not** add a=1 or replace any source choices.
- G10 Q17 retains printed extraneous `√2` (and malformed “e a”) beside `50√3`; not a clear proof of which value the publisher intended.
- G10 Q19 original internally says "nine-digit code" and "three digits" but displays `200221100`; keep original nine-digit sequence and report wording inconsistency.

## French TFJM² V2 verified subtle math conditions
- Q2 generalized game: the official V2 source glyphs are **k≥3 and ell≥2**. PDF text extraction may render the ≥ glyph as >; original visual page4 confirms `\geqslant`. **Original Chinese source already correct; do not change it.**
- Q3 sensor sensitivity `s∈(0,1)`, not right-closed, confirmed 2026 V2 p4.
- Q4 0-valued pearls permitted; original French “entier positif” is interpreted in the context of figure5 zeros, as documented by previous study.
- Q5 prints global `alpha∈(0,pi/2]` but 1(b) separately `alpha∈[0,pi/2]`; preserve uncorrected printed inconsistency.
- Q6 original figure8 captions refer to questions 4 and5 whereas fountain-related main problems are numbered3 and4; do not silently renumber.
- Q7 hypotheticals for digit rotation and `3471` are **conditional examples, not actual arithmetic equalities**.
- Q8 (G)'s intervals are `[(k−1)/n,k/n)`; original p10 Question2 has `N(L')=1` wording retained exactly, even though nearby prose defines N(L).
- **All 12 physical pages** have been visually inspected in this round. Nonetheless TFJM 8 full research problems / 65 leaf questions **remain unpromoted** pending actual current full-source XeLaTeX build and final per-leaf audit; no inherited claim that 65 prior QA rows are all certified.

## Rights, completeness, progress
- TFJM has clear CC BY-SA 4.0.
- Public availability of FEMSSISA PDF does not prove publisher grants translation republication. These remain private study drafts / source audits. Neither G10 nor G11 is newly strict-final.
- This round is mathematically substantive QA and a repaired original drawing, **not 105 new translation questions or 3 newly certified papers**. Independent certified whole-paper tally remains **14/50**.

## Round132 follow-up: exact figure mathematics, source is still a study draft
The G10 Q16 coordinate-axes bug was corrected in round131. The formerly illustrative rectangle A(2,5),B(5,2),C(3,0),D(0,3) was orthogonal but area only 12; that could visually contradict the official stated area30. Round132 changes the illustration to A(5,8), B(8,5), C(3,0), D(0,3). Dot product DA·DC=0, determinant absolute value30; all textual givens unchanged. Independent small XeLaTeX test two passes, 1-page PDF rendered and inspected. `scripts/check_round132_femssisa_q16_exact_geometry.py` parses the exact source numbers. Still not a license to publish and not a full-paper certification.


---

<a id="record-round133-failed-actions-and-guard-fix"></a>

## round133_failed_actions_and_guard_fix.md

*原路径：`international-2026/audits/round133_failed_actions_and_guard_fix.md`*

# Round133 — Why both GitHub Actions jobs failed after Round132

Observed live GitHub runs (not estimates):
- `TFJM 2026 V2 Chinese complete research paper build`: push run [43012545305](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43012545305), conclusion **failure**, created 2026-11-11T11:30:47Z, finished within ~4 s.
- `Questions-only LaTeX QA and PDF`: push run [43012910732](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43012910732), conclusion **failure**, created 2026-11-11T11:33:24Z, finished within ~3 s.
- The GitHub API returned **empty step arrays** for both run jobs and the job log download returned HTTP 404 BlobNotFound. Thus we **cannot verify whether a runner actually reached the source checks or XeLaTeX**; it would be wrong to claim these jobs failed specifically while compiling LaTeX.
- Independently verified deterministic *source guard regression*: Round131 Python checker still required G10 Q16 axis ending `(5.8,0)`, and the y axis `(0,-1)`, whereas Round132 safely corrected the actual drawing to axes `(9.3,0)` and `(0,9.3)` to display an exact area-30 rectangle. The stale hard-coded coordinates made the Python guard provably fail if executed. This commit updates the guard to require the correct physical TeX lines.
- The second independent geometry checker `scripts/check_round132_femssisa_q16_exact_geometry.py` parses real TikZ coordinates and proves both perpendicular edges and area30; **it is not replaced or weakened**.

Outcome: Fixes a verified latent test failure, but **does not by itself demonstrate any GitHub Actions success** or full TFJM 8-problem PDF compilation. The actual Actions infrastructure/runner failure is still unresolved until a future run provides logs. Preserve strict full contest tally **14/50**.


---

<a id="record-round133-onm2026-8-problems-source-and-rights"></a>

## round133_ONM2026_8_problems_source_and_rights.md

*原路径：`international-2026/audits/round133_ONM2026_8_problems_source_and_rights.md`*

# Round133 · 2026 Romanian ONM Grade XI/XII: complete 8-problem official-source audit (NOT strict published certification)

**Date:** 2026-11-11. The SSMR 2026 official national contest page https://ssmr.ro/onm2026 links grade11 and grade12 solution/marking PDFs. They contain the **complete statements before the corresponding solutions**, which were checked visually against the existing 4-question Chinese working drafts:

- Grade XI official **six physical pages**: https://ssmr.ro/files/onm2026/faza_nationala/11_solutii_bareme_ONM_2026.pdf, problem starts printed p1,p2,p3,p5; Q3 has parts continued across original pages3-4. GitHub source `working/Romania_ONM_2026/ONM2026_G11_study_draft.tex`.
- Grade XII official **seven physical pages**: https://ssmr.ro/files/onm2026/faza_nationala/12_solutii_bareme_ONM_2026.pdf, problem starts p1,p3,p4,p6; Q3's nilpotence definition extends to p5. GitHub source `working/Romania_ONM_2026/ONM2026_G12_study_draft.tex`.

## Eight source-grounded math and language checks

Grade XI:
1. Both strict inequalities hold for every `x` and positive `n`, and the sequence widths converge to zero **pointwise** for fixed `x`; do not assert uniformity. Both (a) continuity and (b) differentiability questions preserved.
2. The polynomial coefficients `a_0, a_m` are both nonzero, the matrices `A, B` act in `M_n(C)`, and the starting equation is `A f(B)=B`, not the commuted `f(B) A=B`.
3. `f:[0,∞)→[0,∞)` is convex/differentiable; original exponent `s>1`, conclusion uses **all** `t≥1`; both (a) `f(x)≤x` and (b) second inequality preserved.
4. A finite set of `n≥2` distinct `2026×2026` complex matrices is **closed under multiplication**; existence of a nonzero coefficient vector in `{-1,0,1}` with rank ≤1013, not a claim that every such combination has small rank.

Grade XII:
1. Closed radius-`n` disk, points with **both integer coordinates**, limit `a_n/n²`.
2. Squarefree order-`n` group; `d` maximal element order, `N` number of order-`d` elements; both divisibility `(n/d)|N` and inequality `N²≥φ(n)`, without assuming group cyclic.
3. Ring of characteristic prime `p`; count of nilpotent elements ≤ `|A|/p`. **Official printed problem doesn't explicitly state A finite**, so the meaning of the cardinality bound without this restriction merits caution. Do not silently add `|A|<∞`.
4. Continuous real `f`, strict monotonicity **if and only if** the original integral inequality holds for **every pair of distinct** real `x,y`, including either order of integration.

No drawings or A-E multiple-choice options are in these eight printed problems. All 8 have source-grade problem-text matching status PASS in `qa/round133_ONM_G11_G12_8_official_source_QA.csv`. This check concerns problems only, **not the lengthy official solutions, which were not translated or proof-audited**.

## Local archived-source typesetting: precisely scoped

User's prior ChatGPT Library contained `ONM2026_G11_四题中文.tex` and `ONM2026_G12_四题中文.tex`. They were materialized solely as **temporary verification inputs**; actual XeLaTeX TeX Live double builds both PASS, Grade XI PDF **2 A4 pages**, Grade XII **1 A4 page**, zero Overfull boxes. All three pages were rendered; visual spot-check included opening statements and formula layouts. No PDF binary is being delivered as a new local-only final output; earlier GitHub working files are preserved.

**Provenance qualification**: the archived files' Git-blob content SHAs (`7d8d45b412ba5d76ab31ef8fd5aa31d09eb9208e`, `23e10e370eb0cdd9a14e2053ea416a6f2fe443f7`) differ from the currently committed GitHub working TeX SHAs (`cd4148205ec6389f738dfeaf7a945837f3a5eec7`, `a00d96f9d435e722e7e1b33fe40127ca9ef5b1f4`). **Do not claim current GitHub source bytes were compiled in this turn**. Structural source keys were separately checked directly on those GitHub files, but the GitHub Actions runner still reports immediate failures without downloadable steps/logs.

## SSMR ownership and blocked public certification

SSMR's own statement https://ssmr.ro/node/463 confirms that the society owns copyright in the problems and **commercial use requires written consent**. It does **not** explicitly attach an open-source CC license or an unconditional license to publish Chinese derivatives. Original PDFs are public, but publication/translation authorization remains uncertain. Keep both complete old private-study manuscripts in `working/` and their strict slots **8,9 = NO**. Full official source match + older local compile `≠` an unconditional public-reprint license.

**Honest tally:** 8 original source problem statements re-audited, **0 freshly translated problems**, **0 newly certified full sets**; total strict remains **14/50**.


---

<a id="record-round133-tfjm-20page-archive-preflight"></a>

## round133_tfjm_20page_archive_preflight.md

*原路径：`international-2026/audits/round133_tfjm_20page_archive_preflight.md`*

# Round133 — actual ChatGPT Library archived TFJM² V2 combined PDF: 20-page preflight

**This is NOT a GitHub Actions compiled final paper**. It records a user-owned archived PDF already saved by ChatGPT, titled `TFJM2026_V2_八题图形修复整卷.pdf`. It was recovered from the user's private ChatGPT Library and analyzed in a temporary QA environment **without uploading the PDF binary to GitHub**.

## Original archived file identity and reproducible probe

- Size: **1,200,684 bytes**, file SHA256 `f88c63abafb47793f0eedc4bac44897e5966b68607c8e6a1b85986dd7a162212`.
- File `pdfinfo`: 20 physical A4 pages; creator LaTeX/hyperref, producer xdvipdfmx, CreationDate **2026-11-10 06:42:56 UTC**; not the new 2026-11-11 Github workflow.
- PyMuPDF extracted **at least 172 Unicode characters from each of the 20 pages**, no wholly blank text page. Per-page counts, text blocks and vector drawings in [preflight CSV](../qa/round133_tfjm_20page_archived_pdf_preflight.csv).
- All 20 pages rendered as small thumbnails and visually compared in one contact sheet for presence of cover, preface, Q1 to Q8, source-linked mathematical figures, and appendix. This is a **low-resolution structural spot check, not a high-resolution 20-page math/sign-off inspection**.

## Actual source section spans

| Existing archive PDF page | Content |
|---|---|
| 1 | Cover / license / provenance |
| 2 | Preamble and research symbols |
| 3–4 | TFJM problem Q1, six-state chip game |
| 5–6 | Q2, mill game and figure4 nodes |
| 7–8 | Q3, poison/sensitivity system |
| 9–10 | Q4, necklaces |
| 11–12 | Q5, rock-climbing paths |
| 13–14 | Q6, waiting room |
| 15–18 | Q7 digits and Q8 sorting procedure |
| 19–20 | Appendix |

## Essential limits and next gates

The archived PDF is **historical** (created November10) and contains a Q2 figure caption explicitly noting that the node/stick positions require full review; the current GitHub `working/TFJM2026_V2/sources/Q2.tex` was later corrected to exactly collinear nodes in round122. Therefore the old 20-page PDF is **not byte-/version-identical evidence of the current nine GitHub LaTeX source files**. The master `working/TFJM2026_V2/TFJM2026_V2_full_working_corrected.tex` still needs a successful current full nine-source XeLaTeX build and all 65 original research leaf conditions individually checked before `certified/` promotion.

GitHub workflow [TFJM V2](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/workflows/international-tfjm-v2.yml) was changed in Round133 to remove the unrelated South African source check. The resulting [push run 43015794973](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43015794973) nonetheless **failed**; the API had no usable execution steps/logs. No false "build fixed" claim is made.

**Net new translated questions: 0. Newly whole-paper certified: 0. Strict target tally remains 14/50.**


---

<a id="record-round134-github-actions-runner-not-assigned"></a>

## round134_github_actions_runner_not_assigned.md

*原路径：`international-2026/audits/round134_github_actions_runner_not_assigned.md`*

# Round134 · GitHub Actions runner-level failure diagnosis (not a TeX test failure)

Observed at 2026-11-11, from the **connected GitHub repository REST API**, without guessing from source:
- TFJM² 2026 full build: [run 43021289305](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43021289305), job `tfjm_source_and_pdf` ID **130524842364**. Result `failure`; `runner_id=0`, empty `runner_name`, `steps=[]`. Job timestamp 2026-11-11T12:32:58Z → 12:33:00Z.
- Nationwide Chinese math league original build: [run 43021289653](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43021289653), job `questions_only` ID **130524843063**. Identical `failure`, `runner_id=0`, empty `runner_name`, `steps=[]`, ~2 sec.
- Previous TFJM run [43015794973](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43015794973) was also unsuccessful. The requested job logs returned `BlobNotFound` and no executed step list.

## Diagnosis supported by API data
Both **independent workflows**, one for `international-2026/` and one for the original nationwide math pipeline, failed **before a runner was recorded as assigned and with zero steps recorded**. Therefore there is **no evidence that any Python source checker, dependency installation, or XeLaTeX command ran or failed**. Do not misattribute this to an incorrect TFJM LaTeX formula. The current script and source-check logic were separately reviewed and executed for selected examples against GitHub source text in the assistant environment; that is not equivalent to successful GitHub Actions execution.

Possible reasons include repository/account-side runner availability, an Actions usage/budget or billing block, or a GitHub platform issue. **The REST fields do not expose an unambiguous root cause.**

Official GitHub troubleshooting: https://docs.github.com/en/actions/how-tos/troubleshoot-workflows and billing/usage: https://docs.github.com/en/billing/concepts/product-billing/github-actions .

## Zero-cost user-side checks
1. Visit one of the above GitHub Actions run pages signed in and inspect any top banner/annotation, especially a spending-limit or payment message. That message is not included in the available REST response.
2. In GitHub account Settings → Billing and licensing → Usage, inspect the Actions allowance/budget and account restrictions; also review repository Settings → Actions permissions.
3. If included usage is available and no local restriction is visible, contact GitHub Support with the two run IDs, job IDs, and `runner_id=0/steps=[]` evidence. **Do not add a paid plan/payment method merely because this report exists**; the user prefers free hosting.

Until a new run is **actually assigned a runner and executes steps**, we cannot call the TFJM latest full paper "two-pass GitHub XeLaTeX compiled". No strict whole-paper certification is added; existing **14/50** remains unchanged. The current job runs are left untouched and existing domestic scheduled jobs are preserved.


---

<a id="record-round134-tfjm-source-derived-math-examples"></a>

## round134_tfjm_source_derived_math_examples.md

*原路径：`international-2026/audits/round134_tfjm_source_derived_math_examples.md`*

# 第134轮：TFJM² 2026 V2 8道研究题的真实源码数学不变量 QA

主办方正式原卷（2026-01-08 V2，共12物理页）：https://tfjm.org/wp-content/uploads/2026/01/index.pdf ，原卷明确许可 **CC BY-SA 4.0**。

本轮直接从 **GitHub `main` 现有 Q1–Q7 的真实 TikZ 坐标、数字序列、路径长度表达式与表格数据**抽取并计算，不靠此前的“看起来一致”文字说明。关键核验为：

1. **Q1 薯片 6+6 阶段图**：经典各阶段剩余 `9,7,6,3,2,0`；五回合每次只拿取开局时暴露的各摞顶片，Anita吃掉 `2+3+2=7`，Auriane吃掉 `1+1=2`；金字塔阶段 `10,9,7,5,3,0`。
2. **Q2 磨坊图形 24点/16棒**：从 `\coordinate` 抽取8个原始点，再用三个高度 `0,2.25,4.5` 全部展开；每层四根直棒、四根跨层棒。逐棒计算精确有理数叉积和线段夹点、逐点计算关联度。**16/16棒恰有3点，24/24点恰属2棒**，并非以前静态表达式 `3*8==24` 的假检验。对照官方原卷印刷第4页图4（PDF物理页4）。
3. **Q3**：探测器灵敏度 `s∈(0,1)` 原印右开，不擅改；`k≤N`。
4. **Q4**：从真实 `\necklace` 图示数据得到 A/B/C 各5颗、各价值合计6；以循环位移算法验证 **A与B等价，C与A不等价**。
5. **Q5**：官方图6等长攀岩配置，三个蓝色步长同为 `l1=1.7`，两条橙色步长同为 `l2`；使用三角函数核对5段真实几何长度、严格向上、共享顶点；保留外层/局部 $alpha$ 取值端点差异。
6. **Q6**：逐个提取TikZ `\gcell` 共四个3×4网格（图7左12格、右5个已占位置；图8各12格），与官方原图上下左右箭头、空位、喷泉位置逐项一致；图8左6个喷泉、右3个喷泉。
7. **Q7**：真例 `2×163=326`，而 `253` / `3471` 原卷都只是条件假设数字映射，未把假设误记为真正乘法等式。
8. **Q8**：以精确分数执行原算法 `G`，原输入 `[.1,.8,.7,.2]` 第一轮输出 `[.2,.1,.8,.7]`，第二轮 `[.1,.2,.7,.8]`；同原卷打印例子。第8研究题8个编号子问及补充研究条目仍沿用原有65叶QA片，另含第7研究题8叶，共65个位置，且唯一索引分布 `8,6,9,9,9,7,8,9`。

自动脚本：`scripts/check_round134_tfjm_exact_math_examples.py`（仅Python标准库）；配合旧版 `check_tfjm_round122.py` 和 `check_round133_tfjm_source_invariants.py` 在TFJM GitHub Actions XeLaTeX编译之前启动。此测试由实际源码读取数据，不是伪造通过的 CI 状态。原卷图像截图人工复核得到参数和图意证据。

**质量边界：**上述图形、样例和数字参数均通过本轮独立逻辑验算，并记录于 `qa/round134_tfjm_8problem_exact_math_example_checks.csv`，但**并不代表65个研究叶子题的每一个量词和完整题干已经独立逐字终审**，更不意味着Github Actions真正成功编译。此前 GitHub TFJM 工作流因runner/执行步骤不可读仍为failure。旧20页历史PDF与最新GitHub源码不一致。

**统计**：本轮严格认证仍14/50，TFJM第1槽仍为NO；净新增翻译0，未捏造PDF二进制已上传。


---

<a id="record-round135-bwm-2026-8-official-source-and-rights"></a>

## round135_BWM_2026_8_official_source_and_rights.md

*原路径：`international-2026/audits/round135_BWM_2026_8_official_source_and_rights.md`*

# 第135轮续批：德国BWM 2026两轮共8题官方PDF独立来源QA

德国主办方[官方试题存档](https://www.mathe-wettbewerbe.de/aufgaben)提供[2026第一轮原卷PDF](https://www.mathe-wettbewerbe.de/fileadmin/Mathe-Wettbewerbe/Bundeswettbewerb_Mathematik/Dokumente/Aufgaben_und_Loesungen_BWM/2026/BWM_Aufgabenblatt_2026_1.pdf)和[2026第二轮原卷PDF](https://www.mathe-wettbewerbe.de/fileadmin/Mathe-Wettbewerbe/Bundeswettbewerb_Mathematik/Dokumente/Aufgaben_und_Loesungen_BWM/2026/26_2_Aufgabenblatt.pdf)。本轮实际查看两份2页官方PDF的正反面，分别按德文原题逐项复核旧中文译稿 `working/library-restored/2026_Germany_BWM_Rounds1_2_8q.tex`（Git blob `dd1a5676f6451dda00676cb3f2ded8cde2d43333`）。第一轮4题、第二轮4题，逐题原卷条件见 `qa/round135_BWM_2026_8_official_source_QA.csv`。

**重要语义校验**：第一轮电话10位号码缺失数字非零，统计小于1至10的总频数被9整除；三元组的整除方向不能反；四面体不必规则且要求二重转轴条件与四个面周长相等的双向证明；黑板游戏使用真因子、起点2、写下严格大于2026的数者输。第二轮第1题是**三进制2026^2026末尾为2026的三进制完整数位**，独立核算 `2026=(2210001)_3`，`2026^2026≡2026(mod3^7)`；第2题和式上限**k**，含j=0，要求当且仅当；第3题所有面积q的闭三角形的共同部分；第4题单射及每个闭矩形整个点集的映射，两结论分别研究。

截止日期分别为2026-03-02和2026-08-24，已在本轮审计时结束；第二轮官方PDF原图带有“Vorläufig bis 24. August 2026”的暂定水印，保留事实，不擅写最终修改过的来源。没有提供参赛者答案。该官网**没有核实到开放授权中文全文改编和公开再版的许可证**；公开可下载不自动等于CC许可。因此只更新既有旧稿的源证据，不重复推送完整受权利约束的题面，不将其晋级certified。机器检查 `scripts/check_round135_BWM_originals.py` 只验证题面关键数字、逻辑与抽样算术，不证明两整套全部解答，也不证明公开转载许可。**严格整卷数保持15/50，净新翻译0。**


---

<a id="record-round135-tfjm2026-v2-sha-locked-19page-strict-certification"></a>

## round135_TFJM2026_V2_SHA_locked_19page_strict_certification.md

*原路径：`international-2026/audits/round135_TFJM2026_V2_SHA_locked_19page_strict_certification.md`*

# 第135轮 · 2026法国 TFJM² 官方V2完整65个末级子问题题面严格认证（15/50）

**主办方原卷：** TFJM² / Animath, *Problèmes du 16ème Tournoi Français des Jeunes Mathématiciennes et Mathématiciens*, 官方 **V2 修订于2026-01-08**，共**12张物理PDF页**。来源：https://tfjm.org/wp-content/uploads/2026/01/index.pdf 。原作明确 **CC BY-SA 4.0**，本中文翻译与独立TikZ改编署名且同许可证共享。**本库只收题面、不附开放研究问题的解答或证明；严格终审是题目/图形忠实度和PDF排版的认证，不等于已解决65题。**

## 首次取得当前Github源码精确二进制构建证据（不是旧版20页PDF）

针对真正当前GitHub `main` 的**九份源稿及一份认证主稿**，逐一比对 Git blob SHA 并在独立可用TeX环境运行两遍 XeLaTeX（全部PASS）；由于GitHub Actions工作流当前出现 `runner_id=0, steps=[]`，本次**不依赖Github Actions**。已取得真实合订版**19页A4 PDF**，执行两遍编译，19页都已逐页渲染成接触图浏览，均有正文，编译日志**0个Overfull hbox**。这是当前源直接得到的新构建，不是11月10日的旧20页合订本。

- 前言、Q1、Q2、Q3、Q4、Q5、Q6、Q7（本文件含第7与第8研究大题）、附录，共9份可以独立编译的 TeX，每份2遍。
- 认证封面与PDF拼版：`certified/TFJM2026_V2_8research.tex`，**Git SHA `fbba1d730d9b8eb1a2a5f41b320edaa61d9560ce`**；独立实测拼版**2遍**，19页。所有章节均来自 `working/TFJM2026_V2/sources/` 并按声明顺序包含。
- 依实际源码SHA锁定、故障即停止的自动构建：`certified/TFJM2026_V2_build.sh`（Git SHA `0bb8fc3a98f24764513cf79781b33d4590759829`），用 `git hash-object` 实际检验所有九份正文和主稿SHA；依序分别双遍编译，验证最终19页及无Overfull。在有 `xelatex`、`pdfinfo` 与字体的环境可独立重现。**本轮已真实执行过该脚本，PASS**。
- 为保证末尾的版权说明不独占一页，Q4项链章改正 `headheight=15pt`，将多余尾页 `\vfill` 改为 `\medskip`，将章节总页数从2缩至1；数学原题字句未删改，重编后该章1页、无页眉警告。修改后Q4当前准确Git SHA **`8be0ce52f6f2dc4ea8f61084350de83641c32502`**。
- 其他九章源码SHA：`Preamble=42469ea678fcdbb41cd791333a29b41a5a416238`、`Q1=0763ad8c4b8036b1f8736482552168e0f5e4a7e9`、`Q2=f3c841565d007c33948a68f534a590eaf73b6538`、`Q3=b7f4b9320220ec9af7ca9f1effb532f3cced009e`、`Q5=ce31caa0a98717e0d21bbde1b7e88d5587c97207`、`Q6=b472dbbd8b36a3d098dc8c9633616ca6c492786d`、`Q7=de593385c7d3242ae56cfa5051d03201ba9a222c`、`Appendix=39beb7f597968b3e78d407601f5ae45d1c43ae9f`。
- 构建出的**PDF二进制尚未提交GitHub**，GitHub托管完整可编辑源码＋锁定构建脚本，不误称已有已上传的PDF附件。GitHub Actions依旧未分配runner，**新成功构建由独立本轮TeX环境实现，并非GitHub Actions运行成功**。

## 原始12页逐页图像与65个末级问题核验

本轮重新检查官方V2完整**12/12页图像**（包含第1页前言与末页附录），复核完整8道研究大题与 `qa/TFJM_round119_65_leaves_QA.csv` 的**65个历史叶子小问题**唯一索引：各组对应 `1→8, 2→6, 3→9, 4→9, 5→9, 6→7, 7→8, 8→9`（总65）。新增独立 `qa/round135_TFJM2026_V2_65leaf_certification_QA.csv` 为每个索引记录官方页码、实际Git源码文件、源码SHA、许可证、逐题核对范围与当前构建证据。先前第119轮的历史 `strict_final=NO` 记录**原样保留**，以免抹去真实历史与破坏此前来源校验；新版文件对应本轮签发的题面认证。

**已通过的严格数字/图形原题条件：**
- Q1 经典薯片各阶段剩余数9,7,6,3,2,0，Anita7 vs Auriane2；金字塔示例六阶段与官方一致。
- Q2 原图棋盘24节点、16根直棒，实算每根棒恰有3点、每点恰有2棒；原V2条件 **k≥3，ℓ≥2**，不要把PDF提取错误的`>`理解成严格大于。
- Q3 完美/阈值/随机/动态检测，浓度阈值 **s∈(0,1)** 严格开区间。
- Q4 三幅长度5、总价值6的项链示例，A/B旋转同构，允许价值零，第三幅不同。
- Q5 3段等长蓝路径与2段等长橙路径，皆严格向上；官方总定义 `alpha∈(0,pi/2]` 与1(b)子问题 `alpha∈[0,pi/2]` **原稿内部不完全一致，保留如印**。
- Q6 图7、8所有四个3×4箭头座位/喷泉示意，左6、右3个喷泉；原图8文字把喷泉问题称为第4、5问而非正文的第3、4问，明示原印差异。
- Q7 真实 `2×163=326`，`253` 与 `3471` 数字倍增纯为假设示意，不能作真等式；图9箭头与原题逐箭头对应。
- Q8 原分数半开区间插入算法 `G`，第一次输出 `[.2,.1,.8,.7]`，反复一次 `[.1,.2,.7,.8]`；原稿 `N(L')=1` 一处印刷记号保留并备注。

## 审批边界与数量

题目/数学量词/所有研究小问及图形勘误 **65/65 来源核对通过**；19页PDF版式构建通过且全部页面可阅读。未求出开放题答案，也不声称每道研究题都有完整解答；没有将本次源码处理算成65道新翻译。认证完整**一套V2原题册**，使目标整卷由14/50正式增至**15/50**，剩余35套，旧47份历史TeX保持。PDF以脚本构建可复现；GitHub Actions计费/runner故障仍需独立处理。

