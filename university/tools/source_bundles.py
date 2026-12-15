# -*- coding: utf-8 -*-
"""检索、逐字节校验、恢复竞赛原始文本资料包。默认仅校验，不写入文件。"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]

def git_blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

def load(project):
    seen = {}
    bundles = sorted((ROOT / "competitions").rglob("sources-*.json"))
    bundles = [p for p in bundles if not project or project.casefold() in str(p.relative_to(ROOT)).casefold()]
    if not bundles:
        raise SystemExit("没有匹配的资料包")
    for bundle in bundles:
        obj = json.loads(bundle.read_text(encoding="utf-8"))
        if obj.get("format") != "git-source-bundle-v1":
            raise ValueError(f"未知格式: {bundle}")
        for item in obj["files"]:
            rel = PurePosixPath(item["path"])
            if rel.is_absolute() or ".." in rel.parts or "\\" in item["path"] or not rel.parts or rel.parts[0] != "competitions" or any(":" in p for p in rel.parts):
                raise ValueError(f"非法原路径: {rel}")
            if rel in seen:
                raise ValueError(f"重复原路径: {rel}")
            data = item["text"].encode("utf-8")
            if len(data) != item["bytes"] or git_blob_sha(data) != item["sha"]:
                raise ValueError(f"校验失败: {rel}")
            seen[rel] = data
    return bundles, seen

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", help="赛事路径关键字，如 IMC、Putnam、Kyiv、Schweitzer")
    parser.add_argument("--list", action="store_true", help="列出原文件路径")
    parser.add_argument("--match", default="", help="仅列出或恢复匹配的原文件路径")
    parser.add_argument("--restore", type=Path, help="恢复到指定目录（不覆盖不同内容）")
    args = parser.parse_args()
    bundles, seen = load(args.project)
    chosen = {rel: data for rel, data in seen.items() if args.match.casefold() in str(rel).casefold()}
    if not chosen:
        raise SystemExit("无匹配原文件")
    if args.list:
        for rel in chosen:
            print(rel)
    if args.restore:
        dest = args.restore.resolve()
        targets = []
        for rel, data in chosen.items():
            path = dest.joinpath(*rel.parts)
            if path.resolve().is_relative_to(dest) is False:
                raise ValueError(f"恢复路径越界: {path}")
            if path.exists() and (not path.is_file() or path.read_bytes() != data):
                raise FileExistsError(f"拒绝覆盖不同内容: {path}")
            targets.append((path, data))
        for path, data in targets:
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                path.write_bytes(data)
    print(f"校验通过: {len(bundles)} 份资料包，{len(seen)} 份原文，匹配 {len(chosen)} 份")

if __name__ == "__main__":
    main()
