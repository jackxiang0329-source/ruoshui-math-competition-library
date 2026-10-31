# 微积分与数学分析｜专题习题与历年试卷题解

**独立选编的数学资料库（非北京大学、清华大学官方出版物）。**

本项目保留 **1500 道专题习题**及 **1531 个历年试卷题目条目**，合计 **3031 个题槽**。不同题槽可能同题、同文或异文；统计值不等于去重后的真题数量，也不代表所有来源均通过官方认证。

## 阅读与编译

- 唯一主文件：[book/main.tex](book/main.tex)。其他四份 TeX 为正文分卷，不可单独编译。
- 目录编排：专题习题及题解 → 清华相关试卷 → 北大相关试卷 → 来源索引。
- 建议使用 XeLaTeX 连续编译至少两遍；GitHub Actions 输出 PDF 及编译日志。
- 来源表：[exams/2007-2026/catalog.csv](exams/2007-2026/catalog.csv)；逐题材料：[meta/](meta/)。
- 编辑及排版规范：[docs/edition_layout_standard_2026-10-30.md](docs/edition_layout_standard_2026-10-30.md)；[出版与核验说明](docs/PUBLICATION.md)。

## 质量状态

截至 2026-10-31，QA56 机器台账记录已完成 **3031/3031 题槽的第三遍数学复核**，见 [最后一组复核证据](meta/qa56_stage16_last_3_answer_variant_independent_math_2026-10-31.json)。它是**题槽覆盖率**，并不表示每道原题无瑕疵、数学语义完全去重或校方原始 PDF 全部验真。存在题设缺条件、印刷疑点和解答勘误，读者应以题内说明及 [勘误记录](docs/qa55_T1268_false_intermediate_curl_formula_erratum_2026-10-31.md) 为准。整书 PDF 是否通过 XeLaTeX 和出版级视觉验收，应查看对应 GitHub Actions 的实际运行结果，不能仅据源码声明成功。

## 目录

```text
pku-thu-calculus/
├── book/       5 份 LaTeX：封面、题面、解答与来源索引
├── exams/      原始来源与覆盖表
├── meta/       来源、题槽和数学审核证据（保留可追溯性）
├── scripts/    核心静态检查及资料更新
└── docs/       排印规范、重要勘误及出版说明
```

历次 QA 阶段报告已从工作目录移除以减少噪声，**完整历史可在 Git 版本记录中恢复**，参见 [历史记录说明](docs/PUBLICATION.md)。
