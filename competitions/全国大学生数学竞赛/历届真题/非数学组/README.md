# 第1—17届全国大学生数学竞赛：非数学专业类试题汇编

本工程参考数学专业组最新LaTeX合订版统一版式，仍只收录42套试题，不附答案或解析。

主文件：`main.tex`。

编译：在本目录运行 `latexmk -xelatex -interaction=nonstopmode main.tex` （需 XeLaTeX、ctex、Noto CJK 与 STIX Math）。

内容：
- `chapters/round01.tex`—`round17.tex`：按届次与卷别收录的试题；
- `frontmatter/`：一页前言、最新版范围及历届统计；
- `ANALYSIS_*`：统计表格；`DETAILED_STATS_*`：可复算数据；
- `STYLE_NOTES.md`：专业组版式的对应项及改动范围；
- `main.pdf`：编译后的完整试题汇编。

对于原书存在的数学疑点、来源确认和权利状态，应继续参考末尾编校附记；此PDF并不代表赛事组织机构授权出版。
