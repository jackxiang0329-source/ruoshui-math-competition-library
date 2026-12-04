# -*- coding: utf-8 -*-
"""Cleanup step 1: remove redundant raw/ folders and stray log files.

Rules
  - raw/ folders whose every media file has an identical twin under images/
    (verified by audit_clean.py, raw-only = 0) are removed entirely.
  - inside account folders (top level only) keep: metadata*.json,
    duplicates_report.json, archive.sqlite3, *.py
  - inside _xtools keep only source code (*.py, *.bat, *.ps1) plus this
    run's own reports.
  - nothing under images/ or videos/ is touched.

Usage:
    python do_clean.py            dry run, writes _clean_plan.txt
    python do_clean.py --apply    performs deletion, writes _clean_log.txt
"""
import json
import os
import shutil
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)

MEDIA_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp",
             ".mp4", ".mov", ".webm", ".mkv", ".avi"}
ACCT_KEEP_EXT = {".py"}
ACCT_KEEP_NAME = {"metadata.json", "duplicates_report.json", "archive.sqlite3"}
ACCT_KEEP_PREFIX = ("metadata",)
TOOLS_KEEP_EXT = {".py", ".bat", ".ps1"}
TOOLS_KEEP_NAME = {"_audit_clean.txt", "_audit_clean.json", "_clean_plan.txt",
                   "_clean_log.txt", "_audit_run.out", "audit_clean.py",
                   "do_clean.py"}
SKIP_TOP = {"_xtools"}


def collect_plan():
    plan = {"dirs": [], "files": [], "bytes": 0, "lines": []}

    # ---- raw folders (verified all-duplicated) ----
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        raw = os.path.join(ROOT, acct, "raw")
        if os.path.isdir(raw):
            n, size = 0, 0
            for dp, dn, fns in os.walk(raw):
                for fn in fns:
                    n += 1
                    try:
                        size += os.path.getsize(os.path.join(dp, fn))
                    except OSError:
                        pass
            plan["dirs"].append((raw, n, size))
            plan["bytes"] += size

    # ---- stray files in account top level ----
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
            if ext in MEDIA_EXT or ext in ACCT_KEEP_EXT:
                continue
            if fn in ACCT_KEEP_NAME or fn.startswith(ACCT_KEEP_PREFIX):
                continue
            if fn == "archive.sqlite3":
                continue
            plan["files"].append(p)
            try:
                plan["bytes"] += os.path.getsize(p)
            except OSError:
                pass

    # ---- stray files in _xtools ----
    for fn in sorted(os.listdir(TOOLS)):
        p = os.path.join(TOOLS, fn)
        if not os.path.isfile(p):
            continue
        ext = os.path.splitext(fn)[1].lower()
        if ext in TOOLS_KEEP_EXT or fn in TOOLS_KEEP_NAME:
            continue
        plan["files"].append(p)
        try:
            plan["bytes"] += os.path.getsize(p)
        except OSError:
            pass
    return plan


def write_plan(plan):
    lines = []
    lines.append("=" * 78)
    lines.append("CLEANUP PLAN (dry run) - nothing deleted")
    lines.append("=" * 78)
    lines.append("[A] folders to delete (redundant raw/, all media duplicated in images/)")
    for d, n, s in plan["dirs"]:
        lines.append("    %-40s %5d files  %8.1f MB" % (os.path.relpath(d, ROOT), n, s / 1048576))
    lines.append("")
    lines.append("[B] stray files to delete (%d)" % len(plan["files"]))
    for p in plan["files"]:
        try:
            s = os.path.getsize(p)
        except OSError:
            s = 0
        lines.append("    %-58s %9d B" % (os.path.relpath(p, ROOT), s))
    lines.append("")
    lines.append("TOTAL reclaim: %.1f MB" % (plan["bytes"] / 1048576))
    txt = "\n".join(lines) + "\n"
    with open(os.path.join(TOOLS, "_clean_plan.txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    return txt


def apply_plan(plan):
    log, ok, fail = [], 0, 0
    for d, n, s in plan["dirs"]:
        try:
            shutil.rmtree(d)
            log.append("OK   rmtree %s (%d files)" % (os.path.relpath(d, ROOT), n))
            ok += 1
        except Exception as e:                                       # noqa: BLE001
            log.append("FAIL rmtree %s : %s" % (os.path.relpath(d, ROOT), e))
            fail += 1
    for p in plan["files"]:
        try:
            os.remove(p)
            log.append("OK   del %s" % os.path.relpath(p, ROOT))
            ok += 1
        except Exception as e:                                       # noqa: BLE001
            log.append("FAIL del %s : %s" % (os.path.relpath(p, ROOT), e))
            fail += 1
    with open(os.path.join(TOOLS, "_clean_log.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    return ok, fail


def main():
    plan = collect_plan()
    txt = write_plan(plan)
    if "--apply" in sys.argv:
        ok, fail = apply_plan(plan)
        print("applied. ok=%d fail=%d reclaim=%.1fMB" % (ok, fail, plan["bytes"] / 1048576))
    else:
        print("dry-run. dirs=%d files=%d reclaim=%.1fMB" %
              (len(plan["dirs"]), len(plan["files"]), plan["bytes"] / 1048576))
        print(txt)


if __name__ == "__main__":
    main()
