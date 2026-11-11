# 第128轮：2026 CEMC Hypatia 与 Euclid 整卷独立来源终审

日期 2026-11-11。现有中文稿来自ChatGPT历史文件库，并已在GitHub `working/library-restored`；**本轮原创新译0套、0题**。本轮晋级的是已有全卷的独立严格审查。

## 官方来源及版权

- Hypatia Grade 11（2026-04-01美洲、04-02其他地区）：官方原题 https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026HypatiaContest.html ，完整PDF https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Hypatia%28E%29FINAL.pdf 。
- Euclid（2026-03-31美洲、04-01其他地区）：官方原题 https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026EuclidContest.html ，完整PDF https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Euclid%28E%29FINAL.pdf 。
- 版权 https://cemc.uwaterloo.ca/copyright ：CEMC自有材料 **CC BY-NC 4.0**（署名、非商业），不等于无限制商业授权。保留原作、非官方中文翻译和改编说明。

## 逐题逐小问数学来源核验

- **Hypatia 4道大题、12小问**：官方原卷题1、2及文字Q3、Q4，特别核对峰形数 `0<A<B<C<10`、两个不等式阈值、圆半径36/10、49/12、18/5与相切关系、Sorensen三次正平方和的所有条件。原卷PDF物理页2–3（零基截图1、2），独立对照全部数学题目和附属几何图。
- **Euclid 10道大题、25小问**：官方原卷PDF物理页2–5（零基截图1–4）对照算式、量词、数域、图形、小问、特别提示/注释，不遗漏第10题两条闭式表达式说明。原稿里原卷日期与150分钟准确。对四张数学条件相关图独立补绘。逐条对照登记在 `qa/round128_Hypatia_Euclid_37parts_official_QA.csv`。

## 8幅可编辑TikZ几何结构证据

Hypatia（4组）：相切圆总示意；Q3(a)大、小圆半径比36:10；Q3(b)49:12、圆心距37及直径垂直切线；Q3(c)18:5、三圆相切（内切、外切关系均几何构造正确）。Euclid（4组）：Q4(b)平地再上坡路径；Q5(b)正方形四顶点及抛物线 `y=x^2-4` 交点，侧长 `2(√5−1)`；Q6(b) `AB=AD` 且45°/135°两角；Q8(a)半径2的圆、互为直径的AB/UV、AC切线及 `BU=2UC`。图形都是根据官方原卷独立数学复绘，不复制版权原图。对应图形参数约束的最大数值残差 **4.5e-16**（双精度计算抽检），但独立示意不等于原图片素复刻。

## 真实XeLaTeX构建及视觉质量

在本地TeX Live，用 `xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode` **每份独立执行两遍**：
- `certified/CEMC/Hypatia2026_4questions.tex`：**PASS/PASS，3页A4，4张TikZ，Overfull 0，Underfull 0**，3页全部渲染后查看；
- `certified/CEMC/Euclid2026_10questions.tex`：**PASS/PASS，3页A4，4张TikZ，Overfull 0，Underfull 0**，3页全部渲染后查看。
- **精确一致性**：本轮在GitHub生成两个LaTeX Git blob并与实际通过编译的本地TeX做 `git blob SHA-1` 字节哈希比对，Hypatia `61e65e68b661cc05f5c92d5b0563b80d8b6bc954`；Euclid `1feaa8ba1003e1264ab408dd78f2a646b3e85ee9`；**两份100%匹配**。测试的不是另一份临时源码。

## 统计

上述两份是新获得整卷独立源证据与生成版式技术证据的旧译稿，若总表两槽尚未分配，严格 **5/50 → 7/50**（Hypatia、Euclid各1套）；本轮没有虚构净新录题。历史47份旧译稿数量不变，`certified/` 另增加2份已核验独立稿。暂存的编译PDF二进制未推送Github，不宣称仓库已有PDF。
