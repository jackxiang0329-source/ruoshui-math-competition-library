# QA35｜清北微积分第三遍独立数学验算（2026-10-30）

## 范围与可追溯性

基于 `main` 提交 `5933051f528e07833294e26c083ea73db03ecf40`；QA10—QA34共有1110条记录、1109个唯一题槽（T1188在QA16/QA24重复），本批新增24个未验题槽，专题12/试卷12，原12轮每轮各1+1。累计1133/3031，剩余1898。四份源TeX原题/解析分别为808/808、692/692、1273/1273、258/258，已通过实际内容结构计数、24组题答原文快照包含性核查、源blob SHA核对及历史ID去重。此结构扫描不等于数学证明；每题独立证明见下文。

本轮未打开校方原卷PDF（0页），未认证新校方来源；10个跨源严格同文候选待语义去重，2个明确原创训练题不得称校方真题。全部24题保留来源 `needs-review`。没有发现本批原书TeX需修改的数学错误。整书PDF构建成功未验收，历史QA34两条Actions构建失败，QA35提交后的状态须另行查询。

## 逐题原题、原解与独立复算

### T0030（第1轮，01-topics-foundations.tex 第30槽）

**原题 LaTeX**

```tex
\begin{taskbox}{北大2017数学分析I·作业2·用肯定语句否定奇函数（Q03a）}
用肯定语气、量词严谨地表述：定义于 $\mathbb R$ 的 $f$ 不是奇函数。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 正确的肯定式是
\[\boxed{\exists x_0\in\mathbb R:\ f(-x_0)\ne-f(x_0)}.\]
这直接否定了 $\forall x,\ f(-x)=-f(x)$。
```

**第三遍独立验算**：奇函数的定义是对所有实数x都有f(-x)=-f(x)。对全称命题取否定，量词变为存在，等式变为不等式，故存在x0∈R使f(-x0)≠-f(x0)。因定义域为R，不存在代入越域问题。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`0da52b9560510b01f81976b51374838a85fe46de`。

### E0035（第1轮，03-exams-historical.tex 第35槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 15}
若 $y=2x+\sin x$，用原变量 $x$ 表示其反函数导数 $dx/dy$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans $dy/dx=2+\cos x\ge1>0$，因此函数在整实轴严格递增、存在反函数，且
\[\boxed{dx/dy=\frac1{2+\cos x}}.\]

\subsection*{计算题}
```

**第三遍独立验算**：y'(x)=2+cos x∈[1,3]，故y在R严格递增；又2x+sin x随x趋±∞分别趋±∞，故其值域为R且反函数全局存在。逆函数定理给dx/dy=1/(2+cos x)，分母严格为正。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T0237（第2轮，01-topics-foundations.tex 第237槽）

**原题 LaTeX**

```tex
\begin{taskbox}{清华2018微积分A(1)期中·n次方根混合幂的极限（F07）}
计算
\[\lim_{n\to\infty}\left(\frac{1+\sqrt[n]{3}}2\right)^n.\]
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 设 $c=\ln3$，由 $\sqrt[n]3=e^{c/n}=1+c/n+O(n^{-2})$，底数等于 $1+c/(2n)+O(n^{-2})$，从而结果为 $\boxed{e^{c/2}=\sqrt3}$。
```

**第三遍独立验算**：令c=ln3，3^(1/n)=exp(c/n)=1+c/n+O(n^-2)，故ln[(1+3^(1/n))/2]=c/(2n)+O(n^-2)。乘n后趋c/2，原正底数幂的极限为exp(c/2)=√3。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`0da52b9560510b01f81976b51374838a85fe46de`。

### E0166（第2轮，03-exams-historical.tex 第166槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 15}
设 $f(x)=x^2,\ h(x)=f(1+g(x))$，且 $g'(1)=h'(1)=1$，求 $g(1)$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 链式法则给出 $h'(x)=2(1+g(x))g'(x)$。代入 $x=1$，有 $1=2(1+g(1))$，故 $\boxed{g(1)=-1/2}$。

\subsection*{计算题}
```

**第三遍独立验算**：h(x)=(1+g(x))²，故h'(1)=2(1+g(1))g'(1)。给定h'(1)=g'(1)=1，解1=2(1+g(1))得g(1)=-1/2；题设导数存在使链式法则可用。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T0317（第3轮，01-topics-foundations.tex 第317槽）

**原题 LaTeX**

```tex
\begin{taskbox}{清华2006一元微积分期中·反正切函数的二阶导数（THU-2006-CALC-MID-FOLK-F13）}
计算 $f(x)=\arctan x$ 的 $f''(x)$。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 因为 $f'(x)=1/(1+x^2)$，再求导得到
\[\boxed{f''(x)=-\frac{2x}{(1+x^2)^2}}.\]
```

**第三遍独立验算**：arctan在全实轴光滑，f'(x)=(1+x²)^-1，再按幂函数链式法则求导得f''(x)=-2x(1+x²)^-2；分母恒正，无定义域例外。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`0da52b9560510b01f81976b51374838a85fe46de`。

### E0312（第3轮，03-exams-historical.tex 第312槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 15}
求 $x^2y''+2xy'-2y=0$（$x\ne0$）的通解。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 令 $y=x^m$，特征方程 $m(m-1)+2m-2=m^2+m-2=(m-1)(m+2)$，所以
\[\boxed{y=C_1x+C_2x^{-2}},\quad x\ne0,\]
两半轴的常数可独立选取。

\subsection*{计算题}
```

**第三遍独立验算**：在不穿过0的区间，设Euler方程解为x^m（正半轴），代入得m(m-1)+2m-2=(m-1)(m+2)=0，得x与x^-2。Wronskian=-3x^-2≠0，故构成基本解组；负半轴亦可直接验证，两半轴积分常数独立。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T0462（第4轮，01-topics-foundations.tex 第462槽）

**原题 LaTeX**

```tex
\begin{taskbox}{北大 2017 秋·数学分析 I·作业 11·第 1 题(b)——有理函数的四阶展开}
求 $\displaystyle\frac{x}{2x^2+x-1}$ 在 $x=0$ 处的四阶泰勒多项式。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 设 $F(x)=x/(2x^2+x-1)=\sum_{k\ge1}c_kx^k$。由
\[(-1+x+2x^2)F(x)=x\]
比较各次系数，依次得到 $c_1=-1$、$c_2=-1$、$c_3=-3$、$c_4=-5$。因此
\[\boxed{\frac{x}{2x^2+x-1}=-x-x^2-3x^3-5x^4+O(x^5)}.\]
```

**第三遍独立验算**：设F=∑_{k≥1}c_kx^k，由(-1+x+2x²)F=x逐次比较系数：c1=-1,c2=c1=-1,c3=c2+2c1=-3,c4=c3+2c2=-5。分母在x=0非零，函数解析，余项O(x^5)成立。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`0da52b9560510b01f81976b51374838a85fe46de`。

### E0487（第4轮，03-exams-historical.tex 第487槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 14}
设 $D=\{(x,y):0\le x\le1,\ x^2\le y\le1\}$，求形心横坐标。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 区域面积为 $\int_0^1(1-x^2)dx=2/3$，一阶矩为 $\int_0^1x(1-x^2)dx=1/4$，故 $\boxed{\bar x=3/8}$。

\subsection*{计算题}
```

**第三遍独立验算**：D在0≤x≤1的竖直截面长度1-x²，面积A=∫₀¹(1-x²)dx=2/3。关于y轴的一阶矩M=∫₀¹x(1-x²)dx=1/4，均匀区域形心x坐标M/A=3/8。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T0590（第5轮，01-topics-foundations.tex 第590槽）

**原题 LaTeX**

```tex
\begin{taskbox}{清华2015微积分A(1)期中·有理函数的渐近线条数（F14）}
求 $y=\frac{x^2+x}{x^2-1}$ 的渐近线，并指出条数。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 在定义域 $x\ne\pm1$ 上，可约为 $y=x/(x-1)$（约去 $x+1$，但 $x=-1$ 仍为缺点）。于是 $x=1$ 为竖直渐近线，$y=1$ 为两端水平渐近线；$x=-1$ 只有可去间断。共 $\boxed{2\text{ 条}}$。
```

**第三遍独立验算**：原式在x≠±1时约为x/(x-1)=1+1/(x-1)。x→1时无界，x=1是竖直渐近线；x→±∞时趋1，y=1是水平渐近线；x=-1是原函数缺点但极限1/2有限，不是渐近线，共2条。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`0da52b9560510b01f81976b51374838a85fe46de`。

### E0574（第5轮，03-exams-historical.tex 第574槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 9}
计算 $\int_1^\infty\frac{dx}{x\sqrt{x^2-1}}$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 令 $x=\sec t$，$t\in[0,\pi/2)$，则积分变为 $\int_0^{\pi/2}dt$，所以结果 $\boxed{\pi/2}$。
```

**第三遍独立验算**：在x≥1取x=sec θ，θ∈[0,π/2)，dx=secθtanθdθ，sqrt(x²-1)=tanθ（θ≥0），故积分化为∫₀^{π/2}dθ=π/2。x=1处根式奇性可积，无穷端收敛。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T0661（第6轮，01-topics-foundations.tex 第661槽）

**原题 LaTeX**

```tex
\begin{taskbox}{北大 2017 秋·数学分析 I·作业 13·第 2 题(a)——共轭根式有理化}
求 $\displaystyle\int\frac{dx}{\sqrt{x+1}+\sqrt{x-1}}$（$x>1$）。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 乘以共轭式得
\[
\frac1{\sqrt{x+1}+\sqrt{x-1}}
=\frac{\sqrt{x+1}-\sqrt{x-1}}2.
\]
逐项积分即
\[\boxed{\frac{(x+1)^{3/2}-(x-1)^{3/2}}3+C}.\]
```

**第三遍独立验算**：x>1时两根式均正，乘共轭并用平方差(x+1)-(x-1)=2，积分核等于[√(x+1)-√(x-1)]/2。积分为[(x+1)^(3/2)-(x-1)^(3/2)]/3+C；求导回代恢复原核。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`0da52b9560510b01f81976b51374838a85fe46de`。

### E0733（第6轮，03-exams-historical.tex 第733槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 15}
求 $\cos(x+y)$ 在 $(0,0)$ 的二阶 Taylor 公式（Peano 余项）。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 由 $\cos t=1-\frac12t^2+O(t^4)$ 得
\[\boxed{\cos(x+y)=1-\frac12(x^2+2xy+y^2)+o(x^2+y^2)}.\]

\subsection*{计算题}
```

**第三遍独立验算**：令u=x+y，则cos u=1-u²/2+O(u⁴)。因u²=x²+2xy+y²且|u|≤√2√(x²+y²)，O(u⁴)=O((x²+y²)²)=o(x²+y²)，故二元二阶Peano式成立。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T0795（第7轮，01-topics-foundations.tex 第795槽）

**原题 LaTeX**

```tex
\begin{taskbox}{原创复习 · Wallis 型积分两步递推 · PKUTHU-1459}
令 $I_n=\int_0^{\pi/2}\sin^nx\,dx$。求 $I_0,I_1$ 并证明 $I_n=(n-1)I_{n-2}/n$（$n\ge2$）。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 初值为 $I_0=\pi/2,I_1=1$。分部积分得到
\[I_n=(n-1)\int_0^{\pi/2}\sin^{n-2}x\cos^2x\,dx=(n-1)(I_{n-2}-I_n),\]
移项即有 $\boxed{I_n=\frac{n-1}{n}I_{n-2}}$。
```

**第三遍独立验算**：I0=∫₀^{π/2}1dx=π/2，I1=∫₀^{π/2}sin xdx=1。n≥2时将sin^n写为sin^(n-1)sin，对sin部分积分，边界项为0，得I_n=(n-1)∫sin^(n-2)cos²=(n-1)(I_{n-2}-I_n)，所以nI_n=(n-1)I_{n-2}。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:original-training-not-official-exam。源Git blob SHA：`0da52b9560510b01f81976b51374838a85fe46de`。

### E0871（第7轮，03-exams-historical.tex 第871槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 10}
设连续函数 $f$ 满足
$2\int_1^xf(t)\,dt=xf(x)+x^2$，求 $f'(1)$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 令 $x=1$ 得 $f(1)=-1$。该恒等式在 $1$ 的邻域保证 $f$ 可导。
求导得 $2f=f+xf'+2x$，从而 $f'(1)=f(1)-2=\boxed{-3}$。

\subsection*{解答题}
```

**第三遍独立验算**：设H(x)=∫₁ˣf(t)dt。f连续使H可导，恒等式在1附近有f(x)=[2H(x)-x²]/x，因此f在x=1邻域可导。x=1给f(1)=-1；两边求导2f=f+xf'+2x，在x=1得f'(1)=-3。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T0989（第8轮，02-topics-advanced.tex 第989槽）

**原题 LaTeX**

```tex
\begin{taskbox}{原创训练 · 非平凡无穷乘积的望远镜求值 · PKUTHU-1434}
证明 $\displaystyle\prod_{n=1}^\infty\left(1+\frac1{n(n+2)}\right)=2$。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 逐因子分解
\[1+\frac1{n(n+2)}=\frac{(n+1)^2}{n(n+2)}=\frac{n+1}{n}\frac{n+1}{n+2}.\]
因此前 $N$ 项之积为 $(N+1)\cdot2/(N+2)=2(N+1)/(N+2)$，令 $N\to\infty$ 得 $\boxed2$。
```

**第三遍独立验算**：每个因子1+1/[n(n+2)]=(n+1)²/[n(n+2)]。有限乘积P_N=(∏(n+1)/n)(∏(n+1)/(n+2))=(N+1)·2/(N+2)，趋2，故正项无穷乘积收敛为2。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:original-training-not-official-exam。源Git blob SHA：`bc8049784dee6d565e150e3715d72e6f3db1bbe2`。

### E0919（第8轮，03-exams-historical.tex 第919槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 15}
设 $V=(yz,zx,x^2)$，求 $\operatorname{div}(\operatorname{curl}V)$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 向量场各分量为多项式，二阶混合偏导交换成立，所以恒等式 $\operatorname{div}(\operatorname{curl}V)=0$ 适用。亦可逐项求旋度并检验，故结果为 $\boxed0$。

\subsection*{计算题}
```

**第三遍独立验算**：V=(yz,zx,x²)的旋度按分量直接算为(-x,y-2x,0)，再取散度∂x(-x)+∂y(y-2x)+∂z0=-1+1=0。多项式各阶导数连续，也符合div(curl)=0恒等式。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T1059（第9轮，02-topics-advanced.tex 第1059槽）

**原题 LaTeX**

```tex
\begin{taskbox}{清华微积分 A(2) 样卷·指数势函数的梯度与旋度（F05）}
令 $f=e^{x+y+z}$，求 $\nabla f$ 与 $\operatorname{curl}(\nabla f)$。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 直接求导得 $\boxed{\nabla f=e^{x+y+z}(1,1,1)}$；由于二阶混合偏导可交换，$\boxed{\operatorname{curl}(\nabla f)=0}$。
```

**第三遍独立验算**：f=e^(x+y+z)在R³上C∞，梯度三个分量均为e^(x+y+z)，即e^(x+y+z)(1,1,1)。旋度第一分量∂y f_z-∂z f_y=e^s-e^s=0，其余两分量同理为0。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`bc8049784dee6d565e150e3715d72e6f3db1bbe2`。

### E1070（第9轮，03-exams-historical.tex 第1070槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空4：绝对值商在原点的极限}
求
$\displaystyle\lim_{x\to0}
\frac{|2x-1|-|2x+1|}{x}$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 若 $|x|<1/2$，则
$|2x-1|=1-2x$、$|2x+1|=1+2x$，
商恒等于 $-4$，故 $\boxed{-4}$。
```

**第三遍独立验算**：当|x|<1/2时2x-1<0、2x+1>0，故|2x-1|-|2x+1|=(1-2x)-(1+2x)=-4x。对所有足够小的x≠0，商恒为-4，双侧极限-4。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T1164（第10轮，02-topics-advanced.tex 第1164槽）

**原题 LaTeX**

```tex
\begin{taskbox}{清华2010级微积分A(2)期中·平方根双变量函数在原点的连续性（Q03a）}
设 $g(x,y)=\sqrt{x^2+y^4}$，判断在 $(0,0)$ 的连续性。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 由
\[0\le\sqrt{x^2+y^4}\le |x|+y^2\to0=g(0,0),\]
故 $\boxed{\text{连续}}$。
```

**第三遍独立验算**：g(0,0)=0，且对任意实x,y，0≤√(x²+y⁴)≤|x|+y²。右端在(x,y)→(0,0)时趋0，由夹逼g→g(0,0)，所以连续。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`bc8049784dee6d565e150e3715d72e6f3db1bbe2`。

### E1237（第10轮，03-exams-historical.tex 第1237槽）

**原题 LaTeX**

```tex
\begin{paperbox}{填空 3}
求 $\displaystyle\lim_{x\to0}\frac{\int_0^x\sin(t^2)\,dt}{x^3}$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans $\sin(t^2)=t^2+O(t^6)$，
分子为 $x^3/3+O(x^7)$，所以极限为 $\boxed{1/3}$。
```

**第三遍独立验算**：sin(t²)=t²+O(t⁶)，从0到x积分得到∫₀ˣsin(t²)dt=x³/3+O(x⁷)，对x≠0除以x³得1/3+O(x⁴)，双侧极限1/3；x负时积分方向按有向积分处理仍成立。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`18741541b32acdf8c22d78a4eec5a5ffff134a96`。

### T1333（第11轮，02-topics-advanced.tex 第1333槽）

**原题 LaTeX**

```tex
\begin{taskbox}{清华2012级微积分A(2)期末·菱形区域的二次差对称积分（F01）}
设 $D=\{(x,y):|x|+|y|\le1\}$，计算
\[\iint_D\frac{x^2-y^2}{\sqrt{1+x^2+y^2}}\,dx\,dy.\]
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans 区域 $D$ 与分母在交换 $x,y$ 时不变，而分子 $x^2-y^2$ 变号。因此交换变量后二重积分等于其相反数，结果为 $\boxed0$。
```

**第三遍独立验算**：D为紧致菱形，分母√(1+x²+y²)≥1，被积函数连续可积。变换(x,y)↔(y,x)保D、面积元及分母不变，分子取负，故积分I=-I，从而I=0。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35；needs-review:cross-source-exact-text-duplicate。源Git blob SHA：`bc8049784dee6d565e150e3715d72e6f3db1bbe2`。

### E1312（第11轮，04-exams-current.tex 第1312槽）

**原题 LaTeX**

```tex
\begin{paperbox}{IV01}
求 $\lim_{x\to0}(\frac1{\ln(1+x)}-\frac1x)$。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans 化为 $\frac{x-\ln(1+x)}{x\ln(1+x)}$；由 $\ln(1+x)=x-\frac12x^2+O(x^3)$，得 $\boxed{1/2}$。
```

**第三遍独立验算**：ln(1+x)=x-x²/2+O(x³)，x-ln(1+x)=x²/2+O(x³)，x ln(1+x)=x²+O(x³)。在x≠0且1+x>0的小邻域，差商趋1/2。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`4901ebc6ff2201418b69d94587a04bcec46b7851`。

### T1458（第12轮，02-topics-advanced.tex 第1458槽）

**原题 LaTeX**

```tex
\begin{taskbox}{清华2009级多元微积分期末·指数全微分方程的隐式通解（F08）}
解 $e^y\,dx+(xe^y-2y)\,dy=0$。
\end{taskbox}
```

**归档解答 LaTeX**

```tex
\ans $P_y=e^y=Q_x$，故该方程恰当。取势函数 $\Phi(x,y)=xe^y-y^2$，则 $d\Phi=\omega$。所以通解
\[\boxed{xe^y-y^2=C}.\]
```

**第三遍独立验算**：P=e^y，Q=xe^y-2y，∂yP=e^y=∂xQ，定义域R²单连通。势函数先对x积分得xe^y+C(y)，再对y求导对照Q得C'(y)=-2y，所以Φ=xe^y-y²，通积分Φ=C。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`bc8049784dee6d565e150e3715d72e6f3db1bbe2`。

### E1448（第12轮，04-exams-current.tex 第1448槽）

**原题 LaTeX**

```tex
\begin{paperbox}{第一题 (10) · 振荡函数的原点导数}
判断：$f(0)=0$、$f(x)=x^2\sin(1/x)$（$x\ne0$）
在0处连续且可导。
\end{paperbox}
```

**归档解答 LaTeX**

```tex
\ans $\boxed{\text{正确}}$。
$|f(x)|\le x^2\to0$，故连续；并且
$f'(0)=\lim_{h\to0}f(h)/h
=\lim_{h\to0}h\sin(1/h)=0$。
```

**第三遍独立验算**：f(0)=0，且|f(x)|=|x²sin(1/x)|≤x²→0，故在0连续。导数定义差商[f(h)-f(0)]/h=h sin(1/h)，绝对值≤|h|→0，故f'(0)=0。

**判定**：数学结论与归档一致；needs-review:school-original-PDF-not-opened-in-QA35。源Git blob SHA：`4901ebc6ff2201418b69d94587a04bcec46b7851`。

## 质量边界

本批没有把结构配对当作数学证明，没有把第三方转录或课程作业自动认定为校方原始试卷，没有把跨源同文候选自动合并，也没有声称整书XeLaTeX成功。原学校PDF、跨源语义去重、CI失败根因与整书PDF仍需独立验收。
