# -*- coding: utf-8 -*-
"""Tile many pictures into a few contact sheets (ffmpeg, no Pillow needed).

Usage
    python make_mosaic.py --list _rescan_empty.txt --out _mosaic --cols 6 --per 36

Writes _mosaic_01.png, _mosaic_02.png ... and _mosaic_index.txt mapping each
cell number to its source path (cell order = left-to-right, top-to-bottom).
"""
import os
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
FFMPEG = (r"C:\Users\zyx12\AppData\Local\Microsoft\WinGet\Packages"
          r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
          r"\ffmpeg-9.0.1-full_build\bin\ffmpeg.exe")
CELL = 300


def build(paths, out_png, cols):
    n = len(paths)
    rows = (n + cols - 1) // cols
    args = [FFMPEG, "-y"]
    for p in paths:
        args += ["-i", p]
    parts = []
    for i in range(n):
        parts.append("[%d:v]scale=%d:%d:force_original_aspect_ratio=decrease,"
                     "pad=%d:%d:(ow-iw)/2:(oh-ih)/2:color=white,setsar=1[v%d]"
                     % (i, CELL, CELL, CELL, CELL, i))
    lay = "|".join("%d_%d" % ((i % cols) * CELL, (i // cols) * CELL)
                   for i in range(n))
    parts.append("".join("[v%d]" % i for i in range(n))
                 + "xstack=inputs=%d:layout=%s[out]" % (n, lay))
    args += ["-filter_complex", ";".join(parts), "-map", "[out]", "-frames:v",
             "1", out_png]
    r = subprocess.run(args, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL)
    return r.returncode == 0 and os.path.isfile(out_png), rows


def main():
    args = sys.argv[1:]
    lst = "_rescan_empty.txt"
    out = "_mosaic"
    cols = 6
    per = 36
    for i, a in enumerate(args):
        if a == "--list":
            lst = args[i + 1]
        elif a == "--out":
            out = args[i + 1]
        elif a == "--cols":
            cols = int(args[i + 1])
        elif a == "--per":
            per = int(args[i + 1])
    with open(os.path.join(TOOLS, lst), encoding="utf-8") as f:
        paths = [l.strip() for l in f if l.strip()]
    full = [(os.path.join(ROOT, p) if not os.path.isabs(p) else p)
            for p in paths]
    idx = []
    made = 0
    for start in range(0, len(full), per):
        chunk = full[start:start + per]
        png = os.path.join(TOOLS, "%s_%02d.png" % (out, made + 1))
        ok, rows = build(chunk, png, cols)
        idx.append("sheet %02d  (%d cells, %d cols x %d rows)  %s"
                   % (made + 1, len(chunk), cols, rows,
                      "OK" if ok else "FAILED"))
        for j, p in enumerate(chunk):
            idx.append("   r%dc%d  %s" % (j // cols + 1, j % cols + 1,
                                          os.path.relpath(p, ROOT)))
        made += 1
    with open(os.path.join(TOOLS, out + "_index.txt"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(idx) + "\n")
    print("mosaic sheets=%d images=%d" % (made, len(full)))


if __name__ == "__main__":
    main()
