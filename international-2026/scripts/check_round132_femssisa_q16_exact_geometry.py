#!/usr/bin/env python3
"""Round 132 regression: source-derived FEMSSISA G10 Q16 exact rectangle and axes."""
from __future__ import annotations
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
tex = (ROOT / "working/FEMSSISA_2026/FEMSSISA_G10_study_draft.tex").read_text(encoding="utf-8")
needle = r"\subsection*{原题第16题"
block = tex.split(needle,1)[1].split(r"\subsection*{原题第17题",1)[0]
matches = re.findall(r"\\coordinate \((\w)\) at \((-?[0-9.]+),(-?[0-9.]+)\);", block)
pts = {tag: (float(x),float(y)) for tag,x,y in matches}
assert set(pts)==set("ABCD"), f"Expected exactly four source coordinates, got {pts}"
sub=lambda p,q:(pts[p][0]-pts[q][0],pts[p][1]-pts[q][1])
da,dc = sub("A","D"),sub("C","D")
dot = da[0]*dc[0]+da[1]*dc[1]
signed_area = da[0]*dc[1]-da[1]*dc[0]
assert abs(dot)<1e-12, f"Q16 rectangle not orthogonal: dot={dot}"
assert abs(abs(signed_area)-30)<1e-12, f"Q16 area not 30: {signed_area}"
assert pts["D"]==(0.0,3.0) and pts["C"]==(3.0,0.0)
assert r"\draw[->] (-.6,0)--(9.3,0)" in block, "x-axis missing"
assert r"\draw[->] (0,-.6)--(0,9.3)" in block, "y-axis missing"
assert not any(l.lstrip().startswith("%") and r"\n\draw" in l for l in block.splitlines()), "TeX comment swallowed axes"
assert "面积为 $30$" in block
print(f"PASS FEMSSISA G10 Q16: D={pts['D']}, C={pts['C']}, A={pts['A']}, B={pts['B']}, dot={dot:.0f}, area={abs(signed_area):.0f}, axes=visible")
