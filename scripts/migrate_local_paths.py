#!/usr/bin/env python3
"""Safely preview/apply the 2026-10-24 file-only migration. No archive extraction."""
import argparse
import csv
import pathlib
import shutil
import sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
MAPPING = ROOT / "GPT翻译汇总" / "_管理" / "归类对照_2026-10-24.tsv"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=str(ROOT), help="local checkout root containing GPT翻译汇总")
    parser.add_argument("--apply", action="store_true", help="perform moves; by default only preview")
    args = parser.parse_args()
    root = pathlib.Path(args.source).resolve()
    with MAPPING.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    moves = 0
    problems = 0
    for r in rows:
        old = root / r["旧路径"]
        new = root / r["新路径"]
        if new.is_file() and not old.exists():
            continue  # already migrated
        if new.exists() and old.exists():
            print("CONFLICT (both exist):", old, new, file=sys.stderr)
            problems += 1
            continue
        if not old.is_file():
            print("MISSING:", old, file=sys.stderr)
            problems += 1
            continue
        print(("MOVE" if args.apply else "PLAN"), old.relative_to(root), "=>", new.relative_to(root))
        if args.apply:
            new.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(old), str(new))
        moves += 1
    print(f"{moves} to move, {problems} unresolved, applied={args.apply}")
    return 1 if problems else 0

if __name__ == "__main__":
    raise SystemExit(main())
