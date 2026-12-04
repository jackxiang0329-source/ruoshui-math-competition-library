# -*- coding: utf-8 -*-
"""
根据 原始资料/ 下的 63 份 PDF，生成 LaTeX 骨架：
    content.tex          —— 章（年份）—节（文档）—\\input 汇总
    papers/<同名>.tex    —— 每份源文件一个正文文件（含分题占位）

已存在的 papers/*.tex **不会覆盖**（保护已录入的译文）。
用法：python make_content.py 新建暂存目录（不会改写已合订正文）
"""
import io
import os
import re
import subprocess
import sys
from text_archive import read_text, archive_path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) != 2:
    raise SystemExit("请指定尚不存在的暂存目录；已合订的年度正文不会被改写。")
D = os.path.abspath(sys.argv[1])
if os.path.commonpath([D, ROOT]) == ROOT:
    raise SystemExit("暂存目录必须位于本项目之外。")
os.makedirs(D, exist_ok=False)
PDF_DIR = os.path.join(ROOT, "原始资料")
TXT_DIR = os.path.join(ROOT, "原始资料")
PAPERS = os.path.join(D, "papers")
os.makedirs(PAPERS, exist_ok=False)
PDFINFO = os.environ.get("PDFINFO", "pdfinfo")


def pdf_pages(base):
    src = os.path.join(PDF_DIR, base + ".pdf")
    try:
        r = subprocess.run([PDFINFO, src], capture_output=True, timeout=60)
        for line in r.stdout.decode("utf-8", "ignore").splitlines():
            if line.startswith("Pages:"):
                return line.split(":", 1)[1].strip()
    except Exception:                              # noqa: BLE001
        pass
    return "?"

TYPE_CN = {
    "QuestionPaper": "试题",
    "MarkScheme": "评分标准",
    "ExaminersReport": "考官报告",
    "Solutions": "解答",
}
NAME_RE = re.compile(r"^(?:(\d{4})_)?STEP(\d?)_(.+)$")

# 同一卷内文档的排布顺序
ORDER = ["QuestionPaper", "ExaminersReport", "Solutions", "MarkScheme"]


def parse(base):
    """2025_STEP2_ExaminersReport+MarkScheme -> (2025, '2', ['ExaminersReport','MarkScheme'])"""
    m = NAME_RE.match(base)
    if not m:
        return None
    year, paper, kinds = m.group(1), m.group(2), m.group(3).split("+")
    return year, paper, kinds


def qcount_of(year, paper):
    """取该年该卷试题的题目数（用于生成分题占位）"""
    cand = f"{year}_STEP{paper}_QuestionPaper-版式.txt" if paper else None
    s = read_text(TXT_DIR, cand) if cand else None
    if s is not None:
        m = re.search(r"There are\s+(\d+)\s+questions", s, re.I)
        if m:
            return int(m.group(1))
        nums = sorted({int(x) for x in re.findall(r"(?m)^\s{0,6}(\d{1,2})\s{2,}\S", s)})
        seq = [n for n in nums if 1 <= n <= 15]
        if seq and max(seq) >= 10:
            return max(seq)
    return 13 if paper in ("1",) else (13 if year and int(year) <= 2018 else 12)


def sort_key(item):
    year, paper, kinds = item
    p = {"1": 0, "2": 1, "3": 2, "": 3}[paper]
    k = min((ORDER.index(x) for x in kinds if x in ORDER), default=9)
    return (-int(year), p, k)


def section_title(year, paper, kinds):
    cn = " · ".join(TYPE_CN.get(k, k) for k in kinds)
    if paper:
        return f"STEP {paper} · {cn}"
    return f"三卷合订 · {cn}"


def make_stub(year, paper, kinds, base, pages):
    src_pdf = f"原始资料/{base}.pdf"
    key = base + "-版式.txt"
    src_txt = f"原始资料/{archive_path(TXT_DIR, key).name}::{key}（未迁移时为同名散件）"
    cn = " · ".join(TYPE_CN.get(k, k) for k in kinds)
    head = [
        "% " + "=" * 70,
        f"% {year} 年 STEP {paper or '(三卷合订)'} · {cn}",
        f"% 源 PDF ：{src_pdf}（{pages} 页）",
        f"% 源文本 ：{src_txt}",
        "% 体例：逐题录入，用 \\subsection*{第 N 题}；公式用 \\( \\) 或 \\[ \\]；",
        "%       数学模式内禁止出现中文；无需抄录页眉页脚与指令性说明。",
        "% " + "=" * 70,
        "",
    ]

    body = []
    if "QuestionPaper" in kinds and paper:
        n = qcount_of(year, paper)
        head.insert(4, f"% 本卷共 {n} 题")
        for i in range(1, n + 1):
            body += [f"\\subsection*{{第 {i} 题}}", "", "% 待译", ""]
    elif paper:
        n = qcount_of(year, paper)
        head.insert(4, f"% 本卷共 {n} 题，本文档按题分节")
        for i in range(1, n + 1):
            body += [f"\\subsection*{{第 {i} 题}}", "", "% 待译", ""]
    else:
        head.insert(4, "% 本文档为三卷合订，按卷分节")
        for p in ("1", "2", "3"):
            body += [f"\\subsection*{{第 {p} 卷（STEP {p}）}}", "", "% 待译", ""]

    return "\n".join(head + body).rstrip() + "\n"


def main():
    items, meta = [], {}
    for name in sorted(os.listdir(PDF_DIR)):
        if not name.lower().endswith(".pdf"):
            continue
        base = os.path.splitext(name)[0]
        p = parse(base)
        if p is None:
            print(f"  跳过（不符合命名规范）: {name}")
            continue
        year, paper, kinds = p
        if not year:                       # STEP_AnswerBook.pdf 之类
            items.append(("0000", paper, kinds, base))
            continue
        items.append((year, paper, kinds, base))
        meta[base] = (year, paper, kinds)

    items.sort(key=lambda it: sort_key(it[:3]))

    # ---- content.tex ----
    lines = [
        "% " + "=" * 70,
        "% 剑桥 STEP 数学入学考试题及解答 —— 正文",
        "% 逐年章节（新→旧）：每份源文件对应 papers/ 下一个 .tex 文件。",
        "%   章 \chapter{YYYY 年}",
        "%   节 \section{STEP n · 试题 / 评分标准 / 解答 / 考官报告}",
        "%       （2014-2017 的三卷合订文档写作「三卷合订 · …」）",
        "%   题 \subsection*{第 N 题}（在各 .tex 内部）",
        "% " + "=" * 70,
        "",
    ]
    appendix = []
    cur = None
    for year, paper, kinds, base in items:
        if year == "0000":
            appendix.append(base)
            continue
        if year != cur:
            lines += [f"\\chapter{{{year} 年}}"]
            cur = year
        lines += [f"\\section{{{section_title(year, paper, kinds)}}}",
                  f"\\input{{papers/{base}.tex}}"]
    lines.append("")

    with io.open(os.path.join(D, "content.tex"), "w", encoding="utf-8",
                 newline="\n") as f:
        f.write("\n".join(lines))

    # ---- papers/*.tex ----
    made = kept = 0
    for year, paper, kinds, base in items:
        path = os.path.join(PAPERS, base + ".tex")
        if os.path.exists(path):
            kept += 1
            continue
        pages = pdf_pages(base)
        if year == "0000":
            txt = ["% " + "=" * 70,
                   f"% 附录：{base}（STEP 通用答题册）",
                   f"% 源 PDF ：原始资料/{base}.pdf",
                   "% " + "=" * 70, "",
                   "% 待录入（答题册为表单，可只作说明或不收录）", ""]
            io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(txt))
            made += 1
            continue
        io.open(path, "w", encoding="utf-8", newline="\n").write(
            make_stub(year, paper, kinds, base, pages))
        made += 1

    print(f"content.tex 已生成：{len(items) - len(appendix)} 份正文、"
          f"{len(set(it[0] for it in items if it[0] != '0000'))} 章")
    print(f"papers/：新建 {made} 个，保留已存在 {kept} 个")
    if appendix:
        print(f"附录（未编入正文章节）：{appendix} —— 需要时手动加 \\appendix 段")


if __name__ == "__main__":
    main()
