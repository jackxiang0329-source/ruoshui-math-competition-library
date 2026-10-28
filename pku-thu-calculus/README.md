# 北京大学 × 清华大学高等数学与微积分历年习题题解

本专题位于独立数学档案仓库 `ruoshui-math-problem-archive`，**不属于** `ruoshui-math-exam` 组卷系统。

## 统一维护入口

- **`book/main.tex` 是唯一 LaTeX 正文**：内含 TikZ 矢量封面、13 个知识章节、207 道习题和逐题独立解答。
- `meta/items.json`：207 条逐题来源记录，包含原作业或试卷编号、知识章节和复核状态。
- `meta/sources.csv`、`meta/discovered_sources.json`、`meta/additional_sources.json`：来源和待核候选资源，**不计入已收录题量**。
- `scripts/qa_book.py`：检查章节、题数、解答配对及编译后的 PDF。
- `scripts/discover_sources.py`：更新在线资料入口，不替代原题转写或人工审校。

原先的 `base_101.tex`、`extras.tex`、多份 `pku_*.tex`、`thu_*.tex` 及 `cover.tex` 均已汇总进 `main.tex`，旧文件由 Git 历史保留，不再在当前目录中并行维护。今后**直接向单一主文件的相应知识章节增加题目**；不要把来源队列当作已转写题集。

## 内容范围及核验等级

- 北京大学 2021 年秋《高等数学 A》：80 题，来自既有中文数学条件重述，官方题面尚待全面逐题终审。
- 北京大学 2017 年秋《数学分析 I》：根据公开作业按题、按小问整理；本次实际并入过去遗漏的作业 02、11 共 21 题（官方 PDF 文字可提取，**仍待原页面逐式复核**）。
- 清华大学《高等微积分 1》及《微积分 A》：已有部分历年期中期末和第三方资料的数学条件重述及独立解答；第三方整理题**不能视为官方原卷已核验**。
- 其他北大、清华作业与考试来源仍在候选索引中，未经过原生 LaTeX 题面和解答验证的，不计入 207 题。

重要来源：
- 北大 2017 秋官方课程：https://math.pku.edu.cn/teachers/wangjj/2017fall/index.html
- 北大 2021 秋官方课程：https://math.pku.edu.cn/teachers/wangjj/2021fall/index.html
- 清华历年微积分资料：https://github.com/mathsdream/THU-math-source
- 清华课程攻略：https://github.com/PKUanonym/REKCARC-TSC-UHT

原始材料的著作权由相关权利人持有；本站不大批量镜像第三方扫描件。封面为原创排版，不使用大学官方标识，不暗示联合出版。

## 构建和验收

在 GitHub Actions 中完成 PDF 生成，仓库不保存本地临时编译文件。工作流：`.github/workflows/pku-thu-calculus-build.yml`。

```bash
python3 pku-thu-calculus/scripts/qa_book.py --source-only
cd pku-thu-calculus/book
mkdir -p ../output
xelatex -halt-on-error -interaction=nonstopmode -no-shell-escape -output-directory=../output main.tex
xelatex -halt-on-error -interaction=nonstopmode -no-shell-escape -output-directory=../output main.tex
cd ../../
python3 pku-thu-calculus/scripts/qa_book.py
```

用 XeLaTeX 和 Noto CJK 字体编译；优先使用 ElegantBook，未安装时回退至 ctexbook。PDF 构建结果通过 GitHub Actions artifact 获取。

**截至本次源码合并，仅能确认：主文件已包含 207 道题与 207 份解答，13 章结构检查通过；云端 PDF 构建是否成功，以 Actions 运行记录为准。**

## 2026-10-28 本轮继续增录（仅 GitHub）

- 2017 秋《数学分析 I》作业 04、05 增录 4 个此前缺漏的小问：上极限与倒数、次可加数列、两个极限命题的量词否定；原始 PDF 页面已核对，解答独立编写。
- 对照官网 2017 年作业 05、06、07、12，识别 11 处已在 2021 年题号下出现的**相同数学问题**，仅补充第二来源元数据而不重复录入。
- 当前总册 189 题，仍仅维护一个 `book/main.tex`；不上传本地 PDF/ZIP，不新建散乱分卷。

## 2026-10-28 北大 2017 作业 13、14 再次增录

- 对照官方 PDF 完整原页，向单一 `book/main.tex` 的积分章节新增 12 道未收录小问题面重述及独立解答。
- 作业 14 第 3 题(b) 与已录入作业 13 第 1 题(c) 重复，仅在元数据中附加第二来源，不增加正式题数。
- 当前累计 201 道习题与 201 份解答、13 章；本轮仅更新 GitHub，不生成或推送 PDF/ZIP，云端编译结果尚未核验。

## 2026-10-28 增量（仅 GitHub）

- 从北京大学 2017 年秋《数学分析 I》官方作业 13、14 的页面逐题核对，新增 4 道未收录的积分题及独立解答，按知识章节并入唯一 `book/main.tex`；不新建源文件。
- 新增 2020 秋《高等数学 A》官方课程主页候选来源；具体作业/考试页面暂时不可访问，不计作已转写。
- 总题量 205，道道配有解答；GitHub 源码结构可检，PDF 构建须另以 GitHub Actions 验证。

## 2026-10-28 继续录入及 2020 课程核对

- 官方作业 02 第 1 题按原文有缺失定义域条件：给出反例并证明 `|E|>=3` 时的修正充要命题，不将原题错误陈述标为真定理。
- 官方作业 05 第 7 题新增三层嵌套根式极限和完整证明。两道新增均对照源 PDF 页面。
- 北大 2017 作业 12（8 个大题）、作业 09 第 8 题与旧稿 2021 题号对应，补 9 处来源关联，不重复占用题号。
- 2020 秋《高等数学 A》官网确有 Homework 和 Exams 入口，但两个子页面不可读：**只加入来源索引，未录入任何 2020 年试题**。额外登记 2018、2019 年数学分析官方课程索引，均待取题。
- 正式题数 207、解答 207、章节 13，仍唯一维护 `book/main.tex`，不创建本地 PDF 或 ZIP。PDF 云端编译状态待 GitHub Actions 核验。
