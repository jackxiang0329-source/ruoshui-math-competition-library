# -*- coding: utf-8 -*-
"""提取指定年份 PDF；集中追加版本记录，不覆盖历史原文或生成年度散件。"""
import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "原始资料"
OUT = ROOT / "重新提取文本.json"
KINDS = ("原文试题", "原文题解", "英文试题")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def clean(text):
    return "".join(c for c in text if c in "\n\t" or ord(c) >= 32)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("year", type=int)
    args = parser.parse_args()
    if not 1000 <= args.year <= 9999:
        parser.error("年份必须为四位数")
    import pypdf
    import io
    data = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"format": 1, "entries": {}}
    if data.get("format") != 1 or not isinstance(data.get("entries"), dict):
        raise ValueError("无法识别已有合订数据格式")
    count = 0
    for kind in KINDS:
        src = ROOT / f"{args.year}-{kind}.pdf"
        if not src.is_file():
            continue
        raw = src.read_bytes()
        reader = pypdf.PdfReader(io.BytesIO(raw))
        text = clean("\n\n".join(p.extract_text() or "" for p in reader.pages))
        pdf_hash, text_hash = digest(raw), digest(text.encode("utf-8"))
        key = f"{src.stem}:{pdf_hash}:{text_hash}"
        record = {"source": src.name, "pdf_sha256": pdf_hash, "text_sha256": text_hash,
                  "pages": len(reader.pages), "content": text}
        old = data["entries"].get(key)
        if old is not None and old != record:
            raise ValueError(f"版本记录冲突：{key}")
        if old is None:
            data["entries"][key] = record
            count += 1
        print(src.name, "pages", len(reader.pages), "chars", len(text))
    if not count:
        print("无新增版本；既有文件不变")
        return
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=ROOT, delete=False) as handle:
            temp = Path(handle.name)
            json.dump(data, handle, ensure_ascii=False, indent=2, sort_keys=True)
            handle.write("\n")
        os.replace(temp, OUT)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()
    print("新增版本", count, "->", OUT)


if __name__ == "__main__":
    main()
