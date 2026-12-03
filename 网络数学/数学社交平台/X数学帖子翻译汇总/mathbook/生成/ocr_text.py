# -*- coding: utf-8 -*-
"""读取按账号合订的 OCR 文本，兼容既有散件；不修改来源编号。"""
import hashlib
import json
import os
from functools import lru_cache


@lru_cache(maxsize=32)
def _load_pack(path):
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        pack = json.load(f)
    if pack.get("format") != 1 or pack.get("account") != os.path.basename(path)[:-5] or not isinstance(pack.get("entries"), dict):
        raise ValueError("无效 OCR 合订数据: " + path)
    return pack["entries"]


def read_ocr_text(root, acct, name, errors="strict"):
    """缺失返回 None；散件优先；合订内容验证 Git blob 后按原读取规则转换换行。"""
    filename = name + ".md"
    path = os.path.join(root, acct, filename)
    if os.path.isfile(path):
        with open(path, encoding="utf-8", errors=errors) as f:
            return f.read()
    entries = _load_pack(os.path.join(root, acct + ".json"))
    if entries is None or filename not in entries:
        return None
    item = entries[filename]
    raw = item["text"].encode("utf-8")
    digest = hashlib.sha1(("blob %d\0" % len(raw)).encode("ascii") + raw).hexdigest()
    if digest != item["git_blob"]:
        raise ValueError("OCR 合订正文校验失败: " + acct + "/" + filename)
    return item["text"].replace("\r\n", "\n").replace("\r", "\n")
