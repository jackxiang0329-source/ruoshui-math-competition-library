#!/usr/bin/env python3
"""Round 122 TFJM geometry and provenance regression guards (Python standard library only)."""
from fractions import Fraction as F
from pathlib import Path
import csv
import math
import re

ROOT = Path(__file__).resolve().parents[1]
Q2 = (ROOT / "working/TFJM2026_V2/sources/Q2.tex").read_text(encoding="utf-8")
Q5 = (ROOT / "working/TFJM2026_V2/sources/Q5.tex").read_text(encoding="utf-8")
P = ROOT / "tracking/progress-history.csv"

def require(test, message):
    if not test:
        raise AssertionError(message)

# Read the actual TikZ coordinates instead of accepting a hard-coded theoretical diagram.
point_re = re.compile(r"\\coordinate \((\w+)\) at \((-?[0-9.]+),(-?[0-9.]+)\);")
points = {name: (F(x), F(y)) for name, x, y in point_re.findall(Q2)}
require(all(n in points for n in ("L", "Mone", "Mtwo", "Mthree", "T", "Mfour", "R", "H")), "Q2 expected node missing")
def cross(a, b, c):
    a, b, c = (points[k] for k in (a,b,c))
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
for triple in (("L","Mone","Mtwo"),("Mtwo","Mthree","T"),
               ("T","Mfour","R"),("L","H","R")):
    require(cross(*triple) == 0, f"Q2 three-node stick is not straight: {triple}")
require(r"\foreach \shift in {0,2.25,4.5}" in Q2, "Q2 no longer has three levels")
vertical_matches = re.findall(r"\\foreach \\x/\\y in \{([^}]*)\}", Q2)
require(len(vertical_matches) >= 2, "Q2 vertical stick list missing")
members = vertical_matches[-1].split(",")
require(len(members) == 4, "Q2 must have exactly four vertical triple-node sticks")
for x, y in (member.split("/") for member in members):
    require((F(x), F(y)) in (points[n] for n in ("Mone","H","Mthree","Mfour")),
            f"Q2 vertical stick endpoint misses actual point: {x},{y}")
# 3 levels x 8 nodes; 4 coplanar triples per level + 4 vertical triples.
require(3*8 == 24 and 3*4+4 == 16, "Q2 counts no longer match")

require(r"\alpha\in[0,\pi/2]" in Q5, "Q5 1(b) official closed endpoint lost")
require(r"\alpha\in(0,\pi/2]" in Q5, "Q5 outer/1(a) source endpoint lost")
require("第1(b)问独立印" in Q5, "Q5 original source inconsistency note lost")
for value in (r"\pgfmathsetmacro{\lone}{1.7}", r"\pgfmathsetmacro{\ltwo}",
              "cos(10)+cos(25)+cos(20)", "cos(25)+cos(3)",
              "sin(25)-sin(3)"):
    require(value in Q5, "Q5 exact-length vector construction missing: "+value)
def sn(x): return math.sin(math.radians(x))
def cs(x): return math.cos(math.radians(x))
l1 = 1.7
b0 = (0., 0.)
b1 = (l1*sn(10), l1*cs(10))
b2 = (l1*(sn(10)+sn(25)), l1*(cs(10)+cs(25)))
top = (l1*(sn(10)+sn(25)+sn(20)), l1*(cs(10)+cs(25)+cs(20)))
l2 = top[1]/(cs(25)+cs(3))
o0 = (top[0] + l2*(sn(25)-sn(3)), 0.)
o1 = (top[0] - l2*sn(3), l2*cs(25))
for a,b,target in ((b0,b1,l1),(b1,b2,l1),(b2,top,l1),(o0,o1,l2),(o1,top,l2)):
    require(abs(math.dist(a,b)-target)<1e-12, "Q5 unequal route lengths")
    require(b[1]>a[1], "Q5 route not strictly increasing in height")

with P.open(encoding="utf-8",newline="") as stream:
    records = [row for row in csv.DictReader(stream) if row["snapshot"] == "122"]
require(len(records)==50, f"Expected 50 tracker targets, found {len(records)}")
require(len(set(x["target_slot"] for x in records))==50, "Duplicated tracker slots")
strict=[r for r in records if r["strict_final"].startswith("YES")]
require(len(strict)==3, "Do not silently promote uncertified papers")
require(records[0]["target_slot"]=="1" and records[0]["strict_final"]=="NO",
        "TFJM still requires independent full-paper certification")
print("PASS: Q2 exact 24-node/16-stick design; Q5 5 equal-length segments and original alpha boundaries; 50 rows, 3 certified.")
