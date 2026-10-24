# -*- coding: utf-8 -*-
"""探测某账号媒体时间线的覆盖面（--simulate，不下载）。

每个窗口单独写一个输出文件，避免 stdout/stderr 缓冲错序。

用法：
    python probe_coverage.py <screen_name> <known_earliest:YYYY-MM-DD> [control_days]

判定逻辑：
  * media 标签页 = 权威口径（应与已抓取数量一致）；
  * 主时间线 = 交叉口径（媒体数应 <= media 标签页，推文数 >= 媒体数）；
  * 对照窗（已知范围内的一小段）= 证明搜索通道本身有效；
  * 「早于已知最早日」窗口 = 若为 0，说明没有更早的媒体（前提是对照窗非 0）。
"""
import os
import subprocess
import sys
import urllib.parse
from datetime import date, timedelta

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                                  # noqa: BLE001
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
COOKIES = os.path.join(ROOT, "cookies.txt")


def build_windows(screen, earliest, control_days):
    end = date.fromisoformat(earliest)
    ctl_start = end - timedelta(days=control_days)
    before = (end - timedelta(days=1)).isoformat()
    prev_year_start = f"{end.year - 1}-01-01"
    return [
        ("media 标签页（权威口径）", f"https://x.com/{screen}/media", None),
        ("主时间线", f"https://x.com/{screen}", None),
        (f"[对照] {ctl_start} ~ {earliest}",
         None, f"since:{ctl_start} until:{earliest}"),
        (f"早于 {earliest} 的全部内容", None, f"until:{before}"),
        (f"{prev_year_start} ~ {earliest}",
         None, f"since:{prev_year_start} until:{earliest}"),
    ]


def run(url, out_path):
    cmd = [sys.executable, "-m", "gallery_dl", "--cookies", COOKIES,
           "--simulate", "-o", "sleep-request=0.3", url]
    with open(out_path, "wb") as f:
        f.write(("# " + url + "\n").encode("utf-8"))
        subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT)
    with open(out_path, encoding="utf-8", errors="replace") as f:
        txt = f.read()
    files = [ln for ln in txt.splitlines() if ln.strip().startswith("# ")]
    files = [x for x in files if x.strip() != "# " + url]
    tweets = {x.split("_")[0].lstrip("# ").strip() for x in files}
    msgs = [ln for ln in txt.splitlines()
            if ln.startswith("[") and not ln.startswith("# ")]
    return len(files), len(tweets), msgs[:2]


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    screen = sys.argv[1].lstrip("@").strip()
    earliest = sys.argv[2]
    control_days = int(sys.argv[3]) if len(sys.argv) > 3 else 5

    res = []
    for i, (label, url, q) in enumerate(
            build_windows(screen, earliest, control_days), 1):
        if url is None:
            url = ("https://x.com/search?q="
                   + urllib.parse.quote(f"from:{screen} {q}") + "&f=live")
        n, tw, msgs = run(url, os.path.join(ROOT, f"_probe_{screen}_w{i}.out"))
        line = f"{label}: 媒体 {n} 个 / 推文 {tw} 条  {msgs}"
        res.append(line)
        print(line)
    with open(os.path.join(ROOT, f"_probe_{screen}.txt"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(res) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
