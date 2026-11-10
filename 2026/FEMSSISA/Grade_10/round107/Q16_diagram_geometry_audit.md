# Round 107 — Grade 10 Q16 historical TikZ geometry audit

Baseline: main `2026/FEMSSISA/Grade_10/round89/FEMSSISA_2026_G10_all20_chinese.tex`, blob `b9759140a21b3e122d47c6daeea936912ad7738a`.

The existing Q16 TikZ uses D=(0,3), C=(3,0), A=(2,5), B=(5,2). DC=(3,-3), DA=(2,2), dot product zero, and determinant area abs(3*2-(-3)*2)=12. The translated Q16 text specifies area **30**, so the illustration is not numerically consistent with the text. The original TikZ y-axis ends at 4.9 while A is at y=5. The diagram is schematic, not a mathematical condition; no original question text was modified. Official PDF image cross-check remains outstanding.

Official source URL (copyright/republication permission unconfirmed): https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_10_Mathematics_Olympiads-2026.pdf .

Net new questions 0; newly complete papers 0; new strict-final papers 0. Historical 37/43 sets and South Africa 44/60 questions are unverified baselines. Other outstanding issues: G10 Q17; G11 Q1/4/9/10/11/12/17/18/19/20; G12; OMM spiderweb; USAMTS semicircle; Rennes/Asie; TFJM figures/version. Locally generated two-pass XeLaTeX PDF and CSV audit artifacts; not uploaded to GitHub.
