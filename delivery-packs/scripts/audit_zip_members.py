#!/usr/bin/env python3
"""Read-only archive-member and classification evidence audit.

This tool checks ZIP structure and filenames, not mathematical correctness.
It never extracts files. Optional --verify-crc reads each member for CRC.
"""
import argparse
import csv
import json
import pathlib
import re
import sys
import zipfile
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
PREFIXES = ("GPT翻译汇总/", "非数学资料/")
SOURCE_EXTENSIONS = {".tex", ".md", ".txt", ".bib", ".cls", ".sty", ".py"}
DELIVERABLE_EXTENSIONS = {".pdf", ".tex", ".md", ".docx"}

def archive_category(rel):
    pieces = rel.split("/")
    if len(pieces) >= 4 and pieces[0] == "GPT翻译汇总":
        return pieces[1], pieces[2]
    return ("非数学资料", pieces[1] if len(pieces) > 1 else "未细分")

def audit(path, do_crc):
    relative = path.relative_to(ROOT).as_posix()
    group, subcategory = archive_category(relative)
    review = []
    data = {
        "path": relative, "category": group, "subcategory": subcategory,
        "zip_bytes": path.stat().st_size, "files": 0, "uncompressed_bytes": 0,
        "extensions": {}, "roots": [], "members": [], "crc_checked": bool(do_crc),
        "crc_ok": None,
    }
    try:
        with zipfile.ZipFile(path) as zf:
            infos = [m for m in zf.infolist() if not m.is_dir()]
            seen = {}
            extensions = Counter()
            root_names = Counter()
            if not infos:
                review.append(("error", "empty_archive", "ZIP 无普通文件"))
            for member in infos:
                name = member.filename.replace("\\", "/")
                norm = pathlib.PurePosixPath(name)
                key = norm.as_posix().casefold()
                if not name or name.startswith("/") or re.match(r"^[a-zA-Z]:", name) or ".." in norm.parts or any(ord(c) < 32 for c in name):
                    review.append(("error", "unsafe_member_path", name[:250]))
                if key in seen:
                    review.append(("error", "duplicate_member_path", f"{seen[key]} <=> {name}"[:250]))
                else:
                    seen[key] = name
                if member.flag_bits & 1:
                    review.append(("review", "encrypted_member", name[:250]))
                if (member.external_attr >> 16) & 0o170000 == 0o120000:
                    review.append(("review", "symlink_member", name[:250]))
                if member.file_size > 50 * 1024 * 1024 and member.file_size / max(member.compress_size, 1) > 500:
                    review.append(("review", "extreme_compression_ratio", name[:250]))
                extension = norm.suffix.lower() or "<none>"
                extensions[extension] += 1
                root_names[name.split("/")[0]] += 1
                data["members"].append({
                    "name": name,
                    "bytes": member.file_size,
                    "compressed_bytes": member.compress_size,
                    "crc32": f"{member.CRC:08x}",
                })
                data["uncompressed_bytes"] += member.file_size
            data["files"] = len(infos)
            data["extensions"] = dict(sorted(extensions.items()))
            data["roots"] = [name for name, _ in root_names.most_common(20)]
            if data["uncompressed_bytes"] > 2 * 1024 ** 3:
                review.append(("review", "very_large_uncompressed_total", str(data["uncompressed_bytes"])))
            if not any(ext in extensions for ext in SOURCE_EXTENSIONS | DELIVERABLE_EXTENSIONS):
                review.append(("review", "no_obvious_document_source", "无 PDF、TeX、Markdown 等典型数学资料扩展名；需人工查内容"))
            if group.startswith("01_") and subcategory == "中学竞赛":
                evidence = [m["name"] for m in data["members"] if re.search(r"(?i)(?:STEP[ _-]?[23]|Putnam|\bIMC\b|考研真题)", m["name"])]
                if evidence:
                    review.append(("review", "competition_level_evidence", evidence[0][:250]))
            if group.startswith("GPT翻译汇总") or relative.startswith("GPT翻译汇总/"):
                evidence = [m["name"] for m in data["members"] if re.search(r"(?i)(?:RAG生产实战|图解AI智能体|高级后端与通信架构)", m["name"])]
                if evidence:
                    review.append(("review", "computer_material_inside_math_archive", evidence[0][:250]))
            if do_crc and not any(issue[1] == "encrypted_member" for issue in review):
                bad = zf.testzip()
                data["crc_ok"] = bad is None
                if bad is not None:
                    review.append(("error", "crc_failed", bad[:250]))
            elif do_crc:
                review.append(("review", "crc_skipped_encryption", "加密文件无法在无密码情况下验 CRC"))
    except (zipfile.BadZipFile, ValueError, OSError, RuntimeError, EOFError, NotImplementedError) as error:
        review.append(("error", "unreadable_zip", str(error)[:250]))
    data["review"] = [{"severity": sev, "rule": rule, "detail": detail} for sev, rule, detail in review]
    return data

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-output", type=pathlib.Path, default=ROOT / "reports/zip_member_audit.json")
    parser.add_argument("--tsv-output", type=pathlib.Path, default=ROOT / "reports/zip_member_review.tsv")
    parser.add_argument("--verify-crc", action="store_true")
    parser.add_argument("--fail-on-structural-errors", action="store_true")
    args = parser.parse_args()
    archives = sorted(f for f in ROOT.rglob("*.zip")
                      if f.relative_to(ROOT).as_posix().startswith(PREFIXES))
    results = [audit(path, args.verify_crc) for path in archives]
    flags = [(data["path"], item) for data in results for item in data["review"]]
    args.json_output.parent.mkdir(parents=True, exist_ok=True)
    args.tsv_output.parent.mkdir(parents=True, exist_ok=True)
    args.json_output.write_text(json.dumps({
        "schema": 1, "status": "metadata_audit_not_mathematical_qc",
        "archive_count": len(results),
        "member_count": sum(x["files"] for x in results),
        "crc_enabled": args.verify_crc,
        "archives": results,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with args.tsv_output.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh, delimiter="\t")
        writer.writerow(["ZIP路径", "级别", "风险代码", "详情"])
        for path, item in flags:
            writer.writerow([path, item["severity"], item["rule"], item["detail"]])
    # Report exact failing paths in CI logs as well as the detailed artifacts.
    # repr() keeps control characters and malformed member names on one line.
    for path, item in flags:
        if item["severity"] == "error":
            print(f"ZIP structural error: {path!r} [{item['rule']}] {item['detail']!r}", file=sys.stderr)
    severe = sum(x["severity"] == "error" for _, x in flags)
    print(f"ZIP archives={len(results)} members={sum(x['files'] for x in results)} review_flags={len(flags)} structural_errors={severe}")
    return int(args.fail_on_structural_errors and severe > 0)

if __name__ == "__main__":
    sys.exit(main())
