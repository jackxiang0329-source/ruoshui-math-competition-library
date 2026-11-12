# 三千弱水 · 高中数学竞赛题库

国内联赛、全国数学奥林匹克（CMO）和国际赛事在本库分别管理；历史流水日志已归档，不再占用首页。

## 内容导航

| 项目 | 主入口 | 更多资料 |
|---|---|---|
| 全国高中数学联赛（1981—2026） | [纯试题合订本](main-questions.tex) | [58份分年／分卷试题](tex/questions/) · [图形](tex/diagrams/) · [六编划分依据](docs/highschool-competition-periodization.md) |
| 全国联赛部分解析 | [解析册主文件](main.tex) | [已录解析](tex/years/)；不表示已完成全年度解析 |
| 中国数学奥林匹克（CMO） | [CMO 专项](cmo/README.md) | [独立题册源码](cmo/) |
| 2026 全球高中数学竞赛 | [项目说明](international-2026/README.md) | [严格认证目录](international-2026/CATALOG.md) · [认证稿](international-2026/certified/) · [待核稿](international-2026/working/) |

## 仓库目录

- `main-questions.tex`：国内联赛纯试题主入口；六编结构、LaTeX 封面／前言、水印
- `main.tex`：少量年度的试题与解析独立入口
- `tex/`：国内联赛试题、数学图与样式
- `data/`：题号、来源、批次、数学质检和绘图台账
- `qa/`：来源核验、12轮逐题报告和图形质检档案
- `scripts/`：自动核验与本地编译工具
- `international-2026/`：国际赛卷的正式认证、待核稿、来源、构建与进度管理
- `docs/history/`：只读历史工作日志

## 质量状态与说明

国内联赛纯试题索引目前为 **911 道**、58个年度／卷别源文件，**不是911道已终审题**。准确题号和状态以 [题库索引](data/question-only-index.csv)、[总质检表](qa/full-audit-12-rounds.md)、[12轮历史详报](qa/full-audit-rounds-1981-2026.md) 为准。

国际竞赛正式终审与历史候选必须严格分离；以 [国际赛卷目录](international-2026/CATALOG.md) 的实际审核级别为准。未经解决的来源、数学条件及转载权利问题不得当成通过。本仓库的 GitHub Actions 曾出现运行器分配前失败，**提交成功不代表云端编译成功**。

## 构建

需 XeLaTeX、latexmk、CTeX、TikZ 和相应 CJK 字体：

```bash
python3 scripts/check_questions_only.py
python3 scripts/check_question_partitions.py
bash scripts/build_questions_only.sh
```

部分解析册：`bash scripts/build.sh`；全球竞赛按 [独立项目说明](international-2026/README.md) 逐卷运行。

## 历史记录与约定

- [原 README 完整流水日志（2026-11-12存档）](docs/history/README-archive-2026-11-12.md)
- [12轮逐题质检详报合订](qa/full-audit-rounds-1981-2026.md) · [几何补图三批计划（第一批17图、第二批25图）](qa/geometry-figure-three-stage-plan.md)
- [编辑与质检规范](qa/verification.md) · [整理记录](docs/REORGANIZATION-2026-11-12.md)

**整理原则**：合并重复报告、保留独立数学证明、保留原文证据和所有未关闭的风险。历史源稿不因合并文件夹而自动晋级为正式题目。
