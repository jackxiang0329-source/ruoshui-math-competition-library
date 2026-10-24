# -*- coding: utf-8 -*-
"""OCR the stubborn images by embedding them into a PDF first.

Why: for some files layout_parsing answers HTTP 200 with zero usage and nothing
but an image placeholder, and even a re-encoded PNG/JPEG sometimes fails. The
very same pictures wrapped one-per-page into a PDF *are* read correctly, and
`layout_details` comes back with exactly one entry per PDF page, so page order
maps 1:1 onto the input list.

Usage
    python pdf_ocr.py                 # all images without a cache entry
    python pdf_ocr.py --batch 15
    python pdf_ocr.py --only Diarytells,USDescartes
    python pdf_ocr.py --list _rescan_empty.txt
    python pdf_ocr.py --workers 2

Outputs
    _ocr_cache/<account>/<name>.md   (only when text was found)
    _pdf_ocr.jsonl                   per-image record
    _pdf_ocr.txt                     human-readable report
    _pdf_ocr_empty.txt               paths that still yielded no text
"""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
import ocr_lib                                                     # noqa: E402

ROOT = os.path.dirname(TOOLS)
CACHE = os.path.join(TOOLS, "_ocr_cache")
WORKROOT = os.path.join(TOOLS, "_pdf_ocr_work")
JSONL = os.path.join(TOOLS, "_pdf_ocr.jsonl")
REPORT = os.path.join(TOOLS, "_pdf_ocr.txt")
EMPTY = os.path.join(TOOLS, "_pdf_ocr_empty.txt")

PDFLATEX = r"C:\soft\MiKTeX\miktex\bin\x64\pdflatex.exe"
IMG_EXT = {".jpg", ".jpeg", ".png"}
SKIP_TOP = {"_xtools", "videos"}

TEX = r"""\documentclass[11pt]{article}
\usepackage[a4paper,margin=1cm]{geometry}
\usepackage{graphicx}
\pagestyle{empty}
\begin{document}
%s
\end{document}
"""

PAGE = r"""\noindent{\fontsize{40}{48}\selectfont\textbf{IMG%03d}}\par\vspace{3mm}
\noindent\includegraphics[width=\linewidth,height=0.84\textheight,keepaspectratio]{img%03d}
\clearpage
"""

_lock = threading.Lock()
_stats = {"ok": 0, "empty": 0, "unsupported": 0, "pdf_fail": 0}


def cache_path(acct, path):
    return os.path.join(CACHE, acct,
                        os.path.splitext(os.path.basename(path))[0] + ".md")


def collect(only=None, force=False):
    out = []
    for acct in sorted(os.listdir(ROOT)):
        if acct in SKIP_TOP:
            continue
        if only and acct not in only:
            continue
        base = os.path.join(ROOT, acct, "images")
        if not os.path.isdir(base):
            continue
        for dp, dn, fns in os.walk(base):
            for fn in sorted(fns):
                if os.path.splitext(fn)[1].lower() not in IMG_EXT:
                    continue
                p = os.path.join(dp, fn)
                if not force and os.path.isfile(cache_path(acct, p)):
                    continue
                out.append((acct, p))
    return out


def read_list(name):
    with open(os.path.join(TOOLS, name), encoding="utf-8") as f:
        rels = [l.strip() for l in f if l.strip()]
    out = []
    for rel in rels:
        acct = rel.split(os.sep)[0]
        out.append((acct, os.path.join(ROOT, rel)))
    return out


def build_pdf(items, work):
    if os.path.isdir(work):
        shutil.rmtree(work)
    os.makedirs(work)
    pages = []
    for i, (acct, p) in enumerate(items, 1):
        ext = os.path.splitext(p)[1].lower()
        shutil.copy2(p, os.path.join(work, "img%03d%s" % (i, ext)))
        pages.append(PAGE % (i, i))
    with open(os.path.join(work, "doc.tex"), "w", encoding="ascii") as f:
        f.write(TEX % "".join(pages))
    r = subprocess.run([PDFLATEX, "-interaction=nonstopmode", "-halt-on-error",
                        "doc.tex"], cwd=work, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL)
    pdf = os.path.join(work, "doc.pdf")
    return (r.returncode == 0 and os.path.isfile(pdf)), pdf


def ask_pdf(pdf, key, tries=3):
    last = ""
    for i in range(tries):
        try:
            payload = {"model": ocr_lib.MODEL, "file": ocr_lib.data_uri(pdf)}
            r = requests.post(ocr_lib.URL, json=payload,
                              headers={"Authorization": "Bearer " + key},
                              timeout=600)
            if r.status_code == 429:
                last = "429"
                time.sleep(5 * (i + 1))
                continue
            d = r.json()
            return d, None
        except Exception as e:                                        # noqa: BLE001
            last = "%s: %s" % (type(e).__name__, e)
            if "Timeout" in last or "Connection" in last:
                time.sleep(4 * (i + 1))
                continue
            return None, last
    return None, last


_MARKER = re.compile(r"(?m)^\s*I\s?M\s?G\s?0*\d{1,3}\s*$")


def strip_marker(md):
    """Drop the big IMGnnn page tag we print at the top of every PDF page."""
    md = _MARKER.sub("", md or "")
    return ocr_lib._clean_md(md)


def page_text(page):
    parts = []
    for el in page or []:
        c = (el or {}).get("content")
        if c:
            parts.append(c)
    return "\n".join(parts).strip()


def store(rec):
    with _lock:
        with open(JSONL, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def run_batch(batch, idx, key, out_records, depth=0):
    work = os.path.join(WORKROOT, "b%03d" % idx)
    ok, pdf = build_pdf(batch, work)
    if not ok:
        for acct, p in batch:
            out_records.append({"path": os.path.relpath(p, ROOT),
                                "account": acct, "md_len": 0,
                                "note": "pdflatex failed"})
        with _lock:
            _stats["pdf_fail"] += len(batch)
            print("batch %d: pdflatex FAILED (%d images)" % (idx, len(batch)))
        return
    d, err = ask_pdf(pdf, key)
    if d is None:
        for acct, p in batch:
            out_records.append({"path": os.path.relpath(p, ROOT),
                                "account": acct, "md_len": 0,
                                "note": "api error %s" % err})
        with _lock:
            _stats["pdf_fail"] += len(batch)
            print("batch %d: api error %s" % (idx, err))
        return
    pages = d.get("layout_details") or []
    if len(pages) != len(batch):
        # page mapping unreliable -> fall back to one image per PDF
        print("batch %d: page mismatch %d vs %d, retry one by one"
              % (idx, len(pages), len(batch)))
        for j, (acct, p) in enumerate(batch):
            run_batch([(acct, p)], idx * 1000 + j, key, out_records,
                      depth=depth + 1)
        return
    retry = []
    for (acct, p), page in zip(batch, pages):
        md = strip_marker(page_text(page))
        rel = os.path.relpath(p, ROOT)
        if not md and depth == 0:
            retry.append((acct, p))          # give it a solo page later
            continue
        rec = {"path": rel, "account": acct, "size": os.path.getsize(p),
               "md_len": len(md)}
        if md:
            cp = cache_path(acct, p)
            os.makedirs(os.path.dirname(cp), exist_ok=True)
            with open(cp, "w", encoding="utf-8") as f:
                f.write(md)
            rec["md"] = md[:2000]
            rec["math"], rec["score"], rec["hits"] = ocr_lib.judge(md)
            with _lock:
                _stats["ok"] += 1
        else:
            rec["math"] = None
            rec["hits"] = []
            with _lock:
                _stats["empty"] += 1
        out_records.append(rec)
    with _lock:
        print("batch %d: pages=%d usage=%s text=%d retry=%d"
              % (idx, len(pages), (d.get("usage") or {}).get("total_tokens"),
                 len(pages) - len(retry), len(retry)))
    for j, (acct, p) in enumerate(retry):
        run_batch([(acct, p)], idx * 1000 + j, key, out_records,
                  depth=depth + 1)


def main():
    args = sys.argv[1:]
    batch_size = 20
    only = None
    lst = None
    workers = 2
    force = False
    for i, a in enumerate(args):
        if a == "--batch":
            batch_size = int(args[i + 1])
        elif a == "--only":
            only = set(args[i + 1].split(","))
        elif a == "--list":
            lst = args[i + 1]
        elif a == "--workers":
            workers = int(args[i + 1])
        elif a == "--force":
            force = True

    if not os.path.isfile(PDFLATEX):
        print("ERROR pdflatex not found: %s" % PDFLATEX)
        return
    os.makedirs(CACHE, exist_ok=True)
    os.makedirs(WORKROOT, exist_ok=True)
    key = ocr_lib.api_key()
    items = read_list(lst) if lst else collect(only, force)
    items = [(a, p) for a, p in items if os.path.isfile(p)]
    print("images to try: %d (batch=%d workers=%d)"
          % (len(items), batch_size, workers))
    if not items:
        print("nothing to do")
        return

    batches = [items[i:i + batch_size]
               for i in range(0, len(items), batch_size)]
    out_records = []
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(run_batch, b, i + 1, key, out_records)
                for i, b in enumerate(batches)]
        for _ in as_completed(futs):
            pass
    out_records.sort(key=lambda r: r["path"])

    done = [r for r in out_records if r.get("md_len")]
    empty = [r for r in out_records if not r.get("md_len")]
    lines = ["pdf_ocr report: tried=%d text=%d empty=%d  (%.0fs)"
             % (len(out_records), len(done), len(empty), time.time() - t0), ""]
    lines.append("--- TEXT FOUND ---")
    for r in done:
        flat = " / ".join((r.get("md") or "").split())[:160]
        lines.append("%s  math=%s hits=%s  %s"
                     % (r["path"], r.get("math"), r.get("hits"), flat))
    lines.append("")
    lines.append("--- STILL EMPTY (pure picture, judge by eye) ---")
    for r in empty:
        lines.append("%s  %d B  %s" % (r["path"], r.get("size", 0),
                                       r.get("note", "")))
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(EMPTY, "w", encoding="utf-8") as f:
        f.write("\n".join(r["path"] for r in empty) + "\n")
    print("pdf_ocr done: text=%d empty=%d stats=%s"
          % (len(done), len(empty), _stats))


if __name__ == "__main__":
    main()
