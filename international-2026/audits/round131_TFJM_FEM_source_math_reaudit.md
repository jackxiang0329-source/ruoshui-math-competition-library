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
