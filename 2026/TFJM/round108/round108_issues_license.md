# Round 108 — independent source/rights audit (2026-11-10)

Baseline main: d1cfa30975f52692b48dd75b089ccc8582537cb3.

## Confirmed fixes on main
1. Round97 TFJM V2 Q7/Q8 TeX: corrected Figure 9 left arrows (163→326: 1→2, 6→3, 3→6); verified centre and right hypothetical-digit patterns, and removed a contradictory claim that V2 pages were unavailable. Commit e026053223b9711b2b1543c610d607c25f8467d9, verified by refetch.
2. FEMSSISA Grade 10 Round89 full TeX: extended Q16 drawing's y-axis to avoid clipping and removed original-absent x/y labels. Official p.1 expressly states figures are not necessarily to scale, so Round107's diagram-rectangle area discrepancy is **not** evidence of original source error. Commit c5b5b9ea1ca3e1488a457bfa5c0e9676e9ccf22e, verified by refetch.

## Original PDF and reuse
- TFJM V2 original (Jan 8 2026): https://tfjm.org/wp-content/uploads/2026/01/index.pdf, official printed pp. 1, 9, 11–12 screenshots reviewed; official license CC BY-SA 4.0. Chinese translation/adaptation same CC BY-SA 4.0. The newly translated front matter and appendix are 3 Chinese output pages, **not new questions**.
- South Africa Grade 10 official: https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_10_Mathematics_Olympiads-2026.pdf ; Grade 11 official: https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_11_Mathematics_Olympiads-2026.pdf . Public PDFs do **not** establish permission to redistribute full Chinese translation; only source-audit facts and preexisting source diagram fix are committed.
- Local package includes 19-page full TFJM2 working anthology, all XeLaTeX source files, Q7/8 4-page PDF, newly translated front matter/appendix PDFs, 24-row detailed CSV, 50-slot CSV, log. All new TeX files were compiled twice. Rendered 19-page contact sheet reviewed, no visible clipping. The binary PDF and newly generated front/appendix TeX files are not uploaded by this connector in this round.

## Pending
TFJM Q1 multi-stage figures 1/2, Q2 fig4, Q5 fig6, Q4 zero-valued pearls source contradiction, Q6 fig8 caption mismatch; strict final whole booklet still NO. South Africa G10 Q17 source anomaly and G11 multiple疑题, G12 official PDF unavailable; Mexico OMM, USAMTS, Rennes/Asie still open.

## Totals
Net new problems 0. Newly complete translated exams 0. New strictly final-certified exams 0. Reliable globally certified cumulative unknown; historic 37/43 and 44/60 are not certified baselines. Existing scheduled tasks untouched.
