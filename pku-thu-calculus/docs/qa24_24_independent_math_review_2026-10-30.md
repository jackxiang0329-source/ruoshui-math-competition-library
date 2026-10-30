> **QA25历史去重勘误：** T1188在QA16已复核，QA24虽保留24条真实复算，但新增唯一题槽只有23。QA24累计应为869/3031，剩余2162；以下历史报告中旧的870/3031、2161数字作废。

# 清华北大微积分 QA24：24题独立数学复算与原TeX勘误

2026-10-30；main基线 `1c0691485c88a1e8cd156875bd137d1ed3794b9f`。历史QA10—QA23逐台账读取，846个历史ID互异，本批24个ID无重号；12轮各1专题、1试卷，专题12、试卷12。累计**870/3031**，剩余**2161**。

22题原解数学无需改动；T0598原解驻点分类不完整已改；T1099自然定义域补注已改。四份题框/解答计数依次为808/808、692/692、1273/1273、258/258；修改前后均实际检查。源Git blob SHA和勘误前后完整题答快照见JSON。

**真实性与构建限制：**学校原始PDF本批实际打开0页，24题来源未重新认证；17个题槽存在跨源精确文本重复候选，尚未完成语义去重；未取得整书XeLaTeX成功编译证据。结构扫描不等于数学证明。

## 原归档解答勘误

T0598：四个驻点为(±1,±1)；(1,1)严格局部极小、(-1,-1)严格局部极大、(1,-1)与(-1,1)为鞍点。原解“另外两点为鞍点”遗漏极大点，已修订01专题TeX。

T1099：Δ(ln√(x²+y²)−2xy)=0 仅在 (x,y)≠(0,0) 逐点成立；原点表达式无定义，已修订02专题TeX解答，原题缺少显式域说明继续needs-review。

## 逐题独立复算

### T0018｜第1轮｜专题

x²−2x−3=(x−3)(x+1)<0 等价于 −1<x<3。−1 是下界；任意 ε>0 取 x=−1+min(ε/2,1)∈A 且 x<−1+ε，故 inf A=−1，端点无需取到。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0012（E0343）。

### E0118｜第1轮｜试卷

置 F=x²y+y²z+xz²−3。F_z=y²+2xz≠0 时，隐函数定理给局部 z(x,y)；固定 y 求导 F_x+F_z z_x=0，F_x=2xy+z²，故 z_x=−(2xy+z²)/(y²+2xz)。分母为零处不能套用。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0466（T1105）。

### T0203｜第2轮｜专题

令 t=1−x→0+，ln x=ln(1−t)=−t−t²/2+O(t³)，乘 ln t 得 −t ln t+O(t²|ln t|)。由 lim_{t→0+} t|ln t|=0，原极限为0。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0051（E0162）。

### E0221｜第2轮｜试卷

绝对收敛后分拆 Σ_{n≥0}(n+1)2^n/n!=Σ2^n/n!+Σ_{n≥1}2^n/(n−1)!=e²+2e²=3e²。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0385（T0923）。

### T0358｜第3轮｜专题

u(x)=f(x²)、v(x)=g(x³)，u'=2xf'(x²)、v'=3x²g'(x³)。乘积法则 dy=(u'v+uv')dx，得 [2xf'(x²)g(x³)+3x²f(x²)g'(x³)]dx。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0122（E0438）。

### E0306｜第3轮｜试卷

S 为半径 a>0 球面，分母恒 a²。对径映射 P→−P 保持 dS 不变而分子 x+y+z 变号，因此 I=−I，积分 I=0。球面无分母零点。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0602（T1281）。

### T0402｜第4轮｜专题

取 F(u)=∫_0^u e^{t²}dt，则 F'(u)=e^{u²}。原式 F(x²)−F(x)，求导得 2x e^{x⁴}−e^{x²}，对所有实数 x 成立。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0161（E1051）。

### E0455｜第4轮｜试卷

f₁=x³y²、f₂=x³−y²。逐项求偏导：f₁x=3x²y²、f₁y=2x³y、f₂x=3x²、f₂y=−2y，按分量为行、变量为列组成归档 Jacobian。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0520（T1172）。

### T0598｜第5轮｜专题

f_x=3(x²−1)、f_y=3(y²−1)，驻点共有 (±1,±1) 四个。Hessian=diag(6x,6y)；(1,1) 正定、f=−4，为严格局部极小；(−1,−1) 负定、f=4，为严格局部极大；(1,−1)、(−1,1) 不定，均为鞍点。原解漏写局部极大点并称“另外两点”，已勘误。

**数学状态：**archived_solution_corrected。**来源：**原学校PDF本次未打开；跨源同文候选 XT0242（E0121）。

### E0571｜第5轮｜试卷

F(x)=x⁴+2x² 为 f 的原函数，令 u=x/2、dx=2du，积分变为 2∫_0^1 f(u)du=2[F(1)−F(0)]=2×3=6。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0286（T0745）。

### T0739｜第6轮｜专题

x≠0 时 1/[x(x²+1)]=1/x−x/(1+x²)，积分为 ln|x|−(1/2)ln(1+x²)+C。求导验证为 1/x−x/(1+x²)=1/[x(x²+1)]。两连通区间积分常数可分别选。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开。

### E0662｜第6轮｜试卷

在 [−1,1] 上 π²−x²>0。展开平方为 π²+2x√(π²−x²)，第二项为奇函数，积分为0；常数项积分为 2π²。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0293（T0752）。

### T0848｜第7轮｜专题

参数化 r(t)=(1−t,t)，0≤t≤1，则 |r'|=√2，沿线段 x+y=1，第一型积分 ∫_0^1 (x+y)|r'|dt=√2。方向对第一型曲线积分无影响。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0342（E0047）。

### E0820｜第7轮｜试卷

e^x+sin x=1+2x+O(x²)，x=0 邻域底数为正。ln[(e^x+sin x)^{1/x}]=ln(1+2x+O(x²))/x→2，故极限 e²。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0025（T0097）。

### T0992｜第8轮｜专题

u=x+y²，z=sin u，固定 y 求 z_x=cos(x+y²)，再求 z_xx=−sin(x+y²)，在全平面成立。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0415（E0935）。

### E0994｜第8轮｜试卷

F_i(ξ)=Σ_j A_{ij}ξ_j，所以 div F=Σ_i A_{ii}=tr A。迹等于特征值按代数重数求和，即 2+0−3=−1，无需 A 可对角化。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开。

### T1099｜第9轮｜专题

r²=x²+y²，r>0 时 (ln r)xx=(y²−x²)/r⁴、(ln r)yy=(x²−y²)/r⁴，二者和为0；xy 的纯二阶偏导均为0。故 Δ(ln r−2xy)=0 仅在 (x,y)≠(0,0) 逐点成立；原点表达式无定义，分布意义另论。已补注。

**数学状态：**domain_annotation_added。**来源：**原学校PDF本次未打开；跨源同文候选 XT0460（E0112）；原题定义域待澄清。

### E1097｜第9轮｜试卷

√(1+x)=1+x/2+O(x²)，所以 x√(1+x)=x+O(x²)；ln(1+u)=u+O(u²) 得 ln(1+x√(1+x))=x+O(x²)，与 x 等价，p=1。零点附近实数定义域满足。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开。

### T1188｜第10轮｜专题

z=e^{x²y} 在 R² 光滑。令 u=x²y，则 du=2xy dx+x² dy；由链式微分 dz=e^u du=e^{x²y}(2xy dx+x²dy)，与归档相符。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开。

### E1219｜第10轮｜试卷

f=x²y²，f_xx=2y²、f_yy=2x²，所以 div(grad f)=Δf=2x²+2y²，在 (1,1) 处等于4。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开。

### T1299｜第11轮｜专题

z=√(x²+y²) 除顶点外梯度平方和为1，面积元 √2 dxdy。投影 x²+y²≤2x 即 (x−1)²+y²≤1，为半径1圆盘面积π；顶点零面积，故曲面面积 √2π。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0618（E0261）。

### E1382｜第11轮｜试卷

|x|<1 时 1±x>0，ln[(1+x)/(1−x)]=ln(1+x)−ln(1−x)。求导得 1/(1+x)+1/(1−x)=2/(1−x²)。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开；跨源同文候选 XT0094（T0295）。

### T1399｜第12轮｜专题

特征方程 λ²+1=0 的根为 ±i。cos x、sin x 满足方程且 Wronskian=cos²x+sin²x=1≠0，构成实二阶解空间基，通解 C₁cos x+C₂sin x。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开。

### E1463｜第12轮｜试卷

dy=−2x sin(x²)dx。x₀=√(2π)/2，x₀²=π/2、sin=1，2x₀=√(2π)，故 dy=−√(2π)dx。

**数学状态：**independent_derivation_matches_archived_answer。**来源：**原学校PDF本次未打开。

## 校验边界

本批核对原生LaTeX完整题面、归档解答、逐题条件及独立数学推导；原文与修订快照、历史去重、Git blob SHA、题框解析数量均可复查。没有原始学校PDF逐页核源或整书PDF编译成功凭证。
