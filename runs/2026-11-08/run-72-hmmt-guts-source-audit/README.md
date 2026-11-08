# Run 72: 2026 HMMT February Guts source fidelity audit

Official original: https://hmmt-archive.s3.amazonaws.com/tournaments/2026/feb/guts/problems.pdf

The 2026-02-14 official Guts PDF has **8 physical pages, 36 questions, 9 printed groups** (groups 4 and 5 both on physical page 4).

This run does **not** claim new Chinese translations: net new = 0, newly closed papers = 0. It revises the existing 36-question editable TeX/PDF from run 71 and checks the official PDF text layer and images of pages 1 and 5 (zero-index 0 and 4).

Changes:
- Q3: adjust the editable TikZ line segment's top-edge endpoint from x=8.0 to x=7.7 on a 10-unit square to more closely match the source schematic. This is an illustrative adjustment, not proof of metrically exact source reconstruction.
- PDF copyright footer now explicitly distinguishes schematic editable TikZ from exact official diagram.
- Preserve 36 original question numbers, 8 physical-page mappings and 9 printed groups.
- Re-check Q25 cube roots, Q31 roots of unity, Q33–36 scoring formulas against original text layer.
- XeLaTeX two passes exit 0; resulting PDF 6 pages; all 36 question headers present; Overfull=0; Underfull=0; all six pages rasterized and visually inspected.

Original planned 43 papers remain **37/43 historical claims, not independently reaudited**. South Africa 44/60 verified is a pre-Nov-6 historical baseline; later runs cited 51/60 without a fresh independently accessible source, so no upgraded figure is asserted.

Pending: USAMTS Year38 Round1 Q4 exact semicircle geometry; OMM Level4 Q15 spiderweb; South Africa 16 baseline pending; French Rennes/Asie source access.

Copyright ©2026 HMMT. Official PDF availability is not a public license for a full translated derivative; public GitHub upload contains QA metadata only. Full revised PDF/TeX are private conversation attachments.
