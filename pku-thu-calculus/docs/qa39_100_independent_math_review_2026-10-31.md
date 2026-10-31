# QA39 · 100个不重复题槽的第三遍独立数学质检（2026-10-31）

## 结论与并行冲突勘误

来源：唯一GitHub数学仓库`jackxiang0329-source/ruoshui-math-problem-archive`，仅`pku-thu-calculus`。复核开始时QA37累计**1171/3031**；并行定时任务QA38又独立验算24个唯一题槽，成为**1195/3031**。本次原拟100题与并行QA38有**15题槽重合**，逐一替换、重新读取其原生LaTeX题面与原归档解答并独立复算，最终QA39新增**100个不重号题槽**（专题50，试卷50）；累计唯一第三遍验算**1295/3031**，剩余**1736**。

**重要：** 先前临时提交的`qa38_100_*`候选文件沿用QA37断点，未纳入并行QA38。它们属于冲突前的临时成果，**不得计入正式新增数量**；QA39重排后的完整快照与台账才是准确批次。本轮验证历史QA10—QA38共1206条记录、1195个唯一题槽，历史记录多计11条（保留原文追溯）。

本批100题均已经实际核读原题完整LaTeX、原归档解答及条件/定义域，写出独立计算或证明；100项结果与归档一致，未发现要求修改原书TeX的新数学错误。

## 历史冲突替换表

| 并行QA38已验ID（本批不再计） | QA39替换为此前未验ID |
|---|---|
| T0085 | T0113 |
| E0021 | E0032 |
| E0211 | E0246 |
| T0335 | T0331 |
| E0346 | E0283 |
| E0499 | E0508 |
| E0596 | E0636 |
| E0748 | E0747 |
| E0906 | E1013 |
| E1095 | E1137 |
| E1221 | E1176 |
| T1315 | T1342 |
| E1380 | E1375 |
| T1419 | T1393 |
| E1411 | E1487 |

## 复核范围与证据边界

四份原书题答数分别为808、692、1273、258（合计3031组）。实际检查源Git blob SHA、所有题答结构计数、100组原生TeX题面/解析匹配、QA10—QA38历史ID去重与原12轮均衡覆盖。源Git blob：`01-topics-foundations.tex`：`0da52b9560510b01f81976b51374838a85fe46de`；`02-topics-advanced.tex`：`bc8049784dee6d565e150e3715d72e6f3db1bbe2`；`03-exams-historical.tex`：`18741541b32acdf8c22d78a4eec5a5ffff134a96`；`04-exams-current.tex`：`4901ebc6ff2201418b69d94587a04bcec46b7851`。

学校原始试卷PDF本批新打开**0页**，100题全部保留来源真实性`needs-review`；跨源严格同文候选共**63题槽**，不可冒充100道独立官方试题。来源若为民间、样卷、回忆题仍须原PDF核实。结构一致性守卫不等于数学证明，未取得整书XeLaTeX/PDF在本次最终commit成功编译的确认凭证。

机器台账：`meta/qa39_100_strict_math_checks_2026-10-31.json`；题答快照：`meta/qa39_100_full_question_answer_snapshot_2026-10-31.json`；回归守卫：`scripts/qa39_incremental_guard.py`。

## 100个题槽逐项独立数学复算

### 原第1轮

**T0026 · 专题 · `01-topics-foundations.tex`**：根号实值要求x−x²=x(1−x)≥0，解得0≤x≤1；配方x−x²=1/4−(x−1/2)²，在该紧区间取值恰为[0,1/4]。平方根严格递增，定义域[0,1]、值域[0,1/2]，端值均实际可取。

**T0113 · 专题 · `01-topics-foundations.tex`**：当x→0时sinx∼x，故ln(1−sinx)=−sinx+O(sin²x)=−x+O(x²)；sin(2x)=2x+O(x³)，对数与分母比趋−1/2，指数连续得e^{−1/2}；零附近1−sinx>0。

**T0075 · 专题 · `01-topics-foundations.tex`**：x→+∞时基数√(1+x²)/x=√(1+x⁻²)>0。取对数得x²·(1/2)ln(1+x⁻²)→1/2；指数函数连续，原幂极限e^{1/2}=√e。仅使用x>0的区间。

**T0115 · 专题 · `01-topics-foundations.tex`**：x在1附近为正，幂函数x^p在1可微且导数p。分子=(x−1)/m+o(x−1)，分母=(x−1)/n+o(x−1)，n,m正整数确保分母一阶系数不为0，商趋n/m。

**T0022 · 专题 · `01-topics-foundations.tex`**：令t=a/(a+b)∈(0,1)，1−t=b/(a+b)。0<p<1时对任意0<u<1有u^p>u，故t^p+(1−t)^p>1。乘(a+b)^p>0得a^p+b^p>(a+b)^p，因而题目要求的≥成立。

**E0049 · 试卷 · `03-exams-historical.tex`**：外向定向球面上dx∧dy=n_z dS。关于z反射映射S自身且z²及dS不变、n_z变号，故积分等于其相反数，必为0；球面光滑有界、积分存在。

**E0096 · 试卷 · `03-exams-historical.tex`**：通项a_n=(n+1)x^{2n+1}/2^{n+1}。绝对相邻项比=(n+2)/(n+1)·|x|²/2→|x|²/2；|x|<√2时绝对收敛，|x|>√2时通项不能趋零，故以x=0为中心的收敛半径√2，端点不影响半径。

**E0032 · 试卷 · `03-exams-historical.tex`**：令x→+∞，√(x²−x+1)=x√(1−1/x+1/x²)=x−1/2+O(1/x)，故y=2x−1/2+O(1/x)。两者差趋零，斜渐近线y=2x−1/2。

**E0052 · 试卷 · `03-exams-historical.tex`**：A₁=yz(2x+y+z)对x偏导2yz；A₂=zx(x+2y+z)对y偏导2zx；A₃=xy(x+y+2z)对z偏导2xy。三项相加2(xy+yz+zx)，多项式处处光滑。

**E0120 · 试卷 · `03-exams-historical.tex`**：驻点由f_x=3(x²−1)=0与f_y=3(y²−1)=0给四点(±1,±1)。Hessian=diag(6x,6y)，仅(−1,−1)负定，故其为严格局部极大点，值f(−1,−1)=4；函数无全局最大值，因此“极大”按局部理解。

### 原第2轮

**T0202 · 专题 · `01-topics-foundations.tex`**：x→0+时ln(1+x)/x→1；x≤0分支函数值f(0)=a且左极限a。连续的充要条件a=1，对数分支在0附近的x>0均定义。

**T0212 · 专题 · `01-topics-foundations.tex`**：x充分大时cos(1/x)>0，取对数x ln cos(1/x)。令t=1/x，ln cos t=−t²/2+O(t⁴)，故x ln cos(1/x)=−1/(2x)+O(x⁻³)→0，原极限为e⁰=1。

**T0183 · 专题 · `01-topics-foundations.tex`**：sin(2x)=2x+O(x³)，e^{2ax}=1+2ax+O(x²)（固定a）。x≠0时商趋2+2a；要求等于f(0)=a，解a=−2；反向代入使左右极限一致。

**T0244 · 专题 · `01-topics-foundations.tex`**：r²=x²+y²→∞。分母x²−xy+y²≥r²−|xy|≥r²/2>0，分子|x+y|≤√2r，故商绝对值≤2√2/r→0，极限0且与趋远路径无关。

**T0204 · 专题 · `01-topics-foundations.tex`**：底数(x+1)/(x+2)=1−1/(x+2)>0（x→+∞）。对数为x ln(1−1/(x+2))=−x/(x+2)+O(x/(x+2)²)→−1，故指数还原e⁻¹。

**E0179 · 试卷 · `03-exams-historical.tex`**：f(x)=x−⌊x⌋在1/2附近等于x而连续，周期1延拓后也是分段光滑周期函数。Dirichlet Fourier收敛定理给S(1/2)为两侧极限平均值，均为1/2。

**E0246 · 试卷 · `03-exams-historical.tex`**：沿(x,y)=(t,t)，(1−e^{t²})/(2t²)→−1/2；沿(t,−t)得(1−e^{−t²})/(2t²)→1/2。两条路径极限不一致，二元极限不存在。

**E0232 · 试卷 · `03-exams-historical.tex`**：n≥1有a_n=(1/π)∫_{−π}^{π}x²cos(nx)dx=(2/π)∫₀^πx²cos(nx)dx。两次分部积分得该后积分=2π(−1)^n/n²，所以a_n=4(−1)^n/n²，a₂=1。

**E0155 · 试卷 · `03-exams-historical.tex`**：抛物线点可参数化(t²,t)，t∈R；距离平方(t²−1)²+t²=t⁴−t²+1=(t²−1/2)²+3/4。t²=1/2可取到，最短距离√(3/4)=√3/2。

**E0156 · 试卷 · `03-exams-historical.tex`**：x接近0时1+αx、1+βx均正；有理化： [√(1+αx)−√(1+βx)]/x=(α−β)/[√(1+αx)+√(1+βx)]，分母趋2，故(α−β)/2。

### 原第3轮

**T0352 · 专题 · `01-topics-foundations.tex`**：写f(x)=x g(x)，g(x)=∏_{k=1}^{100}(x+k)。g连续可微，f'(0)=g(0)+0·g'(0)=100!。无需逐项展开101次多项式。

**T0331 · 专题 · `01-topics-foundations.tex`**：令h=−x，则给定差商[f(1)−f(1−x)]/x=[f(1+h)−f(1)]/h，趋f'(1)=−1。切线斜率为−1，已知邻域可导保证该点导数存在。

**T0351 · 专题 · `01-topics-foundations.tex`**：t=0点为(x,y)=(e⁰+0,0+cos0)=(1,1)。导数x'=e^t+cos t在0为2，y'=4−sin t在0为4，速度非零且x'≠0，斜率2，切线y−1=2(x−1)，即y=2x−1。

**T0289 · 专题 · `01-topics-foundations.tex`**：y'=1/(1+x²)+e^x>0对所有实x成立，故全局严格递增且在任一点局部可逆。按反函数求导公式dx/dy=1/[e^x+1/(1+x²)]，分母非零。

**E0367 · 试卷 · `03-exams-historical.tex`**：x∈[−1/2,1/2]时cos(πx)≥0，因此上曲线e^x>0，下曲线−cos(πx)≤0，竖条长度e^x+cos(πx)。积分给[e^x+sin(πx)/π]_{−1/2}^{1/2}=√e−1/√e+2/π。

**E0283 · 试卷 · `03-exams-historical.tex`**：令r²=x²+y²，sinx=x+O(x³)，(1−siny)⁻¹=1+y+O(y²)，两者相乘得x+xy+O(|x|³+|x|y²)=x+xy+o(r²)。在原点附近1−siny>0，Peano余项成立。

**E0356 · 试卷 · `03-exams-historical.tex`**：f的四个不同实根为0,1,2,3，Rolle定理在(0,1),(1,2),(2,3)各产生至少一个不同的f'零点。f'为三次且至多三个实零点，因此(0,2)恰好2个。

**E0365 · 试卷 · `03-exams-historical.tex`**：在t≈0，sin(t²)=t²+O(t⁶)，从0积分到x给∫t²dt=x³/3，误差O(|x|⁷)，除以x³得1/3+O(x⁴)，故双侧极限1/3。

### 原第4轮

**T0403 · 专题 · `01-topics-foundations.tex`**：令H(t)=ln(1+sin t)，仅在端点附近H连续处使用Leibniz法则。F(x)=∫_{x²}^{2x}H(t)dt，导数F'=2H(2x)−2xH(x²)，即2ln(1+sin2x)−2xln(1+sin x²)；若中间有内点奇性需按可积核解释且在所涉端点连续。

**T0401 · 专题 · `01-topics-foundations.tex`**：令u=t−x，则F(x)=∫_{−x}^{sin x−x}f(u)du。f连续，微积分基本定理与上下限链式法则给F'=f(sin x−x)(cos x−1)−f(−x)(−1)，即归档式。

**T0399 · 专题 · `01-topics-foundations.tex`**：以u=x−t作换元，t由0到cos x对应u由x到x−cos x，F=∫_{x−cos x}^{x}f(u)du。上下限可微且f连续，F'=f(x)−(1+sin x)f(x−cos x)。

**T0398 · 专题 · `01-topics-foundations.tex`**：y=2x+sin x满足y'=2+cos x≥1，故逆函数全局光滑。逆导dx/dy=(2+cos x)⁻¹，再乘dx/dy求导得到[(sin x)/(2+cos x)²]·[1/(2+cos x)]=sin x/(2+cos x)³。

**E0465 · 试卷 · `03-exams-historical.tex`**：F(x)=∫_x^{2x}g(x,y)dy，g=e^{sin(xy)}处处C¹。Leibniz得F'=g(x,2x)·2−g(x,x)·1+∫_x^{2x}∂_xg(x,y)dy，∂_xg=ycos(xy)e^{sin(xy)}，代入为原解式。

**E0508 · 试卷 · `03-exams-historical.tex`**：拐点在(1,3)上得a+b=3。二阶导数y''(x)=6ax+2b要求y''(1)=0，得b=−3a，进而a=−3/2,b=9/2；y'''=6a=−9≠0说明二阶导数在1变号，b−a=6。

**E0435 · 试卷 · `03-exams-historical.tex`**：f=x/(1−x)=1/(1−x)−1。归纳dⁿ(1−x)⁻¹/dxⁿ=n!/(1−x)^{n+1}，n=10时为10!/(1−x)¹¹。要求x≠1，两个连通域均成立。

**E0442 · 试卷 · `03-exams-historical.tex`**：多项式除法：(x³+3x+4)/(x²+1)=x+(2x+4)/(x²+1)。余项在x→±∞都趋0，故斜渐近线y=x，两端相同。

### 原第5轮

**T0587 · 专题 · `01-topics-foundations.tex`**：拐点(1,3)位于曲线给a+b=3；y''=6ax+2b，x=1处变号需6a+2b=0且a≠0。解b=−3a、a=−3/2,b=9/2，故b−a=6；线性y''穿零变号确认真拐点。

**T0583 · 专题 · `01-topics-foundations.tex`**：长除法得y=(x³+3x+4)/(x²+1)=x+(2x+4)/(x²+1)。当|x|→∞余项O(1/|x|)→0，故共同斜渐近线y=x。分母恒正无实奇点。

**T0574 · 专题 · `01-topics-foundations.tex`**：f'=3x²−3=3(x−1)(x+1)，驻点x=±1均位于[−2,2]内部。计算f(−2)=0,f(−1)=4,f(1)=0,f(2)=4，比较端点和驻点得最大值4。

**T0581 · 专题 · `01-topics-foundations.tex`**：四个互异零点0,1,2,3迫使f'在三个开区间(0,1),(1,2),(2,3)各至少一零点；f'次数为3，不得多于3个不同零点，于是(0,2)恰2个。

**E0531 · 试卷 · `03-exams-historical.tex`**：参数曲线切向(3,6t,3t²)总非零；与平面法向(1,1,1)正交为3+6t+3t²=3(t+1)²=0，唯一t=−1，代回点(−3,3,−1)。

**E0636 · 试卷 · `03-exams-historical.tex`**：对F(x,y)=x²y²+x²+y²−1全微分：2x(y²+1)dx+2y(x²+1)dy=0。于y(x²+1)≠0的正则点，解dy=−x(y²+1)/[y(x²+1)]dx；y=0处不可用该商式。

**E0534 · 试卷 · `03-exams-historical.tex`**：原点外|g|=|sin(x²y)|/(x²+y²)≤x²|y|/(x²+y²)≤|y|→0，且定义g(0,0)=0。因此两变量趋原点的极限为0，函数在原点连续；离开原点分母正，亦连续。

**E0550 · 试卷 · `03-exams-historical.tex`**：按给定线段方向参数x=y=t,0≤t≤1，dx=dy=dt，积分=∫₀¹(t²·t+t³)dt=∫₀¹2t³dt=1/2，方向与参数一致。

### 原第6轮

**T0715 · 专题 · `01-topics-foundations.tex`**：x≠0的任一连通区间作u=1/x，du=−x⁻²dx，则原积分=−∫sin u du=cos u+C=cos(1/x)+C；直接微分回得sin(1/x)/x²。

**T0704 · 专题 · `01-topics-foundations.tex`**：在x≠0有1/[x(1+x²)]=1/x−x/(1+x²)。分别积分为ln|x|与(1/2)ln(1+x²)，故原函数ln|x|−(1/2)ln(1+x²)+C；各连通区间的常数可不同。

**T0693 · 专题 · `01-topics-foundations.tex`**：x e^{x⁴}关于x奇，cos x偶，区间关于0对称，第一项积分0，第二项为[sin x]_{−π/2}^{π/2}=1−(−1)=2。

**T0677 · 专题 · `01-topics-foundations.tex`**：0≤x≤1时x²≤1故min{x²,1}=x²；1≤x≤2时最小值为1。两段积分∫₀¹x²dx+∫₁²1dx=1/3+1=4/3。

**E0747 · 试卷 · `03-exams-historical.tex`**：f在(2,1)可微且df=2dx+dy。取增量(dx,dy)=(2t,t)，按可微定义f(2+2t,1+t)−f(2,1)=2(2t)+t+o(√5|t|)=5t+o(|t|)。除以t趋5，正负t皆同。

**E0665 · 试卷 · `03-exams-historical.tex`**：三边交点为ln x=0的(1,0)、线性函数零点(e+1,0)、ln e=e+1−e=1的(e,1)。[1,e]上ln x在横轴上方；[e,e+1]上线性曲线在上方。面积∫₁^e ln xdx+∫_e^{e+1}(e+1−x)dx=1+1/2=3/2。

**E0702 · 试卷 · `03-exams-historical.tex`**：x近0时1+x²e^x>0，取ln得ln(1+x²e^x)=x²+O(x³)，分母1−cos x=x²/2+O(x⁴)，商趋2，指数还原e²。

**E0722 · 试卷 · `03-exams-historical.tex`**：1−cos(xy)≤(xy)²/2，且4x²y²≤(x²+y²)²。故0≤[1−cos(xy)]/(x²+y²)≤(x²+y²)/8→0，路径无关。

### 原第7轮

**T0840 · 专题 · `02-topics-advanced.tex`**：交点x=1,e,e+1分别产生(1,0),(e,1),(e+1,0)。对1≤x≤e，ln x≥0且位于直线e+1−x下方；e≤x≤e+1由直线构成上界。面积分段为∫₁^e ln xdx=1和后段三角形1/2，和3/2。

**T0778 · 专题 · `01-topics-foundations.tex`**：在cos x≠0的连通区间对∫x sec²x dx分部积分，令u=x,dv=sec²x dx，得x tan x−∫tan xdx=x tan x+ln|cos x|+C；求导得到xsec²x。

**T0837 · 专题 · `02-topics-advanced.tex`**：x'=−sin t+sin t+tcos t=tcos t；y'=cos t−cos t+tsin t=tsin t。速度√(x'²+y'²)=|t|=t（0≤t≤2π），弧长∫₀^{2π}t dt=2π²。

**T0852 · 专题 · `02-topics-advanced.tex`**：绕x轴的圆盘法给V=π∫₀^{π/2}(sin x)²dx。利用sin²x=(1−cos2x)/2，积分为π/4，故V=π²/4；区间内sin x≥0适用圆盘半径。

**E0775 · 试卷 · `03-exams-historical.tex`**：tan x=x+O(x³)，sin x=x+O(x³)，√(1+u)=1+u/2+O(u²)；两根式差=(tan x+sin x)/2+O(x²)=x+O(x²)。与x之比趋1，故一阶无穷小。

**E0827 · 试卷 · `03-exams-historical.tex`**：f=x ln x，f'=ln x+1，f''=1/x；对n≥2归纳得f^(n)(x)=(−1)^n(n−2)!x^{1−n}。代x=1得(−1)^n(n−2)!，需x>0。

**E0885 · 试卷 · `03-exams-historical.tex`**：设r²=x²+y²>0，|xy|≤r²/2，ln[(r²)^{xy}]=xy ln r²。绝对值≤r²|ln r|→0（r→0+），故原正底数幂→1，不受xy正负影响。

**E0782 · 试卷 · `03-exams-historical.tex`**：已知φ在1可导且φ'(1)=1，题设给可微局部分支。对y=φ(xy)求导得y'=φ'(xy)(y+xy')，在x=1/2,y=2处xy=1，故y'=2+(1/2)y'，解y'=4，dy=4dx。

### 原第8轮

**T0994 · 专题 · `02-topics-advanced.tex`**：原区域D由0≤y≤1且−√y≤x≤√y刻画，等价于x²≤y≤1、−1≤x≤1。按x先外层、y内层换序为∫_{−1}¹dx∫_{x²}¹ f(x,y)dy；默认f可积以应用Fubini。

**T0937 · 专题 · `02-topics-advanced.tex`**：奇延拓在原点的左极限为−e^{0}=−1、右极限为e^0=1，分段光滑、周期2π。Fourier收敛定理在跳点求平均值[−1+1]/2=0，故S(0)=0。

**T0889 · 专题 · `02-topics-advanced.tex`**：恒等式(2n+1)/[n²(n+1)²]=1/n²−1/(n+1)²。前N项望远镜为1−1/(N+1)²，N→∞得1，各项正保证收敛。

**T0928 · 专题 · `02-topics-advanced.tex`**：e^{−t²}=∑_{n=0}∞(−1)^n t^{2n}/n!在每个紧区间一致收敛，故逐项从0积分到x得F(x)=∑_{n=0}∞(−1)^n x^{2n+1}/[n!(2n+1)]。指数整函数确保对全部实x成立。

**E0918 · 试卷 · `03-exams-historical.tex`**：x=2t,y=t,z=2−2t，0≤t≤1，速率√(2²+1²+(−2)²)=3。核xy+2y+z=2t²+2t+2−2t=2t²+2，积分3∫₀¹(2t²+2)dt=3(2/3+2)=8。

**E1013 · 试卷 · `03-exams-historical.tex`**：x−sinx=x³/6+O(x⁵)。当t→0，ln(1+t³)/t=t²+O(t⁵)，其从0到x的积分为x³/3+O(x⁶)。二者比趋(1/6)/(1/3)=1/2；分母对小的非零x确实不为零。

**E0922 · 试卷 · `03-exams-historical.tex`**：通项绝对值为|x|^n/H_n^n，n次根=|x|/H_n→0，因调和数H_n→∞。根值判别法给任意固定实x绝对收敛，作为x幂级数收敛半径为∞。

**E1014 · 试卷 · `03-exams-historical.tex`**：x≥0时0≤t≤x有e^t−1≥0，积分=[e^t−t]₀^x=e^x−x−1。x<0时∫₀^x|e^t−1|dt=−∫_x^0(1−e^t)dt=x−e^x+1；两式在0均为0。

### 原第9轮

**T1032 · 专题 · `02-topics-advanced.tex`**：沿L参数(2t,t,2−2t)，0≤t≤1，核xy+2y+z=2t²+2，线元ds=√(4+1+4)dt=3dt，积分3∫₀¹(2t²+2)dt=8。

**T1119 · 专题 · `02-topics-advanced.tex`**：对f₁=e^x cos y有f₁x=e^x cos y,f₁y=−e^x sin y；f₂=e^x sin y有f₂x=e^x sin y,f₂y=e^x cos y；按行排列得归档2×2 Jacobian矩阵。

**T1022 · 专题 · `02-topics-advanced.tex`**：菱形顶点(±√2,0),(0,±√2)，四边长2、周长8。变换(x,y)↔(y,x)保留边界弧长测度且使x²−y²符号反转，故该项积分0；线密度积分=3·8=24。

**T1096 · 专题 · `02-topics-advanced.tex`**：设v=(x−y)/(x+y)，要求x+y≠0。微分dv=[2y dx−2x dy]/(x+y)²，1+v²=2(x²+y²)/(x+y)²，故du=dv/(1+v²)=(y dx−x dy)/(x²+y²)，指定定义域分母均非0。

**E1096 · 试卷 · `03-exams-historical.tex`**：x>0保证ln x定义且幂正。ln y=sin(2x+1)ln x，微分d(ln y)=[2cos(2x+1)ln x+sin(2x+1)/x]dx，故dy=y乘此式，代y=x^{sin(2x+1)}得到原解。

**E1057 · 试卷 · `03-exams-historical.tex`**：e^{−t²}的幂级数∑(−1)^n t^{2n}/n!在任意有界区间一致收敛，逐项积分得∑(−1)^n x^{2n+1}/[n!(2n+1)]。该级数全实轴收敛，等于F(x)。

**E1137 · 试卷 · `03-exams-historical.tex`**：因为1−cos(2x)=2sin²x，根式为√2|sinx|。|sinx|以π为周期且每周期积分∫₀^π sinx dx=2；0到100π恰100周期，结果为200√2。

**E1090 · 试卷 · `03-exams-historical.tex`**：sin x=x−x³/6+O(x⁵)，于是sin²x=x²(1−x²/3+O(x⁴))，倒数=1/x²+1/3+O(x²)；减去1/x²得1/3，x≠0的双侧极限存在。

### 原第10轮

**T1217 · 专题 · `02-topics-advanced.tex`**：令u=ln x+1/y，x>0,y≠0，z_x=f'(u)/x，z_y=−f'(u)/y²。组合xz_x+y²z_y=f'(u)−f'(u)=0，f在u处可导足够。

**T1187 · 专题 · `02-topics-advanced.tex`**：∇f=(2x+y,x+2y)，在(−1,1)为(−1,1)非零。单位向量v的方向导数∇f·v由Cauchy–Schwarz至多为√2，等号当v=(−1,1)/√2；方向向量任意正倍数。

**T1183 · 专题 · `02-topics-advanced.tex`**：若f非恒定且边界值恒为c，存在内点函数值≠c。紧闭圆盘连续函数取到最大最小；若内点值>c，最大值须在内部；若<c，最小值须在内部。内点可微由Fermat定理∇f=0，若恒定则所有内点梯度零。

**T1227 · 专题 · `02-topics-advanced.tex`**：令s=x²+xy+y²，z=y^x=e^{x ln y}（y>0）。z_x=y^x ln y，对y求导得z_xy=y^{x−1}(x ln y+1)，在(1,e)代入y^{0}=1与ln e=1，故2。函数C²，求导次序可交换。

**E1238 · 试卷 · `03-exams-historical.tex`**：设h(t)=ln(1+sin t)。在上下限附近h连续的实值参数区间上，按变上下限求导：F'=h(2x)·2−h(x²)·2x。故为2ln(1+sin2x)−2xln(1+sin x²)；端点落在sin t=−1时需保留条件标记。

**E1178 · 试卷 · `03-exams-historical.tex`**：n→∞时e^{1/n²}−1=(1/n²)+O(n⁻⁴)，正项与1/n²比趋1；p级数p=2收敛，因此原正项级数按极限比较收敛。

**E1176 · 试卷 · `03-exams-historical.tex`**：令势函数Φ=x³+x²y³−y²，则Φ_x=3x²+2xy³，Φ_y=3x²y²−2y，与给定微分形式完全对应。积分曲线Φ=C，系数多项式全平面光滑。

**E1220 · 试卷 · `03-exams-historical.tex`**：F=(yz,zx,xy)=∇(xyz)，因xyz是光滑标量场，curl∇=0；亦验算分量∂_y(xy)−∂_z(zx)=x−x=0等另两项为0。

### 原第11轮

**T1283 · 专题 · `02-topics-advanced.tex`**：向量场F=(x,y,z)的散度3，半径a>0球的体积4πa³/3。Gauss定理外向通量=∭3dV=4πa³；微分形式对应F·n dS，法向取外侧符号正确。

**T1264 · 专题 · `02-topics-advanced.tex`**：椭圆a,b>0逆时针不经原点，参数x=a cos t,y=b sin t。极角arg(x+iy)随t∈[0,2π]连续绕原点一周增加2π，且darg=(xdy−ydx)/(x²+y²)，因此积分2π；方向若反向则负。

**T1342 · 专题 · `02-topics-advanced.tex`**：F=(xy,e^z sin y,−yz)的散度为∂_x(xy)+∂_y(e^z sin y)+∂_z(−yz)=y+e^z cos y−y=e^z cos y。

**T1339 · 专题 · `02-topics-advanced.tex`**：球面对称性给∫_S x²dS=∫_S y²dS=∫_S z²dS。三者相加∫_S R² dS=R²·4πR²=4πR⁴，每一项4πR⁴/3。加权(1+2+3)倍得8πR⁴。

**E1298 · 试卷 · `04-exams-current.tex`**：反例f(x)=1/x定义域R\{0}；x→+∞、−∞时均趋0是常数，但当x→0时无界。因此两侧无穷远有限极限不蕴含整个定义域内有界。

**E1375 · 试卷 · `04-exams-current.tex`**：√n(√(n+1)−√n)=√n/[√(n+1)+√n]=1/[√(1+1/n)+1]，令n→∞得1/2；正分母有界离零。

**E1399 · 试卷 · `04-exams-current.tex`**：x≈0，1−cos x=(x²/2)(1+O(x²))，sin(2x)=2x(1+O(x²))，arctan x=x(1+O(x²))，分母2x²(1+O(x²))，商趋(1/2)/2=1/4。

**E1352 · 试卷 · `04-exams-current.tex`**：arcsin x=x+x³/6+O(x⁵)，故分子x−arcsin x=−x³/6+O(x⁵)。sin²x·tan x=(x²+O(x⁴))(x+O(x³))=x³+O(x⁵)，相除趋−1/6。

### 原第12轮

**T1393 · 专题 · `02-topics-advanced.tex`**：齐次特征多项式r²−3r+2=(r−1)(r−2)，齐次解C₁e^x+C₂e^{2x}。受迫e^x与一根共振，设特解Axe^x，代入(D²−3D+2)(Axe^x)=−Ae^x；取A=−1，通解C₁e^x+C₂e^{2x}−xe^x。

**T1429 · 专题 · `02-topics-advanced.tex`**：尝试Euler方程x²y''+a xy'+b y=0，代入y=x得a+b=0，代入y=x²得2+2a+b=0，解a=−2,b=2。故x²y''−2xy'+2y=0，x≠0时两解Wronskian=x²非零、线性独立。

**T1461 · 专题 · `02-topics-advanced.tex`**：在x>0取y=x^m代入Euler方程得m(m−1)+2m−2=(m−1)(m+2)=0，两基解x,x⁻²；在x<0逐一代入也满足。Wronskian−3x⁻²≠0，两半轴可各自选常数，通解C₁x+C₂x⁻²。

**T1444 · 专题 · `02-topics-advanced.tex`**：齐次特征根1、2，通解齐次C₁e^x+C₂e^{2x}。代入可核验y_p=−x e^x满足L[y_p]=e^x。初值y(0)=C₁+C₂=1，y'(0)=C₁+2C₂−1=1，解C₂=1,C₁=0，得e^{2x}−xe^x。

**E1424 · 试卷 · `04-exams-current.tex`**：假设a≥0且f在[−a,a]可积、f(−t)=f(t)。拆分∫_{−a}^a=∫_{−a}^0+∫₀^a，左段换t=−x为∫₀^a f(−t)dt=∫₀^a f(t)dt，两段相加得两倍。

**E1444 · 试卷 · `04-exams-current.tex`**：任意非零有理T都使x与x+T具有同样的有理性，故D(x+T)=D(x)，所以D是周期函数；任意正有理数均为周期且可任意小，因而无最小正周期。

**E1487 · 试卷 · `04-exams-current.tex`**：设v=P₁−P₀，平面法向n≠0，沿法向单位向量n/||n||的投影绝对值为|v·n|/||n||。这是点P₁到过P₀平面的最短正交距离，P₁不在面上故为正。

**E1442 · 试卷 · `04-exams-current.tex`**：构造f(t)=0(t≥0)、f(t)=1(t<0)。任意x，x²≥0故f(x²)=0，x→0极限存在；但f(x)在0的左右极限分别1、0，双侧极限不存在。

