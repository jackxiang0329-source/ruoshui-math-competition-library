# 2026-11-12 R7/R8 two new analytic TikZ repairs and anti-repeat evidence

This round creates two previously absent figures. These are independent exact mathematical constructions, not claimed to duplicate the original S2 print image.

- 2005-04 (S2 p.57): Take the unit cube [0,1]^3 with A=(0,0,0), B=(1,0,0), C=(1,1,0), D=(0,1,0) and corresponding primed top vertices. Any plane perpendicular to AC is x+y=c. To intersect every cube face, one must have c>=1 (on x=1/y=1 faces) and c<=1 (on x=0/y=0 faces), hence c=1. Its polygon is B-D-D'-B', a rectangle with side lengths sqrt(2) and 1. This gives the mathematical exact drawable section, not a new source condition.
- 2009-12 (S2 pp.126-127): On the unit circumcircle choose polar angles A=110°, B=210°, C=330°, M=270° (BC arc midpoint), N=40° (AC arc midpoint), Q=140° (AB arc excluding C). The acute triangle has angles 60°<70°, 70°, 50°. Define v=N−M, P=C−2(C·v)v/(v·v); define I by side-length-weighted coordinates, w=I−P, T=P−2(P·w)w/(w·w). Let I1 and I2 be the standard incenters of AQC and QCB. The Python guard independently verifies all circle/parallel/incenter conditions, MP·MT=NP·NT and the exact cyclic determinant Q,I1,I2,T=0 within numerical tolerance. The drawing itself computes coordinates analytically via PGF math rather than tracing freehand.

Local standalone XeLaTeX compiled the two exact TikZ pictures together to a two-page PDF (exit 0); both pages were rendered and visually checked. This is not the whole-book PDF, and does not substitute source-image review. The original 391-page S2 source PDF was not reopened in this round.

See data/tikz-qa-ledger.csv for the new explicit distinction between mathematically constructed and source-image/full-book/final approved. No original scans or answers were uploaded. Historical identifiers and source first-pass counts are unchanged; final approved stays zero.
