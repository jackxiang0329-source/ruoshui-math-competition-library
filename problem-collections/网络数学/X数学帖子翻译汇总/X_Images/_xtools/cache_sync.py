# -*- coding: utf-8 -*-
"""Sync the two copies of the OCR cache (additive only, never deletes).

The root copy  c:\\MathTrans\\_ocr_cache  is the text source kept for the tex
project;  the tool copies live in  downloads\\_xtools\\_ocr_cache  (this is what
scan_nonmath.py / report_scan.py / purge_nonmath.py read and write).  After a
new scan the root copy must be completed again - that is what this does.

    python cache_sync.py            # copy missing entries, report differences
    python cache_sync.py --check    # report only, write nothing

Output: _cache_sync.txt
"""
import hashlib
import os
import shutil
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(TOOLS))
A = os.path.join(REPO, "_ocr_cache")                       # root copy
B = os.path.join(TOOLS, "_ocr_cache")                      # canonical copy
REPORT = os.path.join(TOOLS, "_cache_sync.txt")


def walk(base):
    out = {}
    for dp, dn, fn in os.walk(base):
        for f in fn:
            if f.lower().endswith(".md"):
                p = os.path.join(dp, f)
                out[os.path.relpath(p, base)] = p
    return out


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    check = "--check" in sys.argv
    a, b = walk(A), walk(B)
    only_a = sorted(set(a) - set(b))
    only_b = sorted(set(b) - set(a))
    diff = [r for r in sorted(set(a) & set(b)) if md5(a[r]) != md5(b[r])]
    copied = 0
    if not check:
        for rel in only_b:
            dst = os.path.join(A, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(b[rel], dst)
            copied += 1
    lines = ["=== OCR cache sync ===",
             "root copy (text source): %s  -> %d md" % (A, len(a)),
             "tool copy (canonical)  : %s  -> %d md" % (B, len(b)),
             "only in root (kept)          : %d %s" % (len(only_a), only_a[:5]),
             "only in tool copy (copied)   : %d" % copied,
             "same name, different content : %d %s" % (len(diff), diff[:10]),
             "root copy after run          : %d md" % len(walk(A))]
    with open(REPORT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("copied=%d differ=%d root_now=%d" % (copied, len(diff), len(walk(A))))


if __name__ == "__main__":
    main()
