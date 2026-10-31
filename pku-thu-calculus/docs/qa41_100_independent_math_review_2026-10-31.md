# QA41 · 100个题槽第三遍独立数学严格质检（2026-10-31）

## 结果与真实断点

唯一允许的仓库 `jackxiang0329-source/ruoshui-math-problem-archive`，目录`pku-thu-calculus`；本轮基线为QA40累计 **1395/3031**。重新核读原书四份TeX、README及QA10—QA40历史台账：历史 **1406条记录、1395个唯一题槽**（11条是重复历史记录）。经历史去重与源文验收，本轮新完成 **100个此前未计数题槽的第三遍独立数学验算**，专题50、试卷50；前两轮各5+5、后10轮各4+4，覆盖12轮。

逐题重新核读完整原生LaTeX题面、已归档答案、定义域、导数/积分/级数等条件，另记独立数学复算。100个归档数学结论与复算结果相符，暂无新发现需修订的原书数学错误；本轮原TeX没有修改。累计 **1495/3031（49.32%）**，剩余 **1536** 题槽。

**证据边界：** 本轮原始学校试卷PDF实际打开 **0页**，100题**全部保留来源 `needs-review`**；62题槽存在跨源归一化精确同文候选，9题槽标题涉及样卷/民间/回忆/第三方等未独立验证的来源类型。这些不是独立校方正式真题的认证。结构校验也不等于数学证明或整书PDF构建成功。

## 原书与结构来源

| 原生TeX | 题面答案组数 | Git blob SHA |
|---|---:|---|
| `book/01-topics-foundations.tex` | 808 | `0da52b9560510b01f81976b51374838a85fe46de` |
| `book/02-topics-advanced.tex` | 692 | `bc8049784dee6d565e150e3715d72e6f3db1bbe2` |
| `book/03-exams-historical.tex` | 1273 | `18741541b32acdf8c22d78a4eec5a5ffff134a96` |
| `book/04-exams-current.tex` | 258 | `4901ebc6ff2201418b69d94587a04bcec46b7851` |

四份原书3031组题答已执行结构计数、100组原题原答完整快照与GitHub原文对照、QA10—QA40历史ID及原12轮分布核验。为了支持重复审计，保留[100题完整LaTeX快照](../meta/qa41_100_full_question_answer_snapshot_2026-10-31.json)、[JSON逐题台账](../meta/qa41_100_strict_math_checks_2026-10-31.json)、[可执行守卫](../scripts/qa41_incremental_guard.py)及[合包](../meta/qa41_100_full_review_bundle_2026-10-31.json)。

## 逐题独立复算

### 第1轮

**T0023 · 专题 · `01-topics-foundations.tex`：** 按定义逐次代入，f(1)=3/2、f(3/2)=(7/2)/(5/2)=7/5、f(7/5)=(17/5)/(12/5)=17/12；各分母均非零。

**T0105 · 专题 · `01-topics-foundations.tex`：** n≥3时底数1−1/(n−1)>0；(2n+1)ln(1−1/(n−1))=−(2n+1)/(n−1)+O(1/n)→−2，极限e^(−2)。

**T0114 · 专题 · `01-topics-foundations.tex`：** n大时sin(1/n)>0；(1/n)ln sin(1/n)=−(ln n)/n+[ln(nsin(1/n))]/n→0，原极限1。

**T0102 · 专题 · `01-topics-foundations.tex`：** 立方差因式分解，立方根差等于1/[(n+1)^(2/3)+(n(n+1))^(1/3)+n^(2/3)]，乘n^(1/3)后∼1/(3n^(1/3))→0。

**T0107 · 专题 · `01-topics-foundations.tex`：** 改写为(1/n)Σ_{j=0}^n(1+j/n)^(−1)，是区间[0,1]上连续函数的黎曼和，多一个端点贡献O(1/n)，极限ln2。

**E0088 · 试卷 · `03-exams-historical.tex`：** 换元u=x−t后F=∫_{x−cosx}^x f(u)du，连续核变限求导得f(x)−(1+sinx)f(x−cosx)。

**E0071 · 试卷 · `03-exams-historical.tex`：** 记A=F'(x²+y²),B=F'(x+y)，微分y'=A(2x+2yy')+B(1+y')，得(1−2yA−B)y'=2xA+B；需分母非零。

**E0097 · 试卷 · `03-exams-historical.tex`：** b_n=ln(n+1)/(n+1)→0且最终递减，Leibniz交错收敛；绝对级数与Σ(lnn)/n同阶并发散，故条件收敛。

**E0034 · 试卷 · `03-exams-historical.tex`：** F=e^y−e^(−x)+xy，点(0,0)在曲线且F_x=F_y=1≠0，隐导y'=−1，切线x+y=0。

**E0009 · 试卷 · `03-exams-historical.tex`：** p>0时e^(x^(−2p))−1∼x^(−2p)，无穷端正项比较积分收敛当且仅当2p>1，即p>1/2。

### 第2轮

**T0190 · 专题 · `01-topics-foundations.tex`：** g=tanx−x在[kπ,kπ+π/2)连续，k≥1时左端−kπ<0，趋右端+∞；每个不交区间由介值定理各有根。

**T0230 · 专题 · `01-topics-foundations.tex`：** 正无穷实立方根(1−x³)^(1/3)=−x(1−x^(−3))^(1/3)=−x+1/(3x²)+O(x^(−5))，差ax趋0仅a=−1。

**T0221 · 专题 · `01-topics-foundations.tex`：** sin2x=2x+O(x³)、e^(2ax)−1=2ax+O(x²)，原分式趋2+2a；与f(0)=a相等迫使a=−2。

**T0177 · 专题 · `01-topics-foundations.tex`：** 无理数均为零点；有理x处F=sinx，其零点要求x=kπ。π无理使唯一有理kπ为0；故零点为无理数并{0}。

**T0178 · 专题 · `01-topics-foundations.tex`：** x₀=kπ时abs(F(x))≤abs(sinx)→0且F(x₀)=0；sinx₀≠0时有理与无理逼近列使值分别趋sinx₀、0，故连续点πZ。

**E0256 · 试卷 · `03-exams-historical.tex`：** 三角区域0≤y≤1，0≤x≤y；积分先对x得∫₀¹y e^(y²)dy，u=y²换元得(e−1)/2。

**E0161 · 试卷 · `03-exams-historical.tex`：** e^(x+y)(1+y')−siny·y'=0，故y'=e^(x+y)/(siny−e^(x+y))；可微分支该分母必不为零。

**E0223 · 试卷 · `03-exams-historical.tex`：** 令h=x+1，则x²+2x=h²−1，Taylor级数e^(−1)Σh^(2n)/n!，在全部实数收敛。

**E0225 · 试卷 · `03-exams-historical.tex`：** 置z=y'，z'−z=e^(2x)解z=e^(2x)+Ce^x；z(0)=1给C=0；y=e^(2x)/2+D，y(0)=1/2给D=0。

**E0215 · 试卷 · `03-exams-historical.tex`：** t=x−1，abs(t)<1绝对收敛，abs(t)>1项不趋零；t=±1为带整体符号的交错p级数且p>0，故收敛域[0,2]。

### 第3轮

**T0319 · 专题 · `01-topics-foundations.tex`：** y'=2+cosx≥1，故严格递增全局可逆；逆导数按倒数公式为1/(2+cosx)。

**T0342 · 专题 · `01-topics-foundations.tex`：** x>0时y'=e^x+1/x>0，故逆函数存在，其导数为1/(e^x+1/x)，x表示对应逆像。

**T0297 · 专题 · `01-topics-foundations.tex`：** x近0且x≠0时csc²x−cot²x=(1−cos²x)/sin²x=1，极限1。

**T0356 · 专题 · `01-topics-foundations.tex`：** x≠1时x/(1−x)=(1−x)^(−1)−1，n阶导数n!/(1−x)^(n+1)，n=10即10!/(1−x)^11。

**E0348 · 试卷 · `03-exams-historical.tex`：** e^x=1+x+x²/2+O(x³)，故f(x)=−1−x/2+O(x²)于x≠0；f(0)=−1，差商→−1/2。

**E0377 · 试卷 · `03-exams-historical.tex`：** 零解单列；x≠0且y非零，设z=1/y，方程化z'+6z/x=x，乘x^6有(x^6z)'=x^7，故z=x²/8+C/x^6，限无奇点连通区间。

**E0275 · 试卷 · `03-exams-historical.tex`：** x,y→+∞时0<xy/(x²+y²)≤1/2，指数x²→∞，原幂由0与2^(−x²)夹逼趋0。

**E0333 · 试卷 · `03-exams-historical.tex`：** y'=(3−x)^(1/3)−(x+1)/[3(3−x)^(2/3)]，在−1为4^(1/3)；法线斜率−4^(−1/3)，过(−1,0)。

### 第4轮

**T0387 · 专题 · `01-topics-foundations.tex`：** 区间内sinx零点−π,0,π；±π处abs(sinx)尖点乘非零x仍不可导，0处xabs(sinx)=O(x²)导数0，故2处。

**T0500 · 专题 · `01-topics-foundations.tex`：** sinx=x−x³/6+O(x⁵)，所以cscx−1/x=x/6+O(x³)，恰与x同阶，k=1。

**T0481 · 专题 · `01-topics-foundations.tex`：** tanx=x+O(x³)、sinx=x+O(x³)，两根式为1+x/2+O(x²)及1−x/2+O(x²)，差=x+O(x²)，一阶。

**T0495 · 专题 · `01-topics-foundations.tex`：** δ=x−sinx∼x³/6，商[e^x−e^(sinx)]/δ=e^(sinx)[e^δ−1]/δ→1。

**E0507 · 试卷 · `03-exams-historical.tex`：** x→±∞，e^(1/x)=1+1/x+O(x^(−2))，所以(2x−1)e^(1/x)=2x+1+O(1/x)，斜渐近线y=2x+1。

**E0484 · 试卷 · `03-exams-historical.tex`：** V=(x,cosy,1)散度1−siny，球内sin项反射抵消，体积4π/3，外向通量4π/3。

**E0429 · 试卷 · `03-exams-historical.tex`：** tanx∼x、sinx∼x、1−cosx∼x²/2，分子∼x⁵、分母∼x⁵/2，极限2。

**E0396 · 试卷 · `03-exams-historical.tex`：** x>0处z=arctan(y/x)，z_x=−y/(x²+y²),z_y=x/(x²+y²)；在(1,1)图面法向(1,−1,2)/2，归一化±(1,−1,2)/sqrt6。

### 第5轮

**T0545 · 专题 · `01-topics-foundations.tex`：** 反例f(0)=0、f(x)=1(x≠0)，0为严格极小点但左右极限1≠函数值，且没有含0的处处连续邻域。

**T0568 · 专题 · `01-topics-foundations.tex`：** x→+∞，sqrt(x²−x+1)=x−1/2+O(1/x)，所以原函数=2x−1/2+O(1/x)，斜渐近线如式。

**T0549 · 专题 · `01-topics-foundations.tex`：** u=1/(1+x²)→0，x²sin u=[x²/(1+x²)](sin u/u)→1，故y−(x+1)→0，双端渐近线y=x+1。

**T0515 · 专题 · `01-topics-foundations.tex`：** f(t)=f(0)+o(1)，F(x)=∫₀^x t²f(t)dt=f(0)x³/3+o(abs(x)³)，f(0)≠0，故三阶k=3。

**E0573 · 试卷 · `03-exams-historical.tex`：** x'=t cost,y'=t sint，t∈[0,2π]速度t，弧长∫₀^(2π)t dt=2π²。

**E0600 · 试卷 · `03-exams-historical.tex`：** 在x∈[0,1]有0≤sqrt(x³+a²)−x^(3/2)≤abs(a)，故一致收敛，积分趋∫₀¹x^(3/2)dx=2/5。

**E0527 · 试卷 · `03-exams-historical.tex`：** x=1,y=e,z=−1满足隐式方程；对z偏导1+e^(−z)=1+e非零，对x偏导2x=2，故z_x=−2/(1+e)。

**E0567 · 试卷 · `03-exams-historical.tex`：** u=x−t换元使g(x)=∫₀^x f(u)du，连续性和微积分基本定理给g'=f(x)。

### 第6轮

**T0721 · 专题 · `01-topics-foundations.tex`：** 每个[k,k+1)上x−floor(x)=x−k，面积1/2；k=0,…,99有100段，积分50。

**T0714 · 专题 · `01-topics-foundations.tex`：** 原函数−ln(1+e^(−x))，从0到R为ln2−ln(1+e^(−R))，R→∞得ln2，核非负。

**T0724 · 专题 · `01-topics-foundations.tex`：** x→0+核∼x^(1−p)要求p<2；x→∞核∼lnx·x^(1−2p)要求p>1；交集1<p<2。

**T0705 · 专题 · `01-topics-foundations.tex`：** 令u=sqrt x，dx=2u du，x+sqrtx=u(u+1)，从1至sqrt2积分2/(u+1)du得2ln[(1+sqrt2)/2]。

**E0729 · 试卷 · `03-exams-historical.tex`：** 曲面F1=z−x²−y²、F2=2x²y+2y−z²在点(1,1,2)法向(−2,−2,1)与(4,4,−4)独立，切线为两切平面交集x+y=2,z=2。

**E0686 · 试卷 · `03-exams-historical.tex`：** 交点(1,0),(e,1),(e+1,0)；面积∫₁^e lnx dx=1，加∫_e^(e+1)(e+1−x)dx=1/2，和3/2。

**E0707 · 试卷 · `03-exams-historical.tex`：** x>0，ln f=sinx·lnx，f'=f(cosx lnx+sinx/x)，在π时f=1、cosπ=−1、sinπ=0，值−lnπ。

**E0714 · 试卷 · `03-exams-historical.tex`：** y'=2+cosx≥1，可逆；逆一阶导(2+cosx)^(−1)再沿y求导得到sinx/(2+cosx)^3。

### 第7轮

**T0820 · 专题 · `02-topics-advanced.tex`：** y=coshx,y'=sinhx，sqrt(1+sinh²x)=coshx>0，弧长从−1至1为2sinh1=e−e^(−1)。

**T0764 · 专题 · `01-topics-foundations.tex`：** 0≤x≤1，−ln(1+xy)/y=−x+O(y)一致，故积分核一致趋xe^(−x)；∫₀¹xe^(−x)dx=1−2/e。

**T0819 · 专题 · `02-topics-advanced.tex`：** x∈[−1/2,1/2]时cosπx≥0且e^x>0，面积∫(e^x+cosπx)dx=e^(1/2)−e^(−1/2)+2/π。

**T0849 · 专题 · `02-topics-advanced.tex`：** 圆柱半径1，参数(cosθ,sinθ,z)侧面积元dθdz，高度1+cos²θ，故面积2π+π=3π。

**E0785 · 试卷 · `03-exams-historical.tex`：** f(g(y))=y给g'(a)=1/b；再求导f''(g)(g')²+f'(g)g''=0，于y=a得g''(a)=−c/b³，条件b≠0。

**E0844 · 试卷 · `03-exams-historical.tex`：** 球体x²+y²+(z−1)²≤1，球心z=1、体积4π/3，x平均0而z平均1，所以∭(x+z)dV=4π/3。

**E0791 · 试卷 · `03-exams-historical.tex`：** 在(1,1,−2)有方程成立，关于(y,z)的Jacobian行列式15≠0；求导1+y'−4z'=0、1+y'+z'=0，得y'=−1,z'=0。

**E0872 · 试卷 · `03-exams-historical.tex`：** cos(lnx)在0附近有界，反常积分绝对收敛；t=lnx后∫_(−∞)^1 e^t cost dt=[e^t(sint+cost)/2]边界，结果e(sin1+cos1)/2。

### 第8轮

**T0993 · 专题 · `02-topics-advanced.tex`：** x,y>0时z=x^y+y^x，偏导z_x=yx^(y−1)+y^x lny、z_y=x^y lnx+xy^(x−1)，在(1,1)均1，故dz=dx+dy。

**T0919 · 专题 · `02-topics-advanced.tex`：** x²+2x=(x+1)²−1，因此e^(x²+2x)=e^(−1)Σ(x+1)^(2n)/n!，收敛半径∞。

**T0922 · 专题 · `02-topics-advanced.tex`：** t=x−1；abs(t)<1绝对收敛、abs(t)>1项不趋零、t=±1均为带整体符号交错p级数且p>0，故收敛域[0,2]。

**T0935 · 专题 · `02-topics-advanced.tex`：** 周期2的f=2x+1在接合点右极限1、左极限5，分段光滑Fourier和为(1+5)/2=3。

**E0917 · 试卷 · `03-exams-historical.tex`：** P=2x²+a xy,Q=x²+3y²，P_y=ax,Q_x=2x；全平面单连通，恰当当且仅当a=2。

**E0920 · 试卷 · `03-exams-historical.tex`：** 对所有x有abs((−1)^n/(n²+x²))≤1/n²，故Weierstrass判别全R上一致绝对收敛。

**E0992 · 试卷 · `03-exams-historical.tex`：** 单位四分之一圆盘极坐标0≤r≤1、0≤θ≤π/2，被积r²乘Jacobian r，结果(π/2)(1/4)=π/8。

**E0939 · 试卷 · `03-exams-historical.tex`：** 分部积分∫₁^R lnx/x² dx=1−(1+lnR)/R，R→∞得1。

### 第9轮

**T1013 · 专题 · `02-topics-advanced.tex`：** 曲线L位于z=x，沿曲线dz=dx，xz dz=x²dx=d(x³/3)，闭合线积分0，不依赖方向。

**T1101 · 专题 · `02-topics-advanced.tex`：** u=x²y+y²z+z²x梯度在(1,1,1)为(3,3,3)，方向(1,2,1)单位化除sqrt6，点积12/sqrt6=2sqrt6。

**T1031 · 专题 · `02-topics-advanced.tex`：** P_y=ax,Q_x=2x，全平面上闭合且恰当的充要条件a=2。

**T1037 · 专题 · `02-topics-advanced.tex`：** 积分区域半径2第一象限四分之一圆盘，极坐标核r²、面积元rdrdθ，值(π/2)·(2⁴/4)=2π。

**E1091 · 试卷 · `03-exams-historical.tex`：** y'=1/(1+x²)+e^x>0，反函数处处可导，dx/dy=[e^x+1/(1+x²)]^(−1)。

**E1063 · 试卷 · `03-exams-historical.tex`：** abs(r)<1时Σn²r^n=r(1+r)/(1−r)³；r=−1/2得(−1/4)/(27/8)=−2/27，绝对收敛。

**E1138 · 试卷 · `03-exams-historical.tex`：** 速度sqrt(9a²cos⁴t sin²t+9a²sin⁴t cos²t)=3abs(a)sint cost，0≤t≤π/2，弧长3abs(a)/2。

**E1034 · 试卷 · `03-exams-historical.tex`：** 原ODE等价(y²/2)'=[ln(1+e^x)]'，初值令积分常数0，y²=2ln(1+e^x)；连续正初值选正根。

### 第10轮

**T1134 · 专题 · `02-topics-advanced.tex`：** 梯度在(1,1)为(2,4)，最快下降的单位方向−∇f/||∇f||=(−1,−2)/sqrt5。

**T1206 · 专题 · `02-topics-advanced.tex`：** 两法向(2,−4,2)与(1,1,1)独立，切向量叉积平行(1,0,−1)；过(1,−2,1)得到y=−2,x+z=2。

**T1228 · 专题 · `02-topics-advanced.tex`：** 沿(2t,t)，可微性给函数增量2·2t+t+o(abs(t))=5t+o(abs(t))，差商→5。

**T1137 · 专题 · `02-topics-advanced.tex`：** 置u=x+y+z，对x偏导F1(1+z_x)+(F2+F3)z_x=0，给定F1+F2+F3≠0，得z_x=−F1/(F1+F2+F3)。

**E1205 · 试卷 · `03-exams-historical.tex`：** 面积A=∫₀¹(1−x²)dx=2/3，x一阶矩∫₀¹x(1−x²)dx=1/4，横坐标3/8。

**E1197 · 试卷 · `03-exams-historical.tex`：** 周期2延拓在0左极限f(2−)=8、右极限f(0+)=2，Dirichlet平均值(8+2)/2=5。

**E1275 · 试卷 · `04-exams-current.tex`：** f=(x−1)/(x²−1)域R去掉±1，g=1/(x+1)域R去掉−1；定义域不同，虽在交域相同也不是同一函数。

**E1170 · 试卷 · `03-exams-historical.tex`：** P=1−y²,Q=x−2z,R=yz，curl=(R_y−Q_z,P_z−R_x,Q_x−P_y)=(z+2,0,1+2y)。

### 第11轮

**T1316 · 专题 · `02-topics-advanced.tex`：** f=sin(x+y+z)，梯度cos(x+y+z)(1,1,1)，混合二阶导数可交换，旋度恒为零。

**T1263 · 专题 · `02-topics-advanced.tex`：** z=sqrt(x²+y²)的梯度模方除原点外恒1，偏移半径2的圆盘不含原点，图形面积因子sqrt2，投影面积4π，结果4sqrt2π。

**T1284 · 专题 · `02-topics-advanced.tex`：** A=(x,e^y,xyz)，curlA=(∂yxyz−∂ze^y,∂zx−∂xxyz,∂xe^y−∂yx)=(xz,−yz,0)。

**T1271 · 专题 · `02-topics-advanced.tex`：** 对固定0≤y≤1，在x=y²拆分，∫₀¹abs(x−y²)dx=1/2−y²+y⁴；再积分∫₀¹=1/2−1/3+1/5=11/30。

**E1385 · 试卷 · `04-exams-current.tex`：** t=1/x→0+，sin t+cos t=1+t+O(t²)>0，幂的ln=ln(1+t+O(t²))/t→1，原极限e。

**E1305 · 试卷 · `04-exams-current.tex`：** 两侧极限皆0=f(0)故连续，左导数2右导数0不等，原点不可导，选A。

**E1394 · 试卷 · `04-exams-current.tex`：** Σk/n²=n(n+1)/(2n²)=(n+1)/(2n)→1/2。

**E1294 · 试卷 · `04-exams-current.tex`：** q=0时恒0；0<abs(q)<1时相邻绝对项比abs(q)(1+1/n)³→abs(q)<1，最终被公比ρ<1的几何序列控制，趋0。

### 第12轮

**T1439 · 专题 · `02-topics-advanced.tex`：** 三非齐次特解分别减去y3=−xe^(2x)得到两个线性无关齐次解e^(3x),e^x，故通解C1e^(3x)+C2e^x−xe^(2x)。

**T1421 · 专题 · `02-topics-advanced.tex`：** 置z=y'，z'−z=e^(2x)，z=e^(2x)+Ce^x，z(0)=1使C=0；积分y=e^(2x)/2+D，y(0)=1/2使D=0。

**T1405 · 专题 · `02-topics-advanced.tex`：** 矩阵[[1,2],[2,1]]特征根3、−1，特征向量(1,1)、(1,−1)，解C1e^(3x)(1,1)+C2e^(−x)(1,−1)。

**T1441 · 专题 · `02-topics-advanced.tex`：** 齐次根3、−1，特解x+1代回左边为−3x−5。通解C1e^(3x)+C2e^(−x)+x+1，初值C1+C2=0、3C1−C2=4给C1=1,C2=−1。

**E1418 · 试卷 · `04-exams-current.tex`：** x≥2时核O(x^(−3))绝对可积；部分分式1/x²+1/x−1/(x−1)，原函数−1/x+ln[x/(x−1)]，∞限0、2处−1/2+ln2，结果1/2−ln2。

**E1465 · 试卷 · `04-exams-current.tex`：** g=f−x²于[0,1]可导且g'=f'−2x≤0，中值定理给g(1)≤g(0)=0，故f(1)≤1。

**E1459 · 试卷 · `04-exams-current.tex`：** u=sin(1/x)在x0=2/π处u=1、u'=−cos(1/x)/x²=0；附近u>0且(u^u)'=u^u u'(lnu+1)，故导数0。

**E1481 · 试卷 · `04-exams-current.tex`：** r²=x²+y²，abs(f)=r²abs(sin(1/r²))≤r²，故连续且abs(f)/r≤r→0，原点可微、微分零；沿轴差商h sin(1/h²)→0。

## 未完成验收项目

- 100题学校原始PDF来源认证均为`needs-review`，本轮实际核读原卷PDF 0页；不得标注来源验证通过。
- 62个题槽跨源严格同文候选尚需实质语义去重，9题来源标题需另验。
- GitHub Actions整书XeLaTeX/PDF构建成功与否待真实CI核证；提交的Python守卫若未执行则不可声称脚本执行通过。结构扫描不是逐题数学证明。
