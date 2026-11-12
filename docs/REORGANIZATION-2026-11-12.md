# 2026-11-12 仓库结构整理记录

## 背景与范围

基线 `3edf747cf0f9eb8382319d0e46c494841486af60` 共 **513 个 Git 文件**、33 个目录（含历史文稿、QA 与两项独立竞赛项目）。整理目标是统一导航、合并重复逐轮管理报告、归并进度快照、隔离不同题册，**不更改试题、答案、解析、TikZ 图形原文或数据值**。

## 已执行的目录精简

| 变动 | 处理方式 | 数学内容 |
|---|---|---|
| 根目录 README 超长历史日志 | 将旧版完整归档至 `docs/history/README-archive-2026-11-12.md`，首页改为项目导航 | 未改 |
| `qa/full-audit-round01...` 至 `round12...` 共12份详报 | 合并为 `qa/full-audit-rounds-1981-2026.md`，每份原内容附来源路径和锚点 | 未改 |
| `qa/questions-only-batch2...10.md` 共9份 | 合并为 `qa/questions-only-batches.md` | 未改 |
| `qa/tikz-stage1...6.md` 共6份 | 合并为 `qa/tikz-chronological-stages.md` | 未改 |
| 国际 `audits/round121...135` 共39份历史报告 | 按阶段合成四册 `history-*.md`，旧报告可由 Git 历史恢复 | 未改 |
| 国际项目 README 历史日志 | 完整归档至 `international-2026/docs/history/`；原入口改为一页导航 | 未改 |
| `tex/cmo-1986-2026-zh/` 共71个文件 | 整体移动至顶层 `cmo/`，保留文件 Blob SHA 与内部相对结构 | 原文逐字未改 |
| 国际项目13个旧进度快照 | 移至 `international-2026/tracking/history/`；脚本依赖的有效 CSV 仍在原位 | CSV 原值未改 |

## 保留的关键入口

- 国内联赛：`main-questions.tex`、`tex/questions/`、`tex/diagrams/` 与 `data/question-only-index.csv`。
- 部分解答：`main.tex` 和 `tex/years/`（不是完整911题解析）。
- CMO：`cmo/CMO_1986-2026_中文试题汇编_65图精修版.tex`、`cmo/figures/`、`cmo/build.sh`。
- 国际竞赛：`international-2026/certified/` 与 `working/` 严格区分。
- 现存工作流和所有数学校验脚本保留；新增布局与 Markdown 相对链接检查。

## 质量边界

整理前 GitHub Actions 已出现运行器步骤未启动的失败；**目录重组不等于重新编译成功**。报告合订仅减少管理文件，旧文件仍可从 Git 历史查回。转载许可、未终审题面和图形仍保持原有状态。
