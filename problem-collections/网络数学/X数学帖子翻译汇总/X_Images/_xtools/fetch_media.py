# -*- coding: utf-8 -*-
"""带登录态抓取指定 X 账号的媒体时间线（gallery-dl 1.32.11）。

用法：
    python fetch_media.py <screen_name>

产物（位于 downloads\\<screen_name>\\ 下）：
    raw/twitter/<screen_name>/*.jpg|png|mp4 + 同名 .json 元数据
    archive.sqlite3   跨批次去重（重跑不会重复下载）
    fetch_log.txt     运行日志

cookie 文件固定读取 _xtools\\cookies.txt（Netscape 格式）。
"""
import os
import subprocess
import sys
from datetime import datetime

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                                  # noqa: BLE001
    pass

TOOLS = os.path.dirname(os.path.abspath(__file__))
DL_ROOT = os.path.dirname(TOOLS)
COOKIES = os.path.join(TOOLS, "cookies.txt")

MEDIA_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4"}


def main():
    if len(sys.argv) < 2:
        print("用法: python fetch_media.py <screen_name>")
        return 2
    screen = sys.argv[1].lstrip("@").strip()
    root = os.path.join(DL_ROOT, screen)
    os.makedirs(root, exist_ok=True)
    raw_dir = os.path.join(root, "raw", "twitter", screen)
    archive = os.path.join(root, "archive.sqlite3")
    log_path = os.path.join(root, "fetch_log.txt")
    url = f"https://x.com/{screen}/media"

    def media_count():
        if not os.path.isdir(raw_dir):
            return 0
        return sum(1 for p in os.listdir(raw_dir)
                   if os.path.splitext(p)[1].lower() in MEDIA_EXT
                   and os.path.isfile(os.path.join(raw_dir, p)))

    def log(msg):
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now():%H:%M:%S}] {msg}\n")

    with open(log_path, "w", encoding="utf-8") as f:
        f.write(f"=== 抓取 {url} ===\n")

    if not os.path.exists(COOKIES):
        log(f"缺少 cookie 文件: {COOKIES}")
        print("missing cookies:", COOKIES)
        return 3

    cmd = [
        sys.executable, "-m", "gallery_dl",
        "--cookies", COOKIES,
        "--download-archive", archive,
        "--write-metadata",
        "-d", "raw",
        "-o", "filename={date:%Y-%m-%d}_{tweet_id}_{num}.{extension}",
        "-o", "sleep-request=0.6",
        url,
    ]
    log("命令: " + " ".join(cmd))

    before = media_count()
    out_file = os.path.join(root, "_gdl_media.out")
    with open(out_file, "wb") as out:
        r = subprocess.run(cmd, cwd=root, stdout=out, stderr=subprocess.STDOUT)
    after = media_count()
    log(f"退出码 {r.returncode}；媒体文件 {before} -> {after}（新增 {after - before}）")

    tail = []
    with open(out_file, encoding="utf-8", errors="replace") as f:
        for line in f:
            t = line.rstrip()
            if t.startswith("["):
                tail.append(t)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write("--- gallery-dl 消息行 ---\n")
        for t in tail[-40:]:
            f.write(t + "\n")
    print("done", screen, before, "->", after)
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
