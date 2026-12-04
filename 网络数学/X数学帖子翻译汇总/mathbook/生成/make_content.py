# -*- coding: utf-8 -*-
r"""make_content.py -- rebuild accounts/<acct>.tex + content.tex from
   文本/<acct>.json or 文本/<acct>/<entry>.md (GLM-OCR text layer).

Text-only by default: entries are typeset from the OCR text layer, no image
is embedded.  Pass --with-images to also emit \includegraphics of the original
downloads/<acct>/images/ file in front of each entry.

Block structure
---------------
chapter  = account      (content.tex)
section  = date / group (from the entry name)
subsection = last field of the entry name

Entry naming (two shapes, both handled):
   2026-02-08_001                    -> section "2026-02-08",   sub "001"
   integral-1-1_2025-01-03           -> section "integral-1-1",  sub "2025-01-03"
   q類似 (q=exp(-πx)として)_2026-09-04 -> section "q類似 (...)",  sub "2026-09-04"

Differences from the lost original generator (both were real bugs):
  * source line order is preserved.  The old version hoisted every math
    block to the top of the entry, so all prose ended up after the formulas.
  * inline $...$ embedded in prose is kept in place instead of being dropped.
  * \mathrm{<CJK>} -> \text{<CJK>} (the math fonts carry no CJK glyphs).
  * HTML entities decoded; <div>/<table>/<tr>/<td> tags stripped.
  * unpaired \left/\right removed; bare & escaped outside array; unbalanced
    \begin{array} blocks fall back to a verbatim listing so the build never
    dies on them.

Usage:
    python make_content.py                 # text-only, accounts/*.tex + content.tex
    python make_content.py --with-images   # also embed the original image
    python make_content.py --out _gen      # write to _gen/ instead (diffing)
    python make_content.py --entries _entries_cn.tsv   # 只用筛选后的条目
    python make_content.py --no-translate  # 不把英文散文译为中文
"""
import collections
import glob
import hashlib
import html
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cn_translate
import llm_translate
from ocr_text import read_ocr_text

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)
TXT = os.path.join(ROOT, "\u6587\u672c")
ACC = os.path.join(D, "accounts")
# 默认用筛选后的条目表（filter_cn.py 产出 _entries_cn.tsv）；
# 要恢复全量请显式传 --entries _entries.tsv
ENTRIES = os.path.join(D, "_entries_cn.tsv")
if not os.path.exists(ENTRIES):
    ENTRIES = os.path.join(D, "_entries.tsv")
if "--entries" in sys.argv:
    ENTRIES = os.path.join(D, sys.argv[sys.argv.index("--entries") + 1])
TRANSLATE = "--no-translate" not in sys.argv

OUTDIR = ACC
if "--out" in sys.argv:
    OUTDIR = os.path.join(D, sys.argv[sys.argv.index("--out") + 1])

WITH_IMAGES = "--with-images" in sys.argv          # text-only by default
IMGW = r"\includegraphics[width=\linewidth,height=0.52\textheight,keepaspectratio]"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEAD = re.compile(r"^\s*#{1,6}\s+(.*)$")
INLINE = re.compile(r"(\$[^$]*\$)")

# --- text-mode escapes (single pass, so inserted commands are never re-escaped)
ESCAPE = {
    "\x00": r"\$",                          # 字面美元号（见 literal_dollars）
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "$": r"\$",
    "&": r"\&",
    "#": r"\#",
    "%": r"\%",
    "_": r"\_",
    "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}",
}

# --- symbols that must be typeset as math even inside prose
SYMBOL = {
    # 注意：§ 交给中文字体渲染（\xeCJKDeclareCharClass），此处不映射
    "\u00b0": r"\ensuremath{^\circ}",       # degree
    "\u00b1": r"\ensuremath{\pm}",
    "\u00b2": r"\ensuremath{^2}",
    "\u00b3": r"\ensuremath{^3}",
    "\u00b7": r"\ensuremath{\cdot}",
    "\u00d7": r"\ensuremath{\times}",
    "\u00f7": r"\ensuremath{\div}",
    "\u2190": r"\ensuremath{\leftarrow}",
    "\u2191": r"\ensuremath{\uparrow}",
    "\u2192": r"\ensuremath{\rightarrow}",
    "\u2193": r"\ensuremath{\downarrow}",
    "\u21d2": r"\ensuremath{\Rightarrow}",
    "\u2194": r"\ensuremath{\leftrightarrow}",
    "\u2208": r"\ensuremath{\in}",
    "\u2209": r"\ensuremath{\notin}",
    "\u220f": r"\ensuremath{\prod}",
    "\u2211": r"\ensuremath{\sum}",
    "\u2212": r"\ensuremath{-}",
    "\u221a": r"\ensuremath{\surd}",
    "\u221d": r"\ensuremath{\propto}",
    "\u221e": r"\ensuremath{\infty}",
    "\u2229": r"\ensuremath{\cap}",
    "\u222a": r"\ensuremath{\cup}",
    "\u222b": r"\ensuremath{\int}",
    "\u2248": r"\ensuremath{\approx}",
    "\u2260": r"\ensuremath{\neq}",
    "\u2261": r"\ensuremath{\equiv}",
    "\u2264": r"\ensuremath{\leq}",
    "\u2265": r"\ensuremath{\geq}",
    "\u2282": r"\ensuremath{\subset}",
    "\u2286": r"\ensuremath{\subseteq}",
    "\u2295": r"\ensuremath{\oplus}",
    "\u2299": r"\ensuremath{\odot}",
    "\u25b3": r"\ensuremath{\triangle}",
    "\u25bc": r"\ensuremath{\blacktriangledown}",
    "\u25cf": r"\ensuremath{\bullet}",
    "\u2605": r"\ensuremath{\star}",
    "\u2664": r"\ensuremath{\spadesuit}",
    "\u03b1": r"\ensuremath{\alpha}",
    "\u03b2": r"\ensuremath{\beta}",
    "\u03b3": r"\ensuremath{\gamma}",
    "\u03b4": r"\ensuremath{\delta}",
    "\u03b5": r"\ensuremath{\epsilon}",
    "\u03b6": r"\ensuremath{\zeta}",
    "\u03b7": r"\ensuremath{\eta}",
    "\u03b8": r"\ensuremath{\theta}",
    "\u03ba": r"\ensuremath{\kappa}",
    "\u03bb": r"\ensuremath{\lambda}",
    "\u03bc": r"\ensuremath{\mu}",
    "\u03bd": r"\ensuremath{\nu}",
    "\u03be": r"\ensuremath{\xi}",
    "\u03c0": r"\ensuremath{\pi}",
    "\u03c1": r"\ensuremath{\rho}",
    "\u03c3": r"\ensuremath{\sigma}",
    "\u03c4": r"\ensuremath{\tau}",
    "\u03c6": r"\ensuremath{\phi}",
    "\u03c7": r"\ensuremath{\chi}",
    "\u03c8": r"\ensuremath{\psi}",
    "\u03c9": r"\ensuremath{\omega}",
    "\u0393": r"\ensuremath{\Gamma}",
    "\u0394": r"\ensuremath{\Delta}",
    "\u0398": r"\ensuremath{\Theta}",
    "\u039b": r"\ensuremath{\Lambda}",
    "\u03a3": r"\ensuremath{\Sigma}",
    "\u03a6": r"\ensuremath{\Phi}",
    "\u03a8": r"\ensuremath{\Psi}",
    "\u03a9": r"\ensuremath{\Omega}",
    "\u2202": r"\ensuremath{\partial}",
    "\u2207": r"\ensuremath{\nabla}",
}

CJK = re.compile(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]")
# 阿拉伯/希伯来等 RTL 文字与拉丁 eng：OCR 抓到的界面噪声，任何字体都无字形，删
EXOTIC = re.compile(r"[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufe77\u014b]")
# 带圈数字、节号：交给中文字体（SimSun 有字形）
SYMNEED = re.compile(r"[\u2460-\u2473\u00a7]")


def symfix(s):
    s = EXOTIC.sub("", s)
    for k, v in MATHCMD.items():
        s = s.replace(k, v)
    return SYMNEED.sub(lambda m: r"\mbsym{%s}" % m.group(0), s)


# Unicode 数学符号在西文字体里没有字形，换成等价的 LaTeX 命令
MATHCMD = {
    "\u00b7": r"\ensuremath{\cdot}",
    "\u2715": r"\ensuremath{\times}",
    "\u2717": r"\ensuremath{\times}",
    "\u2713": r"\ensuremath{\checkmark}",
    "\u25cb": r"\ensuremath{\circ}",
    "\u25cf": r"\ensuremath{\bullet}",
    "\u25b3": r"\ensuremath{\triangle}",
    "\u25bd": r"\ensuremath{\triangledown}",
    "\u2605": r"\ensuremath{\star}",
    "\u2606": r"\ensuremath{\star}",
    "\u2664": r"\ensuremath{\spadesuit}",
    "\u2665": r"\ensuremath{\heartsuit}",
    "\u2666": r"\ensuremath{\diamondsuit}",
    "\u2663": r"\ensuremath{\clubsuit}",
    "\u2032": r"\ensuremath{\prime}",
    "\u2033": r"\ensuremath{\prime\prime}",
    "\u222c": r"\ensuremath{\iint}",
    "\u222d": r"\ensuremath{\iiint}",
    "\u222e": r"\ensuremath{\oint}",
    "\u223c": r"\ensuremath{\sim}",
    "\u2234": r"\ensuremath{\therefore}",
    "\u2235": r"\ensuremath{\because}",
    "\u25a1": r"\ensuremath{\square}",
    "\u27e8": r"\ensuremath{\langle}",
    "\u27e9": r"\ensuremath{\rangle}",
}
MATH_RM_CJK = re.compile(r"\\mathrm\s*\{([^{}]*[\u3400-\u9fff][^{}]*)\}")
ENV = re.compile(r"\\(begin|end)\{(\w+\*?)\}")

# --- 数学片段清理 -------------------------------------------------------------
# GLM-OCR 会把 13 写成 "1 3"、把下标写成 "\sum_ {n = 0}"；数学模式里空格虽被忽略，
# 但 "1 3" 留在源码里既碍眼又会在 \text{} 里真出错，故先合并。
DIGIT_GAP = re.compile(r"(?<=\d)[ \t]+(?=\d)")
SUB_GAP = re.compile(r"([_^])[ \t]+(?=\{)")


def _load_set(p):
    try:
        return {l.strip() for l in io.open(p, encoding="utf-8") if l.strip()}
    except Exception:                                                  # noqa: BLE001
        return set()


# qa_check.py 编译后回收的"排不了的块"与"未定义命令"（可迭代累积）
#   _bad_blocks.txt  原样编译不过 -> 走降级重排
#   _bad2_blocks.txt 降级后仍编译不过（源数据本身残缺）-> 整块略去
BAD_BLOCKS = _load_set(os.path.join(D, "_bad_blocks.txt"))
BAD2_BLOCKS = _load_set(os.path.join(D, "_bad2_blocks.txt"))
BAD3_BLOCKS = _load_set(os.path.join(D, "_bad3_blocks.txt"))
BAD_CMDS = _load_set(os.path.join(D, "_bad_cmds.txt"))


# 修好的块：{原始块的 hash: 修正后的原始 body}（由 _recover.py 用"补括号 + 编译验证"搜索得到；
# 这类块的病灶是 OCR 丢/多了花括号，位置无法靠规则推断，只能搜索后验证）
def _load_fixes():
    try:
        with io.open(os.path.join(D, "_fix_blocks.json"), encoding="utf-8") as f:
            return json.load(f)
    except Exception:                                                  # noqa: BLE001
        return {}


FIX_BLOCKS = _load_fixes()


# 常规数学/排版命令白名单：即使被 qa_check 误收进黑名单也绝不替换
SAFE_CMDS = frozenset("""
frac dfrac tfrac cfrac sfrac binom choose int iint iiint idotsint oint sum prod
sqrt left right cdot cdots ldots dots vdots ddots text textrm textsf texttt textbf
textit textnormal mathrm mathbb mathcal mathbf mathit mathtt mathsf operatorname
begin end array matrix pmatrix bmatrix Bmatrix vmatrix Vmatrix smallmatrix cases
aligned gathered split subarray displaystyle textstyle scriptstyle limits nolimits
alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda
mu nu xi omicron pi varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi
omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega varkappa
infty partial nabla forall exists nexists in notin ni subset supset subseteq supseteq
cup cap setminus emptyset varnothing pm mp times div ast star circ bullet
neq neq leq geq le gg ge approx simeq equiv sim cong propto to gets rightarrow
leftarrow leftrightarrow Rightarrow Leftarrow Leftrightarrow implies iff mapsto
longmapsto uparrow downarrow updownarrow hookrightarrow hookleftarrow
binom overline underline vec hat bar tilde widehat widetilde overbrace underbrace
angle circ prime backprime degree exp log ln lg sin cos tan cot sec csc arcsin
arccos arctan sinh cosh tanh coth arcsinh arccosh arctanh lim limsup liminf
max min sup inf det dim ker hom gcd lcm deg arg Re Im ell hbar imath jmath
mathfrak dot ddot quad qquad hspace vspace phantom strut mathstrut
stackrel overset underset stackrel atop above
Bigg Big big Bigl Bigr bigl bigr Biggl Biggr biggl biggr
left. right. nolimits displaylimits allowbreak nonumber notag tag
mathop mathbin mathrel mathord mathopen mathclose mathpunct mathinner
displaystyle scriptstyle textstyle smash raisebox mbox hbox vbox parbox
varepsilon varnothing aleph beth gimel daleth wp
varepsilon varrho varkappa
""".split())


# LaTeX 本身没有这些反双曲/反三角命令（或未在 amsmath 定义），换成正体算符
CMD_ALIAS = {
    "arctanh": r"\operatorname{arctanh}",
    "arcsinh": r"\operatorname{arcsinh}",
    "arccosh": r"\operatorname{arccosh}",
    "arccoth": r"\operatorname{arccoth}",
    "arcsech": r"\operatorname{arcsech}",
    "arccsch": r"\operatorname{arccsch}",
    "arccot": r"\operatorname{arccot}",
    "arcsec": r"\operatorname{arcsec}",
    "arccsc": r"\operatorname{arccsc}",
    "sech": r"\operatorname{sech}",
    "csch": r"\operatorname{csch}",
    "sgn": r"\operatorname{sgn}",
    "erfc": r"\operatorname{erfc}",
    "erfi": r"\operatorname{erfi}",
    "Li": r"\operatorname{Li}",
    "li": r"\operatorname{li}",
    "Ci": r"\operatorname{Ci}",
    "Si": r"\operatorname{Si}",
    "Ei": r"\operatorname{Ei}",
    "Ti": r"\operatorname{Ti}",
    "Cl": r"\operatorname{Cl}",
    "TL": r"\operatorname{TL}",
    "atop": r"\quad",          # ^{a \atop b} 会被 TeX 判为 Ambiguous
    "above": r"\quad",
    "over": r"\quad",
}


def fix_cmds(s):
    """别名修正 + 清掉只在 equation 环境里合法的 \\tag/\\notag/\\nonumber。"""
    for k, v in CMD_ALIAS.items():
        s = re.sub(r"\\%s(?![A-Za-z])" % k, lambda m, v=v: v, s)
    s = re.sub(r"\\tag\s*\*?\s*\{[^{}]*\}", "", s)
    s = re.sub(r"\\(?:notag|nonumber)(?![A-Za-z])", "", s)
    return s


def kill_bad_cmds(s):
    """把 LaTeX 不认识的命令（OCR 把英语单词当成宏）变成 \\text{...}。

    白名单里的常规数学命令一律不动——否则 \\int/\\frac 被换成 \\text{int}
    会瞬间毁掉几百个公式（第一版就是这样踩的坑）。
    """
    if not BAD_CMDS or "\\" not in s:
        return s

    def f(m):
        name = m.group(1)
        if name in SAFE_CMDS or name in ("", ):
            return m.group(0)
        return ("\\text{%s}" % name) if name in BAD_CMDS else m.group(0)
    return re.sub(r"\\([A-Za-z]+)", f, s)


def _script_group_end(s, i):
    """s[i] 是一个脚本参数的开头（`{` 或单字符），返回参数结束后的下标。"""
    if i >= len(s):
        return i
    if s[i] != "{":
        return i + 1
    depth, j = 0, i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(s)


def merge_double_scripts(s):
    """把 `x^{a}^{b}` / `x_{a}_{b}` 合并成嵌套形式。

    LaTeX 对同一基底的第二个 `^`/`_` 报 Double superscript / Double subscript。
    tidy_math 里原有的两条正则只认"参数不含花括号"的情形，而 OCR 的
    `^{I _{1} _{R e}}`、`\\sqrt{2}^{2^{-\\sqrt{2}}}^{4}` 参数里带花括号，会漏网。
    """
    for _ in range(4):                       # 可能连环三层
        out, i, changed = [], 0, False
        while i < len(s):
            c = s[i]
            if c == "\\":
                out.append(s[i:i + 2])
                i += 2
                continue
            if c in "^_":
                j = i + 1
                while j < len(s) and s[j] in " \t":
                    j += 1
                if j < len(s) and s[j] not in "^_":
                    e1 = _script_group_end(s, j)
                    k = e1
                    while k < len(s) and s[k] in " \t":
                        k += 1
                    if k < len(s) and s[k] == c:
                        k2 = k + 1
                        while k2 < len(s) and s[k2] in " \t":
                            k2 += 1
                        e2 = _script_group_end(s, k2)
                        out.append("%s{%s%s{%s}}" % (c, s[j:e1], c, s[k2:e2]))
                        i = e2
                        changed = True
                        continue
            out.append(c)
            i += 1
        s = "".join(out)
        if not changed:
            break
    return s


def guard_rowbreak_bracket(s):
    """`\\\\` 后面紧跟 `[` 会被 TeX 读成可选长度参数（报 Illegal unit of measure /
    Missing number），中间插一个空组把它断开。"""
    return re.sub(r"\\\\(\s*)\[", lambda m: r"\\" + m.group(1) + "{}[", s)


ARRAY_SPEC = re.compile(r"\\begin\{array\}\{([^}]*)\}")


def fix_array_rows(s):
    """OCR 常把 array 的行分隔符 `\\\\` 吃掉，于是一行里出现多于列数的 `&`，
    TeX 报 "Extra alignment tab has been changed to \\cr"（实测 7 处）。
    按声明的列数把过长的行重新切开；已合规的行原样保留（幂等）。"""
    out, pos, changed = [], 0, False
    for m in ARRAY_SPEC.finditer(s):
        end = s.find(r"\end{array}", m.end())
        if end < 0:
            continue
        ncol = sum(1 for c in m.group(1) if c in "lcr")
        body = s[m.end():end]
        if ncol < 2 or r"\begin{array}" in body:
            continue
        new = []
        for row in body.split(r"\\"):
            cells = row.split("&")
            if len(cells) <= ncol:
                new.append(row)
            else:
                new.append(r" \\ ".join(
                    " & ".join(g) for g in (cells[i:i + ncol]
                                            for i in range(0, len(cells), ncol))))
        fixed = r" \\ ".join(new)
        if fixed != body:
            out.append(s[pos:m.end()])
            out.append(fixed)
            pos = end
            changed = True
    if not changed:
        return s
    out.append(s[pos:])
    return "".join(out)



def fix_arctan_hypergeom(s):
    r'''两处 OCR 高频转写错误（第二轮全书勘误）。

    ① \tan^{1}：数学上 tan^1 就是 tan，无意义；差一个负号，原文应为 \arctan
       （与 erfi / E_1 / 2F2 同处出现，可确定）。
    ② 超几何函数左下标丢失：'2 F_{1}' 会被读成 '2 乘 F_1'，还原为 '{}_2F_{1}'。

    注意：命令名必须用 re.escape 拼——直接写 '\\tan' 会被正则当成制表符 \t。
    '''
    tan = re.escape(BS + 'tan')
    s = re.sub(tan + r'[ ]*\^[ ]*[{][ ]*1[ ]*[}]', lambda m: BS + 'arctan', s)
    s = re.sub(tan + r'[ ]*\^[ ]*1(?![0-9])', lambda m: BS + 'arctan', s)
    s = re.sub(r'(?<![A-Za-z0-9_}\\x01])2[ ]*F[ ]*_[ ]*[{][ ]*([0-9]+)[ ]*[}]',
               lambda m: '{}_2F_{' + m.group(1) + '}', s)
    return s


INT_SYM = r"(?:int|oint|iint|iiint)"
BS = "\\"                       # 一个反斜杠（源码里写成两个）
BS = chr(92)                    # 一个反斜杠                    # 正则里表示"字面反斜杠"
GREEK = ("theta|varphi|phi|psi|tau|xi|eta|zeta|mu|nu|lambda|sigma|"
         "omega|alpha|beta|gamma|delta")
# 微分号后面可能是字母、上标，或常见希腊字母命令（避免把普通变量 d 也换掉）
GREEK_VARS = ("theta", "varphi", "phi", "psi", "tau", "xi", "eta",
              "zeta", "mu", "nu", "lambda", "sigma", "omega", "alpha",
              "beta", "gamma", "delta")


def fix_integrals(s):
    """积分上下限统一（用户第 1 点）。

    全书 5360 处是 \\int_{a}^{b}（上下限在积分号右侧），43 处带 \\limits、
    少数写成 \\int_0^1 不带花括号——统一成前者：去掉 \\limits、把裸的
    上下限补成花括号（上下限同时处理，避免只改一半）。
    """
    lim = r"(\\[a-zA-Z]+|[A-Za-z0-9])"        # 立限：字母数字或 \infty 这类命令
    bare = r"(?:_\s*(?![{])" + lim + r")?(?:\^\s*(?![{])" + lim + r")?"
    for cmd in ("int", "oint", "iint", "iiint"):
        c = BS + cmd
        s = s.replace(c + BS + "limits", c)
        s = re.sub(re.escape(c) + bare,
                   lambda m, c=c: (c
                                  + ("_{" + m.group(1) + "}" if m.group(1) else "")
                                  + ("^{" + m.group(2) + "}" if m.group(2) else "")),
                   s)
    return s


def fix_differential(s):
    r"""微分号 d 统一为直立体（用户第 5 点）。

    逐字符扫描，边界全显式：d 的前一个字符若是字母或反斜杠（\det、ad）或
    下标/上标位置（x_d）就跳过；后面紧跟变量（字母 / \希腊字母命令 / 上标）
    才换成 \mathrm{d}，并吃掉中间的空格。已写好的 \mathrm{d} 与 text 环境
    先保护起来，避免 {{d}} -> {{\mathrm{{d}}}} 套娃。
    """
    hold = []

    def keep(m):
        hold.append(m.group(0))
        return "\x01%d\x01" % (len(hold) - 1)

    protect = (re.escape(BS + "mathrm") + r"\s*\{\s*d\s*\}"
               + "|" + re.escape(BS) + r"(?:text|textrm|textit)\s*\{[^{}]*\}")
    s = re.sub(protect, keep, s)
    out, i, n = [], 0, len(s)
    chain_end = -1            # 上一个 \mathrm{d} 后面那个变量的结束位置
    while i < n:
        chain = (i == chain_end)      # dxdy：变量后紧跟的 d 也要转
        if s[i] == "d" and (chain or i == 0
                           or not (s[i - 1].isalpha()
                                   or s[i - 1] == BS
                                   or s[i - 1] in "_^")):
            j = i + 1
            while j < n and s[j] == " ":
                j += 1
            ok = False
            if j < n and s[j].isalpha() and s[j] != "d":
                ok = True
            elif j < n and s[j] == "^":
                ok = True
            elif j < n and s[j] == BS:
                cmd = re.match(re.escape(BS) + r"([a-zA-Z]+)", s[j:])
                ok = bool(cmd) and cmd.group(1) in GREEK_VARS
            if ok:
                out.append(BS + "mathrm{d}")
                chain_end = j + 1          # 变量下一轮原样输出，其后可续 d
                i = j                      # 顺带吃掉 d 与变量之间的空格
                continue
        out.append(s[i])
        i += 1
    s = "".join(out)
    for i, v in enumerate(hold):
        s = s.replace("\x01%d\x01" % i, v)
    return s

def tidy_math(s):
    """数学片段里的 OCR 空格病：'9 8 0 1' -> '9801'，'\\sum_ {' -> '\\sum_{'。"""
    s = fix_ocr_artifacts(s, math=True)
    s = SUB_GAP.sub(r"\1", DIGIT_GAP.sub("", s))
    # e^x^2 / e^{a}^{b} 这类双上标是语法错误，合并成 e^{x^{2}}
    for _ in range(2):
        s = re.sub(r"\^([^\s{}])\^([^\s{}])", r"^{\1^{\2}}", s)
        s = re.sub(r"\^\{([^{}]{0,60})\}\s*\^\{([^{}]{0,60})\}", r"^{\1^{\2}}", s)
    # 嵌套过深而合并不掉的连环上标（2^{2^{2^{2}}}^{3.5}）：只保留第一个
    s = re.sub(r"(\^(?:\{[^{}]*\}|[^\s{}]))\s*\^\{[^{}]*\}", r"\1", s)
    s = re.sub(r"(\^(?:\{[^{}]*\}|[^\s{}]))\s*\^\{[^{}]*\}", r"\1", s)
    s = kill_bad_cmds(fix_cmds(symfix(break_digits(s))))
    s = merge_double_scripts(guard_rowbreak_bracket(s))
    s = fix_arctan_hypergeom(s)
    return fix_integrals(fix_differential(fix_array_rows(s)))


# --- 行内 "$" 真伪判定 --------------------------------------------------------
# 推文里 "$100 and $200 Pro tiers" 会被当成两段行内公式，把整句吞进数学模式，
# 于是出现 "100and200Protiers" 这类乱码。判定：屏蔽 \命令 后还剩 3 个以上
# 连写字母的，不是数学，按字面美元处理。
MASK = "@@%d@@"
MASK_RE = re.compile(r"@@(\d+)@@")
EN3 = re.compile(r"[A-Za-z]{3,}")
CMD_ONLY = re.compile(r"\\[A-Za-z]+")
CMD_ALL = re.compile(r"\\[A-Za-z]{2,}")
# 连参数一起屏蔽：\operatorname{arctanh} 的 arctanh 不是英文散文
CMD_FULL = re.compile(r"\\[A-Za-z]+\s*(?:\{[^{}]*\})*")


def looks_like_math(inner):
    """屏蔽 LaTeX 命令后，还剩 3 个以上连写拉丁字母、或者出现中文 → 不是数学。"""
    if CJK.search(inner):
        return False
    return not EN3.search(CMD_FULL.sub(" ", inner))


# OCR 有时把 LaTeX 排版源码本身当正文抓进来（\begin{picture}、\put、\makebox…），
# 这些不是数学内容：留在书里既报错又难看，整行/整块删掉
LATEX_JUNK = re.compile(
    r"\\(?:put|makebox|framebox|qbezier|multiput|oval|shortstack|"
    r"documentclass|usepackage|newcommand|renewcommand|setlength|"
    r"includegraphics|pagestyle|tableofcontents|includegraphics)\b"
    r"|\\(?:begin|end)\{(?:picture|figure|table|tabular|enumerate|itemize|"
    r"document|center|quote|verbatim|minipage|thebibliography)\b")

# 出口兜底时必须"放行"的公式块骨架行。
# 注意 LATEX_JUNK 也匹配 \begin{center}，而那是公式块的骨架——一旦被兜底删掉，
# 独立公式就退化成段落里的内联盒，相邻公式与文字挤成一个跨上百行的巨型段落
# （实测 Overfull 从个位数涨到 448，页数虚降 858→576）。
SCAFFOLD = re.compile(
    r"^\s*(?:%"
    r"|\\begin\{(?:center|adjustbox|gathered|entrybox)\}"
    r"|\$?\\end\{(?:center|adjustbox|gathered|entrybox)\}"
    r"|\$|\})")


def split_dollars(s):
    # OCR 也写 \( ... \) 形式的行内公式；先统一成 $...$（否则会被当文本，
    # 或在数学块里触发 "Missing $ inserted"，把后面的中文整段排进数学模式）
    s = re.sub(r"\\\((.*?)\\\)", lambda m: "$" + m.group(1) + "$", s, flags=re.S)
    return _split_dollars(s)


def _split_dollars(s):
    """按 $ 切分，逐段判定 -> [(kind, text)]，kind 为 math / text / dollar。

    OCR 常把 $ 写成奇数个（跨行公式），正则配对会整行失效，故不按配对切：
    含 LaTeX 命令且不像英文句子的段一律当数学（不论奇偶），奇数位的普通段
    当散文；以数字开头的奇数段（"$100 and"）判为货币号。
    """
    out = []
    for i, seg in enumerate(s.split("$")):
        odd = bool(i % 2)
        if seg.strip() and CMD_ALL.search(seg):
            # 判定放宽：只要段里有 LaTeX 命令就当数学——判不准的代价是把源码
            # 排到书上，比把一段公式当散文严重得多
            out.append(("math", seg))
        elif seg.strip() and odd and looks_like_math(seg):
            out.append(("math", seg))
        elif odd and re.match(r"\s*\d", seg):
            out.append(("dollar", seg))
        else:
            out.append(("text", seg))
    return out


def mask_inline(s):
    """把数学段换成占位符（送翻译时保护公式）。"""
    hold, out = [], []
    for kind, seg in split_dollars(s):
        if kind == "math":
            hold.append("$" + seg + "$")
            out.append(MASK % (len(hold) - 1))
        else:
            out.append(seg)
    return "".join(out), hold


def unmask(s, hold):
    """还原 $...$。

    译文里编号可能被模型改动、或缓存是旧分段写的（编号与当前 hold 对不上）——
    越界时**必须删掉占位符**，不能原样保留：`@@0@@` 会直接印在书上（质检清单里
    "OCR占位符"那 6 处就是这么来的）。
    """
    def f(m):
        i = int(m.group(1))
        return hold[i] if 0 <= i < len(hold) else ""
    return MASK_RE.sub(f, s)


# --- HTML 表格 -> 分行结构 -----------------------------------------------------
TROW = re.compile(r"<tr[^>]*>(.*?)</tr>", re.S | re.I)
TCELL = re.compile(r"<t[dh][^>]*>(.*?)</t[dh]>", re.S | re.I)
TABLE_ANY = re.compile(r"<t(?:able|r|d|h)\b", re.I)


def expand_table(s):
    """<table> 行 -> [(首列, 其余列拼接), ...]；无 tr 时按 td 切。"""
    rows = TROW.findall(s)
    if not rows:
        cells = [strip_html(c).strip() for c in TCELL.findall(s)]
        cells = [c for c in cells if c]
        return [("", " ".join(cells))] if cells else []
    out = []
    for r in rows:
        cells = [strip_html(c).strip() for c in TCELL.findall(r)]
        cells = [c for c in cells if c]
        if not cells:
            continue
        out.append((cells[0], " ".join(cells[1:])))
    return out


def env_balanced(text):
    """True when every \\begin{env} has a matching \\end{env} in order."""
    begins, ends = [], []
    for kind, name in ENV.findall(text):
        (begins if kind == "begin" else ends).append(name)
    return begins == ends


def brace_delta(text):
    """{ count minus } count, ignoring escaped \\{ and \\} (and \\\\)."""
    d = 0
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            d += 1
        elif c == "}":
            d -= 1
        i += 1
    return d


def math_balanced(text):
    return env_balanced(text) and brace_delta(text) == 0


LONGDIGIT = re.compile(r"\d{30,}")


def break_digits(s):
    """超长数字串（OCR 认出的几十位大数）插入 \\allowbreak，免得冲出页宽。"""
    return LONGDIGIT.sub(
        lambda m: r"\allowbreak ".join(m.group(0)[i:i + 24]
                                       for i in range(0, len(m.group(0)), 24)), s)


def _esc_plain(s):
    buf = []
    for ch in s:
        if ch < " " and ch not in "\n\t":
            continue                       # 控制字符（OCR 残留）会让 TeX 报 invalid character
        if EXOTIC.match(ch):
            continue                       # RTL 文字与 OCR 噪声字符：删
        if ch in MATHCMD:
            buf.append(MATHCMD[ch])
        elif ch in SYMNEED_CHARS:
            buf.append(r"\mbsym{%s}" % ch)
        elif ch in ESCAPE:
            buf.append(ESCAPE[ch])
        elif ch in SYMBOL:
            buf.append(SYMBOL[ch])
        else:
            buf.append(ch)
    return "".join(buf)


SYMNEED_CHARS = set("\u2460\u2461\u2462\u2463\u2464\u2465\u2466\u2467\u2468\u2469"
                    "\u246a\u246b\u246c\u246d\u246e\u246f\u2470\u2471\u2472\u2473"
                    "\u00a7")   # 只放 SimSun 确实有字形的（✕○● 之类它没有，走 MATHCMD）


def esc_text(s):
    """文本模式转义。

    先把 OCR 清洗（连字 ﬁ→fi、逐字母英文、HTML 残片、反三角记号…）放在这里做，
    而不是散落在各个调用点——文本出口有正文/标题/表格单元格/显示块标签行四条，
    之前总有漏网的（连字就是这么漏过去的）。
    """
    s = fix_ocr_artifacts(s)
    s = break_digits(s) if LONGDIGIT.search(s) else _esc_plain(s)
    return no_break_punct(s)          # 中文标点不许出现在行首（见 no_break_punct）


# 中文 + 全角标点一起处理：全角标点也只在中文字体里有字形，
# 留在数学模式里同样报 Missing character
CJK_RUN = re.compile(r"[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af\u3000-\u303f\uff01-\uff5e]+")


def fix_cjk(s):
    """数学模式里的中文 -> \\mbsym{}（切到中文字体）。

    注意不能只换成 \\text{}：\\text 在数学模式用的仍是数学文本字体（OT1/ntx），
    没有 CJK 字形，2000+ 个中文会直接变成 Missing character 被丢掉。
    """
    s = MATH_RM_CJK.sub(
        lambda m: "\\mbsym{%s}" % re.sub(r"\s+", "", m.group(1)), s)
    # \text{中文} 同样要换中文字体（数学模式里 \text 用数学文本字体，无 CJK 字形）
    s = re.sub(r"\\text\{([^{}]{0,120})\}",
               lambda m: ("\\mbsym{%s}" % m.group(1))
               if CJK_RUN.search(m.group(1)) else m.group(0), s)
    holder = []

    def keep(m):
        holder.append(EXOTIC.sub("", m.group(0)))   # 已包裹的里面也要清掉无字形字符
        return "\x01%d\x01" % (len(holder) - 1)

    s = re.sub(r"\\mbsym\{[^{}]*\}|\\text\{[^{}]*\}", keep, s)   # 已包裹的先保护
    s = CJK_RUN.sub(lambda m: "\\mbsym{%s}" % m.group(0), s)
    s = re.sub("\x01(\\d+)\x01", lambda m: holder[int(m.group(1))], s)
    return s.replace("\x01", "")          # 占位符万一没还原也不能漏进正文


# 数学环境：这些环境里的 & 是列分隔符，要留着
ARR_SPAN = re.compile(
    r"\\begin\{(array|matrix|pmatrix|bmatrix|Bmatrix|vmatrix|Vmatrix|"
    r"smallmatrix|cases|aligned|gathered|split|subarray)\}"
    r".*?\\end\{\1\}", re.S)


def escape_outside_array(t):
    """把数学环境之外的 & 处理掉。

    注意不能用 \\&：那是文本模式命令，放在 $...$ 里会报
    "Misplaced alignment tab character &"，必须写成 \\text{\\&}。
    """
    if "&" not in t:
        return t
    segs, pos = [], 0
    for m in ARR_SPAN.finditer(t):
        segs.append(t[pos:m.start()].replace("&", r"\text{\&}"))
        segs.append(m.group(0))
        pos = m.end()
    segs.append(t[pos:].replace("&", r"\text{\&}"))
    return "".join(segs)


def fix_math(s):
    """Repairs for one inline math chunk (paired \\left/\\right live inside it)."""
    s = tidy_math(fix_cjk(fix_math_words(s)))     # 先换词，再让 fix_cjk 处理新产生的 \text{中文}
    if len(re.findall(r"\\left\b", s)) != len(re.findall(r"\\right\b", s)):
        s = re.sub(r"\\(?:left|right)\b", "", s)
    # 行内公式里出现 \\ 多半是 OCR 噪声（会报 Misplaced \cr）；但 array/cases/matrix
    # 里的 \\ 是正当的行分隔符——删掉就会让一行多出 &，报 Extra alignment tab
    if not re.search(r"\\begin\{(?:array|cases|matrix|pmatrix|bmatrix|vmatrix|"
                     r"Vmatrix|smallmatrix|aligned|gathered|split)\}", s):
        s = re.sub(r"\\\\", " ", s)
    s = drop_unmatched_brace(s)          # 行内公式的花括号也要平衡
    return escape_outside_array(s)


def fix_block_text(t):
    """Repairs for a whole display block (pairs may span lines)."""
    # 块内本来就在数学模式，残留的 \( \) 与 $ 都是语法错误（Missing $ inserted）
    t = t.replace(r"\(", "").replace(r"\)", "").replace("$", "")
    t = tidy_math(fix_cjk(fix_math_words(t)))
    if len(re.findall(r"\\left\b", t)) != len(re.findall(r"\\right\b", t)):
        t = re.sub(r"\\(?:left|right)\b", "", t)
    return escape_outside_array(t)


def drop_unmatched_brace(text):
    """丢掉多余的 }，并在末尾补齐缺少的 }（比"删最后一个"安全得多）。"""
    out = []
    depth = 0
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\":
            out.append(text[i:i + 2])
            i += 2
            continue
        if c == "{":
            depth += 1
            out.append(c)
        elif c == "}":
            if depth > 0:
                depth -= 1
                out.append(c)
        else:
            out.append(c)
        i += 1
    if depth > 0:
        out.append("}" * depth)
    return "".join(out)


def try_fix_block(t):
    """Close unbalanced array envs / braces.  Returns None if beyond repair."""
    ob, oe = t.count(r"\begin{array}"), t.count(r"\end{array}")
    if ob > oe:
        t = t + " " + " ".join([r"\end{array}"] * (ob - oe))
    elif oe > ob:
        for _ in range(oe - ob):
            i = t.rfind(r"\end{array}")
            if i < 0:
                break
            t = t[:i] + t[i + len(r"\end{array}"):]
    t = drop_unmatched_brace(t)
    if not math_balanced(t):
        return None
    return t


def demote_to_text(t):
    """去掉 $ 与 LaTeX 命令，留下可读文字（仅用于统计/调试，正文不再使用）。"""
    t = re.sub(r"\\(?:begin|end)\{[a-zA-Z*]+\}", " ", t)
    t = re.sub(r"\\[A-Za-z]+", " ", t)
    t = re.sub(r"\\[^A-Za-z]", " ", t)
    t = t.replace("{", " ").replace("}", " ").replace("$", " ")
    return " ".join(t.split())


def strip_html(s):
    s = html.unescape(s)
    s = s.replace("\xa0", " ")
    s = re.sub(r"</?(?:div|table|tbody|thead|tr|th|center|p|span|font|br)[^>]*>", " ", s)
    s = re.sub(r"</?td[^>]*>", " ", s)
    s = re.sub(r"<[^>]{1,80}>", " ", s)
    s = re.sub(r"[ \t]{2,}", " ", s)
    return s


def tr(s):
    """英文散文 -> 中文（--no-translate 时原样返回）。"""
    return cn_translate.translate(s) if TRANSLATE else s


INLINE_MAX = 45          # 行内公式源码超过这个长度就提到独立公式，免得冲出页宽


def degraded_lines(body, level=1):
    """编译不过的块：剥掉结构外壳，退化成普通公式。

    level=1 去掉 array/matrix/cases 与列分隔；
    level=2 再拿掉 \\overbrace/\\left\\right/上下标（这些最容易造成花括号歧义）。
    宁可把多行对齐表压成一行公式，也不要把这页内容整段丢掉。
    """
    t = "\n".join(body)
    t = re.sub(r"\\(?:begin|end)\{(?:array|matrix|pmatrix|bmatrix|Bmatrix|"
               r"vmatrix|Vmatrix|smallmatrix|cases|aligned|gathered|split|"
               r"subarray)\}(?:\{[^{}]*\})?", " ", t)
    t = t.replace("&", " ").replace("\\\\", " ")
    if level >= 2:
        t = re.sub(r"\\(?:over|under)brace(?:\{[^{}]*\})?", " ", t)
        t = re.sub(r"\\(?:left|right)(?:[.()\[\]|<>]|\\[{}|])?", " ", t)
        t = re.sub(r"[\^_]\s*\{[^{}]{0,80}\}", "", t)
        t = re.sub(r"[\^_]\s*(?=[A-Za-z0-9])", "", t)
        t = drop_unmatched_brace(t)
    t = fix_block_text(t)
    if not math_balanced(t):
        t = try_fix_block(t)
    return t if (t and math_balanced(t)) else None


# ---- 公式排版：按关系符号对齐 ------------------------------------------------
# 顶层关系符号是"对齐锚点"（=、<、>、≤、≥、≈、±、≠、⇒、∈…）
REL_CMD = re.compile(r"\\(?:le|ge|leq|geq|approx|equiv|sim|to|pm|mp|ne|neq|propto|"
                     r"Rightarrow|Leftarrow|Leftrightarrow|iff|implies|impliedby|"
                     r"subset|subseteq|supset|supseteq|in|notin|mapsto|cong|simeq|"
                     r"asymp|doteq|triangleq|parallel|perp)\b")
REL_CH = "=<>"
OUTER_ENV = re.compile(r"^\\begin\{(array|matrix|pmatrix|bmatrix|vmatrix|Vmatrix|"
                       r"cases|aligned|gathered|split|smallmatrix|subarray)\}"
                       r"(?:\{([^}]*)\})?")
LONG_ROW = 62          # 单行源码超过此长度且含 2 个以上顶层关系 -> 拆行并对齐


RE_ENVD = re.compile(r"\\(begin|end)\{")


def top_rows(t):
    """按顶层 `\\\\` 切行。

    必须同时避开三处"假行分隔"：花括号内（`\\frac{a}{b}`）、环境内
    （`\\begin{array}{l} a \\\\ b \\end{array}` 里的 `\\\\`）、以及 `\\left...\\right`
    组内。后两者不加判断就会把 cases/括号组拆坏（报 Extra }, or forgotten \\right）。
    """
    rows, cur, depth, env, lr, br, i = [], [], 0, 0, 0, 0, 0
    while i < len(t):
        if t[i] == "\\":
            if t[i:i + 2] == "\\\\" and depth == 0 and env == 0 and lr == 0 and br == 0:
                rows.append("".join(cur))
                cur = []
                i += 2
                continue
            m = RE_ENVD.match(t, i)
            if m:
                env += 1 if m.group(1) == "begin" else -1
                if env < 0:
                    env = 0
            elif t.startswith(r"\left", i):
                lr += 1
            elif t.startswith(r"\right", i):
                lr = max(0, lr - 1)
            cur.append(t[i:i + 2])
            i += 2
            continue
        if t[i] == "{":
            depth += 1
        elif t[i] == "}":
            depth -= 1
        elif t[i] == "[":
            br += 1                       # \xrightarrow[R \to \infty]{} 的可选参数里
        elif t[i] == "]":                 # 出现 \\ 不是行分隔（曾导致 Misplaced \cr）
            br = max(0, br - 1)
        cur.append(t[i])
        i += 1
    rows.append("".join(cur))
    return rows


RE_CMDSTR = re.compile(r"\\[A-Za-z]+")


def _tok_len(s, i):
    """s[i] == '\\' 时该命令的长度。"""
    m = RE_CMDSTR.match(s, i)              # match(s, i) 不切片，避免 O(n²)
    return len(m.group(0)) if m else min(2, len(s) - i)


def _rel_len(s, i):
    """s[i] 处若是顶层关系符号则返回其长度，否则 0。"""
    if s[i] == "\\":
        m = RE_CMDSTR.match(s, i)
        return len(m.group(0)) if m and REL_CMD.fullmatch(m.group(0)) else 0
    return 1 if s[i] in REL_CH else 0


def _rel_pos(s, start=0):
    """第一个顶层关系符号的位置（无则 -1）。

    `\\left(...\\right)` 组内的关系不算顶层：往里插 `&` 会报
    "Extra }, or forgotten \\right"（实测 20+ 处）。
    """
    i, depth, lr, br, env = start, 0, 0, 0, 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = RE_ENVD.match(s, i)
            if m:                              # 行内嵌套 array/cases 里的关系号不是对齐点
                env += 1 if m.group(1) == "begin" else -1
                if env < 0:
                    env = 0
            L = _rel_len(s, i)
            if L and depth == 0 and lr == 0 and br == 0 and env == 0:
                return i
            if s.startswith(r"\left", i):
                lr += 1
            elif s.startswith(r"\right", i):
                lr = max(0, lr - 1)
            i += L or _tok_len(s, i)
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif c == "[":
            br += 1
        elif c == "]":
            br = max(0, br - 1)
        elif depth == 0 and lr == 0 and br == 0 and env == 0 and c in REL_CH:
            return i
        i += 1
    return -1


def chain_split(row, limit=52):
    """长链拆行：累计到超过 limit 才在下一个关系符号前断开。

    原来把整行塞进 adjustbox 缩到行宽——字又小又挤（"公式挤在一起"）。
    断得太碎同样难看（`P_0 = 200` 和 `t_{1/2} = 5000` 被拆开），所以按长度贪心断行。
    """
    pos = _rel_pos(row)
    if pos < 0 or len(row) <= limit:
        return [row]
    # 先按顶层关系号切段（关系号归入后一段），再"能放就放"地贪心装行
    segs, i, cur = [], 0, pos
    while True:
        nxt = _rel_pos(row, cur + 1)
        if nxt < 0:
            break
        segs.append(row[i:nxt])
        i = nxt
        cur = nxt
    segs.append(row[i:])
    segs = [x.strip() for x in segs if x.strip()]
    lines, acc = [], segs[0]
    for s in segs[1:]:
        # 绝不能把 `\left( ... \right)` 从中间断开（否则报 Extra \right / Missing }）
        if len(acc) + 1 + len(s) <= limit or not _lr_balanced(acc):
            acc += " " + s
        else:
            lines.append(acc)
            acc = s
    lines.append(acc)
    return lines


def merge_orphan_rows(rows):
    """把以 `^` / `_` 开头的行并回上一行。

    OCR 常把换行插在上下标中间（`... = r^{2}` / `^{2} - 2 = q^{2}`），
    单独成行会让公式读起来是错的（"换行以后题目是错的"）。
    """
    out = []
    for r in rows:
        if out and re.match(r"^\s*[\^_]", r):
            out[-1] = out[-1].rstrip() + r.strip()
        else:
            out.append(r)
    return out


def _lr_balanced(s):
    """`\\left` 与 `\\right` 是否配平（跨行的 `\\left(...\\right)` 不能插对齐点/断行）。"""
    return len(re.findall(r"\\left\b", s)) == len(re.findall(r"\\right\b", s))


def align_rows(rows):
    """给每行插入对齐点 `&`：放在第一个顶层关系符号前；以 + - ± · 开头的续行放行首。"""
    out = []
    for r in rows:
        r = re.sub(r"^\s*(?:\\quad|\\qquad|\\,|\\;|\\:|~|\s)+", "", r).strip()
        if not r:
            continue
        if not _lr_balanced(r):
            out.append(r)             # 该行属于跨行的 \left(...\right)，插 & 会报 Extra \right
            continue
        pos = _rel_pos(r)
        if pos > 0:
            out.append(r[:pos].rstrip() + " &" + r[pos:])
        elif pos == 0:
            out.append("& " + r)
        elif re.match(r"^(?:[-+]|\\pm\b|\\mp\b|\\cdot\b|\\times\b)", r):
            out.append("& " + r)                     # 对齐在关系号右列
        else:
            out.append(r)
    return out


def rows_to_env(name, rows):
    """把若干行放进 `aligned`/`gathered`。

    关键：行间必须显式写 `\\\\`。数学模式里源码换行只是一个空格，
    原来把多行直接堆进 gathered（不写 `\\\\`）会让整串公式挤成一行——这正是
    "公式完全挤在一起"的根源。
    """
    out = [r"\begin{%s}" % name]
    for k, r in enumerate(rows):
        out.append(r + (r" \\" if k < len(rows) - 1 else ""))
    out.append(r"\end{%s}" % name)
    return out


def build_display_body(t):
    """把修好的块文本排成 tex 行：单行居中；多行按关系号对齐（aligned）。"""
    flat = " ".join(t.split())            # 数学模式里换行=空格，先归一成一行
    m = OUTER_ENV.match(flat)
    if m:
        name, spec = m.group(1), (m.group(2) or "")
        closes = r"\end{%s}" % name
        j = flat.rfind(closes)
        if name in ("array", "aligned", "gathered") and j > 0 \
                and not flat[j + len(closes):].strip():
            inner = flat[m.end():j]
            rows = top_rows(inner) if "\\\\" in inner else [inner]
            cols = sum(1 for c in spec if c in "lcr")
            nrel = sum(1 for r in rows if _rel_pos(r) >= 0)
            # 单列 array 的推导：升级成按关系号对齐（单行但塞了多个关系号的先拆行）
            if name == "array" and cols <= 1:
                if len(rows) == 1:
                    rows = chain_split(rows[0])
                rows = merge_orphan_rows(rows)
                if len(rows) > 1 and sum(1 for r in rows if _rel_pos(r) >= 0) >= 2:
                    return rows_to_env("aligned", align_rows(rows))
            return [flat]                 # 表格 / cases / 多列 array：原样保留
        return [flat]
    # 含其它环境（cases / matrix / 嵌套 array…）：原样保留，绝不重整（重整会拆坏结构）
    if re.search(r"\\begin\{", flat):
        return [flat]
    # 无环境：源码里本就是多行的，一行就是一行（原来堆进 gathered 不写 \\，全挤成一行）
    src = [x.strip() for x in t.split("\n") if x.strip()]
    rows = src if len(src) > 1 else top_rows(flat)
    if len(rows) == 1:
        rows = chain_split(rows[0])
        if len(rows) == 1:
            return rows
    rows = merge_orphan_rows(rows)
    # 每行过长再拆
    expanded = []
    for r in rows:
        expanded.extend(chain_split(r))
    nrel = sum(1 for r in expanded if _rel_pos(r) >= 0)
    if nrel >= 2:
        return rows_to_env("aligned", align_rows(expanded))
    return rows_to_env("gathered", [r.strip() for r in expanded])


def display_lines(body):
    """独立公式的 tex 行：先 \\sbox 量宽，超行宽再按比例缩。

    原稿有 108 处 Overfull（最长超出 419pt），就是长积分式冲出页面。
    """
    body = [x for x in body if not (LATEX_JUNK.search(x) or CAS.search(x))]   # 剔除源码行
    if not body:
        return []
    key = hashlib.md5("\n".join(body).encode("utf-8")).hexdigest()[:12]
    if key in FIX_BLOCKS:              # 已由 _recover.py 修好：用修正后的原始 body 重排
        body = FIX_BLOCKS[key].split("\n")
        key = hashlib.md5("\n".join(body).encode("utf-8")).hexdigest()[:12]
    if (("DD" + key[:10]) in BAD3_BLOCKS or ("D" + key[:11]) in BAD2_BLOCKS
            or key in BAD_BLOCKS):
        # qa_check 已两轮确认：原样 / 降级排都编译不过（OCR 给的内容本身残缺）。
        # 再硬排只会把错误带上 PDF，故整块略去，并登记到 _skipped.tsv 備查。
        SKIPPED.append((CUR["acct"], CUR["name"], "\n".join(body)))
        # 不留空白条目：按质检规范写清"识别失败"并指向原推文
        return ["\\noindent\\textit{（本条公式在图像识别时残缺，未能可靠排版；请点本条右上角的原推文链接核对原图）}\\par"]
    t = fix_block_text("\n".join(body))
    if not math_balanced(t):
        t = try_fix_block(t)
        if t is None:
            return []        # 修不了就不排，绝不把 LaTeX 源码排到书上
    lines = build_display_body(t)
    # max totalheight 是必需的：只限宽的话，行数很多的公式块会比一页还高，
    # 落在可跨页的 entrybox 里时 tcolorbox 只能"就地分页"，把公式拦腰切断
    # （日志表现为 Using nobreak failed + Runaway argument + Forbidden control
    #  sequence，整份文档中止）。限高后超高的块会等比缩到一页内，至少排得下。
    def _vis(t):
        # 剥掉 LaTeX 命令与空白后的可见字符数，比源码长度更接近实际行宽
        return len(re.sub(r'\\[a-zA-Z]+|\s|[{}$]', '', t))
    def _empty_row(x):
        # OCR 把公式截断时会留下只有 `& =`（或 `& = \\`）的残行，排出来是空的一行
        return x.replace('\\', '').translate(
            str.maketrans('', '', '&=+- ')).strip() == ''
    lines = [x for x in lines if not _empty_row(x)]
    wide = max((_vis(x) for x in lines), default=0)
    head = ["%% MB:%s" % key,
            r"\begin{center}"]
    tail = [r"\end{center}", "%% MBEND:%s" % key]
    if wide > 62:
        # 太宽（超过 ~110 字符源码）仍用 adjustbox 等比缩，避免 Overfull；
    # 其余推导块走 align*，可跨页（质检 7–19 条的空白页问题）
        return (head
                + [r"\begin{adjustbox}{max width=\linewidth,"
                   r"max totalheight=0.88\textheight}$\displaystyle"]
                + [fix_cjk(x) for x in lines]
                + [r"$\end{adjustbox}"] + tail)
    if (len(lines) >= 10 and wide <= 75      # 高块+窄行：可跨页，避免整页空白
            and lines and lines[0].strip() == r'\\begin{aligned}'
            and lines[-1].strip() == r'\end{aligned}'):
        # 推导块：直接用顶层 align*，配合 \allowdisplaybreaks 可以跨页，
        # 这样页面剩余空间不足时公式会断行续排，而不是整块后移留下空白页。
        return (["%% MB:%s" % key, r'\begin{align*}']
                + [fix_cjk(x) for x in lines[1:-1]]
                + [r'\end{align*}', "%% MBEND:%s" % key])
    # 短块：普通居中公式，配合 \allowdisplaybreaks 可以跨页，
    # 页面就不会因为"放不下整块"而留白（质检 7–19 条）
    return (head
            + [r"\begin{adjustbox}{max width=\linewidth,"
               r"max totalheight=0.88\textheight}$\displaystyle"]
            + [fix_cjk(x) for x in lines]
            + [r"$\end{adjustbox}"] + tail)
          # 块结束标记：qa_check 用来判断报错行是否在块内


# 行首引导词：统一加粗，让"题面 / 解答"体例在全书中一致
LEAD_WORDS = frozenset(
    "求值 计算 求解 求 解 解答 证明 求证 验证 化简 因式分解 展开 讨论 注 提示 说明 "
    "练习 例 定理 引理 推论 评注 检查 检验 判断 确定 分析 思路 答案 结果 小结 点评 "
    "应用 利用 由 设 令 则 所以 因此 于是 从而 其中 注意到 综上 当 若 已知 情形".split())


def lead_split(s):
    """行首引导词 -> (含冒号的引导词, 其余)；不在词表里则返回 (None, 原文)。"""
    m = re.match(r"^\s*([\u4e00-\u9fff]{1,5})\s*([\uff1a:])\s*", s)
    if m and m.group(1) in LEAD_WORDS:
        return m.group(1) + "\uff1a", s[m.end():]
    return None, s


def conv_text_line(s):
    """一行散文 -> tex 行列表（$ 段转行内数学，过长者提为独立公式）。"""
    if re.search(r"</?[A-Za-z][^>]{0,60}>", s):
        s = strip_html(s)              # 漏网的 HTML 标签（<div align="center"> 等）
    # OCR 把这些表格的 HTML 标签吃掉了，只剩 "> >" 分隔符，整段挤成一行没法看：
    # 按分隔符拆成多行（拆分后不含 ">"，递归安全）；顺带清掉 border="1" 这类残片
    if len(re.findall(r"\s>\s", s)) >= 3:
        out = []
        for p in re.split(r"\s*>\s*", s):
            p = re.sub(r'(?:border|colspan|rowspan|width|height|align|valign)'
                       r'\s*=\s*"[^"]*"', " ", p).strip()
            if p:
                out.extend(conv_text_line(p))
        return out
    if LATEX_JUNK.search(s) or CAS.search(s):
        return []                      # LaTeX/CAS 源码噪声（picture/put/Mathematica…）：删
    s = s.replace("$$", "$")           # 行内文本里的 $$ 是 OCR 误用，按单个 $ 处理
    if not s.strip():
        return []
    m = HEAD.match(s)
    if m:
        return ["\\noindent\\textbf{%s}" % render_inline(m.group(1).strip())]
    segs = [(k, t) for k, t in split_dollars(s) if k != "text" or t.strip()]
    if len(segs) == 1 and segs[0][0] == "math":
        # 整行只有一个数学段：与 $$...$$ 一样按独立公式排放（居中、display 字号），
        # 否则同一本书里会一半居中一半居左、字号也一大一小
        return display_lines([segs[0][1].strip()])
    out, buf = [], []
    lead_used = False
    for kind, seg in segs:
        if kind == "math":
            mth = seg.strip()
            if len(mth) > INLINE_MAX:
                if buf:
                    out.append("".join(buf))
                    buf = []
                out.extend(display_lines([mth]))
            else:
                buf.append("$ %s $" % fix_math(mth))
        elif kind == "dollar":
            buf.append("\\$" + esc_text(seg))
        else:
            # OCR 漏写 $，把 LaTeX 数学源码留在散文里（"求值：S=\sum_{n=1}^{23}\arccot..."）。
            # 整段不像数学时，就把"从中文字句到第一个命令"切开：前面当散文，后面当公式
            if CMD_ALL.search(seg):
                if looks_like_math(seg):
                    mth = seg.strip()
                else:
                    k = seg.find("\\")
                    head = seg[:k]
                    mth = seg[k:].replace("$", "").strip()
                    if head.strip():
                        buf.append(esc_text(tidy_cjk_text(head)))
                if mth:
                    if len(mth) > INLINE_MAX:
                        if buf:
                            out.append("".join(buf))
                            buf = []
                        out.extend(display_lines([mth]))
                    else:
                        buf.append("$ %s $" % fix_math(mth))
                continue
            if not lead_used and seg.strip():
                lw, rest = lead_split(seg)
                if lw:
                    buf.append("\\textbf{%s}" % esc_text(lw))
                    buf.append(esc_text(tidy_cjk_text(rest)))
                    lead_used = True
                    continue
            buf.append(esc_text(tidy_cjk_text(seg)))
    if buf:
        res = "".join(buf).strip()
        # 整行最后只剩一个行内公式（OCR 漏写 $ 时走的"切命令"分支不会经过上面的提升判断）
        # -> 按独立公式居中排，避免同一本书里一半居中一半居左
        # 判据用 "含 LaTeX 命令" 而不是 looks_like_math：`\iiint_{D}(y-3)^{2}dxdydz`
        # 里 `dxdydz` 会让 looks_like_math 误判成散文，于是这一行一直留在行内
        if re.fullmatch(r"\$[^$]+\$", res) and CMD_ALL.search(res[1:-1]):
            return out + display_lines([res[1:-1].strip()])
        out.append(res)
    return out


# --- 出版质检报告里点出的 OCR 痕迹，统一在这里清洗 -------------------------
# Unicode 连字（“ﬁnd” 之类复制/检索都会出错），只展开连字与弯引号，
# 不能用 NFKC 全局规范化——那会把中文全角标点也压成半角
LIGATURE = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi",
            "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st",
            "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"'}
# 英文被 OCR 拆成逐字母（"U p p e r l i m i t"）
SPACED_ALPHA = re.compile(r"(?<![A-Za-z])(?:[A-Za-z][ \t]){2,}[A-Za-z](?![A-Za-z])")
# HTML 表格残片（border="1"> > > 之类）
HTML_ATTR = re.compile(r"\b(?:border|colspan|rowspan|align|valign|width|height|"
                       r"bgcolor|style|class|cellspacing|cellpadding)\s*=\s*[\"'][^\"']*[\"']",
                       re.I)
# 只清 HTML 标签/实体，绝不动数学关系号 < >（旧规则 [<>]{1,} 把不等号全删了）
ANGLE_RUN = re.compile(r"</?[A-Za-z][^<>]{0,60}>|<[A-Za-z/][^<>]{0,60}/?>|<[<>]>|&lt;|&gt;")
# 计算机代数系统源码（Mathematica/Wolfram），不是书上该有的内容
CAS = re.compile(r"ProductLog\s*\[|LambertW\s*\[|TraditionalForm|"
                 r"/\s*\.[a-z]\s*->|\bClearAll\b|\bClear\s*\[\s*[a-z]|:="
                 r"|"
                 r"\bPlot\s*\[|\bTable\s*\[|\bSum\s*\[|\bLog\s*\[|\bSin\s*\[|"
                 r"\bCos\s*\[|\bSqrt\s*\[|\bFullSimplify\s*\[|\bSimplify\s*\[|"
                 r"\bExpand\s*\[|\bIntegrate\s*\[|\bSolve\s*\[|\bFindRoot\s*\[|"
                 r"\bD\s*\[[a-z]|\bN\s*\[[^\]]*,\s*\d+\]|PolyGamma|FunctionExpand|"
                 r"E\s*\^\s*\*?\s*\(|切分\s*\[|数学输入|MATH INPUT|扩展键盘|上传\s*随机",
                 re.I)
# 报告点名的具体数值笔误（原推文精确值 19π²/288 = 0.6511197348…）
NUMFIX = {"0.6511174348": "0.6511197348"}


# 数学段里夹带的英文引导词/说明词（翻译阶段管不到公式内部），逐词换中文
MATH_WORDS = [
    (r"Evaluate\s*:", r"\\text{求值:}"),
    (r"\bEvaluate\b", r"\\text{求值}"),
    (r"\bCompute\b", r"\\text{计算}"),
    (r"\bCalculate\b", r"\\text{计算}"),
    (r"\bSolve\s+for\b", r"\\text{解}"),
    (r"\bSolving\b", r"\\text{解}"),
    (r"\bSolve\b", r"\\text{求解}"),
    (r"\bProve\b", r"\\text{证明}"),
    (r"\bShow\s+that\b", r"\\text{证明}"),
    (r"Where\s*:", r"\\text{其中:}"),
    (r"\bwhere\b", r"\\text{其中}"),
    (r"\bFind\b", r"\\text{求}"),
    (r"\bSolution\b", r"\\text{解}"),
    (r"\bAnswer\b", r"\\text{答案}"),
    (r"\bCheck\b", r"\\text{检验}"),
    (r"\bNote\b", r"\\text{注}"),
    (r"\bProblem\b", r"\\text{问题}"),
    (r"\byears?\b", r"\\text{年}"),
    (r"Lambert'?s\s+function", r"\\text{Lambert 函数}"),
    (r"\bLimit\b", r"\\text{极限}"),
    (r"\bExact\s+result\b", r"\\text{精确结果}"),
    (r"\bApproximate\s+result\b", r"\\text{近似结果}"),
]


def fix_math_words(s):
    for pat, rep in MATH_WORDS:
        s = re.sub(pat, lambda m, r=rep: r, s)
    return s


# OCR 积分表 / 导数表 / 拉氏变换表里残留的英文栏目名（全书其余部分已中文化）
TABLE_TERMS = [
    ("INTEGRATION BY PARTS & SUBSTITUTION", "分部积分与换元"),
    ("TRIGONOMETRIC INTEGRALS", "三角积分"),
    ("TRIGONOMETRIC PRODUCTS", "三角乘积"),
    ("HYPERBOLIC FUNCTIONS", "双曲函数"),
    ("EXPONENTIAL INTEGRALS", "指数积分"),
    ("LOGARITHMIC INTEGRALS", "对数积分"),
    ("RATIONAL FUNCTIONS", "有理函数"),
    ("DEFINITE INTEGRALS", "定积分"),
    ("FOURIER TYPE INTEGRALS", "傅里叶型积分"),
    ("INVERSE TRIGONOMETRIC", "反三角"),
    ("DOUBLE FACTORIAL", "双阶乘"),
    ("Fundamental Strip", "基本条带"),
    ("Common Name", "名称"),
    ("Position (or Displacement)", "位置（位移）"),
    ("Absition (or Absement)", "位移的积分"),
    ("Acceleration", "加速度"),
    ("Velocity", "速度"),
    ("Note:", "注："),
    # 术语勘误：lemniscate constant 的标准中文是"双纽线常数"（不是"心形线"= cardioid）
    ("心形线常数", "双纽线常数"),
    ("心形线方程", "双纽线方程"),
    ("SPECIAL FUNCTIONS", "特殊函数"),
    ("SPECIAL SUBSTITUTIONS", "特殊代换"),
    ("WHERE PATTERNS COMBINE", "图形组合之处"),
    ("Q. E. D.", "证毕"),
]

# 计算器界面 / 广告残留（整行删掉，不是书的内容）
NOISE_LINE = re.compile(
    r"TI-\d+\s*Plus\s*CE|NORMAL\s+FLOAT\s+AUTO|COMMERCIAL\s+CHATGPT", re.I)


# 图表里残留的成句英文（走不到翻译缓存的那些：显示块标签、表格拆行后的碎片）
EN_PHRASES = [
    # 第二轮清单点名的残留英文（正文文本层）
    (r"and\s+so\s+on", "等等"),
    (r"(?<![A-Za-z])so\s+on(?![A-Za-z])", "等等"),
    (r"(?<![A-Za-z])[sS][oO](?![A-Za-z])", "因此"),
    (r"(?<![A-Za-z])Solving(?![A-Za-z])", "求解"),
    (r"Proposed by\s+(.+?)\s+at\s+([A-Za-z\-]+)", r"由 \1 提出（\2）"),
    (r"Proposed by\s+(.+)", r"由 \1 提出"),
    (r"C is the constant of integration", "C 是积分常数"),
    (r"Use absolute value where required", "需要时使用绝对值"),
    (r"For definite integrals, ensure convergence", "对于定积分，需确保收敛"),
    (r"Many formulas require on parameters", "许多公式需要参数"),
    (r"with last two terms of", "后两项为"),
    # OCR 的空格数不固定（单空格/双空格混用），模式一律用 \s+
    (r"total\s+first\s+mean\s+delete\s+duplicates\s+more", "合计 第一 均值 删除重复 更多"),
    (r"total\s+first\s+mean\s+max\s+more", "合计 第一 均值 最大"),
    (r"first\s+mean\s+delete\s+duplicates\s+more", "第一 均值 删除重复 更多"),
    (r"first\s+mean\s+max\s+more", "第一 均值 最大"),
    (r"The last integral becomes equal to", "最后一个积分等于"),
    (r"But now consider that", "但此时须考虑"),
    (r"Therefore the only a's and b's allowed are such that", "因此允许的 a、b 只能是满足下式的"),
    (r"allowed are such that", "只能是满足下式的"),
    (r"RAMAKRISHNA MISSION VIVEKANANDA CENTENARY COLLEGE,\s*RAHARA,\s*KOLKATA", ""),
]


# 数学模式里 \text{}/\mathrm{} 包裹的英文（OCR 把英文塞进了数学环境）
# 只在这些组内部做替换，绝不碰变量名（\mathrm{e}、\mathrm{d}）
MATH_EN_GLOSSARY = [
    ("TrueValue", "真值"), ("true value", "真值"), ("ActualError", "实际误差"),
    ("ErrorBound", "误差界"), ("Error", "误差"), ("NumDig", "有效数字"),
    ("Step", "步骤"), ("find", "求"), ("Find", "求"), ("Prove", "证明"),
    ("where C i s", "其中 C 为"), ("where", "其中"), ("i s", "为"),
    ("Therefore", "因此"), ("Thus", "因此"), ("Hence", "所以"), ("Then", "则"),
    ("Let", "设"), ("Note", "注"), ("with", "其中"), ("for", "对"),
    ("when", "当"), ("from", "由"), ("because", "因为"), ("answer", "答案"),
    ("using", "用"), ("and", "且"), ("or", "或"), ("is", "为"), ("are", "为"),
    ("odd", "奇"), ("even", "偶"), ("In", "在"),
    ("HarmonicNumber", "调和数"), ("PolylogarithmFunction", "多重对数函数"),
    ("Polylogarithm", "多重对数"), ("DigammaFunction", "双伽马函数"),
    ("ZetaFunction", "ζ 函数"), ("Gammafunction", "Γ 函数"),
    ("ResiduesTheorem", "留数定理"), ("Heaviside Step", "Heaviside 阶跃"),
    ("AbReg", "阿贝尔正则化"), ("FullSimplify", ""),
    ("bydefinition", "按定义"), ("convergesifandonlyif", "收敛当且仅当"),
    ("usingFourierseries", "用傅里叶级数"), ("byTonelli", "由 Tonelli 定理"),
    ("byFrullani", "由 Frullani 定理"), ("byQueenproperty", "由 Queen 性质"),
    ("With", "其中"), ("For", "对"), ("Where", "其中"), ("Evaluate", "求值"),
    ("let", "设"), ("Function", "函数"), ("that", "且"),
    ("true\\ value", "真值"), ("iscatalanconstant", "为 Catalan 常数"),
    ("whereB", "其中 B"), ("isaBernoulliPolynomial", "为 Bernoulli 多项式"),
    ("BernoulliPolynomial", "Bernoulli 多项式"),
    ("Howtoevaluateit", "如何求之"), ("AbReg", "阿贝尔正则化"),
    # --- OCR 把英文句子的空格吃掉后粘成一个词（逐行核对后给出的译文） ---
    ("becausethefunctionsareorthogonalexceptwhen", "因为函数正交，除非"),
    ("viaAbel - regularized", "经阿贝尔正则化"),
    ("Ifweseethepatten , forfirst 3 termstheproductcomes", "观察规律可见，前 3 项的乘积为"),
    ("Ifweseethepatten", "观察规律可见"),
    ("Provetheclosed - form", "证明闭形式"),
    ("Solution", "解"), ("then", "则"), ("MonsterIntegral !", "巨型积分！"),
    ("Ifweaddupthesetwoequationswecanclearlyseethat", "两式相加即可清楚看出"),
    ("Initialvalue", "初值"), ("DirichletEtaFunction", "Dirichlet η 函数"),
    ("ExponentialIntegral", "指数积分"), ("Plug in", "代入"),
    ("Grandi ' sSeries , AbelSum", "Grandi 级数、Abel 和"),
    ("forthesecondsum", "对第二个和式"), ("theBformula", "B 公式"),
    ("Ahmedintegral", "Ahmed 积分"),
    ("TheArithmeticMeanofaandb", "a 与 b 的算术平均"),
    ("TheGeometricMeanofaandb", "a 与 b 的几何平均"),
    ("totheminimum", "到最小值"), ("tothemaximum", "到最大值"),
    ("viaL ' Hopital ' s", "用 L'Hôpital 法则"), ("Since", "因为"),
    ("isthegoldenratio", "为黄金比"),
    ("Thisseriesconvergesbecause", "该级数收敛，因为"),
    ("areanytwice - differentiablefunctions", "为任意二阶可导函数"),
    ("Theglobalminimumof", "全局最小值"),
    ("sincenodivisonby", "因为不能被…整除"),
    ("whichofcourseIF", "当然"), ("GeometricSeries", "几何级数"),
    ("MaclaurinSeries", "Maclaurin 级数"), ("soONLYthe", "所以只有"),
    ("givesusthecorrectvalue !", "给出正确值！"), ("gives", "给出"),
    ("LargeCircle", "大圆"), ("SmallCircle", "小圆"),
    ("LefttoRealer", "留予读者"), ("isirrational , sothisneverhappens", "是无理数，故这不会发生"),
    ("Theprincipalbranchvalueiswhen", "主值为当"),
    ("Theintegrandis", "被积函数为"),
    ("istobedetermined , soitwillmake", "待定，故可使"),
    ("Lower", "下"), ("whichisnotallowed", "这是不允许的"),
    ("Justareminderforlater", "此处仅作备忘"), ("Integratebyparts", "分部积分"),
    ("Answer", "答案"), ("areIntegers", "为整数"),
    ("Theformofyfor", "y 的形式，当"), ("whereclearly", "其中显然"),
    ("istheElli pt icIntegraloftheSecondKind", "为第二类椭圆积分"),
    ("whicharetheRealbranchesoftheWfunction", "即 W 函数的实分支"),
    ("isaneveninteger", "为偶整数"), ("sothatchecksout", "如此验证无误"),
    ("sothisonedoesNOTworkout", "故此式不成立"),
    ("oscillatingpart", "振荡部分"),
    ("isReal , soeverypartisnowReal .", "为实数，故各部分均为实数。"),
    ("Considerthecontinuousfunction", "考虑连续函数"),
    ("usingSchwingerparameterization", "用 Schwinger 参数化"),
    ("switchintegrationorder , byFubini", "交换积分次序，由 Fubini 定理"),
    ("afterealuatingtheGaussianintegral", "在算出高斯积分后"),
    ("upperincompletegammafunc", "上不完全 Γ 函数"),
    ("complementaryerrorfunction", "余误差函数"),
    ("Laplacetransformidentity", "Laplace 变换恒等式"),
    ("swapandevaluateinnerintegral", "交换并计算内层积分"),
    ("sinedifferenceidentity", "正弦差恒等式"),
    ("usinglogarithmicdifferentituon", "用对数微分法"),
    ("logarithmicdifferentiation", "对数微分法"),
    ("useLomber + W", "用 Lambert W"), ("useLambetWfunction", "用 Lambert W 函数"),
    ("integratewrta", "对 a 积分"), ("integratewrtu", "对 u 积分"),
    ("transformtotermsofa", "化为 a 的表达式"),
    ("(Usingseriesexpansionfor", "（对…作级数展开"),
    ("UseBetafunction", "用 Beta 函数"), ("useinversionformula", "用反演公式"),
    ("(byorthogonality : integralsvanishunlessn = m)", "（由正交性：除非 n = m，积分均为零）"),
    ("similarskeps", "类似地略去"), ("byVDT", "由 Vandermonde 行列式"),
    ("usingtheintegralrepresentation", "用积分表示"),
    ("usingEuler ' sformula", "用 Euler 公式"),
    ("integratingbyparts", "分部积分"), ("byFrellani", "由 Frullani 定理"),
    ("Limit", "极限"), ("byDominatedConvergence", "由控制收敛定理"),
    ("FromPierre ' sformula", "由 Pierre 公式"),
    ("useMellintransform", "用 Mellin 变换"),
    ("previouslyderived", "前面已导出"),
    ("thenumberofrealsolutionsis", "实解的个数为"),
    ("enforcesthebelow", "推出下式"), ("limitingresult", "极限结果"),
    ("useLar", "用"),
    ("Euler ' sproductformulafor", "Euler 的乘积公式，对"),
    ("takelogofbothsides", "两边取对数"),
    ("differentiatebothsideswrtx", "两边对 x 求导"),
    ("(diferentiatebothsidesagainwrtx)", "（两边再对 x 求导）"),
    ("theintegralrepresentation", "积分表示"), ("seePart 5", "见第 5 部分"),
    ("since", "因为"), ("bysymmetryandLobachevsky", "由对称性与 Lobachevsky"),
    ("divergesordinarily", "按通常意义发散"), ("seeNote 2", "见注 2"),
    ("usingthe gamma function", "用 Γ 函数"),
    ("afterreindexingandsubstitutingfor", "重排指标并代入"),
    ("byLobachevski", "由 Lobachevsky"), ("BequableRHS", "使右端相等"),
    ("setbaseto - 1 , seeifexponentiseven", "令底数为 -1，看指数是否为偶"),
    ("useFeynmantrick", "用 Feynman 技巧"), ("byDCT", "由控制收敛定理"),
    ("usingidentityinreplypost", "用回复中的恒等式"),
    ("byFubini", "由 Fubini 定理"), ("Dirichleteta", "Dirichlet η"),
    ("scalethetransform", "对变换作伸缩"), ("ontheprincipalbranch", "在主分支上"),
    ("fromGaussianformula", "由高斯公式"),
    ("byderivedresult", "由已导出的结果"), ("taylorserres", "Taylor 级数"),
    ("infinitepowertower", "无限幂塔"), ("thetowerconvergesto", "该塔式收敛于"),
    ("aftertheVDT", "在 Vandermonde 行列式之后"),
    ("arewellknownvalues", "为熟知的值"),
    ("I 'l l enclose the integration", "把积分括起来"),
    ("Integratingbypartsthelastintegration", "对最后一个积分分部积分"),
    ("Euler - MascheroniCo nstant", "Euler–Mascheroni 常数"),
    ("HarmonicNumberof", "调和数"), ("GeneralizedHarmonicNumber", "广义调和数"),
    ("PochhammerSymbol", "Pochhammer 符号"), ("constant", "常数"),
    ("Thewidthofeach", "每个的宽度"), ("TrueValue", "真值"),
    # --- 第二批复核后补的（缩写 / 月份 / 粘合短句） ---
    ("IBP", "分部积分"), ("Notethat", "注意到"), ("Observethat", "观察到"),
    ("fixed", "固定"), ("suchthat", "使得"), ("roots", "根"), ("Moreover", "此外"),
    ("Lets", "设"), ("times", "次"), ("Fractional part function", "小数部分函数"),
    ("Fractionalpartfunction", "小数部分函数"), ("prove", "证明"), ("Prove", "证明"),
    ("There are two answers", "有两个答案"), ("TRUE", "真"), ("FALSE", "假"),
    ("Goestozeo", "趋于零"), ("evaluate", "计算"), ("Evaluate", "计算"),
    ("rolls", "次"), ("fib .", "斐波那契"), ("aug", "8 月"), ("oct", "10 月"),
    ("nov", "11 月"), ("dec", "12 月"), ("sep", "9 月"), ("jan", "1 月"),
    ("feb", "2 月"), ("mar", "3 月"), ("apr", "4 月"), ("jun", "6 月"),
    ("jul", "7 月"),
    # --- 第三批复核后补的 ---
    ("years", "年"), ("valueof", "的值"), ("Evaluatedby", "由…计算"), ("Firstterm :", "第一项："),
    ("Upperlimit :", "上限："), ("upperlimit", "上限"), ("lowerlimit", "下限"),
    ("Provethat", "证明"), ("Lambert ' sfunction", "Lambert 函数"),
    ("notethat", "注意到"), ("eveninteger", "偶整数"), ("functionofa", "a 的函数"),
    ("Thuswehave", "因此有"), ("Notefor", "注：对"), ("SummationbyParts", "分部求和"),
    ("DiggammaFunction", "双伽马函数"), ("SineIntergial", "正弦积分"),
    ("FresnelC", "Fresnel C 积分"), ("FresnelS", "Fresnel S 积分"),
    ("c o rrespon ding", "对应"), ("c o nsecutive i ntegers", "连续整数"),
    ("see Sp ence ' sfunction", "见 Spence 函数"), ("Letsconsi der", "设"),
    ("useBetafunction", "用 Beta 函数"), ("Felix Mari", "Felix Marin"),
    # --- 第四批（复核后剩余项） ---
    ("MasterTheorem", "主定理"), ("sMasterTheorem", "的主定理"),
    ("CompleteElliptic", "完全椭圆"), ("PolylogarithmFinction", "多重对数函数"),
    ("IversonBracket", "Iverson 括号"), ("ResidueTheorem", "留数定理"),
    ("isaHankelContour", "为 Hankel 围道"), ("Order - sPolylogarithm", "阶多重对数"),
    ("Glaisher - KinkelinConstant", "Glaisher–Kinkelin 常数"),
    ("principl - branch", "主分支"),
    ("isakey - holecontour . Obsivoly", "是关键围道。显然"),
    ("note", "注"), ("Notethe", "注意"),
    ("takesanyvalue 0 . Inparticular , i t ' s", "可取任意值 0。特别地，"),
    ("whereIused", "其中用到"), ("JonquiereInversion", "Jonquière 反演"),
    ("SiandCiaretheSineIntegralandCosineIntegralfunctions, respectively",
     "Si 与 Ci 分别为正弦积分与余弦积分函数"),
    ("Eachintegralisequalto", "每个积分等于"),
    ("HeavisideStepFunction", "Heaviside 阶跃函数"), ("Euler - Mascheroni", "Euler–Mascheroni"),
    ("The integ rand has second order poles", "被积函数有二阶极点"),
    ("GoldenRatio", "黄金比"), ("OrderTwoPole", "二阶极点"),
    ("Fel ixMarin", "Felix Marin"), ("Felix Marin n", "Felix Marin"),
    ("whenever", "每当"), ("When", "当"), ("Whenever", "每当"),
    # --- 第五批 ---
    ("Observethattheintegrandhasdoublepoles", "观察到被积函数有二阶极点"),
    ("Observethe", "观察到"),
    ("twopolesindeR", "在 $\\mathbb{R}$ 内有两个极点"),
    ("PartialFrac.", "部分分式"), ("ArcSin", "arcsin"),
    ("StirlingAsymptotic Expansion", "Stirling 渐近展开"),
    ("order - 2 polesinside", "内部有二阶极点"), ("withresidues", "其留数为"),
    ("functionintegralrepresentati", "函数的积分表示"),
    ("HeavisideStep", "Heaviside 阶跃"), ("secondintegral", "第二个积分"),
    ("D i gamma Function", "双伽马函数"), ("Di gamma Function", "双伽马函数"),
    ("Residual (error)", "残差（误差）"),
    ("Catalan ^{\\prime} s", "Catalan 常数"),
    ("Function, i. e.", "函数，即"), ("~if~", "若"), ("The", "该"),
    # --- 第六批 ---
    ("respectively", "分别"), ("RiemannZetaFunction", "Riemann ζ 函数"),
    ("DilogarithmFunction", "二重对数函数"), ("ZelatinFunction", "ζ 函数"),
    ("without", "不含"), ("Therefere , - see (1) -", "因此——见 (1)——"),
    ("Actual\\ density", "实际密度"), ("Critical\\ density", "临界密度"),
    ("Faraday ' slaw", "Faraday 定律"), ("Ampere ' slaw", "Ampère 定律"),
    ("Wien ' sconstant", "Wien 常数"), ("AfterIBP", "分部积分后"),
    ("HarmonicNumber", "调和数"), ("something", "某个"),
    ("Earth~radius", "地球半径"), ("some", "某个"),
]

# 数学组内残留的网址（OCR 把出处链接粘进公式），整段删掉
URL_IN_MATH = re.compile(r"(?:\w{0,2}tt?ps?)\s*:\s*/\s*/\s*\S+(?:\s+\S+)*")
# 这些命令都用拉丁字体排内容：里面只要出现汉字就会 Missing character（实测 33 处）
EN_GROUP = re.compile(
    r"\\(text|mathrm|textrm|textsf|texttt|textnormal|mbox|mathbf|mathit|mathsf|"
    r"mathtt|operatorname\*?)\s*\{([^{}]*)\}")
# 数学模式里裸写的英文（没被 \text 包住），如 {x \le 17 \quad AND \quad x \ge -5}
MATH_BARE_EN = [
    # 第二轮清单点名的残留英文（数学环境里的裸词）
    (r"(?<![A-Za-z\\])so(?![A-Za-z])", r"\\text{因此}"),
    (r"(?<![A-Za-z\\])So(?![A-Za-z])", r"\\text{因此}"),
    (r"(?<![A-Za-z\\])SO(?![A-Za-z])", r"\\text{因此}"),
    (r"(?<![A-Za-z\\])Solving(?![A-Za-z])", r"\\text{求解}"),
    (r"(?<![A-Za-z\\])AND(?![A-Za-z])", r"\\text{且}"),
    (r"(?<![A-Za-z\\])and(?![A-Za-z])", r"\\text{且}"),
    (r"(?<![A-Za-z\\])even(?![A-Za-z])", r"\\text{偶}"),
    (r"(?<![A-Za-z\\])odd(?![A-Za-z])", r"\\text{奇}"),
    (r"(?<![A-Za-z\\])Given(?![A-Za-z])", r"\\text{已知}"),
    (r"(?<![A-Za-z\\])converges(?![A-Za-z])", r"\\text{收敛}"),
    # 过渡词/步骤词裸写在数学里（OCR 没加 \text）
    (r"(?<![A-Za-z\\])Let(?![A-Za-z])", r"\\text{设}"),
    (r"(?<![A-Za-z\\])let(?![A-Za-z])", r"\\text{设}"),
    (r"(?<![A-Za-z\\])For(?![A-Za-z])", r"\\text{对}"),
    (r"(?<![A-Za-z\\])for(?![A-Za-z])", r"\\text{对}"),
    (r"(?<![A-Za-z\\])Using(?![A-Za-z])", r"\\text{用}"),
    (r"(?<![A-Za-z\\])Since(?![A-Za-z])", r"\\text{因为}"),
    (r"(?<![A-Za-z\\])Hence(?![A-Za-z])", r"\\text{所以}"),
    (r"(?<![A-Za-z\\])Thus(?![A-Za-z])", r"\\text{因此}"),
    (r"(?<![A-Za-z\\])then(?![A-Za-z])", r"\\text{则}"),
    (r"(?<![A-Za-z\\])Note(?![A-Za-z])", r"\\text{注}"),
    (r"(?<![A-Za-z\\])We(?![A-Za-z])", r"\\text{我们}"),
    (r"(?<![A-Za-z\\])If(?![A-Za-z])", r"\\text{若}"),
    (r"(?<![A-Za-z\\])So(?![A-Za-z])", r"\\text{所以}"),
    (r"(?<![A-Za-z\\])By(?![A-Za-z])", r"\\text{由}"),
    (r"(?<![A-Za-z\\])where(?![A-Za-z])", r"\\text{其中}"),
    (r"(?<![A-Za-z\\])Plug in(?![A-Za-z])", r"\\text{代入}"),
    (r"(?<![A-Za-z\\])prove(?![A-Za-z])", r"\\text{证明}"),
    (r"(?<![A-Za-z\\])TRUE(?![A-Za-z])", r"\\text{真}"),
    (r"(?<![A-Za-z\\])FALSE(?![A-Za-z])", r"\\text{假}"),
    (r"(?<![A-Za-z\\])Goestozeo(?![A-Za-z])", r"\\text{趋于零}"),
    (r"(?<![A-Za-z\\])evaluate(?![A-Za-z])", r"\\text{计算}"),
    (r"(?<![A-Za-z\\])rolls(?![A-Za-z])", r"\\text{次}"),
    (r"(?<![A-Za-z\\])when(?![A-Za-z])", r"\\text{当}"),
    (r"There are two answers", r"\\text{有两个答案}"),
    (r"The width of each", r"\\text{每个的宽度}"),
    (r"(?<![A-Za-z\\])Sum(?![A-Za-z])", r"\\text{和}"),
    (r"(?<![A-Za-z\\])Determine(?![A-Za-z])", r"\\text{确定}"),
    (r"(?<![A-Za-z\\])Solve(?![A-Za-z])", r"\\text{求解}"),
    (r"(?<![A-Za-z\\])given(?![A-Za-z])", r"\\text{已知}"),
    (r"(?<![A-Za-z\\])with(?![A-Za-z])", r"\\text{其中}"),
    (r"(?<![A-Za-z\\])False(?![A-Za-z])", r"\\text{假}"),
    (r"(?<![A-Za-z\\])OR(?![A-Za-z])", r"\\text{或}"),
    (r"(?<![A-Za-z\\])constant(?![A-Za-z])", r"\\text{常数}"),
    (r"(?<![A-Za-z\\])s\.t\.(?![A-Za-z])", r"\\text{使得}"),
    (r"(?<![A-Za-z\\])Constant(?![A-Za-z])", r"\\text{常数}"),
    (r"net flux out of V", r"\\text{V 的净通量}"),
    (r"volume of V", r"\\text{V 的体积}"),
    (r"(?<![A-Za-z\\])or(?![A-Za-z])", r"\\text{或}"),
    (r"(?<![A-Za-z\\])Clearly(?![A-Za-z])", r"\\text{显然}"),
    (r"(?<![A-Za-z\\])Find(?![A-Za-z])", r"\\text{求}"),
    (r"(?<![A-Za-z\\])find(?![A-Za-z])", r"\\text{求}"),
    (r"(?<![A-Za-z\\])Sofarsogood(?![A-Za-z])", r"\\text{到目前为止一切正常}"),
    (r"(?<![A-Za-z\\])By the(?![A-Za-z])", r"\\text{由}"),
]
MONTHS = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
          'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}


def zh_author(s):
    """作者的英文署名块：`FelixMarin . 26 mar 2025` -> `Felix Marin，2025 年 3 月 26 日`。"""
    s = re.sub(
        r"Felix\s*Mar[in]+\s*\.?\s*(\d{1,2})\s*"
        r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s*(\d{4})",
        lambda m: "Felix Marin，%s 年 %d 月 %d 日"
        % (m.group(3), MONTHS[m.group(2)[:3].lower()], int(m.group(1))), s, flags=re.I)
    return re.sub(r"Felix\s*Mar[in]+", "Felix Marin", s)


def _gloss_group(s):
    # 组内若是出处链接/域名（OCR 把它们粘进公式），先清掉
    s = re.sub(r"\b[a-z]{2,}\s*\.\s*[a-z]{2,}\s*\.\s*[a-z]{2,}\b", " ", s)
    s = re.sub(r"(?:\w{0,2}tt?ps?)\s*:\s*/\s*/\s*\S+(?:\s+\S+)*", " ", s)
    s = re.sub(r"^\s*(?:dlmf|personal|www)\b.*$", "", s, flags=re.I)
    if not s.strip():
        return ""
    for en, cn in MATH_EN_GLOSSARY:
        # 长键（OCR 把整句粘成一个词）只要求前边界：`…exceptwhen` 后面紧跟 `m = k` 时
        # 若加上后边界就永远匹配不上（实测 2 处漏网）
        tail = "" if len(en) >= 12 else r"(?![A-Za-z])"
        s = re.sub(r"(?<![A-Za-z])" + re.escape(en) + tail,
                   cn.replace("\\", "\\\\"), s)
    return s


def gloss_math_en(s):
    """把 `\\mathrm{where}`、`\\text{Step 4:}` 这类英文换成中文。

    两个必须注意的点：
    1. 换成中文后不能再留在 `\\mathrm{}`（罗马字体没有汉字字形）——改 `\\text{}`；
    2. 替换成**纯拉丁**的内容（人名 `Felix Marin`、`Euler–Mascheroni`、删掉网址）
       同样要替换——曾经只在含中文时才动手，导致这类替换全被丢弃。
    """
    def f(m):
        cmd, raw = m.group(1), m.group(2)
        body = _gloss_group(raw)
        if body == raw:
            # 内容没变，但若里面已经有中文而命令不是 \text（例如 zh_author 把日期改成
            # "2025 年 5 月 18 日" 后仍留在 \mathrm{} 里），必须换成 \text{}：
            # 拉丁字体没有汉字字形，会报 "Missing character: There is no 年 in font ..."。
            if CJK.search(raw) and cmd != "text":
                return r"\text{%s}" % raw
            return m.group(0)
        if not body.strip():
            return ""                     # 网址之类的噪声：整段删掉
        if CJK.search(body) and cmd != "text":
            return r"\text{%s}" % body
        return r"\%s{%s}" % (cmd, body)
    return EN_GROUP.sub(f, s)


# 符号表（书末）：统一全书记号
SYMBOLS = [
    ("\\mathbb{N},\\mathbb{Z},\\mathbb{Q},\\mathbb{R},\\mathbb{C}",
     "自然数集、整数集、有理数集、实数集、复数集"),
    ("\\lfloor x\\rfloor,\\ \\lceil x\\rceil", "下取整（floor）、上取整（ceiling）"),
    ("\\binom{n}{k}", "二项式系数"),
    ("\\Gamma(s)", "伽马函数"),
    ("\\psi(x)", "双伽马函数（digamma）"),
    ("\\zeta(s)", "黎曼 $\\zeta$ 函数"),
    ("\\eta(s)", "Dirichlet $\\eta$ 函数"),
    ("\\operatorname{Li}_s(z)", "多重对数函数；下标 2 时为二重对数"),
    ("\\operatorname{erf},\\operatorname{erfc},\\operatorname{erfi}",
     "误差函数、余误差函数、虚误差函数"),
    ("\\operatorname{Si},\\operatorname{Ci},\\operatorname{Ei},\\operatorname{li}",
     "正弦积分、余弦积分、指数积分、对数积分"),
    ("B(x,y),\\ \\beta(x,y)", "Beta 函数"),
    ("B_n", "伯努利数"),
    ("H_n,\\ H_n^{(r)}", "调和数、广义调和数"),
    ("(a)_n", "Pochhammer 符号（升阶乘）"),
    ("\\operatorname{sgn}", "符号函数"),
    ("\\operatorname{Res}", "留数"),
    ("\\operatorname{PV}", "Cauchy 主值（principal value）"),
    ("\\Re z,\\ \\Im z,\\ \\overline{z}", "实部、虚部、共轭"),
    ("\\mathcal{L},\\ \\mathcal{F}", "拉普拉斯变换、傅里叶变换"),
    ("\\mathcal{O}", "大 O 记号（渐近阶）"),
    ("\\gamma", "Euler–Mascheroni 常数"),
    ("G", "Catalan 常数"),
    ("\\bar{\\omega}", "双纽线常数（lemniscate constant）"),
    ("\\varphi", "黄金比 $(1+\\sqrt5)/2$"),
    ("\\lim,\\ \\sum,\\ \\prod", "极限、求和、求积"),
    ("\\int,\\ \\oint,\\ \\iint,\\ \\iiint",
     "积分、回路积分、二重积分、三重积分"),
    ("x\\to a^{+},\\ x\\to a^{-}", "右极限、左极限"),
    ("\\mathrm{d}x", "微分元（与积分变量）"),
    ("\\Theta(x)", "Heaviside 阶跃函数"),
]
# 术语对照（英—中）：以生成器里实际用到的术语为准
TERMS = [
    ("integration by parts", "分部积分"),
    ("substitution", "换元"),
    ("partial fractions", "部分分式"),
    ("logarithmic differentiation", "对数微分法"),
    ("Feynman trick", "费曼技巧（对参数求导）"),
    ("residue theorem", "留数定理"),
    ("contour integral", "围道积分"),
    ("principal branch", "主分支"),
    ("analytic continuation", "解析延拓"),
    ("regularization（Abel）", "阿贝尔正则化"),
    ("dominated convergence", "控制收敛定理"),
    ("Fubini theorem", "Fubini 定理（交换积分次序）"),
    ("Frullani theorem", "Frullani 定理"),
    ("Tonelli theorem", "Tonelli 定理"),
    ("orthogonality", "正交性"),
    ("gamma function", "伽马函数"),
    ("digamma function", "双伽马函数"),
    ("polylogarithm", "多重对数函数"),
    ("dilogarithm", "二重对数函数"),
    ("harmonic number", "调和数"),
    ("Pochhammer symbol", "Pochhammer 符号"),
    ("lemniscate constant", "双纽线常数"),
    ("golden ratio", "黄金比"),
    ("asymptotic expansion", "渐近展开"),
    ("Stirling asymptotic", "Stirling 渐近展开"),
    ("Heaviside step function", "Heaviside 阶跃函数"),
    ("improper integral", "广义（反常）积分"),
    ("series convergence", "级数收敛"),
    ("power tower", "幂塔"),
    ("Abel sum", "Abel 和"),
    ("Fresnel integral", "Fresnel 积分"),
    ("sine/cosine integral", "正弦/余弦积分"),
    ("mean value", "平均值"),
    ("arithmetic/geometric mean", "算术/几何平均"),
]


def fix_ocr_artifacts(s, math=False):
    """展开连字、合并逐字母英文、清 HTML 残片、改反三角记号与已知数值笔误。

    math=True 表示当前在数学片段里（`\\cot^{-1}` 换成 `\\operatorname{arccot}`）；
    文本模式绝不能产出 LaTeX 命令——它紧接着会被 esc_text 二次转义成
    `\\textbackslash{}operatorname{arccot}` 这种可见乱码。
    """
    # 注意：这里是 lambda 的返回值（不是 re.sub 的替换模板），所以只能写一个反斜杠。
    # 写成 r"\\operatorname{arccot}" 会在正文里落下 \\operatorname —— 数学模式下 \\ 是换行，
    # 后接 {arccot} 会引发上百个 "Missing } inserted" 并让整个文档中止在 81 页。
    arccot = r"\operatorname{arccot}" if math else "arccot"
    for k, v in LIGATURE.items():
        if k in s:
            s = s.replace(k, v)
    s = SPACED_ALPHA.sub(lambda m: m.group(0).replace(" ", "").replace("\t", ""), s)
    s = HTML_ATTR.sub(" ", s)
    s = ANGLE_RUN.sub(
        lambda m: {"&lt;": "<", "&gt;": ">"}.get(m.group(0), " "), s)
    s = re.sub(r"\\cot\s*\^?\s*\{?\s*-\s*1\s*\}?", lambda m, a=arccot: a, s)
    # Mathematica 的输入输出标号：去掉标号保留数值（"Out[16] = 13, 0.33" -> " 13, 0.33"）
    s = re.sub(r"\b(?:Out|In)\s*\[\s*\d+\s*\]\s*=?", " ", s)
    # 文本形式的 cot^{-1} / cot−1（报告点名的歧义写法）
    s = re.sub(r"\bcot\s*(?:\^|\*\*)?\s*[-−]\s*1\b", "arccot", s)
    s = re.sub(r"\bcot\s*inverse\b", "arccot", s, flags=re.I)
    # OCR 把 "≠" 之类认成了 "\not g"：LaTeX 会把 \not + 普通字母拼成 \ng 这种
    # 并不存在的命令，数学字体没有对应字形（日志报 Missing character ŋ）。删掉 \not。
    # 注意加 (?![A-Za-z]) 以免误伤 \notin / \not\subset 这类真正的否定命令。
    s = re.sub(r"\\not(?![A-Za-z])\s*(?=[A-Za-z])", "", s)
    # \textcircled 在数学模式下无效（LaTeX Warning: invalid in math mode）：
    # 套一层 \text{} 让它在数学/文本两种模式下都合法。用逆序断言保证幂等，
    # 否则 fix_ocr_artifacts 被多次调用会套成 \text{\text{\textcircled{...}}}
    s = re.sub(r"(?<!\\text\{)\\textcircled\s*\{([^{}]*)\}",
               r"\\text{\\textcircled{\1}}", s)
    for k, v in NUMFIX.items():
        s = s.replace(k, v)
    for en, cn in TABLE_TERMS:
        if en in s:
            s = s.replace(en, cn)
    for pat, rep in EN_PHRASES:
        s = re.sub(pat, rep, s)
    if math:
        s = URL_IN_MATH.sub(" ", s)
        # OCR 常在小数点后多一个空格（"0. 882066"、"7075. 187447"），渲染出来是断开的数字
        s = re.sub(r"(\d)\.\s+(\d)", r"\1.\2", s)
        for pat, rep in MATH_BARE_EN:
            s = re.sub(pat, rep, s)
        # 裸写在数学里、**不在** \text{} 组内的长英文（如 \overbrace{D i gamma Function}）：
        # 只认长度 ≥10 的键——短键会误伤变量名
        for en, cn in MATH_EN_GLOSSARY:
            if len(en) >= 10 and re.search(r"[A-Za-z]", en):
                s = re.sub(r"(?<![A-Za-z\\])" + re.escape(en) + r"(?![A-Za-z])",
                           lambda m, c=cn: (r"\text{%s}" % c) if CJK.search(c) else c, s)
    s = gloss_math_en(zh_author(s))
    return s


HALF2FULL = {",": "，", ";": "；", ":": "：", "!": "！", "?": "？"}
CJK_SPACE = re.compile(r"(?<=[\u4e00-\u9fff])[ \t]+(?=[\u4e00-\u9fff])")
CJK_PUNCT_SPACE = re.compile(r"(?<=[\u4e00-\u9fff])[ \t]+(?=[，。；：！？、）】》」])")
CJK_HALF_PUNCT = re.compile(r"([\u4e00-\u9fff])[ \t]*([,;:!?])")


def tidy_cjk_text(s):
    """中文阅读习惯：中文之间不留空格、中文后的半角标点转全角。"""
    s = fix_ocr_artifacts(s)
    s = CJK_SPACE.sub("", s)
    s = CJK_PUNCT_SPACE.sub("", s)
    s = CJK_HALF_PUNCT.sub(lambda m: m.group(1) + HALF2FULL[m.group(2)], s)
    return s


def render_inline(s):
    """把一段文本按 $ 段与 LaTeX 命令渲染成 tex 片段（标题、表格单元格共用）。"""
    parts = []
    for kind, seg in split_dollars(s):
        if CAS.search(seg):
            continue                       # CAS 源码不是书的内容
        if kind == "math" and seg.strip():
            parts.append("$ %s $" % fix_math(seg.strip()))
        elif kind == "dollar":
            parts.append("\\$" + esc_text(seg))
        else:
            parts.append(esc_text(tidy_cjk_text(seg)))
    return "".join(parts)


def strip_mbsym(s):
    """文本模式里不需要换字体，把 \\mbsym{中文} 还原成中文。"""
    return re.sub(r"\\mbsym\{([^{}]*)\}", r"\1", s)


def _is_label_line(s):
    """块内的纯中文标签行（"真值：""实际误差："）——OCR 常把它们混进 $$ 块。"""
    t = re.sub(r"\\mbsym\{[^{}]*\}|\\text\{[^{}]*\}", "", s)
    return bool(CJK_RUN.search(t)) and not re.search(r"[=+\-^_\\{}]", t)


def flush_display(out, pending):
    """显示块：块内逐行分"标签行 / 数学行"，标签行不进数学模式。

    否则标签行里的中文标点（，：。！（））会落到数学模式里报 Missing character。
    """
    body = [x.strip() for x in pending if x.strip()]
    if not body:
        return
    group, kind = [], None

    def emit(k, lines):
        if not lines:
            return
        if k == "math":
            if not CUR.get("math_seen"):
                # 题面（本条第一个数学块）：按用户要求保持居中
                CUR["math_seen"] = True
                out.extend(display_lines(lines))
                return
            joined = "\n".join(x.strip() for x in lines).strip()
            if "\n" not in joined and 0 < len(joined) <= INLINE_MAX:
                # 短式同行：接在上一行文字后面；否则单独左对齐（都不居中）
                piece = "$ %s $" % fix_math(joined)
                if (out and out[-1].startswith("\\noindent")
                        and "\\begin{" not in out[-1]):
                    prev = out[-1]
                    tail = "\\par" if prev.endswith("\\par") else ""
                    if tail:
                        prev = prev[:-len(tail)]
                    out[-1] = prev.rstrip() + piece + tail
                else:
                    out.append("\\noindent " + piece + "\\par")
                return
            out.extend(display_lines(lines))
        else:
            out.extend("\\noindent %s\\par" % esc_text(strip_mbsym(x))
                       for x in lines if not CAS.search(x))

    for ln in body:
        k = "text" if _is_label_line(ln) else "math"
        if kind is None:
            kind = k
        if k != kind:
            emit(kind, group)
            group, kind = [], k
        group.append(ln)
    emit(kind, group)


def parse_md(md_text):
    """md -> 元素表：[('disp',[行]) | ('text',行) | ('row',(首列,余列))]。"""
    els = []
    in_disp = False
    buf = []
    for raw in md_text.split("\n"):
        s = raw.rstrip()
        st = s.strip()
        if in_disp:
            if st in ("$$", r"\]"):
                if not any(x.strip() for x in buf):
                    # OCR 常见写法 "$$\n$$\n公式\n$$"：第二个 $$ 是空块，忽略它继续收
                    continue
                els.append(("disp", buf))
                buf = []
                in_disp = False
            else:
                buf.append(s)
            continue
        m = re.match(r"^\$\$(.+?)\$\$\s*$", st)
        if m and m.group(1).strip():
            els.append(("disp", [m.group(1).strip()]))
            continue
        m2 = re.match(r"^\\\[(.+?)\\\]\s*$", st)          # \[ ... \] 写成一行
        if m2 and m2.group(1).strip():
            els.append(("disp", [m2.group(1).strip()]))
            continue
        if st == "$$" or st == r"\[":
            in_disp = True
            buf = []
            continue
        if TABLE_ANY.search(st):
            rows = expand_table(st)
            if rows:
                els.extend(("row", r) for r in rows)
                rest = strip_html(TABLE_ANY.sub(" ", st)).strip()
                if rest:
                    els.append(("text", rest))
                continue
        els.append(("text", s))
    if in_disp:
        els.append(("disp", buf))
    keep = []
    for e in els:
        if e[0] == "text":
            txt = e[1]
        elif e[0] == "row":
            txt = e[1][0] + " " + e[1][1]
        else:
            txt = ""
        if isinstance(txt, str) and NOISE_LINE.search(txt):
            continue                       # 计算器界面 / 广告残留
        keep.append(e)
    return keep


def collect_texts(els):
    """挑出待翻译片段（行内公式先 masked），返回 (texts, slots)。"""
    texts, slots = [], []
    for i, e in enumerate(els):
        if e[0] == "text":
            masked, hold = mask_inline(strip_html(e[1]))
            if llm_translate.need_translate(masked):
                slots.append((i, None, hold))
                texts.append(masked)
        elif e[0] == "row":
            for f, val in ((0, e[1][0]), (1, e[1][1])):
                masked, hold = mask_inline(val)
                if llm_translate.need_translate(masked):
                    slots.append((i, f, hold))
                    texts.append(masked)
    return texts, slots


def apply_texts(els, slots, translated):
    for (i, f, hold), dst in zip(slots, translated):
        src = unmask(dst, hold)
        if f is None:
            els[i] = ("text", src)
        else:
            h, r = els[i][1]
            els[i] = ("row", (src, r) if f == 0 else (h, src))


# 行首标点：OCR 把一句中文按公式切成好几行，于是下一段就成了"，…""；…""。…"
# 行首标点：OCR 把一句中文按公式切成好几行，于是下一段就成了"，…""；…""。…"
# 有的行带 \noindent，有的（表格块/公式后的续行）不带 —— 两种都要处理，
# 之前只匹配 \noindent 开头，漏了一大批（页面上仍能看到行首标点正是此故）。
LEAD_PUNCT = re.compile(
    r"^(\s*(?:\\noindent\s*)?(?:\\textbf\{)?\s*(?:\\nobreak)?)"
    r"([，。；：、！？）》」』”’])")
# 整行只有一个公式（可能被 \textbf 包着）却排在左边（用户报的"单行公式没居中"）
ONE_FORMULA = re.compile(r"^\\noindent\s*\\textbf\{\s*(\$[^$]+\$)\s*\}$")
TEXT_LINE = re.compile(r"^\\noindent")


def drop_lead_nobreak(prefix):
    r"""去掉前缀末尾的 \nobreak：标点被删/被并走后它已无意义，
    留着还会与紧随的汉字粘成 \nobreak因此 这种不存在的控制序列。"""
    return re.sub(re.escape(BS + "nobreak") + r"\s*$", "", prefix)


CJK_PUNCT = "，。、；：！？）》」』”’…"


def no_break_punct(s):
    """在中文标点前插 `\\nobreak`：TeX 允许在标点前断行，于是"，；。"会掉到行首
    （用户第 3 点）。加罚分后只能在本行断，符合中文禁则。幂等（已有 \\nobreak 不重复插）。
    """
    return re.sub(r"(?<!\\nobreak)([%s])" % re.escape(CJK_PUNCT), r"\\nobreak\1", s)


def polish(out):
    """出口的最后两道润色（逐行处理，幂等）。

    ① 行首标点：上一行是文字就并进去；上一行是独立公式块（无法并入）就去掉行首标点——
       中文排版不该让"，；。"出现在行首。
    ② 只含一个公式的行 → 提为独立居中公式（与全书体例一致）。
    """
    fixed = []
    for x in out:
        m = ONE_FORMULA.match(x.strip())
        if m:
            fixed.extend(display_lines([m.group(1)[1:-1].strip()]))
            continue
        m = LEAD_PUNCT.match(x)
        if m:
            if fixed and TEXT_LINE.match(fixed[-1]) and "\\begin{" not in fixed[-1]:
                fixed[-1] = (fixed[-1].rstrip()
                             + drop_lead_nobreak(x[:m.end(1)]))
            else:
                fixed.append(drop_lead_nobreak(x[:m.start(2)])
                             + x[m.end(2):].lstrip())
            continue
        fixed.append(x)
    return fixed


def render_els(els):
    out = []
    for e in els:
        if e[0] == "disp":
            flush_display(out, e[1])
        elif e[0] == "row":
            h, r = e[1]
            if CAS.search(r):                  # 单元格里的 CAS 源码不是书的内容
                r = CAS.sub(" ", r)
            line = ("\\noindent\\textbf{%s}" % render_inline(h)) if h.strip() else "\\noindent"
            if r.strip():
                line += "\\quad %s" % render_inline(r)
            out.append(line)
        else:
            out.extend(conv_text_line(e[1]))
    return out


def convert(md_text):
    """md -> list of tex lines（翻译在 main 里由 translate_els 完成）。"""
    return render_els(parse_md(md_text))


# 缓存里没有的待译片段（脚本只读缓存，不收网络请求）；主流程结束后写 _todo.tsv
MISS = collections.OrderedDict()
# 被 _bad_blocks.txt 略去的块（=内容缺失），主流程结束后写 _skipped.tsv 以便复核
SKIPPED = []
CUR = {"acct": "", "name": ""}
# 条目名 -> 书里显示的序号（按日期顺序重编，见主循环）；异常一览要用同一个号
DISPNUM = {}
NOTE = {}       # 条目名 -> 附注（SeriesIntegral 的题组名/标题，随来源链接行印出）


def apply_tr(els):
    """用译文缓存替换 els 里的散文；缺译片段记入 MISS 并原样保留。"""
    texts, slots = collect_texts(els)
    if not texts:
        return els
    cache = llm_translate.load_cache()
    out = []
    for s in texts:
        v = cache.get(s)
        if v is None:
            MISS[s] = MISS.get(s, 0) + 1
            out.append(s)
        else:
            out.append(v)
    apply_texts(els, slots, out)
    return els


def load_links(acct):
    """<下载目录>/<acct>/metadata.json -> {条目名: 原推文链接}（file 去扩展名即条目名）。

    下载目录可能在工程内也可能在上一级（本项目实际是 C:\\MathTrans\\downloads）——
    只认一个固定路径会导致**全书 2433 条来源链接一条都生成不出来**，故逐个候选根目录找。
    """
    out = {}
    for base in (ROOT, os.path.dirname(ROOT), os.path.dirname(os.path.dirname(ROOT)),
                 os.getcwd()):
        p = os.path.join(base, "downloads", acct, "metadata.json")
        if not os.path.exists(p):
            continue
        try:
            for x in json.load(io.open(p, encoding="utf-8")):
                stem = os.path.splitext(x.get("file") or "")[0]
                if stem and x.get("permalink"):
                    out[stem] = x["permalink"]
        except Exception:                                              # noqa: BLE001
            pass
        if out:
            break
    return out


ROOM_LINK = None      # 当前账号的链接表（main 里逐账号设置）


def split_name(name):
    """条目名 -> (节, 小节标签)。

    两种形态：`日期_序号`（九个账号章）与 `题组名_日期`（SeriesIntegral，如图
    `integral-1-10_2025-10-01`）。后者必须把**日期当节**、题组名当附注，
    否则书里会在"序号"的位置印出一个日期（用户报的"序号排版混乱"即此）。
    """
    parts = name.split("_")
    if parts and DATE.match(parts[0]):
        return parts[0], parts[-1]
    if len(parts) >= 2:
        if DATE.fullmatch(parts[-1]):
            return parts[-1], "_".join(parts[:-1])          # 节=日期，题组名=附注
        return "_".join(parts[:-1]), parts[-1]
    return name, ""


def main():
    rows = []
    for line in io.open(ENTRIES, encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        if len(p) >= 3:
            rows.append(p)

    accounts = []
    for r in rows:
        if r[0] not in accounts:
            accounts.append(r[0])

    os.makedirs(OUTDIR, exist_ok=True)
    stats = {"entries": 0, "missing_md": 0, "display": 0, "inline": 0, "verbatim": 0,
             "residual_en": 0, "zh": 0}

    for acct in accounts:
        globals()["ROOM_LINK"] = load_links(acct)
        items = [r for r in rows if r[0] == acct]
        L = ["%% %s \u2014\u2014 \u7531 make_content.py \u81ea\u52a8\u751f\u6210\uff0c\u52ff\u624b\u5de5\u4fee\u6539" % acct]
        cur_date = None
        seq = 0                     # 同一日期（小节）内重新顺序编号：001 002 003…
        for _, name, img in items:
            date, num = split_name(name)
            if date != cur_date:
                while L and not L[-1].strip():
                    L.pop()
                L.append("")
                L.append("\\section{%s}" % esc_text(date))
                L.append("")
                cur_date = date
                seq = 0
            md_text = read_ocr_text(TXT, acct, name)
            CUR["acct"], CUR["name"] = acct, name
            CUR["math_seen"] = False   # 题面标记：每条重新计
            if md_text is not None:
                els = parse_md(md_text)
                if TRANSLATE:
                    els = apply_tr(els)
                body = render_els(els)
            else:
                body = []
                stats["missing_md"] += 1
            # 出口兜底：不管 body 来自哪条渲染路径（正文/标题/表格单元格/显示块），
            # 含 LaTeX 排版源码或 CAS 源码的行一律不上书（骨架行除外，见 SCAFFOLD）
            body = [x for x in body
                    if SCAFFOLD.match(x)
                    or not (LATEX_JUNK.search(x) or CAS.search(x))]
            # 出口再兜一次：日期/署名的中文化 + 组内英文术语（只做安全替换，
            # 不碰数学符号）。有些渲染路径（表格行/显示块标签行）绕过了 fix_block_text，
            # 这一步保证它们也被清到。
            fixed = []
            for x in body:
                x = gloss_math_en(zh_author(x))
                if (re.fullmatch(r"\$[^$]+\$", x.strip())
                        and CMD_ALL.search(x.strip()[1:-1])
                        and len(x.strip()) > INLINE_MAX):   # 短式不在这里居中
                    fixed.extend(display_lines([x.strip()[1:-1].strip()]))
                else:
                    fixed.append(x)
            body = fixed
            # 再兜一次：整行只有一个公式（常被 \textbf 包着）→ 提为独立居中公式，
            # 与全书体例一致（用户第 4 点：有些单行公式没居中）。
            fin = []
            for k, x in enumerate(body):
                m1 = ONE_FORMULA.match(x.strip())
                if m1:
                    # 整行只有一个公式（多为题面/最终答案）：一律居中
                    fin.extend(display_lines([m1.group(1)[1:-1].strip()]))
                    continue
                # 兜底第二件事：行首中文标点。有些渲染路径（表格块、公式后的续行）
                # 不经过 render_els 的 polish，只在这一层才拦得住。
                # 相邻重复的加粗残片："…放射性衰变问题" 后面又来一行 "问题"：
                # 页面上会连成"问题问题"（第二轮质检第 2 条）。
                cur_txt = x.strip()
                for _tok in ("\\noindent", "\\textbf{", "\\par", "{", "}"):
                    cur_txt = cur_txt.replace(_tok, "")
                cur_txt = cur_txt.strip()
                if (fin and 2 <= len(cur_txt) <= 12
                        and "\\begin{" not in fin[-1]
                        and fin[-1].rstrip().endswith(cur_txt)):
                    continue
                m2 = LEAD_PUNCT.match(x)
                if m2:
                    if fin and TEXT_LINE.match(fin[-1]) and "\\begin{" not in fin[-1]:
                        fin[-1] = (fin[-1].rstrip()
                                   + drop_lead_nobreak(x[:m2.end(1)]))
                    else:
                        fin.append(drop_lead_nobreak(x[:m2.start(2)])
                                   + x[m2.end(2):].lstrip())
                    continue
                fin.append(x)
            body = fin
            if not any(x.strip() for x in body):
                stats["empty"] = stats.get("empty", 0) + 1
                continue                       # 空条目（编号下无内容）不再排出
            # 原始编号是 OCR 给的（常有跳号/乱序），显示用顺序号；\label 仍用 md 文件名，
            # 所以"识别异常条目一览"的页码交叉引用不受影响。
            # 注意：必须在"空条目丢弃"之后再编号，否则被丢掉的条目会占掉一个号，
            # 读者看到的就是 001 002 004 这种跳号。
            seq += 1
            # 序号一律用"同节内的顺序号"：原始编号常跳号/乱序，SeriesIntegral 那章
            # 的"编号"甚至是日期（会与其余九章的 001/002… 体例冲突）。
            # 非数字的标签（题组名/标题）留作附注，附在该条的来源链接行上。
            label = "" if re.fullmatch(r"\d+", num) else num.strip()
            num = "%03d" % seq
            DISPNUM[name] = num
            if label:
                NOTE[name] = label
            elabel = "en:%s:%s" % (acct.replace("_", "-"), name)
            # \subsection* 不计数，直接 \label 会记录到上一个计数器（可能悬空成 ??），
            # 用 \phantomsection 造一个锚点再 \label
            L.append("\\subsection*{%s}\\phantomsection\\label{%s}" % (esc_text(num), elabel))
            L.append("\\begin{entrybox}")
            if WITH_IMAGES:
                L.append("\\begin{center}")
                L.append("%s{%s}" % (IMGW, img))
                L.append("\\end{center}")
                L.append("")
            L.extend(body)
            link = (ROOM_LINK or {}).get(name)
            if link:                       # 每次来源都可点回原推文（出版稿的出处标注）
                note = NOTE.get(name, "")
                tail = "（%s）" % esc_text(note) if note else ""
                L.append("\\hfill{\\scriptsize\\href{%s}{\\color{structurecolor}"
                         "@%s\\ \u539f\u63a8\u6587}%s}\\par"
                         % (link, esc_text(acct), tail))
            L.append("\\end{entrybox}")
            L.append("")
            stats["entries"] += 1
            if TRANSLATE:
                stats["residual_en"] += sum(cn_translate.residual_en(x) for x in body)
                if any("\u4e00" <= c <= "\u9fff" for c in "".join(body)):
                    stats["zh"] += 1
        text = "\n".join(L).rstrip("\n") + "\n"
        io.open(os.path.join(OUTDIR, acct + ".tex"), "w",
                encoding="utf-8", newline="\n").write(text)
        print("  %-16s entries=%d" % (acct, len(items)))

    # content.tex : chapter per account（每章带 \label，供手工目录 \pageref 用）
    C = ["% content.tex \u2014\u2014 \u7531 make_content.py \u751f\u6210\uff0c\u52ff\u624b\u5de5\u4fee\u6539",
         "% \u7ae0 = \u8d26\u53f7\uff1b\u6b63\u6587\u5728 accounts/<\u8d26\u53f7>.tex\uff08\u7528 \\include \u4fbf\u4e8e \\includeonly \u8bd5\u70b9\u7f16\u8bd1\uff09",
         ""]
    T = ["% toc_manual.tex \u2014\u2014 \u7531 make_content.py \u751f\u6210\uff08\u624b\u5de5\u76ee\u5f55\uff09",
         "% \u7528\u56e0\uff1a\\include \u628a \\@writefile{toc} \u6761\u76ee\u653e\u5728\u5b50 aux \u91cc\uff0c\u800c\u5b50 aux \u662f\u5728",
         "% \\begin{document} \u8bfb\u4e3b aux \u65f6\u624d\u6267\u884c\uff0c\u90a3\u65f6 .toc \u5199\u6d41\u5c1a\u672a\u6253\u5f00\uff0c",
         "% LaTeX \u4f1a\u9759\u9ed8\u4e22\u5f03\u8fd9\u4e9b\u6761\u76ee\uff08\u89c1 latex.ltx \u7684 \\@writefile\uff09\uff0c\u6545\u76ee\u5f55\u6052\u4e3a\u7a7a\u3002",
         "% \u73b0\u6539\u4e3a\u76f4\u63a5\u8f93\u51fa\u6761\u76ee + \\pageref\uff08\u9875\u7801\u7531 label \u81ea\u52a8\u89e3\u6790\uff09\u3002",
         "", "\\chapter*{\u76ee\u5f55}", ""]
    for i, acct in enumerate(accounts, 1):
        its = [r for r in rows if r[0] == acct]
        dates = sorted({split_name(r[1])[0] for r in its})
        if not dates:
            span = ""
        elif dates[0] == dates[-1]:
            span = "\uff08%s\uff09" % dates[0]
        else:
            span = "\uff08%s \uff5e %s\uff09" % (dates[0], dates[-1])
        key = acct.replace("_", "-")
        C.append("\\chapter{%s}\\label{ch:%s}" % (esc_text(acct), key))
        C.append("\\noindent{\\small \u672c\u7ae0\u5171 %d \u6761\uff0c%d \u4e2a\u65e5\u671f%s}"
                 "\\par\\vspace{1em}" % (len(its), len(dates), span))
        C.append("\\include{accounts/%s}" % acct)
        C.append("")
        T.append("\\noindent\\textbf{\u7b2c %d \u7ae0}\\quad %s\\quad{\\small %d \u6761}\n"
                 "\\dotfill\\ \\pageref{ch:%s}\\par\\vspace{0.7em}"
                 % (i, esc_text(acct), len(its), key))
    # 主控文件（content.tex / toc_manual.tex）必须与 mathbook.tex 同目录：
    # mathbook.tex 里用的是 \input{content.tex}，相对的是主文件所在目录
    io.open(os.path.join(D, "content.tex"), "w",
            encoding="utf-8", newline="\n").write("\n".join(C))
    io.open(os.path.join(D, "toc_manual.tex"), "w",
            encoding="utf-8", newline="\n").write("\n".join(T) + "\n")

    print("outdir=%s  entries=%d  missing_md=%d" % (OUTDIR, stats["entries"], stats["missing_md"]))
    print("译中条目=%d  残留英文词=%d" % (stats["zh"], stats["residual_en"]))
    if MISS:
        p = os.path.join(D, "_todo.tsv")
        with io.open(p, "w", encoding="utf-8", newline="\n") as f:
            for s, n in sorted(MISS.items(), key=lambda kv: -kv[1]):
                f.write("%d\t%s\n" % (n, s.replace("\t", " ").replace("\r", " ")))
        print("待译片段 %d 条 -> _todo.tsv" % len(MISS))
    if SKIPPED:
        with io.open(os.path.join(D, "_skipped.tsv"), "w", encoding="utf-8", newline="\n") as f:
            for acct, name, txt in SKIPPED:
                f.write("%s\t%s\t%s\n" % (acct, name,
                                          txt.replace("\t", " ").replace("\n", " ")))
        print("被略去的公式块 %d 处 -> _skipped.tsv（待复核/恢复）" % len(SKIPPED))

    # sources.tex：数据来源与体例说明（放在正文最后）
    S = ["% sources.tex —— 由 make_content.py 生成", "",
         "\\chapter*{数据来源与体例说明}",
         "\\markboth{数据来源与体例说明}{数据来源与体例说明}"
         "\\addcontentsline{toc}{chapter}{数据来源与体例说明}", ""]
    S.append("本书内容取自 X（原 Twitter）十位数学博主公开发布的题目图片。"
             "体例为：章 = 账号，节 = 日期（或题组名，如 \\texttt{integral-1-1}），"
             "小节 = 当日序号；每条末尾给出该条对应的原推文链接，便于回溯核对。"
             "图像中的公式由 GLM-OCR 识别为文本，英文散文另经机器翻译；"
             "公式、符号、人名与账号名一仍其旧。")
    S.append("")
    S.append("\\begin{itemize}")
    for acct in accounts:
        its = [r for r in rows if r[0] == acct]
        S.append("\\item \\texttt{%s}（%d 条）" % (esc_text(acct), len(its)))
    S.append("\\end{itemize}")
    S.append("")
    S.append("著作权归各位原作者所有；本稿仅为个人学习与研究之用的整理稿。")
    if SKIPPED:                    # 识别异常条目一览（带交叉引用，读者可回原推文核对）
        S.append("")
        S.append("\\section*{识别异常条目一览}")
        S.append("\\addcontentsline{toc}{section}{识别异常条目一览}")
        S.append("下列条目的图像在识别时括号或环境被截断，无法可靠排版，"
                 "故未排入正文；此处列出出处（可点条目页码或右上角原推文链接核对）。")
        S.append("")
        S.append("\\begin{itemize}")
        _seen = set()                  # 同一条目可能有多个残块：去重，避免清单里重复列同一条
        for acct, name, _ in SKIPPED:
            date, num = split_name(name)
            num = DISPNUM.get(name, num)          # 用书里显示的序号，读者才对得上
            _key = (acct, date, num)
            if _key in _seen:      # 同一条目的多个残块只列一次
                continue
            _seen.add(_key)
            S.append("\\item \\texttt{%s}\\quad %s\\quad 第 %s 条\\quad"
                     "（见第 \\pageref{en:%s:%s} 页）"
                     % (esc_text(acct), date, num, acct.replace("_", "-"), name))
        S.append("\\end{itemize}")
    io.open(os.path.join(D, "sources.tex"), "w",
            encoding="utf-8", newline="\n").write(no_break_punct("\n".join(S)) + "\n")
    print("sources.tex 已生成（数据来源 + 识别异常一览）")

    # ---- preface.tex：正式前言（约 800 字，面向数学分析/竞赛读者）------------
    P = ["% preface.tex —— 由 make_content.py 生成", "",
         "\\chapter*{前言}",
         "\\markboth{前言}{前言}"
         "\\addcontentsline{toc}{chapter}{前言}", ""]
    P += [
        "这本合集整理自 X（原 Twitter）上十位长期发布数学题目的博主。"
        "他们的日常更新是短小的\"题—解\"一体推文：定积分、级数与无穷乘积、特殊函数恒等式、"
        "组合恒等式、实分析与复分析的技巧性计算，偶尔也有极限与不等式的证明题。"
        "这些题目短、切口巧、几乎每题都有一个不太容易想到的关键一步，很贴近"
        "数学分析习题课与竞赛训练的趣味，却散落在社交媒体的时间线里，既不便检索也容易失传，"
        "本书想把它们收拢成一部可翻、可查、可作练习素材的合集。",
        "",
        "\\textbf{定位与读者}。本书不是系统教程，而是一部\\textbf{题解合集}。"
        "假设读者已学过一元微积分与初步的级数理论，对复变函数、特殊函数有兴趣而不必熟练。"
        "适合三类读者：正在准备数学竞赛或考研数学分析、希望见题型的同学；"
        "讲授习题课的教师，需要现成的技巧性例题；以及把做积分当作消遣的爱好者。",
        "",
        "\\textbf{选题标准}。收录的条目须满足三条：题面自足（不依赖图片之外的上下文）；"
        "解法有明确的落点（换元、分部、对称性、级数展开、留数、参数求导、"
        "特殊函数恒等式等，至少其一）；结果可被独立验证（数值校验或与已知恒等式一致）。"
        "明显重复的题目、纯计算器截图与广告内容不予收录。",
        "",
        "\\textbf{难度标注与组织}。全书以\\textbf{账号}为章、以\\textbf{发布日期}为节、"
        "以当日\\textbf{原始序号}为小节。同一天的题目难度并不整齐，故不另作难度分级；"
        "读者可按章顺读，也可按主题跳读——积分与级数集中在 Diarytells、chris\\_juravich、"
        "fpmarin 三章，不等式与初等技巧多在美国数学竞赛账号 USDescartes 一章。",
        "",
        "\\textbf{解答的呈现原则}。本书尽量保留原作者思路：OCR 识别原文后，"
        "把叙述性英文译成中文，数学式按\\textbf{关系符号对齐}重排（多行推导统一在"
        "$=$、$\\le$、$\\approx$ 处对齐），长链在关系号处折行，避免把一行公式压缩到看不清。"
        "作者署名与出处一律保留，每条末尾附原推文链接，可点回核对原图。",
        "",
        "\\textbf{关于翻译与识别}。图像中的公式由 GLM-OCR 识别为文本，英文散文另经机器翻译。"
        "公式、符号、人名、账号名保持原样；若中译与原意有出入，以链接指向的原推文为准。"
        "少数条目的图像在识别时括号或环境被截断、无法可靠排版，已列入书末"
        "\"识别异常条目一览\"，给出出处与页码，供读者回原图补看。",
        "",
        "\\textbf{使用方式}。正文中的公式可复制检索；目录与各条来源链接均可点击；"
        "书末附\\textbf{符号表与术语对照}与\\textbf{参考文献}，前者统一记号，"
        "后者按 GB/T 7714—2015 著录每一条推文。全部著作权归各位原作者所有，"
        "本稿仅供个人学习与研究之用；如需转载其中题目，请循链接回到原推文并注明原作者。",
        ""]
    io.open(os.path.join(D, "preface.tex"), "w",
            encoding="utf-8", newline="\n").write(no_break_punct("\n".join(P)) + "\n")
    print("preface.tex 已生成（前言）")

    # ---- symbols.tex：符号表 + 术语对照 ---------------------------------------
    Y = ["% symbols.tex —— 由 make_content.py 生成", "",
         "\\chapter*{符号表与术语对照}",
         "\\markboth{符号表与术语对照}{符号表与术语对照}"
         "\\addcontentsline{toc}{chapter}{符号表与术语对照}", "",
         "\\section*{一、常用符号}", "\\begin{description}"]
    for sym, mean in SYMBOLS:
        Y.append("\\item[$%s$] %s" % (sym, mean))
    Y += ["\\end{description}", "", "\\section*{二、术语对照（英—中）}",
          "\\begin{description}"]
    for en, cn in TERMS:
        Y.append("\\item[%s] %s" % (en, cn))
    Y += ["\\end{description}", "",
          "说明：本书中文术语以\\textit{数学名词}（全国科学技术名词审定委员会）"
          "与通行译名为准；人名、账号名与函数缩写（如 Li、erf、Ci）保留拉丁字母写法。", ""]
    io.open(os.path.join(D, "symbols.tex"), "w",
            encoding="utf-8", newline="\n").write("\n".join(Y) + "\n")
    print("symbols.tex 已生成（符号表 %d 条 / 术语 %d 条）" % (len(SYMBOLS), len(TERMS)))

    # ---- refs.tex：参考文献（按 GB/T 7714—2015 网络资源著录）-------------------
    R = ["% refs.tex —— 由 make_content.py 生成（参考文献）", "",
         "\\chapter*{参考文献}",
         "\\markboth{参考文献}{参考文献}" "\\addcontentsline{toc}{chapter}{参考文献}", "",
         "按 GB/T 7714—2015 网络资源格式著录：作者. 题名[EB/OL]. 平台, 发布日期. "
         "URL（访问日期：2026-09-23）。", "", "\\small", "\\raggedright",
         "\\begin{enumerate}[leftmargin=1.6em,itemsep=0pt,parsep=3pt,topsep=2pt]"]
    nref = 0
    for acct in accounts:
        links = load_links(acct)
        for _, name, _ in [r for r in rows if r[0] == acct]:
            url = links.get(name)
            if not url:
                continue
            date, num = split_name(name)
            nref += 1
            R.append("\\item \\texttt{%s}. %s 第 %s 条（%s）[EB/OL]. X (Twitter). "
                     "\\url{%s}." % (esc_text(acct), esc_text(date),
                                     esc_text(DISPNUM.get(name, num)),
                                     esc_text(name), url))
    R += ["\\end{enumerate}", "",
          "\\normalsize", "\\noindent 注：原推文链接均可在浏览器中直接打开；"
          "若某条已被作者删除或设为不可见，可依账号与日期在该账号时间线中检索。", ""]
    io.open(os.path.join(D, "refs.tex"), "w",
            encoding="utf-8", newline="\n").write(no_break_punct("\n".join(R)) + "\n")
    print("refs.tex 已生成（参考文献 %d 条）" % nref)


if __name__ == "__main__":
    main()
