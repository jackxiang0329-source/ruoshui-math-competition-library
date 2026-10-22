# MEMORY

## 项目：剑桥 STEP 数学试题及解答（中文翻译）
- 目录：`PDF/`（英文原件）、`文本/`（pdftotext 提取）、`生成/`（LaTeX 工程）
- 主文件：`生成/step.tex` + `生成/content.tex`（`\input` 各卷），每卷正文在 `生成/papers/<名字>.tex`
- 编译：`python 生成/build.py`（复制为 `_main.tex` → xelatex 两遍 → 输出中文名 PDF → 日志质检 → 清理）
- 进度：`python 生成/progress.py`；质检：`python 生成/qc.py`（报告写 `文本/_qc.txt`）；体例：`\subsection*{第 N 题}`（或 `\subsubsection*`）、`\item \quad 内容` / `\item \textbf{M1}\quad 说明`、分数 `（N 分）`
- **状态（2026-09-18 收官）**：2011 + 2014–2025 的 STEP1/2/3 试题、解答、评分标准、考官报告共 63 份全部录完，0 占位符；编译 0 错误 / 0 缺字 / 0 Overfull，qc 九类全绿，成品 622 页。
- 编译时 Python 会打印 `Thread-4 _readerthread UnicodeDecodeError: 'gbk'`，属噪声（xelatex 已正常落盘），忽略即可。
- **风格铁律**：中文禁止出现在行内 `$...$` 与 `\(...\)` 内（qc 第 4 条会报）。做法：改成「中文叙述 + 纯数学」，或升级为 `\item \quad` + `\[…\]` 居中公式（居中公式内用 `\text{中文}` 是本项目既有风格，可编译）。

## 已知坑位
- `2017_STEP_MarkScheme.pdf` 加密（print:yes copy:no），`pdftohtml -xml` 直接报 Permission Error，`xml2text.py` 输出 0 页 → 改用 `pdftoppm -r 130 -png -f N -l N` 转图，用读图方式识别公式（`文本/*.txt` 的 pdftotext 结果丢失希腊字母等数学符号，不可单独作为底本）
- 缺少 PyMuPDF（`fitz`），`check_overflow.py` 暂不可用
