# -*- coding: utf-8 -*-
r"""qc_full.py —— 全量逐行质检（不抽样）。

把 accounts/*.tex 解析为「节 -> 条目 -> 元素（正文行 / 公式块）」，对每一行、每一块
逐条跑规则，所有命中项**完整**写入 _qc_full.tsv（列：类别\t文件\t行号\t片段），
控制台只打印分类计数与每类样例，供逐类修复。

用法：python qc_full.py [--show 类别]
"""
import glob
import io
import os
import re
import sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)

OUT = '_qc_full.tsv'

CJK = re.compile(r"[\u3400-\u9fff]")
EN_WORD = re.compile(r"[A-Za-z]{2,}")
# 组内英文：与 make_content.py 的 EN_GROUP 保持一致（否则质检读数会比实际残留虚高）
EN_GROUP = re.compile(
    r"\\(?:text|mathrm|textrm|mathbf|mathit|mathsf|operatorname\*?)\s*\{([^{}]*)\}")
# 人名等专有名词保留拉丁字母（中文书里的通行做法），不计入"残留英文"
PROPER = re.compile(r"^(?:Felix\s*Marin|Euler–Mascheroni|Euler - Mascheroni|dLi"
                    r"|\s*[.\-–，、]*)+$")

# 常见英文虚词/术语：只有出现这些词才算"英文散文"，否则 \int u dv 之类纯数学会被误报
COMMON_EN = set("""
the and of to in is are was were be been being for with you its this that these those
have has had do does did not no but or if then than so such as by from on into over under
let given suppose since because hence thus therefore then when where which whose what who
use used using find found prove show shown compute evaluate calculate solution answer result
note notes remark case cases step steps upper lower limit limits integral integrals series sum
product products value values true false error errors width height each all any some more less
first second third last both sides side gives give obtain obtained hence respectively
constant constants function functions equation equations term terms even odd
fixed roots root times rolls evaluate answers observe
""".split())          # 注意：min/max/sup/inf 是数学算子；at/it/we 在数学里是变量，都不能放进虚词表
MATHFUNC = set("""
sin cos tan cot sec csc sinh cosh tanh coth log ln exp lim max min sup inf det dim gcd lcm
mod arctan arctg arcsin arccos arccot arcsinh arccosh arctanh arccoth arcsec arccsc
arsinh arcosh artanh arsech arcsch
erf erfc erfi sgn arg deg tr Re Im Pr Var Cov
Li Ei Res Cin sech csch sn cn dn Beta Gamma Zeta Arg ker
""".split())


def looks_en(s, broad=False):
    """这段字符里是不是真有英文散文（而不是变量名/函数名/拼合噪声）。

    broad=True 用于"组内"检查（`\\text{}`/`\\mathrm{}` 里出现英文多半是真英文），
    broad=False 用于整行检查——此时只认常见虚词表，否则 `\\int u dv` 的 `uv du`、
    CamelCase 形状的 `dxI`/`dF` 会被大面积误报（曾误报 324 行）。
    """
    ws = EN_WORD.findall(s)
    if not ws:
        return False
    if any(w.lower() in COMMON_EN for w in ws):
        return True
    if not broad:
        return False
    # 组内：CamelCase、或多词短语、或以常见英文词开头（Notethat/Observethat/suchthat…）
    for w in ws:
        if re.search(r"[a-z][A-Z]", w):
            return True
        low = w.lower()
        if any(low.startswith(c) for c in COMMON_EN if len(c) >= 4):
            return True
    return len([w for w in ws if len(w) >= 3 and w.lower() not in MATHFUNC]) >= 2


def en_words(s):
    """英文单词列表（原来的嵌套量词正则会指数级回溯，已弃用）。"""
    return EN_WORD.findall(s)
CMD = re.compile(r"\\[A-Za-z]+|\\.|\{\}|[{}]")
REL = (r"(?:=|<|>|\\le\b|\\ge\b|\\leq\b|\\geq\b|\\approx\b|\\equiv\b|\\sim\b|"
       r"\\to\b|\\pm\b|\\mp\b|\\ne\b|\\neq\b|\\propto\b|\\Rightarrow\b|\\iff\b|"
       r"\\subset\b|\\in\b|\\mapsto\b)")
LEAD_REL = re.compile(r"^\s*(?:" + REL + r"|\+|-|\\(?:cdot|times|ast)\b)")
TAIL_OP = re.compile(r"\\\\(?:int|sum|prod|lim|oint|iint|iiint|bigcup|bigcap)"
                     r"(?:\s*[_^]\s*(?:\{[^{}]*\}|[^\s]))*\s*$")
HEAD_ORPHAN = re.compile(r"^\s*(?:\^|_)")   # 只有 ^/_ 开头的才是"上下标被断开的残行"；
# `d x &= ...` 是正确的换元对齐行，不是缺陷（曾误报 8 处）
ENV_ANY = re.compile(r"\\begin\{(array|matrix|pmatrix|bmatrix|vmatrix|Vmatrix|"
                     r"cases|aligned|gathered|split|smallmatrix|subarray)\}")
HTML_RES = re.compile(r"</?[A-Za-z][^>]{0,60}>|\b(?:border|colspan|rowspan)\s*=")
LATEX_JUNK = re.compile(r"\\(?:put|makebox|documentclass|usepackage|includegraphics|"
                        r"pagestyle|tableofcontents)\b|\\(?:begin|end)\{"
                        r"(?:picture|figure|table|tabular|document|verbatim|minipage)\b")
CAS = re.compile(r"ProductLog\s*\[|LambertW\s*\[|TraditionalForm|PolyGamma|"
                 r"FunctionExpand|FullSimplify|Simplify\s*\[|Sqrt\s*\[|\bOut\s*\[")
EXOTIC = re.compile(r"[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufe77\u014b]")
HALF_PUNCT = re.compile(r"[\u4e00-\u9fff][ \t]*[,;:!?]")
# 题号形如 "12. "；前后都不能是数字/小数点，否则 `- 5. 5`、`3. 3` 这类小数会被误报
NUMHEAD = re.compile(r"(?<![\d.])(?<!\.\s)(?<!\d\s)(?:^|\s)(\d{1,3})\s*\.\s*(?![\d.])")
RE_CMD = re.compile(r"\\[A-Za-z]+")


def top_rows(t):
    """按顶层 \\\\ 切行（嵌套 {} 与环境内的不算）。"""
    rows, cur, depth, i = [], [], 0, 0
    while i < len(t):
        if t[i] == "\\":
            if t[i:i + 2] == "\\\\" and depth == 0:
                rows.append("".join(cur))
                cur = []
                i += 2
                continue
            cur.append(t[i:i + 2])
            i += 2
            continue
        if t[i] == "{":
            depth += 1
        elif t[i] == "}":
            depth -= 1
        cur.append(t[i])
        i += 1
    rows.append("".join(cur))
    return rows


def top_rel_split(s):
    """按顶层关系符号切分，返回片段列表（用于判断"一行里挤了几个关系"）。

    与 make_content.py 的判定口径保持一致：花括号、`\\left...\\right`、`[...]` 内的
    关系号都不算顶层——否则 `D=\\left\\{0\\le x\\le 1\\right\\}` 会被当成"挤了 3 个关系"（误报 200+ 行）。
    """
    out, cur, depth, lr, br, i = [], [], 0, 0, 0, 0
    while i < len(s):
        if s[i] == "\\":
            m = RE_CMD.match(s, i)          # 不要写 re.match(..., s[i:])：每轮切片是 O(n²)
            tok = m.group(0) if m else s[i:i + 2]
            if tok == r"\left":
                lr += 1
            elif tok == r"\right":
                lr = max(0, lr - 1)
            if depth == 0 and lr == 0 and br == 0 and re.fullmatch(REL, tok):
                out.append("".join(cur))
                cur = [tok]
            else:
                cur.append(tok)
            i += len(tok)
            continue
        c = s[i]
        if c in "{}":                       # 含 \{ \}：它们同样是分组定界符
            depth += 1 if c == "{" else -1
        elif c == "[":
            br += 1
        elif c == "]":
            br = max(0, br - 1)
        elif depth == 0 and lr == 0 and br == 0 and c in "=< >".replace(" ", ""):
            out.append("".join(cur))
            cur = [c]
            i += 1
            continue
        cur.append(c)
        i += 1
    out.append("".join(cur))
    return out


HITS = []
ADD = HITS.append


def scan_file(path):
    acct = os.path.basename(path)[:-4]
    lines = io.open(path, encoding='utf-8', errors='replace').read().split('\n')
    section = ''
    subnum = []
    i = 0
    while i < len(lines):
        raw = lines[i]
        ln = i + 1
        s = raw.strip()
        m = re.match(r'\\section\{(.*)\}', s)
        if m:
            section = m.group(1)
            subnum = []
            i += 1
            continue
        m = re.match(r'\\subsection\*\{([^}]*)\}', s)
        if m:
            num = m.group(1)
            if re.fullmatch(r'\d+', num):
                subnum.append((num, ln))
            i += 1
            continue
        # ---- 公式块 ----
        if s.startswith('\\begin{adjustbox}'):
            j = i
            while j < len(lines) and not lines[j].startswith('$\\end{adjustbox}'):
                j += 1
            head = lines[i]
            body = "\n".join(lines[i + 1:j])
            rows = top_rows(body) if '\\\\' in body else body.split('\n')
            envs = ENV_ANY.findall(body)
            # 块级检查
            if LATEX_JUNK.search(body):
                ADD(('BLOCK_LATEX_JUNK', path, ln, body[:150]))
            if CAS.search(body):
                ADD(('BLOCK_CAS', path, ln, body[:150]))
            if EXOTIC.search(body):
                ADD(('BLOCK_EXOTIC', path, ln, body[:150]))
            if '$' in body:
                ADD(('BLOCK_DOLLAR', path, ln, body[:150]))
            if 'max width' not in head:
                ADD(('BLOCK_NO_ADJUSTBOX', path, ln, head[:150]))
            # 行级检查
            for k, r in enumerate(rows):
                rs = r.strip()
                if not rs:
                    ADD(('ROW_EMPTY', path, ln, 'row %d 空行' % (k + 1)))
                    continue
                if len(rs) > 80 and not envs:
                    nrel = len(top_rel_split(rs)) - 1
                    if nrel >= 2:
                        ADD(('ROW_MULTI_REL_LONG', path, ln, rs[:170]))
                if TAIL_OP.search(rs):
                    ADD(('ROW_TAIL_OP', path, ln, rs[-110:]))
                if k > 0 and HEAD_ORPHAN.match(rs):
                    ADD(('ROW_HEAD_ORPHAN', path, ln, rs[:120]))
                # 注：曾经检查"行首就是 ="，但按关系号对齐后每行本来就以 = 开头，
                # 该判据与排版设计冲突（误报 19 处），已移除。
                if not CJK.search(rs) and looks_en(CMD.sub(
                        ' ', re.sub(r'\$[^$]*\$', ' ', rs))):
                    ADD(('ROW_EN_PROSE', path, ln, rs[:150]))
                for x in EN_GROUP.findall(rs):
                    if not CJK.search(x) and not PROPER.match(x.strip()) \
                            and looks_en(x, broad=True):
                        ADD(('ROW_TEXT_EN', path, ln, x[:100]))
            # 对齐：多行但没用 aligned/alignedat，且存在以关系符号开头的行
            if len(rows) > 1 and 'aligned' not in body and not envs:
                if any(LEAD_REL.match(r) for r in rows[1:]):
                    ADD(('BLOCK_NOT_ALIGNED', path, ln, ' | '.join(
                        r.strip()[:40] for r in rows[:4])))
            if len(rows) > 1 and re.search(r'\\begin\{array\}\{l\}', body) \
                    and any(LEAD_REL.match(r) for r in rows[1:]):
                ADD(('BLOCK_ARRAY_L_NOT_ALIGNED', path, ln, ' | '.join(
                    r.strip()[:40] for r in rows[:4])))
            i = j + 1
            continue
        # ---- 正文行 ----
        if not s or s.startswith('%') or s.startswith('\\begin{entrybox}'):
            i += 1
            continue
        if s.startswith('\\end{'):
            i += 1
            continue
        if s.startswith('\\phantomsection'):
            i += 1
            continue
        if HTML_RES.search(s):
            ADD(('TEXT_HTML', path, ln, s[:150]))
        if LATEX_JUNK.search(s):
            ADD(('TEXT_LATEX_JUNK', path, ln, s[:150]))
        if CAS.search(s):
            ADD(('TEXT_CAS', path, ln, s[:150]))
        if EXOTIC.search(s):
            ADD(('TEXT_EXOTIC', path, ln, s[:150]))
        if HALF_PUNCT.search(s):
            ADD(('TEXT_HALF_PUNCT', path, ln, s[:150]))
        # 整行都是行内数学 -> 本该独立居中
        if re.fullmatch(r'\$[^$]+\$', s):
            ADD(('TEXT_ONLY_INLINE_MATH', path, ln, s[:150]))
        # 数学段里的英文散文
        for seg in re.findall(r'\$([^$]*)\$', s):
            if not CJK.search(seg) and looks_en(CMD.sub(' ', seg)):
                ADD(('MATH_EN_PROSE', path, ln, seg[:120]))
            for x in EN_GROUP.findall(seg):
                if not CJK.search(x) and not PROPER.match(x.strip()) \
                        and looks_en(x, broad=True):
                    ADD(('MATH_TEXT_EN', path, ln, x[:100]))
        # 行内题号是否递增
        nums = [int(x) for x in NUMHEAD.findall(s)]
        # 以 [ 开头的是"情形编号列表"（如 [5, 4, 1, 2]），不是题号
        if len(nums) >= 3 and nums != sorted(nums) and not s.lstrip().startswith("["):
            ADD(('TEXT_NUM_ORDER', path, ln, '%s  %s' % (nums[:8], s[:110])))
        i += 1                      # 别忘了推进！漏掉这行会在这里死循环（曾把质检器挂死）
    # 小节序号顺序
    for (a, la), (b, lb) in zip(subnum, subnum[1:]):
        if int(b) < int(a):
            ADD(('SEC_NUM_ORDER', path, lb, '%s 之后是 %s' % (a, b)))
    seen = {}
    for num, ln in subnum:
        if num in seen:
            ADD(('SEC_NUM_DUP', path, ln, '%s 与第 %d 行重复' % (num, seen[num])))
        seen[num] = ln


for f in sorted(glob.glob('accounts/*.tex')):
    scan_file(f)
    print('  扫完 %s（累计命中 %d）' % (os.path.basename(f), len(HITS)), flush=True)

cnt = Counter(h[0] for h in HITS)
with io.open(OUT, 'w', encoding='utf-8', newline='\n') as fo:
    fo.write('类别\t文件\t行号\t片段\n')
    for h in HITS:
        fo.write('%s\t%s\t%s\t%s\n' % (h[0], h[1], h[2],
                                       h[3].replace('\t', ' ').replace('\n', ' ')))
print('总命中 %d 条 -> %s' % (len(HITS), OUT))
print('%-26s %6s' % ('类别', '数量'))
for k, v in cnt.most_common():
    print('%-26s %6d' % (k, v))
byacct = defaultdict(Counter)
for k, p, ln, sn in HITS:
    byacct[os.path.basename(p)[:-4]][k] += 1
print('\n按账号:')
for a in sorted(byacct):
    print('  %-16s %s' % (a, dict(byacct[a].most_common(6))))
