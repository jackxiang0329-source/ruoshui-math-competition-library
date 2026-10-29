# 北大 × 清华｜高等数学与微积分试题题解

**现有成果：1500道专题题解，另将7套公开整理卷按考试顺序排版附录（已存在的题解不重复计数）。** 完整2007—2026近20年的两校期中、期末、小测试卷仍未全部收齐或完成LaTeX化，不能把GitHub卷面索引当成已录入试题。

## 统一导航

| 内容 | 入口 | 完成状态 |
|---|---|---|
| 单册LaTeX正文（封面、前言、分章习题、整卷、资料来源） | [book/main.tex](book/main.tex) | 1500题、7份整卷重排（141个小题或分问）；待本次编译验收 |
| 清华2019—2025微积分A及高等微积分来源 | [文件核对表](exams/2019-2025/thu_github_manifest.csv) | 共72份PDF（微积分A39份、高等微积分目录33份；其中电子类A1文件2份）。属于来源核对，尚非完整转写 |
| 两校2007—2026试卷/缺档 | [历史资料总表](exams/2007-2026/README.md) | 38条旧来源、300个核验单元，绝不充当整卷完成数 |
| 1500题来源及章节、跨年同题关联 | [meta/items.json](meta/items.json) | 1500条追踪记录 |
| 来源线索与核验等级 | [meta/discovered_sources.json](meta/discovered_sources.json) | 待转录、待核对状态独立维护 |
| 最近一次源文件审计 | [meta/source_audit_2026-10-29.json](meta/source_audit_2026-10-29.json) | 六套卷面数量、唯一题号与来源版本核验；PDF验收另列 |
| 完整历史进度记录 | [归档](docs/HISTORY_before_2026-10-28_cleanup.md) | 保留旧工作日志，首页不再堆积链接 |

## 排版约定

正文只保留三级阅读逻辑：**专题训练 → 按卷复习 → 来源说明**；PDF目录只显示编、章，不展开每份卷子的所有小题。专题训练按13个数学主题归章，2026-10-28已对原末尾114题中的11道明显错位题进行二次调整，所有稳定编号保留。

期中、期末、小测要在整卷部分**按学校／课程／学年／原卷题序**完整重排并解答，不用原创小测、讲义或作业冒充原卷。清华GitHub的2025-VA2代表2025—2026学年；本册的“2025年夏《高等数学下》（微积分）”是2025年7月第三方整理稿；既未核实严格对应A(2)课程，也未与GitHub「2025-VA2」核实同卷。目前七份整卷依序为2020高等微积分1期末（16小问）、2021 A1期中A卷（19个解答条目，其中3个新写解答）、2021—2022学年A1期末第三方重排版（21题解条目，F02版本不一致待核）、2022 A2期末（28题）、2023学年A2期末（18题）、2024学年A1期末（18题）、2025年夏《高等数学下》微积分整理稿（21小问，是否对应A2待核）；每份都须继续核对校方原件及数学正确性。

读者版引用只列资料库级汇总入口，具体PDF路径及题号溯源由元数据保留；任何来源文件的存在都不自动构成已完整LaTeX转写。

## 编译与质检

运行 `python3 scripts/qa_book.py --source-only` 检查结构，然后在 `book/` 下连续执行两次 `xelatex -halt-on-error -interaction=nonstopmode main.tex`；最后在项目根目录运行 `python3 scripts/qa_book.py` 验收。需 XeLaTeX、CTeX、TikZ、tcolorbox、Noto CJK、Poppler 等。GitHub Actions 的 [PDF自动编译记录](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/actions) 仅在工作流成功时提供构建产物，实际是否成功以相应工作流记录为准。

## 来源汇总（仅入口）

[清华数学资料总库](https://github.com/mathsdream/THU-math-source) · [清华计算机课程资料总库](https://github.com/PKUanonym/REKCARC-TSC-UHT) · [北大数学系教师课程](https://math.pku.edu.cn/teachers/wangjj/) · [本项目总仓库](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive)

*独立学习资料，非清华大学或北京大学官方出版。*
