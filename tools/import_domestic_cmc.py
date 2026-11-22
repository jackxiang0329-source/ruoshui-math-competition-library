#!/usr/bin/env python3
"""Unpack the two national undergraduate math contest archives, safely and reproducibly.

This is a file-integrity import, NOT a claim that the papers or solutions are authentic.
Original ZIPs stay in archives/. All unpacked files are indexed with SHA-256 checksums.
"""
from __future__ import annotations

import hashlib
import json
import re
import stat
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
CONTEST = ROOT / "competitions/全国大学生数学竞赛/历届真题"
AUDIT = ROOT / "datasets/qc/undergraduate/domestic-cmc-archives"
SOURCES = (
    ("数学组", "archives/大学竞赛/全国大学生竞赛_数学组_2009-2026.zip"),
    ("非数学组", "archives/大学竞赛/全国大学生竞赛_非数学组_2009-2026.zip"),
)
MAX_FILES_PER_ZIP = 12000
MAX_TOTAL_UNCOMPRESSED = 512 * 1024 * 1024
MAX_SINGLE_FILE = 100 * 1024 * 1024
SKIP_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
SKIP_DIRS = {"__MACOSX", ".git", "__pycache__"}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def member_name(info: zipfile.ZipInfo) -> str:
    name = info.filename
    # Legacy Chinese ZIP names often use GBK with the UTF-8 flag unset.
    if not (info.flag_bits & 0x800):
        try:
            candidate = name.encode("cp437").decode("gb18030")
            if re.search(r"[\u3400-\u9fff]", candidate) and not re.search(r"[\u3400-\u9fff]", name):
                name = candidate
        except (UnicodeError, ValueError):
            pass
    return name.replace("\\", "/")


def safe_relative(name: str) -> Path | None:
    if name.startswith("/") or re.match(r"^[a-zA-Z]:", name) or "\x00" in name:
        raise ValueError(f"Unsafe absolute/NUL member path: {name!r}")
    parts = []
    for part in name.split("/"):
        if not part or part == ".":
            continue
        if part == ".." or ":" in part or any(ord(char) < 32 for char in part):
            raise ValueError(f"Unsafe member path: {name!r}")
        parts.append(part)
    if not parts or any(p in SKIP_DIRS for p in parts) or parts[-1] in SKIP_NAMES:
        return None
    if len(parts) > 20 or len(name) > 800:
        raise ValueError(f"Overly deep/long archive path: {name!r}")
    return Path(*parts)


def import_one(label: str, archive_path: str) -> dict:
    source = ROOT / archive_path
    if not source.is_file() or not zipfile.is_zipfile(source):
        raise RuntimeError(f"Missing or invalid ZIP: {archive_path}")
    source_bytes = source.read_bytes()
    base = CONTEST / label
    entries = []
    duplicate_count = 0
    total_size = 0
    seen = {}
    with zipfile.ZipFile(source) as archive:
        members = archive.infolist()
        if len(members) > MAX_FILES_PER_ZIP:
            raise RuntimeError(f"Too many ZIP members in {archive_path}")
        # Verify compressed CRCs before adding anything to the Git tree.
        corrupt = archive.testzip()
        if corrupt is not None:
            raise RuntimeError(f"ZIP CRC failed: {archive_path}: {corrupt}")
        for info in members:
            name = member_name(info)
            relative = safe_relative(name)
            if info.is_dir() or relative is None:
                continue
            mode = (info.external_attr >> 16) & 0xFFFF
            if stat.S_ISLNK(mode):
                raise RuntimeError(f"ZIP symlink not allowed: {name}")
            if info.flag_bits & 1:
                raise RuntimeError(f"Encrypted ZIP member is unsupported: {name}")
            if info.file_size > MAX_SINGLE_FILE:
                raise RuntimeError(f"Oversized ZIP member: {name}")
            total_size += info.file_size
            if total_size > MAX_TOTAL_UNCOMPRESSED:
                raise RuntimeError(f"ZIP expansion exceeds limit: {archive_path}")
            data = archive.read(info)
            sha = digest(data)
            dest = base / relative
            rel_repo = dest.relative_to(ROOT).as_posix()
            if rel_repo in seen:
                if seen[rel_repo] != sha:
                    raise RuntimeError(f"Archive has conflicting duplicate paths: {rel_repo}")
                duplicate_count += 1
                continue
            seen[rel_repo] = sha
            if dest.is_symlink() or any(parent.is_symlink() for parent in dest.parents if parent != ROOT):
                raise RuntimeError(f"Symlink in destination path: {rel_repo}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists():
                if digest(dest.read_bytes()) != sha:
                    raise RuntimeError(f"Existing file differs; refusing overwrite: {rel_repo}")
                action = "already_present"
            else:
                dest.write_bytes(data)
                action = "extracted"
            entries.append({
                "archive_member": name,
                "repository_path": rel_repo,
                "bytes": len(data),
                "sha256": sha,
                "action": action,
            })
    if not entries:
        raise RuntimeError(f"No extractable files in: {archive_path}")
    return {
        "group": label,
        "archive": archive_path,
        "archive_bytes": len(source_bytes),
        "archive_sha256": digest(source_bytes),
        "files": len(entries),
        "duplicate_members": duplicate_count,
        "uncompressed_bytes": sum(e["bytes"] for e in entries),
        "entries": sorted(entries, key=lambda e: e["repository_path"]),
    }


def main() -> None:
    results = [import_one(label, path) for label, path in SOURCES]
    AUDIT.mkdir(parents=True, exist_ok=True)
    manifest = {
        "project": "全国大学生数学竞赛—历届真题 ZIP 解压归档",
        "qc_status": "文件 CRC/SHA-256 已校验；试卷真伪、年份覆盖及解答正确性尚待人工核验",
        "archive_year_range_is_filename_only": True,
        "sources": results,
    }
    (AUDIT / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for item in results:
        label = item["group"]
        lines = [
            f"# 全国大学生数学竞赛历届真题 — {label}",
            "",
            f"原始压缩包：`{item['archive']}`",
            "",
            f"- 解压纳入文件：{item['files']} 个",
            f"- 压缩包 SHA-256：`{item['archive_sha256']}`",
            "- 来源压缩包名称标注 2009–2026，但**不代表逐年完整或已经认证**。",
            "- 文件完整性已经检查；试卷来源、题目与答案的真实性和数学正确性仍待质检。",
            "- 逐文件来源及 SHA-256：`datasets/qc/undergraduate/domestic-cmc-archives/manifest.json`。",
            "",
            "## 已归档文件",
            "",
        ]
        for entry in item["entries"]:
            relative = Path(entry["repository_path"]).relative_to("competitions/全国大学生数学竞赛/历届真题", label).as_posix()
            lines.append(f"- `{relative}`")
        (CONTEST / label / "INDEX-IMPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    summary = {
        "groups": len(results),
        "file_count": sum(r["files"] for r in results),
        "uncompressed_bytes": sum(r["uncompressed_bytes"] for r in results),
        "duplicates_within_archives": sum(r["duplicate_members"] for r in results),
    }
    (AUDIT / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
