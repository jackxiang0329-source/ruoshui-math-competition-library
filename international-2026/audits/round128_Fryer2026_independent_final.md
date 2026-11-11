# 第128轮 CEMC Fryer 2026 九年级竞赛全卷独立核验

官方来源：
- 2026完整官方四题（HTML）：https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026FryerContest.html
- 2026官方原卷（PDF，4物理页）：https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Fryer%28E%29FINAL.pdf
- CC BY-NC 4.0版权声明（CEMC自有资源，署名、非商业）：https://cemc.uwaterloo.ca/copyright

## 来源与数学完整性

四道大题的12个末级小问完整逐项比对官方英文网页及原卷PDF的物理第2–3页。Q1三幅点阵原图直接查看，明确8×6外矩形、1×1缺口、第二幅三角形缺口底6高2、第三幅梯形AD5/BC3/CD8和向下延长面积两倍；Q2指数上限是 **2^53** 而不是253；Q3圆柱S/U/T/V/W与水面水平、`0<=WV<UV`、WV=0时水量一半、半径8高度12体积624π；Q4 Dunbar数列每项正整数、第二项严格大于第一项、所有有序对、41440乘积。**12/12原文语义、数学数字与量词PASS**，详见 `qa/round128_Fryer2026_12parts_official_QA.csv`。

## 图形全部补齐

在旧ChatGPT Library已存在的 `working/library-restored/2026_CTMC_Individual_Fryer_14q_from_zip.tex` 内独立提取Fryer4题；新增**5张可编辑TikZ图**：Q1(a/b/c)三幅点阵及不等比例向下延长，Q3倾斜前后两幅圆柱。原图PDF第2页和第3页已经截图对比：三幅点阵各位置关系、阴影区域与题中尺寸一致；倾斜水面图通过TikZ中 `WV=1-2tan25°` 构造水平水位，确保同时经过S和侧边UV上的W。并非原作者官方PNG图像，不附解题答案。

## 实际PDF技术检查

`certified/CEMC/Fryer2026_4questions.tex` 本地XeLaTeX **PASS/PASS**，生成**3页A4 PDF**，5张TikZ全部渲染、3页均人工查看，`Overfull 0`、`Underfull 0`、全部页面包含文本且未出现缺页。提交的Git blob SHA `c49e16285c8d5e74846cbc9bd94864734d5017bf` 与实际编译的本地LaTeX二进制内容的Git SHA完全一致。完成的是严格原题内容、图形结构与排版核验，不是所有数学解答的独立证明。编译生成的临时PDF并未作为Git二进制文件上传。

## 诚实计数

本次是用户已有12小问中文旧稿整卷晋级严格认证，**净新翻译数0**。若最新严格目标18号以后还有空槽，可从7/50晋级8/50。保留CEMC署名与非商业使用许可，不得公开商业售卖或冒充官方中文译本。
