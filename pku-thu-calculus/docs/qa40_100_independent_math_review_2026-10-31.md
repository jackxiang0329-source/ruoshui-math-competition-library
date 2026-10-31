# QA40：100题第三遍严格独立数学质检（2026-10-31）

## 结果

唯一GitHub仓库：`jackxiang0329-source/ruoshui-math-problem-archive`，目录`pku-thu-calculus`。

已从最新main `2bc4ef0f63ea046b1e79843ab96d5b992da41d68` 读取README、四份原书TeX、QA10—QA39历史验算记录；共1306条历史记录、1295个唯一题槽（历史11条重复超额）。本轮严格核读**100个历史未验算题槽**的完整原生LaTeX题面及归档答案，独立核算条件、定义域、端点、推导过程。专题50，试卷50，原12轮前2轮每轮各5专题5试卷，后10轮每轮各4专题4试卷。数学计算结果100项与归档相符，无新增原书TeX勘误。**累计1395/3031，剩余1636。**

原校试卷PDF本轮实际打开**0页**，100槽均保留来源的`needs-review`；**69个**题槽有跨来源严格归一化同文候选，不能据此声称100道独立真实校卷真题。未完成校方原卷来源核证、跨源语义去重或整书PDF验收。

## 源文件与回放结构检查

| 文件 | 题目/答案组数 | Git blob SHA |
|---|---:|---|
| `book/01-topics-foundations.tex` | 808 | `0da52b9560510b01f81976b51374838a85fe46de` |
| `book/02-topics-advanced.tex` | 692 | `bc8049784dee6d565e150e3715d72e6f3db1bbe2` |
| `book/03-exams-historical.tex` | 1273 | `18741541b32acdf8c22d78a4eec5a5ffff134a96` |
| `book/04-exams-current.tex` | 258 | `4901ebc6ff2201418b69d94587a04bcec46b7851` |

本次已在原生TeX正文执行计数与题答配对，逐题原文快照匹配、历史ID排除及12轮分配检查。该结构匹配**不是数学证明**；数学证明依据见下文逐题推算。新提交的结构守卫脚本只有在实际成功运行后才能报告其执行通过。

## 逐题独立数学复算

### 原第1轮

**T0096（专题，`01-topics-foundations.tex`）**：有理化得n−√(n²+n)=−1/(1+√(1+1/n))→−1/2。

**T0079（专题，`01-topics-foundations.tex`）**：Σk³=n²(n+1)²/4、Σk²=n(n+1)(2n+1)/6；商化为3(n+1)/[2(2n+1)]→3/4。

**T0097（专题，`01-topics-foundations.tex`）**：e^x+sinx=1+2x+O(x²)>0，幂的对数ln(e^x+sinx)/x→2，极限e²。

**T0087（专题，`01-topics-foundations.tex`）**：t=1/x→0+，sin t+cos t=1+t+O(t²)>0，原幂对数ln(1+t+O(t²))/t→1，故e。

**T0080（专题，`01-topics-foundations.tex`）**：ln a_n=ln n/n，导数(1−ln t)/t²，t≥3下降；比较a₃>a₂由9>8，a₂>a₁，最大a₃=³√3。

**E0022（试卷，`03-exams-historical.tex`）**：ln(1−sinx)=−x+O(x²)，sin2x=2x+O(x³)，商趋−1/2，指数极限e^{−1/2}，近0真数为正。

**E0027（试卷，`03-exams-historical.tex`）**：平方根展开分子−x²/4+O(x⁴)，分母x²/2+O(x⁴)，比趋−1/2。

**E0109（试卷，`03-exams-historical.tex`）**：x+y≠0下设v=(x−y)/(x+y)，dv=2(y dx−x dy)/(x+y)²；1+v²=2(x²+y²)/(x+y)²，du=dv/(1+v²)即原解。

**E0117（试卷，`03-exams-historical.tex`）**：参数(t,t²,t³)速度(1,2t,3t²)，与平面法向(1,3,3)内积(1+3t)²=0，t=−1/3，点(−1/3,1/9,−1/27)。

**E0057（试卷，`03-exams-historical.tex`）**：正坐标四面体体积1/6；场(x,y,z)散度3，由外向Gauss通量3×1/6=1/2。

### 原第2轮

**T0198（专题，`01-topics-foundations.tex`）**：P(2)=4+2a+b=0保证有理极限有限；极限P'(2)=4+a=5，解a=1,b=−6，和−5。

**T0238（专题，`01-topics-foundations.tex`）**：x→0+时1−cos√x=x/2+O(x²)，右极限1/(2a)，左值1；a≠0且连续要求a=1/2。

**T0245（专题，`01-topics-foundations.tex`）**：r²=x²+y²，正底数幂的对数=(x²+2)ln(1+r²)/r²→2，原极限e²。

**T0182（专题，`01-topics-foundations.tex`）**：右侧e^{1/x}→∞使商→0，左侧e^{1/x}→0使商→1/2；两单侧极限有限而不同，跳跃间断。

**T0218（专题，`01-topics-foundations.tex`）**：cosx>0于0附近，lncosx=−x²/2+O(x⁴)，sin²x=x²+O(x⁴)，幂对数趋−1/2，极限e^{−1/2}。

**E0214（试卷，`03-exams-historical.tex`）**：0端核∼x^{1−p}要求p<2；∞端核∼(lnx)x^{1−2p}要求p>1，故且仅故1<p<2收敛。

**E0243（试卷，`03-exams-historical.tex`）**：z=xy的法向(y,x,−1)与给定平面法向(1,3,1)平行；比例−1，得y=−1,x=−3,z=3。

**E0174（试卷，`03-exams-historical.tex`）**：nln(1−1/(2n+1))=−n/(2n+1)+O(1/n)→−1/2，指数极限e^{−1/2}。

**E0210（试卷，`03-exams-historical.tex`）**：每个[k,k+1)上x−⌊x⌋=x−k积分1/2；100段合计50，端点无影响。

**E0164（试卷，`03-exams-historical.tex`）**：多项式除法f=2x−2+(2+e^{−x})/(1+x)，x→+∞余项→0，斜渐近线y=2x−2。

### 原第3轮

**T0301（专题，`01-topics-foundations.tex`）**：F=x²+y²+lnx+siny−1，在(1,0)有F=0,F_x=3,F_y=1≠0；斜率−3，切线3x+y=3，需x>0。

**T0329（专题，`01-topics-foundations.tex`）**：Leibniz求(x²e^x)十阶在0值，只有x²的二阶导数不为0；binom(10,2)×2!=90。

**T0344（专题，`01-topics-foundations.tex`）**：x−sinx=x³/6+O(x⁵)，|x−sinx|/x=O(x²)→0，故f'(0)=0。

**T0295（专题，`01-topics-foundations.tex`）**：|x|<1时ln[(1+x)/(1−x)]=ln(1+x)−ln(1−x)，导数1/(1+x)+1/(1−x)=2/(1−x²)。

**E0276（试卷，`03-exams-historical.tex`）**：两方程微分得到1+y'+z'=0及x+yy'+zz'=0，消z'得(y−z)y'=z−x；y≠z，导数(z−x)/(y−z)。

**E0304（试卷，`03-exams-historical.tex`）**：P_y=2x^k e^{2y}，Q_x=2xe^{2y}；x>0半平面全域相等仅k=1，半平面单连通保证路径无关。

**E0308（试卷，`03-exams-historical.tex`）**：半径a>0球体积4πa³/3，径向场散度3，外向Gauss通量4πa³。

**E0287（试卷，`03-exams-historical.tex`）**：Leibniz：上端cosy导数−siny乘e^{ycos²y}，减下端siny导数cosy乘e^{ysin²y}，另加∫x²e^{x²y}dx。

### 原第4轮

**T0388（专题，`01-topics-foundations.tex`）**：x'=e^t+2t，y'=e^t(sint+cost)，仅x'≠0时dy/dx=e^t(sint+cost)/(e^t+2t)。

**T0477（专题，`01-topics-foundations.tex`）**：x=1处分子和分母均0，分子一阶导−4/3、分母导−4/3非零；洛必达极限1，根式邻域实值。

**T0476（专题，`01-topics-foundations.tex`）**：ln(1+tan²x)=−2lncosx，−2lncosx=x²+x⁴/6+O(x⁶)，故极限1/6。

**T0471（专题，`01-topics-foundations.tex`）**：sinx=x−x³/6+O(x⁵)，sin^{-2}x=x^{-2}+1/3+O(x²)，相减极限1/3。

**E0451（试卷，`03-exams-historical.tex`）**：x,y→+∞时0<xy/(x²+y²)≤1/2、ln(xy)→∞，原式≤2^{-ln(xy)}→0。

**E0502（试卷，`03-exams-historical.tex`）**：正无穷时底数x²/(x²+x−6)=1−1/x+O(x⁻²)>0，幂的对数趋−1，极限e⁻¹。

**E0478（试卷，`03-exams-historical.tex`）**：∇e^{x+y+z}=e^{x+y+z}(1,1,1)，混合二阶偏导可交换，curl∇f=0。

**E0393（试卷，`03-exams-historical.tex`）**：切点(1,0,0)，r_u=(1,0,0)，r_v=(1,1,1)，法向叉积(0,−1,1)非零，平面y=z。

### 原第5轮

**T0555（专题，`01-topics-foundations.tex`）**：[0,1]最大x−x³为2/(3√3)；[1,2]函数x³−x单调增，最大f(2)=6；比较全局最大6。

**T0558（专题，`01-topics-foundations.tex`）**：ln(2+1/x)=ln2+1/(2x)+O(x⁻²)，所以y=xln2+1/2+O(1/x)，渐近线y=xln2+1/2。

**T0586（专题，`01-topics-foundations.tex`）**：e^{1/x}=1+1/x+O(x⁻²)，故(2x−1)e^{1/x}=2x+1+O(x⁻¹)，双端同一直线y=2x+1。

**T0509（专题，`01-topics-foundations.tex`）**：sin²x=x²−x⁴/3+O(x⁶)，所以1/sin²x=1/x²+1/3+O(x²)，差趋−1/3。

**E0593（试卷，`03-exams-historical.tex`）**：菱形|x|+|y|≤1关于y反射对称，ye^{x^{10}}奇核积分0；菱形面积2，结果2。

**E0597（试卷，`03-exams-historical.tex`）**：e^x cosy=(1+x+x²/2+O(x³))(1−y²/2+O(y⁴))=1+x+(x²−y²)/2+o(x²+y²)。

**E0637（试卷，`03-exams-historical.tex`）**：先对固定实x取t→∞，(1+1/t)^{2xt}→e^{2x}，f(x)=xe^{2x}，导数e^{2x}(1+2x)。

**E0618（试卷，`03-exams-historical.tex`）**：1+1/x>0要求x>0或x<−1；ln f=xln(1+1/x)，导数ln(1+1/x)−1/(x+1)，乘f得到原式。

### 原第6轮

**T0738（专题，`01-topics-foundations.tex`）**：sinx−sin³x=sinx cos²x于[0,π]非负，根式√sinx|cosx|；对称化2∫₀^{π/2}√sinx cosx dx=4/3。

**T0695（专题，`01-topics-foundations.tex`）**：设A=∫₀²f，则f=x³+A，回代A=4+2A，A=−4，故f=x³−4。

**T0741（专题，`01-topics-foundations.tex`）**：t=tanx，积分变∫₀¹dt/(t²+3)=arctan(1/√3)/√3=π/(6√3)。

**T0687（专题，`01-topics-foundations.tex`）**：和为(1/n)Σ_{k=1}^n1/(1+3k/n)，右端点黎曼和趋∫₀¹dt/(1+3t)=ln4/3。

**E0668（试卷，`03-exams-historical.tex`）**：齐次根1和2，受迫e^x共振特解−xe^x。初值解C₁+C₂=1,C₁+2C₂−1=1，得C₁=0,C₂=1，y=e^{2x}−xe^x。

**E0752（试卷，`03-exams-historical.tex`）**：h=x,k=y−1时f=1/(1+h+k)=1−(h+k)+(h+k)²+O((|h|+|k|)³)，邻域分母非零，二阶Peano式成立。

**E0726（试卷，`03-exams-historical.tex`）**：e^{−tx}≥0，Tonelli交换积分，内积分∫₀∞e^{−tx}dx=1/t（t≥1），外∫₁²dt/t=ln2。

**E0656（试卷，`03-exams-historical.tex`）**：f'=1−1/(2√(1−x))，在x=3/4由正变负为最大点。端点值−5+√6与1，最小−5+√6。

### 原第7轮

**T0834（专题，`02-topics-advanced.tex`）**：y=coshx，弧长速度√(1+sinh²x)=coshx>0，积分[−1,1]得2sinh1=e−e⁻¹。

**T0785（专题，`01-topics-foundations.tex`）**：lnx的原函数xlnx−x；从1到正整数n积分为nlnn−n+1，n=1时同为0。

**T0825（专题，`02-topics-advanced.tex`）**：抛物线参数(t²,t)，距离平方(t²−1)²+t²=(t²−1/2)²+3/4，等号可取，最短√3/2。

**T0815（专题，`02-topics-advanced.tex`）**：y'=3√x，弧长∫₀¹√(1+9x)dx=2(10√10−1)/27。

**E0792（试卷，`03-exams-historical.tex`）**：s=x²+xy+y²，z_y=f'(s)(x+2y)，z_xy=f''(s)(2x+y)(x+2y)+f'(s)，在(1,1)为3f'(3)、9f''(3)+f'(3)。

**E0819（试卷，`03-exams-historical.tex`）**：x=π/3为零比零，分母导数2sin(π/3)=√3≠0，极限cos0/√3=1/√3。

**E0825（试卷，`03-exams-historical.tex`）**：二阶Peano展开f(t)=f(0)+f'(0)t+f''(0)t²/2+o(t²)，代2h、−h常数及线性项抵消，二次总3h²，极限3。

**E0826（试卷，`03-exams-historical.tex`）**：取ln，x−x²ln(1+1/x)=x−(x−1/2+O(1/x))→1/2，原正量极限√e。

### 原第8轮

**T0894（专题，`02-topics-advanced.tex`）**：H_n→∞；通项绝对值的n次根|x|/H_n→0，任意固定实x绝对收敛，幂级数半径∞。

**T0916（专题，`02-topics-advanced.tex`）**：Σz^n/n的实收敛域z∈[−1,1)，z=2−a，转成1<a≤3；左端交错收敛，右端调和发散。

**T1000（专题，`02-topics-advanced.tex`）**：F_x=2x+yz,F_y=2y+xz,F_z=2z+xy，代(1,2,1)得(4,5,4)。

**T0918（专题，`02-topics-advanced.tex`）**：ln(n+1)/(n+1)正且趋0，最终递减，交错判别收敛；绝对值Σln n/n按积分发散，故条件收敛。

**E0943（试卷，`03-exams-historical.tex`）**：设t=(x−1)/4，Σt^n/n在−1≤t<1收敛：−1交错收敛，1调和发散，故x∈[−3,5)。

**E0929（试卷，`03-exams-historical.tex`）**：向量场(x+yz,y+zx,z+xy)散度3，单位球体积4π/3，外向通量4π。

**E0910（试卷，`03-exams-historical.tex`）**：积分域对x反射对称，根式关于x偶，sin(xy²z³)关于x奇，核连续且实值，三重积分0。

**E0942（试卷，`03-exams-historical.tex`）**：p=1−2a；交错Σ(−1)^n/n^p要求p>0，绝对Σ1/n^p在p≤1发散，故0<p≤1，即0≤a<1/2。

### 原第9轮

**T1033（专题，`02-topics-advanced.tex`）**：V为C²，散度旋度恒为0；可算curlV=(−x,y−2x,0)，散度−1+1=0。

**T1104（专题，`02-topics-advanced.tex`）**：参数(t,t²,t³)切向(1,2t,3t²)与平面法向(1,3,3)点积(1+3t)²，t=−1/3，点(−1/3,1/9,−1/27)。

**T1038（专题，`02-topics-advanced.tex`）**：场(x+yz,y+zx,z+xy)散度3，单位球外向Gauss通量3×4π/3=4π。

**T1122（专题，`02-topics-advanced.tex`）**：曲面z=xy法向(y,x,−1)，与平面法向(1,3,1)平行比例−1，y=−1,x=−3,z=3。

**E1028（试卷，`03-exams-historical.tex`）**：x²/(1+x²)→1，sin u/u→1（u=(1+x²)⁻¹），故x²sin u→1；y−(x+1)→0，双端渐近线y=x+1。

**E1132（试卷，`03-exams-historical.tex`）**：x³sec²x奇函数对称积分0；∫_{−π/4}^{π/4}sec²x dx=tanπ/4−tan(−π/4)=2。

**E1067（试卷，`03-exams-historical.tex`）**：h=x−π/2，cosx=−h+O(h³)，sinx=1+O(h²)，比cosx/(h sinx)→−1。

**E1052（试卷，`03-exams-historical.tex`）**：f(t)=f(0)+o(1)，F(x)=∫₀^x t²f(t)dt=f(0)x³/3+o(x³)，f(0)≠0，故与x³同阶。

### 原第10轮

**T1224（专题，`02-topics-advanced.tex`）**：cos(x+y)=1−(x+y)²/2+O((x+y)⁴)，令r²=x²+y²，余项o(r²)，二阶式成立。

**T1229（专题，`02-topics-advanced.tex`）**：z_x=y−f'(y/x)y/x²,z_y=x+f'(y/x)/x，在(1,0)为0、2，故dz=2dy，x邻域非零。

**T1194（专题，`02-topics-advanced.tex`）**：参数(3t,3t²,t³)的切向(3,6t,3t²)点乘平面法向(1,1,1)=3(t+1)²，t=−1，点(−3,3,−1)。

**T1207（专题，`02-topics-advanced.tex`）**：e^x=1+x+x²/2+O(x³)，cosy=1−y²/2+O(y⁴)，乘得e^x cosy=1+x+(x²−y²)/2+o(x²+y²)，二阶Peano。

**E1262（试卷，`03-exams-historical.tex`）**：x>0下y=x(1+1/x)^{3/2}=x+3/2+O(1/x)，故斜渐近线y=x+3/2。

**E1246（试卷，`03-exams-historical.tex`）**：x≠0代入Euler方程x²y''+a xy'+b y=0中y=x,x²，得a+b=0、2+2a+b=0，解a=−2,b=2，Wronskian≠0。

**E1195（试卷，`03-exams-historical.tex`）**：divV=∂_x(x+y+z)+∂_y(xy+yz+zx)+∂_z(xyz)=1+x+z+xy。

**E1265（试卷，`03-exams-historical.tex`）**：f(x)=2x+o(x)、f(x³)=2x³+o(x³)，分子x²f(x)−2f(x³)=−2x³+o(x³)，极限−2。

### 原第11轮

**T1291（专题，`02-topics-advanced.tex`）**：展开核x²+y²−2z²−2x+2y+2。球对称使前三平方项积分相抵、线性奇项为0，剩2×体积4π/3=8π/3。

**T1318（专题，`02-topics-advanced.tex`）**：椭圆轴对称使核平方展开中的x,y,xy积分为0，椭圆上9x²+4y²=36，故平均核36+1=37，周长a，积分37a。

**T1341（专题，`02-topics-advanced.tex`）**：球半径R>0表面上向量场(x,y,z)/R²的外法向分量1/R，乘面积4πR²得通量4πR。

**T1361（专题，`02-topics-advanced.tex`）**：圆柱参数(cos t,sin t,z)，0≤z≤2+cos t，侧面积元dt dz；∫₀^{2π}(2+cos t)dt=4π。

**E1300（试卷，`04-exams-current.tex`）**：f≤g≤h且f,h均趋共同L，由夹逼定理g也趋L，命题正确。

**E1362（试卷，`04-exams-current.tex`）**：0<x<2令w=x−1，2x−x²=1−w²且x+1=w+2，积分为−√(1−w²)+2arcsinw+C。

**E1289（试卷，`04-exams-current.tex`）**：h=x−1，x^x=1+h+h²+O(h³)，故分子−h²+O(h³)；分母1−x+lnx=−h²/2+O(h³)，比趋2。

**E1397（试卷，`04-exams-current.tex`）**：x→1时√x−1∼(x−1)/2，x^{1/3}−1∼(x−1)/3，比趋3/2。

### 原第12轮

**T1423（专题，`02-topics-advanced.tex`）**：x≠0时y'−2y/x=−1，积分因子x⁻²给(y/x²)'=−x⁻²，解y=x+Cx²，初值y(1)=0使C=−1。

**T1433（专题，`02-topics-advanced.tex`）**：y=e^{−x}u，则(D+1)²y=e^{−x}u''；u''=3x+2，二次积分u=x³/2+x²+C₁x+C₂，得原解。

**T1445（专题，`02-topics-advanced.tex`）**：Euler特征(m−1)²=0，x>0通解x(C₁+C₂lnx)，初值得C₁=1、C₂=−1，y=x−xlnx。

**T1473（专题，`02-topics-advanced.tex`）**：v=y'满足v'=2xv/(1+x²)，初值v(0)=2得v=2(1+x²)；积分并用y(0)=1得1+2x+2x³/3。

**E1436（试卷，`04-exams-current.tex`）**：r²=x²+y²，|f|≤r⁴，故原点连续且|f|/r≤r³→0，原点可微，梯度零。

**E1431（试卷，`04-exams-current.tex`）**：q=(x−1)(x−2)于[0,1],[2,4]正，[1,2]负；逐段积分5/6+1/6+14/3=17/3。

**E1421（试卷，`04-exams-current.tex`）**：极坐标|xy|=r²|sinθ cosθ|，角积分为2、径积分∫₀^a r³dr=a⁴/4，体积a⁴/2；平均值除πa²得a²/(2π)。

**E1439（试卷，`04-exams-current.tex`）**：若x_n→a，任意ε>0存在N使每个n≥N均在(a−ε,a+ε)；有无穷多个序号，纵使数值不互异亦真。


## 仍需复核

- 本批100题校方原卷PDF未重新打开（0页），来源类型均须核证，故100槽来源保留`needs-review`。
- 69槽属于跨源严格同文候选，**数学复核通过不代表跨源语义去重完成**。
- JSON机器台账、完整LaTeX题面/解答快照、可重复结构守卫见`meta/qa40_100_strict_math_checks_2026-10-31.json`、`meta/qa40_100_full_question_answer_snapshot_2026-10-31.json`、`scripts/qa40_incremental_guard.py`。
- 本批未取得最终GitHub Actions整书XeLaTeX编译通过的凭证，不能宣称PDF成功。
