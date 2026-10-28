# 北大 × 清华高等数学与微积分历年习题题解（独立资料工程）

本目录属于**独立数学资料仓库 `ruoshui-math-problem-archive`**，不是 `ruoshui-math-exam` 系统工程。主体为可编辑的中文 LaTeX 题解，并按知识章节重排；PDF 正文仅有原创封面、章节、习题与解答。

## 已编译内容

- **130 个题目条目，对应 130 处独立解答，44 页 PDF，13 个章节**（本轮更新于 2026-10-28）。
- 北大王家军课程 2021 秋《高等数学 A》：旧稿编排 80 道（待与官方 PDF 全量人工逐题复核）。
- 北大 2017 秋《数学分析 I》：旧稿 1 道，本轮从作业 13、14 **新增 17 道按原题数学条件重述的积分小问与推导**，已将原 PDF 页面视觉核对；其余作业等待逐题录入。
- 清华旧稿：2023、2024 年《高等微积分 1》期中部分小问，尚未完成整卷的原始页面比对；2024—2025 学年《微积分 A1》期末民间整理题面中 11 道重新解答，尚未与完整原卷进行逐页核对。
- 不以“已找到 PDF”、建立链接、自动拼接扫描件来冒充可编辑 TeX 题目。

## 工作顺序

1. 以北大历年官方课程作业 PDF 为原始题面参照，去重、逐小问 LaTeX 重述并自行推导解答。
2. 将清华历年期中、期末试题按极限、导数、中值定理、积分、级数、多元微分、微分方程等章节编排，记录原卷学年/题号。
3. 封面使用 `book/cover.tex` 原创 TikZ 矢量设计；不使用两校官方标识，不暗示两校联合出版。
4. 查找北大其他教师公开的高等数学/微积分作业及考试、清华公开作业/习题课，作为待核来源。
5. 源文件整体保存在该独立 GitHub 仓库，按增量方式更新。

## 项目文件

- `book/base_101.tex`：早期 101 道题解源稿。
- `book/extras.tex`：此前新增的 2017 作业 1 及清华期末题。
- `book/pku_2017_integration.tex`：本轮核对原卷并补写的 2017 作业 13/14 题解（17 题）。
- `book/cover.tex`：原创矢量封面。
- `book/main.tex`：`scripts/build_book.py` 生成的按章合并总册。
- `meta/items.json`：130 个条目的稳定编号、学年、所属章节和验证层级。
- `meta/sources.csv`、`meta/discovered_sources.json`、`meta/additional_sources.json`：分开保存已编译题目与待转写来源。
- `scripts/build_book.py`：按章节自动合并 LaTeX 源码。
- `scripts/qa_book.py`：检查题解配对、章节、中文文字和 PDF。
- `scripts/discover_sources.py`：更新公开 PDF 及作业网址清单；不会自动复制原 PDF 或混报已转写。

## 编译

运行 `python3 scripts/build_book.py`，然后在 `book` 目录执行两轮：

```bash
xelatex -halt-on-error -interaction=nonstopmode -no-shell-escape -output-directory=../output main.tex
```

最后执行 `python3 scripts/qa_book.py`。使用官方 ElegantBook 可在安装相应类后切换；没有 ElegantBook 时使用 `ctexbook` 中文兼容风格。需要 XeLaTeX、CTeX、TikZ、tcolorbox、pgfplots、Noto CJK 字体、Poppler。

## 资料来源与版权

- 北大 2017 秋《数学分析 I》：https://math.pku.edu.cn/teachers/wangjj/2017fall/index.html
- 北大 2021 秋《高等数学 A》：https://math.pku.edu.cn/teachers/wangjj/2021fall/index.html
- 北大 2021 秋另一《高等数学 A》作业编号：http://math.pku.edu.cn/teachers/lizq/teaching/2021Fall/course_site.html
- 北大高数 B 学生试卷归档：https://github.com/zhuozhiyongde/Advanced-Mathematics-B-2022-PKU
- 清华历年微积分/高等微积分试卷：https://github.com/mathsdream/THU-math-source
- 清华作业资料：https://github.com/PKUanonym/REKCARC-TSC-UHT
- 清华微积分 A(2) 课程作业目录：https://book.dajiayouxuan.com/books/thu-cs-guide/ch12-freshman-spring-calculus-a-2/

这些链接不表示已获得原始材料的统一再分发授权；库中收录经重述的数学条件、独立编写的证明和最小化来源元数据，不大批量镜像第三方教材、试卷、扫描件或答案。来源页与原卷的核对级别见 `meta` 文件。