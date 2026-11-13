# 高中数学竞赛仓库历史

- [2026-11-12 仓库结构整理](#reorganization-2026-11-12)
- [联赛历史流水日志](#league-work-log)

<a id="reorganization-2026-11-12"></a>

## 2026-11-12 仓库结构整理

2026-11-12 仓库结构整理记录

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

<a id="league-work-log"></a>

## 联赛历史流水日志

README 历史流水日志（只读存档）

> 以下为整理前 README 的完整正文；统计、链接与计划反映历史阶段，最新状态请查看根目录 README。

## 2026-11-12：重大数学误判实修——2019-B14原印命题真实成立

此前多处QA与数学自动门禁错误宣称2019-B14的A,K,L,E“不共圆”；本次重新从S2物理第301页核原印，发现比较了x²+y²−9x的**未经纵坐标归一化的值**，忽略圆方程的6y项；原所谓反例全部严格落在x²+y²−9x+6y=0上。现已更正原题注释、独立TikZ补同圆虚线弧、两套旧数学门禁及全部受影响风险台账，新增[一页XeLaTeX已成功编译的普遍性证明](../projects/national-high-school-math-league/league-tex/proofs/2019-B14-cyclicity.tex)与7组数学参数回归[scripts/check_2019_B14_cyclicity.py](../projects/national-high-school-math-league/scripts/check_2019_B14_cyclicity.py)；**原题文字无需改写**。这项原数学误判从“未证实假命题”转为“数学严格证明完成”，但不等于整册PDF/许可终审。详见[根因专项](../projects/national-high-school-math-league/qa/2019-B14-false-negative-correction-2026-11-12.md)。

## 2026-11-12 六批逐年TikZ第6/6批：2021—2026新增14幅已推送

最新一轮**真正新补14幅不同题号的可编辑数学辅助TikZ**：2021-A1-04、2021-A1-06、2021-B07、2022-A1-04、2022-B02、2023-A09、2023-B03、2024-A04、2025-A09、2025-B06、2026-A05、2026-A08、2026-B08、2026-B10。各幅均按题干数学关系独立校核，**本地14幅合并ctexart XeLaTeX真实编译14页、7组分年度数学回归全部通过**；原印对应题目无插图，不可当原卷图复刻。本轮已重看S2实扫8物理页，来源/图样终审覆盖不全。独立图登记**60→74不同题号**；2021—2026年207条录文题中现有36条内嵌或独立图。六批顺年增量已有GitHub实提交，但2026-B13/14/15可靠原始来源未足、2019-B14误报已纠正且原印命题数学证明成立，整册PDF/许可终审仍保持pending；**最终批准0**。查看[第6阶段严格报告](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#stage-6)。

## 2026-11-12：高联TikZ六批逐年第5/6批2013—2020本轮实增10图

先确认每小时任务已新补2013-02，不重复计算；再对2013-04、2014-05、2015-06、2016-05、2017-A03、2017-B11、2018-A02、2018-B06、2019-A10、2020-A02十题新增**数学精确、原版无图的独立可编辑TikZ**。原始S2扫描本轮重开16物理页，10组数学数值回归PASS、临时合并ctexart XeLaTeX真正成功生成10页并逐页渲染，独立图去重台账**50→60**，本轮原印真错图修复0。2013—2020原印配图完整逐页核验**未完成**，不宣称整册PDF/版权/跨印次终审，2019-B14此前的数学误报已修正。[第5阶段十图质检](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#stage-5)。后续按年份继续第6/6批2021—2026。

## 2026-11-12：逐年六批TikZ第4/6批2005—2012推进完成

S2用户原扫描抽查58物理页并高清重开8页；132题中17道已知原印配图题均有可编辑图（本轮不重复算修复）。另**新增8道题的数学精确辅助TikZ**：2005-15、2006-04、2007-14、2008-13、2009-03、2010-07、2011-06、2012-01（源印原本无图，绝不冒充原图复刻）。本地数学8组全部PASS，合并XeLaTeX真实编译8页且渲染核图；2012-01向量点积符号核验纠正为−1。独立图登记41→49个题号，原印真缺图修复0，所有出版原图跨版核对、整册PDF与许可终审仍待办。详见[第4阶段报告](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#stage-4)，下轮直接第5/6批2013—2020。

## 2026-11-12：TikZ六批第3/6批1997—2004已实修推送

S1原扫描物理44—68页25页与S2第25及37页已实际重开。八年144题可定位16处原题或解答配图，其中**2002-06原印的两幅阴影图真实漏录，已依原扫描补回**；另新增1998-11、1999-14、2000-03、2001-07、2004-07、2004-12六幅**原卷此题未印出的独立数学辅助图**。七图实际合并7页XeLaTeX成功并渲染，含2002-06错误三角空白修复复编译；数学七组PASS，独立图34→41题号。**1998-16原印图不可辨、整册PDF与许可/终审未完成**；911题库/最终批准数仍不变。下一轮第4/6批2005—2012。[报告](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#stage-3)。

## 2026-11-12：TikZ六批顺年推进，第2/6批1989—1996

原S1物理24—43页20页按年份重看，138道题内10道原卷印有图的题均有可编辑TikZ，未发现可确证的新旧图错误；额外为原卷**原本无图**的1989-09、1990-08、1996-01、1996-09新增4幅数学辅助可编辑图，数学关系独立核验，局部合并XeLaTeX真实4页成功并渲染查看。六批台账明确原印10/10、新辅助4、旧图真修复0、整册PDF未通过，下一批1997—2004。[专项QA](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#stage-2)。

## 2026-11-12：TikZ 六批按年份彻底清理，第1/6批1981—1988

S1原扫描PDF物理5—23页重新打开，1981—1988共110题、10道原有插图题，现均已有可编辑TikZ；本批**确定修复1984-02(D)原扫描可辨上方灰网点，未伪造下方阴影**，局部XeLaTeX单页实际PASS，另五组几何数学独立校验通过；其余九图不重复计修复。新增六阶段台账[data/tikz-six-chronological-stages.csv](../projects/national-high-school-math-league/data/tikz-six-chronological-stages.csv)和逐图十项明细[data/tikz-period-audit.csv](../projects/national-high-school-math-league/data/tikz-period-audit.csv)，下一阶段1989—1996。**本批图形源文件覆盖10/10不等于跨印本/整册PDF/版权终审通过，批准仍0**。[第1阶段说明](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#stage-1)。

## 2026-11-12：第11轮5幅复杂缺图净新增（已编译但非终审）

2021-B12、2022-A12、2022-A1-13、2022-B12、2023-A12五道旧缺图已直接补可编辑TikZ，全部真实数学核验并合并5页XeLaTeX编译及渲染；原图现场重读仅2021B S2物理376页和2023A原卷PDF第一页，2022三道的原图外观仍待核。防重复台账25→30个唯一题号，911题库编号/历史734与来源首核及最终批准不变。[具体坐标和待审项](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#tikz-round11-five)。

2026-11-12 S2第二次精确化：2008-16单位圆绘制已严格匹配AC=sqrt(2)，4页局部合并XeLaTeX已复测，新增覆盖5组的标准库数学门禁并接入CI；整册正式验收仍未通过。

## 2026-11-12：S2原书9页实核，3幅新TikZ + 2017-B14真纠错

原PDF第78、105、254、353页直接支持2006-16椭圆四弧、2008-16精确双切线、2017-B14**D下弧→上弧纠错**、2021-A1-12双圆构图；第301页原印2019-B14角平分线条件与现TeX一致，前期误报反例现已被一般性共圆证明推翻。新增3道此前未有独立TikZ的题，修复1道旧错图，临时4页XeLaTeX通过，源本真实重开9页；**未完成整册PDF/跨版终审，最终批准仍0**。详见[专项审图记录](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#tikz-s2-reopened-math)。

## 2026-11-12：2022-A2-13复杂圆几何从缺图改为解析TikZ

新增一幅真实数学精确可编辑圆周/交弦/反射/共圆TikZ，以解析坐标核全部关键条件，一页本地XeLaTeX编译、PDF可视核查通过；不把独立构图冒充原卷高清视觉终审。与先前21幅独立图合计22幅登记于[data/tikz-qa-ledger.csv](../projects/national-high-school-math-league/data/tikz-qa-ledger.csv)，未改原来源首核899/911、最终批准0。详见[第11轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11)。

## 2026-11-12：新补2005-04正方体截面与2009-12圆几何双图

真正新增2幅尚未有独立可编辑图的高联试题，解析坐标由数学条件唯一或参数构造。局部XeLaTeX合并测试真实完成2页，已逐页看图；新增不重复状态台账[data/tikz-qa-ledger.csv](../projects/national-high-school-math-league/data/tikz-qa-ledger.csv)与数学回归。**本轮未重新取得S2原扫描，所有原版视觉/全书编译/许可终审仍未通过，最终批准0**。[专项记录](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#tikz-analytic-pair-round)。

## 2026-11-12：R7/R8再新增六幅数学精确TikZ

本轮续补2005-10、2005-16、2007-16、2010-12、2011-12、2012-12，配套原有逐题索引和图形质检CSV更新。**均非S2原卷原图逐像素复刻，整册编译与最终批准尚未完成**。[六图专项说明](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#tikz-historical-r7-r8)。

## 2026-11-12：R9/R10新增6幅独立TikZ与2019-B14前期误报（已纠正）

本批补齐2014-13、2015-14、2017-B14、2018-A13、2019-A12、2019-B14六处旧缺图，全部为数学独立示意，并新增六题数学约束自动回归。**勘误：2019-B14不存在先前报告的构造性反例；当时所用共圆判据错误，已于2026-11-12补证明并更正测试。** 源扫描外观及整册PDF未完成终验，批准0不变。[专项记录](../projects/national-high-school-math-league/qa/tikz-chronological-stages.md#tikz-pending-rounds)。

## 2026-11-12：继续增量新增2017-A12与2020-A12精确TikZ

继同日五幅新图后，再新增三圆交点图和内心/圆弧中点图，共 **7幅真正新修复**；新增两项独立几何回归检查，双图 XeLaTeX 两页测试与目视完成。**仍未重新取到S2源图，不宣称外观或整册PDF终审**。详见 qa/tikz-exact-batch-2026-11-12.md。

## 2026-11-12：五幅新几何 TikZ 集中修复（2016—2020）

本次新增2016-11、2018-B11、2018-B13、2019-A07、2020-B12共五幅数学精确、可编辑TikZ，并增加精确约束数学回归门禁，避免重复在老图上打转。五图本地独立XeLaTeX合并编译为5页并人工查看。**S2原始扫描本轮未重新取得，因此仅可称独立数学精确示意，原卷外观、整册PDF与最终批准仍待核。** 来源首核899/911、终验0不变。详见 qa/tikz-exact-batch-2026-11-12.md。

# 三千弱水 · 高中数学竞赛 LaTeX 资料库

## 2026-11-12：修复1987单位圆半径错误并将两次等腰直角旋转图合并复核

依据S1第15/19/20页，修复1987-04长期误把单位圆画为半径2（连数学回归脚本也犯同一错）、1985-04(D)原卷下降斜虚辅助线遗漏，以及1987-10原先只画初态而缺旋转后几何构型的问题。1987-10新增50°面板，点M严格为EC中点，可用任意旋转角的向量恒等式验证BM⊥MD且BM=MD。三道题四幅图集中本地XeLaTeX编译为3页并实际检查。题号、正文、来源首核与最终批准状态均不变。[R2详细QA](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-02)。

## 2026-11-12：5幅历史TikZ集中二校，纠正图形提前泄露证明

实查S1第20、22、31、41、45页，批量修复1987-10、1988-14、1992-02、1995-10、1997-02五道图形题。1987-10删除原卷无的M和第二旋转图、杜绝在习题册提前暴露证明；1988-14与1997-02用准确分点比例生成；1992-02重画真实270度单位圆弧；1995-10恢复来源原有整点网格和精确边界。合并本地XeLaTeX成功编译5页并逐页核查，SymPy独立验证数学约束。未重算题目ID或来源首核与最终通过数；整册PDF仍未验。[六批详细记录](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-12：三道源图精准复核，修复电路预设答案与两处几何图错误

实际对照S1第52、58页重新批量实修TikZ：**1999-16**将7个关键点还原成精确有理数并对齐原卷图形方位（6项数学零残差）；**2001-12**校正六个区域字母A—F及正六边形水平边方向；**2001-15**将原来错误预填a1—a6的六个电阻位置恢复为无标号六电阻折线，逐节点保持原书拓扑。三个图在同一份本地XeLaTeX中成功编译出3页并逐页目检；题号、首核与最终审核数量不变。[六批原图核对台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-12：三道试题九幅TikZ一次修复

实查S1第27/62/63页，1990-06四选项的圆与椭圆经过标注点精确校准；2003-02四选项用解析双曲线替换手绘Bezier，直线和有效示例由同一参数构造；2002-16新增严格满足高线、外心及BM=CN的独立几何图并明确它并非原卷原图。合并3页XeLaTeX测试、逐页目视检查、独立27项数学约束核验通过。源码、索引、逐题CSV、六批图形QA同步原子更新；不是整册PDF或来源许可最终批准。

## 2026-11-12：消除7条确定性来源/索引CI校验失败

发现并修复来源槽位CSV中7道图形题的`qa_status`未与已更新的题目索引同步，导致`check_questions_only.py`与`check_external_sources.py`启动后必然校验失败；同步后逐条对照180个来源槽位，已录177道题的状态一致性错误从7降至0。此项不代表GitHub Actions执行器已经恢复，也不改变来源终验和911题索引数量。

## 2026-11-12：2024 A卷加试第13题双圆缺图修复

根据2024年A卷加试第2题可靠文字来源，构造了满足全部条件的独立精确两圆TikZ，符号验算两圆与AC在A处相切以及B、P、Q、D共圆；本地XeLaTeX一页编译及视觉检查已通过。此构造不是原卷的逐像素复刻，本次未能再次打开官方高清原图，原始首核/全部PDF终审状态不变。[R12具体证明和证据](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12)。


## 2026-11-12：2026 A13原图缺失修复，严格有理数构图

2026 A卷加试第13题的几何缺图已根据原卷高清图重绘可编辑TikZ，图上有严格构造的P/H/O/N、直角高线和与BC于P相切的AOP圆。独立SymPy用有理数验算倍角与切线关系，本地XeLaTeX一页编译成功并查看图形，来源首核899/911及最终验收0不变；**不是整册成功**。[第12轮几何专项记录](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12)。


## 2026-11-12：2025 B卷第13题双圆角平分线缺图完成精确重绘

逐张核查2025 B卷加试原卷图，已将2025-B13原来“见原卷图”的状态修复为两圆、角平分线和交点的独立数学精确TikZ示意。用有理坐标严格构造E、F满足两个补角条件，双圆共点A/P且P位于AD；单页XeLaTeX成功并已检查图形。相关索引、R12逐题CSV与图片专项台账已同步，但整册PDF和另一原卷印次终校仍待办。[第12轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12)。


## 2026-11-12：2024 B加试双圆原题缺图补齐

根据2024 B卷加试原卷单页高清图，补齐2024-B13两圆相交四边形可编辑TikZ；圆心半径用精确根式构造，SymPy验证两圆六个题设点和两交点以及角平分/长度条件，局部XeLaTeX单页成功并目视检查。原数学条件保持不变，不能据此宣称整册PDF或来源许可最终批准。[R12报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12)。


## 2026-11-12：2025 A卷两道大型几何缺图实修

实查2025 A原卷PDF第2页的正四面体图和第3页的三圆切线图，现已完成2025-A10及2025-A12两幅**数学精确、可编辑的TikZ**。四面体垂足在三维中严格按9/28比例构造，两切圆则严格满足三点共圆、切线及三线共点；双图本地XeLaTeX两页成功并目视核对。真实原题条件与题号不变，仍须整册PDF与原版次终校。[R12报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12)。


## 2026-11-12：B12示意图从近似小数改为精确坐标

原有2026 B12示意圆周点及平行线交点使用近似小数，本轮已改为精确根式坐标，并用独立SymPy核对19项关系全部严格成立。单页XeLaTeX实际编译成功、PDF图页已查看；自动回归已纳入原有2026 B数学脚本。原卷高清图及2026 B13—B15仍待核，首核899/911与最终批准0不变。[详细复核](../projects/national-high-school-math-league/qa/round12-2026B12-geometry-independent-proof.md)。


## 2026 全球高中数学竞赛专题 · 已入库

**不是只有3份！** GitHub 现在有 **47份历史LaTeX可编辑资料**（包括重复版本及待核稿），另外有 **15份已经严格终审通过的完整正式中文试卷**：NZMO两轮、ETEAM、UMO、CEMC Galois／Hypatia／Euclid／Fryer／Cayley／Fermat／CTMC个人赛／团队赛／接力赛／Pascal／法国TFJM² V2。此前3/50只是当时的“严格终审”状态，不是录入总量。

**📚 [点击查看全球2026竞赛全部47份文件＋15份终审整卷](../projects/international-2026/README.md#contest-catalog)** · [专题说明](../projects/international-2026/README.md) · [50套目标最新严格进度表](../projects/international-2026/tracking/progress.csv)

国际专题与下方1981—2026全国高中数学联赛资料独立，国内联赛既有正文及定时质检不受影响。


本仓库的 `main-questions.tex` 为**全国高中数学联赛纯试题汇编**：只载入原题数学条件、来源索引与质检勘误，**不附答案或解析**。以 XeLaTeX 排版，检测到 `elegantbook.cls` 时使用 ElegantBook，否则回退至 `ctexbook` 兼容排版。数学公式统一使用 LaTeX，较简单的插图由 TikZ 绘制。

## 2026-11-12：新增历史几何数学回归门禁及1993年原卷缺字分析

为降低重复小修，新增纯Python历史图形回归脚本`scripts/check_historical_diagrams_math.py`并接入GitHub Actions，覆盖16组索引及历史几何构造检查（圆周/双曲线共焦/切线/垂足/Koch/题面反例等）。本地14组独立数学测试已通过；GitHub运行器若仍在steps=0时失败，不得称CI验证成功。再次目视核查S1第35页1993-13确实印“与S平行”这种不成立的说法；向量推断与SC平行在数学上自洽但未经另一权威原卷确认，故原试题保留，新增可见编校说明与逐题CSV风险，**最终仍未批准**。[R4详细质检](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-04)。

## 2026-11-11：1985-04曲线回归复核

在将A/B/C三组选项改为解析曲线后，进一步修复A/B双曲线两分支误连线风险并用与方程一致的斜率精确画出各自渐近线；D仅裁剪超出版面窗口的参数段，不动数学方程。2页本地XeLaTeX测试及PDF图页检查再次成功。所有试题来源与完整PDF终审状态继续未通过。[第2轮QA](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-02)。

## 2026-11-11：七幅历史选项子图精确修复并补查一项来源缺图

直接读取用户S1原扫描第15、35、49—50页，与当前源码对照，修复1985-04的A/B/C三幅原先无解析约束的贝塞尔曲线；修复1993-06的A/B/C/D四幅旧稿“将双曲线画成抛物线”错误，重新使用严格双曲线方程并将8个焦点标签落到共焦位置。两组共7幅图合并本地XeLaTeX测试，2页PDF视觉检查通过。另核实1998-16题首虽印“如图”，但S1第49—50页没有可辨的源图，保留原命题反例与来源缺图风险，未擅补条件。正式来源首核仍899/911、最终批准0；整册XeLaTeX及最终版次/版权验收未完成。[六批图片质检进展](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-11：1985-04(D)选项精确几何复核

再打开S1原扫描第15页，1985-04(D)原有手绘抛物线与椭圆交点没有方程约束。本次改用同一组m,n的精确椭圆/左开口抛物线参数化，数学交点自动一致，独立XeLaTeX单页编译和目视通过；其他三幅图仍待终校。来源首核仍899/911、最终批准0。[第2轮QA](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-02) · [六批图片台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-11：第3批再集中补齐五幅几何图，发现1998年源题重要反例

重新逐页阅读原始S1第49—50、56、59、64、67—68页，**2000-16**补圆周及垂足示意，**2001-16**补三高线与外心图，**2003-16**补切线/割线图，**2004-09**补正方体二面角图，**2004-16**从原文字条件独立附加准确辅图，共5幅可编辑TikZ。用独立SymPy精确核对全部构图约束，并将五图单份XeLaTeX编译成5页PDF逐页看图；这不等于整册最终通过。

**1998-16重大风险**：原S1现有文字“I在线段OD上⇒外接圆半径等于BC边旁切圆半径”存在严格反例（取对称三角形A(0,6),B(-2,0),C(2,0)）；仍保留原书题干、未添加猜测条件，改注“待独立原卷核实”。所有最终批准仍为0，继续质检来源与许可。[六批逐图台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-11：第3批启动，集中补齐1997—2002年5幅原书缺图

按用户S1第47、61页真实扫描，补绘1997-16三圆相交内切、2002-09四面体4顶点6棱中点、2002-14 Koch雪花P0/P1/P2共5幅独立可编辑TikZ。雪花逐段精确三等分、外凸60度，三阶段边数3/12/48；三道在同一局部XeLaTeX成功、PDF示意页已目视核查。仍非整册验收与来源许可最终证明，不增加来源首核或题目数。[六批图片专项记录](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-11：第2批高吞吐修复1990-06、1993-06全部8幅原题选项图

直接对照用户S1物理第27和35页高清扫描，将此前只能“原图见PDF”的两道图形选择题恢复为各4幅可编辑TikZ。1990-06完整保留虚实边界和上下阴影；独立证明真解域为\(x^2+y^2<5,\ |y|>1\)。1993-06恢复四幅椭圆/双曲线与焦点F1/F2位置示意。两组图在同一局部XeLaTeX测试工程中成功编译并目视检查。只是恢复试题可读性，不等于正式原卷版次、整册PDF及版权终审；来源首核仍899/911、最终批准0。[六批逐图台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-11：追加重绘1991年第6题全部4幅曲线选项图

对照S1原书第30页，修复1991-06题目原来只能回看扫描PDF才能看到的4幅选项图。现独立TikZ恢复4种曲线开口、截断线段和边界；1页本地XeLaTeX成功并进行了可视检查。与本轮上一提交的5幅几何图合计**9幅可编辑图/6个题号**。仅完成局部首核与源码修复，未冒充整册PDF终审或图片来源授权通过。[六批图片台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。

## 2026-11-11：图片六批加速批处理，第2批新增5幅独立数学TikZ

批量实修历史缺图：1989-14三棱锥垂足、1992-16圆内接四边形垂心、1994-15外接圆/内心/角平分线、1995-15菱形切线、1996-15双旁切圆。五道使用用户S1物理第25/33/38/41/43页高清原扫描独立构造，严格数学约束逐项复算；**本地合并XeLaTeX测试一次生成5页，目视检查完成**。这不是全册PDF通过或来源许可终验，六批专项[R3/R4进度](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)和各轮QA继续保留风险。全库911唯一题号、历史734题号、首核899/911、最终批准0均不改变。

## 2026-11-11：图片第1批再查1984-02，撤销无法证实的(D)阴影

重新打开S1第12页高清图，发现1984-02(D)原图阴影无法辨清，旧TikZ却自行填了两块灰色区域。本次已撤去不受源图支持的灰填色，保留(D)曲线与坐标轴，新增明确的编校注。独立严格验算发现原对数不等式分两支解域（0<x<1和x>1），与现有四幅单选阴影图的对应尚不能确认，继续保留开放风险。[R1专项QA](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-01) · [六批逐图台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。来源首核仍899/911，最终批准0，局部图XeLaTeX通过不等于整册通过。

## 2026-11-11：图片第1/6批续检，3项实质编校

进一步放大S1第7、10、12、19—20页：**1982-05**原卷后两选项均误印(A)，现明示本库依序改为(C)(D)；**1983-14**把几何点E改成严格交点(18/7,0)；**1987-04**把圆周点A/C的纵坐标改成精确根式。两幅修改后TikZ独立单页XeLaTeX成功、已查看单页输出，非整册PDF终校。**1984-02**四幅阴影图与分段不等式的关系仍需第二来源终校，未擅自判断原书正误。图片第1批仍进行中；[逐图台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md)。题目总数911、来源首核899、待12、最终批准0均不变。

## 2026-11-11：图片专项再分六批严格质检（第1批阶段性进展）

依据S1原始扫描实际复看1981—1988范围中的8处插图/选择题图，直接修正**1984-09单位圆点坐标**、**1984-15两组平行线的精确TikZ坐标**；两个修改片段分别用本地XeLaTeX单页测试通过。第1/6批**尚未完工**，另5批仍待执行，复杂图与整册PDF仍有风险；**不上传原扫描和答案解析**。全库**911道、来源首核899、待12、正式最终批准0**均未更改。[六批图片专项台账](../projects/national-high-school-math-league/qa/figure-six-batch-image-audit-2026-11-11.md) · [逐图CSV](../projects/national-high-school-math-league/data/figure-six-batch-image-audit.csv)。

## 2026-11-11：2026 B数学防回归检查纳入GitHub Actions

已将B卷一试计数与加试圆几何的精确有理数检查脚本接入
`.github/workflows/build.yml`，供执行器恢复后自动校验，并明确脚本
**不证明原卷题面来源已经首核**。当前GitHub Actions运行器仍未获得成功执行证据，
整册XeLaTeX与成品PDF终验继续处于待办状态。

## 2026-11-11：2026 B12复杂几何给出独立严格证明

独立追踪半径1圆、平行线分点、圆切线及相似三角形，严格推出\(RD=\sqrt{355/113}\)，以精确有理数进行自动回归检验。加上前次B01—11，一共**12道已有题目完成数学独立复核**，但2026 B卷原卷图像仍未取得本次可复查版本，因此**总来源首核仍899/911，最终审批0**。
[独立几何证明](../projects/national-high-school-math-league/qa/round12-2026B12-geometry-independent-proof.md) · [检查脚本](../projects/national-high-school-math-league/scripts/check_round12_2026B_independent_math.py)。

## 2026-11-11：2026 B卷一试11道数学独立复核（来源首核待证）

对已有2026 B01—11逐道推导，完成11题数学答案复核；对集合和概率计数额外枚举检验。公开原卷PDF只能检索到登记与预览器，未能在本轮直接读取原试卷或用户先前提供的扫描图，故没有把任何题目误计为来源图像首核。**全库仍899/911，待12道，最终验收0**。[数学推导](../projects/national-high-school-math-league/qa/extension-2022-2026-batch11.md#2026-b-first-round-math) · [11题机器记录](../projects/national-high-school-math-league/data/full-audit-round12-2026B-independent-math.csv)。

## 2026-11-11：第11轮120/120道已完成来源图像首核

本次核验2022 A2补赛加试原卷余下13—15三题，
2023 B卷加试评分标准题面图12—15四题，
新增7道，**第11轮全部120个索引位都有来源图像首核记录**。
独立给出2023-B15数论题模7与模17完整证明，
但数学证明及全册XeLaTeX/PDF仍须第二轮终验。
目前**全库来源首核899/911，仅剩第12轮2026 B卷12题；
最终严格批准0道**。
[QA报告与B15证明](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[120题索引](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：2022年B卷整卷15道完成原题来源首核

对照B卷一试11题及加试4题的原卷整页图片，
此次仅新增之前未核的**B04—B15共12道**。
特别区分B08多彩方格与A08主导色，
确认B10等差与等比列的目标积；B12双圆图仍待TikZ复绘。
**第11轮113/120，全库892/911，待19道，最终验收0**。
[详细报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[113道逐题记录](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：2022 A卷与A1补赛剩余26道原图核验完成

逐张打开2022 A卷一试/加试的原试卷3张图，
及2022 A1补赛含完整题干的评分标准原图，
对照现有LaTeX **新增26道来源图像首核**；
A与A1均完成15/15来源首核。特别确认A1加试13几何、
14数论、15博弈的修正题号以及A卷15的最多104格（非10的4次幂）。
R11新增待完图风险A12、A1-13，仍不宣称最终验收。
**R11=101/120，全库来源首核880/911，剩31个题号，最终验收0道**。
[第11轮详细报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[101题逐题记录](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：整册GitHub Actions仍失败，终审未解锁

已核实代码提交`6248da56e`对应的
[Actions运行](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43020199242)
为失败；作业步骤接口未暴露具体步骤，日志下载返回404，
当前不能确定是脚本、XeLaTeX还是执行器问题。
**未取得整册PDF成功构建的证据，最终验收仍0题**。
[CI取证与待办](../projects/national-high-school-math-league/qa/ci-failure-triage-2026-11-11.md)。

## 2026-11-11：2022 A1加试发现并修复3道正式题号错序

对照A1补赛加试公开原卷，确认正确顺序是
**12极值、13几何、14数论、15博弈**；此前本库错误地将
13—15题排成数论、博弈、几何。
现已**实质修复**三个TeX题目ID及其排列、
索引、来源元数据，几何缺图风险准确移动到`2022-A1-13`。
另外独立复算A1-03、05、06、08四道题，验证结果与评分标准一致。
这是题号与证明专项质检，**来源原卷图像首核增量0**：
全库仍**854/911**，最终严格批准**0**。
[详细勘误和复核](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11)。

## 2026-11-11：2024 A卷15道评分标准图像来源首核

逐页核查2024 A卷一试与加试官方评分标准扫描图，
对照现有15道LaTeX的数学条件，仍保留A13复杂双圆图复绘风险。
此次属评分标准题面扫描首核，不是原卷终审；
**第12轮75/87，全库854/911，最终合格0题**。
[详细报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12) ·
[75道逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：R12再完成2025 B卷、2026 A卷30道原题首核

读取2025 B卷及2026 A卷各一试11题、加试4题公开原题整页图，
逐一核对现有30道TeX。2025-B15的数字包含**0—9**而非A卷的1—9；
2026-A12的约数个数要求**至少4**，与另一原题来源交叉确认。
复杂双圆及S形图片仍留原图与XeLaTeX终校风险。
**R12当前60/87；全库来源首核839/911；最终严格验收0题**。
[详报](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12) · [60道逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：第12轮启动，2024 B卷与2025 A卷30题原卷首核

实际打开2024 B卷一试PDF首张原卷及B卷加试扫描图，
以及2025 A卷公开PDF前三页，对照LaTeX逐题核验
**30道既有数学题目**。尤其复核2024-B02常数项、
B06数列双重上标、2025-A07的向下取整以及A15除数个数上界。
保留4处复杂图和题面解释风险，最终验收**0**。
**全库来源首核809/911，第11轮75/120，第12轮30/87**。
[第12轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-12) ·
[30题逐题质检表](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：2023年B卷加试四题深入质检、B12双圆图修复

本次对2023 B卷第12—15题逐项交叉核对公开评分标准；
为B12补齐经过数学坐标验证的双圆可编辑TikZ。
并独立严格复核B12周长证明、B13两色极值及B14不等式不可能性。
B15仍待完整证明和原卷图像校验。
**本次新增来源图像首核0题**，整体仍为**779/911**、
第11轮**75/120**、最终批准**0**，不以文本审核冒充原卷首核。
[详细报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[四题专项记录](../projects/national-high-school-math-league/data/full-audit-round11-2023B-additional-source-and-math-check.csv)。

## 2026-11-11：A2补赛12道扫描首核，立体截面准确重绘

查阅2022年A2卷一试连续5页、加试第12题1页的公开
《参考答案及评分标准》题面图，新增**12道图像来源首核**。
并将A2-06原来未含截面边界的正方体草图，
按平面`DMN`准确重绘为**五边形DQNMP**（可编辑TikZ）。
这一首核使用评分标准图而非原卷整页，且并未验证整册PDF。
**第11轮75/120；全库779/911；最终验收0题**。
[报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[逐题状态](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：2022年A/B一试22道跨源数学条件复核，7道评分扫描首核

本次新增对2022年常规A卷、B卷各11题的公开评分标准与社区
重排LaTeX独立交叉核验，发现并**阻止3处第三方错误传播**：
A07动点三角形、A10最小化目标及首项比值、B10数列种类及目标积。
其中有7道已有清楚的评分标准图像证据，进入来源首核；
其余仅记录跨源文本核对，不冒充原卷图像验收。
**第11轮63/120；全库767/911；最终验收0题**。
[本轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[22题跨源核验CSV](../projects/national-high-school-math-league/data/full-audit-round11-2022-firstround-text-crosscheck.csv) ·
[63题来源首核CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：2022补赛B1卷题量确认为12题（未计入正式题库）

已从2022 B1卷评分标准确认**8道填空题+4道解答题，共12题**；
它是一张独立试卷，不是常规一试11题加试4题的15题结构。
这关闭了长期的“B1题量未知”来源问题。
**目前仅确认卷制，没有逐题完成原卷扫描或新增正式题目**；
911条既有索引、180个2022—2026年原计划源位及第11轮56/120均不变。
详见[2022—2026来源核验记录](../projects/national-high-school-math-league/qa/extension-2022-2026-batch11.md#external-originals)。

## 2026-11-11：第11轮续核2023年A卷15题、B卷一试11题

对照2023 A卷一试、加试的公开原卷PDF试题页，
及2023 B卷一试原题与评分标准清晰图，
新增**26道来源图像首核**：A卷15题、B卷一试11题。
第11轮累计**56/120**，其余64个既有索引位
（2022年60题、2023 B卷加试4题）尚待原卷图像核对。
2023-A12复杂双圆图仍待精确TikZ复绘；全册最终验收批准仍0。
[详细质检记录](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[56道已核题目逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：第11轮启动，2021年A1和B两卷30题原书首核

已目视对照S2扫描PDF第352—354页、第375—377页，
2021年A1及B卷共**30/30道**来源首核；
第11轮当前**30/120**，余2022—2023共90个既有索引位置待核。
2021-A1-11、A1-12和B12的复杂几何原图仍待精确复绘，
全部30道题最终批准0，整册XeLaTeX/PDF仍未取得终验通过。
[第11轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-11) ·
[已核30题记录](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：第10轮2017—2020年8套卷120题来源首核完成

对照用户S2原书扫描PDF中2017—2020年的A、B卷共8套，
**本轮120/120道完成来源首遍核验，终审批准仍0**。
发现并直接修复2019-B06整数条件`n>4`被误录为`n\ge4`、
2019-B12不等式遗漏`x_2^2\cdots x_{99}^{99}`指数两个重要错误。
现仍有10项几何/立体原图完图风险和2项已纠错待整册终验风险；
不能把首核数量当作来源、证明和PDF严格终审通过数量。
正式索引911、历史734道题均未改变。
[详细报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-10) ·
[120题逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。
下一轮第11轮2021—2023年。

## 2026-11-11：第9轮2013—2016年全部60题完成来源首核（终审仍0）

已回读用户S2扫描PDF的2014年第196—198页、2015年第210—212页、2016年第222—224页，
逐题新增首核45道，连同前次2013年15道，**R9来源首遍60/60**。
补齐2014-09双切线和2016-13两外心的可编辑TikZ示意（独立XeLaTeX片段通过），
将2016-15的上取整方括号恢复为原书字形。
仍有6项几何图/来源版次/整册PDF风险未关闭，
**全书最终批准仍0，不能把首次来源核对说成严格终审完成**。
仓库911个唯一题号、历史734条均不变。
[第9轮详细报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-09) ·
[60题逐题状态](../projects/national-high-school-math-league/data/full-audit-items.csv)。
下一轮从2017—2020年开始。

## 2026-11-11：第9轮2013—2016年启动，2013年15题首核

已直接对照用户S2原书PDF第185—187页的2013年15道题，**R9已首核15/60**。2013-12补齐数学构造有效的圆弦三等分可编辑TikZ（单页XeLaTeX通过），2013-07根号范围及2013-15的$2k$与$2^k$经原页确认。剩2014—2016年45题，**全册最终批准0**，整册XeLaTeX/Actions/PDF尚待实际通过；索引911且历史734个ID未变。[R9报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-09) · [60题逐题表](../projects/national-high-school-math-league/data/full-audit-items.csv)。

## 2026-11-11：第8轮2009—2012年60/60题完成来源首核

本轮真实查看S2原PDF第141—142、159—161、172—174页并逐题首核2010—2012各15题，新增45题，使**第8轮60/60首核完成**。补绘[2011-11椭圆与割线](../projects/national-high-school-math-league/league-tex/questions/2011.tex)和[2012-11菱形与右半圆](../projects/national-high-school-math-league/league-tex/questions/2012.tex)两幅数学条件独立验证的可编辑TikZ示意；它们的示例坐标不是题设条件，两幅均通过本地XeLaTeX片段测试。校验并澄清2010-13方括号为上取整、2011-08三次根的指数、2012-13数论两分问原文。**第8轮仍9项专项风险，整册最终批准0，Actions/XeLaTeX/PDF未有成功终验。** 详见[逐题表](../projects/national-high-school-math-league/data/full-audit-items.csv)与[第8轮质检报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-08)。正式索引911个、历史734个不变；后续进入第9轮2013—2016。

## 2026-11-11：第8轮2009—2012年开始，2009年15道首核完成

已按S2原书扫描PDF第125—128页逐题比对2009年15道题，**第8轮累计15/60题来源首核**。2009-04原书带分数$2007+\frac13$旧稿写成易误解的相邻乘法符号，本次依原书修复为带明确括号的LaTeX；其余2009-07数表、2009-12几何原图和2009-15矩阵密集下标仍待终审。[第8轮逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)及[QA过程](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-08)已记录。正式全册911题、历史734题保持不变，最终验收0题；整册GitHub Actions/XeLaTeX/PDF尚未有成功验收证据，后续2010—2012年共45题待核。

## 2026-11-11：第7轮2005—2008年72/72题完成来源首遍核验

已对照用户S2原PDF第89—92页及103—106页，新增2007、2008年各18题（共36题）首遍核查；第7轮累计**72/72题源图首核**。补绘[2007-01正四棱锥](../projects/national-high-school-math-league/league-tex/questions/2007.tex)和[2008-15抛物线内切圆](../projects/national-high-school-math-league/league-tex/questions/2008.tex)的可编辑TikZ数学示意，两幅图通过本地独立XeLaTeX片段测试；S2第90—91页原书两道棋盘题的现有方格TikZ结构相符。共12项原图、跨版本源级和全册PDF专项风险待关闭，[第7轮逐题质检记录](../projects/national-high-school-math-league/data/full-audit-items.csv)与[本轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-07)已同步。**全册最终终校批准仍0，GitHub Actions整册XeLaTeX/PDF尚未成功验收。** 当前题库索引911（历史734不变），缺2026 B13—B15，2022 B1实际题数仍待核。下一步第8轮2009—2012。

## 2026-11-11：第7轮2005—2008年已完成2005—2006共36题来源首核

已逐题目视对照S2原始PDF第76—78页2006年18题，与2005年18题合计R7 **36/72**；新增2006-16原图复绘、2006-17递推分母定义域两项待核，R7共5项专项风险。题干确证实修0，终审0，待2007—2008共36题。详见[第7轮QA](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-07)。

## 2026-11-11：第7轮2005—2008年已开始，2005年18题来源首核

已找到并直接渲染用户提供的S2原书PDF第57—60页，逐题对照2005年18题，**第7轮现18/72题来源首核**。登记2005-04正方体、2005-10四面体、2005-16圆与切线三项图形终校待办；源题条件尚未发现能无歧义修复的误录，不为了数量擅改。查看[第7轮QA报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-07)及[逐题状态CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。目前911个题号唯一，1981—2021年历史734题未删除；**最终验收批准0题，GitHub Actions/XeLaTeX/PDF未真实验收**。下一步2006—2008年共54题。

## 2026-11-11：第6轮2001—2004年72道题完成原卷首遍核对

S1第60—68页实图对照2002—2004年54题，连同2001年18题，第6轮**72/72首核**。本次直接修复3道题：2003-12有限小数的错误循环横线、2004-06重复顶点$C-HPC$修成$O-HPC$及B选项、2004-10的$\sqrt{k^2-pk}$平方上标；并给2003-02四图选择题补4幅可编辑TikZ选项。[详细审校记录](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-06)与[逐题状态](../projects/national-high-school-math-league/data/full-audit-items.csv)已更新。仍有16项来源/符号/原图专项风险，**本轮首核≠终审通过，最终合格0**。全册索引911、历史734个题号不变，GitHub Actions整册XeLaTeX/PDF尚未证明通过。下一轮2005—2008。

## 2026-11-11：第6轮启动，2001年18题已完成原书首核

S1原书第57—59页的2001年18道题已完成来源扫描首核，**第6轮进度18/72**。已为2001-15补齐六电阻串并联关键电路TikZ图，并通过放大原书确认2001-08结尾为$z_1z_2$，没有共轭符号。[第6轮QA](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-06)、[逐题状态表](../projects/national-high-school-math-league/data/full-audit-items.csv)。全册最终批准0题，R1—R5遗留问题以及整册Actions/XeLaTeX/PDF仍待完成；当前911条索引、历史734题保持不变。下一轮2002—2004年剩余54题。

## 2026-11-11：第5轮1997—2000年72/72首遍来源核对完成

本轮从S1原书PDF第48—56页逐题核验1998—2000年54道，连同1997年18道，第5轮**72/72首核完成**。已补绘1998-05四面体与1999-16四边形交点两幅可编辑TikZ，专项来源/图示风险13项仍待终校。全册索引911、历史734不变；**整册XeLaTeX/PDF与全量终审未通过，final_approved仍0**。[本轮QA](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-05)、[逐题表](../projects/national-high-school-math-league/data/full-audit-items.csv)。下一轮R6 2001—2004。

## 2026-11-11：第5/12轮启动，1997年18道原卷首核并补绘两图

用S1原书第45—47页对照1997年18道题，**第5轮完成18/72题来源首核**。已将1997-02正四面体$E,F$的空间投影与1997-14双曲线$xy=1$两支及$P(-1,-1)$独立补绘为可编辑TikZ；还登记反余切分支约定、对数条件、三圆原图等共5项专项风险。详见[第5轮QA报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-05)及[72道逐题台账](../projects/national-high-school-math-league/data/full-audit-items.csv)。**最终通过仍0，未补题仍2026 B13—15，2022 B1题量待核，整册Actions/XeLaTeX/PDF未通过。**

## 2026-11-11：第4轮1993—1996年66道完成原书首遍扫描核对

本轮对照用户提供的S1原书PDF第37—44页，新增1994—1996年48题来源首核，第4轮达到**66/66首核**；确认并修复1996-16误用向上取整替代原书方括号的题设错误，另为1995-10补可编辑三角不等式区域TikZ。所有第4轮试题仍`final_approved=no`，有10项印刷/符号/图形专项风险，未取得整册GitHub Actions/XeLaTeX/PDF通过证据。[第4轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-04) · [第4轮逐题状态](../projects/national-high-school-math-league/data/full-audit-items.csv)。正式索引仍911，历史734题ID不变，2026 B13—15与2022 B1真实卷长仍未解决。下一轮R5 1997—2000。

## 2026-11-11：第4/12轮启动，1993年18道原书首核

已从S1原始扫描PDF第34—36页，对照1993年的18道题完成首次直接视觉检查；第4轮现 **18/66题已首核，48题待核**。需继续终校1993-06四幅曲线图、1993-11非常规对数记号和1993-13原卷“与S平行”的几何方向歧义。更新了[第4轮逐题质检CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)、[第4轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-04)及总台账。尚未擅改无法确认的数学条件，**最终合格0题**。全书仍911个索引、历史734不变，剩余缺题和整册GitHub Actions/XeLaTeX/PDF未通过风险继续保留。

## 2026-11-11：第3轮1989—1992年72题完成来源首遍核对

依据S1原书PDF第24—33页，第三轮 **72/72题**完成逐题首遍对照。本轮新增1990—1992年54题，实际修复[1990-01 B选项错误](../projects/national-high-school-math-league/league-tex/questions/1990.tex)与[1991-10除数指数丢失](../projects/national-high-school-math-league/league-tex/questions/1991.tex)，并为1992-02重新绘制可编辑单位圆圆弧TikZ。1990-09和1990-13另发现S1汇编与独立原题版本的印刷冲突，均保留待官方原卷核对而不擅改；R3专项风险共10项尚未关闭。详细进度见[第3轮质检报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-03)和[72题逐题表](../projects/national-high-school-math-league/data/full-audit-items.csv)。

**本轮只完成来源首遍质检，整册最终通过0题。** 全书索引仍911题、历史734题ID不增删；2026 B13—B15仍缺，2022 B1卷长未核。下一轮启动1993—1996年；GitHub Actions/XeLaTeX和PDF未取得完整成功验收证据。以下为历史进度快照。

## 2026-11-11：第3/12轮开始，1989年18题原书首遍逐题核查

已直接对照S1 PDF第24—25页，对1989年18道数学联赛题检查条件、式子和选项，使第3轮**18/72题完成来源首核**。发现1989-02原书D选项区间印刷为两个负端点、1989-18印成$n\le4$与小规模反例矛盾，均**保留原卷印刷条件并标严格QA风险**，未臆改；另1989-14三棱锥图待精确TikZ。见[第3轮报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-03)与[逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。第1、2轮尚未终校风险持续保留；已录题仍911，最终审核通过0题，整册CI/XeLaTeX/PDF尚未验收。

## 2026-11-11：第2轮1985—1988年54/54题来源首遍核对完成

已依据S1原书第15—23页，完成[第2轮全部54题逐题首遍审查](../projects/national-high-school-math-league/data/full-audit-items.csv)，新增后25题来自1987—1988年扫描页。修复1985-04缺失的四幅函数选项TikZ，新增1987-04单位圆旋转初始图；1988-03原书扫描首根号内$x-\frac12$未印平方，现照源页排印、明确登记待另一可靠版本确认的重大源级疑点。详细见[第2轮QA报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-02)。**54/54仅为首遍来源核验，专项风险7项，最终批准0题**；当前录题索引仍911，1981—2021历史734不变，2026 B卷加试13—15缺题与2022 B1未知卷量仍在待办。两张新增图的本地片段XeLaTeX测试通过，不代表GitHub Actions整册PDF验收成功。下面为历次进度快照。

## 2026-11-11：第2/12轮严格质检继续推进至29/54题

直接对照S1原书PDF逐题核查1985—1986年27道题及1987-10、1988-14原图，**第2轮累计完成29/54题首遍审校**。本轮实际纠正[1985-01](../projects/national-high-school-math-league/league-tex/questions/1985.tex)多写的“b>0”逻辑条件，并进一步确认1986-10两根号末项4z与4x；另外按原书复绘1985-12正方体、1987-10等腰直角三角形、1988-14周长三等分等3张独立TikZ示意图（片段本地XeLaTeX通过）。[质检报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-02)和[逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)已同步更新。**终审合格仍为0，整册GitHub Actions/XeLaTeX/PDF尚未验收**。正式索引仍为911，未补的2026 B13—15和2022 B1卷量仍单列待核。

## 2026-11-11：12轮质检续检——1981/1983两幅原图重绘、1986指数根号纠错

根据S1原书PDF第5、10、15、18页逐页审查，新增1981-05长方体可编辑TikZ图、修正1983-14四边形TikZ漏标E且B/M/N不严格共线问题（独立坐标满足3:4:1面积条件），并纠正1986-10两处`\sqrt{}`根号错误范围。**两幅TikZ片段已在本地XeLaTeX通过并查看渲染；全册GitHub Actions/PDF仍未通过**。第二轮1985—1988已开启，现仅2/54题完成首遍原扫描对照，其余不得冒称已核；六项源图/符号风险仍待关闭。详见[第1轮续检](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-01)、[第2轮质检](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-02)及[逐题CSV](../projects/national-high-school-math-league/data/full-audit-items.csv)。正式索引仍911题，2026-B13—B15仍缺，2022 B1卷题数未定。

## 2026-11-11：开始1981—2026年12轮全量严格质检，第1轮1981—1984

已建立[12轮计划与台账](../projects/national-high-school-math-league/qa/full-audit-12-rounds.md)、[逐轮统计](../projects/national-high-school-math-league/data/full-audit-12-rounds.csv)、[第1轮56题逐题记录](../projects/national-high-school-math-league/data/full-audit-items.csv)和[原图比对报告](../projects/national-high-school-math-league/qa/full-audit-rounds-1981-2026.md#round-01)。实际检查用户此前上传的S1原书PDF第5—14页，1981—1984年56题均经过首遍原图对照，**8项符号、图形或原书印刷问题未关闭，最终验收题数0**。修复1981-07把原卷“哪个是错误的”误改为“哪些是错误的”的忠实度问题，原书自身单选矛盾单独标QA。正式索引仍911题，历史734不删除，2026 B13—15未录、2022 B1题量未知；CI/XeLaTeX和PDF未验收。下文为旧轮次进度快照。

## 2026-11-11：用户提供2026 B卷一试原卷，11题整批实际录入（最新动态基线）

本轮以用户在当前对话上传的**2026年9月13日全国中学生数学奥林匹克竞赛（预赛）一试（B卷）**单页完整清晰图片（1080×1504像素）直接视觉核对B01—B11，按原题号独立中文LaTeX重述 **8道填空题及3道解答题，共新增11道题**。图片SHA-256：e540213a761bd7717769caed039f37ac7d013bb09e32d40a0b14caaabe235bc4，证据与逐题核对范围详见[本轮来源质检记录](../projects/national-high-school-math-league/qa/extension-2022-2026-batch11.md#2026-b-source-image)。用户图片**未上传GitHub公开仓库**，仅保存可追踪摘要，以免擅自转载原卷。特别核实B09为复数模号方程（没有共轭符号）、B11为指定整数公比q的最小长度问题，不能与2026 A11混同。此为清晰单页扫描的题面视觉核验；PDF原版、官方出处及全册最终源质检仍待后续交叉核实。

最新索引 **911题**（历史1981—2021年734、2022—2026年177），180个预设题位 **177已录／3待录**，仅剩2026 B卷加试第13—15题。2022 B1是另一个尚待确认实际题量的单卷，未计入180。2026 B12几何图仍待高分辨率终校；GitHub Actions/XeLaTeX及PDF尚无成功构建证据，不宣称最终验收。以下旧进度仅为历史快照。

## 2026-11-11：CI增加独立来源全表检查，纯试题PDF标识更正

本次修复 [GitHub Actions工作流](../.github/workflows/build.yml) 的实际遗漏：原流程只执行 `scripts/check_questions_only.py`，未执行已存在的 `scripts/check_external_sources.py`，因此2022—2026年卷别、10组备用来源URL、180个题位状态和外部来源索引未进入CI门禁。现将独立来源检查放在XeLaTeX构建前，两种校验均通过才允许继续构建。同步更正 `tex/style.tex` 中错误标示“严格解析”的页眉与PDF元数据，改成“历届纯试题”。

当前新增试题 **0题**；最新正式索引仍为 **900题**，历史734、近五年166/180、待14（仅2026 B卷一试01—11和加试13—15）。2022 B1仍未确定真实原卷题量。B卷[一试PDF目录](https://www.dimhok.com/home/wenku/file/id/5c2470a379f113b3e2f4cb940b7740c9)仍需可逐页获取的高清原题，[二试B卷扫描资料](https://m.21cnjy.com/H/26573810.shtml)仅有不完整在线预览。**GitHub Actions此前运行runner_id=0、steps=[]即失败，绝不能宣称这些新步骤已实际执行，或称XeLaTeX/PDF已通过。** 其余历史进度为快照。

## 2026-11-11：2026 B卷加试第12题入库（最新实时基线）

本轮用[2026 B卷加试几何题完整数学条件](https://www.encifanggen.com/article/h_605d9b3d38946d60)与[该卷公开原题扫描预览](https://m.21cnjy.com/H/26573810.shtml)交叉核对并新增 **2026-B12**，独立中文LaTeX重述含圆的直径、中点、弦、切线、平行线和 $RD=\sqrt{355/113}$ 证明要求，附可编辑TikZ独立结构示意。原卷中点的圆弧方位与配图仍待高清逐线终校，不能宣称几何图完全审核或B卷整卷完成。

索引 **900道**（历史734、2022—2026年166），180个预设题位 **166已录／14待录**：2026 B卷01—11及13—15。另2022 B1题量未核定，独立排除。只录数学条件无答案解析，CI/XeLaTeX未有成功记录不能称PDF通过。下文旧数字为历史快照。

## 2026-11-11：来源校验器历史批次与备选链接修复（最新动态基线）

发现原`scripts/check_external_sources.py` 会误判第17—38批实际已录题的合法来源，且现有180个题位中有57条记录使用卷级URL以外的10种有效登记备选链接。新增 [逐卷/轮次备用来源登记](../projects/national-high-school-math-league/data/external-source-aliases-2022-2026.csv) 并修复[独立来源校验脚本](../projects/national-high-school-math-league/scripts/check_external_sources.py)以精确核对原题ID、卷别、HTTPS主来源和已登记备用来源、已录与待录状态及合法批次；同时订正2024 B卷来源表中错误的partial历史摘要为15/15题面已录（不代表原图或公式终校通过）。

本轮寻找2026 B卷一试PDF，确认其[在线PDF阅读器](https://www.dimhok.com/static/libs/pdfjs-5.4.54/web/viewer.html?file=/upload/wenku/6aaad0f29f5a5.pdf)与[原文件路径](https://www.dimhok.com/upload/wenku/6aaad0f29f5a5.pdf)；但实际PDF本体尚未取得可逐页清晰核对的内容，二试B卷另有[公开PDF页面](https://m.21cnjy.com/H/26573810.shtml)，预览文字数学符号残缺，故 **本轮没有凭资料标题或OCR猜测录入新题**。全书索引仍899题（1981—2021历史734、2022—2026年165），180题位已录165、2026 B卷15题待录；2022 B1真实题量未知。下一阶段以可获取、可逐页核实的B卷原卷为优先，严格源质检及PDF构建尚未完成。

## 2026-11-11：2025 B卷一试06/07原卷高清核验，整卷15/15（最新动态基线）

依据[2025 B卷一试完整原卷图](https://cdn.zizzs.com/zixunzhan/1757900305354B%E5%8D%B7%E4%B8%80%E8%AF%95.jpg)，新增 **2025-B06**（椭圆焦点连线斜率$\frac12,2$求离心率）和 **2025-B07**（三个单位向量内积不等式与长度极值）；两题条件从原卷清晰图直接核对，不据模糊OCR猜测。本轮连同前次加试12—15共新增2025 B卷6题，使2025 B卷一试11/11、加试4/4，题面**15/15**已录。加试13复杂双圆几何原图仍需精确TikZ复刻，不宣称终校完成。

本仓库正式索引现为 **899道**（1981—2021历史734、2022—2026年165），180个预设题位已录165，仅剩 **2026 B卷15个预设题位**。2022 B1卷真实题量独立待核，绝不强定15并计入已有180。纯中文LaTeX题面，无答案解析；CI/XeLaTeX还未取得真实成功的构建记录。以下旧轮次数字均为历史快照。

## 2026-11-11：2023 B卷最后2题补齐，整卷15/15（最新动态基线）

依据[2023年全国高中数学联赛B卷一试原卷图](https://cdn.zizzs.com/zixunzhan/202310/9d4b4361-dbab-4188-a68a-eac297d23c74.png)和[公开评分图](https://www.gaokzx.com/c/202309/80446.html)，补录 **2023-B02** 双重指数方程与 **2023-B08** 七张卡片取走计数；第08题按原卷位置独立使用可编辑TikZ重绘，题目只含数学条件、不含答案解析。2023 B卷现已录15/15，仍须数学符号与图形高清终校；**已录不等于全部验收**。

全书索引 **897道**（1981—2021年734，2022—2026年163），预设180题位 **163已录／17待录**，其中2025 B卷一试06、07缺2道，2026 B卷一试加试15道尚缺。2022 B1实际题量未知，不预设为15也不计入180。GitHub Actions/XeLaTeX尚无真实成功构建，旧进度均为历史快照。

## 2026-11-11：2025 B卷加试整卷4题原卷图核验录入（本轮最新基线）

从[北京高考在线公开的2025 B卷加试原卷图像](https://cdn.gaokzx.com/zixunzhan/1757988242121_1757988246127_1.jpg)核对并独立中文LaTeX重述 **2025-B12、B13、B14、B15**，覆盖不等式两问、双圆几何证明、加法乘法集合计数及十进制删位整除性质。第13题复杂双圆图尚待独立TikZ准确重绘和几何点序终校，因此只算题面已录，不算原图高清终审。没有复制原卷图或答案解析。

当前全书正式索引 **895题**（1981—2021年734题、2022—2026年161题），已登记180个题位中 **161已录／19待录**：2023 B缺02、08；2025 B缺06、07；2026 B缺全15。2022 B1实际题量未知，不强定15且不在180预设题位内。XeLaTeX及CI无真实通过记录不得称PDF验收。下文历次旧进度仅为历史快照。

## 2026-11-11：2023 B卷第07题来源视觉核验补录（本轮最新基线）

从[2023年一试B卷原卷及公开评分图](https://www.gaokzx.com/c/202309/80446.html)核实两个共底面正四棱锥、$\angle PAQ=90^\circ$、$CM=3AM$、异面直线$PM$和$QB$夹角的完整条件，正式新增 **2023-B07**，采用独立中文LaTeX数学表述，不附答案或解析。其余2023 B卷02指数运算符及08七张卡片配图尚不能从可访问原卷逐符号确认，继续保持待核状态，不能凑数。

全书 **891道题**（历史1981—2021年734、扩充2022—2026年157），**157/180已录、23个预设题位仍缺**；另2022 B1实际题量未知不纳入180。2026 B卷整套原卷PDF与二试扫描来源已定位，但部分文件需登录下载且图形符号无法逐页核对，本轮未据OCR补造。所有数学符号/图示后续仍有严格终校项目，XeLaTeX构建尚待成功CI记录。以下旧进度属于历史快照。

## 2026-11-11：2026 A卷加试4题补录完成，整卷15/15（最新实时基线）

依据[2026年9月13日一试与加试A卷原卷图像](https://www.sohu.com/a/1075572077_121124015)，新增2026-A12、A13、A14、A15四题中文数学条件及可编辑的S形四连格TikZ图。A13几何原图尚待精确复刻，A15图形方向需要高清终校；只存试题，不存答案解析。本轮两次提交合计新增 **10题**，2026 A卷一试11/11、加试4/4。

全书索引 **890题**（历史734，近五年156），180预设题位已录156、尚缺 **24**（2023 B缺3、2025 B缺6、2026 B缺15）。2022 B1实际题数未确定，不计入180。XeLaTeX及GitHub Actions需取得真实通过记录方可宣称PDF验收；以下旧轮数字为历史快照。

## 2026-11-11：2026 A卷一试11题完整录入（最新动态基线）

本轮依据[2026年9月13日A卷一试高清原卷及评分图](https://www.sohu.com/a/1075572077_121124015)逐题核对，新增 **2026-A01、02、04、07、09、11** 六道独立中文LaTeX题干，A卷一试现11/11；未重复录入03/05/06/08/10。加试A12—15仍待正式录入及复杂几何/S型方格图核验。原卷仅作核对，未转载第三方整页或答案解析。

索引现 **886** 道（1981—2021历史734，2022—2026年152）；180个预设题位已录152，缺 **28**；2022 B1题量另待核定，不强定为15。所有题目仍需全册高清终校，XeLaTeX/CI无真实通过记录前不称PDF验收。以下数字为历史快照。

## 2026-11-11：A1 补赛卷也已补满 15/15（最新动态基线）

逐页核对2022年10月30日A1加试的公开试题及评分标准清晰图像，新增 **2022-A1-12、2022-A1-15**：第12题绝对值约束下三元乘积极值，第15题锐角三角形高、垂心及三个比例关系的几何证明。并修复旧题 **2022-A1-01 复数表达式遗漏两个平方根**的实质性错误。原卷与评分标准交叉来源：[A1卷公开试题/评分图](https://www.sohu.com/a/601402699_120164939)、[加试原卷文字层](https://zy.21cnjy.com/13703593)。第15题复杂几何配图尚待高清复核和可编辑TikZ精确复刻，不能称终校已通过。

正式索引现为 **880题**：1981—2021年734题、2022—2026年146题；180预设题位已录 **146/180**，待录 **34**。2022年B1卷真实题数未核实，不在预设180内；本阶段仍只录独立中文LaTeX试题，不录答案解析。CI在runner开始任何步骤前失败，不能声称XeLaTeX或PDF通过。以下旧基线均为历史快照。

## 2026-11-11：A2 整卷逐页核对并修复错位（最新动态基线）

本轮对照 2022-11-27 补赛 A2 卷一试与加试两页原卷图像，以及对应公开参考评分标准，新增 **2022-A2-02、05、06、11、13、15** 六个正式数学条件题位；更正 **A2-03 的“等差”错字为“无穷等比”**，并修复 **A2-14 / A2-15 题号错位**：第三道加试为四个 500 元子集覆盖问题（14），第四道为递推数列整除性问题（15）。A2 现为 15/15，但立体几何图与复杂圆几何图及所有符号仍需高清视觉终校，**仅代表独立题干已录，不代表终校通过**。直接来源：[原卷两页与评分标准](https://www.10100.com/article/26414479)。

最新正文及索引总数 **878**（1981—2021 年 734；2022—2026 年 144），2022—2026 的 180 个预设题位已录 144、剩余 **36**；2022 B1 卷题量仍未知，不强定 15。只收录独立中文 LaTeX 数学条件，无答案与解析；无 CI / XeLaTeX 通过证据前不称 PDF 构建完成。以下旧轮次题数均为历史快照。

## 第23轮A2原卷图像续录（2026-11-10，当前正式基线）

实际目视核查A2原卷图像并新增9道独立中文LaTeX题面：01、03、04、07、08、09、10、12、14。全书872题（历史734，近五年138）；180预设题位已录138、待录42。B1题量未定，XeLaTeX/CI尚无通过记录。以下为历史快照。

## 第19轮续录（2026-11-10，当前正式基线）

本轮依据A1加试公开试题及评分标准，新增2022-A1-13、2022-A1-14两道独立中文LaTeX数学条件题目；加试12、15题因原始数学符号或图示尚不清晰暂缓。当前全书863题（1981—2021年734条，2022—2026年129条），预设180题位已录129、待录51；2022 B1卷题量未定。加试第13、14题仍需高清原卷视觉终校，不宣称XeLaTeX编译通过。来源：https://zy.21cnjy.com/13703593 。

## 第18轮续录（2026-11-11，当前正式基线）

本轮实际向 main 新增 **17 道**：2022 A卷缺题 02、11—15（6道，原A卷现完整15/15）；2022 延期补赛 A1卷一试01—11（11道；加试12—15仍待核）。共计**861条独立数学条件题目记录**：历史1981—2021年734条、2022—2026年127条。近五年的**180个预设源位中127条已录，53条待录**；另有2022 B1卷题量待核，不得计入已有180位。全部新增均为中文LaTeX的数学条件独立重述，不附答案或解析。

2022 A卷已补第2题值域、第11题双曲线“好点”、加试12题几何、13题正约数和、14题整数数组合极值、15题方格染色；A1卷一试11题参考公开评分标准核对。**录入不等于高清逐字终校**：A卷12题几何图与角顺序、15题颜色数上限“104”的数字排版，A1卷03/09题绝对值、07题空间几何、11题指数下标均登记特殊质检。今后继续按可直接核实的整卷批量录入，完成后进入1981—2026全量严格质检；GitHub Actions/XeLaTeX仍需实际编译通过才能宣布PDF验收。以下第17轮及更早数字仅为历史快照。

## 第17轮整卷批量续录（2026-11-10，历史快照）

本轮通过**一试B卷公开试题及评分标准**与**加试B卷公开评分标准**交叉核实数学条件，实际新增 **2022 B卷15道**（一试01—11，加试12—15），已直接推送 `tex/questions/2022-B.tex`、主书入口和索引。最新 **全书844道**，其中1981—2021年734道、2022—2026年110道；近五年180个预设源位中 **110道已录、70道待录**，2022 B卷已录15/15。新增题均为独立中文LaTeX数学条件转述，**不等于高清原卷所有细节或配图已终校**：B12多圆点序与角序及其图像、B05共轭分母和B13差的绝对值需原卷视觉二次核查。已有1×3单位方格示意使用TikZ重绘，原卷图片不直接转载。2022 B1卷题数尚待核实，不擅自算为15道。下面各轮次数字仅为历史快照。

## 第16轮续录（2026-11-10，历史快照）

本轮新增2026 A卷一试的 **03、05、06、08、10题**，全部直接录入`tex/questions/2026-A.tex`并纳入`main-questions.tex`。当前**总题数829**（历史1981—2021年734条，加上2022—2026年95条），近五年180个预设源位中**95已录、85待录**，2022 B1卷题数尚待验证。2026 A卷为5/15；本轮采用独立中文数学条件重述，仍需逐页高清终校，尤其A05标准双曲线式和A06复数嵌套模号。原卷与公开参考材料：https://zy.21cnjy.com/26545937 。此前各轮统计保留为历史快照。

## 2026-11-10 第15轮续录：2023 B 卷两道补缺（历史快照）

本轮另补 `2023-B11`（参数区间上的存在性条件）与 `2023-B14`（绝对差总和与倒数和的不等式），均来自公开试题/评分标准的数学条件独立中文LaTeX重述。**当前824道**（1981—2021年734道、2022—2026年90道），后阶段180源位中 **90已录、90待录**；2023 B卷12/15，尚缺02、07、08。这两道公式来自网页文本识别和推导式互证，尚需原卷高清终校，不计最终质检通过；此前第14轮数字为历史快照。

## 2026-11-10 第14轮批量补录（历史快照）

本轮从已登记的可靠公开来源，补录 **2023 B卷12题**：01、03、04、05、06、09、10、12、13、15，全部为独立中文数学条件表述。**总计822道**（1981—2021年734条；2022—2026年88条），近五年预设180个源位中 **88道已录、92道待录**；2023 B卷尚缺02、07、08、11、14，B12原图待独立复绘。2022 B1卷题数暂未知，仍不计入预设180源位。全部数学公式使用LaTeX，暂不附答案解析。网页交叉核查与高清原卷视觉终校、XeLaTeX实际编译通过分别为不同状态。其余以下第13/12轮标题为历史快照。

## 2026-11-10 第13轮续录（历史快照）

当前纯试题共 **812 道**（1981—2021：734；2022—2026：78）；近五年的180个预设题号中 **78 已录，102 待录**，2022 B1 卷题数另待核实。本轮新录2025-B09、2025-B10，2025 B卷一试共9/11题。两题采用公开网页可辨认数学条件的独立LaTeX重述，但连乘分式及绝对值曲线表达式尚须原始PDF最终逐字视觉核验，状态标记为ocr_math_restatement_needs_original_visual_pass。先前第12轮数字属于历史快照。

## 2026-11-10 第12轮续录（历史快照）

本轮向主分支新增 **6道纯试题**：2024-B06、B11、2025-B04、B05、B08、B11。**全书810道**（1981—2021年734道 + 2022—2026年76道），2022—2026年已登记的180个源位中**76已录、104待录**；2024年B卷15/15、2025年B卷7/15。这里的“录入”指有独立中文数学条件表述和来源元数据，**不代表原题所有插图、数学符号已终校或PDF已编译通过**。上一轮统计中的804、70、110是历史快照，以本节最新核定计数为准。

## 2022—2026 年外部资料检索与待补全（2026-11-10）

已核验 **13 种正式联赛试卷版本**的公开来源：2022 年 A/B/A1/A2/B1，及 2023—2026 年各 A/B。
2022 年存在因延期形成的特殊卷别，需与原试题卷别独立编号；2026 年试卷已经在 2026-09-13 举行并公开了来源页面。

- **来源清单**：[data/external-sources-2022-2026.csv](../projects/national-high-school-math-league/data/external-sources-2022-2026.csv) — 13 种卷别、日期、两试检索链接、验证状态。
- **题号跟踪表**：[data/external-question-slots-2022-2026.csv](../projects/national-high-school-math-league/data/external-question-slots-2022-2026.csv) — 共180个源位，**127条已整理为数学条件等价表述，剩余53条待录**；2022 B1题数另待核实。
- **检索和质检**：[qa/research-2022-2026.md](../projects/national-high-school-math-league/qa/extension-2022-2026-batch11.md#external-originals) — 包括 2024 B卷/2025 A卷已核验的直接PDF原卷链接。
- **独立校验脚本**：[scripts/check_external_sources.py](../projects/national-high-school-math-league/scripts/check_external_sources.py)。

**目前正文录入**：2022 A卷15题、2022 A1补赛卷11题、2022 B卷15题、2023 A卷15题、2023 B卷12题、2024 A卷15题、2024 B卷15题、2025 A卷15题、2025 B卷9题、2026 A卷5题，
共 **127 道**公开题源的数学等价独立中文表述。2025 A卷一试11道、加试4道均已具备正文；
2024 B卷一试06、11题已补录；加试12—15题均有数学条件正文，第13题几何原图待复绘。题干不是官方逐字影印，
详见 [第11阶段质检记录](../projects/national-high-school-math-league/qa/extension-2022-2026-batch11.md)。

历史十批 **734** 条，加上扩充 **127** 条，**当前纯试题册共861条**。
180个源位中127条为 `math_restatement_added`，其他53条仍为 `not_transcribed`。
原有XeLaTeX构建失败问题单独跟踪，不能把LaTeX源码提交等同于PDF成功发布。

```bash
python3 scripts/check_external_sources.py
```

## 纯试题专用版（10 批录入计划，2026-11-10）

**入口：`main-questions.tex`。这套新书只包含原题和原图的重绘示意，不包含任何答案、解析或 `rssolution` 环境。** 原有的 43 道带解析文件保留在 `tex/years/`，仅作历史备份，不进入纯试题册。

| 年份 | 纯试题册题数 | 来源与进展 |
| --- | ---: | --- |
| 1981 | 11 | 7 道从已有源码转入，另新增 4 道，整年已录 |
| 1982 | 12 | 第一试选择题与综合题，整年新录 |
| 1983 | 16 | 第一试、第二试，整年新录 |
| 1984 | 17 | 第一试、第二试，整年新录 |
| 1985 | 14 | 一试选择、填空，二试综合题 |
| 1986 | 13 | 一试选择、填空，二试证明题 |
| 1987 | 12 | 一试选择、填空，二试证明题 |
| 1988 | 15 | 一试选择、填空与综合题，二试证明题 |
| 1989 | 18 | 一试选择、填空、综合题和二试证明题 |
| 1990 | 18 | 一试选择、填空、综合题和二试证明题 |
| 1991 | 18 | 一试选择、填空、综合题和二试证明题 |
| 1992 | 18 | 一试选择、填空、综合题和二试证明题 |
| 1993 | 18 | 一试选择、填空、综合题和二试证明题 |
| 1994 | 16 | 一试选择、填空和二试综合题 |
| 1995 | 16 | 一试选择、填空和二试综合题 |
| 1996 | 16 | 一试选择、填空和二试综合题 |
| 1997 | 18 | 一试选择、填空、综合题和二试证明题 |
| 1998 | 18 | 一试选择、填空、综合题和二试证明题 |
| 1999 | 18 | 一试选择、填空、综合题和二试证明题 |
| 2000 | 18 | 一试选择、填空、解答题和二试证明题 |
| 2001 | 18 | 一试选择、填空、解答题及二试证明题；本批新录 |
| 2002 | 18 | 从旧源码转入，仍须原页通检 |
| 2003 | 18 | 从旧源码转入，仍须原页通检 |
| 2004 | 18 | 一试及二试，原题扫描 S1 第66—68页；本批新录 |
| 2005 | 18 | S2 PDF 第57—60页，仅原题与原图位置说明 |
| 2006 | 18 | S2 PDF 第76—78页，一试和二试 |
| 2007 | 18 | S2 PDF 第89—92页，含图形选择题待复绘 |
| 2008 | 18 | S2 PDF 第103—106页，一试和二试 |
| 2009 | 15 | S2 PDF 第125—127页，试题末尾续第128页 |
| 2010 | 15 | S2 PDF 第141—142页，一试11题、二试4题 |
| 2011 | 15 | S2 PDF 第159—161页，一试11题、二试4题 |
| 2012 | 15 | S2 PDF 第172—174页，一试11题、二试4题 |
| 2013 | 15 | S2 PDF 第185—187页，一试11题、二试4题 |
| 2014 | 15 | S2 PDF 第196—198页，一试11题、二试4题 |
| 2015 | 15 | S2 PDF 第210—212页，一试11题、二试4题 |
| 2016 | 15 | S2 PDF 第222—224页，一试11题、二试4题 |
| 2017 | 30 | A卷15题：S2第237—239页；B卷15题：第253—255页 |
| 2018 | 30 | A卷15题：S2第262—264页；B卷15题：第275—277页 |
| 2019 | 30 | A卷15题：S2第284—285页；B卷15题：第300—302页 |
| 2020 | 30 | A卷15题：S2第310—312页；B卷15题：第328—330页 |
| 2021 | 30 | **A1卷**15题：S2第352—354页；B卷15题：第375—377页 |
| **历史十批小计** | **734** | **1981—2021年既有原卷题目位置** |
| 2022 | 41 | A卷15题、B卷15题均已录；A1延期补赛一试11题录入，加试4题仍缺；B1题数待定 |
| 2023 | 27 | A卷15道全录；B卷已录12道（缺02、07、08；加试B12原图待复绘） |
| 2024 | 30 | **A卷15/15和B卷15/15已入库**；A13、B13原图仍待复绘 |
| 2025 | 24 | A卷15题完整；B卷已录一试01—05及08—11共9题，尚缺6题 |
| 2026 | 5 | A卷一试03、05、06、08、10的独立数学条件表述已入库，其他题号待核 |
| **当前合计** | **861** | **历史734条 + 扩充127条** |

**第 1/10 批（1981—1984 年）已录入：56 道，其中新增 49 道。**
**第 2/10 批（1985—1988 年）已录入：54 道，均为新转录的试题。**
**第 3/10 批（1989—1992 年）已录入：72 道。**
**第 4/10 批（1993—1996 年）已录入：66 道。**
**第 5/10 批（1997—2000 年）已录入：72 道，保留 9 项原图和符号待终检。**
**第 6/10 批（2001—2004 年）本轮新增 36 道：2001、2004 各 18 道；2002、2003 各 18 道沿用既有记录，四年共 72 道无重复。**
**第 7/10 批（2005—2008 年）新录入 72 道：各年 18 道，15 题含未终校的图形或符号标记，仍待逐图复绘。**
**第 8/10 批（2009—2012 年）新录入 60 道：原书每年15题，未按旧年份18题强行凑数；图形与特定符号仍有16项待终校或已记录勘误。**
**第 9/10 批（2013—2016 年）新录入 60 道：四年每年15题，17项图形或符号精度标记仍待终校。**
**第 10/10 批（2017—2021 年）完成 10 套独立原卷 A/B/A1，共 150 道（2017—2021 每年30道、各卷15道）。2021年依原书为 A1卷和B卷。**
部分图形和个别原文符号被标记待二次核验，不能将全部 734 条记录表述为最终质检通过。
**注意：**从2017年起 A、B 卷存在同年份、同原题号但不同题目，已将卷别写入 ID；个别 A/B 卷题干可能重复，因此734为唯一原卷位置记录数，不宣称734种内容均不相同。
其他批次安排在 `data/question-only-batches.csv`；逐题状态在
`data/question-only-index.csv`。

**分批计划：**①1981—1984；②1985—1988；③1989—1992；
④1993—1996；⑤1997—2000；⑥2001—2004；
⑦2005—2008；⑧2009—2012；⑨2013—2016；⑩2017—2021。
S1 在 2004 年结束；S2 实际包含 2002—2021 年联赛试题，
需处理重叠年份以免重复计数。用户原有的两本PDF均不含2022年试题；已另外建立2022—2026年度公开来源检索表，题干尚待逐页完整核验。

```bash
python3 scripts/check_questions_only.py
bash scripts/build_questions_only.sh
```

生成 `build/highschool-questions.pdf`（需安装 XeLaTeX 和中文宏包）。
源码提交及结构核验与 PDF 成功编译是两个独立状态，后者仍需验证。


## 既有题解存档进度（2026-11-10）

| 年份 | 已录入题数 | 范围 |
| --- | ---: | --- |
| 1981 | 7 | 第一届联赛选择题 1–7 |
| 2002 | 18 | 一试 1–15、二试 16–18 |
| 2003 | 18 | 一试 1–15、二试 16–18（全套题目与解答） |
| **合计** | **43** | 其中 37 项数学核验、2 项来源歧义、4 项待图形复核 |

**注意：**这里的“录入”表示题干及解析已存储，未核验项不等于数学或版式上完全通过。全书其他年份尚未录入，不允许虚构进度。

## 来源

- **S1**：《1981—2004 年全国高中数学联赛历届真题全编详解》，用户上传 PDF 共 272 页。
- **S2**：上传文件名《2003—2022 年全国高中数学联赛》，用户提供的完整 PDF 共 **391 页**（此前预览只显示了前 150 页），书内实际汇编 **2002—2021 年**联赛题目。
- 2002—2004 年有重叠来源，后续按年份、试次、题号和题干内容去重。
- **原书扫描 PDF 不推送**；源码只保存经编校的题干、解答、元数据与自制排版材料。

## 质量控制

正式计数见 `data/problems.csv`，允许三种状态：

- `verified`：原题已对照扫描页、推导或答案经过核验。
- `source_ambiguity`：原文或选项存在明确歧义，已解释而非强行纠正。
- `needs_review`：题干或证明依赖未完整重绘的原图，后续复查。

特别勘误：
1. **2002-05**：选项 B、D 为相等的组合数，原书亦提到重复正确选项。
2. **2002-09**：按题解配图 **P₁ 为顶点**时共有 33 组；若 P₁ 为棱中点则为 24 组，不可删去图示前提。
3. **1981-07**：题目问“哪些结论错误”，答案为 **C 与 D**，不可误作单选。
4. **2003-12**：统计对象是二进制取值的十进制**纯小数**，非自然数；极限为 `1/18`。

更多细节与待查资料见 `qa/verification.md`。

## 文件结构

```text
main.tex                       书籍主入口
tex/style.tex                  统一版式与题/解框
tex/years/1981.tex             1981 年（7 题）
tex/years/2002.tex             2002 年（18 题）
tex/years/2003.tex             2003 年（18 题）
data/sources.csv               原书档案
data/problems.csv              题目 ID、页码、质检状态
qa/verification.md             核查证据、勘误与后续工作
scripts/check_manifest.py      索引—源码一致性校验
scripts/check_math.py          几何、组合、数论可重复精确检查
scripts/build.sh               XeLaTeX 构建
.github/workflows/build.yml    GitHub Actions 测试及 PDF 产物
```

## 编译

安装 TeX Live、XeLaTeX、latexmk、CTeX、tcolorbox、TikZ、amsmath 等必要包，可另行安装 ElegantBook：

```bash
python3 scripts/check_manifest.py
python3 scripts/check_math.py
bash scripts/build.sh
```

输出为 `build/main.pdf`。

**持续集成状态：**仓库首次 GitHub Actions 构建连续失败，运行步骤没有暴露可用日志，因此尚不能保证云端构建通过。源码提交成功与 PDF 构建验证是两回事。请在 Actions 页查看最新运行状态；不应宣称全部已编译成功。

## 严格录入规范

1. 每题保留 **原年份、原题号、试次、PDF 页序与印刷页码**；必要时说明多页或跨书差异。
2. 对照原书逐项核验公式、定义域、图示、选项、极值与等号。
3. 题干有歧义时同时保存原始条件、必要的补充条件和不同解释的结果。
4. 源代码可构建且题目/解析 ID 与索引匹配，才可声明该批交付。
5. 私有仓库内的少量教材编校内容不等于取得原出版社的公开转载授权；原书 PDF 不纳入版本控制。

模板参考：<https://github.com/ElegantLaTeX/ElegantBook>。
