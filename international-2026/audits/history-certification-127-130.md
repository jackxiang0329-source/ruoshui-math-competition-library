# 2026 全球高中数学竞赛 · 认证与原卷核验（第 127—130 轮）

> 原始报告按轮次归档；保留各报告的质检限制、来源与版权说明，旧标题不代表今天仍有效的认证状态。

- [round127_Galois2026_independent_final.md](#record-round127-galois2026-independent-final)
- [round127_UMO2026_independent_final.md](#record-round127-umo2026-independent-final)
- [round128_Fryer2026_independent_final.md](#record-round128-fryer2026-independent-final)
- [round128_Hypatia_Euclid_independent_final.md](#record-round128-hypatia-euclid-independent-final)
- [round129_CEMC_PC_F_full_original_review.md](#record-round129-cemc-pc-f-full-original-review)
- [round129_pascal_seven_diagram_upgrades_pending_source_visual.md](#record-round129-pascal-seven-diagram-upgrades-pending-source-visual)
- [round130_CTMC_individual_independent_final.md](#record-round130-ctmc-individual-independent-final)
- [round130_CTMC_team_relay_independent_review.md](#record-round130-ctmc-team-relay-independent-review)
- [round130_Pascal_2026_independent_final.md](#record-round130-pascal-2026-independent-final)

---

<a id="record-round127-galois2026-independent-final"></a>

## round127_Galois2026_independent_final.md

*原路径：`international-2026/audits/round127_Galois2026_independent_final.md`*

# Round127 — 2026 CEMC Galois Grade 10, independent whole-paper source QA

Official source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026GaloisContest.html ; 2026 April 1 (Americas) / April 2 (elsewhere), time 75 min, **4 problems with 13 parts**. CEMC © University of Waterloo, CC BY-NC 4.0: https://cemc.uwaterloo.ca/copyright . Noncommercial educational adaptation with attribution only, not unrestricted resale.

Full official HTML source for Q1–Q4 and their **all 13 subparts** independently compared to existing Chinese archive `working/library-restored/2026_CEMC_Galois_Hypatia_8q.tex`. Exact arithmetic, congruence constraints, coordinates, inequality bounds and required proof-construction instructions all retained. The original Q2 ABC coordinate diagram has been independently redrawn by TikZ exactly at A(3,4), B(2,1), C(6,1), with correct adjacent point names; it does not imply geometric assumptions beyond the original source coordinates. No other math-essential original figures.

A separately compiled `certified/CEMC/Galois2026_4questions.tex` file extracted from already translated 8-question historical joint document (net new translated originals **0**); under local TeX Live, `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` **PASS twice**, output **2 physical A4 pages** with no Overfull or Underfull boxes. All output pages individually rendered and visually checked. Warning about missing CJK monospaced family is a font fallback and does not affect the source statements or diagrams.

This is a **newly independently certified existing translated full paper**, increasing target strict whole-paper count **4/50 → 5/50**. Latest slot16 was unassigned. 47 archived documents count remains unchanged; standalone certified version is an extra derived source file. Further non-CEMC exam sheets still need source and rights QA; Hypatia remains pending because original question 3 figures have not yet been faithfully reillustrated.


---

<a id="record-round127-umo2026-independent-final"></a>

## round127_UMO2026_independent_final.md

*原路径：`international-2026/audits/round127_UMO2026_independent_final.md`*

# 2026 UMO Full-Paper Independent Source QA — 2026-11-11

Official source: https://utahmath.org/doc/2026UtahMathOlympiad.pdf ; 2026-04-11, 2 physical PDF pages, **all 6 questions directly compared using rendered PDF page screenshots**. Copyright and noncommercial educational use with attribution: https://utahmath.org/problems/ (UMO committee). This is **NOT** a CC or commercial-use blanket license.

Reused previously saved ChatGPT Library Chinese manuscript `working/library-restored/2026_NZMO_UMO_3papers_20q_legacy.tex`, extracting UMO only. Source page 1 problems 1–4, page 2 problems 5–6; each equation, domain restriction, quantifier, proof instruction, all Q6 (a)/(b), and all visual dependencies individually verified. Q2 dog vs James legal arrows and turn order, Q3 front/top/left 3x3 orange projection silhouettes and labels, and Q5 radial/left-turn n=2 diagram matched source at the structural level. No unauthorized copied original source images; TikZ redraw credited as independent figures.

Technical check: local TeX Live XeLaTeX `-no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` run twice (PASS/PASS), output 3 A4 PDF pages, **0 overfull boxes**, all 3 pages rendered to PNG and visually reviewed. Four harmless underfull hbox and one CJK monospace fallback warning; no clipped diagrams. **Generated PDF not committed into GitHub as binary**, reproducible from this TeX.

This **promotes ONE EXISTING translated full paper** to independent strict source-and-typesetting certification, moving strict target count 3/50 -> 4/50; it adds 0 newly authored translations. Strict target slot 15 had been unassigned and is reserved for UMO. Per-question checks: `qa/round127_UMO2026_6question_official_QA.csv`.

---

<a id="record-round128-fryer2026-independent-final"></a>

## round128_Fryer2026_independent_final.md

*原路径：`international-2026/audits/round128_Fryer2026_independent_final.md`*

# 第128轮 CEMC Fryer 2026 九年级竞赛全卷独立核验

官方来源：
- 2026完整官方四题（HTML）：https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026FryerContest.html
- 2026官方原卷（PDF，4物理页）：https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Fryer%28E%29FINAL.pdf
- CC BY-NC 4.0版权声明（CEMC自有资源，署名、非商业）：https://cemc.uwaterloo.ca/copyright

## 来源与数学完整性

四道大题的12个末级小问完整逐项比对官方英文网页及原卷PDF的物理第2–3页。Q1三幅点阵原图直接查看，明确8×6外矩形、1×1缺口、第二幅三角形缺口底6高2、第三幅梯形AD5/BC3/CD8和向下延长面积两倍；Q2指数上限是 **2^53** 而不是253；Q3圆柱S/U/T/V/W与水面水平、`0<=WV<UV`、WV=0时水量一半、半径8高度12体积624π；Q4 Dunbar数列每项正整数、第二项严格大于第一项、所有有序对、41440乘积。**12/12原文语义、数学数字与量词PASS**，详见 `qa/round128_Fryer2026_12parts_official_QA.csv`。

## 图形全部补齐

在旧ChatGPT Library已存在的 `working/library-restored/2026_CTMC_Individual_Fryer_14q_from_zip.tex` 内独立提取Fryer4题；新增**5张可编辑TikZ图**：Q1(a/b/c)三幅点阵及不等比例向下延长，Q3倾斜前后两幅圆柱。原图PDF第2页和第3页已经截图对比：三幅点阵各位置关系、阴影区域与题中尺寸一致；倾斜水面图通过TikZ中 `WV=1-2tan25°` 构造水平水位，确保同时经过S和侧边UV上的W。并非原作者官方PNG图像，不附解题答案。

## 实际PDF技术检查

`certified/CEMC/Fryer2026_4questions.tex` 本地XeLaTeX **PASS/PASS**，生成**3页A4 PDF**，5张TikZ全部渲染、3页均人工查看，`Overfull 0`、`Underfull 0`、全部页面包含文本且未出现缺页。提交的Git blob SHA `c49e16285c8d5e74846cbc9bd94864734d5017bf` 与实际编译的本地LaTeX二进制内容的Git SHA完全一致。完成的是严格原题内容、图形结构与排版核验，不是所有数学解答的独立证明。编译生成的临时PDF并未作为Git二进制文件上传。

## 诚实计数

本次是用户已有12小问中文旧稿整卷晋级严格认证，**净新翻译数0**。若最新严格目标18号以后还有空槽，可从7/50晋级8/50。保留CEMC署名与非商业使用许可，不得公开商业售卖或冒充官方中文译本。


---

<a id="record-round128-hypatia-euclid-independent-final"></a>

## round128_Hypatia_Euclid_independent_final.md

*原路径：`international-2026/audits/round128_Hypatia_Euclid_independent_final.md`*

# 第128轮：2026 CEMC Hypatia 与 Euclid 整卷独立来源终审

日期 2026-11-11。现有中文稿来自ChatGPT历史文件库，并已在GitHub `working/library-restored`；**本轮原创新译0套、0题**。本轮晋级的是已有全卷的独立严格审查。

## 官方来源及版权

- Hypatia Grade 11（2026-04-01美洲、04-02其他地区）：官方原题 https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026HypatiaContest.html ，完整PDF https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Hypatia%28E%29FINAL.pdf 。
- Euclid（2026-03-31美洲、04-01其他地区）：官方原题 https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026EuclidContest.html ，完整PDF https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Euclid%28E%29FINAL.pdf 。
- 版权 https://cemc.uwaterloo.ca/copyright ：CEMC自有材料 **CC BY-NC 4.0**（署名、非商业），不等于无限制商业授权。保留原作、非官方中文翻译和改编说明。

## 逐题逐小问数学来源核验

- **Hypatia 4道大题、12小问**：官方原卷题1、2及文字Q3、Q4，特别核对峰形数 `0<A<B<C<10`、两个不等式阈值、圆半径36/10、49/12、18/5与相切关系、Sorensen三次正平方和的所有条件。原卷PDF物理页2–3（零基截图1、2），独立对照全部数学题目和附属几何图。
- **Euclid 10道大题、25小问**：官方原卷PDF物理页2–5（零基截图1–4）对照算式、量词、数域、图形、小问、特别提示/注释，不遗漏第10题两条闭式表达式说明。原稿里原卷日期与150分钟准确。对四张数学条件相关图独立补绘。逐条对照登记在 `qa/round128_Hypatia_Euclid_37parts_official_QA.csv`。

## 8幅可编辑TikZ几何结构证据

Hypatia（4组）：相切圆总示意；Q3(a)大、小圆半径比36:10；Q3(b)49:12、圆心距37及直径垂直切线；Q3(c)18:5、三圆相切（内切、外切关系均几何构造正确）。Euclid（4组）：Q4(b)平地再上坡路径；Q5(b)正方形四顶点及抛物线 `y=x^2-4` 交点，侧长 `2(√5−1)`；Q6(b) `AB=AD` 且45°/135°两角；Q8(a)半径2的圆、互为直径的AB/UV、AC切线及 `BU=2UC`。图形都是根据官方原卷独立数学复绘，不复制版权原图。对应图形参数约束的最大数值残差 **4.5e-16**（双精度计算抽检），但独立示意不等于原图片素复刻。

## 真实XeLaTeX构建及视觉质量

在本地TeX Live，用 `xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode` **每份独立执行两遍**：
- `certified/CEMC/Hypatia2026_4questions.tex`：**PASS/PASS，3页A4，4张TikZ，Overfull 0，Underfull 0**，3页全部渲染后查看；
- `certified/CEMC/Euclid2026_10questions.tex`：**PASS/PASS，3页A4，4张TikZ，Overfull 0，Underfull 0**，3页全部渲染后查看。
- **精确一致性**：本轮在GitHub生成两个LaTeX Git blob并与实际通过编译的本地TeX做 `git blob SHA-1` 字节哈希比对，Hypatia `61e65e68b661cc05f5c92d5b0563b80d8b6bc954`；Euclid `1feaa8ba1003e1264ab408dd78f2a646b3e85ee9`；**两份100%匹配**。测试的不是另一份临时源码。

## 统计

上述两份是新获得整卷独立源证据与生成版式技术证据的旧译稿，若总表两槽尚未分配，严格 **5/50 → 7/50**（Hypatia、Euclid各1套）；本轮没有虚构净新录题。历史47份旧译稿数量不变，`certified/` 另增加2份已核验独立稿。暂存的编译PDF二进制未推送Github，不宣称仓库已有PDF。


---

<a id="record-round129-cemc-pc-f-full-original-review"></a>

## round129_CEMC_PC_F_full_original_review.md

*原路径：`international-2026/audits/round129_CEMC_PC_F_full_original_review.md`*

# Round129 — 2026 CEMC Pascal / Cayley / Fermat: primary-source full paper re-audit

Date: 2026-11-11. This review uses the *official original 2026 English problem PDF*, not other student copies:
- Pascal: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Pascal%28E%29FINAL.pdf (official problem pages 2–5, 25 questions).
- Cayley: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Cayley%28E%29FINAL.pdf (official problem pages 2–4, 25 questions).
- Fermat: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Fermat%28E%29FINAL.pdf (official problem pages 2–4, 25 questions).
- CEMC copyright: https://cemc.uwaterloo.ca/copyright — CEMC self-owned content **CC BY-NC 4.0**. Any Chinese adaptation needs attribution, noncommercial status and derivative disclosure. Translated text is not the official Chinese version.

## Actual existing work and independent source audit
The previously archived user-owned Chinese merged 75-question work is `working/library-restored/2026_CEMC_Pascal_Cayley_Fermat_75q_illustrated.tex`. Existing translation text was **not rewritten from scratch**; 75 official contest positions were located and the CEMC English original PDF mathematics and question order reviewed. All original PDF pages holding the 75 questions were directly inspected as page images, specifically numerical options and diagram dependencies. Detailed statuses for all 75 original questions are in `qa/round129_CEMC_75question_original_QA.csv`.

**Cayley 2026: strict full original-source + geometry + LaTeX PASS (25/25 questions).** Independently reconstructed three *congruent* semicircle arcs with coordinates P=0, R=8, Q=11, T=16, S=19, U=27 (before ×0.3 scaling), hence PQ=RS=TU=11, PR=SU=8, QT=5; the older diagram had PR ≠ SU and was materially misleading. Added exact four mutually tangent radius8 circles with centre square side16 and shaded middle region in official Q21. Replaced Q24 cube cut intersection coordinates so G really lies on AF and EC at (2.625,1.75), and H lies on BF and DC at (3.825,2.0125), unlike the old draft. Existing Q4 equal-step line diagram and Q11 42°/right-triangle geometry independently checked. Cards in Q10 are visually simplified but all numbers and mathematically necessary information are explicitly retained. **2x real XeLaTeX PASS, 5-page A4 PDF, zero overfull**; tested Git blob SHA `1bbcecc09515abba9c06585b9f110fda611ef25d`.

**Fermat 2026: strict full original-source + geometry + LaTeX PASS (25/25 questions).** Replaced Q13 incorrect-proportion rectangle with exact geometry AB=DC=ED=BF=8, EF=10 (scale 0.3, dy=2.4, dx=1.8, hypot=3). Added official Q16 square WXYZ and inner equilateral PXY with P=(2,2√3) for XY=4, retaining ∠WPZ query. Original Q4 seven-number strip, Q7 6:3:1 bird bars, Q17 three six-face cube nets, Q20 3×4 numerical grid checked. **2x real XeLaTeX PASS, 4-page A4 PDF, zero overfull**; tested Git blob SHA `41e89701f63876179887a09fbdfc8f844b52a835`.

**Pascal 2026: 25-question complete standalone working TeX, NOT strictly final-certified.** All 25 question positions retained, 2x real XeLaTeX successful to 5 pages with zero overfull; verified Git blob SHA `d8399c27ea00c5c78ef99b8e9c705dec05c4b54e`. However actual original PDF visual check exposes **high-risk graphical defects**: Q10 hand-rendered six shaded squares include non-faithful shading area/partitions; Q17 original five-piece puzzle silhouettes absent; Q23 flower-shaded area diagram absent; Q25 the three crucial corner-cut hexagon diagrams absent; and Q5 cube is only text, Q11 numeric pyramid needs precise comparison. No false promotion. Official illustration of Q12/Q14 also omitted. Before independent strict certification these need geometric redrawing and source-page image reinspection.

## Technical compilation and honest completion metric
Each separated 25-question TeX built twice locally with real XeLaTeX; original three working drafts generated 5+5+4=14 PDF pages, all compilation success and zero overfull. After last-source corrections, certified Cayley still 5 pages (double built), certified Fermat still 4 pages (double built). Their Git blob SHA strings were compared with exactly the locally compiled UTF-8 TeX files, avoiding false local-version vs Github-version claims. PDF build outputs remain in temporary work storage and are **not yet committed as binary GitHub PDFs**. Both final paper page sets were rendered and checked for content/layout clipping; original page image captions and source rights are documented.

**Strict complete papers now 10/50 (previously 8/50)**: the two already translated Chinese archives Cayley and Fermat moved into `certified/CEMC/`; **net-new human translations=0**. Pascal remains `working/CEMC_2026/`, not certified. Original 47 archive documents remain unchanged; standalone derived files have their own separate count. No solutions were independently re-proved; this QA certifies fidelity of problems, math conditions, choices, figures and typesetting, not correctness of a new answer book.


---

<a id="record-round129-pascal-seven-diagram-upgrades-pending-source-visual"></a>

## round129_pascal_seven_diagram_upgrades_pending_source_visual.md

*原路径：`international-2026/audits/round129_pascal_seven_diagram_upgrades_pending_source_visual.md`*

# Round129 — Pascal 2026 second-pass mathematical diagram reconstruction (PENDING STRICT FINAL)

Official original source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Pascal%28E%29FINAL.pdf . CEMC copyright CC BY-NC 4.0, attribution/noncommercial required: https://cemc.uwaterloo.ca/copyright .

This **existing full 25-question Chinese draft** has been upgraded to a mathematically richer standalone editable LaTeX `working/CEMC_2026/Pascal2026_25questions_study_draft.tex`. Seven previously missing/weak diagram locations received new or corrected editable TikZ drawings (Q5 cube with nine visible edges; Q12 exact point P(2,3) coordinate grid; Q14 square WX=15 with VZ=17, exact WV=8; Q17 five tabs/notches; Q23 four-semicircle flower overlap; Q25 three stages of corner-cut hexagon; Q10 shading panel fraction corrected to source category). The work now has **11 TikZ environments** and has been **double-built with XeLaTeX** to **5 A4 PDF pages** (PASS/PASS; 0 overfull), all pages rendered and visually spot-inspected.

### Independent mathematical diagram checks
- Q10 six grids each 4×4, shaded areas in panel order: `4/16, 4/16, 8/16, 5/16, 8/16, 4/16`. Therefore there are exactly three diagrams with 25% shaded area, as required by the original question. Outer/inner equal-area subdivisions in panels 3 and 5 were made mathematically consistent (large pieces 6 & small 2 for #3; four outer 3-square pieces and four inner 1-square pieces for #5). **Visual partition geometry/placement may not exactly match the printed source** and remains pending.
- Q14 official square WX=15, VZ=17: `WV=√(17²−15²)=8`; the TikZ figure uses scale 3/15 giving WV=1.6, horizontal=3, VZ=3.4 exactly.
- Q23 four semicircles each radius 5 overlap in four congruent petals: per-petal lens area `(25π/2)−25`, total area `50π−100≈57.0796`; draw uses two-circle clipping for each intersection (square coords 0..4 rescaled). This is a math check of shaded geometry, **not an answer-book submission**.
- Q25 Q1 triangle ABC side6; the illustrative cut a=b=1, c=2 meets a+b,a+c,b+c <6. Six-sided polygon topological sequence and PQRSTU vertex order preserved. The example is explicitly identified as illustration, not official fixed parameter values.
- Q17 five puzzle tabs (trapezoid / semicircle / triangle / triangle / semicircle) and notches (triangle / semicircle / semicircle / trapezoid / trapezoid) now visualized and original rotate-but-no-flip instruction preserved.

### Why it is still NOT in certified
Exact **shaded partition outlines of Pascal Q10**, source puzzle *contour shapes* of Q17 and numeric pyramid Q11 require one more original-image pixel-structure comparison. Existing type-correct drawings and numerically equivalent shaded areas are not by themselves proof of visual fidelity to the source. Preserve strict 10/50 certified complete papers; this Pascal file remains an independent working master. 0 net-new translations authored (the 25 Chinese statements existed in the ChatGPT Library).

The Git blob SHA `193b515f6c88cdfe356d5b6987a9e13c7cc8f9dc` is **byte-for-byte identical to the 2× XeLaTeX tested and 5-page rendered source file**. Generated PDF binary is not in GitHub.

## Final typesetting regression
Reduced unused list spacing from 9pt to 7pt and removed one redundant trailing provenance notice after the problem set: this eliminated an otherwise nearly empty last PDF page (6→5) **without modifying mathematical question text, symbols or pictures**. Re-ran XeLaTeX twice, PASS/PASS, 5 A4 pages, zero overfull boxes. Final tested Git source SHA `193b515f6c88cdfe356d5b6987a9e13c7cc8f9dc`. Retain original-image Q10 panel shape and puzzle-contour verification as PENDING; no strict count increase.


---

<a id="record-round130-ctmc-individual-independent-final"></a>

## round130_CTMC_individual_independent_final.md

*原路径：`international-2026/audits/round130_CTMC_individual_independent_final.md`*

# Round130 · 2026 Canadian Team Mathematics Contest, Individual 10/10

Official CEMC contest: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html (Individual Problems, 45 min; all 10 numbered problems).
Official CEMC solution: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCSolutions.html (only to verify drawn geometric configuration, not copied as a solved answer-book).
Copyright: https://cemc.uwaterloo.ca/copyright — University of Waterloo's CEMC original materials CC BY-NC 4.0; **attribution and noncommercial use only**.

## Independent problem-by-problem QA
All **10/10 original 2026 Individual problems** were compared against the actual official CEMC English HTML math text and the existing Chinese translation in `working/library-restored/2026_CTMC_Individual_Fryer_14q_from_zip.tex`. Key ambiguity checks: Q2 duplicated digit 2 and zero leading exclusion; Q6 xyz≠0; Q7 hexagon/trapezoid vertex labels AGJF/CHGB/EJHD and GH=HJ=GJ=3; Q8 the midpoint (7/2,21); Q9 all three A/B run restrictions and full example; Q10 d integral, second common term above 2026 precisely 2258. Audit rows: `qa/round130_CTMC_individual_10q.csv`. **This is source-accuracy and faithful typesetting QA, not an independent proof of contest answers.**

## Exact, independent Q7 TikZ drawing
Set regular hexagon ABCDEF circumradius=side 2: A(0,2), B(√3,1), C(√3,-1), D(0,-2), E(-√3,-1), F(-√3,1). Then G midpoint of AB=(√3/2,3/2), H midpoint of CD=(√3/2,-3/2), J midpoint of EF=(-√3,0).
Thus GH=3 and GJ=HJ=3; AGJF, CHGB and EJHD form **three congruent trapezoids** and geometrically match the original figure's mathematical conditions. The official solution explicitly confirms G is midpoint of AB and the side length of the regular hexagon is 2. The drawing is an independently redrawn TikZ proof-consistent figure, not a copied image.

## Technical and visual QA
Source `certified/CEMC/CTMC2026_Individual_10questions.tex` was constructed from the archived full Chinese 10 questions plus one independent exact TikZ figure, CEMC credit, and exact original instructions. Git blob SHA `33d5d7d7dc3e62145e114335555c0244cef6859d` **matched locally compiled UTF-8 source exactly**.
Real TeX Live XeLaTeX: 2 passes, both PASS, output **two A4 PDF pages**. Final XeLaTeX log 0 overfull. Both pages rendered and visually reviewed: Q7 and its figure kept together on page2 by `needspace` guard, no orphan text/diagram. The PDF binary itself was not yet uploaded into GitHub, so GitHub hosts reproducibly editable TeX but not a compiled PDF.

## Accounting
This is a **new strict certificate for an old ChatGPT translated document**, not a newly translated test. Strict full-paper target increment **10/50 → 11/50** if no other worker has occupied strict slot22; net-new translations 0. The CTMC Team (25) and Relay (9) are separate contest rounds with math-dependent source diagrams, and **remain pending independent strict**; not included in CTMC Individual certified tally.


---

<a id="record-round130-ctmc-team-relay-independent-review"></a>

## round130_CTMC_team_relay_independent_review.md

*原路径：`international-2026/audits/round130_CTMC_team_relay_independent_review.md`*

# Round130 B: 2026 CTMC Team 25 and Relay 9 strict source and geometry QA

Official primary source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html (25 team problems, three relay groups×3 seats).
Official solutions used solely to verify diagram-dependent original numbers and mathematical consistency: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCSolutions.html .
Rights: https://cemc.uwaterloo.ca/copyright ; CEMC-owned material **CC BY-NC 4.0**, credit CEMC/University of Waterloo, noncommercial derivative Chinese study edition, **not** unrestricted commercial licensing.

## Real mathematical correction to historic ChatGPT archive
Both derived complete rounds originate from `working/library-restored/2026_CTMC_Team_Relay_34q_illustrated_from_zip.tex` (already translated; **0 net-new translations**). 34 official question/seat statements individually compared to authoritative 2026 CEMC HTML. Corrected these prior mathematically misleading drawings without changing the translated question conditions:

**Team Q4**: labelled right angle 90°, plus y18°, 2x84°, x42°, 3x126° around point; rays at 0,90,108,192,234° actually realize the given angle labels (old rays did not).
**Team Q10**: accurate three staggered keyboard rows; D's neighbor immediately below is X and immediately right is F, instead of plain text rows without precise alignment.
**Team Q13**: square ABCD scaled to side4, E=(2√3−2,0), F=(2√3,0), G=(2√3,4), M=EG∩BD=(4√3/3,4−4√3/3), N=FG∩BD=(2√3,4−2√3). Then BD x+y=4, EF=2=AB/2, FG∥BC, and by exact area computation **area(GMN)/area(GEF)=1/2**. Old x_F=3.4 diagram only had ratio 0.4817, not 0.5.
**Relay 2A**: official P=4, R=32, so PR28, PS42, S46 and QR=RS14 ⇒ Q18. Old Q1.8/R4.15/S6.3 drawing violated both distance equalities; redraw at P0,Q2.1,R4.2,S6.3 with scale 0.15, exact.
**Relay 3A**: label angles 23°, 2x°, 61° on a straight line. Official result x48°, so 2x=96°, and angles 23+96+61=180°. Rays now at 157° and61°, old angles inaccurate.
**Team Q1**: verifies 3×3 front and 4×3 side construction of 1×1×2 bricks; this is an independently drawn paired orthographic projection rather than a copied perspective image.
**Relay 3C**: the rectangle has top 5y−x, bottom 2y+5x, right height17, perimeter transmitted t, no extra unstated assumptions.

## Build and reproduction check
- `certified/CEMC/CTMC2026_Team_25questions.tex`: **25/25 official questions**, 4 editable TikZ figures. XeLaTeX 2× PASS, **3 A4 PDF pages**, 0 overfull hboxes. Git blob SHA `00763d3489b27e4461b3da1c1ee43ba145cda07a`, **identical to tested local UTF-8 source**.
- `certified/CEMC/CTMC2026_Relay_9questions.tex`: **3 groups × 3 seat questions = 9**, 3 independent TikZ diagrams, XeLaTeX 2× PASS, **2 A4 pages**, 0 overfull, Git blob SHA `479febcd87d19114fbc2469b7c3709e07116d6fa`, **identical to tested local UTF-8 source**.
- The 5 generated PDF pages were individually rendered and inspected in one 5-page contact sheet for source text and figure placement; diagrams use mathematical equivalence, not pixel replication of the official images. The PDF binary files have **not** been uploaded to GitHub.
- QA detail file `qa/round130_CTMC_team_relay_34q.csv` contains all 34 source comparisons. New results represent **certification of historical Chinese translations**, not newly authored 34 questions. No answer-book solutions were independently re-proved.

## Strict tally
If strict target slots23 &24 remain empty, promote Team and Relay independently. Source rounds are separately administered parts (Individual10, Team25, Relay3×3); **11/50→13/50**, not combined as one full paper. Original archived 47 TeX documents remain intact and continue to contain duplicated historical drafts.


---

<a id="record-round130-pascal-2026-independent-final"></a>

## round130_Pascal_2026_independent_final.md

*原路径：`international-2026/audits/round130_Pascal_2026_independent_final.md`*

# Round 130 · Pascal 2026 full 25-question independent source and mathematical illustration audit

**Date:** 2026-11-11. **Competition:** Canadian Pascal Contest 2026, Grade 9. **Result:** existing saved translation promoted to independently source-and-typesetting certified, no newly authored translations.

## Primary source, scope and licensing
- Official CEMC Pascal 2026 accessible page: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026PascalContest.html
- Official complete paper PDF (6 physical pages, problem body pp. 2–5): https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Pascal%28E%29FINAL.pdf
- CEMC ownership and permitted derivatives: https://cemc.uwaterloo.ca/copyright ; CEMC self-owned material **CC BY-NC 4.0**, attribution/noncommercial only; not a commercial license. This is a **nonofficial Chinese educational translation**, not a sponsor-endorsed edition.

## Strict original question audit
**All 25 original official questions** individually compared to the 2026 English PDF screenshots and the official accessible HTML statements: **20 five-choice (A–E) questions plus 5 Part C integer responses**. Retained all numeric conditions, quantifiers, choices and original problem order. The existing user-owned Chinese manuscript was taken from historical ChatGPT Library and stored in `working/CEMC_2026/Pascal2026_25questions_study_draft.tex`, then split and polished to a standalone certified TeX; **0 net-new translations**. Detailed one-row-per-problem QA in `qa/round130_Pascal_2026_25q_official_QA.csv`.

## Illustration semantics, not copied original pixels
Review used **both** the 2026 original printed figures and the official CEMC HTML's accessible image/math descriptions. User-facing diagrams were independently recreated as editable TikZ to preserve **mathematical information relevant to the answer**, not pixels or source line styling:
- **Q10:** six 4×4 shaded-square problems; official mathematical fractions in order `4/16, 4/16, 8/16, 5/16, 8/16, 4/16` (25%,25%,50%,31.25%,50%,25%); therefore exactly three show 25%. Large and small internal partitions were recomputed via exact areas, not just visual gray approximations. The layout and line styling can differ from original source images, clearly labeled as independent mathematical diagrams.
- **Q11:** original 5-bottom-number addition pyramid, lower numbers 9,2,unknown,1,3, upper 18,y,x relationships; positions and operations preserved.
- **Q17:** official five-piece puzzle classes exactly reproduced as top tab/right hole: trapezoid/triangle, semicircle/semicircle, triangle/semicircle, triangle/trapezoid, semicircle/trapezoid; original *rotate but do not flip* rule preserved. Shapes are not claimed as pixel tracings.
- **Q5, Q6, Q9, Q12, Q14, Q19:** necessary cube visible-edge count, shortest paths, triangle right/equilateral relations, P(2,3) coordinates, square `WX=15,VZ=17`, and 34-unit-square 6×3 + 4×4 polyomino math verified.
- **Q23:** radius5 semicircles on the four sides of a square of side10, intersection lenses form four equal shaded petals; exact math figure.
- **Q25:** equilateral ABC side6 with positive integer three vertex cuts produces hexagon; illustrative `a=b=1,c=2` is **not** claimed an official fixed parameter, and all quantified requirements remain general.

## Real LaTeX/PDF verification
Standalone final `certified/CEMC/Pascal2026_25questions.tex` SHA `df5ab371a3454008e2fa5a2c554786353c51a438` was **computed independently from UTF-8 bytes in the local XeLaTeX-tested source and matched exactly by a GitHub create_blob response**. Document structure: 25 question items, 20 five-choice blocks, 11 TikZ environments.
Double XeLaTeX (two successive passes, `-no-shell-escape -interaction=nonstopmode -halt-on-error`): **PASS/PASS**, final **5 A4 pages**, **0 Overfull hboxes**. All 5 pages rendered for inspection; `\Needspace{20\baselineskip}` ensures Q10 statement/options and its six shaded diagrams appear together on PDF page3 rather than orphaning the figure to another page. This is PDF typesetting/source fidelity certification, **not** a claim that answers or solutions were independently solved.
Compiled PDF binary is **not yet committed to GitHub**; the hosted original is fully editable/rebuildable LaTeX.

## Strict completion and accounting
This **one previously pending full translated paper** advances verifiable strict certified whole-paper tally **13/50 → 14/50**, independently verified against official source; 36 remaining strict target slots. The 47 earlier restored historical TeX documents are a separate count and remain unchanged, including some duplicated draft copies. No newly authored questions or translation count added.

