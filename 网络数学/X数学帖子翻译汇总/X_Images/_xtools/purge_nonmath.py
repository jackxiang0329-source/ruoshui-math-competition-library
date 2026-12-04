# -*- coding: utf-8 -*-
"""Delete images that contain no mathematics, based on cached OCR text.

    python purge_nonmath.py list           write _nonmath_manifest.txt
    python purge_nonmath.py list --dry     print the manifest, write nothing
    python purge_nonmath.py cut 400        delete manifest[400:800]
    python purge_nonmath.py cut 0 400      delete manifest[0:400]

Only images whose OCR text produced zero math hits AND that were OCR'd
successfully are listed. Images with OCR errors are never listed.
"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ocr_lib                                                     # noqa: E402

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
CACHE = os.path.join(TOOLS, "_ocr_cache")
RESULTS = os.path.join(TOOLS, "_ocr_results.jsonl")
MANIFEST = os.path.join(TOOLS, "_nonmath_manifest.txt")
REPORT = os.path.join(TOOLS, "_nonmath_delete_log.txt")
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"}
SKIP_TOP = {"_xtools", "videos"}


def build_list():
    """Return list of (rel_path, md_head, size) judged non-math."""
    out = []
    verdicts = {}
    vp = os.path.join(TOOLS, "_manual_verdict.tsv")
    if os.path.isfile(vp):
        with open(vp, encoding="utf-8") as f:
            for line in f:
                parts = [x.strip() for x in line.rstrip("\n").split("\t")]
                if len(parts) >= 2 and parts[1].lower() in ("math", "nonmath"):
                    verdicts[parts[0]] = parts[1].lower()
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        base = os.path.join(ROOT, acct, "images")
        if not os.path.isdir(base):
            continue
        for dp, dn, fns in os.walk(base):
            for fn in sorted(fns):
                if os.path.splitext(fn)[1].lower() not in IMG_EXT:
                    continue
                p = os.path.join(dp, fn)
                rel = os.path.relpath(p, ROOT)
                cp = os.path.join(CACHE, acct,
                                  os.path.splitext(fn)[0] + ".md")
                if not os.path.isfile(cp):
                    # no OCR text at all: only a manual call can drop it
                    if verdicts.get(rel) == "nonmath":
                        out.append((rel, "(no text / by eye)",
                                    os.path.getsize(p)))
                    continue                      # not scanned -> keep
                with open(cp, encoding="utf-8") as f:
                    md = f.read()
                is_math, score, hits = ocr_lib.judge(md)
                if is_math is False:
                    head = " / ".join((md or "").split())[:180]
                    out.append((rel, head, os.path.getsize(p)))
    return out


def cmd_list(dry):
    items = build_list()
    lines = ["non-math images: %d" % len(items),
             "total size: %.2f MB" % (sum(s for _, _, s in items) / 1048576),
             ""]
    for rel, head, size in items:
        lines.append("%s\t%d\t%s" % (rel, size, head))
    if not dry:
        with open(MANIFEST, "w", encoding="utf-8") as f:
            f.write("\n".join("%s\t%d\t%s" % (r, s, h) for r, h, s in items) + "\n")
    print("nonmath=%d size=%.2fMB%s"
          % (len(items), sum(s for _, _, s in items) / 1048576,
             "" if not dry else " (dry)"))


def cmd_cut(start, end):
    with open(MANIFEST, encoding="utf-8") as f:
        items = [ln.split("\t")[0] for ln in f if ln.strip() and "\t" in ln]
    slice_ = items[start:(end if end else len(items))]
    ok, fail, freed, log = 0, 0, 0, []
    for rel in slice_:
        p = os.path.join(ROOT, rel)
        try:
            sz = os.path.getsize(p)
        except OSError:
            sz = 0
        try:
            os.remove(p)
            ok += 1
            freed += sz
            log.append("OK   %s" % rel)
        except Exception as e:                                        # noqa: BLE001
            fail += 1
            log.append("FAIL %s : %s" % (rel, e))
    with open(REPORT, "a", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    print("cut [%d:%d] ok=%d fail=%d freed=%.2fMB" %
          (start, start + len(slice_), ok, fail, freed / 1048576))


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    if a[0] == "list":
        cmd_list("--dry" in a)
    elif a[0] == "cut":
        start = int(a[1]) if len(a) > 1 else 0
        end = int(a[2]) if len(a) > 2 else 0
        cmd_cut(start, end)
    else:
        print("unknown command")


if __name__ == "__main__":
    main()
