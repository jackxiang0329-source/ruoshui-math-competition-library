# Round125 · five complete-source XeLaTeX compile checks and verified URL overflow fixes

Input: Five exact **historic ChatGPT Library TeX** sources that were already copied to `working/library-restored/`. Build executed 2026-11-11 on local XeLaTeX/TeX Live with Noto CJK installed; command for each run: `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -output-directory DIR FILE.tex`, **two runs**. The resulting PDF bytes remain in temporary QA workspace, not yet uploaded as GitHub PDF files. First page of every result was rendered and visually spot-checked; this does **not** constitute all-page mathematical/layout final certification.

| Restored TeX source | Successful passes | PDF physical pages | Overfull hboxes before URL fix | After URL fix |
|---|---:|---:|---:|---:|
| `2026_AIME_I_II_30q.tex` | 2/2 | 4 | 0 | 0 |
| `2026_CEMC_Euclid_10q.tex` | 2/2 | 3 | 0 | 0 |
| `2026_CEMC_Galois_Hypatia_8q.tex` | 2/2 | 3 | 2 | **0** |
| `2026_CTMC_Individual_Team_Relay_44q.tex` | 2/2 | 10 | 0 | 0 |
| `2026_Five_Nations_Olympiad_30q.tex` | 2/2 | 5 | 1 | **0** |

Verified minimal fix: rearrange font/package list so `xurl` loads before `hyperref`, enabling correct line breaking of **long original official-source URLs**. Two further XeLaTeX passes on these patched versions completed with 0 overfull hboxes. No mathematical conditions or question text changed. Some output retained harmless CJK font-style substitution warnings; they should be reviewed in subsequent aesthetics sign-off.

**Scope limits**: build success ≠ translation correctness, does not verify authorship/rights and does not change the strict 3/50 whole-paper-certified baseline. Five foreign competition documents overlap with existing large volumes and are not 122 new questions.
