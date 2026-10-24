# -*- coding: utf-8 -*-
"""把某账号 raw/twitter/<screen>/ 的下载结果整理成该账号目录下的 images/。

1. 按文件内容哈希（SHA1）去重：内容相同只留一份（保留日期最早的那条推文）；
2. 按推文日期（北京时间 UTC+8）重命名为 `YYYY-MM-DD_NNN.ext`；
3. 生成 metadata.json 与 duplicates_report.json。

用法：
    python organize.py <screen_name> --dry-run
    python organize.py <screen_name>
"""
import glob
import hashlib
import json
import os
import shutil
import sys
from datetime import datetime, timedelta, timezone

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                                  # noqa: BLE001
    pass

TOOLS = os.path.dirname(os.path.abspath(__file__))
DL_ROOT = os.path.dirname(TOOLS)
CST = timezone(timedelta(hours=8))

MEDIA_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4"}


def beijing(utc_str):
    dt = datetime.strptime(utc_str.strip()[:19], "%Y-%m-%d %H:%M:%S")
    return dt.replace(tzinfo=timezone.utc).astimezone(CST)


def sha1(path, chunk=1 << 20):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def load_gallery_dl(gl_dir):
    out = []
    if not os.path.isdir(gl_dir):
        return out
    for path in glob.glob(os.path.join(gl_dir, "*")):
        ext = os.path.splitext(path)[1].lower()
        if ext not in MEDIA_EXT:
            continue
        sidecar = path + ".json"
        tweet_id, num, text, dt = "", 1, "", None
        if os.path.exists(sidecar):
            try:
                d = json.load(open(sidecar, encoding="utf-8"))
                tweet_id = str(d.get("tweet_id", ""))
                num = int(d.get("num", 1))
                text = (d.get("content") or "").replace("\n", " ")
                if isinstance(d.get("date"), str):
                    dt = beijing(d["date"])
            except Exception as e:                 # noqa: BLE001
                print(f"  元数据解析失败 {os.path.basename(sidecar)}: {e}")
        if dt is None:
            if tweet_id.isdigit():                 # 兜底：雪花 id 还原 UTC 时间
                ms = (int(tweet_id) >> 22) + 1288834974657
                dt = datetime.fromtimestamp(ms / 1000, timezone.utc).astimezone(CST)
            else:
                dt = datetime.now(CST)
        out.append({"src": path, "dt": dt, "tweet_id": tweet_id, "num": num,
                    "text": text, "ext": ext})
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print("用法: python organize.py <screen_name> [--dry-run]")
        return 2
    screen = args[0].lstrip("@").strip()
    dry = "--dry-run" in sys.argv

    root = os.path.join(DL_ROOT, screen)
    gl_dir = os.path.join(root, "raw", "twitter", screen)
    out_dir = os.path.join(root, "images")
    final_meta = os.path.join(root, "metadata.json")
    dup_report = os.path.join(root, "duplicates_report.json")
    prefix = f"https://x.com/{screen}/status/"

    cands = load_gallery_dl(gl_dir)
    print(f"[{screen}] gallery-dl 批次候选: {len(cands)} 个文件")
    if not cands:
        print("没有找到任何媒体文件，检查 raw/ 目录。")
        return 1

    exts = {}
    for r in cands:
        exts[r["ext"]] = exts.get(r["ext"], 0) + 1
    print("扩展名统计:", exts)

    groups = {}
    for r in cands:
        try:
            r["sha1"] = sha1(r["src"])
        except Exception as e:                     # noqa: BLE001
            print(f"  跳过无法读取的文件 {r['src']}: {e}")
            continue
        groups.setdefault(r["sha1"], []).append(r)
    print(f"已哈希 {len(cands)} 个文件，去重前内容分组 {len(groups)} 组")

    survivors, dup_groups, dup_count = [], [], 0
    for h, rs in groups.items():
        rs.sort(key=lambda r: (r["dt"], r["tweet_id"], r["num"]))
        survivors.append(rs[0])
        if len(rs) > 1:
            dup_count += len(rs) - 1
            dup_groups.append({
                "sha1": h,
                "keep": {"date": rs[0]["dt"].strftime("%Y-%m-%d %H:%M:%S"),
                         "tweet_id": rs[0]["tweet_id"]},
                "removed": [{"date": r["dt"].strftime("%Y-%m-%d %H:%M:%S"),
                             "tweet_id": r["tweet_id"]} for r in rs[1:]],
            })

    print(f"去重后唯一媒体: {len(survivors)} 个（剔除重复 {dup_count} 个，"
          f"涉及 {len(dup_groups)} 组）")

    survivors.sort(key=lambda r: (r["dt"], r["tweet_id"], r["num"]))
    counters, plan = {}, []
    for r in survivors:
        day = r["dt"].strftime("%Y-%m-%d")
        counters[day] = counters.get(day, 0) + 1
        plan.append((r, f"{day}_{counters[day]:03d}{r['ext']}"))

    days = sorted(counters)
    print(f"日期范围: {days[0]} ~ {days[-1]}（覆盖 {len(days)} 天）")
    print(f"命名示例: {plan[0][1]}  ...  {plan[-1][1]}")

    none_meta = sum(1 for r, _n in plan if not r["tweet_id"])
    print(f"缺少元数据的文件: {none_meta} 个")

    if dry:
        print("\n[dry-run] 未写入任何文件。")
        return 0

    os.makedirs(out_dir, exist_ok=True)
    meta = []
    for r, name in plan:
        dst = os.path.join(out_dir, name)
        if not os.path.exists(dst):
            shutil.copy2(r["src"], dst)
        meta.append({
            "file": name,
            "tweet_id": r["tweet_id"],
            "date_local": r["dt"].strftime("%Y-%m-%d"),
            "time_local": r["dt"].strftime("%H:%M:%S"),
            "tz": "UTC+8",
            "permalink": prefix + r["tweet_id"] if r["tweet_id"] else "",
            "text": r["text"][:200],
            "bytes": os.path.getsize(dst) if os.path.exists(dst) else 0,
        })

    json.dump(meta, open(final_meta, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    json.dump({"screen": screen,
               "duplicate_groups": len(dup_groups), "removed": dup_count,
               "groups_detail": dup_groups},
              open(dup_report, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    total = sum(x["bytes"] for x in meta)
    print(f"\n完成：{screen}/images 共 {len(meta)} 个媒体，{total/1024/1024:.1f} MB")
    print("元数据: metadata.json    重复报告: duplicates_report.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
