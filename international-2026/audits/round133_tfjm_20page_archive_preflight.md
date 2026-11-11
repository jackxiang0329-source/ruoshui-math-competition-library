# Round133 — actual ChatGPT Library archived TFJM² V2 combined PDF: 20-page preflight

**This is NOT a GitHub Actions compiled final paper**. It records a user-owned archived PDF already saved by ChatGPT, titled `TFJM2026_V2_八题图形修复整卷.pdf`. It was recovered from the user's private ChatGPT Library and analyzed in a temporary QA environment **without uploading the PDF binary to GitHub**.

## Original archived file identity and reproducible probe

- Size: **1,200,684 bytes**, file SHA256 `f88c63abafb47793f0eedc4bac44897e5966b68607c8e6a1b85986dd7a162212`.
- File `pdfinfo`: 20 physical A4 pages; creator LaTeX/hyperref, producer xdvipdfmx, CreationDate **2026-11-10 06:42:56 UTC**; not the new 2026-11-11 Github workflow.
- PyMuPDF extracted **at least 172 Unicode characters from each of the 20 pages**, no wholly blank text page. Per-page counts, text blocks and vector drawings in [preflight CSV](../qa/round133_tfjm_20page_archived_pdf_preflight.csv).
- All 20 pages rendered as small thumbnails and visually compared in one contact sheet for presence of cover, preface, Q1 to Q8, source-linked mathematical figures, and appendix. This is a **low-resolution structural spot check, not a high-resolution 20-page math/sign-off inspection**.

## Actual source section spans

| Existing archive PDF page | Content |
|---|---|
| 1 | Cover / license / provenance |
| 2 | Preamble and research symbols |
| 3–4 | TFJM problem Q1, six-state chip game |
| 5–6 | Q2, mill game and figure4 nodes |
| 7–8 | Q3, poison/sensitivity system |
| 9–10 | Q4, necklaces |
| 11–12 | Q5, rock-climbing paths |
| 13–14 | Q6, waiting room |
| 15–18 | Q7 digits and Q8 sorting procedure |
| 19–20 | Appendix |

## Essential limits and next gates

The archived PDF is **historical** (created November10) and contains a Q2 figure caption explicitly noting that the node/stick positions require full review; the current GitHub `working/TFJM2026_V2/sources/Q2.tex` was later corrected to exactly collinear nodes in round122. Therefore the old 20-page PDF is **not byte-/version-identical evidence of the current nine GitHub LaTeX source files**. The master `working/TFJM2026_V2/TFJM2026_V2_full_working_corrected.tex` still needs a successful current full nine-source XeLaTeX build and all 65 original research leaf conditions individually checked before `certified/` promotion.

GitHub workflow [TFJM V2](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/workflows/international-tfjm-v2.yml) was changed in Round133 to remove the unrelated South African source check. The resulting [push run 43015794973](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43015794973) nonetheless **failed**; the API had no usable execution steps/logs. No false "build fixed" claim is made.

**Net new translated questions: 0. Newly whole-paper certified: 0. Strict target tally remains 14/50.**
