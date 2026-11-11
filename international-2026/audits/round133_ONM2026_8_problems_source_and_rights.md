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
