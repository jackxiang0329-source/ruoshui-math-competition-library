# Round125 · five additional extracted-archive TeX doubles: real XeLaTeX runs

Input sources: extracted files from three ZIP archives previously saved by ChatGPT; these five TeXs are now under `working/library-restored/`. Tested on 2026-11-11 using local XeLaTeX with Noto Serif/Sans CJK, twice per file, `-no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error`.

| Original extracted source | Test result | Physical PDF pages | Overfull hbox warnings |
|---|---|---:|---:|
| 2026 CEMC Pascal/Cayley/Fermat illustrated (75 paper question positions) | PASS 2/2 | source built | 0 |
| 2026 CTMC Team/Relay illustrated (25+9 positions) | PASS 2/2 | source built | 1 before fix → **0 after** |
| 2026 CTMC Individual/Fryer (10+4 positions) | PASS 2/2 | source built | 0 |
| 2026 French National Math Olympiad translated full draft | PASS 2/2 | source built | 0 |
| 2026 USAMO/USAJMO 2026 (12 positions) | PASS 2/2 | source built | 0 |

A complete PDF was produced for each in temporary local QA, but PDF files themselves are **not committed to GitHub**. New fix to CTMC illustrated `.tex` imports `xurl` before `hyperref` so the long CEMC official URL can break across lines; independently rerunning twice dropped its 1 overfull \hbox warning to zero. All question data preserved. The first five previously archived sources had also passed double XeLaTeX tests, with another 3 long-URL overfull warnings fixed in the prior commit.

**Total Round125 to this point: 10 input TeXs passed two local XeLaTeX runs each; 4 total long-URL layout overfull warnings removed by 3 small package edits.** This is technical typesetting QA only, not complete official-source/math/copyright proof; strict fully-certified 50-target count remains 3/50. No PDF of this build was source-image matched page by page in the current test batch.
