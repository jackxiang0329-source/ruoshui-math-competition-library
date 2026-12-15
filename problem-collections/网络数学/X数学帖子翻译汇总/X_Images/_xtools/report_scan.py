# -*- coding: utf-8 -*-
"""Build the scan report from the OCR cache (+ optional manual verdicts).

Reads every _ocr_cache/<account>/<name>.md, re-applies the current judgement
rules, and merges _manual_verdict.tsv for images that could not be OCR'd at all
(pure pictures: plot/geometry screenshots kept as math, photos/memes dropped).

Writes _nonmath.txt + _scan_summary.txt.  No API calls.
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
VERDICTS = os.path.join(TOOLS, "_manual_verdict.tsv")
NONMATH = os.path.join(TOOLS, "_nonmath.txt")
SUMMARY = os.path.join(TOOLS, "_scan_summary.txt")
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"}
SKIP_TOP = {"_xtools", "videos"}


def fs_images():
    per = collections.defaultdict(list)
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        base = os.path.join(ROOT, acct, "images")
        if not os.path.isdir(base):
            continue
        for dp, dn, fns in os.walk(base):
            for fn in fns:
                if os.path.splitext(fn)[1].lower() in IMG_EXT:
                    per[acct].append(os.path.join(dp, fn))
    return per


def load_errors():
    errs = {}
    if os.path.isfile(RESULTS):
        with open(RESULTS, encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if r.get("err"):
                    errs[r["path"]] = str(r["err"])[:150]
    return errs


def load_verdicts():
    """rel_path -> 'math' | 'nonmath' (hand-made calls for text-less images)."""
    out = {}
    if os.path.isfile(VERDICTS):
        with open(VERDICTS, encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line.strip() or line.startswith("#"):
                    continue
                parts = [x.strip() for x in line.split("\t")]
                if len(parts) >= 2 and parts[1].lower() in ("math", "nonmath"):
                    out[parts[0]] = parts[1].lower()
    return out


def md_for(acct, path):
    cp = os.path.join(CACHE, acct,
                      os.path.splitext(os.path.basename(path))[0] + ".md")
    if os.path.isfile(cp):
        with open(cp, encoding="utf-8") as f:
            return f.read()
    return None


def main():
    per = fs_images()
    errors = load_errors()
    verdicts = load_verdicts()
    lines, nonmath, math_notext = [], [], []
    stat = {}
    for acct in sorted(per):
        scanned = nm = mathc = missing = 0
        for p in per[acct]:
            rel = os.path.relpath(p, ROOT)
            md = md_for(acct, p)
            if md is None:
                v = verdicts.get(rel)
                if v == "math":
                    mathc += 1
                    math_notext.append(rel)
                elif v == "nonmath":
                    nm += 1
                    nonmath.append({"path": rel, "acct": acct,
                                    "size": os.path.getsize(p), "score": -1,
                                    "hits": ["manual:no-text"],
                                    "md_len": 0, "md": "(no text / by eye)"})
                else:
                    missing += 1
                continue
            scanned += 1
            is_math, score, hits = ocr_lib.judge(md)
            if is_math is False:
                nm += 1
                nonmath.append({"path": rel, "acct": acct,
                                "size": os.path.getsize(p), "score": score,
                                "hits": hits, "md_len": len(md), "md": md[:300]})
            else:
                mathc += 1
        stat[acct] = (len(per[acct]), scanned, mathc, nm, missing)
    total = sum(v[0] for v in stat.values())
    t_scanned = sum(v[1] for v in stat.values())
    t_math = sum(v[2] for v in stat.values())
    t_nm = sum(v[3] for v in stat.values())
    t_missing = sum(v[4] for v in stat.values())
    lines.append("image scan report (cached OCR text + manual verdicts)")
    lines.append("%-18s %7s %8s %7s %8s %8s" %
                 ("account", "images", "scanned", "math", "nonmath", "unknown"))
    for a in sorted(stat):
        lines.append("%-18s %7d %8d %7d %8d %8d" % ((a,) + stat[a]))
    lines.append("%-18s %7d %8d %7d %8d %8d" %
                 ("TOTAL", total, t_scanned, t_math, t_nm, t_missing))
    lines.append("")
    lines.append("math images: %d  (OCR text %d + manual no-text %d)"
                 % (t_math, t_math - len(math_notext), len(math_notext)))
    lines.append("non-math candidates: %d" % len(nonmath))
    for r in sorted(nonmath, key=lambda x: x["path"]):
        flat = " / ".join((r["md"] or "").split())[:160]
        lines.append("  %s  [%d B / %d ch]  %s"
                     % (r["path"], r["size"], r["md_len"], flat))
    lines.append("")
    lines.append("math but no OCR text (kept, manual verdict): %d"
                 % len(math_notext))
    for rel in math_notext:
        lines.append("  %s" % rel)
    text = "\n".join(lines) + "\n"
    with open(NONMATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(SUMMARY, "w", encoding="utf-8") as f:
        f.write(text)
    print("images=%d scanned=%d math=%d nonmath=%d unknown=%d"
          % (total, t_scanned, t_math, t_nm, t_missing))


if __name__ == "__main__":
    main()
