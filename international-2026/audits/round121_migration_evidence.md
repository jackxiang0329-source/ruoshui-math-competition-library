# Round121 · 2026 global high-school mathematics competitions · migration and checked facts

Date: 2026-11-11. Destination: `jackxiang0329-source/ruoshui-highschool-math/international-2026/`. Source archival repo: `jackxiang0329-source/ruoshui-math-problem-archive/2026/`. Private GitHub repository: content under `working/` remains non-public study drafts pending rights and mathematical verification.

## Actual migration (historical, not net new)
- TFJM² 2026 V2: Eight research problems covered by section TeX Q1–Q7 (Q7 includes problems 7 and 8), plus Preamble and Appendix, all nine independently compilable. Self-contained master `working/TFJM2026_V2/TFJM2026_V2_full_working_corrected.tex` and new `build.sh` no longer depend on older `round109`, `round112`, `round119` directories. `Q3.tex` comes from corrected round119, `Q5.tex` and `Q6.tex` from round112; other sections from round109.
- Romania 2026 ONM Grade 11 and 12: Existing 4+4 question TeX study drafts, eight historic QC entries and rights notes. Only the official *scoring* PDFs were used historically, not independently verified original exam papers. Public translation permission is unconfirmed; do not promote.
- FEMSSISA 2026 Grade 10: Existing 20-question TeX study draft. Grade 10 + Grade 11 40-entry original-page audit, Grade 12 20-position legacy evidence, source-quality notes and independent authorial QA TeX. Q17 Grade10 and Grade11 Q4/Q12 remain unresolved; copyright permission also remains unresolved.

## 2026 TFJM² new independent limited check
Official source https://tfjm.org/wp-content/uploads/2026/01/index.pdf , physical page 1 and physical page 4 manually inspected during this round. Page 1 identifies Version 2 updated 8 January 2026 and **CC BY-SA 4.0**. Table of contents lists eight problems. Page 4 problem 3 part 2 states **s ∈ ]0,1[**, hence 0 < s < 1; the historical change to (0,1] was erroneous. The transplanted round119 Q3 retains strict right-open interval; outdated wording suggesting that V2 itself had not been obtained is corrected in the copy stored in this target repository. This new check does **not** imply all 11 original pages and 65 leaf questions were independently reverified in this round.

## Strict progress
Retain 2026-11-10 round120's strictly traceable baseline **3 of 50** (NZMO 2026 R1, NZMO R2, ETEAM V1). Round121 new strict-final full sets **0**, genuinely new translated questions **0**. Historical translated drafts are preserved but not counted anew. Older 51/52-candidate inventories, 37/43-set informal progress and 44/60 South African item counts are not equivalent to a strict 50-set verification.

## Compilation / permissions
- Build script is provided, but no new committed TeX or resultant PDF has been compiled and visually verified in this round, so no new compilation certification is claimed.
- Official rights: TFJM² CC BY-SA 4.0, under the same license for the Chinese derivative. Romanian and South African draft rights for public release **not** established. If repository visibility changes to public, review and remove or obtain permission for corresponding `working/` drafts first.
- The original project of Chinese nationwide math league examinations and its CI files are not modified.

## Remaining QC priorities
Independent full-page TFJM V2 eight-problem and 65-leaf re-review; geometry diagrams; Romania independent official paper evidence; FEMSSISA G10 Q17 / G11 Q4,Q12 and Grade12 official sources / rights; standalone double XeLaTeX, page-layout and source-artwork cross-check.
