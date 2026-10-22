# -*- coding: utf-8 -*-
"""Smoke test: GLM-OCR on a handful of images + judgement preview."""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ocr_lib                                                     # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SAMPLES = [
    r"Diarytells\images\2026-01-20_001.jpg",
    r"Diarytells\images\2026-02-04_003.jpg",
    r"BuzzFrenzyTV\images\2026-02-09_002.png",
    r"SeriesIntegral\images\series-1-5_2025-08-25.jpg",
    r"matheorems\images\2026-07-28_001.png",
    r"USDescartes\images\2023-08-24_002.jpg",
    r"chris_juravich\images\2026-07-03_006.jpg",
    r"Diarytells\images\2026-01-31_016.jpg",
]


def main():
    key = ocr_lib.api_key()
    out = ["key loaded, len=%d" % len(key), ""]
    for rel in SAMPLES:
        p = os.path.join(ROOT, rel)
        if not os.path.isfile(p):
            out.append("MISSING %s" % rel)
            continue
        t0 = time.time()
        md, err = ocr_lib.ocr(p, key)
        dt = time.time() - t0
        is_math, score, hits = ocr_lib.judge(md)
        out.append("=" * 70)
        out.append("FILE %s  (%.1fs, %d B)" % (rel, dt, os.path.getsize(p)))
        out.append("MATH=%s score=%s hits=%s err=%s" % (is_math, score, hits, err))
        out.append("MD:")
        out.append((md or "<none>")[:900])
        out.append("")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "_ocr_test.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("test done, see _ocr_test.txt")


if __name__ == "__main__":
    main()
