# -*- coding: utf-8 -*-
"""稳健下载 Schweitzer PDF：加重试、UA、分块写入、校验 PDF 头。"""
import urllib.request, os, time, shutil
from pathlib import Path

BASE = "https://www.math.u-szeged.hu/~mmaroti/schweitzer/"
OUT = str(Path(__file__).resolve().parent / "原始资料")
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

prob_hun = [2024,2023,2022,2021,2020,2019,2018,2017,2016,2015,2014,2013,2012,
            2011,2010,2009,2008,2007,2006,2005,2004,2003,2002,2001,2000,
            1999,1998,1997,1995,1987]
sol_hun  = [2023,2022,2021,2020,2019,2018,2017,2016,2015,2014,2013,2012,2011,2010,2009]
eng      = [2022,2020,2019,2018,2017,2016,2015,2014,2013,2012,2010,2009,
            2008,2007,2004,2003,2002,2001,2000]

files = ([f"schweitzer-{y}.pdf" for y in prob_hun]
         + [f"schweitzer-{y}-meg.pdf" for y in sol_hun]
         + [f"schweitzer-{y}-eng.pdf" for y in eng])

def fetch(url, dst, tries=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r, open(dst, "wb") as f:
                shutil.copyfileobj(r, f)
            if os.path.getsize(dst) > 1000 and open(dst, "rb").read(4) == b"%PDF":
                return True
            os.remove(dst)
        except Exception as e:
            if os.path.exists(dst):
                try: os.remove(dst)
                except: pass
            time.sleep(1.5)
    return False

for f in files:
    year = f.split("-")[1].split(".")[0]
    kind = "英文试题" if "-eng." in f else "原文题解" if "-meg." in f else "原文试题"
    dst = os.path.join(OUT, f"{year}-{kind}.pdf")
    if os.path.exists(dst) and os.path.getsize(dst) > 1000 and open(dst,"rb").read(4)==b"%PDF":
        print("skip", f); continue
    if os.path.exists(dst):
        try: os.remove(dst)
        except: pass
    ok = fetch(BASE + f, dst)
    print(("ok  " if ok else "FAIL"), f, os.path.getsize(dst) if os.path.exists(dst) else 0)
print("done")
