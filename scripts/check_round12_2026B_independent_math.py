#!/usr/bin/env python3
"""R12: independent arithmetic regression; never certifies official source images."""
from fractions import Fraction as Q
from pathlib import Path
import csv, math, re

ROOT = Path(__file__).resolve().parents[1]

# Square numbers appearing in the A_k union for 2026-B03.
def squares(k):
    data = set()
    for j in range(k + 1):
        data.update([9 + j, 13 + 2 * j])
    return sorted(x for x in data if math.isqrt(x) ** 2 == x)

assert squares(5) == [9]
assert squares(6) == [9, 25]
assert squares(7) == [9, 16, 25]

# 2026-B07: 10! is divisible by every positive possible difference d <= 9.
pairs = [(a, a + d) for a in range(1, 11)
         for d in range(1, 11 - a) if a % d == 0]
assert len(pairs) == 17
assert all(math.factorial(10) % (b-a) == 0 for a, b in pairs)

# 2026-B12 lengths from exact geometry (fractions, no floating-point rounding).
tq2 = Q(1) - Q(2, 3)**2
ps2 = Q(4) - tq2
rk2 = Q(4) - ps2 / 4
rl2 = Q(4) + ps2 / 9
rd2 = rl2 * Q(3, 2)**2 / rk2
assert (tq2, ps2, rk2, rl2, rd2) == (
    Q(5, 9), Q(31, 9), Q(113, 36), Q(355, 81), Q(355, 113)
)

tex = (ROOT/"tex/questions/2026-B.tex").read_text(encoding="utf-8")
ids = re.findall(r"\\begin\{rsproblem\}\{(2026-B\d{2})\}", tex)
assert ids == [f"2026-B{i:02d}" for i in range(1, 13)], ids
assert r"TR=\frac13" in tex
assert r"OM\parallel TN\parallel RS" in tex
assert r"PL=MN" in tex
assert r"RC=RH" in tex
assert r"CD\parallel KL" in tex

with (ROOT/"data/full-audit-round12-2026B-independent-math.csv").open(
        encoding="utf-8", newline="") as src:
    audit = list(csv.DictReader(src))
assert len(audit) == 12
assert [r["question_id"] for r in audit] == ids
assert all(r["independent_math_checked"] == "yes" for r in audit)
assert all(r["source_image_first_pass"] == "no" for r in audit)
assert all(r["final_approved"] == "no" for r in audit)

print("PASS: 2026 B03/B07 arithmetic, B12 exact rational geometry, "
      "12 math checks; no source image or final approvals")
