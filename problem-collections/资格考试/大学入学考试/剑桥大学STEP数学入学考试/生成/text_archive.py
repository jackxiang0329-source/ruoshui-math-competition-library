# -*- coding: utf-8 -*-
"""STEP 年度提取文本归档：保留原文与 Git blob 校验值；单进程顺序写入。"""
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path

def archive_path(directory, name):
    if Path(name).name != name or not name.endswith(("-版式.txt", "-上下标.txt")):
        raise ValueError("非法提取文件名：" + name)
    year = re.match(r"^(\d{4})_", name)
    return Path(directory) / ("提取文本-" + (year.group(1) if year else "通用") + ".json")

def record(text):
    data = text.encode("utf-8")
    return {"git_blob_sha1": hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest(),
            "utf8_bytes": len(data), "text": text}

def load(path):
    if not path.exists():
        return {"schema": 1, "records": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != 1 or not isinstance(data.get("records"), dict):
        raise ValueError("不支持的归档格式：" + str(path))
    for name, versions in data["records"].items():
        if archive_path(path.parent, name) != path or not versions:
            raise ValueError("归档索引异常：" + name)
        for item in versions:
            if record(item["text"]) != item:
                raise ValueError("归档校验失败：" + name)
    return data

def read_text(directory, name):
    """优先读取原始版本，兼容尚未迁移的散件。不存在返回 None。"""
    path = archive_path(directory, name)
    versions = load(path)["records"].get(name)
    if versions:
        return versions[0]["text"]
    loose = Path(directory) / name
    return loose.read_bytes().decode("utf-8") if loose.exists() else None

def save_text(directory, name, text):
    """保留历史版本，新增不同提取结果，不创建散件。请勿并发运行提取脚本。"""
    path = archive_path(directory, name)
    data = load(path)
    versions = data["records"].setdefault(name, [])
    loose = Path(directory) / name
    if loose.exists():
        original = record(loose.read_bytes().decode("utf-8"))
        if not versions:
            versions.append(original)
        elif original not in versions:
            raise ValueError("散件与归档历史不一致：" + name)
    item = record(text)
    if item not in versions:
        versions.append(item)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".step-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
            f.write("\n")
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return path
