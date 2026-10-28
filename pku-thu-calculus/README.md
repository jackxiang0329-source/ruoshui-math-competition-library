# 北大 × 清华高等数学与微积分题解

此专题属于独立档案仓库 `ruoshui-math-problem-archive`，不属于组卷系统仓库 `ruoshui-math-exam`。

## 现行版本（2026-10-28）

**1073 道题、1073 份解答，按 13 个知识章节编排。**
其中 80 道来自已整理的北大 2021 秋《高等数学 A》作业，其他来自北大 2017 秋《数学分析 I》、清华《高等微积分 1》部分期中及《微积分 A》部分期末整理题。以上不是历年完整覆盖量；第三方试卷的题面仍待与原卷完整逐页核验。

| 路径 | 用途 |
| --- | --- |
| `book/main.tex` | **唯一正文 TeX**：原创 TikZ 封面、13 章、逐题解答 |
| `meta/items.json` | 每道题的来源、章节、原卷核对等级、同题跨年份关联 |
| `meta/discovered_sources.json` | 已发现的官方/民间试卷与作业来源；**不等于完成转写** |
| `scripts/qa_book.py` | 原生 TeX 结构质检与 PDF 编译结果检查 |
| `scripts/discover_sources.py` | 在线来源扫描，保留已有的人工核验记录 |

### 新确认的历年资料

- **2026-10-28 清华2012级微积分A(2)期中 +24题解**：根据[第三方试卷汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第44–45页核对题面；对 F01 所印参考极限值提出反例（不同趋向路径不一致，故原二元极限不存在）。其余含双变量可微性、参数广义积分、混合导数、圆盘最值及正值函数变量分离，独立给出解答。未认证校方原卷。


- **2026-10-28 清华2011级A(2)期中样卷 +21题**：依据[民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)第42—43页截图整理多元微分、Beta 函数、高斯参数积分、振荡积分、椭圆三角形优化与圆盘 Rolle 定理。F07、F12 与前两年试题重复，只建立跨年来源关联。原 PDF 明示后用作期中样卷；校方原卷未认证。


- **2026-10-28 清华2010级微积分A(2)期中 +24 独立题解**：依据[民间试卷汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第40–41页截图，包含多元极限、偏导、空间切线、椭球法线、Fourier 系数及平方和、调和函数最大值原理。连续性、偏导存在性和可微性分别整理，题面未冒称学校认证原卷。


- **2026-10-28 清华2009级多元微积分期中 +24 个独立题解**：依据[民间试卷汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第37–38页截图，录入15填空、计算与证明各小问。包括 Fourier 奇延拓、反函数 Jacobian、切平面、可微性、椭球截距优化、严格凸性。题面和答案独立重验，未将民间汇编冒称清华官方原卷。


- **2026-10-28 北京大学2017秋《数学分析I》第1次作业 +11 道**：直接核验[王家军课程官网原始作业PDF](https://math.pku.edu.cn/teachers/wangjj/2017fall/hw01.pdf)第1页。此前已经收录 Q02，因此新增 Q01、Q03a/b、Q04、Q05a/b/c、Q06、Q07、Q08、Q09*；含函数迭代、严格误差收缩、绝对值图像和戴德金分划的加法逆元，全部独立解答。官方教师课程作业来源已确认，非误标为北大历年考试原卷。


- **2026-10-28 清华2008级多元微积分期中 +21 道**：依据[民间69页汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第35—36页，新增15填空、4计算和2证明，含 Fourier、隐函数、空间切线、极值和椭圆区域最大值原理。明确登记 F02、F03、F11、F13 与参考提示的数学差异，按截图题面重新解答；原卷未获学校认证。


- **2026-10-28 清华2006级多元微积分期中 +22 个独立题解条目**：逐页核对[民间69页汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第33—34页，分开整理二元函数极大/极小两空及连续性/可微性两问；涵盖 Jacobian、隐函数、曲面切平面、Fourier 级数和径向全局极小值。F12 修正二元 Taylor 一阶系数；Q03 补足 $C^2$ 条件。学校原始卷尚未认证。


- **2026-10-28 清华2016级微积分A(1)期末样卷 +20 道**：核对[民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第31—32页，录入14填空、4计算、2证明；F12 的 $sin x$ 旋转体题与2013级期末 F07 相同，仅登记跨年关联。加入严格 Hardy 积分不等式证明和四阶微分方程；学校原卷未认证。


- **2026-10-28 清华2013级微积分A(1)期末样卷 +21 道**：按[民间69页汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第29—30页截图录入15填空、4计算、2证明。F11 给定 $(0,0)$ 的隐微分方程实际没有 $C^1$ 实初值解，正文明确说明，不把参考答案的形式积分曲线误称经典解。资料为样卷，校方原卷未认证。


- **2026-10-28 清华2010级微积分A(1)期末样卷 +21 道**：逐题核验[69页民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)第27—28页截图，新增15填空、4计算、2证明；Bernoulli 方程补零解、非齐次方程重算特解、切线题标注原点退化。属于民间汇编中的样卷，非官方原卷认证。


- **2026-10-28 清华2009级一元微积分期末 +21 道**：逐题核对[69页民间试卷汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第25—26页截图，新增15道填空、4道计算、2道证明；包括摆线旋转体、广义积分和严格积分不等式。全部独立证明；民间汇编标题所印日期为2009.1，学校原卷未认证。


- **2026-10-28 清华2008级一元微积分期末 +21 道**：核对[69页民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第23—24页，新增14填空、5计算、2证明，全部独立推导。F14 与2006级期末F12相同，只登记来源关联，不重复计算；未与校方原始试卷核验。


- **2026-10-28 清华2006级一元微积分期末 +21 道**：从[69页民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第21—22页核对，独立解答15填空、4计算、2证明。特别标记 P01 民间题面等号不成立，按正确 Chebyshev 积分不等式校正并解释。官方原卷尚未认证。


- **2026-10-28 清华2018级 A(1) 期中 +20 道**：按[民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)第19—20页图像核对，新增14填空、4计算、2证明；F01 与已录入的2016级 F05 数学条件相同，已关联历史出处，不重复计题。全部独立求解；原始校方试卷未认证。


- **2026-10-28 清华2016级 A(1) 期中 +21 道**：来自[69页民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第17—18页（15填空、4计算、2证明），全部独立验算。对 F06 无穷小阶和 F10 间断类型按题面给出严格判断，未盲信提示答案；来源未通过学校原卷认证。


- **2026-10-28 清华2015级 A(1) 期中 +23 道**：核对[69页民间试卷汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第15—16页，其中15填空、6个计算独立小问、2证明，均提供独立推导。原校考卷未认证，逐题元数据不冒称清华官方来源。


- **2026-10-28 清华2013级微积分A(1)期中 +23 道**：依据[民间69页汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第13—14页图像逐题核对，新增15填空、5个计算小题/独立要求、3个证明题/独立要求。全部重新求解；Q03 的斜渐近线截距与汇编提示不一致，已按原函数独立计算。未认证清华官方原始试卷。


- **2026-10-28 清华2012级微积分A(1)期中 +20 道**：按[民间69页重排卷](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)第11—12页图像录入13道可独立核对的填空、4道计算及3道证明小问。**F09、F13 存在题意不唯一或汇编答案与题面冲突，暂不入册**；发现 F15 最值答案与 P01 递推单调方向有误，正文已独立纠正。未认证清华官方原始卷。


- **2026-10-28 清华2011级微积分A(1)期中 +21 道**：依据[69页民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第9—10页图像逐项核对，新增15填空、4计算、2证明，全部重新解答。民间汇编不是清华官方原卷证明，来源元数据仍标注原卷未认证。


- **2026-10-28 清华2010级 A(1) 期中 +21 道**：从[69页民间汇编](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)印刷第7—8页图像核对，按15道填空、4道计算、凸函数证明题两独立小问重述录入并独立求解；其中对数不等式证明与2008题目相同，**只关联出处、不重复计题**。未与大学官方原卷独立比对，不能当作清华官方发布版本。


- **2026-10-28 清华2008级期中 +22 道**：根据[清华《微积分A历年考试真题集（民间版）》](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf)的印刷第5—6页转述数学条件，录入15道填空、5道计算与2道证明，逐题独立解答。第5页经图像核对，第6页经PDF文字提取核对；民间重排汇编**尚未与清华官方原始考卷核实**，原PDF的提示答案不作为数学正确性依据。


- **2026-10-28 清华2007级期中 +20 道**：从[《微积分 A 历年考试真题集（民间版）》](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf) PDF 第 4—5 页核对原题，补充求导、参数曲线、Taylor 公式、隐函数与证明题。来源为民间版重排，**与2007年清华原始考卷一致性尚未独立认证**；部分与旧题相同的填空未再重复计数。


- **2026-10-28 清华2006级期中 +19 道**：[清华《微积分 A 历年考试真题集（民间版）》](https://www.zhuzhugst.com/lib/exe/fetch.php?media=%E6%B8%85%E5%8D%8E%E5%A4%A7%E5%AD%A6%E5%BE%AE%E7%A7%AF%E5%88%86a%E5%8E%86%E5%B9%B4%E8%80%83%E8%AF%95%E7%9C%9F%E9%A2%98%E9%9B%86_%E6%B0%91%E9%97%B4%E7%89%88_.pdf) 的 PDF 第 2—3 页，录入独立题目与有独立要求的小问（极限、反函数、参数曲线、凸性、Rolle 推广），全部重新求解。**仅核对民间汇编的版面，不宣称与2006年清华原始考卷逐页一致。**


- **2026-10-28 清华2020 A2 +13 道**：从[2020 年 6 月 8 日微积分 A(2) 两页试卷第三方镜像](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%882%EF%BC%89/%E5%BE%AEA2%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2020%E5%BE%AE%E7%A7%AF%E5%88%86A%282%29%E6%9C%9F%E6%9C%AB%E8%AF%95%E5%8D%B7%20%20%20%E9%A2%98%E7%9B%AE.pdf) 核对题面独立求解，含隐函数组、球积分、Green 理论、Fourier/Laplace 和 Bessel 证明。原卷明确存在不同卷型，本次仅取当前卷型；第7、9题需进一步核对条件暂不计入。来源并非清华官网镜像。


- **2026-10-28 北大官网补漏 28 道**：来自 [2017 秋《数学分析 I》教师官网] (https://math.pku.edu.cn/teachers/wangjj/2017fall/) 发布的 3、4、6、7、9、10 次作业 PDF。对照每份官方原页核验、排除已录入原题，并给出独立论证；保留单一 TeX，不再拆分文件。


- **2026-10-28 第四批 +4 道**：从清华 2021 [微积分 A1 期中试题分析 PDF](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%881%EF%BC%89/%E5%BE%AEA1%E6%9C%9F%E4%B8%AD%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%881%EF%BC%892021%E6%9C%9F%E4%B8%AD%E8%AF%95%E9%A2%98%E5%88%86%E6%9E%90.pdf) 增补 Q16、Q17 各两小问，含调和数列、交错级数、可导函数求和极限和有限乘积极限，并修正此前录入的高阶导数题所在页码。PDF 仍为第三方镜像而非已认证的校方原卷。


- **2026-10-28 第三批 +13 道**：从清华 [2021 微积分 A1 期中试题分析 PDF](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%881%EF%BC%89/%E5%BE%AEA1%E6%9C%9F%E4%B8%AD%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%881%EF%BC%892021%E6%9C%9F%E4%B8%AD%E8%AF%95%E9%A2%98%E5%88%86%E6%9E%90.pdf) 逐页提取 12 道，并从北大 [2017 数学分析 I 第 12 次官方作业 PDF](https://math.pku.edu.cn/teachers/wangjj/2017fall/hw12.pdf) 补录一道三角方程根数题。清华资料是第三方镜像且正式考试出处未独立认证；北大作业来自校方官网。旧题中即使来源编号不同也不重复录入。


- **2026-10-28 新增 13 道**：北大 2025 年《高等数学上 A》[期末第三方整理题面](https://kmath.cn/math/papername.aspx?paperid=1739)；重点补全多元函数可微性、局部极值反例、空间距离与二阶导数全局界的独立严格证明。**未核对北大官方试卷，标记为第三方文字转录**。


- **2026-10-28 新增 25 道**：清华《微积分 A(2)》[7 页期中 A 卷参考解答，2019 及以前资料目录](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%882%EF%BC%89/%E5%BE%AEA2%E6%9C%9F%E4%B8%AD%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2019%E5%8F%8A%E4%BB%A5%E5%89%8D/%E7%BB%83%E4%B9%A0%E5%8F%82%E8%80%83%E8%A7%A3%E7%AD%94.pdf)，逐页核对题面并独立重解 15 填空、4 计算（部分明确分问）、2 证明，合计 25 个独立数学目标。**试卷具体年份、清华官网原始发布身份尚未认证**，不得当作 2019 正式试卷。


- **2026-10-28 本轮第三批 +20 道**：清华 A(2) [两页期末样卷，第三方镜像](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%882%EF%BC%89/%E5%BE%AEA2%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2019%E5%8F%8A%E4%BB%A5%E5%89%8D/2014%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%882%EF%BC%89%E6%9C%9F%E6%9C%AB%E6%A0%B7%E5%8D%B72p.pdf)，按实际上可见的 14 个填空、4 个计算和 2 道证明录入。原卷题头写“15 空”但只印出编号 1—14，未虚增第 15 题；已逐页比对题面。文件名带 2014，不视为校方官网正式原卷。


- **2026-10-28 本轮第二批 +20 道**：清华《微积分 A》[期末样题参考解答五页 PDF](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%881%EF%BC%89/%E5%BE%AEA1%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2019%E5%8F%8A%E4%BB%A5%E5%89%8D/2013%E5%BE%AEA1%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98%E8%A7%A3%E7%AD%94.pdf)，对照页图核对，录入 15 道填空、3 道计算、2 道证明。原题一条切线横截距条件在原点退化且语义不明，暂未收录。更正了强迫方程 $y''+2y'+y=(3x+2)e^{-x}$ 的参考解答系数错误，正文提供独立验算。第三方镜像不等于清华官方原卷。


- **2026-10-28 新增 +20 道**：2023 年清华《微积分 A(2)》[三页期末试题重整理 PDF](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%882%EF%BC%89/%E5%BE%AEA2%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2023%E5%BE%AE%E7%A7%AF%E5%88%86A2%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98.pdf)，逐页核验并独立求解。与现有试题重复的题、原文印刷不能确定的小问未强行重复入库；来源为非官方重整理镜像，不能当作已验证的清华官网原卷。


- **本轮第四批 +20 道**：2020 秋清华电子系《微积分 A(1)》[期中 A 卷试题与参考解答 PDF 第三方镜像](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%881%EF%BC%89/%E5%BE%AEA1%E6%9C%9F%E4%B8%AD%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2020%E5%BE%AEA1%E6%9C%9F%E4%B8%AD%E6%A0%B7%E5%8D%B7.pdf)，逐页核对 13 填空和 7 解答题、分别独立推导。特别对第 7 大题进行了**原始条件纠错**：$x_0=k\\pi>0$ 时正弦迭代 $nx_n^2$ 的极限应是 $0$ 而非参考答案的 $3$；正文提供分情况严谨结果。链接为第三方镜像，未认证清华官方发布。


- **本轮第三批 +28 道**：清华 2022 年《微积分 A(2)》[四页期末格式试卷第三方镜像](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%882%EF%BC%89/%E5%BE%AEA2%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2022%E5%BE%AE%E7%A7%AF%E5%88%86A2%E6%9C%9F%E6%9C%AB%E7%9C%9F%E9%A2%98.pdf)，按 15 填空、10 选择、3 大题全部重述并独立求解。逐页核对题面，但第三方镜像不等于校方发布原卷；因此本批标记“页面已核验，官方来源未认证”。


- **2026-10-28 第二批 +17 道**：北大 2022 数学分析实验班[期中回忆版](https://kmath.cn/math/papername.aspx?paperid=522) 中按原文可确定条件的 13 道、北大 2017 [官方作业 10](https://math.pku.edu.cn/teachers/wangjj/2017fall/hw10.pdf) 与 [官方作业 11](https://math.pku.edu.cn/teachers/wangjj/2017fall/hw11.pdf) 补录 3 道，以及[清华 2021—2022 微积分期末转录](https://kmath.cn/m/papername.aspx?name=&paperid=385) 缺漏一道。回忆页只列函数式的个别条目增加了显式研究目标，已在正文标为编辑性扩展。


- **2026-10-28 本轮第一批：+21 道清华《微积分 A1》期中考试样题。**两页 [PDF 样题](https://wx.lesnow.top/resources/sharing-project/%E5%BE%AE%E7%A7%AF%E5%88%86A%EF%BC%881%EF%BC%89/%E5%BE%AEA1%E6%9C%9F%E4%B8%AD%E7%9C%9F%E9%A2%98%E3%80%81%E4%B9%A0%E9%A2%98/2019%E5%8F%8A%E4%BB%A5%E5%89%8D/2019%E5%B9%B4%E6%9C%9F%E4%B8%AD%E8%80%83%E8%AF%95%E6%A0%B7%E9%A2%98.pdf) 的所有 15 个填空、4 个计算、2 个证明题均在页图上核验条件，独立求解；原站为第三方镜像，**样题不当作正式考试试卷，不宣称学校官方发布已核实**。


- **本轮第四批 +21 道**：清华 2025 年《微积分 A(2)》[第三方整理试题](https://kmath.cn/math/papername.aspx?paperid=1763)，主攻多元/向量分析、曲面积分和级数，独立求解各题及有独立数学任务的小问；暂未对照清华原始官方试卷。极坐标、Green/Gauss 定理、Fourier–Parseval 等相关答案提供推导而非单列数值。


- **本轮第三批 +15 道**：北大 2025—2026 学年高数 A（第一学期）[第三方转录题面](https://kmath.cn/m/Papername.aspx?paperid=2258)，按独立小问组织，重点补多元函数、空间向量、偏微分约束、二阶消去极限和积分中值点。部分未有充分条件可核对的难题暂不入库；所有条目有独立证明且不冒充官方原卷。


- **本轮第二批 +15 道**：北大 2024—2025 高等数学 A(下) [期末网友整理题面](https://kmath.cn/math/papername.aspx?paperid=2161)，其中将多小问按独立数学目标拆分，重点补级数和反常积分，并独立证明 Fourier–Parseval 求和与高斯积分。所有题均标记第三方文字转录，未冒称已获北大官方原卷。


- **本轮第一批 +23 道**：清华 2022 学期微积分[第三方转录题目](https://kmath.cn/math/papername.aspx?paperid=320)，含单选、填空、解答及多元/级数题。仅核对第三方题面，保留原始来源与独立解答；疑似损坏的最后一道证明题暂不计入。


- **2026-10-28 本轮批量增补 45 道题**，来自公开的清华微积分 A(1) 第三方题面整理：2021—2022 学年期末 [16 道](https://kmath.cn/m/papername.aspx?name=&paperid=385)、2024—2025 学年期末 [13 道](https://kmath.cn/math/papername.aspx?paperid=1398)、源站 2025 年发布的其他期末整理 [16 道](https://kmath.cn/math/papername.aspx?paperid=2216)。全部为数学条件必要中文重述与独立解答，收录于唯一 `book/main.tex`；各记录已标注 **仅核对第三方文字转录，尚未与清华官方原卷逐页比对**。相同数学条件不重复入册，来源不等于清华官方发布。


- 2026-10-28 批量第 2 次新增 **10 道**：北大 2017 秋作业 08 经典证明题，以及北大 2021 秋高数 A 期末教师公开[参考答案](https://math.pku.edu.cn/teachers/wangjj/2021fall/index.html)中经题面核对的 9 道题。第 1/2/3/4 页对应题型均逐条在元数据中标记原 URL；参考答案并不等于原始考试卷。


- **本轮批量录入 11 题**：北大 2017 秋作业 07 不动点问题，以及北大 2021 秋《高等数学 A》期中试题教师参考答案图片中 10 道不同题。课程[教师主页](https://math.pku.edu.cn/teachers/wangjj/2021fall/index.html)。解答均重新独立编写，教师图片仅用于核对题意；不冒称原卷已全量扫描。


- 本轮按官方 PDF 页面新增两道独立题解：2017 秋[作业 03·Q05 嵌套平方根极限](https://math.pku.edu.cn/teachers/wangjj/2017fall/hw03.pdf)（编号 `PKUTHU-0208`），以及[作业 06·Q03 连续单射的单调性](https://math.pku.edu.cn/teachers/wangjj/2017fall/hw06.pdf)（编号 `PKUTHU-0209`）。其余重复题不重复计数。

- 北大 2017 秋官方《数学分析 I》作业：<https://math.pku.edu.cn/teachers/wangjj/2017fall/index.html>。2017 年作业 1、3、11 与已有题目匹配的 **18 处同题来源** 已关联到 `meta/items.json`，不重复计题。
- 北大 2018 秋《数学分析 I》第一次期中试卷：在公开的 `lib-pku/libpku` 学生资料仓库中**定位到原卷 PDF 和三页参考解答**（Git blob SHA、准确文件路径在 `meta/discovered_sources.json`）。原题文字与公式尚待逐式核对，当前 **0 道**据此计入正文。
- 北大 2010、2011 秋《数学分析 I》期末原卷：已定位到该民间仓库中的文件，暂只入来源索引。
- 北大 2020 秋周珍楠教授《高等数学 A（1）》官方[作业及答案索引](https://faculty.bicmr.pku.edu.cn/~zhennan/teaching/MA20/hw.html)已核验：**HW 1–12 共 12 套作业，及 12 份配套参考答案（共 24 个 PDF 链接）**。逐套 PDF 具体内容因远端访问限制尚未核验，先收录至 `meta/discovered_sources.json` 的单一来源条目 `PKU-ADV-MATH-A-2020-FALL.homeworks`，**0 道由此新增到正文计数**，不虚报完成转写。PDF 链接指向教师网站，不镜像原件。
- 北大 2018、2019 秋《数学分析 I》教师课程主页可访问，但作业与考试子页暂未逐卷核验；北大 2020 课程的 Exams 子页也未据此计入习题。
- 清华历年考试来源：<https://github.com/mathsdream/THU-math-source>；课程作业来源：<https://github.com/PKUanonym/REKCARC-TSC-UHT>。待转写来源不计入 1073 道题。

### 北大 2020 秋作业新来源的整理规则

- 官方作业索引列出 **HW 1–12**，每次均有作业 PDF 和同号 `Solution_HW*.pdf`。网址与核验状态集中保存在 `meta/discovered_sources.json`，不新建 24 份文件。
- 课程涵盖数列/函数极限、连续性、导数与微分、中值定理、泰勒展开、不定积分、定积分；**这是课程范围，不代表逐份作业内容已审阅**。
- 待源 PDF 可读取并核对后，只将合法的数学条件重述、独立校验的推导加入唯一 `book/main.tex`；跨年份同题只增加出处关联，不重复计题。题册末附可点击的完整来源索引。

### 编译和验收

GitHub Actions 使用 `.github/workflows/pku-thu-calculus-build.yml` 直接对唯一的 `book/main.tex` 运行两轮 XeLaTeX，并上传 PDF artifact；云端构建是否成功须查看具体 Actions 运行结果，不能仅凭源码提交声称通过。

```bash
python3 pku-thu-calculus/scripts/qa_book.py --source-only
cd pku-thu-calculus/book
mkdir -p ../output
xelatex -halt-on-error -interaction=nonstopmode -no-shell-escape -output-directory=../output main.tex
xelatex -halt-on-error -interaction=nonstopmode -no-shell-escape -output-directory=../output main.tex
cd ../../
python3 pku-thu-calculus/scripts/qa_book.py
```

原始资料的权利仍归各权利人所有。仓库只保存数学条件的必要重述、独立解答及可追溯的来源元数据，不批量镜像外部原卷，也不使用两校官方标志。

旧版 `sources.csv`、`additional_sources.json` 已合并进唯一来源索引 `meta/discovered_sources.json`；历史文件可通过 Git 查看，不再并行维护。
