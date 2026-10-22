# -*- coding: utf-8 -*-
"""Shared GLM-OCR helper (reads API key from CodeBuddy mcp.json)."""
import base64
import json
import mimetypes
import os
import re
import time

import requests

MCP_JSON = os.path.join(os.path.expanduser("~"), ".codebuddy", "mcp.json")
URL = "https://open.bigmodel.cn/api/paas/v4/layout_parsing"
MODEL = "glm-ocr"


def api_key():
    with open(MCP_JSON, encoding="utf-8") as f:
        cfg = json.load(f)
    return cfg["mcpServers"]["GLM-OCR MCP"]["env"]["GLMOCR_API_KEY"]


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        return "data:%s;base64,%s" % (mime, base64.b64encode(f.read()).decode())


# layout_parsing puts the markdown in "md_results"; when the model cannot read
# any text it only echoes an image placeholder like "![](page=0,bbox=[...])".
_PLACEHOLDER = re.compile(r"!\[\]\(page=\d+,\s*bbox=\[[^\]]*\]\)")


def _clean_md(s):
    if not s:
        return None
    t = _PLACEHOLDER.sub("", s).strip()
    return t or None


def extract_md(data):
    """Best-effort markdown out of a layout_parsing reply.

    Returns None when the reply carries no real text (empty body or nothing but
    image placeholders), so callers can tell "no text" from "real text".
    """
    if not isinstance(data, dict):
        return None
    for key in ("md_results", "md", "markdown"):
        md = _clean_md(data.get(key))
        if md:
            return md
    d = data.get("data")
    if isinstance(d, dict):
        for key in ("md_results", "md", "markdown"):
            md = _clean_md(d.get(key))
            if md:
                return md
    ld = data.get("layout_details")
    if isinstance(ld, list):
        parts = []
        for page in ld:
            for el in page or []:
                c = (el or {}).get("content")
                if c:
                    parts.append(c)
        if parts:
            return "\n".join(parts)
    return None


def _ocr_once(path, key, timeout):
    try:
        payload = {"model": MODEL, "file": data_uri(path)}
        r = requests.post(URL, json=payload,
                          headers={"Authorization": "Bearer " + key},
                          timeout=timeout)
        try:
            data = r.json()
        except ValueError:
            return None, "HTTP %s non-json: %s" % (r.status_code, r.text[:200])
        md = extract_md(data)
        if md:
            return md, None
        return None, "HTTP %s: %s" % (r.status_code,
                                      json.dumps(data, ensure_ascii=False)[:300])
    except Exception as e:                                            # noqa: BLE001
        return None, "%s: %s" % (type(e).__name__, e)


def ocr(path, key, timeout=90, retries=4):
    """Return (markdown_or_None, error_or_None); retries rate-limit/timeouts."""
    last = None
    for attempt in range(retries):
        md, err = _ocr_once(path, key, timeout)
        if err is None:
            return md, None
        last = err
        if "429" in err or "1302" in err or "\u901f\u7387" in err:
            time.sleep(5 * (attempt + 1))
            continue
        if "Timeout" in err or "timeout" in err or "Connection" in err:
            time.sleep(2 * (attempt + 1))
            continue
        return None, err           # non-retryable (bad file / server error)
    return None, last


# ---------------------------------------------------------------- judgement
_LATEX_CMD = re.compile(
    r"\\(frac|int|sum|prod|sqrt|lim|log|ln|sin|cos|tan|cot|sec|csc|cdot|cdots|"
    r"ldots|dots|left|right|begin|end|alpha|beta|gamma|delta|epsilon|varepsilon|"
    r"theta|lambda|mu|nu|xi|pi|rho|sigma|tau|phi|varphi|chi|psi|omega|Delta|"
    r"Gamma|Sigma|Omega|infty|partial|nabla|forall|exists|in|notin|subset|"
    r"subseteq|cup|cap|pm|mp|times|div|neq|leq|geq|approx|equiv|to|rightarrow|"
    r"Rightarrow|mapsto|binom|overline|underline|vec|hat|bar|mathrm|mathbb|"
    r"mathcal|text|operatorname|quad|qquad|array|matrix|pmatrix|bmatrix|cases|"
    r"angle|circ|prime|exp|max|min|sup|inf|det|dim|ker|gcd|lcm)\b")
_MATH_SYM = re.compile(
    "[\u222b\u2211\u220f\u221a\u00b1\u00d7\u00f7\u2248\u2264\u2265\u2260"
    "\u221e\u03c0\u03b8\u03b1\u03b2\u03b3\u03bb\u03bc\u03c3\u03c6\u03c9"
    "\u0394\u2202\u2207\u2208\u2209\u2282\u2286\u222a\u2229\u21d2\u2192"
    "\u2190\u2225\u00b7\u2032\u2033\u2220\u2261\u2261]")
_MATH_SYNTAX = re.compile(
    r"(\$[^$]{2,}\$|\\\(|\\\[|\\begin\{|[A-Za-z]\s*[\^_]\s*[\{\d\-a-zA-Z]|"
    r"\\[a-zA-Z]+\s*[\{\[]|\d\s*[\^]\s*\d|"
    r"[\d\)\]\}]\s*[=+<>]\s*[\d\(\[\\]|"
    r"[\u4e00-\u9fff]*\s*\d+\s*[\/]\s*\d+)")
_KEYWORDS = re.compile(
    r"(solve|prove|evaluate|compute|find the|integral|derivative|equation|"
    r"limit|matrix|theorem|lemma|polynomial|function|sequence|series|"
    r"probability|triangle|circle|angle|vector|sum of|product of|"
    r"求|证明|计算|方程|函数|积分|导数|极限|数列|级数|矩阵|不等式|"
    r"概率|三角形|几何|向量|定理|求解|化简)", re.IGNORECASE)
_MATH_FUNC = re.compile(
    r"\b(sin|cos|tan|cot|sec|csc|arcsin|arccos|arctan|log|ln|exp|lim|max|min|"
    r"sqrt|det|gcd|lcm|mod|arg|sup|inf)\s*\(", re.IGNORECASE)
_EQ_FORM = re.compile(r"[A-Za-z0-9\)\]\}]\s*=\s*[A-Za-z0-9\(\[]")
_HTML = re.compile(r"<[^>]{1,120}>")
# words/patterns that only show up in mathematical prose or CAS code; purely
# additive - each hit keeps the image, so they only protect math images that
# contain no LaTeX (word problems, Mathematica code, geometry labels).
_TEXT_MATH = re.compile(
    r"(determine|calculate|evaluate|simplify|prove|show that|how many|how much|"
    r"is equal to|equal to|number of|positive integers?|integers?|divisors?|"
    r"digits?|primes?|semiprime|factorial|modulo|congruen|conjecture|"
    r"counterexample|rational|irrational|imaginary|complex numbers?|"
    r"tetrahedron|octahedron|dodecahedron|icosahedron|polyhedron|polyhedra|"
    r"polygons?|quadrilateral|trapezium|trapezoid|parallelogram|pentagon|"
    r"hexagon|heptagon|octagon|perimeter|circumference|diameter|radius|"
    r"hypotenuse|dice|coefficient|binomial|permutation|combination|"
    r"geometric series|arithmetic progression|sequence|sum of the|product of the|"
    r"vertex|vertices|coordinates?|asymptote|tangent|slope|"
    r"sphere|cylinder|cone|cube|solid|polyomino|tiling|tiles|"
    r"logarithm|exponential|derivative|antiderivative|inequality|"
    r"subset|cardinality|bijection|induction|recurrence|recursively|"
    r"plotted?|graphed?|axis|axes|"
    r"Plot\[|PlotPoints|LogLogPlot\[|Table\[|Sum\[|N\[|:="
    r"|\([a-z]\s*[+\-*/^=]|->"
    r"|\{[^{}]{0,60}\d[^{}]{0,60}\})", re.IGNORECASE)


def judge(md):
    """Return (is_math, score, hits) - conservative: only very plain text fails."""
    if md is None:
        return None, 0, []
    txt = _HTML.sub(" ", md)
    hits = []
    if _LATEX_CMD.search(txt):
        hits.append("latex-cmd")
    if _MATH_SYM.search(txt):
        hits.append("math-symbol")
    if re.search(r"\$[^$]{2,}\$", txt):
        hits.append("dollar-math")
    if _MATH_SYNTAX.search(txt):
        hits.append("math-syntax")
    if _MATH_FUNC.search(txt):
        hits.append("math-func")
    if _EQ_FORM.search(txt):
        hits.append("equation")
    if _KEYWORDS.search(txt):
        hits.append("keyword")
    if _TEXT_MATH.search(txt):
        hits.append("text-math")
    # bare arithmetic like "3 + 5 = 8"
    if re.search(r"\d\s*[+\-*/=]\s*\d", txt):
        hits.append("arithmetic")
    return (len(hits) > 0), len(hits), hits
