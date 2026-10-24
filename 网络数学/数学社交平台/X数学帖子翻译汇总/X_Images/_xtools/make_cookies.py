# -*- coding: utf-8 -*-
"""把浏览器导出的 cookie 转成 gallery-dl 用的 Netscape cookies.txt。

支持四种输入（自动识别）：
  1) Netscape 格式（Tab 分隔，7 列）——过滤出 x.com / twitter.com 域；
  2) JSON 数组——每项含 name/value/domain/path，过期时间字段可为
     `expires`(ISO 字符串或毫秒数) / `expirationDate`(秒，浮点) / `expiry`；
  3) 浏览器插件导出的 Tab 分隔表格（≥8 列），列序为
     name, value, domain, path, expires, size, httpOnly, secure,
     sameSite, ...；勾选列用 `✓` 表示；
  4) 纯文本 `name=value` 每行一条（最少给 auth_token 与 ct0 即可）。

用法：
    python make_cookies.py <输入文件> [输出路径，默认 ./cookies.txt]

本脚本只在日志里输出 cookie 的「名字 + 长度」，不写值。
"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                                  # noqa: BLE001
    pass

TOOLS = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = os.path.join(TOOLS, "cookies.txt")

WANT_DOMAINS = (".x.com", "x.com", ".twitter.com", "twitter.com")
REQUIRED = ("auth_token", "ct0")


def norm_expiry(val):
    """把各种写法的过期时间统一成 unix 秒（整数）。"""
    if val in (None, "", 0, "0"):
        return int((datetime.now(timezone.utc) + timedelta(days=365)).timestamp())
    if isinstance(val, (int, float)):
        v = float(val)
        if v > 1e11:                               # 毫秒
            v /= 1000.0
        return int(v)
    s = str(val).strip()
    if s.isdigit():
        return norm_expiry(int(s))
    try:
        s2 = s.replace("Z", "+00:00")
        dt = datetime.fromisoformat(s2)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return int(dt.timestamp())
    except Exception:                              # noqa: BLE001
        return int((datetime.now(timezone.utc) + timedelta(days=365)).timestamp())


def truthy(val):
    """插件导出常用 `✓` 勾选列，这里一并按真处理。"""
    return str(val).strip().lower() in ("true", "1", "yes", "✓", "✔", "x")


def build_row(name, value, domain, path, expires, secure, http_only):
    domain = (domain or ".x.com").strip()
    if not domain.startswith(".") and domain in ("x.com", "twitter.com"):
        domain = "." + domain
    include_sub = "TRUE" if domain.startswith(".") else "FALSE"
    secure_f = "TRUE" if truthy(secure) else "FALSE"
    http_only_f = "TRUE" if truthy(http_only) else "FALSE"
    return "\t".join([domain, include_sub, path or "/", secure_f,
                      str(norm_expiry(expires)), name, value])


def from_netscape(text):
    rows = []
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 7:
            continue
        dom = parts[0]
        if not want(dom):
            continue
        parts[4] = str(norm_expiry(parts[4]))
        rows.append("\t".join(parts))
    return rows


def want(domain):
    d = (domain or "").lower()
    return any(w == d or d.endswith(w) or d == w.lstrip(".") for w in WANT_DOMAINS)


def from_json(text):
    data = json.loads(text)
    if isinstance(data, dict):
        data = data.get("cookies", data.get("data", []))
    rows = []
    for c in data:
        if not isinstance(c, dict):
            continue
        dom = c.get("domain", "")
        if not want(dom):
            continue
        exp = c.get("expires", c.get("expirationDate", c.get("expiry")))
        rows.append(build_row(str(c.get("name", "")), str(c.get("value", "")),
                              dom, c.get("path", "/"), exp,
                              c.get("secure", True), c.get("httpOnly", False)))
    return rows


def from_tsv(text):
    """浏览器插件导出的 Tab 分隔表格。"""
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) < 8:
            continue
        dom = parts[2].strip()
        if not want(dom):
            continue
        rows.append(build_row(parts[0].strip(), parts[1], dom,
                              parts[3].strip(), parts[4].strip(),
                              parts[7].strip(), parts[6].strip()))
    return rows


def from_pairs(text):
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        # 兼容 "name=value" 与 "name, value, domain, path, expires, size, httpOnly, secure"
        if "=" in line and ("," not in line or line.index("=") < line.index(",")):
            name, _, value = line.partition("=")
            rows.append(build_row(name.strip(), value.strip(), ".x.com", "/",
                                  None, True, True))
        else:
            cols = [c.strip() for c in line.split(",")]
            if len(cols) < 2:
                continue
            name, value = cols[0], cols[1]
            dom = cols[2] if len(cols) > 2 else ".x.com"
            path = cols[3] if len(cols) > 3 else "/"
            exp = cols[4] if len(cols) > 4 else None
            http_only = cols[6] if len(cols) > 6 else False
            secure = cols[7] if len(cols) > 7 else True
            if not want(dom):
                continue
            rows.append(build_row(name, value, dom, path, exp, secure, http_only))
    return rows


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    src = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUT
    text = open(src, encoding="utf-8-sig", errors="replace").read()

    rows = []
    if text.lstrip().startswith("["):
        rows = from_json(text)
    if not rows:
        rows = from_netscape(text)
    if not rows:
        rows = from_tsv(text)
    if not rows:
        rows = from_pairs(text)

    names = {r.split("\t")[5]: len(r.split("\t")[6]) for r in rows}
    print("识别到的 cookie（名字:值长度）:", names)
    missing = [n for n in REQUIRED if n not in names]
    if not rows:
        print("没有识别到任何 x.com 域 cookie，请检查输入格式。")
        return 1
    if missing:
        print(f"警告：缺少关键 cookie {missing}，抓取很可能失败。")

    header = [
        "# Netscape HTTP Cookie File",
        "# 由 make_cookies.py 生成，仅供本次抓取使用，用完请删除",
        "",
    ]
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(header + rows) + "\n")
    print(f"已写入 {out}（{len(rows)} 条）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
