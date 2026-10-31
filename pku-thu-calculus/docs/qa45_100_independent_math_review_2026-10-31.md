# QA45 · 第三遍独立数学质检：100个此前未复核题槽

**2026-10-31 · 清华／北大微积分／高等数学**

本轮从QA44最新`main`接续，历史QA10—QA44共**1706条复核记录／1695个唯一题槽**（历史重复11条）。本批独立复算100个全新唯一题槽（专题50、试卷50），历史ID冲突0；前2轮每轮专题5、试卷5，其余10轮每轮专题4、试卷4。累计**1795/3031（59.22%）**，尚有**1236**题槽待第三遍独立数学验算。

每题已读取原生LaTeX题面、对应归档解答、定义域与条件，并记录独立数学推导。本批100项数学结论与归档解答相符，**未发现需修改原TeX的新数学错误**。特别核验了反常积分端点、非线性微分方程的平衡解、隐函数正则性、切线法向叉积、Fourier跳点、级数边界及Taylor余项。

## 实际执行的结构一致性检查

本次通过代码执行断言，而非只扫描文本或宣称数学证明：四份TeX分别包含**808/692/1273/258**组题答，合计3031；检查100题的原生题面与归档答案在当前源码中确实存在，核对各自Git blob SHA、每题轮次、50/50均衡分布、QA10—QA44历史ID去重及100条独立推导记录。全部结构断言通过。结构检查不替代数学推导，也不证明学校来源真实。对应可重复运行的Python守卫脚本已归档，但**本批并未单独执行该Python文件**。

## 来源、同文及构建验收边界

本批**学校原始PDF实际打开0页**，因此100题来源全部标记`needs-review`，不能当作已认证的清北原题。发现**60个题槽有跨来源归一化同文候选**，**8个题槽标题提示样卷、原创或第三方等来源类型需核证**；同文候选未经过人工语义去重，不能当作独立原题数。无前题上下文依赖的本批题面。**没有整书XeLaTeX/PDF成功编译的可核验凭据**，CI状态需另外查询。

## 原生LaTeX Git blob SHA

| 文件 | 题答对 | 当前Git blob SHA |
|---|---:|---|
| `book/01-topics-foundations.tex` | 808 | `0da52b9560510b01f81976b51374838a85fe46de` |
| `book/02-topics-advanced.tex` | 692 | `4913fbbfe34031706234a9960169abce655c1473` |
| `book/03-exams-historical.tex` | 1273 | `baebce0d9145efb4dc14baeb44073fc2c254c659` |
| `book/04-exams-current.tex` | 258 | `4901ebc6ff2201418b69d94587a04bcec46b7851` |

完整原文：[100题题答快照](../meta/qa45_100_full_question_answer_snapshot_2026-10-31.json)；结构化结果：[JSON台账](../meta/qa45_100_strict_math_checks_2026-10-31.json)；[QA45数学与快照合包](../meta/qa45_100_math_review_bundle_2026-10-31.json)。

## 100题逐题独立复算

### 原第1轮

**T0125 · 专题 · `01-topics-foundations.tex`**：对1≤k≤n，分母满足n²+π≤n²+kπ≤n²+nπ，故n²/(n²+nπ)≤n∑_{k=1}^n1/(n²+kπ)≤n²/(n²+π)，两端都趋1，极限1。

**T0093 · 专题 · `01-topics-foundations.tex`**：每项n/[(n+k)(n+2k)]=(1/n)/[(1+k/n)(1+2k/n)]，连续函数Riemann和趋∫₀¹[(1+t)(1+2t)]^−1dt；部分分式为2/(1+2t)−1/(1+t)，积分ln3−ln2=ln(3/2)。

**T0112 · 专题 · `01-topics-foundations.tex`**：x>0时π/2−arctanx=arctan(1/x)>0且∼1/x，取对数为[−lnx+o(1)]/x→0，原幂极限e⁰=1。

**T0098 · 专题 · `01-topics-foundations.tex`**：x→∞，x²ln(1+1/x)=x−1/2+O(1/x)，故ln[e^x/(1+1/x)^(x²)]=1/2+O(1/x)，极限√e，底数始终正。

**T0066 · 专题 · `01-topics-foundations.tex`**：a_n=n³/n!>0且a_(n+1)/a_n=(n+1)²/n³→0。取N使n≥N时比值≤1/2，则a_n≤a_N2^(−(n−N))→0，直接满足ε定义。

**E0101 · 试卷 · `03-exams-historical.tex`**：y=0为解。非零解令z=1/y，y'=y+y²给z'=−(y+y²)/y²=−z−1，解z=Ce^(−x)−1，所以y=1/(Ce^(−x)−1)，在分母非零连通区间成立；C=0给y=−1，零解单列，唯一性保证非零解不能穿越0。

**E0095 · 试卷 · `03-exams-historical.tex`**：x→0+有ln(1+x)∼x，积分核∼x^(1−p)，可积充要p<2；x→∞有ln(1+x)∼lnx，积分(lnx)/x^p可积充要p>1，故1<p<2，端点均发散。

**E0099 · 试卷 · `03-exams-historical.tex`**：a_n=√(n!)/n^(n/2)，相邻比值=(n/(n+1))^(n/2)→e^(−1/2)<1，正项比值判别给收敛。

**E0026 · 试卷 · `03-exams-historical.tex`**：n足够大时sin(1/n)>0，ln[(sin(1/n))^(1/n)]=[−lnn+ln(nsin(1/n))]/n；nsin(1/n)→1，分子第二项趋0，lnn/n→0，极限1。

**E0047 · 试卷 · `03-exams-historical.tex`**：线段参数(x,y)=(1−t,t)，t∈[0,1]，ds=√2dt，x+y=1，第一型线积分∫₀¹√2dt=√2。

### 原第2轮

**T0236 · 专题 · `01-topics-foundations.tex`**：题设使L(x)=ln(1+f(x)/sinx)满足L(x)/(e^x−1)→1，故L(x)=x+o(x)，1+f/sinx=e^L，f/sinx=e^(x+o(x))−1=x+o(x)，乘sinx∼x得f/x²→1；对数定义保证底数正。

**T0220 · 专题 · `01-topics-foundations.tex`**：设c=ln3，e^(c/(n−1))−e^(c/n)=ce^(cξ_n)[1/(n−1)−1/n]，ξ_n介于1/n与1/(n−1)，乘n²得到ce^(cξ_n)n/(n−1)→ln3。

**T0219 · 专题 · `01-topics-foundations.tex`**：x接近0时根号与ln(1+x²)有定义，有理化得(sinx−x)/{ln(1+x²)[√(1+sinx)+√(1+x)]}；分子=−x³/6+O(x⁵)，分母∼2x²，极限0。

**T0240 · 专题 · `01-topics-foundations.tex`**：x→+∞且y→0，x>1时底数1−1/x>0；幂的对数=[x/(x+y)]·[xln(1−1/x)]，两因子分别趋1与−1，极限e^(−1)。

**T0216 · 专题 · `01-topics-foundations.tex`**：e^u在u∈[1/(x+1),1/x]上均值定理得e^(1/x)−e^(1/(x+1))=e^ξ/[x(x+1)]，乘x²得e^ξ x/(x+1)→1。

**E0183 · 试卷 · `03-exams-historical.tex`**：根值法系数1/[n(n+1)]的n次根趋1，R=1；x=±1时绝对项1/[n(n+1)]可望远镜求和，故绝对收敛区间[-1,1]，|x|>1项不趋零。

**E0187 · 试卷 · `03-exams-historical.tex`**：连续函数3^t的右端点Riemann和(1/n)Σ3^(k/n)→∫₀¹3^tdt=[3^t/ln3]₀¹=2/ln3。

**E0242 · 试卷 · `03-exams-historical.tex`**：x²+2xy+y²=(x+y)²≤(1²+1²)(x²+y²)=2，取x=y=±1/√2等号，最大2，旧印刷参考值1与可行点矛盾。

**E0218 · 试卷 · `03-exams-historical.tex`**：x>0，令u=arcsin√[x/(1+x)]，可由sin u=√[x/(1+x)]求得u'=1/[2√x(1+x)]。分部积分∫u dx=(1+x)u−∫(1+x)u'dx=(1+x)u−√x+C；导数回代为u。

**E0153 · 试卷 · `03-exams-historical.tex`**：h=1/n→0+，原差商=[f(a−h)−f(a)]/h−[f(a+h)−f(a)]/h，两项由f'(a)存在分别趋−f'(a)和f'(a)，极限−2f'(a)。

### 原第3轮

**T0349 · 专题 · `01-topics-foundations.tex`**：参数曲线dx/dt=1+cost，dy/dt=1+sint；在1+cost≠0时dy/dx=(1+sint)/(1+cost)，所以dy=[(1+sint)/(1+cost)]dx；不在竖直参数点强行除零。

**T0307 · 专题 · `01-topics-foundations.tex`**：d[xln(1+x²)]/dx=ln(1+x²)+2x²/(1+x²)，在x=1为ln2+1，故dy=(1+ln2)dx。

**T0332 · 专题 · `01-topics-foundations.tex`**：隐式求导e^(x+y)(1+y')−siny·y'=0，整理[e^(x+y)−siny]y'=−e^(x+y)，即y'=e^(x+y)/(siny−e^(x+y))；分母为0时F_x=e^(x+y)>0使有限可微分支不可能。

**T0299 · 专题 · `01-topics-foundations.tex`**：在cosx≠0且f'(tanx)≠0的局部可逆区间，dy/dx=f'(tanx)sec²x，逆导数dx/dy=cos²x/f'(tanx)，符号与倒数条件明确。

**E0309 · 试卷 · `03-exams-historical.tex`**：向量场(P,Q,R)=(x,e^y,xyz)，curl=(R_y−Q_z,P_z−R_x,Q_x−P_y)=(xz−0,0−yz,0−0)=(xz,−yz,0)。

**E0313 · 试卷 · `03-exams-historical.tex`**：抛物面交于r²=1，柱坐标区域0≤r≤1、r²≤z≤2−r²，体积分2π∫₀¹r³(2−2r²)dr=4π(1/4−1/6)=π/3。

**E0310 · 试卷 · `03-exams-historical.tex`**：三阶常系数齐次ODE若有xe^x解，特征根1重数至少2；有e^(−x)解，根−1至少1；三阶正好用尽，基本解e^x、xe^x、e^(−x)，通解(C1+C2x)e^x+C3e^(−x)。

**E0290 · 试卷 · `03-exams-historical.tex`**：对r²=x²+y²>0，有|x³+y³|≤|x|³+|y|³≤(|x|+|y|)r²，故|f|≤|x|+|y|→0=f(0,0)，原点连续。

### 原第4轮

**T0473 · 专题 · `01-topics-foundations.tex`**：置h=x−1，有限等比恒等式1/(1+h)=Σ_{k=0}^n(−h)^k+(−h)^(n+1)/(1+h)，余项O(h^(n+1))=o(h^n)，得n阶Peano展开，x近1且x≠0。

**T0407 · 专题 · `01-topics-foundations.tex`**：sin(xy)/y在y=0连续延拓为x；固定x作u=xy得F(x)=∫₀^(x²)sin u/u du（x负亦成立），所以x≠0时F'=2x sin(x²)/x²=2sin(x²)/x；x=0时F=x²+O(x⁶)故F'(0)=0。

**T0487 · 专题 · `01-topics-foundations.tex`**：f(t)=f(0)+f'(0)t+(1/2)f''(0)t²+o(t²)。代t=2h和t=−h：常数1+2−3=0，一次2h−2h=0，二次2h²+1h²=3h²，除h²极限3。

**T0425 · 专题 · `01-topics-foundations.tex`**：x≥1有f'=1/(x²+f²)>0，故f(x)≥f(1)=1；于是f'≤1/(1+x²)，积分得1≤f(x)≤1+arctanx−π/4≤1+π/4。单调有界保证有限极限。

**E0459 · 试卷 · `03-exams-historical.tex`**：参数点(u,v)=(1,−1)给(x,y,z)=(2,0,e²)，切向r_u=(2,1,e²)、r_v=(1,1,−e²)，叉积(−2e²,3e²,1)非零，故切平面−2e²(x−2)+3e²y+(z−e²)=0。

**E0440 · 试卷 · `03-exams-historical.tex`**：x近0时cosx>0，lncosx=−x²/2+O(x⁴)，sin²x=x²+O(x⁴)，商→−1/2，取指数得e^(−1/2)。

**E0434 · 试卷 · `03-exams-historical.tex`**：x'=e^t(cost−sint)，y'=e^t(sint+cost)，在cost≠sint时dy/dx=(sint+cost)/(cost−sint)，e^t>0可约去。

**E0466 · 试卷 · `03-exams-historical.tex`**：非原点f(h,0)=h、f(0,h)=−h，f(0,0)=0，偏导定义给f_x(0,0)=lim h/h=1，f_y(0,0)=lim(−h)/h=−1。

### 原第5轮

**T0595 · 专题 · `01-topics-foundations.tex`**：x→∞，ln(1+e^x)=x+ln(1+e^(−x))，y−x→0得y=x；x→−∞时1/x→0且ln(1+e^x)→0得y=0；x→0±时1/x无界而对数有限，x=0为竖直渐近线，共3条。

**T0607 · 专题 · `01-topics-foundations.tex`**：f=x²e^(−r²)≥0且≤r²e^(−r²)→0（r→∞），f(1,0)=1/e>0，取大圆盘外f<1/e，盘内连续由紧致性取最大且≥1/e，故全局最大存在。

**T0599 · 专题 · `01-topics-foundations.tex`**：约束x²+y²=1时目标(x+y)²≤2(x²+y²)=2，取x=y=1/√2达2。旧汇编参考1不可能是最大值，归档纠正为2。

**T0619 · 专题 · `01-topics-foundations.tex`**：设m=∫₀¹f，指数严格凸且切线不等式e^t≥e^m[1+t−m]，积分得∫e^f≥e^m[1+∫f−m]=e^m；等号要求连续f处处等于m，否则某开区间严格，故当且仅当f常值。

**E0617 · 试卷 · `03-exams-historical.tex`**：h=x−1→0，x/(x−1)=1/h+1；ln(1+h)=h−h²/2+O(h³)，其倒数=1/h+1/2+O(h)，相减趋1/2。

**E0613 · 试卷 · `03-exams-historical.tex`**：x→0+时1−cosx=(x²/2)(1+O(x²))>0，ln(1−cosx)=2lnx−ln2+O(x²)，除lnx趋2，原幂极限e²。

**E0581 · 试卷 · `03-exams-historical.tex`**：特征方程λ²−2λ−3=(λ−3)(λ+1)，设特解ax+b代入得a=1,b=1，通解C1e^(3x)+C2e^(−x)+x+1；y(0)=1给C1+C2=0，y'(0)=5给3C1−C2+1=5，故C1=1,C2=−1。

**E0549 · 试卷 · `03-exams-historical.tex`**：半径R球面旋转对称，∫_Sx²dS=∫_Sy²dS=∫_Sz²dS=(R²/3)·4πR²=4πR⁴/3，系数和1+2+3=6，结果8πR⁴。

### 原第6轮

**T0703 · 专题 · `01-topics-foundations.tex`**：0≤x≤π时sinx≥0，根式√(sinx−sin³x)=√(sinx)|cosx|，关于π/2对称，积分=2∫₀^(π/2)√(sinx)cosx dx=2∫₀¹√u du=4/3。

**T0717 · 专题 · `01-topics-foundations.tex`**：x→0+时ln(1+x)∼x，核∼x^(1−p)，可积需p<2；x→∞时ln(1+x)∼lnx，核∼(lnx)/x^p，可积需p>1；合并1<p<2，端点发散。

**T0690 · 专题 · `01-topics-foundations.tex`**：x→0+时绝对核∼x^p|lnx|，积分收敛充要p>−1；x→∞时∼x^(p−4)lnx，积分收敛充要p<3。原积分在1附近lnx=0无问题，故−1<p<3且绝对收敛。

**T0727 · 专题 · `01-topics-foundations.tex`**：a≠0,n∈N且x(a+x^n)≠0的连通区间，1/[x(a+x^n)]=1/(ax)−x^(n−1)/[a(a+x^n)]，积分(1/a)ln|x|−(1/an)ln|a+x^n|+C=(1/an)ln|x^n/(a+x^n)|+C。

**E0679 · 试卷 · `03-exams-historical.tex`**：h=x−2，x²−4x=h²−4，f=−(1/4)(1−h²/4)^−1=−Σ_{k≥0}h^(2k)/4^(k+1)，2n次截断−Σ_{k=0}^nh^(2k)/2^(2k+2)，收敛域|h|<2。

**E0701 · 试卷 · `03-exams-historical.tex`**：u=2√x，1−cosu=u²/2−u⁴/24+O(u⁶)=2x−(16/24)x²+O(x³)，减2x后除x²得−2/3。

**E0709 · 试卷 · `03-exams-historical.tex`**：f=(1+x)/(1−x)=1+2x/(1−x)，|x|<1时=1+2Σ_{k≥1}x^k，截至n项余2x^(n+1)/(1−x)=o(x^n)，故1+2Σ_{k=1}^n x^k+o(x^n)。

**E0704 · 试卷 · `03-exams-historical.tex`**：c=ln3，3^(1/n)=e^(c/n)=1+c/n+O(n^−2)，平均底数1+c/(2n)+O(n^−2)，乘n的对数趋c/2，极限e^(c/2)=√3。

### 原第7轮

**T0775 · 专题 · `01-topics-foundations.tex`**：置u=√(e^x−1)，x=ln(1+u²)，dx=2u/(1+u²)du，x从0到ln2对应u从0到1。积分=2∫₀¹u²/(1+u²)du=2[u−arctanu]₀¹=2−π/2。

**T0768 · 专题 · `01-topics-foundations.tex`**：a≥0时I(a)=∫₀∞e^(−x)(1−e^(−ax))/x dx；近0分子∼ax使可积，∞由e^−x/x控制。对a在紧区间求导可由e^−x支配，I'(a)=∫₀∞e^−(a+1)x dx=1/(1+a)，I(0)=0，故I(a)=ln(1+a)。

**T0850 · 专题 · `02-topics-advanced.tex`**：参数x=1−sint,y=1−√2cost，√(x²−2x+2)=√(1+sin²t)；速度√(cos²t+2sin²t)=√(1+sin²t)，积分∫₀^(2π)(1+sin²t)dt=2π+π=3π。

**T0772 · 专题 · `01-topics-foundations.tex`**：0<a<b，x→0时(e^−ax−e^−bx)/x→b−a，∞指数衰减，积分存在。固定a，I(a)=0，参数b求导I'(b)=∫₀∞e^−bx dx=1/b（b>0局部一致可支配），故I(b)=∫_a^b dt/t=ln(b/a)。

**E0891 · 试卷 · `03-exams-historical.tex`**：设梯度(A,B)，方向单位化给(−A+2B)/√5=0与(3A+4B)/5=2，首式A=2B，次式10B=10，得B=1,A=2，梯度(2,1)。

**E0878 · 试卷 · `03-exams-historical.tex`**：记A=∫₀^T f。连续T周期f使∫_x^(x+T)f(t)dt=A（积分变量平移），F(x+T)−F(x)=A−[(x+T−x)/T]A=0，故F周期T。

**E0833 · 试卷 · `03-exams-historical.tex`**：d_n=H_n−lnn，d_(n+1)−d_n=1/(n+1)−ln(1+1/n)<0，因为ln(1+1/n)=∫_n^(n+1)dt/t>1/(n+1)。又H_n≥∫₁^(n+1)dt/t=ln(n+1)>lnn，故d_n>0，单调有下界收敛。

**E0854 · 试卷 · `03-exams-historical.tex`**：逆时针参数x=2cost,y=sint，xdy−ydx=(2cos²t+2sin²t)dt=2dt，分母4cos²t+sin²t，积分∫₀^(2π)2/(4cos²t+sin²t)dt。四象限对称且u=tant给8∫₀∞du/(4+u²)=8·π/4=2π。

### 原第8轮

**T0920 · 专题 · `02-topics-advanced.tex`**：a_n=√(n!)/n^(n/2)>0，相邻比值=(n/(n+1))^(n/2)→e^(−1/2)<1，故正项级数由比值判别收敛。

**T0947 · 专题 · `02-topics-advanced.tex`**：x∈[ln2,ln3]时|ne^(−nx)|≤n2^(−n)，数项级数可和，故函数级数一致收敛可逐项积分。∫ne^(−nx)dx=[−e^(−nx)]，得到∑(2^(−n)−3^(−n))=1−1/2=1/2。

**T0926 · 专题 · `02-topics-advanced.tex`**：分母2^n+(−5)^n=(−5)^n[1+(−2/5)^n]非零，通项绝对值与(|x|²/5)^n同阶。|x|<√5绝对收敛，|x|>√5项不趋0；x=±√5时项=5^n/[2^n+(−5)^n]趋交错的±1不趋0，收敛域(−√5,√5)。

**T0899 · 专题 · `02-topics-advanced.tex`**：在x=−1处收敛说明a_n(−2)^n→0，故其模有界≤M，推出|a_n|≤M2^(−n)，所以x=1处∑a_n绝对收敛；条件收敛假设不影响该内点结论。

**E0936 · 试卷 · `03-exams-historical.tex`**：u=sin2x=2x+O(x³)，∫₀^u ln(1+t)dt=u²/2+O(u³)=2x²+O(x³)，1−cosx=x²/2+O(x⁴)，故比值趋4。

**E0952 · 试卷 · `03-exams-historical.tex`**：令t=x/3，幂级数Σ_{n≥1}t^n/n在|t|<1等于−ln(1−t)，t=−1时交错调和级数收敛且由Abel连续性值−ln2，t=1调和发散；故实收敛域[-3,3)，和−ln(1−x/3)在全域成立。

**E1004 · 试卷 · `03-exams-historical.tex`**：Σ_{n≥2}(n−1)x^n=x²Σ_{k≥0}(k+1)x^k，|x|<1时由几何级数求导等于x²/(1−x)²；|x|≥1通项模(n−1)|x|^n不趋零，故R=1、收敛域(−1,1)。

**E0949 · 试卷 · `03-exams-historical.tex`**：在cosx≠0且sinx≠0处，tanx y'−y=5等价y'=cotx(y+5)，令v=y+5，则(v/sinx)'=0，v=Csinx。直接代回原方程得tanx·Ccosx−(Csinx−5)=5，故y=Csinx−5也跨越sinx=0成立；可微解跨该点的两侧C须一致。

### 原第9轮

**T1120 · 专题 · `02-topics-advanced.tex`**：点(1,1,2)代入两曲面分别得3+2−4−1=0和1+1+4−4−4+2=0；梯度n1=(6,4,−2)、n2=(2,−2,2)，叉积(4,−16,−20)=4(1,−4,−5)非零，故切线(1,1,2)+t(1,−4,−5)。

**T1027 · 专题 · `02-topics-advanced.tex`**：r²=x²+y²>0时f_x=2x/r²，f_xx=2(y²−x²)/r⁴，f_yy=2(x²−y²)/r⁴，和恒0，故Δf(1,1)=0，原点排除。

**T1071 · 专题 · `02-topics-advanced.tex`**：∇(x²−xy+y²)=(2x−y,−x+2y)，在(1,1)=(1,1)，单位方向(a,b)的方向导数a+b，要求a+b=0且a²+b²=1，得±(1,−1)/√2。

**T1046 · 专题 · `02-topics-advanced.tex`**：γ'(t)=(2,1,−2)，速度3，沿曲线x=2t,y=t,z=2−2t，核2x+4y+z²−4=4t+4t+(2−2t)²−4=4t²；第一型积分3∫₀¹4t²dt=4。

**E1100 · 试卷 · `03-exams-historical.tex`**：h=x−1，1/x=1/(1+h)=Σ_{k=0}^n(−h)^k+(−h)^(n+1)/(1+h)，最后项O(h^(n+1))=o(h^n)，故任意n阶Peano展开成立，x近1。

**E1133 · 试卷 · `03-exams-historical.tex`**：cosx≠0区间上分部积分u=x,dv=sec²x dx，v=tanx，∫xsec²x dx=xtanx−∫tanx dx=xtanx+ln|cosx|+C；微分检验给xsec²x。

**E1058 · 试卷 · `03-exams-historical.tex`**：原ODE y'=e^x(1+e^y)，因为1+e^y>0可分离，∫dy/(1+e^y)=y−ln(1+e^y)，∫e^x dx=e^x+C。隐式解y−ln(1+e^y)=e^x+C，在可解的实区间（右端<0）成立。

**E1135 · 试卷 · `03-exams-historical.tex`**：微分式(x²+1)(y²+1)dx+2y dy=0，由1+y²>0可除得(2y/(1+y²))dy=−(x²+1)dx，积分ln(1+y²)+x+x³/3=C；实值分支需e^(C−x−x³/3)≥1。

### 原第10轮

**T1238 · 专题 · `02-topics-advanced.tex`**：I(y)=∫_y^(y²)e^(x²y)dx，Leibniz给I'=2y e^(y⁵)−e^(y³)+∫_y^(y²)x²e^(x²y)dx；y=1时两端均1积分项0，I'(1)=2e−e=e。

**T1174 · 专题 · `02-topics-advanced.tex`**：x>0时x^y=exp(ylnx)。在(1,1)有f=1,f_x=1,f_y=0,f_xx=0,f_xy=1,f_yy=0，令h=x−1,k=y−1，二阶Taylor为1+h+hk+o(h²+k²)。

**T1193 · 专题 · `02-topics-advanced.tex`**：点(2,1,1)满足球面6及平面4，法向分别(4,2,2)、(1,1,1)，叉积(0,−2,2)≠0，故切向量(0,1,−1)或其非零倍数。

**T1233 · 专题 · `02-topics-advanced.tex`**：在(0,1)令h=x,k=y−1，则f=1/(1+h+k)=1−(h+k)+(h+k)²+O((h+k)³)，余项o(h²+k²)，二阶Peano式为1−x−(y−1)+[x+(y−1)]²+o(x²+(y−1)²)。

**E1248 · 试卷 · `03-exams-historical.tex`**：x≠0置u=y/x，则y'=u+xu'，方程化xu'=tanu。在tanu有定义的光滑分支上求导sin u，d(sin u)/dx=cosu·tanu/x=sin u/x，故sin(y/x)=Cx；C=0包含u=kπ常值分支，排除cosu=0。

**E1222 · 试卷 · `03-exams-historical.tex`**：2π周期分段常值f在0的左极限1、右极限0，Dirichlet收敛定理给Fourier和S(0)=[1+0]/2=1/2，与f(0)=0无关。

**E1258 · 试卷 · `03-exams-historical.tex`**：cos(kx)=1−k²x²/2+O(x⁴)，k=1,2,3相乘得1−(1+4+9)x²/2+O(x⁴)=1−7x²+O(x⁴)，故c=7,p=2,cp=14。

**E1204 · 试卷 · `03-exams-historical.tex`**：Σ(x−a)^n/n半径1，左端x=a−1对应交错调和级数收敛，右端x=a+1调和发散；实收敛域[a−1,a+1)。若3收敛且所有x<3发散，必须左端a−1=3，故a=4。

### 原第11轮

**T1347 · 专题 · `02-topics-advanced.tex`**：I_+−I_−=∬_D[(x+y)²−(x−y)²]dA=4∬_Dxy dA。半圆盘D关于x→−x对称，xy关于x奇，积分0，所以I_+=I_−。

**T1336 · 专题 · `02-topics-advanced.tex`**：u=x+y,v=x−y将四直线围域映为矩形[a,b]×[α,β]，Jacobian |∂(u,v)/∂(x,y)|=2，面积A=(1/2)(b−a)(β−α)，两区间严格正。

**T1338 · 专题 · `02-topics-advanced.tex`**：螺旋线γ(t)=(cost,sint,t)，0≤t≤2π，x²+y²=1，z=t，速度√(sin²t+cos²t+1)=√2，积分√2∫₀^(2π)t²dt=(8√2/3)π³。

**T1334 · 专题 · `02-topics-advanced.tex`**：第一块−2≤x≤0,−1≤y≤x+1，换序为−1≤y≤1,y−1≤x≤0；第二块0≤x≤√2,x²−1≤y≤1，换序为−1≤y≤1,0≤x≤√(y+1)。两块拼成−1≤y≤1,y−1≤x≤√(y+1)，故一重积分形式成立。

**E1316 · 试卷 · `04-exams-current.tex`**：f'=15x²−8x+1=(5x−1)(3x−1)，驻点1/5,1/3。四候选值f(−1)=−11,f(1)=1,f(1/5)=−23/25,f(1/3)=−25/27，故区间最小−11、最大1。

**E1310 · 试卷 · `04-exams-current.tex`**：多项式长除(x²+1)/(x+1)=x−1+2/(x+1)，整体=(1+a)x−1−2b+2/(x+1)。有限极限1要求a=−1且−1−2b=1，即b=−1，所以a+b=−2。

**E1395 · 试卷 · `04-exams-current.tex`**：tanx=x+x³/3+O(x⁵)，sinx=x−x³/6+O(x⁵)，差=x³(1/3+1/6)+O(x⁵)=x³/2+O(x⁵)，除x³趋1/2。

**E1404 · 试卷 · `04-exams-current.tex`**：对n≥1，D^(n−1)[x^(n−1)lnx]=(n−1)!lnx+C_n，可由Leibniz或参数幂导数验证，再求导得到D^n=(n−1)!/x；x>0且n=1时也为1/x。

### 原第12轮

**T1491 · 专题 · `02-topics-advanced.tex`**：真理想I若含1，则任意g=g·1∈I，矛盾。若某f∈I在紧区间[a,b]处处非零，连续倒数1/f∈R，由吸收性1=f·(1/f)∈I，矛盾。故每个f∈I各自至少一个零点，不据此误称共同零点。

**T1493 · 专题 · `02-topics-advanced.tex`**：m_x0为评价同态ev_x0的核，含0、加法与乘R封闭，常值1不在其中，是真理想。若J严格包含m，取f∈J且c=f(x0)≠0，f−c∈m⊂J，故1=c^−1[f−(f−c)]∈J，于是J=R，m极大。

**T1395 · 专题 · `02-topics-advanced.tex`**：−1<x<1置x=sint,t∈(−π/2,π/2)，Y(t)=y(sint)，有y'=Y_t/cost、(1−x²)y''−xy'=Y_tt，原方程变Y_tt+Y=0。故Y=A cost+B sint，还原y=A√(1−x²)+Bx，两个解独立。

**T1406 · 专题 · `02-topics-advanced.tex`**：设方程y''+p(x)y'+q(x)y=0。代入y=x得p+qx=0，代入y=x²得2+2xp+qx²=0，联立得p=−2/x,q=2/x²，x>0正则，x与x²的Wronskian=x²>0，确为独立基本解。

**E1485 · 试卷 · `04-exams-current.tex`**：cos2x=1−2x²+(2/3)x⁴+O(x⁶)，ln(1+x)=x−x²/2+x³/3−x⁴/4+O(x⁵)，相乘至四阶得x−x²/2+(1/3−2)x³+(−1/4+1)x⁴+o(x⁴)=x−x²/2−5x³/3+3x⁴/4+o(x⁴)。

**E1503 · 试卷 · `04-exams-current.tex`**：0≤t<1时arctant=Σ_{n≥0}(−1)^nt^(2n+1)/(2n+1)。在t↑1时原交错数项级数按Leibniz收敛，Abel定理可传递边界和，故Σ(−1)^n/(2n+1)=arctan1=π/4。

**E1460 · 试卷 · `04-exams-current.tex`**：x=0时e^y=e，故y=1且F_y=e^y+x=e>0可局部解。隐求导(e^y+x)y'+y=0得y'(0)=−1/e；再导e^y(y')²+(e^y+x)y''+2y'=0，代入得(1/e)+ey''−2/e=0，y''(0)=1/e²。

**E1437 · 试卷 · `04-exams-current.tex`**：配方(x−1)²+(y+2)²+(z−3)²=25。内圆盘上有两局部分支z±=3±√[25−(x−1)²−(y+2)²]，在中心(1,−2)分别取最大8、最小−2；边界竖直切线不构成单一全局z(x,y)，必须区分分支。

## 下一轮断点

QA46从**1795/3031**、剩余**1236**开始，优先未完成第三遍数学验算的题槽。来源认证、跨源语义去重和实际CI/XeLaTeX验收是独立未结事项，不因数学复算而自动关闭。
