# Round 100 — independent source audit (2026-11-09)

## Scope and result
Read current main QA records in round97, round98, round99, and the official **2026-01-08 V2** PDF text (https://tfjm.org/wp-content/uploads/2026/01/index.pdf). This is a **source/metadata QA pass**, not new translated content. Net new questions **0**, new complete drafts **0**, new strict-final papers **0**. Do not increment the 50-paper target.

## Verified source-level issues
1. **Q6 Figure 8 (printed p.9; PDF page 9, zero-based 8):** Figure 8(a) explicitly calls itself a valid configuration for question 4 with p=2 and question 5 with p=6, whereas its companion Figure 8(b) says question 5 with p=3 but not question 4. The paragraph immediately above defines fountains for **questions 3 and 4**, and question 5 reverts to the stool-only setting. Thus both subfigure labels appear to reference question 5 incorrectly; preserve original wording, flag for author clarification, and **do not silently renumber**.
2. **Q4 pearls (printed p.5; PDF zero-based page 4):** opening text says values are positive integers but Figure 5 and the questions use 0, including D={0,1}. Treat as an unresolved contradiction; prior translation that substituted nonnegative integers must explicitly disclose that editorial choice.
3. **Q7 Figure 9 (printed p.9):** round99 QA reports the 163→326 arrows corrected, but center/right hypothetical arrows remain unverified; no strict diagram certification.
4. **Q1/Q2/Q5:** round98 QA explicitly flags pending figure cross-checks; these are not strict-final.
5. **Q3/Q7/Q8:** round98 QA and round97 QA differ on how confidently V2 source verification was completed. Until line-by-line reconciliation with original page images, do not claim final V2 certification.

## Audited evidence
- round99 QA: 2026/TFJM/round99/round99_QA.csv
- round98 QA: 2026/TFJM/round98/round98_question_QA.csv
- round97 QA: 2026/TFJM/round97/round97_QA.csv
- Official V2 PDF: https://tfjm.org/wp-content/uploads/2026/01/index.pdf (2026-01-08, 12 PDF pages, CC BY-SA 4.0 printed on page 1).
- Original printed Q6 pages 8–9, Q4 pages 5–6, Q7 pages 9–10.

## Pending work
Obtain original PDF **page images** for each diagram and perform exact TikZ coordinate/edge audit; inspect prior local XeLaTeX sources and compiled PDFs; compile each twice; inspect rendered page boundaries. The present run did **not** compile or render anything, and did not claim that it did. No new TeX/PDF files are supplied here.

## Fifty-paper count
Historical 37/43 and South Africa 44/60 are unverified baselines. Independently proven strict-final full papers: **0 from the inspected TFJM records** (not a claim that all other archives have 0). Global count **unknown**.

## Rights
The TFJM official V2 booklet explicitly states CC BY-SA 4.0. Attribution: TFJM² / 16th French Tournament of Young Mathematicians problem committee; official URL above. No original figure or extended passage is reproduced in this audit.
