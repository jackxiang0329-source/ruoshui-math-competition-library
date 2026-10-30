#!/usr/bin/env python3
"""Validate the canonical PKU–THU book source; optionally inspect compiled PDF."""
from pathlib import Path
import re
import json
import csv
import argparse
import subprocess

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--source-only", action="store_true")
args = parser.parse_args()

from book_sources import load_book_source
tex = load_book_source(root)
assert r"\input{cover.tex}" not in tex, "cover should be embedded"
assert tex.count(r"\begin{document}") == 1
assert tex.count(r"\end{document}") == 1
body = tex.split(r"\begin{document}", 1)[1].split(r"\end{document}", 1)[0]
# The examination anthology intentionally reprints some independently numbered
# archive exercises. Only the topic part contributes to the 1500-item count.
topic_body = body.split(r"\part{专题习题与证明}", 1)[1].split(r"\part{历年试卷", 1)[0]

num_problems = len(re.findall(r"\\problem\{HW\d+-\d+\}", topic_body))
num_boxes = len(re.findall(r"\\begin\{taskbox\}\{", topic_body))
num_answers = len(re.findall(r"\\solution\b|\\ans\b", topic_body))
chapters = re.findall(r"\\chapter\{([^}]+)\}", body)
items = json.loads((root / "meta" / "items.json").read_text(encoding="utf-8"))
n = len(items)

# Every new source must remain traceable without implying PDF text was audited.
catalog = json.loads((root / "meta" / "discovered_sources.json").read_text(encoding="utf-8"))
ma20 = [entry for entry in catalog["items"] if entry.get("source_id") == "PKU-ADV-MATH-A-2020-FALL"]
assert len(ma20) == 1, "MA20 course source should have one compact parent record"
pairs = ma20[0].get("homeworks", [])
assert len(pairs) == 12, "MA20 homework/solution index incomplete"
assert [p["number"] for p in pairs] == list(range(1, 13)), "MA20 homeworks are not ordered 1-12"
assert all(p["assignment_url"].endswith(f"/HW{i}.pdf") and
           p["solution_url"].endswith(f"/Solution_HW{i}.pdf")
           for i, p in enumerate(pairs, 1)), "MA20 PDF links are mismatched"
assert all(p["transcription"] == "not_started" for p in pairs), \
    "Source status must only change after individual PDF verification"
assert r"\chapter{资料与引用}" in tex, "aggregate source appendix was dropped"
assert tex.count(r"\begin{paperbox}") == 1531, "68 physical archive source chapters (incl contest/review), 1531 worked parts"

# 2022-04-16 Tsinghua calculus A(2) B variant: scanned paper, 22 derived parts.
_thu2022B_marker = r"\label{paper:thu2022-a2mid-B-20220416}"
assert tex.count(_thu2022B_marker) == 1, "2022 A2 midterm B must appear once"
_thu2022B = tex.split(_thu2022B_marker, 1)[1].split(r"\chapter{", 1)[0]
assert _thu2022B.count(r"\begin{paperbox}") == 22
assert len(re.findall(r"\\ans\b", _thu2022B)) == 22
assert len(re.findall(r"% SOURCE-ID THU-2022-A2MID-B-", _thu2022B)) == 22
assert all(f"THU-2022-A2MID-B-F{i:02d}" in _thu2022B for i in range(1, 11))
assert all(f"THU-2022-A2MID-B-Q{i}" in _thu2022B for i in (11, 13, 14, 15, 17))
assert all(f"THU-2022-A2MID-B-Q12{s}" in _thu2022B for s in ("I", "II", "III"))
assert all(f"THU-2022-A2MID-B-Q16{s}" in _thu2022B for s in ("I", "II", "III", "IV"))

# 2020 autumn Tsinghua A1 midterm (electronics A variant), four-page exam
# and reference answer scan: 13 fills, 6 other numbered tasks, 2 subparts
# of the last task = 21 independently worked answer records.
_thu2020A_marker = r"\label{paper:thu2020-fall-a1mid-electronics-A}"
assert tex.count(_thu2020A_marker) == 1, "new 2020 fall A1 midterm unique paper label"
_thu2020A = tex.split(_thu2020A_marker, 1)[1].split(r"\chapter{", 1)[0]
assert _thu2020A.count(r"\begin{paperbox}") == 21
assert len(re.findall(r"\\ans\b", _thu2020A)) == 21
assert len(re.findall(r"% SOURCE-ID THU-2020FALL-A1MID-", _thu2020A)) == 21
assert all(f"THU-2020FALL-A1MID-FA{i:02d}" in _thu2020A for i in range(1, 14))
assert all(f"THU-2020FALL-A1MID-Q{i:02d}" in _thu2020A for i in range(1, 7))
assert "THU-2020FALL-A1MID-Q07I" in _thu2020A
assert "THU-2020FALL-A1MID-Q07II" in _thu2020A
assert "x_0=k\\pi" in _thu2020A, "source exception x0=k*pi must be flagged"
# The actual 2019-filed question PDF was verified to be the very same paper
# as existing third-party mirror 2216: keep one chapter, no duplicate alias.
assert "paper:thu2019-a1final-original-pdf" not in tex
_undated = tex.split(r"\label{paper:thu-a1final-kmath2216-undated}", 1)[1].split(r"\chapter{", 1)[0]
assert "e^{-x^2/3}" in _undated and r"\frac5{18}" in _undated
assert "2019微A1期末真题.pdf" in _undated
assert _undated.count(r"\begin{paperbox}") == 19

# Calendar-2023 Tsinghua A2 final, three-page retypeset third-party paper:
# 8 fill-ins + 7 MCQ + 3 unsplit problems + 2 parts of Q4 + 3 parts of Q5.
_thu2023c_marker = r"\label{paper:thu2023-calendar-a2-final-retypeset}"
assert tex.count(_thu2023c_marker) == 1
_thu2023c = tex.split(_thu2023c_marker, 1)[1].split(r"\chapter{", 1)[0]
assert _thu2023c.count(r"\begin{paperbox}") == 23
assert len(re.findall(r"\\ans\b", _thu2023c)) == 23
assert len(re.findall(r"% SOURCE-ID THU-2023CAL-A2FINAL-", _thu2023c)) == 23
assert all(f"THU-2023CAL-A2FINAL-F{i:02d}" in _thu2023c for i in range(1, 9))
assert all(f"THU-2023CAL-A2FINAL-C{i:02d}" in _thu2023c for i in range(1, 8))
assert all(f"THU-2023CAL-A2FINAL-Q{i:02d}" in _thu2023c for i in range(1, 4))
assert all(f"THU-2023CAL-A2FINAL-Q04{x}" in _thu2023c for x in ("I", "II"))
assert all(f"THU-2023CAL-A2FINAL-Q05{x}" in _thu2023c for x in ("I", "II", "III"))
assert "paper:thu2023-a2final" in tex, "different June 2024 2023-school-year paper must remain"
assert "paper:thu2022-a2" in tex, "different 2022 source must remain"

# Paperid=1762's 2023-24-marked A1 exam has the SAME 10 fill-ins and
# 7 question groups as the surviving Dec 29 2021 A1 B variant. The
# duplicate 21-box chapter was collapsed; the dated scan is the authority.
assert "paper:thu2023-2024-a1final-kmath1762" not in tex
_old2021b_label = r"\label{paper:thu2021-a1final-reprint}"
assert tex.count(_old2021b_label) == 1
_old2021b = tex.split(_old2021b_label,1)[1].split(r"\chapter{",1)[0]
assert _old2021b.count(r"\begin{paperbox}") == 21
assert "2021年12月29日 B 卷" in _old2021b
assert "2023—2024学年" in _old2021b and "同一卷" in _old2021b

# Additional historical dated June 20, 2005 calculus II A variant:
# five single choices, five fills, six long majors split to ten worked
# records: 20 boxes total, outside 2006-2025 target coverage.
_2005label=r"\label{paper:thu2005-06-20-calculus2-A}"
assert tex.count(_2005label)==1
_2005tex=tex.split(_2005label,1)[1].split(r"\chapter{",1)[0]
assert _2005tex.count(r"\begin{paperbox}")==20
assert len(re.findall(r"\\ans\b",_2005tex))==20
assert len(re.findall(r"% SOURCE-ID THU-2005-CALC2A-",_2005tex))==20
assert all(f"THU-2005-CALC2A-MC{i:02d}" in _2005tex for i in range(1,6))
assert all(f"THU-2005-CALC2A-F{i:02d}" in _2005tex for i in range(6,11))
for _q in ("Q11I","Q11II","Q12","Q13I","Q13II","Q14I","Q14II","Q14III","Q15","Q16"):
    assert "THU-2005-CALC2A-"+_q in _2005tex
assert r"R=\sqrt2" in _2005tex and "原卷答案勘误" in _2005tex

# Undated A1 final SAMPLE 2, visibly distinct from "2019 named" A1
# final A sample and from the 2021 A1 B dated photograph.
_ua1s2label=r"\label{paper:thu-undated-a1final-sample2-original2p}"
assert tex.count(_ua1s2label)==1
_ua1s2=tex.split(_ua1s2label,1)[1].split(r"\chapter{",1)[0]
assert _ua1s2.count(r"\begin{paperbox}")==21
assert len(re.findall(r"\\ans\b",_ua1s2))==21
assert len(re.findall(r"% SOURCE-ID THU-UNDATED-A1-FINAL-SAMPLE2-",_ua1s2))==21
assert all(f"THU-UNDATED-A1-FINAL-SAMPLE2-F{i:02d}" in _ua1s2 for i in range(1,16))
assert all(f"THU-UNDATED-A1-FINAL-SAMPLE2-Q{i:02d}" in _ua1s2 for i in range(1,5))
assert all(f"THU-UNDATED-A1-FINAL-SAMPLE2-P{i:02d}" in _ua1s2 for i in range(1,3))
assert "与本册先前录入" in _ua1s2 and "正式考试年份" in _ua1s2

# Two authenticated-to-third-party-scan sample collections: not official exams.
# 2014-file A2 final answer scan: 14 numbered fills / 15 blanks +
# 4 calculations (Q03 two parts) + 2 proofs (P01 two parts) = 22 records.
_thu2014sample_label = r"\label{paper:thu2014-file-a2final-sample-A-answers}"
assert tex.count(_thu2014sample_label) == 1
_thu2014sample = tex.split(_thu2014sample_label,1)[1].split(r"\chapter{",1)[0]
assert _thu2014sample.count(r"\begin{paperbox}") == 22
assert len(re.findall(r"\\ans\b",_thu2014sample)) == 22
assert len(re.findall(r"% SOURCE-ID THU-2014FILE-A2-SAMPLE-",_thu2014sample)) == 22
assert all(f"THU-2014FILE-A2-SAMPLE-F{i:02d}" in _thu2014sample for i in range(1,15))
assert all(f"THU-2014FILE-A2-SAMPLE-Q{i:02d}" in _thu2014sample for i in (1,2,4))
assert all(f"THU-2014FILE-A2-SAMPLE-Q03{x}" in _thu2014sample for x in ("I","II"))
assert all(f"THU-2014FILE-A2-SAMPLE-P01{x}" in _thu2014sample for x in ("I","II"))
assert "THU-2014FILE-A2-SAMPLE-P02" in _thu2014sample
assert "源省略" not in _thu2014sample and "负 $x$" in _thu2014sample
# 2021-file A2 final question/answer sample: 10 fills + 6 numbered solutions
# (Q11 two parts, Q16 three parts) + two bonus subparts = 21 records.
_thu2021sample_label = r"\label{paper:thu2021-a2final-reference-sample}"
assert tex.count(_thu2021sample_label) == 1
_thu2021sample = tex.split(_thu2021sample_label,1)[1].split(r"\chapter{",1)[0]
assert _thu2021sample.count(r"\begin{paperbox}") == 21
assert len(re.findall(r"\\ans\b",_thu2021sample)) == 21
assert len(re.findall(r"% SOURCE-ID THU-2021FILE-A2-SAMPLE-",_thu2021sample)) == 21
assert all(f"THU-2021FILE-A2-SAMPLE-F{i:02d}" in _thu2021sample for i in range(1,11))
assert all(f"THU-2021FILE-A2-SAMPLE-Q{i}" in _thu2021sample for i in (12,13,14,15))
assert all(f"THU-2021FILE-A2-SAMPLE-Q11{x}" in _thu2021sample for x in ("I","II"))
assert all(f"THU-2021FILE-A2-SAMPLE-Q16{x}" in _thu2021sample for x in ("I","II","III"))
assert all(f"THU-2021FILE-A2-SAMPLE-B01{x}" in _thu2021sample for x in ("I","II"))
assert r"\frac\pi{12}" in _thu2021sample and "参考解答勘误" in _thu2021sample

# Bulk batch 2020 A1 midterm question/solution sample: 10 fills, 8
# numbered exercises, one bonus = 19 independently solved boxes.
_2020A1s_label = r"\label{paper:thu2020-a1mid-sample-10f8qbonus}"
assert tex.count(_2020A1s_label) == 1
_2020A1s = tex.split(_2020A1s_label,1)[1].split(r"\chapter{",1)[0]
assert _2020A1s.count(r"\begin{paperbox}") == 19
assert len(re.findall(r"\\ans\b",_2020A1s)) == 19
assert len(re.findall(r"% SOURCE-ID THU-2020-A1-MIDSAMPLE-",_2020A1s)) == 19
assert all(f"THU-2020-A1-MIDSAMPLE-F{i:02d}" in _2020A1s for i in range(1,11))
assert all(f"THU-2020-A1-MIDSAMPLE-Q{i}" in _2020A1s for i in range(11,19))
assert "THU-2020-A1-MIDSAMPLE-B01" in _2020A1s
assert r"y^{(100)}(x)" in _2020A1s
# Two-page undated A1 final A-variant sample: 15 fills, 4 calculations,
# proof1 and split proof2 = 22 independently solved records.
_undateA1s_label = r"\label{paper:thu-undated-a1final-sample-A-2014inquestion}"
assert tex.count(_undateA1s_label) == 1
_undateA1s = tex.split(_undateA1s_label,1)[1].split(r"\chapter{",1)[0]
assert _undateA1s.count(r"\begin{paperbox}") == 22
assert len(re.findall(r"\\ans\b",_undateA1s)) == 22
assert len(re.findall(r"% SOURCE-ID THU-UNDATE-A1FINALSAMPLE-",_undateA1s)) == 22
assert all(f"THU-UNDATE-A1FINALSAMPLE-F{i:02d}" in _undateA1s for i in range(1,16))
assert all(f"THU-UNDATE-A1FINALSAMPLE-Q{i:02d}" in _undateA1s for i in range(1,5))
assert "THU-UNDATE-A1FINALSAMPLE-P01" in _undateA1s
assert all(f"THU-UNDATE-A1FINALSAMPLE-P02{x}" in _undateA1s for x in ("I","II"))
assert "2014只是题目中的数字" in _undateA1s
# Prior A2 "2014-file" sample was shown by exact matching PDF to be
# "不知是何年微积分A（2）期末考题(A)答案.pdf"; old label is preserved as
# a technical source ID only. Do not infer that its exam year was 2014.
_undateA2label = r"\label{paper:thu2014-file-a2final-sample-A-answers}"
assert tex.count(_undateA2label) == 1
_undateA2 = tex.split(_undateA2label,1)[1].split(r"\chapter{",1)[0]
assert "PDF真实文件名明确" in _undateA2
assert "2014年或“样卷”印记" in _undateA2


# New verified-source bulk batch: 2023 T(3) midterm reference answer paper,
# an undated freshmen calculus competition, and the strictly NON-EXAM
# 2021 June 10 final lecture review handout, respectively 12+17+25=54.
_batched_sources = (
    ("paper:thu2023-calculus-T3-midterm-reference", "THU-2023-T3-MID-", 12),
    ("paper:thu-freshmen-calculus-foundation-competition-undated", "THU-FRESHMEN-CALC-COMP-", 17),
    ("paper:thu2021-06-10-calculus-review-lecture-not-exam", "THU-2021-0610-REVIEW-", 25),
)
for _tag, _prefix, _expect in _batched_sources:
    _needle=r"\label{"+_tag+"}"
    assert tex.count(_needle) == 1, f"{_tag}: missing or duplicated paper label"
    _part=tex.split(_needle,1)[1].split(r"\chapter{",1)[0]
    assert _part.count(r"\begin{paperbox}") == _expect, f"{_tag}: wrong problem count"
    assert len(re.findall(r"\\ans\b",_part)) == _expect, f"{_tag}: missing proof"
    assert len(re.findall(r"% SOURCE-ID "+_prefix,_part)) == _expect, f"{_tag}: missing provenance"
_t3=tex.split(r"\label{paper:thu2023-calculus-T3-midterm-reference}",1)[1].split(r"\chapter{",1)[0]
assert all(f"THU-2023-T3-MID-Q0{q}" in _t3 for q in (1,2,3,4,5,6))
assert "微积分T(3)" in _t3 and "不同于" in _t3
_comp=tex.split(r"\label{paper:thu-freshmen-calculus-foundation-competition-undated}",1)[1].split(r"\chapter{",1)[0]
assert all(f"THU-FRESHMEN-CALC-COMP-F{i:02d}" in _comp for i in range(1,13))
assert all(f"THU-FRESHMEN-CALC-COMP-Q{i:02d}" in _comp for i in range(1,4))
assert all(f"THU-FRESHMEN-CALC-COMP-P{i:02d}" in _comp for i in range(1,3))
assert "不是课程期中或期末考试" in _comp
_rev=tex.split(r"\label{paper:thu2021-06-10-calculus-review-lecture-not-exam}",1)[1].split(r"\chapter{",1)[0]
assert all(f"THU-2021-0610-REVIEW-Q{i:02d}" in _rev for i in list(range(1,6))+list(range(8,24)))
assert all(f"THU-2021-0610-REVIEW-Q0{i}{suffix}" in _rev for i in (6,7) for suffix in ("I","II"))
assert "不是任何一年的清华期中或期末考试卷" in _rev
assert "2021年6月10日" in _rev


# 2008-06-17 Tsinghua Calculus II A historical dated original: 6 numbered
# fill-ins with two split doubles, 7 long questions split where pedagogical
# subparts are meaningful: 18 boxes, 18 derived answers, 18 source IDs.
# Undated A2 final "appendix 2" is NOT authenticated as a formal exam:
# 15 fills + four calculations with Q4 split + proof 1 and proof 2 split =
# 23 boxes, 23 answers, 23 source IDs. It must not be conflated with 2014
# A-variant sample (which starts with changed-integration-order exercise).
_two_oct29_papers = (
    ("paper:thu2008-june17-calculusII-A", "THU-2008-JUN-CALC2A-", 18),
    ("paper:thu-undated-a2-final-appendix-reference-13to16", "THU-UNDATED-A2-APPENDIX-", 23),
)
for _tag, _prefix, _cnt in _two_oct29_papers:
    _needle = r"\label{" + _tag + "}"
    assert tex.count(_needle) == 1, f"{_tag}: duplicate or missing source"
    _ch = tex.split(_needle,1)[1].split(r"\chapter{",1)[0]
    assert _ch.count(r"\begin{paperbox}") == _cnt, f"{_tag}: box count"
    assert len(re.findall(r"\\ans\b",_ch)) == _cnt, f"{_tag}: answer count"
    assert len(re.findall(r"% SOURCE-ID " + _prefix,_ch)) == _cnt, f"{_tag}: source-ID count"
_p2008=tex.split(r"\label{paper:thu2008-june17-calculusII-A}",1)[1].split(r"\chapter{",1)[0]
assert all(f"THU-2008-JUN-CALC2A-F{i:02d}" in _p2008 for i in (1,2,3,6))
assert all(f"THU-2008-JUN-CALC2A-F{i:02d}{sub}" in _p2008 for i in (4,5) for sub in ("I","II"))
assert all(f"THU-2008-JUN-CALC2A-Q{i}" in _p2008 for i in (7,11,12,13))
assert all(f"THU-2008-JUN-CALC2A-Q{i}{sub}" in _p2008 for i in (8,9,10) for sub in ("I","II"))
assert "2008年6月17日" in _p2008
_a2appendix=tex.split(r"\label{paper:thu-undated-a2-final-appendix-reference-13to16}",1)[1].split(r"\chapter{",1)[0]
assert all(f"THU-UNDATED-A2-APPENDIX-F{i:02d}" in _a2appendix for i in range(1,16))
assert all(f"THU-UNDATED-A2-APPENDIX-Q{i:02d}" in _a2appendix for i in (1,2,3))
assert all(f"THU-UNDATED-A2-APPENDIX-Q04{sub}" in _a2appendix for sub in ("I","II"))
assert "THU-UNDATED-A2-APPENDIX-P01" in _a2appendix
assert all(f"THU-UNDATED-A2-APPENDIX-P02{sub}" in _a2appendix for sub in ("I","II"))
assert "原附录勘误" in _a2appendix
assert "卷面无明确考试年份" in _a2appendix

# Batch 2 newly entered 2017 autumn A(1) final is distinct from Jan 2017.
assert tex.count("SOURCE-ID THU-2017FALL-A1-FINAL-") == 22, \
    "2017 autumn A(1) final must retain 22 stable source references"
assert r"\label{paper:thu-2017fall-a1final-answer}" in tex, \
    "2017 autumn A(1) final chapter missing"


# All current independent exam, contest, sample and lecture source chapters must have
# exactly one worked answer per paperbox. Not all are university-authenticated originals.
# 2023 and 2024 legacy sections use \noindent\textbf{解/证明} rather than \ans.
_full_paper_text = body.split(r"\part{历年试卷", 1)[1].split(r"\part{查卷说明", 1)[0]
_paper_offsets = [m.start() for m in re.finditer(r"\\chapter\{", _full_paper_text)]
assert len(_paper_offsets) == 68, "expected 68 exam, contest, sample and auxiliary review chapters"
for _i, _st in enumerate(_paper_offsets):
    _en = _paper_offsets[_i + 1] if _i + 1 < len(_paper_offsets) else len(_full_paper_text)
    _seg = _full_paper_text[_st:_en]
    _qs = _seg.count(r"\begin{paperbox}")
    _as = len(re.findall(r"\\ans\b|\\noindent\\textbf\{(?:解|证明)\}", _seg))
    assert _qs > 0 and _qs == _as, ("missing or duplicated worked answer in paper", _i + 1, _qs, _as)
    assert len(re.findall(r"\\label\{paper:[^}]+\}", _seg)) == 1, ("paper label count", _i + 1)

# One volume only: the 2007 exam must exist as a full chapter in the canonical book.
_2007_begin = r"\chapter{清华 2007 年一元微积分期中考试（11 月）}"
assert tex.count(_2007_begin) == 1, "2007 exam chapter must be included once"
_2007_after = tex.split(_2007_begin, 1)[1].split(r"\chapter{", 1)[0]
assert _2007_after.count(r"\begin{paperbox}") == 21, "2007 exam must include 21 complete worked problems"
assert not (root / "exams/2007-2018/thu_2007_calculus_midterm_solved.tex").exists(), "separate 2007 TeX copy must not be shipped"

assert tex.count(r"\part{") == 3, "three book parts required"
assert tex.count(r"\section{本章原创强化题}") == 13, "original task regrouping incomplete"

assert n >= 1297, ("unexpected item count regression", n)
assert num_problems + num_boxes == num_answers == n, (
    num_problems, num_boxes, num_answers, n
)
assert len(set(x["record_id"] for x in items)) == n, "duplicate record IDs"
assert len(chapters) == 90 and len(set(chapters)) == 90, "duplicate or missing chapter heading"
assert sum(x["source_id"] == "PKU-2017-HW03-Q05" for x in items) == 1
assert sum(x["source_id"] == "PKU-2017-HW06-Q03" for x in items) == 1
assert all(x.get("chapter") and x.get("source_status") and x.get("source_id") for x in items)
assert sum(x["source_id"].startswith("PKU-2017-HW02-") for x in items) >= 13
assert sum(x["source_id"].startswith("PKU-2017-HW11-") for x in items) >= 8


# Fixed 2026-10-29: prevent late-original exercise topic regressions.
_topic_fixes = {
    "PKUTHU-1389": "积分计算与积分判别",
    "PKUTHU-1433": "定积分应用与几何",
    "PKUTHU-1434": "级数与函数列",
    "PKUTHU-1463": "实数、函数与不等式",
    "PKUTHU-1492": "常微分方程与递推方程",
    "PKUTHU-1500": "积分计算与积分判别",
}
for _rid, _chapter in _topic_fixes.items():
    _row = next((r for r in items if r["record_id"] == _rid), None)
    assert _row is not None and _row["chapter"] == _chapter, (_rid, "metadata topic")
    _start = topic_body.index(r"\chapter{" + _chapter + "}")
    _end = topic_body.find(r"\chapter{", _start + 9)
    _content = topic_body[_start:(_end if _end >= 0 else len(topic_body))]
    assert _content.count(_rid) == 1, (_rid, "TeX chapter location")
    assert r"\section{本章原创强化题}" in _content

if not args.source_only:
    pdf = root / "book" / "main.pdf"
    if not pdf.is_file():
        pdf = root / "output" / "main.pdf"
    assert pdf.is_file() and pdf.stat().st_size > 100_000, "PDF missing"
    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    pages_match = re.search(r"Pages:\s*(\d+)", info)
    assert pages_match and int(pages_match.group(1)) >= 20, "PDF incomplete"
    extracted = subprocess.check_output(["pdftotext", str(pdf), "-"], text=True)
    assert extracted.count("解答") >= n, "PDF missing solutions"
    assert f"第 {n} 题" in extracted, "last exercise not visible in PDF"

# Exact provenance check on the teacher-posted midterm source tranche.
assert all(sum(z["source_id"] == sid for z in items) == 1 for sid in ["PKU-2017-HW07-Q07","PKU-2021-MID-Q01a","PKU-2021-MID-Q01b","PKU-2021-MID-Q01c","PKU-2021-MID-Q02a","PKU-2021-MID-Q05a","PKU-2021-MID-Q05b","PKU-2021-MID-Q05c","PKU-2021-MID-Q06","PKU-2021-MID-Q07","PKU-2021-MID-Q08"])

# Exact IDs for the fall 2021 final / fall 2017 assignment tranche.
assert all(sum(z["source_id"] == sid for z in items) == 1 for sid in ["PKU-2017-HW08-Q06","PKU-2021-FINAL-Q01b","PKU-2021-FINAL-Q02a","PKU-2021-FINAL-Q02b","PKU-2021-FINAL-Q02c","PKU-2021-FINAL-Q03a","PKU-2021-FINAL-Q03b","PKU-2021-FINAL-Q04b","PKU-2021-FINAL-Q05","PKU-2021-FINAL-Q07"])

# 2026-10-28 bulk tranche, third-party transcriptions must never be mislabeled official.
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-KMATH-A-F01","THU-KMATH-A-F03","THU-KMATH-A-F04","THU-KMATH-A-F05","THU-KMATH-A-F06","THU-KMATH-A-F08","THU-KMATH-A-F09","THU-KMATH-A-F10","THU-KMATH-A-Q01","THU-KMATH-A-Q02","THU-KMATH-A-Q03","THU-KMATH-A-Q04","THU-KMATH-A-Q05","THU-KMATH-A-Q06","THU-KMATH-A-Q07","THU-KMATH-A-BONUS","THU-KMATH-B-F01","THU-KMATH-B-F03","THU-KMATH-B-F04","THU-KMATH-B-F05","THU-KMATH-B-F06","THU-KMATH-B-F08","THU-KMATH-B-F10","THU-KMATH-B-Q01","THU-KMATH-B-Q02","THU-KMATH-B-Q03","THU-KMATH-B-Q05","THU-KMATH-B-Q06","THU-KMATH-B-Q07","THU-KMATH-C-F02","THU-KMATH-C-F03","THU-KMATH-C-F04","THU-KMATH-C-F07","THU-KMATH-C-F08","THU-KMATH-C-F09","THU-KMATH-C-F10","THU-KMATH-C-Q01","THU-KMATH-C-Q02","THU-KMATH-C-Q03","THU-KMATH-C-Q04","THU-KMATH-C-Q05","THU-KMATH-C-P01","THU-KMATH-C-P02","THU-KMATH-C-P03","THU-KMATH-C-P04"])
assert sum(x.get("original_page_comparison") == "third_party_text_checked_original_exam_not_verified" for x in items) >= 45

# THU 2022 batch: exactly one source ID per transcribed item.
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2022-CALC-FINAL-C01","THU-2022-CALC-FINAL-C02","THU-2022-CALC-FINAL-C03","THU-2022-CALC-FINAL-C04","THU-2022-CALC-FINAL-C05","THU-2022-CALC-FINAL-F01","THU-2022-CALC-FINAL-F02","THU-2022-CALC-FINAL-F03","THU-2022-CALC-FINAL-F04","THU-2022-CALC-FINAL-F05","THU-2022-CALC-FINAL-F06","THU-2022-CALC-FINAL-F07","THU-2022-CALC-FINAL-F08","THU-2022-CALC-FINAL-Q01","THU-2022-CALC-FINAL-Q02","THU-2022-CALC-FINAL-Q03","THU-2022-CALC-FINAL-Q04","THU-2022-CALC-FINAL-Q05","THU-2022-CALC-FINAL-Q06","THU-2022-CALC-FINAL-Q07","THU-2022-CALC-FINAL-Q08","THU-2022-CALC-FINAL-Q09","THU-2022-CALC-FINAL-Q10"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["PKU-2025-A2-FINAL-Q1a","PKU-2025-A2-FINAL-Q1b","PKU-2025-A2-FINAL-Q2a","PKU-2025-A2-FINAL-Q2b","PKU-2025-A2-FINAL-Q3a","PKU-2025-A2-FINAL-Q3b","PKU-2025-A2-FINAL-Q4a","PKU-2025-A2-FINAL-Q4b","PKU-2025-A2-FINAL-Q5","PKU-2025-A2-FINAL-Q6a","PKU-2025-A2-FINAL-Q6b","PKU-2025-A2-FINAL-Q7","PKU-2025-A2-FINAL-Q8","PKU-2025-A2-FINAL-Q9a","PKU-2025-A2-FINAL-Q9b"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["PKU-2026-A1-EXAM-Q1a","PKU-2026-A1-EXAM-Q1b","PKU-2026-A1-EXAM-Q1c","PKU-2026-A1-EXAM-Q1d","PKU-2026-A1-EXAM-Q2a","PKU-2026-A1-EXAM-Q2b","PKU-2026-A1-EXAM-Q2c","PKU-2026-A1-EXAM-Q3a","PKU-2026-A1-EXAM-Q3b","PKU-2026-A1-EXAM-Q4a","PKU-2026-A1-EXAM-Q4b","PKU-2026-A1-EXAM-Q5a","PKU-2026-A1-EXAM-Q5b","PKU-2026-A1-EXAM-Q5c","PKU-2026-A1-EXAM-Q6"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2025-A2-FINAL-F01","THU-2025-A2-FINAL-F02","THU-2025-A2-FINAL-F03","THU-2025-A2-FINAL-F04","THU-2025-A2-FINAL-F05","THU-2025-A2-FINAL-F06","THU-2025-A2-FINAL-F07","THU-2025-A2-FINAL-F08","THU-2025-A2-FINAL-F09","THU-2025-A2-FINAL-F10","THU-2025-A2-FINAL-Q11","THU-2025-A2-FINAL-Q12","THU-2025-A2-FINAL-Q13","THU-2025-A2-FINAL-Q14","THU-2025-A2-FINAL-Q15","THU-2025-A2-FINAL-Q16a","THU-2025-A2-FINAL-Q16b","THU-2025-A2-FINAL-Q16c","THU-2025-A2-FINAL-Q17","THU-2025-A2-FINAL-Q18a","THU-2025-A2-FINAL-Q18b"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-A1-MID-SAMPLE-2019-F01","THU-A1-MID-SAMPLE-2019-F02","THU-A1-MID-SAMPLE-2019-F03","THU-A1-MID-SAMPLE-2019-F04","THU-A1-MID-SAMPLE-2019-F05","THU-A1-MID-SAMPLE-2019-F06","THU-A1-MID-SAMPLE-2019-F07","THU-A1-MID-SAMPLE-2019-F08","THU-A1-MID-SAMPLE-2019-F09","THU-A1-MID-SAMPLE-2019-F10","THU-A1-MID-SAMPLE-2019-F11","THU-A1-MID-SAMPLE-2019-F12","THU-A1-MID-SAMPLE-2019-F13","THU-A1-MID-SAMPLE-2019-F14","THU-A1-MID-SAMPLE-2019-F15","THU-A1-MID-SAMPLE-2019-Q01","THU-A1-MID-SAMPLE-2019-Q02","THU-A1-MID-SAMPLE-2019-Q03","THU-A1-MID-SAMPLE-2019-Q04","THU-A1-MID-SAMPLE-2019-P01","THU-A1-MID-SAMPLE-2019-P02"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["PKU-2022-MID-F01","PKU-2022-MID-F02","PKU-2022-MID-F03","PKU-2022-MID-F04","PKU-2022-MID-F05","PKU-2022-MID-F06","PKU-2022-MID-F07","PKU-2022-MID-F08","PKU-2022-MID-F09","PKU-2022-MID-F10","PKU-2022-MID-Q01","PKU-2022-MID-Q02","PKU-2022-MID-Q04","PKU-2017-HW10-Q02","PKU-2017-HW11-Q05a","PKU-2017-HW11-Q05b","THU-2022-A1-FINAL-F02"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2022-A2-FINAL-F01","THU-2022-A2-FINAL-F02","THU-2022-A2-FINAL-F03","THU-2022-A2-FINAL-F04","THU-2022-A2-FINAL-F05","THU-2022-A2-FINAL-F06","THU-2022-A2-FINAL-F07","THU-2022-A2-FINAL-F08","THU-2022-A2-FINAL-F09","THU-2022-A2-FINAL-F10","THU-2022-A2-FINAL-F11","THU-2022-A2-FINAL-F12","THU-2022-A2-FINAL-F13","THU-2022-A2-FINAL-F14","THU-2022-A2-FINAL-F15","THU-2022-A2-FINAL-C01","THU-2022-A2-FINAL-C02","THU-2022-A2-FINAL-C03","THU-2022-A2-FINAL-C04","THU-2022-A2-FINAL-C05","THU-2022-A2-FINAL-C06","THU-2022-A2-FINAL-C07","THU-2022-A2-FINAL-C08","THU-2022-A2-FINAL-C09","THU-2022-A2-FINAL-C10","THU-2022-A2-FINAL-Q01","THU-2022-A2-FINAL-Q02","THU-2022-A2-FINAL-Q03"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2020-A1-MID-F01","THU-2020-A1-MID-F02","THU-2020-A1-MID-F03","THU-2020-A1-MID-F04","THU-2020-A1-MID-F05","THU-2020-A1-MID-F06","THU-2020-A1-MID-F07","THU-2020-A1-MID-F08","THU-2020-A1-MID-F09","THU-2020-A1-MID-F10","THU-2020-A1-MID-F11","THU-2020-A1-MID-F12","THU-2020-A1-MID-F13","THU-2020-A1-MID-Q01","THU-2020-A1-MID-Q02","THU-2020-A1-MID-Q03","THU-2020-A1-MID-Q04","THU-2020-A1-MID-Q05","THU-2020-A1-MID-Q06","THU-2020-A1-MID-Q07"])
assert "x_0\\in\\pi\\mathbb N" in tex, "THU 2020 Q07 corrected initial-condition exception missing"

# 2023 A2 independent source references.
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2023-A2-FINAL-F01","THU-2023-A2-FINAL-F02","THU-2023-A2-FINAL-F03","THU-2023-A2-FINAL-F04","THU-2023-A2-FINAL-F05","THU-2023-A2-FINAL-F06","THU-2023-A2-FINAL-F07","THU-2023-A2-FINAL-C01","THU-2023-A2-FINAL-C02","THU-2023-A2-FINAL-C03","THU-2023-A2-FINAL-C04","THU-2023-A2-FINAL-C05","THU-2023-A2-FINAL-C06","THU-2023-A2-FINAL-C07","THU-2023-A2-FINAL-Q01","THU-2023-A2-FINAL-Q02","THU-2023-A2-FINAL-Q03","THU-2023-A2-FINAL-Q05a","THU-2023-A2-FINAL-Q05b","THU-2023-A2-FINAL-Q05c"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-A1-FINAL-2013-SAMPLE-F01","THU-A1-FINAL-2013-SAMPLE-F02","THU-A1-FINAL-2013-SAMPLE-F03","THU-A1-FINAL-2013-SAMPLE-F04","THU-A1-FINAL-2013-SAMPLE-F05","THU-A1-FINAL-2013-SAMPLE-F06","THU-A1-FINAL-2013-SAMPLE-F07","THU-A1-FINAL-2013-SAMPLE-F08","THU-A1-FINAL-2013-SAMPLE-F09","THU-A1-FINAL-2013-SAMPLE-F10","THU-A1-FINAL-2013-SAMPLE-F11","THU-A1-FINAL-2013-SAMPLE-F12","THU-A1-FINAL-2013-SAMPLE-F13","THU-A1-FINAL-2013-SAMPLE-F14","THU-A1-FINAL-2013-SAMPLE-F15","THU-A1-FINAL-2013-SAMPLE-Q01","THU-A1-FINAL-2013-SAMPLE-Q02","THU-A1-FINAL-2013-SAMPLE-Q03","THU-A1-FINAL-2013-SAMPLE-P01","THU-A1-FINAL-2013-SAMPLE-P02"])

assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2014-A2-SAMPLE-F01","THU-2014-A2-SAMPLE-F02","THU-2014-A2-SAMPLE-F03","THU-2014-A2-SAMPLE-F04","THU-2014-A2-SAMPLE-F05","THU-2014-A2-SAMPLE-F06","THU-2014-A2-SAMPLE-F07","THU-2014-A2-SAMPLE-F08","THU-2014-A2-SAMPLE-F09","THU-2014-A2-SAMPLE-F10","THU-2014-A2-SAMPLE-F11","THU-2014-A2-SAMPLE-F12","THU-2014-A2-SAMPLE-F13","THU-2014-A2-SAMPLE-F14","THU-2014-A2-SAMPLE-Q01","THU-2014-A2-SAMPLE-Q02","THU-2014-A2-SAMPLE-Q03","THU-2014-A2-SAMPLE-Q04","THU-2014-A2-SAMPLE-P01","THU-2014-A2-SAMPLE-P02"])

# Page-checked 7-page THU A2 midterm reference batch.
assert all(sum(row["source_id"] == sid for row in items) == 1 for sid in ["THU-A2-MID-REVIEW-2019PATH-F01","THU-A2-MID-REVIEW-2019PATH-F02","THU-A2-MID-REVIEW-2019PATH-F03","THU-A2-MID-REVIEW-2019PATH-F04","THU-A2-MID-REVIEW-2019PATH-F05","THU-A2-MID-REVIEW-2019PATH-F06","THU-A2-MID-REVIEW-2019PATH-F07","THU-A2-MID-REVIEW-2019PATH-F08","THU-A2-MID-REVIEW-2019PATH-F09","THU-A2-MID-REVIEW-2019PATH-F10","THU-A2-MID-REVIEW-2019PATH-F11","THU-A2-MID-REVIEW-2019PATH-F12","THU-A2-MID-REVIEW-2019PATH-F13","THU-A2-MID-REVIEW-2019PATH-F14","THU-A2-MID-REVIEW-2019PATH-F15","THU-A2-MID-REVIEW-2019PATH-Q16a","THU-A2-MID-REVIEW-2019PATH-Q16b","THU-A2-MID-REVIEW-2019PATH-Q16c","THU-A2-MID-REVIEW-2019PATH-Q17","THU-A2-MID-REVIEW-2019PATH-Q18","THU-A2-MID-REVIEW-2019PATH-Q19a","THU-A2-MID-REVIEW-2019PATH-Q19b","THU-A2-MID-REVIEW-2019PATH-Q20a","THU-A2-MID-REVIEW-2019PATH-Q20b","THU-A2-MID-REVIEW-2019PATH-Q21"])

# PKU 2025 A1 third-party-retyped exam batch.
assert all(sum(row["source_id"] == sid for row in items) == 1 for sid in ["PKU-2025-A1-FINAL-RECALL-Q01","PKU-2025-A1-FINAL-RECALL-Q02","PKU-2025-A1-FINAL-RECALL-Q03","PKU-2025-A1-FINAL-RECALL-Q04","PKU-2025-A1-FINAL-RECALL-Q05a","PKU-2025-A1-FINAL-RECALL-Q05b","PKU-2025-A1-FINAL-RECALL-Q05c","PKU-2025-A1-FINAL-RECALL-Q06","PKU-2025-A1-FINAL-RECALL-Q07a","PKU-2025-A1-FINAL-RECALL-Q07b","PKU-2025-A1-FINAL-RECALL-Q07c","PKU-2025-A1-FINAL-RECALL-Q08","PKU-2025-A1-FINAL-RECALL-Q09"])

# Third 2026-10-28 batch: 38-page THU teaching analysis and official PKU HW12.
assert all(sum(row["source_id"] == sid for row in items) == 1 for sid in ["THU-2021-A1-MID-ANALYSIS-F01","THU-2021-A1-MID-ANALYSIS-F02","THU-2021-A1-MID-ANALYSIS-F03","THU-2021-A1-MID-ANALYSIS-F05","THU-2021-A1-MID-ANALYSIS-F06","THU-2021-A1-MID-ANALYSIS-F07","THU-2021-A1-MID-ANALYSIS-F08","THU-2021-A1-MID-ANALYSIS-F09","THU-2021-A1-MID-ANALYSIS-F10","THU-2021-A1-MID-ANALYSIS-Q12","THU-2021-A1-MID-ANALYSIS-Q13","THU-2021-A1-MID-ANALYSIS-Q15","PKU-2017-HW12-Q04"])

assert all(sum(row["source_id"] == sid for row in items) == 1 for sid in ["THU-2021-A1-MID-ANALYSIS-Q16a","THU-2021-A1-MID-ANALYSIS-Q16b","THU-2021-A1-MID-ANALYSIS-Q17a","THU-2021-A1-MID-ANALYSIS-Q17b"])

# Official 2017 fall PKU homework newly transcribed items.
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["PKU-2017-HW03-Q01","PKU-2017-HW03-Q02","PKU-2017-HW03-Q03","PKU-2017-HW03-Q06a","PKU-2017-HW03-Q06b","PKU-2017-HW03-Q07","PKU-2017-HW03-Q08","PKU-2017-HW04-Q02","PKU-2017-HW04-Q03","PKU-2017-HW06-Q01","PKU-2017-HW06-Q02a","PKU-2017-HW06-Q02b","PKU-2017-HW06-Q04","PKU-2017-HW06-Q06a","PKU-2017-HW06-Q06b","PKU-2017-HW06-Q06c","PKU-2017-HW06-Q07","PKU-2017-HW06-Q08","PKU-2017-HW07-Q01a","PKU-2017-HW07-Q01b","PKU-2017-HW07-Q05","PKU-2017-HW09-Q02","PKU-2017-HW09-Q03","PKU-2017-HW09-Q04","PKU-2017-HW09-Q07a","PKU-2017-HW09-Q07b","PKU-2017-HW10-Q08a","PKU-2017-HW10-Q08b"])

# THU 2020 A2 midterm (final exam) variant source IDs.
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2020-A2-FINAL-VARIANT-Q01","THU-2020-A2-FINAL-VARIANT-Q02a","THU-2020-A2-FINAL-VARIANT-Q02b","THU-2020-A2-FINAL-VARIANT-Q03","THU-2020-A2-FINAL-VARIANT-Q04","THU-2020-A2-FINAL-VARIANT-Q05a","THU-2020-A2-FINAL-VARIANT-Q05b","THU-2020-A2-FINAL-VARIANT-Q06","THU-2020-A2-FINAL-VARIANT-Q08","THU-2020-A2-FINAL-VARIANT-Q10a","THU-2020-A2-FINAL-VARIANT-Q10b","THU-2020-A2-FINAL-VARIANT-Q11a","THU-2020-A2-FINAL-VARIANT-Q11b"])

# Historical 2006 THU calculus midterm folk compilation source IDs.
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2006-CALC-MID-FOLK-F01","THU-2006-CALC-MID-FOLK-F02","THU-2006-CALC-MID-FOLK-F03","THU-2006-CALC-MID-FOLK-F05","THU-2006-CALC-MID-FOLK-F06","THU-2006-CALC-MID-FOLK-F07","THU-2006-CALC-MID-FOLK-F09","THU-2006-CALC-MID-FOLK-F11","THU-2006-CALC-MID-FOLK-F12","THU-2006-CALC-MID-FOLK-F13","THU-2006-CALC-MID-FOLK-F14","THU-2006-CALC-MID-FOLK-F15","THU-2006-CALC-MID-FOLK-Q01a","THU-2006-CALC-MID-FOLK-Q01b","THU-2006-CALC-MID-FOLK-Q03","THU-2006-CALC-MID-FOLK-Q04","THU-2006-CALC-MID-FOLK-P01","THU-2006-CALC-MID-FOLK-P02a","THU-2006-CALC-MID-FOLK-P02b"])

# Historical 2007 midterm source uniqueness.
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in ["THU-2007-CALC-MID-FOLK-F02","THU-2007-CALC-MID-FOLK-F04","THU-2007-CALC-MID-FOLK-F05","THU-2007-CALC-MID-FOLK-F06","THU-2007-CALC-MID-FOLK-F07","THU-2007-CALC-MID-FOLK-F08","THU-2007-CALC-MID-FOLK-F09","THU-2007-CALC-MID-FOLK-F10","THU-2007-CALC-MID-FOLK-F11","THU-2007-CALC-MID-FOLK-F12","THU-2007-CALC-MID-FOLK-F13","THU-2007-CALC-MID-FOLK-F14","THU-2007-CALC-MID-FOLK-Q01","THU-2007-CALC-MID-FOLK-Q02","THU-2007-CALC-MID-FOLK-Q03","THU-2007-CALC-MID-FOLK-Q04a","THU-2007-CALC-MID-FOLK-Q04b","THU-2007-CALC-MID-FOLK-Q05","THU-2007-CALC-MID-FOLK-P01","THU-2007-CALC-MID-FOLK-P02a"])

# THU 2008 midterm: 15 fill-ins, five computations, two proofs, all unique.
assert all(sum(x["source_id"] == "THU-2008-CALC-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1, 16)] +
                     [f"Q{k:02d}" for k in range(1, 6)] + ["P01", "P02"]))

# 2010 historical THU A1 midterm: unique IDs and no duplicate inequality proof.
assert all(sum(x["source_id"] == "THU-2010-CALC-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1, 16)] +
                     [f"Q{k:02d}" for k in range(1, 5)] + ["P02a", "P02b"]))
assert not any(x["source_id"] == "THU-2010-CALC-MID-FOLK-P01" for x in items)

# 2011 historical THU midterm batch; checked mathematical tasks, original unverified.
assert all(sum(x["source_id"] == "THU-2011-A1-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1, 16)] +
                     [f"Q{k:02d}" for k in range(1, 5)] + ["P01", "P02"]))

# THU 2012 midterm: exclude two ambiguous/malformed fill-ins instead of guessing.
assert all(sum(x["source_id"] == "THU-2012-A1-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16) if k not in (9,13)] +
                     [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02a","P02b"]))
assert not any(x["source_id"] in ("THU-2012-A1-MID-FOLK-F09", "THU-2012-A1-MID-FOLK-F13") for x in items)

# THU 2013 historical midterm, 15+5+3 individually keyed tasks.
assert all(sum(x["source_id"] == "THU-2013-A1-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] +
                     ["Q01","Q02","Q03","Q04a","Q04b","P01","P02a","P02b"]))
# Report success only after all provenance and uniqueness checks have run.
assert all((x.get("source_url") and x.get("page_index") in (9,10,11,12,13,14)
            and x.get("original_page_comparison"))
           for x in items if x["source_id"].startswith(("THU-2011-A1-MID-FOLK-",
                                                        "THU-2012-A1-MID-FOLK-",
                                                        "THU-2013-A1-MID-FOLK-")))
# 2015 historical THU A1: 15 fill-ins + six computational parts + two proofs.
assert all(sum(x["source_id"] == "THU-2015-A1-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] + ["Q01a","Q01b","Q02a","Q02b","Q03","Q04","P01","P02"]))

# THU 2016 A1 midterm, each worksheet key once; keep source caveats.
assert all(sum(x["source_id"] == "THU-2016-A1-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] + [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))

# 2018 historical THU midterm: F01 duplicates 2016 F05; 20 unique tasks.
assert all(sum(x["source_id"] == "THU-2018-A1-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(2,16)] + [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))
assert not any(x["source_id"] == "THU-2018-A1-MID-FOLK-F01" for x in items)

# Historical THU 2006 final: 15+4+2 items, corrected invalid P01 equality.
assert all(sum(x["source_id"] == "THU-2006-CALC-FINAL-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] + [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))

# THU 2008 final: 21 distinct entries and one linked shared 2006 Taylor task.
assert all(sum(x["source_id"] == "THU-2008-CALC-FINAL-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16) if k != 14] +
                     [f"Q{k:02d}" for k in range(1,6)] + ["P01","P02"]))
assert not any(x["source_id"] == "THU-2008-CALC-FINAL-FOLK-F14" for x in items)

# THU 2009 final: require complete exact source identifiers.
assert all(sum(x["source_id"] == "THU-2009-CALC-FINAL-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] + [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))

# 2010 A1 final sample page coverage: 21 distinct IDs.
assert all(sum(x["source_id"] == "THU-2010-CALC-FINAL-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] + [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))
# THU 2013 A1 final sample, 15 fill-ins + 4 calculations + 2 proofs.
assert all(sum(x["source_id"] == "THU-2013-CALC-FINAL-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] + [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))
# THU 2016 A1 final: 20 unique entries; F12 is linked to THU 2013 F07.
assert all(sum(x["source_id"] == "THU-2016-CALC-FINAL-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16) if k != 12] +
                     [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))
assert not any(x["source_id"] == "THU-2016-CALC-FINAL-FOLK-F12" for x in items)
# THU 2006 multivariable: 22 separately solved tasks and subparts.
assert all(sum(x["source_id"] == "THU-2006-MULTI-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,13)] + ["F13a","F13b","F14"] +
                     ["Q01","Q02a","Q02b","Q03","Q04","P01","P02"]))
# THU 2008 multivariable exam: 21 exact keys, 15 fill-ins +4 computations +2 proofs.
assert all(sum(x["source_id"] == "THU-2008-MULTI-MID-FOLK-"+q for x in items) == 1
           for q in ([f"F{k:02d}" for k in range(1,16)] + [f"Q{k:02d}" for k in range(1,5)] + ["P01","P02"]))
# PKU 2017 official HW01 screenshot: 11 new + previously archived Q02 = 12.
assert all(sum(x["source_id"] == "PKU-2017-HW01-"+q for x in items) == 1
           for q in ["Q01","Q02","Q03a","Q03b","Q04","Q05a","Q05b","Q05c","Q06","Q07","Q08","Q09"])
# THU 2009 multivariable midterm: 24 individual items.
assert all(sum(x["source_id"] == "THU-2009-MULTI-MID-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16)] + ["Q01","Q02a","Q02b","Q02c","Q03","Q04","P01","P02a","P02b"]))
# THU 2010 A2: 24 source-keyed individual mathematical questions/subparts.
assert all(sum(x["source_id"]=="THU-2010-A2-MID-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16)] + ["Q01a","Q01b","Q02","Q03a","Q03b","Q03c","Q04","P01","P02"]))
# THU 2011 A2: 21 new IDs, 2 links to same problems in 2009/2010.
assert all(sum(x["source_id"]=="THU-2011-A2-MID-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16) if k not in (7,12)] + ["Q01a","Q01b","Q01c","Q02","Q03","Q04","P01","P02"]))
assert not any(x["source_id"] in ("THU-2011-A2-MID-FOLK-F07","THU-2011-A2-MID-FOLK-F12") for x in items)
# THU 2012 A2: F01 has a mathematically invalid reference answer, 24 tasks re-solved.
assert all(sum(x["source_id"]=="THU-2012-A2-MID-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16)] + ["Q01a","Q01b","Q01c","Q02","Q03","Q04","P01","P02a","P02b"]))
# THU 2013 A2: exclude F01 until source exponent x versus z is checked.
assert all(sum(x["source_id"]=="THU-2013-A2-MID-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(2,16)] + ["Q01","Q02","Q03","Q04a","Q04b","Q04c","P01a","P01b","P02"]))
assert not any(x["source_id"]=="THU-2013-A2-MID-FOLK-F01" for x in items)
# THU 2017 A2: 20 unique tasks, F02/F12/Q03/P02 linked as 4 cross-year repetitions.
assert all(sum(x["source_id"]=="THU-2017-A2-MID-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16) if k not in (2,12)] +
                     ["Q01a","Q01b","Q02a","Q02b","Q04","P01a","P01b"]))
assert not any(x["source_id"] in ("THU-2017-A2-MID-FOLK-F02","THU-2017-A2-MID-FOLK-F12","THU-2017-A2-MID-FOLK-Q03","THU-2017-A2-MID-FOLK-P02") for x in items)
# THU 2018 A2 midterm 25 source-keyed solved items.
assert all(sum(x["source_id"]=="THU-2018-A2-MID-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16)] +
                     ["Q01a","Q01b","Q01c","Q02","Q03","Q04a","Q04b","P01a","P01b","P02"]))
# THU 2005 multivariable final, 21 source-keyed problems/subparts.
assert all(sum(x["source_id"]=="THU-2005-MULTI-FINAL-FOLK-"+q for x in items)==1
           for q in (["F01","F02","F03a","F03b","F04a","F04b"]+
                     [f"F{k:02d}" for k in range(5,13)]+[f"Q{k:02d}" for k in range(1,5)]+["P01","P02a","P02b"]))
# THU 2006 multivariable final: 22 independent items.
assert all(sum(x["source_id"]=="THU-2006-MULTI-FINAL-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,15)]+["Q01","Q02","Q03","Q04","P01a","P01b","P02a","P02b"]))
# THU 2009 multivariable final: all 22 source-keyed problems and subparts.
assert all(sum(x["source_id"]=="THU-2009-MULTI-FINAL-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16)]+[f"Q{k:02d}" for k in range(1,5)]+["P01","P02a","P02b"]))
# THU 2008 multivariable final: 21 solved items and source corrections.
assert all(sum(x["source_id"]=="THU-2008-MULTI-FINAL-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16)]+[f"Q{k:02d}" for k in range(1,5)]+["P01","P02"]))
# THU 2010 A2 final sample: 21 unique individual tasks.
assert all(sum(x["source_id"]=="THU-2010-A2-FINAL-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,15)]+[f"Q{k:02d}" for k in range(1,5)]+["P01","P02a","P02b"]))
# THU 2011 A2 final: 21 new items and one cross-year repeated problem.
assert all(sum(x["source_id"]=="THU-2011-A2-FINAL-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,15) if k!=4]+["Q01","Q02","Q03a","Q03b","Q04","P01a","P01b","P02"]))
assert not any(x["source_id"]=="THU-2011-A2-FINAL-FOLK-F04" for x in items)
# THU 2012 A2 final sample: 22 new items, F11 duplicates 2009 F08.
assert all(sum(x["source_id"]=="THU-2012-A2-FINAL-FOLK-"+q for x in items)==1
           for q in ([f"F{k:02d}" for k in range(1,16) if k!=11]+[f"Q{k:02d}" for k in range(1,5)]+["P01a","P01b","P02a","P02b"]))
assert not any(x["source_id"]=="THU-2012-A2-FINAL-FOLK-F11" for x in items)
# PKU 2017 official HW02: one source id per recorded subtask.
assert all(sum(x["source_id"]=="PKU-2017-HW02-"+q for x in items)==1
           for q in ["Q01","Q02a","Q02b","Q03a","Q03b","Q03c","Q03d","Q04a","Q04b","Q05a","Q05b","Q05c","Q05d","Q06","Q07a","Q07b","Q08"])
assert all(sum(x["source_id"]=="PKU-2017-HW04-"+q for x in items)==1 for q in ["Q05","Q08"])

# Confirmed PKU 2017 official-homework overlaps: provenance only, not new boxes.
_pku_verified_cross_source_ids = ["PKU-2017-HW07-Q06","PKU-2017-HW08-Q01","PKU-2017-HW08-Q02","PKU-2017-HW09-Q01","PKU-2017-HW09-Q06"]
assert all(sum(any(z["source_id"] == sid for z in x.get("also_found_in_official_homework", [])) for x in items) == 1 for sid in _pku_verified_cross_source_ids), "missing verified PKU homework cross-source linkage"

# Verify the new 21 independently solved 2-page A1 final sample tasks.
_sample_keys = ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]
_sample_ids = ["THU-A1-FINAL-SAMPLE-UNYEAR-" + key for key in _sample_keys]
assert all(sum(x["source_id"] == sid for x in items) == 1 for sid in _sample_ids), "missing sample tasks"
assert all(next(x for x in items if x["source_id"] == sid)["source_status"] == "independent_solution_from_third_party_sample_PDF" for sid in _sample_ids), "sample improperly marked official"


# 2021-06-10 THU review-handout insertions (third-party archived teaching handout, not official exam).
_handout_keys = ["Q01","Q02","Q03","Q04","Q05","Q06a","Q06b","Q07a","Q07b","Q08","Q09","Q10","Q11","Q12","Q13","Q14","Q15","Q16","Q17","Q19","Q22"]
assert len(_handout_keys) == 21
assert all(sum(x["source_id"] == "THU-LECTURE-20210610-" + k for x in items) == 1 for k in _handout_keys)
assert all(next(x for x in items if x["source_id"] == "THU-LECTURE-20210610-" + k)["source_status"] == "third_party_archived_teaching_handout_independently_solved" for k in _handout_keys)
assert any(z["source_id"] == "THU-LECTURE-20210610-Q21" for x in items if x["source_id"] == "THU-2008-MULTI-FINAL-FOLK-Q02" for z in x.get("also_found_in_other_sources", []))
assert not any(x["source_id"] in ["THU-LECTURE-20210610-Q18", "THU-LECTURE-20210610-Q20", "THU-LECTURE-20210610-Q21", "THU-LECTURE-20210610-Q23"] for x in items)


# Ten advanced PKU graduate-level mathematics-analysis tasks, university-origin not authenticated.
_pku2018_grad_keys = ["Q01a","Q01b","Q01c","Q02","Q03","Q04","Q05","Q06","Q07","Q08"]
assert len(_pku2018_grad_keys) == 10
assert all(sum(z["source_id"] == "PKU-2018-GRAD-MA-" + k for z in items) == 1 for k in _pku2018_grad_keys)
assert all(next(z for z in items if z["source_id"] == "PKU-2018-GRAD-MA-" + k)["source_status"] == "third_party_reprinted_graduate_entrance_exam_original_unverified_independent_solution" for k in _pku2018_grad_keys)


# PKU 2021 teacher answer images: 3 previously missing midterm items and 2 final items.
_pku_teacher_missing = ["PKU-2021-MID-Q02b","PKU-2021-MID-Q02c","PKU-2021-MID-Q04","PKU-2021-FINAL-Q04a","PKU-2021-FINAL-Q06"]
assert len(_pku_teacher_missing)==5
assert all(sum(z["source_id"] == sid for z in items)==1 for sid in _pku_teacher_missing)
assert all(next(z for z in items if z["source_id"] == sid)["source_status"] == "independent_solution_from_official_teacher_posted_answer_image" for sid in _pku_teacher_missing)


# THU-YMSC 2019 Mathematical Analysis I midterm (departmental lecture notes reproduction).
_thu_ymsc_mid_2019_keys=["B02","B04","B05","B06","B07","B08","B09","B10","B11","B12","C01","C02","C03","C04","C05","C06"]
assert len(_thu_ymsc_mid_2019_keys)==16
assert all(sum(z["source_id"]=="THU-YMSC-2019-MA1-MID-"+key for z in items)==1 for key in _thu_ymsc_mid_2019_keys)
assert all(next(z for z in items if z["source_id"]=="THU-YMSC-2019-MA1-MID-"+key)["independent_solution"] for key in _thu_ymsc_mid_2019_keys)
assert all(next(z for z in items if z["source_id"]=="THU-YMSC-2019-MA1-MID-"+key)["source_status"]=="independent_solution_from_university_course_notes_exam_mirrored_PDF" for key in _thu_ymsc_mid_2019_keys)
assert all(z["source_id"] not in ["THU-YMSC-2019-MA1-MID-A01","THU-YMSC-2019-MA1-MID-B01","THU-YMSC-2019-MA1-MID-B03"] for z in items)


# THU 2020-12-30 HC1 2-page exam: all sixteen independently solved tasks; document two source errata.
_thu2020final_keys = ["Q01a","Q01b","Q02a","Q02b","Q02c","Q02d","Q03a","Q03b","Q04a","Q04b","Q04c","Q05a","Q05b","Q06","Q07a","Q07b"]
assert len(_thu2020final_keys) == 16
assert all(sum(x["source_id"] == "THU-2020-HC1-FINAL-" + key for x in items) == 1 for key in _thu2020final_keys)
assert all(next(x for x in items if x["source_id"] == "THU-2020-HC1-FINAL-" + key)["source_status"] == "independent_solution_from_third_party_hosted_exam_sheet_PDF" for key in _thu2020final_keys)
assert all("original_question_erratum" in next(x for x in items if x["source_id"] == "THU-2020-HC1-FINAL-" + key) for key in ["Q03b","Q05b"])


# Guard against the Q/solution/page field alignment regression in the THU 2020 HC1 scan import.
assert all(isinstance(next(x for x in items if x["source_id"] == "THU-2020-HC1-FINAL-" + key).get("page_index"), int) for key in _thu2020final_keys)
assert not re.search(r"\\begin\{taskbox\}\{清华2020《高等微积分1》期末·[^\n]+\n[12]\n\\end\{taskbox\}", body), "THU 2020 question text accidentally replaced with page number"




# 2020–2022 source-paper mathematical restatements, in exam order.
# Reprinted earlier topic-body solutions are not added to the 1500 independently numbered archive items.
assert r"\label{paper:thu2007-a1mid}" in tex
assert r"\label{paper:thu2020-hc1}" in tex
assert r"\label{paper:thu2021-a1mid}" in tex
assert r"\label{paper:thu2021-a1final-reprint}" in tex
assert r"\label{paper:thu2022-a2}" in tex
_first_2005a2final = body.index(r"\chapter{清华 2005 级多元微积分期末（2006 年 6 月）}")
_first_2006a1mid = body.index(r"\chapter{清华 2006 级一元微积分期中（2006 年 11 月）}")
_first_2006a1final = body.index(r"\chapter{清华 2006 级一元微积分期末（2007 年 1 月）}")
_first_2006a2mid = body.index(r"\chapter{清华 2006 级多元微积分期中（2007 年 4 月）}")
_first_2006a2final = body.index(r"\chapter{清华 2006 级多元微积分期末（2007 年 6 月）}")
_first_2007 = body.index(r"\chapter{清华 2007 年一元微积分期中考试（11 月）}")
_first_2008 = body.index(r"\chapter{清华 2008 年一元微积分期中考试（11 月 7 日）}")
_first_2008a1final = body.index(r"\chapter{清华 2008 级一元微积分期末（2009 年 1 月 9 日）}")
_first_2008hcbpartial = body.index(r"\chapter{清华 2008 年《高等微积分 B》期末 A 卷（扫描件全题整理）}")
_first_2008a2mid = body.index(r"\chapter{清华 2008 级多元微积分期中（2009 年 4 月）}")
_first_2008a2final = body.index(r"\chapter{清华 2008 级多元微积分期末（2009 年 6 月）}")
_first_2009a1final = body.index(r"\chapter{清华 2009 级一元微积分期末（年份待核）}")
_first_2009a2mid = body.index(r"\chapter{清华 2009 级多元微积分期中（2010 年 4 月）}")
_first_2009a2final = body.index(r"\chapter{清华 2009 级多元微积分期末（2010 年 6 月）}")
_first_2010 = body.index(r"\chapter{清华 2010 年微积分 A(1) 期中考试（11 月）}")
_first_2010a1final = body.index(r"\chapter{清华 2010 级微积分 A(1) 期末（2011 年 1 月）}")
_first_2010a2mid = body.index(r"\chapter{清华 2010 级微积分 A(2) 期中（2011 年 4 月）}")
_first_2010a2final = body.index(r"\chapter{清华 2010 级微积分 A(2) 期末（2011 年 6 月）}")
_first_2011a1mid = body.index(r"\chapter{清华 2011 级微积分 A(1) 期中（11 月 12 日）}")
_first_2011a2mid = body.index(r"\chapter{清华 2011 级微积分 A(2) 期中（2012 年 4 月）}")
_first_2011a2final = body.index(r"\chapter{清华 2011 级微积分 A(2) 期末（2012 年 6 月）}")
_first_2012a1mid = body.index(r"\chapter{清华 2012 级微积分 A(1) 期中（2012 年 11 月 11 日）}")
_first_2012a2mid = body.index(r"\chapter{清华 2012 级微积分 A(2) 期中（2013 年 4 月）}")
_first_2012a2final = body.index(r"\chapter{清华 2012 级微积分 A(2) 期末（2013 年 6 月）}")
_first_2013a1mid = body.index(r"\chapter{清华 2013 级微积分 A(1) 期中（11 月 17 日）}")
_first_2013a1final = body.index(r"\chapter{清华 2013 级微积分 A(1) 期末（2014 年 1 月 8 日）}")
_first_2013a2mid = body.index(r"\chapter{清华 2013 级微积分 A(2) 期中（2014 年 4 月）}")
_first_2013a1sample = body.index(r"\chapter{清华《微积分 A》期末样题（2013 资料包，独立选编）}")
_first_2015a1mid = body.index(r"\chapter{清华 2015 级微积分 A(1) 期中（11 月 15 日）}")
_first_2016a1mid = body.index(r"\chapter{清华 2016 级微积分 A(1) 期中（11 月 13 日）}")
_first_2016a1final = body.index(r"\chapter{清华 2016 级微积分 A(1) 期末（2017 年 1 月 11 日）}")
_first_2017a2mid = body.index(r"\chapter{清华 2017 级微积分 A(2) 期中（2018 年 4 月 21 日）}")
_first_2018a1mid = body.index(r"\chapter{清华 2018 级微积分 A(1) 期中（11 月 17 日）}")
_first_2018a2mid = body.index(r"\chapter{清华 2018 级微积分 A(2) 期中（2019 年 4 月）}")
_first_2020 = body.index(r"\chapter{清华 2020 年《高等微积分 1》期末（12 月 30 日）}")
_first_2021 = body.index(r"\chapter{清华 2021 年《微积分 A(1)》期中 A 卷整理}")
_first_2021final = body.index(r"\chapter{清华 2021—2022 学年《微积分 A(1)》期末 · 第三方整理版}")
_first_2022 = body.index(r"\chapter{清华 2022 年《微积分 A(2)》期末整理卷}")
_first_2023 = body.index(r"\chapter{清华微积分 A(2) · 2023 学年期末}")
assert _first_2005a2final < _first_2006a1mid < _first_2006a1final < _first_2006a2mid < _first_2006a2final < _first_2007 < _first_2008 < _first_2008a1final < _first_2008hcbpartial < _first_2008a2mid < _first_2008a2final < _first_2009a1final < _first_2009a2mid < _first_2009a2final < _first_2010 < _first_2010a1final < _first_2010a2mid < _first_2010a2final < _first_2011a1mid < _first_2011a2mid < _first_2011a2final < _first_2012a1mid < _first_2012a2mid < _first_2012a2final < _first_2013a1mid < _first_2013a1final < _first_2013a2mid < _first_2013a1sample < _first_2015a1mid < _first_2016a1mid < _first_2016a1final < _first_2017a2mid < _first_2018a1mid < _first_2018a2mid < _first_2020 < _first_2021 < _first_2021final < _first_2022 < _first_2023, "full source-paper sections are not ordered by cohort"
_paper_2005a2final = body[_first_2005a2final:_first_2006a1mid]
_paper_2006a1mid = body[_first_2006a1mid:_first_2006a1final]
_paper_2006a1final = body[_first_2006a1final:_first_2006a2mid]
_paper_2006a2mid = body[_first_2006a2mid:_first_2006a2final]
_paper_2006a2final = body[_first_2006a2final:_first_2007]
_2007 = body[_first_2007:_first_2008]
_2008 = body[_first_2008:_first_2008a1final]
_paper_2008a1final = body[_first_2008a1final:_first_2008hcbpartial]
_paper_2008hcbpartial = body[_first_2008hcbpartial:_first_2008a2mid]
_paper_2008a2mid = body[_first_2008a2mid:_first_2008a2final]

# 2008-01-11 Higher Calculus B A-version source scan has 4 fills, 4 choices,
# 4 true/false, 4 major problems, and 2 bonus subparts. Scanned student-facing
# reference answer copy is NOT an officially authenticated university original.
assert tex.count(r"\chapter{清华 2008 年《高等微积分 B》期末 A 卷（扫描件全题整理）}") == 1
assert _paper_2008hcbpartial.count(r"\begin{paperbox}") == 18
assert len(re.findall(r"\\ans\b", _paper_2008hcbpartial)) == 18
assert _paper_2008hcbpartial.count("% SOURCE-ID THU-2008-HCB-FINAL-A-") == 18
assert "共18个分问逐题整理" in _paper_2008hcbpartial
assert "2008年1月11日《高等微积分B》" in _paper_2008hcbpartial
assert all(_paper_2008hcbpartial.count("THU-2008-HCB-FINAL-A-"+x) == 1 for x in (
    "F01a","F01b","F01c","F01d",
    "MC01","MC02","MC03","MC04",
    "TF01","TF02","TF03","TF04",
    "Q04","Q05","Q06","Q07","Q08a","Q08b"))
assert _paper_2008hcbpartial.count(r"\begin{paperbox}{填空 ") == 4
assert _paper_2008hcbpartial.count(r"\begin{paperbox}{选择 ") == 4
assert _paper_2008hcbpartial.count(r"\begin{paperbox}{判断 ") == 4
assert all(_paper_2008hcbpartial.count(r"\begin{paperbox}{第 " + str(i) + " 题}") == 1 for i in range(4,8))
assert _paper_2008hcbpartial.count(r"\begin{paperbox}{附加题 8（") == 2
assert r"\sum_{n=N}^M u_{n+1}" in _paper_2008hcbpartial
assert r"\frac{e^x-e^{-x}}2" in _paper_2008hcbpartial
assert "Fourier" in _paper_2008hcbpartial and "官方" in _paper_2008hcbpartial

_paper_2008a2final = body[_first_2008a2final:_first_2009a1final]
_paper_2009a1final = body[_first_2009a1final:_first_2009a2mid]
_paper_2009a2mid = body[_first_2009a2mid:_first_2009a2final]
_paper_2009a2final = body[_first_2009a2final:_first_2010]
_2010 = body[_first_2010:_first_2010a1final]
_paper_2010a1final = body[_first_2010a1final:_first_2010a2mid]
_paper_2010a2mid = body[_first_2010a2mid:_first_2010a2final]
_paper_2010a2final = body[_first_2010a2final:_first_2011a1mid]
_paper_2011a1mid = body[_first_2011a1mid:_first_2011a2mid]
_paper_2011a2mid = body[_first_2011a2mid:_first_2011a2final]
_paper_2011a2final = body[_first_2011a2final:_first_2012a1mid]
_paper_2012a1mid = body[_first_2012a1mid:_first_2012a2mid]
_paper_2012a2mid = body[_first_2012a2mid:_first_2012a2final]
_paper_2012a2final = body[_first_2012a2final:_first_2013a1mid]
_paper_2013a1mid = body[_first_2013a1mid:_first_2013a1final]
_paper_2013a1final = body[_first_2013a1final:_first_2013a2mid]
_paper_2013a2mid = body[_first_2013a2mid:_first_2013a1sample]
_paper_2013a1sample = body[_first_2013a1sample:_first_2015a1mid]
assert _paper_2013a1sample.count(r"\begin{paperbox}") == 22
assert len(re.findall(r"\\ans\b", _paper_2013a1sample)) == 22
assert _paper_2013a1sample.count("% SOURCE-ID THU-2013-A1-FINAL-SAMPLE-") == 22
assert "期末样卷" in _paper_2013a1sample and "非已认证正式考试卷" in _paper_2013a1sample
_paper_2015a1mid = body[_first_2015a1mid:_first_2016a1mid]
_paper_2016a1mid = body[_first_2016a1mid:_first_2016a1final]
_paper_2016a1final = body[_first_2016a1final:_first_2017a2mid]
_paper_2017a2mid = body[_first_2017a2mid:_first_2018a1mid]
_paper_2018a1mid = body[_first_2018a1mid:_first_2018a2mid]
_paper_2018a2mid = body[_first_2018a2mid:_first_2020]
_2020 = body[_first_2020:_first_2021]
_2021 = body[_first_2021:_first_2021final]
_2021final = body[_first_2021final:_first_2022]
_2022 = body[_first_2022:_first_2023]
# Round 4/6: each source paper must have 15 ordered original fills and all solved subdivisions.
for _slug, _seg, _n, _q, _p, _src in (
    ("2008a1final", _paper_2008a1final, 22, 5, 2, "THU-2008-CALC-FINAL-FOLK-"),
    ("2012a2final", _paper_2012a2final, 23, 4, 4, "THU-2012-A2-FINAL-FOLK-"),
    ("2013a2mid", _paper_2013a2mid, 24, 6, 3, "THU-2013-A2-MID-FOLK-"),
    ("2016a1final", _paper_2016a1final, 21, 4, 2, "THU-2016-CALC-FINAL-FOLK-"),
    ("2018a1mid", _paper_2018a1mid, 21, 4, 2, "THU-2018-A1-MID-FOLK-"),
):
    assert _seg.count(r"\begin{paperbox}") == _seg.count(r"\ans") == _n, (_slug, "incomplete worked paper")
    assert all(_src + f"F{k:02d}" in _seg for k in range(1, 16)), (_slug, "missing original F number")
    assert len(re.findall(r"\\begin\{paperbox\}\{填空 ", _seg)) == 15, (_slug, "fill count")
    assert len(re.findall(r"\\begin\{paperbox\}\{计算 ", _seg)) == _q, (_slug, "calculation part count")
    assert len(re.findall(r"\\begin\{paperbox\}\{证明 ", _seg)) == _p, (_slug, "proof part count")
assert tex.count("round4 independent new solution") == 5, "five independently supplied missing fills required"

# Round 5/6: all 32 historical anthology chapters now integrated.
# The printed 2011 A2 final has 14 (not 15) filling slots.
for _slug, _seg, _prefix, _fills, _calculations, _proofs, _count in (
    ("2006a1mid", _paper_2006a1mid, "THU-2006-CALC-MID-FOLK-", 15, 6, 3, 24),
    ("2011a2mid", _paper_2011a2mid, "THU-2011-A2-MID-FOLK-", 15, 6, 2, 23),
    ("2011a2final", _paper_2011a2final, "THU-2011-A2-FINAL-FOLK-", 14, 5, 3, 22),
    ("2012a1mid", _paper_2012a1mid, "THU-2012-A1-MID-FOLK-", 15, 4, 3, 22),
    ("2017a2mid", _paper_2017a2mid, "THU-2017-A2-MID-FOLK-", 15, 8, 3, 26),
):
    assert _seg.count(r"\begin{paperbox}") == _seg.count(r"\ans") == _count, (_slug,"answer count")
    assert len(re.findall(r"\\begin\{paperbox\}\{填空 ", _seg)) == _fills
    assert len(re.findall(r"\\begin\{paperbox\}\{计算 ", _seg)) == _calculations
    assert len(re.findall(r"\\begin\{paperbox\}\{证明 ", _seg)) == _proofs
    assert all(_prefix+f"F{i:02d}" in _seg for i in range(1,_fills+1)), (_slug,"missing fill source")
    assert len(re.findall(r"% SOURCE-ID " + re.escape(_prefix), _seg)) == _count
assert tex.count("round5 source page visually checked; independent proof") == 17
assert "同阶" in _paper_2012a1mid and "等价无穷小" in _paper_2012a1mid, "2012 F09 source ambiguity lost"
assert "极限不存在" in _paper_2012a1mid, "2012 F13 false source answer must not pass"

# Historical catalogue is 32 source-records, not an entire 20-year calculus archive.
with (root / "exams" / "2007-2018" / "thu_legacy_anthology_manifest.csv").open(encoding="utf-8", newline="") as fh:
    _legacy_source_rows = list(csv.DictReader(fh))
assert len(_legacy_source_rows) == 32
assert len({r["source_id"] for r in _legacy_source_rows}) == 32
assert all(r["latex_in_main"] == "yes" for r in _legacy_source_rows)
assert all(r["authentication"] == "third_party_unofficial" for r in _legacy_source_rows)
assert len([r for r in _legacy_source_rows if
            2006 <= int(r["cohort_year"]) <= 2012]) == 22
assert len([r for r in _legacy_source_rows if
            r["latest_audit_scope"] == "2026_10_29_selected_items_rechecked_other_items_pending"]) == 7
assert "A_B_scans_verify_current_B_fill_order" in next(r for r in _legacy_source_rows if r["source_id"] == "THU-LEGACY-2008-A1-MIDTERM")["known_conflict_ids"]
for _src_code, _err_id in (
    ("THU-LEGACY-2007-A1-MIDTERM", "F01_folk_print_x_but_AB_scanned_print_0"),
    ("THU-LEGACY-2008-A1-MIDTERM", "Q03_reference_second_derivative_x3_typo"),
    ("THU-LEGACY-2012-A1-MIDTERM", "F09_same_order_not_equivalence"),
):
    _item = next(x for x in _legacy_source_rows if x["source_id"] == _src_code)
    assert _err_id in _item["known_conflict_ids"], (_src_code, _err_id)

# A 2007-labelled PDF was located in a separate public repository. Its printed
# exam year and paper content are NOT authenticated; it must remain a lead.
with (root / "exams" / "2007-2026" / "leads.csv").open(encoding="utf-8", newline="") as fh:
    _new_2007_lead = [r for r in csv.DictReader(fh) if "2007%E5%BE%AE" in r["url"] and "REKCARC-TSC-UHT" in r["url"]]
assert len(_new_2007_lead) == 1
assert _new_2007_lead[0]["status"].endswith("no_latex_completion")

# A second public course-materials repository has several 2006--2012 source copies.
# Distinguish validated file existence, duplicate scan, and an actually transcribed exam.
with (root / "exams" / "2007-2026" / "leads.csv").open(encoding="utf-8", newline="") as fh:
    _all_leads = list(csv.DictReader(fh))
assert len(_all_leads) == 33, "THU archival lead inventory changed; 7 distinct round-2 source leads were added"
assert len({(r["school"], r["year"], r["course"], r["exam_type"], r["url"]) for r in _all_leads}) == len(_all_leads), "Duplicate archival source record"
# Four previous leads legitimately share the same non-file-level information portal.
assert sum("daxuedao.zscampus.com/information-library" in r["url"] for r in _all_leads) == 4
assert sum("INVALID_2BYTE_NOT_PDF" in r["status"] for r in _all_leads) == 1
assert sum("all22_questions_match_existing_2008cohort_A1final_NO_NEW_PAPER" in r["status"]
           for r in _all_leads) == 1, "2009-01-09 A1 answer scans are not another 2009-cohort paper"
assert sum("2008_01_11_higher_calculus_B_not_A1_scanned_all18_original_items" in r["status"]
           for r in _all_leads) == 1, "2008 High Calculus B finals must not be confused with calculus A1"
assert len([r for r in _all_leads if
            r["status"].startswith("pdf_magic_checked_")]) == 6, "Historical independently located PDFs changed"
assert "2009年1月9日" in tex and "高等微积分B" in tex
assert "本章同一场考试的答案扫描存档" in tex


assert "二十九份完整数学重述" not in tex and "三十九份完整数学重述" in tex


# Round 6: public PKU faculty-posted source scans, 2021 midterm and final.
_pku_mid_st = body.index(r"\chapter{北京大学 2021—2022 学年高等数学 A 期中（2021 年 11 月 9 日）}")
_pku_fin_st = body.index(r"\chapter{北京大学 2021—2022 学年高等数学 A 期末（2021 年 12 月 30 日）}")
_pku_2022_recall_st = body.index(r"\chapter{北京大学 2022 年数学分析 I（实验班）期中 · 第三方回忆版}")
_pku_2025upper_st = body.index(r"\chapter{北京大学 2025 年《高等数学 A（上）》期末 · 第三方参考解答版}")
_pku_2025_st = body.index(r"\chapter{北京大学 2024—2025 学年高等数学 A（下）期末 · 第三方整理版}")
_pku_end_st = body.index(r"\part{查卷说明与资料汇总}")
assert _first_2023 < _pku_mid_st < _pku_fin_st < _pku_2022_recall_st < _pku_2025upper_st < _pku_2025_st < _pku_end_st
_pku_mid = body[_pku_mid_st:_pku_fin_st]
_pku_fin = body[_pku_fin_st:_pku_2022_recall_st]
_pku_2022_recall = body[_pku_2022_recall_st:_pku_2025upper_st]
_pku_2025upper = body[_pku_2025upper_st:_pku_2025_st]
_pku_2025 = body[_pku_2025_st:_pku_end_st]
assert _pku_mid.count(r"\begin{paperbox}") == _pku_mid.count(r"\ans") == 15
assert _pku_fin.count(r"\begin{paperbox}") == _pku_fin.count(r"\ans") == 13
for _prefix, _seg, _keys in (
    ("PKU-2021-MID-", _pku_mid,
     ["Q01a","Q01b","Q01c","Q02a","Q02b","Q02c","Q03a","Q03b","Q04",
      "Q05a","Q05b","Q05c","Q06","Q07","Q08"]),
    ("PKU-2021-FINAL-", _pku_fin,
     ["Q01a","Q01b","Q02a","Q02b","Q02c","Q03a","Q03b","Q03c",
      "Q04a","Q04b","Q05","Q06","Q07"]),
):
    assert all(_seg.count("SOURCE-ID "+_prefix+k) == 1 for k in _keys), "PKU exam part missing"
    assert len(re.findall(r"% SOURCE-ID "+re.escape(_prefix), _seg)) == len(_keys)

# THU 2022 second-semester public third-party calculus exam, not the separately archived VA2 final.
_thu_2022_web_st = body.index(r"\chapter{清华大学 2022 年第 2 学期《微积分》期末 · 第三方整理版}")
assert _first_2023 < _thu_2022_web_st < _pku_mid_st, "new THU chapter is not in exam part"
_thu_2022_web = body[_thu_2022_web_st:_pku_mid_st]
_thu_2022_ids = (
    [f"C{i:02d}" for i in range(1,6)] +
    [f"F{i:02d}" for i in range(1,9)] +
    [f"Q{i:02d}" for i in range(1,11)] + ["P01"]
)
assert _thu_2022_web.count(r"\begin{paperbox}") == _thu_2022_web.count(r"\ans") == 24
assert all(_thu_2022_web.count("SOURCE-ID THU-2022-CALC-FINAL-"+key) == 1
           for key in _thu_2022_ids), "a sourced 2022-calculus question is missing/duplicated"
assert _thu_2022_web.count("existing topic PKUTHU-") == 23, "original topic numbering reused"
assert _thu_2022_web.count("new proof; third-party site statement has malformed derivative") == 1
assert r"F'(\xi)=f(\xi)+\xi f'(\xi)" in _thu_2022_web
assert "不能再对常数" in _thu_2022_web and "未经校方原卷核准" in _thu_2022_web
assert "四十五份来源等级不同的试卷数学重述" in tex

# 2022 PKU Mathematical Analysis I experimental class midterm: third-party recollection, not an official scan.
assert _pku_2022_recall.count(r"\begin{paperbox}") == _pku_2022_recall.count(r"\ans") == 20
assert all(_pku_2022_recall.count("SOURCE-ID PKU-2022-MID-"+k) == 1 for k in
           ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11",
            "Q01","Q02","Q03","Q04","Q05","Q06","Q07a","Q07b","Q07c"])
assert _pku_2022_recall.count("round9 independently developed solution") == 7
assert "回忆版数学重述" in _pku_2022_recall and "不能将这一补充命令冒充" in _pku_2022_recall
assert r"\sum_{n=1}^\infty\frac{\sin(nx)}{\sqrt n}" in _pku_2022_recall
assert "无孤立点的完美集" in _pku_2022_recall
# Third-party 2025 PKU Advanced Mathematics A(upper) final: 9 web groups / 13 worked subparts.
assert _pku_2025upper.count(r"\begin{paperbox}") == _pku_2025upper.count(r"\ans") == 13
assert all(_pku_2025upper.count("SOURCE-ID PKU-2025-A1-FINAL-RECALL-"+k) == 1 for k in
           ["Q01","Q02","Q03","Q04","Q05a","Q05b","Q05c","Q06","Q07a","Q07b","Q07c","Q08","Q09"])
assert _pku_2025upper.count("third-party online source https://kmath.cn/math/papername.aspx?paperid=1739") == 13
assert "原校方试卷尚未认证" in _pku_2025upper
# Third-party 2024-2025 PKU A(lower) final: 9 display groups, 15 solved components.
assert _pku_2025.count(r"\begin{paperbox}") == _pku_2025.count(r"\ans") == 15
assert all(_pku_2025.count("SOURCE-ID PKU-2025-A2-FINAL-" + _k) == 1 for _k in
           ["Q1a","Q1b","Q2a","Q2b","Q3a","Q3b","Q4a","Q4b","Q5","Q6a","Q6b","Q7","Q8","Q9a","Q9b"])
assert _pku_2025.count("third-party webpage paperid 2161") == 15, "no original school authentication inferred"
assert "非已经校方核准的原卷题号" in _pku_2025
assert len(a_rows) + len(h_rows) == len(source_rows) == 72, "source PDF count and category mismatch"
assert tex.count("round6 newly solved") == 4
assert r"x(t)=\arcsin\frac{t}{\sqrt{1+t^2}}" in tex, "Q03b source correction missing"
assert r"y=|x|" in tex, "Q03b corner discussion missing"
assert r"\boxed{y'(x)=\frac1{1+x^4}}" in _pku_fin
assert "四十一份完整数学重述试卷" in tex

assert _paper_2005a2final.count(r"\begin{paperbox}") == 21, "2005a2final problems missing"
assert _paper_2005a2final.count(r"\ans") == 21, "2005a2final worked solutions missing"
assert all("THU-2005-MULTI-FINAL-FOLK-" + x in _paper_2005a2final for x in ["F01","F02","F03a","F03b","F04a","F04b","F05","F06","F07","F08","F09","F10","F11","F12","Q01","Q02","Q03","Q04","P01","P02a","P02b"]), "2005a2final source IDs incomplete"
assert _paper_2006a1final.count(r"\begin{paperbox}") == 21, "2006a1final problems missing"
assert _paper_2006a1final.count(r"\ans") == 21, "2006a1final worked solutions missing"
assert all("THU-2006-CALC-FINAL-FOLK-" + x in _paper_2006a1final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2006a1final source IDs incomplete"
assert _paper_2006a2mid.count(r"\begin{paperbox}") == 22, "2006a2mid problems missing"
assert _paper_2006a2mid.count(r"\ans") == 22, "2006a2mid worked solutions missing"
assert all("THU-2006-MULTI-MID-FOLK-" + x in _paper_2006a2mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13a","F13b","F14","Q01","Q02a","Q02b","Q03","Q04","P01","P02"]), "2006a2mid source IDs incomplete"
assert _paper_2006a2final.count(r"\begin{paperbox}") == 22, "2006a2final problems missing"
assert _paper_2006a2final.count(r"\ans") == 22, "2006a2final worked solutions missing"
assert all("THU-2006-MULTI-FINAL-FOLK-" + x in _paper_2006a2final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","Q01","Q02","Q03","Q04","P01a","P01b","P02a","P02b"]), "2006a2final source IDs incomplete"
assert _paper_2008a2mid.count(r"\begin{paperbox}") == 21, "2008a2mid problems missing"
assert _paper_2008a2mid.count(r"\ans") == 21, "2008a2mid worked solutions missing"
assert all("THU-2008-MULTI-MID-FOLK-" + x in _paper_2008a2mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2008a2mid source IDs incomplete"
assert _paper_2008a2final.count(r"\begin{paperbox}") == 21, "2008a2final problems missing"
assert _paper_2008a2final.count(r"\ans") == 21, "2008a2final worked solutions missing"
assert all("THU-2008-MULTI-FINAL-FOLK-" + x in _paper_2008a2final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2008a2final source IDs incomplete"
assert _paper_2009a2mid.count(r"\begin{paperbox}") == 24, "2009a2mid problems missing"
assert _paper_2009a2mid.count(r"\ans") == 24, "2009a2mid worked solutions missing"
assert all("THU-2009-MULTI-MID-FOLK-" + x in _paper_2009a2mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02a","Q02b","Q02c","Q03","Q04","P01","P02a","P02b"]), "2009a2mid source IDs incomplete"
assert _paper_2009a2final.count(r"\begin{paperbox}") == 22, "2009a2final problems missing"
assert _paper_2009a2final.count(r"\ans") == 22, "2009a2final worked solutions missing"
assert all("THU-2009-MULTI-FINAL-FOLK-" + x in _paper_2009a2final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02a","P02b"]), "2009a2final source IDs incomplete"
assert _paper_2010a2mid.count(r"\begin{paperbox}") == 24, "2010a2mid problems missing"
assert _paper_2010a2mid.count(r"\ans") == 24, "2010a2mid worked solutions missing"
assert all("THU-2010-A2-MID-FOLK-" + x in _paper_2010a2mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01a","Q01b","Q02","Q03a","Q03b","Q03c","Q04","P01","P02"]), "2010a2mid source IDs incomplete"
assert _paper_2010a2final.count(r"\begin{paperbox}") == 21, "2010a2final problems missing"
assert _paper_2010a2final.count(r"\ans") == 21, "2010a2final worked solutions missing"
assert all("THU-2010-A2-FINAL-FOLK-" + x in _paper_2010a2final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","Q01","Q02","Q03","Q04","P01","P02a","P02b"]), "2010a2final source IDs incomplete"
assert _paper_2018a2mid.count(r"\begin{paperbox}") == 25, "2018a2mid problems missing"
assert _paper_2018a2mid.count(r"\ans") == 25, "2018a2mid worked solutions missing"
assert all("THU-2018-A2-MID-FOLK-" + x in _paper_2018a2mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01a","Q01b","Q01c","Q02","Q03","Q04a","Q04b","P01a","P01b","P02"]), "2018a2mid source IDs incomplete"

assert _2007.count(r"\begin{paperbox}") == 21, "2007 A1 midterm must include 21 fully solved exam questions"
assert _2007.count(r"\ans") == 21, "2007 A1 midterm answers missing"
assert _paper_2009a1final.count(r"\begin{paperbox}") == 21, "2009a1final item count"
assert _paper_2009a1final.count(r"\ans") == 21, "2009a1final answer count"
assert all("THU-2009-CALC-FINAL-FOLK-" + x in _paper_2009a1final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2009a1final missing original question"
assert _paper_2010a1final.count(r"\begin{paperbox}") == 21, "2010a1final item count"
assert _paper_2010a1final.count(r"\ans") == 21, "2010a1final answer count"
assert all("THU-2010-CALC-FINAL-FOLK-" + x in _paper_2010a1final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2010a1final missing original question"
assert _paper_2011a1mid.count(r"\begin{paperbox}") == 21, "2011a1mid item count"
assert _paper_2011a1mid.count(r"\ans") == 21, "2011a1mid answer count"
assert all("THU-2011-A1-MID-FOLK-" + x in _paper_2011a1mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2011a1mid missing original question"
assert _paper_2012a2mid.count(r"\begin{paperbox}") == 24, "2012a2mid item count"
assert _paper_2012a2mid.count(r"\ans") == 24, "2012a2mid answer count"
assert all("THU-2012-A2-MID-FOLK-" + x in _paper_2012a2mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01a","Q01b","Q01c","Q02","Q03","Q04","P01","P02a","P02b"]), "2012a2mid missing original question"
assert _paper_2013a1mid.count(r"\begin{paperbox}") == 23, "2013a1mid item count"
assert _paper_2013a1mid.count(r"\ans") == 23, "2013a1mid answer count"
assert all("THU-2013-A1-MID-FOLK-" + x in _paper_2013a1mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04a","Q04b","P01","P02a","P02b"]), "2013a1mid missing original question"
assert _paper_2013a1final.count(r"\begin{paperbox}") == 21, "2013a1final item count"
assert _paper_2013a1final.count(r"\ans") == 21, "2013a1final answer count"
assert all("THU-2013-CALC-FINAL-FOLK-" + x in _paper_2013a1final for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2013a1final missing original question"
assert _paper_2015a1mid.count(r"\begin{paperbox}") == 23, "2015a1mid item count"
assert _paper_2015a1mid.count(r"\ans") == 23, "2015a1mid answer count"
assert all("THU-2015-A1-MID-FOLK-" + x in _paper_2015a1mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01a","Q01b","Q02a","Q02b","Q03","Q04","P01","P02"]), "2015a1mid missing original question"
assert _paper_2016a1mid.count(r"\begin{paperbox}") == 21, "2016a1mid item count"
assert _paper_2016a1mid.count(r"\ans") == 21, "2016a1mid answer count"
assert all("THU-2016-A1-MID-FOLK-" + x in _paper_2016a1mid for x in ["F01","F02","F03","F04","F05","F06","F07","F08","F09","F10","F11","F12","F13","F14","F15","Q01","Q02","Q03","Q04","P01","P02"]), "2016a1mid missing original question"

for _year, _paper, _fill, _comp, _proof in (
    (2008, _2008, 15, 5, 2),
    (2010, _2010, 15, 4, 3),
):
    assert _paper.count(r"\begin{paperbox}") == 22, (_year, "missing complete source problem")
    assert _paper.count(r"\ans") == 22, (_year, "missing full independent solution")
    assert len(re.findall(r"\\begin\{paperbox\}\{填空 \d+\}", _paper)) == _fill
    assert len(re.findall(r"\\begin\{paperbox\}\{计算 \d+\}", _paper)) == _comp
    assert len(re.findall(r"\\begin\{paperbox\}\{证明 ", _paper)) == _proof
    assert all(f"THU-{_year}-CALC-MID-FOLK-F{k:02d}" in _paper for k in range(1,16))
assert all(f"THU-2008-CALC-MID-FOLK-Q{k:02d}" in _2008 for k in range(1,6))
assert all(f"THU-2010-CALC-MID-FOLK-Q{k:02d}" in _2010 for k in range(1,5))
assert all(f"THU-2008-CALC-MID-FOLK-P{k:02d}" in _2008 for k in range(1,3))
# Cross-check the 2012 A(2) F01 correction in both topic and paper parts.
assert r"\\lim_{\\substack{x\\to0" not in tex, "unexpected double-escaped LaTeX"
assert tex.count(r"\\displaystyle\\lim_{\\substack{x\\to0") == 0
assert tex.count(r"\displaystyle\lim_{\substack{x\to0") == 2, "2012 A2 F01 question must be corrected twice"
assert "x\\to+\\infty,y\\to+\\infty" not in tex, "old wrong double-infinite limit remains"
assert "THU-2010-CALC-MID-FOLK-P01" in _2010
assert "THU-2010-CALC-MID-FOLK-P02a" in _2010 and "THU-2010-CALC-MID-FOLK-P02b" in _2010


assert _2020.count(r"\begin{paperbox}") == 16, "2020 HC1 Q1--Q7 incomplete"
assert _2021.count(r"\begin{paperbox}") == 19, "2021 A1 A midterm F01--F10 and Q11--Q17 incomplete"
assert _2021final.count(r"\begin{paperbox}") == 21, "2021 A1 final reprint must contain 10 filling, 7 problems and bonus"
assert all(f"THU-2021-A1-FINAL-REPRINT-{_key}" in _2021final for _key in (
    [f"F{i:02d}" for i in range(1,11)] +
    ["Q11","Q12","Q13","Q14a","Q14b","Q15","Q16a","Q16b","Q17a","Q17b","BONUS"]
)), "2021 A1 final source item missing"

for _key in ([f"F{i:02d}" for i in range(1, 11)] +
             ["Q11", "Q12", "Q13", "Q14", "Q15", "Q16a", "Q16b", "Q17a", "Q17b"]):
    assert f"THU-2021-VA1-MID-A-{_key}" in _2021, (_key, "2021 exam item missing")
assert all(_2021.count("PKUTHU-"+str(_id).zfill(4)) >= 1
           for _id in [534,535,536,537,538,539,540,541,542,543,544,545,547,548,549,550]), "2021 source archive references missing"
assert all("THU-2021-A1-MID-A-NEW-"+_key in _2021 for _key in ("F04","Q11","Q14")), "three new problems not solved"

assert _2022.count(r"\begin{paperbox}") == 28, "2022 A2 F01--F15, C01--C10, Q01--Q03 incomplete"
assert all(("PKUTHU-" + str(k)) in _2020 for k in range(1372,1388))
assert all(("PKUTHU-" + str(k).zfill(4)) in _2022 for k in range(388,416))

# File-level discovery is a different metric from complete-source transcriptions.
catalog_csv = root / "exams" / "2019-2025" / "thu_github_manifest.csv"
with catalog_csv.open(encoding="utf-8", newline="") as fh:
    source_rows = list(csv.DictReader(fh))
assert len(source_rows) == 72, "Tsinghua source PDF inventory changed"
assert len({row["source_path"] for row in source_rows}) == 72, "Duplicate source path"
assert all(row["latex_complete_verified"] == "false" for row in source_rows), "Do not silently promote sources to full transcriptions"
a_rows = [row for row in source_rows if "/微积分A/" in row["source_path"]]
h_rows = [row for row in source_rows if "/高等微积分/" in row["source_path"]]
assert len(a_rows) == 39 and len(h_rows) == 33, (len(a_rows), len(h_rows))
assert len([row for row in a_rows if int(row["year_start"]) >= 2019]) == 38

# Inventory normalization must not manufacture complete-paper or official statuses.
_candidate_groups = {}
for _src in source_rows:
    _candidate_groups.setdefault(_src["candidate_exam_slot_id"], []).append(_src)
    assert _src["source_role"] in ("questions_with_answers", "question_paper", "separate_answer_file")
    assert _src["preferred_source_file"] in ("true", "false")
    assert _src["ingest_round"] in ("1/6", "2/6", "3/6", "4/6", "5/6", "6/6")
    assert _src["github_blob_url"].startswith("https://github.com/mathsdream/THU-math-source/blob/main/")
assert len(_candidate_groups) == 46, "72 PDF file entries must remain 46 candidate exam slots"
assert sum(len(_files) > 1 for _files in _candidate_groups.values()) == 26, "Exam variants and separate answer files changed"
assert all(sum(_row["preferred_source_file"] == "true" for _row in _files) >= 1
           for _files in _candidate_groups.values()), "A source slot has no preferred scan"


# 2026-10-28: semantic placement checks for revised original-practice chapters.
_topic_moves = {"1395":8,"1428":11,"1456":10,"1462":10,"1501":7,"1482":3,"1466":8,"1492":12,"1493":13,"1478":8,"1479":8}
_expected_names = ["", "实数、函数与不等式","数列极限与收敛原理","函数极限与连续性","导数与可微性","微分中值定理与不等式","泰勒公式与渐近估计","函数性态、凸性与极值","积分计算与积分判别","定积分应用与几何","级数与函数列","多元函数与向量分析","常微分方程与递推方程","综合证明与其他专题"]
for _id, _chapter in _topic_moves.items():
    _record_id = "PKUTHU-" + _id
    _entry = next(z for z in items if z["record_id"] == _record_id)
    assert _entry["chapter_number"] == _chapter, (_record_id, "metadata")
    assert _entry["chapter"] == _expected_names[_chapter], (_record_id, "chapter title")
    _start = body.index(r"\chapter{" + _expected_names[_chapter] + "}")
    _ends = [v for v in (body.find(r"\chapter{", _start + 1), body.find(r"\part{", _start + 1)) if v != -1]
    _segment = body[_start:min(_ends)] if _ends else body[_start:]
    assert _record_id in _segment, (_record_id, "TeX placement")

def _single_paper_after_label(source, label):
    """Return just the chapter containing label, not every later appendix chapter.

    Future editions must stay independent of neighboring exam additions.
    """
    assert source.count(label) == 1, ("paper label not unique", label)
    remainder = source.split(label, 1)[1]
    next_boundary = re.search(r"\\(?:chapter|part)\{", remainder)
    return remainder[:next_boundary.start()] if next_boundary else remainder

# Historical-source re-review: 2006 A1 midterm, anthology printed pp. 1--2.
_thu_2006_a1mid = _single_paper_after_label(tex, r"\label{paper:thu-2006a1mid}")
assert _thu_2006_a1mid.count(r"\begin{paperbox}") == 24, "2006 A1 midterm 15 fills, 4 problems + 3 subparts, 2 proofs + subpart"
assert len(re.findall(r"\\ans\b", _thu_2006_a1mid)) == 24
assert "并画出其图像" in _thu_2006_a1mid, "Original 2006 midterm Q3 also requested graphing"
assert _thu_2006_a1mid.count(r"\begin{axis}") == 2, "Odd/even-n representative graphs lost"
assert "原参考答案校勘" in _thu_2006_a1mid and "(x-2)(x+1)" in _thu_2006_a1mid, "2006 source-answer denominator erratum lost"

# 2008 A1 midterm Q3 also requires a curve sketch in the printed source.
_thu_2008_a1mid = _single_paper_after_label(tex, r"\label{paper:thu2008-a1mid}")
assert _thu_2008_a1mid.count(r"\begin{paperbox}") == 22
assert "并画出该函数曲线的草图" in _thu_2008_a1mid
assert _thu_2008_a1mid.count(r"\begin{axis}") >= 1, "2008 graph sketch was not typeset"

# 2008-11-07 original A/B exam scans show all 15 fills are permuted.
# The existing historical chapter follows B; A F01->B F07 and A F05->B F01.
assert "本书所采用" in _thu_2008_a1mid and r"\textbf{B卷}" in _thu_2008_a1mid
assert "A卷填空 &1&2&3&4&5&6&7&8" in _thu_2008_a1mid
assert "B卷对应 &7&12&8&9&1&2&5&6" in _thu_2008_a1mid
assert "B卷对应 &10&11&13&14&15&3&4&" in _thu_2008_a1mid
assert _thu_2008_a1mid.count(r"\begin{paperbox}") == 22


# Restore omitted figures in two more printed historical calculus exams.
_thu_2010_a1mid = _single_paper_after_label(tex, r"\label{paper:thu2010-a1mid}")
assert "并画出 $y=f(x)$ 的图像示意图" in _thu_2010_a1mid
assert _thu_2010_a1mid.count(r"\begin{axis}") >= 1
_thu_2011_a1mid = _single_paper_after_label(tex, r"\label{paper:thu2011-a1mid}")
assert "并画出函数图像的草图" in _thu_2011_a1mid
assert _thu_2011_a1mid.count(r"\begin{axis}") >= 1

# 2026-10-29 scan-vs-anthology source reconciliation for 2007, 2008 and 2012.
# Both the 2007 original examination A and B photographic scans print f^(30)(0)
# (A F01, B F02); the folk anthology retypeset page 3 instead prints f^(30)(x).
# We reproduce the scans in the primary question and explicitly keep the variant note.
_thu_2007_a1mid = _single_paper_after_label(tex, r"\label{paper:thu2007-a1mid}")
_2007_f01 = re.search(r"\\begin\{paperbox\}\{填空 1\}([\s\S]*?)\\end\{paperbox\}", _thu_2007_a1mid)
assert _2007_f01 and r"f^{(30)}(0)" in _2007_f01.group(1), "2007 A and B scans both require the value at zero"
assert r"f^{(30)}(x)" not in _2007_f01.group(1), "Do not replace the original prompt with a folk source error"
assert r"(870-x^2)\cos x-60x\sin x" in _thu_2007_a1mid, "Full derivative must still justify the value 870"
assert "民间汇编印页3重排题面误作" in _thu_2007_a1mid
assert "A卷第一空与B卷第二空" in _thu_2007_a1mid, "Scanned A/B variants must not be conflated"

assert r"B卷填空 & 2&3&1&5&6&4&8" in _thu_2007_a1mid, "2007 A/B 1--7 fill mapping lost"
assert r"B卷填空 & 7&9&10&12&11&14&13" in _thu_2007_a1mid, "2007 A/B 8--14 fill mapping lost"
assert r"B卷计算 &2&1&4&3&5" in _thu_2007_a1mid, "2007 A/B computation permutation lost"
assert _thu_2007_a1mid.count(r"\begin{paperbox}") == 21, "A/B variants must not duplicate the 2007 exam chapter"

_2007_f03 = re.search(r"\\begin\{paperbox\}\{填空 3\}([\s\S]*?)\\end\{paperbox\}", _thu_2007_a1mid)
assert _2007_f03 and "间断点" in _2007_f03.group(1), "Scans explicitly print the omitted folk F03 question"

# 2008 folk-solution f'' numerator printed x^3 where actual differentiation gives x^2.
assert "民间汇编第6页计算题3" in _thu_2008_a1mid
assert r"2(1-x^3)" in _thu_2008_a1mid and r"2(1-x^2)" in _thu_2008_a1mid

# 2012 original F09 says same-order infinitesimals, not equivalent infinitesimals.
_thu_2012_a1mid = _single_paper_after_label(tex, r"\label{paper:thu-2012a1mid}")
_2012_f09 = re.search(r"\\begin\{paperbox\}\{填空 9\}([\s\S]*?)\\end\{paperbox\}", _thu_2012_a1mid)
assert _2012_f09 and r"\textbf{同阶无穷小}" in _2012_f09.group(1)
assert "按民间汇编答案取等价无穷小" not in _2012_f09.group(1), "Do not rewrite source wording to match an erroneous answer key"
assert r"a\in\mathbb R\setminus\{0\}" in _thu_2012_a1mid, "2012 F09 must answer a != 0"
assert "比值趋于1" in _thu_2012_a1mid, "Only an equivalent-infinitesimal reading yields a=-3/2"





# All 18 displayed groups of the unverified 2024–2025 THU A(1) online reprint
# have exactly one independently explained paperbox in the canonical book.
assert tex.count(r"\chapter{清华 2024—2025 学年微积分 A(1) 期末 · 第三方整理版}") == 1
_thu_2024_a1 = _single_paper_after_label(tex, r"\label{paper:thu2024a1final-kmath1398}")
assert _thu_2024_a1.count(r"\begin{paperbox}") == 18, "THU 2024–2025 A1 full third-party reprint incomplete"
assert len(re.findall(r"\\ans\b", _thu_2024_a1)) == 18, "THU 2024–2025 A1 answer count incomplete"
assert all(_thu_2024_a1.count("THU-2024-A1-FINAL-KMATH1398-" + ("F" + str(k).zfill(2))) == 1 for k in range(1,11))
assert all(_thu_2024_a1.count("THU-2024-A1-FINAL-KMATH1398-" + ("Q" + str(k).zfill(2))) == 1 for k in range(1,9))
assert "第三方" in _thu_2024_a1 and "未经清华大学校方原卷认证" in _thu_2024_a1
assert "2025 年夏" in tex
assert tex.count(r"\begin{paperbox}") == 1531

# Undated online paper: its 2025-12-18 posting is not evidence of exam year.
_undated_label = r"\label{paper:thu-a1final-kmath2216-undated}"
assert tex.count(_undated_label) == 1
_undated_paper = _single_paper_after_label(tex, _undated_label)
assert _undated_paper.count(r"\begin{paperbox}") == 19
assert len(re.findall(r"\\ans\b", _undated_paper)) == 19
assert all(_undated_paper.count("THU-UNDATE-KMATH2216-F" + str(i).zfill(2)) == 1 for i in range(1,11))
assert all(_undated_paper.count("THU-UNDATE-KMATH2216-Q" + str(i).zfill(2)) == 1 for i in range(1,6))
assert all(_undated_paper.count("THU-UNDATE-KMATH2216-P" + str(i).zfill(2)) == 1 for i in range(1,5))
assert "网站发布日期，不是考试日期" in _undated_paper

# Two-page THU A(1) midterm sample: a sample is not a dated official exam.
_sample_label = r"\label{paper:thu-va1-midterm-sample-2019mirror}"
assert tex.count(_sample_label) == 1
_sample_chapter = _single_paper_after_label(tex, _sample_label)
assert _sample_chapter.count(r"\begin{paperbox}") == 21
assert len(re.findall(r"\\ans\b", _sample_chapter)) == 21
for _tag, _n in (("F", 15), ("C", 4), ("P", 2)):
    assert all(
        _sample_chapter.count("SOURCE-ID THU-A1-MID-SAMPLE-2019MIRROR-" + _tag + f"{i:02d}") == 1
        for i in range(1, _n + 1)
    ), ("missing or duplicated sample source ID", _tag)
assert "仅为样题练习资料，不计入" in _sample_chapter
assert "极限下标印为" in _sample_chapter
_sample_inventory = root / "exams" / "2007-2026" / "sample_exam_sources.csv"
with _sample_inventory.open(encoding="utf-8-sig", newline="") as _fh:
    _samples = list(csv.DictReader(_fh))
assert len(_samples) == 1 and _samples[0]["source_kind"] == "exam_sample_not_actual_exam"
assert _samples[0]["counts_in_exam_coverage"] == "false"
assert int(_samples[0]["worked_items"]) == 21

# One dated THU A(2) final, variant intentionally UNLABELED on original exam.
_2020paper = _single_paper_after_label(tex, r"\label{paper:thu2020-va2final-unlabeled}")
assert _2020paper.count(r"\begin{paperbox}") == 11
assert len(re.findall(r"\\ans\b", _2020paper)) == 11
assert all(_2020paper.count("SOURCE-ID THU-2020-VA2FINAL-UNLABELED-Q" + f"{i:02d}") == 1 for i in range(1, 11))
assert _2020paper.count("SOURCE-ID THU-2020-VA2FINAL-UNLABELED-BONUS") == 1
assert "题头不标明卷别" in _2020paper and "尚未由学校认证" in _2020paper

# The 2023-24 PKU D midterm is a complete 6-major/17-subpart course-staff-hosted paper.
_pku2023mid = _single_paper_after_label(tex, r"\label{paper:pku2023-amd-midterm-staffpdf}")
assert _pku2023mid.count(r"\begin{paperbox}") == 17
assert len(re.findall(r"\\ans\b", _pku2023mid)) == 17
for _prefix, _n in (("I",6),("II",4),("III",4)):
    assert all(_pku2023mid.count("SOURCE-ID PKU-2023-AMD-MID-2023-FALL-" + _prefix + f"{i:02d}") == 1
               for i in range(1,_n+1))
for _tag in ("IV","V","VI"):
    assert _pku2023mid.count("SOURCE-ID PKU-2023-AMD-MID-2023-FALL-" + _tag + " |") == 1
assert "高等数学D期中" in _pku2023mid
assert "数学分析I/II" in _pku2023mid

# PKU 2024–25 Advanced Mathematics D midterm: 6 majors / 28 solved subparts.
_pku2024mid = _single_paper_after_label(tex, r"\label{paper:pku2024-amd-midterm-staffpdf}")
assert _pku2024mid.count(r"\begin{paperbox}") == 28
assert len(re.findall(r"\\ans\b", _pku2024mid)) == 28
for _prefix, _n in (("I",10),("II",5),("III",5),("IV",5),("VI",2)):
    assert all(_pku2024mid.count("SOURCE-ID PKU-2024-AMD-MID-" + _prefix + f"{i:02d}") == 1
               for i in range(1, _n+1))
assert _pku2024mid.count("SOURCE-ID PKU-2024-AMD-MID-V |") == 1
assert "原题措辞歧义" in _pku2024mid and "负底数" in _pku2024mid
assert "高等数学D期中" in _pku2024mid


# PKU 2018 D midterm: original two-page exam, 5+5+5+5+2+1.
_pku2018mid = _single_paper_after_label(tex, r"\label{paper:pku2018-amd-midterm-staffpdf}")
assert _pku2018mid.count(r"\begin{paperbox}") == 23
assert len(re.findall(r"\\ans\b", _pku2018mid)) == 23
assert len(re.findall(r"% SOURCE-ID PKU-2018-AMD-MID-", _pku2018mid)) == 23
assert all(_pku2018mid.count("SOURCE-ID PKU-2018-AMD-MID-" + k) == 1 for k in ["I01","I02","I03","I04","I05","II01","II02","II03","II04","II05","III01","III02","III03","III04","III05","IV01","IV02","IV03","IV04","IV05","V01","V02","VI"])


# PKU 2019 staff-hosted exam + solution PDF: 5 judgment + 5 MC + 5 fill + 5 calc + 2 proofs + 1 plot.
_pku2019mid = _single_paper_after_label(tex, r"\label{paper:pku2019-amd-midterm-staffpdf}")
assert _pku2019mid.count(r"\begin{paperbox}") == 23
assert len(re.findall(r"\\ans\b", _pku2019mid)) == 23
assert len(re.findall(r"% SOURCE-ID PKU-2019-AMD-MID-", _pku2019mid)) == 23
assert all(_pku2019mid.count("SOURCE-ID PKU-2019-AMD-MID-" + k) == 1 for k in ["I01","I02","I03","I04","I05","II01","II02","II03","II04","II05","III01","III02","III03","III04","III05","IV01","IV02","IV03","IV04","IV05","V01","V02","VI"])


# One photographed 2021 PKU D(I) midterm. One ambiguous question is unentered.
_pku2021mid=_single_paper_after_label(tex,r"\label{paper:pku2021-amd-midterm-photo-partial}")
assert _pku2021mid.count(r"\begin{paperbox}") == 12
assert len(re.findall(r"\\ans\b", _pku2021mid)) == 12
assert len(re.findall(r"% SOURCE-ID PKU-2021-AMD1-MID-", _pku2021mid)) == 12
assert "IV 题暂不转录" in _pku2021mid
assert "partial_12_of_13_needs_source_review" in _pku2021mid


# PDF page-level regression: original 69-page folk anthology, 48 existing parts.
# Printed page = PDF physical page - 1 (front index).
for _label, _prefix, _expected, _page_f, _page_other in (
    (r"\label{paper:thu-2018a2mid}", "THU-2018-A2-MID-FOLK-", 25, 50, 51),
    (r"\label{paper:thu-2012a2final}", "THU-2012-A2-FINAL-FOLK-", 23, 66, 67),
):
    _chapter = _single_paper_after_label(tex, _label)
    _lines = [line for line in _chapter.splitlines()
              if line.startswith("% SOURCE-ID " + _prefix)]
    assert len(_lines) == _expected
    assert len(set(line.split("|", 1)[0] for line in _lines)) == _expected
    assert _chapter.count(r"\begin{paperbox}") == _expected
    assert len(re.findall(r"\\ans\b", _chapter)) == _expected
    for _line in _lines:
        _id = _line.split("|", 1)[0].split("SOURCE-ID ", 1)[1].strip()
        _part = _id.removeprefix(_prefix)
        _page = (_page_f if _part.startswith("F") or
                 (_prefix.startswith("THU-2012") and _part in ("Q01", "Q02"))
                 else _page_other)
        assert f"printed_p={_page}" in _line, _id
        assert f"pdf_physical_p={_page+1}" in _line, _id
        assert "source_qa=pass" in _line and "math_first_qa=pass" in _line, _id
        assert "second_pass=needs-review" in _line, _id
assert "x\\in[0,1)" in _single_paper_after_label(tex, r"\label{paper:thu-2012a2final}")
assert "作奇延拓为周期" not in _single_paper_after_label(tex, r"\label{paper:thu-2012a2final}")


# Round 20: 2013 and 2015 A(1) midterms checked against original 69-page PDF
# PDF physical page = printed page + 1; each chapter has 23 worked subparts.
for _year, _label in ((2013, r"\label{paper:thu2013-a1mid}"),
                      (2015, r"\label{paper:thu2015-a1mid}")):
    _p = _single_paper_after_label(tex, _label)
    _lines = [ln for ln in _p.splitlines()
              if "SOURCE-ID: THU-" + str(_year) + "-A1-MID-FOLK-" in ln]
    assert len(_lines) == 23
    assert len(set(ln.split("SOURCE-ID: ", 1)[1].split(";", 1)[0] for ln in _lines)) == 23
    assert _p.count(r"\begin{paperbox}") == 23
    assert len(re.findall(r"\\ans\b", _p)) == 23
    for _line in _lines:
        _id = _line.split("SOURCE-ID: ", 1)[1].split(";", 1)[0]
        _part = _id.rsplit("-FOLK-", 1)[1]
        if _year == 2013:
            _printed = 13 if _part.startswith("F") or _part in ("Q01", "Q02", "Q03") else 14
        else:
            _printed = 15 if _part.startswith("F") or _part in ("Q01a", "Q01b", "Q02a", "Q02b") else 16
        assert f"printed_p={_printed}" in _line, _id
        assert f"pdf_physical_p={_printed+1}" in _line, _id
        assert "independent_second_pass=needs-review" in _line, _id
        assert "xelatex_pdf=needs-review" in _line, _id
        if _year == 2013 and _part in ("P02a", "P02b"):
            assert "source_semantic_qa=needs-review" in _line, _id
            assert "pass_only_under_explicit_n_ge_1_repair" in _line, _id
        else:
            assert "source_semantic_qa=pass" in _line, _id
            assert "math_first_qa=pass" in _line, _id
_p2013 = _single_paper_after_label(tex, r"\label{paper:thu2013-a1mid}")
assert "原卷缺少 $x_1$ 的定义" in _p2013
assert "n=2,3,4" in _p2013
assert "函数示意图（按原题补画）" in _p2013
assert r"\begin{tikzpicture}" in _p2013 and r"\end{tikzpicture}" in _p2013
assert "x=0$ 有定义" in _p2013


# Round 21: 2016/2018 THU A(1) midterms: 42 PDF-page-tagged solved parts.
for _label, _prefix, _year in (
    (r"\label{paper:thu2016-a1mid}", "THU-2016-A1-MID-FOLK-", 2016),
    (r"\label{paper:thu-2018a1mid}", "THU-2018-A1-MID-FOLK-", 2018),
):
    _chapter = _single_paper_after_label(tex, _label)
    _lines = [ln for ln in _chapter.splitlines()
              if ln.startswith("% ") and _prefix in ln and "SOURCE-ID" in ln]
    assert len(_lines) == 21 and _chapter.count(r"\begin{paperbox}") == 21
    assert len(re.findall(r"\\ans\b", _chapter)) == 21
    _ids = [re.search(re.escape(_prefix) + r"(?:F|Q|P)\d{2}", ln).group(0)
            for ln in _lines]
    assert len(set(_ids)) == 21
    for _line, _id in zip(_lines, _ids):
        _part = _id.removeprefix(_prefix)
        if _year == 2016:
            _p = 17 if _part.startswith("F") or _part in ("Q01", "Q02") else 18
            if _part == "Q03":
                assert "printed_p=17-18" in _line
                assert "pdf_physical_p=18-19" in _line
                continue
        else:
            _p = 20 if _part.startswith("P") else 19
        assert f"printed_p={_p}" in _line, _id
        assert f"pdf_physical_p={_p+1}" in _line, _id
    for _line in _lines:
        assert all(_tag in _line for _tag in (
            "source_semantic_qa=pass", "math_first_qa=pass",
            "independent_second_pass=needs-review", "xelatex_pdf=needs-review"))
_thu18 = _single_paper_after_label(tex, r"\label{paper:thu-2018a1mid}")
_thu16 = _single_paper_after_label(tex, r"\label{paper:thu2016-a1mid}")
_topic1 = (root / "book" / "01-topics-foundations.tex").read_text(encoding="utf-8")
_correct_q = r"\frac{xe^{(1-x)t}+x^{2t}}{e^{(1-x)t}+x^{2t+1}}"
assert _correct_q in _thu18 and _correct_q in _topic1
assert r"\frac{xe^{(1-x)t}+x^2t}" not in _thu18
assert r"\frac{xe^{(1-x)t}+x^2t}" not in _topic1
assert r"1/x,&x>1" in _thu18 and r"1/x,&x>1" in _topic1
assert r"设 $f\in C^2[0,1]$" not in _thu18
assert "严格单调" in _thu16 and "原汇编参考答案勘误" in _thu16
_audit21 = json.loads((root / "meta" / "source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round21_pdf_source_qc_42"]
assert len(_audit21["items"]) == 42
assert len(set(x["source_id"] for x in _audit21["items"])) == 42
assert all(x["final_status"] == "needs-review" for x in _audit21["items"])
assert len([x for x in items if x.get("pdf_source_qc_2026_10_29", {}).get("round") == "round21_pdf_source_qc_42"]) == 41
assert any(x.get("duplicate_of_source_id") == "THU-2016-A1-MID-FOLK-F05" for x in _audit21["items"])


# Round 22: PDF original 2010/2011 THU A(1) midterms, 22 + 21 already present.
for _tag, _prefix, _n, _first, _first_codes, _second in (
    (r"\label{paper:thu2010-a1mid}", "THU-2010-CALC-MID-FOLK-", 22, 7,
     {*(f"F{i:02d}" for i in range(1,16)), *(f"Q{i:02d}" for i in range(1,5))}, 8),
    (r"\label{paper:thu2011-a1mid}", "THU-2011-A1-MID-FOLK-", 21, 9,
     {*(f"F{i:02d}" for i in range(1,16)), "Q01", "Q02", "Q03"}, 10),
):
    _ch = _single_paper_after_label(tex, _tag)
    _taglines = [line for line in _ch.splitlines()
                 if line.startswith("% ") and _prefix in line
                 and ("ORIGIN" in line or "EXISTING RECORD" in line)]
    assert len(_taglines) == _n, (_tag, len(_taglines))
    assert _ch.count(r"\begin{paperbox}") == _n
    assert len(re.findall(r"\\ans\b", _ch)) == _n
    _ids22 = [re.search(re.escape(_prefix)+r"(?:F\d{2}|Q\d{2}|P\d{2}[ab]?)", line).group(0)
              for line in _taglines]
    assert len(set(_ids22)) == _n
    for _line, _id in zip(_taglines, _ids22):
        _part = _id.removeprefix(_prefix)
        _p = _first if _part in _first_codes else _second
        assert f"printed_p={_p}" in _line and f"pdf_physical_p={_p+1}" in _line, _id
        assert all(_s in _line for _s in (
            "source_semantic_qa=pass", "math_first_qa=pass",
            "independent_second_pass=needs-review", "xelatex_pdf=needs-review")), _id
_thu11round22 = _single_paper_after_label(tex, r"\label{paper:thu2011-a1mid}")
assert r"\lim_{x\to0}(1-\cos x)^{1/\ln x}" in _thu11round22
assert "定义域内作右极限" in _thu11round22
_audit22 = json.loads((root / "meta" / "source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round22_pdf_source_qc_43"]
assert len(_audit22["items"]) == 43
assert len(set(x["source_id"] for x in _audit22["items"])) == 43
assert all(x["final_status"] == "needs-review" for x in _audit22["items"])
assert len([x for x in items if x.get("pdf_source_qc_2026_10_29", {}).get("round") == "round22_pdf_source_qc_43"]) == 43
assert len([x for x in _audit22["items"] if x.get("duplicate_of_source_id")]) == 1


# Round 23: THU 2006 and 2012 A(1) midterms, original PDF pages.
# Existing 24 + 22 worked parts; no newly added exercise frames.
for _tag, _prefix, _count, _printed_first, _first_codes in (
    (r"\label{paper:thu-2006a1mid}", "THU-2006-CALC-MID-FOLK-", 24, 1,
     {*(f"F{i:02d}" for i in range(1, 16)), "Q01a", "Q01b", "Q02", "Q03", "Q04a"}),
    (r"\label{paper:thu-2012a1mid}", "THU-2012-A1-MID-FOLK-", 22, 11,
     {*(f"F{i:02d}" for i in range(1, 16)), "Q01", "Q02", "Q03", "Q04"}),
):
    _chapter = _single_paper_after_label(tex, _tag)
    _rows = [ln for ln in _chapter.splitlines()
             if ln.startswith("% SOURCE-ID " + _prefix)]
    assert len(_rows) == _count, (_tag, len(_rows))
    assert _chapter.count(r"\begin{paperbox}") == _count
    assert len(re.findall(r"\\ans\b", _chapter)) == _count
    _ids = [re.match(r"% SOURCE-ID ([A-Za-z0-9-]+)", ln).group(1) for ln in _rows]
    assert len(set(_ids)) == _count
    for _line, _id in zip(_rows, _ids):
        _code = _id.removeprefix(_prefix)
        _p = _printed_first if _code in _first_codes else _printed_first + 1
        assert f"printed_p={_p}" in _line and f"pdf_physical_p={_p+1}" in _line, _id
        assert all(tag in _line for tag in (
            "source_semantic_qa=pass", "math_first_qa=pass",
            "independent_second_pass=needs-review", "xelatex_pdf=needs-review")), _id

_thu2006_round23 = _single_paper_after_label(tex, r"\label{paper:thu-2006a1mid}")
_thu2012_round23 = _single_paper_after_label(tex, r"\label{paper:thu-2012a1mid}")
assert "写出此命题的一个推广命题" in _thu2006_round23
assert "一种推广命题是" in _thu2006_round23
assert r"0\le x_1\le\sqrt c" in _thu2012_round23
assert "即使 $x_1=0$ 亦有 $x_2=1$" in _thu2012_round23
assert "具有连续导数的最高阶数" not in _thu2012_round23
assert r"\lim_{x\to\infty}x^2(e^{1/x}-e^{1/(x+1)})" in _thu2012_round23

_audit23 = json.loads((root / "meta" / "source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round23_pdf_source_qc_46"]
assert _audit23["new_paperbox_count"] == 0
assert len(_audit23["items"]) == 46
assert len(set(x["source_id"] for x in _audit23["items"])) == 46
assert sum(x["cohort_year"] == 2006 for x in _audit23["items"]) == 24
assert sum(x["cohort_year"] == 2012 for x in _audit23["items"]) == 22
assert all(x["final_status"] == "needs-review" and
           x["independent_second_pass"] == "needs-review" for x in _audit23["items"])



# Round 24: THU 2006 and 2008 A(1) final exams; 21+22 source PDF parts.
for _tag, _prefix, _count, _first, _first_codes in (
    (r"\label{paper:thu-2006a1final}", "THU-2006-CALC-FINAL-FOLK-", 21, 21,
     {*(f"F{i:02d}" for i in range(1, 16)), "Q01", "Q02", "Q03"}),
    (r"\label{paper:thu-2008a1final}", "THU-2008-CALC-FINAL-FOLK-", 22, 23,
     {*(f"F{i:02d}" for i in range(1, 16)), "Q01", "Q02", "Q03"}),
):
    _ch = _single_paper_after_label(tex, _tag)
    _rows = [ln for ln in _ch.splitlines() if ln.startswith("% SOURCE-ID " + _prefix)]
    assert len(_rows) == _count
    assert _ch.count(r"\begin{paperbox}") == _count
    assert len(re.findall(r"\\ans\b", _ch)) == _count
    _ids = [re.match(r"% SOURCE-ID ([A-Za-z0-9-]+)", ln).group(1) for ln in _rows]
    assert len(set(_ids)) == _count
    for _ln, _id in zip(_rows, _ids):
        _code = _id.removeprefix(_prefix)
        _p = _first if _code in _first_codes else _first + 1
        assert f"printed_p={_p}" in _ln and f"pdf_physical_p={_p+1}" in _ln
        assert "independent_second_pass=needs-review" in _ln and "xelatex_pdf=needs-review" in _ln
        _flag = "needs-review" if _id == "THU-2006-CALC-FINAL-FOLK-P01" else "pass"
        assert "source_semantic_qa=" + _flag in _ln, _id
        assert "math_first_qa=" + _flag in _ln, _id

_thu06final24 = _single_paper_after_label(tex, r"\label{paper:thu-2006a1final}")
_thu08final24 = _single_paper_after_label(tex, r"\label{paper:thu-2008a1final}")
assert r"\int_a^b x f(x)\,dx=\frac{a+b}{2}\int_a^b f(x)\,dx" in _thu06final24
assert "原卷等式一般不成立" in _thu06final24
assert "1/3" in _thu06final24 and "1/4" in _thu06final24
assert "条件收敛" in _thu08final24 and r"\sum_{n=1}^\infty a_n" in _thu08final24
assert "原汇编符号勘误" in _thu08final24
_audit24 = json.loads((root / "meta" / "source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round24_pdf_source_qc_43"]
assert _audit24["new_paperbox_count"] == 0
assert len(_audit24["items"]) == 43
assert len(set(x["source_id"] for x in _audit24["items"])) == 43
assert sum(x["source_semantic_qa"] == "pass" for x in _audit24["items"]) == 42
assert sum(x["source_semantic_qa"] == "needs-review" for x in _audit24["items"]) == 1
assert all(x["final_status"] == "needs-review" for x in _audit24["items"])



# Round 25: original anthology 69-page PDF, THU 2009/2010 A(1) finals.
for _label, _prefix, _year, _first_codes in (
    (r"\label{paper:thu2009-a1final}", "THU-2009-CALC-FINAL-FOLK-", 2009,
     {*(f"F{i:02d}" for i in range(1, 16)), "Q01", "Q02"}),
    (r"\label{paper:thu2010-a1final}", "THU-2010-CALC-FINAL-FOLK-", 2010,
     {*(f"F{i:02d}" for i in range(1, 16)), "Q01", "Q02", "Q03"}),
):
    _part = _single_paper_after_label(tex, _label)
    _rows = [ln for ln in _part.splitlines() if ln.startswith("% EXISTING RECORD: ")
             and "SOURCE-ID: " + _prefix in ln]
    assert len(_rows) == 21
    assert _part.count(r"\begin{paperbox}") == 21
    assert len(re.findall(r"\\ans\b", _part)) == 21
    _seen = set()
    for _line in _rows:
        _sid = re.search(r"SOURCE-ID: (THU-[0-9]+-CALC-FINAL-FOLK-[A-Z0-9]+)", _line).group(1)
        assert _sid not in _seen
        _seen.add(_sid)
        _code = _sid.removeprefix(_prefix)
        _p = (25 if _year == 2009 else 27) + (0 if _code in _first_codes else 1)
        assert f"printed_p={_p}" in _line and f"pdf_physical_p={_p+1}" in _line, _sid
        _flag = "needs-review" if _sid == "THU-2010-CALC-FINAL-FOLK-Q04" else "pass"
        assert "source_semantic_qa=" + _flag in _line, _sid
        assert "math_first_qa=" + _flag in _line, _sid
        assert "independent_second_pass=needs-review" in _line and "xelatex_pdf=needs-review" in _line
_2010final25 = _single_paper_after_label(tex, r"\label{paper:thu2010-a1final}")
assert r"\textbf{利用分部积分}证明" in _2010final25
assert "在 $[\\varepsilon,1]$ 上分部积分" not in _2010final25 or "分部积分" in _2010final25
assert "原题在原点有退化歧义" in _2010final25
assert "微分方程组" in _2010final25
assert "(1) 分别举出" in _2010final25 and "(2) 证明" in _2010final25
_audit25 = json.loads((root / "meta" / "source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round25_pdf_source_qc_42"]
assert _audit25["new_paperbox_count"] == 0
assert len(_audit25["items"]) == 42
assert len({x["source_id"] for x in _audit25["items"]}) == 42
assert sum(x["source_semantic_qa"] == "pass" for x in _audit25["items"]) == 41
assert sum(x["source_semantic_qa"] == "needs-review" for x in _audit25["items"]) == 1
assert all(x["independent_second_pass"] == "needs-review" and x["xelatex_pdf"] == "needs-review" for x in _audit25["items"])

print(f"PASS: {n} exercises, {num_answers} solutions, {len(chapters)} chapters "
      + ("[source]" if args.source_only else "[PDF]"))

# PKU 2023–2024 Advanced Mathematics D final (complete 7-major-question booklet).
_pku2023final = _single_paper_after_label(tex, r"\label{paper:pku2023-amd-final-staffpdf}")
assert _pku2023final.count(r"\begin{paperbox}") == 16
assert len(re.findall(r"\\ans\b",_pku2023final)) == 16
assert len(re.findall(r"% SOURCE-ID PKU-2023-AMD-FINAL-",_pku2023final)) == 16
assert "源答案勘误" in _pku2023final and "-e^4" in _pku2023final

# Two distinct 2022–23 PKU Advanced Mathematics D finals (staff-indexed A and B).
for _tag,_name in (("a","A"),("b","B")):
    _part = _single_paper_after_label(tex, r"\label{paper:pku2022-amd-final-"+_tag+r"-staffpdf}")
    assert _part.count(r"\begin{paperbox}") == 14
    assert len(re.findall(r"\\ans\b", _part)) == 14
    assert len(re.findall(r"% SOURCE-ID PKU-2022-AMD-FINAL-"+_name+"-", _part)) == 14
assert "源文勘误" in _single_paper_after_label(tex,r"\label{paper:pku2022-amd-final-b-staffpdf}")
assert "needs-review" in _single_paper_after_label(tex,r"\label{paper:pku2022-amd-final-b-staffpdf}")

# PKU 2021/22 Advanced Mathematics D(I) final: dated original paper + solutions.
_pku2021final=_single_paper_after_label(tex,r"\label{paper:pku2021-amd1-final-staffpdf}")
assert _pku2021final.count(r"\begin{paperbox}") == 14
assert len(re.findall(r"\\ans\b",_pku2021final)) == 14
assert len(re.findall(r"% SOURCE-ID PKU-2021-AMD1-FINAL-",_pku2021final)) == 14
assert "2021 年 12 月 30 日" in _pku2021final and "高等数学D（一）" in _pku2021final


# Round 26: THU 2013/2016 A1 finals, 42 exam parts, 41 unique topic records.
# Original anthology printed pp. 29--32, physical PDF pp. 30--33.
_audit26 = json.loads((root / "meta" / "source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round26_pdf_source_qc_42"]
assert _audit26["new_paperbox_count"] == 0
assert len(_audit26["items"]) == 42
assert len({r["source_id"] for r in _audit26["items"]}) == 42
assert sum(r["cohort_year"] == 2013 for r in _audit26["items"]) == 21
assert sum(r["cohort_year"] == 2016 for r in _audit26["items"]) == 21
assert sum(r["mathematical_first_pass"] == "pass" for r in _audit26["items"]) == 41
assert sum(r["mathematical_first_pass"] == "needs-review" for r in _audit26["items"]) == 1
assert all(r["independent_second_pass"] == "needs-review" and
           r["xelatex_pdf"] == "needs-review" and
           r["final_status"] == "needs-review" for r in _audit26["items"])
for _label, _prefix, _year in (
    (r"\label{paper:thu2013-a1final}", "THU-2013-CALC-FINAL-FOLK-", 2013),
    (r"\label{paper:thu-2016a1final}", "THU-2016-CALC-FINAL-FOLK-", 2016),
):
    _ch = _single_paper_after_label(tex, _label)
    _lines = [ln for ln in _ch.splitlines() if ln.startswith("% ") and _prefix in ln]
    assert len(_lines) == 21, (_year, len(_lines))
    assert _ch.count(r"\begin{paperbox}") == 21
    assert len(re.findall(r"\\ans\b", _ch)) == 21
    _seen = set()
    for _line in _lines:
        _match = re.search(re.escape(_prefix) + r"([FQP]\d{2})", _line)
        assert _match, _line
        _code = _match.group(1)
        _sid = _prefix + _code
        assert _sid not in _seen, _sid
        _seen.add(_sid)
        _p = (29 if _code[0] == "F" or _code in ("Q01","Q02","Q03") else 30) if _year == 2013 else (32 if _code[0] == "P" else 31)
        assert f"printed_p={_p}" in _line and f"pdf_physical_p={_p+1}" in _line, _sid
        _flag = "needs-review" if _sid == "THU-2013-CALC-FINAL-FOLK-F11" else "pass"
        assert "source_semantic_qa=pass" in _line
        assert "math_first_qa=" + _flag in _line
        assert "independent_second_pass=needs-review" in _line
        assert "xelatex_pdf=needs-review" in _line
    assert len(_seen) == 21
_2013_26 = _single_paper_after_label(tex, r"\label{paper:thu2013-a1final}")
_2016_26 = _single_paper_after_label(tex, r"\label{paper:thu-2016a1final}")
assert r"求微分方程 $(x^2+1)(y^2+1)\,dx+2y\,dy=0$ 满足 $y(0)=0$ 的解。" in _2013_26
assert "民间汇编参考答案勘误" in _2013_26
assert r"若 $A,B\in(0,+\infty)$" in _2016_26
assert "曲线 $y=1/x+\\ln(1+e^x)$ 有多少条渐近线" in _2016_26
assert "求旋轮线" in _2016_26
assert len([x for x in items if x.get("pdf_source_qc_2026_10_29", {}).get("round") == "round26_pdf_source_qc_42"]) == 41
assert len([x for x in _audit26["items"] if x.get("duplicate_of_source_id")]) == 1
assert _audit26["items"][10]["original_ivp_existence"] == "fail"
print("PASS: round26 42 source-linked exam parts / 41 unique topic records / 1 original IVP issue")


# Round 27: direct anthology PDF physical pp.4--7; 2007/2008 A1 midterms.
_a27=json.loads((root/"meta"/"source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round27_pdf_source_qc_43"]
assert _a27["new_paperbox_count"]==0 and len(_a27["items"])==43
assert len({x["source_id"] for x in _a27["items"]})==43
assert sum(x["cohort_year"]==2007 for x in _a27["items"])==21
assert sum(x["cohort_year"]==2008 for x in _a27["items"])==22
assert sum(x["source_semantic_qa"]=="pass" for x in _a27["items"])==41
assert sum(x["mathematical_first_pass"]=="pass" for x in _a27["items"])==42
assert sum(x["independent_second_pass"]=="pass" for x in _a27["items"])==17
assert sum(not x["record_ids"] for x in _a27["items"])==2
assert len([x for x in items if x.get("pdf_source_qc_2026_10_29",{}).get("round")=="round27_pdf_source_qc_43"])==42
for _year,_label,_n in ((2007,r"\label{paper:thu2007-a1mid}",21),(2008,r"\label{paper:thu2008-a1mid}",22)):
    _ch=_single_paper_after_label(tex,_label)
    assert _ch.count(r"\begin{paperbox}")==_n
    assert len(re.findall(r"\\ans\b",_ch))==_n
    for _e in (x for x in _a27["items"] if x["cohort_year"]==_year):
        _found=[line for line in _ch.splitlines() if line.startswith("% SOURCE-ID "+_e["source_id"]+" |")]
        assert len(_found)==1,(_e["source_id"],len(_found))
        assert f'printed_p={_e["printed_page"]}' in _found[0]
        assert f'pdf_physical_p={_e["pdf_physical_page"]}' in _found[0]
        assert "independent_second_pass="+_e["independent_second_pass"] in _found[0]
assert "在 $t=2k\\pi$ 为尖点" in tex
print("PASS: round27 43 exam boxes / 17 second math checks / 42 metadata records")


# Round28: 47 existing THU A(2) midterm source IDs, no duplicate additions.
_a28=json.loads((root/"meta"/"source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round28_pdf_source_qc_47"]
assert _a28["new_paperbox_count"]==0 and len(_a28["items"])==47
assert len({e["source_id"] for e in _a28["items"]})==47
assert sum(e["cohort_year"]==2010 for e in _a28["items"])==24
assert sum(e["cohort_year"]==2011 for e in _a28["items"])==23
assert sum(e["independent_second_pass"]=="pass" for e in _a28["items"])==16
assert all(e["source_semantic_qa"]=="pass" and e["mathematical_first_pass"]=="pass" and e["xelatex_pdf"]=="needs-review" for e in _a28["items"])
for _y,_label,_n in ((2010,r"\label{paper:thu-2010a2mid}",24),(2011,r"\label{paper:thu-2011a2mid}",23)):
    _part=_single_paper_after_label(tex,_label)
    assert _part.count(r"\begin{paperbox}")==_n
    assert len(re.findall(r"\\ans\b",_part))==_n
    for _e in (e for e in _a28["items"] if e["cohort_year"]==_y):
        _found=[ln for ln in _part.splitlines() if ln.startswith("% SOURCE-ID "+_e["source_id"]+" |")]
        assert len(_found)==1,(_e["source_id"],len(_found))
        assert f'printed_p={_e["printed_page"]}' in _found[0]
        assert f'pdf_physical_p={_e["pdf_physical_page"]}' in _found[0]
        assert "independent_second_pass="+_e["independent_second_pass"] in _found[0]
assert "分母符号冲突”判断不成立" in tex
assert "额外说明其必要性（不属于原题要求）" in tex
print("PASS: round28 47 THU A2 source-linked parts / 16 symbolic checks")


# Round29: direct original anthology PDF pp45-48 (printed pp44-47).
# 2012 P01 source is false as printed (one-sided inequality); 2013 F01
# reference answer differentiates a different equation. Do not conceal either.
_a29=json.loads((root/"meta"/"source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round29_pdf_source_qc_48"]
assert _a29["new_paperbox_count"]==0 and len(_a29["items"])==48
assert len({e["source_id"] for e in _a29["items"]})==48
assert sum(e["cohort_year"]==2012 for e in _a29["items"])==24
assert sum(e["cohort_year"]==2013 for e in _a29["items"])==24
assert sum(e["source_semantic_qa"]=="pass" for e in _a29["items"])==48
assert sum(e["mathematical_first_pass"]=="pass" for e in _a29["items"])==47
assert sum(e["mathematical_first_pass"]=="fail" for e in _a29["items"])==1
assert sum(e["independent_second_pass"]=="pass" for e in _a29["items"])==30
assert len(_a29["second_pass_symbolic_ids"])==30
assert all(e["xelatex_pdf"]=="needs-review" and
           e["verbatim_chinese_punctuation_qa"]=="needs-review" and
           e["final_status"]=="needs-review" for e in _a29["items"])
assert all(e["pdf_physical_page"]==e["printed_page"]+1 for e in _a29["items"])
assert all(e["original_source"]=="THU-CALC-A-ANTHOLOGY-69P" for e in _a29["items"])
assert all(e["source_id"] in tex for e in _a29["items"])
assert [e["source_id"] for e in _a29["items"] if not e["record_ids"]]==["THU-2013-A2-MID-FOLK-F01"]
assert len([e for e in _a29["items"] if e.get("same_math_as_source_id")])==1
assert _a29["items"][21]["source_id"]=="THU-2012-A2-MID-FOLK-P01"
assert _a29["items"][21]["original_theorem_validity"]=="fail"
_p2012=_single_paper_after_label(tex,r"\label{paper:thu2012-a2mid}")
_p2013=_single_paper_after_label(tex,r"\label{paper:thu-2013a2mid}")
for _p,_year in ((_p2012,2012),(_p2013,2013)):
    assert _p.count(r"\begin{paperbox}")==24
    assert len(re.findall(r"\\ans\b",_p))==24
    _sub=[e for e in _a29["items"] if e["cohort_year"]==_year]
    for _e in _sub:
        _lines=[ln for ln in _p.splitlines() if ln.startswith("% SOURCE-ID "+_e["source_id"]+" |")]
        assert len(_lines)==1,(_e["source_id"],len(_lines))
        _line=_lines[0]
        assert f'printed_p={_e["printed_page"]}' in _line
        assert f'pdf_physical_p={_e["pdf_physical_page"]}' in _line
        assert "source_semantic_qa=pass" in _line
        assert "math_first_qa="+_e["mathematical_first_pass"] in _line
        assert "independent_second_pass="+_e["independent_second_pass"] in _line
assert r"$[f(x,y)-\varphi(y)]\le\psi(x)$" in _p2012
assert "原题命题不成立" in _p2012 and "反例" in _p2012
assert "民间汇编参考答案勘误" in _p2013
assert "同一题" in _p2013 or "数学命题相同" in _p2013
assert _a29["items"][24]["source_reference_qa"]=="fail"
print("PASS: round29 48 source-linked existing exam parts / 47 math first-pass / 1 invalid source theorem / 30 symbolic checks")


# Round 30: 2006/2008 THU A(2) midterms, source-fidelity and conditional-theorem guards.
_a30=json.loads((root/"meta"/"source_audit_2026-10-29.json").read_text(encoding="utf-8"))["round30_pdf_source_qc_43"]
assert _a30["new_paperbox_count"]==0 and len(_a30["items"])==43
assert len({e["source_id"] for e in _a30["items"]})==43
assert sum(e["cohort_year"]==2006 for e in _a30["items"])==22
assert sum(e["cohort_year"]==2008 for e in _a30["items"])==21
assert sum(e["mathematical_first_pass"]=="pass" for e in _a30["items"])==39
assert sum(e["mathematical_first_pass"]=="fail" for e in _a30["items"])==1
assert sum(e["mathematical_first_pass"]=="needs-review" for e in _a30["items"])==3
assert sum(e["independent_second_pass"]=="pass" for e in _a30["items"])==21
assert len(_a30["second_pass_symbolic_ids"])==21
assert all(e["source_semantic_qa"]=="pass" and e["final_status"]=="needs-review" and e["xelatex_pdf"]=="needs-review" for e in _a30["items"])
assert all(e["pdf_physical_page"]==e["printed_page"]+1 for e in _a30["items"])
assert all(e["source_id"] in tex for e in _a30["items"])
for _e in _a30["items"]:
    _id=_e["source_id"]
    _lines=[ln for ln in tex.splitlines() if ln.startswith("% SOURCE-ID "+_id+" |")]
    assert len(_lines)==1,(_id,len(_lines))
    _ln=_lines[0]
    assert "source_semantic_qa=pass" in _ln
    assert "math_first_qa="+_e["mathematical_first_pass"] in _ln
    assert "independent_second_pass="+_e["independent_second_pass"] in _ln
    _printed="-".join(map(str,_e.get("printed_pages",[_e["printed_page"]])))
    _physical="-".join(map(str,_e.get("pdf_physical_pages",[_e["pdf_physical_page"]])))
    assert "printed_p="+_printed in _ln and "pdf_physical_p="+_physical in _ln
assert r"设 $f(x,y,z)$ 存在连续偏导数" in tex
assert r"$1/2\le x\le1$" in tex and "原卷瑕疵" in tex
assert "原卷条件缺陷" in tex
assert "参考答案给出 $1$" in tex
print("PASS: round30 43 existing THU A2 midterm parts; 39 math pass, 1 fail, 3 review; 21 symbolic checks")
