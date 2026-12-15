# -*- coding: utf-8 -*-
"""Scan every downloaded image with GLM-OCR and flag those WITHOUT math.

Outputs
    _ocr_cache/<account>/<file>.md      raw OCR text per image (resume cache)
    _ocr_results.jsonl                  one json record per image
    _scan_progress.txt                  live progress line (ASCII)
    _nonmath.txt                        report of images judged non-math

Usage
    python scan_nonmath.py                 scan everything (skips cached)
    python scan_nonmath.py --workers 6
    python scan_nonmath.py --only Diarytells
    python scan_nonmath.py --limit 100     stop after 100 new images
"""
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ocr_lib                                                     # noqa: E402

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
CACHE = os.path.join(TOOLS, "_ocr_cache")
RESULTS = os.path.join(TOOLS, "_ocr_results.jsonl")
PROGRESS = os.path.join(TOOLS, "_scan_progress.txt")
NONMATH = os.path.join(TOOLS, "_nonmath.txt")
ARCHIVE = os.path.join(TOOLS, "_scan_archive.txt")

IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"}
SKIP_TOP = {"_xtools", "videos"}

_lock = threading.Lock()
_done = [0]
_fail = [0]
_total = [0]
_start = [0.0]


def collect(only=None):
    out = []
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        if only and acct not in only:
            continue
        base = os.path.join(ROOT, acct, "images")
        if not os.path.isdir(base):
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            for fn in sorted(filenames):
                if os.path.splitext(fn)[1].lower() in IMG_EXT:
                    out.append((acct, os.path.join(dirpath, fn)))
    return out


def cache_path(acct, path):
    return os.path.join(CACHE, acct, os.path.splitext(os.path.basename(path))[0] + ".md")


def process(item, key):
    acct, path = item
    rel = os.path.relpath(path, ROOT)
    cp = cache_path(acct, path)
    md = None
    err = None
    if os.path.isfile(cp):
        with open(cp, encoding="utf-8") as f:
            md = f.read()
    else:
        md, err = ocr_lib.ocr(path, key)
        if md is not None:
            os.makedirs(os.path.dirname(cp), exist_ok=True)
            with open(cp, "w", encoding="utf-8") as f:
                f.write(md)
    is_math, score, hits = ocr_lib.judge(md)
    rec = {"path": rel, "account": acct, "size": os.path.getsize(path),
           "math": is_math, "score": score, "hits": hits,
           "err": err, "md_len": len(md) if md else 0,
           "md": (md or "")[:4000]}
    with _lock:
        with open(RESULTS, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        _done[0] += 1
        if err:
            _fail[0] += 1
        el = time.time() - _start[0]
        rate = _done[0] / el if el > 0 else 0
        left = (_total[0] - _done[0]) / rate if rate > 0 else 0
        with open(PROGRESS, "w", encoding="utf-8") as f:
            f.write("done=%d/%d fail=%d rate=%.2f/s eta=%.0fs last=%s\n"
                    % (_done[0], _total[0], _fail[0], rate, left, rel))
    return rec


def main():
    args = sys.argv[1:]
    workers = 6
    only = None
    limit = 0
    for i, a in enumerate(args):
        if a == "--workers":
            workers = int(args[i + 1])
        elif a == "--only":
            only = set(args[i + 1].split(","))
        elif a == "--limit":
            limit = int(args[i + 1])

    os.makedirs(CACHE, exist_ok=True)
    # results are appended across runs; the summary tool de-dupes by path
    key = ocr_lib.api_key()
    items = collect(only)
    pending = [it for it in items if not os.path.isfile(cache_path(*it))]
    if limit:
        pending = pending[:limit]
    _total[0] = len(pending)
    _start[0] = time.time()
    print("images=%d cached=%d pending=%d workers=%d"
          % (len(items), len(items) - len(pending), len(pending), workers))
    if not pending:
        print("nothing to do")
        return
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(process, it, key) for it in pending]
        for _ in as_completed(futs):
            pass
    print("finished done=%d fail=%d" % (_done[0], _fail[0]))


if __name__ == "__main__":
    main()
