# 第126轮：新增5份既有试题TeX的真实双遍XeLaTeX构建与两处排版修复

执行日期：2026-11-11。采用 `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` 对原ChatGPT文件库 TeX 各执行**两遍**，从实际生成的PDF用 `pdfinfo` 读取物理页数，在真实日志中统计 `Overfull \hbox`。

| 已入库TeX | pass1 | pass2 | PDF页数 | 原overfull | 最终overfull |
|---|---|---|---:|---:|---:|
| 2026_HMMT_Guts_36q_draft.tex | PASS | PASS | 6 | 0 | 0 |
| 2026_USAMTS_Year38_Rounds1_2_10q_private_study.tex | PASS | PASS | 4 | 0 | 0 |
| 2026_Germany_BWM_Rounds1_2_8q.tex | PASS | PASS | 3 | 0 | 0 |
| 2026_Italy_Individual_Semifinal_2papers_22q.tex | PASS | PASS | 4 | 1 | 0 |
| 2026_Global_8sets_33q.tex | PASS | PASS | 11 | 1 | 0 |

- 意大利双卷：仅在宏包列表中 `hyperref` 之前加入 `xurl`，修复官方PDF长链接21.8pt溢出，题面**完全不变**。
- 国际8卷：原RMM第1日第3题三元多项式句式在行内数学模式排版出现13.9pt溢出；将同一数学陈述从内联改成显示公式 `P(x,y,z), Q(x,y,z), R(x,y,z)`，**不修改条件、数值或变量**，新 PDF overfull=0，underfull=0。
- 两份修复后均重新运行完整XeLaTeX双遍。已知日志字体替代警告不代表公式错误，原PDF及翻译授权仍需逐页人工核验。

**严格整卷终审仍为3/50**。本轮为真实编译与技术QA，暂存生成的PDF尚未以二进制文件推送GitHub，不能误报为仓库PDF已交付，也未宣称全部11页内容视觉终审通过。
