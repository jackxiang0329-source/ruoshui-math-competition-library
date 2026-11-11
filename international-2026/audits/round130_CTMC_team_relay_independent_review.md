# Round130 B: 2026 CTMC Team 25 and Relay 9 strict source and geometry QA

Official primary source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html (25 team problems, three relay groups×3 seats).
Official solutions used solely to verify diagram-dependent original numbers and mathematical consistency: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCSolutions.html .
Rights: https://cemc.uwaterloo.ca/copyright ; CEMC-owned material **CC BY-NC 4.0**, credit CEMC/University of Waterloo, noncommercial derivative Chinese study edition, **not** unrestricted commercial licensing.

## Real mathematical correction to historic ChatGPT archive
Both derived complete rounds originate from `working/library-restored/2026_CTMC_Team_Relay_34q_illustrated_from_zip.tex` (already translated; **0 net-new translations**). 34 official question/seat statements individually compared to authoritative 2026 CEMC HTML. Corrected these prior mathematically misleading drawings without changing the translated question conditions:

**Team Q4**: labelled right angle 90°, plus y18°, 2x84°, x42°, 3x126° around point; rays at 0,90,108,192,234° actually realize the given angle labels (old rays did not).
**Team Q10**: accurate three staggered keyboard rows; D's neighbor immediately below is X and immediately right is F, instead of plain text rows without precise alignment.
**Team Q13**: square ABCD scaled to side4, E=(2√3−2,0), F=(2√3,0), G=(2√3,4), M=EG∩BD=(4√3/3,4−4√3/3), N=FG∩BD=(2√3,4−2√3). Then BD x+y=4, EF=2=AB/2, FG∥BC, and by exact area computation **area(GMN)/area(GEF)=1/2**. Old x_F=3.4 diagram only had ratio 0.4817, not 0.5.
**Relay 2A**: official P=4, R=32, so PR28, PS42, S46 and QR=RS14 ⇒ Q18. Old Q1.8/R4.15/S6.3 drawing violated both distance equalities; redraw at P0,Q2.1,R4.2,S6.3 with scale 0.15, exact.
**Relay 3A**: label angles 23°, 2x°, 61° on a straight line. Official result x48°, so 2x=96°, and angles 23+96+61=180°. Rays now at 157° and61°, old angles inaccurate.
**Team Q1**: verifies 3×3 front and 4×3 side construction of 1×1×2 bricks; this is an independently drawn paired orthographic projection rather than a copied perspective image.
**Relay 3C**: the rectangle has top 5y−x, bottom 2y+5x, right height17, perimeter transmitted t, no extra unstated assumptions.

## Build and reproduction check
- `certified/CEMC/CTMC2026_Team_25questions.tex`: **25/25 official questions**, 4 editable TikZ figures. XeLaTeX 2× PASS, **3 A4 PDF pages**, 0 overfull hboxes. Git blob SHA `00763d3489b27e4461b3da1c1ee43ba145cda07a`, **identical to tested local UTF-8 source**.
- `certified/CEMC/CTMC2026_Relay_9questions.tex`: **3 groups × 3 seat questions = 9**, 3 independent TikZ diagrams, XeLaTeX 2× PASS, **2 A4 pages**, 0 overfull, Git blob SHA `479febcd87d19114fbc2469b7c3709e07116d6fa`, **identical to tested local UTF-8 source**.
- The 5 generated PDF pages were individually rendered and inspected in one 5-page contact sheet for source text and figure placement; diagrams use mathematical equivalence, not pixel replication of the official images. The PDF binary files have **not** been uploaded to GitHub.
- QA detail file `qa/round130_CTMC_team_relay_34q.csv` contains all 34 source comparisons. New results represent **certification of historical Chinese translations**, not newly authored 34 questions. No answer-book solutions were independently re-proved.

## Strict tally
If strict target slots23 &24 remain empty, promote Team and Relay independently. Source rounds are separately administered parts (Individual10, Team25, Relay3×3); **11/50→13/50**, not combined as one full paper. Original archived 47 TeX documents remain intact and continue to contain duplicated historical drafts.
