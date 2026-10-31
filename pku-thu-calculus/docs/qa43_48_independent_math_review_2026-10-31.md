# QA43 · 新增48题槽独立数学严格质检（2026-10-31）

- 主线：QA42 的 **1595/3031**；本批新验 **48** 个不与 QA10—QA42 历史重复的题槽（专题24，试卷24；12轮各2+2）。累计 **1643/3031（54.21%）**，仍待 **1388**。
- 已逐项核读原生题面、归档答案、条件、公式，并从定义、展开、微分或定积分重推；48项与归档数学结论一致，未触发原书TeX数学勘误。
- 四份原生源文件合计3031题答槽（808、692、1273、258），源Git blob SHA逐一记录；本批48组原题、答案以完整LaTeX片段另存快照。
- 学校原卷PDF本批没有打开（0页），48槽来源均仍待原校资料确认；原创训练题不计作清北正式考题。跨来源同文候选 24 槽，仅是文本提示，不能宣称语义去重完成。
- 结构守卫脚本供提交后运行；没有CI/XeLaTeX成功编译凭据，不能把脚本存档等同实际执行。

## 源原生 TeX 的 Git blob SHA

- `book/01-topics-foundations.tex`：808 组，`0da52b9560510b01f81976b51374838a85fe46de`
- `book/02-topics-advanced.tex`：692 组，`bc8049784dee6d565e150e3715d72e6f3db1bbe2`
- `book/03-exams-historical.tex`：1273 组，`18741541b32acdf8c22d78a4eec5a5ffff134a96`
- `book/04-exams-current.tex`：258 组，`4901ebc6ff2201418b69d94587a04bcec46b7851`

## 逐题独立推导

### 原第1轮

**T0013**（专题；`01-topics-foundations.tex`）：在半开基本区间 $[-1,1)$ 定义 $g(0)=g(-1)=0$，$g(x)=\operatorname{sgn}(x)\sqrt{|x|}$（其余点），再按 $F(x+2)=F(x)$ 延拓。奇整数点的值均为0；将 $-x$ 移回基本区间，利用 $g(-t)=-g(t)$（端点按周期一致）证明奇性；在 $[0,1)$ 原函数不变。

**T0017**（专题；`01-topics-foundations.tex`）：在仅含两点的数集上三元条件真空成立，却可令两点函数值相等，故原断言不充分。若 $|E|\ge3$，任选固定三点满足严格同向；对任意另一对 $x<y$，把五个点去重排序，相邻三点条件迫使每一对相邻函数差非零且同号，于是全体严格递增或全体严格递减。

**E0008**（试卷；`03-exams-historical.tex`）：左侧极限 $f(1^-)=2^1+1=3$；右侧因周期2对应 $f(-1^+)=2^{-1}+1=3/2$。周期延拓分段光滑，Dirichlet 收敛定理给跳点的 Fourier 和是左右极限平均，即 $S(1)=\tfrac12(3+3/2)=9/4$。

**E0011**（试卷；`03-exams-historical.tex`）：零点处 $\log(1+x)/x^{3/2}\sim x^{-1/2}$，可积；无穷远处 $\log(1+x)/x^{3/2}=O((\log x)x^{-3/2})$，按 $\int_1^\infty(\log x)x^{-3/2}\,dx<\infty$ 判为收敛。被积函数非负，亦绝对收敛。

### 原第2轮

**T0133**（专题；`01-topics-foundations.tex`）：令 $u_{k,n}=k^2/n^2,v_{k,n}=(k^2-k)/n^2$。因 $0\le v\le u$ 且 $\log(1+t)$ 在 $t\ge0$ 的 Lipschitz 常数不超过1，归一化和差绝对值不超过 $\sum_{k=1}^n k/n^3=O(1/n)$。极限化为 $\int_0^1\log(1+t^2)\,dt=\log2-2+\pi/2$。

**T0135**（专题；`01-topics-foundations.tex`）：每个 $m\ge1$ 有 $|x_{n+m}-x_n|\le\sum_{k=n+1}^\infty k^{-2}\le\int_n^\infty t^{-2}\,dt=1/n$。故差分满足一致的 Cauchy 条件，实数完备性保证收敛；再令 $m\to\infty$ 得 $|S-x_n|\le1/n$。

**E0133**（试卷；`03-exams-historical.tex`）：曲面为 $z=r=\sqrt{x^2+y^2}$ 的图形，在不含原点的圆盘投影上 $z_x=x/r,z_y=y/r$，面积倍率 $\sqrt{1+z_x^2+z_y^2}=\sqrt2$。柱面围成半径2的圆盘，面积为 $4\pi$，所以曲面面积 $4\sqrt2\pi$。

**E0141**（试卷；`03-exams-historical.tex`）：矩阵 $A=\begin{pmatrix}1&2\\-1&4\end{pmatrix}$ 的行列式特征方程 $(\lambda-2)(\lambda-3)=0$。对应独立特征向量 $(2,1)^T$ 与 $(1,1)^T$，故常系数系统通解为 $C_1e^{2t}(2,1)^T+C_2e^{3t}(1,1)^T$。

### 原第3轮

**T0260**（专题；`01-topics-foundations.tex`）：令 $h=x-\pi$，整数角满足 $\sin(m(\pi+h))=(-1)^m\sin(mh)$，$\sin(n(\pi+h))=(-1)^n\sin(nh)$，第一极限为 $(-1)^{m-n}m/n$。奇数 $n$ 时 $\cos(n\arccos x)$ 在0为0，其导数于0等于 $n\sin(n\pi/2)$，因此第二极限为 $(-1)^{(n-1)/2}n$，负整数亦适用。

**T0262**（专题；`01-topics-foundations.tex`）：若 $f'(x_0)$ 存在，取 $x\ne x_0$ 时 $\varphi(x)=[f(x)-f(x_0)]/(x-x_0)$、在 $x_0$ 取导数，差商极限保证 $\varphi$ 连续。反向代回分解式，差商即 $\varphi(x)$，极限为 $\varphi(x_0)$。

**E0268**（试卷；`03-exams-historical.tex`）：无旋条件是 $\partial_xF_2=\partial_yF_1$，即 $f'(x)y+f(x)+2=2xy+x^2$。比较 $y$ 系数与常数项得 $f'=2x$ 且 $f=x^2-2$，二者相容。积分 $F_1=xy^2+2y$ 得势 $\Phi=x^2y^2/2+2xy+C(y,z)$；比较 $F_2=(x^2-2)y+2x,F_3=z$ 得 $C=-y^2+z^2/2+\mathrm{const}$。

**E0269**（试卷；`03-exams-historical.tex`）：上向图形 $z=1-x^2-y^2/4$ 给向量面积元 $(2x,y/2,1)\,dxdy$，因此通量核为 $2x^2z+y^2z+3xy$。椭圆参数 $x=r\cos\theta,y=2r\sin\theta$，Jacobian $2r$，交叉项积分为零，余项为 $2(\int_0^1r^3(1-r^2)\,dr)(\int_0^{2\pi}(2\cos^2\theta+4\sin^2\theta)\,d\theta)=\pi$。

### 原第4轮

**T0390**（专题；`01-topics-foundations.tex`）：两段在0的函数值均趋0；右差商 $\arctan(1/\sqrt h)\to\pi/2$，左差商 $(\pi/2)(e^{\sin h}-1)/h\to\pi/2$，故可导。右侧导数为 $\arctan(1/\sqrt x)-\sqrt x/[2(1+x)]$，左侧为 $(\pi/2)e^{\sin x}\cos x$，二者在0的极限均为 $\pi/2=f'(0)$，导数连续。

**T0397**（专题；`01-topics-foundations.tex`）：对 $x>0$ 同除 $x^{2t}$，得 $(x\lambda^t+1)/(\lambda^t+x)$，$\lambda=e^{1-x}/x^2$。$\log\lambda=1-x-2\log x$ 严格递减且在1为0，故 $0<x<1$ 时极限 $x$，$x>1$ 时为 $1/x$；另核 $x=0$ 得0、$x=1$ 得1。两段连续拼接，1处左右导数为 $1,-1$，其余按段求导。

**E0392**（试卷；`03-exams-historical.tex`）：偏导矩阵为 $\begin{pmatrix}-\sin\varphi\cos\theta&-\cos\varphi\sin\theta\\-\sin\varphi\sin\theta&\cos\varphi\cos\theta\end{pmatrix}$，行列式展开为 $-\sin\varphi\cos\varphi(\cos^2\theta+\sin^2\theta)=-\sin\varphi\cos\varphi$。

**E0397**（试卷；`03-exams-historical.tex`）：切向量 $\mathbf r'(t)=(1,2t,3t^2)$；与平面法向量 $(1,2,1)$ 点积为 $1+4t+3t^2=(t+1)(3t+1)$。所以 $t=-1$ 或 $-1/3$，代回得 $(-1,1,-1)$ 与 $(-1/3,1/9,-1/27)$。

### 原第5轮

**T0510**（专题；`01-topics-foundations.tex`）：在0附近 $\tan u-\sin u=(u+u^3/3+O(u^5))-(u-u^3/6+O(u^5))=u^3/2+O(u^5)$。代入 $u=x^2$ 得 $x^6/2+O(x^{10})$，与 $x^6$ 同阶，故 $n=6$。

**T0511**（专题；`01-topics-foundations.tex`）：有理化可得分子 $(\tan x-\sin x)/(\sqrt{1+\tan x}+\sqrt{1+\sin x})\sim x^3/4$。分母 $x\log(1+x)-x^2=x(x-x^2/2+O(x^3))-x^2=-x^3/2+O(x^4)$。相除趋于 $-1/2$，近0时根号与对数均有定义。

**E0519**（试卷；`03-exams-historical.tex`）：分子分母除以 $y>0$，得 $x/(1+x^2/y)$。当 $x\to0,y\to+\infty$，有 $x^2/y\to0$，故分母趋1而分子趋0，极限0。

**E0526**（试卷；`03-exams-historical.tex`）：代入 $u=x+y,v=x-y$ 得 $f=2x,g=x^2-y^2$，逐项微分 Jacobian 矩阵是 $\begin{pmatrix}2&0\\2x&-2y\end{pmatrix}$；此处题目要求矩阵而非行列式。

### 原第6轮

**T0631**（专题；`01-topics-foundations.tex`）：当 $x\to0^+$，令 $t=-\log x$，积分尾部与 $\int^\infty t^pe^{-t/2}\,dt$ 同阶，任意实数 $p$ 可积。$x\to1^-$ 时 $-\log x\sim1-x$ 且 $\sqrt x\to1$，核与 $(1-x)^{p-2}$ 等价；指数大于 $-1$ 的充要条件是 $p>1$。

**T0635**（专题；`01-topics-foundations.tex`）：在 $|x|<1$ 取 $x=\sin t$，令 $Y(t)=y(\sin t)$，链式法则得 $Y''=(1-x^2)y''-xy'$。方程变为 $Y''+Y=0$，故 $Y=A\cos t+B\sin t$，回代 $y=A\sqrt{1-x^2}+Bx$，其两项线性独立。

**E0650**（试卷；`03-exams-historical.tex`）：对 $\sin x\ne0$，记 $h=\sin t-\sin x$，则 $\log(\sin t/\sin x)=\log(1+h/\sin x)$，与分母 $-\!h$ 相消，指数对数极限为 $-x/\sin x$（极值点处亦按 $h\to0$）。所以 $f=e^{-x/\sin x}$。原点两侧趋 $e^{-1}\ne f(0)$，属可去；非零 $k\pi$ 附近 $\sin x$ 异号且 $x$ 不趋零，函数一侧趋0一侧无界，属第二类。

**E0651**（试卷；`03-exams-historical.tex`）：在0两段取值极限一致且为0。右差商 $\arctan(1/\sqrt h)\to\pi/2$，左差商 $(\pi/2)(e^{\sin h}-1)/h\to\pi/2$。右导函数的额外项 $-\sqrt x/[2(1+x)]\to0$，左导函数趋 $\pi/2$，因此 $f'(0)=\pi/2$ 且导数连续。

### 原第7轮

**T0759**（专题；`01-topics-foundations.tex`）：由参数基本定理 $e^{-a^2x^2}-e^{-b^2x^2}=\int_{a^2}^{b^2}x^2e^{-ux^2}\,du$。非负核允许 Tonelli 换序，积分化为 $(\sqrt\pi/2)\int_{a^2}^{b^2}u^{-1/2}\,du=\sqrt\pi(b-a)$；0端的表观 $x^{-2}$ 奇性因差分抵消而可去。

**T0760**（专题；`01-topics-foundations.tex`）：写作 $h(x^{-p})$，$h(u)=\log(1+u)-u/(1+u)$。$x\downarrow0$ 时 $u\to\infty$，$h(u)=\log u-1+o(1)=-p\log x-1+o(1)$，可积。$x\to\infty$ 时 $u\to0$，Taylor 给 $h(u)=u^2/2+O(u^3)$，与 $x^{-2p}/2$ 等价，故收敛恰当 $p>1/2$。

**E0777**（试卷；`03-exams-historical.tex`）：原点连续要求 $\alpha>0$，但可导更强。沿 $y$ 轴无关，此为一元函数差商 $\operatorname{sgn}(h)|h|^{\alpha-1}\sin(1/h^4)$。$\alpha>1$ 时受 $|h|^{\alpha-1}$ 夹逼趋0；$\alpha\le1$ 可选正弦为 $0,\pm1$ 的两组趋零序列，使差商不趋有限同一值，故充要 $\alpha>1$。

**E0786**（试卷；`03-exams-historical.tex`）：在 $x=1$ 两侧接续至二阶，函数值条件 $a+c=e$，一阶条件 $2a+b=e$，二阶条件 $2a-b=e$。解得 $a=c=e/2,b=0$。两侧均是光滑函数，接合的0、1、2阶值匹配是二阶可导的充分条件。

### 原第8轮

**T0882**（专题；`02-topics-advanced.tex`）：指数幂级数 $e^{t^2}=\sum_{n\ge0}t^{2n}/n!$ 在任意紧区间一致收敛，可积分得到 $F(x)=\sum_{n\ge0}x^{2n+1}/((2n+1)n!)$。比值或根值判别说明对所有复数 $x$ 绝对收敛，Taylor 收敛半径 $+\infty$。

**T0884**（专题；`02-topics-advanced.tex`）：偶函数仅有余弦系数。$a_0=(2/\pi)\int_0^\pi(\pi x/2-x^2/4)\,dx=\pi^2/3$；分部积分两次并用端点导数 $f'(\pi)=0,f'(0^+)=\pi/2$，得 $a_n=-1/n^2$。故 Fourier 级数为 $\pi^2/6-\sum_{n\ge1}\cos(nx)/n^2$；绝对一致收敛且等于连续分段光滑周期延拓。

**E0904**（试卷；`03-exams-historical.tex`）：固定 $(x_0,y_0)$，先由 $y$ 向连续性选端点 $y_\pm=y_0\pm\delta$ 使 $f(x_0,y_\pm)$ 与 $f(x_0,y_0)$ 接近，再由两端点处 $x$ 向连续性保证 $f(x,y_\pm)$ 同时接近。对任意中间 $y$，单调性（无论增减方向）使 $f(x,y)$ 处于两个端点函数值之间，因此联合极限为 $f(x_0,y_0)$。

**E0909**（试卷；`03-exams-historical.tex`）：球面上 $y^2+z^2=1-x^2$ 等，原1形式化为 $d[x-x^3/3+2y-2y^3/3+3z-z^3]$，故与所取球面路径无关。端点势值为 $2$ 与 $-2$，积分 $4$。

### 原第9轮

**T1007**（专题；`02-topics-advanced.tex`）：令 $r^2=s^2+t^2$，则 $e^{st}-1=st+O(r^4)$，第二自变量为 $r^2$，到 $(1,0)$ 的距离为 $O(r^2)$，故原 $o(\text{距离})$ 复合后是 $o(r^2)$。于是 $g=-st-s^2-t^2+o(r^2)$，而 $s^2+st+t^2\ge r^2/2$，从而原点为严格局部极大，值0。

**T1011**（专题；`02-topics-advanced.tex`）：先对 $y$ 积分得到 $\int_0^{1/2}\sqrt{3x}\,dx+\int_{1/2}^1\sqrt{1-x^2}\,dx$。首项 $1/\sqrt6$；第二项以 $\frac12[x\sqrt{1-x^2}+\arcsin x]$ 代边界得 $\pi/6-\sqrt3/8$，总和 $1/\sqrt6+\pi/6-\sqrt3/8$。

**E1031**（试卷；`03-exams-historical.tex`）：用 $\sin x=x-x^3/6+O(x^5)$，分子 $x^3/6+O(x^5)$；$\log(1+t^3)/t=t^2+O(t^5)$ 在0连续延拓，积分是 $x^3/3+O(x^6)$。比值趋 $(1/6)/(1/3)=1/2$。

**E1038**（试卷；`03-exams-historical.tex`）：计算 $f'=e^{-x^2}(1-2x^2)$、$f''=2xe^{-x^2}(2x^2-3)$。在 $x>0$ 按 $1/\sqrt2$ 分增减，唯一极大值为 $1/\sqrt{2e}$；凹凸在 $\sqrt{3/2}$ 变号，那里是唯一拐点。$x\to+\infty$ 变0给水平渐近线 $y=0$，$x\downarrow0$ 无极点发散。

### 原第10轮

**T1132**（专题；`02-topics-advanced.tex`）：设 $u=x/y,v=y/z$，则 $du=y^{-1}dx-xy^{-2}dy$，$dv=z^{-1}dy-yz^{-2}dz$，故 $dw=f_u\,du+f_v\,dv$，按 $dx,dy,dz$ 收集系数得 $dw=(f_u/y)\,dx+(f_v/z-xf_u/y^2)\,dy-(yf_v/z^2)\,dz$。条件 $yz\ne0$ 必需。

**T1135**（专题；`02-topics-advanced.tex`）：正向矩阵 $\partial(x,y)/\partial(\rho,\varphi)=\begin{pmatrix}\cos\varphi&-\rho\sin\varphi\\\sin\varphi&\rho\cos\varphi\end{pmatrix}$，行列式 $\rho>0$，故可局部求逆。逆 Jacobian 是 $\begin{pmatrix}\cos\varphi&\sin\varphi\\-\sin\varphi/\rho&\cos\varphi/\rho\end{pmatrix}$。

**E1162**（试卷；`03-exams-historical.tex`）：对 $x\ne0$，$f'=-e^{1/x}/x^2<0$、$f''=e^{1/x}(1+2x)/x^4$，故两侧各自递减，凹凸在 $x=-1/2$ 变号。$x\to0^-$ 趋0，$x\to0^+$ 趋无穷，故0仅左连续；全体非零值为正且 $f(0)=0$，所以0为全局最小点。两端无穷远水平线为 $y=1$，0右侧竖直渐近线。

**E1164**（试卷；`03-exams-historical.tex`）：取 $u=y'$，方程给 $u'/\sqrt{1+u^2}=1/(1-x)$；积分 $\operatorname{arsinh}u=-\log(1-x)+C$，由 $u(0)=0$ 得 $C=0$。于是 $u=\frac12[(1-x)^{-1}-(1-x)]$；积分且用 $y(0)=0$ 得 $y=-\tfrac12\log(1-x)-x/2+x^2/4$。在 $x<1$ 方程右端光滑确保唯一。

### 原第11轮

**T1261**（专题；`02-topics-advanced.tex`）：由 $y^2\le x\le y+2$ 且 $-1\le y\le2$，得 $0\le x\le4$。$x\le1$ 时 $y\in[-\sqrt x,\sqrt x]$；$1\le x\le4$ 时 $y\in[x-2,\sqrt x]$。因此换序后正是两段相应 $dy\,dx$ 积分。

**T1262**（专题；`02-topics-advanced.tex`）：两块竖切区域共同满足 $x,y\ge0$、$y\le\sqrt3x$、$x^2+y^2\le R^2$：因为直线与圆交于 $(R/2,\sqrt3 R/2)$。转极坐标给 $0\le\theta\le\pi/3,0\le r\le R$ 且面积元 $r\,dr\,d\theta$。

**E1292**（试卷；`04-exams-current.tex`）：对非零 $x$，乘积链式法则给 $f'=3x^2\sin(1/x)-x\cos(1/x)$；在0，差商 $h^2\sin(1/h)\to0$，故 $f'(0)=0$。最后 $|f'(x)|\le3x^2+|x|\to0$，可导函数的导数也在0连续。

**E1296**（试卷；`04-exams-current.tex`）：$f$ 为奇函数，$f'=(x^2-1)/[2(1+x^2)]$，故在 $(-\infty,-1),(1,\infty)$ 增、$(-1,1)$ 减；$\pm1$ 分别为局部极大、极小。$f''=2x/(1+x^2)^2$ 给原点拐点。因正半轴由局部负值递增至无穷，除0外另有唯一正根 $c>1$，负根 $-c$ 对称。$x\to\pm\infty$ 的斜渐近线分别 $y=x/2\mp\pi/2$。

### 原第12轮

**T1384**（专题；`02-topics-advanced.tex`）：$u_{xx}=6x,u_{yy}=-6x$，所以 $\Delta u=0$。在圆周 $x=R\cos\theta,y=R\sin\theta$ 有 $u=R^3\cos(3\theta)$，平均值 $(R^3/2\pi)\int_0^{2\pi}\cos3\theta\,d\theta=0=u(0,0)$；标题明示原创训练而非校方试卷。

**T1386**（专题；`02-topics-advanced.tex`）：以 $x=\cos\theta$，$Y(\theta)=\cos(m\theta)$，有 $Y''=-m^2Y$，且 $Y''=(1-x^2)y''-xy'$。故 $y(x)=\cos(m\arccos x)$ 在 $(-1,1)$ 满足所给 Chebyshev 方程；乘常数 $2^{1-m}$ 不改齐次式。

**E1415**（试卷；`04-exams-current.tex`）：置 $v=\sqrt{1+e^x}>1$，$dv=e^x\,dx/(2v)$，原积分为 $2\int x\,dv=2xv-2\int v\,dx$。因 $dx=2v\,dv/(v^2-1)$，有 $\int v\,dx=2v+\log[(v-1)/(v+1)]$。代回得 $2xv-4v-2\log[(v-1)/(v+1)]+C$，且正数范围保证对数合法。

**E1419**（试卷；`04-exams-current.tex`）：令 $F=2x^2+y^2+z^2-4xz$，正则域 $F_z=2(z-2x)\ne0$。由 $F_x+F_z z_x=0$ 得 $z_x=2(x-z)/(2x-z)$。再次求导：$F_{xx}+2F_{xz}z_x+F_{zz}z_x^2+F_z z_{xx}=0$，即 $4-8z_x+2z_x^2+2(z-2x)z_{xx}=0$，从而 $z_{xx}=(2-4z_x+z_x^2)/(2x-z)$，与归档求导式等价。

## 未完成的独立验收

- 官方学校原始试卷PDF：本批0页，所有来源状态 `needs-review`（包括标题中的民间/样卷/第三方与原创训练）。
- 对跨来源同文候选仍需逐一核源、语义去重，不把题槽数等同独立校方真题数。
- 整书 XeLaTeX/PDF 成功构建与 GitHub Actions 运行结果本批未核实。
- 数学独立推导载于本文，机器校验仅核快照、源blob、ID及格式，不能替代数学证明。
