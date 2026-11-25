#!/usr/bin/env python3
"""Validate source references and numbered-problem ledger; not a math or PDF audit."""
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ledger = json.loads((ROOT / "PROGRESS.json").read_text(encoding="utf-8"))
read = lambda path: path.read_text(encoding="utf-8")
def clean(s):
    return re.sub(r"(?<!\\)%[^\n]*", "", s)
def pages(s):
    return re.sub(r"[-–—]+", "-", re.sub(r"\s+", "", str(s)))
main = clean(read(ROOT / "main.tex"))
names = re.findall(r"\\input\{([^}]+)\}", main)
files = [ROOT / (n + ".tex") for n in names]
assert len(set(names)) == len(names), "Duplicate input reference"
assert all(f.is_file() for f in files), "Missing input file"
assert set(files) == set(ROOT.glob("*.tex")) - {ROOT / "main.tex"}, "Unreferenced TeX source"
sources = [("main.tex", main)] + [(f.name, clean(read(f))) for f in files]
ex = Counter()
hw = Counter()
sol = 0
for name, src in sources:
    assert not re.search(r"\\begin\{exercise\}", src), f"{name}: native environment conflicts with legacy alias"
    assert not re.search(r"\\newcommand\{\\exercise\}", src), f"{name}: conflicting macro"
    if name == "main.tex":
        parts = re.split(r"\\section\{[^}]+\}", src)
        for i, part in enumerate(parts[1:], 1):
            ex.update((f"1.{i}", int(n), pages(pg)) for n, pg in re.findall(r"\\ex\{(\d+)\}\{([^}]+)\}", part))
    else:
        examples = re.findall(r"\\ex\{(\d+)\}\{([^}]+)\}", src)
        if examples:
            group = re.match(r"chapter\d+-(\d+\.\d+)-", name)
            assert group, f"Cannot locate example section in {name}"
            ex.update((group.group(1), int(n), pages(pg)) for n, pg in examples)
    hw.update((n, pages(pg)) for n, pg in re.findall(r"\\exercise\{([^}]+)\}\{([^}]+)\}", src))
    sol += len(re.findall(r"\\sol\b", src)) - len(re.findall(r"\\newcommand\{\\sol\}", src))
expected_ex = Counter((key, int(row["id"]), pages(row["printed_pages"])) for key, rows in ledger["sections"].items() for row in rows)
expected_hw = Counter()
for key, rows in ledger["exercises"].items():
    prefix = key.replace("综合题", "综合")
    expected_hw.update((f'{prefix}-{row["id"]}', pages(row["printed_pages"])) for row in rows)
for rows in ledger["appendix"].values():
    expected_hw.update((row["id"], pages(row["printed_pages"])) for row in rows)
assert ex == expected_ex, f"Examples mismatch: missing {expected_ex-ex}; extra {ex-expected_ex}"
assert hw == expected_hw, f"Exercises/appendix mismatch: missing {expected_hw-hw}; extra {hw-expected_hw}"
assert all(v == 1 for v in ex.values()) and all(v == 1 for v in hw.values()), "Repeated record"
assert sum(ex.values()) + sum(hw.values()) == ledger["source_records"], "Ledger total mismatch"
assert sum(len(v) for v in ledger["appendix"].values()) == ledger["appendix_records"], "Appendix total mismatch"
print(f"Source index OK: {len(files)} included files, {sum(ex.values())} examples, {sum(hw.values())} exercises/appendix, {ledger['source_records']} total.")
print(f"Independent-analysis markers: {sol}; this is a structural statistic, not mathematical verification.")
