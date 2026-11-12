#!/usr/bin/env python3
"""Verify compiled question-book PDF text, not only its TeX sources."""
from __future__ import annotations
import shutil
import subprocess
import sys
from pathlib import Path

pdf = Path(sys.argv[1] if len(sys.argv) > 1 else 'main-questions.pdf')
if not pdf.exists():
    raise SystemExit(f'PDF not generated: {pdf}')
if shutil.which('pdftotext') is None:
    raise SystemExit('poppler-utils/pdftotext missing')
result = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'],
                        capture_output=True, check=True)
body = result.stdout.decode('utf-8')
if len(body) < 4000:
    raise SystemExit(f'PDF text extraction incomplete ({len(body)} characters)')
required = ['全国高中数学联赛', '历年试题汇编', '前言', '1981', '2026']
missing = [x for x in required if x not in body]
if missing:
    raise SystemExit(f'PDF front matter/year markers missing: {missing!r}')
for token in ('�', '锟斤拷', 'ï¿½', '□□□', '初始整理版', '整册排版终审',
              '整册PDF终校', '暂未录入', '待终审', '待高清终校',
              '本轮未重新取得', '已核对的填空题', '非原图复刻'):
    if token in body:
        raise SystemExit(f'PDF still includes garbling or editorial text: {token!r}')
print(f'PDF PUBLICATION PASS: {pdf}, {len(body)} extracted characters')
