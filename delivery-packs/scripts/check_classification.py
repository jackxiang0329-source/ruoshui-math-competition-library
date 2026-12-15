#!/usr/bin/env python3
"""Check mathematics-delivery taxonomy, chained moves and optional ZIP integrity."""
import argparse
import csv
import hashlib
import json
import pathlib
import re
import sys
import zipfile
from collections import Counter
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAPS = (
    ROOT / "GPT翻译汇总" / "_管理" / "归类对照_2026-10-24.tsv",
    ROOT / "GPT翻译汇总" / "_管理" / "归类二次质检_2026-10-24.tsv",
    ROOT / "GPT翻译汇总" / "_管理" / "归类第四轮_2026-10-24.tsv",
    ROOT / "GPT翻译汇总" / "_管理" / "归类第五轮_2026-10-24.tsv",
)

def git_blob_sha(path):
    h = hashlib.sha1()
    h.update(f"blob {path.stat().st_size}".encode("ascii") + b"\0")
    with path.open("rb") as src:
        for chunk in iter(lambda: src.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def mapping_chain():
    edges, records = {}, []
    for manifest in MAPS:
        with manifest.open(encoding="utf-8-sig", newline="") as fp:
            for row in csv.DictReader(fp, delimiter="\t"):
                before, after = row["旧路径"], row["新路径"]
                if not before or not after or before == after or (before in edges and edges[before] != after):
                    raise ValueError(f"Invalid migration mapping: {before!r} => {after!r}")
                edges[before] = after
                records.append(row)
    return edges, records

def moved_to_analysis():
    path = ROOT / "GPT翻译汇总" / "_管理" / "迁往数学分析仓库.tsv"
    with path.open(encoding="utf-8", newline="") as fp:
        return {row["source_path"]: row for row in csv.DictReader(fp, delimiter="\t")}

def redirected_archives():
    path = ROOT / "docs" / "redirected-archives.tsv"
    with path.open(encoding="utf-8", newline="") as fp:
        result = {}
        for row in csv.DictReader(fp, delimiter="\t"):
            source, target = row["source_path"], row["target_path"]
            if source in result or not (target.startswith("../university/archives/") or target.startswith("../university/books/")):
                raise ValueError(f"Invalid resource redirect: {source} => {target}")
            result[source] = row
        return result

def final_destination(start, edges):
    visited = set()
    while start in edges:
        if start in visited:
            raise ValueError(f"Cyclic migration detected: {start}")
        visited.add(start)
        start = edges[start]
    return start

def inspect_zip(path, verify_crc=False):
    with zipfile.ZipFile(path) as zf:
        infos = [x for x in zf.infolist() if not x.is_dir()]
        if not infos:
            raise ValueError("archive has no files")
        unsafe = [x.filename for x in infos if pathlib.PurePosixPath(x.filename.replace("\\", "/")).is_absolute() or ".." in pathlib.PurePosixPath(x.filename.replace("\\", "/")).parts]
        if unsafe:
            raise ValueError(f"unsafe archive paths: {unsafe[:3]}")
        if verify_crc:
            bad = zf.testzip()
            if bad:
                raise ValueError(f"CRC mismatch: {bad}")
        types = Counter((pathlib.PurePosixPath(x.filename).suffix.lower() or "<none>") for x in infos)
        sample = [x.filename for x in infos[:25]]
        return {"files": len(infos), "extension_counts": dict(sorted(types.items())), "sample_members": sample, "uncompressed_bytes": sum(x.file_size for x in infos)}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-hash", action="store_true", help="validate original Git blob SHA for migrated files")
    parser.add_argument("--inspect-zips", action="store_true", help="inspect ZIP central directories without extraction")
    parser.add_argument("--verify-crc", action="store_true", help="read all ZIP members and verify CRC (slow)")
    parser.add_argument("--inventory-output", type=pathlib.Path, help="output read-only ZIP contents summary as JSON")
    args = parser.parse_args()
    errors = []
    try:
        edges, records = mapping_chain()
        targets = [final_destination(r["旧路径"], edges) for r in records]
    except (OSError, KeyError, ValueError) as exc:
        print(f"ERROR: invalid migration mapping: {exc}", file=sys.stderr)
        return 1
    moved = moved_to_analysis()
    redirected = redirected_archives()
    by_final = {}
    for row, target in zip(records, targets):
        if target in by_final and by_final[target] != row["原GitBlobSHA"]:
            errors.append(f"conflicting source SHA for final path: {target}")
        by_final[target] = row["原GitBlobSHA"]
        if (ROOT / row["旧路径"]).exists():
            errors.append(f"obsolete path reappeared: {row['旧路径']}")
        path = ROOT / target
        if target in moved:
            if moved[target]["blob_sha"] != row["原GitBlobSHA"]:
                errors.append(f"moved archive SHA differs: {target}")
        elif target in redirected:
            if redirected[target]["blob_sha"] != row["原GitBlobSHA"]:
                errors.append(f"redirected resource SHA differs: {target}")
        elif not path.is_file():
            errors.append(f"missing migrated target: {target}")
        elif args.verify_hash and (git_blob_sha(path) != row["原GitBlobSHA"] or path.stat().st_size != int(row["字节数"])):
            errors.append(f"blob integrity mismatch: {target}")
    math_root = ROOT / "GPT翻译汇总"
    indexed_files = sorted([f for f in math_root.rglob("*") if f.is_file() and "_管理" not in f.relative_to(math_root).parts] +
                           [f for dirname in ("自编教材", "经典拓展文章合集") for f in (ROOT / dirname).rglob("*") if f.is_file()])
    catalog = ROOT / "CATALOG.md"
    if not catalog.exists():
        errors.append("missing CATALOG.md")
        catalog_text = ""
    else:
        catalog_text = catalog.read_text(encoding="utf-8")
    linked_paths = {unquote(match) for match in re.findall(r"\]\(([^)]+)\)", catalog_text) if not match.startswith(("https://", "http://"))}
    for source, destination in moved.items():
        if (ROOT / source).exists() or destination["destination_url"] not in catalog_text:
            errors.append(f"migrated analysis file has a stale copy or catalog link: {source}")
    for source, row in redirected.items():
        target = ROOT / row["target_path"]
        if (ROOT / source).exists():
            errors.append(f"duplicate resource reappeared: {source}")
        if row["target_path"] not in linked_paths:
            errors.append(f"redirected resource missing catalog link: {source}")
        if not target.is_file():
            errors.append(f"redirected resource missing: {target}")
        elif target.stat().st_size != int(row["bytes"]) or git_blob_sha(target) != row["blob_sha"]:
            errors.append(f"redirected resource integrity mismatch: {target}")
    for path in indexed_files:
        if path.relative_to(ROOT).as_posix() not in linked_paths:
            errors.append(f"math file missing from CATALOG.md: {path.relative_to(ROOT)}")
    all_zips = sorted(ROOT.rglob("*.zip"))
    inventory = []
    for archive in all_zips:
        relative = archive.relative_to(ROOT).as_posix()
        if relative.startswith("GPT翻译汇总/") and len(pathlib.PurePosixPath(relative).parts) < 4:
            errors.append(f"math ZIP lacks a detailed category: {relative}")
        if not (relative.startswith("GPT翻译汇总/") or relative.startswith("非数学资料/")):
            errors.append(f"unexpected ZIP outside archive categories: {relative}")
        if args.inspect_zips or args.verify_crc or args.inventory_output:
            try:
                detail = inspect_zip(archive, verify_crc=args.verify_crc)
                inventory.append({"path": relative, "bytes": archive.stat().st_size, **detail})
            except (zipfile.BadZipFile, OSError, RuntimeError, ValueError, EOFError) as exc:
                errors.append(f"archive structure/CRC invalid: {relative}: {exc}")
    if args.inventory_output:
        args.inventory_output.parent.mkdir(parents=True, exist_ok=True)
        args.inventory_output.write_text(json.dumps({"archives": inventory, "total_archives": len(all_zips)}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for problem in errors:
        print("ERROR:", problem, file=sys.stderr)
    print(f"Checked {len(records)} migration rows ({len(by_final)} final files), {len(indexed_files)} math catalog files, {len(all_zips)} ZIPs; problems={len(errors)}")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
