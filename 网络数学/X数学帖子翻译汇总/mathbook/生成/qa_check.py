# -*- coding: utf-8 -*-
r"""qa_check.py —— 编译错误逐行回收（坏块黑名单 / 坏命令黑名单）。

为什么要"逐账号扫描"：TeX 在 nonstopmode 下最多只报 100 个错误就停手，
全书一遍只能看到冰山一角。改成对每个账号单独 `\includeonly` 编译，
每个账号各有一份 100 错误额度，一轮就能把 2433 条里的坏块全捞出来。

make_content.py 在每个独立公式块前写了 `% MB:<hash>`，据此反查是哪一块。

用法：
    python qa_check.py --scan     # 逐账号扫描，收集坏块/坏命令（推荐）
    python qa_check.py            # 只分析最近一次全书编译的 _build.log
    python qa_check.py --loop 3   # 生成→编译→回收→再生成（全书口径，较慢）
"""
import io
import os
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(D, "mathbook.tex")
ACC = os.path.join(D, "accounts")
LOG = os.path.join(D, "_build.log")
BADB = os.path.join(D, "_bad_blocks.txt")
BAD2 = os.path.join(D, "_bad2_blocks.txt")     # 降级后仍不过 -> 强降级
BAD3 = os.path.join(D, "_bad3_blocks.txt")     # 强降级后仍不过：源数据残缺，直接略去
BADC = os.path.join(D, "_bad_cmds.txt")

ERRLINE = re.compile(r"^(?P<file>[\w./\\-]+\.(?:tex|sty|cls)):(?P<line>\d+):\s*(?P<msg>.*)$")
MBMARK = re.compile(r"%\s*MB:(\w{12})")     # 降级块带 D / DD 前缀，故用 \w
MBEND = re.compile(r"%\s*MBEND:")
CMD = re.compile(r"\\([A-Za-z]+)")


def _load(p):
    return {x.strip() for x in io.open(p, encoding="utf-8")} if os.path.exists(p) else set()


def _save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(sorted(s)) + ("\n" if s else ""))


def read_marks(path, upto):
    """从 upto 行往上找 % MB:<hash>，且必须仍在同一块内。

    必须设范围：LaTeX 的报错行常常落在块尾（\\end{adjustbox}）甚至块后，
    若一路往上找会把错记到**上一个块**头上，黑名单就会永远打不中真凶。
    """
    try:
        lines = io.open(path, encoding="utf-8", errors="replace").read().split("\n")
    except Exception:                                                  # noqa: BLE001
        return None
    # 从报错行的**上一行**往上找（报错行本身常是 $\end{adjustbox}）；
    # 先撞到 % MBEND: 说明已经出了这个块 -> 报错行不在块内
    for i in range(min(upto, len(lines)) - 2, max(0, upto - 14) - 1, -1):
        if MBEND.search(lines[i]):
            return None
        m = MBMARK.search(lines[i])
        if m:
            return m.group(1)
    return None


def parse_log(logpath):
    """解析一份 log -> (坏块集合, 坏命令集合, 错误分类, 未定位错误列表)。"""
    if not os.path.exists(logpath):
        return set(), set(), Counter(), []
    lines = io.open(logpath, encoding="utf-8", errors="replace").read().split("\n")
    blocks, cmds, kinds, other = set(), set(), Counter(), []
    for i, l in enumerate(lines):
        m = ERRLINE.match(l)
        if not m:
            continue
        msg = m.group("msg")
        kinds[msg.split("(")[0].strip()[:44]] += 1
        fn, ln = m.group("file"), int(m.group("line"))
        p = os.path.join(D, fn.replace("/", os.sep))
        h = read_marks(p, ln) if os.path.exists(p) else None
        if h:
            blocks.add(h)
        else:
            other.append("%s:%d %s" % (fn, ln, msg[:70]))
        if "Undefined control sequence" in msg:
            # TeX 的报错上下文是 "l.<行号> ...<出错前的源码>"，罪魁是**最后一个**宏名；
            # 不在这里做白名单（make_content 端的 SAFE_CMDS 会把 \frac \int 之类挡住）
            for j in range(i, min(i + 4, len(lines))):
                m2 = re.match(r"^l\.\d+\s", lines[j])
                if m2:
                    hit = CMD.findall(lines[j])
                    if hit:
                        cmds.add(hit[-1])
                    break
    return blocks, cmds, kinds, other


def scan_accounts(start=1, end=10 ** 9, workers=4):
    """逐账号 includeonly 编译（并发），一次性收集所有坏块。

    每个账号单独一份 jobname，互不干扰；4 路并发把 10 个账号压到 2~3 分钟。
    """
    src = io.open(MAIN, encoding="utf-8").read()
    accs = sorted(f[:-4] for f in os.listdir(ACC) if f.endswith(".tex"))[start - 1:end]
    for a in accs:
        s2 = src.replace("\\begin{document}",
                         "\\includeonly{accounts/%s}\n\\begin{document}" % a, 1)
        with io.open(os.path.join(D, "qascan_%s.tex" % a), "w",
                     encoding="utf-8", newline="\n") as f:
            f.write(s2)

    def one(a):
        subprocess.run(["xelatex", "-interaction=nonstopmode", "-file-line-error",
                        "-jobname", "qascan_%s" % a, "qascan_%s.tex" % a], cwd=D,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        r = parse_log(os.path.join(D, "qascan_%s.log" % a))
        print("  %-16s 坏块+%d 错误%d" % (a, len(r[0]), sum(r[2].values())), flush=True)
        return r

    allb, allc, allk, allo = set(), set(), Counter(), []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for b, c, k, o in ex.map(one, accs):
            allb |= b
            allc |= c
            allk += k
            allo += o
    for a in accs:
        for ext in ("tex", "log", "aux", "out", "toc"):
            p = os.path.join(D, "qascan_%s.%s" % (a, ext))
            if os.path.exists(p):
                os.remove(p)
    return allb, allc, allk, allo


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--scan":
        a1 = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        a2 = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
        b, c, k, o = scan_accounts(a1, a2)
    else:
        b, c, k, o = parse_log(LOG)
    old_b, old_2, old_c = _load(BADB), _load(BAD2), _load(BADC)
    # hash 以 D 开头的是"降级后仍不过"的块：登记到 _bad2_blocks.txt，下次直接略去
    nb = {x for x in old_b if not x.startswith("D")} | \
         {h for h in b if not h.startswith("D")}
    nb2 = {x for x in old_b if x.startswith("D")} | old_2 | \
          {h for h in b if h.startswith("D")}
    nc = old_c | c
    _save(BADB, nb)
    _save(BAD2, nb2)
    _save(BADC, nc)
    print("错误分类:", dict(k.most_common(8)))
    print("坏块: 本轮 %d，原样不过累计 %d -> _bad_blocks.txt" % (len(b), len(nb)))
    print("降级仍不过: 累计 %d -> _bad2_blocks.txt" % len(nb2))
    print("坏命令: 本轮 %d，累计 %d -> _bad_cmds.txt" % (len(c), len(nc)))
    if o:
        print("未定位到公式块的错误（需人工看）:")
        for x in o[:20]:
            print("   ", x)
    return len(k)


if __name__ == "__main__":
    main()
