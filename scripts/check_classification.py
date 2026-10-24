#!/usr/bin/env python3
"""Check migration destinations and optional SHA-1 Git-blob integrity."""
import argparse
import csv
import hashlib
import pathlib
import sys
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
    p.add_argument("--verify-hash", action="store_true")
    args = p.parse_args()
    with MAPPING.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    errs = []
    for r in rows:
        new = ROOT / r["新路径"]
        if not new.is_file():
            errs.append(f"missing: {new}")
        elif new.stat().st_size != int(r["字节数"]):
            errs.append(f"size mismatch: {new}")
        elif args.verify_hash and blob_sha(new) != r["原GitBlobSHA"]:
            errs.append(f"hash mismatch: {new}")
        if (ROOT / r["旧路径"]).exists():
            errs.append(f"stale old path: {r['旧路径']}")
    for s in errs:
        print("ERROR", s, file=sys.stderr)
    print(f"Checked {len(rows)} relocated files, problems={len(errs)}")
    return int(bool(errs))

if __name__ == "__main__":
    raise SystemExit(main())
