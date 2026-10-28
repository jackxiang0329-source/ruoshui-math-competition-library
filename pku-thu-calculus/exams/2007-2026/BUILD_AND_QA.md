# 1500题合订本编译和质检

本专题打印正文的唯一 TeX 源码：`../book/main.tex`。

- 双校高等数学/数学分析课程资料选编，非校方出版物
- 1500题、1500份独立解答；114道新增原创训练题
- 历史试卷为38条来源索引，不代表2007—2026年完整原卷已经获取
- 印刷页包含简洁封面、约877汉字前言、层次目录、1500题正文、复习索引、131条完整来源URL
- 自 GitHub Actions `Build PKU THU 1500-question monograph PDF` 构建 XeLaTeX PDF，并作为 artifact 供下载
- PDF 实编译、可视排版检查、公式审校、引用授权核实须分别记录验收结论，不得合并为“已全部通过”

校验执行：`python pku-thu-calculus/scripts/qa_book.py --source-only`。
