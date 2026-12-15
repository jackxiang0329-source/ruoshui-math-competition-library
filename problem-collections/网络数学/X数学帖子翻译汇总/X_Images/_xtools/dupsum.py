# -*- coding: utf-8 -*-
"""Summarise the duplicate audit per account: raw vs images footprint.

Usage: python dupsum.py
Writes _xtools/_dupall_summary.txt (UTF-8). ASCII-only stdout.
"""
import json
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
IMG_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tif", ".tiff", ".avif"}
VID_EXT = {".mp4", ".mov", ".webm", ".mkv", ".avi"}


def size_of(paths):
    t = 0
    for p in paths:
        try:
            t += os.path.getsize(p)
        except OSError:
            pass
    return t


def scan():
    rows = {}
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel = os.path.relpath(dirpath, ROOT)
        parts = rel.split(os.sep)
        top = parts[0]
        if top == "_xtools":
            dirnames[:] = []
            continue
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            full = os.path.join(dirpath, fn)
            if ext in IMG_EXT:
                kind = "img"
            elif ext in VID_EXT:
                kind = "vid"
            else:
                continue
            sub = parts[1] if len(parts) > 1 else "(root)"
            r = rows.setdefault((top, sub), {"img": [], "vid": []})
            r[kind].append(full)
    return rows


def main():
    data = json.load(open(os.path.join(TOOLS, "_dupall.json"), encoding="utf-8"))
    rows = scan()

    lines = []
    lines.append("downloads 全库去重核查 · 汇总")
    lines.append("=" * 70)

    accounts = sorted({k[0] for k in rows} - {"videos"})
    total_img = total_unique_reclaim = 0
    lines.append(f"{'账号':<18}{'images图片':>10}{'raw图片':>9}{'图片总体积':>12}{'冗余副本':>9}{'可回收':>10}{'删raw后剩余':>12}")
    per = {}
    # account -> list of (img paths by sub)
    for acct in accounts:
        img_all = []
        by_sub = {}
        for (top, sub), v in rows.items():
            if top != acct:
                continue
            img_all += v["img"]
            by_sub.setdefault(sub, []).extend(v["img"])
        images_n = len(by_sub.get("images", []))
        raw_n = len(by_sub.get("raw", []))
        other_n = len(img_all) - images_n - raw_n
        tot = size_of(img_all)
        # redundant / reclaim from audit json (per account)
        red = data["images"]["per_account"].get(acct, [len(img_all), 0])[1]
        # reclaim = size of redundant files (use group data, count files beyond first per account)
        reclaim = 0
        for h, ps in data["images"]["groups"].items():
            same_acct = [p for p in ps
                         if p.replace("\\", "/").split("/")[0] == acct]
            if len(same_acct) > 1:
                p0 = os.path.join(ROOT, same_acct[0])
                try:
                    reclaim += os.path.getsize(p0) * (len(same_acct) - 1)
                except OSError:
                    pass
        after = tot - reclaim
        per[acct] = {"images": images_n, "raw": raw_n, "other": other_n,
                     "img_total": len(img_all), "bytes": tot,
                     "redundant": red, "reclaim": reclaim,
                     "images_bytes": size_of(by_sub.get("images", [])),
                     "raw_bytes": size_of(by_sub.get("raw", []))}
        total_img += len(img_all)
        total_unique_reclaim += reclaim
        lines.append(f"{acct:<18}{images_n:>10}{raw_n:>9}{tot/1048576:>11.1f}M{red:>9}{reclaim/1048576:>9.1f}M{after/1048576:>11.1f}M")

    lines.append("-" * 70)
    lines.append(f"图片文件合计 {total_img}，冗余合计 {total_unique_reclaim/1048576:.1f} MB")

    lines.append("")
    lines.append("其他层级文件（非 images/raw）：")
    for (top, sub), v in sorted(rows.items()):
        if sub not in ("images", "raw", "(root)"):
            lines.append(f"  {top}/{sub}: img={len(v['img'])} vid={len(v['vid'])}")
    lines.append("")
    lines.append("videos/ 目录(mp4 集中副本):")
    for (top, sub), v in sorted(rows.items()):
        if top == "videos":
            lines.append(f"  videos/{sub}: vid={len(v['vid'])} {size_of(v['vid'])/1048576:.1f} MB")

    with open(os.path.join(TOOLS, "_dupall_summary.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("accounts=%d img_total=%d reclaim=%.1fMB" %
          (len(accounts), total_img, total_unique_reclaim / 1048576))
    print("summary written: _xtools/_dupall_summary.txt")


if __name__ == "__main__":
    main()
