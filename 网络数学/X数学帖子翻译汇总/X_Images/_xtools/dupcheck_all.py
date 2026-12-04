# -*- coding: utf-8 -*-
"""Whole-library duplicate audit for C:\MathTrans\downloads.

Scans every account folder (skipping _xtools and videos), hashes all media
by content (SHA1) and reports duplicate groups.

Usage:
    python dupcheck_all.py            # audit images + videos
    python dupcheck_all.py --images   # images only

Outputs (UTF-8):
    _xtools/_dupall_report.txt        human readable report
    _xtools/_dupall.json              full machine readable data

Nothing is deleted by this script.
"""
import hashlib
import json
import os
import sys
import collections

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)

IMG_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tif", ".tiff", ".avif"}
VID_EXT = {".mp4", ".mov", ".webm", ".gifv", ".mkv", ".avi"}

SKIP_TOP = {"_xtools"}


def sha1(path, chunk=1 << 20):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def collect(exts, with_videos_dir):
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel = os.path.relpath(dirpath, ROOT)
        parts = rel.split(os.sep)
        top = parts[0]
        if top in SKIP_TOP:
            dirnames[:] = []
            continue
        if top == "videos" and not with_videos_dir:
            dirnames[:] = []
            continue
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext in exts:
                out.append(os.path.join(dirpath, fn))
    return out


def analyse(files, label, lines):
    lines.append("=" * 78)
    lines.append(f"[{label}] 文件总数: {len(files)}")
    if not files:
        return {"total": 0, "unique": 0, "redundant": 0, "bytes_redundant": 0,
                "groups": [], "unreadable": []}

    by_hash = collections.defaultdict(list)
    unreadable = []
    for p in files:
        try:
            by_hash[sha1(p)].append(p)
        except Exception as e:                                    # noqa: BLE001
            unreadable.append((p, str(e)))

    dup_groups = {h: ps for h, ps in by_hash.items() if len(ps) > 1}
    redundant = sum(len(ps) - 1 for ps in dup_groups.values())
    bytes_redundant = 0
    for ps in dup_groups.values():
        try:
            sz = os.path.getsize(ps[0])
        except OSError:
            sz = 0
        bytes_redundant += sz * (len(ps) - 1)

    lines.append(f"  唯一内容: {len(by_hash)}  重复组: {len(dup_groups)}  "
                 f"冗余副本: {redundant}  可回收: {bytes_redundant/1024/1024:.1f} MB")
    if unreadable:
        lines.append(f"  无法读取: {len(unreadable)}")

    # classify groups
    same_account_mirror = []   # same account, raw vs images
    same_account_inner = []    # same account, within one folder
    cross_account = []
    for h, ps in dup_groups.items():
        accts = {os.path.relpath(p, ROOT).split(os.sep)[0] for p in ps}
        subs = {os.path.relpath(p, ROOT).split(os.sep)[1]
                if len(os.path.relpath(p, ROOT).split(os.sep)) > 1 else "" for p in ps}
        if len(accts) > 1:
            cross_account.append((h, ps))
        elif len(subs) > 1:
            same_account_mirror.append((h, ps))
        else:
            same_account_inner.append((h, ps))

    lines.append(f"  同账号 raw/images 镜像组: {len(same_account_mirror)}")
    lines.append(f"  同账号同目录内重复组: {len(same_account_inner)}")
    lines.append(f"  跨账号重复组: {len(cross_account)}")

    if same_account_inner:
        lines.append("  --- 同账号同目录内重复（异常，需关注） ---")
        for h, ps in sorted(same_account_inner, key=lambda x: -len(x[1]))[:40]:
            lines.append(f"    {h[:12]} x{len(ps)}")
            for p in ps:
                lines.append(f"        {os.path.relpath(p, ROOT)}")
    if cross_account:
        lines.append("  --- 跨账号重复 ---")
        for h, ps in sorted(cross_account, key=lambda x: -len(x[1]))[:80]:
            lines.append(f"    {h[:12]} x{len(ps)}")
            for p in ps:
                lines.append(f"        {os.path.relpath(p, ROOT)}")

    # per account stats
    per = collections.defaultdict(lambda: [0, 0])
    for p in files:
        top = os.path.relpath(p, ROOT).split(os.sep)[0]
        per[top][0] += 1
    for h, ps in dup_groups.items():
        for p in ps[1:]:
            top = os.path.relpath(p, ROOT).split(os.sep)[0]
            per[top][1] += 1
    lines.append("  --- 按账号 ---")
    for top in sorted(per):
        lines.append(f"    {top:20s} 文件 {per[top][0]:5d} 冗余 {per[top][1]:5d}")

    return {"total": len(files), "unique": len(by_hash), "redundant": redundant,
            "bytes_redundant": bytes_redundant, "unreadable": unreadable,
            "groups": {h: [os.path.relpath(p, ROOT) for p in ps]
                       for h, ps in sorted(dup_groups.items(),
                                           key=lambda x: -len(x[1]))},
            "per_account": {k: v for k, v in per.items()}}


def main():
    images_only = "--images" in sys.argv
    lines = []
    result = {}

    img_files = collect(IMG_EXT, with_videos_dir=False)
    lines.append(f"扫描根目录: {ROOT}")
    lines.append(f"图片扩展名: {sorted(IMG_EXT)}")
    lines.append("")
    result["images"] = analyse(img_files, "图片", lines)

    if not images_only:
        vid_files = collect(VID_EXT, with_videos_dir=True)
        lines.append("")
        result["videos"] = analyse(vid_files, "视频", lines)

    txt = "\n".join(lines) + "\n"
    with open(os.path.join(TOOLS, "_dupall_report.txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    with open(os.path.join(TOOLS, "_dupall.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    # ASCII-only stdout summary
    i = result["images"]
    print("images total=%d unique=%d redundant=%d reclaim=%.1fMB" %
          (i["total"], i["unique"], i["redundant"], i["bytes_redundant"] / 1024 / 1024))
    if not images_only:
        v = result["videos"]
        print("videos total=%d unique=%d redundant=%d reclaim=%.1fMB" %
              (v["total"], v["unique"], v["redundant"], v["bytes_redundant"] / 1024 / 1024))
    print("report written: _xtools/_dupall_report.txt")


if __name__ == "__main__":
    main()
