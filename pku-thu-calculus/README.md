# 北大 × 清华高等数学与微积分历年习题题解（独立资料工程）

本目录属于**独立数学资料仓库 `ruoshui-math-problem-archive`**，不是 `ruoshui-math-exam` 系统工程。主体为可编辑的中文 LaTeX 题解，并按知识章节重排；PDF 正文仅有原创封面、章节、习题与解答。

## 已编译内容

- **185 个题目条目，对应 185 处独立解答，13 个章节**（本轮更新于 2026-10-28）。
- 北大王家军课程 2021 秋《高等数学 A》：旧稿编排 80 道（待与官方 PDF 全量人工逐题复核）。
- 北大 2017 秋《数学分析 I》：已有作业 13、14 的 17 道积分小问；已从作业 03、04、06、07 收录 9 道独立证明题；新一轮补录作业 08、09、10 的 18 道小问，其中作业 03、04 已逐页复核官网原卷，作业 06、07 已按官网可提取文字核对，仍待最后图像复核。其他年份与作业继续补齐。
- 清华旧稿：2023、2024 年《高等微积分 1》期中部分小问；2024—2025 学年《微积分 A1》期末民间整理题面中 11 道重新解答。本轮从另一份标注 **2025 年发布的民间整理版** 新增 7 道，均编写独立解析；未与清华官方原卷比对，题目出处仅能确认是第三方整理，不能标成正式校方原卷。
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
- `book/pku_2017_integration.tex`：2017 作业 13/14 题解（17 题）。
- `book/pku_2017_missing.tex`：2017 作业 03/04/06/07 共 9 道证明题。
- `book/pku_2017_hw08_10_new.tex`：2017 作业 08/09/10 共 18 道；本轮再次对照官网 PDF 原页。
- `book/pku_2017_hw02_hw11.tex`：本轮新增 2017 作业 02/11 的 21 道题，包括极限定义、泰勒公式与反函数估计。
- `book/thu_compiled_2025_public.tex`：2025 年发布的清华微积分 A(1) 第三方整理卷中 7 道题的独立解答。
- `book/pku_2017_hw08_10_new.tex`：新补录北大 2017 作业 08、09、10 的 18 道完整题解。
- `book/cover.tex`：原创矢量封面。
- `book/main.tex`：`scripts/build_book.py` 生成的按章合并总册。
- `meta/items.json`：164 个条目的稳定编号、学年、所属章节和验证层级。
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

## 2026-10-28 本轮增量

- 新增 16 道题：北大 9、清华第三方整理 7；原生 TeX，不嵌扫描页。
- 已重建按知识章节编排的 `book/main.tex`、`meta/items.json`，并通过两轮 XeLaTeX、146/146 题解配对和 PDF 中日韩文字提取与页面抽样检查。
- 北大官网原件：`hw03.pdf`、`hw04.pdf`、`hw06.pdf`、`hw07.pdf`；清华第三方整理网页 `https://kmath.cn/math/papername.aspx?paperid=2216`。
- 本仓库不向用户声明全部北大、清华历年资料已录入；自动发现来源不计入正式题量。

## 2026-10-28 追加一轮

- 本轮新增北大 2017 秋《数学分析 I》官方作业 08、09、10 的 18 道未重复小问，题面已对照原 PDF 页面。解答为独立编写。
- 官方作业：`https://math.pku.edu.cn/teachers/wangjj/2017fall/hw08.pdf`、`hw09.pdf`、`hw10.pdf`。
- 统一按知识章节重建 PDF、元数据及 GitHub 工程；不把新发现的未转写清华 PDF 计入已录入数。

## 2026-10-28 最新增量

- 将先前存在但未参与 146 题合编的 `pku_2017_hw08_10_new.tex`（18 道）纳入主册；官网 PDF 第 1 页已由网页截图核查。
- 从官网作业 02 与 11 新补录 21 道数学等价重述及独立解析；官网 PDF 文字可提取，PDF 截图服务超时，仍待页面视觉核验。
- 所有书内条目均为原生 LaTeX 数学式；仅在题面和答案完整时纳入，来源审核等级由 `meta/items.json` 给出。
- 作业 02 第 1 题存在隐含定义域前提（定义域不足三点则三点条件真空成立），未在缺少附加假设时录入错误定理。
## 2026-10-28 新增录入（作业 08—10）

- 新增 18 道北大 2017 秋《数学分析 I》习题小问，数学条件按官方 PDF 核对，解答独立编写；累计 164 道。
- 原始课程作业：`https://math.pku.edu.cn/teachers/wangjj/2017fall/hw08.pdf`、`hw09.pdf`、`hw10.pdf`。
- 新增源文件：`book/pku_2017_hw08_10_new.tex`，同时更新按章节构建脚本、`book/main.tex`、题目来源元数据和质检程序。
- PDF 当前通过两轮 XeLaTeX 编译、164/164 配对检查；未完成原卷复核的清华候选来源仍不计入新增数量。
