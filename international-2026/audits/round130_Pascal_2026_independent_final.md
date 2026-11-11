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
