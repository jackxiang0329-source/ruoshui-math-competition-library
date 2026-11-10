# Round118 | 2026 FEMSSISA G10/G11 两套官方原卷逐题质检（非试题翻印）

**本轮真实成果**：2026-11-10，首先读取GitHub仓库`jackxiang0329-source/ruoshui-math-problem-archive`最新main（基线`a107eb154a9cf797ce9124fd65df8fcf81e68181`）、历史G10 Round89/107和G11 Round86的可访问翻译/QA记录；并对照**2026南非十、十一年级官方PDF的全部8个物理页面图像**，审查40道原题的位置、选项与明显印刷数学疑义。**净新增试题0，新形成整卷0，新终审整卷0。**

## 完整成果

- `FEMSSISA_2026_Grade10_11_source_image_QA_report.tex` — 中文**独立质检报告**，不是全文翻译，包含原创TikZ示意、重大疑义说明、40题分条审计表；没有答案
- 同名 `.pdf` — **4页**，XeLaTeX双次编译，逐页渲染与文字边界检查完成
- `round118_FEMSSISA_40question_source_QA.csv` — 完整40行可机读质检（各20题），标明原卷PDF物理页、历史去重、状态及疑义
- `round118_50sets_progress.csv` — 从第117轮延续50槽基线并更新G10/G11/G12；历史NZMO2套与ETEAM1套的证据记录保留
- `round118_issues_license.md` — 官方原卷数学条件错误、版权、墨西哥蜘蛛网、USAMTS与Rennes/Asie待办
- `build.sh` — 先后执行两次XeLaTeX并检查错误/溢出提示
- `SHA256SUMS.txt` — 每个交付文件字节的本地校验

## 官方来源及版权

- [FEMSSISA Grade 10 官方PDF](https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_10_Mathematics_Olympiads-2026.pdf)
- [FEMSSISA Grade 11 官方PDF](https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_11_Mathematics_Olympiads-2026.pdf)
- 官方公开下载**不代表**版权人允许公开中文翻译再版；本目录只发布源图审计及独立评论与示意图，不复制整套原题、选项或PDF页面截图，不附解答。旧稿不得计为新增。

## 重要发现

G11 Q4只有n>0却索求最大值（原印无上界）；G11 Q12的二次式未对首项系数归一化；G10 Q17出现残字与游离根号；G10 Q16原卷规定图**不按比例**，旧示意图坐标面积与正文面积不同不能直接认定原题错误；G11 Q10印刷选项“262”不擅猜。其余问题详见40题QA与勘误日志。

本轮没有操作任何自动化任务。
