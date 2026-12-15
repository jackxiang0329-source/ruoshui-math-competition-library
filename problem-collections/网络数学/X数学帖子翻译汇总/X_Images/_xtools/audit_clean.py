# -*- coding: utf-8 -*-
"""Cleanup audit for C:\\MathTrans\\downloads.

Part 1: compare each account's raw/ media against images/ (SHA1) and list
        files that exist ONLY in raw/ (safe-to-delete vs must-keep).
Part 2: list every non-code file inside _xtools (logs and temp artefacts).
Part 3: check the videos/ folder against all other folders.

Writes UTF-8 reports into _xtools/. Deletes nothing.
"""
import hashlib
import json
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)

MEDIA_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp",
             ".mp4", ".mov", ".webm", ".mkv", ".avi"}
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


def walk_media(base):
    out = []
    for dirpath, dirnames, filenames in os.walk(base):
        for fn in filenames:
            if os.path.splitext(fn)[1].lower() in MEDIA_EXT:
                out.append(os.path.join(dirpath, fn))
    return out


def account_names():
    names = []
    for d in sorted(os.listdir(ROOT)):
        if d in SKIP_TOP:
            continue
        if not os.path.isdir(os.path.join(ROOT, d)):
            continue
        names.append(d)
    return names


def part1(lines, data):
    lines.append("=" * 78)
    lines.append("[1] raw/ vs images/ 对比（raw 独有 = 删除 raw 会丢的文件）")
    lines.append("=" * 78)
    total_raw, total_dup, total_only, bytes_only = 0, 0, 0, 0
    for acct in account_names():
        raw = os.path.join(ROOT, acct, "raw")
        img = os.path.join(ROOT, acct, "images")
        if not os.path.isdir(raw):
            lines.append("  %-16s 无 raw/ 目录" % acct)
            continue
        img_files = walk_media(img) if os.path.isdir(img) else []
        img_hash = {}
        for p in img_files:
            try:
                img_hash[sha1(p)] = p
            except OSError:
                pass
        raw_files = walk_media(raw)
        only, dup = [], []
        for p in raw_files:
            try:
                h = sha1(p)
            except OSError:
                continue
            if h in img_hash:
                dup.append(p)
            else:
                only.append(p)
        only_bytes = sum(os.path.getsize(p) for p in only)
        total_raw += len(raw_files)
        total_dup += len(dup)
        total_only += len(only)
        bytes_only += only_bytes
        lines.append("  %-16s raw媒体 %4d | 已在images %4d | raw独有 %3d (%.1f MB)"
                     % (acct, len(raw_files), len(dup), len(only), only_bytes / 1048576))
        if only:
            lines.append("     --- raw 独有文件 ---")
            for p in only:
                lines.append("       " + os.path.relpath(p, ROOT) +
                             "  %d B" % os.path.getsize(p))
        data.setdefault("raw_vs_images", {})[acct] = {
            "raw": len(raw_files), "dup_in_images": len(dup),
            "only_in_raw": [os.path.relpath(p, ROOT) for p in only],
        }
    lines.append("  " + "-" * 60)
    lines.append("  合计 raw 媒体 %d，已在 images %d，raw 独有 %d (%.1f MB)"
                 % (total_raw, total_dup, total_only, bytes_only / 1048576))
    lines.append("")


def part2(lines, data):
    lines.append("=" * 78)
    lines.append("[2] _xtools 非代码文件（可清理的日志/中间产物）")
    lines.append("=" * 78)
    keep = {".py", ".bat", ".ps1"}
    junk, keepers = [], []
    for fn in sorted(os.listdir(TOOLS)):
        p = os.path.join(TOOLS, fn)
        if not os.path.isfile(p):
            continue
        ext = os.path.splitext(fn)[1].lower()
        if ext in keep:
            keepers.append(fn)
        else:
            junk.append((fn, os.path.getsize(p)))
    junk_bytes = sum(s for _, s in junk)
    lines.append("  保留（脚本）: %d 个" % len(keepers))
    for fn in keepers:
        lines.append("     KEEP  " + fn)
    lines.append("  可删（日志/数据中间产物）: %d 个，%.2f MB" % (len(junk), junk_bytes / 1048576))
    for fn, s in junk:
        lines.append("     DEL   %-34s %9d B" % (fn, s))
    data["xtools_junk"] = [fn for fn, _ in junk]
    data["xtools_keep"] = keepers
    lines.append("")


def part3(lines, data):
    lines.append("=" * 78)
    lines.append("[3] videos/ 目录与其他目录的关系")
    lines.append("=" * 78)
    vids = os.path.join(ROOT, "videos")
    if not os.path.isdir(vids):
        lines.append("  无 videos/ 目录")
        return
    vid_files = walk_media(vids)
    others = []
    for acct in account_names():
        if acct == "videos":
            continue
        others.extend(walk_media(os.path.join(ROOT, acct)))
    other_hash = {}
    for p in others:
        try:
            other_hash.setdefault(sha1(p), []).append(p)
        except OSError:
            pass
    dup, only = 0, []
    for p in vid_files:
        try:
            h = sha1(p)
        except OSError:
            continue
        if h in other_hash:
            dup += 1
        else:
            only.append((p, os.path.getsize(p)))
    only_bytes = sum(s for _, s in only)
    lines.append("  videos/ 媒体 %d | 与别处重复 %d | 独有 %d (%.1f MB)"
                 % (len(vid_files), dup, len(only), only_bytes / 1048576))
    for p, s in only:
        lines.append("     独有 " + os.path.relpath(p, ROOT) + "  %d B" % s)
    data["videos"] = {"total": len(vid_files), "dup": dup,
                      "only": [(os.path.relpath(p, ROOT), s) for p, s in only]}
    lines.append("")


def main():
    lines, data = [], {}
    part1(lines, data)
    part2(lines, data)
    part3(lines, data)
    with open(os.path.join(TOOLS, "_audit_clean.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(TOOLS, "_audit_clean.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    r = data.get("raw_vs_images", {})
    tot_only = sum(len(v["only_in_raw"]) for v in r.values())
    print("audit done. raw_only_files=%d xtools_junk=%d videos_only=%d"
          % (tot_only, len(data.get("xtools_junk", [])),
             len(data.get("videos", {}).get("only", []))))


if __name__ == "__main__":
    main()
