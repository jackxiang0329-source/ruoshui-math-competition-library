#!/usr/bin/env python3
"""Merge authored math exercises by topic, preserving the source-specific labels."""
from pathlib import Path
from collections import Counter, defaultdict
import re, json

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'book'
B=SRC/'base_101.tex'
E=SRC/'extras.tex'

CHAPTERS=[
  '实数、函数与不等式','数列极限与收敛原理','函数极限与连续性',
  '导数与可微性','微分中值定理与不等式','泰勒公式与渐近估计',
  '函数性态、凸性与极值','积分计算与积分判别','定积分应用与几何',
  '级数与函数列','多元函数与向量分析','常微分方程与递推方程',
  '综合证明与其他专题'
]

def split_items(tex):
    if '\\begin{document}' in tex:
        tex=tex.split('\\begin{document}',1)[1]
    tex=tex.split('\\end{document}',1)[0]
    chunks=re.split(r'(?=\\problem\{|\\begin\{taskbox\}\{)',tex)
    return [x.strip() for x in chunks if x.lstrip().startswith(('\\problem{','\\begin{taskbox}{'))]

def source_id(s):
    if s.startswith('\\problem{'):
        m=re.match(r'\\problem\{(HW\d+-\d+)\}',s)
        return ('PKU-2021-'+m.group(1)) if m else 'PKU-2021-UNKNOWN'
    if '北大 2017' in s:
        m=re.search(r'作业\s*(\d+)·第\s*(\d+)\s*题(?:\(([a-z])\))?',s[:180])
        return f'PKU-2017-HW{int(m.group(1)):02d}-Q{int(m.group(2)):02d}{m.group(3) or ""}' if m else 'PKU-2017-UNKNOWN'
    if '清华 微积分 A(1)·期末整理卷（2025 发布）' in s: return 'THU-2025-ONLINE-VA1-FINAL-UNVERIFIED'
    if '清华 2024—2025 学年' in s: return 'THU-2024-VA1-FINAL'
    if '清华 2023' in s: return 'THU-2023-HC1-MIDTERM'
    if '清华 2024' in s: return 'THU-2024-HC1-MIDTERM'
    return 'UNKNOWN'

def classify(s):
    t=s[:360]
    if 'Lipschitz' in t or '李普希兹' in t: return 2
    if '正根数' in t or '交点数' in t: return 6
    if '微分比' in t or '为自变量求导' in t: return 3
    if '线性近似误差' in t: return 5
    if '无穷远处的导数与函数之和' in t: return 11
    if '单调导函数必连续' in t: return 3
    if any(x in t for x in ('微分方程','初值问题','欧拉型')):return 11
    if any(x in t for x in ('多元','偏导','梯度','曲面积分','重积分','方向导数')):return 10
    if any(x in t for x in ('级数','幂级数','函数列')):return 9
    if any(x in t for x in ('旋转体','弧长','曲线长度','旋转曲面','面积','体积')):return 8
    if r'\int' in t or any(x in t for x in ('不定积分','定积分','积分','收敛判别法')):return 7
    if any(x in t for x in ('泰勒','渐近','高阶估计')):return 5
    if any(x in t for x in ('洛必达','中值定理','罗尔')):return 4
    if any(x in t for x in ('凸','凹','极值','单调','渐近线','根的个数','零点')):return 6
    if any(x in t for x in ('导数','可导','微分','可微','切线')):return 3
    if any(x in t for x in ('连续','一致','闭集','介值','Cauchy')):return 2
    if any(x in t for x in ('极限','数列','递推','Stolz','敛散','无穷量','夹逼')):return 1
    if any(x in t for x in ('函数','不等式','实数','分划','值域','定义域','映射')):return 0
    return 12

BASE=split_items(B.read_text(encoding='utf8'))
NEW=sum((split_items((SRC / name).read_text(encoding='utf8')) for name in ('extras.tex','pku_2017_integration.tex','pku_2017_missing.tex','pku_2017_hw08_10_new.tex','pku_2017_hw02_hw11.tex','thu_compiled_2025_public.tex')), [])
ALL=BASE+NEW
assert len(BASE)==101, ('baseline changed',len(BASE))
assert all(('\\ans' in x or '\\solution' in x) for x in ALL), 'An exercise lacks solution'

buckets=defaultdict(list)
entries=[]
for i,item in enumerate(ALL,1):
    c=classify(item)
    buckets[c].append((i,item))
    entries.append({'record_id':f'PKUTHU-{i:04d}','source_order':i,'source_id':source_id(item),'chapter_number':c+1,'chapter':CHAPTERS[c],
                    'source_status':'mathematics_rephrased_solution_independent',
                    'original_page_comparison':('verified_official_pdf_page' if source_id(item).startswith(('PKU-2017-HW03','PKU-2017-HW04','PKU-2017-HW13','PKU-2017-HW14')) else 'official_pdf_text_only' if source_id(item).startswith(('PKU-2017-HW06','PKU-2017-HW07')) else 'third_party_text_not_verified_against_original' if source_id(item).startswith('THU-2025-ONLINE') else 'verified_official_pdf_page' if source_id(item).startswith(('PKU-2017-HW08','PKU-2017-HW09','PKU-2017-HW10')) else 'official_pdf_text_only_visual_pending' if source_id(item).startswith(('PKU-2017-HW02','PKU-2017-HW11')) else 'not_complete'),
                    'source_url': ('https://math.pku.edu.cn/teachers/wangjj/2017fall/hw'+source_id(item).split('HW')[1][:2]+'.pdf' if source_id(item).startswith('PKU-2017-HW') else 'https://kmath.cn/math/papername.aspx?paperid=2216' if 'THU-2025-ONLINE' in source_id(item) else '')})

preamble=r'''% !TeX program = xelatex
% Generated from base_101.tex and extras.tex by scripts/build_book.py
\IfFileExists{elegantbook.cls}{\documentclass[lang=cn,11pt]{elegantbook}}{\documentclass[UTF8,a4paper,11pt,oneside,openany]{ctexbook}}
\usepackage{fontspec,xeCJK,amsmath,amssymb,mathtools,amsthm,booktabs,tabularx,pgfplots,tikz}
\usepackage{geometry,xcolor,enumitem,hyperref}
\usepackage[most]{tcolorbox}
\usetikzlibrary{calc,decorations.pathmorphing,patterns,positioning}
\IfFontExistsTF{Noto Serif CJK SC}{\setCJKmainfont{Noto Serif CJK SC}[AutoFakeBold=2]}{\setCJKmainfont{FandolSong-Regular}}
\IfFontExistsTF{Noto Sans CJK SC}{\setCJKsansfont{Noto Sans CJK SC}}{}
\geometry{a4paper,top=21mm,bottom=22mm,left=21mm,right=21mm}
\pgfplotsset{compat=1.18}
\definecolor{ink}{HTML}{142940}
\definecolor{ocean}{HTML}{155A78}
\definecolor{gold}{HTML}{B39258}
\definecolor{pale}{HTML}{F3F7F8}
\setlength{\parskip}{.26em}
\setlength{\emergencystretch}{4em}
\allowdisplaybreaks[1]
\hypersetup{colorlinks=true,linkcolor=ocean,urlcolor=ocean,pdfauthor={大学数学资料整理},pdftitle={北大清华高等数学微积分历年习题与解答}}
\newcounter{qn}
\newtcolorbox{exbox}[1]{enhanced,breakable,arc=.7mm,boxrule=.45pt,colback=pale,colframe=ink!48,
    borderline west={2pt}{0pt}{ocean},title={\refstepcounter{qn}\textbf{第 \arabic{qn} 题}\quad\footnotesize #1},
    fonttitle=\color{ink},before skip=12pt,after skip=6pt,left=9pt,right=9pt}
\newcommand{\problem}[3]{\begin{exbox}{北大 #1\quad #2}#3\end{exbox}}
\newcommand{\solution}{\par\noindent{\color{ocean}\textbf{解答}}\quad}
\newenvironment{taskbox}[1]{\begin{exbox}{#1}}{\end{exbox}}
\newcommand{\ans}{\par\noindent{\color{ocean}\textbf{解答}}\quad}
\ctexset{chapter={format=\LARGE\bfseries\color{ink}},section={format=\large\bfseries\color{ink}}}
\pagestyle{plain}
\begin{document}
\input{cover.tex}
'''
lines=[preamble]
for chap_id,name in enumerate(CHAPTERS):
    if not buckets[chap_id]:continue
    lines.extend([f'\\chapter{{{name}}}\n',f'% {len(buckets[chap_id])} entries in this chapter\n'])
    for _,item in buckets[chap_id]:
        lines.append(item+'\n\n')
lines.append('\\end{document}\n')
(SRC/'main.tex').write_text('\n'.join(lines),encoding='utf8')
(ROOT/'meta'/'items.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Compiled source items',len(ALL),'chapters', {CHAPTERS[k]:len(v) for k,v in buckets.items()})