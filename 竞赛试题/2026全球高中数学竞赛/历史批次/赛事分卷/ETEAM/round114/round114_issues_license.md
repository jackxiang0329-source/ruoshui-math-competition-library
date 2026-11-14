# Round 114 — 2026 ETEAM Q2 and Q6 independent source QA

Official ETEAM V1 (2026-04-10): https://eteam-tournament.org/wp-content/uploads/2026/04/Problem_ETEAM_2026-final-version-1.pdf
Source license: CC BY-SA 4.0 (ETEAM Problem Committee); Chinese translations and editable TikZ share alike.
GitHub main baseline c1842a19a01330eed4021549793acd76be70320b, previous round87/round113 TeX & CSV used for per-question dedup. The two research problems already existed in the repo.

Source PDF page **images** compared: official pp3–4 (Q2 Dungeon), pp8–9 (Q6 Squirrels); official text/numbering and formulas retained. This container could not download original PDF bytes owing to DNS, so no fake source PDF hash.
Q2 official numbered questions 1–7 with 2a/2b,3a/3b = 9 terminal leaves. Figure4 shows P4 path 3 edges, C4 square 4 edges and K4 6 edges; all have E entrance. Nonplanar diagonals cross without joining.
Q6 numbered questions 1–7, with 3a/3b = 8 terminal leaves. Figure6 N=3 tree has 8 leaves, 4 first joins, 2 second joins, 1 root and 14 edges; S3 third leaf, S2 seventh, S1 eighth.
Rebuilt both TikZ diagrams from visual original page comparison and translated full two research problems without adding any solutions.

Two full standalone TeX/PDF outputs; each TeX compiled TWICE with xelatex, both output PDFs 2 pages, total four pages. Logs 0 Overfull hbox, Missing character or LaTeX Error; four pages visually checked and PyMuPDF reports zero text boxes outside physical page.
New full-nine-problem TeX with both figures corrected was pushed on GitHub as ETEAM2026_all9_Q2_Q6_figures_sourcechecked.tex, commit a9adbdeb0f5125f77a8e63f61a262b79da41e0dd, subsequently fetched and byte-for-byte verified. Also pushed independently extractable standalone TeX files for Q2 and Q6. GitHub connector writes UTF-8 source, not binary PDFs.

COUNT: Net-new questions 0, new complete Chinese exam manuscripts 0, newly strictly final full exams 0. 17 previously translated leaf questions and 2 visual figures independently audited, NOT 17 new questions. ETEAM Q2/Q6 individual source and diagram QA pass; entire 9-question ETEAM exam not yet final.
Previously independently confirmed NZMO R1+R2 2 of 50 slots; historical 37/43 papers and FEMSSISA 44/60 questions still unverified baseline. Other 48 slots not yet equally certified, not necessarily untranslated.
Outstanding: ETEAM Q1 Figure3 exact original four inner-disc spatial geometry, full independent ETEAM Q3–5 & Q7–9; FEMSSISA Grade10 Q17 and Grade11 ambiguities, Grade12 authorized source, OMM spiderweb, USAMTS semicircle, Rennes/Asie.
Existing hourly automations for other maths and postgraduate projects not touched.
