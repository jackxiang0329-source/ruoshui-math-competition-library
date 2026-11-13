#!/usr/bin/env python3
"""Ensure a reorganized archive retains all source entry points and live local links."""
from __future__ import annotations
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "projects"
LEAGUE = PROJECTS / "national-high-school-math-league"
LEAGUE_TEX = LEAGUE / "league-tex"
CMO = PROJECTS / "cmo"
INTERNATIONAL = PROJECTS / "international-2026"
errors: list[str] = []

def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)

def require_files(project: Path, files: list[str]) -> None:
    for name in files:
        path = project / name
        require(path.is_file(), f"Missing required file: {path.relative_to(ROOT)}")

require_files(LEAGUE, [
    "README.md", "main.tex", "main-questions.tex",
    "league-tex/style.tex", "league-tex/frontmatter/questions-cover.tex",
    "league-tex/frontmatter/questions-preface.tex",
    "data/question-only-index.csv", "data/sources.csv",
    "data/full-audit-items.csv", "data/geometry-figures.csv", "data/tikz-period-audit.csv",
    "qa/full-audit-12-rounds.md", "qa/full-audit-rounds-1981-2026.md",
    "qa/questions-only-batches.md", "qa/tikz-chronological-stages.md",
    "scripts/build.sh", "scripts/build_questions_only.sh",
])
require_files(CMO, ["README.md", "build.sh"])
require_files(INTERNATIONAL, [
    "README.md", "qa/reports.md", "qa/source-and-rights.md",
    "tracking/progress.csv", "tracking/progress-history.csv",
])
for old_path in ["main.tex", "main-questions.tex", "tex", "cmo", "international-2026"]:
    require(not (ROOT / old_path).exists(), f"Old project path still exists: {old_path}")

league_files = sorted((LEAGUE_TEX / "questions").glob("*.tex"))
require(len(league_files) == 58, f"Expected 58 national-paper files; found {len(league_files)}")
figure_files = sorted((LEAGUE_TEX / "diagrams").glob("*.tex"))
require(len(figure_files) >= 74, f"Missing national TikZ figure sources: {len(figure_files)}")
cmo_figures = sorted((CMO / "figures").glob("*.tex"))
require(len(cmo_figures) == 65, f"CMO figure count changed: {len(cmo_figures)}")
certified = sorted((INTERNATIONAL / "certified").rglob("*.tex"))
require(len(certified) >= 15, f"Lost international certified source files: {len(certified)}")

def check_league_inputs(source: Path) -> list[str]:
    if not source.is_file():
        return []
    body = source.read_text(encoding="utf-8")
    for name in re.findall(r"\\input\{([^{}]+)\}", body):
        target = LEAGUE / name
        if not target.suffix:
            target = target.with_suffix(".tex")
        require(target.is_file(), f"{source.relative_to(ROOT)}: missing input {name}")
    return re.findall(r"\\input\{league-tex/questions/([^{}]+)\}", body)

question_book = LEAGUE / "main-questions.tex"
included = check_league_inputs(question_book)
require(len(included) == 58, f"Expected 58 question inputs; got {len(included)}")
require(len(included) == len(set(included)), "Repeated question input")
if question_book.is_file():
    require(len(re.findall(r"\\part\{", question_book.read_text(encoding="utf-8"))) == 6,
            "Six editorial parts not preserved")

for source in [LEAGUE / "main.tex", *league_files]:
    check_league_inputs(source)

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
