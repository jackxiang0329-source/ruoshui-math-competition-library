# -*- coding: utf-8 -*-
"""Summarise _ocr_results.jsonl (de-duplicated by path)."""
import collections
import json
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(TOOLS, "_ocr_results.jsonl")
OUT = os.path.join(TOOLS, "_scan_summary.txt")


def main():
    recs = {}
    if os.path.isfile(RESULTS):
        with open(RESULTS, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                recs[r["path"]] = r
    by_acct = collections.defaultdict(lambda: [0, 0, 0])   # total, nonmath, err
    errs = collections.Counter()
    nonmath = []
    for p, r in recs.items():
        a = r.get("account", "?")
        by_acct[a][0] += 1
        if r.get("err"):
            by_acct[a][2] += 1
            errs[str(r["err"])[:120]] += 1
        if r.get("math") is False:
            by_acct[a][1] += 1
            nonmath.append(r)
    lines = []
    lines.append("scanned images: %d" % len(recs))
    lines.append("%-18s %6s %8s %6s" % ("account", "total", "nonmath", "err"))
    for a in sorted(by_acct):
        t, nm, e = by_acct[a]
        lines.append("%-18s %6d %8d %6d" % (a, t, nm, e))
    if errs:
        lines.append("")
        lines.append("error kinds:")
        for msg, c in errs.most_common(10):
            lines.append("  x%-4d %s" % (c, msg))
    lines.append("")
    lines.append("non-math candidates: %d" % len(nonmath))
    for r in sorted(nonmath, key=lambda x: x["path"]):
        lines.append("  %s  score=%s hits=%s md=%r"
                     % (r["path"], r["score"], r["hits"],
                        (r.get("md") or "")[:160]))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("scanned=%d nonmath=%d errors=%d" % (len(recs), len(nonmath), sum(errs.values())))


if __name__ == "__main__":
    main()
