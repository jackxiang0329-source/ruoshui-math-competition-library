# Round129 — Pascal 2026 second-pass mathematical diagram reconstruction (PENDING STRICT FINAL)

Official original source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Pascal%28E%29FINAL.pdf . CEMC copyright CC BY-NC 4.0, attribution/noncommercial required: https://cemc.uwaterloo.ca/copyright .

This **existing full 25-question Chinese draft** has been upgraded to a mathematically richer standalone editable LaTeX `working/CEMC_2026/Pascal2026_25questions_study_draft.tex`. Seven previously missing/weak diagram locations received new or corrected editable TikZ drawings (Q5 cube with nine visible edges; Q12 exact point P(2,3) coordinate grid; Q14 square WX=15 with VZ=17, exact WV=8; Q17 five tabs/notches; Q23 four-semicircle flower overlap; Q25 three stages of corner-cut hexagon; Q10 shading panel fraction corrected to source category). The work now has **11 TikZ environments** and has been **double-built with XeLaTeX** to **6 A4 PDF pages** (PASS/PASS; 0 overfull), all pages rendered and visually spot-inspected.

### Independent mathematical diagram checks
- Q10 six grids each 4×4, shaded areas in panel order: `4/16, 4/16, 8/16, 5/16, 8/16, 4/16`. Therefore there are exactly three diagrams with 25% shaded area, as required by the original question. Outer/inner equal-area subdivisions in panels 3 and 5 were made mathematically consistent (large pieces 6 & small 2 for #3; four outer 3-square pieces and four inner 1-square pieces for #5). **Visual partition geometry/placement may not exactly match the printed source** and remains pending.
- Q14 official square WX=15, VZ=17: `WV=√(17²−15²)=8`; the TikZ figure uses scale 3/15 giving WV=1.6, horizontal=3, VZ=3.4 exactly.
- Q23 four semicircles each radius 5 overlap in four congruent petals: per-petal lens area `(25π/2)−25`, total area `50π−100≈57.0796`; draw uses two-circle clipping for each intersection (square coords 0..4 rescaled). This is a math check of shaded geometry, **not an answer-book submission**.
- Q25 Q1 triangle ABC side6; the illustrative cut a=b=1, c=2 meets a+b,a+c,b+c <6. Six-sided polygon topological sequence and PQRSTU vertex order preserved. The example is explicitly identified as illustration, not official fixed parameter values.
- Q17 five puzzle tabs (trapezoid / semicircle / triangle / triangle / semicircle) and notches (triangle / semicircle / semicircle / trapezoid / trapezoid) now visualized and original rotate-but-no-flip instruction preserved.

### Why it is still NOT in certified
Exact **shaded partition outlines of Pascal Q10**, source puzzle *contour shapes* of Q17 and numeric pyramid Q11 require one more original-image pixel-structure comparison. Existing type-correct drawings and numerically equivalent shaded areas are not by themselves proof of visual fidelity to the source. Preserve strict 10/50 certified complete papers; this Pascal file remains an independent working master. 0 net-new translations authored (the 25 Chinese statements existed in the ChatGPT Library).

The Git blob SHA `5250153895eeb1acf27c434081f39a322a7264fb` is **byte-for-byte identical to the 2× XeLaTeX tested and 6-page rendered source file**. Generated PDF binary is not in GitHub.
