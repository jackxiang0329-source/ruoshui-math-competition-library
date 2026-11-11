#!/usr/bin/env python3
"""Structural audit of 19 restored CEMC drawings; does not check diagram truth."""
from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "working" / "library-restored"
PCF = (WORK / "2026_CEMC_Pascal_Cayley_Fermat_75q_illustrated.tex").read_text(encoding="utf-8")
CTMC = (WORK / "2026_CTMC_Team_Relay_34q_illustrated_from_zip.tex").read_text(encoding="utf-8")
AUDIT = ROOT / "qa" / "library-restored" / "2026_CEMC_19_figure_audit_from_zip.csv"


def check(condition: bool, context: str) -> None:
    if not condition:
        raise AssertionError(context)


observed: set[tuple[str, int]] = set()
section_parts = re.split(r"(?=\\sectionlead\{(?:第一|第二|第三)卷)", PCF)
sections = [part for part in section_parts if part.startswith(r"\sectionlead{")]
check(len(sections) == 3, "Expected exactly three Pascal/Cayley/Fermat contests")
for comp, body in zip(("Pascal", "Cayley", "Fermat"), sections):
    items = re.split(r"\\item(?=\s)", body)[1:]
    check(len(items) == 25, f"{comp} expected 25 questions, found {len(items)}")
    for num, item in enumerate(items, 1):
        if num <= 20:
            check(item.count(r"\opts{") == 1, f"{comp} Q{num} must have five-choice option macro")
        else:
            check(r"\opts{" not in item, f"{comp} Q{num}: numeric answer part must not carry options")
        if r"\begin{tikzpicture}" in item:
            check(item.count(r"\begin{tikzpicture}") == 1, f"{comp} Q{num} has duplicate figures")
            observed.add((comp, num))

start = CTMC.index(r"\section*{一、团队赛")
end = CTMC.index(r"\section*{二、接力赛")
team = CTMC[start:end]
team_items = re.split(r"\\item(?=\s)", team)[1:]
check(len(team_items) == 25, f"CTMC team expected 25 questions, got {len(team_items)}")
for num, item in enumerate(team_items, 1):
    if r"\begin{tikzpicture}" in item:
        check(item.count(r"\begin{tikzpicture}") == 1, f"CTMC team Q{num} has duplicate figures")
        observed.add(("CTMC团队", num))
relay = CTMC[end:]
relay_sections = re.split(r"\\subsection\*\{接力赛第([123])组\}", relay)
check(len(relay_sections) == 7, "Expected three CTMC relay groups")
for idx in (1, 3, 5):
    group = int(relay_sections[idx])
    items = re.split(r"\\item\[([ABC])席\]", relay_sections[idx + 1])
    check(len(items) == 7, f"Relay group {group} must have A/B/C")
    check([items[j] for j in (1, 3, 5)] == ["A", "B", "C"], f"Relay group {group} labels wrong")
    for j in (1, 3, 5):
        slot = 3 * (group - 1) + (j + 1) // 2
        item = items[j + 1]
        if r"\begin{tikzpicture}" in item:
            check(item.count(r"\begin{tikzpicture}") == 1, f"Relay slot {slot} has duplicate figures")
            observed.add(("CTMC接力", slot))

with AUDIT.open(encoding="utf-8-sig", newline="") as handle:
    rows = list(csv.DictReader(handle))
check(len(rows) == 19, f"Historic audit must contain 19 rows, found {len(rows)}")
expected = {(row["赛卷"], int(row["题号或接力席位全局序号"])) for row in rows}
check(len(expected) == 19, "Historic audit has duplicated slots")
check(all(row["审核状态"] == "需视觉复核" for row in rows), "Figure rows have been falsely marked visual-pass")
check(observed == expected, f"Figure slot mismatch: missing={expected - observed}, extra={observed - expected}")
check(PCF.count(r"\begin{tikzpicture}") == 13, "CEMC P/C/F contests must contain 13 pictures")
check(CTMC.count(r"\begin{tikzpicture}") == 6, "CTMC team/relay must contain 6 pictures")
print("PASS: 75 PCF questions and 60 five-choice blocks; 25 CTMC team + 9 relay slots")
print("PASS: exactly 19 documented TikZ drawings in the respective original question slots")
print("PASS: all 19 still visual-review pending; NO diagram-semantic certification")
