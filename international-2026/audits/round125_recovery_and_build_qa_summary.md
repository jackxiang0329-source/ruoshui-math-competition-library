# Round125 · 2026 global contest historic-source restoration and technical QA

- GitHub working directory now contains **47 independently editable LaTeX source documents** restored from historical ChatGPT Library files and embedded ZIP entries: **25 new files this round** after the 22 present at the end of Round124. A large portion are alternate versions or partial source documents, so these are **47 files**, not 47 distinct fully verified competitions or 47 new official papers.
- **15** different TeX documents passed **two XeLaTeX runs** locally. Complete PDF rendered on the local temporary QA machine for each, but **compiled PDFs not uploaded to GitHub**; only the source TeX, source QA and reproducible logs summary were committed. Only the first five documents' opening pages were visually spot-checked; none received an independent whole-paper translation and all-page graphic final signoff this round.
- Three corrected source documents use `xurl` ahead of `hyperref` to break long source URLs, reducing **4 total overfull \hbox warnings to 0** in the rerun builds, without changing mathematical problems.
- **229 historical QA rows** imported from three saved ZIPs (19 image audits, 123 mixed CEMC positions, 30 AIME, 30 Five Nations, 27 USAMO/USAJMO/AIME II). Rows across archives overlap; CEMC 19 diagram positions are marked “需视觉复核,” not accepted strict QA.
- First-time independent full TeX restoration from ZIP includes CEMC Pascal/Cayley/Fermat (**three 25-question contests, 75 paper-position problems, 13 editable TikZ pictures**) and French Olympiades 2026 national, USAMO 2026, USAJMO 2026, CTMC/Fryer. These are **older existing translations recovered**: net-new authored translation count 0, not 75 or 229.
- 2026 original legacy 50-slot source list is not the same set as the **strictly certified 3/50 target list**: NZMO R1, NZMO R2 and ETEAM. The original 50 list contains only the first two, while CEMC Pascal/Cayley/Fermat weren't in that 2026-11-03 original 50 list. Do not silently alter existing denominators or infer that old 40-set/376-question PDF was 40 strictly verified papers.
- Missing: source-by-source mathematical check vs official PDFs, full image comparisons for the 19 CEMC figures and many others, rights clearance for redistribution, and committed PDF build artifacts. Original 40-set/376-question (83 pages) is still an uncommitted ChatGPT Library PDF.

Detailed files:
- `tracking/round125_47_restored_tex_inventory.csv`: file paths and Git blob IDs
- `tracking/round125_15_xelatex_build_qa.csv`: results of actual double compilation and remaining caveats
- `tracking/round125_original50_crosswalk_refreshed.csv`: updated existing 50-slot evidence links without changing slot count
- `qa/library-restored/`: 229 historic QA rows
- `audits/round125_xelatex_five_docs_and_url_fix.md`, `audits/round125_xelatex_five_zip_sources.md` for separate two batches of real build QA.

**Strict independent certified paper tally remains 3/50.** All restored drafts stay in private working folder, not promoted to `certified/`.
