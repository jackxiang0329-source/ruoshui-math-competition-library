# -*- coding: utf-8 -*-
"""搜索通道对照校验（--simulate，不下载）。

对指定账号在给定时间窗内跑一次 live 搜索，统计「媒体文件数 / 推文数」。
用于证明搜索通道本身有效（对照窗应为非 0），或证明某窗口确实为空。

用法：
    python control_check.py <screen> <since:YYYY-MM-DD> <until:YYYY-MM-DD> [tag]

产物：
    _ctl_<screen>_<tag>.out   gallery-dl 原始输出（UTF-8）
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


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return 2
    screen = sys.argv[1].lstrip("@").strip()
    since = sys.argv[2]
    until = sys.argv[3]
    tag = sys.argv[4] if len(sys.argv) > 4 else "w"

    q = urllib.parse.quote(f"from:{screen} since:{since} until:{until}")
    url = f"https://x.com/search?q={q}&f=live"
    out_path = os.path.join(ROOT, f"_ctl_{screen}_{tag}.out")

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
    print(f"[{screen}] {since} ~ {until}: 媒体 {len(files)} 个 / "
          f"推文 {len(tweets)} 条  {msgs[:1]}  -> {os.path.basename(out_path)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
