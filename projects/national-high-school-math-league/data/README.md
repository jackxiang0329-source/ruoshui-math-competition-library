# 国内联赛数据索引

## 核心表（构建与质检需要）

- [题面与来源索引](question-only-index.csv)：纯试题题号、年份、来源、审核状态；与 `league-tex/questions/` 同步。
- [书目来源](sources.csv) · [录入批次](question-only-batches.csv)。
- [扩充年份来源](external-sources-2022-2026.csv) · [外部题槽](external-question-slots-2022-2026.csv) · [来源别名](external-source-aliases-2022-2026.csv)。
- [部分解析题目索引](problems.csv)：用于 `main.tex` 的独立解析册。

## 过程台账（保留证据，不当作最终通过数）

- [12轮审核总表](full-audit-12-rounds.csv) 和 `full-audit-round??-items.csv`：按年份逐题复核状态。
- [TikZ 题号台账](tikz-qa-ledger.csv)、[六阶段进度](tikz-six-chronological-stages.csv) 及 `tikz-stage*.csv`：图形构造、来源及数学回归。
- [图像审计台账](figure-six-batch-image-audit.csv) 与源级冲突记录。

**不要**以“文件名相近”为理由合并不同轮次的 CSV：它们的字段、时间和审核意义可能不同，历史数据有审计价值。

- [几何补图第一批（1981—1996）登记表](geometry-figures-stage1.csv)：与独立数学回归脚本相连；历史六阶段旧台账为快照，不应倒填为新图已完成来源复核。

- [几何补图第二批1997—2011年25项](geometry-figures-stage2.csv)：逐题明确独立图形构造，不与原版配图清单混算。

- [几何补图第三批2012—2026（39题配图、38个文件）](geometry-figures-stage3.csv)：2023-A07与2023-B10共用一份精确相切图源。
