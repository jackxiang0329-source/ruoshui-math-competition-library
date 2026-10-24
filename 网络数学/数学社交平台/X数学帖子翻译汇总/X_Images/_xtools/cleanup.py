# -*- coding: utf-8 -*-
"""逐个删除指定文件/目录，并在日志里逐条核对（本机 cmd del 通配符不可靠）。

用法：
    python cleanup.py <路径1> [路径2] ...
    python cleanup.py --list <清单文件>        # 清单文件每行一个路径

目录用 shutil.rmtree 递归删除，文件用 os.remove。
输出形如：OK/FAIL <路径>，末尾给汇总；建议重定向到日志文件再 reading。
"""
import os
import shutil
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:                                  # noqa: BLE001
    pass


def collect():
    args = sys.argv[1:]
    if args and args[0] == "--list":
        if len(args) < 2:
            print("--list 需要清单文件路径")
            return None
        with open(args[1], encoding="utf-8-sig") as f:
            return [ln.strip().strip('"') for ln in f if ln.strip()
                    and not ln.strip().startswith("#")]
    return [a.strip().strip('"') for a in args]


def main():
    paths = collect()
    if paths is None:
        return 2
    if not paths:
        print(__doc__)
        return 2

    ok, fail = 0, 0
    for p in paths:
        try:
            if os.path.isdir(p):
                shutil.rmtree(p)
                print(f"OK   [dir] {p}")
            elif os.path.exists(p):
                os.remove(p)
                print(f"OK   [file] {p}")
            else:
                print(f"SKIP [missing] {p}")
                continue
            ok += 1
        except Exception as e:                     # noqa: BLE001
            fail += 1
            print(f"FAIL {p} -> {type(e).__name__}: {e}")
    print(f"汇总：成功 {ok} / 失败 {fail} / 合计 {len(paths)}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
