# -*- coding: utf-8 -*-
r"""filter_cn.py —— 从 _entries.tsv 中筛掉「中等数学」与「比较简单的微积分」条目。

判据全部来自 OCR 文本层（..\文本\<账号>\<编号>.md）：
  * 中学数学：平面几何、三角恒等式套路、解方程、算术应用题等（英文/中文关键词）
  * 简单微积分：基本积分表级别的定积分、基础求导、基础极限
  * 无效条目：OCR 出来的浏览器报错页、空文件、纯链接
保留：特殊函数、无穷级数/无穷乘积、多重积分、复杂被积函数、组合恒等式。

输出
  _entries_cn.tsv   仅保留条目（供 make_content.py --entries 使用）
  _filter_report.txt  每账号 keep/drop 统计、分值分布、样例（用于校准阈值）

用法：python filter_cn.py [--keep-scores]
"""
import io
import os
import re
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)
TXT = os.path.join(ROOT, "\u6587\u672c")
ENTRIES = os.path.join(D, "_entries.tsv")
OUT_TSV = os.path.join(D, "_entries_cn.tsv")
REPORT = os.path.join(D, "_filter_report.txt")

# ---------------------------------------------------------------- 归一化
WS = re.compile(r"\s+")


def norm(s):
    """去空白并小写——OCR 会把 13 写成 '1 3'、'\\sin (x)' 拆开，去空白才好匹配。"""
    return WS.sub("", s).lower()


# ---------------------------------------------------------------- 保留信号
# 特殊函数（去空格小写后匹配）
SPECIAL = [
    "bessel", "\\mathrm{i}_0", "\\mathrm{i}_1", "\\mathrm{j}_0", "\\mathrm{j}_1",
    "\\mathrm{k}(", "\\mathrm{e}(", "elliptic", "hypergeom", "_2f_1", "_3f_2",
    "_pf_q", "\\mathrm{li}", "\\operatorname{li}", "\\mathrm{si}(", "\\mathrm{ci}(",
    "\\mathrm{ei}(", "\\mathrm{erf", "\\mathrm{erfc", "\\mathrm{erfi", "airy",
    "fresnel", "digamma", "polygamma", "clausen", "\\mathrm{cl}_", "\\mathrm{ti}_",
    "glaisher", "lemniscate", "\\mathrm{agm", "agm(", "catalan",
    "zeta(", "\\zeta(", "\\zeta\\left", "\\gamma(", "\\gamma\\left",
    "\\Gamma(", "\\Gamma\\left", "\\psi(", "\\psi\\left", "\\beta(", "\\eta(",
    "\\mathrm{b}(", "\\mathrm{b}\\left", "\\vartheta", "\\theta_3", "\\theta_4",
    "orthogonalpolynomial", "legendre", "hermite", "laguerre", "chebyshev",
]

# 无穷级数 / 无穷乘积 / 多重积分
INFINITE = [
    "\\sum_{n=0}^{\\infty", "\\sum_{n=1}^{\\infty", "\\sum_{k=0}^{\\infty",
    "\\sum_{n=0}^\\infty", "\\sum_{n=1}^\\infty", "\\sum_{k=1}^\\infty",
    "\\prod_{n=1}^{\\infty", "\\prod_{n=0}^{\\infty", "\\prod_{n=2}^{\\infty",
    "\\sum^{\\infty", "\\sum_\\infty", "\\prod^{\\infty",
    "infiniteseries", "infinitesum",
]
MULTI = ["\\iint", "\\iiint", "\\idotsint", "\\int\\int", "\\int_{0}^{1}\\int_{0}^{1}",
         "\\int_0^\\infty\\int_0^\\infty"]

# 特殊常数（结果端）
CONST = ["\\zeta(3)", "\\zeta(2)", "\\frac{\\pi^2}{6}", "\\frac{\\pi^{2}}{6}",
         "ap\\'ery", "apery", "\\gamma", "euler-mascheroni", "\\varphi", "\\phi^2",
         "\\frac{\\pi}{\\sqrt", "\\pi\\ln", "\\ln2\\pi"]

# ---------------------------------------------------------------- 删除信号
# 中学数学（英文散文关键词，去空格小写）
# 强信号：出现即判中学题，与条目长短无关
MIDDLE_STRONG = [
    "solveforx", "solvefor", "solvetheequation", "findx", "thevalueofx",
    "triangle", "righttriangle", "pythagoras", "perimeter", "circumcircle",
    "incircle", "quadraticequation", "simultaneousequation", "systemofequations",
    "probabilitythat", "adieisthrown", "twodice", "acoinistossed", "anurncontains",
    "numberofways", "pipesandcistern", "trainscrossing", "workandtime",
    "profitpercent", "discountpercent", "sellingprice", "costprice",
    # 中文 / 日文中学题
    "\u4e09\u89d2\u5f62", "\u5468\u957f", "\u52fe\u80a1", "\u89e3\u65b9\u7a0b",
    "\u521d\u4e2d", "\u9ad8\u4e2d", "\u5c0f\u5b66",
]
# 弱信号：只在条目不太长时才判中学（长条目多半是带完整解答的好题）
MIDDLE = [
    "equilateral", "isosceles", "quadrilatera", "abcd",
    "\\triangle", "\\angle", "\\measuredangle",
    "sideofthe", "areaoftriangle", "circumradius", "inradius", "congruent",
    "thesumofthedigits", "theageof", "speedofatrain", "distancebetweentwo",
    "ratioofthenumber", "permutation", "arrangementsof", "ageproblem",
    "averagescore", "meanmedian", "whatistheareaof", "heightofthetower",
    "angleofelevation", "shadowof", "\u9762\u79ef\u4e3a", "\u5185\u5207",
    "\u5916\u5207", "\u5e73\u884c\u56db\u8fb9\u5f62",
]

# 基础求导 / 基础极限
EASY_CALC = [
    "differentiate", "findthederivative", "derivativeof", "\\frac{d}{dx}\\left(",
    "\\frac{d}{dx}x^", "\\lim_{x\\to0}\\frac{\\sin", "\\lim_{x\\to0}\\frac{1-\\cos",
    "usingl'h", "l'hopital", "chainrule", "productrule", "finddy/dx",
]

# 基本积分表级别的被积函数（去空格小写；仅在整条公式很短时才生效）
BASIC_INTEGRAND = [
    "{\\frac{1}{x}}", "{\\frac{1}{1+x^2}}", "{\\frac{1}{1-x^2}}", "{\\frac{1}{x^2+1}}",
    "{\\sqrt{1-x^2}}", "{\\frac{1}{\\sqrt{1-x^2}}}", "{e^x}", "{\\sinx}", "{\\cosx}",
    "{\\tanx}", "{\\lnx}", "{\\logx}", "{x^n}", "{\\sqrt{x}}", "{\\secx}", "{\\cscx}",
    "{\\cotx}", "{x^2}", "{x^3}", "{x^4}",
]

# OCR 垃圾页 / 无效内容（浏览器报错、登录墙、广告页、外链正文）
JUNK = [
    "safarican'topenthepage", "safaricannotopenthepage", "can'topenthepage",
    "cannotopenthepage", "theserverwherethispageislocatedisn'tresponding",
    "isn'tresponding", "err_connection", "thispagecan'tbefound", "404notfound",
    "accessdenied", "pleaseturnjavascripton", "enablejavascript",
    "signintotwitter", "logintotwitter", "cookiesaredisabled",
    "somethingwentwrong", "tryagainlater",
]
JUNKRE = re.compile(r"(https?://|www\.|[\w-]+\.(?:com|org|net|io|gg|ly)(?:/|$))", re.I)

# 英文散文（用于统计翻译量）
EN_WORD = re.compile(r"[A-Za-z]{2,}")

FORMULA = re.compile(r"\$\$?(.*?)\$\$?", re.S)


def formula_text(md):
    """拼出纯公式部分（去掉空白，用于复杂度打分）。"""
    return norm(" ".join(FORMULA.findall(md)))


def prose_text(md):
    """拼出散文部分（非 $...$ 的正文）。"""
    return FORMULA.sub(" ", md)


def score(md):
    """返回 (score, reason)。score>=2 保留。"""
    f = formula_text(md)
    p = norm(prose_text(md))
    n = len(f)
    s = 0
    why = []

    if not f and not p.strip():
        return -99, ["empty"]

    for k in JUNK:
        if k in f or k in p:
            return -99, ["junk:" + k]
    if JUNKRE.search(md):
        return -99, ["url"]

    # 中学题关键词只在散文里找（公式里的 \triangle 等多半是别的意思）。
    # 强信号无条件判中学；弱信号只在条目不长时生效（长条目多半是带完整解答的好题）。
    for k in MIDDLE_STRONG:
        if k in p:
            s -= 4
            why.append("middle:" + k)
            break
    if n < 400:
        for k in MIDDLE:
            if k in p:
                s -= 4
                why.append("middle:" + k)
                break

    if n < 60:
        for k in EASY_CALC:
            if k in f or k in p:
                s -= 3
                why.append("easycalc:" + k)
                break

    hit_spec = [k for k in SPECIAL if k in f or k in p]
    if hit_spec:
        s += 3
        why.append("special:" + hit_spec[0])

    hit_inf = [k for k in INFINITE if k in f]
    if hit_inf:
        s += 3
        why.append("series:" + hit_inf[0])

    hit_mul = [k for k in MULTI if k in f]
    if hit_mul:
        s += 2
        why.append("multi:" + hit_mul[0])

    hit_c = [k for k in CONST if k in f]
    if hit_c:
        s += 1
        why.append("const:" + hit_c[0])

    # 复杂度：长度、分式嵌套、多重超越函数
    if n >= 60:
        s += 2
        why.append("long%d" % n)
    elif n >= 35:
        s += 1
        why.append("mid%d" % n)
    elif n < 20:
        s -= 2
        why.append("short%d" % n)

    nfrac = f.count("\\frac")
    if nfrac >= 3:
        s += 1
        why.append("frac%d" % nfrac)

    for tok in ("\\ln", "\\log"):
        if f.count(tok) >= 2:
            s += 1
            why.append("log%d" % f.count(tok))
            break

    # 基本积分表：整条公式很短 + 被积函数是基本函数
    if n < 45:
        for k in BASIC_INTEGRAND:
            if k in f and "\\int" in f:
                s -= 3
                why.append("basic:" + k)
                break

    return s, why


def main():
    rows = []
    for line in io.open(ENTRIES, encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        if len(p) >= 3:
            rows.append(p)

    keep, drop = [], []
    per = defaultdict(lambda: [0, 0])
    dist = Counter()
    dropsamp = defaultdict(list)
    keepsamp = defaultdict(list)
    en_docs = 0
    en_words = 0

    for acct, name, img in rows:
        md_path = os.path.join(TXT, acct, name + ".md")
        md = io.open(md_path, encoding="utf-8", errors="replace").read() \
            if os.path.exists(md_path) else ""
        sc, why = score(md)
        dist[max(-9, min(9, sc))] += 1
        pr = prose_text(md)
        w = len(EN_WORD.findall(pr))
        if w >= 6:
            en_docs += 1
            en_words += w
        per[acct][0] += 1
        if sc >= 2:
            keep.append((acct, name, img))
            per[acct][1] += 1
            if len(keepsamp[acct]) < 4:
                keepsamp[acct].append((sc, why, md.strip().replace("\n", " ")[:130]))
        else:
            drop.append((acct, name, img))
            if len(dropsamp[acct]) < 12:
                dropsamp[acct].append((sc, why, md.strip().replace("\n", " ")[:130]))

    with io.open(OUT_TSV, "w", encoding="utf-8", newline="\n") as fo:
        for a, n, i in keep:
            fo.write("%s\t%s\t%s\n" % (a, n, i))

    R = []
    R.append("总数 %d   保留 %d (%.1f%%)   删除 %d (%.1f%%)"
             % (len(rows), len(keep), 100.0 * len(keep) / max(1, len(rows)),
                len(drop), 100.0 * len(drop) / max(1, len(rows))))
    R.append("含较多英文散文(>=6 词)的条目: %d 条, 共 %d 词" % (en_docs, en_words))
    R.append("")
    R.append("== 分值分布 (score) ==")
    for k in sorted(dist):
        R.append("  %3d : %d" % (k, dist[k]))
    R.append("")
    R.append("== 分账号 ==")
    for acct in sorted(per):
        t, k = per[acct]
        R.append("  %-16s 总%5d  保留%5d  删除%5d" % (acct, t, k, t - k))
    for acct in sorted(per):
        R.append("")
        R.append("---- %s 删除样例 ----" % acct)
        for sc, why, txt in dropsamp[acct]:
            R.append("  [%2d] %-28s %s" % (sc, ",".join(why)[:28], txt))
        R.append("---- %s 保留样例 ----" % acct)
        for sc, why, txt in keepsamp[acct]:
            R.append("  [%2d] %-28s %s" % (sc, ",".join(why)[:28], txt))
    io.open(REPORT, "w", encoding="utf-8").write("\n".join(R) + "\n")
    print("\n".join(R[:12]))
    print("report ->", REPORT)


if __name__ == "__main__":
    main()
