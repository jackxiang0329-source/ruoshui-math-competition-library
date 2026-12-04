# -*- coding: utf-8 -*-
"""按年份逐年做搜索通道兜底探测（--simulate，不下载）。

作用：media 标签页数量在「大账号」区间时，用逐年搜索窗口交叉验证
是否还有 media 标签页没翻到的历史媒体。

用法：
    python probe_years.py <screen> <first_year> <last_year>

产物：
    _years_<screen>.txt   逐年 媒体数/推文数 表 + 合计
    _years_<screen>_<year>.out   每年的 gallery-dl 原始输出
"""
import os
import subprocess
import sys
import urllib.parse

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                                  # noqa: BLE001
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
COOKIES = os.path.join(ROOT, "cookies.txt")


def run_year(screen, year):
    since = f"{year}-01-01"
    until = f"{year + 1}-01-01"
    q = urllib.parse.quote(f"from:{screen} since:{since} until:{until}")
    url = f"https://x.com/search?q={q}&f=live"
    out_path = os.path.join(ROOT, f"_years_{screen}_{year}.out")
    cmd = [sys.executable, "-m", "gallery_dl", "--cookies", COOKIES,
           "--simulate", "-o", "sleep-request=0.3", url]
    with open(out_path, "wb") as f:
        f.write(("# " + url + "\n").encode("utf-8"))
        subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT)
    with open(out_path, encoding="utf-8", errors="replace") as f:
        txt = f.read()
    files = [ln for ln in txt.splitlines()
             if ln.strip().startswith("# ") and ln.strip() != "# " + url]
    tweets = {x.split("_")[0].lstrip("# ").strip() for x in files}
    msgs = [ln for ln in txt.splitlines()
            if ln.startswith("[") and not ln.startswith("# ")]
    note = ""
    for m in msgs:
        if "rate limit" in m.lower() or "error" in m.lower():
            note = m.strip()
    return len(files), len(tweets), note


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return 2
    screen = sys.argv[1].lstrip("@").strip()
    y0, y1 = int(sys.argv[2]), int(sys.argv[3])

    lines, tf, tt = [], 0, 0
    for y in range(y0, y1 + 1):
        n, tw, note = run_year(screen, y)
        tf += n
        tt += tw
        line = f"{y}: 媒体 {n:4d} 个 / 推文 {tw:4d} 条  {note}"
        print(line)
        lines.append(line)
    summary = f"合计: 媒体 {tf} 个 / 推文 {tt} 条（逐年窗口相加，可能含跨年重复）"
    print(summary)
    lines.append(summary)
    with open(os.path.join(ROOT, f"_years_{screen}.txt"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
