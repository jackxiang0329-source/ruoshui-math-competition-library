#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ENS / X-ENS 数学试卷工具集
（合并自 download_xens.py / download_vmaths.py / _gen_glossary.py / exam2latex.py）

用法示例:
  python ens_tools.py download-xens           # 下载 X-ENS MP 历年试卷（vmaths.fr）
  python ens_tools.py download-vmaths         # 下载 vmaths.fr 全部分类 PDF
  python ens_tools.py gen-glossary            # 生成法-中术语对照表 glossary_math.tex
  python ens_tools.py translate <目录>        # 用 pdf2zh 翻译目录下 PDF
  python ens_tools.py extract --years 2011-2025 <目录>   # 从 .tex 提取章节
  python ens_tools.py check   --years 2011-2025 <目录>   # 检查花括号/诊断
  python ens_tools.py build-book --years 2011-2025 --output out.tex <目录>  # 合并为全书
  python ens_tools.py compile <tex文件>       # 编译 .tex -> PDF
  python ens_tools.py diagnose <log文件>      # 诊断 .log 文件
  python ens_tools.py pdf2tex <pdf文件>       # PDF 直接转 LaTeX 并编译
"""
import os, re, sys, glob, subprocess, argparse, time, ssl, io
from urllib.request import urlopen, Request

D = os.path.dirname(os.path.abspath(__file__))

# 统一控制台编码（Windows GBK 控制台避免中文乱码）
try:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
except Exception:
    pass


import os, re, sys, glob, subprocess, argparse, time, shutil, tempfile
D = os.path.dirname(os.path.abspath(__file__))
XELATEX_CANDIDATES = [
    r"D:\Soft\MiKTeX\miktex\bin\x64\xelatex.exe",
    r"C:\soft\MiKTeX\miktex\bin\x64\xelatex.exe",
    r"C:\Program Files\MiKTeX\miktex\bin\x64\xelatex.exe", "xelatex",
]

PREAMBLE = r"""\documentclass[11pt,a4paper,openany]{ctexbook}
\usepackage{amsmath,amssymb,amsthm,enumitem}
\usepackage[margin=2.4cm,headsep=0.4cm,footskip=0.8cm]{geometry}
\usepackage{xcolor,fancyhdr,hyperref}
\definecolor{sw}{RGB}{40,40,100}
\hypersetup{colorlinks=true,linkcolor=sw,bookmarks=true}
\pagestyle{fancy}\fancyhf{}
\fancyhead[LE]{\footnotesize\itshape\leftmark}
\fancyhead[RO]{\footnotesize\itshape\rightmark}
\fancyhead[RE,LO]{\footnotesize\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\chaptermark}[1]{\markboth{\CTEXthechapter\quad#1}{}}
\renewcommand{\sectionmark}[1]{\markright{\S\thesection\quad#1}}
\fancypagestyle{plain}{\fancyhead{}\renewcommand{\headrulewidth}{0pt}}
\ctexset{chapter={format={\normalfont\bfseries\huge},beforeskip=20pt,afterskip=20pt,fixskip=true},section={format={\normalfont\bfseries\Large}},subsection={format={\normalfont\bfseries\large}}}
\setlength{\parindent}{2em}\setlength{\parskip}{1pt}
\everymath{\displaystyle}\allowdisplaybreaks
\setlist[enumerate]{leftmargin=*,labelsep=0.5em,itemsep=2pt,parsep=0pt,align=right}
\newcommand{\CC}{\mathbb{C}}\newcommand{\RR}{\mathbb{R}}\newcommand{\ZZ}{\mathbb{Z}}
\newcommand{\NN}{\mathbb{N}}\newcommand{\QQ}{\mathbb{Q}}\newcommand{\FF}{\mathbb{F}}
\newcommand{\EE}{\mathbb{E}}\newcommand{\R}{\mathbb{R}}
\DeclareMathOperator{\tr}{tr}\DeclareMathOperator{\rg}{rg}
\DeclareMathOperator{\Pol}{Pol}\DeclareMathOperator{\Hom}{Hom}
\DeclareMathOperator{\Spec}{Spec}\DeclareMathOperator{\rank}{rank}
\DeclareMathOperator{\Sym}{Sym}\DeclareMathOperator{\per}{per}
\DeclareMathOperator{\card}{Card}\DeclareMathOperator{\conv}{Conv}
\let\ht\relax\DeclareMathOperator{\ht}{ht}
\begin{document}
\tableofcontents\clearpage"""

def parse_years(s):
    ys=[]
    for p in s.split(','):
        p=p.strip()
        if '-' in p:
            a,b=p.split('-',1)
            ys.extend(range(int(a),int(b)+1))
        else: ys.append(int(p))
    return ys

def find_file(d,y):
    for p in [f"ENS_{y}.tex",f"X_ENS_{y}.tex",f"exam_{y}.tex"]:
        fp=os.path.join(d,p)
        if os.path.exists(fp): return fp
    ms=glob.glob(os.path.join(d,f"*{y}*.tex"))
    return ms[0] if ms else None

def strip_body(t):
    m=re.search(r'\\begin\{document\}', t)
    if not m: return t
    b=t[m.end():]
    m2=re.search(r'\\end\{document\}', b)
    return b[:m2.start()].strip() if m2 else b.strip()

def remove_title(b):
    m=re.search(r'\\begin\{center\}.*?\\end\{center\}\s*\\vspace\{[^}]*\}',b,re.DOTALL)
    return b[m.end():].strip() if m else b

def normalize(b):
    # 去掉节标题中的显式编号前缀
    b = re.sub(r'\\section\{第[一二三四五六七八九十]+部分[：:]\s*', lambda m: '\\section{', b)
    b = re.sub(r'\\section\{[IVXLCDM]+\.\s+', lambda m: '\\section{', b)
    b = re.sub(r'\\section\{\d+\.\s+', lambda m: '\\section{', b)
    b = re.sub(r'\\subsection\{[A-H]\.\s+', lambda m: '\\subsection{', b)
    return b

def find_xelatex():
    for p in XELATEX_CANDIDATES:
        if os.path.exists(p) or p == "xelatex":
            try:
                r = subprocess.run([p,"--version"], capture_output=True, text=True)
                if r.returncode == 0: return p
            except FileNotFoundError: continue
    return None

def run_xelatex(tex_path, cwd):
    exe = find_xelatex()
    if not exe: return False, "未找到 xelatex"
    # Windows 中文环境下, Python 3.14 subprocess pipe 有 GBK 编码问题
    # 改用 shell=True + 管道重定向到文件
    name = os.path.basename(tex_path)
    log_f = os.path.join(cwd, name.replace('.tex', '_run.log'))
    cmd = f'cd /d "{cwd}" && "{exe}" -interaction=nonstopmode -output-directory=. "{name}" > "{log_f}" 2>&1'
    try:
        rc = subprocess.call(cmd, shell=True, timeout=180)
        return rc == 0, f"退出码 {rc}"
    except subprocess.TimeoutExpired:
        return False, "[超时]"

def log_errors(log_path):
    if not os.path.exists(log_path): return []
    with open(log_path, encoding='utf-8', errors='replace') as f: log = f.read()
    issues = []
    # 1. 未定义的命令
    for m in re.finditer(r'! Undefined control sequence\.\s*<recently read>\s*\\([a-zA-Z]+)', log):
        issues.append(("UNDEF", m.group(1)))
    # 2. 缺失包
    for m in re.finditer("! LaTeX Error: File `([^']+\\.sty)'", log):
        issues.append(("MISSING_STY", m.group(1)))
    # 3. 花括号不匹配
    for m in re.finditer(r'! (\w+) error.*?(\{|Missing \}|Extra \})', log, re.DOTALL):
        issues.append(("BRACE", m.group(1)))
    # 4. dvipdfmx 错误
    for m in re.finditer(r'dvipdfmx:fatal: (.*)', log):
        issues.append(("DVIPDFMX", m.group(1)))
    # 5. MiKTeX 更新提示
    if "you have not checked for MiKTeX updates" in log:
        issues.append(("UPDATE", "首次运行需检查更新: 打开 MiKTeX Console 检查更新, 或运行 mpm --update"))
    return issues

def cmd_compile(a):
    tex = os.path.abspath(a.tex)
    cwd = os.path.dirname(tex)
    name = os.path.basename(tex)
    pdf = tex.replace('.tex', '.pdf')
    print(f"[编译] {name}")
    # 三次编译
    for i in range(3):
        run_xelatex(name, cwd)
        # 检查 PDF 和页数
        pdf_ok = os.path.exists(pdf) and os.path.getsize(pdf) > 1000
        log = os.path.join(cwd, name.replace('.tex', '.log'))
        pages = ""
        if os.path.exists(log):
            with open(log, encoding='utf-8', errors='replace') as lf:
                m = re.search(r'Output written on.*\((\d+) pages\)', lf.read())
                if m: pages = f" {m.group(1)}页"
        print(f"  第{i+1}次: {'OK' if pdf_ok else 'FAIL'}{pages}")
        if not pdf_ok and i == 0:
            log_p = os.path.join(cwd, name.replace('.tex', '.log'))
            issues = log_errors(log_p) if os.path.exists(log_p) else []
            if issues:
                print("  [诊断]")
                seen = set()
                for typ, msg in issues:
                    if (typ, msg) not in seen:
                        seen.add((typ, msg))
                        print(f"    {typ}: {msg}")
    print(f"  → {pdf}")

def cmd_diagnose(a):
    log = os.path.abspath(a.log)
    if not os.path.exists(log): print(f"[错误] 日志文件不存在: {log}"); return
    issues = log_errors(log)
    if not issues: print("未发现已知问题"); return
    seen = set()
    for typ, msg in issues:
        if (typ, msg) not in seen:
            seen.add((typ, msg))
            hint = {"UNDEF": "前导部添加该命令定义",
                    "MISSING_STY": "运行 mpm --install=[包名] 安装缺失宏包",
                    "BRACE": "检查花括号匹配",
                    "DVIPDFMX": "删除旧 PDF 后重新编译",
                    "UPDATE": msg}[typ]
            print(f"  [{typ}] {msg}")
            print(f"    解决: {hint}")

def extract_pdf_text(pdf_path):
    """从 PDF 提取文本（支持文本型和扫描件 OCR）"""
    # 尝试 PyMuPDF 提取文本
    try:
        import fitz
        doc = fitz.open(pdf_path)
        total = ""
        for page in doc:
            total += page.get_text() + "\n\n"
        doc.close()
        if total.strip():
            return total.strip(), "text"
    except ImportError:
        pass
    except Exception as e:
        print(f"  [fitz 错误] {e}")

    # 尝试 EasyOCR（深度学习 OCR，支持中英文混合，无需 Tesseract）
    try:
        print("  [OCR] EasyOCR 首次加载需下载模型文件...")
        import easyocr
        ocr_lang = os.environ.get('EOCR_LANG', 'ch_sim,en,fr').split(',')
        reader = easyocr.Reader(ocr_lang, gpu=True)
        print("  [OCR] 识别中...")
        from pdf2image import convert_from_path
        imgs = convert_from_path(pdf_path, dpi=200)
        texts = []
        for i, img in enumerate(imgs):
            results = reader.readtext(img)
            page_text = "\n".join([r[1] for r in results])
            texts.append(page_text)
            print(f"    OCR 第{i+1}/{len(imgs)}页 ({len(results)} 文本块)", end="\r")
        print()
        return "\n\n".join(texts), "ocr"
    except ImportError:
        print("  [提示] 安装 EasyOCR: pip install easyocr")
    except Exception as e:
        print(f"  [EasyOCR 错误] {e}")

    return None, None


def cmd_pdf2tex(a):
    """PDF → LaTeX 直接转换"""
    pdf = os.path.abspath(a.pdf)
    # 设置 OCR 语言
    if a.lang:
        os.environ['EOCR_LANG'] = a.lang
    if not os.path.exists(pdf):
        print(f"[错误] 文件不存在: {pdf}"); return

    print(f"[读取] {os.path.basename(pdf)} ...")
    text, method = extract_pdf_text(pdf)

    if not text:
        print("[失败] 无法提取文本。建议安装:")
        print("  文本型 PDF: pip install PyMuPDF")
        print("  扫描件 OCR: pip install pdf2image && 安装 Tesseract OCR")
        return

    print(f"  [来源] {method} | 共 {len(text)} 字符")

    # 用中文试卷模板包装
    title = os.path.splitext(os.path.basename(pdf))[0]
    lines = []
    lines.append(r"\documentclass[11pt,a4paper]{ctexbook}")
    lines.append(r"\usepackage{amsmath,amssymb,amsthm,enumitem}")
    lines.append(r"\usepackage[margin=2.4cm]{geometry}")
    lines.append(r"\usepackage{xcolor,fancyhdr,hyperref}")
    lines.append(r"\definecolor{sw}{RGB}{40,40,100}")
    lines.append(r"\hypersetup{colorlinks=true,linkcolor=sw}")
    lines.append(r"\setlength{\parindent}{2em}")
    lines.append(r"\everymath{\displaystyle}")
    lines.append(r"\allowdisplaybreaks")
    lines.append(r"\begin{document}")
    lines.append(r"\title{" + title + r"}")
    lines.append(r"\author{}")
    lines.append(r"\maketitle")
    lines.append(r"\tableofcontents")
    lines.append(r"\clearpage")
    # 正文
    lines.append(text)
    lines.append(r"\end{document}")

    tex_path = pdf.replace('.pdf', '_auto.tex')
    pdf_out = pdf.replace('.pdf', '_auto.pdf')

    with open(tex_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"  [LaTeX] {os.path.basename(tex_path)}")

    # 自动编译
    print("  [编译] ...")
    exe = find_xelatex()
    if exe:
        cwd = os.path.dirname(tex_path)
        tex_name = os.path.basename(tex_path)
        out_log = tex_name.replace('.tex', '_build.log')
        subprocess.run(f'cd /d "{cwd}" && "{exe}" -interaction=nonstopmode -output-directory=. "{tex_name}" > "{out_log}" 2>&1',
                      shell=True, timeout=120)
        if os.path.exists(pdf_out):
            print(f"  [完成] {os.path.basename(pdf_out)}")
        else:
            print(f"  [编译] 请手动运行: xelatex \"{tex_path}\"")
    else:
        print(f"  [编译] xelatex 不可用, 请手动编译: xelatex \"{tex_path}\"")

def cmd_translate(a):
    d=os.path.abspath(a.input_dir)
    exe=a.pdf2zh or "pdf2zh"
    files=[f for f in glob.glob(os.path.join(d,"*.pdf")) if "-dual" not in f]
    if not files: print("无PDF"); return
    env=os.environ.copy()
    if a.api_key: env["OPENAI_API_KEY"]=a.api_key
    env["HF_ENDPOINT"]="https://hf-mirror.com"
    m=f"openai:{a.model or 'deepseek-chat'}"
    for f in files:
        out=f.replace(".pdf","-dual.pdf")
        if os.path.exists(out) and not a.force: print(f"跳过 {os.path.basename(f)}"); continue
        print(f"翻译 {os.path.basename(f)} ...")
        r=subprocess.run([exe,"-s",m,f],env=env,capture_output=True,cwd=d)
        print(f"  {'OK' if os.path.exists(out) else 'FAIL'}")

def cmd_extract(a):
    d=os.path.abspath(a.input_dir)
    for y in parse_years(a.years):
        src=find_file(d,y)
        if not src: print(f"缺失 {y}"); continue
        with open(src,encoding='utf-8') as f: b=strip_body(f.read())
        b=remove_title(b)
        if a.normalize: b=normalize(b)
        dst=src.replace('.tex','_chap.tex')
        with open(dst,'w',encoding='utf-8') as f: f.write(b)
        print(f"  {y} → {os.path.basename(dst)} ({len(b)} 字符)")

def cmd_check(a):
    for y in parse_years(a.years):
        ms=glob.glob(os.path.join(a.input_dir,f"*{y}*_chap.tex"))
        if not ms: print(f"缺失 {y}"); continue
        with open(ms[0],encoding='utf-8') as f: c=f.read()
        o,cl=c.count('{'),c.count('}')
        # 检查文件开头是否有 stray }
        stray = 0
        depth = 0
        for ch in c:
            if ch == '{': depth += 1
            elif ch == '}':
                depth -= 1
                if depth < 0: stray += 1; depth = 0
        print(f"  {'OK' if o==cl else 'MIS'} {y}: {{={o} }}={cl}", end='')
        if o!=cl: print(f" diff={abs(o-cl)}", end='')
        if stray: print(f"  stray={{{stray}}}", end='')
        print()
        # 检查花括号嵌套深度
        depth = 0; max_depth = 0
        for ch in c:
            if ch == '{': depth += 1; max_depth = max(max_depth, depth)
            elif ch == '}': depth -= 1
        if max_depth > 20:
            print(f"    [警告] 嵌套深度 {max_depth}（可能漏了换行符）")

def cmd_build(a):
    d=os.path.abspath(a.input_dir or D)
    # 加载 preamble：优先使用自定义模板文件，否则用内置默认
    preamble = PREAMBLE
    if a.preamble_file:
        pf = os.path.abspath(a.preamble_file)
        if os.path.exists(pf):
            with open(pf, encoding='utf-8') as f:
                preamble = f.read().strip()
            print(f"[自定义前导部] {a.preamble_file}")
        else:
            print(f"[警告] 未找到 preamble 文件: {pf}，使用默认")
    lines,years=[preamble],parse_years(a.years)
    for y in years:
        ms=glob.glob(os.path.join(d,f"*{y}*_chap.tex"))
        if not ms: print(f"缺失 {y}"); return
        with open(ms[0],encoding='utf-8') as f: lines.append(f"\n\\chapter{{{y}}}\n{f.read()}")
    lines.append("\\end{document}")
    with open(a.output,'w',encoding='utf-8') as f: f.write('\n'.join(lines))
    print(f"构建: {a.output}")

def cmd_pipeline(a):
    cmd_extract(a)
    cmd_build(a)

def main():
    p=argparse.ArgumentParser(description="数学试卷 LaTeX 工具")
    s=p.add_subparsers(dest='cmd',required=True)
    cmds = [
        ('translate','翻译PDF','input_dir'),
        ('extract','从.tex提取章节','input_dir'),
        ('check','检查花括号/诊断','input_dir'),
        ('build-book','合并为全书','--output'),
        ('compile','编译.tex→PDF','tex'),
        ('diagnose','诊断.log文件','log'),
        ('pdf2tex','PDF直接转LaTeX并编译','pdf'),
        ('pipeline','完整流程','input_dir'),
        ('download-xens','下载X-ENS MP历年试卷','none'),
        ('download-vmaths','下载vmaths.fr全部分类PDF','none'),
        ('download-page','下载指定页面旗下全部PDF','url'),
        ('gen-glossary','生成法-中术语对照表','none'),
    ]
    for name,help,posarg in cmds:
        sp=s.add_parser(name,help=help)
        is_pos = posarg and not posarg.startswith('--')
        if posarg == 'none':
            pass
        elif posarg == 'url':
            sp.add_argument(posarg)
            sp.add_argument('dir', nargs='?', default=None)
        elif is_pos: sp.add_argument(posarg)
        else: sp.add_argument('input_dir',nargs='?',default='.')
        if name in ('extract','check','build-book','pipeline'): sp.add_argument('--years',required=True)
        if name=='translate':
            sp.add_argument('--pdf2zh'); sp.add_argument('--api-key')
            sp.add_argument('--model',default='deepseek-chat'); sp.add_argument('--force',action='store_true')
        if name=='pdf2tex':
            sp.add_argument('--lang',default='ch_sim,en,fr',
                           help='OCR 语言代码（逗号分隔），默认 ch_sim,en,fr')
        if name=='build-book':
            sp.add_argument('--output',required=True)
            sp.add_argument('--preamble-file',help='自定义前导部模板文件（替换默认 preamble）')
        if name in ('extract','pipeline'): sp.add_argument('--normalize',action='store_true')
        if name=='pipeline': sp.add_argument('--preamble-file')
        fn_map={'build-book':'cmd_build','pipeline':'cmd_pipeline','compile':'cmd_compile','diagnose':'cmd_diagnose','download-xens':'cmd_download_xens','download-vmaths':'cmd_download_vmaths','download-page':'cmd_download_page','gen-glossary':'cmd_gen_glossary'}
        sp.set_defaults(func=globals()[fn_map.get(name,f'cmd_{name}')])
    a=p.parse_args()
    a.func(a)



# ============================================================
# 下载 / 术语表工具（合并自 download_xens.py / download_vmaths.py / _gen_glossary.py）
# ============================================================

def cmd_download_xens(a):
    BASE = "https://www.vmaths.fr/wp-content/uploads/XENS/MP/"
    OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "XENS_MP")

    def make_url(name): return BASE + name

    files = []
    files.append(("structure_MP_2026.pdf", make_url("structure_MP_2026.pdf")))
    files.append(("structure_MPI_2026.pdf", make_url("structure_MPI_2026.pdf")))
    for y in range(2011, 2027):
        for s in ["MA","MB","MC","MD"]:
            files.append((f"X_ENS_{y}_MP_{s}_enonce.pdf", make_url(f"X_ENS_{y}_MP_{s}_enonce.pdf")))
    for y in range(2000, 2011):
        for s in ["M1","M2"]:
            files.append((f"X_ENS_{y}_MP_{s}_enonce.pdf", make_url(f"X_ENS_{y}_MP_{s}_enonce.pdf")))

    os.makedirs(OUT, exist_ok=True)
    skipped, downloaded, failed = 0, 0, 0
    for i, (name, url) in enumerate(files, 1):
        path = os.path.join(OUT, name)
        if os.path.exists(path) and os.path.getsize(path) > 1000:
            skipped += 1; continue
        try:
            data = urlopen(url, timeout=30).read()
            with open(path, 'wb') as f: f.write(data)
            print(f"[{i}/70] OK {name} ({len(data)//1024}KB)")
            downloaded += 1
        except Exception as e:
            print(f"[{i}/70] FAIL {name}: {e}")
            failed += 1
        time.sleep(0.3)

    print(f"\n完成: {downloaded} 下载, {skipped} 跳过, {failed} 失败")
def cmd_download_vmaths(a):
    OUT = os.path.join(os.path.dirname(__file__), "VMaths_PDFs")
    os.makedirs(OUT, exist_ok=True)

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    def fetch(url):
        req = urllib.request.Request(url, headers=HEADERS)
        resp = urllib.request.urlopen(req, timeout=20, context=ctx)
        return resp.read().decode("utf-8", "ignore")

    def get_pdf_links(html):
        return re.findall(r'href="([^"]*\.pdf[^"]*)"', html, re.I)

    def get_cat_name(url):
        """从URL提取中文分类名"""
        slug = url.rstrip("/").split("/")[-1]
        names = {
            "annales-banque-pt-epreuves-ecrites-de-mathematiques": "BanquePT",
            "annales-de-mathematiques-du-baccalaureat-marocain": "Bac_Maroc",
            "annales-de-mathematiques-du-baccalaureat-tunisien": "Bac_Tunisie",
            "annales-de-mathematiques-du-concours-cpge-epita-ipsa-esme": "EPITA_IPSA_ESME",
            "annales-de-mathematiques-du-concours-ens-filiere-b-l": "ENS_BL",
            "annales-de-mathematiques-du-concours-hec-essec-bce-filiere-b-l": "HEC_ESSEC_BL",
            "annales-de-specialite-mathematiques-baccalaureat": "BAC_Specialite",
            "annales-des-concours-et-diplomes-de-leducation-nationale": "Education_Nationale",
            "annales-du-concours-2e-annee-de-lens-rennes-et-saclay": "ENS_2eme_annee",
            "annales-du-concours-ecricome-mathematiques-appliquees": "Ecricome_Appliquees",
            "annales-du-concours-ecricome-mathematiques-approfondies": "Ecricome_Approfondies",
            "annales-du-concours-edhec-mathematiques-appliquees": "EDHEC_Appliquees",
            "annales-du-concours-edhec-mathematiques-approfondies": "EDHEC_Approfondies",
            "annales-du-concours-emlyon-mathematiques-appliquees": "EMLyon_Appliquees",
            "annales-du-concours-emlyon-mathematiques-approfondies": "EMLyon_Approfondies",
            "annales-du-concours-epl-s-enac": "EPL_ENAC",
            "annales-du-concours-essec-maths-appliquees-2": "ESSEC_Appliquees",
            "annales-du-concours-essec-maths-essec-option-scientifique": "ESSEC_Scientifique",
            "annales-du-concours-essec-maths-option-economique": "ESSEC_Economique",
            "annales-du-concours-general-mathematiques": "Concours_General",
            "annales-du-concours-hec-escp-mathematiques-approfondies-2": "HEC_ESCP_Approfondies",
            "annales-du-concours-hec-essec-mathematiques-approfondies": "HEC_ESSEC_Approfondies",
            "annales-du-concours-hec-essec-maths-appliquees": "HEC_ESSEC_Appliquees",
            "annales-du-concours-hec-maths-hec-scientifique": "HEC_Scientifique",
            "annales-du-concours-hec-maths-option-economique": "HEC_Economique",
            "annales-du-diplome-national-du-brevet": "DNB_Brevet",
            "annales-du-second-concours-de-lens-de-lyon": "ENS_Lyon_2e_concours",
            "annales-mathematiques-bac-s-obligatoire": "BAC_S_Obligatoire",
            "annales-mathematiques-bac-s-specialite": "BAC_S_Specialite",
        }
        return names.get(slug, slug)

    def download_pdf(url, path, retry=3):
        for i in range(retry):
            try:
                req = urllib.request.Request(url, headers=HEADERS)
                resp = urllib.request.urlopen(req, timeout=60, context=ctx)
                with open(path, "wb") as f:
                    f.write(resp.read())
                return True
            except Exception as e:
                if i < retry - 1:
                    time.sleep(3)
                else:
                    print(f"    失败: {e}")
        return False

    # 1. 获取主页面 → 所有子页面
    print("=== 扫描 vmaths.fr 分类 ===", flush=True)
    main_html = fetch("https://www.vmaths.fr/annales-de-concours/")
    sub_urls = set()
    for m in re.finditer(r'href="(https?://[^"]+)"', main_html):
        u = m.group(1)
        if "/annales-" in u and "vmaths.fr" in u and u != "https://www.vmaths.fr/annales-de-concours/":
            sub_urls.add(u)

    sub_urls = sorted(sub_urls)
    print(f"发现 {len(sub_urls)} 个分类\n", flush=True)

    # 2. 遍历每个分类，下载PDF
    total = 0
    for url in sub_urls:
        cat = get_cat_name(url)
        cat_dir = os.path.join(OUT, cat)
        os.makedirs(cat_dir, exist_ok=True)

        try:
            html = fetch(url)
            pdfs = get_pdf_links(html)
        except Exception as e:
            print(f"[{cat}] 获取失败: {e}", flush=True)
            continue

        if not pdfs:
            print(f"[{cat}] 无PDF", flush=True)
            continue

        print(f"[{cat}] {len(pdfs)} 个PDF", flush=True)
        for pdf_url in pdfs:
            fname = os.path.basename(pdf_url.split("?")[0])
            fpath = os.path.join(cat_dir, fname)
            if os.path.exists(fpath) and os.path.getsize(fpath) > 1000:
                continue  # 已下载
            ok = download_pdf(pdf_url, fpath)
            if ok:
                total += 1
                print(f"  ↓ {fname}", flush=True)
            time.sleep(0.3)

    print(f"\n=== 完成! 共下载 {total} 个PDF ===", flush=True)
    print(f"保存目录: {OUT}", flush=True)
def cmd_gen_glossary(a):
    terms=[]
    # 线性代数
    for t in [("espace vectoriel","向量空间"),("sous-espace","子空间"),("base","基"),("dimension","维数"),("famille libre","自由族"),("famille liée","相关族"),("application linéaire","线性映射"),("noyau","核"),("image","像"),("forme linéaire","线性形式"),("dual","对偶"),("matrice","矩阵"),("déterminant","行列式"),("trace","迹"),("rang","秩"),("valeur propre","特征值"),("vecteur propre","特征向量"),("polynôme caractéristique","特征多项式"),("diagonalisation","对角化"),("nilpotent","幂零"),("symétrique","对称"),("orthogonal","正交"),("produit scalaire","内积"),("norme","范数"),("endomorphisme","自同态"),("isomorphisme","同构"),("somme directe","直和"),("projecteur","投影"),("inversible","可逆"),("transposée","转置"),("affine","仿射"),("convexe","凸的"),("degré","次数")]:
        terms.append((t[0],t[1],"线性代数"))
    # 群论  
    for t in [("groupe","群"),("sous-groupe","子群"),("abélien","阿贝尔"),("cyclique","循环"),("ordre","阶"),("morphisme","态射"),("groupe quotient","商群"),("groupe symétrique","对称群"),("permutation","置换"),("transposition","对换"),("signature","符号"),("action de groupe","群作用"),("orbite","轨道"),("conjugaison","共轭"),("centre","中心"),("sous-groupe distingué","正规子群"),("résoluble","可解"),("représentation","表示"),("caractère","特征标"),("irréductible","不可约")]:
        terms.append((t[0],t[1],"群论"))
    # 环与域
    for t in [("anneau","环"),("corps","域"),("idéal","理想"),("premier","素"),("maximal","极大"),("quotient","商"),("polynôme","多项式"),("racine","根"),("corps fini","有限域"),("caractéristique","特征"),("intègre","整的"),("principal","主理想"),("euclidien","欧几里得")]:
        terms.append((t[0],t[1],"环与域"))
    # 分析
    for t in [("limite","极限"),("continuité","连续性"),("dérivée","导数"),("intégrale","积分"),("série","级数"),("convergence","收敛"),("suite","数列"),("fonction","函数"),("uniforme","一致"),("complet","完备"),("développement limité","有限展开"),("équation différentielle","微分方程"),("série entière","幂级数"),("holomorphe","全纯"),("analytique","解析"),("résidu","留数"),("pôle","极点"),("exponentielle","指数函数"),("logarithme","对数"),("trigonométrique","三角函数"),("équivalent","等价"),("formule de Taylor","泰勒公式"),("inégalité","不等式"),("extremum","极值")]:
        terms.append((t[0],t[1],"分析"))
    # 拓扑几何
    for t in [("ouvert","开集"),("fermé","闭集"),("compact","紧致"),("connexe","连通"),("voisinage","邻域"),("espace vectoriel normé","赋范向量空间"),("variété","流形"),("forme différentielle","微分形式"),("homotopie","同伦"),("homologie","同调"),("revêtement","覆叠"),("courbure","曲率"),("géodésique","测地线"),("surface","曲面")]:
        terms.append((t[0],t[1],"拓扑几何"))
    # 概率统计
    for t in [("probabilité","概率"),("variable aléatoire","随机变量"),("espérance","期望"),("variance","方差"),("loi","分布律"),("indépendant","独立"),("convergence en probabilité","依概率收敛"),("loi des grands nombres","大数定律"),("martingale","鞅"),("chaîne de Markov","马尔可夫链"),("densité","密度"),("covariance","协方差")]:
        terms.append((t[0],t[1],"概率统计"))
    # 数论
    for t in [("nombre premier","素数"),("congruence","同余"),("modulo","模"),("indicatrice d'Euler","欧拉函数"),("forme quadratique","二次型"),("courbe elliptique","椭圆曲线")]:
        terms.append((t[0],t[1],"数论"))
    # 常用命令
    for t in [("démontrer","证明"),("montrer","证明/说明"),("en déduire","由此推出"),("on suppose","假设"),("soit","设"),("il existe","存在"),("pour tout","对所有"),("tel que","使得"),("d'après","根据"),("définir","定义"),("noter","记作"),("considérer","考虑"),("vérifier","验证"),("calculer","计算"),("déterminer","确定"),("exprimer","表示"),("simplifier","化简"),("comparer","比较"),("poser","置/设"),("remarquer","注意"),("conclure","得出结论"),("généraliser","推广"),("réciproque","逆命题"),("contre-exemple","反例"),("nécessaire","必要"),("suffisant","充分"),("condition nécessaire et suffisante","充要条件")]:
        terms.append((t[0],t[1],"常用命令"))

    cats=sorted({t[2] for t in terms})
    out=os.path.join(os.path.dirname(__file__),"glossary_math.tex")
    with open(out,'w',encoding='utf-8') as f:
        f.write(r"\documentclass[11pt,a4paper]{ctexart}")
        f.write(r"\usepackage{geometry}\geometry{margin=2.2cm}")
        f.write(r"\setlength{\parindent}{0pt}\begin{document}")
        f.write(r"\section*{法--中数学术语对照表}\small")
        for c in cats:
            f.write(r"\subsection*{"+c+"}")
            for t in terms:
                if t[2]==c: f.write(r"\textbf{"+t[0]+"} --- "+t[1]+r"\\")
        f.write(r"\end{document}")
    print(f"共生成了 {len(terms)} 条术语")

# ============================================================
# 通用：下载指定页面旗下全部 PDF（download-page）
# ============================================================
def cmd_download_page(a):
    url = a.url
    out = os.path.join(D, a.dir) if a.dir else os.path.join(D, "downloads")
    os.makedirs(out, exist_ok=True)

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    def fetch(u):
        req = Request(u, headers=HEADERS)
        return urlopen(req, timeout=30, context=ctx).read().decode("utf-8", "ignore")

    html = fetch(url)
    links = re.findall(r'href="([^"]*\.pdf[^"]*)"', html, re.I)
    seen, pdfs = set(), []
    for l in links:
        full = l if l.startswith("http") else url.rstrip("/") + "/" + l
        if full not in seen:
            seen.add(full)
            pdfs.append(full)

    print(f"页面发现 {len(pdfs)} 个 PDF，下载到: {out}")
    ok = skip = fail = 0
    for i, l in enumerate(pdfs, 1):
        name = os.path.basename(l.split("?")[0])
        path = os.path.join(out, name)
        if os.path.exists(path) and os.path.getsize(path) > 1000:
            skip += 1
            continue
        try:
            req = Request(l, headers=HEADERS)
            data = urlopen(req, timeout=60, context=ctx).read()
            with open(path, "wb") as f:
                f.write(data)
            print(f"[{i}/{len(pdfs)}] OK {name} ({len(data)//1024}KB)")
            ok += 1
        except Exception as e:
            print(f"[{i}/{len(pdfs)}] FAIL {name}: {e}")
            fail += 1
        time.sleep(0.2)

    print(f"\n完成: {ok} 下载, {skip} 跳过, {fail} 失败")


if __name__=='__main__':
    main()
