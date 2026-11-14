# 第114轮：ETEAM 2026官方原卷第2/6大题的严格中文复核与TikZ改图

**本轮不是新增题目。** 首先在 GitHub `main` (baseline `c1842a19a01330eed4021549793acd76be70320b`) 读取round87/round113的完整九题TeX、逐题CSV及疑题记录。对照2026年4月10日官方V1 PDF第3–4、8–9页的原始**页面图像**，实际完成第2大题的9个末级问题和第6大题的8个末级问题，共17项；并核对两幅必要图形。全部题目已经历史录入，净新增为0，不提供解答。

**实质成果与数学图形核验：**
- 第2大题《地下城迷途》：官方图4的三种地下城分别为4顶点/3边的链、4顶点/4边的环，以及4顶点/6边的完全连通图。后者两条对角走廊上下跨越，交叉处**并非房间**。三个入口均标E。
- 第6大题《树上的松鼠对弈》：官方图6高度N=3，8叶端、4/2/1分叉汇合点、14条分支；S3位于左起第三叶端，S2第七、S1第八，第一层相遇与第三层相遇的原印说明保留。
- 完整9题修订TeX：[ETEAM2026_all9_Q2_Q6_figures_sourcechecked.tex](ETEAM2026_all9_Q2_Q6_figures_sourcechecked.tex)。可独立编译的Q2/Q6 TeX：[Q2](ETEAM2026_Q2_standalone_figure_sourcechecked.tex) 、[Q6](ETEAM2026_Q6_standalone_figure_sourcechecked.tex)。`bash build.sh` 对两个文件各运行两次 XeLaTeX。需要XeLaTeX及Noto CJK字体。
- 本地还独立排版了另一版Q2/Q6完整中文校订稿、PDF各2页、合并PDF4页，连续运行两次XeLaTeX成功，四页渲染、视觉和PyMuPDF文本边界检查通过，0缺字/Overfull/编译错误。ZIP/PDF在聊天附件中，不声称已经上传到GitHub。
- 19项（17历史分问、2图形）[逐题质检](round114_question_QA.csv)、[50套进度](round114_50sets_progress.csv)、[版权勘误日志](round114_issues_license.md)。

**原卷和版权**：ETEAM 2026 Problem Committee，2026-04-10官方V1 [PDF](https://eteam-tournament.org/wp-content/uploads/2026/04/Problem_ETEAM_2026-final-version-1.pdf)，原作及本中文译改按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 使用，已署名。当地无法获取官方PDF的原始字节，仅通过网页查看器逐页审查，故不提供虚构的官方文件哈希。

**计数**：实际净新增题目0，新形成完整译卷0套，本轮新增严格终审整卷0套；Q2/Q6个别大题图文源校通过，不等于全部9大题整卷终审。此前NZMO两套独立终审记录保留；50套其余48个槽位仍无同等认证，历史37/43及南非44/60仅为未核验基线。未触及任何考研或其他数学项目的定时任务。
