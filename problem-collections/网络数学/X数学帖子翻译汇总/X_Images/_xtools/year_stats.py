# -*- coding: utf-8 -*-
"""按年份统计某账号 images/ 里已归档的媒体数量（纯 ASCII 输出）。

用法：
    python year_stats.py <screen> [<screen> ...]
"""
import collections
import json
import os
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                                  # noqa: BLE001
    pass

DL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    for screen in sys.argv[1:]:
        path = os.path.join(DL_ROOT, screen, "metadata.json")
        if not os.path.exists(path):
            print(f"{screen}: no metadata.json")
            continue
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        c = collections.Counter(x["date_local"][:4] for x in data)
        e = collections.Counter(os.path.splitext(x["file"])[1].lower()
                                for x in data)
        total = len(data)
        print(f"{screen}: total={total}  exts={dict(sorted(e.items()))}")
        for y in sorted(c):
            print(f"  {y}: {c[y]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
