#!/usr/bin/env python3
"""Check taxonomy/migration and optionally validate archive file integrity."""
import argparse
import csv
import hashlib
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAPPING = ROOT / "GPT翻译汇总" / "_管理" / "归类对照_2026-10-24.tsv"

def blob_sha(p):
    size = p.stat().st_size
    h = hashlib.sha1()
    h.update(f"blob {size}".encode() + bytes([0]))
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--verify-hash", action="store_true",
                   help="compare with original migration SHA (snapshot only; updated deliveries may differ)")
    p.add_argument("--inspect-zips", action="store_true",
                   help="open ZIP central directories; no extraction, no full CRC scan")
    args = p.parse_args()
    with MAPPING.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    errors = []
    for r in rows:
        old, new = ROOT / r["旧路径"], ROOT / r["新路径"]
        if not new.is_file():
            errors.append(f"missing migration destination: {new}")
        elif args.verify_hash:
            if new.stat().st_size != int(r["字节数"]) or blob_sha(new) != r["原GitBlobSHA"]:
                errors.append(f"original snapshot changed: {new}")
        if old.exists():
            errors.append(f"stale old path: {old}")
    math_root = ROOT / "GPT翻译汇总"
    zips = list(math_root.rglob("*.zip"))
    for z in zips:
        parts = z.relative_to(ROOT).parts
        if len(parts) < 4:
            errors.append(f"archive lacks subject subcategory: {z}")
        if args.inspect_zips:
            try:
                with zipfile.ZipFile(z, "r") as zf:
                    if not zf.infolist():
                        errors.append(f"empty ZIP: {z}")
            except (zipfile.BadZipFile, OSError) as exc:
                errors.append(f"invalid ZIP: {z}: {exc}")
    for error in errors:
        print("ERROR:", error, file=sys.stderr)
    print(f"Checked {len(rows)} migration paths, {len(zips)} mathematical ZIPs; problems={len(errors)}")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
