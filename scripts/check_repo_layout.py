#!/usr/bin/env python3
"""Ensure a reorganized archive retains all source entry points and live local links."""
from __future__ import annotations
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)

def file_exists(path: str) -> bool:
    return (ROOT / path).is_file()

required = [
    "main.tex", "main-questions.tex",
    "tex/style.tex", "tex/frontmatter/questions-cover.tex",
    "tex/frontmatter/questions-preface.tex",
    "data/question-only-index.csv", "data/sources.csv",
    "qa/full-audit-12-rounds.md", "qa/full-audit-rounds-1981-2026.md",
    "qa/questions-only-batches.md", "qa/tikz-chronological-stages.md",
    "international-2026/README.md", "international-2026/CATALOG.md",
    "international-2026/tracking/round122_50sets_progress.csv",
    "international-2026/tracking/round131_50sets_progress.csv",
    "international-2026/tracking/round135_50sets_progress_BWM_audit.csv",
]
for p in required:
    require(file_exists(p), f"Missing required file: {p}")

league_files = sorted((ROOT / "tex/questions").glob("*.tex"))
require(len(league_files) == 58, f"Expected 58 national-paper files; found {len(league_files)}")
figure_files = sorted((ROOT / "tex/diagrams").glob("*.tex"))
require(len(figure_files) >= 74, f"Missing national TikZ figure sources: {len(figure_files)}")
cmo_figures = sorted((ROOT / "cmo/figures").glob("*.tex"))
require(len(cmo_figures) == 65, f"CMO figure count changed: {len(cmo_figures)}")
require(file_exists("cmo/build.sh"), "CMO build entry point missing")
require(not (ROOT / "tex/cmo-1986-2026-zh").exists(), "Old CMO folder still exists")
certified = sorted((ROOT / "international-2026/certified").rglob("*.tex"))
require(len(certified) >= 15, f"Lost international certified source files: {len(certified)}")

main = (ROOT / "main-questions.tex").read_text(encoding="utf-8")
included = re.findall(r"\\input\{tex/questions/([^{}]+)\}", main)
require(len(included) == 58, f"Expected 58 question inputs; got {len(included)}")
require(len(included) == len(set(included)), "Repeated question input")
require(len(re.findall(r"\\part\{", main)) == 6, "Six editorial parts not preserved")
for stem in included:
    require(file_exists(f"tex/questions/{stem}.tex"), f"Missing included year {stem}")

for p in league_files:
    source = p.read_text(encoding="utf-8")
    for figure in re.findall(r"\\input\{(tex/diagrams/[^{}]+\.tex)\}", source):
        require(file_exists(figure), f"{p.relative_to(ROOT)}: missing {figure}")
for source in [ROOT / "main.tex", ROOT / "main-questions.tex"]:
    for tex in re.findall(r"\\input\{(tex/[^{}]+)\}", source.read_text(encoding="utf-8")):
        require(file_exists(tex if tex.endswith(".tex") else tex + ".tex"),
                f"{source.name}: missing source {tex}")

# Validates every repo-local Markdown link. External URLs and same-page anchors are excluded.
md_count, link_count = 0, 0
for doc in ROOT.rglob("*.md"):
    if ".git" in doc.parts or "build" in doc.parts:
        continue
    md_count += 1
    content = doc.read_text(encoding="utf-8")
    for raw in re.findall(r"\]\(([^)\n]+)\)", content):
        href = raw.split('#', 1)[0].strip()
        if not href or re.match(r"^(https?:|mailto:|data:|/|//)", href, re.I):
            continue
        # Avoid following double-quoted optional link titles as part of path.
        href = href.split(' "', 1)[0]
        link_count += 1
        target = (doc.parent / unquote(href)).resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"Path outside repository: {doc.relative_to(ROOT)} -> {raw}")
            continue
        if not target.exists():
            errors.append(f"Broken Markdown path: {doc.relative_to(ROOT)} -> {raw}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f"PASS: 58 national volumes; 65 CMO figures; {len(certified)} international"
      f" certified TeX; {md_count} markdown documents and {link_count} internal links")
