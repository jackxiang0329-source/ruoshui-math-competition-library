# -*- coding: utf-8 -*-
"""Join the root OCR cache against the images that still exist.

The tex project needs "image file -> its OCR text", so this prints per account
how many cache entries are leftovers of purged images and how many images have
no text.  Read-only, no API calls.

Output: _cache_vs_images.txt
"""
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(TOOLS))
CACHE = os.path.join(REPO, "_ocr_cache")
DL = os.path.dirname(TOOLS)
REPORT = os.path.join(TOOLS, "_cache_vs_images.txt")
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"}


def main():
    lines = ["%-16s %7s %6s %16s %16s" %
             ("account", "images", "md", "md-without-image", "image-without-md")]
    tot = [0, 0, 0, 0]
    for acct in sorted(os.listdir(CACHE)):
        cdir = os.path.join(CACHE, acct)
        if not os.path.isdir(cdir):
            continue
        imgdir = os.path.join(DL, acct, "images")
        stems = set()
        if os.path.isdir(imgdir):
            for dp, dn, fn in os.walk(imgdir):
                for f in fn:
                    if os.path.splitext(f)[1].lower() in IMG_EXT:
                        stems.add(os.path.splitext(f)[0])
        mds = {os.path.splitext(f)[0] for f in os.listdir(cdir)
               if f.lower().endswith(".md")}
        orphan = sorted(mds - stems)
        nomd = sorted(stems - mds)
        tot = [tot[0] + len(stems), tot[1] + len(mds),
               tot[2] + len(orphan), tot[3] + len(nomd)]
        lines.append("%-16s %7d %6d %16d %16d %s"
                     % (acct, len(stems), len(mds), len(orphan), len(nomd),
                        ("e.g. " + ", ".join(orphan[:3])) if orphan else ""))
    lines.append("%-16s %7d %6d %16d %16d" % (("TOTAL",) + tuple(tot)))
    with open(REPORT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("images=%d md=%d md-without-image=%d image-without-md=%d" % tuple(tot))


if __name__ == "__main__":
    main()
