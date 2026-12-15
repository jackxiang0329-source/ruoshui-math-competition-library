# -*- coding: utf-8 -*-
"""把重排定稿（Markdown，公式已为 LaTeX）转换为独立候选正文，不覆盖正式主文件。

规则：# 章（年份）-> \chapter；## 期次 -> \section*（入目录）；
**问题N** -> \subsection*；公式块 \[...\] 原样保留；表格 -> tabular；
“整理说明”与手写“目录”跳过（由主文件负责）。
"""
import io, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent

SRC = ROOT / "历史校勘稿.md"
DST = ROOT / "转换候选正文.tex"
LOG = ROOT / "md22tex_log.txt"


def fix_array(txt):
    """按首行列数修正 array 环境的列声明（原稿常有 cccc 实为 5 列的情况）。"""
    def repl(m):
        decl, body = m.group(1), m.group(2)
        first = body.split("\\\\")[0]
        ncols = first.count("&") + 1
        if re.fullmatch(r"c+", decl) and len(decl) != ncols:
            decl = "c" * ncols
        return "\\begin{array}{%s}%s\\end{array}" % (decl, body)
    return re.sub(r"\\begin\{array\}\{([^{}]*)\}(.*?)\\end\{array\}", repl, txt,
                  flags=re.S)


def merge_subitems(body):
    """把连续的“（1）公式”“（2）公式”合并为同一行并列排版。"""
    out, i = [], 0
    while i < len(body):
        m = re.match(r"^（([0-9]+)）$", body[i].strip())
        if m:
            items, j = [], i
            while j < len(body):
                while j < len(body) and body[j].strip() == "":
                    j += 1            # 跳过小题之间的空行
                if j >= len(body):
                    break
                mm = re.match(r"^（([0-9]+)）$", body[j].strip())
                if not mm:
                    break
                k = j + 1
                while k < len(body) and body[k].strip() == "":
                    k += 1
                if k < len(body) and body[k].strip() == "\\[":
                    e = k + 1
                    while e < len(body) and body[e].strip() != "\\]":
                        e += 1
                    expr = " ".join(x.strip() for x in body[k + 1:e])
                    items.append(("（%s）" % mm.group(1), expr))
                    j = e + 1
                    continue
                break
            if len(items) >= 1:
                if len(items) <= 2:
                    # 小题号横向并列：编号 + 公式排在同一行
                    out.append("\\begin{center}")
                    parts = ["%s~$\\displaystyle %s$" % (num, expr)
                             for num, expr in items]
                    out.append("{\\small " + "\\qquad ".join(parts) + "}")
                    out.append("\\end{center}")
                    out.append("")
                else:
                    # 3 个及以上（公式过长无法横向）：纵向紧凑列表
                    out.append("\\begin{enumerate}[label=（\\arabic*）,")
                    out.append("  itemsep=3pt,parsep=2pt,leftmargin=2.4em]")
                    for _, expr in items:
                        out.append("\\item $\\displaystyle %s$" % expr)
                    out.append("\\end{enumerate}")
                    out.append("")
                i = j
                continue
        out.append(body[i])
        i += 1
    return out


def main():
    lines = io.open(SRC, encoding="utf-8").read().split("\n")
    body = []
    stats = {"chapter": 0, "section": 0, "problem": 0, "table": 0,
             "display": 0, "para": 0}
    i, n = 0, len(lines)
    skip_toc = False

    while i < n:
        s = lines[i].rstrip()
        st = s.strip()

        # 跳过书名、整理说明、手写目录
        if st.startswith("# "):
            title = st[2:].strip()
            if "整理说明" in title or title.startswith("《"):
                i += 1
                while i < n and not lines[i].startswith("# "):
                    i += 1
                continue
            if "目" in title and "录" in title:
                i += 1
                while i < n and not lines[i].startswith("# "):
                    i += 1
                continue
            # 正文章（去掉“第X章”前缀，模板自动编号）
            stats["chapter"] += 1
            title = re.sub(r"^第[一二三四五六七八九十]+章\s*", "", title)
            if re.fullmatch(r"统\s*计", title):
                body.append("\\chapter*{%s}" % title)          # 统计不编号
                body.append("\\addcontentsline{toc}{chapter}{%s}" % title)
            else:
                body.append("\\chapter{%s}" % title)
            body.append("")
            i += 1
            continue

        if st.startswith("## "):
            title = st[3:].strip()
            if "整理说明" in title:
                i += 1
                while i < n and not lines[i].startswith("#"):
                    i += 1
                continue
            stats["section"] += 1
            body.append("\\section*{%s}" % title)
            body.append("\\addcontentsline{toc}{section}{%s}" % title)
            body.append("")
            i += 1
            continue

        # 题目
        m = re.match(r"^\*\*问题\s*([0-9]+(?:\s*[-–]\s*[0-9]+)?)\*\*(.*)$", st)
        if m:
            num, rest = m.group(1), m.group(2).strip()
            stats["problem"] += 1
            head = "问题 %s" % num
            if rest:
                head += "\\quad{\\small （%s）}" % rest.strip("（）() ")
            if body and body[-1].strip():
                body.append("")
            body.append("\\subsection*{%s}" % head)
            body.append("")
            i += 1
            continue

        # 表格
        if st.startswith("|") and i + 1 < n and re.match(r"^\|[\s\-:|]+\|$",
                                                        lines[i + 1].strip()):
            stats["table"] += 1
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            nc = max(len(r) for r in rows)
            body.append("\\begin{center}")
            body.append("\\begin{tabular}{%s}" % ("c" * nc))
            body.append("\\hline")
            body.append(" & ".join(rows[0]) + " \\\\")
            body.append("\\hline")
            for r in rows[2:]:
                body.append(" & ".join(r) + " \\\\")
            body.append("\\hline")
            body.append("\\end{tabular}")
            body.append("\\end{center}")
            body.append("")
            continue

        if st in ("---", "") or st.startswith(">"):
            i += 1
            continue

        # TikZ 插图块
        if st.startswith("```"):
            i += 1
            blk = []
            while i < n and not lines[i].strip().startswith("```"):
                blk.append(lines[i].rstrip())
                i += 1
            i += 1
            body.append("\\begin{center}")
            body.append("\\begin{tikzpicture}[scale=1.0,")
            body.append("  every node/.style={font=\\small}]")
            body.extend(blk)
            body.append("\\end{tikzpicture}")
            body.append("\\end{center}")
            body.append("")
            continue

        # 显示公式块：原样保留
        if st == "\\[":
            stats["display"] += 1
            blk = ["\\["]
            i += 1
            while i < n and lines[i].strip() != "\\]":
                blk.append(lines[i].rstrip())
                i += 1
            blk.append("\\]")
            i += 1
            body.extend(blk)
            body.append("")
            continue

        # 其余正文（含行内 \(...\)，LaTeX 原生支持）
        stats["para"] += 1
        body.append(st)
        i += 1

    body = merge_subitems(body)
    io.open(DST, "w", encoding="utf-8").write(fix_array("\n".join(body)))
    io.open(LOG, "w", encoding="utf-8").write(
        "\n".join("%s: %d" % (k, v) for k, v in stats.items()))
    print("ok")


main()
