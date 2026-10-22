# MEMORY — 长期记忆

## 用户工作环境与偏好

- **平台**: Windows 11, PowerShell, 中文路径工作区
- **编译**: MiKTeX（`C:\soft\MiKTeX\miktex\bin\x64\xelatex.exe`），优先 XeLaTeX
- **Python**: `C:\Users\zyx12\AppData\Local\Python\pythoncore-3.14-64\python.exe` (3.14)
- **PDF 工具**: PyMuPDF (fitz) 可用

## 关键技术与坑（必读）

1. **PowerShell 中文参数编码**: 命令行直接传中文会损坏（工具→PS 编码问题），用 ASCII 文件名 + Python 脚本内部用 UTF-8 路径
2. **write_to_file 大小限制**: 单次 >10KB 中文内容会写空，必须用 Python 脚本分片 append（每片 ~2-3KB）
3. **git 中文 commit 消息**: 命令行传中文会坏，用 Python subprocess.run 传入或脚本内部固定消息
4. **xelatex 中文**: 用 `elegantbook[lang=cn,newtx,scheme=chinese]`，tcolorbox 内中文用 `\text{}` 包裹
5. **独立 git 仓库**: 父目录若已是大 git 仓库且状态杂乱，在子目录重新 `git init` 干净仓库更安全

## 项目模板（丘成桐大学生数学竞赛）

- **路径**: `c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\编译完毕\竞赛试题\丘成桐大学生数学竞赛\`
- **核心文件**: `YauMath.tex`（主文件）+ `chapters/`（按学科分章：`alg.tex ana.tex geo.tex app.tex pro.tex phy.tex`）+ `chapters_oral/`（口试）
- **可复用资源**: `elegantbook.cls`、`cover.jpg`、`logo-blue.png`
- **模板宏**: `\R \N \C \tr \rank \GL \SL \Aut \Ker \Hom` 等；标题用 `\title`+`\subtitle`+`\bioinfo`；自定义封面颜色 `\definecolor{customcolor}{RGB}{32,178,170}`

## IMC 全历史翻译项目（✅ 已完成 2026-08-27）

- **工作区**: `c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\国际大学生数学竞赛试题\`
- **主文件**: `IMC.tex`（33 章 1994-2026），`chapters/years.tex` 列出所有年份，每年 `chapters/yYYYY.tex`
- **格式**: 每年 `\section{第一天/第二天}` + 每题 `\subsection*{Problem N}`（题面+完整解答）
- **原始资料**: `pdf/`（95 个 PDF，1994-2026）+ `txt/`（提取文本）
- **✅ 全部 33 年翻译完成**（1994-2026，约 400 题+完整解答），`IMC.pdf` **220 页，0 错误，0 Missing character**
- **git**: 每年一 commit，最终 commit `922a8d1`
- **编译**: XeLaTeX 两次，需 0 Missing character

### IMC 翻译流程（按年推进）
1. 看 txt 命名：`imcYYYY-day1-solutions.txt`/`day2`；每年每天 4-5 题
2. `_peek.py txt名` 读文本 → 翻译成 LaTeX
3. 分片 Python 脚本 `_wYY_*.py`（首片 'w' 写头含 `% ==== 年份 ====`，其余 'a' 追加）
4. `_rebuildYY.py` 按正确顺序重建 `chapters/yYYY.tex`（防分片顺序错乱）
5. 验证结构（section 数）→ xelatex 两次 → git commit
6. 清理 `_*.py` 临时脚本

### 已知坑（IMC 特有）
- 第二天 section 需单独核对，分片文件名标注 "day2" 不代表内容有 `\section{第二天}`（2024 曾漏写）
- 数学环境内禁中文标点（含 `\text{}` 后中文逗号）→ 用 findcn 脚本检测
- URL 一律 `\url{}` 包裹（`_`、`#`、`&` 需转义）
- 每天 4 题年份（2020-2022）第二天是 P5-P8，非 P1-P5

## 分片写入铁律（必备）

- write_to_file 单次 >3KB 中文内容会写空 → 用 Python 脚本分片 append（每片 1-2 题，≤3KB）
- 数学环境内中文必须 `\text{...}` 包裹（含句号）；Unicode prime `′` 用 `$'$`
- 分号连接多 python 命令可能丢脚本，逐条执行最可靠
- 中文参数/commit 消息用 Python subprocess，不用命令行直传

## 重复工作的脚本工具（按需复用）

- 分片写 .tex：创建多个小 Python 脚本，每个 `open(p,'a').write(content)`
- 下载网页旗下 PDF：`urllib.request` 直下，存 `pdf/` 目录
- 提取 PDF 文本：`fitz.open(p).get_text()`，存 `txt/`
- 渲染 PDF 验证：`page.get_pixmap(dpi=110).save('pgN.png')`

## 0831mathskill 引用

- 中文数学文档排版：见 `C:\Users\zyx12\.codebuddy\skills\0801mathskill\SKILL.md`
- troubleshooting 速查表中的核心问题（#1 tcolorbox 中文缺失、#9 数学错误、#22 符号核对、#26 征解质检、#31 大文件写空）已在本项目验证
