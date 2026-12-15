#!/usr/bin/env python3
"""ENS Ulm course-handout archiver. Private-study mirror; no redistribution grant."""
from __future__ import annotations

import argparse
import csv
import socket
import hashlib
import os
import re
import time
import unicodedata
from collections import deque
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urldefrag
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

SEED = "https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/"
ORIGIN = "https://www.math.ens.psl.eu"
AGENT = "ENS-course-notes-private-archive/1.0 (educational personal backup)"
BASE = Path("外部数学资料/ENS_巴黎高师数学讲义")
PDF_DIR = BASE / "pdf"
INDEX = BASE / "index.csv"
HEADERS = ["title", "source_url", "saved_file", "sha256", "bytes", "status", "reason"]
MAX_FILE_BYTES = 90 * 1024 * 1024   # GitHub rejects blobs >= 100 MB
MAX_TOTAL_BYTES = 1024 * 1024 * 1024
DELAY = 1.5


def safe_name(name: str) -> str:
    name = unicodedata.normalize("NFC", name)
    name = re.sub(r"[\x00-\x1f<>:\"/\\|?*]+", "_", name)
    name = re.sub(r"\s+", " ", name).strip(" ._")
    return (name[:90] or "ENS_lecture")


def allowed(url: str) -> bool:
    p = urlsplit(url)
    return (p.scheme == "https" and p.hostname in
            {"www.math.ens.psl.eu", "math.ens.psl.eu"})


def session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": AGENT, "Accept": "text/html,application/pdf,*/*"})
    retry = Retry(total=3, backoff_factor=2, status_forcelist=[429, 500, 502, 503, 504])
    s.mount("https://", HTTPAdapter(max_retries=retry))
    return s


def robots_policy(s: requests.Session) -> RobotFileParser | None:
    try:
        r = s.get(ORIGIN + "/robots.txt", timeout=(8, 12))
        if r.status_code == 404:
            return None
        r.raise_for_status()
        parser = RobotFileParser()
        parser.parse(r.text.splitlines())
        return parser
    except requests.RequestException as e:
        print("ENS NETWORK ERROR: failed to read robots.txt: " + str(e), flush=True)
        raise RuntimeError(
            "ENS 官网 DNS/TLS/网络或服务器暂不可达；已停止采集，未绕过 robots.txt。"
            "这不是 GitHub CLI 或 Windows 执行策略故障。"
            "请使用 diagnose_ens_windows.cmd 检查 DNS 和强制 IPv4 连接。"
        ) from e


def page_links(html: str, page_url: str):
    soup = BeautifulSoup(html, "html.parser")
    records = []
    for a in soup.select("a[href]"):
        label = a.get_text(" ", strip=True).lower()
        classes = " ".join(a.get("class", [])).lower()
        href = urljoin(page_url, a["href"])
        href, _ = urldefrag(href)
        if not allowed(href):
            continue
        if label == "download" or (("download" in classes) and "pdf" not in label):
            if href.endswith("#") or href == page_url or a["href"].startswith("javascript:"):
                continue
            node = a.find_parent(class_=lambda x: x and
                      any(k in str(x).lower() for k in ("shared-files-file", "shared-file-item", "file-item")))
            if node is None:
                node = a.find_parent(["li", "article", "tr"]) or a.parent
            head = node.select_one(".shared-files-file-title, .shared-files-title, .file-title, h3, h4")
            if head:
                title = head.get_text(" ", strip=True)
            else:
                title = node.get_text(" ", strip=True)
                title = re.sub(r"\s*(Preview|Download)\s*", " ", title, flags=re.I)
                title = title[:140].strip()
            if not title:
                title = urlsplit(href).path.rstrip("/").split("/")[-1] or "ENS lecture"
            records.append((title, href))
    pages = []
    base_path = urlsplit(SEED).path.rstrip("/")
    for a in soup.select("a[href]"):
        link = urljoin(page_url, a["href"])
        q = urlsplit(link)
        if not allowed(link):
            continue
        if not (q.path.rstrip("/") == base_path or
                q.path.startswith(base_path + "/page/")):
            continue
        text = a.get_text(" ", strip=True).lower()
        parent = a.parent
        css = " ".join((parent.get("class", []) if parent else []))
        if (re.fullmatch(r"\d{1,3}", text) or
                "suivant" in text or "next" in text or
                "pagination" in css or "sf_paged" in q.query or "sf-page" in q.query):
            pages.append(link)
    return records, pages


def discover(s: requests.Session, robots: RobotFileParser | None, max_pages: int):
    queue = deque([SEED])
    seen_pages, seen_files = set(), set()
    result = []
    while queue and len(seen_pages) < max_pages:
        page = queue.popleft()
        if page in seen_pages:
            continue
        if robots and not robots.can_fetch(AGENT, page):
            print("BLOCKED by robots:", page)
            continue
        print("SCAN", page, flush=True)
        try:
            response = s.get(page, timeout=(8, 25))
        except requests.RequestException as exc:
            raise RuntimeError(
                'ENS 页面请求失败: ' + page + '；具体网络错误: ' + str(exc)
            ) from exc
        response.raise_for_status()
        if not allowed(response.url):
            raise RuntimeError("Cross-domain page redirect refused: " + response.url)
        seen_pages.add(page)
        items, links = page_links(response.text, response.url)
        for title, link in items:
            if link not in seen_files:
                result.append((title, link))
                seen_files.add(link)
        for link in links:
            if link not in seen_pages and link not in queue:
                queue.append(link)
        time.sleep(DELAY)
    print("DISCOVERED", len(result), "links in", len(seen_pages), "pages")
    if not result:
        raise RuntimeError("No Download links found; page markup may have changed.")
    return result


def archive(s: requests.Session, robots: RobotFileParser | None, items, max_file: int,
            max_total: int):
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    rows, total_new = [], 0
    for i, (title, url) in enumerate(items, 1):
        file_id = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
        stem = safe_name(title)
        if stem.casefold().endswith(".pdf"):
            stem = stem[:-4]
        dest = PDF_DIR / (stem + "_" + file_id + ".pdf")
        row = dict(title=title, source_url=url,
                   saved_file=str(dest), sha256="", bytes="", status="", reason="")
        try:
            if robots and not robots.can_fetch(AGENT, url):
                raise ValueError("robots.txt disallows download URL")
            if dest.exists() and dest.stat().st_size > 20:
                with dest.open("rb") as f:
                    if f.read(5) == b"%PDF-":
                        row.update(status="existing", bytes=dest.stat().st_size)
                        row["sha256"] = hashlib.sha256(dest.read_bytes()).hexdigest()
                        rows.append(row)
                        continue
            if total_new >= max_total:
                raise ValueError("total download budget exhausted")
            with s.get(url, stream=True, timeout=(20, 90), allow_redirects=True) as r:
                r.raise_for_status()
                if not allowed(r.url):
                    raise ValueError("cross-domain redirect blocked")
                length = int(r.headers.get("Content-Length", 0))
                if length and length > max_file:
                    raise ValueError("PDF exceeds 90 MiB GitHub safety limit")
                tmp = dest.with_suffix(".part")
                h = hashlib.sha256()
                size, first = 0, b""
                try:
                    with tmp.open("wb") as f:
                        for part in r.iter_content(chunk_size=1024 * 1024):
                            if not part:
                                continue
                            if not first:
                                first = part[:5]
                                if first != b"%PDF-":
                                    raise ValueError("server returned non-PDF content")
                            size += len(part)
                            if size > max_file or size + total_new > max_total:
                                raise ValueError("size limit exceeded")
                            f.write(part)
                            h.update(part)
                    if size < 100:
                        raise ValueError("invalid tiny PDF")
                    tmp.replace(dest)
                finally:
                    tmp.unlink(missing_ok=True)
                total_new += size
                row.update(status="downloaded", bytes=size, sha256=h.hexdigest())
        except (ValueError, requests.RequestException, OSError) as exc:
            row.update(status="skipped", reason=str(exc)[:260])
        rows.append(row)
        print(f"[{i}/{len(items)}] {row['status']}: {stem[:55]}", flush=True)
        time.sleep(DELAY)
    BASE.mkdir(parents=True, exist_ok=True)
    with INDEX.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(rows)
    print("RESULT:", {k: sum(row["status"] == k for row in rows)
                      for k in ("downloaded", "existing", "skipped")})
    return rows


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--max-pages", type=int, default=12)
    p.add_argument("--ipv4", action="store_true", help="Force IPv4 when DNS returns unreachable IPv6 addresses.")
    p.add_argument("--max-file-mb", type=int, default=90)
    p.add_argument("--max-total-mb", type=int, default=1024)
    a = p.parse_args()
    if a.ipv4:
        # Test IPv4 explicitly; use only when IPv6 connectivity is suspect.
        from urllib3.util import connection
        connection.allowed_gai_family = lambda: socket.AF_INET
        print("NETWORK MODE: forced IPv4 (ENS host unchanged)", flush=True)
    s = session()
    policy = robots_policy(s)
    entries = discover(s, policy, a.max_pages)
    rows = archive(s, policy, entries, min(a.max_file_mb, 90) * 1024 ** 2,
                   a.max_total_mb * 1024 ** 2)
    if all(r["status"] == "skipped" for r in rows):
        raise RuntimeError("No valid PDFs were saved; inspect source and index.csv.")


if __name__ == "__main__":
    main()
