# 全国大学生数学竞赛 · 非数学专业类 · 第 1—17 届

主文件：`main.tex`；成品：`main.pdf`；试卷源码：`rounds-01-08.tex`、`rounds-09-17.tex`；分届统计：`stats/by-round.csv`；分卷统计：`stats/by-paper.csv`；统计脚本：`scripts/reproduce-stats.py`。

> 来源原件：`archives/国内/CMC/CMC-非数学专业类-2009至2026-原始汇编.zip`。文件完整性已经核验；原卷真实性、解答正确性仍待严格复核。

## 2026-11-25 源码合稿

17届42套试卷归并为两份正文，前言和分析归并为一份，原路径、Git blob 与原文保留在 SOURCE-PART 标记。统计脚本按原届次分段读取，原 ZIP 不变，校验工具逐分段比对 ZIP 原件。原 `main.pdf` 为整理前编译快照，本次合稿尚未重新编译；以下旧文件名及编译结果属于历史记录。

## 项目原始说明

# 第1—17届全国大学生数学竞赛：非数学专业类试题汇编

本工程参考数学专业组最新LaTeX合订版统一版式，仍只收录42套试题，不附答案或解析。

主文件：`main.tex`。

编译：在本目录运行 `latexmk -xelatex -interaction=nonstopmode main.tex` （需 XeLaTeX、ctex、Noto CJK 与 STIX Math）。

内容：
- `rounds-01-08.tex`、`rounds-09-17.tex`：按届次与卷别收录的试题；
- `frontmatter.tex`：一页前言、最新版范围及历届统计；
- `ANALYSIS_*`：统计表格；`DETAILED_STATS_*`：可复算数据；
- `STYLE_NOTES.md`：专业组版式的对应项及改动范围；
- `main.pdf`：编译后的完整试题汇编。

对于原书存在的数学疑点、来源确认和权利状态，应继续参考末尾编校附记；此PDF并不代表赛事组织机构授权出版。


## 解压导入索引

# 全国大学生数学竞赛历届真题 — 非数学组

原始文件：`archives/国内/CMC/CMC-非数学专业类-2009至2026-原始汇编.zip`（SHA-256 `c3ea99a19f01c425d4f040dad086b89ee77249b158f8729e79ca9f0ada03a97d`）

已解包 30 个文件，总大小 690686 字节。
压缩包名称标注的 2009–2026 不代表每年完整；已进行 ZIP CRC 与 SHA-256 文件校验，但真题真实性和答案正确性尚待核验。

## 文件索引

- `main.pdf`（559278 B）
- `main.tex`（8157 B）
- `README.md`（856 B）
- `STYLE_NOTES.md`（1917 B）
- `chapters/round01.tex`（4737 B）
- `chapters/round02.tex`（4863 B）
- `chapters/round03.tex`（4527 B）
- `chapters/round04.tex`（4087 B）
- `chapters/round05.tex`（4164 B）
- `chapters/round06.tex`（5078 B）
- `chapters/round07.tex`（4290 B）
- `chapters/round08.tex`（4377 B）
- `chapters/round09.tex`（5116 B）
- `chapters/round10.tex`（4705 B）
- `chapters/round11.tex`（5344 B）
- `chapters/round12.tex`（5400 B）
- `chapters/round13.tex`（6933 B）
- `chapters/round14.tex`（8684 B）
- `chapters/round15.tex`（6232 B）
- `chapters/round16.tex`（7700 B）
- `chapters/round17.tex`（10511 B）
- `frontmatter/foreword_editorial.tex`（1612 B）
- `frontmatter/syllabus_analysis.tex`（10381 B）
- `ANALYSIS_COUNTS_TABLE.tex`（577 B）
- `ANALYSIS_TOPIC_TABLE.tex`（542 B）
- `stats/by-round.csv`（304 B）
- `stats/by-paper.csv`（3148 B）
- `STATS.md`（381 B）
- `SYLLABUS_SOURCES.md`（1674 B）
- `scripts/reproduce-stats.py`（5111 B）


## 历届统计

# 2026-10-16新版详尽统计

以 `DETAILED_STATS.json`、`stats/by-paper.csv`、`stats/by-round.csv` 为准；可通过 `python scripts/reproduce-stats.py` 复算。旧 `reproduce_stats.py` 为历史简版，不作为现行图表依据。

共42套，普通初赛20、补赛3、决赛19；A/B 标记卷10。关键词覆盖与分组说明详见书首合并章。


## 排版记录

# 数学专业组版式参照说明

本版依据用户数学专业组《第01—17届·三轮质检合订版》LaTeX 源码与 PDF 进行版式统一，保留非数学专业类的原题内容与原有卷别。

## 已统一的书刊样式

- A4 纸型、11pt 正文，页边距与专业组一致（上24、下25、左27、右24 mm）。
- 深蓝（#19364E）和暖金（#A17D42）的主色；封面使用深蓝上区与金色分割线、圆弧纹饰。
- 章节与试卷标题采用专业组的字体层级；大题题号深蓝、分值金色；填空题小组标题深蓝。
- 页眉脚及分割线采用专业组样式；浅色斜向水印为“公众号：三千弱水杂谈”。
- 前言、编排说明、版权使用声明继续合并于一页；正文首行缩进两个汉字；2026 竞赛大纲及历届数据分析仍在正文前。
- 目录行距适度收紧，两页排完。取消原源码中强制在相邻试卷之间另起一页的 `\clearpage`，与专业组一样采用连续书刊排版。不同卷别仍通过节标题清晰分隔。

## 题面不变的核验范围

`chapters/round01.tex` 至 `chapters/round17.tex` 全部在册，共17章42个试卷节。与上一版逐文件比较：**所有数学题干、公式、分值与题目顺序保持原样**；仅去除部分试卷节间的强制分页，并将5道填空题的答案横线做纯视觉性缩短，以适应A4版心并清除超宽警告。

已有数学疑点、来源限制以及版权说明仍见书末附记与原资料说明，未因排版调整而消除。

## 编译与复核

运行：`latexmk -xelatex -interaction=nonstopmode main.tex`。

本次结果：70页A4；17章、42个试卷节；PDF含63个章节/节与附录书签；XeLaTeX编译成功，无超宽公式、缺字或未定义引用警告；字体已嵌入。已检查封面、单页前言、两页目录、第1届与第17届正文、书末附录的页面渲染。


## 竞赛大纲与来源

# 考试大纲与统计资料的依据（截至 2026-10-16）

## 最新官方赛事规定
- 中国数学会，2026-07-02 发布：关于举办第十八届全国大学生数学竞赛的通知。官方地址： https://www.cms.org.cn/Home/comp/comp_details/id/1449.html
- 工作组通知正文签发日期 2026-06-10。非数学专业类初赛为高等数学，决赛为高等数学/线性代数约 80%/20%；A 类理工，B 类经管文史。
- 该届通知中的课程分布和组别是当前（本文件制作时）最近一次官方竞赛年度通知的规定，**未另列详尽的逐条知识清单**。

## 详细知识点：用户提供的上传底本
- 《全国大学生数学竞赛参赛指南》，科学出版社，印刷第 18—22 页“全国大学生数学竞赛考试内容·二、非数学专业类”。该资料由用户在会话中上传。
- 在本工程的 `frontmatter/syllabus_analysis.tex` 中按上述详细知识框架编写提要，未宣称为 2026 年另行公布的逐条修订大纲。
- 相关校对参考（非中国数学会官网）： https://xiaozhouli.github.io/posts/2026/01/06/cmc-contents/
- 大纲资料汇总网页（并非主办方官网）：https://www.cmathc.org.cn/dg/，标示“全国大学生数学竞赛考试内容”，上传日期为 2025-08-26；未把该日期当成大纲的审订发布日期。

## 统计
- `scripts/reproduce-stats.py` 用 42 个试卷节与固定正则重新计算，输出 `DETAILED_STATS*.csv/.json` 和 LaTeX 表格。
- 关键词命中属于文本代理指标，不等于题量、知识点准确分类、分值占比或官方命题趋势。统计目录绝不与竞赛课程要求混淆。

