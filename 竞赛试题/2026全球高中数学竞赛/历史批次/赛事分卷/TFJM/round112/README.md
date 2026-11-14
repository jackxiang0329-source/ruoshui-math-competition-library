# Round 112 — 2026 TFJM² V2 数学条件与图8图注保真修复

2026-11-10，原卷 [TFJM² 2026 官方V2（2026-01-08）](https://tfjm.org/wp-content/uploads/2026/01/index.pdf)，作者/版权：TFJM² / Animath；官方采用 **CC BY-SA 4.0**，本中文翻译、改编及 TikZ 亦采用 CC BY-SA 4.0，保留署名。**不附解答**。

## 真正改动（先读取 latest main 074af529... 与 round109/111 的源码、质检与50套进度后去重）
- [Q3 源码](sources/Q3.tex)：第二问的灵敏度参数原卷第4页为 **s ∈ ]0,1]**，历史中文稿误写 `(0,1)`；已修正为 `(0,1]`。
- [Q5 源码](sources/Q5.tex)：定义及第1问原卷第6页为 **α ∈ ]0,π/2]**，历史中文稿误写 `[0,π/2]`；已同步修复4处。
- [Q6 源码](sources/Q6.tex)：原卷第9页 Figure 8 左图原印适用于“第4问 p=2”和“第5问 p=6”；右图原印适用于“第5问 p=3”，**但不适用于第4问**。此前译稿右图说明有省略。本轮完整保留两幅图注及原题号疑义（正文喷泉问题实际上是第3/4问）。
- [整卷主文件](TFJM2026_V2_full_working.tex) 与 [构建脚本](build.sh)：克隆仓库后在 round112 下运行 `bash build.sh`，脚本从相邻 round109/sources 复制其余6份未改动源文件，每份分题双次 XeLaTeX，最后双次汇编。需要 XeLaTeX 与 Noto Serif CJK SC。

## 逐题QA与限制
- [65行历史分问去重表](round112_question_QA.csv)、[50套进度](round112_50sets_progress.csv)、[版权及待勘误](round112_issues_license.md)。
- 本轮净新增题目 **0**，新增完整译稿 **0套**，新增严格终审整卷 **0套**；不把历史重编译当新录入。
- 本地实际生成**20页整卷PDF**，分卷9份各两次 XeLaTeX、整卷两次 XeLaTeX；20页渲染和文本边界检查，无越界文本，未见 Overfull/Missing character/LaTeX Error。
- PDF/ZIP作为聊天附件交付；**未推送PDF二进制到GitHub**。本地PDF SHA-256：`6175c526d85c47c782b206e86f31d247650d89c22c90513a8811f9e197ba56b9`。
- 已在官方PDF页面图像核对 p.4–5、p.6–7、p.8–9；其他问题的逐题独立终审证据不足，TFJM²整卷**仍是工作稿**。
- 第111轮两套NZMO按该轮记录认证；历史37/43套与南非44/60题仅作未经复审基线。50套全局认证数不能直接沿用历史汇总。

本轮没有修改或取消任何考研、数学项目的定时任务。
