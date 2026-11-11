# Round126: official 2026 CEMC Pascal/Cayley/Fermat source comparison, 15 questions

Sources: official CEMC HTML (not copied from third-party datasets):
- Pascal Grade 9: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026PascalContest.html
- Cayley Grade 10: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CayleyContest.html
- Fermat Grade 11: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026FermatContest.html

Checked exact items **Q1–Q5 of each competition = 15 independent question-level source comparisons**, by contrasting official 2026 CEMC mathematical givens, all five options in their original order, and original question index against the existing Chinese `working/library-restored/2026_CEMC_Pascal_Cayley_Fermat_75q_illustrated.tex`.

Findings:
- **15/15** of the question *text and A–E numerical/options* agree with official HTML for the checked subset. Examples: Pascal 8−7+6−5+4−3+2−1, Cayley 13+15+17, Fermat 101²−101 over 100.
- **Cayley Q4 and Fermat Q4** are illustrated questions. The source has a TikZ drawing at the correct question slot, but geometric fidelity to official diagrams was not visually certified in this pass, so their status stays **pending picture review**.
- **Pascal Q5** original refers to the visible edges of a pictured cube. The Chinese text preserves the information “9 visible edges” and all five options but **does not redraw the original generic cube**. Keep the source-figure omission flag for fidelity review.
- Remaining 60 of 75 CEMC questions still require individual original-source text/option audit. The 19 TikZ figure positions across PCF + CTMC match the old 19-row record according to `scripts/check_round126_cemc_figures.py`; position match is not graphical-semantic equivalence.
- No full-set upgrade from this 15-question check: total strictly final-certified **3/50** remains unchanged. No claim of independently proven answers (none were produced in this pass), nor permission for unrestricted republishing.

Per-question detail: `qa/round126_cemc_official_html_15_questions.csv`.
