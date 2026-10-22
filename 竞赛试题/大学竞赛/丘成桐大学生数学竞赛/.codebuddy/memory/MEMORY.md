# 丘成桐大学生数学竞赛 项目长期记忆

## 项目概况
- 项目：翻译丘成桐大学生数学竞赛（S.-T. Yau College Student Mathematics Contests）2010-2026 历年笔试真题（题目+解答）
- 输出目录：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\丘成桐大学生数学竞赛`
- 主文件：`YauMath.tex`（elegantbook 模板，lang=cn,newtx,10pt,scheme=chinese）
- 编译：`C:\soft\MiKTeX\miktex\bin\x64\xelatex.exe`（交互 nonstopmode），当前 60 页

## 源数据位置
- 原版 PDF：`C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\原版内容\数学竞赛\丘成桐大学生数学竞赛\2010-2026 Past Written Exam Papers\2010-2026历年笔试真题\`
- 提取文本：项目目录 `res_txt\`（按 `年份_科目_kind.txt` 命名，136 个文件，全部 PDF 有文本层无需 OCR）

## 书籍结构（按科目分章，章内按年份，个人卷+团体卷合并标注）
- 第1章 代数与数论 `chapters/alg.tex`（2010-2026，含 2020 解答）
- 第2章 分析与微分方程 `chapters/ana.tex`
- 第3章 几何与拓扑 `chapters/geo.tex`
- 第4章 应用与计算数学 `chapters/app.tex`（2010-2011 含概率统计合并卷）
- 第5章 概率与统计 `chapters/pro.tex`（2012 起单独成卷）
- 第6章 数学物理 `chapters/phy.tex`（仅 2022-2026，含 2022 解答）

## 关键约定
- 科目划分：algebra/analysis/geometry/applied/probability/physics
- 2010-2011 年「应用+概率」是合并卷（归应用章节）；2012 起应用与概率分开
- 2019 年有 tex 源（最准确），其他年份从 PDF 提取
- 2013/2016/2017/2018 的 Team 卷是合并 PDF（TeamProblems2013.pdf、2016-team.pdf 等），按页分科目
- 2016/2017/2025 部分 PDF 文本有特殊字符（read_file 误判二进制），用 Python 脚本 `open(p,encoding='utf-8').read()` 读取

## 排错经验
- `\xleftrightarrow`/`\xrightarrow` 需在导言区 `\usepackage{mathtools}`
- 希腊字母必须用 LaTeX 命令（`\lambda`），不能直接写 Unicode λ/Ж 等（会 Missing character）
- 中文路径传参给 python -c 会乱码，必须写脚本文件再用 `python xxx.py` 运行
- 命令输出到 GBK 控制台需 `sys.stdout.reconfigure(encoding='utf-8', errors='replace')`

## 模板参考
- 印第安纳大学数学竞赛项目（elegantbook 模板来源）
- 美国普特南大学生数学竞赛项目（已翻译，可参考其排版约定与宏定义）
