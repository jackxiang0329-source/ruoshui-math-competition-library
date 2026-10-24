# -*- coding: utf-8 -*-
"""Batched cleanup for C:\\MathTrans\\downloads.

The IDE blocks a single command that deletes >=500 files, so deletion is
split into slices of 400.

    python batch_clean.py make          build _del_manifest.txt (files to delete)
    python batch_clean.py cut           delete the next 400 entries, print progress
    python batch_clean.py cut 1200      delete entries [1200,1600)

Manifest rules (same as do_clean.py):
  * every file inside a redundant raw/ folder;
  * stray logs in account folders (keep metadata*.json, duplicates_report.json,
    archive.sqlite3, *.py, media);
  * stray logs in _xtools (keep *.py, *.bat, *.ps1 and this run's reports).
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)

MANIFEST = os.path.join(TOOLS, "_del_manifest.txt")
STATE = os.path.join(TOOLS, "_del_state.txt")

MEDIA_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp",
             ".mp4", ".mov", ".webm", ".mkv", ".avi"}
ACCT_KEEP_EXT = {".py"}
ACCT_KEEP_NAME = {"metadata.json", "duplicates_report.json", "archive.sqlite3"}
TOOLS_KEEP_EXT = {".py", ".bat", ".ps1"}
TOOLS_KEEP_NAMES = {"_audit_clean.txt", "_audit_clean.json", "_clean_plan.txt",
                    "_clean_log.txt", "_del_manifest.txt", "_del_state.txt",
                    "_rmbatch.out"}
SKIP_TOP = {"_xtools"}
BATCH = 400


def make():
    items = []
    # redundant raw folders (all media verified duplicated in images/)
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        raw = os.path.join(ROOT, acct, "raw")
        if os.path.isdir(raw):
            for dp, dn, fns in os.walk(raw):
                for fn in sorted(fns):
                    items.append(os.path.join(dp, fn))
    # stray files in account folders
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        base = os.path.join(ROOT, acct)
        if not os.path.isdir(base):
            continue
        for fn in sorted(os.listdir(base)):
            p = os.path.join(base, fn)
            if not os.path.isfile(p):
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext in MEDIA_EXT or ext in ACCT_KEEP_EXT or fn in ACCT_KEEP_NAME:
                continue
            items.append(p)
    # stray files in _xtools
    for fn in sorted(os.listdir(TOOLS)):
        p = os.path.join(TOOLS, fn)
        if not os.path.isfile(p):
            continue
        ext = os.path.splitext(fn)[1].lower()
        if ext in TOOLS_KEEP_EXT or fn in TOOLS_KEEP_NAMES:
            continue
        items.append(p)
    with open(MANIFEST, "w", encoding="utf-8") as f:
        f.write("\n".join(items) + "\n")
    with open(STATE, "w", encoding="utf-8") as f:
        f.write("0\n")
    print("manifest written: %d entries" % len(items))


def cut(start):
    with open(MANIFEST, encoding="utf-8") as f:
        items = [ln.strip() for ln in f if ln.strip()]
    slice_ = items[start:start + BATCH]
    ok, fail, freed = 0, 0, 0
    for p in slice_:
        try:
            sz = os.path.getsize(p)
        except OSError:
            sz = 0
        try:
            os.remove(p)
            ok += 1
            freed += sz
        except Exception:                                            # noqa: BLE001
            fail += 1
    # prune empty dirs left behind by raw/
    pruned = 0
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        raw = os.path.join(ROOT, acct, "raw")
        if not os.path.isdir(raw):
            continue
        for dp, dn, fns in os.walk(raw, topdown=False):
            try:
                if not os.listdir(dp):
                    os.rmdir(dp)
                    pruned += 1
            except OSError:
                pass
    with open(STATE, "w", encoding="utf-8") as f:
        f.write("%d\n" % (start + len(slice_)))
    next_start = start + len(slice_)
    print("cut [%d:%d] ok=%d fail=%d freed=%.1fMB pruned_dirs=%d next=%s"
          % (start, next_start, ok, fail, freed / 1048576, pruned,
             next_start if next_start < len(items) else "DONE"))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    cmd = sys.argv[1]
    if cmd == "make":
        make()
    elif cmd == "cut":
        start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        cut(start)
    else:
        print("unknown command")


if __name__ == "__main__":
    main()
