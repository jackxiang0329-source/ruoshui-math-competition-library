# 蔡燧林《高等数学竞赛培训教程（第2版）》 · ElegantBook

## 正式章节合稿（2026-11-25）

107份录入分片归并为13份正式章节正文与补证文件。原文件名、Git blob 标识及顺序保留于 `% SOURCE-PART`，路径映射见 `PROGRESS.json`。后续直接维护对应章节。原始分片见 [整理前固定快照](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/tree/9d16ff4eaa76fe30f4c2ea0ea72f91e0f87b0d04/books/cai-suilin-training-2ed/)。本轮只重整源码布局，不改变731个既有题号及其审核状态，原缺录条目仍待补录。


## 当前状态（2026-11-24，第19轮数学复核后）

当前收录八章：例题分别为40、53、51、43、34、27、61、51道，习题分别为43、42、43、46、24、51、63、59道；合计360道例题与371道习题，共731道。第二章仍有28道习题、第三章仍有22道习题及3道例题未录入，待原扫描复核。 已有731道独立数学复核记录，修订补证135道，题号去重覆盖率100%。尚未取得本轮原扫描，整书编译与逐页视觉验收仍待确认。

[末轮数学复核报告](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-24-final-51-mathematical-review.md) · [全书结构终审报告](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-24-structural-final-audit.md)

以下为历史批次记录，旧累计数量仅代表当时进度，不是当前总数。


> **2026-11-24 八处双书数学补证索引：** 第五章练习19、24及第六章6.1例10的三处数学加强已推送到正式章节，补全退化点、腰圆半径及矩形域显式分离公式。累计保持233例＋171练＝404原书题号，不新增原题。 [本轮独立QC](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-24-8-existing-math-certificates.md)。原书扫描此轮未重读，XeLaTeX及完整逐页终审仍未取得成功证据。

- 源PDF 389物理页，继续使用已有ElegantBook模板。
- 第一章40例＋43练；第二章52例＋42练；第三章51例＋43练。
- **第四章常微分方程**：4.1节例1–15（15例），4.2节例1–15、18–19（17例），4.3节例1–5、7–9（8例），合计**40例**；第四章**习题1–19共19道**已录题面及独立解析。
- **累计183例＋147练＝330条书内题号记录。** 本轮新增17例＋19练＝36条。
- 已核数学边界：4.3例8是二阶线性齐次方程，使用最大值原理；章末习题5在$k=0$时并非“唯一周期解”；4.2例16、17以及4.3例6仍存在源题条件和结论疑点，不计作已完成题目。
- **整页全部原文、配图及数学排版终审完成0页**，GitHub Actions XeLaTeX未确认成功。
- [进度文件](PROGRESS.json) · [十批规划](../PLAN_10_BATCHES.md) · [本轮质检](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-next-77.md)。


## 2026-11-23 第一章全部43个习题号补齐独立解析

新增独立解析或条件反例说明43份，对应此前已录的第一章原题1–43：
[第1–20题LaTeX详解](chapters/chapter-01.tex) ·
[第21–43题LaTeX详解](chapters/chapter-01.tex) ·
[数学质检与待核清单](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-59-worked-solutions.md)。

其中第37题第（2）问按现存题面有反例、第40题在n=1时有定义域矛盾、第42题须明确嵌套极限的存在性约定，均已明确标注，**不能当作已严格证明的原结论**。
本批43份详细解析**不增加教材原题条数**，全书仍为330条；整页终审及完整XeLaTeX编译仍未通过。

### 数学复核续轮：导数与常微分方程

已修复第二章例13分式系数错误导致的通项高阶导数错误，
补齐第四章例8在全部实值参数分支上的显式C²解并严格讨论转折点及零解，
修正第四章习题19的分母禁用条件为3C≠x³。
新增[GitHub源码静态回归测试](../../tools/check_math_book_sources.py)
及[本批质检报告](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-followup-ode-derivative-regressions.md)。
题号总数仍为330，原始扫描不可重读，完整数学终审和XeLaTeX成功编译均未确认。

### 2026-11-23 进一步数学质检

已补齐第四章例2在负半轴及x=0的全体C¹解支、例3零点处唯一全局C¹解的证明，完善第二章2.2例9高阶导数判别拐点的Peano展开与曲率符号变化。已读取核对本书全部53个章节tex，183例题标记均对应解析标记、且main.tex全部链接。原书题号累计330未增加。
[本轮完整QC报告](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-112-chapters-5-analytic-repairs.md)。

### 2026-11-23 高密度数学补证追加

直接提交两份可编译进本书主文件的原生LaTeX附录：[15则推导](chapters/proof-supplements.tex)、[6则推导](chapters/proof-supplements.tex)，共**21份已有原题的严格补证**。
覆盖高阶导数、极限定义域、反例、积分求积余项、条件收敛、积分核、连续函数零点、周期解、奇点处C²拼接与Green函数等。
已保留第一章习题37(2)、40(n=1)及42的题设疑点，待原PDF恢复后校勘；累计仍为183例＋147练＝330原题号。
[本轮40份双书补证总质检](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-40-deep-proofs.md)。源扫描未恢复、全文终审和XeLaTeX成功编译尚未确认。

### 2026-11-23 晚间进一步严格推进

新增[第二章§2.2已有20例独立严格推导](chapters/proof-supplements.tex)，覆盖例13—31及33，着重高阶中值、严格凸函数、根个数、反正切估计、最优参数、导数余项等。累计41份独立证明补充、56个main.tex所引用的章节tex文件，原书不同题号仍为**183例＋147练＝330个**。本轮未获取两书原始扫描的新页，补证与题号核对不代表源页文字终审或XeLaTeX构建成功。
[双书本轮QC详单](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-topic2-additional-40-proofs.md)。

### 2026-11-23：原扫描恢复，严格新增25个原题

用户上传完整389页原PDF并通过SHA-256旧索引一致性核对。第五章新增5.1原例1—18及5.2原例1—3共21例，另外恢复旧缺口：**第二章2.2原例3、第四章4.2原例16、17及4.3原例6**共4例；合计新增25例及独立LaTeX解析，新建8个原题章节并接入main.tex。累计**208例＋147练＝355个原书不同题号**，历史41份补证不重复计数。

原书的4.2例16（全局反函数矛盾）、4.2例17（C1跨u=1矛盾）、4.3例6（实际有2条2π周期解，源书称唯一）均保留原题并给出严格数学质检，不能将错误结论无说明地照抄。

[本轮完整扫描、57题新录及5个历史缺口的QC报告](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-source-restored-original-examples-and-gap-repair.md)。全书整页终审和XeLaTeX成功编译尚待完成。

### 2026-11-23 第五章5.2例4—14严格继续（新增11例）

本轮从真实PDF物理页197—209新录[5.2原例4—8](chapters/chapter-05.tex)及[5.2原例9—14](chapters/chapter-05.tex)，各自附独立推导；main.tex已按原书顺序接入。第5.2节原例1—14目前已连续录入。全书累计**219例＋147练＝366条不同原书题号**；既有41条补充证明不重复计算。

特别核正原例11(4)的作者印刷坐标误差：错误顶点(-3,1,2)是中间坐标，真正原坐标顶点应为**(-2,-4,2)**，原二次式的梯度在那里恰为零。
[本轮扫描、公式、结构质检与勘误报告](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-continue-topic4-chapter5-source-grounded.md)。尚不宣称XeLaTeX已成功编译或全书页已完整终审。

### 2026-11-23：第五章原例15与全部24道原书习题

直接根据扫描原PDF物理页209—214新增[过九点二次曲面例15](chapters/chapter-05.tex)和[第五章练习1—12](chapters/chapter-05.tex)、[13—18](chapters/chapter-05.tex)、[19—24](chapters/chapter-05.tex)。共新增25个原题号，每道均有独立严谨LaTeX解析，四份章节全部接入main.tex。累计**220例＋171练＝391个不同原书题号**，此前41份旧例补证不重复计数。

重要原书印刷答案勘误：第17题印刷旋转方程不含原母线上点(1,0,1)，正确为xy+yz+zx−x−y−z+1=0；第22题印刷错误地排除y+z=1的点，恰好误删原准线，其精确线并集排除条件应是非零y+z=0生成方向。新LaTeX均保留原题并附反例。
[本轮51题详细QC与印刷版勘误记录](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/f0f661b0d7ecb53492cca3ba05c345772e1ad017/books/QC_2026-11-23-new-51-source-problems-topic5-and-cai-chapter5-exercises.md)。XeLaTeX成功编译尚待验证。
