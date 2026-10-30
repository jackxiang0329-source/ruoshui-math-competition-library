# QA20｜48个未复核题槽的第三遍独立数学复算（2026-10-30）

接续 QA19 的626/3031，新增48个**不重复的题槽**（12轮各2专题、2试卷），累计674/3031，仍有2357个题槽待第三遍数学验算。对四份原生 TeX 的完整题面与已归档解答逐条核读并独立复算；数学结论吻合48项，其中E0004的选项字母缺原题选项，T1008须按与z无关的三元函数解释。数学吻合不等于原始学校试卷真实性通过。

本批数学验算通过48题槽（46无额外数学编辑说明、2带源文字解释），**非48道不同学校正式真题**。原学校PDF本次重新打开0页，学校归属未新增认证；44条非明确原创的来源身份仍需原PDF核对，32条属于既存精确文本重复候选组；原书TeX没有变更，未得到整书PDF成功编译证据。跨源候选只是文本一致，不是已完成语义去重。

源Git commit（复核前） `d223b653105add43d4e2c905306d0001b1bd52bc`；四份源Git blob SHA：
- `01-topics-foundations.tex`: `1fdd3554685ddcf126f68dc33e74a659825b6be3`
- `02-topics-advanced.tex`: `748196fc5c1b440814379e7a8b4979e5a2da8ca4`
- `03-exams-historical.tex`: `714708dca3a9f709055af25f9eed268c17e2dc14`
- `04-exams-current.tex`: `4901ebc6ff2201418b69d94587a04bcec46b7851`

证据：`meta/qa20_48_full_question_answer_source_snapshot_2026-10-30.json`（48道完整原TeX题面与归档解析）；`meta/qa20_48_strict_math_checks_2026-10-30.json`（逐题独立验算、轮次、来源状态、重复组与needs-review标记）；`scripts/qa20_incremental_guard.py`（结构门禁，不代替数学证明）。

## 逐题数学复算

### 第1轮（专题2、试卷2）

**T0003** · \problem{HW01-04}{分式映射及固定点}{设 $f(x)=(x+2)/(x+1)$（$x\ne-1$）。求 $f(1),f(f(1)),f(f(f(1)))$ 与 $f(\sqrt2)$，并在 $x>0,\ x\ne\sqrt2$ 时比

直接代入得 $f(1)=3/2,\ f(3/2)=7/5,\ f(7/5)=17/12$；$\sqrt2(\sqrt2+1)=\sqrt2+2$，故 $f(\sqrt2)=\sqrt2$。展开分子得 $f(x)^2-2=(2-x^2)/(x+1)^2$。在 $x>0$ 且 $x\ne\sqrt2$ 时分母大于1且分子绝对值非零，严格不等式成立。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

**T0008** · \problem{HW02-03}{对合映射}{设 $f:\mathbb R\to\mathbb R$ 满足 $f\circ f=\operatorname{id}$。说明这样的函数是否唯一；若再要求 $f$ 严格递增，确定它。}

由 $f^2=\mathrm{id}$，每个 $x$ 的轨道仅可能是单点或交换的二元组，因此不唯一，例如恒等映射与 $f(x)=-x$。若 $f$ 严格递增且 $f(x)>x$，再作用 $f$ 得 $x=f(f(x))>f(x)$ 矛盾；$f(x)<x$ 同理矛盾，故唯一递增解为 $f(x)=x$。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

**E0004** · \begin{paperbox}{选择4：端点对数奇性积分}

在 $x\downarrow0$，$(1-x)^\beta\to1$，绝对收敛等价于 $\int_0^\varepsilon x^\alpha|\ln x|\,dx<\infty$，其充要条件 $\alpha>-1$。在 $x\uparrow1$，$\ln x\sim-(1-x)$，被积函数等价于 $-(1-x)^{\beta+1}$，充要条件 $\beta>-2$。两端符号固定，不存在条件抵消。归档的选项字母 D 无题面选项可核。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF；needs-review:archived-choice-D-not-supported-by-options-in-current-question。

**E0007** · \begin{paperbox}{填空7：线性函数的偶数阶Fourier余弦系数}

标准余弦系数 $a_n=\pi^{-1}\int_{-\pi}^{\pi}(x+2)\cos(nx)\,dx$。$x\cos(nx)$ 是奇函数；常数项积分为 $2[\sin(nx)/n]_{-\pi}^{\pi}=0$（整数 $n\ge1$）。故 $a_{2006}=0$，端点单点赋值不影响积分。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

### 第2轮（专题2、试卷2）

**T0127** · \begin{taskbox}{清华2010级微积分A(1)期末·Riemann 求和（F01）}

设 $t_i=i/n$，原和为 $\frac1n\sum_{i=1}^n[(1+t_i)(1+2t_i)]^{-1}$，连续函数的右端点黎曼和趋于积分。部分分式 $\frac1{(1+t)(1+2t)}=\frac2{1+2t}-\frac1{1+t}$，积分从0到1等于 $\ln3-\ln2=\ln(3/2)$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0003：T0127, E0363, E1235。

**T0128** · \begin{taskbox}{清华2013级微积分A(1)期末·平方根权重和的极限（F01）}

原项 $\frac{k}{n^3}\sqrt{n^2-k^2}=\frac1n(\frac kn)\sqrt{1-(k/n)^2}$。被积函数在 $[0,1]$ 连续，极限为 $\int_0^1 t\sqrt{1-t^2}\,dt$；令 $u=1-t^2$，积分为 $\frac12\int_0^1u^{1/2}du=1/3$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0038：T0128, E0566。

**E0135** · \begin{paperbox}{填空 6}

球面 $x^2+y^2+z^2=a^2$ 的面积为 $4\pi a^2$。由坐标置换对称性，三个平方坐标的曲面积分相等，其和为 $\int_S a^2\,dS=4\pi a^4$，每项为 $4\pi a^4/3$；$a>0$ 确保非退化球面。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0587：T1265, E0135。

**E0136** · \begin{paperbox}{填空 7}

配方 $(x-1)^2+y^2=1$。上半圆可取 $x=1+\cos t,\ y=\sin t$，$0\le t\le\pi$，速度恒为1。$\sqrt{2-x}=\sqrt{1-\cos t}=\sqrt2\sin(t/2)$，积分 $\sqrt2[-2\cos(t/2)]_0^\pi=2\sqrt2$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0588：T1266, E0136。

### 第3轮（专题2、试卷2）

**T0253** · \begin{taskbox}{原创综合复习 · 平方根的 Hölder 而非 Lipschitz 性 · PKUTHU-1413（非真题）}

对 $a\ge b\ge0$，$(\sqrt a-\sqrt b)^2=(a-b)^2/(\sqrt a+\sqrt b)^2\le a-b$；配合 $||x|-|y||\le|x-y|$ 得全实轴 $1/2$-Hölder 界。若0附近 Lipschitz，则取 $y=0,x>0$ 有 $\sqrt x\le Lx$，即 $1/\sqrt x\le L$，与 $x\downarrow0$ 矛盾。题面明确为原创非真题。

状态：数学 `verified_against_current_archive_solution`；明确原创练习，无本次来源认证主张。

**T0257** · \begin{taskbox}{原创复习综合题 · 振荡函数在无穷远非一致连续 · PKUTHU-1477（非学校真题）}

取 $x_n=\sqrt{2\pi n}$ 与 $y_n=\sqrt{2\pi n+\pi/2}$。差 $y_n-x_n=(\pi/2)/(x_n+y_n)\to0$，而 $\sin(x_n^2)=0$、$\sin(y_n^2)=1$，函数值差恒为1。若一致连续则任意趋近点对的函数值差必趋零，矛盾。题面明确为原创非真题。

状态：数学 `verified_against_current_archive_solution`；明确原创练习，无本次来源认证主张。

**E0258** · \begin{paperbox}{填空 6}

把未知常数记为 $K=\iint_Df$，则所有 $(x,y)$ 有 $f(x,y)=xy+K$。$|D|=\int_0^1u^2du=1/3$，$\iint_Duv\,dudv=\int_0^1u(u^4/2)du=1/12$。故 $K=1/12+K/3$，唯一解 $K=1/8$，回代并积分自洽。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0615：T1296, E0258。

**E0259** · \begin{paperbox}{填空 7}

沿菱形边界 $|x|+|y|=1$，分母严格等于1；因此被积形式是 $dx+dy=d(x+y)$。沿任意闭合分段光滑回路其积分为端点势函数差0；方向逆时针不影响此结论。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0616：T1297, E0259。

### 第4轮（专题2、试卷2）

**T0383** · \begin{taskbox}{清华2016微积分A(1)期中·有理函数的十阶导数（F09）}

在 $x\ne-2$，$f(x)=1-3(x+2)^{-1}$。对正整数 $m$，$d^m(x+2)^{-1}/dx^m=(-1)^m m!(x+2)^{-m-1}$；令 $m=10$，得 $f^{(10)}(0)=-3\cdot10!/2^{11}$，负号不可漏。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0143：T0383, E0642。

**T0385** · \begin{taskbox}{清华2016微积分A(1)期中·指数反正切和函数的反函数导数（F12）}

$h(x)=e^x+\arctan x$ 在 $\mathbb R$ 上 $h'(x)=e^x+(1+x^2)^{-1}>0$，且 $h(x)\to-\pi/2$ 当 $x\to-\infty$，$h(x)\to+\infty$ 当 $x\to+\infty$。因此在其值域 $(-\pi/2,\infty)$ 有可微反函数，导数为 $1/h'(x)=(1+x^2)/[(1+x^2)e^x+1]$，其中 $x=h^{-1}(y)$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0145：T0385, E0645。

**E0390** · \begin{paperbox}{填空 7}

$u=x+y^2+z^3$ 的梯度是 $(1,2y,3z^2)$，在 $(1,1,1)$ 为 $(1,2,3)$。题给方向 $(4/5,3/5,0)$ 的模为1，故方向导数为点积 $4/5+6/5=2$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0509：T1154, E0390。

**E0395** · \begin{paperbox}{填空 12}

曲面 $F=x^2+2y^2+3z^2-21=0$，指定点满足 $1+8+12=21$。$\nabla F=(2x,4y,6z)$ 在该点为 $(2,-8,12)=2(1,-4,6)\ne0$，所以法线为 $(x,y,z)=(1,-2,2)+t(1,-4,6)$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0513：T1159, E0395。

### 第5轮（专题2、试卷2）

**T0507** · \begin{taskbox}{清华2015微积分A(1)期中·复合余弦的无穷小阶（F04）}

令 $u=e^{x^2}-1=x^2+\frac12x^4+O(x^6)$。$1-\cos u=\frac12u^2+O(u^4)=\frac12x^4+O(x^6)$，故与 $x^4$ 同阶，且比值趋 $1/2\ne0$；答案 $n=4$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0203：T0507, E0614。

**T0508** · \begin{taskbox}{清华2015微积分A(1)期中·二点处对数函数三阶 Taylor 多项式（F15）}

在 $x_0=2$ 邻域令 $h=x-2$，因 $x>1$ 可写 $\ln(x-1)=\ln(1+h)$。由前三阶导数或几何级数积分得 $\ln(1+h)=h-h^2/2+h^3/3+O(h^4)$，故 $T_3(x)=(x-2)-(x-2)^2/2+(x-2)^3/3$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0204：T0508, E0625。

**E0523** · \begin{paperbox}{填空 5}

$\nabla f=(2x+y,x+2y)$，在 $(-1,1)$ 为 $(-1,1)\ne0$。Cauchy–Schwarz 给任意单位向量 $v$ 的方向导数 $\nabla f\cdot v\le|\nabla f|$，等号当且仅当 $v=(-1,1)/\sqrt2$。题面只问方向，任意正倍数等价。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0011：T1187, T1209, E0523。

**E0520** · \begin{paperbox}{填空 2}

令 $r=\sqrt{x^2+y^2}$，则在非原点 $f=2y\ln r$ 且 $|y|\le r$。于是 $|f|\le2r|\ln r|\to0$（$r\downarrow0$），与给定 $f(0,0)=0$ 相等，故原点连续；只讨论 $r>0$ 避免对数零点。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0083：T0241, E0520。

### 第6轮（专题2、试卷2）

**T0632** · \begin{taskbox}{清华 2024—2025 学年·微积分 A1·期末——三角定积分}

置 $t=\tan x$，当 $x\in[0,\pi/2)$ 时 $t\in[0,\infty)$，$dx=dt/(1+t^2)$ 且 $3\sin^2x+\cos^2x=(3t^2+1)/(1+t^2)$。原积分化为 $\int_0^\infty dt/(1+3t^2)=\pi/(2\sqrt3)$，端点按极限处理。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0006：T0632, T0684, E1035。

**T0633** · \begin{taskbox}{清华 2024—2025 学年·微积分 A1·期末——数列求和极限}

使用 $\sum_{k=1}^nk^3=n^2(n+1)^2/4$ 与 $\sum_{k=1}^nk^2=n(n+1)(2n+1)/6$，原比值简化为 $3(n+1)/[2(2n+1)]$，分子分母同除 $n$ 得极限 $3/4$。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

**E0646** · \begin{paperbox}{填空 13}

复合函数的实数定义域是 $1\le x\le2$；在开区间 $1<x<2$，内层 $\sqrt{x-1}$ 位于 $(0,1)$，可应用链式法则：$f'=[1/\sqrt{1-(x-1)}]\,[1/(2\sqrt{x-1})]=1/[2\sqrt{(x-1)(2-x)}]$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0146：T0386, E0646。

**E0647** · \begin{paperbox}{填空 14}

在 $\sin x\ne0$ 的点函数光滑；开区间内零点为 $-\pi,0,\pi$。在 $x=\pm\pi$，$|\sin x|$ 的左右斜率相反且乘子 $x\ne0$，不可导；在0，$[f(h)-f(0)]/h=|\sin h|\to0$，可导。故恰2处。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0147：T0387, E0647。

### 第7轮（专题2、试卷2）

**T0751** · \begin{taskbox}{清华2016级微积分A(1)期末·含双平方因子的不定积分（F06）}

在 $x\ne0$，部分分式 $8/[x(x^2+4)]=2/x-2x/(x^2+4)$。逐项积分得 $2\ln|x|-\ln(x^2+4)+C=\ln[x^2/(x^2+4)]+C$；在每个连通区间 $(-\infty,0)$ 或 $(0,\infty)$ 常数独立。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0292：T0751, E0660。

**T0762** · \begin{taskbox}{清华2013级微积分A(2)期中·带平方参数的定积分极限（F14）}

对 $x\in[0,1]$，$0\le\sqrt{x^3+a^2}-x^{3/2}=a^2/[\sqrt{x^3+a^2}+x^{3/2}]\le|a|$。故积分与 $\int_0^1x^{3/2}dx$ 的差绝对值不超过 $|a|$，趋零，结果 $2/5$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0301：T0762, E0600。

**E0774** · \begin{paperbox}{填空5：二阶Peano余项}

$e^x=1+x+x^2/2+o(x^2)$，所以 $e^x-(ax^2+bx+1)=(1-b)x+(1/2-a)x^2+o(x^2)$。除以 $x^2$ 后有有限零极限，必须先令 $b=1$ 消去 $1/x$ 项，再令 $a=1/2$，故 $a+b=3/2$。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

**E0776** · \begin{paperbox}{填空7：对数函数斜渐近线}

$x\ln(2+1/x)=x\ln2+x\ln(1+1/(2x))$。令 $u=1/(2x)\to0^+$，第二项为 $(1/2)\ln(1+u)/u\to1/2$，故与直线 $y=(\ln2)x+1/2$ 的差趋0。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0218：T0558, E0776。

### 第8轮（专题2、试卷2）

**T0883** · \begin{taskbox}{清华微积分 A(2)·全平面收敛的阶乘幂级数求和（THU-2025-A2-FINAL-Q15）}

项比绝对值 $\left|\frac{(n+1)x^{n+1}/(n+2)!}{nx^n/(n+1)!}\right|=|x|(n+1)/[n(n+2)]\to0$，故所有实数 $x$ 绝对收敛。$n/(n+1)!=1/n!-1/(n+1)!$，在 $x\ne0$ 求和得 $S=(e^x-1)-(e^x-1-x)/x=[(x-1)e^x+1]/x$。$x=0$ 原级数为0，右式极限也为0。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0363：T0883, E1525。

**T0881** · \begin{taskbox}{清华微积分 A(2)·有绝对可和扰动的交错调和级数（THU-2025-A2-FINAL-F04）}

$|\cos(n^3)|/n^2\le1/n^2$，扰动级数绝对收敛；$\sum(-1)^n/n$ 按 Leibniz 收敛，故总和收敛。对绝对值部分和，用 $|a+b|\ge|b|-|a|$ 得下界 $\sum_{n=1}^N1/n-\sum_{n=1}^\infty1/n^2\to\infty$，所以并非绝对收敛，而是条件收敛。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0361：T0881, E1514。

**E0905** · \begin{paperbox}{填空 1}

球半径 $R=5$，由对称性 $\iiint_Bx^2dV=\frac13\iiint_Br^2dV=\frac{4\pi}3\int_0^5r^4dr=4\pi5^5/15$。除以球体积 $4\pi5^3/3$ 得 $5^2/5=5$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0434：T1021, E0905。

**E0907** · \begin{paperbox}{填空 3}

区域 $0\le y\le x\le\pi$ 是三角形；$\sin x/x$ 在0处有连续延拓1，故可用 Fubini 交换次序。$\int_0^\pi(\sin x/x)(\int_0^xdy)\,dx=\int_0^\pi\sin x\,dx=2$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0436：T1023, E0907。

### 第9轮（专题2、试卷2）

**T1008** · \begin{taskbox}{清华微积分 A(2)·空间方向导数的单位化（THU-2025-A2-FINAL-F01）}

把题面在三维点给出的 $F=x^2+xy$ 理解为与 $z$ 无关的三元函数（此解释须保留说明），则 $\nabla F=(2x+y,x,0)$，在 $(1,0,1)$ 为 $(2,1,0)$。方向向量 $(2,-1,2)$ 的模为3，点积 $(2,1,0)\cdot(2,-1,2)/3=1$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；needs-review:three-dimensional-point-requires-z-independent-extension；文本重复候选组 XT0421：T1008, E1511。

**T1009** · \begin{taskbox}{清华微积分 A(2)·反正切复合函数的混合偏导（THU-2025-A2-FINAL-F02）}

$z=\arctan(xy^2)$，先求 $z_x=y^2/(1+x^2y^4)$，再在 $x=0$ 处求 $y$ 偏导（光滑性允许换序），$z_{xy}(0,y)=2y$，故 $z_{xy}(0,1)=2$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0422：T1009, E1512。

**E1035** · \begin{paperbox}{填空 8}

对 $x\in[0,\pi/2)$ 令 $u=\tan x$，有 $dx=du/(1+u^2)$、$3\sin^2x+\cos^2x=(1+3u^2)/(1+u^2)$。积分成为 $\int_0^\infty du/(1+3u^2)=\pi/(2\sqrt3)$。与本批 T0632 是同一数学问题的跨载体复录，不计两道唯一真题。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0006：T0632, T0684, E1035。

**E1037** · \begin{paperbox}{填空 10}

利用立方和公式 $\sum_{k=1}^nk^3=[n(n+1)/2]^2$ 和平方和 $\sum_{k=1}^nk^2=n(n+1)(2n+1)/6$，原式化简为 $3(n+1)/[2(2n+1)]\to3/4$；与本批 T0633 同型同值，但来源文字仍须语义核验。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；needs-review:semantic-duplicate-of-T0633-in-this-batch；文本重复候选组 XT0017：T0079, E1037。

### 第10轮（专题2、试卷2）

**T1129** · \begin{taskbox}{清华2008级多元微积分期中·椭圆区域的弱最大值原理（P02）}

若存在 $u<0$，连续性与紧致性给出全局最小值 $m<0$；因边界 $u\ge0$，极小点在内部。该点 $u_{xx}\ge0,u_{yy}\ge0$，故 $-2u_{xx}-3u_{yy}\le0$，但方程右端 $u^2=m^2>0$，矛盾。椭圆域非空且有界，结论成立。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0489：T1129, E0252。

**T1133** · \begin{taskbox}{清华2009级多元微积分期中·三元多项式在指定单位方向的导数（F05）}

$\nabla u=(1,2y,3z^2)$，在 $(1,1,1)$ 是 $(1,2,3)$。给定向量 $(2/3,-2/3,1/3)$ 模为 $\sqrt{4+4+1}/3=1$，故方向导数为 $2/3-4/3+3/3=1/3$。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0493：T1133, E0278。

**E1156** · \begin{paperbox}{填空 7 · 对称积分}

令 $I=\int_0^\pi x\sin^2x\,dx$。代换 $t=\pi-x$ 得 $I=\int_0^\pi(\pi-t)\sin^2t\,dt$，两式相加 $2I=\pi\int_0^\pi\sin^2t\,dt=\pi(\pi/2)$，故 $I=\pi^2/4$。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

**E1161** · \begin{paperbox}{解答 2 · 数列最大值}

取对数后比较 $g(t)=\ln t/t$，$g'(t)=(1-\ln t)/t^2$，故正实数上先增至 $t=e$ 再减。整数候选只需 $n=2,3$（$n=1$ 值1），且 $(3^{1/3})^6=9>(2^{1/2})^6=8$，所以唯一最大值 $3^{1/3}$ 在 $n=3$。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

### 第11轮（专题2、试卷2）

**T1256** · \begin{taskbox}{清华2005级多元微积分期末·坐标四面体上的外向通量（F11）}

外向通量对应 $F=(x,y,z)$，在闭四面体内光滑且 $\nabla\cdot F=3$。截距均为1的坐标四面体体积为 $1/6$，由 Gauss 定理通量为 $3/6=1/2$；三个坐标面上通量为零，斜面贡献正值。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0578：T1256, E0057。

**T1259** · \begin{taskbox}{清华2005级多元微积分期末·调和函数圆周外法向通量为零（P02a）}

对 $0<\rho<R$，闭圆盘 $\overline D_\rho$ 完全位于 $u\in C^2$ 的定义域内部。$\nabla u$ 的散度为 $\Delta u=0$，Green–Gauss 定理给 $\int_{\partial D_\rho}\nabla u\cdot n\,ds=\iint_{D_\rho}\Delta u\,dA=0$，即所求外法向导数积分为0。

状态：数学 `verified_against_current_archive_solution`；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:school-origin-not-reverified-from-original-PDF；文本重复候选组 XT0581：T1259, E0064。

**E1285** · \begin{paperbox}{III02}

令 $h=x-2$，分子 $x^2+ax+b=(4+2a+b)+(4+a)h+h^2$，分母 $\sin h=h+O(h^3)$。有限极限要求常数项0；极限等于 $4+a=4$，得 $a=0$、$b=-4$，回代分子为 $h(4+h)$，极限确为4。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

**E1284** · \begin{paperbox}{III01}

由在 $a$ 处可导，$f(a+3t)=f(a)+3tf'(a)+o(t)$，$f(a-2t)=f(a)-2tf'(a)+o(t)$。相减除以 $t$ 得 $5f'(a)=5\cdot2=10$；无需假设 $f$ 在邻域内处处可导。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

### 第12轮（专题2、试卷2）

**T1378** · \begin{taskbox}{原创复习 · 指数梯度场的曲线积分 · PKUTHU-1469}

势函数 $\Phi(x,y)=e^{xy}$ 在全平面光滑，$\partial_x\Phi=ye^{xy}$、$\partial_y\Phi=xe^{xy}$，正是给定场。任意分段 $C^1$ 路径的线积分等于 $\Phi(1,1)-\Phi(0,0)=e-1$。题面明确为原创复习题。

状态：数学 `verified_against_current_archive_solution`；明确原创练习，无本次来源认证主张。

**T1382** · \begin{taskbox}{原创复习综合题 · 圆盘二次矩积分 · PKUTHU-1488（非学校真题）}

在 $R>0$ 圆盘用极坐标 $x=r\cos\theta$、$dA=r\,dr\,d\theta$，有 $\int_0^{2\pi}\cos^2\theta\,d\theta=\pi$ 与 $\int_0^Rr^3dr=R^4/4$，乘积为 $\pi R^4/4$。题面明确为原创非学校真题。

状态：数学 `verified_against_current_archive_solution`；明确原创练习，无本次来源认证主张。

**E1413** · \begin{paperbox}{I03}

设 $r^2=x^2+y^2$。在非原点有理化得 $\frac{\sqrt{1+r^2}-1}{|x|+|y|}=\frac{r^2}{(\sqrt{1+r^2}+1)(|x|+|y|)}$。因分母第一因子至少2且 $r^2\le(|x|+|y|)^2$，绝对值不超过 $(|x|+|y|)/2\to0$。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

**E1412** · \begin{paperbox}{I02}

可先直接积分：$\int_0^\pi\sin(x+h)\,dx=2\cos h$，$\int_0^\pi\sin x\,dx=2$，所以原式为 $2(\cos h-1)/h$，由 $\cos h-1=O(h^2)$ 得极限0；无须未证明的一致交换极限。

状态：数学 `verified_against_current_archive_solution`；needs-review:school-origin-not-reverified-from-original-PDF。

## 本批结构与证据边界

- 已实际回读四份完整TeX，题框1500专题+1531试卷，卷内1531处解析，题槽总数3031；本批快照48个题面/解答配对、48个互异ID，历史QA10—QA19的626个互异ID无交集；每轮严格2T+2E。
- 四份源文件 Git blob SHA 与 QA19 的快照完全一致；源TeX未修改。精确文本重复候选来自仓库已有703组清单，不能当成已完成语义去重。
- E0004：数学收敛条件为 $\alpha>-1,\beta>-2$，但当前题面无选项，归档解答中的字母 D 不能凭现有TeX认证；需原卷核对。T1008：在三维点求 $F=x^2+xy$ 的方向导数须明确 $F$ 对 $z$ 无依赖，已按该解释复算。
- 未重开校方PDF（0页），未做学校原卷逐字核源；未运行XeLaTeX/PDF成功编译验收。结构扫描不构成数学证明；数学证明仅为上述逐题独立复算，不代替原始来源认证。
