# -*- coding: utf-8 -*-
r"""cn_translate.py —— 把 OCR 文本里的英文数学推文散文译为中文。

只处理**散文部分**（题面引导句、解题说明）；$...$ 里的公式原样不动。
策略：长短语优先匹配（题面句式），再补高频连接词与术语；
未命中的英文原样保留，避免出现半通不通的机器腔。

用法（独立自检）：
    python cn_translate.py            打印若干例句的翻译效果
"""
import io
import os
import re

# ------------------------------------------------------------------ 短语表
# 顺序：长的在前。键为英文（含空格），值对应中文。全部按 \b 边界 + 忽略大小写匹配。
PHRASES = [
    # --- 题型引导句 ---
    (r"evaluate the (?:following )?integral", "计算积分"),
    (r"evaluate the (?:following )?(?:infinite )?(?:series|sum)", "计算级数"),
    (r"evaluate the (?:following )?limit", "求极限"),
    (r"compute the (?:following )?integral", "计算积分"),
    (r"compute the (?:following )?(?:series|sum)", "计算级数"),
    (r"compute the (?:following )?limit", "求极限"),
    (r"find the (?:following )?integral", "求积分"),
    (r"find the (?:following )?limit", "求极限"),
    (r"find the value of", "求……的值"),
    (r"find the derivative of", "求导数"),
    (r"find the sum of", "求和"),
    (r"find all (?:functions|solutions)", "求出所有解"),
    (r"find the area of", "求面积"),
    (r"find the general solution", "求通解"),
    (r"solve the (?:following )?(?:differential )?equation", "解方程"),
    (r"solve the (?:following )?integral", "求解积分"),
    (r"solve for", "求解"),
    (r"solve this", "求解此题"),
    (r"prove that", "证明"),
    (r"prove or disprove", "证明或推翻"),
    (r"show that", "证明"),
    (r"verify that", "验证"),
    (r"determine whether", "判断"),
    (r"determine the value", "求其值"),
    (r"determine", "确定"),
    (r"simplify the (?:following )?expression", "化简"),
    (r"simplify", "化简"),
    (r"calculate the (?:following )?integral", "计算积分"),
    (r"calculate the (?:following )?limit", "求极限"),
    (r"calculate", "计算"),
    (r"express .*? in terms of", "用……表示"),
    (r"differentiate the following", "求导"),
    (r"differentiate", "求导"),
    (r"integrate the following", "求积分"),
    (r"factori[sz]e", "因式分解"),
    (r"expand the following", "展开"),
    (r"rationali[sz]e the denominator", "分母有理化"),
    (r"sketch the graph", "作图"),
    (r"is not|are not|was not|were not", "不为"),
    (r"does not|do not|did not", "不"),
    (r"solv(?:e|ing|es) for", "求解"),
    (r"what is the value of", "……的值是多少"),
    (r"what is the", "……是什么"),

    # --- 解题过程 ---
    (r"let us (?:now )?consider", "现考虑"),
    (r"let us", "设"),
    (r"we want to show that", "我们欲证"),
    (r"we want to find", "我们欲求"),
    (r"we need to (?:show|prove)", "需证"),
    (r"it is easy to see that", "易见"),
    (r"it is well known that", "众所周知"),
    (r"it is clear that", "显然"),
    (r"it follows that", "于是"),
    (r"it can be shown that", "可证"),
    (r"note that", "注意"),
    (r"notice that", "注意到"),
    (r"observe that", "观察到"),
    (r"recall that", "回顾"),
    (r"remember that", "记住"),
    (r"suppose that", "假设"),
    (r"suppose", "假设"),
    (r"assume that", "假设"),
    (r"given that", "已知"),
    (r"using the fact that", "利用"),
    (r"using (?:the )?(?:substitution|the change of variable)", "作代换"),
    (r"by (?:the )?substituting", "代入"),
    (r"substituting", "代入"),
    (r"integrating by parts", "分部积分"),
    (r"integration by parts", "分部积分"),
    (r"partial fraction decomposition", "部分分式分解"),
    (r"partial fractions", "部分分式"),
    (r"differentiating both sides", "两边求导"),
    (r"taking the limit", "取极限"),
    (r"taking logarithms", "取对数"),
    (r"applying l\s*['\u2019]?h(?:opital|ospital)", "用洛必达法则"),
    (r"by induction", "用归纳法"),
    (r"by symmetry", "由对称性"),
    (r"by definition", "由定义"),
    (r"we (?:thus )?obtain", "得到"),
    (r"we (?:then )?get", "得到"),
    (r"we (?:can )?deduce", "推得"),
    (r"we conclude that", "得出"),
    (r"we have", "有"),
    (r"we know that", "已知"),
    (r"we can write", "可写为"),
    (r"we use", "使用"),
    (r"this gives(?: us)?", "由此得"),
    (r"this implies that", "这表明"),
    (r"this means that", "这意味着"),
    (r"this is equivalent to", "这等价于"),
    (r"this yields", "由此得"),
    (r"from (?:the )?(?:above|this)", "由上"),
    (r"as (\w+) (?:tends|goes|approaches) to? ?infinity",
     lambda m: "当 %s \u2192 \u221e 时" % m.group(1)),
    (r"as (\w+) (?:tends|goes|approaches) to? ?(?:zero|0)",
     lambda m: "当 %s \u2192 0 时" % m.group(1)),
    (r"tends to infinity", "趋于无穷"),
    (r"for all", "对所有"),
    (r"for any", "对任意"),
    (r"for some", "对某个"),
    (r"there exists", "存在"),
    (r"such that", "使得"),
    (r"in particular", "特别地"),
    (r"in general", "一般地"),
    (r"in fact", "事实上"),
    (r"in other words", "换言之"),
    (r"in terms of", "用……表示"),
    (r"with respect to", "关于"),
    (r"on the other hand", "另一方面"),
    (r"at the same time", "同时"),
    (r"for example", "例如"),
    (r"for instance", "例如"),
    (r"and so on", "等等"),
    (r"and hence", "从而"),
    (r"as follows", "如下"),
    (r"the following", "下述"),
    (r"is given by", "由……给出"),
    (r"is equal to", "等于"),
    (r"is defined (?:as|by)", "定义为"),
    (r"denote by", "记"),
    (r"converges to", "收敛于"),
    (r"converges", "收敛"),
    (r"diverges", "发散"),
    (r"does not converge", "不收敛"),
    (r"if and only if", "当且仅当"),
    (r"one can check that", "可验证"),
    (r"putting it all together", "综上"),

    # --- 篇章标记 ---
    (r"step\s*1", "第 1 步"),
    (r"step\s*2", "第 2 步"),
    (r"step\s*3", "第 3 步"),
    (r"step\s*4", "第 4 步"),
    (r"part\s*1", "第 1 部分"),
    (r"part\s*2", "第 2 部分"),
    (r"first(?:ly)?", "首先"),
    (r"second(?:ly)?", "其次"),
    (r"third(?:ly)?", "第三"),
    (r"final(?:ly)?", "最后"),
    (r"solution", "解"),
    (r"answer", "答案"),
    (r"problem", "问题"),
    (r"question", "问题"),
    (r"example", "例"),
    (r"exercise", "练习"),
    (r"remark", "注记"),
    (r"note", "注"),
    (r"hint", "提示"),
    (r"proof", "证明"),
    (r"lemma", "引理"),
    (r"theorem", "定理"),
    (r"corollary", "推论"),
    (r"definition", "定义"),
    (r"claim", "断言"),
    (r"therefore", "因此"),
    (r"hence", "因此"),
    (r"thus", "于是"),
    (r"however", "然而"),
    (r"moreover", "而且"),
    (r"furthermore", "此外"),
    (r"similarly", "类似地"),
    (r"likewise", "同样"),
    (r"otherwise", "否则"),
    (r"meanwhile", "同时"),
    (r"since", "由于"),
    (r"because", "因为"),
    (r"although", "虽然"),
    (r"where", "其中"),
    (r"whenever", "每当"),
    (r"when", "当"),
    (r"then", "则"),
    (r"consider", "考虑"),
    (r"let", "设"),
    (r"define", "定义"),
    (r"equals?", "等于"),
]

# ------------------------------------------------------------------ 术语表
# 单个词（含少量两词术语）。仅在短语表未覆盖时生效。
WORDS = [
    (r"integral", "积分"),
    (r"integrand", "被积函数"),
    (r"derivative", "导数"),
    (r"differential", "微分"),
    (r"equation", "方程"),
    (r"function", "函数"),
    (r"sequence", "序列"),
    (r"series", "级数"),
    (r"limits?", "极限"),
    (r"sums?", "和"),
    (r"products?", "积"),
    (r"polynomial", "多项式"),
    (r"identity", "恒等式"),
    (r"constant", "常数"),
    (r"variables?", "变量"),
    (r"coefficients?", "系数"),
    (r"substitution", "代换"),
    (r"transformation", "变换"),
    (r"expansion", "展开式"),
    (r"approximation", "近似"),
    (r"convergence", "收敛性"),
    (r"inequality", "不等式"),
    (r"equality", "等式"),
    (r"expressions?", "表达式"),
    (r"solutions?", "解"),
    (r"values?", "值"),
    (r"positive", "正"),
    (r"negative", "负"),
    (r"integer", "整数"),
    (r"rational", "有理"),
    (r"irrational", "无理"),
    (r"complex", "复数"),
    (r"real", "实"),
    (r"natural", "自然数"),
    (r"defined", "定义"),
    (r"denotes?", "表示"),
    (r"given", "给定"),
    (r"henceforth", "以下"),
    (r"approximately", "近似为"),
    (r"respectively", "分别"),
    (r"arbitrary", "任意"),
    (r"continuous", "连续"),
    (r"differentiable", "可微"),
    (r"increasing", "递增"),
    (r"decreasing", "递减"),
    (r"results?", "结果"),
    (r"methods?", "方法"),
    (r"formulas?", "公式"),
    (r"terms?", "项"),
    (r"numerators?", "分子"),
    (r"denominators?", "分母"),
    (r"conditions?", "条件"),
    (r"intervals?", "区间"),
    (r"roots?", "根"),
    (r"factors?", "因子"),
    (r"exponents?", "指数"),
    (r"logarithms?", "对数"),
    (r"matrices|matrix", "矩阵"),
    (r"vectors?", "向量"),
    (r"integrals?", "积分"),
    (r"identity", "恒等式"),
    (r"even", "偶"),
    (r"odd", "奇"),
    (r"is|are|was|were", "为"),
    (r"and", "且"),
    (r"but", "但"),
    (r"from", "由"),
    (r"parabola", "抛物线"),
    (r"ellipse", "椭圆"),
    (r"hyperbola", "双曲线"),
    (r"tangent", "切线"),
    (r"asymptote", "渐近线"),
    (r"curves?", "曲线"),
    (r"graphs?", "图像"),
    (r"slope", "斜率"),
    (r"angles?", "角"),
    (r"radius", "半径"),
    (r"diameter", "直径"),
    (r"areas?", "面积"),
    (r"volumes?", "体积"),
    (r"lengths?", "长度"),
    (r"distances?", "距离"),
    (r"points?", "点"),
    (r"lines?", "直线"),
]

# ------------------------------------------------------------------ 收尾清理
# 与中文相邻的冠词/系词冗余："the 答案" -> "答案"
ART_1 = re.compile(r"\b(?:the|a|an)\s+(?=[\u4e00-\u9fff])", re.I)
ART_2 = re.compile(r"(?<=[\u4e00-\u9fff])\s*,?\s*\b(?:the|a|an|of)\b", re.I)
BE_CN = re.compile(r"(?<=[\u4e00-\u9fff])\s*\b(?:is|are|was|were)\b\s+(?=[\u4e00-\u9fff])", re.I)
# 中文之后的半角标点转全角
PUNCT = {
    ":": "\uff1a", ",": "\uff0c", ";": "\uff1b", "!": "\uff01", "?": "\uff1f",
    ".": "\u3002",
}
# 全角标点之后不留空格
AFTER_PUNCT = re.compile(r"(?<=[\uff0c\uff1a\uff1b\u3002\uff01\uff1f\uff08])\s+")

# 编译：长的在前，避免 "find" 抢走 "find the value of"
_ORDER = PHRASES + WORDS
_RULES = []
for pat, cn in _ORDER:
    _RULES.append((re.compile(r"(?<![\w\\])(?:" + pat + r")(?![\w])", re.I), cn))

SPURIOUS_SPACE = re.compile(r"(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff\.,;:!\?）\)])")
LEAD_SPACE = re.compile(r"^\s+(?=[\u4e00-\u9fff])")
TAIL_SPACE = re.compile(r"(?<=[\u4e00-\u9fff])\s+$")
EN_WORD = re.compile(r"(?<![\w\\])[A-Za-z]{3,}(?![\w])")


def translate(s, max_en=12):
    """英文散文片段 -> 中文（公式、命令、URL 不受影响）。

    只译短句（题面引导句、步骤/篇章标记）。整句英文较长时原样保留：
    词级替换无力处理英文语序，硬译会产出「中英夹杂的破碎句」，不如留英文。
    """
    if not s or not re.search(r"[A-Za-z]{3,}", s):
        return s
    if len(EN_WORD.findall(s)) > max_en:
        return s
    out = s
    for rx, cn in _RULES:
        out = rx.sub(cn, out)
    out = ART_1.sub("", out)
    out = ART_2.sub("", out)
    out = BE_CN.sub("", out)
    out = re.sub(r"(?<=[\u4e00-\u9fff])\s*([:;,!?])",
                 lambda m: PUNCT.get(m.group(1), m.group(1)), out)
    out = AFTER_PUNCT.sub("", out)
    out = SPURIOUS_SPACE.sub("", out)
    out = LEAD_SPACE.sub("", out)
    out = TAIL_SPACE.sub("", out)
    return out


def residual_en(s):
    """翻译后残留的英文单词数（用于质检报告）。"""
    return len(EN_WORD.findall(s))


if __name__ == "__main__":
    demo = [
        "Evaluate the integral $$ I = \\int_0^1 \\frac{\\ln x}{1+x} dx $$",
        "## Problem: Find the limit as n goes to infinity.",
        "Note that, using the substitution $t = \\tan x$, we obtain the result.",
        "First, note that the integrand is even. Therefore we can write",
        "Solution: integrating by parts, this gives us the answer.",
        "Show that the series converges to $\\pi^2/6$.",
        "Let us consider the following example, where $a>0$ is a constant.",
    ]
    for d in demo:
        print(repr(d))
        print("  ->", translate(d))
