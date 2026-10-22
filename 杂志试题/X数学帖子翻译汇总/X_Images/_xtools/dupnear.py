# -*- coding: utf-8 -*-
"""Near-duplicate sanity check (no third-party libs).

Reads JPEG SOF / PNG IHDR headers to get pixel dimensions, then reports:
  1. files with identical byte size but different SHA1  -> almost certainly the
     same picture re-compressed / re-encoded
  2. cross-account groups sharing (width, height) with byte size within 1%
  3. pixel-size distribution of the whole image library

Usage: python dupnear.py
Writes _xtools/_dupnear.txt (UTF-8). ASCII-only stdout.
"""
import hashlib
import os
import struct
import collections

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
IMG_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"}


def sha1(path, chunk=1 << 20):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def jpeg_size(f):
    f.seek(2)
    while True:
        b = f.read(1)
        while b and b != b"\xff":
            b = f.read(1)
        marker = f.read(1)
        while marker == b"\xff":
            marker = f.read(1)
        if not marker:
            return None
        m = marker[0]
        if m in (0xD8, 0x01) or 0xD0 <= m <= 0xD7:
            continue
        ln = int.from_bytes(f.read(2), "big")
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            f.read(1)
            h = int.from_bytes(f.read(2), "big")
            w = int.from_bytes(f.read(2), "big")
            return w, h
        f.seek(max(ln - 2, 0), 1)


def image_size(path):
    try:
        with open(path, "rb") as f:
            sig = f.read(12)
            if sig[:2] == b"\xff\xd8":
                return jpeg_size(f)
            if sig[:8] == b"\x89PNG\r\n\x1a\n":
                f.seek(16)
                w, h = struct.unpack(">II", f.read(8))
                return w, h
            if sig[:6] in (b"GIF87a", b"GIF89a"):
                f.seek(6)
                w, h = struct.unpack("<HH", f.read(4))
                return w, h
    except Exception:                                    # noqa: BLE001
        return None
    return None


def main():
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        top = os.path.relpath(dirpath, ROOT).split(os.sep)[0]
        if top == "_xtools":
            dirnames[:] = []
            continue
        for fn in filenames:
            if os.path.splitext(fn)[1].lower() in IMG_EXT:
                files.append(os.path.join(dirpath, fn))

    lines = []
    lines.append("近似重复核查（无第三方库） · 共计 %d 个图片文件" % len(files))
    lines.append("=" * 70)

    recs = []
    for p in files:
        try:
            size = os.path.getsize(p)
            h = sha1(p)
        except OSError:
            continue
        wh = image_size(p)
        recs.append({"p": p, "size": size, "sha1": h, "wh": wh,
                     "rel": os.path.relpath(p, ROOT),
                     "acct": os.path.relpath(p, ROOT).split(os.sep)[0]})

    # 1. identical byte size, different content
    by_size = collections.defaultdict(list)
    for r in recs:
        by_size[r["size"]].append(r)
    collide = []
    for sz, rs in by_size.items():
        hs = {r["sha1"] for r in rs}
        if len(rs) > 1 and len(hs) > 1:
            collide.append((sz, rs))
    lines.append("")
    lines.append("【1】字节大小相同但内容不同（疑似重压缩同图）: %d 组" % len(collide))
    for sz, rs in sorted(collide, key=lambda x: -x[0])[:60]:
        lines.append(f"  {sz/1024:.1f} KB  x{len(rs)}  wh={rs[0]['wh']}")
        for r in rs:
            lines.append(f"      {r['rel']}")

    # 2. cross-account same (w,h) with byte size within 1%
    by_wh = collections.defaultdict(list)
    for r in recs:
        if r["wh"]:
            by_wh[r["wh"]].append(r)
    near = []
    for wh, rs in by_wh.items():
        if len(rs) < 2:
            continue
        accts = {r["acct"] for r in rs}
        if len(accts) < 2:
            continue
        rs2 = sorted(rs, key=lambda r: r["size"])
        for i in range(len(rs2) - 1):
            a, b = rs2[i], rs2[i + 1]
            if a["sha1"] == b["sha1"]:
                continue
            if a["acct"] == b["acct"]:
                continue
            if a["size"] and abs(b["size"] - a["size"]) / a["size"] < 0.01:
                near.append((wh, a, b))
    lines.append("")
    lines.append("【2】跨账号、同宽高且字节数相差<1%%（疑似同图不同压缩）: %d 对" % len(near))
    for wh, a, b in near[:60]:
        lines.append(f"  {wh[0]}x{wh[1]}  {a['size']}/{b['size']}")
        lines.append(f"      A {a['rel']}")
        lines.append(f"      B {b['rel']}")

    # 3. resolution distribution
    dist = collections.Counter(r["wh"] for r in recs if r["wh"])
    unknown = sum(1 for r in recs if not r["wh"])
    lines.append("")
    lines.append("【3】像素尺寸分布 top 25（无法解析 %d 个）" % unknown)
    for wh, n in dist.most_common(25):
        lines.append(f"  {wh[0]}x{wh[1]:<6} {n}")

    # 4. 0-byte or truncated files
    zero = [r for r in recs if r["size"] == 0]
    lines.append("")
    lines.append("【4】零字节文件: %d" % len(zero))
    for r in zero[:20]:
        lines.append(f"  {r['rel']}")

    with open(os.path.join(TOOLS, "_dupnear.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("files=%d collide_groups=%d near_pairs=%d zero=%d" %
          (len(recs), len(collide), len(near), len(zero)))
    print("written: _xtools/_dupnear.txt")


if __name__ == "__main__":
    main()
