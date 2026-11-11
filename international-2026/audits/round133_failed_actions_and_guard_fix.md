# Round133 — Why both GitHub Actions jobs failed after Round132

Observed live GitHub runs (not estimates):
- `TFJM 2026 V2 Chinese complete research paper build`: push run [43012545305](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43012545305), conclusion **failure**, created 2026-11-11T11:30:47Z, finished within ~4 s.
- `Questions-only LaTeX QA and PDF`: push run [43012910732](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43012910732), conclusion **failure**, created 2026-11-11T11:33:24Z, finished within ~3 s.
- The GitHub API returned **empty step arrays** for both run jobs and the job log download returned HTTP 404 BlobNotFound. Thus we **cannot verify whether a runner actually reached the source checks or XeLaTeX**; it would be wrong to claim these jobs failed specifically while compiling LaTeX.
- Independently verified deterministic *source guard regression*: Round131 Python checker still required G10 Q16 axis ending `(5.8,0)`, and the y axis `(0,-1)`, whereas Round132 safely corrected the actual drawing to axes `(9.3,0)` and `(0,9.3)` to display an exact area-30 rectangle. The stale hard-coded coordinates made the Python guard provably fail if executed. This commit updates the guard to require the correct physical TeX lines.
- The second independent geometry checker `scripts/check_round132_femssisa_q16_exact_geometry.py` parses real TikZ coordinates and proves both perpendicular edges and area30; **it is not replaced or weakened**.

Outcome: Fixes a verified latent test failure, but **does not by itself demonstrate any GitHub Actions success** or full TFJM 8-problem PDF compilation. The actual Actions infrastructure/runner failure is still unresolved until a future run provides logs. Preserve strict full contest tally **14/50**.
