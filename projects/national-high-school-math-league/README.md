# 全国高中数学联赛历年试题汇编

- [纯试题合订本](main-questions.tex) 收录 1981—2026 年共 58 个年度或卷别，按 [六编分期](#periodization) 组织。
- [部分年份解析册](main.tex) 收录部分已录入的试题与解析。
- [league-tex/](league-tex/) 包含分年题面、解析、TikZ 图形、证明、版式及前置页。
- [data/](data/) 和 [qa/](qa/) 保存题号、来源及质检记录。纯试题索引共 911 道，逐题状态以 [题库索引](data/question-only-index.csv)、[总质检表](qa/full-audit-12-rounds.md) 和 [逐题详报](qa/full-audit-rounds-1981-2026.md) 为准。

## 构建

从本项目目录执行。

```bash
bash scripts/build_questions_only.sh
bash scripts/build.sh
```

## 校验

- `python3 scripts/check_questions_only.py` 检查题面、CSV 索引及来源一致性。
- `python3 scripts/check_question_partitions.py` 检查六编分期与水印。
- `python3 scripts/check_external_sources.py` 检查外部题面登记与分卷核验。
- `check_tikz_stage*.py`、`check_tikz_*.py` 和 `check_round*.py` 用于图形和题目的专项回归。
- `prepare_questions_publication.py` 和 `check_publication_pdf.py` 分别用于准备发布版源稿与检查 PDF 文本。
- [编辑与质检规范](qa/verification.md) · [三批几何补图台账](qa/geometry-figure-three-stage-plan.md)

<a id="periodization"></a>

## 联赛六编分期

> **编者分期并非官方六次考纲修订。** 2026年11月据公开历史文献、年度组织文件与中国数学会官方公示整理。详细叙述见 \`league-tex/frontmatter/questions-preface.tex\`。

| 编 | 时段 | 正文书名 | 性质 |
|---|---|---|---|
| 第一编 | 1981—1993 | 创办与早期探索 | 1981年起的全国联赛早期实践，尚无1994年初版竞赛大纲 |
| 第二编 | 1994—2005 | 竞赛大纲确立与规范化 | 1994年中国数学会普及工作委员会制定《高中数学竞赛大纲》 |
| 第三编 | 2006—2009 | 大纲修订与赛制过渡 | 2006年8月竞赛大纲修订试用稿，后续题型改革过渡 |
| 第四编 | 2010—2016 | 新赛制的稳定实施 | 常见一试8填空、3解答，加试4题；不可反用于全部历史年代 |
| 第五编 | 2017—2020 | A、B卷并行时期 | 多卷别安排；2020年组织通知明确A、B卷 |
| 第六编 | 2021—2026 | 赛事名称调整与多卷别时期 | 2021年起相关称谓调整、部分年份有补赛及不同卷别 |

## 不可混淆的四类变化

1. **赛事名称**：“全国高中数学联赛”是沿用已久的称谓；“全国高中数学联合竞赛”用于相关官方资料。2021年前后出现“全国中学生数学奥林匹克竞赛（初赛／预赛）”等表述；2022年以及2024—2026年中国数学会公示明确采用“（预赛）”并兼用“全国高中数学联赛”。
2. **竞赛大纲**：1994年初版；2006年8月修订试用稿。不能把2010年题型变化、2017年卷别变化、2021年名称变化都写成《高中数学竞赛大纲》修订。
3. **中学课程参考**：2006年竞赛大纲依托教育部2000年教学大纲；2020年组织通知采用2003年高中数学课程标准（实验），2026年通知采用2017年颁布、2020年修订的课程标准。课程标准≠竞赛大纲。
4. **卷别与试次**：一试／加试（二试）是考试阶段；A／B／A1／A2以及补赛是卷别或组织安排，不能混淆。2017年会刊所载加试时段9:40—12:10；2026年组织通知9:40—12:30，旧资料不宜无条件套用2026年考试时长。

## 研究与引用资料

- 中国数学会《全国高中数学联赛》（2017赛事介绍）：https://www.cms.org.cn/en/index.php/Home/comp/comp_details/197.html
- 中国数学会《2026年全国中学生数学奥林匹克竞赛（预赛）》公示：https://www.cms.org.cn/article/1525.html
- 中国数学会数学竞赛栏目：https://www.cms.org.cn/competition.html
- 中国数学会普及工作委员会：《高中数学竞赛大纲》（2006年修订试用稿）及修订说明：https://www.omaths.com/wp-content/uploads/2023/03/数学竞赛大纲2006年修订试用稿及修订说明.pdf
- 2020年联赛组织工作通知：https://math.sysu.edu.cn/sites/default/files/2020-09/2020全国高中数学联合竞赛组织委员会文件.pdf
- 2026年联赛组织工作通知（转录含原文公告图）：https://jhw.100xuexi.com/ExamItem/TrendDetail.aspx?Id=390631
- 华东师范大学出版社《全国高中数学联赛》（2023，ISBN 9787576039108）：https://www.yuntaigo.com/book.action?recordid=bnprYmxha2M5Nzg3NTc2MDM5MTA4

## 本仓库排版与证据纪律

- \`main-questions.tex\` 按上述分编组织58个年份／卷别输入；不得臆测“1981—2026所有官方试卷均完整收录”。
- \`league-tex/style.tex\` 负责选项统一缩进、前景水印“公众号：三千弱水杂谈”。
- 几何辅助图独立于正文保存在 \`league-tex/diagrams/\`；缺图按三个阶段记录于 \`data/\` 和 \`qa/\`，阶段性进度不能充作数学终审。
- 不借历年姓名、获奖名额、报考政策的旧资料推断当年规则。解释性图形不可自行增加原题未给出的条件。

<a id="data-index"></a>

## 数据索引

- [纯试题索引](data/question-only-index.csv) · [部分解析索引](data/problems.csv) · [书目来源](data/sources.csv) · [录入批次](data/question-only-batches.csv)。
- [2022—2026 年扩充来源](data/external-sources-2022-2026.csv) · [外部题槽](data/external-question-slots-2022-2026.csv) · [来源别名](data/external-source-aliases-2022-2026.csv)。
- [12 轮审核汇总](data/full-audit-12-rounds.csv) · [899 条逐题记录](data/full-audit-items.csv)，按 `round` 筛选。
- [几何补图登记](data/geometry-figures.csv) · [分期图形质检](data/tikz-period-audit.csv)，均可按 `stage` 筛选。
- [TikZ 题号台账](data/tikz-qa-ledger.csv) · [六阶段进度](data/tikz-six-chronological-stages.csv) · [图像审计台账](data/figure-six-batch-image-audit.csv)。

<a id="qa-index"></a>

## 质检报告

[12轮总览](qa/full-audit-12-rounds.md) · [12轮完整逐题详报](qa/full-audit-rounds-1981-2026.md)。

- [纯试题录入批次（2—10）](qa/questions-only-batches.md)：记录各批题面来源、录入与未关闭风险。
- [六批顺年 TikZ 图形专项](qa/tikz-chronological-stages.md)：1981—2026年各阶段绘图、来源及数学验证。
- [图形整体清单](qa/figure-six-batch-image-audit-2026-11-11.md) · [审核原则](qa/verification.md)。
- [2022—2026 年扩充记录](qa/extension-2022-2026-batch11.md) · [2026 B卷独立数学复核](qa/extension-2022-2026-batch11.md#2026-b-first-round-math)。
- [2019 B14 环上共圆误判纠正](qa/2019-B14-false-negative-correction-2026-11-12.md) · [CI 问题记录](qa/ci-failure-triage-2026-11-11.md)。

所有合并前的报告仍保留在 Git 历史中。**首核通过、数学复核、来源可核与授权终审不是同一件事。**

- [几何缺图三批推进清单](qa/geometry-figure-three-stage-plan.md)：第一批新增17图；三批已新增17＋25＋39处题目配图（80份图形文件）；来源与整册逐页视觉终审仍未完成。
