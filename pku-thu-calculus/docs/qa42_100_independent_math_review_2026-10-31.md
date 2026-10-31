# QA42 · 第三遍独立数学严格质检（100题槽）

- 日期：2026-10-31；唯一仓库`jackxiang0329-source/ruoshui-math-problem-archive`，仅`pku-thu-calculus`。
- 原始HEAD：`1063af7a56b43f9eab9ff9e18c917e14990b8449`；历史QA10—QA41共有**1506条复核记录／1495个唯一ID**，历史重复超额11条。
- QA42严格核读完整LaTeX题面与归档解答、函数条件/定义域、每题独立计算及证明，共**100个新且不重号题槽**，其中专题50，试卷50；原12轮前两轮各5专题5试卷，其余各4专题4试卷。
- 本批100个数学结论与归档答案相符，没有新发现必须修订原书TeX的数学错误；累计**1595/3031（52.62%）**，剩余**1436**。
- **来源未验收：**本批没有实际打开学校原始PDF（0页）；100题来源一律`needs-review`。59槽存在归一化同文候选，6槽标题提示民间、第三方、样卷等待核来源。无独立校方PDF认证，不把数学正确等同于来源真实。
- 整书XeLaTeX/PDF编译状态须以真实GitHub Actions为准；下面结构校验不等于数学证明。

## 四份原生TeX文件及Git blob SHA

| 文件 | 题答组数 | Git blob SHA |
|---|---:|---|
| `book/01-topics-foundations.tex` | 808 | `0da52b9560510b01f81976b51374838a85fe46de` |
| `book/02-topics-advanced.tex` | 692 | `bc8049784dee6d565e150e3715d72e6f3db1bbe2` |
| `book/03-exams-historical.tex` | 1273 | `18741541b32acdf8c22d78a4eec5a5ffff134a96` |
| `book/04-exams-current.tex` | 258 | `4901ebc6ff2201418b69d94587a04bcec46b7851` |

本轮实际在GitHub原生TeX上完成题答结构计数、100组原题与原答案原文匹配、四份原书Git blob SHA核对、第三遍历史ID去重与12轮分布核验。完整原文见[快照](../meta/qa42_100_full_question_answer_snapshot_2026-10-31.json)，机器状态见[台账](../meta/qa42_100_strict_math_checks_2026-10-31.json)。

## 逐题独立数学验算记录

### 原第1轮

**T0032（专题；`01-topics-foundations.tex`）**：非严格递增的逻辑式是∀x<y,f(x)≤f(y)；对全称命题取否定，得∃x<y满足f(x)>f(y)。如果术语约定严格递增，其否定才是∃x<y,f(x)≥f(y)，题目已明确采用非严格定义。

**T0094（专题；`01-topics-foundations.tex`）**：令r²=x²+y²>0，原底数1+r²>0。取对数得(x²+2)ln(1+r²)/r²；由ln(1+t)/t→1且x²→0，对数极限2，故二元极限e²，不依赖路径。

**T0110（专题；`01-topics-foundations.tex`）**：展开(2k−1)²=4k²−4k+1，利用Σk²=n(n+1)(2n+1)/6和Σk=n(n+1)/2，平方和=n(4n²−1)/3，除n³趋4/3。

**T0116（专题；`01-topics-foundations.tex`）**：x→0+时sinx>0且tan(x/2)>0。恒等(1−cosx)/sinx=tan(x/2)=(x/2)(1+O(x²))；幂的对数=[lnx−ln2+O(x²)]/lnx→1，因此极限e。

**T0076（专题；`01-topics-foundations.tex`）**：给定ε>0，取N使k≥N时|a_k|<ε/2。于是平均值的绝对值≤(Σ_{k<N}|a_k|)/n+ε/2；固定有限前缀项随n趋零，最终小于ε，故Cesàro均值趋0。

**E0114（试卷；`03-exams-historical.tex`）**：u=x²y+y²z+z²x的梯度=(2xy+z²,x²+2yz,y²+2zx)，在(1,1,1)为(3,3,3)。方向(1,2,1)单位化除√6，点积(3+6+3)/√6=2√6。

**E0025（试卷；`03-exams-historical.tex`）**：ln(1+x)=x−x²/2+x³/3+O(x⁴)，分子=−3x²/2+x³/3+O(x⁴)，分母sin(x²)=x²+O(x⁶)，故x≠0足够小时比值趋−3/2。

**E0036（试卷；`03-exams-historical.tex`）**：参数x=ln(1+t²),y=arctan t，导数x'=2t/(1+t²),y'=1/(1+t²)。当t≠0有dy/dx=y'/x'=1/(2t)；t=0时x'=0，不能以该商给出有限斜率。

**E0098（试卷；`03-exams-historical.tex`）**：设h=x+1，则x²+2x=h²−1，e^(x²+2x)=e^−1·e^(h²)=e^−1Σ_{n≥0}h^(2n)/n!；指数级数对全部实数收敛。

**E0014（试卷；`03-exams-historical.tex`）**：根值判别使系数[n(n−1)]^(1/n)→1，幂级数半径R=1。端点x=±1时项的模n(n−1)不趋零，均发散；收敛域(−1,1)。

### 原第2轮

**T0223（专题；`01-topics-foundations.tex`）**：对固定0≤x<1，x^n→0得f=1；x=1得f=1/2；x>1时x^n→∞得f=0。仅在1左右极限1和0不同，属于跳跃间断，域端0处右连续。

**T0187（专题；`01-topics-foundations.tex`）**：r=√(x²+y²)→0+，r²>0。取对数x²ln(r²)=2x²lnr，绝对值≤2r²|lnr|→0；原表达式趋e^0=1，任何路径相同。

**T0188（专题；`01-topics-foundations.tex`）**：分段各自连续，拼点0左极限e^0=1，右极限和f(0)同为α；连续充要α=1，其他点不存在拼接问题。

**T0201（专题；`01-topics-foundations.tex`）**：x近0基数(1+tanx)/(1+sinx)>0；tanx−sinx=O(x³)，由ln在1附近Lipschitz可知ln(1+tanx)−ln(1+sinx)=O(x³)，除sinx∼x趋0，故幂极限1。

**T0210（专题；`01-topics-foundations.tex`）**：x→0+时1−cosx=x²/2(1+O(x²))>0，幂的对数=[2lnx−ln2+O(x²)]/lnx→2，故原极限e²。

**E0217（试卷；`03-exams-historical.tex`）**：在a≠0、原函数G(u)=sinu/u连续延拓的区间，令u=x/a，则∫f(x/a)dx=aG(x/a)+C=a² sin(x/a)/x+C，在x=0按连续延拓值a理解。

**E0253（试卷；`03-exams-historical.tex`）**：展开球内核x²+y²−2z²−2x+2y+2。单位球旋转对称使x²,y²,z²积分相等，前三项总0；奇线性项抵消，余2乘球体积4π/3得8π/3。

**E0140（试卷；`03-exams-historical.tex`）**：令非齐次线性算子L，L[y1]=L[y2]=L[y3]=g，故L[y2−y1]=L[y3−y1]=0。题设差的线性无关说明它们是二阶齐次基本解，通解y1+C1(y2−y1)+C2(y3−y1)。

**E0219（试卷；`03-exams-historical.tex`）**：在x≠0且a+x^n≠0的连通区间，1/[x(a+x^n)]=1/(ax)−x^(n−1)/[a(a+x^n)]。积分=(1/a)ln|x|−(1/(an))ln|a+x^n|+C=(1/(an))ln|x^n/(a+x^n)|+C。

**E0171（试卷；`03-exams-historical.tex`）**：f(a)=0且f可导，f(a+h)=f'(a)h+o(h)。正向|f(a+h)|/h→|f'(a)|，负向→−|f'(a)|；|f|可导使两者相等，故f'(a)=0。

### 原第3轮

**T0361（专题；`01-topics-foundations.tex`）**：对x²+y²+sinx+siny=1隐求导得2x+cosx+(2y+cosy)y'=0；在正则分支2y+cosy≠0时y'=−(2x+cosx)/(2y+cosy)。

**T0302（专题；`01-topics-foundations.tex`）**：记Q(x)=∏_{k=1}^{2020}(x+k)，P=xQ。乘积求导P'(0)=Q(0)=2020!，其他项含x在0消失。

**T0362（专题；`01-topics-foundations.tex`）**：y=sinx+e^x得dy=(cosx+e^x)dx。若cosx+e^x≠0，由逆函数定理局部可逆，dx=dy/(cosx+e^x)；不将局部结论宣称为全局。

**T0323（专题；`01-topics-foundations.tex`）**：令h=1/n→0+，则n[f(a)−f(a+1/n)]=−[f(a+h)−f(a)]/h→−f'(a)，只需f在a可导。

**E0267（试卷；`03-exams-historical.tex`）**：r>0时∇r=(x/r,y/r,z/r)，其旋度0；余场(z,x,y)的旋度=(∂y y−∂z x,∂z z−∂x y,∂x x−∂y z)=(1,1,1)。

**E0343（试卷；`03-exams-historical.tex`）**：x²−2x−3=(x−3)(x+1)，负值集合为开区间(−1,3)，下确界−1，不必属于集合。

**E0302（试卷；`03-exams-historical.tex`）**：柱面底圆(x−1)²+y²=1，参数x=1+cost,y=sint，弧长元dt，z从0到x²+y²=2+2cost≥0，因此侧面积∫₀^{2π}(2+2cost)dt=4π。

**E0281（试卷；`03-exams-historical.tex`）**：隐方程x²−xy+y²=1，点(1,0)正则（F_y=−1）。一阶2x−y+(−x+2y)y'=0得y'(1)=2；二阶2−2y'+2(y')²+(−x+2y)y''=0，得y''(1)=6。z=x²+y²，z''=2+2(y')²+2yy''，故z''(1)=10。

### 原第4轮

**T0468（专题；`01-topics-foundations.tex`）**：u=sin2x=2x+O(x³)，因ln(1+t)=t+O(t²)，积分0到u为u²/2+O(u³)=2x²+O(x³)；1−cosx=x²/2+O(x⁴)，两侧极限为4。

**T0436（专题；`01-topics-foundations.tex`）**：设t=b/a>1，H(t)=lnt−2(t−1)/(t+1)，H(1)=0，H'(t)=1/t−4/(t+1)²=(t−1)²/[t(t+1)²]>0，所以H(t)>0，严格不等式成立。

**T0479（专题；`01-topics-foundations.tex`）**：将sin(sinx)=sinx−(sinx)³/6+O(x⁵)，故sinx−sin(sinx)=x³/6+O(x⁵)，x近0非零时分母不为零，所求x³/分母→6。

**T0496（专题；`01-topics-foundations.tex`）**：xsinx=x²+O(x⁴)，所以√(1+xsinx)=1+x²/2+O(x⁴)，cosx=1−x²/2+O(x⁴)，分子=x²+O(x⁴)，比值→1；根号近零实值。

**E0421（试卷；`03-exams-historical.tex`）**：对于三阶常系数齐次线性ODE，解x²e^(2x)意味着特征根2的重数至少3；阶数恰3，三个基本解e^(2x)、xe^(2x)、x²e^(2x)，通解e^(2x)(C1+C2x+C3x²)。

**E0417（试卷；`03-exams-historical.tex`）**：V=(x+y+z,xy+yz+zx,xyz)，散度P_x+Q_y+R_z=1+(x+z)+xy。

**E0422（试卷；`03-exams-historical.tex`）**：椭圆关于x,y轴对称，(3x+2y+1)²展开的6xy,6x,4y项弧长积分皆为0；由x²/4+y²/9=1得9x²+4y²=36，原积分=(36+1)×周长a=37a。

**E0394（试卷；`03-exams-historical.tex`）**：在(1,−1,2)球面切平面为x−y+2z=6，抛物面z−x²−y²=0切平面2x−2y−z=2。两法向(2,−2,4),(−2,2,1)不平行，交线由这两线性方程确定且穿过指定点。

### 原第5轮

**T0580（专题；`01-topics-foundations.tex`）**：x→+∞，arctanx=π/2−arctan(1/x)=π/2−1/x+O(x^−3)，所以x arctanx=(π/2)x−1+O(x^−2)，渐近线y=πx/2−1。

**T0593（专题；`01-topics-foundations.tex`）**：f(0)=0且在0<|x|<1有f=x²ln|x|<0，所以0为严格局部极大点。非零驻点满足2ln|x|+1=0且在±e^(−1/2)为局部极小，故极大点只有0。

**T0514（专题；`01-topics-foundations.tex`）**：x→0+时sinx/x>0，ln(sinx/x)=−x²/6+O(x⁴)；乘指数x得−x³/6+O(x⁵)，取exp得(sinx/x)^x=1−x³/6+O(x⁵)，比值极限1/6。

**T0592（专题；`01-topics-foundations.tex`）**：x→±∞有exp(1/(2x))=1+1/(2x)+O(1/x²)，乘(x+1)得x+3/2+O(1/x)，斜渐近线y=x+3/2。x→0+时乘子exp(1/(2x))→∞，故x=0右侧竖直渐近线；x→0−时值趋0。

**E0624（试卷；`03-exams-historical.tex`）**：x≠±1时(x²+x)/(x²−1)=x/(x−1)，所以x=1为竖直渐近线、y=1为双端水平渐近线；x=−1仅可去缺点，没有竖直渐近线，共两条。

**E0522（试卷；`03-exams-historical.tex`）**：梯度记(A,B)，沿(1,1)/√2的方向导数√2/2给A+B=1；沿(3/5,4/5)导数1/5给3A+4B=1，解B=−2,A=3，故f_x(P0)=3。

**E0599（试卷；`03-exams-historical.tex`）**：f_x=2x+y、f_y=x+2y，在(−1,1)为(−1,1)≠0，增长最快方向为正梯度方向，其单位化为(−1,1)/√2。

**E0521（试卷；`03-exams-historical.tex`）**：r²=x²+y²，r≠0时f=(x+y)sin(1/r²)，f_x=sin(1/r²)−(x+y)(2x/r⁴)cos(1/r²)；在(1,0)为sin1−2cos1。

### 原第6轮

**T0689（专题；`01-topics-foundations.tex`）**：I=∫₀^π xsin²x dx；作x↦π−x，I=∫₀^π(π−x)sin²x dx，故2I=π∫₀^πsin²x dx=π·π/2，I=π²/4。

**T0750（专题；`01-topics-foundations.tex`）**：由原函数求导f=e^x(cosx−sinx)。g=e^−x f=cosx−sinx，e^−x(f'−2f)=g'−g=−2cosx，积分−2sinx+C。

**T0708（专题；`01-topics-foundations.tex`）**：I(y)=y∫_y^{y²}e^(x²)dx，乘积和Leibniz给I'(y)=∫_y^{y²}e^(x²)dx+y[2y e^(y⁴)−e^(y²)]；在y=1前项0，后项e。

**T0725（专题；`01-topics-foundations.tex`）**：原函数G(u)=sinu/u按0处连续延拓，a≠0。u=x/a代换得∫f(x/a)dx=aG(x/a)+C=(a²/x)sin(x/a)+C，x=0按延拓理解。

**E0757（试卷；`03-exams-historical.tex`）**：I(y)=∫_y^{y²}e^(x² y)dx，求导上限贡献2y e^(y⁵)，下限−e^(y³)，参数内导∫_y^{y²}x²e^(x²y)dx；y=1积分区间退化，结果2e−e=e。

**E0669（试卷；`03-exams-historical.tex`）**：Euler方程x²y''−xy'+y=0的指数特征(m−1)²=0，x>0通解x(C1+C2lnx)。y(1)=1给C1=1，y'(1)=0给C1+C2=0，得x−xlnx。

**E0680（试卷；`03-exams-historical.tex`）**：已知f=e^x(cosx−sinx)，f'−2f=−2e^xcosx，乘e^−x积分−2sinx+C。

**E0723（试卷；`03-exams-historical.tex`）**：令r²=x²+y²→∞。分母x²−xy+y²≥r²/2，分子|x+y|≤√2r，所以商模≤2√2/r→0，极限0。

### 原第7轮

**T0779（专题；`01-topics-foundations.tex`）**：1−cos2x=2sin²x，故√(1−cos2x)=√2|sinx|。abs(sinx)每π一周期积分2，0到100π恰100周期，结果200√2。

**T0866（专题；`02-topics-advanced.tex`）**：令p=1−2a，交错Σ(−1)^n/n^p收敛当p>0，而其绝对级数Σ1/n^p收敛当p>1；条件收敛恰0<p≤1，即0≤a<1/2。

**T0776（专题；`01-topics-foundations.tex`）**：x=tan t，t∈[0,π/2)，dx=sec²t dt，(1+x²)^−3/2=cos³t，积变∫₀^(π/2)costdt=1，尾部∼x^−3保证反常收敛。

**T0868（专题；`02-topics-advanced.tex`）**：b_n=ln(1+1/n)>0且严格递减到0，交错判别保证收敛；绝对级数Σln[(n+1)/n]=ln(N+1)→∞，故条件收敛。

**E0793（试卷；`03-exams-historical.tex`）**：x,y,z∈(0,π/2)，lnsin t严格凹，Jensen给Σlnsin(x_i)≤3lnsin(π/6)，故u≤1/8且仅x=y=z=π/6等号。因约束域内各sin>0且接近边界一变量→0时u→0，0仅下确界、不取到，故没有最小值。

**E0796（试卷；`03-exams-historical.tex`）**：球内径向ρ∈[0,1]，(x²+y²+z²)^(3/2)=ρ³，球坐标积分4π∫₀¹ρ²√(1−ρ³)dρ。置t=ρ³，变(4π/3)∫₀¹√(1−t)dt=8π/9。

**E0779（试卷；`03-exams-historical.tex`）**：u=(1+x)/(1−x)，u'=2/(1−x)²，在x=1/2时u=3、u'=8。f'(3)=arctan√3=π/3，链式法则给8π/3；x接近1/2时u>0。

**E0880（试卷；`03-exams-historical.tex`）**：x≥1有0<f'(x)=1/(x²+f(x)²)≤1/x²，故f严格递增，f(x)≤f(1)+∫₁^x t^−2dt=2−1/x<2，单调有上界故有限极限存在。

### 原第8轮

**T0892（专题；`02-topics-advanced.tex`）**：所有实x有abs((−1)^n/(n²+x²))≤1/n²，∑1/n²收敛；Weierstrass M判别给全实轴一致绝对收敛。

**T0929（专题；`02-topics-advanced.tex`）**：对|r|<1，Σn²r^n=r(1+r)/(1−r)³（由几何级数两次逐项求导）。取r=−1/2，得(−1/4)/(27/8)=−2/27，绝对收敛可代值。

**T0896（专题；`02-topics-advanced.tex`）**：幂级数|x|<1内可逐项导，S'=Σ_{n≥2}x^(n−1)/(n−1)=Σ_{k≥1}x^k/k=−ln(1−x)。x=1/2得ln2。

**T0953（专题；`02-topics-advanced.tex`）**：所给奇延拓的Fourier形式S(x)=Σb_n sin(nπx)，在x=−1每项sin(−nπ)=0，所以所有部分和=0且和0；也符合周期跳点左右均值。

**E0989（试卷；`03-exams-historical.tex`）**：x→0+时abs[xlnx/(1+x²)²]≤C x abs(lnx)可积；x→∞时为O(lnx/x³)可积，故两端绝对收敛、I存在。

**E0928（试卷；`03-exams-historical.tex`）**：积分域半径2第一象限圆盘，极坐标r∈[0,2],θ∈[0,π/2]，被积x²+y²=r²、Jacobian r，积分(π/2)∫₀²r³dr=(π/2)·4=2π。

**E0950（试卷；`03-exams-historical.tex`）**：置u=x+1，ln√u=(1/2)lnu；积分从1至4为(1/2)∫u lnu du=[u² lnu/4−u²/8]₁⁴=4ln4−15/8。

**E0913（试卷；`03-exams-historical.tex`）**：r²=x²+y²>0时∂xx lnr²=2(y²−x²)/r⁴、∂yy lnr²=2(x²−y²)/r⁴，相加0，在(1,1)定义良好，Δf=0。

### 原第9轮

**T1089（专题；`02-topics-advanced.tex`）**：令u=x²+xy+y²，z=f(u)，z_y=f'(u)(x+2y)，在(1,1)有u=3、系数3，故z_y=3f'(3)，C²条件充分。

**T1023（专题；`02-topics-advanced.tex`）**：积分区域0≤y≤x≤π，Fubini换序为∫₀^π (sinx/x)(∫₀^xdy) dx=∫₀^π sinx dx=2，x=0可连续延拓且无奇性。

**T1072（专题；`02-topics-advanced.tex`）**：r(t)=(e^t,2sint+cost,1+e^(3t))，r(0)=(1,1,2)、r'(0)=(1,2,3)≠0，所以切线(1,1,2)+s(1,2,3)。

**T1068（专题；`02-topics-advanced.tex`）**：x≠0时z=xy+f(y/x)，z_x=y−f'(y/x)y/x²，z_y=x+f'(y/x)/x，在(1,0)由f'(0)=1得(0,2)，故dz=2dy。

**E1060（试卷；`03-exams-historical.tex`）**：v=y'满足v'=−2xv²,v(0)=0；右端关于v多项式局部Lipschitz，零解v≡0按唯一性是唯一解；y(0)=1给y≡1。

**E1032（试卷；`03-exams-historical.tex`）**：e^t−1随t同号；x≥0直接积分e^t−1得e^x−1−x；x<0时在[t=x,0]有abs(e^t−1)=1−e^t，积分0到x得x+1−e^x（为负），分段符号正确。

**E1049（试卷；`03-exams-historical.tex`）**：由d/dx arctanx=1/(1+x²)得xf(x)=1/(1+x²)，故x≠0时f(x)=1/[x(1+x²)]，1/f=x+x³，积分x²/2+x⁴/4+C，仅在f非零定义区间。

**E1071（试卷；`03-exams-historical.tex`）**：x→+∞时实立方根(1−x³)^(1/3)=−x(1−x^−3)^(1/3)=−x+1/(3x²)+O(x^−5)，表达式有有限极限仅a=−1，且此时极限0。

### 原第10轮

**T1196（专题；`02-topics-advanced.tex`）**：对(x,y)≠0，abs(sin(x²y)/(x²+y²))≤x²abs(y)/(x²+y²)≤abs(y)→0，与g(0,0)=0一致，原点连续。

**T1230（专题；`02-topics-advanced.tex`）**：u=x−y,v=x−z，∇u=(1,−1,0)、∇v=(1,0,−1)，链式法则∇w=f_u∇u+f_v∇v=(f_u+f_v,−f_u,−f_v)（在(u,v)评价）。

**T1240（专题；`02-topics-advanced.tex`）**：f=xy³/(x²+y²)，非原点abs f=abs(xy)·y²/(x²+y²)≤abs(xy)≤(x²+y²)/2→0，等于f(0,0)，故连续。

**T1221（专题；`02-topics-advanced.tex`）**：F1=z−x²−y²，F2=2x²y+2y−z²，在(1,1,2)满足方程且梯度分别(−2,−2,1),(4,4,−4)，独立。切平面分别−2(x−1)−2(y−1)+(z−2)=0、4(x−1)+4(y−1)−4(z−2)=0，交线化为x+y=2,z=2。

**E1174（试卷；`03-exams-historical.tex`）**：线段参数x=−1+2t,y=2t,t∈[0,1]，弧长元√(2²+2²)dt=2√2dt，x+2y=−1+6t，积分2√2[−t+3t²]₀¹=4√2。

**E1199（试卷；`03-exams-historical.tex`）**：绝对收敛指数级数，令m=n+1，∑_{n≥1}2^n/(n+1)!=(1/2)∑_{m≥2}2^m/m!=(e²−1−2)/2=(e²−3)/2。

**E1200（试卷；`03-exams-historical.tex`）**：h=x−2，1/(1−x)=−1/(1+h)=Σ_{n≥0}(−1)^(n+1)h^n在|h|<1。h=±1时通项不趋零，所以精确实收敛区间(1,3)。

**E1218（试卷；`03-exams-historical.tex`）**：P=xy²,Q=x²y，P_y=2xy=Q_x，全平面势函数Φ=x²y²/2。沿从(0,0)到(1,2)线积分Φ(1,2)−Φ(0,0)=2，不受路径影响。

### 原第11轮

**T1278（专题；`02-topics-advanced.tex`）**：圆柱底圆(x−1)²+y²=1，参数x=1+cost,y=sint，弧长元dt；上界z=x²+y²=2+2cost≥0，底z=0，侧面积∫₀^(2π)(2+2cost)dt=4π。

**T1324（专题；`02-topics-advanced.tex`）**：原两项y积分区域合为单位圆盘x²+y²≤1，按先dy后dx为∫_{x=−1}^1∫_{y=−√(1−x²)}^{√(1−x²)}f(x,y)dydx；若f可积由Fubini成立。

**T1285（专题；`02-topics-advanced.tex`）**：双抛物面相交于r²=1；高度(2−r²)−r²=2−2r²，核r²，体积积分2π∫₀¹r³(2−2r²)dr=4π(1/4−1/6)=π/3。

**T1313（专题；`02-topics-advanced.tex`）**：锥面z=r（顶点仅测度零）面积因子√(1+|∇r|²)=√2；投影圆盘r≤√2，xy,yr,xr在对称域积分因奇性均0，常数1贡献√2·π(√2)²=2√2π。

**E1291（试卷；`04-exams-current.tex`）**：ln(1+h)于h=0线性近似h=0.002；对h>0利用h−h²/2≤ln(1+h)≤h，得0.001998≤ln1.002≤0.002，近似0.002且有误差上界2×10^−6。

**E1311（试卷；`04-exams-current.tex`）**：第一个无穷极限迫使多项式最高次数≤3且三次系数2、二次系数1，所以f=2x³+x²+cx+d；第二个极限f(x)/x→2要求d=0,c=2，得f=2x³+x²+2x。

**E1338（试卷；`04-exams-current.tex`）**：反例f(0)=0且f(x)=1(x≠0)，0为严格局部乃至全局极小点，却极限1≠f(0)，所以极值不蕴含点连续，更不蕴含邻域处处连续。

**E1313（试卷；`04-exams-current.tex`）**：g(t)=t^(1/3)，t0=1000，g(1000)=10，g'(1000)=1/(3·100)=1/300。线性增量−4/300，近似9.986666…，三位小数9.987。

### 原第12轮

**T1468（专题；`02-topics-advanced.tex`）**：三阶常系数齐次方程有解x²e^(2x)，根2必须至少三重；总阶数3故恰三重，基本解e^(2x),xe^(2x),x²e^(2x)，通解e^(2x)(C1+C2x+C3x²)。

**T1417（专题；`02-topics-advanced.tex`）**：常值解y=0须单列。对y≠0取z=1/y，因y'−y=y²，z'=−y'/y²=−z−1，故z'+z=−1，积分z=Ce^−x−1，非零解y=1/(Ce^−x−1)，只在分母非零的区间；C=0包括y=−1。

**T1424（专题；`02-topics-advanced.tex`）**：令v=y'，v'=−2xv²,v(0)=0，右端局部Lipschitz使唯一v≡0，积分y常数，用y(0)=1得唯一y≡1。

**T1452（专题；`02-topics-advanced.tex`）**：二阶线性算子L的三个非齐次解y1,y2,y3差满足齐次L[u]=0；题设y2−y1和y3−y1独立，构成齐次基解，通解y1+C1(y2−y1)+C2(y3−y1)。

**E1458（试卷；`04-exams-current.tex`）**：x→+∞提取分子x^(3/5)，除x+1得x^(−2/5)[(1+10/x+20/x³)^(1/5)/(1+1/x)]，括号趋1，结果0。

**E1484（试卷；`04-exams-current.tex`）**：x>0且x→∞有π/2−arctanx=arctan(1/x)∼1/x>0，取幂对数ln(arctan(1/x))/lnx=(−lnx+o(1))/lnx→−1，极限e^−1。

**E1478（试卷；`04-exams-current.tex`）**：r=√(x²+y²)>0，u_x=f'(r)x/r，u_xx=f''(r)x²/r²+f'(r)(1/r−x²/r³)；对y同理，相加使用x²+y²=r²得Δu=f''(r)+f'(r)/r，仅r>0。

**E1428（试卷；`04-exams-current.tex`）**：在|x|<1，sin(x²)≥0；除原点外且分母非零时abs[x y²/(y²+sin(x²))]≤abs(x)→0。原点定义0不会改变极限，故极限0。

## 后续必须补充的验收

- 所有100题的原学校试卷PDF本批打开0页，来源真实性标记`needs-review`；6个来源标题提示非官方、样卷或待证材料。
- 59个跨来源完全归一化文本相同的题槽仍需语义去重及原卷认证；不等于独立真题数。
- 当前批次没有整书XeLaTeX/PDF已成功编译的证据；脚本只有实际成功执行才可宣称执行通过。
