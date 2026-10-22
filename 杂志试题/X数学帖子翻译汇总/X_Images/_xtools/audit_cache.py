# -*- coding: utf-8 -*-
"""Audit _ocr_cache: find entries that hold no usable text.

An OCR entry is useless (and dangerous, because the offline judge would read it
as "no math") when it is empty or contains nothing but a page tag such as
IMG007 or an image placeholder. Those are exactly the leftovers a failed run
can leave behind.

Usage
    python audit_cache.py           # report only
    python audit_cache.py --drop    # also delete the useless entries
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
import ocr_lib                                                     # noqa: E402
import pdf_ocr                                                     # noqa: E402

CACHE = os.path.join(TOOLS, "_ocr_cache")
REPORT = os.path.join(TOOLS, "_cache_audit.txt")


def main():
    drop = "--drop" in sys.argv
    good = empty = marker = 0
    bad_paths = []
    for acct in sorted(os.listdir(CACHE)) if os.path.isdir(CACHE) else []:
        d = os.path.join(CACHE, acct)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.lower().endswith(".md"):
                continue
            p = os.path.join(d, fn)
            with open(p, encoding="utf-8") as f:
                raw = f.read()
            if not raw.strip():
                empty += 1
                bad_paths.append(p)
                continue
            if pdf_ocr.strip_marker(raw) is None:
                marker += 1
                bad_paths.append(p)
                continue
            good += 1
    removed = failed = 0
    if drop:
        for p in bad_paths:
            try:
                os.remove(p)
                removed += 1
            except OSError:
                failed += 1
    lines = ["cache audit: good=%d empty=%d marker_only=%d"
             % (good, empty, marker), "drop=%s removed=%d failed=%d"
             % (drop, removed, failed), ""]
    for p in bad_paths:
        lines.append("  %s" % os.path.relpath(p, TOOLS))
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("cache audit: good=%d empty=%d marker_only=%d removed=%d"
          % (good, empty, marker, removed))


if __name__ == "__main__":
    main()
