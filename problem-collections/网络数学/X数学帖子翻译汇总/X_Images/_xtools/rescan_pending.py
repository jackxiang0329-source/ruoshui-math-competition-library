# -*- coding: utf-8 -*-
"""Re-scan images whose first GLM-OCR pass returned no text.

Root cause found 2026-09-20: for these files the API answers HTTP 200 but with
zero usage and nothing but an image placeholder. Re-encoding the very same
picture to PNG (or a fresh JPEG) makes the model read it correctly, i.e. the
failure is a payload/metadata issue, not "no text in the image".

Strategy per image (stops at the first variant that yields text):
    v1  ffmpeg -> PNG, long edge capped at 2400
    v2  ffmpeg -> PNG scaled 2x (only for small images)
    v3  ffmpeg -> fresh JPEG, -q:v 2
Anything still empty is written to _rescan_empty.txt and is NOT cached, so the
offline judge never sees a bogus "non-math" verdict for it.

Usage
    python rescan_pending.py                  # all pending images
    python rescan_pending.py --workers 3
    python rescan_pending.py --only BuzzFrenzyTV,USDescartes
    python rescan_pending.py --force          # also retry images with a cache
"""
import json
import os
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
TMP = os.path.join(TOOLS, "_rescan_tmp")
JSONL = os.path.join(TOOLS, "_rescan.jsonl")
REPORT = os.path.join(TOOLS, "_rescan.txt")
EMPTY = os.path.join(TOOLS, "_rescan_empty.txt")

IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"}
SKIP_TOP = {"_xtools", "videos"}

FFMPEG = (r"C:\Users\zyx12\AppData\Local\Microsoft\WinGet\Packages"
          r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
          r"\ffmpeg-9.0.1-full_build\bin\ffmpeg.exe")

_lock = threading.Lock()
_done = [0]
_ok = [0]
_empty = [0]
_total = [0]
_start = [0.0]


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


def cache_path(acct, path):
    return os.path.join(CACHE, acct,
                        os.path.splitext(os.path.basename(path))[0] + ".md")


def ff_convert(src, dst, extra=None):
    args = [FFMPEG, "-y", "-i", src]
    if extra:
        args += extra
    args.append(dst)
    r = subprocess.run(args, stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL)
    return r.returncode == 0 and os.path.isfile(dst)


def request_once(path, key, timeout=120):
    """Return (md_or_None, note)."""
    payload = {"model": ocr_lib.MODEL, "file": ocr_lib.data_uri(path)}
    r = requests.post(ocr_lib.URL, json=payload,
                      headers={"Authorization": "Bearer " + key},
                      timeout=timeout)
    if r.status_code == 429:
        return None, "429"
    try:
        data = r.json()
    except ValueError:
        return None, "HTTP %s non-json" % r.status_code
    md = ocr_lib.extract_md(data)
    if md:
        return md, "status=%s usage=%s" % (r.status_code,
                                           (data.get("usage") or {}).get(
                                               "total_tokens"))
    return None, "status=%s empty usage=%s" % (
        r.status_code, (data.get("usage") or {}).get("total_tokens"))


def request_retry(path, key, tries=3):
    last = ""
    for i in range(tries):
        try:
            md, note = request_once(path, key)
        except Exception as e:                                        # noqa: BLE001
            md, note = None, "%s: %s" % (type(e).__name__, e)
        if md:
            return md, note
        last = note
        if "429" in note or "Timeout" in note or "Connection" in note:
            time.sleep(4 * (i + 1))
            continue
        break
    return None, last


def variants(src, stem):
    """Yield (name, path) candidates in priority order."""
    out = []
    v1 = os.path.join(TMP, stem + "_v1.png")
    if ff_convert(src, v1, ["-vf", "scale='min(2400,iw)':-2"]):
        out.append(("png", v1))
    v3 = os.path.join(TMP, stem + "_v3.jpg")
    if ff_convert(src, v3, ["-q:v", "2"]):
        out.append(("jpg_q2", v3))
    v2 = os.path.join(TMP, stem + "_v2.png")
    if ff_convert(src, v2, ["-vf", "scale=iw*2:ih*2"]):
        out.append(("png_x2", v2))
    return out


def process(item, key):
    acct, path = item
    rel = os.path.relpath(path, ROOT)
    stem = "%s_%s" % (acct.replace(os.sep, "_"),
                      os.path.splitext(os.path.basename(path))[0])
    rec = {"path": rel, "account": acct, "size": os.path.getsize(path)}
    md = None
    used = None
    try:
        for name, vp in variants(path, stem):
            md, note = request_retry(vp, key)
            rec.setdefault("tries", []).append({"variant": name, "note": note})
            if md:
                used = name
                break
    except Exception as e:                                            # noqa: BLE001
        rec["exc"] = "%s: %s" % (type(e).__name__, e)
    finally:
        for f in os.listdir(TMP) if os.path.isdir(TMP) else []:
            if f.startswith(stem):
                try:
                    os.remove(os.path.join(TMP, f))
                except OSError:
                    pass

    rec["variant"] = used
    if md:
        cp = cache_path(acct, path)
        os.makedirs(os.path.dirname(cp), exist_ok=True)
        with open(cp, "w", encoding="utf-8") as f:
            f.write(md)
        rec["md_len"] = len(md)
        rec["md"] = md[:2000]
        rec["math"], rec["score"], rec["hits"] = ocr_lib.judge(md)
    else:
        rec["md_len"] = 0
        rec["math"] = None
        rec["hits"] = []

    with _lock:
        with open(JSONL, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        _done[0] += 1
        if md:
            _ok[0] += 1
        else:
            _empty[0] += 1
        el = time.time() - _start[0]
        rate = _done[0] / el if el > 0 else 0
        eta = (_total[0] - _done[0]) / rate if rate > 0 else 0
        with open(os.path.join(TOOLS, "_rescan_progress.txt"), "w",
                  encoding="utf-8") as f:
            f.write("done=%d/%d ok=%d empty=%d rate=%.2f/s eta=%.0fs "
                    "last=%s var=%s\n"
                    % (_done[0], _total[0], _ok[0], _empty[0], rate, eta,
                       rel, used))
        if _done[0] % 10 == 0:
            print("done %d/%d ok=%d empty=%d" % (_done[0], _total[0],
                                                 _ok[0], _empty[0]))
    return rec


def main():
    args = sys.argv[1:]
    workers = 3
    only = None
    force = False
    limit = 0
    for i, a in enumerate(args):
        if a == "--workers":
            workers = int(args[i + 1])
        elif a == "--only":
            only = set(args[i + 1].split(","))
        elif a == "--force":
            force = True
        elif a == "--limit":
            limit = int(args[i + 1])

    if not os.path.isfile(FFMPEG):
        print("ERROR ffmpeg not found: %s" % FFMPEG)
        return
    os.makedirs(CACHE, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    key = ocr_lib.api_key()
    items = collect(only, force)
    if limit:
        items = items[:limit]
    _total[0] = len(items)
    _start[0] = time.time()
    print("pending=%d workers=%d" % (len(items), workers))
    if not items:
        print("nothing to do")
        return
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(process, it, key) for it in items]
        recs = [fu.result() for fu in as_completed(futs)]
    recs.sort(key=lambda r: r["path"])

    empty = [r for r in recs if r["md_len"] == 0]
    lines = ["rescan report: total=%d recovered=%d still_empty=%d"
             % (len(recs), len(recs) - len(empty), len(empty)), ""]
    lines.append("--- recovered (variant -> md) ---")
    for r in recs:
        if r["md_len"]:
            flat = " / ".join((r.get("md") or "").split())[:150]
            lines.append("%s  [%s] math=%s hits=%s  %s"
                         % (r["path"], r["variant"], r["math"], r["hits"], flat))
    lines.append("")
    lines.append("--- STILL EMPTY (needs manual look) ---")
    for r in empty:
        lines.append("%s  %d B  tries=%s"
                     % (r["path"], r["size"], r.get("tries")))
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(EMPTY, "w", encoding="utf-8") as f:
        f.write("\n".join(r["path"] for r in empty) + "\n")
    print("rescan done: recovered=%d still_empty=%d"
          % (len(recs) - len(empty), len(empty)))
    try:
        shutil.rmtree(TMP)
    except OSError:
        pass


if __name__ == "__main__":
    main()
