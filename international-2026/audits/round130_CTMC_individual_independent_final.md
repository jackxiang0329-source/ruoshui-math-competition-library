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
