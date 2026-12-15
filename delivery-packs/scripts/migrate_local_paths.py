#!/usr/bin/env python3
"""Safely apply three successive classification mappings to a Windows mirror."""
import argparse
import csv
import pathlib
import shutil
import sys

from check_classification import moved_to_analysis, redirected_archives

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAPS = (
    ROOT / "GPT翻译汇总" / "_管理" / "归类对照_2026-10-24.tsv",
    ROOT / "GPT翻译汇总" / "_管理" / "归类二次质检_2026-10-24.tsv",
    ROOT / "GPT翻译汇总" / "_管理" / "归类第四轮_2026-10-24.tsv",
    ROOT / "GPT翻译汇总" / "_管理" / "归类第五轮_2026-10-24.tsv",
)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=pathlib.Path, default=ROOT, help="checkout or old local mirror containing GPT翻译汇总")
    parser.add_argument("--apply", action="store_true", help="perform moves; default is preview")
    args = parser.parse_args()
    location = args.source.resolve()
    edges, destinations = {}, set()
    for path in MAPS:
        with path.open(encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                before, after = row["旧路径"], row["新路径"]
                if before in edges or before == after:
                    raise ValueError(f"ambiguous migration for {before}")
                edges[before] = after
                destinations.add(after)
    roots = [p for p in edges if p not in destinations]
    problems = moves = already = 0
    moved = moved_to_analysis()
    redirected = redirected_archives()
    handled = {final for final in destinations if final not in edges}
    for source, row in redirected.items():
        if source not in handled and (location / source).exists():
            print(f"STALE LOCAL COPY: {source} => {row['target_path']}; verify and exclude from sync", file=sys.stderr)
            problems += 1
    for initial in roots:
        chain = [initial]
        while chain[-1] in edges:
            nxt = edges[chain[-1]]
            if nxt in chain:
                raise ValueError(f"cyclic migration for {initial}")
            chain.append(nxt)
        if chain[-1] in moved:
            print(f"EXTERNAL: {chain[-1]} => {moved[chain[-1]]['destination_url']}")
            continue
        if chain[-1] in redirected:
            row = redirected[chain[-1]]
            print(f"REDIRECT: {chain[-1]} => {row['target_path']} (no automatic deletion)")
            if any((location / p).exists() for p in chain):
                print(f"STALE LOCAL COPY: {initial}; verify and exclude from sync", file=sys.stderr)
                problems += 1
            continue
        found = [location / p for p in chain if (location / p).exists()]
        goal = location / chain[-1]
        if len(found) > 1:
            print(f"CONFLICT: multiple copies found for {initial}", file=sys.stderr)
            problems += 1
        elif not found or not found[0].is_file():
            print(f"MISSING: {initial}", file=sys.stderr)
            problems += 1
        elif found[0] == goal:
            already += 1
        else:
            print(("MOVE" if args.apply else "PLAN"), found[0].relative_to(location), "=>", goal.relative_to(location))
            if args.apply:
                goal.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(found[0]), str(goal))
            moves += 1
    print(f"{len(roots)} original files: {moves} to move, {already} already migrated, {problems} conflicts/missing")
    return int(bool(problems))

if __name__ == "__main__":
    raise SystemExit(main())
