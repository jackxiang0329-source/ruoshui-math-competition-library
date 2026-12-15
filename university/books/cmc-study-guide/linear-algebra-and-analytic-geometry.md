---
title: ""
author: ""
date: ""
geometry: "a4paper,inner=22mm,outer=18mm,top=22mm,bottom=22mm"
fontsize: 11pt
mainfont: "Noto Serif"
sansfont: "Noto Sans"
CJKmainfont: "Noto Serif CJK SC"
CJKsansfont: "Noto Sans CJK SC"
colorlinks: true
linkcolor: "MidnightBlue"
urlcolor: "teal"
header-includes:
  - |
    \usepackage{tikz}
    \usetikzlibrary{calc,arrows.meta,positioning,decorations.pathmorphing,angles,quotes,intersections,patterns}
    \usepackage{xcolor}
    \usepackage{fancyhdr}
    \usepackage{eso-pic}
    \usepackage{amsmath,amssymb,mathtools}
    \renewcommand{\figurename}{图}
    \renewcommand{\contentsname}{目录}
    \definecolor{navy}{HTML}{0B2447}
    \definecolor{tealx}{HTML}{145A62}
    \definecolor{goldx}{HTML}{C99A3D}
    \pagestyle{fancy}
    \fancyhf{}
    \fancyhead[LE,RO]{\small\color{gray}全国大学生数学竞赛辅导教程：线性代数与解析几何篇}
    \fancyhead[LO,RE]{\small\color{gray}三千弱水杂谈}
    \fancyfoot[C]{\thepage}
    \AddToShipoutPictureBG{\AtPageCenter{\rotatebox{45}{\textcolor[gray]{0.94}{\fontsize{34}{34}\selectfont 三千弱水杂谈}}}}
---

\begin{titlepage}
\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
\fill[navy] (current page.south west) rectangle (current page.north east);
\shade[left color=navy,right color=tealx] (current page.south west) rectangle (current page.north east);
\fill[white,opacity=.96] ($(current page.north west)+(15mm,-15mm)$) rectangle ($(current page.south east)+(-15mm,18mm)$);
\node[anchor=north,text=navy,font=\bfseries\fontsize{25}{30}\selectfont,align=center] at ($(current page.north)+(0,-27mm)$) {全国大学生数学竞赛\\辅导教程};
\node[anchor=north,text=tealx,font=\bfseries\fontsize{19}{24}\selectfont] at ($(current page.north)+(0,-61mm)$) {线性代数与解析几何篇};
\draw[goldx,line width=1.2pt] ($(current page.north)+(-58mm,-73mm)$)--($(current page.north)+(58mm,-73mm)$);
\node[text=gray,font=\small] at ($(current page.north)+(0,-81mm)$) {系统讲解 · 精选问题 · 严格解答 · 结构提升};
% coordinate axes
\coordinate (O) at ($(current page.center)+(-35mm,-14mm)$);
\draw[-{Latex[length=3mm]},navy,line width=1pt] ($(O)+(-45mm,0)$)--($(O)+(47mm,0)$) node[right] {$x$};
\draw[-{Latex[length=3mm]},navy,line width=1pt] ($(O)+(0,-35mm)$)--($(O)+(0,42mm)$) node[above] {$z$};
\draw[-{Latex[length=3mm]},navy,line width=1pt] ($(O)+(-22mm,-18mm)$)--($(O)+(28mm,23mm)$) node[above right] {$y$};
% vector subspace planes
\filldraw[fill=blue!18,draw=blue!55,opacity=.85] ($(O)+(-35mm,-14mm)$)--($(O)+(15mm,-8mm)$)--($(O)+(33mm,18mm)$)--($(O)+(-18mm,12mm)$)--cycle;
\filldraw[fill=goldx!18,draw=goldx!80,opacity=.7] ($(O)+(-15mm,-28mm)$)--($(O)+(30mm,-8mm)$)--($(O)+(8mm,31mm)$)--($(O)+(-30mm,12mm)$)--cycle;
\draw[-{Latex[length=2.5mm]},very thick,blue!70!black] (O)--($(O)+(24mm,9mm)$) node[right] {$v_1$};
\draw[-{Latex[length=2.5mm]},very thick,tealx] (O)--($(O)+(9mm,27mm)$) node[above] {$v_2$};
\draw[-{Latex[length=2.5mm]},very thick,goldx] (O)--($(O)+(-18mm,17mm)$) node[above left] {$v_3$};
% ellipse and hyperbola style curves on right
\coordinate (G) at ($(current page.center)+(50mm,-15mm)$);
\draw[tealx,line width=1.2pt] (G) ellipse [x radius=25mm,y radius=13mm];
\draw[goldx,line width=.9pt,dashed] ($(G)+(0,-28mm)$) .. controls ($(G)+(-22mm,-8mm)$) and ($(G)+(-22mm,8mm)$) .. ($(G)+(0,28mm)$);
\draw[goldx,line width=.9pt,dashed] ($(G)+(0,-28mm)$) .. controls ($(G)+(22mm,-8mm)$) and ($(G)+(22mm,8mm)$) .. ($(G)+(0,28mm)$);
\draw[gray!55] ($(G)+(-31mm,-17mm)$)--($(G)+(31mm,17mm)$);
\node[anchor=west,text=navy,font=\large] at ($(current page.center)+(35mm,47mm)$) {$A=P\Lambda P^{-1}$};
\node[anchor=west,text=navy,font=\large] at ($(current page.center)+(35mm,35mm)$) {$Ax=\lambda x$};
\node[anchor=west,text=tealx,font=\large] at ($(current page.center)+(33mm,-52mm)$) {$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$};
\node[anchor=west,text=tealx,font=\large] at ($(current page.center)+(25mm,-66mm)$) {$x^TQx=1$};
\node[anchor=west,text=navy,font=\large] at ($(current page.center)+(-78mm,-62mm)$) {$\det(A)=\prod_i\lambda_i$};
\node[anchor=west,text=navy,font=\large] at ($(current page.center)+(-78mm,-76mm)$) {$\operatorname{rank}A+\operatorname{nullity}A=n$};
\node[anchor=south,text=navy,font=\large] at ($(current page.south)+(0,32mm)$) {三千弱水杂谈};
\node[anchor=south,text=gray,font=\small] at ($(current page.south)+(0,22mm)$) {以代数洞察结构 · 以几何理解空间};
\end{tikzpicture}
\end{titlepage}
\clearpage
\tableofcontents
\clearpage

# 前言

本书面向全国大学生数学竞赛数学专业组及相近层次的本科竞赛训练，内容覆盖线性代数与解析几何中最核心、最常用于综合题的结构：线性方程组、矩阵与秩、向量空间、线性映射、特征值、标准形、内积空间、正定性、奇异值分解，以及仿射空间、直线与平面、圆锥曲线、二次曲面和矩阵化几何方法。

本书在形成过程中经历八轮结构迭代，并在此基础上完成两轮逐题数学复核。前几轮主要完成“代数结构—矩阵工具—几何解释”的知识主线搭建、题型与术语统一、谱理论与矩阵分解扩充、二次型与仿射/射影几何内容补强，以及交叉引用和版式整理；后续迭代继续增加矩阵分析、广义谱理论、空间距离、二次曲面与综合优化问题。两轮逐题复核则重点检查题设是否充分、实数域与复数域约定是否一致、相似与合同是否混淆、内积中的共轭位置、退化与零维边界、等号条件、谱论与 Jordan 理论的前置依赖，以及解析几何中平行、相交、相切和无穷远情形是否完整。与单纯公式手册不同，本书强调每个结论的使用条件、证明链与几何意义，尽量把“为什么成立”写进解答本身。

在此基础上，本稿进一步把前置 30 讲从提纲式知识网络扩充为可用于系统复习与自学的讲义：每讲均补充定义、定理链、证明方法、典型模型、失效边界与关联训练。涉及投影、SVD、仿射组合、空间位置关系、圆锥曲线、二次曲面、主轴、重心坐标与极点-极线等几何内容时，统一使用 TikZ 矢量图示意，使代数公式与几何对象能够相互对应。500 道训练题及其解答继续沿用两轮逐题数学复核后的版本，并在本次整合中再次执行编号、锚点、双向链接、题面-解答配对和 LaTeX 编译一致性检查。

书中题目以经典命题、自拟重述和竞赛型改编为主。对未核验到唯一原题出处的题目，不作虚假的年份与题号归属，而统一标注为“经典命题·自拟重述”。读者使用时建议先独立判断结构，再计算；尤其要区分相似与合同、线性组合与仿射组合、一般可逆变换与正交变换所保持的不变量。

**记号与范围约定。** 除非题面另有说明，本书讨论有限维向量空间，底域 $\mathbb F$ 取 $\mathbb R$ 或 $\mathbb C$。矩阵 $A^*$ 在实数情形表示转置、复数情形表示共轭转置；复内积采用第一变量线性的约定 $\langle x,y\rangle=y^*x$。在纯代数对偶空间中，$T^*:W^*\to V^*$ 仍表示对偶映射 $\phi\mapsto\phi\circ T$，其矩阵是普通转置而非共轭转置。

# 线性代数与解析几何竞赛知识体系（30讲）

## 第01讲 线性方程组与消元

**学习目标**

本讲要把“解方程”提升为“判断线性系统的结构”。竞赛中真正重要的不是机械消元，而是从增广矩阵中同时读出相容性、自由度、参数分支以及解集的仿射结构。

**1. 基本对象与等价变形**

设 $A\in\mathbb F^{m\times n}$，$b\in\mathbb F^m$。方程组 $Ax=b$ 的未知量是 $x\in\mathbb F^n$。初等行变换等价于左乘可逆矩阵 $P$，于是
$$
Ax=b\iff PAx=Pb.
$$
因此对增广矩阵 $(A\mid b)$ 做行变换不会改变解集。注意：对系数矩阵做列变换会改变未知量坐标，不能在没有同步变换未知量时直接用于“保持原方程组”。

**2. 相容性与解空间维数**

Rouché--Capelli 判据为
$$
Ax=b\text{ 可解}\iff \operatorname{rank}A=\operatorname{rank}(A\mid b).
$$
若可解，取一个特解 $x_0$，则全部解为
$$
x=x_0+z,\qquad z\in\ker A.
$$
所以解集是平移后的核，即仿射空间 $x_0+\ker A$，其维数为
$$
\dim\ker A=n-\operatorname{rank}A.
$$
这解释了“主元个数 + 自由变量个数 = 未知数个数”。

**3. 参数题的标准处理流程**

含参数时先观察哪些子式、主元或行列式可能为零，再按这些临界参数分类。不要在尚未说明非零之前除以参数表达式。例如主元候选为 $t-1$ 时，必须把 $t=1$ 单独讨论。对方阵系统，若题目问“对任意 $b$ 唯一可解”，这等价于 $A$ 可逆，也等价于 $\det A\ne0$、$\operatorname{rank}A=n$、$\ker A=\{0\}$。

**4. 左零空间与相容性**

有限维内积空间中
$$
\operatorname{im}A=(\ker A^*)^\perp.
$$
因此 $Ax=b$ 可解当且仅当
$$
y^*b=0\quad\text{对所有 }y\in\ker A^*.
$$
这是把“消元”改写成“正交性条件”的重要形式，尤其适合参数右端和矩阵方程。

**5. 竞赛常用结论**

- 齐次系统总有零解；存在非零解当且仅当 $\operatorname{rank}A<n$。
- 非齐次解集若非空，是 $\ker A$ 的仿射平移；只有 $b=0$ 时它才是线性子空间。
- 若 $A$ 满列秩，则可解时解唯一；若 $A$ 满行秩，则对每个 $b$ 都可解。
- 若 $A$ 既满行秩又满列秩，则必须是方阵并且可逆。

**6. 易错点与边界**

“唯一解”与“对任意右端都有唯一解”是不同命题；矩形矩阵一般不可能对任意 $b$ 同时唯一可解。讨论解空间维数时必须先确认系统可解；否则“维数 $n-r$”只属于齐次核，而不是空的非齐次解集。

**关联训练：** [题 1.01](#prob-1-01)、[题 1.03](#prob-1-03)、[题 1.04](#prob-1-04)、[题 1.11](#prob-1-11)。

## 第02讲 矩阵初等变换与秩

**学习目标**

秩是线性代数中最稳定的维数不变量之一。本讲把“行最简形”与“像空间维数”统一起来，并建立竞赛中最常用的一组秩估计。

**1. 秩的多种等价定义**

对 $A\in\mathbb F^{m\times n}$，以下量相等：非零行最简形主元数、列空间维数、行空间维数、最大非零子式的阶数，统称 $\operatorname{rank}A$。因此秩既是计算量，也是映射 $x\mapsto Ax$ 的像维数。

**2. 可逆变换保持秩**

若 $P,Q$ 可逆，则
$$
\operatorname{rank}(PAQ)=\operatorname{rank}A.
$$
左乘 $P$ 只是对像空间作同构，右乘 $Q$ 只是改变定义域中的基。由此可用行、列初等变换把矩阵化到标准秩形
$$
PAQ=\begin{pmatrix}I_r&0\\0&0\end{pmatrix}.
$$

**3. 三个基本不等式**

对尺寸相容的矩阵：
$$
\operatorname{rank}(AB)\le \min\{\operatorname{rank}A,\operatorname{rank}B\},
$$
$$
\operatorname{rank}(A+B)\le \operatorname{rank}A+\operatorname{rank}B,
$$
以及 Sylvester 不等式
$$
\operatorname{rank}(AB)\ge \operatorname{rank}A+\operatorname{rank}B-n,
$$
其中 $n$ 是内维。前两个来自像空间包含关系；第三个可从 $B$ 的像在 $\ker A$ 中最多损失多少维来证明。

**4. 秩与扰动**

由次可加性可得
$$
|\operatorname{rank}A-\operatorname{rank}B|\le \operatorname{rank}(A-B).
$$
特别地，秩一扰动 $A+uv^*$ 的秩与 $A$ 至多相差 $1$。这类结论常用于低秩更新、矩阵补边和参数矩阵。

**5. 拼接矩阵与子空间**

若 $A,B$ 行数相同，则
$$
\operatorname{col}[A\ B]=\operatorname{col}A+\operatorname{col}B,
$$
故
$$
\operatorname{rank}[A\ B]
=\operatorname{rank}A+\operatorname{rank}B
-\dim(\operatorname{col}A\cap\operatorname{col}B).
$$
这比单纯“数主元”更适合证明题。

**6. 易错点与边界**

行变换保持行空间但一般不保持列空间本身，只保持列空间维数；列变换同理。秩不是连续函数：矩阵元素任意小扰动也可能改变秩，所以“秩的 Lipschitz”只能理解为上面的秩差不等式，而不是对普通矩阵范数的连续估计。

**关联训练：** [题 2.01](#prob-2-01)、[题 2.03](#prob-2-03)、[题 2.11](#prob-2-11)、[题 2.14](#prob-2-14)。

## 第03讲 行列式与体积

**学习目标**

行列式既是判定可逆性的代数量，又是线性变换对有向体积的缩放因子。竞赛题常在“多线性 - 交替性 - 多项式因子 - 几何体积”之间切换。

**1. 定义性结构**

$n$ 阶行列式是列向量的交替多线性函数，并归一化为 $\det I=1$。因此交换两列变号，一列加上另一列倍数不变，一列乘标量则整体乘该标量。由此可推出
$$
\det(AB)=\det A\det B,
$$
以及 $A$ 可逆当且仅当 $\det A\ne0$。

**2. 体积解释**

列向量 $v_1,\dots,v_n$ 张成平行体的有向体积为
$$
\det[v_1\ \cdots\ v_n],
$$
普通体积为其绝对值。线性变换 $x\mapsto Ax$ 把所有 $n$ 维体积统一乘以 $|\det A|$。若 $\det A=0$，说明至少一个方向被压扁，像落在低维子空间中。

**3. Vandermonde 型技巧**

对
$$
V(x_1,\dots,x_n)=\det(x_i^{j-1})
$$
，当 $x_i=x_j$ 时两行相同，所以 $x_j-x_i$ 是因子。所有差因子的总次数与行列式总次数相同，再比较最高次项即可得到
$$
V=\prod_{i<j}(x_j-x_i).
$$
这体现了“先找零点因子，再比较次数与常数”的标准竞赛策略。

**4. 伴随矩阵、Jacobi 公式与低秩更新**

当 $A$ 可逆时
$$
A^{-1}=\frac{\operatorname{adj}A}{\det A}.
$$
可微矩阵曲线 $A(t)$ 在可逆点满足 Jacobi 公式
$$
\frac{d}{dt}\det A(t)=\det A(t)\,\operatorname{tr}(A(t)^{-1}A'(t)).
$$
秩一更新则有矩阵行列式引理
$$
\det(A+uv^*)=\det A\,(1+v^*A^{-1}u).
$$

**5. Cauchy--Binet 与 Gram 体积**

若 $A$ 为 $m\times n$、$B$ 为 $n\times m$，$m\le n$，则 $\det(AB)$ 可写成所有 $m$ 阶子式乘积之和。取 $B=A^*$ 可得到 Gram 行列式与所有坐标投影体积之间的平方和关系。

**6. 易错点与边界**

行列式只对方阵定义；“体积缩放因子”为 $|\det A|$，而不是 $\det A$，后者带方向。使用 Jacobi 公式时若 $A(t)$ 不可逆，必须改用伴随矩阵形式 $\frac d{dt}\det A=\operatorname{tr}(\operatorname{adj}(A)A')$。

**关联训练：** [题 3.01](#prob-3-01)、[题 3.03](#prob-3-03)、[题 3.04](#prob-3-04)、[题 3.12](#prob-3-12)。

## 第04讲 向量空间与子空间

**学习目标**

从“向量的坐标”过渡到“空间本身的结构”。竞赛证明中，很多看似矩阵的问题最终只是生成、线性无关、基扩充和维数公式。

**1. 子空间判据**

非空集合 $U\subseteq V$ 是线性子空间，当且仅当对任意 $u,v\in U$ 与标量 $\alpha,\beta$ 有 $\alpha u+\beta v\in U$。实际使用时通常验证 $0\in U$、加法封闭、数乘封闭。

**2. 张成、线性无关与基**

$\operatorname{span}S$ 是包含 $S$ 的最小子空间。有限向量组线性无关意味着表示唯一；一组基同时满足“生成整个空间”和“线性无关”。有限维中，任何线性无关组都可扩充成基，任何生成组都可删减成基。

**3. 维数公式**

对有限维子空间 $U,W\le V$：
$$
\dim(U+W)=\dim U+\dim W-\dim(U\cap W).
$$
由 $\dim(U+W)\le\dim V$ 得
$$
\dim(U\cap W)\ge\dim U+\dim W-\dim V.
$$
这类维数下界在“不可能性”证明中非常常见。

**4. 商空间**

对 $U\le V$，商空间 $V/U$ 的元素是陪集 $v+U$。有限维时
$$
\dim(V/U)=\dim V-\dim U.
$$
商空间不是“删掉几个坐标”，而是把属于 $U$ 的方向全部视为零。其泛性质是：任何满足 $U\subseteq\ker T$ 的线性映射 $T:V\to W$ 唯一因子化为 $V\to V/U\to W$。

**5. 同构定理的统一图景**

第一同构定理给
$$
V/\ker T\cong\operatorname{im}T.
$$
第二、第三同构定理本质上都是“先商掉共同方向，再比较剩余自由度”。竞赛中若出现多个嵌套子空间，优先寻找自然商映射而不是直接选坐标。

**6. 易错点与边界**

两个子空间的并一般不是子空间，除非一方包含另一方。多个子空间的维数不能机械使用普通集合的容斥公式；三子空间时会出现额外的结构项。

**关联训练：** [题 4.01](#prob-4-01)、[题 4.03](#prob-4-03)、[题 4.11](#prob-4-11)、[题 4.14](#prob-4-14)。

## 第05讲 线性映射与核像

**学习目标**

把矩阵看成线性映射的坐标表达。核描述“哪些方向被压成零”，像描述“能够到达哪些方向”，二者由秩-零度定理统一。

**1. 核与像**

对 $T:V\to W$：
$$
\ker T=\{v:T(v)=0\},\qquad \operatorname{im}T=\{T(v):v\in V\}.
$$
二者都是子空间。$T$ 单射当且仅当 $\ker T=\{0\}$；$T$ 满射当且仅当 $\operatorname{im}T=W$。

**2. 秩-零度定理**

若 $V$ 有限维，则
$$
\dim V=\dim\ker T+\dim\operatorname{im}T.
$$
证明的核心是先取 $\ker T$ 的基，再扩充为 $V$ 的基；新增基向量的像构成 $\operatorname{im}T$ 的基。

**3. 同维自映射的等价性**

当 $T:V\to V$ 且 $V$ 有限维时，单射、满射、可逆三者等价。这个结论严重依赖“有限维且定义域、陪域同维”；无限维情形可出现单射不满射或满射不单射。

**4. 复合映射的结构**

对 $S:U\to V$、$T:V\to W$，有
$$
\ker S\subseteq\ker(TS),\qquad \operatorname{im}(TS)\subseteq\operatorname{im}T.
$$
进一步由 $T$ 在 $\operatorname{im}S$ 上的限制可得到 Sylvester 型秩估计。若某次幂 $T^k$ 的核或像稳定，则后续会出现 Fitting 分解式的结构稳定。

**5. 短正合列**

序列
$$
0\to U\xrightarrow{\alpha}V\xrightarrow{\beta}W\to0
$$
正合意味着 $\alpha$ 单射、$\beta$ 满射且 $\operatorname{im}\alpha=\ker\beta$。有限维时
$$
\dim V=\dim U+\dim W.
$$
并且在线性空间范畴中总可选择补空间使短正合列分裂。

**6. 易错点与边界**

不要把 $\ker(TS)$ 误写成 $\ker S+\ker T$；$\ker T$ 位于 $V$，而 $\ker S$ 位于 $U$，甚至不在同一空间。比较对象之前先检查它们的定义域。

**关联训练：** [题 5.01](#prob-5-01)、[题 5.03](#prob-5-03)、[题 5.11](#prob-5-11)、[题 5.13](#prob-5-13)。

## 第06讲 秩不等式与分块矩阵

**学习目标**

分块矩阵题的核心不是“把块当标量算”，而是利用可逆块初等变换、Schur 补和像核维数关系，把复杂矩阵化到容易读秩的形式。

**1. Sylvester 与 Frobenius 秩不等式**

若 $A$ 为 $m\times n$、$B$ 为 $n\times p$，则
$$
\operatorname{rank}(AB)\ge\operatorname{rank}A+\operatorname{rank}B-n.
$$
更一般地，尺寸相容时
$$
\operatorname{rank}(ABC)
\ge\operatorname{rank}(AB)+\operatorname{rank}(BC)-\operatorname{rank}B.
$$
证明时最好把 $B$ 的像作为中间空间，计算限制映射损失的核维数。

**2. Schur 补**

若 $A$ 可逆，则
$$
M=\begin{pmatrix}A&B\\C&D\end{pmatrix}
$$
通过可逆块消元可化为
$$
\begin{pmatrix}A&0\\0&D-CA^{-1}B\end{pmatrix}.
$$
因此
$$
\operatorname{rank}M=\operatorname{rank}A+
\operatorname{rank}(D-CA^{-1}B),
$$
且
$$
\det M=\det A\,\det(D-CA^{-1}B).
$$
$D-CA^{-1}B$ 就是关于 $A$ 的 Schur 补。

**3. 分块逆与 Woodbury 思想**

Schur 补可直接推出分块逆公式。低秩更新中，Sherman--Morrison--Woodbury 公式把大矩阵逆转化为小维度修正，是竞赛与数值线性代数共同的重要结构。

**4. 半正定分块矩阵**

对实对称或 Hermitian 分块矩阵
$$
M=\begin{pmatrix}A&B\\B^*&C\end{pmatrix},\qquad A\succ0,
$$
有
$$
M\succeq0\iff C-B^*A^{-1}B\succeq0.
$$
正定情形同理把 $\succeq$ 换成 $\succ$。这是二次型配方的矩阵版本。

**5. 易错点与边界**

Schur 补公式需要被消去的主块可逆；若不可逆不能直接写 $A^{-1}$，需要改用广义逆或更细的像空间条件。块矩阵相乘时必须严格核对尺寸，不能把非交换矩阵块当标量交换次序。

**关联训练：** [题 6.01](#prob-6-01)、[题 6.03](#prob-6-03)、[题 6.11](#prob-6-11)、[题 6.12](#prob-6-12)。

## 第07讲 基、坐标与过渡矩阵

**学习目标**

理解“向量不变，坐标随基改变；算子不变，矩阵随基相似”。这是后面相似标准形、二次型合同和坐标几何的统一起点。

**1. 坐标列与基矩阵**

设 $\mathcal B=(b_1,\dots,b_n)$、$\mathcal C=(c_1,\dots,c_n)$。若矩阵 $P$ 的第 $j$ 列是 $c_j$ 在基 $\mathcal B$ 下的坐标，则
$$
[x]_{\mathcal B}=P[x]_{\mathcal C},\qquad
[x]_{\mathcal C}=P^{-1}[x]_{\mathcal B}.
$$
这个方向是最容易写反的地方。

**2. 线性算子的矩阵变换**

若 $A=[T]_{\mathcal B}$，则在基 $\mathcal C$ 下
$$
[T]_{\mathcal C}=P^{-1}AP.
$$
因此同一线性算子的不同矩阵表示互相相似。迹、行列式、特征多项式、最小多项式、秩等都是相似不变量。

**3. 主动变换与被动换基**

“换基”是同一对象换坐标，属于被动变换；“把向量真的送到另一个向量”是主动线性变换。两者公式经常互为逆矩阵，解析几何中若不区分这两种观点，很容易把 $P^{-1}AP$、$P^TAP$ 与 $P^{-T}AP^{-1}$ 混淆。

**4. 构造适合问题的基**

竞赛中常通过选基使矩阵变简单：
- 以核和像的基构造秩标准形；
- 以特征向量构造对角形；
- 以 Jordan 链构造 Jordan 形；
- 以内积正交基构造正交对角化；
- 以二次型正负方向构造惯性标准形。

**5. 易错点与边界**

相似变换针对线性算子；合同变换 $P^TAP$ 针对二次型或双线性型。两者保持的不变量不同，绝不能互换。若基不是同一空间中的基，过渡矩阵甚至没有定义。

**关联训练：** [题 7.01](#prob-7-01)、[题 7.03](#prob-7-03)、[题 7.11](#prob-7-11)。

## 第08讲 直和、商空间与投影

**学习目标**

把空间分解为若干互补方向，并用投影算子编码这种分解。直和与商空间是“拆开”和“压掉”两个互补视角。

**1. 直和**

若 $V=U+W$ 且 $U\cap W=\{0\}$，记作
$$
V=U\oplus W.
$$
此时每个 $x\in V$ 都有唯一分解 $x=u+w$，$u\in U,w\in W$。唯一性与交为零完全等价。

**2. 投影算子**

给定直和 $V=U\oplus W$，定义
$$
P(u+w)=u.
$$
则 $P^2=P$，并且
$$
\operatorname{im}P=U,\qquad\ker P=W.
$$
反之任意幂等算子 $P^2=P$ 都给出
$$
V=\operatorname{im}P\oplus\ker P.
$$
由于最小多项式整除 $t(t-1)$，而 $t$ 与 $t-1$ 互素，所以幂等算子在任意域上都可对角化，特征值只能是 $0,1$。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.9,>=Latex]
  \draw[->,gray!70] (-0.5,0)--(6.1,0) node[right] {$U$};
  \draw[->,gray!70] (0,-0.5)--(0,4.5) node[above] {$W$};
  \coordinate (O) at (0,0);
  \coordinate (X) at (4.8,3.4);
  \coordinate (U) at (4.8,0);
  \draw[very thick,tealx,->] (O)--(X) node[midway,above left] {$x$};
  \draw[very thick,navy,->] (O)--(U) node[midway,below] {$u=Px$};
  \draw[very thick,goldx,->] (U)--(X) node[midway,right] {$w=(I-P)x$};
  \draw[dashed,gray] (X)--(U);
  \node[below left] at (O) {$0$};
\end{tikzpicture}
\caption{直和分解与投影：$x=u+w$，其中 $u\in\operatorname{im}P$、$w\in\ker P$。}
\label{fig:directsum-projection}
\end{figure}


**3. 正交投影与一般投影**

一般投影只要求 $P^2=P$；正交投影还要求在内积空间中 $P=P^*$。此时
$$
\ker P=(\operatorname{im}P)^\perp,
$$
并具有最佳逼近性质。不要把“投影”自动理解为“正交投影”。

**4. 两个可交换投影**

若 $P,Q$ 都是投影且 $PQ=QP$，则 $PQ$ 仍是投影，并且
$$
\operatorname{im}(PQ)=\operatorname{im}P\cap\operatorname{im}Q.
$$
这把子空间交转化为算子乘积。

**5. 商空间的互补视角**

若 $V=U\oplus W$，则 $V/U\cong W$，但该同构依赖于补空间的选择；商空间本身不依赖任何补空间。理解这一点有助于区分“自然对象”和“选基后的具体实现”。

**6. 易错点与边界**

$P+Q$ 一般不是投影；只有在额外条件下，例如 $PQ=QP=0$，才有 $(P+Q)^2=P+Q$。两个子空间即使交为零，也未必张成整个空间。

**关联训练：** [题 8.01](#prob-8-01)、[题 8.03](#prob-8-03)、[题 8.11](#prob-8-11)。

## 第09讲 特征值、特征向量与不变量

**学习目标**

特征值把线性变换中“方向不变、只发生伸缩”的部分抽取出来；迹、行列式和特征多项式则把整个谱压缩成坐标无关的不变量。

**1. 特征多项式与谱**

对 $A\in\mathbb F^{n\times n}$，定义
$$
\chi_A(\lambda)=\det(\lambda I-A).
$$
若 $\chi_A(\lambda)=0$，则 $A-\lambda I$ 不可逆，从而存在非零 $v$ 使 $Av=\lambda v$。在复数域上，特征多项式总完全分裂；在实数域上可能出现共轭复根。

**2. 代数重数与几何重数**

$\lambda$ 的代数重数是它作为 $\chi_A$ 根的重数，几何重数是
$$
\dim\ker(A-\lambda I).
$$
总有 $1\le g_\lambda\le a_\lambda$。所有几何重数之和达到 $n$ 时矩阵可对角化。

**3. 迹与行列式**

在特征多项式完全分裂时，按代数重数计
$$
\operatorname{tr}A=\sum_i\lambda_i,
\qquad
\det A=\prod_i\lambda_i.
$$
即使不求出所有根，也可用迹与行列式迅速得到谱的和与积。

**4. 不同特征值对应的特征向量线性无关**

若 $v_i$ 分别属于互异特征值 $\lambda_i$，则 $v_i$ 线性无关。常用证明是对最短线性关系作用 $A-\lambda_kI$，把项数减一并产生矛盾。

**5. 多项式谱映射**

若 $Av=\lambda v$，则对任意多项式 $p$ 有
$$
p(A)v=p(\lambda)v.
$$
因此矩阵多项式在特征方向上的作用完全转化为标量多项式。后面矩阵函数、预解式和最小多项式都以此为基础。

**6. 易错点与边界**

“迹相同、行列式相同”远不足以推出矩阵相似；它们只是相似不变量的一部分。实矩阵的复特征向量通常不在 $\mathbb R^n$ 中，讨论谱时要明确底域。

**关联训练：** [题 9.01](#prob-9-01)、[题 9.02](#prob-9-02)、[题 9.03](#prob-9-03)、[题 9.11](#prob-9-11)。

## 第10讲 可对角化与最小多项式

**学习目标**

判断一个算子是否能被“拆成互不耦合的一维方向”。特征向量基、几何重数、最小多项式无重根是同一结构的不同表述。

**1. 可对角化的等价条件**

对 $n$ 维空间上的算子 $A$，以下条件等价：
- 存在基使 $A$ 的矩阵为对角矩阵；
- 存在 $n$ 个线性无关的特征向量；
- 各特征空间的直和等于整个空间；
- 若最小多项式在底域分裂，则它没有重根。

**2. 最小多项式**

$m_A(t)$ 是首一且次数最低、满足 $m_A(A)=0$ 的多项式。它整除任何使 $p(A)=0$ 的多项式，特别整除特征多项式。$m_A$ 的根集合与 $A$ 的特征值集合相同。

**3. 无重根为何意味着可对角化**

若
$$
m_A(t)=\prod_{i=1}^s(t-\lambda_i)
$$
且根互异，则这些线性因子两两互素。由 Bézout/中国剩余思想可构造谱投影
$$
P_i=\prod_{j\ne i}\frac{A-\lambda_jI}{\lambda_i-\lambda_j},
$$
满足 $P_i^2=P_i$、$\sum_iP_i=I$，其像正是 $E_{\lambda_i}$，从而得到特征空间直和分解。

**4. 简单充分条件**

若 $A$ 有 $n$ 个互异特征值，则自动得到 $n$ 个线性无关特征向量，因此可对角化。但“特征多项式有重根”并不意味着不可对角化，例如单位矩阵。

**5. 同时对角化**

一族两两可交换且各自可对角化的算子，在适当条件下可同时对角化。常用方法是在一个算子的每个特征空间内继续对角化其余算子。

**6. 易错点与边界**

最小多项式“无重根”必须在底域上分裂。例如实旋转矩阵的最小多项式 $t^2+1$ 无重根，但在 $\mathbb R$ 上不分裂，因此不能在实数域对角化。

**关联训练：** [题 10.01](#prob-10-01)、[题 10.02](#prob-10-02)、[题 10.11](#prob-10-11)、[题 10.15](#prob-10-15)。

## 第11讲 Cayley--Hamilton 与矩阵多项式

**学习目标**

把高次矩阵运算降维为有限维多项式余数问题。Cayley--Hamilton 定理是矩阵幂、逆矩阵、指数函数和线性递推之间的桥梁。

**1. Cayley--Hamilton 定理**

每个方阵都满足自身特征多项式：
$$
\chi_A(A)=0.
$$
若
$$
\chi_A(t)=t^n+c_{n-1}t^{n-1}+\cdots+c_0,
$$
则
$$
A^n=-c_{n-1}A^{n-1}-\cdots-c_0I.
$$
因此任何更高次幂都可递推降到 $I,A,\dots,A^{n-1}$ 的线性组合。

**2. 利用多项式除法计算矩阵函数**

若 $m_A$ 是最小多项式，任意多项式 $p$ 可写
$$
p=q m_A+r,\qquad \deg r<\deg m_A.
$$
于是
$$
p(A)=r(A).
$$
实际计算时优先使用最小多项式，而不是次数更高的特征多项式。

**3. 求逆**

若 $A$ 可逆，则特征多项式常数项非零。由 $\chi_A(A)=0$ 可把常数项移到另一侧，再乘 $A^{-1}$，把 $A^{-1}$ 写成 $A$ 的多项式。二维时
$$
A^{-1}=\frac{(\operatorname{tr}A)I-A}{\det A}.
$$

**4. 二阶递推与矩阵幂**

对 $2\times2$ 矩阵，若 $\tau=\operatorname{tr}A$、$\delta=\det A$，则
$$
A^{k+2}=\tau A^{k+1}-\delta A^k.
$$
矩阵幂问题因此可转化为标量二阶递推，进一步可用特征根法、生成函数或 Chebyshev 型多项式处理。

**5. 矩阵指数**

$e^{tA}$ 可按幂级数定义；若已知最小多项式，也可以把 $e^{tx}$ 在谱点上作 Hermite 插值，得到有限阶多项式表示。Jordan 形提供最透明的闭式结构。

**6. 易错点与边界**

不能把矩阵多项式的变量当普通标量随意约分；只有与 $A$ 交换的对象才能安全进行类似标量的代数操作。求逆公式必须先确认 $A$ 可逆。

**关联训练：** [题 11.01](#prob-11-01)、[题 11.03](#prob-11-03)、[题 11.11](#prob-11-11)。

## 第12讲 内积、正交与 Gram--Schmidt

**学习目标**

内积把长度、角度、正交和最佳逼近引入向量空间。竞赛中需同时掌握实内积与复内积的共轭约定。

**1. 内积与范数**

本书在复数情形采用第一变量线性的约定
$$
\langle x,y\rangle=y^*x.
$$
因此
$$
\langle x,y\rangle=\overline{\langle y,x\rangle},
\qquad \|x\|=\sqrt{\langle x,x\rangle}.
$$
实数情形退化为普通点积。

**2. Cauchy--Schwarz 与等号条件**

$$
|\langle x,y\rangle|\le\|x\|\|y\|.
$$
若 $y\ne0$，考虑
$$
x-\frac{\langle x,y\rangle}{\|y\|^2}y
$$
的范数平方即可得到不等式。等号当且仅当 $x,y$ 线性相关。

**3. Pythagoras 与 Bessel**

若 $u\perp v$，则
$$
\|u+v\|^2=\|u\|^2+\|v\|^2.
$$
若 $e_1,\dots,e_m$ 为正交规范组，则
$$
\sum_{j=1}^m|\langle x,e_j\rangle|^2\le\|x\|^2,
$$
差值正是 $x$ 去掉这些正交分量后的剩余范数平方。

**4. Gram--Schmidt 正交化**

从线性无关组 $v_1,\dots,v_k$ 出发：
$$
u_1=v_1,
$$
$$
u_j=v_j-\sum_{i<j}\frac{\langle v_j,u_i\rangle}{\langle u_i,u_i\rangle}u_i.
$$
则 $u_j$ 两两正交，并且
$$
\operatorname{span}(u_1,\dots,u_j)
=\operatorname{span}(v_1,\dots,v_j).
$$


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.95,>=Latex]
  \coordinate (O) at (0,0);
  \coordinate (V1) at (5,0.8);
  \coordinate (V2) at (3.2,3.6);
  \coordinate (P) at (3.65,0.58);
  \draw[->,very thick,navy] (O)--(V1) node[right] {$v_1$};
  \draw[->,very thick,tealx] (O)--(V2) node[above] {$v_2$};
  \draw[->,very thick,goldx] (P)--(V2) node[midway,right] {$u_2$};
  \draw[dashed,gray] (V2)--(P) node[midway,below right] {$\operatorname{proj}_{u_1}v_2$};
  \draw (3.54,0.83)--(3.79,0.87)--(3.83,0.62);
  \node at (2.2,-0.15) {$u_1=v_1$};
\end{tikzpicture}
\caption{Gram--Schmidt 的第二步：从 $v_2$ 中减去沿 $u_1$ 的投影。}
\label{fig:gram-schmidt}
\end{figure}


**5. Gram 矩阵**

$G=(\langle v_i,v_j\rangle)$ 半正定；$G$ 正定当且仅当 $v_i$ 线性无关。$\det G$ 是由这些向量张成的平行体体积平方。

**6. 易错点与边界**

复内积中不能漏掉共轭；如果改用第二变量线性的约定，投影系数与伴随公式会相应改变。Gram--Schmidt 在某一步出现 $u_j=0$，恰说明原向量组到该步已经线性相关。

**关联训练：** [题 12.01](#prob-12-01)、[题 12.03](#prob-12-03)、[题 12.11](#prob-12-11)。

## 第13讲 正交投影与最小二乘

**学习目标**

把“距离最小”转化为“残差正交”。这是线性代数中从几何最优化到正规方程的基本范式。

**1. 正交分解定理**

有限维内积空间中，对任意子空间 $U$：
$$
V=U\oplus U^\perp.
$$
每个 $x$ 唯一写成
$$
x=P_Ux+(x-P_Ux),
$$
其中第一项在 $U$，第二项在 $U^\perp$。

**2. 最佳逼近**

对任意 $u\in U$：
$$
\|x-u\|^2
=\|x-P_Ux\|^2+\|P_Ux-u\|^2.
$$
因此 $P_Ux$ 是 $U$ 中唯一最近点。

**3. 矩阵投影公式**

若 $A\in\mathbb F^{m\times n}$ 满列秩，则到 $\operatorname{col}A$ 的正交投影为
$$
P=A(A^*A)^{-1}A^*.
$$
它满足
$$
P^2=P,\qquad P^*=P,
$$
从而确为正交投影。

**4. 最小二乘正规方程**

最小化
$$
\|Ax-b\|_2
$$
等价于要求残差 $r=b-Ax_*$ 正交于 $\operatorname{col}A$：
$$
A^*(Ax_*-b)=0.
$$
若 $A$ 满列秩，则
$$
x_*=(A^*A)^{-1}A^*b.
$$
若秩亏，最小二乘解一般不唯一，此时 Moore--Penrose 伪逆给出最小范数解。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.95,>=Latex]
  \draw[thick,navy] (-0.5,0.2)--(6,1.4) node[right] {$\operatorname{col}A$};
  \coordinate (B) at (4.2,4.0);
  \coordinate (P) at (3.55,0.98);
  \draw[->,very thick,tealx] (0,0)--(B) node[above] {$b$};
  \draw[->,very thick,navy] (0,0)--(P) node[below right] {$Ax_*=Pb$};
  \draw[very thick,goldx] (P)--(B) node[midway,right] {$r=b-Ax_*$};
  \draw (3.42,1.19)--(3.64,1.23)--(3.69,1.01);
  \node[gray] at (4.55,2.3) {$r\perp\operatorname{col}A$};
\end{tikzpicture}
\caption{最小二乘的几何意义：残差正交于列空间。}
\label{fig:least-squares}
\end{figure}


**5. 加权最小二乘**

若权矩阵 $W\succ0$，最小化
$$
(Ax-b)^*W(Ax-b)
$$
得到正规方程
$$
A^*WAx=A^*Wb.
$$
本质上是在 $W$ 定义的内积中做正交投影。

**6. 易错点与边界**

正规方程始终给必要充分条件，但显式公式 $(A^*A)^{-1}A^*b$ 需要 $A$ 满列秩。不要把“投影到列空间”误写为“投影到行空间”。

**关联训练：** [题 13.01](#prob-13-01)、[题 13.02](#prob-13-02)、[题 13.03](#prob-13-03)、[题 13.11](#prob-13-11)。

## 第14讲 实对称矩阵与谱定理

**学习目标**

掌握实对称/Hermitian 矩阵为什么拥有最理想的谱结构，并把谱定理转化为 Rayleigh 商、极小极大原理和特征值扰动的工具。

**1. 谱定理**

若 $A=A^T\in\mathbb R^{n\times n}$，则存在正交矩阵 $Q$ 与实对角矩阵 $\Lambda$ 使
$$
A=Q\Lambda Q^T.
$$
复数情形若 $A=A^*$，则存在酉矩阵 $U$ 使 $A=U\Lambda U^*$，且全部特征值实。

**2. 不同特征空间正交**

若 $Au=\lambda u$、$Av=\mu v$ 且 $\lambda\ne\mu$，由
$$
\langle Au,v\rangle=\langle u,Av\rangle
$$
得到 $(\lambda-\mu)\langle u,v\rangle=0$，故 $u\perp v$。

**3. Rayleigh 商**

对 $x\ne0$：
$$
R_A(x)=\frac{x^TAx}{x^Tx}.
$$
在正交特征基中它是特征值的加权平均，所以
$$
\lambda_{\min}\le R_A(x)\le\lambda_{\max},
$$
等号恰在相应极值特征空间中达到。

**4. Courant--Fischer 原理**

按 $\lambda_1\le\cdots\le\lambda_n$ 排序，可写成子空间上的 min-max 或 max-min：
$$
\lambda_k
=\min_{\dim S=k}\ \max_{0\ne x\in S}R_A(x).
$$
这是交错定理、Weyl 单调性和许多谱不等式的根源。

**5. 主子矩阵与交错**

实对称矩阵的主子矩阵特征值与原矩阵特征值交错。几何上可理解为把 Rayleigh 商限制到一个余维一的子空间，极值选择空间受到约束。

**6. 易错点与边界**

只有正规矩阵才能酉对角化；只有 Hermitian 矩阵保证特征值实。普通可对角化矩阵的特征向量不一定正交，不能直接使用 Rayleigh 商加权平均论证。

**关联训练：** [题 14.01](#prob-14-01)、[题 14.02](#prob-14-02)、[题 14.03](#prob-14-03)、[题 14.11](#prob-14-11)。

## 第15讲 正定矩阵与二次型

**学习目标**

建立“二次型正性 - 特征值正性 - 主子式正性 - Cholesky/平方根 - 凸性”之间的等价链。

**1. 正定、半正定与 Loewner 次序**

对实对称或 Hermitian 矩阵 $A$：
$$
A\succ0\iff x^*Ax>0\quad(0\ne x),
$$
$$
A\succeq0\iff x^*Ax\ge0\quad(\forall x).
$$
定义 $A\succeq B$ 当且仅当 $A-B\succeq0$。

**2. 谱判据**

Hermitian 矩阵 $A$ 正定当且仅当所有特征值都正；半正定当且仅当所有特征值非负。于是
$$
\lambda_{\min}\|x\|^2\le x^*Ax\le\lambda_{\max}\|x\|^2.
$$

**3. Sylvester 判据**

实对称矩阵正定当且仅当所有顺序主子式都正。二维情形为
$$
\begin{pmatrix}a&b\\b&c\end{pmatrix}\succ0
\iff a>0,\ ac-b^2>0.
$$
证明可通过配方或 Schur 补。

**4. 正定平方根与 Cholesky**

若 $A\succ0$，存在唯一正定平方根 $A^{1/2}\succ0$，满足 $(A^{1/2})^2=A$。同时存在可逆下三角矩阵 $L$ 使
$$
A=LL^*.
$$
因此
$$
x^*Ax=\|L^*x\|^2.
$$

**5. 二次型的合同与惯性**

变量替换 $x=Py$ 使矩阵变为 $P^*AP$，这是合同而非相似。合同保持正、负、零惯性指数，但一般不保持特征值。

**6. 易错点与边界**

$x^TAx$ 只依赖 $A$ 的对称部分 $(A+A^T)/2$。对非对称矩阵直接说“正定矩阵”容易引起约定歧义，竞赛中最好先明确取对称/Hermitian 矩阵。

**关联训练：** [题 15.01](#prob-15-01)、[题 15.03](#prob-15-03)、[题 15.11](#prob-15-11)、[题 15.14](#prob-15-14)。

## 第16讲 奇异值与 SVD

**学习目标**

把任意矩阵分解成“旋转/酉变换 + 沿正交方向伸缩 + 再旋转”，并理解奇异值如何控制秩、范数、伪逆和低秩逼近。

**1. 奇异值分解**

对 $A\in\mathbb F^{m\times n}$，存在酉/正交矩阵 $U,V$ 使
$$
A=U\Sigma V^*,
$$
其中 $\Sigma$ 的非负对角元
$$
\sigma_1\ge\sigma_2\ge\cdots\ge0
$$
为奇异值，并满足 $\sigma_i^2$ 是 $A^*A$ 的特征值。

**2. 几何意义**

右奇异向量 $v_i$ 是输入空间中的正交主方向，$A$ 把它送到
$$
Av_i=\sigma_i u_i.
$$
因此单位球在 $A$ 下变为可能退化的椭球，非零半轴长度为 $\sigma_i$，方向为 $u_i$。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.88,>=Latex]
  \begin{scope}[xshift=-3.8cm]
    \draw[->,gray] (-2,0)--(2.2,0) node[right] {$x_1$};
    \draw[->,gray] (0,-2)--(0,2.2) node[above] {$x_2$};
    \draw[very thick,tealx] (0,0) circle (1.55);
    \draw[->,navy,very thick] (0,0)--(1.55,0) node[below right] {$v_1$};
    \draw[->,navy,very thick] (0,0)--(0,1.55) node[above left] {$v_2$};
    \node at (0,-2.45) {单位圆};
  \end{scope}
  \draw[->,very thick,goldx] (-0.9,0)--(0.9,0) node[midway,above] {$A=U\Sigma V^*$};
  \begin{scope}[xshift=3.8cm,rotate=18]
    \draw[->,gray] (-2.7,0)--(2.9,0);
    \draw[->,gray] (0,-1.8)--(0,1.9);
    \draw[very thick,tealx] (0,0) ellipse (2.35 and 1.05);
    \draw[->,navy,very thick] (0,0)--(2.35,0) node[below right] {$\sigma_1u_1$};
    \draw[->,navy,very thick] (0,0)--(0,1.05) node[above left] {$\sigma_2u_2$};
    \node at (0,-2.25) {像椭圆};
  \end{scope}
\end{tikzpicture}
\caption{SVD 的几何解释：右奇异向量给输入主方向，奇异值给伸缩量，左奇异向量给输出主方向。}
\label{fig:svd-ellipse}
\end{figure}


**3. 秩与四个基本子空间**

非零奇异值个数等于 $\operatorname{rank}A$。零奇异值对应 $\ker A$；非零右奇异向量张成 $(\ker A)^\perp$，非零左奇异向量张成 $\operatorname{im}A$。

**4. 算子范数与 Frobenius 范数**

$$
\|A\|_2=\sigma_1,
\qquad
\|A\|_F^2=\sum_i\sigma_i^2.
$$
更一般地，核范数 $\|A\|_*=\sum_i\sigma_i$ 与算子范数互为对偶范数。

**5. Moore--Penrose 伪逆**

若 $A=U\Sigma V^*$，定义
$$
A^+=V\Sigma^+U^*,
$$
其中非零奇异值取倒数。它同时编码最小二乘解和可解方程的最小范数解。

**6. Eckart--Young 定理**

截断 SVD
$$
A_k=\sum_{i=1}^k\sigma_i u_iv_i^*
$$
是在谱范数和 Frobenius 范数下的最佳秩不超过 $k$ 逼近；误差分别为 $\sigma_{k+1}$ 与 $(\sum_{i>k}\sigma_i^2)^{1/2}$。

**7. 易错点与边界**

矩形矩阵的“像椭球”位于 $\operatorname{im}A$ 中，秩亏时是低维退化椭球。奇异值总非负，而特征值可为负或复数，两者不能混淆。

**关联训练：** [题 16.01](#prob-16-01)、[题 16.03](#prob-16-03)、[题 16.11](#prob-16-11)、[题 16.17](#prob-16-17)。

## 第17讲 Jordan 标准形与广义特征向量

**学习目标**

理解“不可对角化究竟差在哪里”。Jordan 形用幂零链精确记录每个特征值附近的耦合程度。

**1. 广义特征空间**

对特征值 $\lambda$，定义
$$
G_\lambda=\ker(A-\lambda I)^N
$$
其中 $N$ 足够大。它包含普通特征空间 $E_\lambda=\ker(A-\lambda I)$。在复数域或特征多项式完全分裂时，整个空间分解为各广义特征空间的直和。

**2. Jordan 链**

若
$$
(A-\lambda I)v_1=0,
$$
$$
(A-\lambda I)v_{j+1}=v_j,
$$
则 $v_1,\dots,v_s$ 构成长度 $s$ 的 Jordan 链，对应 Jordan 块
$$
J_s(\lambda)=\lambda I+N_s.
$$

**3. 幂零部分与块大小**

对幂零矩阵 $N$，最小 $m$ 使 $N^m=0$，正是最大 Jordan 块大小。序列
$$
d_k=\dim\ker N^k
$$
的增量 $d_k-d_{k-1}$ 等于大小至少为 $k$ 的 Jordan 块个数，因此整套 Jordan 块大小可从核维数序列恢复。

**4. Jordan 块的幂与指数**

因 $J=\lambda I+N$ 且 $N$ 幂零：
$$
J^k=\sum_{j=0}^{\min\{k,m-1\}}
\binom{k}{j}\lambda^{k-j}N^j,
$$
$$
e^{tJ}=e^{\lambda t}\sum_{j=0}^{m-1}\frac{t^j}{j!}N^j.
$$
因此当 $\operatorname{Re}\lambda=0$ 时，非平凡 Jordan 块会产生多项式增长。

**5. 可对角化的 Jordan 判据**

矩阵可对角化当且仅当所有 Jordan 块大小都是 $1$。对每个 $\lambda$，这等价于其代数重数等于几何重数。

**6. 易错点与边界**

Jordan 标准形通常要求特征多项式在底域分裂。实矩阵有非实共轭特征值时，在 $\mathbb R$ 上应使用实标准块，而不是直接写复 Jordan 形。

**关联训练：** [题 17.01](#prob-17-01)、[题 17.03](#prob-17-03)、[题 17.09](#prob-17-09)、[题 17.12](#prob-17-12)。

## 第18讲 双线性型、合同与惯性

**学习目标**

区分线性算子的相似分类与双线性/二次型的合同分类；理解惯性、斜对称型和辛结构。

**1. 双线性型与矩阵**

给定基后，双线性型 $B(x,y)$ 可写成
$$
B(x,y)=x^TAy.
$$
换基 $x=Pu,y=Pv$ 后，矩阵变成
$$
A\mapsto P^TAP.
$$
这是合同变换。

**2. 对称二次型与 Sylvester 惯性定律**

实对称矩阵 $A$ 可经可逆合同化为
$$
\operatorname{diag}(I_p,-I_q,0_r).
$$
三元组 $(p,q,r)$ 与合同变换无关，称为正、负、零惯性指数。它们分别等于最大正定、最大负定方向维数和核维数。

**3. 斜对称/交替型**

实斜对称矩阵满足 $A^T=-A$。其非零特征值在复数域成 $\pm i\mu$ 配对，因而秩为偶数。更本质地，任一交替双线性型可通过基变换化为若干
$$
\begin{pmatrix}0&1\\-1&0\end{pmatrix}
$$
块与零块的直和。

**4. 非退化交替型与辛基**

若交替型非退化，则空间维数必须为偶数 $2n$。可以递归选取 $e_i,f_i$ 使
$$
\omega(e_i,f_j)=\delta_{ij},\qquad
\omega(e_i,e_j)=\omega(f_i,f_j)=0.
$$
这就是辛基。

**5. 相似与合同的本质差别**

相似 $P^{-1}AP$ 描述同一线性算子换基；合同 $P^TAP$ 描述同一双线性型换基。相似保持谱，合同保持惯性；二者只有在特殊情形下重合。

**6. 易错点与边界**

在特征 $2$ 的域上“斜对称”和“交替”不再等价，本书默认底域为 $\mathbb R$ 或 $\mathbb C$，因此没有该问题。复数空间若讨论 Hermitian 型，应使用 $P^*AP$ 而不是 $P^TAP$。

**关联训练：** [题 18.01](#prob-18-01)、[题 18.03](#prob-18-03)、[题 18.15](#prob-18-15)、[题 18.16](#prob-18-16)。

## 第19讲 矩阵范数与谱半径

**学习目标**

建立“大小估计”的工具箱：算子范数、谱半径、Neumann 级数、条件数与扰动逆界。

**1. 相容算子范数与次乘性**

由向量范数诱导的算子范数定义为
$$
\|A\|=\sup_{x\ne0}\frac{\|Ax\|}{\|x\|}.
$$
它满足
$$
\|AB\|\le\|A\|\|B\|.
$$
由欧几里得范数诱导的矩阵 $2$-范数（谱范数）就是最大奇异值。

**2. 谱半径估计**

若 $Av=\lambda v$，则
$$
|\lambda|\|v\|=\|Av\|\le\|A\|\|v\|,
$$
所以
$$
\rho(A)\le\|A\|.
$$
Gelfand 公式进一步给
$$
\rho(A)=\lim_{k\to\infty}\|A^k\|^{1/k}
$$
对任意次乘矩阵范数成立。

**3. Neumann 级数**

若 $\|A\|<1$，则
$$
(I-A)^{-1}=\sum_{k=0}^\infty A^k.
$$
证明来自有限几何恒等式和 $\|A^{N+1}\|\le\|A\|^{N+1}\to0$。

**4. 逆矩阵扰动**

若 $A$ 可逆且
$$
\|A^{-1}E\|<1,
$$
则 $A+E$ 可逆，并且
$$
\|(A+E)^{-1}\|
\le \frac{\|A^{-1}\|}{1-\|A^{-1}E\|}.
$$
这是 Neumann 级数在扰动分析中的直接应用。

**5. 条件数**

在谱范数下，正定矩阵满足
$$
\kappa_2(A)=\|A\|_2\|A^{-1}\|_2
=\frac{\lambda_{\max}(A)}{\lambda_{\min}(A)}.
$$
条件数大意味着某些方向被放大/压缩得非常不均匀。

**6. 正规矩阵的预解式**

若 $A$ 正规，则
$$
\|(zI-A)^{-1}\|_2
=\frac1{\operatorname{dist}(z,\sigma(A))}.
$$
一般非正规矩阵只保留下界意义，预解式可能远大于谱距离倒数。

**7. 易错点与边界**

“任意矩阵范数”未必次乘；Neumann 级数和多数扰动界要求次乘性。$\rho(A)<1$ 虽可推出 $A^k\to0$，但不能简单从某个固定任意范数得到 $\|A\|<1$。

**关联训练：** [题 19.01](#prob-19-01)、[题 19.02](#prob-19-02)、[题 19.11](#prob-19-11)、[题 19.13](#prob-19-13)。

## 第20讲 仿射空间与仿射独立

**学习目标**

从“以原点为中心的线性空间”过渡到“不需要指定原点的几何”。仿射几何的核心是差向量与系数和为 $1$ 的组合。

**1. 仿射子空间**

集合
$$
M=p+U=\{p+u:u\in U\}
$$
称为方向空间为 $U$ 的仿射子空间。两个仿射子空间 $p+U$、$q+U$ 平行；它们相交当且仅当 $q-p\in U$，此时其实相同。

**2. 仿射组合**

若 $\sum_i\lambda_i=1$，则
$$
\sum_i\lambda_i p_i
$$
称为仿射组合。这个定义与原点选择无关，因为平移所有 $p_i$ 会把结果平移同样向量。

**3. 仿射独立**

点 $p_0,\dots,p_k$ 仿射独立当且仅当
$$
p_1-p_0,\dots,p_k-p_0
$$
线性无关。等价地，不存在非零系数 $c_i$ 同时满足
$$
\sum_i c_i=0,
\qquad
\sum_i c_ip_i=0.
$$

**4. 重心坐标**

仿射独立点的仿射包中，每个点有唯一表示
$$
x=\sum_{i=0}^k\lambda_i p_i,
\qquad
\sum_i\lambda_i=1.
$$
对单纯形，$\lambda_i\ge0$ 刻画闭单纯形，$\lambda_i>0$ 刻画相对内部。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.95,>=Latex]
  \coordinate (A) at (0,0); \coordinate (B) at (5.6,0.4); \coordinate (C) at (1.7,4.1);
  \fill[tealx!10] (A)--(B)--(C)--cycle;
  \draw[very thick,navy] (A)--(B)--(C)--cycle;
  \fill (A) circle (2pt) node[below left] {$P_0$};
  \fill (B) circle (2pt) node[below right] {$P_1$};
  \fill (C) circle (2pt) node[above] {$P_2$};
  \coordinate (G) at (2.43,1.5);
  \fill[goldx] (G) circle (2.7pt) node[right] {$X=\lambda_0P_0+\lambda_1P_1+\lambda_2P_2$};
  \draw[dashed,gray] (G)--(A); \draw[dashed,gray] (G)--(B); \draw[dashed,gray] (G)--(C);
\end{tikzpicture}
\caption{重心坐标：$\lambda_0+\lambda_1+\lambda_2=1$；当三系数均正时，点位于三角形相对内部。}
\label{fig:barycentric}
\end{figure}


**5. 仿射映射**

$F(x)=Ax+b$ 保持仿射组合：
$$
F\!\left(\sum_i\lambda_ix_i\right)=\sum_i\lambda_iF(x_i)
\quad\text{若 }\sum_i\lambda_i=1.
$$
因此保持中点、分点比、平行性和重心。

**6. 易错点与边界**

仿射空间没有天然的“零向量”；只有差 $p-q$ 才属于方向向量空间。所谓“内部”在低维单纯形中应理解为相对内部，而不是环境空间中的普通内部。

**关联训练：** [题 20.01](#prob-20-01)、[题 20.02](#prob-20-02)、[题 20.11](#prob-20-11)、[题 20.14](#prob-20-14)。

## 第21讲 空间直线与平面

**学习目标**

把三维解析几何的位置关系系统化为线性方程组、秩和正交条件。

**1. 直线的参数式**

空间直线可写成
$$
L:r=r_0+tv,\qquad v\ne0.
$$
$r_0$ 是一点，$v$ 是方向向量。不同的 $r_0,v$ 可以表示同一条直线，方向向量只确定到非零倍数。

**2. 平面的法式**

平面写成
$$
\Pi:n\cdot r=d,\qquad n\ne0.
$$
$n$ 是法向量。方向向量 $w$ 位于平面方向空间当且仅当 $n\cdot w=0$。

**3. 直线与平面的交**

把 $r=r_0+tv$ 代入平面：
$$
n\cdot r_0+t(n\cdot v)=d.
$$
因此：
- 若 $n\cdot v\ne0$，有唯一交点；
- 若 $n\cdot v=0$ 且 $n\cdot r_0=d$，整条直线包含于平面；
- 若 $n\cdot v=0$ 且 $n\cdot r_0\ne d$，直线与平面平行且不相交。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.95,>=Latex]
  \filldraw[fill=tealx!10,draw=tealx!70] (-2,-0.8)--(4,-0.1)--(5.2,2.5)--(-0.8,1.8)--cycle;
  \coordinate (R0) at (-1.4,3.5); \coordinate (R1) at (3.6,-1.0);
  \draw[->,very thick,navy] (R0)--(R1) node[below right] {$r=r_0+tv$};
  \fill[goldx] (1.28,1.15) circle (2.5pt) node[right] {$r_*$};
  \draw[->,very thick,goldx] (1.28,1.15)--(1.8,3.0) node[above] {$n$};
  \node[tealx] at (4.05,2.05) {$n\cdot r=d$};
\end{tikzpicture}
\caption{直线与平面：代入参数方程后，交点问题归结为一元方程 $n\cdot r_0+t(n\cdot v)=d$。}
\label{fig:line-plane}
\end{figure}


**4. 两平面**

若法向量 $n_1,n_2$ 不平行，则两平面相交成直线，方向平行于
$$
n_1\times n_2.
$$
若法向量平行，则两平面要么重合，要么平行不相交，需再比较常数项。

**5. 两直线**

两空间直线可能相交、平行、重合或异面。若方向不平行，是否共面由混合积判据
$$
(q-p)\cdot(u\times v)=0
$$
决定；等于零则共面并相交，不等于零则异面。

**6. 易错点与边界**

“直线平行于平面”在不同教材中有时允许直线包含于平面，有时专指不相交。本书在需要分类时明确区分“方向平行”与“平行且不相交”，避免术语歧义。

**关联训练：** [题 21.01](#prob-21-01)、[题 21.03](#prob-21-03)、[题 21.11](#prob-21-11)、[题 21.13](#prob-21-13)。

## 第22讲 距离、夹角与最短线段

**学习目标**

把欧氏距离统一成“正交投影到法空间”的问题；把最近点条件统一成“一阶最优性即残差正交”。

**1. 点到平面**

点 $x_0$ 到超平面
$$
a^Tx=b
$$
的距离为
$$
\frac{|a^Tx_0-b|}{\|a\|}.
$$
这是 $x_0-y$ 在单位法向 $a/\|a\|$ 上的投影长度。

**2. 点到直线**

三维中，对 $L:r=r_0+tv$：
$$
d(p,L)=\frac{\|(p-r_0)\times v\|}{\|v\|}.
$$
叉积模长是以 $p-r_0,v$ 为邻边的平行四边形面积，除以底边长度即得高。

**3. 两异面直线**

若 $u\times v\ne0$，则
$$
d(L_1,L_2)=
\frac{|(q-p)\cdot(u\times v)|}{\|u\times v\|}.
$$
最近连接向量同时垂直于 $u,v$。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.92,>=Latex]
  \draw[very thick,navy] (-2,0)--(5,1.2) node[right] {$L_1$};
  \draw[very thick,tealx] (-0.8,4)--(5.2,2.3) node[right] {$L_2$};
  \coordinate (P) at (1.2,0.55); \coordinate (Q) at (1.9,3.24);
  \fill (P) circle (2pt) node[below] {$p_*$}; \fill (Q) circle (2pt) node[above] {$q_*$};
  \draw[very thick,goldx] (P)--(Q) node[midway,right] {$d$};
  \draw[->,gray] (1.2,0.55)--(2.8,0.82) node[below] {$u$};
  \draw[->,gray] (1.9,3.24)--(3.35,2.83) node[above] {$v$};
  \node[goldx] at (0.2,2.0) {$q_*-p_*\perp u,v$};
\end{tikzpicture}
\caption{两异面直线的公共垂线：最近连接向量同时垂直于两条直线方向。}
\label{fig:skew-lines}
\end{figure}


**4. 仿射子空间的一般公式**

设 $M=p+U$、$N=q+V$。任意两点差为
$$
(q-p)+(v-u),\qquad u\in U,v\in V.
$$
所以
$$
\operatorname{dist}(M,N)=\operatorname{dist}(q-p,U+V).
$$
最近连线方向属于 $(U+V)^\perp$。

**5. 夹角**

直线夹角由方向向量夹角的锐角版本给出；平面夹角由法向量夹角的锐角版本给出：
$$
\cos\theta=\frac{|n_1\cdot n_2|}{\|n_1\|\|n_2\|}.
$$
直线与平面的夹角则与方向向量和法向的夹角互余。

**6. 易错点与边界**

异面直线公式要求 $u\times v\ne0$；平行直线必须用另一公式。点位于球心时，点到球面的最近点不唯一，不能写唯一的径向方向。

**关联训练：** [题 22.01](#prob-22-01)、[题 22.02](#prob-22-02)、[题 22.11](#prob-22-11)、[题 22.14](#prob-22-14)。

## 第23讲 圆锥曲线的标准形

**学习目标**

熟悉椭圆、双曲线、抛物线的标准方程、焦点/准线定义、切线公式与无穷远行为，并能在代数与几何语言之间切换。

**1. 椭圆**

标准椭圆
$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\qquad a>b>0
$$
满足 $c^2=a^2-b^2$，焦点为 $(\pm c,0)$，离心率 $e=c/a\in(0,1)$。任一点到两焦点距离之和为 $2a$。

**2. 双曲线**

标准双曲线
$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1
$$
有 $c^2=a^2+b^2$、$e=c/a>1$，渐近线为
$$
y=\pm\frac ba x.
$$
严格讨论渐近线时要覆盖左右两支以及 $y$ 的正负分支。

**3. 抛物线**

$$
y^2=4ax
$$
的焦点是 $(a,0)$，准线是 $x=-a$，满足“到焦点距离 = 到准线距离”。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.72]
  \begin{scope}[xshift=-6cm]
    \draw[->,gray] (-2.5,0)--(2.6,0); \draw[->,gray] (0,-2)--(0,2.1);
    \draw[very thick,tealx] (0,0) ellipse (2.0 and 1.2);
    \node at (0,-2.55) {椭圆 $x^2/a^2+y^2/b^2=1$};
  \end{scope}
  \begin{scope}
    \draw[->,gray] (-2.6,0)--(2.7,0); \draw[->,gray] (0,-2)--(0,2.1);
    \draw[very thick,tealx] plot[domain=-1.5:1.5,samples=80] ({1.1*cosh(\x)},{0.75*sinh(\x)});
    \draw[very thick,tealx] plot[domain=-1.5:1.5,samples=80] ({-1.1*cosh(\x)},{0.75*sinh(\x)});
    \draw[dashed,goldx] (-2.5,-1.7)--(2.5,1.7); \draw[dashed,goldx] (-2.5,1.7)--(2.5,-1.7);
    \node at (0,-2.55) {双曲线 $x^2/a^2-y^2/b^2=1$};
  \end{scope}
  \begin{scope}[xshift=6cm]
    \draw[->,gray] (-2.5,0)--(2.6,0); \draw[->,gray] (0,-2)--(0,2.1);
    \draw[very thick,tealx] plot[domain=-1.8:1.8,samples=80] ({0.45*\x*\x-1.5},{\x});
    \node at (0,-2.55) {抛物线 $y^2=4ax$};
  \end{scope}
\end{tikzpicture}
\caption{三类非退化实圆锥曲线的标准形。}
\label{fig:conics}
\end{figure}


**4. 切线公式**

对隐式曲线 $F(x,y)=0$，若 $\nabla F(p)\ne0$，切线为
$$
\nabla F(p)^T((x,y)-p)=0.
$$
例如椭圆在 $(x_0,y_0)$ 处切线为
$$
\frac{xx_0}{a^2}+\frac{yy_0}{b^2}=1.
$$

**5. 焦准统一定义**

非圆型标准圆锥曲线都可由
$$
\frac{PF}{d(P,\ell)}=e
$$
统一描述：$e<1$ 椭圆，$e=1$ 抛物线，$e>1$ 双曲线。

**6. 易错点与边界**

切线公式要求曲线点是正则点；退化二次曲线的奇点处 $\nabla F=0$，不能直接用梯度给唯一切线。双曲线渐近线不是曲线本身的一部分，而是无穷远处的逼近直线。

**关联训练：** [题 23.01](#prob-23-01)、[题 23.02](#prob-23-02)、[题 23.11](#prob-23-11)、[题 23.14](#prob-23-14)。

## 第24讲 一般二次曲线的矩阵分类

**学习目标**

把一般二次方程系统地写成矩阵二次型，通过平移和正交旋转消去线性项与交叉项，并理解退化情形。

**1. 矩阵形式**

一般实二次曲线可写为
$$
F(x)=x^TQx+2g^Tx+c=0,
$$
其中 $Q=Q^T\in\mathbb R^{2\times2}$。传统方程
$$
Ax^2+Bxy+Cy^2+Dx+Ey+F=0
$$
对应
$$
Q=\begin{pmatrix}A&B/2\\B/2&C\end{pmatrix}.
$$

**2. 中心与平移**

若 $Q$ 可逆，令
$$
x_0=-Q^{-1}g,
$$
再置 $x=x_0+y$，得到
$$
F(x)=y^TQy+c-g^TQ^{-1}g.
$$
线性项被完全消去。若 $Q$ 奇异，中心存在当且仅当 $-g\in\operatorname{im}Q$，且全部中心构成 $x_0+\ker Q$。

**3. 正交旋转消去交叉项**

由实对称谱定理存在正交矩阵 $R$ 使
$$
R^TQR=\operatorname{diag}(\lambda_1,\lambda_2).
$$
坐标旋转 $y=Rz$ 后，二次项化为
$$
\lambda_1z_1^2+\lambda_2z_2^2.
$$


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.9,>=Latex]
  \draw[->,gray] (-3.4,0)--(3.6,0) node[right] {$x$};
  \draw[->,gray] (0,-2.6)--(0,2.8) node[above] {$y$};
  \begin{scope}[rotate=28]
    \draw[very thick,tealx] (0,0) ellipse (2.6 and 1.2);
    \draw[->,very thick,navy] (0,0)--(3.1,0) node[right] {$u_1$};
    \draw[->,very thick,navy] (0,0)--(0,1.8) node[above] {$u_2$};
  \end{scope}
  \draw[dashed,goldx] (-3,-1.6)--(3,1.6);
  \node[goldx] at (-2.25,1.75) {正交旋转};
\end{tikzpicture}
\caption{对称二次项矩阵的正交对角化给出二次曲线主轴方向。}
\label{fig:quadratic-rotation}
\end{figure}


**4. 判别式与惯性**

有
$$
B^2-4AC=-4\det Q.
$$
因此 $\det Q$ 的符号决定二次部分是定号、不定还是退化。但整条曲线的非空性与是否退化还取决于平移后的常数项，不能仅靠 $B^2-4AC$ 完全判断。

**5. 齐次坐标**

可把曲线写成
$$
X^TCX=0,\qquad X=(x,y,1)^T,
$$
其中 $C$ 为 $3\times3$ 对称矩阵。这一形式对射影变换、极点-极线和退化判别尤其方便。

**6. 易错点与边界**

正交旋转对应被动坐标代换时是 $Q\mapsto R^TQR$；主动把点送到 $y=Hx$ 时，曲线矩阵的变化公式会出现逆转置。必须先说明采用哪一种观点。

**关联训练：** [题 24.01](#prob-24-01)、[题 24.03](#prob-24-03)、[题 24.11](#prob-24-11)、[题 24.13](#prob-24-13)。

## 第25讲 二次曲面与主轴

**学习目标**

把二维二次曲线的矩阵方法推广到三维及 $n$ 维：平移中心、正交对角化、根据惯性与常数项分类，并识别主轴与渐近锥。

**1. 中心二次曲面**

形式
$$
(x-c)^TQ(x-c)=\rho,
\qquad Q=Q^T
$$
经正交对角化 $Q=U\Lambda U^T$，令 $y=U^T(x-c)$，得到
$$
\sum_i\lambda_i y_i^2=\rho.
$$
所有几何类型由特征值符号和 $\rho$ 决定。

**2. 椭球**

若 $Q\succ0$ 且 $\rho>0$，则
$$
\sum_i \frac{y_i^2}{\rho/\lambda_i}=1.
$$
半轴长为 $\sqrt{\rho/\lambda_i}$，方向为 $Q$ 的正交特征向量。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.9,>=Latex]
  \draw[->,gray] (-3.2,0)--(3.5,0) node[right] {$x_1$};
  \draw[->,gray] (0,-2.5)--(0,2.8) node[above] {$x_2$};
  \draw[very thick,tealx] (0,0) ellipse (2.7 and 1.5);
  \draw[dashed,gray] (0,0) ellipse (1.1 and 2.3);
  \draw[->,very thick,navy] (0,0)--(2.7,0) node[below right] {$1/\sqrt{\lambda_1}$};
  \draw[->,very thick,goldx] (0,0)--(0,1.5) node[above left] {$1/\sqrt{\lambda_2}$};
  \node at (0,-3.0) {$x^TQx=1,\quad Q\succ0$};
\end{tikzpicture}
\caption{正定二次型的水平集是椭球；半轴长度由特征值倒数平方根给出。}
\label{fig:ellipsoid-principal}
\end{figure}


**3. 双曲面与圆锥**

当 $Q$ 不定时，根据正负惯性指数与 $\rho$ 的符号得到单叶/双叶双曲面等类型。对应齐次方程
$$
x^TQx=0
$$
给出渐近锥；若研究“渐近”必须说明沿曲面无界点列归一化后的方向趋向该锥，并可反向构造逼近这些方向的曲面点列。

**4. 切平面**

对 $F(x)=x^TQx-1$，在正则点 $p$ 上
$$
\nabla F(p)=2Qp,
$$
故切平面为
$$
p^TQx=1.
$$

**5. 紧致性**

$Q\succ0$ 时水平集 $x^TQx=\rho$ 在 $\rho>0$ 时为紧椭球；$\rho=0$ 只有原点；$\rho<0$ 为空。若 $Q$ 不定，则非空水平集通常无界。

**6. 易错点与边界**

“椭球主轴”只有在正定情形下才对应全部实半轴；不定二次型的特征方向仍有意义，但几何对象不是椭球。零特征值会导致柱面、抛物型或退化结构，必须单独讨论。

**关联训练：** [题 25.01](#prob-25-01)、[题 25.03](#prob-25-03)、[题 25.11](#prob-25-11)、[题 25.13](#prob-25-13)。

## 第26讲 仿射变换与几何不变量

**学习目标**

明确仿射变换究竟保持什么、不保持什么，并掌握向量、法向量和二次曲线矩阵在主动/被动变换下的公式。

**1. 可逆仿射变换**

$$
F(x)=Ax+b,\qquad A\in GL(n).
$$
它是“可逆线性变换 + 平移”。保持直线、平面、平行性、共线性、共面性和所有仿射组合。

**2. 分点比与重心**

若
$$
X=(1-t)P+tQ,
$$
则
$$
F(X)=(1-t)F(P)+tF(Q).
$$
因此中点、重心、单纯形的重心坐标都自然协变。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.85,>=Latex]
  \begin{scope}[xshift=-3.8cm]
    \draw[very thick,navy] (0,0)--(3.2,0.5)--(4.2,2.4)--(1.0,1.9)--cycle;
    \fill[goldx] (2.1,1.2) circle (2pt);
    \node at (2.0,-0.6) {原平行四边形};
  \end{scope}
  \draw[->,very thick,goldx] (-0.8,1.0)--(0.8,1.0) node[midway,above] {$F(x)=Ax+b$};
  \begin{scope}[xshift=4.0cm]
    \draw[very thick,tealx] (0,0)--(2.4,-0.4)--(4.2,1.7)--(1.8,2.1)--cycle;
    \fill[goldx] (2.1,0.85) circle (2pt);
    \node at (2.0,-0.9) {像平行四边形};
  \end{scope}
\end{tikzpicture}
\caption{仿射变换保持平行性、中点和一般仿射组合，但通常不保持长度与角度。}
\label{fig:affine-parallelogram}
\end{figure}


**3. 体积缩放**

线性部分 $A$ 把 $n$ 维体积统一乘以
$$
|\det A|.
$$
平移不影响体积。低维子空间上的 $k$ 维体积缩放则由相应限制映射的 Gram 行列式或奇异值乘积描述。

**4. 法向量的逆转置变换**

若超平面为 $n^Tx=d$，主动变换 $y=Ax+b$ 后，新法向量可取
$$
A^{-T}n.
$$
因为法向量本质是线性泛函（余向量），它按逆转置变换，而方向向量按 $A$ 变换。

**5. 二次曲线/曲面的主动变换**

齐次坐标下若点变换为 $X'=HX$，原曲线 $X^TCX=0$ 在新坐标中的像满足
$$
X'^T(H^{-T}CH^{-1})X'=0.
$$
这与被动坐标代换 $X=HY$ 导致的 $C\mapsto H^TCH$ 必须区分。

**6. 易错点与边界**

一般仿射变换不保持长度、角度、圆和正交性；只有相似/欧氏等距等更特殊的变换才保持这些量。面积比、平行性、重心等才是仿射不变量。

**关联训练：** [题 26.01](#prob-26-01)、[题 26.03](#prob-26-03)、[题 26.11](#prob-26-11)、[题 26.12](#prob-26-12)。

## 第27讲 特征方向与主轴几何

**学习目标**

把特征值问题解释为几何极值问题：二次型水平集的主轴、广义特征值、白化变换和正定度量。

**1. 椭球上的极值方向**

设 $A\succ0$，在
$$
x^TAx=1
$$
上极值化 $\|x\|^2$。令 $x=r u$、$\|u\|=1$，则
$$
r^2=\frac1{u^TAu}.
$$
Rayleigh 商在特征向量方向取极值，因此最远/最近点都沿特征方向。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.9,>=Latex]
  \begin{scope}[rotate=22]
    \draw[very thick,tealx] (0,0) ellipse (3 and 1.25);
    \draw[->,very thick,navy] (0,0)--(3,0) node[right] {$u_{\min}$};
    \draw[->,very thick,goldx] (0,0)--(0,1.25) node[above] {$u_{\max}$};
  \end{scope}
  \node at (0,-2.5) {$x^TAx=1$};
\end{tikzpicture}
\caption{主轴与特征方向：较小特征值对应较长半轴，较大特征值对应较短半轴。}
\label{fig:eigendirection-axis}
\end{figure}


**2. 特征值与半轴**

若 $Au_i=\lambda_i u_i$，则对应半轴长度为
$$
a_i=\frac1{\sqrt{\lambda_i}}.
$$
所以小特征值对应长轴，大特征值对应短轴。

**3. 广义特征值**

若 $A=A^T$、$B\succ0$，广义 Rayleigh 商
$$
R(x)=\frac{x^TAx}{x^TBx}
$$
经 $y=B^{1/2}x$ 化为普通对称矩阵
$$
C=B^{-1/2}AB^{-1/2}
$$
的 Rayleigh 商。于是广义特征值 $Ax=\lambda Bx$ 全为实数，并满足 Courant--Fischer 原理。

**4. $B$-正交性**

若 $Av_i=\lambda_iBv_i$ 且 $\lambda_i\ne\lambda_j$，则
$$
v_i^TBv_j=0.
$$
所以广义特征向量在 $B$ 定义的内积下正交。

**5. 白化变换**

若协方差矩阵 $\Sigma\succ0$，令
$$
y=\Sigma^{-1/2}(x-\mu),
$$
则 $\operatorname{Cov}(y)=I$。这把一个椭球型度量归一化成标准欧几里得球。

**6. 易错点与边界**

$Q^{1/2}$ 把 $Q$-度量化为欧几里得度量，但它一般不是欧几里得等距。广义特征值理论中 $B\succ0$ 是保证分母正、白化可逆和谱实的重要条件。

**关联训练：** [题 27.01](#prob-27-01)、[题 27.03](#prob-27-03)、[题 27.08](#prob-27-08)、[题 27.13](#prob-27-13)。

## 第28讲 行列式、体积与重心坐标

**学习目标**

把行列式与 Gram 行列式用于面积、体积、单纯形和重心坐标；理解这些公式在退化与降维情形下如何解释。

**1. 平行体与单纯形体积**

$n$ 个向量 $v_1,\dots,v_n\in\mathbb R^n$ 张成平行体体积
$$
|\det[v_1\ \cdots\ v_n]|.
$$
顶点 $p_0,\dots,p_n$ 的 $n$ 维单纯形体积为
$$
\frac1{n!}
\left|\det(p_1-p_0,\dots,p_n-p_0)\right|.
$$

**2. Gram 体积**

若 $v_1,\dots,v_k\in\mathbb R^n$，令 $V=[v_1\ \cdots\ v_k]$，则 $k$ 维平行体体积平方为
$$
\det(V^TV).
$$
若向量线性相关，Gram 行列式为零，体积也为零；不能在此情形直接假设薄 QR 的对角元都非零。

**3. Gram--Schmidt 连乘公式**

若逐步正交化得到 $w_j$，则在非退化情形
$$
\operatorname{Vol}_k=\prod_{j=1}^k\|w_j\|.
$$
若某一步 $w_j=0$，两边都为零，公式仍成立，但证明应单独说明退化情况。

**4. 重心**

$n$ 维单纯形顶点重心为
$$
g=\frac1{n+1}\sum_{i=0}^np_i.
$$
它是等权仿射组合，故任意仿射映射都满足
$$
F(g)=\frac1{n+1}\sum_iF(p_i).
$$


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.9]
  \coordinate (A) at (0,0); \coordinate (B) at (6,0); \coordinate (C) at (1.5,4.2);
  \fill[tealx!10] (A)--(B)--(C)--cycle;
  \draw[very thick,navy] (A)--(B)--(C)--cycle;
  \draw[dashed,gray] (A)--($(B)!0.5!(C)$);
  \draw[dashed,gray] (B)--($(A)!0.5!(C)$);
  \draw[dashed,gray] (C)--($(A)!0.5!(B)$);
  \coordinate (G) at (2.5,1.4); \fill[goldx] (G) circle (2.7pt) node[right] {$g$};
  \node[below left] at (A) {$p_0$}; \node[below right] at (B) {$p_1$}; \node[above] at (C) {$p_2$};
\end{tikzpicture}
\caption{单纯形重心是顶点的等权仿射组合；在二维就是三条中线的交点。}
\label{fig:simplex-centroid}
\end{figure}


**5. 重心坐标与有向体积**

重心坐标可用增广矩阵或 Cramer 法则求解；在有向体积语言中，$\lambda_i$ 等于把顶点 $p_i$ 替换为 $x$ 后相应子单纯形有向体积与总体积之比。

**6. 正交投影的体积压缩**

正交投影 $P$ 满足 $0\preceq P\preceq I$，所以
$$
0\preceq V^TPV\preceq V^TV.
$$
由此可证正交投影不会增加任何 $k$ 维体积。

**7. 易错点与边界**

体积公式中的绝对值不能漏；若讨论有向体积则保留符号。单纯形顶点必须仿射独立才能称为非退化 $n$ 维单纯形。

**关联训练：** [题 28.01](#prob-28-01)、[题 28.03](#prob-28-03)、[题 28.11](#prob-28-11)、[题 28.14](#prob-28-14)。

## 第29讲 矩阵方法解解析几何综合题

**学习目标**

建立从二次曲线矩阵到切线、极线、射影变换和对偶曲线的统一方法，减少坐标展开的偶然性。

**1. 切线的矩阵公式**

对
$$
F(x)=x^TQx+2b^Tx+c,
$$
若 $Q=Q^T$ 且 $x_0$ 是正则曲线点，则
$$
\nabla F(x_0)=2(Qx_0+b),
$$
切线为
$$
(Qx_0+b)^T(x-x_0)=0.
$$

**2. 齐次二次曲线**

在射影平面中写
$$
X^TCX=0,
$$
$C=C^T$。若 $C$ 可逆，则曲线非退化。曲线上点 $p$ 的切线为
$$
p^TCX=0.
$$

**3. 极点与极线**

对任意点 $p$，定义极线
$$
\ell=Cp.
$$
对任意直线 $\ell$，定义极点
$$
p=C^{-1}\ell.
$$
由于 $C$ 对称，La Hire 互反性
$$
q^TCp=p^TCq
$$
立即给出“$q$ 在 $p$ 的极线上”与“$p$ 在 $q$ 的极线上”等价。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[scale=0.9,>=Latex]
  \draw[very thick,tealx] (0,0) ellipse (2.7 and 1.6);
  \coordinate (P) at (4.2,2.4);
  \coordinate (T1) at (1.35,1.41); \coordinate (T2) at (2.45,-0.67);
  \fill[goldx] (P) circle (2.5pt) node[above right] {$p$};
  \fill (T1) circle (2pt) node[above left] {$x_1$}; \fill (T2) circle (2pt) node[below right] {$x_2$};
  \draw[navy] (P)--(T1); \draw[navy] (P)--(T2);
  \draw[very thick,goldx] ($(T1)!-0.35!(T2)$)--($(T1)!1.35!(T2)$) node[right] {极线};
\end{tikzpicture}
\caption{非退化圆锥曲线的极点-极线几何：外点的极线通过两切点。}
\label{fig:polar-line}
\end{figure}


**4. 外点与切点弦**

若外点 $p$ 向圆锥曲线作两条切线，切点为 $x_1,x_2$，则二者都满足
$$
p^TCx_i=0,
$$
所以极线正是切点弦 $x_1x_2$。

**5. 射影变换**

点变换 $p'=Hp$ 时，为保持关联关系 $\ell^Tp=0$，直线必须按
$$
\ell'=H^{-T}\ell
$$
变换。二次曲线矩阵相应按
$$
C'=H^{-T}CH^{-1}
$$
变换。

**6. 易错点与边界**

射影坐标只定义到非零比例倍数，所以“等号”常应理解为“成比例”。若 $C$ 奇异，极性映射不再是点线之间的双射，很多非退化结论必须修改。

**关联训练：** [题 29.01](#prob-29-01)、[题 29.03](#prob-29-03)、[题 29.08](#prob-29-08)、[题 29.11](#prob-29-11)。

## 第30讲 综合挑战：代数结构与几何结构互译

**学习目标**

把前 29 讲的工具组合成一套稳定的综合题工作流：先识别不变量，再选择坐标/基，最后把代数结论翻译回几何。

**1. 四步建模法**

面对解析几何或矩阵综合题，建议按以下顺序：

1. **对象化。** 把直线、平面、仿射子空间写成线性方程或参数式，把二次曲线/曲面写成二次型。
2. **不变量化。** 判断问题关心的是秩、谱、惯性、距离、体积、仿射组合还是射影关联。
3. **标准化。** 用消元、正交对角化、SVD、Schur 补、Jordan 或仿射变换把对象化到标准形式。
4. **回译。** 把代数结果解释为交点个数、主轴、最近点、几何分类、极值或最优子空间。


\begin{figure}[htbp]
\centering
\begin{tikzpicture}[node distance=12mm and 13mm,>=Latex,
  box/.style={draw=navy,rounded corners,align=center,minimum width=34mm,minimum height=10mm,fill=tealx!6}]
  \node[box] (geom) {几何对象\\直线/平面/椭球/距离};
  \node[box,right=of geom] (matrix) {矩阵模型\\线性方程/二次型/Gram};
  \node[box,right=of matrix] (spec) {结构工具\\秩/谱/SVD/Jordan};
  \node[box,below=of matrix] (answer) {回译几何结论\\位置/主轴/极值/分类};
  \draw[->,very thick] (geom)--(matrix) node[midway,above]{建模};
  \draw[->,very thick] (matrix)--(spec) node[midway,above]{化简};
  \draw[->,very thick] (spec.south)--(answer.east) node[midway,below right]{结构结论};
  \draw[->,very thick] (answer.west)--(geom.south) node[midway,below left]{回译};
\end{tikzpicture}
\caption{综合题的基本循环：几何建模 - 矩阵化 - 结构化简 - 几何回译。}
\label{fig:translation-cycle}
\end{figure}


**2. 约束二次优化**

对
$$
\min\ \frac12x^TQx+c^Tx,
\qquad Cx=d,
$$
若 $Q\succ0$ 且 $C$ 满行秩，KKT 方程
$$
\begin{pmatrix}Q&-C^T\\C&0\end{pmatrix}
\begin{pmatrix}x\\\lambda\end{pmatrix}
=
\begin{pmatrix}-c\\d\end{pmatrix}
$$
有唯一解。消元后得到
$$
x_*=Q^{-1}C^T(CQ^{-1}C^T)^{-1}(d+CQ^{-1}c)-Q^{-1}c.
$$
这既是拉格朗日乘子法，也是正定度量下的仿射投影。

**3. PCA 与最佳低维子空间**

对中心化数据协方差矩阵 $C\succeq0$，最大方差 $k$ 维子空间由最大 $k$ 个特征值对应的特征向量张成。最小平方重构误差为剩余特征值之和。若边界特征值有重数，最优子空间可能不唯一，但最优值唯一。

**4. 证明合法性清单**

写完综合题后逐项检查：
- 所有逆矩阵是否有可逆性依据；
- 复数情形是否正确放置共轭转置；
- 是否把相似与合同混用；
- “最近/最大/唯一”是否同时给出存在性和等号条件；
- 是否漏掉零向量、秩亏、重特征值或退化二次曲线；
- 主动变换与被动坐标变换是否区分；
- 结论是否比题设允许的更强。

**5. 竞赛策略**

计算一旦迅速膨胀，应重新寻找结构：能否换基？能否投影？能否用 Schur 补？能否改用 Rayleigh 商？能否把几何条件写成 Gram 行列式、秩或正定性？优秀的综合解答通常不是计算更长，而是更早找到不变量。

**关联训练：** [题 30.01](#prob-30-01)、[题 30.03](#prob-30-03)、[题 30.08](#prob-30-08)、[题 30.12](#prob-30-12)。

# 精选竞赛训练题


## 题 1.01 参数方程组的唯一解判据 {#prob-1-01}

[查看对应解答](#sol-1-01)

设 $A(t)=\begin{pmatrix}1&t\\ t&1\end{pmatrix}$，讨论方程组 $A(t)x=b$ 对任意 $b\in\mathbb R^2$ 都有唯一解的 $t$ 的范围。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 1.02 解集维数 {#prob-1-02}

[查看对应解答](#sol-1-02)

设 $A$ 为 $m\times n$ 实矩阵，$Ax=b$ 可解且 $\operatorname{rank}A=r$。证明解集是维数 $n-r$ 的仿射空间。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 2.01 左右乘可逆矩阵不改秩 {#prob-2-01}

[查看对应解答](#sol-2-01)

设 $P,Q$ 可逆，证明 $\operatorname{rank}(PAQ)=\operatorname{rank}A$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 2.02 秩的次可加性 {#prob-2-02}

[查看对应解答](#sol-2-02)

证明同型矩阵满足 $\operatorname{rank}(A+B)\le\operatorname{rank}A+\operatorname{rank}B$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 3.01 Vandermonde 行列式 {#prob-3-01}

[查看对应解答](#sol-3-01)

证明
$$
\det(x_i^{j-1})_{1\le i,j\le n}=\prod_{1\le i<j\le n}(x_j-x_i).
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 3.02 行列式与可逆性 {#prob-3-02}

[查看对应解答](#sol-3-02)

证明方阵 $A$ 可逆当且仅当 $\det A\ne0$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 4.01 两子空间维数公式 {#prob-4-01}

[查看对应解答](#sol-4-01)

设 $U,V$ 为有限维空间 $W$ 的子空间，证明
$$
\dim(U+V)=\dim U+\dim V-\dim(U\cap V).
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 4.02 直和判据 {#prob-4-02}

[查看对应解答](#sol-4-02)

证明 $U+V$ 是直和当且仅当 $U\cap V=\{0\}$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 5.01 秩-零度定理 {#prob-5-01}

[查看对应解答](#sol-5-01)

设 $T:V\to W$ 为有限维线性映射，证明 $\dim V=\dim\ker T+\dim\operatorname{im}T$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 5.02 同维空间中的单射与满射 {#prob-5-02}

[查看对应解答](#sol-5-02)

设 $T:V\to V$，$V$ 有限维。证明 $T$ 单射当且仅当 $T$ 满射。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 6.01 Sylvester 秩不等式 {#prob-6-01}

[查看对应解答](#sol-6-01)

设 $A$ 为 $m\times n$，$B$ 为 $n\times p$。证明
$$
\operatorname{rank}(AB)\ge \operatorname{rank}A+\operatorname{rank}B-n.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 6.02 乘积为零的维数约束 {#prob-6-02}

[查看对应解答](#sol-6-02)

若 $AB=0$，证明 $\operatorname{rank}A+\operatorname{rank}B\le n$（内维为 $n$）。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 7.01 相似变换公式 {#prob-7-01}

[查看对应解答](#sol-7-01)

设线性算子 $T$ 在旧基下矩阵为 $A$，新基向量作为旧基坐标列组成 $P$。证明新基下矩阵为 $P^{-1}AP$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 7.02 迹与行列式是相似不变量 {#prob-7-02}

[查看对应解答](#sol-7-02)

证明若 $B=P^{-1}AP$，则 $\operatorname{tr}B=\operatorname{tr}A$ 且 $\det B=\det A$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 8.01 幂等算子的分解 {#prob-8-01}

[查看对应解答](#sol-8-01)

设 $P^2=P$。证明 $V=\operatorname{im}P\oplus\ker P$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 8.02 幂等算子可对角化 {#prob-8-02}

[查看对应解答](#sol-8-02)

证明任意幂等算子 $P$ 都可对角化。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 9.01 迹与行列式决定二维特征多项式 {#prob-9-01}

[查看对应解答](#sol-9-01)

对 $2\times2$ 矩阵 $A$，证明
$$
\chi_A(\lambda)=\lambda^2-(\operatorname{tr}A)\lambda+\det A.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 9.02 不同特征值的特征向量线性无关 {#prob-9-02}

[查看对应解答](#sol-9-02)

设 $v_1,\dots,v_k$ 分别对应互异特征值 $\lambda_1,\dots,\lambda_k$。证明它们线性无关。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 10.01 可对角化的几何重数判据 {#prob-10-01}

[查看对应解答](#sol-10-01)

设 $A$ 的不同特征值为 $\lambda_1,\dots,\lambda_s$。证明 $A$ 可对角化当且仅当各特征空间维数之和为 $n$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 10.02 最小多项式无重根判据 {#prob-10-02}

[查看对应解答](#sol-10-02)

若最小多项式在域上分裂且无重根，证明 $A$ 可对角化。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 11.01 Cayley--Hamilton 求逆 {#prob-11-01}

[查看对应解答](#sol-11-01)

设 $A$ 为 $2\times2$ 可逆矩阵。利用 Cayley--Hamilton 证明
$$
A^{-1}=\frac{(\operatorname{tr}A)I-A}{\det A}.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 11.02 低次最小多项式计算幂 {#prob-11-02}

[查看对应解答](#sol-11-02)

若 $A^2=3A-2I$，证明每个 $A^n$ 都可写成 $u_nA+v_nI$，并给出递推。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 12.01 Cauchy--Schwarz 等号条件 {#prob-12-01}

[查看对应解答](#sol-12-01)

在实内积空间证明 Cauchy--Schwarz 不等式及等号条件。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 12.02 Gram--Schmidt 保持张成空间 {#prob-12-02}

[查看对应解答](#sol-12-02)

证明 Gram--Schmidt 过程中，第 $k$ 步得到的正交向量 $u_1,\dots,u_k$ 与原向量 $v_1,\dots,v_k$ 张成同一子空间。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 13.01 正交投影的最佳逼近性 {#prob-13-01}

[查看对应解答](#sol-13-01)

设 $U$ 是有限维内积空间中的子空间，$P_Ux$ 为正交投影。证明它是 $U$ 中离 $x$ 最近的唯一向量。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 13.02 最小二乘正规方程 {#prob-13-02}

[查看对应解答](#sol-13-02)

设 $A\in\mathbb R^{m\times n}$、$b\in\mathbb R^m$。证明 $x_*$ 最小化 $\|Ax-b\|_2$ 当且仅当 $A^T(Ax_*-b)=0$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 14.01 实对称矩阵特征值为实 {#prob-14-01}

[查看对应解答](#sol-14-01)

设 $A$ 为实对称矩阵，允许在 $\mathbb C^n$ 中取特征向量。证明其特征值仍为实。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 14.02 Rayleigh 商极值 {#prob-14-02}

[查看对应解答](#sol-14-02)

设 $A=A^T$。证明
$$
\lambda_{\min}\le\frac{x^TAx}{x^Tx}\le\lambda_{\max}\quad(x\ne0).
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 15.01 Sylvester 判据的二维情形 {#prob-15-01}

[查看对应解答](#sol-15-01)

对实对称矩阵 $A=\begin{pmatrix}a&b\\b&c\end{pmatrix}$，证明 $A\succ0$ 当且仅当 $a>0$ 且 $ac-b^2>0$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 15.02 二次型只依赖对称部分 {#prob-15-02}

[查看对应解答](#sol-15-02)

证明对任意实方阵 $A$，有 $x^TAx=x^T\frac{A+A^T}{2}x$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 16.01 奇异值与算子范数 {#prob-16-01}

[查看对应解答](#sol-16-01)

设 $A\in\mathbb F^{m\times n}$。证明
$$
\|A\|_2=\sqrt{\lambda_{\max}(A^*A)}.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 16.02 SVD 的几何含义 {#prob-16-02}

[查看对应解答](#sol-16-02)

设 $A\in\mathbb R^{m\times n}$ 的奇异值分解为 $A=U\Sigma V^T$。说明单位球
$$
B^n=\{x\in\mathbb R^n:\|x\|_2\le1\}
$$
在 $A$ 下的像是一个可能退化的椭球；其非零主轴方向由相应左奇异向量给出，半轴长度为非零奇异值。

> 题源/归属：经典命题·自拟重述

## 题 17.01 Jordan 块的幂 {#prob-17-01}

[查看对应解答](#sol-17-01)

设 $J=\lambda I+N$，其中 $N^m=0$。证明对每个整数 $k\ge0$，
$$
J^k=\sum_{j=0}^{\min\{k,m-1\}}\binom{k}{j}\lambda^{k-j}N^j.
$$

> 题源/归属：经典命题·自拟重述

## 题 17.02 不可对角化的二维矩阵 {#prob-17-02}

[查看对应解答](#sol-17-02)

设 $A$ 的唯一特征值为 $\lambda$，且 $A\ne\lambda I$。证明二维情形下 $A$ 不可对角化，但存在基使其矩阵为 $\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 18.01 二次型矩阵的合同变换 {#prob-18-01}

[查看对应解答](#sol-18-01)

若二次型 $q(x)=x^TAx$，作可逆变量代换 $x=Py$，证明新矩阵为 $P^TAP$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 18.02 惯性指数的几何含义 {#prob-18-02}

[查看对应解答](#sol-18-02)

解释为何实对称矩阵在可逆合同下正、负、零惯性指数不变。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 19.01 谱半径不超过次乘范数 {#prob-19-01}

[查看对应解答](#sol-19-01)

设 $\|\cdot\|$ 为与某向量范数相容的矩阵算子范数，证明 $\rho(A)\le\|A\|$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 19.02 Neumann 级数 {#prob-19-02}

[查看对应解答](#sol-19-02)

设 $\|\cdot\|$ 为次乘矩阵范数。若 $\|A\|<1$，证明 $I-A$ 可逆且
$$
(I-A)^{-1}=\sum_{k=0}^\infty A^k.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 20.01 仿射独立判据 {#prob-20-01}

[查看对应解答](#sol-20-01)

证明点 $P_0,\dots,P_k$ 仿射独立当且仅当向量 $P_1-P_0,\dots,P_k-P_0$ 线性无关。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 20.02 重心坐标唯一性 {#prob-20-02}

[查看对应解答](#sol-20-02)

设 $P_0,\dots,P_k$ 仿射独立。证明其仿射包内每个点 $X$ 都有唯一表示 $X=\sum_{i=0}^k\lambda_iP_i$，其中 $\sum\lambda_i=1$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 21.01 直线与平面的交点分类 {#prob-21-01}

[查看对应解答](#sol-21-01)

设直线
$$
r=r_0+tv,\qquad v\ne0,
$$
与平面
$$
n\cdot r=d,\qquad n\ne0.
$$
讨论交点个数。

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 21.02 两平面的交线方向 {#prob-21-02}

[查看对应解答](#sol-21-02)

若两个不平行平面的法向分别为 $n_1,n_2$，证明交线方向平行于 $n_1\times n_2$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 22.01 点到平面距离 {#prob-22-01}

[查看对应解答](#sol-22-01)

设平面
$$
n\cdot x=d,\qquad n\ne0.
$$
证明点 $x_0$ 到该平面的距离为
$$
\frac{|n\cdot x_0-d|}{\|n\|}.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 22.02 两异面直线距离 {#prob-22-02}

[查看对应解答](#sol-22-02)

两直线 $L_1:p+su$、$L_2:q+tv$，假设 $u\times v\ne0$。证明距离为
$$
\frac{|(q-p)\cdot(u\times v)|}{\|u\times v\|}.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 23.01 椭圆切线方程 {#prob-23-01}

[查看对应解答](#sol-23-01)

设 $a,b>0$，点 $(x_0,y_0)$ 位于椭圆
$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1.
$$
证明该点处切线为
$$
\frac{xx_0}{a^2}+\frac{yy_0}{b^2}=1.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 23.02 双曲线渐近线 {#prob-23-02}

[查看对应解答](#sol-23-02)

设 $a,b>0$。证明双曲线
$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1
$$
的两条渐近线为
$$
y=\pm\frac ba x.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 24.01 旋转消去交叉项 {#prob-24-01}

[查看对应解答](#sol-24-01)

一般二次式 $Ax^2+Bxy+Cy^2$。说明为何总能通过正交旋转消去 $xy$ 项。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 24.02 判别式与二次部分类型 {#prob-24-02}

[查看对应解答](#sol-24-02)

证明 $B^2-4AC$ 的符号由二次项矩阵 $Q$ 的惯性决定。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 25.01 球面与平面的截圆 {#prob-25-01}

[查看对应解答](#sol-25-01)

球 $\|x-c\|^2=R^2$ 与平面相交。证明若球心到平面的距离为 $d<R$，截面是半径 $\sqrt{R^2-d^2}$ 的圆。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 25.02 椭球主轴长度 {#prob-25-02}

[查看对应解答](#sol-25-02)

设 $A\succ0$，证明曲面 $x^TAx=1$ 是椭球，主轴方向是 $A$ 的特征向量，半轴长度为 $1/\sqrt{\lambda_i}$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 26.01 仿射变换保持分点比 {#prob-26-01}

[查看对应解答](#sol-26-01)

设 $T(x)=Ax+b$，$A$ 可逆。若 $X=(1-t)P+tQ$，证明 $T(X)=(1-t)T(P)+tT(Q)$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 26.02 面积缩放因子 {#prob-26-02}

[查看对应解答](#sol-26-02)

设 $A\in\mathbb R^{2\times2}$。证明平面线性变换
$$
x\mapsto Ax
$$
把任意由两向量张成的平行四边形面积乘以
$$
|\det A|.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 27.01 主轴方向是极值方向 {#prob-27-01}

[查看对应解答](#sol-27-01)

设 $A=A^T\succ0$。证明椭球 $x^TAx=1$ 上离原点最远和最近的点都位于特征向量方向。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 27.02 二次曲线主轴与特征向量 {#prob-27-02}

[查看对应解答](#sol-27-02)

设非退化中心二次曲线
$$
(x-c)^TQ(x-c)=1,
$$
其中 $Q=Q^T$ 可逆。证明其主轴方向由 $Q$ 的一组正交特征向量给出。

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 28.01 四面体体积公式 {#prob-28-01}

[查看对应解答](#sol-28-01)

证明四面体 $ABCD$ 的体积为
$$
V=\frac16\left|\det(B-A,C-A,D-A)\right|.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 28.02 重心坐标与相对内部点 {#prob-28-02}

[查看对应解答](#sol-28-02)

设三角形顶点 $A,B,C$ 仿射独立。证明
$$
P=\alpha A+\beta B+\gamma C,
\qquad
\alpha+\beta+\gamma=1,
$$
位于三角形的相对内部，当且仅当
$$
\alpha,\beta,\gamma>0.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 29.01 二次曲线切线的矩阵公式 {#prob-29-01}

[查看对应解答](#sol-29-01)

设 $F(x)=x^TQx+2b^Tx+c$，$Q=Q^T$，点 $x_0$ 满足 $F(x_0)=0$ 且 $Qx_0+b\ne0$。证明切线为
$$
(Qx_0+b)^T(x-x_0)=0.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 29.02 矩阵法求圆锥曲线中心 {#prob-29-02}

[查看对应解答](#sol-29-02)

设 $Q$ 可逆，证明二次曲线 $x^TQx+2b^Tx+c=0$ 的中心为 $x_c=-Q^{-1}b$。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 30.01 综合：投影矩阵与距离 {#prob-30-01}

[查看对应解答](#sol-30-01)

设 $A$ 为 $m\times n$ 满列秩矩阵。证明
$$
P=A(A^TA)^{-1}A^T
$$
是到 $\operatorname{col}A$ 的正交投影，并由此给出点 $b$ 到列空间的距离。

> 题源/归属：经典线性代数/解析几何命题·自拟重述


## 题 30.02 综合：从二次型到几何分类 {#prob-30-02}

[查看对应解答](#sol-30-02)

考虑曲线
$$
3x^2+4xy+3y^2-10x+2y-1=0.
$$
求其中心与主轴方向，并化为标准形，从而判断该曲线的几何类型。

> 题源/归属：经典命题·自拟重述

# 进阶训练第二辑（30题）

## 题 1.03 非齐次方程组与左零空间 {#prob-1-03}

[查看对应解答](#sol-1-03)

设 $A\in\mathbb R^{m\times n}$。证明 $Ax=b$ 可解当且仅当 $y^Tb=0$ 对所有满足 $A^Ty=0$ 的 $y\in\mathbb R^m$ 成立。

> 题源/归属：经典命题 · 自拟重述

## 题 2.03 秩的差估计 {#prob-2-03}

[查看对应解答](#sol-2-03)

证明同阶矩阵 $A,B$ 满足 $|\operatorname{rank}A-\operatorname{rank}B|\le \operatorname{rank}(A-B)$。

> 题源/归属：经典命题 · 自拟重述

## 题 3.03 矩阵行列式引理 {#prob-3-03}

[查看对应解答](#sol-3-03)

设 $A$ 可逆，$u,v\in\mathbb F^n$。证明 $\det(A+uv^T)=\det A\,(1+v^TA^{-1}u)$。

> 题源/归属：经典命题 · 自拟重述

## 题 4.03 商空间维数公式 {#prob-4-03}

[查看对应解答](#sol-4-03)

设 $U$ 是有限维向量空间 $V$ 的子空间。证明 $\dim(V/U)=\dim V-\dim U$。

> 题源/归属：经典命题 · 自拟重述

## 题 5.03 核的递增链与像的递减链 {#prob-5-03}

[查看对应解答](#sol-5-03)

设 $T:V\to V$，$V$ 有限维。证明 $\ker T^k\subseteq\ker T^{k+1}$，$\operatorname{im}T^{k+1}\subseteq\operatorname{im}T^k$，并证明两条链最终稳定。

> 题源/归属：经典命题 · 自拟重述

## 题 6.03 Frobenius 秩不等式 {#prob-6-03}

[查看对应解答](#sol-6-03)

证明 $\operatorname{rank}(ABC)\ge\operatorname{rank}(AB)+\operatorname{rank}(BC)-\operatorname{rank}B$。

> 题源/归属：经典命题 · 自拟重述

## 题 7.03 坐标变换与矩阵表示 {#prob-7-03}

[查看对应解答](#sol-7-03)

设 $T$ 在基 $\mathcal B$ 下矩阵为 $A$，从新基 $\mathcal C$ 到旧基 $\mathcal B$ 的过渡矩阵为 $P$，即 $[x]_{\mathcal B}=P[x]_{\mathcal C}$。证明 $[T]_{\mathcal C}=P^{-1}AP$。

> 题源/归属：经典命题 · 自拟重述

## 题 8.03 两个可交换投影的乘积 {#prob-8-03}

[查看对应解答](#sol-8-03)

设 $P^2=P,Q^2=Q$ 且 $PQ=QP$。证明 $PQ$ 也是投影，且 $\operatorname{im}(PQ)=\operatorname{im}P\cap\operatorname{im}Q$。

> 题源/归属：经典命题 · 自拟重述

## 题 9.03 多项式谱映射的初等形式 {#prob-9-03}

[查看对应解答](#sol-9-03)

若 $Av=\lambda v$、$v\ne0$，证明对任意多项式 $p$ 有 $p(A)v=p(\lambda)v$。

> 题源/归属：经典命题 · 自拟重述

## 题 10.03 互异特征值保证可对角化 {#prob-10-03}

[查看对应解答](#sol-10-03)

证明 $n\times n$ 矩阵若具有 $n$ 个互异特征值，则可对角化。

> 题源/归属：经典命题 · 自拟重述

## 题 11.03 二阶矩阵幂的递推 {#prob-11-03}

[查看对应解答](#sol-11-03)

设 $A$ 为 $2\times2$ 矩阵，$\tau=\operatorname{tr}A$，$\delta=\det A$。证明 $A^{k+2}=\tau A^{k+1}-\delta A^k$。

> 题源/归属：经典命题 · 自拟重述

## 题 12.03 Bessel 不等式 {#prob-12-03}

[查看对应解答](#sol-12-03)

设 $e_1,\dots,e_m$ 为正交规范组。证明 $\sum_{j=1}^m|\langle x,e_j\rangle|^2\le\|x\|^2$。

> 题源/归属：经典命题 · 自拟重述

## 题 13.03 满列秩矩阵的投影公式 {#prob-13-03}

[查看对应解答](#sol-13-03)

设 $A\in\mathbb R^{m\times n}$ 满列秩。证明到 $\operatorname{col}A$ 的正交投影矩阵为 $P=A(A^TA)^{-1}A^T$。

> 题源/归属：经典命题 · 自拟重述

## 题 14.03 对称矩阵不同特征空间正交 {#prob-14-03}

[查看对应解答](#sol-14-03)

设 $A$ 实对称，$Au=\lambda u$，$Av=\mu v$ 且 $\lambda\ne\mu$。证明 $u\perp v$。

> 题源/归属：经典命题 · 自拟重述

## 题 15.03 Schur 补正定判据 {#prob-15-03}

[查看对应解答](#sol-15-03)

设 $A$ 对称正定，$M=\begin{pmatrix}A&B\\B^T&C\end{pmatrix}$。证明 $M$ 正定当且仅当 $C-B^TA^{-1}B$ 正定。

> 题源/归属：经典命题 · 自拟重述

## 题 16.03 伪逆给出最小范数解 {#prob-16-03}

[查看对应解答](#sol-16-03)

设 $A\in\mathbb F^{m\times n}$ 的 SVD 为 $A=U\Sigma V^*$。证明在 $Ax=b$ 可解时，
$$
x_*=A^+b
$$
是所有解中欧几里得范数最小的唯一解。

> 题源/归属：经典命题 · 自拟重述

## 题 17.03 Jordan 块的指数 {#prob-17-03}

[查看对应解答](#sol-17-03)

设 $J=\lambda I+N$，其中 $N^m=0$。证明 $e^{tJ}=e^{\lambda t}\sum_{k=0}^{m-1}t^kN^k/k!$。

> 题源/归属：经典命题 · 自拟重述

## 题 18.03 斜对称矩阵的秩为偶数 {#prob-18-03}

[查看对应解答](#sol-18-03)

设 $A^T=-A$ 为实斜对称矩阵。证明 $\operatorname{rank}A$ 为偶数。

> 题源/归属：经典命题 · 自拟重述

## 题 19.03 矩阵幂的范数衰减 {#prob-19-03}

[查看对应解答](#sol-19-03)

设 $\|\cdot\|$ 为次乘矩阵范数。证明若 $\|A\|<1$，则 $A^k\to0$。

> 题源/归属：经典命题 · 自拟重述

## 题 20.03 仿射组合的保持性 {#prob-20-03}

[查看对应解答](#sol-20-03)

设 $F(x)=Ax+b$，且 $\sum_i\alpha_i=1$。证明 $F(\sum_i\alpha_i x_i)=\sum_i\alpha_iF(x_i)$。

> 题源/归属：经典命题 · 自拟重述

## 题 21.03 两直线共面判据 {#prob-21-03}

[查看对应解答](#sol-21-03)

空间中两条直线
$$
L_1:r=r_1+tu,\qquad L_2:r=r_2+sv,
\qquad u,v\ne0.
$$
证明它们共面当且仅当
$$
(r_2-r_1)\cdot(u\times v)=0.
$$

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 22.03 点到直线距离的叉积公式 {#prob-22-03}

[查看对应解答](#sol-22-03)

空间直线 $L:r=r_0+tv$，$v\ne0$，点 $p$。证明 $d(p,L)=\|(p-r_0)\times v\|/\|v\|$。

> 题源/归属：经典命题 · 自拟重述

## 题 23.03 椭圆焦点距离和 {#prob-23-03}

[查看对应解答](#sol-23-03)

对椭圆 $x^2/a^2+y^2/b^2=1$，$a>b>0$，令 $c^2=a^2-b^2$。证明任一点到两焦点 $(\pm c,0)$ 的距离和等于 $2a$。

> 题源/归属：经典命题 · 自拟重述

## 题 24.03 中心二次曲线的中心公式 {#prob-24-03}

[查看对应解答](#sol-24-03)

设曲线为 $x^TQx+2g^Tx+c=0$，其中 $Q$ 可逆对称。证明其唯一中心为 $x_0=-Q^{-1}g$。

> 题源/归属：经典命题 · 自拟重述

## 题 25.03 椭球切平面 {#prob-25-03}

[查看对应解答](#sol-25-03)

设椭球 $x^2/a^2+y^2/b^2+z^2/c^2=1$。证明在 $(x_0,y_0,z_0)$ 处切平面为 $xx_0/a^2+yy_0/b^2+zz_0/c^2=1$。

> 题源/归属：经典命题 · 自拟重述

## 题 26.03 仿射变换保持平行性 {#prob-26-03}

[查看对应解答](#sol-26-03)

证明可逆仿射变换 $F(x)=Ax+b$ 保持直线平行性。

> 题源/归属：经典命题 · 自拟重述

## 题 27.03 椭球半轴与特征值 {#prob-27-03}

[查看对应解答](#sol-27-03)

设 $Q$ 对称正定。证明 $x^TQx=1$ 的主轴方向是 $Q$ 的特征向量，半轴长为 $1/\sqrt{\lambda_i}$。

> 题源/归属：经典命题 · 自拟重述

## 题 28.03 n维单纯形体积公式 {#prob-28-03}

[查看对应解答](#sol-28-03)

设 $p_0,\dots,p_n\in\mathbb R^n$。证明单纯形体积为 $|\det(p_1-p_0,\dots,p_n-p_0)|/n!$。

> 题源/归属：经典命题 · 自拟重述

## 题 29.03 圆锥曲线的极线与切线 {#prob-29-03}

[查看对应解答](#sol-29-03)

设中心二次曲线为 $x^TQx=1$，$Q$ 对称可逆。证明当 $p$ 在曲线上时，$p^TQx=1$ 是曲线在 $p$ 处的切线。

> 题源/归属：经典命题 · 自拟重述

## 题 30.03 综合：正交投影与仿射最短距离 {#prob-30-03}

[查看对应解答](#sol-30-03)

设 $M=x_0+\operatorname{col}A$，$A$ 满列秩。证明点 $b$ 到 $M$ 的最近点为 $x_0+A(A^TA)^{-1}A^T(b-x_0)$。

> 题源/归属：经典命题 · 自拟重述


# 进阶训练第三辑（60题）

## 题 1.04 有限维 Fredholm 相容条件 {#prob-1-04}

[查看对应解答](#sol-1-04)

设 $A\in\mathbb F^{m\times n}$（$\mathbb F=\mathbb R$ 或 $\mathbb C$）。证明
$$
\operatorname{im}A=(\ker A^*)^\perp,
$$
并由此给出 $Ax=b$ 可解的充要条件。

> 题源/归属：经典命题·自拟重述

## 题 1.05 矩阵方程 AX=B 的相容性 {#prob-1-05}

[查看对应解答](#sol-1-05)

设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{m\times r}$。证明矩阵方程 $AX=B$ 可解当且仅当
$$
\ker A^*\subseteq\ker B^*.
$$

> 题源/归属：经典命题·自拟重述

## 题 2.04 块三角矩阵的秩下界 {#prob-2-04}

[查看对应解答](#sol-2-04)

设
$$
M=\begin{pmatrix}A&B\\0&C\end{pmatrix},
$$
其中分块尺寸相容。证明
$$
\operatorname{rank}M\ge \operatorname{rank}A+\operatorname{rank}C.
$$

> 题源/归属：经典命题·自拟重述

## 题 2.05 I-AB 与 I-BA 的秩关系 {#prob-2-05}

[查看对应解答](#sol-2-05)

设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{n\times m}$。证明
$$
\dim\ker(I_m-AB)=\dim\ker(I_n-BA),
$$
并推出
$$
\operatorname{rank}(I_m-AB)-\operatorname{rank}(I_n-BA)=m-n.
$$

> 题源/归属：经典命题·自拟重述

## 题 3.04 Cauchy--Binet 公式 {#prob-3-04}

[查看对应解答](#sol-3-04)

设 $A$ 为 $m\times n$ 矩阵，$B$ 为 $n\times m$ 矩阵，且 $m\le n$。证明
$$
\det(AB)=\sum_{S\subset\{1,\dots,n\},\ |S|=m}\det A_{[:,S]}\,\det B_{[S,:]}.
$$

> 题源/归属：经典命题·自拟重述

## 题 3.05 Sylvester 行列式恒等式 {#prob-3-05}

[查看对应解答](#sol-3-05)

设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{n\times m}$。证明
$$
\det(I_m+AB)=\det(I_n+BA).
$$

> 题源/归属：经典命题·自拟重述

## 题 4.04 子空间交的维数下界 {#prob-4-04}

[查看对应解答](#sol-4-04)

设 $U,V$ 是 $n$ 维空间 $X$ 的子空间。证明
$$
\dim(U\cap V)\ge \dim U+\dim V-n,
$$
并刻画何时取等。

> 题源/归属：经典命题·自拟重述

## 题 4.05 第三同构定理 {#prob-4-05}

[查看对应解答](#sol-4-05)

设 $U\subseteq W\subseteq V$ 为向量空间的子空间。证明
$$
(V/U)/(W/U)\cong V/W.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 5.04 平方为零算子的秩界 {#prob-5-04}

[查看对应解答](#sol-5-04)

设 $T:V\to V$ 为 $n$ 维空间上的线性算子，且 $T^2=0$。证明
$$
\operatorname{rank}T\le \frac n2.
$$

> 题源/归属：经典命题·自拟重述

## 题 5.05 Fitting 分解的有限维原型 {#prob-5-05}

[查看对应解答](#sol-5-05)

设 $V$ 为有限维向量空间，$T:V\to V$，且对某个 $k\ge1$ 有 $\ker T^k=\ker T^{k+1}$。证明
$$
V=\ker T^k\oplus\operatorname{im}T^k.
$$

> 题源/归属：经典命题·自拟重述

## 题 6.04 平方矩阵的秩下界 {#prob-6-04}

[查看对应解答](#sol-6-04)

设 $A$ 为 $n\times n$ 矩阵。证明
$$
\operatorname{rank}(A^2)\ge 2\operatorname{rank}A-n.
$$
说明这只是 Sylvester 秩不等式的一个特例。

> 题源/归属：经典命题·自拟重述

## 题 6.05 Schur 补的秩公式 {#prob-6-05}

[查看对应解答](#sol-6-05)

设 $A$ 可逆。证明
$$
\operatorname{rank}\begin{pmatrix}A&B\\ C&D\end{pmatrix}
=\operatorname{rank}A+\operatorname{rank}(D-CA^{-1}B).
$$

> 题源/归属：经典命题·自拟重述

## 题 7.04 对偶基的过渡矩阵 {#prob-7-04}

[查看对应解答](#sol-7-04)

设向量空间的两组基为 $\mathcal B=(b_1,\dots,b_n)$ 与 $\mathcal C=(c_1,\dots,c_n)$，并设
$$
[c_1\ \cdots\ c_n]=[b_1\ \cdots\ b_n]P,
$$
其中 $P$ 可逆。证明代数对偶空间中的对偶基满足
$$
[c^1\ \cdots\ c^n]=[b^1\ \cdots\ b^n]P^{-T}.
$$
说明该结论在复向量空间中仍使用普通转置；只有借助内积把泛函写成 $\varphi(x)=a^*x$ 时，代表向量的坐标变换才涉及共轭转置。

> 题源/归属：经典命题 · 自拟重述


## 题 7.05 双线性型矩阵的换基公式 {#prob-7-05}

[查看对应解答](#sol-7-05)

设双线性型 $B(x,y)$ 在基 $\mathcal B$ 下矩阵为 $G$，且 $[x]_{\mathcal B}=P[x]_{\mathcal C}$。证明其在新基 $\mathcal C$ 下矩阵为
$$
G_{\mathcal C}=P^TGP.
$$

> 题源/归属：经典命题·自拟重述

## 题 8.04 两个可交换投影的并投影 {#prob-8-04}

[查看对应解答](#sol-8-04)

设 $P^2=P,Q^2=Q$ 且 $PQ=QP$。证明
$$
R=P+Q-PQ
$$
仍是投影，并证明
$$
\operatorname{im}R=\operatorname{im}P+\operatorname{im}Q,\qquad
\ker R=\ker P\cap\ker Q.
$$

> 题源/归属：经典命题·自拟重述

## 题 8.05 投影与对合的一一对应 {#prob-8-05}

[查看对应解答](#sol-8-05)

在特征不为 $2$ 的域上证明：$P^2=P$ 当且仅当
$$
J=2P-I
$$
满足 $J^2=I$。并写出反向关系。

> 题源/归属：经典命题·自拟重述

## 题 9.04 AB 与 BA 的非零谱 {#prob-9-04}

[查看对应解答](#sol-9-04)

设 $A\in\mathbb C^{m\times n}$、$B\in\mathbb C^{n\times m}$。证明 $AB$ 与 $BA$ 的非零特征值连同代数重数完全相同。

> 题源/归属：经典命题·自拟重述

## 题 9.05 迹的幂和公式 {#prob-9-05}

[查看对应解答](#sol-9-05)

设 $A\in\mathbb C^{n\times n}$ 的特征值按代数重数为 $\lambda_1,\dots,\lambda_n$。证明对任意整数 $k\ge1$，
$$
\operatorname{tr}(A^k)=\sum_{j=1}^n\lambda_j^k.
$$

> 题源/归属：经典命题·自拟重述

## 题 10.04 可交换可对角化算子的同时对角化 {#prob-10-04}

[查看对应解答](#sol-10-04)

设有限维复向量空间上的 $A,B$ 均可对角化且 $AB=BA$。证明存在一组基使 $A,B$ 同时为对角矩阵。

> 题源/归属：经典命题·自拟重述

## 题 10.05 有限阶矩阵必可对角化 {#prob-10-05}

[查看对应解答](#sol-10-05)

设 $A\in\mathbb C^{n\times n}$ 满足 $A^m=I$。证明 $A$ 可对角化，且其特征值都是 $m$ 次单位根。

> 题源/归属：经典命题·自拟重述

## 题 11.04 Fibonacci 矩阵幂 {#prob-11-04}

[查看对应解答](#sol-11-04)

令
$$
M=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad F_0=0,\ F_1=1,\ F_{n+1}=F_n+F_{n-1}\quad(n\ge1).
$$
证明对 $n\ge1$，
$$
M^n=\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}.
$$

> 题源/归属：经典命题·自拟重述

## 题 11.05 互异谱下的谱投影多项式 {#prob-11-05}

[查看对应解答](#sol-11-05)

设 $A$ 有互异特征值 $\lambda_1,\dots,\lambda_r$ 且可对角化。定义
$$
P_j=\prod_{i\ne j}\frac{A-\lambda_iI}{\lambda_j-\lambda_i}.
$$
证明 $P_j$ 是到 $\lambda_j$ 特征空间的投影，并且 $\sum_jP_j=I$、$P_iP_j=0\ (i\ne j)$。

> 题源/归属：经典命题·自拟重述

## 题 12.04 平行四边形恒等式与极化 {#prob-12-04}

[查看对应解答](#sol-12-04)

在实内积空间证明
$$
\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2,
$$
并由此推出极化公式
$$
\langle x,y\rangle=\frac14\bigl(\|x+y\|^2-\|x-y\|^2\bigr).
$$

> 题源/归属：经典命题·自拟重述

## 题 12.05 Gram 行列式与线性无关 {#prob-12-05}

[查看对应解答](#sol-12-05)

设 $v_1,\dots,v_k$ 为实内积空间中的向量，Gram 矩阵 $G=(\langle v_i,v_j\rangle)$。证明
$$
\det G\ge0,
$$
且 $\det G=0$ 当且仅当 $v_1,\dots,v_k$ 线性相关。并说明 $\sqrt{\det G}$ 是它们张成平行多面体的 $k$ 维体积。

> 题源/归属：经典命题·自拟重述

## 题 13.04 QR 分解求最小二乘 {#prob-13-04}

[查看对应解答](#sol-13-04)

设 $A\in\mathbb R^{m\times n}$ 满列秩，薄 QR 分解为 $A=QR$，其中 $Q^TQ=I_n$、$R$ 可逆上三角。证明最小二乘问题
$$
\min_x\|Ax-b\|_2
$$
的唯一解满足
$$
Rx=Q^Tb.
$$

> 题源/归属：经典命题·自拟重述

## 题 13.05 到仿射超平面的正交投影 {#prob-13-05}

[查看对应解答](#sol-13-05)

设超平面
$$
H=\{x\in\mathbb R^n:n^Tx=c\},\qquad n\ne0.
$$
证明点 $p$ 到 $H$ 的最近点为
$$
p_H=p-\frac{n^Tp-c}{\|n\|^2}n,
$$
并求距离。

> 题源/归属：经典命题·自拟重述

## 题 14.04 Ky Fan 最大迹原理 {#prob-14-04}

[查看对应解答](#sol-14-04)

设实对称矩阵 $A$ 的特征值按 $\lambda_1\ge\cdots\ge\lambda_n$ 排列。证明
$$
\max_{Q^TQ=I_k}\operatorname{tr}(Q^TAQ)=\sum_{j=1}^k\lambda_j.
$$

> 题源/归属：经典命题·自拟重述

## 题 14.05 对称矩阵特征值的 Lipschitz 扰动 {#prob-14-05}

[查看对应解答](#sol-14-05)

设 $A,B$ 为实对称矩阵，特征值均按降序排列。证明对每个 $k$，
$$
|\lambda_k(A)-\lambda_k(B)|\le\|A-B\|_2.
$$

> 题源/归属：经典命题·自拟重述

## 题 15.04 正定平方根的存在唯一性 {#prob-15-04}

[查看对应解答](#sol-15-04)

设 $A$ 为实对称正定矩阵。证明存在唯一实对称正定矩阵 $B$ 使
$$
B^2=A.
$$

> 题源/归属：经典命题·自拟重述

## 题 15.05 正定矩阵的行列式-迹不等式 {#prob-15-05}

[查看对应解答](#sol-15-05)

设 $A\succ0$ 为 $n\times n$ 实对称矩阵。证明
$$
(\det A)^{1/n}\le\frac{\operatorname{tr}A}{n},
$$
并刻画等号。

> 题源/归属：经典命题·自拟重述

## 题 16.04 Eckart--Young 的谱范数形式 {#prob-16-04}

[查看对应解答](#sol-16-04)

设 $A$ 的奇异值为 $\sigma_1\ge\cdots\ge\sigma_r>0$。证明对 $k<r$，
$$
\min_{\operatorname{rank}B\le k}\|A-B\|_2=\sigma_{k+1}.
$$

> 题源/归属：经典命题·自拟重述

## 题 16.05 可逆矩阵的极分解 {#prob-16-05}

[查看对应解答](#sol-16-05)

设 $A\in\mathbb C^{n\times n}$ 可逆。证明存在唯一酉矩阵 $U$ 与正定 Hermitian（厄米）矩阵 $H$ 使
$$
A=UH,
$$
并证明 $H=(A^*A)^{1/2}$。

> 题源/归属：经典命题·自拟重述

## 题 17.04 由核维数恢复幂零 Jordan 块 {#prob-17-04}

[查看对应解答](#sol-17-04)

设 $N$ 为幂零矩阵，记 $d_k=\dim\ker N^k$，并约定 $d_0=0$。证明
$$
d_k-d_{k-1}
$$
等于 Jordan 标准形中大小至少为 $k$ 的 Jordan 块个数。

> 题源/归属：经典命题·自拟重述

## 题 17.05 二阶重根矩阵的指数 {#prob-17-05}

[查看对应解答](#sol-17-05)

设 $A\in\mathbb C^{2\times2}$ 的特征多项式为 $(\lambda-\alpha)^2$。若 $A\ne\alpha I$，证明
$$
e^{tA}=e^{\alpha t}\bigl(I+t(A-\alpha I)\bigr).
$$

> 题源/归属：经典命题·自拟重述

## 题 18.04 Sylvester 惯性定律 {#prob-18-04}

[查看对应解答](#sol-18-04)

设 $A,B$ 为实对称矩阵，且 $B=S^TAS$，其中 $S$ 可逆。证明 $A,B$ 的正、负、零惯性指数分别相同。

> 题源/归属：经典命题·自拟重述

## 题 18.05 正定-对称矩阵对的同时合同对角化 {#prob-18-05}

[查看对应解答](#sol-18-05)

设 $A\succ0$、$B=B^T$。证明存在可逆矩阵 $S$ 使
$$
S^TAS=I,\qquad S^TBS=\Lambda
$$
其中 $\Lambda$ 为实对角矩阵。

> 题源/归属：经典命题·自拟重述

## 题 19.04 正规矩阵的谱范数等于谱半径 {#prob-19-04}

[查看对应解答](#sol-19-04)

设 $A\in\mathbb C^{n\times n}$ 为正规矩阵。证明
$$
\|A\|_2=\rho(A)=\max_j|\lambda_j|.
$$

> 题源/归属：经典命题·自拟重述

## 题 19.05 条件数控制右端扰动 {#prob-19-05}

[查看对应解答](#sol-19-05)

设 $A$ 可逆，$Ax=b$，且仅右端发生扰动 $A(x+\delta x)=b+\delta b$。假设 $b\ne0$。证明
$$
\frac{\|\delta x\|}{\|x\|}
\le \kappa(A)\frac{\|\delta b\|}{\|b\|},
\qquad \kappa(A)=\|A\|\,\|A^{-1}\|,
$$
其中范数为一致算子范数及其诱导向量范数。

> 题源/归属：经典命题·自拟重述

## 题 20.04 单纯形内部点与重心坐标 {#prob-20-04}

[查看对应解答](#sol-20-04)

设 $p_0,\dots,p_n$ 仿射独立。证明任意 $x$ 在其仿射包中有唯一表示
$$
x=\sum_{i=0}^n\alpha_ip_i,\qquad \sum_i\alpha_i=1,
$$
并证明 $x$ 位于单纯形的相对内部当且仅当所有 $\alpha_i>0$。

> 题源/归属：经典命题·自拟重述

## 题 20.05 仿射相关的系数判据 {#prob-20-05}

[查看对应解答](#sol-20-05)

证明点 $p_0,\dots,p_m\in\mathbb R^n$ 仿射相关，当且仅当存在不全为零的标量 $\alpha_i$ 使
$$
\sum_{i=0}^m\alpha_i=0,
\qquad
\sum_{i=0}^m\alpha_ip_i=0.
$$

> 题源/归属：经典命题·自拟重述

## 题 21.04 三个平面的唯一交点判据 {#prob-21-04}

[查看对应解答](#sol-21-04)

在 $\mathbb R^3$ 中设三个平面为 $n_i\cdot x=d_i$（$i=1,2,3$）。证明它们有唯一公共点当且仅当
$$
\det\begin{pmatrix}n_1^T\\n_2^T\\n_3^T\end{pmatrix}\ne0.
$$

> 题源/归属：经典命题·自拟重述

## 题 21.05 直线与平面的夹角公式 {#prob-21-05}

[查看对应解答](#sol-21-05)

设直线方向向量 $v\ne0$、平面法向量 $n\ne0$。若
$\theta\in[0,\pi/2]$ 表示直线方向与平面的锐夹角，证明
$$
\sin\theta=\frac{|n\cdot v|}{\|n\|\,\|v\|}.
$$
并给出“方向平行于平面”和“直线垂直于平面”的判据。

> 题源/归属：经典命题·自拟重述

## 题 22.04 两个平行仿射子空间的距离 {#prob-22-04}

[查看对应解答](#sol-22-04)

设 $M=p+U$、$N=q+U$ 是 $\mathbb R^n$ 中方向空间相同的两个平行仿射子空间。证明
$$
\operatorname{dist}(M,N)
=\|P_{U^\perp}(q-p)\|.
$$

> 题源/归属：经典命题·自拟重述

## 题 22.05 关于平面的镜面反射 {#prob-22-05}

[查看对应解答](#sol-22-05)

设平面 $H:n\cdot x=d$。证明点 $p$ 关于 $H$ 的镜像为
$$
p'=p-2\frac{n\cdot p-d}{\|n\|^2}n.
$$
若 $d=0$，证明对应线性变换
$$
R=I-2\frac{nn^T}{\|n\|^2}
$$
是正交矩阵且 $\det R=-1$。

> 题源/归属：经典命题·自拟重述

## 题 23.04 椭圆的光学反射性质 {#prob-23-04}

[查看对应解答](#sol-23-04)

设椭圆由
$$
|PF_1|+|PF_2|=2a
$$
定义，$P$ 为椭圆上的光滑点。证明法线方向平行于
$$
\frac{P-F_1}{|P-F_1|}
+\frac{P-F_2}{|P-F_2|},
$$
并由此证明切线与两条焦半径所成的锐角相等。

> 题源/归属：经典命题 · 自拟重述

## 题 23.05 极线与 La Hire 对偶性 {#prob-23-05}

[查看对应解答](#sol-23-05)

设非退化射影圆锥曲线写成齐次形式
$$
x^TCx=0,
$$
其中 $C=C^T$ 可逆。定义点 $p$ 的极线为 $p^TCx=0$。证明：$p$ 位于 $q$ 的极线上当且仅当 $q$ 位于 $p$ 的极线上；若 $p$ 在圆锥曲线上，则其极线就是切线。

> 题源/归属：经典命题·自拟重述

## 题 24.04 齐次矩阵判定退化圆锥曲线 {#prob-24-04}

[查看对应解答](#sol-24-04)

将平面二次曲线齐次化为
$$
X^TCX=0,\qquad X=(x,y,z)^T,
$$
其中 $C=C^T$ 为 $3\times3$ 矩阵。证明该射影圆锥曲线非奇异当且仅当 $\det C\ne0$；因此 $\det C=0$ 是退化的代数判据。

> 题源/归属：经典命题·自拟重述

## 题 24.05 中心二次曲线的完整平方 {#prob-24-05}

[查看对应解答](#sol-24-05)

设
$$
F(x)=x^TQx+2g^Tx+c,
$$
其中 $Q=Q^T$ 可逆。证明中心为 $x_0=-Q^{-1}g$，且平移 $x=x_0+y$ 后
$$
F(x)=y^TQy+c-g^TQ^{-1}g.
$$
说明实点存在性由 $Q$ 的惯性与该常数共同决定。

> 题源/归属：经典命题·自拟重述

## 题 25.04 一般中心二次曲面的切平面 {#prob-25-04}

[查看对应解答](#sol-25-04)

设 $Q=Q^T$，二次曲面
$$
x^TQx=1.
$$
若 $x_0$ 是光滑点，证明其切平面为
$$
x_0^TQx=1.
$$

> 题源/归属：经典命题·自拟重述

## 题 25.05 三维中心二次曲面的惯性分类 {#prob-25-05}

[查看对应解答](#sol-25-05)

设 $Q$ 为可逆实对称 $3\times3$ 矩阵。讨论
$$
x^TQx=1
$$
在正惯性指数分别为 $3,2,1,0$ 时的几何类型。

> 题源/归属：经典命题·自拟重述

## 题 26.04 仿射变换下二次曲线矩阵的变换 {#prob-26-04}

[查看对应解答](#sol-26-04)

将仿射变换写成齐次形式 $X=HY$，其中
$$
H=\begin{pmatrix}A&b\\0&1\end{pmatrix},\qquad A\text{ 可逆}.
$$
若原二次曲线为 $X^TCX=0$，证明新坐标中的矩阵为
$$
C'=H^TCH.
$$

> 题源/归属：经典命题·自拟重述

## 题 26.05 可逆仿射变换保持二次曲线退化性 {#prob-26-05}

[查看对应解答](#sol-26-05)

用齐次坐标把二次曲线写成
$$
X^TCX=0.
$$
若可逆仿射变换在齐次坐标中由可逆矩阵 $H$ 表示，证明变换后二次曲线矩阵为 $H^{-T}CH^{-1}$（按 $X'=HX$ 的约定），并证明 $\operatorname{rank}C$ 因而退化性保持不变。

> 题源/归属：经典命题 · 自拟重述

## 题 27.04 椭球上到原点距离的极值 {#prob-27-04}

[查看对应解答](#sol-27-04)

设 $Q\succ0$，椭球 $E=\{x:x^TQx=1\}$。证明
$$
\min_{x\in E}\|x\|=\frac1{\sqrt{\lambda_{\max}(Q)}},\qquad
\max_{x\in E}\|x\|=\frac1{\sqrt{\lambda_{\min}(Q)}}.
$$
并说明极值方向。

> 题源/归属：经典命题·自拟重述

## 题 27.05 广义 Rayleigh 商与主轴 {#prob-27-05}

[查看对应解答](#sol-27-05)

设 $G\succ0$、$Q=Q^T$。证明广义 Rayleigh 商
$$
R(x)=\frac{x^TQx}{x^TGx}
$$
的极值是广义特征值 $Qv=\lambda Gv$，并说明可通过一次合同变换把问题化为普通对称特征值问题。

> 题源/归属：经典命题·自拟重述

## 题 28.04 Gram 行列式的 k 维体积公式 {#prob-28-04}

[查看对应解答](#sol-28-04)

设 $1\le k\le n$，$v_1,\dots,v_k\in\mathbb R^n$。证明它们张成的平行多面体的 $k$ 维体积满足
$$
\operatorname{Vol}_k^2
=\det(\langle v_i,v_j\rangle)_{i,j=1}^k.
$$

> 题源/归属：经典命题·自拟重述

## 题 28.05 单纯形重心的等体积分割 {#prob-28-05}

[查看对应解答](#sol-28-05)

设 $n$ 维单纯形顶点为 $p_0,\dots,p_n$，重心
$$
g=\frac1{n+1}\sum_{i=0}^np_i.
$$
证明把 $g$ 与每个 $(n-1)$ 维面相连得到的 $n+1$ 个小单纯形体积相等，且各为原体积的 $1/(n+1)$。

> 题源/归属：经典命题·自拟重述

## 题 29.04 对偶圆锥曲线的矩阵方程 {#prob-29-04}

[查看对应解答](#sol-29-04)

设非退化射影圆锥曲线 $X^TCX=0$，$C=C^T$ 可逆。若切线齐次坐标为 $\ell$，证明所有切线在对偶平面中满足
$$
\ell^TC^{-1}\ell=0.
$$

> 题源/归属：经典命题·自拟重述

## 题 29.05 正交等价下中心二次曲面的分类 {#prob-29-05}

[查看对应解答](#sol-29-05)

设 $Q_1,Q_2$ 为实对称矩阵。证明存在正交矩阵 $U$ 使
$$
Q_2=U^TQ_1U
$$
当且仅当 $Q_1,Q_2$ 具有相同的特征值及其重数。解释这为何给出以原点为中心的二次曲面在刚性旋转下的分类。

> 题源/归属：经典命题·自拟重述

## 题 30.04 PCA 的最优子空间原理 {#prob-30-04}

[查看对应解答](#sol-30-04)

给定数据向量 $x_1,\dots,x_N\in\mathbb R^n$（假设已中心化），定义协方差型矩阵
$$
C=\sum_{i=1}^N x_ix_i^T.
$$
证明在所有 $k$ 维线性子空间 $S$ 中，使
$$
\sum_{i=1}^N\operatorname{dist}(x_i,S)^2
$$
最小的 $S$ 由 $C$ 的前 $k$ 个最大特征值对应特征向量张成。

> 题源/归属：经典命题·自拟重述

## 题 30.05 正交 Procrustes 与最近正交矩阵 {#prob-30-05}

[查看对应解答](#sol-30-05)

设 $M\in\mathbb R^{n\times n}$ 的 SVD 为 $M=U\Sigma V^T$。证明
$$
\max_{Q^TQ=I}\operatorname{tr}(Q^TM)=\sum_{i=1}^n\sigma_i(M),
$$
并推出使 $\|M-Q\|_F$ 最小的正交矩阵可取 $Q_*=UV^T$。若 $M$ 可逆，则该最优解唯一。

> 题源/归属：经典命题·自拟重述

# 逐题完整解答


## 题 1.01 参数方程组的唯一解判据 {#sol-1-01}

[返回对应试题](#prob-1-01)

**完整解答**

对任意 $b$ 都有唯一解等价于 $A(t)$ 可逆。计算
$$
\det A(t)=1-t^2.
$$
因此当且仅当 $t\ne\pm1$ 时可逆。若 $t=1$，两行相同，秩为 $1$；若 $t=-1$，两行互为相反数，秩仍为 $1$，故不可能对任意右端都有唯一解。


## 题 1.02 解集维数 {#sol-1-02}

[返回对应试题](#prob-1-02)

**完整解答**

取一个特解 $x_0$。任意解 $x$ 满足 $A(x-x_0)=0$，故 $x=x_0+z$，其中 $z\in\ker A$；反之任意这样的 $x$ 都是解。因此解集为 $x_0+\ker A$。由秩-零度定理，$\dim\ker A=n-r$，故仿射解集维数为 $n-r$。


## 题 2.01 左右乘可逆矩阵不改秩 {#sol-2-01}

[返回对应试题](#prob-2-01)

**完整解答**

右乘 $Q$ 相当于对定义域作可逆坐标变换：$\operatorname{im}(AQ)=\operatorname{im}A$，故 $\operatorname{rank}(AQ)=\operatorname{rank}A$。左乘 $P$ 是值域中的同构，把 $\operatorname{im}(AQ)$ 双射到 $P\operatorname{im}(AQ)$，维数不变。因此 $\operatorname{rank}(PAQ)=\operatorname{rank}A$。


## 题 2.02 秩的次可加性 {#sol-2-02}

[返回对应试题](#prob-2-02)

**完整解答**

对任意向量 $x$，$(A+B)x=Ax+Bx$，故
$$
\operatorname{im}(A+B)\subseteq \operatorname{im}A+\operatorname{im}B.
$$
取维数并使用 $\dim(U+V)\le\dim U+\dim V$ 即得。


## 题 3.01 Vandermonde 行列式 {#sol-3-01}

[返回对应试题](#prob-3-01)

**完整解答**

把行列式看成关于 $x_n$ 的多项式。若 $x_n=x_i$（$i<n$），第 $n$ 行与第 $i$ 行相同，所以行列式为零，因此含因子 $\prod_{i<n}(x_n-x_i)$。次数恰为 $n-1$，故关于 $x_n$ 只差一个与 $x_n$ 无关的因子。比较最高次项，其系数是前 $n-1$ 阶 Vandermonde 行列式。归纳即得公式。


## 题 3.02 行列式与可逆性 {#sol-3-02}

[返回对应试题](#prob-3-02)

**完整解答**

若 $A$ 可逆，则 $1=\det I=\det(A A^{-1})=\det A\det A^{-1}$，故 $\det A\ne0$。反之若 $\det A\ne0$，则列向量线性无关，否则存在非零 $c$ 使 $Ac=0$，列向量线性相关会使行列式为零。于是 $A$ 的列构成 $\mathbb F^n$ 的一组基，线性映射 $x\mapsto Ax$ 为双射，故 $A$ 可逆。


## 题 4.01 两子空间维数公式 {#sol-4-01}

[返回对应试题](#prob-4-01)

**完整解答**

取 $U\cap V$ 的基 $e_1,\dots,e_k$。分别扩充为 $U$ 的基 $e_1,\dots,e_k,u_{k+1},\dots,u_r$ 与 $V$ 的基 $e_1,\dots,e_k,v_{k+1},\dots,v_s$。合并后得到 $U+V$ 的一组基：张成性显然；线性无关性由把 $U$ 项移到一边、$V$ 项移到另一边，并利用交空间只由 $e_i$ 张成可证。故维数为 $r+s-k$。


## 题 4.02 直和判据 {#sol-4-02}

[返回对应试题](#prob-4-02)

**完整解答**

若和为直和，同一向量的分解唯一。对 $x\in U\cap V$，有 $x=x+0=0+x$，唯一性迫使 $x=0$。反之若交为零，若 $u_1+v_1=u_2+v_2$，则 $u_1-u_2=v_2-v_1\in U\cap V$，故两边均为零，分解唯一。


## 题 5.01 秩-零度定理 {#sol-5-01}

[返回对应试题](#prob-5-01)

**完整解答**

取 $\ker T$ 的基 $u_1,\dots,u_k$，扩充成 $V$ 的基 $u_1,\dots,u_k,v_{k+1},\dots,v_n$。则 $Tv_{k+1},\dots,Tv_n$ 生成像空间；若其线性组合为零，相应的 $v$ 组合落入核，与所取基的线性无关性矛盾，因此它们也线性无关。故 $\dim\operatorname{im}T=n-k$。


## 题 5.02 同维空间中的单射与满射 {#sol-5-02}

[返回对应试题](#prob-5-02)

**完整解答**

由秩-零度定理，$\dim V=\dim\ker T+\dim\operatorname{im}T$。单射等价于 $\dim\ker T=0$，这又等价于 $\dim\operatorname{im}T=\dim V$，即满射。


## 题 6.01 Sylvester 秩不等式 {#sol-6-01}

[返回对应试题](#prob-6-01)

**完整解答**

把 $A$ 看作从 $\mathbb F^n$ 到 $\mathbb F^m$ 的映射，$B$ 看作从 $\mathbb F^p$ 到 $\mathbb F^n$。限制 $A$ 到 $\operatorname{im}B$。其核为 $\operatorname{im}B\cap\ker A$，故
$$
\operatorname{rank}(AB)=\dim\operatorname{im}B-\dim(\operatorname{im}B\cap\ker A).
$$
而交空间维数不超过 $\dim\ker A=n-\operatorname{rank}A$，代入即得。


## 题 6.02 乘积为零的维数约束 {#sol-6-02}

[返回对应试题](#prob-6-02)

**完整解答**

$AB=0$ 意味着 $\operatorname{im}B\subseteq\ker A$。因此 $\operatorname{rank}B\le\dim\ker A=n-\operatorname{rank}A$，移项即得。


## 题 7.01 相似变换公式 {#sol-7-01}

[返回对应试题](#prob-7-01)

**完整解答**

对任意 $v$，坐标关系为 $[v]_{old}=P[v]_{new}$。于是
$$
[T v]_{old}=A[v]_{old}=AP[v]_{new}.
$$
另一方面 $[Tv]_{old}=P[Tv]_{new}$。故 $P[Tv]_{new}=AP[v]_{new}$，从而 $[Tv]_{new}=P^{-1}AP[v]_{new}$。


## 题 7.02 迹与行列式是相似不变量 {#sol-7-02}

[返回对应试题](#prob-7-02)

**完整解答**

行列式直接由乘法性得到。迹用循环性质 $\operatorname{tr}(XY)=\operatorname{tr}(YX)$：
$$
\operatorname{tr}(P^{-1}AP)=\operatorname{tr}(APP^{-1})=\operatorname{tr}A.
$$


## 题 8.01 幂等算子的分解 {#sol-8-01}

[返回对应试题](#prob-8-01)

**完整解答**

对任意 $x$，写 $x=Px+(x-Px)$。第一项在像中，第二项满足 $P(x-Px)=Px-P^2x=0$，故在核中，因此两者之和为全空间。若 $y\in\operatorname{im}P\cap\ker P$，写 $y=Px$ 且 $Py=0$，但 $Py=P^2x=Px=y$，故 $y=0$。


## 题 8.02 幂等算子可对角化 {#sol-8-02}

[返回对应试题](#prob-8-02)

**完整解答**

由上一题 $V=\operatorname{im}P\oplus\ker P$。在像空间上 $P$ 为恒等，在核空间上 $P$ 为零。分别取两空间的基并合并，则 $P$ 的矩阵为 $\operatorname{diag}(I_r,0)$，因此可对角化。


## 题 9.01 迹与行列式决定二维特征多项式 {#sol-9-01}

[返回对应试题](#prob-9-01)

**完整解答**

设 $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$。直接展开
$$
\det(\lambda I-A)=(\lambda-a)(\lambda-d)-bc=\lambda^2-(a+d)\lambda+(ad-bc),
$$
即得。


## 题 9.02 不同特征值的特征向量线性无关 {#sol-9-02}

[返回对应试题](#prob-9-02)

**完整解答**

对 $k$ 归纳。若 $\sum c_i v_i=0$，作用 $A-\lambda_kI$，得到
$$
\sum_{i<k}c_i(\lambda_i-\lambda_k)v_i=0.
$$
由归纳假设，$c_i(\lambda_i-\lambda_k)=0$，故 $c_i=0$（$i<k$）。原式再给 $c_k=0$。


## 题 10.01 可对角化的几何重数判据 {#sol-10-01}

[返回对应试题](#prob-10-01)

**完整解答**

不同特征值的特征空间之和是直和。因此若维数之和为 $n$，这些特征空间的基合并成全空间的一组特征向量基，$A$ 可对角化。反之若 $A$ 可对角化，全空间存在特征向量基，每个基向量属于某个特征空间，故这些特征空间之和为全空间，维数之和为 $n$。


## 题 10.02 最小多项式无重根判据 {#sol-10-02}

[返回对应试题](#prob-10-02)

**完整解答**

设最小多项式 $m_A(x)=\prod_{i=1}^s(x-\lambda_i)$。这些因子两两互素。由 Bézout/中国剩余分解，可构造多项式 $p_i$ 使 $\sum p_i(x)\prod_{j\ne i}(x-\lambda_j)=1$。代入 $A$ 得恒等分解，每一项的像落在 $\ker(A-\lambda_iI)$，故全空间是特征空间之和；因不同特征空间直和，遂得特征向量基。


## 题 11.01 Cayley--Hamilton 求逆 {#sol-11-01}

[返回对应试题](#prob-11-01)

**完整解答**

二维特征多项式为 $\lambda^2-(\operatorname{tr}A)\lambda+\det A$。Cayley--Hamilton 给
$$
A^2-(\operatorname{tr}A)A+(\det A)I=0.
$$
左乘 $A^{-1}$，得到 $A-(\operatorname{tr}A)I+(\det A)A^{-1}=0$，整理即得。


## 题 11.02 低次最小多项式计算幂 {#sol-11-02}

[返回对应试题](#prob-11-02)

**完整解答**

由关系 $A^2=3A-2I$，设 $A^n=u_nA+v_nI$。乘以 $A$：
$$
A^{n+1}=u_nA^2+v_nA=(3u_n+v_n)A-2u_nI.
$$
故 $u_{n+1}=3u_n+v_n,\ v_{n+1}=-2u_n$，初值 $u_1=1,v_1=0$。归纳即证。


## 题 12.01 Cauchy--Schwarz 等号条件 {#sol-12-01}

[返回对应试题](#prob-12-01)

**完整解答**

若 $y=0$ 平凡。否则对任意实 $t$，
$$
0\le\|x-ty\|^2=\|x\|^2-2t\langle x,y\rangle+t^2\|y\|^2.
$$
该二次多项式判别式不正，得 $\langle x,y\rangle^2\le\|x\|^2\|y\|^2$。等号当且仅当判别式为零，即存在 $t$ 使 $x=ty$，也就是线性相关。


## 题 12.02 Gram--Schmidt 保持张成空间 {#sol-12-02}

[返回对应试题](#prob-12-02)

**完整解答**

归纳。第 $k$ 步
$$
u_k=v_k-\sum_{j<k}\frac{\langle v_k,u_j\rangle}{\langle u_j,u_j\rangle}u_j.
$$
因此 $u_k\in\operatorname{span}(v_1,\dots,v_k)$。反过来由同式可解出 $v_k$ 是 $u_k$ 与前面 $u_j$ 的线性组合。配合归纳假设即得两边张成空间相同。


## 题 13.01 正交投影的最佳逼近性 {#sol-13-01}

[返回对应试题](#prob-13-01)

**完整解答**

对任意 $u\in U$，分解
$$
x-u=(x-P_Ux)+(P_Ux-u).
$$
两项正交，因此
$$
\|x-u\|^2=\|x-P_Ux\|^2+\|P_Ux-u\|^2\ge\|x-P_Ux\|^2.
$$
等号当且仅当 $u=P_Ux$，故唯一。


## 题 13.02 最小二乘正规方程 {#sol-13-02}

[返回对应试题](#prob-13-02)

**完整解答**

最小化等价于在列空间 $\operatorname{col}A$ 中寻找离 $b$ 最近的向量 $Ax$。最佳逼近条件是残差 $r=b-Ax_*$ 与列空间正交，即对所有 $y$ 有 $\langle r,Ay\rangle=0$。这等价于 $A^Tr=0$，即 $A^T(Ax_*-b)=0$。


## 题 14.01 实对称矩阵特征值为实 {#sol-14-01}

[返回对应试题](#prob-14-01)

**完整解答**

若 $Av=\lambda v$，$v\ne0$。则
$$
\lambda\langle v,v\rangle=\langle Av,v\rangle=\langle v,Av\rangle=\overline{\lambda}\langle v,v\rangle,
$$
其中用到 $A^*=A$。由于 $\langle v,v\rangle>0$，故 $\lambda=\overline\lambda$，即 $\lambda$ 实。


## 题 14.02 Rayleigh 商极值 {#sol-14-02}

[返回对应试题](#prob-14-02)

**完整解答**

由谱定理，$A=Q\Lambda Q^T$。令 $y=Q^Tx$，则
$$
\frac{x^TAx}{x^Tx}=\frac{\sum_i\lambda_i y_i^2}{\sum_i y_i^2},
$$
这是特征值的加权平均，因此位于最小与最大特征值之间。取对应特征向量时达到等号。


## 题 15.01 Sylvester 判据的二维情形 {#sol-15-01}

[返回对应试题](#prob-15-01)

**完整解答**

若 $A\succ0$，取 $(1,0)$ 得 $a>0$；行列式为两个正特征值乘积，故 $ac-b^2>0$。反之配方：
$$
ax^2+2bxy+cy^2=a\left(x+\frac ba y\right)^2+\frac{ac-b^2}{a}y^2.
$$
两个系数均正，因此对非零 $(x,y)$ 二次型严格为正。


## 题 15.02 二次型只依赖对称部分 {#sol-15-02}

[返回对应试题](#prob-15-02)

**完整解答**

标量 $x^TAx$ 等于其转置 $x^TA^Tx$。两式相加除以 $2$ 即得。等价地，反对称部分 $K=(A-A^T)/2$ 满足 $x^TKx=0$。


## 题 16.01 奇异值与算子范数 {#sol-16-01}

[返回对应试题](#prob-16-01)

**完整解答**

由诱导 $2$-范数的定义，
$$
\|A\|_2^2
=\max_{\|x\|_2=1}\|Ax\|_2^2
=\max_{\|x\|_2=1}x^*A^*Ax.
$$
矩阵 $A^*A$ 是 Hermitian 半正定矩阵。由 Rayleigh 商极值定理，右端最大值正是 $\lambda_{\max}(A^*A)$。两边取非负平方根即得。实数域中 $A^*=A^T$。

## 题 16.02 SVD 的几何含义 {#sol-16-02}

[返回对应试题](#prob-16-02)

**完整解答**

写 $x=Vy$。由于 $V$ 正交，$\|x\|_2\le1$ 等价于 $\|y\|_2\le1$。于是
$$
Ax=U\Sigma y.
$$
矩阵 $\Sigma$ 在右奇异向量坐标中把第 $i$ 个方向按因子 $\sigma_i$ 伸缩；若 $\sigma_i=0$，该方向被压缩到零。随后 $U$ 只作正交变换，不改变长度和正交性。

因此 $A(B^n)$ 是位于 $\operatorname{im}A$ 中的椭球（当 $A$ 满行秩且尺寸合适时为非退化椭球；秩亏时为较低维退化椭球），其非零半轴方向为左奇异向量 $u_i$，对应半轴长为 $\sigma_i$。

## 题 17.01 Jordan 块的幂 {#sol-17-01}

[返回对应试题](#prob-17-01)

**完整解答**

因为 $\lambda I$ 与 $N$ 交换，二项式定理给
$$
J^k=(\lambda I+N)^k
=\sum_{j=0}^{k}\binom{k}{j}\lambda^{k-j}N^j.
$$
当 $j\ge m$ 时 $N^j=0$，故只有
$j\le\min\{k,m-1\}$ 的项保留下来，于是
$$
J^k=\sum_{j=0}^{\min\{k,m-1\}}\binom{k}{j}\lambda^{k-j}N^j.
$$
这种写法同时覆盖 $\lambda=0$ 与 $k<m-1$，不会出现负指数。

## 题 17.02 不可对角化的二维矩阵 {#sol-17-02}

[返回对应试题](#prob-17-02)

**完整解答**

若可对角化且唯一特征值为 $\lambda$，对角矩阵只能是 $\lambda I$，与 $A\ne\lambda I$ 矛盾。令 $N=A-\lambda I$。其非零且特征值全为零，因此秩为 $1$、$N^2=0$。取 $v$ 使 $Nv\ne0$，令 $u=Nv$。则 $Nu=0$，且 $u,v$ 线性无关；在基 $(u,v)$ 下，$Au=\lambda u$，$Av=u+\lambda v$，得到所述 Jordan 块。


## 题 18.01 二次型矩阵的合同变换 {#sol-18-01}

[返回对应试题](#prob-18-01)

**完整解答**

直接代入：
$$
q(Py)=(Py)^TA(Py)=y^T(P^TAP)y.
$$
因此换基作用是合同变换，而非相似变换。


## 题 18.02 惯性指数的几何含义 {#sol-18-02}

[返回对应试题](#prob-18-02)

**完整解答**

二次型 $q(x)=x^TAx$ 在变量同构 $x=Py$ 下只是同一个函数用另一组坐标表示。最大正定子空间维数、最大负定子空间维数以及零空间维数都是坐标无关的。因此合同后的矩阵必须具有相同的正、负、零惯性指数；这就是 Sylvester 惯性定律。


## 题 19.01 谱半径不超过次乘范数 {#sol-19-01}

[返回对应试题](#prob-19-01)

**完整解答**

若 $Av=\lambda v$，$v\ne0$，则 $|\lambda|\|v\|=\|Av\|\le\|A\|\|v\|$，所以 $|\lambda|\le\|A\|$。对所有特征值取最大即得。


## 题 19.02 Neumann 级数 {#sol-19-02}

[返回对应试题](#prob-19-02)

**完整解答**

级数由 $\sum\|A\|^k$ 收敛而绝对收敛。部分和 $S_N=I+A+\cdots+A^N$ 满足
$$
(I-A)S_N=S_N(I-A)=I-A^{N+1}.
$$
因 $\|A^{N+1}\|\le\|A\|^{N+1}\to0$，取极限得两侧逆。


## 题 20.01 仿射独立判据 {#sol-20-01}

[返回对应试题](#prob-20-01)

**完整解答**

若存在 $\sum_{i=0}^k c_iP_i=0$ 且 $\sum c_i=0$，则用 $c_0=-\sum_{i=1}^kc_i$ 化为 $\sum_{i=1}^kc_i(P_i-P_0)=0$。因此不存在非平凡仿射关系恰好等价于这些差向量线性无关。


## 题 20.02 重心坐标唯一性 {#sol-20-02}

[返回对应试题](#prob-20-02)

**完整解答**

存在性是仿射包定义。若有两种表示，作差得到 $\sum(\lambda_i-\mu_i)P_i=0$ 且系数和为零。仿射独立迫使每个差系数为零，因此表示唯一。


## 题 21.01 直线与平面的交点分类 {#sol-21-01}

[返回对应试题](#prob-21-01)

**完整解答**

代入得
$$
n\cdot r_0+t(n\cdot v)=d.
$$
若 $n\cdot v\ne0$，唯一交点参数 $t=(d-n\cdot r_0)/(n\cdot v)$。若 $n\cdot v=0$，直线平行于平面；此时若 $n\cdot r_0=d$，整条直线在平面内，交点无穷多，否则无交点。


## 题 21.02 两平面的交线方向 {#sol-21-02}

[返回对应试题](#prob-21-02)

**完整解答**

交线方向 $v$ 同时位于两个平面内，因此 $v\perp n_1$ 且 $v\perp n_2$。在三维中同时垂直于两个不平行向量的方向是一维的，正由 $n_1\times n_2$ 张成。


## 题 22.01 点到平面距离 {#sol-22-01}

[返回对应试题](#prob-22-01)

**完整解答**

取平面上一点 $x_1$。任意 $x_0-x_1$ 在单位法向 $\hat n=n/\|n\|$ 上的投影长度为
$$
|\hat n\cdot(x_0-x_1)|=\frac{|n\cdot x_0-d|}{\|n\|}.
$$
该投影正是垂直距离；沿法向作垂足可达到此长度，因此是最短距离。


## 题 22.02 两异面直线距离 {#sol-22-02}

[返回对应试题](#prob-22-02)

**完整解答**

任取两线上点的差为 $(q-p)+tv-su$。其在公共法向 $u\times v$ 上的投影不受 $s,t$ 影响，因为 $u,v$ 与该法向正交。因此所有连接向量在公共法向上的分量相同，长度如公式。选择 $s,t$ 使连接向量同时垂直 $u,v$，即可达到该投影长度，故这是最短距离。


## 题 23.01 椭圆切线方程 {#sol-23-01}

[返回对应试题](#prob-23-01)

**完整解答**

令 $F(x,y)=x^2/a^2+y^2/b^2-1$。梯度在点 $(x_0,y_0)$ 为 $(2x_0/a^2,2y_0/b^2)$，它是法向。切线满足
$$
\frac{x_0}{a^2}(x-x_0)+\frac{y_0}{b^2}(y-y_0)=0.
$$
利用点在椭圆上即化为所给公式。


## 题 23.02 双曲线渐近线 {#sol-23-02}

[返回对应试题](#prob-23-02)

**完整解答**

由方程
$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1
$$
可写成
$$
y=\pm\frac ba\sqrt{x^2-a^2},
\qquad |x|\ge a.
$$
先看 $x\to+\infty$。利用
$$
\sqrt{x^2-a^2}-x
=-\frac{a^2}{\sqrt{x^2-a^2}+x}\to0,
$$
得到上支满足
$$
y-\frac ba x\to0,
$$
下支满足
$$
y+\frac ba x\to0.
$$
再看 $x\to-\infty$。此时
$$
\sqrt{x^2-a^2}+x
=-\frac{a^2}{\sqrt{x^2-a^2}-x}\to0,
$$
于是上支满足
$$
y+\frac ba x\to0,
$$
下支满足
$$
y-\frac ba x\to0.
$$
因此双曲线四个无穷远分支分别逼近两条直线
$$
\boxed{y=\pm\frac ba x}.
$$

## 题 24.01 旋转消去交叉项 {#sol-24-01}

[返回对应试题](#prob-24-01)

**完整解答**

其矩阵为实对称矩阵
$$
Q=\begin{pmatrix}A&B/2\\B/2&C\end{pmatrix}.
$$
由实对称谱定理，存在正交矩阵 $R$ 使 $R^TQR$ 对角。坐标旋转 $x=Ry$ 后二次项变为 $y^T(R^TQR)y$，因此交叉项消失。


## 题 24.02 判别式与二次部分类型 {#sol-24-02}

[返回对应试题](#prob-24-02)

**完整解答**

有 $\det Q=AC-B^2/4=(4AC-B^2)/4$。二维实对称矩阵：若 $\det Q<0$，两个特征值异号，对应双曲型；若 $\det Q>0$，两个特征值同号，对应椭圆型二次部分；若 $\det Q=0$，至少一个特征值为零，对应抛物型/退化二次部分。因此 $B^2-4AC$ 的正、负、零恰对应上述三种情况。


## 题 25.01 球面与平面的截圆 {#sol-25-01}

[返回对应试题](#prob-25-01)

**完整解答**

设 $p$ 为球心 $c$ 到平面的垂足。对平面上任意点 $x$，三角形 $cpx$ 在 $p$ 处直角，因此
$$
\|x-c\|^2=\|x-p\|^2+\|p-c\|^2=\|x-p\|^2+d^2.
$$
球面条件等价于 $\|x-p\|^2=R^2-d^2$，即平面内以 $p$ 为圆心的圆。


## 题 25.02 椭球主轴长度 {#sol-25-02}

[返回对应试题](#prob-25-02)

**完整解答**

由谱定理 $A=Q\Lambda Q^T$。令 $y=Q^Tx$，正交变换保持欧氏距离，方程化为
$$
\sum_i\lambda_i y_i^2=1,
$$
即 $\sum_i y_i^2/(1/\lambda_i)=1$。故主轴在特征向量方向，半轴长度为 $1/\sqrt{\lambda_i}$。


## 题 26.01 仿射变换保持分点比 {#sol-26-01}

[返回对应试题](#prob-26-01)

**完整解答**

直接计算：
$$
T((1-t)P+tQ)=A[(1-t)P+tQ]+b=(1-t)(AP+b)+t(AQ+b).
$$
因此仿射变换保持线段内外分点的参数 $t$。


## 题 26.02 面积缩放因子 {#sol-26-02}

[返回对应试题](#prob-26-02)

**完整解答**

平行四边形由边向量 $u,v$ 张成，面积为 $|\det(u,v)|$。变换后边为 $Au,Av$，面积
$$
|\det(Au,Av)|=|\det A|\,|\det(u,v)|.
$$
一般可测图形可由逼近/积分得到同一缩放因子。


## 题 27.01 主轴方向是极值方向 {#sol-27-01}

[返回对应试题](#prob-27-01)

**完整解答**

在约束 $x^TAx=1$ 下极值 $\|x\|^2$。等价地对单位向量 $u=x/\|x\|$，由 $x=ru$ 有 $r^2u^TAu=1$，故 $r=1/\sqrt{u^TAu}$。Rayleigh 商 $u^TAu$ 的极值在特征向量处取得，因此半径极值方向正是特征向量方向。


## 题 27.02 二次曲线主轴与特征向量 {#sol-27-02}

[返回对应试题](#prob-27-02)

**完整解答**

平移到中心后只剩二次型。取正交矩阵 $R$ 由 $Q$ 的单位特征向量组成，则 $R^TQR=\Lambda$。在新坐标 $y=R^T(x-c)$ 下曲线无交叉项，坐标轴正是特征向量方向，因此它们就是主轴。


## 题 28.01 四面体体积公式 {#sol-28-01}

[返回对应试题](#prob-28-01)

**完整解答**

三向量 $u=B-A,v=C-A,w=D-A$ 张成的平行六面体有向体积为 $\det(u,v,w)$ 的绝对值。该平行六面体可分成 $6$ 个与四面体 $ABCD$ 等体积的四面体（也可由底面积乘高比较），因此四面体体积为其六分之一。


## 题 28.02 重心坐标与相对内部点 {#sol-28-02}

[返回对应试题](#prob-28-02)

**完整解答**

令
$$
\Delta_0
=\{(\alpha,\beta,\gamma):
\alpha,\beta,\gamma\ge0,\ 
\alpha+\beta+\gamma=1\}.
$$
映射
$$
T(\alpha,\beta,\gamma)
=\alpha A+\beta B+\gamma C
$$
在仿射平面 $\alpha+\beta+\gamma=1$ 上是到三角形 $ABC$ 的仿射同构，因为 $A,B,C$ 仿射独立。

$\Delta_0$ 的相对内部恰为
$$
\alpha>0,\qquad\beta>0,\qquad\gamma>0,
$$
而其相对边界由至少一个坐标等于 $0$ 构成。仿射同构保持相对内部与相对边界，因此结论成立。

## 题 29.01 二次曲线切线的矩阵公式 {#sol-29-01}

[返回对应试题](#prob-29-01)

**完整解答**

梯度为 $\nabla F(x)=2(Qx+b)$。光滑水平集 $F=0$ 在 $x_0$ 的切线正交于梯度，因此切线方程是 $\nabla F(x_0)^T(x-x_0)=0$。除以 $2$ 即得。


## 题 29.02 矩阵法求圆锥曲线中心 {#sol-29-02}

[返回对应试题](#prob-29-02)

**完整解答**

作平移 $x=x_c+y$。一次项系数为 $2(Qx_c+b)^Ty$。要使平移后方程关于 $y$ 只含偶次项，必须且只需 $Qx_c+b=0$。因 $Q$ 可逆，唯一解为 $x_c=-Q^{-1}b$。


## 题 30.01 综合：投影矩阵与距离 {#sol-30-01}

[返回对应试题](#prob-30-01)

**完整解答**

先算
$$
P^2=A(A^TA)^{-1}A^TA(A^TA)^{-1}A^T=P,
$$
且 $P^T=P$。因此 $P$ 是正交投影；其像显然包含于列空间，并且对任意 $Ay$ 有 $P(Ay)=Ay$，故像恰为列空间。于是 $Pb$ 是最近点，距离为
$$
\|b-Pb\|_2=\|(I-P)b\|_2.
$$


## 题 30.02 综合：从二次型到几何分类 {#sol-30-02}

[返回对应试题](#prob-30-02)

**完整解答**

写成
$$
x^TQx+2g^Tx+c=0,
\qquad
Q=\begin{pmatrix}3&2\\2&3\end{pmatrix},
\quad g=\binom{-5}{1},\quad c=-1.
$$
矩阵 $Q$ 的特征值为 $5,1$，相应单位特征向量可取
$$
u_1=\frac1{\sqrt2}(1,1)^T,
\qquad
u_2=\frac1{\sqrt2}(1,-1)^T.
$$
所以主轴方向分别沿 $y=x$ 与 $y=-x$。

中心满足 $Qx_c+g=0$。由于
$$
Q^{-1}=\frac15\begin{pmatrix}3&-2\\-2&3\end{pmatrix},
$$
得到
$$
x_c=-Q^{-1}g=\binom{17/5}{-13/5}.
$$
令 $x=x_c+u_1\xi+u_2\eta$。完成平方公式给
$$
5\xi^2+\eta^2
=g^TQ^{-1}g-c
=\frac{103}{5}.
$$
因此标准形为
$$
\frac{\xi^2}{103/25}+\frac{\eta^2}{103/5}=1.
$$
故该曲线是一条非退化椭圆，中心为 $(17/5,-13/5)$，两条主轴沿 $y=x$ 与 $y=-x$。

# 进阶训练第二辑完整解答

## 题 1.03 非齐次方程组与左零空间 {#sol-1-03}

[返回对应试题](#prob-1-03)

**完整解答**

若 $Ax=b$ 可解，则 $y^Tb=y^TAx=(A^Ty)^Tx=0$。反之，条件说明 $b\perp\ker A^T$。有限维基本子空间定理给 $(\ker A^T)^\perp=\operatorname{im}A$，故 $b\in\operatorname{im}A$，从而方程可解。

## 题 2.03 秩的差估计 {#sol-2-03}

[返回对应试题](#prob-2-03)

**完整解答**

由 $A=B+(A-B)$ 及秩的次可加性，$\operatorname{rank}A\le\operatorname{rank}B+\operatorname{rank}(A-B)$。交换 $A,B$ 再得反向不等式，合并即得。

## 题 3.03 矩阵行列式引理 {#sol-3-03}

[返回对应试题](#prob-3-03)

**完整解答**

写 $A+uv^T=A(I+A^{-1}uv^T)$。令 $a=A^{-1}u$。秩一矩阵 $ab^T$ 除可能在 $a$ 方向产生一个非零特征值外，其余特征值均为 $0$；其迹为 $b^Ta$，故 $I+ab^T$ 的行列式为 $1+b^Ta$。因此得到公式。

## 题 4.03 商空间维数公式 {#sol-4-03}

[返回对应试题](#prob-4-03)

**完整解答**

取 $U$ 的基 $u_1,\dots,u_r$，扩充为 $V$ 的基 $u_1,\dots,u_r,v_1,\dots,v_s$。则 $v_1+U,\dots,v_s+U$ 构成 $V/U$ 的基，故 $\dim(V/U)=s=\dim V-\dim U$。

## 题 5.03 核的递增链与像的递减链 {#sol-5-03}

[返回对应试题](#prob-5-03)

**完整解答**

两个包含由 $T^{k+1}=T\circ T^k$ 直接得到。于是 $\dim\ker T^k$ 是不减且有上界的整数序列，$\dim\operatorname{im}T^k$ 是不增非负整数序列，故二者最终常值；配合包含关系即得子空间本身最终稳定。

## 题 6.03 Frobenius 秩不等式 {#sol-6-03}

[返回对应试题](#prob-6-03)

**完整解答**

在 $\operatorname{im}B$ 上限制 $A$。有 $\operatorname{rank}(AB)=\operatorname{rank}B-\dim(\ker A\cap\operatorname{im}B)$。又 $\operatorname{im}(BC)\subseteq\operatorname{im}B$，故 $\ker A\cap\operatorname{im}(BC)$ 的维数不超过上述核维数。对 $A|_{\operatorname{im}(BC)}$ 用秩-零度定理即得结论。

## 题 7.03 坐标变换与矩阵表示 {#sol-7-03}

[返回对应试题](#prob-7-03)

**完整解答**

由 $[Tx]_{\mathcal B}=A[x]_{\mathcal B}=AP[x]_{\mathcal C}$，另一方面 $[Tx]_{\mathcal B}=P[Tx]_{\mathcal C}$，故 $[Tx]_{\mathcal C}=P^{-1}AP[x]_{\mathcal C}$。对所有 $x$ 成立即得矩阵公式。

## 题 8.03 两个可交换投影的乘积 {#sol-8-03}

[返回对应试题](#prob-8-03)

**完整解答**

$(PQ)^2=PQPQ=P^2Q^2=PQ$。若 $y=PQx$，则 $Py=Qy=y$，故 $y$ 在两像的交中。反之若 $Py=Qy=y$，则 $PQy=y$，所以 $y$ 在 $PQ$ 的像中。

## 题 9.03 多项式谱映射的初等形式 {#sol-9-03}

[返回对应试题](#prob-9-03)

**完整解答**

由归纳 $A^kv=\lambda^kv$。若 $p(t)=\sum_{k=0}^m a_kt^k$，则 $p(A)v=\sum a_kA^kv=\sum a_k\lambda^kv=p(\lambda)v$。故 $p(\lambda)$ 是 $p(A)$ 的特征值。

## 题 10.03 互异特征值保证可对角化 {#sol-10-03}

[返回对应试题](#prob-10-03)

**完整解答**

不同特征值对应的特征向量线性无关。分别选取非零特征向量 $v_1,\dots,v_n$，它们构成空间的一组基；在该基下矩阵即为 $\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

## 题 11.03 二阶矩阵幂的递推 {#sol-11-03}

[返回对应试题](#prob-11-03)

**完整解答**

Cayley--Hamilton 定理给 $A^2-\tau A+\delta I=0$。右乘 $A^k$ 后即得 $A^{k+2}-\tau A^{k+1}+\delta A^k=0$。

## 题 12.03 Bessel 不等式 {#sol-12-03}

[返回对应试题](#prob-12-03)

**完整解答**

令 $p=\sum_j\langle x,e_j\rangle e_j$。则 $x-p\perp p$，故 $\|x\|^2=\|p\|^2+\|x-p\|^2\ge\|p\|^2$。正交规范性给 $\|p\|^2=\sum_j|\langle x,e_j\rangle|^2$。

## 题 13.03 满列秩矩阵的投影公式 {#sol-13-03}

[返回对应试题](#prob-13-03)

**完整解答**

满列秩使 $A^TA$ 正定可逆。$Pb\in\operatorname{col}A$，且 $A^T(b-Pb)=A^Tb-A^TA(A^TA)^{-1}A^Tb=0$，所以残差与列空间正交，故 $Pb$ 恰为正交投影。

## 题 14.03 对称矩阵不同特征空间正交 {#sol-14-03}

[返回对应试题](#prob-14-03)

**完整解答**

对称性给 $\lambda\langle u,v\rangle=\langle Au,v\rangle=\langle u,Av\rangle=\mu\langle u,v\rangle$。故 $(\lambda-\mu)\langle u,v\rangle=0$，从而 $u\perp v$。

## 题 15.03 Schur 补正定判据 {#sol-15-03}

[返回对应试题](#prob-15-03)

**完整解答**

配方得 $\binom xy^TM\binom xy=(x+A^{-1}By)^TA(x+A^{-1}By)+y^T(C-B^TA^{-1}B)y$。由此充分性立即成立；必要性取 $x=-A^{-1}By$，对任意 $y\ne0$ 即得 Schur 补严格正。

## 题 16.03 伪逆给出最小范数解 {#sol-16-03}

[返回对应试题](#prob-16-03)

**完整解答**

SVD 表明 $x_*=A^+b\in(\ker A)^\perp$ 且 $Ax_*=b$。任意解写成 $x=x_*+z$，其中 $z\in\ker A$。两部分正交，因此 $\|x\|^2=\|x_*\|^2+\|z\|^2\ge\|x_*\|^2$，等号仅当 $z=0$。

## 题 17.03 Jordan 块的指数 {#sol-17-03}

[返回对应试题](#prob-17-03)

**完整解答**

$\lambda I$ 与 $N$ 可交换，所以 $e^{tJ}=e^{\lambda t}e^{tN}$。又 $N^m=0$，故 $e^{tN}$ 的幂级数从第 $m$ 项起全为零，得到所示有限和。

## 题 18.03 斜对称矩阵的秩为偶数 {#sol-18-03}

[返回对应试题](#prob-18-03)

**完整解答**

若 $A=0$，秩为 $0$。设 $A\ne0$。矩阵
$$
-A^2=A^TA
$$
是实对称半正定且非零，因此存在单位向量 $u$ 与 $\alpha>0$ 使
$$
-A^2u=\alpha^2u.
$$
令 $v=Au/\alpha$。则 $\|v\|=1$，且由 $A^T=-A$ 有 $u^Tv=0$。此外
$$
Au=\alpha v,\qquad Av=-\alpha u.
$$
故二维空间 $E=\operatorname{span}\{u,v\}$ 在 $A$ 下不变，且 $A|_E$ 的秩为 $2$。对 $w\in E^\perp$ 及 $z\in E$，
$$
\langle Aw,z\rangle=-\langle w,Az\rangle=0,
$$
所以 $E^\perp$ 也在 $A$ 下不变。于是
$$
\operatorname{rank}A=2+\operatorname{rank}(A|_{E^\perp}).
$$
在 $E^\perp$ 上重复这一过程，最终得到秩是若干个 $2$ 的和，因此必为偶数。

## 题 19.03 矩阵幂的范数衰减 {#sol-19-03}

[返回对应试题](#prob-19-03)

**完整解答**

次乘性归纳给 $\|A^k\|\le\|A\|^k$。右侧是公比小于 $1$ 的几何数列，故趋于 $0$，从而 $A^k$ 在该范数下趋于零。

## 题 20.03 仿射组合的保持性 {#sol-20-03}

[返回对应试题](#prob-20-03)

**完整解答**

直接计算 $F(\sum_i\alpha_ix_i)=A\sum_i\alpha_ix_i+b=\sum_i\alpha_iAx_i+(\sum_i\alpha_i)b=\sum_i\alpha_i(Ax_i+b)$。条件 $\sum_i\alpha_i=1$ 正是平移项能够保持的关键。

## 题 21.03 两直线共面判据 {#sol-21-03}

[返回对应试题](#prob-21-03)

**完整解答**

若 $u\times v\ne0$，共面等价于 $r_2-r_1\in\operatorname{span}\{u,v\}$，这恰等价于三个向量的混合积为零。若 $u\times v=0$，两直线平行，混合积恒为零，而两条平行直线总共面。

## 题 22.03 点到直线距离的叉积公式 {#sol-22-03}

[返回对应试题](#prob-22-03)

**完整解答**

令 $w=p-r_0$。由 $w,v$ 张成的平行四边形面积既为 $\|w\times v\|$，又为底 $\|v\|$ 乘以对应高，即点到直线的距离。因此除以 $\|v\|$ 即得。

## 题 23.03 椭圆焦点距离和 {#sol-23-03}

[返回对应试题](#prob-23-03)

**完整解答**

参数化 $P=(a\cos\theta,b\sin\theta)$。计算得 $PF_1^2=(a-c\cos\theta)^2$，$PF_2^2=(a+c\cos\theta)^2$。两因子均非负，故 $PF_1+PF_2=2a$。

## 题 24.03 中心二次曲线的中心公式 {#sol-24-03}

[返回对应试题](#prob-24-03)

**完整解答**

令 $x=x_0+y$。展开后关于 $y$ 的一次项为 $2(Qx_0+g)^Ty$。它恒为零当且仅当 $Qx_0+g=0$。因 $Q$ 可逆，唯一解为 $x_0=-Q^{-1}g$；此时平移后方程只含二次项与常数项。

## 题 25.03 椭球切平面 {#sol-25-03}

[返回对应试题](#prob-25-03)

**完整解答**

令 $F=x^2/a^2+y^2/b^2+z^2/c^2-1$。梯度在给定点为 $2(x_0/a^2,y_0/b^2,z_0/c^2)$，故切平面由梯度作法向。展开并利用点本身满足椭球方程，即得到所给式。

## 题 26.03 仿射变换保持平行性 {#sol-26-03}

[返回对应试题](#prob-26-03)

**完整解答**

若两直线方向向量满足 $v_2=\lambda v_1$，变换后方向为 $Av_2=\lambda Av_1$。因 $A$ 可逆，$Av_1\ne0$，故像直线仍平行。对逆变换重复论证可知这是双向保持。

## 题 27.03 椭球半轴与特征值 {#sol-27-03}

[返回对应试题](#prob-27-03)

**完整解答**

谱定理给 $Q=U\Lambda U^T$。令 $y=U^Tx$，方程化为 $\sum_i\lambda_i y_i^2=1$。因此主轴就是 $U$ 的列向量，即特征向量，沿第 $i$ 个主轴的截距满足 $\lambda_i y_i^2=1$，长度为 $1/\sqrt{\lambda_i}$。

## 题 28.03 n维单纯形体积公式 {#sol-28-03}

[返回对应试题](#prob-28-03)

**完整解答**

平移令 $p_0=0$ 不改变体积。由边向量张成的平行多面体体积为行列式绝对值，而标准平行多面体可分成 $n!$ 个等体积单纯形；等价地标准单纯形体积为 $1/n!$。线性变换按行列式绝对值缩放体积，故公式成立。

## 题 29.03 圆锥曲线的极线与切线 {#sol-29-03}

[返回对应试题](#prob-29-03)

**完整解答**

令 $F(x)=x^TQx-1$，则 $\nabla F(p)=2Qp$。切线满足 $(Qp)^T(x-p)=0$，即 $p^TQx=p^TQp=1$，其中最后一步用了 $p$ 位于曲线上。

## 题 30.03 综合：正交投影与仿射最短距离 {#sol-30-03}

[返回对应试题](#prob-30-03)

**完整解答**

令 $c=b-x_0$。到 $M$ 的距离问题等价于把 $c$ 正交投影到 $\operatorname{col}A$。投影矩阵为 $P=A(A^TA)^{-1}A^T$，所以最近点为 $x_0+Pc$。残差 $c-Pc$ 与列空间正交，勾股恒等式保证该点唯一最优。


# 进阶训练第三辑完整解答

## 题 1.04 有限维 Fredholm 相容条件 {#sol-1-04}

[返回对应试题](#prob-1-04)

**完整解答**

若 $y\in\ker A^*$，则对任意 $x$ 有 $\langle Ax,y\rangle=\langle x,A^*y\rangle=0$，故 $\operatorname{im}A\subseteq(\ker A^*)^\perp$。另一方面
$$
\dim(\ker A^*)^\perp=m-\dim\ker A^*=\operatorname{rank}A^*=\operatorname{rank}A,
$$
两边维数相同，故相等。因此
$$
Ax=b\text{ 可解}\iff b\in\operatorname{im}A\iff b\perp\ker A^*.
$$

## 题 1.05 矩阵方程 AX=B 的相容性 {#sol-1-05}

[返回对应试题](#prob-1-05)

**完整解答**

$AX=B$ 可解等价于 $B$ 的每一列都属于 $\operatorname{im}A=(\ker A^*)^\perp$。这又等价于对每个 $y\in\ker A^*$ 与每一列 $b_j$ 都有 $\langle b_j,y\rangle=0$，即 $B^*y=0$。所以条件恰为 $\ker A^*\subseteq\ker B^*$。

## 题 2.04 块三角矩阵的秩下界 {#sol-2-04}

[返回对应试题](#prob-2-04)

**完整解答**

从 $A$ 的列中选取 $r=\operatorname{rank}A$ 个线性无关列，它们对应于 $M$ 的前一组列，形如
$$
\binom{a_j}{0}.
$$
再从 $C$ 的列中选取 $s=\operatorname{rank}C$ 个线性无关列，并取 $M$ 中与之对应的后一组列，形如
$$
\binom{b_j}{c_j}.
$$
若这些共 $r+s$ 列存在零线性组合，观察下半块可知后一组系数满足 $\sum\beta_jc_j=0$。由于所选 $c_j$ 线性无关，所有 $\beta_j=0$；再看上半块，所选 $a_j$ 线性无关，故前一组系数也全为零。因此这 $r+s$ 列线性无关，从而
$$
\operatorname{rank}M\ge r+s.
$$

## 题 2.05 I-AB 与 I-BA 的秩关系 {#sol-2-05}

[返回对应试题](#prob-2-05)

**完整解答**

若 $x\in\ker(I_m-AB)$，则 $ABx=x$，故 $Bx=0$ 会推出 $x=0$；并且
$$
(I_n-BA)Bx=B(I_m-AB)x=0.
$$
所以 $B$ 把 $\ker(I_m-AB)$ 映入 $\ker(I_n-BA)$。

反过来，若 $y\in\ker(I_n-BA)$，则
$$
(I_m-AB)Ay=A(I_n-BA)y=0,
$$
所以 $A$ 把第二个核映入第一个核。更重要的是，对上述两个核分别有
$$
A(Bx)=ABx=x,
\qquad
B(Ay)=BAy=y.
$$
因此这两个限制映射互为逆同构，两个核维数相同，记为 $d$。由秩-零度定理
$$
\operatorname{rank}(I_m-AB)=m-d,
\qquad
\operatorname{rank}(I_n-BA)=n-d,
$$
相减即得
$$
\operatorname{rank}(I_m-AB)-\operatorname{rank}(I_n-BA)=m-n.
$$

## 题 3.04 Cauchy--Binet 公式 {#sol-3-04}

[返回对应试题](#prob-3-04)

**完整解答**

把 $AB$ 的第 $j$ 列写成 $\sum_{k=1}^n b_{kj}a_k$，其中 $a_k$ 是 $A$ 的第 $k$ 列。行列式对各列多线性，故展开为所有指标 $k_1,\dots,k_m$ 的和。若有两个指标相同，则对应行列式有两列成比例而为零；剩余项按无重复指标集合 $S$ 分组。对固定 $S$，对其所有排列求和恰好得到 $\det A_{[:,S]}\det B_{[S,:]}$。对所有 $S$ 求和即得。

## 题 3.05 Sylvester 行列式恒等式 {#sol-3-05}

[返回对应试题](#prob-3-05)

**完整解答**

考虑分块矩阵
$$
M=\begin{pmatrix}I_m&A\\-B&I_n\end{pmatrix}.
$$
以左上块 $I_m$ 作 Schur 消元得 $\det M=\det(I_n+BA)$；以右下块 $I_n$ 作 Schur 消元又得 $\det M=\det(I_m+AB)$。两式相等即得。

## 题 4.04 子空间交的维数下界 {#sol-4-04}

[返回对应试题](#prob-4-04)

**完整解答**

由维数公式
$$
\dim(U\cap V)=\dim U+\dim V-\dim(U+V).
$$
而 $\dim(U+V)\le n$，故得到下界。等号当且仅当 $\dim(U+V)=n$，即 $U+V=X$。

## 题 4.05 第三同构定理 {#sol-4-05}

[返回对应试题](#prob-4-05)

**完整解答**

定义
$$
\Phi:V/U\to V/W,\qquad v+U\mapsto v+W.
$$
因 $U\subseteq W$，映射良定义且满射；其核恰为 $W/U$。对 $\Phi$ 应用第一同构定理，即得
$$
(V/U)/(W/U)\cong V/W.
$$

## 题 5.04 平方为零算子的秩界 {#sol-5-04}

[返回对应试题](#prob-5-04)

**完整解答**

$T^2=0$ 意味着 $\operatorname{im}T\subseteq\ker T$。因此
$$
\operatorname{rank}T=\dim\operatorname{im}T\le\dim\ker T=n-\operatorname{rank}T.
$$
移项即得 $2\operatorname{rank}T\le n$。

## 题 5.05 Fitting 分解的有限维原型 {#sol-5-05}

[返回对应试题](#prob-5-05)

**完整解答**

由核相等可归纳得 $\ker T^k=\ker T^{k+j}$ 对所有 $j\ge0$ 成立。若 $x\in\ker T^k\cap\operatorname{im}T^k$，写 $x=T^ky$，且 $T^kx=0$，于是 $T^{2k}y=0$。核稳定给 $y\in\ker T^k$，故 $x=T^ky=0$，所以交为零。又
$$
\dim\ker T^k+\dim\operatorname{im}T^k=\dim V,
$$
因此直和等于全空间。

## 题 6.04 平方矩阵的秩下界 {#sol-6-04}

[返回对应试题](#prob-6-04)

**完整解答**

对 $A\cdot A$ 使用 Sylvester 不等式：
$$
\operatorname{rank}(A^2)\ge\operatorname{rank}A+\operatorname{rank}A-n.
$$
即得到所需结论。

## 题 6.05 Schur 补的秩公式 {#sol-6-05}

[返回对应试题](#prob-6-05)

**完整解答**

对分块矩阵左右乘可逆块初等矩阵：
$$
\begin{pmatrix}I&0\\-CA^{-1}&I\end{pmatrix}
\begin{pmatrix}A&B\\C&D\end{pmatrix}
\begin{pmatrix}I&-A^{-1}B\\0&I\end{pmatrix}
=
\begin{pmatrix}A&0\\0&D-CA^{-1}B\end{pmatrix}.
$$
左右乘可逆矩阵不改变秩，而块对角矩阵的秩是两块秩之和。

## 题 7.04 对偶基的过渡矩阵 {#sol-7-04}

[返回对应试题](#prob-7-04)

**完整解答**

把基向量写成列组。题设等价于
$$
c_j=\sum_{k=1}^n b_k p_{kj}.
$$
设新对偶基用旧对偶基展开为
$$
c^i=\sum_{\ell=1}^n q_{\ell i}b^\ell,
$$
并把系数组成矩阵 $Q=(q_{\ell i})$。由对偶基条件 $c^i(c_j)=\delta_{ij}$，
$$
\delta_{ij}
=\sum_{\ell,k}q_{\ell i}p_{kj}b^\ell(b_k)
=\sum_k q_{ki}p_{kj}.
$$
矩阵形式即
$$
Q^TP=I,
$$
所以
$$
Q=P^{-T}.
$$
因此代数对偶基的过渡矩阵是 $P^{-T}$，这一事实与底域是实数还是复数无关，因为代数对偶泛函按线性而非共轭线性定义。

若在复内积空间中把同一个线性泛函写成 $\varphi(x)=a^*x$，并有坐标关系 $x_{old}=Px_{new}$，则
$$
\varphi(x)=a_{old}^*Px_{new}=(P^*a_{old})^*x_{new},
$$
故代表列向量满足 $a_{new}=P^*a_{old}$。这是 Riesz/内积表示下的坐标规则，不应与代数对偶基的 $P^{-T}$ 混淆。


## 题 7.05 双线性型矩阵的换基公式 {#sol-7-05}

[返回对应试题](#prob-7-05)

**完整解答**

在旧基下 $B(x,y)=[x]_{\mathcal B}^TG[y]_{\mathcal B}$。代入 $[x]_{\mathcal B}=P[x]_{\mathcal C}$ 与同样的 $y$ 表达式，得
$$
B(x,y)=[x]_{\mathcal C}^T(P^TGP)[y]_{\mathcal C}.
$$
由矩阵表示唯一性即得。

## 题 8.04 两个可交换投影的并投影 {#sol-8-04}

[返回对应试题](#prob-8-04)

**完整解答**

利用可交换性直接展开可得 $R^2=R$。又 $RP=P$、$RQ=Q$，所以两像之和包含于 $\operatorname{im}R$；反之 $Rx=Px+Qx-PQx$ 显然属于两像之和，故像相等。若 $x\in\ker P\cap\ker Q$ 则 $Rx=0$。反之 $Rx=0$，左乘 $P$ 得 $Px=0$，左乘 $Q$ 得 $Qx=0$，所以核为交。

## 题 8.05 投影与对合的一一对应 {#sol-8-05}

[返回对应试题](#prob-8-05)

**完整解答**

若 $P^2=P$，则
$$
(2P-I)^2=4P^2-4P+I=I.
$$
反之若 $J^2=I$，令 $P=(I+J)/2$，则
$$
P^2=\frac{I+2J+J^2}{4}=\frac{I+J}{2}=P.
$$
因此二者互相对应。

## 题 9.04 AB 与 BA 的非零谱 {#sol-9-04}

[返回对应试题](#prob-9-04)

**完整解答**

Sylvester 行列式恒等式给
$$
\det(I_m-tAB)=\det(I_n-tBA).
$$
两边都是 $t$ 的多项式。若 $\lambda\ne0$，令 $t=1/\lambda$，则零点的重数正好对应 $\lambda$ 作为 $AB$ 或 $BA$ 特征值的代数重数。故所有非零谱及其代数重数一致；尺寸差只可能反映在额外的零特征值上。

## 题 9.05 迹的幂和公式 {#sol-9-05}

[返回对应试题](#prob-9-05)

**完整解答**

在复数域上可将 $A$ 相似化为上三角矩阵 $T$，其对角元就是 $\lambda_1,\dots,\lambda_n$。于是 $T^k$ 仍上三角且对角元为 $\lambda_j^k$。迹在相似变换下不变，故
$$
\operatorname{tr}(A^k)=\operatorname{tr}(T^k)=\sum_j\lambda_j^k.
$$

## 题 10.04 可交换可对角化算子的同时对角化 {#sol-10-04}

[返回对应试题](#prob-10-04)

**完整解答**

将空间分解为 $A$ 的特征空间直和 $V=\bigoplus_\lambda E_\lambda(A)$。由 $AB=BA$，若 $x\in E_\lambda(A)$，则
$$
A(Bx)=B(Ax)=\lambda Bx,
$$
故每个 $E_\lambda(A)$ 都在 $B$ 下不变。$B$ 的最小多项式无重根，所以其在任一不变子空间上的限制的最小多项式仍无重根，因而限制可对角化。分别在每个 $E_\lambda(A)$ 中选取 $B$ 的特征向量基，合并后即为共同特征向量基。

## 题 10.05 有限阶矩阵必可对角化 {#sol-10-05}

[返回对应试题](#prob-10-05)

**完整解答**

$A$ 的最小多项式 $\mu_A(x)$ 整除 $x^m-1$。在特征零域上，$x^m-1$ 与其导数 $mx^{m-1}$ 互素，因此 $x^m-1$ 没有重根。于是 $\mu_A$ 也无重根，故 $A$ 可对角化。若 $Av=\lambda v$，则 $v=A^mv=\lambda^mv$，故 $\lambda^m=1$。

## 题 11.04 Fibonacci 矩阵幂 {#sol-11-04}

[返回对应试题](#prob-11-04)

**完整解答**

$n=1$ 时成立。若对 $n$ 成立，则右乘 $M$ 得
$$
M^{n+1}=\begin{pmatrix}F_{n+1}+F_n&F_{n+1}\\F_n+F_{n-1}&F_n\end{pmatrix}
=\begin{pmatrix}F_{n+2}&F_{n+1}\\F_{n+1}&F_n\end{pmatrix}.
$$
归纳完成。该公式也可由 $M$ 的特征多项式 $x^2-x-1$ 与 Cayley--Hamilton 得到。

## 题 11.05 互异谱下的谱投影多项式 {#sol-11-05}

[返回对应试题](#prob-11-05)

**完整解答**

对任意 $A$ 的特征向量 $v$，若 $Av=\lambda_kv$，则
$$
P_jv=\prod_{i\ne j}\frac{\lambda_k-\lambda_i}{\lambda_j-\lambda_i}v
=\begin{cases}v,&k=j,\\0,&k\ne j.\end{cases}
$$
由于共同特征向量构成一组基，$P_j$ 在该基上恰是只有第 $j$ 个谱块为 $1$ 的对角投影。因此所有结论逐基向量成立，从而对全空间成立。

## 题 12.04 平行四边形恒等式与极化 {#sol-12-04}

[返回对应试题](#prob-12-04)

**完整解答**

分别展开：
$$
\|x\pm y\|^2=\|x\|^2+\|y\|^2\pm2\langle x,y\rangle.
$$
两式相加得到平行四边形恒等式，相减得到极化公式。

## 题 12.05 Gram 行列式与线性无关 {#sol-12-05}

[返回对应试题](#prob-12-05)

**完整解答**

取矩阵 $V=[v_1\ \cdots\ v_k]$，则 $G=V^TV\succeq0$，故全部特征值非负，从而 $\det G\ge0$。并且
$$
\ker(V^TV)=\ker V,
$$
所以 $G$ 奇异当且仅当 $v_1,\dots,v_k$ 线性相关。

若这些向量线性相关，则它们张成的 $k$ 维平行多面体是退化的，$k$ 维体积为 $0$，同时 $\det G=0$。若它们线性无关，则可作薄 QR 分解
$$
V=QR,\qquad Q^TQ=I_k,
$$
其中 $R$ 为可逆上三角矩阵。于是
$$
G=R^TR,\qquad \sqrt{\det G}=|\det R|.
$$
正交矩阵 $Q$ 保持 $k$ 维欧几里得体积，而上三角变换 $R$ 的体积缩放因子为 $|\det R|$，故 $\sqrt{\det G}$ 恰为由 $v_1,\dots,v_k$ 张成的 $k$ 维平行多面体体积。

## 题 13.04 QR 分解求最小二乘 {#sol-13-04}

[返回对应试题](#prob-13-04)

**完整解答**

把 $b$ 分解为 $QQ^Tb+(I-QQ^T)b$。由于 $QRx\in\operatorname{im}Q$，且两部分正交，
$$
\|QRx-b\|^2=\|Rx-Q^Tb\|^2+\|(I-QQ^T)b\|^2.
$$
第二项与 $x$ 无关，故最小值在 $Rx=Q^Tb$ 时取得；$R$ 可逆，所以解唯一。

## 题 13.05 到仿射超平面的正交投影 {#sol-13-05}

[返回对应试题](#prob-13-05)

**完整解答**

首先 $n^Tp_H=c$，所以 $p_H\in H$。且 $p-p_H$ 是 $n$ 的倍数，正交于 $H$ 的方向子空间。对任意 $x\in H$，$x-p_H\perp p-p_H$，故
$$
\|p-x\|^2=\|p-p_H\|^2+\|x-p_H\|^2\ge\|p-p_H\|^2.
$$
因此 $p_H$ 唯一最近，距离为
$$
\frac{|n^Tp-c|}{\|n\|}.
$$

## 题 14.04 Ky Fan 最大迹原理 {#sol-14-04}

[返回对应试题](#prob-14-04)

**完整解答**

正交对角化 $A=U\Lambda U^T$，令 $Y=U^TQ$，则 $Y^TY=I_k$。记 $y_i^T$ 为 $Y$ 的第 $i$ 行，并令
$$
r_i=\|y_i\|_2^2=\sum_{j=1}^k y_{ij}^2.
$$
因为
$$
YY^T=U^TQQ^TU
$$
是一个秩为 $k$ 的正交投影，其对角元满足 $0\le r_i\le1$，并且
$$
\sum_{i=1}^n r_i=\operatorname{tr}(YY^T)=k.
$$
于是
$$
\operatorname{tr}(Q^TAQ)=\operatorname{tr}(Y^T\Lambda Y)
=\sum_{i=1}^n\lambda_i r_i.
$$
在约束 $0\le r_i\le1$、$\sum_i r_i=k$ 下，因 $\lambda_1\ge\cdots\ge\lambda_n$，线性目标的最大值在 $r_1=\cdots=r_k=1$、其余为 $0$ 时取得，因此
$$
\operatorname{tr}(Q^TAQ)\le\sum_{i=1}^k\lambda_i.
$$
取 $Q$ 的列为 $A$ 对应 $\lambda_1,\dots,\lambda_k$ 的一组正交规范特征向量，即达到等号。

## 题 14.05 对称矩阵特征值的 Lipschitz 扰动 {#sol-14-05}

[返回对应试题](#prob-14-05)

**完整解答**

令 $E=A-B$。Courant--Fischer 原理给
$$
\lambda_k(A)=\min_{\dim S=n-k+1}\max_{x\in S,\|x\|=1}x^TAx.
$$
对任意单位向量，$|x^TEx|\le\|E\|_2$，故在同一子空间上
$$
\max x^TAx\le\max x^TBx+\|E\|_2.
$$
再对 $S$ 取最小值得 $\lambda_k(A)\le\lambda_k(B)+\|E\|_2$。交换 $A,B$ 得反向不等式。

## 题 15.04 正定平方根的存在唯一性 {#sol-15-04}

[返回对应试题](#prob-15-04)

**完整解答**

谱定理给 $A=Q\operatorname{diag}(\lambda_1,\dots,\lambda_n)Q^T$，$\lambda_i>0$。定义
$$
B=Q\operatorname{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})Q^T,
$$
则 $B$ 对称正定且 $B^2=A$。若 $C$ 也是正定平方根，则 $C$ 与 $A=C^2$ 可交换，因此 $C$ 保持 $A$ 的每个特征空间；在 $A$ 的特征值为 $\lambda$ 的特征空间上，$C^2=\lambda I$ 且 $C$ 正定，只能有 $C=\sqrt\lambda I$。故 $C=B$。

## 题 15.05 正定矩阵的行列式-迹不等式 {#sol-15-05}

[返回对应试题](#prob-15-05)

**完整解答**

设特征值为 $\lambda_i>0$。则 $\det A=\prod_i\lambda_i$、$\operatorname{tr}A=\sum_i\lambda_i$。对正数 $\lambda_i$ 应用 AM--GM 即得。等号当且仅当所有 $\lambda_i$ 相等，即 $A=cI$（$c>0$）。

## 题 16.04 Eckart--Young 的谱范数形式 {#sol-16-04}

[返回对应试题](#prob-16-04)

**完整解答**

SVD 写成 $A=U\Sigma V^*$。取截断
$$
A_k=U\operatorname{diag}(\sigma_1,\dots,\sigma_k,0,\dots)V^*,
$$
则 $\operatorname{rank}A_k\le k$ 且 $\|A-A_k\|_2=\sigma_{k+1}$，给出上界。反之任取 $\operatorname{rank}B\le k$。令 $E$ 为前 $k+1$ 个右奇异向量张成的子空间，$\dim E=k+1$，而 $\dim\ker B\ge n-k$，故 $E\cap\ker B$ 含非零向量。取其中单位向量 $x$，则 $Bx=0$ 且
$$
\|(A-B)x\|=\|Ax\|\ge\sigma_{k+1},
$$
因为 $x$ 只含前 $k+1$ 个右奇异方向。于是下界成立。

## 题 16.05 可逆矩阵的极分解 {#sol-16-05}

[返回对应试题](#prob-16-05)

**完整解答**

令 $H=(A^*A)^{1/2}\succ0$，定义 $U=AH^{-1}$。则
$$
U^*U=H^{-1}A^*AH^{-1}=I,
$$
故方阵 $U$ 为酉矩阵，且 $A=UH$。若另有 $A=\widetilde U\widetilde H$，其中 $\widetilde U$ 酉、$\widetilde H\succ0$，则
$$
A^*A=\widetilde H^2.
$$
正定平方根唯一，所以 $\widetilde H=H$，进而 $\widetilde U=AH^{-1}=U$。

## 题 17.04 由核维数恢复幂零 Jordan 块 {#sol-17-04}

[返回对应试题](#prob-17-04)

**完整解答**

对单个大小为 $s$ 的幂零 Jordan 块 $J_s(0)$，有
$$
\dim\ker J_s(0)^k=\min(k,s).
$$
因此它对差 $d_k-d_{k-1}$ 的贡献在 $s\ge k$ 时为 $1$，在 $s<k$ 时为 $0$。Jordan 块直和时核维数相加，所以总差正好统计大小至少为 $k$ 的块数。

## 题 17.05 二阶重根矩阵的指数 {#sol-17-05}

[返回对应试题](#prob-17-05)

**完整解答**

令 $N=A-\alpha I$。Cayley--Hamilton 给 $N^2=0$；且 $N\ne0$。由于 $\alpha I$ 与 $N$ 可交换，
$$
e^{tA}=e^{\alpha t}e^{tN}=e^{\alpha t}\left(I+tN\right),
$$
因为 $N^2=0$ 使指数级数在一次项后截断。

## 题 18.04 Sylvester 惯性定律 {#sol-18-04}

[返回对应试题](#prob-18-04)

**完整解答**

二次型满足 $x^TBx=(Sx)^TA(Sx)$。可逆线性变换 $x\mapsto Sx$ 建立子空间的一一对应，并保持“二次型在该子空间上正定/负定”的性质。因此二次型为正定的最大子空间维数在合同变换下不变，这就是正惯性指数；同理负惯性指数不变。秩也在合同下不变，故零惯性指数 $n-rank$ 亦不变。

## 题 18.05 正定-对称矩阵对的同时合同对角化 {#sol-18-05}

[返回对应试题](#prob-18-05)

**完整解答**

取正定平方根 $A^{1/2}$，令
$$
C=A^{-1/2}BA^{-1/2}.
$$
$C$ 仍为实对称矩阵，故存在正交矩阵 $Q$ 使 $Q^TCQ=\Lambda$。令 $S=A^{-1/2}Q$，则
$$
S^TAS=Q^TA^{-1/2}AA^{-1/2}Q=I,
$$
且
$$
S^TBS=Q^TCQ=\Lambda.
$$

## 题 19.04 正规矩阵的谱范数等于谱半径 {#sol-19-04}

[返回对应试题](#prob-19-04)

**完整解答**

正规矩阵可酉对角化：$A=U\operatorname{diag}(\lambda_j)U^*$。谱范数在酉变换下不变，而对角矩阵的谱范数就是最大对角元绝对值。因此
$$
\|A\|_2=\max_j|\lambda_j|=\rho(A).
$$

## 题 19.05 条件数控制右端扰动 {#sol-19-05}

[返回对应试题](#prob-19-05)

**完整解答**

由 $A\delta x=\delta b$，有 $\|\delta x\|\le\|A^{-1}\|\,\|\delta b\|$。另一方面 $b=Ax$ 给
$$
\|b\|\le\|A\|\,\|x\|\quad\Rightarrow\quad \frac1{\|x\|}\le\frac{\|A\|}{\|b\|}.
$$
相乘即得所需相对误差界。

## 题 20.04 单纯形内部点与重心坐标 {#sol-20-04}

[返回对应试题](#prob-20-04)

**完整解答**

仿射独立等价于 $p_i-p_0$（$i\ge1$）线性无关，因此 $x-p_0$ 在这些向量下有唯一坐标，这等价于重心坐标唯一。单纯形是所有 $\alpha_i\ge0,\sum\alpha_i=1$ 的点的集合；其每个面恰由某个 $\alpha_i=0$ 描述。因此不在任何真面上，也就是位于相对内部，恰等价于所有 $\alpha_i>0$。

## 题 20.05 仿射相关的系数判据 {#sol-20-05}

[返回对应试题](#prob-20-05)

**完整解答**

固定 $p_0$。点组仿射相关等价于向量 $p_i-p_0$（$i\ge1$）线性相关，即存在不全为零的 $\beta_i$ 使
$$
\sum_{i=1}^m\beta_i(p_i-p_0)=0.
$$
令 $\alpha_i=\beta_i$（$i\ge1$）、$\alpha_0=-\sum_{i=1}^m\beta_i$，即得到两个条件。反过来由 $\sum\alpha_i=0$ 可把第二式改写为 $\sum_{i=1}^m\alpha_i(p_i-p_0)=0$，从而得到线性相关。

## 题 21.04 三个平面的唯一交点判据 {#sol-21-04}

[返回对应试题](#prob-21-04)

**完整解答**

三个平面公共点就是线性方程组 $Nx=d$ 的解，其中 $N$ 的三行是 $n_i^T$。该方程组有唯一解当且仅当 $N$ 可逆，而对方阵这等价于 $\det N\ne0$。几何上，这也等价于三个法向量线性无关。

## 题 21.05 直线与平面的夹角公式 {#sol-21-05}

[返回对应试题](#prob-21-05)

**完整解答**

设 $\phi\in[0,\pi/2]$ 是 $v$ 与法向量 $n$ 的锐夹角，则直线方向与平面的夹角满足
$$
\theta=\frac{\pi}{2}-\phi.
$$
因此
$$
\sin\theta=\cos\phi
=\frac{|n\cdot v|}{\|n\|\|v\|}.
$$
若 $n\cdot v=0$，则 $\theta=0$，表示直线的方向平行于平面；此时直线本身要么与平面平行而不相交，要么整条包含于平面。若 $v$ 与 $n$ 平行，则 $\theta=\pi/2$，直线垂直于平面。

## 题 22.04 两个平行仿射子空间的距离 {#sol-22-04}

[返回对应试题](#prob-22-04)

**完整解答**

任取 $x=p+u_1\in M$、$y=q+u_2\in N$，则
$$
y-x=(q-p)+(u_2-u_1),
$$
其中 $u_2-u_1$ 遍历 $U$。因此两集合距离等于向量 $q-p$ 到子空间 $U$ 的距离。

作正交分解
$$
q-p=P_U(q-p)+P_{U^\perp}(q-p).
$$
选择 $u_2-u_1=-P_U(q-p)$ 可消去 $U$ 分量，剩下的最短连接向量为 $P_{U^\perp}(q-p)$。所以
$$
\operatorname{dist}(M,N)=\|P_{U^\perp}(q-p)\|.
$$

## 题 22.05 关于平面的镜面反射 {#sol-22-05}

[返回对应试题](#prob-22-05)

**完整解答**

点到平面的正交投影为 $p_H=p-\frac{n\cdot p-d}{\|n\|^2}n$。镜像满足 $p_H=(p+p')/2$，故得到公式。若 $d=0$，令 $P=nn^T/\|n\|^2$，则 $P^2=P=P^T$，于是 $R=I-2P$ 满足
$$
R^TR=R^2=I.
$$
$R$ 在法向 $n$ 上特征值为 $-1$，在 $n^\perp$ 上特征值为 $1$（重数 $n-1$），故 $\det R=-1$。

## 题 23.04 椭圆的光学反射性质 {#sol-23-04}

[返回对应试题](#prob-23-04)

**完整解答**

令
$$
F(x)=|x-F_1|+|x-F_2|.
$$
在椭圆的非焦点 $P$ 处，
$$
\nabla F(P)
=\frac{P-F_1}{|P-F_1|}
+\frac{P-F_2}{|P-F_2|}.
$$
椭圆是水平集 $F=2a$，所以其法线方向与该梯度平行。

记
$$
u_i=\frac{P-F_i}{|P-F_i|}\qquad(i=1,2).
$$
两个 $u_i$ 都是单位向量。当 $u_1+u_2\ne0$ 时，其和位于二者内角平分线上；椭圆上不可能出现 $u_1+u_2=0$ 的退化情形，因为那会使 $P$ 落在两焦点之间而距离和等于焦距 $2c<2a$。因此法线平分两个从焦点指向 $P$ 的方向。切线与法线垂直，所以切线与两条焦半径所成的锐角相等，这就是反射性质。

## 题 23.05 极线与 La Hire 对偶性 {#sol-23-05}

[返回对应试题](#prob-23-05)

**完整解答**

由于 $C$ 对称，
$$
p^TCq=q^TCp.
$$
所以 $p^TCq=0$ 与 $q^TCp=0$ 等价，这就是 La Hire 对偶性。若 $p^TCp=0$，令 $F(x)=x^TCx$，则 $\nabla F(p)=2Cp$。切线由
$$
(Cp)^T(x-p)=0
$$
给出，而 $p^TCp=0$ 使其化为 $p^TCx=0$，恰为极线。

## 题 24.04 齐次矩阵判定退化圆锥曲线 {#sol-24-04}

[返回对应试题](#prob-24-04)

**完整解答**

奇异点 $X\ne0$ 必须同时满足 $F(X)=X^TCX=0$ 与 $\nabla F(X)=2CX=0$。若 $\det C\ne0$，则 $CX=0$ 只有 $X=0$，射影空间中不存在奇异点。若 $\det C=0$，取非零 $X\in\ker C$，则自动有 $X^TCX=0$，且梯度为零，所以存在奇异点。二次射影曲线有奇异点正对应退化为直线对（实或复）或重线。

## 题 24.05 中心二次曲线的完整平方 {#sol-24-05}

[返回对应试题](#prob-24-05)

**完整解答**

展开：
$$
F(x_0+y)=y^TQy+2(Qx_0+g)^Ty+x_0^TQx_0+2g^Tx_0+c.
$$
取 $x_0=-Q^{-1}g$ 消去一次项。又 $x_0^TQx_0=g^TQ^{-1}g$、$2g^Tx_0=-2g^TQ^{-1}g$，故常数为 $c-g^TQ^{-1}g$。对 $Q$ 正交对角化后，方程成为若干带正负号平方项等于固定常数，实点类型由惯性与常数符号立即判断。

## 题 25.04 一般中心二次曲面的切平面 {#sol-25-04}

[返回对应试题](#prob-25-04)

**完整解答**

令 $F(x)=x^TQx-1$，则 $\nabla F(x_0)=2Qx_0$。切平面为
$$
(Qx_0)^T(x-x_0)=0.
$$
利用 $x_0^TQx_0=1$，化为 $x_0^TQx=1$。光滑性等价于 $Qx_0\ne0$。

## 题 25.05 三维中心二次曲面的惯性分类 {#sol-25-05}

[返回对应试题](#prob-25-05)

**完整解答**

正交变换把 $Q$ 化为对角阵。若三个特征值都正，缩放坐标后得到椭球；若全负，则左端恒负，故无实点。若正惯性指数为 $2$、负惯性指数为 $1$，化为
$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=1,
$$
是一叶双曲面。若正惯性指数为 $1$、负惯性指数为 $2$，化为
$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}-\frac{z^2}{c^2}=1,
$$
是两叶双曲面。

## 题 26.04 仿射变换下二次曲线矩阵的变换 {#sol-26-04}

[返回对应试题](#prob-26-04)

**完整解答**

本题采用“旧坐标向量由新坐标向量表示”的被动坐标约定
$$
X=HY.
$$
把它直接代入原方程：
$$
0=(HY)^TC(HY)=Y^T(H^TCH)Y.
$$
因此新坐标中的矩阵为
$$
C'=H^TCH.
$$
因为 $H$ 可逆，$C'$ 与 $C$ 合同，故秩保持。

注意第 26.05 采用的是“点主动变换”约定 $X'=HX$，因此矩阵公式写成
$H^{-T}CH^{-1}$。两式并不矛盾，只是坐标约定相反。

## 题 26.05 可逆仿射变换保持二次曲线退化性 {#sol-26-05}

[返回对应试题](#prob-26-05)

**完整解答**

本题采用主动变换约定
$$
X'=HX,
$$
故
$$
X=H^{-1}X'.
$$
代入原方程得到
$$
X'^T(H^{-T}CH^{-1})X'=0.
$$
因此像曲线的矩阵为
$$
C'=H^{-T}CH^{-1}.
$$
由于左右乘的矩阵都可逆，
$$
\operatorname{rank}C'=\operatorname{rank}C.
$$
所以 $C$ 是否奇异保持不变，而射影二次曲线的非奇异/退化性也随之保持。

这与第 26.04 的公式 $H^TCH$ 对应不同约定：第 26.04 是被动坐标代换 $X=HY$，本题是主动点变换 $X'=HX$。

## 题 27.04 椭球上到原点距离的极值 {#sol-27-04}

[返回对应试题](#prob-27-04)

**完整解答**

写 $x=ru$，其中 $\|u\|=1$。约束给
$$
r^2u^TQu=1\quad\Rightarrow\quad r^2=\frac1{u^TQu}.
$$
Rayleigh 商满足 $\lambda_{\min}\le u^TQu\le\lambda_{\max}$，故得到距离极值。分母取最大/最小时，$u$ 分别是 $\lambda_{\max}$ 与 $\lambda_{\min}$ 的特征向量。

## 题 27.05 广义 Rayleigh 商与主轴 {#sol-27-05}

[返回对应试题](#prob-27-05)

**完整解答**

令 $y=G^{1/2}x$，则
$$
R(x)=\frac{y^T(G^{-1/2}QG^{-1/2})y}{y^Ty}.
$$
矩阵 $C=G^{-1/2}QG^{-1/2}$ 对称，因此普通 Rayleigh 原理说明极值是 $C$ 的最小、最大特征值。若 $Cy=\lambda y$，令 $v=G^{-1/2}y$，则
$$
Qv=\lambda Gv.
$$
所以极值方向恰是广义特征向量。

## 题 28.04 Gram 行列式的 k 维体积公式 {#sol-28-04}

[返回对应试题](#prob-28-04)

**完整解答**

令
$$
V=[v_1\ \cdots\ v_k].
$$
若 $v_1,\dots,v_k$ 线性相关，则它们张成的 $k$ 维体积为 $0$；同时
$$
G=V^TV
$$
奇异，所以 $\det G=0$，公式成立。

以下设这些向量线性无关。于是 $k\le n$，可作薄 QR 分解
$$
V=QR,
\qquad Q^TQ=I_k,
$$
其中 $R$ 为可逆上三角矩阵。$Q$ 把 $\mathbb R^k$ 等距嵌入 $\mathbb R^n$，故不改变 $k$ 维体积，因此
$$
\operatorname{Vol}_k=|\det R|.
$$
另一方面
$$
G=V^TV=R^TQ^TQR=R^TR,
$$
所以
$$
\det G=(\det R)^2.
$$
取非负平方根即得
$$
\operatorname{Vol}_k=\sqrt{\det G}.
$$

## 题 28.05 单纯形重心的等体积分割 {#sol-28-05}

[返回对应试题](#prob-28-05)

**完整解答**

体积对每个顶点是仿射函数。以固定面 $p_0,\dots,\widehat{p_i},\dots,p_n$ 为底时，带符号体积关于剩余顶点 $x$ 线性/仿射。将 $g=(n+1)^{-1}\sum_jp_j$ 代入行列式体积公式，除 $p_i$ 项外其余项都会因出现重复顶点而为零，只剩原单纯形带符号体积的 $1/(n+1)$。取绝对值得每个小单纯形体积相同。它们内部不交并覆盖原单纯形，所以体积和也与原体积一致。

## 题 29.04 对偶圆锥曲线的矩阵方程 {#sol-29-04}

[返回对应试题](#prob-29-04)

**完整解答**

若 $p$ 在圆锥曲线上，则其切线系数向量可取 $\ell=Cp$。于是
$$
\ell^TC^{-1}\ell=p^TC^TC^{-1}Cp=p^TCp=0.
$$
反之若 $\ell^TC^{-1}\ell=0$，令 $p=C^{-1}\ell$，则 $p^TCp=0$ 且 $\ell=Cp$，故 $\ell$ 正是曲线在 $p$ 处的切线。

## 题 29.05 正交等价下中心二次曲面的分类 {#sol-29-05}

[返回对应试题](#prob-29-05)

**完整解答**

必要性来自正交相似也是相似，故保持特征多项式。充分性：由谱定理，
$$
Q_1=V_1\Lambda V_1^T,\qquad Q_2=V_2\Lambda V_2^T
$$
可取同一对角矩阵 $\Lambda$（按相同重数排列）。令 $U=V_1V_2^T$ 或等价调整方向，即可验证 $Q_2=U^TQ_1U$。因此中心二次曲面 $x^TQx=1$ 在正交坐标变化下的主轴长度与类型完全由谱决定。

## 题 30.04 PCA 的最优子空间原理 {#sol-30-04}

[返回对应试题](#prob-30-04)

**完整解答**

设 $P$ 是 $S$ 的正交投影，则
$$
\sum_i\operatorname{dist}(x_i,S)^2
=\sum_i\|(I-P)x_i\|^2
=\operatorname{tr}C-\operatorname{tr}(PC).
$$
因此问题等价于在秩为 $k$ 的正交投影中最大化 $\operatorname{tr}(PC)$。写 $P=QQ^T$，$Q^TQ=I_k$，则目标为 $\operatorname{tr}(Q^TCQ)$。由 Ky Fan 最大迹原理，其最大值是前 $k$ 个最大特征值之和，并由相应特征向量取到。

## 题 30.05 正交 Procrustes 与最近正交矩阵 {#sol-30-05}

[返回对应试题](#prob-30-05)

**完整解答**

令 $W=U^TQV$，则 $W$ 仍正交，且
$$
\operatorname{tr}(Q^TM)=\operatorname{tr}(W^T\Sigma)=\sum_i\sigma_iw_{ii}\le\sum_i\sigma_i,
$$
因为每个 $w_{ii}\le1$。取 $W=I$ 即 $Q=UV^T$ 达到上界。另一方面
$$
\|M-Q\|_F^2=\|M\|_F^2+\|Q\|_F^2-2\operatorname{tr}(Q^TM)
=\|M\|_F^2+n-2\operatorname{tr}(Q^TM),
$$
故最小距离等价于最大迹，因而 $Q_*=UV^T$ 最优。若 $M$ 可逆，则所有 $\sigma_i>0$；要取等必须 $w_{ii}=1$ 对所有 $i$，正交矩阵这迫使 $W=I$，故唯一。


# 进阶训练第四辑（60题）

## 题 1.06 对任意右端可解与满行秩 {#prob-1-06}

[查看对应解答](#sol-1-06)

设 $A\in\mathbb F^{m\times n}$。证明：方程 $Ax=b$ 对每个 $b\in\mathbb F^m$ 都可解，当且仅当 $\operatorname{rank}A=m$。

> 题源/归属：经典命题·自拟重述

## 题 1.07 满行秩方程的最小范数解 {#prob-1-07}

[查看对应解答](#sol-1-07)

设 $A\in\mathbb F^{m\times n}$ 满行秩，$b\in\mathbb F^m$。证明
$$
x_*=A^*(AA^*)^{-1}b
$$
是 $Ax=b$ 的唯一最小欧几里得范数解。

> 题源/归属：经典命题·自拟重述

## 题 2.06 秩一扰动至多改变一阶秩 {#prob-2-06}

[查看对应解答](#sol-2-06)

设 $A\in\mathbb F^{m\times n}$，$u\in\mathbb F^m$，$v\in\mathbb F^n$。证明
$$
\bigl|\operatorname{rank}(A+uv^*)-\operatorname{rank}A\bigr|\le1.
$$

> 题源/归属：经典命题·自拟重述

## 题 2.07 幂的秩稳定与 Fitting 分解 {#prob-2-07}

[查看对应解答](#sol-2-07)

设 $A$ 为 $n$ 阶矩阵，若某个 $k\ge1$ 满足 $\operatorname{rank}A^k=\operatorname{rank}A^{k+1}$，证明对所有 $j\ge k$ 有 $\operatorname{rank}A^j=\operatorname{rank}A^k$，并且
$$
\mathbb F^n=\ker A^k\oplus\operatorname{im}A^k.
$$

> 题源/归属：经典命题·自拟重述

## 题 3.06 Jacobi 行列式求导公式 {#prob-3-06}

[查看对应解答](#sol-3-06)

设 $A(t)$ 为可微的 $n\times n$ 矩阵函数，并在某区间内可逆。证明
$$
\frac d{dt}\det A(t)=\det A(t)\,\operatorname{tr}\bigl(A(t)^{-1}A'(t)\bigr).
$$

> 题源/归属：经典命题·自拟重述

## 题 3.07 矩阵指数的行列式 {#prob-3-07}

[查看对应解答](#sol-3-07)

对任意实或复方阵 $A$，证明
$$
\det(e^A)=e^{\operatorname{tr}A}.
$$

> 题源/归属：经典命题·自拟重述

## 题 4.06 多子空间之和的维数上界 {#prob-4-06}

[查看对应解答](#sol-4-06)

设 $U_1,\dots,U_r$ 是有限维向量空间 $V$ 的子空间。证明
$$
\dim(U_1+\cdots+U_r)\le\sum_{i=1}^r\dim U_i,
$$
且等号成立当且仅当该和为直和。

> 题源/归属：经典命题·自拟重述

## 题 4.07 子空间总存在补空间 {#prob-4-07}

[查看对应解答](#sol-4-07)

设 $U$ 是有限维向量空间 $V$ 的子空间。证明存在子空间 $W$ 使
$$
V=U\oplus W,
$$
并证明任一这样的补空间都满足 $\dim W=\dim V-\dim U$。

> 题源/归属：经典命题·自拟重述

## 题 5.06 左逆与右逆的线性映射判据 {#prob-5-06}

[查看对应解答](#sol-5-06)

设 $T:V\to W$ 为有限维线性映射。证明：$T$ 存在左逆当且仅当 $T$ 单射；$T$ 存在右逆当且仅当 $T$ 满射。

> 题源/归属：经典命题·自拟重述

## 题 5.07 不变子空间与特征多项式分解 {#prob-5-07}

[查看对应解答](#sol-5-07)

设 $T:V\to V$，$U\subset V$ 为 $T$-不变子空间。记 $\bar T:V/U\to V/U$ 为诱导映射。证明
$$
\chi_T(t)=\chi_{T|_U}(t)\,\chi_{\bar T}(t).
$$

> 题源/归属：经典命题·自拟重述

## 题 6.06 Schur 补行列式公式 {#prob-6-06}

[查看对应解答](#sol-6-06)

设 $A$ 可逆，证明
$$
\det\begin{pmatrix}A&B\\ C&D\end{pmatrix}
=\det A\,\det(D-CA^{-1}B).
$$

> 题源/归属：经典命题·自拟重述

## 题 6.07 分块矩阵的逆公式 {#prob-6-07}

[查看对应解答](#sol-6-07)

设 $A$ 与 $S=D-CA^{-1}B$ 均可逆。证明
$$
\begin{pmatrix}A&B\\ C&D\end{pmatrix}^{-1}
=
\begin{pmatrix}
A^{-1}+A^{-1}BS^{-1}CA^{-1}&-A^{-1}BS^{-1}\\
-S^{-1}CA^{-1}&S^{-1}
\end{pmatrix}.
$$

> 题源/归属：经典命题·自拟重述

## 题 7.06 对偶映射的矩阵是转置矩阵 {#prob-7-06}

[查看对应解答](#sol-7-06)

设 $T:V\to W$，在基 $\mathcal B,\mathcal C$ 下矩阵为 $A$。证明对偶映射 $T^*:W^*\to V^*$ 在相应对偶基下的矩阵为 $A^T$。

> 题源/归属：经典命题·自拟重述

## 题 7.07 由过渡矩阵写出对偶基 {#prob-7-07}

[查看对应解答](#sol-7-07)

设 $P=[v_1\ \cdots\ v_n]$ 为一组基向量在标准基下组成的可逆矩阵。证明其对偶基 $\varphi_1,\dots,\varphi_n$ 的坐标行向量正是 $P^{-1}$ 的各行。

> 题源/归属：经典命题·自拟重述

## 题 8.06 幂等矩阵的迹等于秩 {#prob-8-06}

[查看对应解答](#sol-8-06)

设 $P^2=P$。证明
$$
\operatorname{tr}P=\operatorname{rank}P.
$$

> 题源/归属：经典命题·自拟重述

## 题 8.07 正交投影的代数刻画 {#prob-8-07}

[查看对应解答](#sol-8-07)

设 $P$ 是实或复内积空间上的线性算子。证明 $P$ 是某子空间上的正交投影，当且仅当
$$
P^2=P,\qquad P^*=P.
$$

> 题源/归属：经典命题·自拟重述

## 题 9.06 块上三角矩阵的特征多项式 {#prob-9-06}

[查看对应解答](#sol-9-06)

证明
$$
M=\begin{pmatrix}A&B\\0&D\end{pmatrix}
$$
满足 $\chi_M(t)=\chi_A(t)\chi_D(t)$。

> 题源/归属：经典命题·自拟重述

## 题 9.07 Gershgorin 圆盘定理 {#prob-9-07}

[查看对应解答](#sol-9-07)

设 $A=(a_{ij})\in\mathbb C^{n\times n}$。证明每个特征值 $\lambda$ 至少属于一个圆盘
$$
|\lambda-a_{ii}|\le\sum_{j\ne i}|a_{ij}|.
$$

> 题源/归属：经典命题·自拟重述

## 题 10.06 循环向量与最小多项式 {#prob-10-06}

[查看对应解答](#sol-10-06)

设 $A\in\mathbb F^{n\times n}$，存在向量 $v$ 使 $v,Av,\dots,A^{n-1}v$ 构成一组基。证明 $A$ 的最小多项式等于特征多项式。

> 题源/归属：经典命题·自拟重述

## 题 10.07 简单谱矩阵的交换子必为其多项式 {#prob-10-07}

[查看对应解答](#sol-10-07)

设 $A\in\mathbb C^{n\times n}$ 有 $n$ 个互异特征值。证明任意满足 $AB=BA$ 的矩阵 $B$ 都可写成
$$
B=p(A),\qquad \deg p<n.
$$

> 题源/归属：经典命题·自拟重述

## 题 11.06 Cayley--Hamilton 给出的高阶幂递推 {#prob-11-06}

[查看对应解答](#sol-11-06)

若
$$
\chi_A(t)=t^n+c_{n-1}t^{n-1}+\cdots+c_0,
$$
证明对所有 $k\ge0$，
$$
A^{k+n}+c_{n-1}A^{k+n-1}+\cdots+c_0A^k=0.
$$

> 题源/归属：经典命题·自拟重述

## 题 11.07 矩阵指数属于有限维多项式代数 {#prob-11-07}

[查看对应解答](#sol-11-07)

设 $A$ 的最小多项式次数为 $d$。证明对每个 $t\in\mathbb R$（或 $\mathbb C$），存在次数小于 $d$ 的多项式 $p_t$ 使
$$
e^{tA}=p_t(A).
$$

> 题源/归属：经典命题·自拟重述

## 题 12.06 Householder 反射 {#prob-12-06}

[查看对应解答](#sol-12-06)

设 $u$ 为单位向量，$H=I-2uu^*$。证明 $H^*=H$、$H^2=I$，并说明 $H$ 是关于超平面 $u^\perp$ 的镜面反射。

> 题源/归属：经典命题·自拟重述

## 题 12.07 有限维 Parseval 恒等式 {#prob-12-07}

[查看对应解答](#sol-12-07)

设 $e_1,\dots,e_n$ 是 $n$ 维内积空间的一组正交规范基。证明
$$
x=\sum_{j=1}^n\langle x,e_j\rangle e_j,
\qquad
\|x\|^2=\sum_{j=1}^n|\langle x,e_j\rangle|^2.
$$

> 题源/归属：经典命题·自拟重述

## 题 13.06 秩亏最小二乘与投影唯一性 {#prob-13-06}

[查看对应解答](#sol-13-06)

设 $A\in\mathbb F^{m\times n}$ 任意，$b\in\mathbb F^m$。证明 $x$ 是最小二乘解当且仅当
$$
A^*(Ax-b)=0.
$$
并证明虽然最小二乘解 $x$ 可能不唯一，但拟合向量 $Ax$ 唯一。

> 题源/归属：经典命题·自拟重述

## 题 13.07 加权最小二乘公式 {#prob-13-07}

[查看对应解答](#sol-13-07)

设 $W\succ0$，$A\in\mathbb F^{m\times n}$ 满列秩。证明使
$$
(b-Ax)^*W(b-Ax)
$$
最小的唯一向量为
$$
x_*=(A^*WA)^{-1}A^*Wb.
$$

> 题源/归属：经典命题·自拟重述

## 题 14.06 Cauchy 特征值交错定理 {#prob-14-06}

[查看对应解答](#sol-14-06)

设 $A$ 为 $n\times n$ 实对称矩阵，$B$ 是删去同一行列所得的 $(n-1)\times(n-1)$ 主子矩阵。若
$$
\lambda_1(A)\ge\cdots\ge\lambda_n(A),\qquad
\mu_1(B)\ge\cdots\ge\mu_{n-1}(B),
$$
证明
$$
\lambda_i(A)\ge\mu_i(B)\ge\lambda_{i+1}(A),\qquad i=1,\dots,n-1.
$$

> 题源/归属：经典命题·自拟重述

## 题 14.07 Loewner 次序下的特征值单调性 {#prob-14-07}

[查看对应解答](#sol-14-07)

设 $A,B$ 为实对称矩阵且 $A\preceq B$。证明按降序排列的各特征值满足
$$
\lambda_k(A)\le\lambda_k(B),\qquad k=1,\dots,n.
$$

> 题源/归属：经典命题·自拟重述

## 题 15.06 正定矩阵逆序反转 {#prob-15-06}

[查看对应解答](#sol-15-06)

设 $0\prec A\preceq B$。证明
$$
B^{-1}\preceq A^{-1}.
$$

> 题源/归属：经典命题·自拟重述

## 题 15.07 矩阵调和平均不超过算术平均 {#prob-15-07}

[查看对应解答](#sol-15-07)

设 $A,B\succ0$。证明
$$
2(A^{-1}+B^{-1})^{-1}\preceq\frac{A+B}{2}.
$$

> 题源/归属：经典命题·自拟重述

## 题 16.06 伪逆的非零奇异值 {#prob-16-06}

[查看对应解答](#sol-16-06)

若 $A$ 的非零奇异值为 $\sigma_1\ge\cdots\ge\sigma_r>0$，证明 $A^+$ 的非零奇异值恰为
$$
\sigma_r^{-1}\ge\cdots\ge\sigma_1^{-1}.
$$

> 题源/归属：经典命题·自拟重述

## 题 16.07 Eckart--Young 的 Frobenius 范数形式 {#prob-16-07}

[查看对应解答](#sol-16-07)

设 $A\in\mathbb F^{m\times n}$ 的奇异值为
$\sigma_1\ge\cdots\ge\sigma_r>0$。证明在所有 $\operatorname{rank}B\le k<r$ 的矩阵中，
$$
\min \|A-B\|_F^2=\sum_{j=k+1}^{r}\sigma_j^2,
$$
且截断 SVD 取到该最小值。

> 题源/归属：经典命题·自拟重述

## 题 17.06 Jordan 块个数与几何重数 {#prob-17-06}

[查看对应解答](#sol-17-06)

设 $A$ 在 $\mathbb C$ 上取 Jordan 标准形。证明对应特征值 $\lambda$ 的 Jordan 块个数等于
$$
\dim\ker(A-\lambda I).
$$

> 题源/归属：经典命题·自拟重述

## 题 17.07 最大 Jordan 块与最小多项式指数 {#prob-17-07}

[查看对应解答](#sol-17-07)

证明：特征值 $\lambda$ 对应的最大 Jordan 块大小，等于最小多项式中因子 $(t-\lambda)$ 的指数；也等于使
$$
\ker(A-\lambda I)^s=\ker(A-\lambda I)^{s+1}
$$
首次稳定的指数 $s$（限制在 $\lambda$ 的广义特征空间上理解）。

> 题源/归属：经典命题·自拟重述

## 题 18.06 实斜对称矩阵的正交标准形 {#prob-18-06}

[查看对应解答](#sol-18-06)

设 $A^T=-A$ 为实矩阵。证明存在正交矩阵 $Q$ 使
$$
Q^TAQ=\operatorname{diag}\left(
\begin{pmatrix}0&-\alpha_1\\ \alpha_1&0\end{pmatrix},\dots,
\begin{pmatrix}0&-\alpha_r\\ \alpha_r&0\end{pmatrix},0,\dots,0
\right),
$$
其中 $\alpha_j>0$。

> 题源/归属：经典命题·自拟重述

## 题 18.07 极化恒等式恢复实对称双线性型 {#prob-18-07}

[查看对应解答](#sol-18-07)

设 $B$ 为实对称双线性型，$q(x)=B(x,x)$。证明
$$
B(x,y)=\frac14\bigl(q(x+y)-q(x-y)\bigr).
$$
从而实二次型唯一决定其对称双线性型。

> 题源/归属：经典命题·自拟重述

## 题 19.06 Gelfand 谱半径公式的有限维版本 {#prob-19-06}

[查看对应解答](#sol-19-06)

设 $\|\cdot\|$ 为有限维矩阵空间上的任意矩阵范数。证明
$$
\rho(A)=\lim_{k\to\infty}\|A^k\|^{1/k}.
$$

> 题源/归属：经典命题·自拟重述

## 题 19.07 谱半径小于一与幂收敛 {#prob-19-07}

[查看对应解答](#sol-19-07)

证明对复方阵 $A$，
$$
A^k\to0\quad\Longleftrightarrow\quad \rho(A)<1.
$$

> 题源/归属：经典命题·自拟重述

## 题 20.06 仿射变换下超平面的法向变换 {#prob-20-06}

[查看对应解答](#sol-20-06)

设 $F(x)=Ax+b$，其中 $A$ 可逆；超平面
$$
H=\{x:n^Tx=d\}.
$$
证明 $F(H)$ 的一个法向量是 $A^{-T}n$，并写出其方程。

> 题源/归属：经典命题·自拟重述

## 题 20.07 仿射线性部分的体积缩放 {#prob-20-07}

[查看对应解答](#sol-20-07)

设 $F(x)=Ax+b$ 是 $\mathbb R^n$ 上可逆仿射变换。证明任意可测集合 $E$ 的 $n$ 维体积满足
$$
\operatorname{vol}(F(E))=|\det A|\,\operatorname{vol}(E).
$$

> 题源/归属：经典命题·自拟重述

## 题 21.06 三点确定平面的向量方程 {#prob-21-06}

[查看对应解答](#sol-21-06)

设 $p,q,r\in\mathbb R^3$ 不共线。证明通过三点的唯一平面为
$$
(x-p)\cdot\bigl((q-p)\times(r-p)\bigr)=0.
$$

> 题源/归属：经典命题·自拟重述

## 题 21.07 两条非平行直线最近点的正规方程 {#prob-21-07}

[查看对应解答](#sol-21-07)

设两直线
$$
L_1:p+su,\qquad L_2:q+tv,
$$
其中 $u,v\ne0$ 且不平行。证明最近点参数 $(s,t)$ 唯一，并满足
$$
\begin{cases}
(p+su-q-tv)\cdot u=0,\\
(p+su-q-tv)\cdot v=0.
\end{cases}
$$

> 题源/归属：经典命题·自拟重述

## 题 22.06 两空间直线的锐夹角 {#prob-22-06}

[查看对应解答](#sol-22-06)

设两条空间直线的方向向量为 $u,v\ne0$。定义两直线的锐夹角
$\theta\in[0,\pi/2]$ 为两个方向所成夹角的锐角版本。证明
$$
\cos\theta=\frac{|u\cdot v|}{\|u\|\|v\|}.
$$
并说明该公式为何与方向向量的正负选取无关。

> 题源/归属：经典命题·自拟重述

## 题 22.07 两仿射子空间的距离公式 {#prob-22-07}

[查看对应解答](#sol-22-07)

设 $M=p+U$、$N=q+V$ 为 $\mathbb R^n$ 中两个非空仿射子空间。证明
$$
\operatorname{dist}(M,N)
=\bigl\|P_{(U+V)^\perp}(q-p)\bigr\|.
$$

> 题源/归属：经典命题·自拟重述

## 题 23.06 焦点-准线定义的极坐标方程 {#prob-23-06}

[查看对应解答](#sol-23-06)

焦点在原点，准线为 $x=d>0$，离心率为 $e>0$。在满足
$r\ge0$ 且 $r\cos\theta<d$ 的分支上，证明圆锥曲线的极坐标方程为
$$
r=\frac{ed}{1+e\cos\theta},
$$
其中实际存在该分支点时分母必为正。

> 题源/归属：经典线性代数/解析几何命题·自拟重述

## 题 23.07 椭圆面积的线性变换证明 {#prob-23-07}

[查看对应解答](#sol-23-07)

证明椭圆
$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}\le1
$$
的面积为 $\pi ab$。

> 题源/归属：经典命题·自拟重述

## 题 24.06 一般二次曲线中心的存在判据 {#prob-24-06}

[查看对应解答](#sol-24-06)

设
$$
F(x)=x^TQx+2g^Tx+c,
$$
其中 $Q=Q^T$，但不要求可逆。证明中心存在当且仅当 $g\in\operatorname{im}Q$；若存在一个中心 $x_0$，则全部中心组成
$$
x_0+\ker Q.
$$

> 题源/归属：经典命题·自拟重述

## 题 24.07 秩一二次部分的抛物型判据 {#prob-24-07}

[查看对应解答](#sol-24-07)

设平面二次曲线
$$
x^TQx+2g^Tx+c=0,
$$
其中 $Q=Q^T$、$\operatorname{rank}Q=1$。证明若 $g$ 在 $\ker Q$ 方向上的分量非零，则经正交变换和平移后方程可化为
$$
\lambda u^2+2\beta v=0,
\qquad \lambda\ne0,\ \beta\ne0,
$$
因而是非退化抛物线。

> 题源/归属：经典命题·自拟重述

## 题 25.06 正定二次型椭球的体积 {#prob-25-06}

[查看对应解答](#sol-25-06)

设 $Q\succ0$ 为 $3\times3$ 实对称矩阵。证明椭球
$$
E=\{x:x^TQx\le1\}
$$
的体积为
$$
\operatorname{vol}(E)=\frac{4\pi}{3\sqrt{\det Q}}.
$$

> 题源/归属：经典命题·自拟重述

## 题 25.07 中心双曲面的渐近锥 {#prob-25-07}

[查看对应解答](#sol-25-07)

设 $Q$ 为可逆不定实对称矩阵。说明中心二次曲面
$$
x^TQx=1
$$
的渐近方向恰由齐次锥
$$
x^TQx=0
$$
给出。

> 题源/归属：经典命题·自拟重述

## 题 26.06 任意非退化椭圆都是圆的仿射像 {#prob-26-06}

[查看对应解答](#sol-26-06)

证明任意平面非退化椭圆都可由单位圆经某个可逆仿射变换得到。

> 题源/归属：经典命题·自拟重述

## 题 26.07 平行弦中点的直径性质 {#prob-26-07}

[查看对应解答](#sol-26-07)

设椭圆写为 $x^TQx=1$，其中 $Q\succ0$。固定非零方向 $v$。证明所有平行于 $v$ 的弦的中点都落在直线
$$
v^TQx=0
$$
上。

> 题源/归属：经典命题·自拟重述

## 题 27.06 对称-正定矩阵对的广义谱定理 {#prob-27-06}

[查看对应解答](#sol-27-06)

设 $Q=Q^T$、$G\succ0$。证明存在一组向量 $v_1,\dots,v_n$，满足
$$
v_i^TGv_j=\delta_{ij},\qquad Qv_i=\lambda_iGv_i.
$$

> 题源/归属：经典命题·自拟重述

## 题 27.07 椭球的支撑函数与切点 {#prob-27-07}

[查看对应解答](#sol-27-07)

设 $Q\succ0$，$c\ne0$。证明在椭球 $x^TQx\le1$ 上
$$
\max c^Tx=\sqrt{c^TQ^{-1}c},
$$
且唯一最大点为
$$
x_*=\frac{Q^{-1}c}{\sqrt{c^TQ^{-1}c}}.
$$

> 题源/归属：经典命题·自拟重述

## 题 28.06 Hadamard 行列式不等式 {#prob-28-06}

[查看对应解答](#sol-28-06)

设 $A=[v_1\ \cdots\ v_n]\in\mathbb R^{n\times n}$。证明
$$
|\det A|\le\prod_{j=1}^n\|v_j\|,
$$
且在所有 $v_j\ne0$ 时，等号当且仅当列向量两两正交。

> 题源/归属：经典命题·自拟重述

## 题 28.07 单纯形体积的底乘高递推 {#prob-28-07}

[查看对应解答](#sol-28-07)

设 $n$ 维单纯形以一个 $(n-1)$ 维面为底，该底面体积为 $V_{n-1}$，对顶点到底面仿射包的距离为 $h$。证明其 $n$ 维体积为
$$
V_n=\frac{h}{n}V_{n-1}.
$$

> 题源/归属：经典命题·自拟重述

## 题 29.06 非退化圆锥曲线的极点公式 {#prob-29-06}

[查看对应解答](#sol-29-06)

设射影圆锥曲线为 $X^TCX=0$，其中 $C=C^T$ 可逆。给定直线 $\ell^TX=0$，证明其极点可取
$$
p=C^{-1}\ell,
$$
并验证点在线的关联与极点-极线对偶相容。

> 题源/归属：经典命题·自拟重述

## 题 29.07 射影变换下对偶圆锥曲线 {#prob-29-07}

[查看对应解答](#sol-29-07)

设射影坐标变换 $X=HY$，$H$ 可逆，原圆锥曲线矩阵为 $C$。证明新点坐标下
$$
C'=H^TCH,
$$
而对偶圆锥曲线矩阵满足
$$
(C')^{-1}=H^{-1}C^{-1}H^{-T}.
$$

> 题源/归属：经典命题·自拟重述

## 题 30.06 线性约束下到一点的最近点 {#prob-30-06}

[查看对应解答](#sol-30-06)

设 $C\in\mathbb R^{m\times n}$ 满行秩，约束集 $M=\{x:Cx=d\}$ 非空。证明给定 $b\in\mathbb R^n$，其到 $M$ 的最近点为
$$
x_*=b-C^T(CC^T)^{-1}(Cb-d).
$$

> 题源/归属：经典命题·自拟重述

## 题 30.07 正定度量下的线性约束最小化 {#prob-30-07}

[查看对应解答](#sol-30-07)

设 $Q\succ0$，$C\in\mathbb R^{m\times n}$ 满行秩。证明在约束 $Cx=d$ 下，二次型 $x^TQx$ 的唯一最小点为
$$
x_*=Q^{-1}C^T(CQ^{-1}C^T)^{-1}d.
$$

> 题源/归属：经典命题·自拟重述


# 进阶训练第四辑完整解答

## 题 1.06 对任意右端可解与满行秩 {#sol-1-06}

[返回对应试题](#prob-1-06)

**完整解答**

$Ax=b$ 对每个 $b\in\mathbb F^m$ 都可解，正是说线性映射 $x\mapsto Ax$ 的像等于整个 $\mathbb F^m$。因此
$$
\operatorname{im}A=\mathbb F^m
\iff \dim\operatorname{im}A=m
\iff \operatorname{rank}A=m.
$$
这同时说明若 $m>n$，则不可能对每个右端都可解，因为秩至多为 $n$。

## 题 1.07 满行秩方程的最小范数解 {#sol-1-07}

[返回对应试题](#prob-1-07)

**完整解答**

满行秩使 $AA^*$ 为 $m\times m$ 正定矩阵，故可逆。于是
$$
Ax_*=AA^*(AA^*)^{-1}b=b,
$$
所以 $x_*$ 是一个解。任一其他解可写成 $x=x_*+z$，其中 $z\in\ker A$。又 $x_*\in\operatorname{im}A^*=(\ker A)^\perp$，故 $x_*\perp z$，于是
$$
\|x\|^2=\|x_*\|^2+\|z\|^2\ge\|x_*\|^2.
$$
等号仅当 $z=0$，因此 $x_*$ 是唯一最小范数解。

## 题 2.06 秩一扰动至多改变一阶秩 {#sol-2-06}

[返回对应试题](#prob-2-06)

**完整解答**

由秩的次可加性，
$$
\operatorname{rank}(A+uv^*)\le \operatorname{rank}A+\operatorname{rank}(uv^*)\le \operatorname{rank}A+1.
$$
另一方面写成 $A=(A+uv^*)-uv^*$，同理得
$$
\operatorname{rank}A\le\operatorname{rank}(A+uv^*)+1.
$$
合并两式即得绝对值不超过 $1$。若 $u=0$ 或 $v=0$，扰动秩为 $0$，结论当然仍成立。

## 题 2.07 幂的秩稳定与 Fitting 分解 {#sol-2-07}

[返回对应试题](#prob-2-07)

**完整解答**

总有 $\operatorname{im}A^{j+1}\subseteq\operatorname{im}A^j$，故秩序列单调不增。已知第 $k$、$k+1$ 项维数相同，于是
$$
\operatorname{im}A^{k+1}=\operatorname{im}A^k.
$$
在该空间上，$A$ 把 $\operatorname{im}A^k$ 满射到自身；有限维下因此也是单射。所以后续像空间都不再变化，秩稳定。

再看交：若 $x\in\ker A^k\cap\operatorname{im}A^k$，则 $x$ 位于 $\operatorname{im}A^k$，而 $A$ 在此空间上可逆，故 $A^k$ 在此空间上也可逆；由 $A^kx=0$ 得 $x=0$。同时
$$
\dim\ker A^k+\dim\operatorname{im}A^k=n,
$$
故二者直和为全空间。

## 题 3.06 Jacobi 行列式求导公式 {#sol-3-06}

[返回对应试题](#prob-3-06)

**完整解答**

固定 $t$，写
$$
A(t+h)=A(t)+hA'(t)+o(h)
=A(t)\left[I+hA(t)^{-1}A'(t)+o(h)\right].
$$
对任意固定矩阵 $B$，由行列式的多线性可得
$$
\det(I+hB)=1+h\operatorname{tr}B+o(h),
$$
因为一阶项只来自恰有一列取 $hB$ 的情形，其和正是 $\operatorname{tr}B$。因此
$$
\det A(t+h)=\det A(t)\left[1+h\operatorname{tr}(A^{-1}A')+o(h)\right].
$$
减去 $\det A(t)$、除以 $h$ 并令 $h\to0$ 即得。

## 题 3.07 矩阵指数的行列式 {#sol-3-07}

[返回对应试题](#prob-3-07)

**完整解答**

令 $F(t)=\det(e^{tA})$。矩阵指数总可逆，且
$$
\frac d{dt}e^{tA}=Ae^{tA}=e^{tA}A.
$$
由 Jacobi 公式，
$$
F'(t)=F(t)\operatorname{tr}\bigl(e^{-tA}Ae^{tA}\bigr)
=F(t)\operatorname{tr}A.
$$
又 $F(0)=1$，故标量常微分方程给
$$
F(t)=e^{t\operatorname{tr}A}.
$$
取 $t=1$ 即得 $\det(e^A)=e^{\operatorname{tr}A}$。

## 题 4.06 多子空间之和的维数上界 {#sol-4-06}

[返回对应试题](#prob-4-06)

**完整解答**

反复应用二子空间维数公式
$$
\dim(U+V)=\dim U+\dim V-\dim(U\cap V)
$$
立即得到上界。若总和是直和，则各步交空间均为 $\{0\}$，故等号成立。

反之若最终维数等于各维数之和，则取每个 $U_i$ 的一组基并把这些基向量合在一起。它们生成 $U_1+\cdots+U_r$，而向量总数正好等于该空间维数，因此合并后的生成组必为一组基，故不存在跨子空间的非平凡线性关系，和为直和。

## 题 4.07 子空间总存在补空间 {#sol-4-07}

[返回对应试题](#prob-4-07)

**完整解答**

取 $U$ 的一组基 $u_1,\dots,u_r$，把它扩充为 $V$ 的一组基
$$
u_1,\dots,u_r,w_1,\dots,w_s.
$$
令 $W=\operatorname{span}(w_1,\dots,w_s)$。显然 $U+W=V$。若 $x\in U\cap W$，则它有两种由上述基表示的方式，唯一性迫使所有系数为零，所以交为 $\{0\}$。因此 $V=U\oplus W$。

任意补空间都满足
$$
\dim V=\dim U+\dim W,
$$
故 $\dim W=\dim V-\dim U$。

## 题 5.06 左逆与右逆的线性映射判据 {#sol-5-06}

[返回对应试题](#prob-5-06)

**完整解答**

若存在 $S:W\to V$ 使 $ST=I_V$，则 $Tx=0$ 推出 $x=STx=0$，故 $T$ 单射。反之若 $T$ 单射，则 $T(V)$ 与 $V$ 同构；在 $T(V)$ 上定义 $S(Tx)=x$，再任取 $W=T(V)\oplus W_0$，令 $S$ 在 $W_0$ 上为零，即得左逆。

若存在 $R:W\to V$ 使 $TR=I_W$，显然 $T$ 满射。反之若 $T$ 满射，取 $\ker T$ 的补空间 $V=\ker T\oplus V_0$，则 $T|_{V_0}:V_0\to W$ 是同构，令 $R=(T|_{V_0})^{-1}$ 即得右逆。

## 题 5.07 不变子空间与特征多项式分解 {#sol-5-07}

[返回对应试题](#prob-5-07)

**完整解答**

先取 $U$ 的一组基，再扩充为 $V$ 的基。因 $U$ 对 $T$ 不变，$T$ 在该基下的矩阵具有块上三角形式
$$
[T]=\begin{pmatrix}A&B\\0&D\end{pmatrix},
$$
其中 $A$ 是 $T|_U$ 的矩阵，而 $D$ 正是诱导映射 $\bar T$ 在商空间相应基下的矩阵。因此
$$
\chi_T(t)=\det\begin{pmatrix}tI-A&-B\\0&tI-D\end{pmatrix}
=\det(tI-A)\det(tI-D),
$$
即所证分解。

## 题 6.06 Schur 补行列式公式 {#sol-6-06}

[返回对应试题](#prob-6-06)

**完整解答**

左乘行列式为 $1$ 的块下三角矩阵
$$
L=\begin{pmatrix}I&0\\-CA^{-1}&I\end{pmatrix}
$$
得到
$$
L\begin{pmatrix}A&B\\C&D\end{pmatrix}
=\begin{pmatrix}A&B\\0&D-CA^{-1}B\end{pmatrix}.
$$
右侧为块上三角矩阵，其行列式是两个对角块行列式之积。又 $\det L=1$，故原矩阵行列式等于
$$
\det A\,\det(D-CA^{-1}B).
$$

## 题 6.07 分块矩阵的逆公式 {#sol-6-07}

[返回对应试题](#prob-6-07)

**完整解答**

记 $S=D-CA^{-1}B$。有分解
$$
\begin{pmatrix}A&B\\C&D\end{pmatrix}
=
\begin{pmatrix}I&0\\CA^{-1}&I\end{pmatrix}
\begin{pmatrix}A&B\\0&S\end{pmatrix}.
$$
再写
$$
\begin{pmatrix}A&B\\0&S\end{pmatrix}
=
\begin{pmatrix}A&0\\0&S\end{pmatrix}
\begin{pmatrix}I&A^{-1}B\\0&I\end{pmatrix}.
$$
三个因子均可逆，逐一求逆并按相反顺序相乘，直接得到题面给出的公式。也可把候选矩阵与原矩阵相乘，四个块分别化简为 $I,0,0,I$ 进行核验。

## 题 7.06 对偶映射的矩阵是转置矩阵 {#sol-7-06}

[返回对应试题](#prob-7-06)

**完整解答**

设 $\mathcal B=(v_1,\dots,v_n)$、$\mathcal C=(w_1,\dots,w_m)$，其对偶基分别为 $\mathcal B^*,\mathcal C^*$。若
$$
T(v_j)=\sum_i a_{ij}w_i,
$$
则对 $w_i^*\in W^*$，
$$
(T^*w_i^*)(v_j)=w_i^*(T v_j)=a_{ij}.
$$
因此
$$
T^*w_i^*=\sum_j a_{ij}v_j^*.
$$
这说明 $T^*$ 的第 $i$ 列由 $A$ 的第 $i$ 行组成，所以矩阵正是 $A^T$。

## 题 7.07 由过渡矩阵写出对偶基 {#sol-7-07}

[返回对应试题](#prob-7-07)

**完整解答**

把每个对偶泛函 $\varphi_i$ 写成行向量 $r_i^T$。条件 $\varphi_i(v_j)=\delta_{ij}$ 等价于
$$
r_i^Tv_j=\delta_{ij}.
$$
把所有 $r_i^T$ 叠成矩阵 $R$，便有
$$
RP=I.
$$
因为 $P$ 可逆，所以 $R=P^{-1}$。故 $P^{-1}$ 的第 $i$ 行正是 $\varphi_i$ 的坐标行向量。

## 题 8.06 幂等矩阵的迹等于秩 {#sol-8-06}

[返回对应试题](#prob-8-06)

**完整解答**

由 $P^2=P$，最小多项式整除 $t(t-1)$。该多项式无重根，所以 $P$ 可对角化，且特征值只能是 $0$ 或 $1$。在对角形中，秩就是非零对角元的个数，也就是特征值 $1$ 的代数重数；迹是所有特征值之和，同样等于 $1$ 的重数。因此
$$
\operatorname{tr}P=\operatorname{rank}P.
$$

## 题 8.07 正交投影的代数刻画 {#sol-8-07}

[返回对应试题](#prob-8-07)

**完整解答**

若 $P$ 是到子空间 $U$ 的正交投影，则显然 $P^2=P$，并且在正交分解 $V=U\oplus U^\perp$ 下矩阵为 $\operatorname{diag}(I,0)$，故 $P^*=P$。

反之设 $P^2=P=P^*$。幂等性给
$$
V=\operatorname{im}P\oplus\ker P.
$$
若 $x=Pu\in\operatorname{im}P$、$y\in\ker P$，则
$$
\langle x,y\rangle=\langle Pu,y\rangle=\langle u,P^*y\rangle=\langle u,Py\rangle=0.
$$
所以两部分正交，$P$ 正是到 $\operatorname{im}P$ 的正交投影。

## 题 9.06 块上三角矩阵的特征多项式 {#sol-9-06}

[返回对应试题](#prob-9-06)

**完整解答**

有
$$
tI-M=\begin{pmatrix}tI-A&-B\\0&tI-D\end{pmatrix}.
$$
块上三角矩阵的行列式等于对角块行列式的乘积，因此
$$
\chi_M(t)=\det(tI-A)\det(tI-D)=\chi_A(t)\chi_D(t).
$$
由此也可看出，块上三角矩阵的谱是两个对角块谱的并，代数重数相加。

## 题 9.07 Gershgorin 圆盘定理 {#sol-9-07}

[返回对应试题](#prob-9-07)

**完整解答**

取特征向量 $x\ne0$，令 $i$ 满足 $|x_i|=\max_j|x_j|>0$。由第 $i$ 行方程
$$
\sum_j a_{ij}x_j=\lambda x_i
$$
得到
$$
(\lambda-a_{ii})x_i=\sum_{j\ne i}a_{ij}x_j.
$$
取绝对值并除以 $|x_i|$：
$$
|\lambda-a_{ii}|
\le\sum_{j\ne i}|a_{ij}|\frac{|x_j|}{|x_i|}
\le\sum_{j\ne i}|a_{ij}|.
$$
故 $\lambda$ 落在第 $i$ 个 Gershgorin 圆盘内。

## 题 10.06 循环向量与最小多项式 {#sol-10-06}

[返回对应试题](#prob-10-06)

**完整解答**

设最小多项式次数为 $d$。若 $d<n$，则存在不全为零的系数 $c_0,\dots,c_d$ 使
$$
(c_0I+c_1A+\cdots+c_dA^d)=0.
$$
作用于 $v$ 得到 $v,Av,\dots,A^dv$ 的非平凡线性关系，与 $v,Av,\dots,A^{n-1}v$ 为基矛盾。因此 $d\ge n$。另一方面 Cayley--Hamilton 保证最小多项式整除次数为 $n$ 的特征多项式，所以 $d\le n$。故 $d=n$，且两个首一多项式有整除关系，只能相等。

## 题 10.07 简单谱矩阵的交换子必为其多项式 {#sol-10-07}

[返回对应试题](#prob-10-07)

**完整解答**

$A$ 有互异特征值 $\lambda_1,\dots,\lambda_n$，故存在特征基 $v_i$。若 $AB=BA$，则
$$
A(Bv_i)=B(Av_i)=\lambda_iBv_i,
$$
所以 $Bv_i$ 仍在一维特征空间 $\mathbb Cv_i$ 中，故 $Bv_i=\mu_i v_i$。由 Lagrange 插值存在唯一次数 $<n$ 的多项式 $p$ 满足 $p(\lambda_i)=\mu_i$。于是 $p(A)v_i=Bv_i$ 对所有基向量成立，因此 $B=p(A)$。

## 题 11.06 Cayley--Hamilton 给出的高阶幂递推 {#sol-11-06}

[返回对应试题](#prob-11-06)

**完整解答**

Cayley--Hamilton 定理给
$$
A^n+c_{n-1}A^{n-1}+\cdots+c_0I=0.
$$
左右乘 $A^k$（矩阵幂彼此可交换）得到
$$
A^{k+n}+c_{n-1}A^{k+n-1}+\cdots+c_0A^k=0.
$$
因此所有高阶幂都可递归化为 $I,A,\dots,A^{n-1}$ 的线性组合。

## 题 11.07 矩阵指数属于有限维多项式代数 {#sol-11-07}

[返回对应试题](#prob-11-07)

**完整解答**

设最小多项式次数为 $d$。由多项式除法，每个 $A^k$ 都可写成
$$
A^k=\sum_{j=0}^{d-1}c_{k,j}A^j.
$$
更结构化地说，$\mathcal A=\operatorname{span}\{I,A,\dots,A^{d-1}\}$ 对乘法封闭，是包含 $A$ 的有限维子代数。指数级数的部分和都属于 $\mathcal A$；有限维子空间在任意矩阵范数下闭，因此极限
$$
e^{tA}=\lim_{N\to\infty}\sum_{k=0}^N\frac{t^kA^k}{k!}
$$
仍属于 $\mathcal A$。故存在次数小于 $d$ 的 $p_t$ 使 $e^{tA}=p_t(A)$。

## 题 12.06 Householder 反射 {#sol-12-06}

[返回对应试题](#prob-12-06)

**完整解答**

因为 $uu^*$ 是自伴秩一正交投影，
$$
H^*=I-2uu^*=H.
$$
又 $u^*u=1$，所以
$$
H^2=(I-2uu^*)^2=I-4uu^*+4u(u^*u)u^*=I.
$$
任意 $x$ 唯一写成 $x=y+\alpha u$，其中 $y\perp u$。于是
$$
Hx=y+\alpha u-2\alpha u=y-\alpha u.
$$
即保持超平面 $u^\perp$ 内分量不变、翻转法向分量，正是镜面反射。

## 题 12.07 有限维 Parseval 恒等式 {#sol-12-07}

[返回对应试题](#prob-12-07)

**完整解答**

令
$$
y=x-\sum_{j=1}^n\langle x,e_j\rangle e_j.
$$
对每个 $k$，由正交规范性可得 $\langle y,e_k\rangle=0$。由于 $e_1,\dots,e_n$ 已是一组基，$y$ 同时正交于整个空间，只能 $y=0$，于是得到展开式。

再由正交向量的勾股恒等式，
$$
\|x\|^2
=\sum_{j=1}^n\bigl|\langle x,e_j\rangle\bigr|^2\|e_j\|^2
=\sum_{j=1}^n|\langle x,e_j\rangle|^2.
$$

## 题 13.06 秩亏最小二乘与投影唯一性 {#sol-13-06}

[返回对应试题](#prob-13-06)

**完整解答**

$x$ 最小化 $\|Ax-b\|^2$，等价于残差 $r=b-Ax$ 与可达子空间 $\operatorname{col}A$ 正交，因为最近点正是正交投影。该条件写成
$$
A^*r=0,
$$
即 $A^*(Ax-b)=0$。

若 $x_1,x_2$ 都是最小二乘解，则 $Ax_1$ 与 $Ax_2$ 都是 $b$ 到同一闭子空间 $\operatorname{col}A$ 的正交投影，而有限维内积空间中的正交投影唯一，所以 $Ax_1=Ax_2$。不同解之差只能落在 $\ker A$ 中。

## 题 13.07 加权最小二乘公式 {#sol-13-07}

[返回对应试题](#prob-13-07)

**完整解答**

令 $\langle u,v\rangle_W=u^*Wv$。由于 $W\succ0$，这是内积。加权最小二乘要求残差 $b-Ax_*$ 在该内积下与 $\operatorname{col}A$ 正交，即
$$
A^*W(b-Ax_*)=0.
$$
于是
$$
A^*WAx_*=A^*Wb.
$$
因 $A$ 满列秩，对 $z\ne0$ 有
$$
z^*A^*WAz=(Az)^*W(Az)>0,
$$
故 $A^*WA$ 正定可逆，从而得到唯一公式。

## 题 14.06 Cauchy 特征值交错定理 {#sol-14-06}

[返回对应试题](#prob-14-06)

**完整解答**

把 $B$ 看成 $A$ 的 Rayleigh 商在坐标超平面
$$
H=\{x\in\mathbb R^n:x_j=0\}
$$
上的限制。

先证上界。Courant--Fischer 公式给
$$
\lambda_i(A)=\max_{\dim S=i}\ \min_{0\ne x\in S}R_A(x).
$$
若只允许 $S\subset H$，最大值正是 $\mu_i(B)$，因此
$$
\mu_i(B)\le\lambda_i(A).
$$

再证下界。对 $A$ 使用另一种 Courant--Fischer 形式
$$
\lambda_{i+1}(A)=\min_{\dim L=n-i}\ \max_{0\ne x\in L}R_A(x).
$$
取 $L\subset H$ 为 $B$ 的特征向量 $v_i,v_{i+1},\dots,v_{n-1}$ 所张成的 $n-i$ 维子空间。由于 $R_A|_H=R_B$，在该 $L$ 上 Rayleigh 商的最大值恰为 $\mu_i(B)$。于是
$$
\lambda_{i+1}(A)\le\mu_i(B).
$$
合并两式得到
$$
\lambda_i(A)\ge\mu_i(B)\ge\lambda_{i+1}(A),\qquad i=1,\dots,n-1.
$$

## 题 14.07 Loewner 次序下的特征值单调性 {#sol-14-07}

[返回对应试题](#prob-14-07)

**完整解答**

$A\preceq B$ 表示对所有 $x$ 有 $x^TAx\le x^TBx$。对任一 $k$ 维子空间 $S$，
$$
\min_{0\ne x\in S}R_A(x)\le\min_{0\ne x\in S}R_B(x).
$$
对所有 $k$ 维 $S$ 取最大，并用 Courant--Fischer 公式
$$
\lambda_k(M)=\max_{\dim S=k}\min_{0\ne x\in S}R_M(x)
$$
即得 $\lambda_k(A)\le\lambda_k(B)$。

## 题 15.06 正定矩阵逆序反转 {#sol-15-06}

[返回对应试题](#prob-15-06)

**完整解答**

由 $A\preceq B$，作合同变换得
$$
I\preceq A^{-1/2}BA^{-1/2}=:C.
$$
$C$ 正定且每个特征值不小于 $1$，所以 $C^{-1}\preceq I$。又
$$
C^{-1}=A^{1/2}B^{-1}A^{1/2}.
$$
再用 $A^{-1/2}$ 作合同变换，得到
$$
B^{-1}\preceq A^{-1}.
$$

## 题 15.07 矩阵调和平均不超过算术平均 {#sol-15-07}

[返回对应试题](#prob-15-07)

**完整解答**

令 $C=A^{-1/2}BA^{-1/2}\succ0$。经 $A^{-1/2}$ 合同变换，题式等价于
$$
2(I+C^{-1})^{-1}\preceq\frac{I+C}{2},
$$
也即
$$
4(I+C)^{-1}\preceq I+C^{-1}.
$$
两边都是 $C$ 的函数，可在 $C$ 的正交特征基中逐特征值验证。对 $c>0$，
$$
\frac4{1+c}\le1+\frac1c
\iff(c-1)^2\ge0.
$$
故矩阵不等式成立。

## 题 16.06 伪逆的非零奇异值 {#sol-16-06}

[返回对应试题](#prob-16-06)

**完整解答**

写薄 SVD
$$
A=U_r\Sigma_rV_r^*,\qquad
\Sigma_r=\operatorname{diag}(\sigma_1,\dots,\sigma_r).
$$
则 Moore--Penrose 伪逆为
$$
A^+=V_r\Sigma_r^{-1}U_r^*,
$$
其中
$$
\Sigma_r^{-1}=\operatorname{diag}(\sigma_1^{-1},\dots,\sigma_r^{-1}).
$$
左右的半酉矩阵不改变非零奇异值，因此 $A^+$ 的非零奇异值就是这些倒数；按降序排列即为 $\sigma_r^{-1}\ge\cdots\ge\sigma_1^{-1}$。

## 题 16.07 Eckart--Young 的 Frobenius 范数形式 {#sol-16-07}

[返回对应试题](#prob-16-07)

**完整解答**

设 $B$ 的秩不超过 $k$，令 $P$ 为到 $\operatorname{im}B$ 的正交投影，则 $PB=B$ 且 $\operatorname{rank}P\le k$。由于 $P$ 与 $I-P$ 的像正交，
$$
A-B=(I-P)A+(PA-B)
$$
在 Frobenius 内积下为正交分解，所以
$$
\|A-B\|_F^2
=\|(I-P)A\|_F^2+\|PA-B\|_F^2
\ge \|(I-P)A\|_F^2.
$$
若 $AA^*=\sum_i\sigma_i^2u_iu_i^*$，则
$$
\operatorname{tr}(PAA^*)
=\sum_i\sigma_i^2\,u_i^*Pu_i.
$$
记 $r_i=u_i^*Pu_i$。因为 $P$ 是正交投影，$0\le r_i\le1$，且
$$
\sum_i r_i=\operatorname{tr}P=\operatorname{rank}P\le k.
$$
故把权重分配给最大的 $k$ 个 $\sigma_i^2$ 得
$$
\operatorname{tr}(PAA^*)\le\sum_{i=1}^k\sigma_i^2.
$$
于是
$$
\|A-B\|_F^2
\ge \operatorname{tr}(A^*A)-\operatorname{tr}(PAA^*)
\ge\sum_{j=k+1}^r\sigma_j^2.
$$
另一方面，若 $A=U\Sigma V^*$，取截断 SVD
$$
A_k=U\operatorname{diag}(\sigma_1,\dots,\sigma_k,0,\dots)V^*,
$$
则 $\operatorname{rank}A_k\le k$ 且
$$
\|A-A_k\|_F^2=\sum_{j=k+1}^r\sigma_j^2.
$$
故下界可达。

## 题 17.06 Jordan 块个数与几何重数 {#sol-17-06}

[返回对应试题](#prob-17-06)

**完整解答**

在 Jordan 标准形中，每个对应 $\lambda$ 的 Jordan 块
$$
J_s(\lambda)=\lambda I+N_s
$$
对 $J_s(\lambda)-\lambda I=N_s$ 的核贡献恰好一维，即该块链首向量方向。其他特征值对应的块中 $J_\mu-\lambda I$ 可逆，不贡献核。因此
$$
\dim\ker(A-\lambda I)
$$
恰等于 $\lambda$-Jordan 块的个数。这就是几何重数的 Jordan 解释。

## 题 17.07 最大 Jordan 块与最小多项式指数 {#sol-17-07}

[返回对应试题](#prob-17-07)

**完整解答**

在一个大小为 $s$ 的 $\lambda$-Jordan 块上，$N=J-\lambda I$ 满足 $N^s=0$ 而 $N^{s-1}\ne0$。因此要使多项式 $m(A)$ 在该块上为零，$m(t)$ 必须含因子 $(t-\lambda)^s$。对所有同特征值块同时消掉时，所需指数就是最大块大小。

同样，$\ker N^j$ 的维数随 $j$ 增大，直到 $j$ 达到最大块大小后才不再增长。因此核链首次稳定的指数也正是最大块大小。

## 题 18.06 实斜对称矩阵的正交标准形 {#sol-18-06}

[返回对应试题](#prob-18-06)

**完整解答**

$-A^2=A^TA$ 是实对称半正定矩阵。取其正特征值 $\alpha^2>0$ 的单位特征向量 $u$，则
$$
\|Au\|^2=u^TA^TAu=\alpha^2.
$$
令 $v=Au/\alpha$，则 $\|v\|=1$，且由斜对称性 $u\perp v$。又
$$
Au=\alpha v,\qquad Av=\frac1\alpha A^2u=-\alpha u.
$$
所以平面 $\operatorname{span}\{u,v\}$ 对 $A$ 不变，且在基 $(u,v)$ 下块为
$$
\begin{pmatrix}0&-\alpha\\\alpha&0\end{pmatrix}.
$$
取其正交补继续递归；在 $\ker A$ 上为零块，即得所述正交标准形。

## 题 18.07 极化恒等式恢复实对称双线性型 {#sol-18-07}

[返回对应试题](#prob-18-07)

**完整解答**

由双线性和对称性，
$$
q(x+y)=q(x)+2B(x,y)+q(y),
$$
而
$$
q(x-y)=q(x)-2B(x,y)+q(y).
$$
两式相减得到
$$
q(x+y)-q(x-y)=4B(x,y),
$$
即极化公式。因右边完全由 $q$ 决定，故若两个实对称双线性型具有同一个二次型，它们在任意 $(x,y)$ 上都相等，因此相同。

## 题 19.06 Gelfand 谱半径公式的有限维版本 {#sol-19-06}

[返回对应试题](#prob-19-06)

**完整解答**

先对由向量范数诱导的算子范数证明。若 $Av=\lambda v$，则
$$
|\lambda|^k\|v\|=\|A^kv\|\le\|A^k\|\,\|v\|,
$$
所以
$$
\rho(A)\le\liminf_k\|A^k\|^{1/k}.
$$

对上界，在复数域取 Jordan 形 $A=SJS^{-1}$。每个 Jordan 块满足
$$
J_m(\lambda)^k
=\sum_{j=0}^{m-1}\binom{k}{j}\lambda^{k-j}N^j.
$$
因此对任意 $\varepsilon>0$，存在常数 $C_\varepsilon$ 使
$$
\|J^k\|\le C_\varepsilon(\rho(A)+\varepsilon)^k;
$$
这里有限阶多项式因子 $k^{m-1}$ 可被任意略大的指数吸收。于是
$$
\|A^k\|\le\|S\|\,\|S^{-1}\|C_\varepsilon(\rho+\varepsilon)^k.
$$
取 $k$ 次根并令 $k\to\infty$，再令 $\varepsilon\downarrow0$，得到
$$
\limsup_k\|A^k\|^{1/k}\le\rho(A).
$$

最后，有限维矩阵空间上的任意两个范数等价：若 $c\|M\|_a\le\|M\|_b\le C\|M\|_a$，则对 $M=A^k$ 取 $k$ 次根后 $c^{1/k},C^{1/k}\to1$。因此极限值与所选矩阵范数无关，结论对任意矩阵范数成立。实矩阵可先复化，谱半径不变。

## 题 19.07 谱半径小于一与幂收敛 {#sol-19-07}

[返回对应试题](#prob-19-07)

**完整解答**

若 $\rho(A)<1$，取 $q$ 满足 $\rho(A)<q<1$。由 Gelfand 公式，充分大时
$$
\|A^k\|^{1/k}<q,
$$
故 $\|A^k\|<q^k\to0$，于是 $A^k\to0$。

反之若 $A^k\to0$，对任一特征值 $\lambda$ 及特征向量 $v\ne0$，
$$
A^kv=\lambda^kv\to0,
$$
所以 $|\lambda|<1$。对所有特征值取最大得 $\rho(A)<1$。

## 题 20.06 仿射变换下超平面的法向变换 {#sol-20-06}

[返回对应试题](#prob-20-06)

**完整解答**

令 $y=F(x)=Ax+b$，则 $x=A^{-1}(y-b)$。代入 $n^Tx=d$：
$$
n^TA^{-1}(y-b)=d.
$$
因 $n^TA^{-1}=(A^{-T}n)^T$，故像超平面方程为
$$
(A^{-T}n)^T(y-b)=d.
$$
因此其法向量可取 $A^{-T}n$。这也说明一般线性变换下法向量并不是乘 $A$，而是乘逆转置。

## 题 20.07 仿射线性部分的体积缩放 {#sol-20-07}

[返回对应试题](#prob-20-07)

**完整解答**

平移 $b$ 不改变体积，所以只需考察线性变换 $x\mapsto Ax$。对平行多面体，体积由行列式定义，直接有
$$
\operatorname{vol}(AP)=|\det A|\operatorname{vol}(P).
$$
一般可测集合可用矩形/简单集合逼近，或直接应用多元变量代换公式：令 $y=Ax+b$，Jacobian 的绝对值恒为 $|\det A|$，故
$$
\int_{F(E)}1\,dy=\int_E|\det A|\,dx.
$$
即得到体积缩放公式。

## 题 21.06 三点确定平面的向量方程 {#sol-21-06}

[返回对应试题](#prob-21-06)

**完整解答**

不共线意味着 $q-p$ 与 $r-p$ 线性无关，所以
$$
n=(q-p)\times(r-p)\ne0.
$$
通过 $p$ 且法向为 $n$ 的平面方程是
$$
(x-p)\cdot n=0.
$$
因为 $n$ 同时垂直于 $q-p$ 与 $r-p$，点 $q,r$ 都满足方程。三点不共线确定唯一平面，故这就是所求平面。

## 题 21.07 两条非平行直线最近点的正规方程 {#sol-21-07}

[返回对应试题](#prob-21-07)

**完整解答**

考虑平方距离
$$
\Phi(s,t)=\|p+su-q-tv\|^2.
$$
对 $s,t$ 求偏导并令其为零，得到
$$
(p+su-q-tv)\cdot u=0,
\qquad
(p+su-q-tv)\cdot v=0.
$$
其 Hessian（除去正的常数因子）为
$$
\begin{pmatrix}
\|u\|^2&-u\cdot v\\
-u\cdot v&\|v\|^2
\end{pmatrix}.
$$
第一主子式为 $\|u\|^2>0$，行列式为
$$
\|u\|^2\|v\|^2-(u\cdot v)^2>0,
$$
其中严格不等式来自 $u,v$ 不平行。故 Hessian 正定，$\Phi$ 严格凸，因此临界点存在且唯一，并且就是全局最小点。若两直线相交，该最小距离为 $0$；若不相交，则得到异面直线间唯一的最短连接线段。

## 题 22.06 两空间直线的锐夹角 {#sol-22-06}

[返回对应试题](#prob-22-06)

**完整解答**

设 $u,v$ 的普通向量夹角为 $\alpha\in[0,\pi]$，则
$$
\cos\alpha=\frac{u\cdot v}{\|u\|\|v\|}.
$$
同一条无向直线的方向既可取 $u$，也可取 $-u$，所以两直线的几何夹角应把
$\alpha$ 与 $\pi-\alpha$ 视为同一角，并取其中的锐角：
$$
\theta=\min\{\alpha,\pi-\alpha\}.
$$
因此
$$
\cos\theta=|\cos\alpha|
=\frac{|u\cdot v|}{\|u\|\|v\|}.
$$
把任一方向向量乘以负数只改变点积符号，绝对值使公式保持不变。

## 题 22.07 两仿射子空间的距离公式 {#sol-22-07}

[返回对应试题](#prob-22-07)

**完整解答**

任取 $x=p+u\in M$、$y=q+v\in N$，则
$$
y-x=(q-p)+(v-u).
$$
当 $u\in U,v\in V$ 变化时，$v-u$ 恰遍历 $U+V$。因此问题等价于求向量 $q-p$ 到子空间 $U+V$ 的距离。正交分解
$$
q-p=P_{U+V}(q-p)+P_{(U+V)^\perp}(q-p)
$$
表明，通过选择 $v-u=-P_{U+V}(q-p)$ 可以消去平行于 $U+V$ 的分量，剩余最短长度正是
$$
\|P_{(U+V)^\perp}(q-p)\|.
$$

## 题 23.06 焦点-准线定义的极坐标方程 {#sol-23-06}

[返回对应试题](#prob-23-06)

**完整解答**

点 $P=(r\cos\theta,r\sin\theta)$ 到焦点原点的距离为 $r$。在所考虑分支 $r\cos\theta<d$ 上，到准线 $x=d$ 的距离为
$$
d-r\cos\theta.
$$
焦点-准线定义给
$$
r=e(d-r\cos\theta).
$$
移项得
$$
r(1+e\cos\theta)=ed,
$$
只要分母为正，便得到
$$
r=\frac{ed}{1+e\cos\theta}.
$$
不同的准线方向或选取另一侧分支只会改变分母中余弦项的符号。

## 题 23.07 椭圆面积的线性变换证明 {#sol-23-07}

[返回对应试题](#prob-23-07)

**完整解答**

单位圆盘
$$
D=\{(u,v):u^2+v^2\le1\}
$$
在可逆线性变换
$$
(x,y)=(au,bv)
$$
下恰好变为给定椭圆。该变换矩阵为 $\operatorname{diag}(a,b)$，Jacobian 绝对值为 $ab$。因此
$$
\operatorname{Area}(E)=ab\,\operatorname{Area}(D)=ab\pi.
$$

## 题 24.06 一般二次曲线中心的存在判据 {#sol-24-06}

[返回对应试题](#prob-24-06)

**完整解答**

点 $x_0$ 是中心，意味着对所有 $y$，
$$
F(x_0+y)=F(x_0-y).
$$
展开两边，奇于 $y$ 的部分之差为
$$
4(Qx_0+g)^Ty.
$$
要对所有 $y$ 为零，当且仅当
$$
Qx_0+g=0.
$$
因此中心存在当且仅当方程 $Qx_0=-g$ 可解，即 $g\in\operatorname{im}Q$（因 $Q$ 对称，像空间就是其列空间）。若 $x_0$ 是一个解，则全部解为
$$
x_0+\ker Q,
$$
这正是全部中心。

## 题 24.07 秩一二次部分的抛物型判据 {#sol-24-07}

[返回对应试题](#prob-24-07)

**完整解答**

由实对称谱定理，可取正交坐标使
$$
Q=\begin{pmatrix}\lambda&0\\0&0\end{pmatrix},\qquad \lambda\ne0.
$$
写新坐标为 $(u,v)$，线性项变为 $2\alpha u+2\beta v$。题设“$g$ 在 $\ker Q$ 方向上的分量非零”恰是 $\beta\ne0$。方程为
$$
\lambda u^2+2\alpha u+2\beta v+c=0.
$$
对 $u$ 配方，并把 $u,v$ 分别平移，可消去一次 $u$ 项和常数项，得到
$$
\lambda U^2+2\beta V=0.
$$
其中两个系数均非零，所以这是非退化抛物线标准形。

## 题 25.06 正定二次型椭球的体积 {#sol-25-06}

[返回对应试题](#prob-25-06)

**完整解答**

令 $y=Q^{1/2}x$。因为 $Q^{1/2}$ 可逆，条件 $x^TQx\le1$ 等价于 $\|y\|^2\le1$，即单位球。反变换为
$$
x=Q^{-1/2}y,
$$
其体积缩放因子为
$$
|\det Q^{-1/2}|=\frac1{\sqrt{\det Q}}.
$$
单位球体积为 $4\pi/3$，故
$$
\operatorname{vol}(E)=\frac{4\pi}{3\sqrt{\det Q}}.
$$

## 题 25.07 中心双曲面的渐近锥 {#sol-25-07}

[返回对应试题](#prob-25-07)

**完整解答**

沿射线 $x=ru$ 考察曲面，其中 $\|u\|=1$。若曲面上一列点
$$
x_j=r_ju_j,\qquad r_j\to\infty,\quad u_j\to u,
$$
则由
$$
r_j^2u_j^TQu_j=1
$$
得到
$$
u_j^TQu_j=\frac1{r_j^2}\to0,
$$
故极限方向必满足
$$
u^TQu=0.
$$

反过来，设 $u\ne0$ 且 $u^TQu=0$。因 $Q$ 可逆，有 $Qu\ne0$，故可取 $w$ 使
$$
u^TQw\ne0.
$$
令
$$
u_\varepsilon=\frac{u+\varepsilon w}{\|u+\varepsilon w\|}.
$$
当 $\varepsilon\to0$ 时 $u_\varepsilon\to u/\|u\|$，并且
$$
u_\varepsilon^TQu_\varepsilon
=\frac{2\varepsilon\,u^TQw+O(\varepsilon^2)}
{\|u+\varepsilon w\|^2}.
$$
选择 $\varepsilon$ 的符号使该量为正，并令
$$
r_\varepsilon=
\bigl(u_\varepsilon^TQu_\varepsilon\bigr)^{-1/2}.
$$
则 $r_\varepsilon\to\infty$ 且
$$
(r_\varepsilon u_\varepsilon)^TQ(r_\varepsilon u_\varepsilon)=1.
$$
所以每个非零零锥方向都确实可以由曲面上的无穷远点列逼近。于是渐近方向恰由齐次锥
$$
x^TQx=0
$$
给出。

## 题 26.06 任意非退化椭圆都是圆的仿射像 {#sol-26-06}

[返回对应试题](#prob-26-06)

**完整解答**

任意非退化椭圆经过平移到中心后可写成
$$
x^TQx=1,
$$
其中 $Q\succ0$。令 $y=Q^{1/2}x$，则方程变为 $\|y\|=1$。因此
$$
x=Q^{-1/2}y+x_0
$$
把单位圆映到原椭圆。其线性部分 $Q^{-1/2}$ 可逆，所以这是可逆仿射变换。

## 题 26.07 平行弦中点的直径性质 {#sol-26-07}

[返回对应试题](#prob-26-07)

**完整解答**

设一条平行于 $v$ 的弦端点为
$$
x_\pm=m\pm tv,
$$
其中 $m$ 是中点。两端点都在椭圆上：
$$
(m\pm tv)^TQ(m\pm tv)=1.
$$
两式相减，二次项和常数项抵消，得到
$$
4t\,v^TQm=0.
$$
对非退化弦 $t\ne0$，于是 $v^TQm=0$。因此所有这类弦的中点都在通过中心的直线 $v^TQx=0$ 上，这条线就是与弦方向共轭的直径。

## 题 27.06 对称-正定矩阵对的广义谱定理 {#sol-27-06}

[返回对应试题](#prob-27-06)

**完整解答**

令
$$
C=G^{-1/2}QG^{-1/2}.
$$
$C$ 是实对称矩阵，所以存在正交规范特征基 $y_i$，满足
$$
Cy_i=\lambda_i y_i,\qquad y_i^Ty_j=\delta_{ij}.
$$
令 $v_i=G^{-1/2}y_i$。则
$$
v_i^TGv_j=y_i^Ty_j=\delta_{ij},
$$
且由特征方程乘 $G^{1/2}$ 得
$$
Qv_i=\lambda_iGv_i.
$$
因此得到一组 $G$-正交规范的广义特征基。

## 题 27.07 椭球的支撑函数与切点 {#sol-27-07}

[返回对应试题](#prob-27-07)

**完整解答**

写
$$
c^Tx=(Q^{-1/2}c)^T(Q^{1/2}x).
$$
由 Cauchy--Schwarz 和 $x^TQx\le1$，
$$
c^Tx\le\|Q^{-1/2}c\|\,\|Q^{1/2}x\|
\le\sqrt{c^TQ^{-1}c}.
$$
等号要求 $Q^{1/2}x$ 与 $Q^{-1/2}c$ 同向并且位于边界，于是唯一得到
$$
x_*=\frac{Q^{-1}c}{\sqrt{c^TQ^{-1}c}}.
$$
代回可直接验证达到上界。

## 题 28.06 Hadamard 行列式不等式 {#sol-28-06}

[返回对应试题](#prob-28-06)

**完整解答**

$|\det A|$ 是由列向量 $v_1,\dots,v_n$ 张成的平行多面体体积。依次 Gram--Schmidt，把 $v_j$ 分解成前面向量张成空间内的分量与正交分量 $w_j$。体积为
$$
|\det A|=\prod_{j=1}^n\|w_j\|,
$$
而正交投影不会增加长度，所以 $\|w_j\|\le\|v_j\|$。因此
$$
|\det A|\le\prod_j\|v_j\|.
$$
若各列非零，等号要求每一步都没有被投影掉的分量，即每个 $v_j$ 与此前所有列正交，等价于列向量两两正交。

## 题 28.07 单纯形体积的底乘高递推 {#sol-28-07}

[返回对应试题](#prob-28-07)

**完整解答**

通过刚体运动可令底面仿射包为 $x_n=0$，对顶点写为 $(a,h)$。取底面中一点为原点，设底面的边向量为 $b_1,\dots,b_{n-1}$。则单纯形体积公式给
$$
V_n=\frac1{n!}\left|\det\begin{pmatrix}b_1&\cdots&b_{n-1}&a\\0&\cdots&0&h\end{pmatrix}\right|.
$$
按最后一行展开，
$$
V_n=\frac{|h|}{n!}|\det(b_1,\dots,b_{n-1})|.
$$
而
$$
V_{n-1}=\frac1{(n-1)!}|\det(b_1,\dots,b_{n-1})|,
$$
所以 $V_n=(h/n)V_{n-1}$（这里 $h$ 取非负距离）。

## 题 29.06 非退化圆锥曲线的极点公式 {#sol-29-06}

[返回对应试题](#prob-29-06)

**完整解答**

对点 $p$，其极线定义为
$$
p^TCX=0.
$$
给定直线 $\ell^TX=0$，要使它成为 $p$ 的极线，只需 $Cp$ 与 $\ell$ 成比例。射影坐标允许非零比例缩放，因此可直接取
$$
p=C^{-1}\ell.
$$
若点 $q$ 落在 $p$ 的极线上，则 $p^TCq=0$。由 $C$ 对称，
$$
p^TCq=q^TCp=0,
$$
所以 $p$ 也落在 $q$ 的极线上，这就是 La Hire 对偶性；它与上述极点公式完全相容。

## 题 29.07 射影变换下对偶圆锥曲线 {#sol-29-07}

[返回对应试题](#prob-29-07)

**完整解答**

把 $X=HY$ 代入原方程：
$$
0=X^TCX=Y^T(H^TCH)Y,
$$
所以 $C'=H^TCH$。因 $H,C$ 都可逆，
$$
(C')^{-1}=(H^TCH)^{-1}=H^{-1}C^{-1}H^{-T}.
$$
这正是对偶圆锥曲线矩阵的协变规律。也可从直线坐标变换 $\ell_Y=H^T\ell_X$ 直接验证同一公式。

## 题 30.06 线性约束下到一点的最近点 {#sol-30-06}

[返回对应试题](#prob-30-06)

**完整解答**

要最小化 $\|x-b\|^2$ 且满足 $Cx=d$。最近点的修正量 $x-b$ 必须位于约束超平面的法空间 $\operatorname{im}C^T$，故写
$$
x=b-C^T\lambda.
$$
代入约束：
$$
Cb-CC^T\lambda=d.
$$
满行秩使 $CC^T\succ0$，所以
$$
\lambda=(CC^T)^{-1}(Cb-d).
$$
得到题面公式。严格凸性保证最近点唯一；也可由正交投影定理直接得到唯一性。

## 题 30.07 正定度量下的线性约束最小化 {#sol-30-07}

[返回对应试题](#prob-30-07)

**完整解答**

用 Lagrange 乘子。令
$$
L(x,\lambda)=x^TQx-2\lambda^T(Cx-d).
$$
一阶条件为
$$
2Qx-2C^T\lambda=0,
$$
故 $x=Q^{-1}C^T\lambda$。代入 $Cx=d$：
$$
CQ^{-1}C^T\lambda=d.
$$
对 $y\ne0$，
$$
y^TCQ^{-1}C^Ty=(C^Ty)^TQ^{-1}(C^Ty)>0,
$$
因为 $C$ 满行秩使 $C^Ty\ne0$。所以该矩阵正定可逆，
$$
\lambda=(CQ^{-1}C^T)^{-1}d,
$$
进而得到 $x_*$。由于 $Q\succ0$，目标函数严格凸，故满足一阶条件的可行点就是唯一全局最小点。


# 进阶训练第五辑（90题）

## 题 1.08 双边矩阵方程的向量化 {#prob-1-08}

[查看对应解答](#sol-1-08)

设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{p\times q}$，未知矩阵 $X\in\mathbb F^{n\times p}$。证明
$$
\operatorname{vec}(AXB)=(B^T\otimes A)\operatorname{vec}X,
$$
并说明 $AXB=C$ 的可解性可化为一个普通线性方程组的相容性问题。

> 题源/归属：经典命题·自拟重述

## 题 1.09 对角化情形的 Sylvester 方程 {#prob-1-09}

[查看对应解答](#sol-1-09)

设 $A=P\Lambda P^{-1}\in\mathbb C^{n\times n}$、$B=Q\Gamma Q^{-1}\in\mathbb C^{m\times m}$ 均可对角化，且 $\sigma(A)\cap\sigma(B)=\varnothing$。证明对任意 $C$，方程
$$
AX-XB=C
$$
有唯一解。

> 题源/归属：经典命题·自拟重述

## 题 1.10 对角矩阵交换子方程 {#prob-1-10}

[查看对应解答](#sol-1-10)

设 $D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$ 且 $\lambda_i$ 两两不同。刻画矩阵方程
$$
DX-XD=B
$$
何时可解，并写出全部解。

> 题源/归属：经典命题·自拟重述

## 题 2.08 乘积秩的核像精确公式 {#prob-2-08}

[查看对应解答](#sol-2-08)

设 $U$ 为有限维向量空间，$B:U\to V$、$A:V\to W$ 为可复合线性映射。证明
$$
\operatorname{rank}(AB)=\operatorname{rank}B-\dim(\ker A\cap\operatorname{im}B).
$$

> 题源/归属：经典命题·自拟重述

## 题 2.09 拼接矩阵的投影秩公式 {#prob-2-09}

[查看对应解答](#sol-2-09)

设 $A\in\mathbb R^{m\times n}$，$P$ 为到 $\operatorname{col}A$ 的正交投影。证明对任意 $B\in\mathbb R^{m\times r}$，
$$
\operatorname{rank}[A\ B]=\operatorname{rank}A+\operatorname{rank}((I-P)B).
$$

> 题源/归属：经典命题·自拟重述

## 题 2.10 Kronecker 乘积的秩 {#prob-2-10}

[查看对应解答](#sol-2-10)

证明有限维矩阵满足
$$
\operatorname{rank}(A\otimes B)=\operatorname{rank}A\,\operatorname{rank}B.
$$

> 题源/归属：经典命题·自拟重述

## 题 3.08 伴随矩阵的秩分类 {#prob-3-08}

[查看对应解答](#sol-3-08)

设 $A\in\mathbb F^{n\times n}$，$n\ge2$。证明
$$
\operatorname{rank}(\operatorname{adj}A)=
\begin{cases}
n,&\operatorname{rank}A=n,\\
1,&\operatorname{rank}A=n-1,\\
0,&\operatorname{rank}A\le n-2.
\end{cases}
$$

> 题源/归属：经典命题 · 自拟重述

## 题 3.09 行列式的方向导数 {#prob-3-09}

[查看对应解答](#sol-3-09)

设 $\mathbb F=\mathbb R$ 或 $\mathbb C$，$A,H\in\mathbb F^{n\times n}$，并令标量参数 $t\in\mathbb R$。证明
$$
\left.\frac d{dt}\det(A+tH)\right|_{t=0}
=\operatorname{tr}(\operatorname{adj}(A)H).
$$
该公式不要求 $A$ 可逆。

> 题源/归属：经典命题 · 自拟重述

## 题 3.10 det(I+tA) 的前两阶系数 {#prob-3-10}

[查看对应解答](#sol-3-10)

设 $A\in\mathbb C^{n\times n}$。证明
$$
\det(I+tA)=1+t\operatorname{tr}A+\frac{t^2}{2}\big((\operatorname{tr}A)^2-\operatorname{tr}(A^2)\big)+O(t^3).
$$

> 题源/归属：经典命题·自拟重述

## 题 4.08 三个子空间交的维数下界 {#prob-4-08}

[查看对应解答](#sol-4-08)

设 $U,V,W$ 是 $n$ 维空间 $X$ 的子空间。证明
$$
\dim(U\cap V\cap W)
\ge \dim U+\dim V+\dim W-2n.
$$

> 题源/归属：经典命题·自拟重述

## 题 4.09 子空间模律 {#prob-4-09}

[查看对应解答](#sol-4-09)

设 $U,V,W\le X$ 且 $U\subseteq W$。证明
$$
U+(V\cap W)=(U+V)\cap W.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 4.10 两个真子空间不能覆盖全空间 {#prob-4-10}

[查看对应解答](#sol-4-10)

设 $U,W$ 是向量空间 $V$ 的真子空间。证明
$$
U\cup W\ne V.
$$

> 题源/归属：经典命题·自拟重述

## 题 5.08 复合映射的 Sylvester 秩不等式 {#prob-5-08}

[查看对应解答](#sol-5-08)

设 $S:U\to V$、$T:V\to W$，且 $V$ 有限维。证明
$$
\operatorname{rank}(TS)\ge \operatorname{rank}S+\operatorname{rank}T-\dim V.
$$

> 题源/归属：经典命题·自拟重述

## 题 5.09 第一同构定理 {#prob-5-09}

[查看对应解答](#sol-5-09)

设 $T:V\to W$ 为线性映射。证明自然映射
$$
\widetilde T:V/\ker T\to\operatorname{im}T,
\qquad v+\ker T\mapsto Tv
$$
是线性同构。

> 题源/归属：经典命题·自拟重述

## 题 5.10 短正合列的维数可加性 {#prob-5-10}

[查看对应解答](#sol-5-10)

若有限维向量空间构成短正合列
$$
0\longrightarrow U\xrightarrow{\alpha}V\xrightarrow{\beta}W\longrightarrow0,
$$
证明 $\dim V=\dim U+\dim W$。

> 题源/归属：经典命题·自拟重述

## 题 6.08 Woodbury 矩阵恒等式 {#prob-6-08}

[查看对应解答](#sol-6-08)

设 $A$、$C$ 可逆，并假设 $C^{-1}+VA^{-1}U$ 可逆。证明
$$
(A+UCV)^{-1}=A^{-1}-A^{-1}U(C^{-1}+VA^{-1}U)^{-1}VA^{-1}.
$$

> 题源/归属：经典命题·自拟重述

## 题 6.09 半正定分块矩阵的 Schur 补判据 {#prob-6-09}

[查看对应解答](#sol-6-09)

设 $A\succ0$ 且
$$
M=\begin{pmatrix}A&B\\B^T&C\end{pmatrix}
$$
对称。证明
$$
M\succeq0\iff C-B^TA^{-1}B\succeq0.
$$

> 题源/归属：经典命题·自拟重述

## 题 6.10 块上三角矩阵的谱 {#prob-6-10}

[查看对应解答](#sol-6-10)

设
$$
M=\begin{pmatrix}A&B\\0&C\end{pmatrix}
$$
为方阵。证明
$$
\chi_M(\lambda)=\chi_A(\lambda)\chi_C(\lambda),
$$
因此 $M$ 的特征值按代数重数等于 $A,C$ 特征值的并。

> 题源/归属：经典命题·自拟重述

## 题 7.08 有限维空间与双对偶的自然同构 {#prob-7-08}

[查看对应解答](#sol-7-08)

设 $V$ 有限维。定义 $J:V\to V^{**}$ 为
$$
J(v)(\varphi)=\varphi(v).
$$
证明 $J$ 是线性同构。

> 题源/归属：经典命题·自拟重述

## 题 7.09 湮灭子空间的维数 {#prob-7-09}

[查看对应解答](#sol-7-09)

设 $U\le V$，$V$ 有限维，定义
$$
U^0=\{\varphi\in V^*: \varphi|_U=0\}.
$$
证明 $\dim U^0=\dim V-\dim U$，并在自然嵌入 $V\cong V^{**}$ 下证明 $(U^0)^0=U$。

> 题源/归属：经典命题·自拟重述

## 题 7.10 向量与余向量坐标配对的不变性 {#prob-7-10}

[查看对应解答](#sol-7-10)

设旧基到新基的坐标关系为 $x=P x'$。若线性泛函在旧坐标中写成 $\varphi(x)=a^Tx$，证明在新坐标中其系数为 $a'=P^Ta$，并且数值配对保持不变：
$$
a^Tx=(a')^Tx'.
$$

> 题源/归属：经典命题·自拟重述

## 题 8.08 可交换幂等算子的四块分解 {#prob-8-08}

[查看对应解答](#sol-8-08)

设 $P,Q$ 为有限维空间上的可交换幂等算子。证明
$$
V=V_{11}\oplus V_{10}\oplus V_{01}\oplus V_{00},
$$
其中 $V_{ij}=\{x:Px=ix,\ Qx=jx\}$，$i,j\in\{0,1\}$。

> 题源/归属：经典命题·自拟重述

## 题 8.09 两个正交投影之和何时仍为投影 {#prob-8-09}

[查看对应解答](#sol-8-09)

设 $P,Q$ 是有限维内积空间上的正交投影。证明
$$
P+Q\text{ 是正交投影}\iff \operatorname{im}P\perp\operatorname{im}Q.
$$

> 题源/归属：经典命题·自拟重述

## 题 8.10 直和与互补投影的一一对应 {#prob-8-10}

[查看对应解答](#sol-8-10)

证明给定分解 $V=U\oplus W$，存在唯一线性算子 $P$ 满足 $P^2=P$、$\operatorname{im}P=U$、$\ker P=W$；反之每个幂等算子都给出这样的直和分解。

> 题源/归属：经典命题·自拟重述

## 题 9.08 多项式谱映射 {#prob-9-08}

[查看对应解答](#sol-9-08)

设 $p$ 为多项式。证明有限维复矩阵满足
$$
\sigma(p(A))=p(\sigma(A)).
$$

> 题源/归属：经典命题·自拟重述

## 题 9.09 Lagrange 谱投影公式 {#prob-9-09}

[查看对应解答](#sol-9-09)

设 $A\in\mathbb C^{n\times n}$ 有互异特征值 $\lambda_1,\dots,\lambda_m$ 且可对角化。证明
$$
P_j=\prod_{i\ne j}\frac{A-\lambda_iI}{\lambda_j-\lambda_i}
$$
是到 $\lambda_j$ 特征空间的投影，并且 $I=\sum_jP_j$。

> 题源/归属：经典命题 · 自拟重述

## 题 9.10 多项式矩阵函数的迹公式 {#prob-9-10}

[查看对应解答](#sol-9-10)

设 $A\in\mathbb C^{n\times n}$，特征值按代数重数记为 $\lambda_1,\dots,\lambda_n$。证明对任意多项式 $p$，
$$
\operatorname{tr}p(A)=\sum_{i=1}^n p(\lambda_i).
$$

> 题源/归属：经典命题·自拟重述

## 题 10.08 互素因子给出的主分解 {#prob-10-08}

[查看对应解答](#sol-10-08)

设线性算子 $T$ 的最小多项式满足
$$
m_T(x)=p(x)q(x),\qquad \gcd(p,q)=1.
$$
证明
$$
V=\ker p(T)\oplus\ker q(T).
$$

> 题源/归属：经典命题·自拟重述

## 题 10.09 可对角化与平方自由最小多项式 {#prob-10-09}

[查看对应解答](#sol-10-09)

设 $T$ 的最小多项式在底域上分裂。证明
$$
T\text{ 可对角化}\iff m_T(x)\text{ 没有重根}.
$$

> 题源/归属：经典命题·自拟重述

## 题 10.10 有限个可交换可对角化算子的同时对角化 {#prob-10-10}

[查看对应解答](#sol-10-10)

设 $T_1,\dots,T_r$ 是有限维复向量空间上两两可交换且各自可对角化的算子。证明存在一组基，使所有 $T_j$ 同时为对角矩阵。

> 题源/归属：经典命题·自拟重述

## 题 11.08 由最小多项式构造逆矩阵 {#prob-11-08}

[查看对应解答](#sol-11-08)

设 $A$ 的最小多项式为 $m_A(x)$。证明
$$
A\text{ 可逆}\iff m_A(0)\ne0,
$$
且当 $A$ 可逆时存在次数小于 $\deg m_A$ 的多项式 $p$ 使 $A^{-1}=p(A)$。

> 题源/归属：经典命题·自拟重述

## 题 11.09 矩阵指数是常系数系统的基本解 {#prob-11-09}

[查看对应解答](#sol-11-09)

证明
$$
X(t)=e^{tA}:=\sum_{k=0}^\infty\frac{t^kA^k}{k!}
$$
满足 $X'(t)=AX(t)=X(t)A$、$X(0)=I$，并证明这是矩阵初值问题 $Y'=AY$、$Y(0)=I$ 的唯一解。

> 题源/归属：经典命题·自拟重述

## 题 11.10 预解式恒等式与 Neumann 展开 {#prob-11-10}

[查看对应解答](#sol-11-10)

设 $z,w\notin\sigma(A)$。证明预解式恒等式
$$
(zI-A)^{-1}-(wI-A)^{-1}=(w-z)(zI-A)^{-1}(wI-A)^{-1}.
$$
并证明若 $|z|>\|A\|$，则
$$
(zI-A)^{-1}=\frac1z\sum_{k=0}^\infty\frac{A^k}{z^k}.
$$

> 题源/归属：经典命题·自拟重述

## 题 12.08 满列秩矩阵的 QR 分解 {#prob-12-08}

[查看对应解答](#sol-12-08)

设 $A\in\mathbb R^{m\times n}$ 满列秩。证明存在 $Q\in\mathbb R^{m\times n}$ 满足 $Q^TQ=I_n$，以及上三角且对角元正的 $R\in\mathbb R^{n\times n}$，使
$$
A=QR,
$$
并证明在对角元要求为正时分解唯一。

> 题源/归属：经典命题·自拟重述

## 题 12.09 正交矩阵的谱约束 {#prob-12-09}

[查看对应解答](#sol-12-09)

设 $Q\in\mathbb R^{n\times n}$ 满足 $Q^TQ=I$。证明 $|\det Q|=1$，并证明其任一复特征值 $\lambda$ 满足 $|\lambda|=1$。

> 题源/归属：经典命题·自拟重述

## 题 12.10 正交投影定理与最佳逼近 {#prob-12-10}

[查看对应解答](#sol-12-10)

设 $M$ 是有限维内积空间 $V$ 的子空间。证明对每个 $x\in V$ 存在唯一 $p\in M$ 使
$$
\|x-p\|=\min_{y\in M}\|x-y\|,
$$
且其特征是 $x-p\perp M$。

> 题源/归属：经典命题·自拟重述

## 题 13.08 最小二乘的正交分解 {#prob-13-08}

[查看对应解答](#sol-13-08)

设 $A\in\mathbb F^{m\times n}$。证明对任意 $b\in\mathbb F^m$，存在唯一分解
$$
b=b_\parallel+b_\perp,
\qquad b_\parallel\in\operatorname{im}A,
\quad b_\perp\in\ker A^*,
$$
并证明 $x$ 是最小二乘解当且仅当 $Ax=b_\parallel$。

> 题源/归属：经典命题·自拟重述

## 题 13.09 岭回归的唯一解 {#prob-13-09}

[查看对应解答](#sol-13-09)

设 $A\in\mathbb R^{m\times n}$、$b\in\mathbb R^m$、$\lambda>0$。证明函数
$$
F(x)=\|Ax-b\|_2^2+\lambda\|x\|_2^2
$$
有唯一极小点
$$
x_*=(A^TA+\lambda I)^{-1}A^Tb.
$$

> 题源/归属：经典命题·自拟重述

## 题 13.10 满行秩约束下的最小范数解 {#prob-13-10}

[查看对应解答](#sol-13-10)

设 $C\in\mathbb R^{m\times n}$ 满行秩且 $Cx=d$ 可解。证明满足约束的最小欧氏范数解为
$$
x_*=C^T(CC^T)^{-1}d.
$$

> 题源/归属：经典命题·自拟重述

## 题 14.08 Courant--Fischer 极小极大原理 {#prob-14-08}

[查看对应解答](#sol-14-08)

设实对称矩阵 $A$ 的特征值按
$$
\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_n
$$
排列。证明
$$
\lambda_k=
\max_{\dim S=k}\ \min_{0\ne x\in S}\frac{x^TAx}{x^Tx}.
$$

> 题源/归属：经典命题·自拟重述

## 题 14.09 Weyl 极端特征值和不等式 {#prob-14-09}

[查看对应解答](#sol-14-09)

设 $A,B$ 为 $n\times n$ Hermitian 矩阵。证明
$$
\lambda_{\max}(A+B)\le\lambda_{\max}(A)+\lambda_{\max}(B),
$$
以及
$$
\lambda_{\min}(A+B)\ge\lambda_{\min}(A)+\lambda_{\min}(B).
$$

> 题源/归属：经典命题·自拟重述

## 题 14.10 对称矩阵多项式的算子范数 {#prob-14-10}

[查看对应解答](#sol-14-10)

设 $A$ 实对称、$p$ 为实多项式。证明
$$
\|p(A)\|_2=\max_{\lambda\in\sigma(A)}|p(\lambda)|.
$$

> 题源/归属：经典命题·自拟重述

## 题 15.08 严格凸二次函数的唯一极小点 {#prob-15-08}

[查看对应解答](#sol-15-08)

设 $A\succ0$、$b\in\mathbb R^n$。证明
$$
f(x)=\frac12x^TAx+b^Tx+c
$$
有唯一全局极小点 $x_*=-A^{-1}b$。

> 题源/归属：经典命题·自拟重述

## 题 15.09 广义迹--行列式 AM--GM {#prob-15-09}

[查看对应解答](#sol-15-09)

设 $A,B\succ0$ 为 $n\times n$ Hermitian 正定矩阵。证明
$$
\frac1n\operatorname{tr}(A^{-1}B)
\ge\left(\frac{\det B}{\det A}\right)^{1/n}.
$$

> 题源/归属：经典命题·自拟重述

## 题 15.10 log det 沿正定直线的凹性 {#prob-15-10}

[查看对应解答](#sol-15-10)

设 $A\succ0$、$H$ 对称，且区间内 $A+tH\succ0$。令
$$
f(t)=\log\det(A+tH).
$$
证明 $f''(t)\le0$。

> 题源/归属：经典命题·自拟重述

## 题 16.08 矩形矩阵的极分解 {#prob-16-08}

[查看对应解答](#sol-16-08)

设 $A\in\mathbb C^{m\times n}$，令 $H=(A^*A)^{1/2}$。证明存在部分等距算子 $U$ 使
$$
A=UH,
$$
并且 $U$ 在 $(\ker A)^\perp$ 上唯一。

> 题源/归属：经典命题 · 自拟重述

## 题 16.09 谱范数、Frobenius 范数与核范数 {#prob-16-09}

[查看对应解答](#sol-16-09)

设矩阵 $A$ 的非零奇异值为 $\sigma_1\ge\cdots\ge\sigma_r>0$。证明
$$
\|A\|_2\le\|A\|_F\le\|A\|_*,
$$
其中 $\|A\|_*=\sum_i\sigma_i$，并证明
$$
\|A\|_F\le\sqrt r\,\|A\|_2,
\qquad
\|A\|_*\le\sqrt r\,\|A\|_F.
$$

> 题源/归属：经典命题·自拟重述

## 题 16.10 奇异值的极小极大表征 {#prob-16-10}

[查看对应解答](#sol-16-10)

设 $A\in\mathbb C^{m\times n}$，奇异值按
$\sigma_1\ge\cdots\ge\sigma_n\ge0$ 排列（必要时补零）。证明
$$
\sigma_k=
\min_{\dim S=n-k+1}\ \max_{\substack{x\in S\\\|x\|=1}}\|Ax\|.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 17.08 幂零矩阵的核维数完全决定 Jordan 型 {#prob-17-08}

[查看对应解答](#sol-17-08)

设 $N,M$ 为同阶幂零复矩阵。证明：$N$ 与 $M$ 相似当且仅当对每个 $k\ge1$，
$$
\dim\ker N^k=\dim\ker M^k.
$$

> 题源/归属：经典命题·自拟重述

## 题 17.09 Jordan 块大小的二阶差公式 {#prob-17-09}

[查看对应解答](#sol-17-09)

设 $N$ 幂零，$d_k=\dim\ker N^k$，并约定 $d_0=0$。证明大小恰为 $k$ 的 Jordan 块个数为
$$
2d_k-d_{k-1}-d_{k+1}.
$$

> 题源/归属：经典命题·自拟重述

## 题 17.10 解析函数作用于 Jordan 块 {#prob-17-10}

[查看对应解答](#sol-17-10)

设 $J=\lambda I+N$，$N^m=0$，并设 $f$ 在 $\lambda$ 的某邻域解析。按 $f$ 在 $\lambda$ 处的 Taylor 级数（等价地，解析矩阵函数演算）定义 $f(J)$。证明
$$
f(J)=\sum_{r=0}^{m-1}\frac{f^{(r)}(\lambda)}{r!}N^r.
$$

> 题源/归属：经典命题·自拟重述

## 题 18.08 对称双线性型的根空间 {#prob-18-08}

[查看对应解答](#sol-18-08)

设 $A=A^T\in\mathbb F^{n\times n}$，并定义对称双线性型
$$
B(x,y)=x^TAy.
$$
定义根空间
$$
\operatorname{rad}B=\{x:B(x,y)=0\ \forall y\}.
$$
证明
$$
\operatorname{rad}B=\ker A,
\qquad
\dim\operatorname{rad}B=n-\operatorname{rank}A.
$$

> 题源/归属：经典命题·自拟重述

## 题 18.09 非退化对称型与对偶同构 {#prob-18-09}

[查看对应解答](#sol-18-09)

设 $B$ 是有限维空间 $V$ 上的双线性型。定义
$$
\Phi_B:V\to V^*,\qquad \Phi_B(x)=B(x,\cdot).
$$
证明 $B$ 非退化当且仅当 $\Phi_B$ 是同构。

> 题源/归属：经典命题·自拟重述

## 题 18.10 实斜对称矩阵非零奇异值的偶重性 {#prob-18-10}

[查看对应解答](#sol-18-10)

设 $A^T=-A$ 为实矩阵。证明每个非零奇异值的代数重数都是偶数，并再次推出 $\operatorname{rank}A$ 为偶数。

> 题源/归属：经典命题·自拟重述

## 题 19.08 可逆矩阵对范数的双边控制 {#prob-19-08}

[查看对应解答](#sol-19-08)

设 $A$ 可逆，证明对所有 $x$，
$$
\frac1{\|A^{-1}\|_2}\|x\|_2\le\|Ax\|_2\le\|A\|_2\|x\|_2.
$$
并说明最佳常数分别是最小和最大奇异值。

> 题源/归属：经典命题·自拟重述

## 题 19.09 到奇异矩阵集合的二范数距离 {#prob-19-09}

[查看对应解答](#sol-19-09)

设 $A\in\mathbb C^{n\times n}$ 可逆。证明
$$
\min\{\|E\|_2:A+E\text{ 奇异}\}
=\sigma_{\min}(A)
=\frac1{\|A^{-1}\|_2}.
$$

> 题源/归属：经典命题·自拟重述

## 题 19.10 Bauer--Fike 扰动定理 {#prob-19-10}

[查看对应解答](#sol-19-10)

设 $A=V\Lambda V^{-1}$ 可对角化，$E$ 任意。证明 $A+E$ 的每个特征值 $\mu$ 都满足
$$
\min_{\lambda\in\sigma(A)}|\mu-\lambda|
\le \kappa_2(V)\,\|E\|_2.
$$

> 题源/归属：经典命题·自拟重述

## 题 20.08 重心坐标的仿射不变性 {#prob-20-08}

[查看对应解答](#sol-20-08)

设 $p_0,\dots,p_k$ 仿射无关，且
$$
x=\sum_{i=0}^k\lambda_i p_i,
\qquad \sum_i\lambda_i=1.
$$
证明对任意仿射映射 $F(y)=Ay+b$，有
$$
F(x)=\sum_{i=0}^k\lambda_iF(p_i).
$$

> 题源/归属：经典命题·自拟重述

## 题 20.09 仿射映射由 n+1 个点唯一确定 {#prob-20-09}

[查看对应解答](#sol-20-09)

设 $p_0,\dots,p_n\in\mathbb R^n$ 仿射无关。证明任意指定 $q_0,\dots,q_n\in\mathbb R^m$ 后，存在唯一仿射映射 $F:\mathbb R^n\to\mathbb R^m$ 满足 $F(p_i)=q_i$。

> 题源/归属：经典命题·自拟重述

## 题 20.10 仿射像的维数 {#prob-20-10}

[查看对应解答](#sol-20-10)

设仿射子空间 $M=x_0+U$，仿射映射 $F(x)=Ax+b$。证明
$$
F(M)=F(x_0)+A(U),
$$
因此
$$
\dim F(M)=\operatorname{rank}(A|_U).
$$

> 题源/归属：经典命题·自拟重述

## 题 21.08 平行平面的距离 {#prob-21-08}

[查看对应解答](#sol-21-08)

设两个平行平面为
$$
\Pi_1:n\cdot x=d_1,
\qquad
\Pi_2:n\cdot x=d_2,
\qquad n\ne0.
$$
证明它们的距离为
$$
\frac{|d_1-d_2|}{\|n\|}.
$$

> 题源/归属：经典命题·自拟重述

## 题 21.09 直线在平面上的正交投影方向 {#prob-21-09}

[查看对应解答](#sol-21-09)

设直线方向向量为 $v\ne0$，平面法向量为 $n\ne0$。证明 $v$ 在该平面方向空间上的正交投影为
$$
v_\parallel=v-\frac{n\cdot v}{\|n\|^2}n.
$$
说明何时投影直线退化为一点。

> 题源/归属：经典命题·自拟重述

## 题 21.10 过直线与外点的唯一平面 {#prob-21-10}

[查看对应解答](#sol-21-10)

设空间直线 $L:r=r_0+tv$，并给定点 $p\notin L$。证明存在唯一平面包含 $L$ 与 $p$，其法向可取
$$
n=v\times(p-r_0).
$$

> 题源/归属：经典命题 · 自拟重述

## 题 22.08 点到仿射子空间的投影公式 {#prob-22-08}

[查看对应解答](#sol-22-08)

设 $M=x_0+\operatorname{col}A$，其中 $A\in\mathbb R^{n\times r}$ 满列秩。证明点 $b$ 到 $M$ 的距离平方为
$$
\|(I-P)(b-x_0)\|^2,
\qquad
P=A(A^TA)^{-1}A^T.
$$

> 题源/归属：经典命题·自拟重述

## 题 22.09 平行仿射子空间之间的距离 {#prob-22-09}

[查看对应解答](#sol-22-09)

设 $M_1=a+U$、$M_2=b+U$ 是两个平行仿射子空间。证明
$$
\operatorname{dist}(M_1,M_2)=\|P_{U^\perp}(a-b)\|.
$$

> 题源/归属：经典命题·自拟重述

## 题 22.10 两个非零子空间的第一主夹角 {#prob-22-10}

[查看对应解答](#sol-22-10)

设 $U,V\subset\mathbb R^n$ 均为非零子空间，令 $Q_U,Q_V$ 的列分别为 $U,V$ 的标准正交基。定义第一主夹角 $\theta\in[0,\pi/2]$ 为
$$
\cos\theta=
\max_{\substack{u\in U,v\in V\\\|u\|=\|v\|=1}}|u^Tv|.
$$
证明
$$
\cos\theta=\|Q_U^TQ_V\|_2.
$$

> 题源/归属：经典命题·自拟重述

## 题 23.08 抛物线的焦点-准线定义 {#prob-23-08}

[查看对应解答](#sol-23-08)

设焦点为 $F=(p,0)$，准线为 $x=-p$，其中 $p>0$。证明与焦点到准线距离相等的点轨迹为
$$
y^2=4px.
$$

> 题源/归属：经典命题·自拟重述

## 题 23.09 双曲线的焦点距离差 {#prob-23-09}

[查看对应解答](#sol-23-09)

设双曲线
$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1,
\qquad c^2=a^2+b^2,
$$
焦点为 $F_\pm=(\pm c,0)$。证明右支上任一点 $P$ 满足
$$
|PF_-|-|PF_+|=2a.
$$

> 题源/归属：经典命题·自拟重述

## 题 23.10 一般中心圆锥曲线的切线公式 {#prob-23-10}

[查看对应解答](#sol-23-10)

设平面曲线由
$$
F(x)=x^TQx-1=0
$$
给出，其中 $Q$ 为可逆对称 $2\times2$ 矩阵。若 $p$ 在曲线上，证明切线为
$$
p^TQx=1.
$$

> 题源/归属：经典命题·自拟重述

## 题 24.08 二次曲线的正交-平移标准化 {#prob-24-08}

[查看对应解答](#sol-24-08)

设实二次曲线写成
$$
x^TQx+2g^Tx+c=0,
$$
其中 $Q=Q^T$。说明通过正交变换和平移，总能把方程化到无交叉项且至多含一个一次项的形式。

> 题源/归属：经典命题·自拟重述

## 题 24.09 平移后二次曲线系数的变换 {#prob-24-09}

[查看对应解答](#sol-24-09)

设
$$
F(x)=x^TQx+2g^Tx+c,
$$
其中 $Q=Q^T$。作平移 $x=y+h$。证明新表达式为
$$
F(y+h)=y^TQy+2(Qh+g)^Ty+F(h).
$$
并由此说明平移消去线性项的充要条件是 $Qh=-g$。

> 题源/归属：经典命题·自拟重述

## 题 24.10 中心二次曲线的实点分类 {#prob-24-10}

[查看对应解答](#sol-24-10)

设平移后二维二次曲线写成
$$
y^TQy=\rho,
$$
其中 $Q$ 为可逆实对称矩阵。根据 $Q$ 的惯性与 $\rho$ 的符号分类其实点集合。

> 题源/归属：经典命题 · 自拟重述

## 题 25.08 椭球的法线方程 {#prob-25-08}

[查看对应解答](#sol-25-08)

设 $Q\succ0$，椭球为 $x^TQx=1$。若 $p$ 在椭球上，证明其法线方向为 $Qp$，法线可写为
$$
x=p+tQp.
$$

> 题源/归属：经典命题·自拟重述

## 题 25.09 二次锥的生成线性质 {#prob-25-09}

[查看对应解答](#sol-25-09)

设 $Q$ 为实对称矩阵，考虑锥面
$$
\mathcal C=\{x:x^TQx=0\}.
$$
证明若 $x\in\mathcal C$，则整条直线 $\{tx:t\in\mathbb R\}$ 都在 $\mathcal C$ 上；并说明锥面的方向完全由它与单位球面的交决定。

> 题源/归属：经典命题·自拟重述

## 题 25.10 椭球的平面截面仍为椭圆 {#prob-25-10}

[查看对应解答](#sol-25-10)

设 $A\succ0$，椭球 $E=\{x:x^TAx=1\}\subset\mathbb R^3$。证明任一与 $E$ 相交但不相切的平面，其截线是一条椭圆。

> 题源/归属：经典命题·自拟重述

## 题 26.08 仿射变换保持重心 {#prob-26-08}

[查看对应解答](#sol-26-08)

设点 $p_1,\dots,p_m$ 的重心为
$$
g=\frac1m\sum_{i=1}^mp_i.
$$
证明任意仿射映射 $F(x)=Ax+b$ 都满足
$$
F(g)=\frac1m\sum_{i=1}^mF(p_i).
$$

> 题源/归属：经典命题·自拟重述

## 题 26.09 单纯形重心坐标的体积比公式 {#prob-26-09}

[查看对应解答](#sol-26-09)

设 $p_0,\dots,p_n$ 仿射无关，$x=\sum_{i=0}^n\lambda_ip_i$、$\sum_i\lambda_i=1$。证明 $\lambda_i$ 等于把顶点 $p_i$ 替换为 $x$ 后所得有向单纯形体积与原有向体积之比。

> 题源/归属：经典命题·自拟重述

## 题 26.10 仿射变换保持平行四边形 {#prob-26-10}

[查看对应解答](#sol-26-10)

设 $F(x)=Ax+b$ 为仿射映射。若四点满足
$$
p+r=q+s,
$$
即它们按适当顺序构成平行四边形，证明
$$
F(p)+F(r)=F(q)+F(s).
$$

> 题源/归属：经典命题·自拟重述

## 题 27.08 广义 Courant--Fischer 原理 {#prob-27-08}

[查看对应解答](#sol-27-08)

设 $A=A^T$、$B\succ0$，广义特征值按
$$
\lambda_1\ge\cdots\ge\lambda_n
$$
排列。证明
$$
\lambda_k
=\max_{\dim S=k}\ \min_{0\ne x\in S}\frac{x^TAx}{x^TBx}.
$$

> 题源/归属：经典命题·自拟重述

## 题 27.09 广义特征值的乘积公式 {#prob-27-09}

[查看对应解答](#sol-27-09)

设 $A=A^T$、$B\succ0$，并令 $\lambda_1,\dots,\lambda_n$ 为广义特征方程
$$
Ax=\lambda Bx
$$
的全部特征值（计重数）。证明
$$
\prod_{i=1}^n\lambda_i=\frac{\det A}{\det B}.
$$

> 题源/归属：经典命题·自拟重述

## 题 27.10 广义特征向量的 B-正交性 {#prob-27-10}

[查看对应解答](#sol-27-10)

设 $A=A^T$、$B\succ0$。若
$$
Av_i=\lambda_iBv_i,
\qquad
Av_j=\lambda_jBv_j,
\qquad
\lambda_i\ne\lambda_j,
$$
证明
$$
v_i^TBv_j=0.
$$

> 题源/归属：经典命题·自拟重述

## 题 28.08 Gram--Schmidt 的体积连乘公式 {#prob-28-08}

[查看对应解答](#sol-28-08)

设 $1\le k\le n$，$v_1,\dots,v_k\in\mathbb R^n$。依次作 Gram--Schmidt 正交化，并把
$$
w_j
=v_j-P_{\operatorname{span}\{v_1,\dots,v_{j-1}\}}v_j
$$
定义为第 $j$ 步的正交残差（即使 $w_j=0$ 也保留此定义）。证明
$$
\operatorname{Vol}_k(v_1,\dots,v_k)
=\prod_{j=1}^k\|w_j\|.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 28.09 线性变换的 n 维体积缩放 {#prob-28-09}

[查看对应解答](#sol-28-09)

设 $A\in\mathbb R^{n\times n}$。证明任意由向量 $v_1,\dots,v_n$ 生成的平行多面体在 $A$ 下的有向体积乘以 $\det A$，无向体积乘以 $|\det A|$。

> 题源/归属：经典命题·自拟重述

## 题 28.10 单纯形重心最小化平方距离和 {#prob-28-10}

[查看对应解答](#sol-28-10)

设 $p_0,\dots,p_n\in\mathbb R^d$，其重心为
$$
g=\frac1{n+1}\sum_{i=0}^np_i.
$$
证明对任意 $x\in\mathbb R^d$，
$$
\sum_{i=0}^n\|x-p_i\|^2
=\sum_{i=0}^n\|g-p_i\|^2+(n+1)\|x-g\|^2,
$$
从而 $g$ 唯一最小化到各顶点的平方距离和。

> 题源/归属：经典命题·自拟重述

## 题 29.08 La Hire 极点-极线互反定理 {#prob-29-08}

[查看对应解答](#sol-29-08)

设非退化圆锥曲线由对称可逆矩阵 $C$ 给出。点 $p$ 的极线定义为
$$
\ell_p=Cp.
$$
证明对任意点 $p,q$，
$$
q\in\ell_p\iff p\in\ell_q.
$$

> 题源/归属：经典命题·自拟重述

## 题 29.09 射影变换保持点线关联 {#prob-29-09}

[查看对应解答](#sol-29-09)

在射影平面中，设可逆矩阵 $H$ 作用于点的齐次坐标 $p$，即 $p'\sim Hp$。证明直线齐次坐标应按
$$
\ell'\sim H^{-T}\ell
$$
变换，并由此证明关联关系 $\ell^Tp=0$ 被保持。

> 题源/归属：经典命题·自拟重述

## 题 29.10 两实切点的切点弦与极线 {#prob-29-10}

[查看对应解答](#sol-29-10)

设非退化实射影圆锥曲线为
$$
X^TCX=0,\qquad C=C^T\text{ 可逆}.
$$
若从实点 $p$ 可作两条不同的实切线，切点为 $x_1,x_2$，证明
$x_1,x_2$ 都位于 $p$ 的极线
$$
p^TCX=0
$$
上，因此该极线就是两切点连线。

> 题源/归属：经典命题 · 自拟重述

## 题 30.08 带线性项的等式约束二次规划 {#prob-30-08}

[查看对应解答](#sol-30-08)

设 $Q\succ0$，$C\in\mathbb R^{m\times n}$ 满行秩。求
$$
\min_x\left(\frac12x^TQx+c^Tx\right)
\quad\text{s.t.}\quad Cx=d,
$$
并给出唯一极小点的显式公式。

> 题源/归属：经典命题·自拟重述

## 题 30.09 椭球上线性函数的极值 {#prob-30-09}

[查看对应解答](#sol-30-09)

设 $A\succ0$、$c\ne0$。求约束
$$
x^TAx\le1
$$
下线性函数 $c^Tx$ 的最大值与唯一最大点。

> 题源/归属：经典命题·自拟重述

## 题 30.10 PCA 在正交坐标变换下的协变性 {#prob-30-10}

[查看对应解答](#sol-30-10)

设随机向量 $x\in\mathbb R^n$ 的均值为 $\mu$、协方差矩阵为
$$
C=\mathbb E[(x-\mu)(x-\mu)^T]\succeq0.
$$
作正交坐标变换
$$
x'=Qx,\qquad Q^TQ=I.
$$
证明新协方差矩阵为
$$
C'=QCQ^T,
$$
并说明若 $u$ 是 $C$ 的主成分方向，则 $Qu$ 是 $C'$ 的对应主成分方向，且对应方差保持不变。

> 题源/归属：经典命题 · 自拟重述

# 进阶训练第五辑完整解答

## 题 1.08 双边矩阵方程的向量化 {#sol-1-08}

[返回对应试题](#prob-1-08)

**完整解答**

把 $X$ 的各列依次堆叠成 $\operatorname{vec}X$。先有
$$
\operatorname{vec}(AX)=(I_p\otimes A)\operatorname{vec}X.
$$
再观察右乘 $B$ 只在列之间作线性组合，得到
$$
\operatorname{vec}(XB)=(B^T\otimes I_n)\operatorname{vec}X.
$$
复合两式并用 Kronecker 乘积混合乘法规则，
$$
\operatorname{vec}(AXB)=(B^T\otimes A)\operatorname{vec}X.
$$
因此 $AXB=C$ 等价于
$$
(B^T\otimes A)x=\operatorname{vec}C,
$$
其中 $x=\operatorname{vec}X$。故其可解性恰由增广矩阵的秩判据决定。

## 题 1.09 对角化情形的 Sylvester 方程 {#sol-1-09}

[返回对应试题](#prob-1-09)

**完整解答**

令 $Y=P^{-1}XQ$、$D=P^{-1}CQ$。原方程化为
$$
\Lambda Y-Y\Gamma=D.
$$
若 $\Lambda=\operatorname{diag}(\lambda_i)$、$\Gamma=\operatorname{diag}(\mu_j)$，则逐项为
$$
(\lambda_i-\mu_j)y_{ij}=d_{ij}.
$$
谱不相交保证每个 $\lambda_i-\mu_j\ne0$，故
$$
y_{ij}=\frac{d_{ij}}{\lambda_i-\mu_j}
$$
唯一确定。最后 $X=PYQ^{-1}$，所以解存在且唯一。

## 题 1.10 对角矩阵交换子方程 {#sol-1-10}

[返回对应试题](#prob-1-10)

**完整解答**

逐项计算
$$
(DX-XD)_{ij}=(\lambda_i-\lambda_j)x_{ij}.
$$
当 $i=j$ 时左边恒为 $0$，故必要条件是 $b_{ii}=0$。若该条件成立，则对 $i\ne j$ 可唯一取
$$
x_{ij}=\frac{b_{ij}}{\lambda_i-\lambda_j}.
$$
而对角元 $x_{ii}$ 完全自由。因此可解当且仅当 $B$ 的对角元全为零；全部解由上述非对角元和任意对角矩阵组成。

## 题 2.08 乘积秩的核像精确公式 {#sol-2-08}

[返回对应试题](#prob-2-08)

**完整解答**

把 $A$ 限制到 $\operatorname{im}B$ 上：
$$
A|_{\operatorname{im}B}:\operatorname{im}B\to W.
$$
其像正是 $\operatorname{im}(AB)$，其核为 $\ker A\cap\operatorname{im}B$。对这个限制映射应用秩-零度定理：
$$
\dim\operatorname{im}B
=\dim(\ker A\cap\operatorname{im}B)+\operatorname{rank}(AB).
$$
移项即得。

## 题 2.09 拼接矩阵的投影秩公式 {#sol-2-09}

[返回对应试题](#prob-2-09)

**完整解答**

将每个 $B$ 的列分解为
$$
B=PB+(I-P)B,
$$
其中 $PB$ 的列全在 $\operatorname{col}A$ 中，而 $(I-P)B$ 的列全在 $(\operatorname{col}A)^\perp$ 中。因此
$$
\operatorname{col}[A\ B]
=\operatorname{col}A\oplus \operatorname{col}((I-P)B).
$$
这是正交直和，故维数相加，得到所述秩公式。

## 题 2.10 Kronecker 乘积的秩 {#sol-2-10}

[返回对应试题](#prob-2-10)

**完整解答**

存在可逆矩阵 $P,Q,R,S$ 使
$$
PAQ=\begin{pmatrix}I_r&0\\0&0\end{pmatrix},\qquad
RBS=\begin{pmatrix}I_s&0\\0&0\end{pmatrix},
$$
其中 $r=\operatorname{rank}A$、$s=\operatorname{rank}B$。又
$$
(P\otimes R)(A\otimes B)(Q\otimes S)
=(PAQ)\otimes(RBS).
$$
左右乘可逆矩阵不改变秩，而右边经适当排列就是一个含 $I_{rs}$ 的标准秩矩阵，所以其秩为 $rs$。

## 题 3.08 伴随矩阵的秩分类 {#sol-3-08}

[返回对应试题](#prob-3-08)

**完整解答**

若 $A$ 可逆，则 $\operatorname{adj}A=(\det A)A^{-1}$，秩为 $n$。若 $\operatorname{rank}A\le n-2$，所有 $(n-1)$ 阶子式均为零，所以 $\operatorname{adj}A=0$。若 $\operatorname{rank}A=n-1$，至少一个 $(n-1)$ 阶子式非零，故 $\operatorname{adj}A\ne0$；又由 $A\operatorname{adj}A=(\det A)I=0$，$\operatorname{im}(\operatorname{adj}A)\subseteq\ker A$，而 $\dim\ker A=1$，因此其秩恰为 $1$。

## 题 3.09 行列式的方向导数 {#sol-3-09}

[返回对应试题](#prob-3-09)

**完整解答**

把 $A$、$H$ 的列分别记为 $a_j,h_j$。行列式对列多线性，因此 $\det(A+tH)$ 的一次项来自恰好把一列 $a_j$ 换成 $h_j$ 的各项之和。按第 $j$ 列展开，每一项等于 $\sum_i C_{ij}(A)h_{ij}$。把所有 $i,j$ 求和得到
$$
\sum_{i,j}C_{ij}(A)h_{ij}
=\operatorname{tr}(\operatorname{adj}(A)H),
$$
其中 $\operatorname{adj}(A)_{ji}=C_{ij}(A)$。因此得到所述方向导数公式。

## 题 3.10 det(I+tA) 的前两阶系数 {#sol-3-10}

[返回对应试题](#prob-3-10)

**完整解答**

设 $A$ 的特征值按代数重数记为 $\lambda_1,\dots,\lambda_n$。则
$$
\det(I+tA)=\prod_{i=1}^n(1+t\lambda_i).
$$
一次项系数为 $\sum_i\lambda_i=\operatorname{tr}A$。二次项系数为
$$
\sum_{i<j}\lambda_i\lambda_j
=\frac12\left[\left(\sum_i\lambda_i\right)^2-\sum_i\lambda_i^2\right]
=\frac12\big((\operatorname{tr}A)^2-\operatorname{tr}(A^2)\big).
$$
余下均为三次及以上项。

## 题 4.08 三个子空间交的维数下界 {#sol-4-08}

[返回对应试题](#prob-4-08)

**完整解答**

先对 $U,V$ 应用二子空间维数下界：
$$
\dim(U\cap V)\ge\dim U+\dim V-n.
$$
再把 $U\cap V$ 与 $W$ 看作 $X$ 的两个子空间，得到
$$
\begin{aligned}
\dim(U\cap V\cap W)
&\ge \dim(U\cap V)+\dim W-n\\
&\ge \dim U+\dim V+\dim W-2n.
\end{aligned}
$$
当右端为负时该估计当然仍成立，因为左端非负。

## 题 4.09 子空间模律 {#sol-4-09}

[返回对应试题](#prob-4-09)

**完整解答**

左侧显然包含于 $U+V$，又因 $U\subseteq W$ 且 $V\cap W\subseteq W$，故左侧包含于右侧。反之若 $x\in(U+V)\cap W$，写 $x=u+v$，其中 $u\in U,v\in V$。因为 $x,u\in W$，所以 $v=x-u\in W$，故 $v\in V\cap W$，从而 $x\in U+(V\cap W)$。

## 题 4.10 两个真子空间不能覆盖全空间 {#sol-4-10}

[返回对应试题](#prob-4-10)

**完整解答**

若 $U\subseteq W$，则并集就是 $W\ne V$；其余情形可取 $u\in U\setminus W$、$w\in W\setminus U$。若 $u+w\in U$，则 $w=(u+w)-u\in U$，矛盾；若 $u+w\in W$，则 $u=(u+w)-w\in W$，也矛盾。因此 $u+w$ 不在并集中，故并集不能覆盖 $V$。

## 题 5.08 复合映射的 Sylvester 秩不等式 {#sol-5-08}

[返回对应试题](#prob-5-08)

**完整解答**

由题 2.08 的精确公式，
$$
\operatorname{rank}(TS)=\operatorname{rank}S-\dim(\ker T\cap\operatorname{im}S).
$$
交空间维数至多 $\dim\ker T=\dim V-\operatorname{rank}T$，所以
$$
\operatorname{rank}(TS)\ge \operatorname{rank}S-(\dim V-\operatorname{rank}T),
$$
即所需不等式。

## 题 5.09 第一同构定理 {#sol-5-09}

[返回对应试题](#prob-5-09)

**完整解答**

若 $v-v'\in\ker T$，则 $Tv=Tv'$，故定义良好。它显然线性且满射到 $\operatorname{im}T$。若 $\widetilde T(v+\ker T)=0$，则 $Tv=0$，于是 $v\in\ker T$，从而该陪集为零。故 $\widetilde T$ 也是单射，因而为同构。

## 题 5.10 短正合列的维数可加性 {#sol-5-10}

[返回对应试题](#prob-5-10)

**完整解答**

正合性给 $\alpha$ 单射、$\beta$ 满射，且
$$
\operatorname{im}\alpha=\ker\beta.
$$
因此 $\dim\ker\beta=\dim U$，而 $\operatorname{rank}\beta=\dim W$。对 $\beta$ 用秩-零度定理：
$$
\dim V=\dim\ker\beta+\operatorname{rank}\beta=\dim U+\dim W.
$$

## 题 6.08 Woodbury 矩阵恒等式 {#sol-6-08}

[返回对应试题](#prob-6-08)

**完整解答**

记右端为 $R$，令 $K=C^{-1}+VA^{-1}U$。直接乘法：
$$
(A+UCV)R
=I+UCVA^{-1}-U K^{-1}VA^{-1}-UCVA^{-1}U K^{-1}VA^{-1}.
$$
把后三项右侧共同提出 $VA^{-1}$，并用
$$
I+CV A^{-1}U=C(C^{-1}+VA^{-1}U)=CK,
$$
可见它们恰好相消，故 $(A+UCV)R=I$。有限维方阵有右逆即有逆，因此 $R$ 就是逆矩阵。

## 题 6.09 半正定分块矩阵的 Schur 补判据 {#sol-6-09}

[返回对应试题](#prob-6-09)

**完整解答**

对任意 $x,y$ 配方：
$$
\begin{aligned}
\binom{x}{y}^TM\binom{x}{y}
&=(x+A^{-1}By)^TA(x+A^{-1}By)\\
&\quad+y^T(C-B^TA^{-1}B)y.
\end{aligned}
$$
若 Schur 补半正定，右侧显然非负。反之若 $M\succeq0$，取 $x=-A^{-1}By$，第一项为零，于是对所有 $y$ 有
$$
y^T(C-B^TA^{-1}B)y\ge0.
$$
故 Schur 补半正定。

## 题 6.10 块上三角矩阵的谱 {#sol-6-10}

[返回对应试题](#prob-6-10)

**完整解答**

有
$$
\lambda I-M=
\begin{pmatrix}\lambda I-A&-B\\0&\lambda I-C\end{pmatrix}.
$$
块上三角矩阵的行列式等于对角块行列式之积，故
$$
\det(\lambda I-M)=\det(\lambda I-A)\det(\lambda I-C).
$$
这就是特征多项式分解；关于代数重数的结论随即得到。

## 题 7.08 有限维空间与双对偶的自然同构 {#sol-7-08}

[返回对应试题](#prob-7-08)

**完整解答**

线性显然。若 $J(v)=0$，则所有 $\varphi\in V^*$ 都满足 $\varphi(v)=0$。若 $v\ne0$，可把 $v$ 扩成一组基并取对应对偶基中的函数使其在 $v$ 上取值 $1$，矛盾。因此 $J$ 单射。又有限维时
$$
\dim V^{**}=\dim V^*=\dim V,
$$
同维单射必为同构。

## 题 7.09 湮灭子空间的维数 {#sol-7-09}

[返回对应试题](#prob-7-09)

**完整解答**

取 $U$ 的基并扩充成 $V$ 的基。相应对偶基中，恰有那些对应补基向量的对偶函数在 $U$ 上全为零，因此
$$
\dim U^0=\dim V-\dim U.
$$
显然 $U\subseteq(U^0)^0$。而
$$
\dim (U^0)^0=\dim V-\dim U^0=\dim U,
$$
于是包含关系必为等号。

## 题 7.10 向量与余向量坐标配对的不变性 {#sol-7-10}

[返回对应试题](#prob-7-10)

**完整解答**

代入 $x=Px'$：
$$
\varphi(x)=a^TPx'=(P^Ta)^Tx'.
$$
故新坐标系数恰为 $a'=P^Ta$。于是
$$
a^Tx=a^TPx'=(P^Ta)^Tx'=(a')^Tx'.
$$
这说明向量坐标与余向量坐标按互为对偶的规则变换，从而评价配对与所选基无关。

## 题 8.08 可交换幂等算子的四块分解 {#sol-8-08}

[返回对应试题](#prob-8-08)

**完整解答**

因为 $P,Q$ 可交换，四个算子
$$
PQ,\quad P(I-Q),\quad (I-P)Q,\quad (I-P)(I-Q)
$$
两两乘积为零，且它们的和为 $I$。对任意 $x$，令四个分量分别为这四个算子作用于 $x$，便得到所需分解；每个分量显然属于相应的 $V_{ij}$。

若四个分量之和为零，对该等式依次施加上述四个幂等算子，就分别取出各分量，故每个分量都为零，因而和是直和。

## 题 8.09 两个正交投影之和何时仍为投影 {#sol-8-09}

[返回对应试题](#prob-8-09)

**完整解答**

若两像正交，则 $PQ=QP=0$，故
$$
(P+Q)^2=P+Q,
$$
且 $P+Q$ 自伴，因此为正交投影。反之若 $P+Q$ 为正交投影，则
$$
P+Q=(P+Q)^2=P+Q+PQ+QP,
$$
所以 $PQ+QP=0$。对任意 $x$，
$$
0=\langle(PQ+QP)x,x\rangle
=2\operatorname{Re}\langle Qx,Px\rangle.
$$
更直接令 $x\in\operatorname{im}P$，则 $Px=x$。由 $PQ+QP=0$ 左乘/内积可得
$$
0=\langle(PQ+QP)x,x\rangle=2\|Qx\|^2,
$$
所以 $Qx=0$。因此 $\operatorname{im}P\subseteq\ker Q=(\operatorname{im}Q)^\perp$。

## 题 8.10 直和与互补投影的一一对应 {#sol-8-10}

[返回对应试题](#prob-8-10)

**完整解答**

若 $V=U\oplus W$，每个 $v$ 唯一写成 $v=u+w$。定义 $P(v)=u$，显然线性，且 $P^2=P$，像为 $U$、核为 $W$，唯一性来自该分解唯一。反之若 $P^2=P$，则任意 $v$ 有
$$
v=Pv+(v-Pv),
$$
其中 $Pv\in\operatorname{im}P$，且 $P(v-Pv)=0$。若某向量同时在像和核中，写成 $x=Py$ 且 $Px=0$，则 $x=P^2y=Px=0$。故
$$
V=\operatorname{im}P\oplus\ker P.
$$

## 题 9.08 多项式谱映射 {#sol-9-08}

[返回对应试题](#prob-9-08)

**完整解答**

取 Schur 三角化 $A=UTU^*$，其中 $T$ 上三角且对角元为 $\lambda_1,\dots,\lambda_n$。则 $p(A)=Up(T)U^*$，而 $p(T)$ 仍上三角，其对角元恰为
$$
p(\lambda_1),\dots,p(\lambda_n).
$$
上三角矩阵的特征值就是对角元，因此 $p(A)$ 的谱正是 $p(\sigma(A))$，按集合意义成立。

## 题 9.09 Lagrange 谱投影公式 {#sol-9-09}

[返回对应试题](#prob-9-09)

**完整解答**

令
$$
p_j(t)=\prod_{i\ne j}\frac{t-\lambda_i}{\lambda_j-\lambda_i}.
$$
则 $p_j(\lambda_k)=\delta_{jk}$。在 $A$ 的特征基中，$p_j(A)$ 对每个特征向量 $v_k$ 的作用为 $\delta_{jk}v_k$，故 $P_j=p_j(A)$ 正是相应谱投影。又多项式 $\sum_jp_j(t)-1$ 在全部 $\lambda_k$ 上为零，因而作用到每个特征空间都为零，所以 $\sum_jP_j=I$。

## 题 9.10 多项式矩阵函数的迹公式 {#sol-9-10}

[返回对应试题](#prob-9-10)

**完整解答**

由 Schur 三角化，存在酉矩阵 $U$ 使
$$
U^*AU=T
$$
为上三角矩阵，其对角元正是 $\lambda_1,\dots,\lambda_n$。于是 $p(T)$ 仍为上三角矩阵，并且第 $i$ 个对角元为 $p(\lambda_i)$。迹在相似变换下不变，因此
$$
\operatorname{tr}p(A)
=\operatorname{tr}p(T)
=\sum_{i=1}^np(\lambda_i).
$$
取 $p(t)=t^k$ 即恢复特征值幂和公式。

## 题 10.08 互素因子给出的主分解 {#sol-10-08}

[返回对应试题](#prob-10-08)

**完整解答**

由 Bézout 恒等式存在多项式 $a,b$ 使
$$
a(x)p(x)+b(x)q(x)=1.
$$
代入 $T$：
$$
I=a(T)p(T)+b(T)q(T).
$$
对任意 $v$，令
$$
v_1=b(T)q(T)v,\qquad v_2=a(T)p(T)v.
$$
因 $p(T)q(T)=m_T(T)=0$，有 $p(T)v_1=0$、$q(T)v_2=0$，且 $v=v_1+v_2$。若 $v$ 同时在两核中，则 Bézout 式作用于 $v$ 给 $v=0$。故为直和。

## 题 10.09 可对角化与平方自由最小多项式 {#sol-10-09}

[返回对应试题](#prob-10-09)

**完整解答**

若 $T$ 可对角化，在特征基中 $T$ 为对角矩阵，因此
$$
m_T(x)=\prod_{\lambda\in\sigma(T)}(x-\lambda),
$$
无重根。反之若
$$
m_T(x)=\prod_{j=1}^r(x-\lambda_j)
$$
且各因子互素，由上一题反复应用主分解，
$$
V=\bigoplus_{j=1}^r\ker(T-\lambda_jI).
$$
因此存在由各特征空间基拼成的特征基，故 $T$ 可对角化。

## 题 10.10 有限个可交换可对角化算子的同时对角化 {#sol-10-10}

[返回对应试题](#prob-10-10)

**完整解答**

对 $r$ 归纳。$r=1$ 显然。设结论对 $r-1$ 个成立。按 $T_1$ 的特征空间分解
$$
V=\bigoplus_\lambda E_\lambda(T_1).
$$
由于 $T_jT_1=T_1T_j$，每个 $E_\lambda(T_1)$ 对所有 $T_j$ 都不变。可对角化算子限制到不变子空间仍可对角化（其最小多项式整除原最小多项式，仍无重根）。因此在每个 $E_\lambda$ 上，对 $T_2,\dots,T_r$ 应用归纳假设，得到共同特征向量基。合并各特征空间的基，即得到全空间的共同特征向量基。

## 题 11.08 由最小多项式构造逆矩阵 {#sol-11-08}

[返回对应试题](#prob-11-08)

**完整解答**

若 $A$ 可逆，则 $0$ 不是特征值，故不是最小多项式的根，即 $m_A(0)\ne0$。反之若 $m_A(0)\ne0$，则 $\gcd(x,m_A)=1$。由 Bézout 定理存在 $p,q$ 使
$$
xp(x)+m_A(x)q(x)=1.
$$
代入 $A$ 并用 $m_A(A)=0$，得
$$
A p(A)=I.
$$
所以 $A$ 可逆且 $A^{-1}=p(A)$。再对 $p$ 模 $m_A$ 取余即可把次数降到 $<\deg m_A$。

## 题 11.09 矩阵指数是常系数系统的基本解 {#sol-11-09}

[返回对应试题](#prob-11-09)

**完整解答**

矩阵幂级数在任意有界 $t$ 区间上一致绝对收敛，因此可逐项求导：
$$
\begin{aligned}
X'(t)
&=\sum_{k\ge1}\frac{k t^{k-1}A^k}{k!}
 =\sum_{j\ge0}\frac{t^jA^{j+1}}{j!}\\
&=A\sum_{j\ge0}\frac{t^jA^j}{j!}=AX(t).
\end{aligned}
$$
由于 $A$ 与每个 $A^j$ 交换，同一和式也给
$$
X'(t)=\left(\sum_{j\ge0}\frac{t^jA^j}{j!}\right)A=X(t)A.
$$
显然 $X(0)=I$。

若 $Y$ 是 $Y'=AY,\ Y(0)=I$ 的另一解，令 $Z(t)=e^{-tA}Y(t)$。由乘积法则以及 $\frac d{dt}e^{-tA}=-Ae^{-tA}$，
$$
Z'(t)=-Ae^{-tA}Y+e^{-tA}AY=0.
$$
故 $Z(t)\equiv Z(0)=I$，于是 $Y(t)=e^{tA}$，唯一性得证。

## 题 11.10 预解式恒等式与 Neumann 展开 {#sol-11-10}

[返回对应试题](#prob-11-10)

**完整解答**

记 $R_z=(zI-A)^{-1}$、$R_w=(wI-A)^{-1}$。一般逆矩阵差公式给
$$
R_z-R_w=R_z[(wI-A)-(zI-A)]R_w=(w-z)R_zR_w.
$$
若 $|z|>\|A\|$，则 $\|A/z\|<1$，于是 Neumann 级数收敛：
$$
(I-A/z)^{-1}=\sum_{k=0}^\infty(A/z)^k.
$$
再从 $zI-A=z(I-A/z)$ 提取 $z$ 即得第二式。

## 题 12.08 满列秩矩阵的 QR 分解 {#sol-12-08}

[返回对应试题](#prob-12-08)

**完整解答**

对 $A$ 的列向量依次作 Gram--Schmidt，得到标准正交列 $q_1,\dots,q_n$。每个原列 $a_j$ 都属于 $q_1,\dots,q_j$ 的张成，因此
$$
a_j=\sum_{i\le j}r_{ij}q_i,
$$
并可选取 $q_j$ 的符号使 $r_{jj}>0$。于是 $A=QR$，其中 $Q^TQ=I_n$，$R$ 上三角且正对角。

证明唯一性。若
$$
A=QR=\widetilde Q\widetilde R
$$
是两个这样的分解，则 $Q$ 与 $\widetilde Q$ 的列空间都等于 $\operatorname{col}A$。因此存在 $n\times n$ 矩阵 $S$ 使
$$
\widetilde Q=QS,
\qquad S=Q^T\widetilde Q.
$$
由 $\widetilde Q^T\widetilde Q=Q^TQ=I$ 得 $S^TS=I$，故 $S$ 正交。另一方面
$$
QR=QS\widetilde R
$$
且 $Q$ 满列秩，所以
$$
S=R\widetilde R^{-1}.
$$
右端是上三角矩阵，且对角元均为正。因此 $S$ 同时是正交、上三角、正对角矩阵，只能是 $I$：从最后一列（或逐列正交）可递归看出非对角元全为零，而对角元只能为 $1$。故 $Q=\widetilde Q$、$R=\widetilde R$，唯一性成立。

## 题 12.09 正交矩阵的谱约束 {#sol-12-09}

[返回对应试题](#prob-12-09)

**完整解答**

取行列式：
$$
1=\det(Q^TQ)=(\det Q)^2,
$$
故 $\det Q=\pm1$。若 $Qz=\lambda z$，$z\in\mathbb C^n\setminus\{0\}$，把 $Q$ 视作酉矩阵，仍有 $\|Qz\|=\|z\|$。于是
$$
|\lambda|\|z\|=\|\lambda z\|=\|Qz\|=\|z\|,
$$
所以 $|\lambda|=1$。

## 题 12.10 正交投影定理与最佳逼近 {#sol-12-10}

[返回对应试题](#prob-12-10)

**完整解答**

取 $M$ 的标准正交基 $e_1,\dots,e_r$，定义
$$
p=\sum_{j=1}^r\langle x,e_j\rangle e_j.
$$
则 $x-p$ 与每个 $e_j$ 正交，故与整个 $M$ 正交。对任意 $y\in M$，有正交分解
$$
x-y=(x-p)+(p-y),
$$
故
$$
\|x-y\|^2=\|x-p\|^2+\|p-y\|^2\ge\|x-p\|^2.
$$
等号仅当 $y=p$，因此最优点唯一。

## 题 13.08 最小二乘的正交分解 {#sol-13-08}

[返回对应试题](#prob-13-08)

**完整解答**

有限维基本子空间定理给
$$
(\operatorname{im}A)^\perp=\ker A^*.
$$
因此
$$
\mathbb F^m=\operatorname{im}A\oplus\ker A^*,
$$
从而分解存在且唯一。任意 $x$ 有
$$
Ax-b=(Ax-b_\parallel)-b_\perp,
$$
两项正交，于是
$$
\|Ax-b\|^2=\|Ax-b_\parallel\|^2+\|b_\perp\|^2.
$$
右端最小当且仅当第一项为零，即 $Ax=b_\parallel$。这也说明即便最小二乘解 $x$ 不唯一，拟合向量 $Ax$ 仍唯一。

## 题 13.09 岭回归的唯一解 {#sol-13-09}

[返回对应试题](#prob-13-09)

**完整解答**

梯度为
$$
\nabla F(x)=2A^T(Ax-b)+2\lambda x.
$$
驻点满足
$$
(A^TA+\lambda I)x=A^Tb.
$$
对 $y\ne0$，
$$
y^T(A^TA+\lambda I)y=\|Ay\|^2+\lambda\|y\|^2>0,
$$
故系数矩阵正定可逆，得到题面公式。又 Hessian 为 $2(A^TA+\lambda I)\succ0$，所以该驻点是唯一全局极小点。

## 题 13.10 满行秩约束下的最小范数解 {#sol-13-10}

[返回对应试题](#prob-13-10)

**完整解答**

由基本子空间分解
$$
\mathbb R^n=\operatorname{im}C^T\oplus\ker C.
$$
任何解可写成唯一的 $x=x_r+x_0$，其中 $x_r\in\operatorname{im}C^T$、$x_0\in\ker C$，且两者正交。约束只决定 $x_r$，因为 $Cx_0=0$。写 $x_r=C^Ty$，则
$$
CC^Ty=d.
$$
满行秩使 $CC^T$ 可逆，故 $y=(CC^T)^{-1}d$。又
$$
\|x\|^2=\|x_r\|^2+\|x_0\|^2,
$$
最小值在 $x_0=0$ 时唯一取得。

## 题 14.08 Courant--Fischer 极小极大原理 {#sol-14-08}

[返回对应试题](#prob-14-08)

**完整解答**

取一组标准正交特征向量 $u_1,\dots,u_n$。令 $S_0=\operatorname{span}(u_1,\dots,u_k)$。对任意 $x\in S_0$，Rayleigh 商是 $\lambda_1,
\dots,\lambda_k$ 的加权平均，故其最小值为 $\lambda_k$。因此右边至少为 $\lambda_k$。

反过来，任意 $k$ 维子空间 $S$ 与
$$
E=\operatorname{span}(u_k,\dots,u_n)
$$
的维数和为 $k+(n-k+1)>n$，故存在非零 $x\in S\cap E$。此时其 Rayleigh 商至多 $\lambda_k$。所以每个 $S$ 的内层最小值都不超过 $\lambda_k$，上界也成立。

## 题 14.09 Weyl 极端特征值和不等式 {#sol-14-09}

[返回对应试题](#prob-14-09)

**完整解答**

对任意单位向量 $x$，Rayleigh 商给
$$
x^*(A+B)x=x^*Ax+x^*Bx
\le\lambda_{\max}(A)+\lambda_{\max}(B).
$$
对 $x$ 取最大值得第一式。类似地，
$$
x^*(A+B)x\ge\lambda_{\min}(A)+\lambda_{\min}(B),
$$
对单位向量取最小值得第二式。

## 题 14.10 对称矩阵多项式的算子范数 {#sol-14-10}

[返回对应试题](#prob-14-10)

**完整解答**

由谱定理 $A=Q\Lambda Q^T$，所以
$$
p(A)=Qp(\Lambda)Q^T,
$$
其中 $p(\Lambda)$ 是对角矩阵，对角元为 $p(\lambda_i)$。谱范数在正交相似下不变，而对角矩阵的谱范数就是对角元绝对值的最大值。因此
$$
\|p(A)\|_2=\max_i|p(\lambda_i)|.
$$

## 题 15.08 严格凸二次函数的唯一极小点 {#sol-15-08}

[返回对应试题](#prob-15-08)

**完整解答**

配方最直接。令 $x=x_*+h$，其中 $Ax_*+b=0$。展开得
$$
f(x)=f(x_*)+\frac12h^TAh.
$$
因 $A\succ0$，对 $h\ne0$ 有 $h^TAh>0$，故 $f(x)>f(x_*)$。因此 $x_*$ 是唯一全局极小点。

## 题 15.09 广义迹--行列式 AM--GM {#sol-15-09}

[返回对应试题](#prob-15-09)

**完整解答**

矩阵
$$
C=A^{-1/2}BA^{-1/2}\succ0
$$
与 $A^{-1}B$ 相似，因此
$$
\operatorname{tr}C=\operatorname{tr}(A^{-1}B),
\qquad
\det C=\frac{\det B}{\det A}.
$$
设 $C$ 的正特征值为 $\lambda_1,\dots,\lambda_n$。对这些正数应用标量 AM--GM：
$$
\frac1n\sum_i\lambda_i\ge(\prod_i\lambda_i)^{1/n}.
$$
代回即得。等号当且仅当所有 $\lambda_i$ 相等，即 $B=cA$（$c>0$）。

## 题 15.10 log det 沿正定直线的凹性 {#sol-15-10}

[返回对应试题](#prob-15-10)

**完整解答**

记 $M(t)=A+tH$。Jacobi 公式给
$$
f'(t)=\operatorname{tr}(M^{-1}H).
$$
又
$$
(M^{-1})'=-M^{-1}HM^{-1},
$$
所以
$$
f''(t)=-\operatorname{tr}(M^{-1}HM^{-1}H).
$$
令 $K=M^{-1/2}HM^{-1/2}$，利用迹的循环性，
$$
\operatorname{tr}(M^{-1}HM^{-1}H)=\operatorname{tr}(K^2)=\|K\|_F^2\ge0.
$$
故 $f''(t)\le0$。

## 题 16.08 矩形矩阵的极分解 {#sol-16-08}

[返回对应试题](#prob-16-08)

**完整解答**

取薄 SVD
$$
A=U_r\Sigma_rV_r^*,
$$
其中 $r=\operatorname{rank}A$，$\Sigma_r=\operatorname{diag}(\sigma_1,\dots,\sigma_r)$。把 $V_r$ 补成 $\mathbb C^n$ 的酉基，则
$$
H=(A^*A)^{1/2}=V_r\Sigma_rV_r^*
$$
在 $(\ker A)^\perp=\operatorname{span}V_r$ 上按奇异值伸缩，并在 $\ker A$ 上为零。

定义
$$
U=U_rV_r^*.
$$
则
$$
UH=U_rV_r^*V_r\Sigma_rV_r^*=U_r\Sigma_rV_r^*=A.
$$
而对 $x\in(\ker A)^\perp$，写 $x=V_ry$，有
$$
\|Ux\|=\|U_ry\|=\|y\|=\|x\|,
$$
并且 $U$ 在 $\ker A$ 上为零，所以 $U$ 是以初始空间 $(\ker A)^\perp$、终空间 $\operatorname{im}A$ 为支撑的部分等距算子。

若另有 $A=\widetilde U H$ 且 $\widetilde U$ 具有同一初始空间，则 $H$ 在 $(\ker A)^\perp$ 上可逆，因此
$$
\widetilde U|_{(\ker A)^\perp}=AH^{-1}|_{(\ker A)^\perp}=U|_{(\ker A)^\perp}.
$$
故该子空间上的部分等距因子唯一。

## 题 16.09 谱范数、Frobenius 范数与核范数 {#sol-16-09}

[返回对应试题](#prob-16-09)

**完整解答**

三种范数用奇异值表示为
$$
\|A\|_2=\sigma_1,
\quad
\|A\|_F=(\sum_i\sigma_i^2)^{1/2},
\quad
\|A\|_*=\sum_i\sigma_i.
$$
对非负向量 $(\sigma_i)$，$\ell^\infty\le\ell^2\le\ell^1$ 给第一链。又
$$
\sum_i\sigma_i^2\le r\sigma_1^2,
$$
给 $\|A\|_F\le\sqrt r\|A\|_2$；Cauchy--Schwarz 给
$$
\sum_i\sigma_i\le\sqrt r(\sum_i\sigma_i^2)^{1/2},
$$
得到最后一式。

## 题 16.10 奇异值的极小极大表征 {#sol-16-10}

[返回对应试题](#prob-16-10)

**完整解答**

令 $B=A^*A\succeq0$，其特征值为 $\sigma_1^2\ge\cdots\ge\sigma_n^2$。Courant--Fischer 原理给
$$
\sigma_k^2=
\min_{\dim S=n-k+1}\ \max_{\substack{x\in S\\\|x\|=1}}x^*Bx.
$$
而 $x^*Bx=\|Ax\|^2$。两边取非负平方根即得。

## 题 17.08 幂零矩阵的核维数完全决定 Jordan 型 {#sol-17-08}

[返回对应试题](#prob-17-08)

**完整解答**

必要性由相似变换保持每个 $N^k$ 的核维数立即得到。

反过来，设 $d_k=\dim\ker N^k$，并令 $d_0=0$。对一个大小为 $s$ 的幂零 Jordan 块，$\ker J_s(0)^k$ 的维数为 $\min(k,s)$。因此
$$
d_k-d_{k-1}
$$
恰等于大小至少为 $k$ 的 Jordan 块个数。若 $N,M$ 的全部 $d_k$ 相同，则对每个 $k$，大小至少为 $k$ 的块数相同，进而每种大小的块数都相同，所以两者 Jordan 标准形相同，从而相似。

## 题 17.09 Jordan 块大小的二阶差公式 {#sol-17-09}

[返回对应试题](#prob-17-09)

**完整解答**

记 $b_{\ge k}$ 为大小至少为 $k$ 的 Jordan 块数。由每个块对核维数的贡献 $\min(k,s)$，有
$$
b_{\ge k}=d_k-d_{k-1}.
$$
因此大小恰为 $k$ 的块数等于
$$
b_{\ge k}-b_{\ge k+1}
=(d_k-d_{k-1})-(d_{k+1}-d_k)
=2d_k-d_{k-1}-d_{k+1}.
$$
右端自动为非负整数，这也给出了核维数序列的离散凹性。

## 题 17.10 解析函数作用于 Jordan 块 {#sol-17-10}

[返回对应试题](#prob-17-10)

**完整解答**

在 $\lambda$ 附近作 Taylor 展开
$$
f(z)=\sum_{r=0}^\infty\frac{f^{(r)}(\lambda)}{r!}(z-\lambda)^r.
$$
代入矩阵 $J$ 后，$J-\lambda I=N$。由于 $N^m=0$，所有 $r\ge m$ 的项都消失，因此无穷级数自动截断为有限和：
$$
f(J)=\sum_{r=0}^{m-1}\frac{f^{(r)}(\lambda)}{r!}N^r.
$$

## 题 18.08 对称双线性型的根空间 {#sol-18-08}

[返回对应试题](#prob-18-08)

**完整解答**

条件 $B(x,y)=0$ 对所有 $y$ 成立等价于
$$
y^TAx=0\quad\forall y,
$$
这又等价于 $Ax=0$。因此 $\operatorname{rad}B=\ker A$。再由秩-零度定理，
$$
\dim\operatorname{rad}B=\dim\ker A=n-\operatorname{rank}A.
$$

## 题 18.09 非退化对称型与对偶同构 {#sol-18-09}

[返回对应试题](#prob-18-09)

**完整解答**

$\Phi_B$ 的核恰是
$$
\{x:B(x,y)=0\ \forall y\}=\operatorname{rad}B.
$$
因此 $B$ 非退化等价于 $\ker\Phi_B=\{0\}$，即 $\Phi_B$ 单射。有限维时 $\dim V=\dim V^*$，所以单射又等价于双射，也即同构。

## 题 18.10 实斜对称矩阵非零奇异值的偶重性 {#sol-18-10}

[返回对应试题](#prob-18-10)

**完整解答**

由实斜对称矩阵的正交标准形，存在正交矩阵 $Q$ 使 $Q^TAQ$ 是若干块
$$
J(\alpha)=\begin{pmatrix}0&-\alpha\\\alpha&0\end{pmatrix},
\qquad \alpha>0,
$$
与零块的直和。对每个二维块，
$$
J(\alpha)^TJ(\alpha)=\alpha^2I_2,
$$
所以它贡献两个相等的奇异值 $\alpha,\alpha$。因此每个非零奇异值总按二维块成对出现，其总重数为偶数。非零奇异值的个数（计重数）等于矩阵秩，所以 $\operatorname{rank}A$ 为偶数。

## 题 19.08 可逆矩阵对范数的双边控制 {#sol-19-08}

[返回对应试题](#prob-19-08)

**完整解答**

右侧是算子范数定义。左侧由
$$
x=A^{-1}(Ax)
$$
得
$$
\|x\|\le\|A^{-1}\|\,\|Ax\|.
$$
于是
$$
\|Ax\|\ge\|A^{-1}\|^{-1}\|x\|.
$$
SVD 表明 $\|A\|_2=\sigma_{\max}$，而 $\|A^{-1}\|_2=1/\sigma_{\min}$，所以两个常数都最佳。

## 题 19.09 到奇异矩阵集合的二范数距离 {#sol-19-09}

[返回对应试题](#prob-19-09)

**完整解答**

先证下界。若 $A+E$ 奇异，则存在单位向量 $x$ 使
$$
(A+E)x=0.
$$
于是
$$
\|E\|_2\ge\|Ex\|_2=\|Ax\|_2\ge\sigma_{\min}(A).
$$

再证可达。取最小奇异值对应的左右单位奇异向量 $u,v$，满足
$$
Av=\sigma_{\min}u.
$$
令
$$
E_*=-\sigma_{\min}uv^*.
$$
则 $\|E_*\|_2=\sigma_{\min}$，并且
$$
(A+E_*)v=Av-\sigma_{\min}u(v^*v)=0,
$$
所以 $A+E_*$ 奇异。故最小距离恰为 $\sigma_{\min}(A)$。最后由可逆矩阵奇异值倒数关系，
$$
\sigma_{\min}(A)=1/\|A^{-1}\|_2.
$$

## 题 19.10 Bauer--Fike 扰动定理 {#sol-19-10}

[返回对应试题](#prob-19-10)

**完整解答**

若 $\mu\in\sigma(A)$ 结论平凡。否则
$$
\mu I-A=V(\mu I-\Lambda)V^{-1}
$$
可逆。若 $\mu$ 是 $A+E$ 的特征值，则存在 $x\ne0$ 使
$$
(\mu I-A)x=Ex,
$$
故
$$
x=(\mu I-A)^{-1}Ex.
$$
于是
$$
1\le\|(\mu I-A)^{-1}\|_2\|E\|_2.
$$
而
$$
\|(\mu I-A)^{-1}\|_2
\le \|V\|_2\|V^{-1}\|_2
\max_i\frac1{|\mu-\lambda_i|}.
$$
合并并取倒数即得。

## 题 20.08 重心坐标的仿射不变性 {#sol-20-08}

[返回对应试题](#prob-20-08)

**完整解答**

直接代入：
$$
F(x)=A\sum_i\lambda_ip_i+b
=\sum_i\lambda_iAp_i+\left(\sum_i\lambda_i\right)b
=\sum_i\lambda_i(Ap_i+b)
=\sum_i\lambda_iF(p_i).
$$
因此仿射坐标在仿射变换下保持不变。

## 题 20.09 仿射映射由 n+1 个点唯一确定 {#sol-20-09}

[返回对应试题](#prob-20-09)

**完整解答**

向量
$$
p_i-p_0\quad(i=1,\dots,n)
$$
构成 $\mathbb R^n$ 的基。先唯一确定线性映射 $A$ 使
$$
A(p_i-p_0)=q_i-q_0.
$$
再定义
$$
F(x)=A(x-p_0)+q_0.
$$
则 $F(p_i)=q_i$。若另有 $G$ 满足同样插值条件，则其线性部分在一组基 $p_i-p_0$ 上与 $A$ 一致，并且在 $p_0$ 处也一致，所以 $G=F$。

## 题 20.10 仿射像的维数 {#sol-20-10}

[返回对应试题](#prob-20-10)

**完整解答**

任意 $x\in M$ 写成 $x=x_0+u$，于是
$$
F(x)=Ax_0+b+Au=F(x_0)+Au.
$$
所以像恰是以 $F(x_0)$ 为基点、方向空间为 $A(U)$ 的仿射子空间。其仿射维数就是方向空间维数
$$
\dim A(U)=\operatorname{rank}(A|_U).
$$

## 题 21.08 平行平面的距离 {#sol-21-08}

[返回对应试题](#prob-21-08)

**完整解答**

取 $x_1\in\Pi_1$。沿单位法向 $\hat n=n/\|n\|$ 移动 $t$，点
$$
x_1+t\hat n
$$
落在 $\Pi_2$ 上当且仅当
$$
n\cdot x_1+t\|n\|=d_2.
$$
因为 $n\cdot x_1=d_1$，得到
$$
t=\frac{d_2-d_1}{\|n\|}.
$$
法向线段垂直于两平面，因此其长度 $|t|$ 就是最短距离。

## 题 21.09 直线在平面上的正交投影方向 {#sol-21-09}

[返回对应试题](#prob-21-09)

**完整解答**

把 $v$ 分解为平面方向分量和法向分量。法向单位向量为 $\hat n=n/\|n\|$，因此法向投影为
$$
(v\cdot\hat n)\hat n
=\frac{n\cdot v}{\|n\|^2}n.
$$
从 $v$ 中减去该分量即得
$$
v_\parallel=v-\frac{n\cdot v}{\|n\|^2}n,
$$
并且直接验证 $n\cdot v_\parallel=0$。

若 $v_\parallel=0$，则 $v$ 平行于 $n$，即原直线垂直于平面；此时整条直线正交投影到平面上为一个点。否则投影仍是一条直线，其方向正是 $v_\parallel$。

## 题 21.10 过直线与外点的唯一平面 {#sol-21-10}

[返回对应试题](#prob-21-10)

**完整解答**

因 $p\notin L$，向量 $v$ 与 $p-r_0$ 不平行，所以 $n\ne0$。平面
$$
n\cdot(r-r_0)=0
$$
包含直线 $L$，因为 $n\cdot v=0$；也包含点 $p$，因为 $n\cdot(p-r_0)=0$。若另有平面同时包含 $L$ 与 $p$，其方向空间必须包含 $v$ 和 $p-r_0$，故其法向必与二者都垂直，从而与 $n$ 平行，因此平面唯一。

## 题 22.08 点到仿射子空间的投影公式 {#sol-22-08}

[返回对应试题](#prob-22-08)

**完整解答**

$P$ 是到 $\operatorname{col}A$ 的正交投影。因此
$$
b-x_0=P(b-x_0)+(I-P)(b-x_0)
$$
是沿方向空间与其正交补的分解。最近点为
$$
x_*=x_0+P(b-x_0),
$$
残差为
$$
b-x_*=(I-P)(b-x_0).
$$
由正交投影定理这是最短残差，其平方范数就是题面公式。

## 题 22.09 平行仿射子空间之间的距离 {#sol-22-09}

[返回对应试题](#prob-22-09)

**完整解答**

任取 $x=a+u_1\in M_1$、$y=b+u_2\in M_2$，则
$$
x-y=(a-b)+(u_1-u_2).
$$
改变 $u_1-u_2\in U$ 只能改变差向量在 $U$ 方向的分量，其在 $U^\perp$ 上的投影始终是
$$
P_{U^\perp}(a-b).
$$
故所有连接向量长度至少为该正交分量的长度；取 $u_1-u_2=-P_U(a-b)$ 时恰好达到该下界。

## 题 22.10 两个非零子空间的第一主夹角 {#sol-22-10}

[返回对应试题](#prob-22-10)

**完整解答**

任意单位向量可唯一写为
$$
u=Q_Ua,\qquad v=Q_Vb,
$$
其中 $\|a\|=\|b\|=1$。因此
$$
u^Tv=a^T(Q_U^TQ_V)b.
$$
对所有单位 $a,b$ 取绝对值最大值，正是矩阵 $M=Q_U^TQ_V$ 的谱范数：
$$
\max_{\|a\|=\|b\|=1}|a^TMb|=\|M\|_2.
$$
所以
$$
\cos\theta=\|Q_U^TQ_V\|_2.
$$
非零假设保证单位向量集合非空，从而第一主夹角定义良好。

## 题 23.08 抛物线的焦点-准线定义 {#sol-23-08}

[返回对应试题](#prob-23-08)

**完整解答**

点 $(x,y)$ 到焦点的距离平方为
$$
(x-p)^2+y^2,
$$
到准线的距离为 $|x+p|$。等距条件平方后得
$$
(x-p)^2+y^2=(x+p)^2.
$$
展开并约去 $x^2+p^2$，得到
$$
y^2=4px.
$$
反过来该方程上的点满足右侧 $x\ge0$，故 $x+p>0$，平方前后的距离条件等价。

## 题 23.09 双曲线的焦点距离差 {#sol-23-09}

[返回对应试题](#prob-23-09)

**完整解答**

右支可参数化为
$$
x=a\cosh t,\qquad y=b\sinh t.
$$
计算
$$
|PF_+|^2=(a\cosh t-c)^2+b^2\sinh^2t.
$$
用 $c^2=a^2+b^2$ 化简为
$$
(c\cosh t-a)^2,
$$
所以 $|PF_+|=c\cosh t-a$。同理
$$
|PF_-|=c\cosh t+a.
$$
相减得到 $2a$。左支则符号相反，绝对距离差仍为 $2a$。

## 题 23.10 一般中心圆锥曲线的切线公式 {#sol-23-10}

[返回对应试题](#prob-23-10)

**完整解答**

梯度为
$$
\nabla F(x)=2Qx.
$$
因为 $Q$ 可逆且 $p\ne0$，故 $\nabla F(p)=2Qp\ne0$，曲线在 $p$ 处正则。切线满足
$$
(Qp)^T(x-p)=0.
$$
即
$$
p^TQx=p^TQp=1,
$$
得到所需公式。

## 题 24.08 二次曲线的正交-平移标准化 {#sol-24-08}

[返回对应试题](#prob-24-08)

**完整解答**

先由谱定理取正交矩阵 $R$ 使
$$
R^TQR=\operatorname{diag}(\lambda_1,\lambda_2).
$$
令 $x=Ry$，一次项变为 $2h^Ty$。对每个 $\lambda_i\ne0$ 的方向作平移
$$
y_i=z_i-\frac{h_i}{\lambda_i},
$$
即可通过配方消去该方向的一次项。

若 $\operatorname{rank}Q=2$，两个一次项都被消去；若 $\operatorname{rank}Q=1$，只可能在零特征方向留下一个一次项。若 $Q=0$，则原式只含线性项和常数；当 $g\ne0$ 时可再作一个正交旋转，把 $g$ 对齐到某一坐标轴，从而仍只留下一个一次项；当 $g=0$ 时更无一次项。故总能达到“无交叉项且至多一个一次项”的标准形式。

## 题 24.09 平移后二次曲线系数的变换 {#sol-24-09}

[返回对应试题](#prob-24-09)

**完整解答**

直接展开：
$$
(y+h)^TQ(y+h)=y^TQy+2h^TQy+h^TQh,
$$
而
$$
2g^T(y+h)=2g^Ty+2g^Th.
$$
因 $Q$ 对称，$h^TQy=(Qh)^Ty$，故一次项系数为 $2(Qh+g)^T$，常数项恰为 $F(h)$。所以线性项消失当且仅当
$$
Qh+g=0.
$$

## 题 24.10 中心二次曲线的实点分类 {#sol-24-10}

[返回对应试题](#prob-24-10)

**完整解答**

正交对角化 $Q=R^T\operatorname{diag}(\lambda_1,\lambda_2)R$。若 $Q$ 正定（或负定），则左侧恒为正（或负）；因此 $\rho$ 与其符号一致时得到椭圆，$\rho$ 符号相反时无实点，$\rho=0$ 时只有中心一个实点。若 $Q$ 不定，则两特征值异号：$\rho\ne0$ 时经缩放得到标准双曲线；$\rho=0$ 时得到两条相交直线。

## 题 25.08 椭球的法线方程 {#sol-25-08}

[返回对应试题](#prob-25-08)

**完整解答**

令 $F(x)=x^TQx-1$。因 $Q$ 对称，
$$
\nabla F(x)=2Qx.
$$
在 $p$ 处 $Qp\ne0$，所以梯度给出曲面的法向量。故所有法线点恰为经过 $p$、方向 $Qp$ 的直线
$$
x=p+tQp.
$$

## 题 25.09 二次锥的生成线性质 {#sol-25-09}

[返回对应试题](#prob-25-09)

**完整解答**

齐次二次型满足
$$
(tx)^TQ(tx)=t^2x^TQx.
$$
所以一旦 $x^TQx=0$，任意倍数 $tx$ 也满足方程，故每个非零解给出一条过原点的生成线。对任意非零 $x$，把它归一化为 $u=x/\|x\|$，则 $u$ 在单位球面上且仍满足 $u^TQu=0$。反过来球面上的每个这样的方向通过缩放产生整条生成线。因此锥面由球面截线的方向集合完全决定。

## 题 25.10 椭球的平面截面仍为椭圆 {#sol-25-10}

[返回对应试题](#prob-25-10)

**完整解答**

设平面写成 $x=x_0+Uy$，其中 $U\in\mathbb R^{3\times2}$ 满列秩，$y\in\mathbb R^2$。代入椭球方程：
$$
y^T(U^TAU)y+2(U^TAx_0)^Ty+x_0^TAx_0-1=0.
$$
矩阵
$$
U^TAU\succ0,
$$
因为对 $y\ne0$，$Uy\ne0$ 且 $(Uy)^TA(Uy)>0$。因此在平面坐标 $y$ 中，二次部分正定。完成平移配方后得到
$$
(z-z_0)^TB(z-z_0)=\rho,
\qquad B\succ0.
$$
相交且非相切意味着 $\rho>0$，故该截线是非退化椭圆。

## 题 26.08 仿射变换保持重心 {#sol-26-08}

[返回对应试题](#prob-26-08)

**完整解答**

直接计算：
$$
F(g)=A\left(\frac1m\sum_ip_i\right)+b
=\frac1m\sum_iAp_i+\frac1m\sum_i b
=\frac1m\sum_i(Ap_i+b).
$$
因此重心是仿射不变量。

## 题 26.09 单纯形重心坐标的体积比公式 {#sol-26-09}

[返回对应试题](#prob-26-09)

**完整解答**

有向体积是各顶点坐标的仿射多线性函数。固定除第 $i$ 个顶点外的其余顶点，将
$$
x=\sum_j\lambda_jp_j
$$
代入第 $i$ 个槽。若 $j\ne i$，则出现两个相同顶点，行列式为零；只有 $j=i$ 项保留。因此
$$
\operatorname{Vol}(p_0,\dots,x,\dots,p_n)
=\lambda_i\operatorname{Vol}(p_0,\dots,p_i,\dots,p_n).
$$
两边相除即得。

## 题 26.10 仿射变换保持平行四边形 {#sol-26-10}

[返回对应试题](#prob-26-10)

**完整解答**

直接计算
$$
F(p)+F(r)=A(p+r)+2b,
$$
以及
$$
F(q)+F(s)=A(q+s)+2b.
$$
由 $p+r=q+s$ 两式相等。因此仿射映射保持平行四边形的对角线中点关系；若 $A$ 可逆，也保持非退化性。

## 题 27.08 广义 Courant--Fischer 原理 {#sol-27-08}

[返回对应试题](#prob-27-08)

**完整解答**

令 $y=B^{1/2}x$，并定义
$$
C=B^{-1/2}AB^{-1/2}=C^T.
$$
则
$$
\frac{x^TAx}{x^TBx}=\frac{y^TCy}{y^Ty}.
$$
同时 $B^{1/2}$ 是线性同构，所以 $x$-空间的 $k$ 维子空间与 $y$-空间的 $k$ 维子空间一一对应。广义特征值正是 $C$ 的普通特征值。对 $C$ 应用通常的 Courant--Fischer 极小极大定理，即得到题中公式。

## 题 27.09 广义特征值的乘积公式 {#sol-27-09}

[返回对应试题](#prob-27-09)

**完整解答**

广义特征值是矩阵
$$
C=B^{-1/2}AB^{-1/2}
$$
的普通特征值。因此
$$
\prod_i\lambda_i=\det C.
$$
而
$$
\det C
=\det(B^{-1/2})^2\det A
=\frac{\det A}{\det B}.
$$
若 $A$ 奇异，则两边同时为零，公式仍成立。

## 题 27.10 广义特征向量的 B-正交性 {#sol-27-10}

[返回对应试题](#prob-27-10)

**完整解答**

由对称性，
$$
v_i^TAv_j=(Av_i)^Tv_j=\lambda_i v_i^TBv_j.
$$
另一方面直接用 $Av_j=\lambda_jBv_j$ 得
$$
v_i^TAv_j=\lambda_jv_i^TBv_j.
$$
相减得到
$$
(\lambda_i-\lambda_j)v_i^TBv_j=0.
$$
因特征值不同，所以 $v_i^TBv_j=0$。

## 题 28.08 Gram--Schmidt 的体积连乘公式 {#sol-28-08}

[返回对应试题](#prob-28-08)

**完整解答**

若某一步 $w_j=0$，则 $v_j$ 属于前面向量的张成空间，所以
$v_1,\dots,v_k$ 线性相关，左侧 $k$ 维体积为 $0$；右侧乘积也因含因子
$\|w_j\|=0$ 而为 $0$，公式成立。

以下设所有 $w_j\ne0$。令
$$
q_j=\frac{w_j}{\|w_j\|}.
$$
则 $q_1,\dots,q_k$ 正交规范，且
$$
V=[v_1\ \cdots\ v_k]=QR
$$
为薄 QR 分解，其中 $R$ 上三角并满足
$$
r_{jj}=\|w_j\|>0.
$$
由 Gram 体积公式，
$$
\operatorname{Vol}_k^2
=\det(V^TV)
=\det(R^TR)
=(\det R)^2.
$$
故
$$
\operatorname{Vol}_k
=|\det R|
=\prod_{j=1}^k r_{jj}
=\prod_{j=1}^k\|w_j\|.
$$

## 题 28.09 线性变换的 n 维体积缩放 {#sol-28-09}

[返回对应试题](#prob-28-09)

**完整解答**

原有向体积为
$$
\det[v_1\ \cdots\ v_n].
$$
变换后生成向量为 $Av_i$，故有向体积为
$$
\det[A v_1\ \cdots\ A v_n]
=\det(A[v_1\ \cdots\ v_n])
=\det A\cdot\det[v_1\ \cdots\ v_n].
$$
取绝对值即得无向体积缩放因子 $|\det A|$。

## 题 28.10 单纯形重心最小化平方距离和 {#sol-28-10}

[返回对应试题](#prob-28-10)

**完整解答**

写
$$
x-p_i=(x-g)+(g-p_i).
$$
平方并求和：
$$
\sum_i\|x-p_i\|^2
=(n+1)\|x-g\|^2
+2(x-g)\cdot\sum_i(g-p_i)
+\sum_i\|g-p_i\|^2.
$$
由重心定义
$$
\sum_i(g-p_i)=(n+1)g-\sum_i p_i=0,
$$
故交叉项消失，得到所需恒等式。右边第二项固定，而 $(n+1)\|x-g\|^2\ge0$ 且仅在 $x=g$ 时为零，因此 $g$ 是唯一极小点。

## 题 29.08 La Hire 极点-极线互反定理 {#sol-29-08}

[返回对应试题](#prob-29-08)

**完整解答**

$q$ 在 $p$ 的极线上等价于
$$
q^TCp=0.
$$
因为 $C^T=C$，有
$$
q^TCp=p^TCq.
$$
而 $p^TCq=0$ 正是 $p$ 在 $q$ 的极线上。因此两条件等价。

## 题 29.09 射影变换保持点线关联 {#sol-29-09}

[返回对应试题](#prob-29-09)

**完整解答**

新坐标满足
$$
(\ell')^Tp'=(H^{-T}\ell)^T(Hp)=\ell^TH^{-1}Hp=\ell^Tp.
$$
所以若旧点 $p$ 在旧直线 $\ell$ 上，即 $\ell^Tp=0$，那么新点 $Hp$ 也在新直线 $H^{-T}\ell$ 上。反之由 $H$ 可逆同理。因此射影变换保持点--线关联。

## 题 29.10 两实切点的切点弦与极线 {#sol-29-10}

[返回对应试题](#prob-29-10)

**完整解答**

在切点 $x_i$ 处，切线方程为
$$
x_i^TCX=0.
$$
因为该切线经过 $p$，
$$
x_i^TCp=0.
$$
由 $C$ 对称，
$$
x_i^TCp=p^TCx_i,
$$
所以
$$
p^TCx_i=0.
$$
因此 $x_1,x_2$ 都位于 $p$ 的极线上。两切点按题设不同，而射影平面中两个不同点唯一确定一条直线，所以该极线正是切点弦 $x_1x_2$。

## 题 30.08 带线性项的等式约束二次规划 {#sol-30-08}

[返回对应试题](#prob-30-08)

**完整解答**

Lagrangian 取
$$
L(x,\lambda)=\frac12x^TQx+c^Tx-\lambda^T(Cx-d).
$$
一阶条件为
$$
Qx+c-C^T\lambda=0,
\qquad Cx=d.
$$
故
$$
x=Q^{-1}(C^T\lambda-c).
$$
代入约束：
$$
CQ^{-1}C^T\lambda=d+CQ^{-1}c.
$$
因 $C$ 满行秩且 $Q^{-1}\succ0$，矩阵 $CQ^{-1}C^T$ 正定可逆，于是
$$
\lambda=(CQ^{-1}C^T)^{-1}(d+CQ^{-1}c).
$$
因此
$$
\boxed{x_*=Q^{-1}C^T(CQ^{-1}C^T)^{-1}(d+CQ^{-1}c)-Q^{-1}c.}
$$
目标函数严格凸、约束集仿射，故该可行驻点是唯一全局极小点。

## 题 30.09 椭球上线性函数的极值 {#sol-30-09}

[返回对应试题](#prob-30-09)

**完整解答**

令 $y=A^{1/2}x$，则约束变为 $\|y\|\le1$，而
$$
c^Tx=(A^{-1/2}c)^Ty.
$$
由 Cauchy--Schwarz，
$$
c^Tx\le\|A^{-1/2}c\|\,\|y\|
\le\sqrt{c^TA^{-1}c}.
$$
等号要求 $\|y\|=1$ 且 $y$ 与 $A^{-1/2}c$ 同方向，因此唯一最大点为
$$
\boxed{x_*=\frac{A^{-1}c}{\sqrt{c^TA^{-1}c}}},
$$
最大值为 $\sqrt{c^TA^{-1}c}$。

## 题 30.10 PCA 在正交坐标变换下的协变性 {#sol-30-10}

[返回对应试题](#prob-30-10)

**完整解答**

新均值为
$$
\mu'=\mathbb E[x']=Q\mu.
$$
因此
$$
\begin{aligned}
C'
&=\mathbb E[(x'-\mu')(x'-\mu')^T]\\
&=\mathbb E[Q(x-\mu)(x-\mu)^TQ^T]\\
&=QCQ^T.
\end{aligned}
$$
若
$$
Cu=\lambda u,
$$
则
$$
C'(Qu)=QCQ^TQu=QCu=\lambda Qu.
$$
因为 $Q$ 正交，
$$
\|Qu\|=\|u\|,
$$
并且沿变换后方向 $Qu$ 的方差为
$$
(Qu)^TC'(Qu)
=u^TCu.
$$
所以 PCA 的特征值、解释方差以及主成分子空间只发生正交坐标旋转，其几何内容不变。

# 进阶训练第六辑（120题）

## 题 1.11 解集上线性泛函何时取定值 {#prob-1-11}

[查看对应解答](#sol-1-11)

设 $Ax=b$ 可解，$c\in\mathbb F^n$。证明线性泛函 $c^*x$ 在全部解 $x$ 上取同一数值，当且仅当
$$
c\in\operatorname{im}A^*.
$$
若 $c=A^*y$，证明该共同值为 $y^*b$，并说明它与满足 $A^*y=c$ 的 $y$ 的选取无关。

> 题源/归属：经典命题·自拟重述

## 题 1.12 参数右端的可解集合 {#prob-1-12}

[查看对应解答](#sol-1-12)

固定矩阵 $A\in\mathbb F^{m\times n}$ 与向量 $b,c\in\mathbb F^m$。证明参数方程 $Ax=b+tc$ 的可解参数集合不是空集时必为一个仿射子空间（在标量参数情形即一点或全体 $\mathbb F$）。

> 题源/归属：经典命题 · 自拟重述

## 题 1.13 齐次解空间在初等行变换下不变 {#prob-1-13}

[查看对应解答](#sol-1-13)

若 $B=PA$，其中 $P$ 可逆，证明 $\ker A=\ker B$，并解释为何初等行变换不改变齐次方程的解集。

> 题源/归属：经典命题 · 自拟重述

## 题 1.14 非齐次解集何时是线性子空间 {#prob-1-14}

[查看对应解答](#sol-1-14)

设 $Ax=b$ 可解。证明其解集是线性子空间当且仅当 $b=0$；当 $b\ne0$ 时它是 $\ker A$ 的一个不经过原点的仿射平移。

> 题源/归属：经典命题·自拟重述

## 题 2.11 拼接矩阵秩与列空间交 {#prob-2-11}

[查看对应解答](#sol-2-11)

设 $A\in\mathbb F^{m\times p}$、$B\in\mathbb F^{m\times q}$。证明
$$
\operatorname{rank}[A\ B]
=\operatorname{rank}A+\operatorname{rank}B
-\dim(\operatorname{col}A\cap\operatorname{col}B).
$$

> 题源/归属：经典命题·自拟重述

## 题 2.12 块对角矩阵的秩 {#prob-2-12}

[查看对应解答](#sol-2-12)

证明 $\operatorname{rank}\operatorname{diag}(A,B)=\operatorname{rank}A+\operatorname{rank}B$。

> 题源/归属：经典命题 · 自拟重述

## 题 2.13 矩阵幂秩的单调性 {#prob-2-13}

[查看对应解答](#sol-2-13)

证明对方阵 $A$，序列 $\operatorname{rank}A^k$ 单调不增，并且一旦某个 $k$ 满足 $\operatorname{rank}A^{k+1}=\operatorname{rank}A^k$，此后所有秩都相等。

> 题源/归属：经典命题 · 自拟重述

## 题 2.14 满秩分解 {#prob-2-14}

[查看对应解答](#sol-2-14)

设 $A$ 的秩为 $r$。证明存在 $F\in\mathbb F^{m\times r}$ 满列秩、$G\in\mathbb F^{r\times n}$ 满行秩，使 $A=FG$。

> 题源/归属：经典命题 · 自拟重述

## 题 3.11 伴随矩阵与逆矩阵公式 {#prob-3-11}

[查看对应解答](#sol-3-11)

设 $A\in\mathbb F^{n\times n}$ 且 $\det A\ne0$。证明
$$
A^{-1}=\frac{\operatorname{adj}A}{\det A}.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 3.12 log det 的方向导数 {#prob-3-12}

[查看对应解答](#sol-3-12)

设 $A\succ0$、$H=H^T$。证明函数
$$
f(t)=\log\det(A+tH)
$$
在 $t=0$ 的导数为
$$
f'(0)=\operatorname{tr}(A^{-1}H).
$$

> 题源/归属：经典命题·自拟重述

## 题 3.13 特征多项式的首末系数 {#prob-3-13}

[查看对应解答](#sol-3-13)

设 $A\in\mathbb C^{n\times n}$，定义 $\chi_A(t)=\det(tI-A)$。证明
$$
\chi_A(t)=t^n-(\operatorname{tr}A)t^{n-1}+\cdots+(-1)^n\det A.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 3.14 交替多项式的 Vandermonde 因子 {#prob-3-14}

[查看对应解答](#sol-3-14)

设 $\operatorname{char}\mathbb F\ne2$，且 $P(x_1,\dots,x_n)\in\mathbb F[x_1,\dots,x_n]$ 是交替多项式，即交换任意两个变量都会使 $P$ 变号。证明
$$
\prod_{1\le i<j\le n}(x_j-x_i)\mid P.
$$

> 题源/归属：经典命题·自拟重述

## 题 4.11 第二同构定理 {#prob-4-11}

[查看对应解答](#sol-4-11)

设 $U,W\le V$。证明自然映射诱导同构
$$
U/(U\cap W)\cong (U+W)/W.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 4.12 两个子空间的并何时仍为子空间 {#prob-4-12}

[查看对应解答](#sol-4-12)

设 $U,V\le W$。证明
$$
U\cup V\text{ 是线性子空间}
\iff U\subseteq V\text{ 或 }V\subseteq U.
$$

> 题源/归属：经典命题·自拟重述

## 题 4.13 商空间的泛性质 {#prob-4-13}

[查看对应解答](#sol-4-13)

设 $U\le V$，$\pi:V\to V/U$ 为商映射。若线性映射 $T:V\to W$ 满足 $U\subseteq\ker T$，证明存在唯一线性映射
$$
\widetilde T:V/U\to W
$$
使 $T=\widetilde T\circ\pi$。

> 题源/归属：经典命题·自拟重述

## 题 4.14 嵌套子空间的余维可加性 {#prob-4-14}

[查看对应解答](#sol-4-14)

设有限维向量空间中 $U\subseteq W\subseteq V$。证明
$$
\operatorname{codim}_V U
=\operatorname{codim}_V W+\operatorname{codim}_W U.
$$

> 题源/归属：经典命题·自拟重述

## 题 5.11 子空间原像的维数公式 {#prob-5-11}

[查看对应解答](#sol-5-11)

设 $T:V\to W$ 为有限维线性映射，$S\le W$。证明
$$
\dim T^{-1}(S)
=\dim\ker T+\dim(S\cap\operatorname{im}T).
$$

> 题源/归属：经典命题·自拟重述

## 题 5.12 短正合列的分裂 {#prob-5-12}

[查看对应解答](#sol-5-12)

设有限维向量空间构成短正合列
$$
0\to U\xrightarrow{\alpha}V\xrightarrow{\beta}W\to0.
$$
证明存在子空间 $S\le V$ 使 $V=\alpha(U)\oplus S$ 且 $\beta|_S:S\to W$ 为同构。

> 题源/归属：经典命题 · 自拟重述

## 题 5.13 秩稳定与像核交的判据 {#prob-5-13}

[查看对应解答](#sol-5-13)

设 $T:V\to V$，$V$ 有限维，$k\ge0$。证明以下条件等价：
$$
\operatorname{rank}T^{k+1}=\operatorname{rank}T^k,
\qquad
\operatorname{im}T^k\cap\ker T=\{0\}.
$$

> 题源/归属：经典命题·自拟重述

## 题 5.14 幂零算子的像核链 {#prob-5-14}

[查看对应解答](#sol-5-14)

若 $N^m=0$，证明 $\ker N\subseteq\ker N^2\subseteq\cdots$，且 $\operatorname{im}N\supseteq\operatorname{im}N^2\supseteq\cdots$。

> 题源/归属：经典命题 · 自拟重述

## 题 6.11 加边矩阵的秩判据 {#prob-6-11}

[查看对应解答](#sol-6-11)

设 $A\in\mathbb F^{n\times n}$ 可逆，$b,c\in\mathbb F^n$，$d\in\mathbb F$。证明
$$
\operatorname{rank}\begin{pmatrix}A&b\\c^T&d\end{pmatrix}
=n+\operatorname{rank}(d-c^TA^{-1}b),
$$
其中右端最后一项是标量的秩（零时为 $0$，非零时为 $1$）。

> 题源/归属：经典命题 · 自拟重述

## 题 6.12 秩一扰动的秩变化 {#prob-6-12}

[查看对应解答](#sol-6-12)

证明对列向量 $u,v$，$|\operatorname{rank}(A+uv^*)-\operatorname{rank}A|\le1$。

> 题源/归属：经典命题 · 自拟重述

## 题 6.13 交换子的秩上界 {#prob-6-13}

[查看对应解答](#sol-6-13)

设 $A,B\in\mathbb F^{n\times n}$，交换子记为
$$
[A,B]=AB-BA.
$$
证明
$$
\operatorname{rank}[A,B]
\le 2\min\{\operatorname{rank}A,\operatorname{rank}B\}.
$$

> 题源/归属：经典命题·自拟重述

## 题 6.14 可逆块初等矩阵 {#prob-6-14}

[查看对应解答](#sol-6-14)

证明 $\begin{pmatrix}I&X\\0&I\end{pmatrix}^{-1}=\begin{pmatrix}I&-X\\0&I\end{pmatrix}$，并说明这类矩阵为何适合分块消元。

> 题源/归属：经典命题 · 自拟重述

## 题 7.11 过渡矩阵的复合律 {#prob-7-11}

[查看对应解答](#sol-7-11)

若从基 $\mathcal B$ 到 $\mathcal C$ 的坐标变换为 $P$，从 $\mathcal C$ 到 $\mathcal D$ 为 $Q$，证明从 $\mathcal B$ 到 $\mathcal D$ 为 $QP$。

> 题源/归属：经典命题 · 自拟重述

## 题 7.12 湮灭子在同构下的变换 {#prob-7-12}

[查看对应解答](#sol-7-12)

设 $T:V\to W$ 为线性同构，$U\le V$。记 $U^\circ\subseteq V^*$ 为 $U$ 的湮灭子。证明
$$
(TU)^\circ=(T^{-1})^*(U^\circ).
$$

> 题源/归属：经典命题·自拟重述

## 题 7.13 不同定义域与陪域基下的矩阵换基 {#prob-7-13}

[查看对应解答](#sol-7-13)

设 $T:V\to W$。旧基为 $\mathcal B,\mathcal C$，新基为 $\mathcal B',\mathcal C'$，且
$$
[v]_{\mathcal B}=P[v]_{\mathcal B'},\qquad
[w]_{\mathcal C}=Q[w]_{\mathcal C'}.
$$
若 $A=[T]_{\mathcal C\leftarrow\mathcal B}$，证明
$$
[T]_{\mathcal C'\leftarrow\mathcal B'}=Q^{-1}AP.
$$

> 题源/归属：经典命题·自拟重述

## 题 7.14 行列式与定向变化 {#prob-7-14}

[查看对应解答](#sol-7-14)

在实 $n$ 维空间中，证明基变换矩阵 $P$ 的 $\det P$ 的符号决定两组有序基是否同定向。

> 题源/归属：经典命题 · 自拟重述

## 题 8.11 互补投影 {#prob-8-11}

[查看对应解答](#sol-8-11)

若 $P^2=P$，证明 $Q=I-P$ 也是投影，且 $\operatorname{im}Q=\ker P$、$\ker Q=\operatorname{im}P$。

> 题源/归属：经典命题 · 自拟重述

## 题 8.12 可交换正交投影的差平方 {#prob-8-12}

[查看对应解答](#sol-8-12)

设 $P,Q$ 为有限维内积空间上的可交换正交投影。证明
$$
(P-Q)^2=P+Q-2PQ
$$
也是正交投影，并确定其像为
$$
(\operatorname{im}P\cap\ker Q)
\oplus
(\ker P\cap\operatorname{im}Q).
$$

> 题源/归属：经典命题·自拟重述

## 题 8.13 正交投影的算子范数 {#prob-8-13}

[查看对应解答](#sol-8-13)

设 $P$ 是有限维内积空间上的非零正交投影。证明
$$
\|P\|_{op}=1.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 8.14 投影与最近点 {#prob-8-14}

[查看对应解答](#sol-8-14)

设 $P$ 是到子空间 $M$ 的正交投影。证明 $Px$ 是 $M$ 中离 $x$ 最近的唯一点。

> 题源/归属：经典命题 · 自拟重述

## 题 9.11 有理函数的谱映射 {#prob-9-11}

[查看对应解答](#sol-9-11)

设 $A\in\mathbb C^{n\times n}$，多项式 $p,q$ 满足 $q(\lambda)\ne0$ 对所有 $\lambda\in\sigma(A)$。证明
$$
\sigma\bigl(p(A)q(A)^{-1}\bigr)
=\left\{\frac{p(\lambda)}{q(\lambda)}:\lambda\in\sigma(A)\right\}.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 9.12 非零特征空间的显式同构 {#prob-9-12}

[查看对应解答](#sol-9-12)

设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{n\times m}$，并固定 $\lambda\ne0$。证明线性映射
$$
B:E_\lambda(AB)\longrightarrow E_\lambda(BA)
$$
是同构，其逆映射为 $\lambda^{-1}A$。从而 $AB$ 与 $BA$ 在任意非零特征值处具有相同的几何重数。

> 题源/归属：经典命题 · 自拟重述

## 题 9.13 矩阵指数的谱映射 {#prob-9-13}

[查看对应解答](#sol-9-13)

设 $A\in\mathbb C^{n\times n}$。证明
$$
\sigma(e^A)=\{e^\lambda:\lambda\in\sigma(A)\}.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 9.14 三角矩阵的谱 {#prob-9-14}

[查看对应解答](#sol-9-14)

证明上三角矩阵的特征值恰为其对角元。

> 题源/归属：经典命题 · 自拟重述

## 题 10.11 复矩阵的上三角化 {#prob-10-11}

[查看对应解答](#sol-10-11)

证明每个复方阵都与某个上三角矩阵相似。

> 题源/归属：经典命题 · 自拟重述

## 题 10.12 简单谱的交换子 {#prob-10-12}

[查看对应解答](#sol-10-12)

若 $A$ 有 $n$ 个互异特征值且 $AB=BA$，证明 $B$ 在 $A$ 的特征向量基下也是对角矩阵。

> 题源/归属：经典命题 · 自拟重述

## 题 10.13 直和的最小多项式 {#prob-10-13}

[查看对应解答](#sol-10-13)

设 $A=A_1\oplus A_2$。证明 $m_A=\operatorname{lcm}(m_{A_1},m_{A_2})$。

> 题源/归属：经典命题 · 自拟重述

## 题 10.14 对合算子的对角化 {#prob-10-14}

[查看对应解答](#sol-10-14)

若 $T^2=I$ 且域的特征不为 $2$，证明 $T$ 可对角化，特征值只可能为 $\pm1$。

> 题源/归属：经典命题 · 自拟重述

## 题 11.11 Cayley--Hamilton 给出的逆矩阵公式 {#prob-11-11}

[查看对应解答](#sol-11-11)

若 $A$ 可逆，特征多项式写成 $\chi_A(t)=t^n+c_{n-1}t^{n-1}+\cdots+c_0$。证明 $A^{-1}$ 是 $I,A,\dots,A^{n-1}$ 的线性组合。

> 题源/归属：经典命题 · 自拟重述

## 题 11.12 矩阵指数与迹 {#prob-11-12}

[查看对应解答](#sol-11-12)

证明 $\operatorname{tr}(e^{tA})$ 一般不等于 $e^{t\operatorname{tr}A}$，但 $\det(e^{tA})=e^{t\operatorname{tr}A}$。

> 题源/归属：经典命题 · 自拟重述

## 题 11.13 交换矩阵的指数乘法 {#prob-11-13}

[查看对应解答](#sol-11-13)

若 $AB=BA$，证明 $e^{A+B}=e^Ae^B$。

> 题源/归属：经典命题 · 自拟重述

## 题 11.14 矩阵幂张成空间与最小多项式次数 {#prob-11-14}

[查看对应解答](#sol-11-14)

设 $A$ 的最小多项式 $\mu_A$ 的次数为 $d$。证明
$$
I,A,\dots,A^{d-1}
$$
线性无关，而每个 $A^k$（$k\ge d$）都是它们的线性组合；因此
$$
\dim\operatorname{span}\{I,A,A^2,\dots\}=d.
$$

> 题源/归属：经典命题·自拟重述

## 题 12.11 复内积的极化恒等式 {#prob-12-11}

[查看对应解答](#sol-12-11)

在约定内积第一变量线性的复内积空间中证明 $\langle x,y\rangle=\frac14\sum_{k=0}^3 i^k\|x+i^ky\|^2$。

> 题源/归属：经典命题 · 自拟重述

## 题 12.12 Hadamard 不等式的 Gram 证明 {#prob-12-12}

[查看对应解答](#sol-12-12)

设 $A=[a_1\ \cdots\ a_n]\in\mathbb R^{n\times n}$。证明
$$
|\det A|\le\prod_{j=1}^n\|a_j\|,
$$
并刻画非零列情况下的等号条件。

> 题源/归属：经典命题·自拟重述

## 题 12.13 正交补的维数与双重正交补 {#prob-12-13}

[查看对应解答](#sol-12-13)

设 $V$ 为有限维内积空间，$M\le V$。证明
$$
\dim M+\dim M^\perp=\dim V,
\qquad
(M^\perp)^\perp=M.
$$

> 题源/归属：经典命题·自拟重述

## 题 12.14 一维正交投影的最小化恒等式 {#prob-12-14}

[查看对应解答](#sol-12-14)

设 $y\ne0$。证明对任意 $x$ 与标量 $\alpha$，
$$
\|x-\alpha y\|^2
=\left\|x-\frac{\langle x,y\rangle}{\|y\|^2}y\right\|^2
+\|y\|^2\left|\alpha-\frac{\langle x,y\rangle}{\|y\|^2}\right|^2,
$$
并由此求 $\min_\alpha\|x-\alpha y\|$。

> 题源/归属：经典命题·自拟重述

## 题 13.11 正规方程的相容性 {#prob-13-11}

[查看对应解答](#sol-13-11)

证明对任意实矩阵 $A$ 与向量 $b$，正规方程 $A^TAx=A^Tb$ 总有解。

> 题源/归属：经典命题 · 自拟重述

## 题 13.12 加权最小二乘的投影算子 {#prob-13-12}

[查看对应解答](#sol-13-12)

设 $W\succ0$，$A\in\mathbb F^{m\times n}$ 满列秩。定义
$$
P_W=A(A^*WA)^{-1}A^*W.
$$
证明 $P_W^2=P_W$，$\operatorname{im}P_W=\operatorname{im}A$，且
$$
P_W^*W=WP_W.
$$

> 题源/归属：经典命题·自拟重述

## 题 13.13 岭回归帽子矩阵的谱收缩 {#prob-13-13}

[查看对应解答](#sol-13-13)

设 $\lambda>0$，$A\in\mathbb F^{m\times n}$，定义
$$
H_\lambda=A(A^*A+\lambda I)^{-1}A^*.
$$
证明 $H_\lambda$ 为 Hermitian 半正定，且其非零特征值为
$$
\frac{\sigma_i^2}{\sigma_i^2+\lambda},
$$
其中 $\sigma_i$ 是 $A$ 的非零奇异值。特别地，$\|H_\lambda\|_2<1$（若 $A\ne0$）。

> 题源/归属：经典命题·自拟重述

## 题 13.14 最小二乘残差正交性 {#prob-13-14}

[查看对应解答](#sol-13-14)

设 $A\in\mathbb R^{m\times n}$、$b\in\mathbb R^m$。证明 $x_*$ 是最小二乘解当且仅当残差 $r=b-Ax_*$ 与 $\operatorname{col}A$ 正交。

> 题源/归属：经典命题 · 自拟重述

## 题 14.11 Rayleigh 商驻点 {#prob-14-11}

[查看对应解答](#sol-14-11)

设 $A$ 实对称。证明单位球面上 Rayleigh 商 $x^TAx$ 的驻点恰为单位特征向量。

> 题源/归属：经典命题 · 自拟重述

## 题 14.12 Ky Fan 前 k 个特征值和的次可加性 {#prob-14-12}

[查看对应解答](#sol-14-12)

设 $A,B$ 为 Hermitian 矩阵，特征值按降序排列。证明对 $1\le k\le n$，
$$
\sum_{j=1}^k\lambda_j(A+B)
\le
\sum_{j=1}^k\lambda_j(A)
+
\sum_{j=1}^k\lambda_j(B).
$$

> 题源/归属：经典命题·自拟重述

## 题 14.13 主子矩阵的极值夹逼 {#prob-14-13}

[查看对应解答](#sol-14-13)

设 $B$ 是实对称矩阵 $A$ 的主子矩阵。证明 $\lambda_{\min}(A)\le\lambda_{\min}(B)\le\lambda_{\max}(B)\le\lambda_{\max}(A)$。

> 题源/归属：经典命题 · 自拟重述

## 题 14.14 谱范数的对称矩阵公式 {#prob-14-14}

[查看对应解答](#sol-14-14)

证明实对称矩阵 $A$ 的谱范数满足 $\|A\|_2=\max_i|\lambda_i|$。

> 题源/归属：经典命题 · 自拟重述

## 题 15.11 正定二次函数的配方 {#prob-15-11}

[查看对应解答](#sol-15-11)

设 $A\succ0$。证明 $f(x)=\frac12x^TAx-b^Tx+c$ 的唯一极小点为 $A^{-1}b$，并给出最小值。

> 题源/归属：经典命题 · 自拟重述

## 题 15.12 Schur 补与行列式 {#prob-15-12}

[查看对应解答](#sol-15-12)

设 $A$ 可逆。证明 $\det\begin{pmatrix}A&B\\C&D\end{pmatrix}=\det A\,\det(D-CA^{-1}B)$。

> 题源/归属：经典命题 · 自拟重述

## 题 15.13 Loewner 次序下的行列式单调性 {#prob-15-13}

[查看对应解答](#sol-15-13)

设 $0\prec A\preceq B$ 为实对称正定矩阵。证明
$$
\det A\le\det B,
$$
且等号成立当且仅当 $A=B$。

> 题源/归属：经典命题·自拟重述

## 题 15.14 正定矩阵的行列式中点不等式 {#prob-15-14}

[查看对应解答](#sol-15-14)

设 $A,B\succ0$。证明
$$
\det\!\left(\frac{A+B}{2}\right)
\ge\sqrt{\det A\,\det B},
$$
并刻画等号条件。

> 题源/归属：经典命题·自拟重述

## 题 16.11 A 与 A* 的非零奇异谱 {#prob-16-11}

[查看对应解答](#sol-16-11)

证明 $A^*A$ 与 $AA^*$ 的非零特征值（含重数）相同。

> 题源/归属：经典命题 · 自拟重述

## 题 16.12 Frobenius 范数与奇异值 {#prob-16-12}

[查看对应解答](#sol-16-12)

证明 $\|A\|_F^2=\sum_i\sigma_i^2$。

> 题源/归属：经典命题 · 自拟重述

## 题 16.13 伪逆产生正交投影 {#prob-16-13}

[查看对应解答](#sol-16-13)

证明 $AA^+$ 是到 $\operatorname{im}A$ 的正交投影，$A^+A$ 是到 $(\ker A)^\perp$ 的正交投影。

> 题源/归属：经典命题 · 自拟重述

## 题 16.14 2-范数条件数 {#prob-16-14}

[查看对应解答](#sol-16-14)

若 $A$ 可逆，证明 $\kappa_2(A)=\|A\|_2\|A^{-1}\|_2=\sigma_{\max}(A)/\sigma_{\min}(A)$。

> 题源/归属：经典命题 · 自拟重述

## 题 17.11 Jordan 块幂的秩 {#prob-17-11}

[查看对应解答](#sol-17-11)

设 $N=J_m(0)$。证明 $\operatorname{rank}N^k=\max(m-k,0)$。

> 题源/归属：经典命题 · 自拟重述

## 题 17.12 核维数增量与 Jordan 块 {#prob-17-12}

[查看对应解答](#sol-17-12)

设 $N$ 幂零。证明 $\dim\ker N^k-\dim\ker N^{k-1}$ 等于长度至少为 $k$ 的 Jordan 块个数。

> 题源/归属：经典命题 · 自拟重述

## 题 17.13 代数重数等于几何重数的 Jordan 判据 {#prob-17-13}

[查看对应解答](#sol-17-13)

设 $\lambda$ 是复矩阵 $A$ 的特征值。证明：$\lambda$ 的代数重数等于几何重数，当且仅当所有对应于 $\lambda$ 的 Jordan 块大小都为 $1$。

> 题源/归属：经典命题·自拟重述

## 题 17.14 Jordan 块指数的多项式增长 {#prob-17-14}

[查看对应解答](#sol-17-14)

设 $J=\lambda I+N$，$N^m=0$。证明
$$
e^{tJ}=e^{\lambda t}\sum_{k=0}^{m-1}\frac{t^kN^k}{k!},
$$
并据此说明若 $\operatorname{Re}\lambda=0$，则当 $|t|\to\infty$ 时
$$
\|e^{tJ}\|=O(|t|^{m-1}).
$$

> 题源/归属：经典命题 · 自拟重述

## 题 18.11 实斜对称矩阵的 I+A 行列式正性 {#prob-18-11}

[查看对应解答](#sol-18-11)

设 $A^T=-A$ 为实斜对称矩阵。证明
$$
\det(I+A)>0.
$$

> 题源/归属：经典命题·自拟重述

## 题 18.12 正定矩阵与单位阵合同 {#prob-18-12}

[查看对应解答](#sol-18-12)

证明每个实对称正定矩阵 $A$ 都与 $I$ 合同。

> 题源/归属：经典命题 · 自拟重述

## 题 18.13 Hermitian 矩阵的谱定理 {#prob-18-13}

[查看对应解答](#sol-18-13)

说明复 Hermitian 矩阵 $A=A^*$ 的特征值全实，且不同特征值的特征向量正交。

> 题源/归属：经典命题 · 自拟重述

## 题 18.14 非奇异实对称矩阵行列式符号与惯性 {#prob-18-14}

[查看对应解答](#sol-18-14)

设 $A$ 为非奇异实对称矩阵，负惯性指数为 $n_-$. 证明
$$
\operatorname{sgn}(\det A)=(-1)^{n_-}.
$$

> 题源/归属：经典命题·自拟重述

## 题 19.11 Neumann 扰动逆界 {#prob-19-11}

[查看对应解答](#sol-19-11)

设 $\|\cdot\|$ 为次乘矩阵范数。若 $A$ 可逆且 $\|A^{-1}E\|<1$，证明 $A+E$ 可逆，并证明
$$
\|(A+E)^{-1}\|
\le\frac{\|A^{-1}\|}{1-\|A^{-1}E\|}.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 19.12 矩阵指数范数界 {#prob-19-12}

[查看对应解答](#sol-19-12)

对任意次乘矩阵范数证明 $\|e^A\|\le e^{\|A\|}$。

> 题源/归属：经典命题 · 自拟重述

## 题 19.13 正规矩阵的预解式范数 {#prob-19-13}

[查看对应解答](#sol-19-13)

若 $A$ 正规且 $z\notin\sigma(A)$，证明 $\|(zI-A)^{-1}\|_2=1/\operatorname{dist}(z,\sigma(A))$。

> 题源/归属：经典命题 · 自拟重述

## 题 19.14 方阵乘积的谱半径交换性 {#prob-19-14}

[查看对应解答](#sol-19-14)

设 $A,B\in\mathbb C^{n\times n}$。证明
$$
\rho(AB)=\rho(BA).
$$

> 题源/归属：经典命题·自拟重述

## 题 20.11 单纯形的面与重心坐标 {#prob-20-11}

[查看对应解答](#sol-20-11)

设 $p_0,\dots,p_d$ 仿射无关，$\Delta=\operatorname{conv}\{p_0,\dots,p_d\}$。若
$$
x=\sum_{i=0}^d\lambda_ip_i,
\qquad \sum_i\lambda_i=1,
$$
证明：$x\in\Delta$ 当且仅当 $\lambda_i\ge0$；$x$ 位于 $\Delta$ 的相对内部当且仅当所有 $\lambda_i>0$；与顶点 $p_i$ 相对的面满足 $\lambda_i=0$。

> 题源/归属：经典命题 · 自拟重述

## 题 20.12 仿射包的维数 {#prob-20-12}

[查看对应解答](#sol-20-12)

证明 $\operatorname{aff}\{p_0,\dots,p_k\}=p_0+\operatorname{span}\{p_i-p_0:1\le i\le k\}$。

> 题源/归属：经典命题 · 自拟重述

## 题 20.13 重心坐标的增广矩阵公式 {#prob-20-13}

[查看对应解答](#sol-20-13)

设 $p_0,\dots,p_n\in\mathbb R^n$ 仿射独立。证明任意 $x\in\mathbb R^n$ 的重心坐标 $\lambda_0,\dots,\lambda_n$ 唯一满足
$$
\begin{pmatrix}
p_0&p_1&\cdots&p_n\\
1&1&\cdots&1
\end{pmatrix}
\begin{pmatrix}\lambda_0\\\vdots\\\lambda_n\end{pmatrix}
=
\begin{pmatrix}x\\1\end{pmatrix},
$$
并说明系数矩阵为何可逆。

> 题源/归属：经典命题·自拟重述

## 题 20.14 单纯形重心 {#prob-20-14}

[查看对应解答](#sol-20-14)

设 $n$ 维单纯形顶点为 $p_0,\dots,p_n$，定义其顶点重心
$$
g=\frac1{n+1}\sum_{i=0}^n p_i.
$$
证明任意仿射映射 $F$ 都满足
$$
F(g)=\frac1{n+1}\sum_{i=0}^nF(p_i).
$$
若 $F$ 在该单纯形的仿射包上单射，说明右端正是像单纯形的重心。

> 题源/归属：经典命题 · 自拟重述

## 题 21.11 两平面夹角 {#prob-21-11}

[查看对应解答](#sol-21-11)

设平面法向分别为 $n_1,n_2\ne0$。证明两平面的锐二面角 $\theta$ 满足 $\cos\theta=|n_1\cdot n_2|/(\|n_1\|\|n_2\|)$。

> 题源/归属：经典命题 · 自拟重述

## 题 21.12 点到两平面交线的投影公式 {#prob-21-12}

[查看对应解答](#sol-21-12)

设两个不平行平面组成方程组
$$
Nx=d,
\qquad
N=\begin{pmatrix}n_1^T\\n_2^T\end{pmatrix}
$$
且 $N$ 满行秩。证明给定点 $p\in\mathbb R^3$ 到交线的最近点为
$$
x_*=p-N^T(NN^T)^{-1}(Np-d).
$$

> 题源/归属：经典命题·自拟重述

## 题 21.13 异面直线公共垂线方向 {#prob-21-13}

[查看对应解答](#sol-21-13)

两条非平行空间直线方向为 $u,v$。证明任一同时垂直于两直线的方向都平行于 $u\times v$。

> 题源/归属：经典命题 · 自拟重述

## 题 21.14 直线方向与平面的平行判据 {#prob-21-14}

[查看对应解答](#sol-21-14)

设直线
$$
x=x_0+tv,\qquad v\ne0,
$$
与平面
$$
n\cdot x=d,\qquad n\ne0.
$$
证明直线方向平行于平面当且仅当 $n\cdot v=0$。在此条件下，若 $n\cdot x_0=d$，则整条直线包含于平面；若 $n\cdot x_0\ne d$，则直线与平面平行且不相交。

> 题源/归属：经典命题 · 自拟重述

## 题 22.11 点到球面的距离与最近点 {#prob-22-11}

[查看对应解答](#sol-22-11)

设球面 $S=\{x:\|x-c\|=R\}$，$R>0$。证明点 $p$ 到球面的距离为
$$
d(p,S)=\bigl|\|p-c\|-R\bigr|.
$$
当 $p\ne c$ 时求出最近点。

> 题源/归属：经典命题·自拟重述

## 题 22.12 空间三角形面积 {#prob-22-12}

[查看对应解答](#sol-22-12)

证明三点 $p,q,r\in\mathbb R^3$ 构成的三角形面积为 $\frac12\|(q-p)\times(r-p)\|$。

> 题源/归属：经典命题 · 自拟重述

## 题 22.13 两平行直线距离 {#prob-22-13}

[查看对应解答](#sol-22-13)

设 $L_1:p+tu$ 与 $L_2:q+tu$，$u\ne0$。证明距离为 $\|(q-p)\times u\|/\|u\|$。

> 题源/归属：经典命题 · 自拟重述

## 题 22.14 点到超平面距离的 n 维公式 {#prob-22-14}

[查看对应解答](#sol-22-14)

在 $\mathbb R^n$ 中，设超平面
$$
a^Tx=b,\qquad a\ne0.
$$
证明点 $x_0$ 到该超平面的距离为
$$
\frac{|a^Tx_0-b|}{\|a\|}.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 23.11 椭圆离心率与准线 {#prob-23-11}

[查看对应解答](#sol-23-11)

对椭圆 $x^2/a^2+y^2/b^2=1$，$a>b>0$，令 $c^2=a^2-b^2$、$e=c/a$。证明对右焦点 $F=(c,0)$ 与准线 $x=a/e$，任一点 $P$ 满足 $PF=e\,d(P,\ell)$。

> 题源/归属：经典命题 · 自拟重述

## 题 23.12 标准双曲线的切线方程 {#prob-23-12}

[查看对应解答](#sol-23-12)

设点 $(x_0,y_0)$ 位于双曲线
$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1.
$$
证明其切线方程为
$$
\frac{xx_0}{a^2}-\frac{yy_0}{b^2}=1.
$$

> 题源/归属：经典命题·自拟重述

## 题 23.13 标准抛物线的切线方程 {#prob-23-13}

[查看对应解答](#sol-23-13)

设 $(x_0,y_0)$ 位于抛物线 $y^2=4ax$（$a\ne0$）。证明其切线方程为
$$
yy_0=2a(x+x_0).
$$

> 题源/归属：经典命题·自拟重述

## 题 23.14 隐式二次曲线的切线 {#prob-23-14}

[查看对应解答](#sol-23-14)

设 $F(x)=x^TQx+2g^Tx+c$，$Q=Q^T$。若 $F(p)=0$ 且 $\nabla F(p)=2(Qp+g)\ne0$，证明切线/切超平面为 $(Qp+g)^T(x-p)=0$。

> 题源/归属：经典命题 · 自拟重述

## 题 24.11 一般中心二次曲线的平移消线性项 {#prob-24-11}

[查看对应解答](#sol-24-11)

设 $F(x)=x^TQx+2g^Tx+c$，$Q$ 可逆对称。证明平移 $x=y-Q^{-1}g$ 可消去线性项。

> 题源/归属：经典命题 · 自拟重述

## 题 24.12 二次部分判别式的旋转不变性 {#prob-24-12}

[查看对应解答](#sol-24-12)

二维二次型矩阵 $Q$ 在正交旋转 $R$ 下变为 $R^TQR$。证明 $\det Q$、$\operatorname{tr}Q$ 以及 $B^2-4AC=-4\det Q$ 均不变。

> 题源/归属：经典命题 · 自拟重述

## 题 24.13 奇异二次部分时中心的全部解 {#prob-24-13}

[查看对应解答](#sol-24-13)

设平面二次曲线
$$
F(x)=x^TQx+2g^Tx+c=0,
$$
其中 $Q=Q^T$ 允许奇异。证明中心存在当且仅当 $-g\in\operatorname{im}Q$；若 $x_0$ 是一个中心，则全部中心组成仿射空间
$$
x_0+\ker Q.
$$

> 题源/归属：经典命题·自拟重述

## 题 24.14 奇异情形中心化后的常数项 {#prob-24-14}

[查看对应解答](#sol-24-14)

沿用 $F(x)=x^TQx+2g^Tx+c$，$Q=Q^T$。假设中心存在，并令 $Q^+$ 为 Moore--Penrose 伪逆。证明任一中心平移后都有
$$
F(x_0+y)=y^TQy+c-g^TQ^+g,
$$
右端常数与所选中心无关。

> 题源/归属：经典命题·自拟重述

## 题 25.11 椭球切平面到中心的距离 {#prob-25-11}

[查看对应解答](#sol-25-11)

设 $Q\succ0$，$p^TQp=1$。证明椭球 $x^TQx=1$ 在 $p$ 处的切平面
$$
p^TQx=1
$$
到原点的距离为
$$
\frac1{\|Qp\|}.
$$

> 题源/归属：经典命题·自拟重述

## 题 25.12 椭球支撑函数 {#prob-25-12}

[查看对应解答](#sol-25-12)

设 $Q\succ0$。证明椭球 $E=\{x:x^TQx\le1\}$ 的支撑函数为 $h_E(u)=\max_{x\in E}u^Tx=\sqrt{u^TQ^{-1}u}$。

> 题源/归属：经典命题 · 自拟重述

## 题 25.13 中心二次曲面的紧致性判据 {#prob-25-13}

[查看对应解答](#sol-25-13)

设 $Q=Q^T$ 可逆，考虑
$$
S_\rho=\{x\in\mathbb R^n:x^TQx=\rho\}.
$$
证明 $S_\rho$ 非空且紧，当且仅当 $Q\succ0,\rho\ge0$，或 $Q\prec0,\rho\le0$。其中 $\rho=0$ 时 $S_\rho=\{0\}$；若要求非退化紧致二次曲面，则须严格同号。

> 题源/归属：经典命题·自拟重述

## 题 25.14 球面的切平面与外部判据 {#prob-25-14}

[查看对应解答](#sol-25-14)

设球面 $\|x-c\|^2=R^2$，$p$ 在球面上。证明切平面为
$$
(p-c)\cdot(x-c)=R^2.
$$
并证明原点（或任意点 $q$）位于切平面的哪一侧由 $(p-c)\cdot(q-c)-R^2$ 的符号决定。

> 题源/归属：经典命题·自拟重述

## 题 26.11 仿射变换保持仿射独立 {#prob-26-11}

[查看对应解答](#sol-26-11)

设 $F(x)=Ax+b$ 且 $A$ 可逆。证明点组 $p_0,\dots,p_k$ 仿射独立当且仅当 $F(p_0),\dots,F(p_k)$ 仿射独立。

> 题源/归属：经典命题 · 自拟重述

## 题 26.12 可逆仿射变换下超平面的方程 {#prob-26-12}

[查看对应解答](#sol-26-12)

设 $F(x)=Ax+b$，$A$ 可逆。超平面
$$
H=\{x:n^Tx=d\}
$$
的像仍是超平面。求 $F(H)$ 的方程。

> 题源/归属：经典命题·自拟重述

## 题 26.13 仿射子空间的像 {#prob-26-13}

[查看对应解答](#sol-26-13)

若 $M=p+U$ 是仿射子空间，$F(x)=Ax+b$，证明 $F(M)=F(p)+A(U)$；若 $A$ 可逆，则维数保持。

> 题源/归属：经典命题 · 自拟重述

## 题 26.14 平行体体积与行列式 {#prob-26-14}

[查看对应解答](#sol-26-14)

证明由 $v_1,\dots,v_n$ 张成的平行体体积为 $|\det[v_1\ \cdots\ v_n]|$。

> 题源/归属：经典命题 · 自拟重述

## 题 27.11 正定矩阵定义的椭球坐标变换 {#prob-27-11}

[查看对应解答](#sol-27-11)

设 $Q\succ0$。证明线性同构
$$
y=Q^{1/2}x
$$
把椭球 $x^TQx\le1$ 双射到欧几里得单位球；反变换 $x=Q^{-1/2}y$ 把单位球双射到该椭球。说明该变换一般并非欧几里得等距变换。

> 题源/归属：经典命题·自拟重述

## 题 27.12 广义特征值的倒数对偶 {#prob-27-12}

[查看对应解答](#sol-27-12)

设 $A,B\succ0$。证明 $(A,B)$ 的广义特征值的倒数，正是 $(B,A)$ 的广义特征值；该结论不要求 $A,B$ 交换。

> 题源/归属：经典命题·自拟重述

## 题 27.13 白化变换 {#prob-27-13}

[查看对应解答](#sol-27-13)

设协方差矩阵 $\Sigma\succ0$。证明线性变换 $y=\Sigma^{-1/2}(x-\mu)$ 把协方差变为 $I$。

> 题源/归属：经典命题 · 自拟重述

## 题 27.14 正定度量下的 Cauchy--Schwarz {#prob-27-14}

[查看对应解答](#sol-27-14)

设 $Q\succ0$，定义 $\langle x,y\rangle_Q=x^TQy$。证明 $|x^TQy|^2\le(x^TQx)(y^TQy)$。

> 题源/归属：经典命题 · 自拟重述

## 题 28.11 正交投影不增加 k 维体积 {#prob-28-11}

[查看对应解答](#sol-28-11)

设 $P$ 是 $\mathbb R^n$ 上的正交投影，$v_1,\dots,v_k\in\mathbb R^n$。证明
$$
\operatorname{Vol}_k(Pv_1,\dots,Pv_k)
\le \operatorname{Vol}_k(v_1,\dots,v_k).
$$

> 题源/归属：经典命题 · 自拟重述

## 题 28.12 Gram 行列式为零的线性相关判据 {#prob-28-12}

[查看对应解答](#sol-28-12)

设 $v_1,\dots,v_k\in\mathbb R^n$，Gram 矩阵 $G=(v_i\cdot v_j)$。证明
$$
\det G=0
$$
当且仅当 $v_1,\dots,v_k$ 线性相关。

> 题源/归属：经典命题·自拟重述

## 题 28.13 重心坐标与对面高之比 {#prob-28-13}

[查看对应解答](#sol-28-13)

设 $p_0,\dots,p_n$ 构成非退化 $n$-单纯形，$x$ 位于其内部，重心坐标为
$$
x=\sum_{i=0}^n\lambda_i p_i,
\qquad \sum_i\lambda_i=1.
$$
对每个 $i$，记 $F_i$ 为与顶点 $p_i$ 相对的面，$h_i(x)$、$h_i(p_i)$ 分别为 $x$、$p_i$ 到 $F_i$ 的有向距离（取同一朝向）。证明
$$
\lambda_i=\frac{h_i(x)}{h_i(p_i)}.
$$

> 题源/归属：经典命题·自拟重述

## 题 28.14 Cauchy--Binet 的体积解释 {#prob-28-14}

[查看对应解答](#sol-28-14)

设 $A\in\mathbb R^{m\times n}$，$m\ge n$。证明 $\det(A^TA)=\sum_{|I|=n}\det(A_I)^2$。

> 题源/归属：经典命题 · 自拟重述

## 题 29.11 非退化二次曲线的极性是对合 {#prob-29-11}

[查看对应解答](#sol-29-11)

设非退化射影二次曲线由可逆对称矩阵 $C$ 给出。对点 $p$ 定义极线
$$
\ell=Cp,
$$
对直线 $\ell$ 定义极点
$$
p=C^{-1}\ell.
$$
证明这两个构造互为逆（按射影比例意义）。

> 题源/归属：经典命题·自拟重述

## 题 29.12 共轭点的对称性 {#prob-29-12}

[查看对应解答](#sol-29-12)

设 $C=C^T$ 可逆。称两点 $p,q$ 关于二次曲线 $x^TCx=0$ 共轭，如果 $q$ 位于 $p$ 的极线上，即
$$
p^TCq=0.
$$
证明该关系是对称的。

> 题源/归属：经典命题·自拟重述

## 题 29.13 射影直线上的交比不变性 {#prob-29-13}

[查看对应解答](#sol-29-13)

设射影直线上的四个互异点在某仿射坐标中为 $x_1,x_2,x_3,x_4$，交比定义为
$$
[x_1,x_2;x_3,x_4]
=\frac{(x_3-x_1)(x_4-x_2)}{(x_3-x_2)(x_4-x_1)}.
$$
证明在分式线性变换
$$
f(x)=\frac{ax+b}{cx+d},\qquad ad-bc\ne0,
$$
下交比保持不变（假设各表达式有定义；无穷远点由极限理解）。

> 题源/归属：经典命题·自拟重述

## 题 29.14 中心二次曲线的中心之极线 {#prob-29-14}

[查看对应解答](#sol-29-14)

用齐次坐标表示中心二次曲线
$$
x^TQx=1,
$$
其中 $Q$ 可逆对称。其齐次矩阵为
$$
C=\begin{pmatrix}Q&0\\0&-1\end{pmatrix}.
$$
证明仿射中心 $O=(0,\dots,0,1)^T$ 的极线（高维时为极超平面）就是无穷远超平面 $z=0$。

> 题源/归属：经典命题·自拟重述

## 题 30.11 等式约束二次优化的 KKT 矩阵可逆性 {#prob-30-11}

[查看对应解答](#sol-30-11)

设 $H\succ0$，$C\in\mathbb R^{m\times n}$ 满行秩。证明鞍点矩阵
$$
K=\begin{pmatrix}H&C^T\\ C&0\end{pmatrix}
$$
可逆。

> 题源/归属：经典命题·自拟重述

## 题 30.12 广义 Rayleigh 商极值 {#prob-30-12}

[查看对应解答](#sol-30-12)

设 $A=A^T$、$B\succ0$。证明 $R(x)=x^TAx/(x^TBx)$ 的极值等于广义特征值 $Ax=\lambda Bx$ 的最小与最大值。

> 题源/归属：经典命题 · 自拟重述

## 题 30.13 中心化矩阵与 PCA 的平移不变性 {#prob-30-13}

[查看对应解答](#sol-30-13)

设 $m$ 个样本按列组成矩阵 $X\in\mathbb R^{n\times m}$，定义
$$
H=I_m-\frac1m\mathbf1\mathbf1^T.
$$
证明 $H^T=H$、$H^2=H$，且 $XH$ 的各列就是中心化样本。进一步证明给所有样本加同一个向量 $a$ 后，中心化数据不变。

> 题源/归属：经典命题·自拟重述

## 题 30.14 两个仿射子空间的最短距离 {#prob-30-14}

[查看对应解答](#sol-30-14)

设
$$
M=p+U,\qquad N=q+V
$$
是 $\mathbb R^n$ 中两个非空仿射子空间。证明
$$
\operatorname{dist}(M,N)
=\operatorname{dist}(q-p,U+V)
=\bigl\|P_{(U+V)^\perp}(q-p)\bigr\|.
$$
并证明存在最近点对 $x_*\in M,y_*\in N$，其位移向量
$y_*-x_*$ 属于 $(U+V)^\perp$；当两子空间相交时该位移向量为零。

> 题源/归属：经典命题 · 自拟重述

# 进阶训练第六辑完整解答

## 题 1.11 解集上线性泛函何时取定值 {#sol-1-11}

[返回对应试题](#prob-1-11)

**完整解答**

取一个特解 $x_0$。全部解为
$$
x_0+\ker A.
$$
因此 $c^*x$ 在解集上恒定，当且仅当
$$
c^*z=0\qquad(\forall z\in\ker A),
$$
也就是 $c\in(\ker A)^\perp$。有限维基本子空间关系给
$$
(\ker A)^\perp=\operatorname{im}A^*,
$$
故得到充要条件。

若 $c=A^*y$，则任一解 $x$ 满足
$$
c^*x=(A^*y)^*x=y^*Ax=y^*b.
$$
若另有 $A^*y'=c$，则 $y-y'\in\ker A^*$，而可解性给 $b\in\operatorname{im}A=(\ker A^*)^\perp$，所以 $(y-y')^*b=0$。因此共同值与 $y$ 的选择无关。

## 题 1.12 参数右端的可解集合 {#sol-1-12}

[返回对应试题](#prob-1-12)

**完整解答**

可解条件为 $b+tc\in\operatorname{im}A$。令商映射 $\pi:\mathbb F^m\to \mathbb F^m/\operatorname{im}A$，条件等价于 $\pi(b)+t\pi(c)=0$。若 $\pi(c)=0$，则要么无解，要么所有 $t$ 可解；若 $\pi(c)\ne0$，至多有一个 $t$，存在时即单点。

## 题 1.13 齐次解空间在初等行变换下不变 {#sol-1-13}

[返回对应试题](#prob-1-13)

**完整解答**

$Bx=0\iff PAx=0\iff Ax=0$，因为 $P$ 可逆。任意有限次初等行变换等价于左乘可逆初等矩阵的乘积，所以齐次方程解集保持不变。

## 题 1.14 非齐次解集何时是线性子空间 {#sol-1-14}

[返回对应试题](#prob-1-14)

**完整解答**

取特解 $x_0$，解集为 $x_0+\ker A$。若 $b=0$，可取 $x_0=0$，解集正是 $\ker A$，所以是线性子空间。

反之，若解集是线性子空间，则它必须含零向量。于是 $A0=b$，即 $b=0$。因此当 $b\ne0$ 时解集不含原点，只能是线性空间 $\ker A$ 的非平凡仿射平移。

## 题 2.11 拼接矩阵秩与列空间交 {#sol-2-11}

[返回对应试题](#prob-2-11)

**完整解答**

记 $U=\operatorname{col}A$、$V=\operatorname{col}B$。拼接矩阵 $[A\ B]$ 的列空间正是 $U+V$，故
$$
\operatorname{rank}[A\ B]=\dim(U+V).
$$
有限维子空间维数公式给
$$
\dim(U+V)=\dim U+\dim V-\dim(U\cap V),
$$
代入 $\dim U=\operatorname{rank}A$、$\dim V=\operatorname{rank}B$ 即得。特别地，等号
$\operatorname{rank}[A\ B]=\operatorname{rank}A+\operatorname{rank}B$
成立当且仅当两个列空间交为 $\{0\}$。

## 题 2.12 块对角矩阵的秩 {#sol-2-12}

[返回对应试题](#prob-2-12)

**完整解答**

块对角矩阵作用于直和空间时，像空间恰为 $\operatorname{im}A\oplus\operatorname{im}B$。直和维数相加，故秩相加。

## 题 2.13 矩阵幂秩的单调性 {#sol-2-13}

[返回对应试题](#prob-2-13)

**完整解答**

有 $\operatorname{im}A^{k+1}=A(\operatorname{im}A^k)\subseteq\operatorname{im}A^k$，故秩不增。若两者维数相等，则 $A$ 把 $\operatorname{im}A^k$ 映满自身，于是 $A^j(\operatorname{im}A^k)=\operatorname{im}A^k$ 对所有 $j\ge1$，故后续像空间均相同。

## 题 2.14 满秩分解 {#sol-2-14}

[返回对应试题](#prob-2-14)

**完整解答**

从 $A$ 的列空间选一组基作为 $F$ 的列。$A$ 的每一列都唯一写成这些基列的线性组合，把系数组成 $G$ 即得 $A=FG$。因 $F$ 列独立而满列秩；若 $G$ 行秩小于 $r$，则 $\operatorname{rank}A\le\operatorname{rank}G<r$，矛盾。

## 题 3.11 伴随矩阵与逆矩阵公式 {#sol-3-11}

[返回对应试题](#prob-3-11)

**完整解答**

余子式展开给出经典恒等式
$$
A\operatorname{adj}A=\operatorname{adj}A\,A=(\det A)I.
$$
当 $\det A\ne0$ 时两边除以 $\det A$，便得到 $A$ 的左右逆均为 $\operatorname{adj}A/\det A$，故它就是 $A^{-1}$。

## 题 3.12 log det 的方向导数 {#sol-3-12}

[返回对应试题](#prob-3-12)

**完整解答**

因为 $A\succ0$，对充分小的 $|t|$，$A+tH$ 仍正定，从而 $\log\det(A+tH)$ 有定义。Jacobi 公式给
$$
\frac d{dt}\det(A+tH)
=\det(A+tH)\operatorname{tr}((A+tH)^{-1}H).
$$
由链式法则
$$
f'(t)=\frac{(\det(A+tH))'}{\det(A+tH)}
=\operatorname{tr}((A+tH)^{-1}H).
$$
令 $t=0$ 即得
$$
f'(0)=\operatorname{tr}(A^{-1}H).
$$

## 题 3.13 特征多项式的首末系数 {#sol-3-13}

[返回对应试题](#prob-3-13)

**完整解答**

由 Schur 三角化，存在酉矩阵 $U$ 使 $U^*AU=T$ 为上三角矩阵，对角元为特征值 $\lambda_1,\dots,\lambda_n$。相似不改变特征多项式，因此
$$
\chi_A(t)=\prod_{j=1}^n(t-\lambda_j).
$$
$t^{n-1}$ 的系数是 $-\sum_j\lambda_j=-\operatorname{tr}A$，常数项是 $(-1)^n\prod_j\lambda_j=(-1)^n\det A$。

## 题 3.14 交替多项式的 Vandermonde 因子 {#sol-3-14}

[返回对应试题](#prob-3-14)

**完整解答**

固定 $i<j$。令 $x_i=x_j$。此时交换第 $i,j$ 个变量并不改变自变量，而交替性给出
$$
P=-P.
$$
由于 $\operatorname{char}\mathbb F\ne2$，可得 $P=0$。把 $P$ 看成关于 $x_j$ 的一元多项式、其余变量视为系数，因 $x_j=x_i$ 是根，所以因子定理给出
$$
x_j-x_i\mid P.
$$
对所有 $i<j$ 都成立。各线性因子 $x_j-x_i$ 在 $\mathbb F[x_1,\dots,x_n]$ 中不可约且两两不相伴，因而两两互素；于是它们的乘积整除 $P$：
$$
\prod_{1\le i<j\le n}(x_j-x_i)\mid P.
$$

## 题 4.11 第二同构定理 {#sol-4-11}

[返回对应试题](#prob-4-11)

**完整解答**

定义 $\Phi:U\to(U+W)/W$，$u\mapsto u+W$。它是满射，因为任意 $u+w+W=u+W$；其核为 $U\cap W$。第一同构定理立即给出
$$
U/(U\cap W)\cong(U+W)/W.
$$

## 题 4.12 两个子空间的并何时仍为子空间 {#sol-4-12}

[返回对应试题](#prob-4-12)

**完整解答**

若 $U\subseteq V$，则 $U\cup V=V$；另一种包含关系同理，故充分性成立。

反之假设 $U\cup V$ 是子空间，而两者互不包含。可取
$$
u\in U\setminus V,
\qquad
v\in V\setminus U.
$$
由于并集被假设为子空间，$u+v\in U\cup V$。若 $u+v\in U$，则 $v=(u+v)-u\in U$，矛盾；若 $u+v\in V$，则 $u=(u+v)-v\in V$，也矛盾。因此互不包含不可能发生，必要性得证。

## 题 4.13 商空间的泛性质 {#sol-4-13}

[返回对应试题](#prob-4-13)

**完整解答**

定义
$$
\widetilde T(v+U):=Tv.
$$
若 $v+U=v'+U$，则 $v-v'\in U\subseteq\ker T$，所以 $Tv=Tv'$，故定义良好。线性性直接由 $T$ 的线性性得到，并且
$$
(\widetilde T\circ\pi)(v)=\widetilde T(v+U)=Tv.
$$
因此存在性成立。

若另有 $S:V/U\to W$ 也满足 $T=S\circ\pi$，则对任意陪集 $v+U$，
$$
S(v+U)=S(\pi v)=Tv=\widetilde T(v+U),
$$
故 $S=\widetilde T$，唯一性得证。

## 题 4.14 嵌套子空间的余维可加性 {#sol-4-14}

[返回对应试题](#prob-4-14)

**完整解答**

按定义
$$
\operatorname{codim}_V U=\dim V-\dim U,
$$
而
$$
\operatorname{codim}_V W=\dim V-\dim W,
\qquad
\operatorname{codim}_W U=\dim W-\dim U.
$$
后二式相加恰好得到第一式。等价地，由第三同构定理
$$
(V/U)/(W/U)\cong V/W
$$
取维数也可得到同一结论。

## 题 5.11 子空间原像的维数公式 {#sol-5-11}

[返回对应试题](#prob-5-11)

**完整解答**

把 $T$ 限制在 $T^{-1}(S)$ 上：
$$
T|_{T^{-1}(S)}:T^{-1}(S)\to S.
$$
该限制映射的核仍是 $\ker T$，而它的像恰是
$$
S\cap\operatorname{im}T.
$$
因此对这个限制映射应用秩-零度定理：
$$
\dim T^{-1}(S)
=\dim\ker T+\dim(S\cap\operatorname{im}T).
$$

## 题 5.12 短正合列的分裂 {#sol-5-12}

[返回对应试题](#prob-5-12)

**完整解答**

取 $\alpha(U)$ 的一组基并扩充成 $V$ 的基，令新增基向量张成 $S$，则 $V=\alpha(U)\oplus S$。由于 $\ker\beta=\operatorname{im}\alpha=\alpha(U)$，故 $\beta|_S$ 单射。又 $\beta$ 满射。任取 $w\in W$，取 $v\in V$ 使 $\beta(v)=w$，并按 $V=\alpha(U)\oplus S$ 写成 $v=\alpha(u)+s$；于是 $w=\beta(s)$。故 $\beta(S)=W$，所以 $\beta|_S$ 为同构。

## 题 5.13 秩稳定与像核交的判据 {#sol-5-13}

[返回对应试题](#prob-5-13)

**完整解答**

把 $T$ 限制到 $\operatorname{im}T^k$：
$$
T|_{\operatorname{im}T^k}:\operatorname{im}T^k\to \operatorname{im}T^{k+1}.
$$
该限制的核恰为 $\operatorname{im}T^k\cap\ker T$。由秩--零度定理，
$$
\dim\operatorname{im}T^k
=\dim(\operatorname{im}T^k\cap\ker T)+\dim\operatorname{im}T^{k+1}.
$$
因此前后两项秩相等，当且仅当交空间维数为 $0$，也就是交空间为 $\{0\}$。

## 题 5.14 幂零算子的像核链 {#sol-5-14}

[返回对应试题](#prob-5-14)

**完整解答**

若 $N^kx=0$，则 $N^{k+1}x=N(N^kx)=0$，故核递增。若 $y=N^{k+1}x$，则 $y=N^k(Nx)\in\operatorname{im}N^k$，故像递减。

## 题 6.11 加边矩阵的秩判据 {#sol-6-11}

[返回对应试题](#prob-6-11)

**完整解答**

左乘、右乘可逆分块初等矩阵可把原矩阵化为
$$
\begin{pmatrix}I&0\\-c^TA^{-1}&1\end{pmatrix}
\begin{pmatrix}A&b\\c^T&d\end{pmatrix}
\begin{pmatrix}I&-A^{-1}b\\0&1\end{pmatrix}
=
\begin{pmatrix}A&0\\0&d-c^TA^{-1}b\end{pmatrix}.
$$
可逆变换保持秩，故结论成立。

## 题 6.12 秩一扰动的秩变化 {#sol-6-12}

[返回对应试题](#prob-6-12)

**完整解答**

由秩次可加性，$\operatorname{rank}(A+uv^*)\le\operatorname{rank}A+\operatorname{rank}(uv^*)\le\operatorname{rank}A+1$。再写 $A=(A+uv^*)-uv^*$ 得反向估计。

## 题 6.13 交换子的秩上界 {#sol-6-13}

[返回对应试题](#prob-6-13)

**完整解答**

由秩的次可加性，
$$
\operatorname{rank}(AB-BA)
\le\operatorname{rank}(AB)+\operatorname{rank}(BA).
$$
又
$$
\operatorname{rank}(AB),\operatorname{rank}(BA)
\le\min\{\operatorname{rank}A,\operatorname{rank}B\}.
$$
两式合并即得
$$
\operatorname{rank}[A,B]
\le2\min\{\operatorname{rank}A,\operatorname{rank}B\}.
$$
该估计一般并不要求 $A,B$ 可逆或可对角化。

## 题 6.14 可逆块初等矩阵 {#sol-6-14}

[返回对应试题](#prob-6-14)

**完整解答**

直接相乘得到单位块矩阵。左乘或右乘它分别对应给块行或块列加上另一块行/列的线性组合，因此不改变秩与可逆性，是分块高斯消元的基本工具。

## 题 7.11 过渡矩阵的复合律 {#sol-7-11}

[返回对应试题](#prob-7-11)

**完整解答**

按定义 $[v]_{\mathcal C}=P[v]_{\mathcal B}$，$[v]_{\mathcal D}=Q[v]_{\mathcal C}$。代入即得 $[v]_{\mathcal D}=QP[v]_{\mathcal B}$。

## 题 7.12 湮灭子在同构下的变换 {#sol-7-12}

[返回对应试题](#prob-7-12)

**完整解答**

对 $\psi\in W^*$，有
$$
\psi\in(TU)^\circ
\iff \psi(Tu)=0\quad(\forall u\in U)
\iff T^*\psi\in U^\circ.
$$
因为 $T^*:W^*\to V^*$ 是同构，故
$$
\psi\in(TU)^\circ
\iff \psi=(T^{-1})^*\phi\quad\text{for some }\phi\in U^\circ.
$$
于是得到所述集合恒等式。

## 题 7.13 不同定义域与陪域基下的矩阵换基 {#sol-7-13}

[返回对应试题](#prob-7-13)

**完整解答**

任取 $v\in V$。由定义，
$$
[Tv]_{\mathcal C}=A[v]_{\mathcal B}=AP[v]_{\mathcal B'}.
$$
另一方面，$[Tv]_{\mathcal C}=Q[Tv]_{\mathcal C'}$。因此
$$
[Tv]_{\mathcal C'}=Q^{-1}AP[v]_{\mathcal B'}.
$$
这对所有 $v$ 成立，所以新矩阵为 $Q^{-1}AP$。当 $V=W$ 且定义域、陪域同时使用同一组新旧基时，就退化为相似变换公式。

## 题 7.14 行列式与定向变化 {#sol-7-14}

[返回对应试题](#prob-7-14)

**完整解答**

有序基张成的平行体的有向体积在基变换下乘以 $\det P$。因此 $\det P>0$ 保持有向体积符号，$\det P<0$ 反转符号；这正是同定向与反定向的定义。

## 题 8.11 互补投影 {#sol-8-11}

[返回对应试题](#prob-8-11)

**完整解答**

$Q^2=I-2P+P^2=I-P=Q$。若 $x=Qy$，则 $Px=P(I-P)y=0$，故 $\operatorname{im}Q\subseteq\ker P$；反之若 $Px=0$，则 $Qx=x$。核与像的另一式同理。

## 题 8.12 可交换正交投影的差平方 {#sol-8-12}

[返回对应试题](#prob-8-12)

**完整解答**

因为 $P,Q$ 是可交换自伴幂等算子，可把空间分解为四个共同特征子空间
$$
E_{ab}=\{x:Px=ax,\ Qx=bx\},\qquad a,b\in\{0,1\}.
$$
在 $E_{ab}$ 上，$P-Q$ 的特征值为 $a-b$，所以 $(P-Q)^2$ 的特征值为 $(a-b)^2$：它在 $E_{10},E_{01}$ 上为 $1$，在 $E_{00},E_{11}$ 上为 $0$。因此 $(P-Q)^2$ 是正交投影，像正是
$$
E_{10}\oplus E_{01}
=(\operatorname{im}P\cap\ker Q)
\oplus(\ker P\cap\operatorname{im}Q).
$$
直接展开并用 $PQ=QP$ 也得到
$$
(P-Q)^2=P+Q-2PQ.
$$

## 题 8.13 正交投影的算子范数 {#sol-8-13}

[返回对应试题](#prob-8-13)

**完整解答**

任意 $x$ 可正交分解为 $x=Px+(I-P)x$，因此
$$
\|x\|^2=\|Px\|^2+\|(I-P)x\|^2\ge\|Px\|^2,
$$
故 $\|P\|_{op}\le1$。又因 $P\ne0$，可取非零 $y\in\operatorname{im}P$；归一化后 $\|y\|=1$ 且 $Py=y$，所以 $\|P\|_{op}\ge1$。

## 题 8.14 投影与最近点 {#sol-8-14}

[返回对应试题](#prob-8-14)

**完整解答**

对任意 $y\in M$，分解 $x-y=(x-Px)+(Px-y)$，两项正交。故 $\|x-y\|^2=\|x-Px\|^2+\|Px-y\|^2\ge\|x-Px\|^2$；等号仅当 $y=Px$。

## 题 9.11 有理函数的谱映射 {#sol-9-11}

[返回对应试题](#prob-9-11)

**完整解答**

由多项式谱映射，$0\notin\sigma(q(A))$，故 $q(A)$ 可逆。取 Schur 三角化 $A=UTU^*$；则 $p(T),q(T)$ 都上三角，且 $q(T)^{-1}$ 仍上三角。它们的对角元分别为 $p(\lambda_i)$、$1/q(\lambda_i)$，故乘积的对角元为 $p(\lambda_i)/q(\lambda_i)$。上三角矩阵的谱就是对角元集合，得到结论。

## 题 9.12 非零特征空间的显式同构 {#sol-9-12}

[返回对应试题](#prob-9-12)

**完整解答**

若 $x\in E_\lambda(AB)$，则 $ABx=\lambda x$。由于 $\lambda\ne0$，必有 $Bx\ne0$，并且
$$
BA(Bx)=B(ABx)=\lambda Bx,
$$
故 $B$ 把 $E_\lambda(AB)$ 映入 $E_\lambda(BA)$。同理，$A$ 把 $E_\lambda(BA)$ 映入 $E_\lambda(AB)$。

更关键的是，在 $E_\lambda(AB)$ 上有
$$
(\lambda^{-1}A)\circ B=\lambda^{-1}AB=I,
$$
而在 $E_\lambda(BA)$ 上有
$$
B\circ(\lambda^{-1}A)=\lambda^{-1}BA=I.
$$
因此 $B:E_\lambda(AB)\to E_\lambda(BA)$ 与 $\lambda^{-1}A$ 互为逆映射，故二者为线性同构。于是
$$
\dim E_\lambda(AB)=\dim E_\lambda(BA),
$$
即相应非零特征值的几何重数相同。代数重数的对应关系另由题 9.04（或题 9.16 的特征多项式恒等式）给出。

## 题 9.13 矩阵指数的谱映射 {#sol-9-13}

[返回对应试题](#prob-9-13)

**完整解答**

取 Schur 三角化 $A=UTU^*$，$T$ 上三角且对角元为 $\lambda_i$。由幂级数定义，$e^T$ 仍为上三角矩阵，对角元为 $e^{\lambda_i}$。又 $e^A=Ue^TU^*$，故其特征值正是这些对角元。

## 题 9.14 三角矩阵的谱 {#sol-9-14}

[返回对应试题](#prob-9-14)

**完整解答**

$\lambda I-A$ 仍上三角，故特征多项式 $\det(\lambda I-A)=\prod_i(\lambda-a_{ii})$。其根正是对角元。

## 题 10.11 复矩阵的上三角化 {#sol-10-11}

[返回对应试题](#prob-10-11)

**完整解答**

对维数归纳。$n=1$ 平凡。设 $n>1$。复数域上特征多项式有根，故存在特征向量 $v_1$。把 $v_1$ 扩充为一组基。在该基下，矩阵第一列除首元外全为零，于是具有块形式
$$
\begin{pmatrix}\lambda&*\\0&B\end{pmatrix}.
$$
由归纳假设，可在后 $n-1$ 维子空间中换基把 $B$ 化为上三角；保持 $v_1$ 不变即可得到整个矩阵的上三角形。

## 题 10.12 简单谱的交换子 {#sol-10-12}

[返回对应试题](#prob-10-12)

**完整解答**

若 $Av=\lambda v$，则 $A(Bv)=B(Av)=\lambda Bv$，故 $Bv$ 仍在 $\lambda$-特征空间。该特征空间因简单谱而一维，所以 $Bv$ 是 $v$ 的倍数。对所有特征向量基成立，故 $B$ 对角。

## 题 10.13 直和的最小多项式 {#sol-10-13}

[返回对应试题](#prob-10-13)

**完整解答**

多项式 $p$ 消去 $A$ 当且仅当同时消去两个块，即 $p(A_1)=0$ 且 $p(A_2)=0$。因此消去 $A$ 的首一最低次多项式正是两个最小多项式的最小公倍式。

## 题 10.14 对合算子的对角化 {#sol-10-14}

[返回对应试题](#prob-10-14)

**完整解答**

最小多项式整除 $x^2-1=(x-1)(x+1)$。两因子互异，故最小多项式无重根，从而 $T$ 可对角化；其特征值只能是该多项式的根 $\pm1$。

## 题 11.11 Cayley--Hamilton 给出的逆矩阵公式 {#sol-11-11}

[返回对应试题](#prob-11-11)

**完整解答**

Cayley--Hamilton 给 $A^n+c_{n-1}A^{n-1}+\cdots+c_0I=0$。可逆性等价于 $c_0=(-1)^n\det A\ne0$。右乘 $A^{-1}$ 并解出 $A^{-1}$ 即得。

## 题 11.12 矩阵指数与迹 {#sol-11-12}

[返回对应试题](#prob-11-12)

**完整解答**

第二式由 Schur 三角化或 Jacobi 公式得到。第一式取 $A=I_2$：左边 $2e^t$，右边 $e^{2t}$，一般不等。此例也说明迹与行列式对矩阵函数的行为不同。

## 题 11.13 交换矩阵的指数乘法 {#sol-11-13}

[返回对应试题](#prob-11-13)

**完整解答**

因 $A,B$ 交换，二项式公式对矩阵成立：$(A+B)^n=\sum_{k=0}^n\binom nkA^kB^{n-k}$。把指数级数绝对收敛地展开并按总次数重排，即得 Cauchy 乘积 $e^Ae^B$。

## 题 11.14 矩阵幂张成空间与最小多项式次数 {#sol-11-14}

[返回对应试题](#prob-11-14)

**完整解答**

若 $I,A,\dots,A^{d-1}$ 线性相关，则存在非零多项式 $p$，次数小于 $d$，满足 $p(A)=0$，这与 $\mu_A$ 是最低次数首一湮灭多项式矛盾，故它们线性无关。

把 $\mu_A$ 写成
$$
\mu_A(t)=t^d+c_{d-1}t^{d-1}+\cdots+c_0.
$$
由 $\mu_A(A)=0$，
$$
A^d=-c_{d-1}A^{d-1}-\cdots-c_0I.
$$
再依次乘以 $A$ 并递推，可把所有更高次幂都化为 $I,A,\dots,A^{d-1}$ 的线性组合。因此所述张成空间的维数恰为 $d$。

## 题 12.11 复内积的极化恒等式 {#sol-12-11}

[返回对应试题](#prob-12-11)

**完整解答**

展开 $\|x+i^ky\|^2=\|x\|^2+\|y\|^2+i^{-k}\langle x,y\rangle+i^k\langle y,x\rangle$。乘 $i^k$ 后对 $k=0,1,2,3$ 求和，常数项及共轭项因根和为零而消失，只剩 $4\langle x,y\rangle$。

## 题 12.12 Hadamard 不等式的 Gram 证明 {#sol-12-12}

[返回对应试题](#prob-12-12)

**完整解答**

Gram 矩阵为 $G=A^TA\succeq0$，且
$$
\det G=(\det A)^2.
$$
对列向量依次作 Gram--Schmidt。平行体体积等于每一步正交残量长度之积，而第 $j$ 个正交残量的长度不超过 $\|a_j\|$，故
$$
|\det A|\le\prod_j\|a_j\|.
$$
若所有列非零，则每一步都取等当且仅当前一批列与当前列正交，即所有列两两正交。反之两两正交时显然取等。

## 题 12.13 正交补的维数与双重正交补 {#sol-12-13}

[返回对应试题](#prob-12-13)

**完整解答**

取 $M$ 的一组标准正交基 $e_1,\dots,e_r$，由 Gram--Schmidt/标准正交基扩充定理把它扩充为 $V$ 的标准正交基
$$
e_1,\dots,e_r,e_{r+1},\dots,e_n.
$$
显然
$$
M^\perp=\operatorname{span}(e_{r+1},\dots,e_n),
$$
所以
$$
\dim M^\perp=n-r=\dim V-\dim M.
$$
又总有 $M\subseteq(M^\perp)^\perp$；两边维数均为 $r$，故必相等。

## 题 12.14 一维正交投影的最小化恒等式 {#sol-12-14}

[返回对应试题](#prob-12-14)

**完整解答**

令
$$
\alpha_0=\frac{\langle x,y\rangle}{\|y\|^2},
\qquad r=x-\alpha_0y.
$$
按本书内积约定直接验证 $r\perp y$。于是
$$
x-\alpha y=r+(\alpha_0-\alpha)y
$$
是正交分解，勾股恒等式给题中公式。因此最小值在唯一的 $\alpha=\alpha_0$ 处取得，且
$$
\min_\alpha\|x-\alpha y\|^2
=\|x\|^2-\frac{|\langle x,y\rangle|^2}{\|y\|^2}.
$$

## 题 13.11 正规方程的相容性 {#sol-13-11}

[返回对应试题](#prob-13-11)

**完整解答**

$\ker(A^TA)=\ker A$，故 $\operatorname{im}(A^TA)=(\ker A)^{\perp}=\operatorname{im}A^T$。而 $A^Tb\in\operatorname{im}A^T$，所以必属于 $\operatorname{im}(A^TA)$，正规方程可解。

## 题 13.12 加权最小二乘的投影算子 {#sol-13-12}

[返回对应试题](#prob-13-12)

**完整解答**

记 $M=(A^*WA)^{-1}$。则
$$
P_W^2=AMA^*WAMA^*W
=AM(A^*WA)MA^*W=P_W.
$$
显然 $\operatorname{im}P_W\subseteq\operatorname{im}A$；而对任意 $Ay\in\operatorname{im}A$，
$$
P_WAy=AM(A^*WA)y=Ay,
$$
故像恰为 $\operatorname{im}A$。又因 $W=W^*$、$M=M^*$，
$$
P_W^*W=(WAM A^*)W=WA M A^*W=WP_W.
$$
所以 $P_W$ 是关于加权内积 $\langle u,v\rangle_W=u^*Wv$ 的正交投影。

## 题 13.13 岭回归帽子矩阵的谱收缩 {#sol-13-13}

[返回对应试题](#prob-13-13)

**完整解答**

取 SVD $A=U\Sigma V^*$。则
$$
H_\lambda
=U\Sigma(\Sigma^*\Sigma+\lambda I)^{-1}\Sigma^*U^*.
$$
中间矩阵在奇异向量基中为对角矩阵，其对应 $\sigma_i>0$ 的对角元为
$$
\frac{\sigma_i^2}{\sigma_i^2+\lambda},
$$
其余为 $0$。这些数都属于 $[0,1)$，故 $H_\lambda$ Hermitian 半正定，并且当 $A\ne0$ 时
$$
\|H_\lambda\|_2=\max_i\frac{\sigma_i^2}{\sigma_i^2+\lambda}<1.
$$

## 题 13.14 最小二乘残差正交性 {#sol-13-14}

[返回对应试题](#prob-13-14)

**完整解答**

最小二乘等价于把 $b$ 正交投影到 $\operatorname{col}A$ 上。代数上，正规方程 $A^T(Ax_*-b)=0$ 等价于 $A^Tr=0$，即 $r$ 与 $A$ 的每一列正交，从而与整个列空间正交。

## 题 14.11 Rayleigh 商驻点 {#sol-14-11}

[返回对应试题](#prob-14-11)

**完整解答**

对约束 $x^Tx=1$ 用 Lagrange 乘子，$2Ax=2\lambda x$，故驻点为特征向量。反之单位特征向量显然满足该驻点方程。

## 题 14.12 Ky Fan 前 k 个特征值和的次可加性 {#sol-14-12}

[返回对应试题](#prob-14-12)

**完整解答**

Ky Fan 最大迹原理给
$$
\sum_{j=1}^k\lambda_j(M)
=
\max_{Q^*Q=I_k}\operatorname{tr}(Q^*MQ).
$$
因此对任意满足 $Q^*Q=I_k$ 的 $Q$，
$$
\begin{aligned}
\operatorname{tr}(Q^*(A+B)Q)
&=\operatorname{tr}(Q^*AQ)+\operatorname{tr}(Q^*BQ)\\
&\le\sum_{j=1}^k\lambda_j(A)+\sum_{j=1}^k\lambda_j(B).
\end{aligned}
$$
再对 $Q$ 取最大值，即得到所需不等式。$k=1$ 时退化为最大特征值的次可加性。

## 题 14.13 主子矩阵的极值夹逼 {#sol-14-13}

[返回对应试题](#prob-14-13)

**完整解答**

把 $B$ 的向量补零嵌入 $A$ 的全空间，Rayleigh 商保持不变。$B$ 上单位球的 Rayleigh 商取值集合是 $A$ 上单位球取值集合的子集，因此其最小值不小于全局最小值、最大值不大于全局最大值。

## 题 14.14 谱范数的对称矩阵公式 {#sol-14-14}

[返回对应试题](#prob-14-14)

**完整解答**

由正交对角化 $A=Q\Lambda Q^T$，正交变换保持欧几里得范数，故 $\|Ax\|=\|\Lambda Q^Tx\|$。对单位向量最大化得到最大对角绝对值，即 $\max_i|\lambda_i|$。

## 题 15.11 正定二次函数的配方 {#sol-15-11}

[返回对应试题](#prob-15-11)

**完整解答**

令 $x_*=A^{-1}b$。配方得 $f(x)=\frac12(x-x_*)^TA(x-x_*)+c-\frac12b^TA^{-1}b$。第一项非负且仅在 $x=x_*$ 时为零，故极小点唯一，最小值为 $c-\frac12b^TA^{-1}b$。

## 题 15.12 Schur 补与行列式 {#sol-15-12}

[返回对应试题](#prob-15-12)

**完整解答**

用可逆块初等矩阵左乘消去 $C$，得到 $\begin{pmatrix}A&B\\0&D-CA^{-1}B\end{pmatrix}$。所乘矩阵行列式为 $1$，而块上三角矩阵行列式为对角块行列式乘积。

## 题 15.13 Loewner 次序下的行列式单调性 {#sol-15-13}

[返回对应试题](#prob-15-13)

**完整解答**

由 $A\preceq B$，作 $A^{-1/2}$ 合同变换得到
$$
I\preceq C:=A^{-1/2}BA^{-1/2}.
$$
因此 $C$ 的所有特征值 $\lambda_i(C)\ge1$，从而
$$
\det C=\prod_i\lambda_i(C)\ge1.
$$
又
$$
\det C=\frac{\det B}{\det A},
$$
故 $\det A\le\det B$。

若等号成立，则 $\prod_i\lambda_i(C)=1$，而每个因子都至少为 $1$，所以全部 $\lambda_i(C)=1$。因 $C$ 对称，故 $C=I$，于是 $B=A$。反之 $A=B$ 时当然取等。

## 题 15.14 正定矩阵的行列式中点不等式 {#sol-15-14}

[返回对应试题](#prob-15-14)

**完整解答**

令 $C=A^{-1/2}BA^{-1/2}\succ0$，其特征值为 $\lambda_i>0$。则
$$
\det\!\left(\frac{A+B}{2}\right)
=\det A\prod_{i=1}^n\frac{1+\lambda_i}{2}.
$$
对每个 $\lambda_i$ 用标量 AM--GM，
$$
\frac{1+\lambda_i}{2}\ge\sqrt{\lambda_i}.
$$
相乘得
$$
\det\!\left(\frac{A+B}{2}\right)
\ge\det A\sqrt{\prod_i\lambda_i}
=\sqrt{\det A\det B}.
$$
等号要求所有 $\lambda_i=1$，即 $C=I$，也就是 $A=B$。

## 题 16.11 A 与 A* 的非零奇异谱 {#sol-16-11}

[返回对应试题](#prob-16-11)

**完整解答**

若 $A^*Av=\lambda v$ 且 $\lambda>0$，则 $Av\ne0$ 且 $AA^*(Av)=A(A^*Av)=\lambda Av$。反向同理。对每个 $\lambda>0$，$A$ 在相应特征空间间给出同构，故重数相同。

## 题 16.12 Frobenius 范数与奇异值 {#sol-16-12}

[返回对应试题](#prob-16-12)

**完整解答**

$\|A\|_F^2=\operatorname{tr}(A^*A)$。$A^*A$ 为半正定 Hermitian，其特征值为 $\sigma_i^2$（加必要的零），迹等于特征值之和，故结论成立。

## 题 16.13 伪逆产生正交投影 {#sol-16-13}

[返回对应试题](#prob-16-13)

**完整解答**

取 SVD $A=U\Sigma V^*$。则 $AA^+=U\Sigma\Sigma^+U^*$，中间为由若干 $1$ 与 $0$ 组成的对角矩阵，故为到非零左奇异向量张成空间即 $\operatorname{im}A$ 的正交投影。另一式同理。

## 题 16.14 2-范数条件数 {#sol-16-14}

[返回对应试题](#prob-16-14)

**完整解答**

谱范数等于最大奇异值。$A^{-1}$ 的奇异值是 $A$ 奇异值的倒数，因此 $\|A^{-1}\|_2=1/\sigma_{\min}(A)$，相乘即得。

## 题 17.11 Jordan 块幂的秩 {#sol-17-11}

[返回对应试题](#prob-17-11)

**完整解答**

标准 Jordan 幂零块 $N$ 把基向量沿链移动一格。$N^k$ 的像由链中前 $m-k$ 个可达基向量张成，故当 $0\le k<m$ 时秩为 $m-k$；$k\ge m$ 时为零。

## 题 17.12 核维数增量与 Jordan 块 {#sol-17-12}

[返回对应试题](#prob-17-12)

**完整解答**

在一个长度为 $s$ 的 Jordan 块上，$\dim\ker N^k=\min(k,s)$。从 $k-1$ 到 $k$ 的增量在且仅在 $s\ge k$ 时等于 $1$。对各块求和即得。

## 题 17.13 代数重数等于几何重数的 Jordan 判据 {#sol-17-13}

[返回对应试题](#prob-17-13)

**完整解答**

在 Jordan 标准形中，$\lambda$ 的代数重数等于所有 $\lambda$-Jordan 块大小之和，而几何重数
$$
\dim\ker(A-\lambda I)
$$
等于这些 Jordan 块的个数。若块大小分别为 $s_1,\dots,s_r$，则代数重数为 $\sum_i s_i$，几何重数为 $r$。二者相等当且仅当每个 $s_i=1$。这也等价于 $A$ 在广义 $\lambda$-特征空间上的限制已经是标量算子 $\lambda I$。

## 题 17.14 Jordan 块指数的多项式增长 {#sol-17-14}

[返回对应试题](#prob-17-14)

**完整解答**

由于 $\lambda I$ 与 $N$ 交换，
$$
e^{tJ}=e^{\lambda t}e^{tN}
=e^{\lambda t}\sum_{k=0}^{m-1}\frac{t^kN^k}{k!},
$$
其中最后一步利用 $N^m=0$ 使指数级数截断。若 $\operatorname{Re}\lambda=0$，则 $|e^{\lambda t}|=1$（$t\in\mathbb R$），从而对任意固定矩阵范数
$$
\|e^{tJ}\|
\le\sum_{k=0}^{m-1}\frac{|t|^k\|N^k\|}{k!}
=O(|t|^{m-1})
\qquad(|t|\to\infty).
$$
若实际幂零指数小于 $m$，真实多项式次数还会相应降低。

## 题 18.11 实斜对称矩阵的 I+A 行列式正性 {#sol-18-11}

[返回对应试题](#prob-18-11)

**完整解答**

实斜对称矩阵可由实正交变换化为若干二维块
$$
\begin{pmatrix}0&-\mu_j\\ \mu_j&0\end{pmatrix}
$$
以及可能的零块。于是 $I+A$ 的每个二维块行列式为
$$
\det\begin{pmatrix}1&-\mu_j\\ \mu_j&1\end{pmatrix}=1+\mu_j^2>0,
$$
每个一维零块对应因子为 $1$。所有因子相乘仍严格为正，故 $\det(I+A)>0$。特别地，$I+A$ 对任意实斜对称 $A$ 都可逆。

## 题 18.12 正定矩阵与单位阵合同 {#sol-18-12}

[返回对应试题](#prob-18-12)

**完整解答**

取唯一正定平方根 $A^{1/2}$。令 $P=A^{-1/2}$，则 $P^TAP=A^{-1/2}AA^{-1/2}=I$。因此 $A$ 与 $I$ 合同。

## 题 18.13 Hermitian 矩阵的谱定理 {#sol-18-13}

[返回对应试题](#prob-18-13)

**完整解答**

若 $Av=\lambda v$，则 $\lambda\|v\|^2=\langle Av,v\rangle=\langle v,Av\rangle=\overline\lambda\|v\|^2$，故 $\lambda$ 实。若 $Au=\lambda u,Av=\mu v$，则 $\lambda\langle u,v\rangle=\langle Au,v\rangle=\langle u,Av\rangle=\mu\langle u,v\rangle$，$\lambda\ne\mu$ 时内积为零。由此可递归选取酉正交特征基。

## 题 18.14 非奇异实对称矩阵行列式符号与惯性 {#sol-18-14}

[返回对应试题](#prob-18-14)

**完整解答**

由实对称谱定理，$A$ 的全部特征值都为实数且非零。设正特征值有 $n_+$ 个，负特征值有 $n_-$ 个，则
$$
\det A=\prod_{j=1}^n\lambda_j.
$$
每个负特征值贡献一个负号，所以乘积符号恰为
$$
(-1)^{n_-}.
$$
由于负惯性指数在合同变换下不变，这也说明非奇异对称二次型的行列式符号可由惯性直接读出。

## 题 19.11 Neumann 扰动逆界 {#sol-19-11}

[返回对应试题](#prob-19-11)

**完整解答**

$A+E=A(I+A^{-1}E)$。由 Neumann 级数，$I+A^{-1}E$ 可逆且逆范数不超过 $1/(1-\|A^{-1}E\|)$。再乘 $A^{-1}$ 即得。

## 题 19.12 矩阵指数范数界 {#sol-19-12}

[返回对应试题](#prob-19-12)

**完整解答**

由指数级数与三角不等式，$\|e^A\|\le\sum_{k\ge0}\|A^k\|/k!\le\sum_{k\ge0}\|A\|^k/k!=e^{\|A\|}$。

## 题 19.13 正规矩阵的预解式范数 {#sol-19-13}

[返回对应试题](#prob-19-13)

**完整解答**

酉对角化 $A=U\operatorname{diag}(\lambda_i)U^*$。则预解式酉相似于 $\operatorname{diag}((z-\lambda_i)^{-1})$，其谱范数是最大对角模，即 $1/\min_i|z-\lambda_i|$。

## 题 19.14 方阵乘积的谱半径交换性 {#sol-19-14}

[返回对应试题](#prob-19-14)

**完整解答**

Sylvester 行列式恒等式给
$$
\det(I-tAB)=\det(I-tBA)
$$
对所有标量 $t$ 成立。令 $t=1/\lambda$ 并乘以 $\lambda^n$，得到
$$
\det(\lambda I-AB)=\det(\lambda I-BA)
$$
作为 $\lambda$ 的多项式恒等。故 $AB$ 与 $BA$ 有完全相同的特征多项式，从而特征值连同代数重数都相同。取特征值模的最大值得 $\rho(AB)=\rho(BA)$。

## 题 20.11 单纯形的面与重心坐标 {#sol-20-11}

[返回对应试题](#prob-20-11)

**完整解答**

重心坐标唯一。按凸包定义，$x\in\Delta$ 恰表示存在非负系数和为 $1$ 的表示，因此等价于全部 $\lambda_i\ge0$。若某个 $\lambda_i=0$，则 $x$ 落在不含 $p_i$ 的对面凸包上；反之该面上点显然有 $\lambda_i=0$。因此内部点不能有零坐标。若全部 $\lambda_i>0$，则在重心坐标空间的标准单纯形中对应内部点，而仿射同构保持相对内部，故 $x$ 位于 $\Delta$ 内部。

## 题 20.12 仿射包的维数 {#sol-20-12}

[返回对应试题](#prob-20-12)

**完整解答**

任意仿射组合 $\sum_i\lambda_ip_i$，系数和为 $1$，可写成 $p_0+\sum_{i\ge1}\lambda_i(p_i-p_0)$。反之右侧任一点显然可整理成系数和为 $1$ 的仿射组合。

## 题 20.13 重心坐标的增广矩阵公式 {#sol-20-13}

[返回对应试题](#prob-20-13)

**完整解答**

重心表示 $x=\sum_i\lambda_i p_i$ 与条件 $\sum_i\lambda_i=1$ 合并后正是题中的增广线性系统。

若系数矩阵不可逆，则存在不全为零的 $c_i$ 使
$$
\sum_i c_ip_i=0,\qquad \sum_i c_i=0,
$$
这正是 $p_0,\dots,p_n$ 仿射相关，与假设矛盾。因此系数矩阵可逆，系统对每个 $x$ 有唯一解，也就是唯一重心坐标。

## 题 20.14 单纯形重心 {#sol-20-14}

[返回对应试题](#prob-20-14)

**完整解答**

重心 $g$ 的重心坐标全为 $1/(n+1)$。仿射映射保持系数和为 $1$ 的仿射组合，因此
$$
F(g)
=F\left(\frac1{n+1}\sum_{i=0}^np_i\right)
=\frac1{n+1}\sum_{i=0}^nF(p_i).
$$
这条恒等式对任意仿射映射都成立，即使像发生降维也成立。若 $F$ 在原单纯形的仿射包上单射，则 $F(p_0),\dots,F(p_n)$ 仍仿射独立，构成一个 $n$ 维像单纯形，而上式正说明 $F(g)$ 是它的顶点重心。

## 题 21.11 两平面夹角 {#sol-21-11}

[返回对应试题](#prob-21-11)

**完整解答**

平面夹角按定义等于其法向夹角的锐角版本。普通向量夹角余弦为 $(n_1\cdot n_2)/(\|n_1\|\|n_2\|)$，取绝对值即可把补角识别为同一二面角。

## 题 21.12 点到两平面交线的投影公式 {#sol-21-12}

[返回对应试题](#prob-21-12)

**完整解答**

交线是仿射约束集 $\{x:Nx=d\}$。最近点的修正向量必须位于其法空间 $\operatorname{im}N^T$，故写
$$
x=p-N^T\lambda.
$$
代入约束得到
$$
Np-NN^T\lambda=d.
$$
由于 $N$ 满行秩，$NN^T\succ0$ 可逆，所以
$$
\lambda=(NN^T)^{-1}(Np-d),
$$
从而
$$
x_*=p-N^T(NN^T)^{-1}(Np-d).
$$
残差 $p-x_*=N^T\lambda$ 与交线的方向空间 $\ker N$ 正交，因此 $x_*$ 的确是唯一最近点。

## 题 21.13 异面直线公共垂线方向 {#sol-21-13}

[返回对应试题](#prob-21-13)

**完整解答**

同时垂直于 $u,v$ 的向量属于 $\operatorname{span}\{u,v\}^\perp$。当 $u,v$ 不平行时该正交补是一维，而 $u\times v$ 非零且位于其中，因此该方向空间由 $u\times v$ 张成。

## 题 21.14 直线方向与平面的平行判据 {#sol-21-14}

[返回对应试题](#prob-21-14)

**完整解答**

沿直线有
$$
n\cdot(x_0+tv)=n\cdot x_0+t(n\cdot v).
$$
直线方向位于平面的方向空间，当且仅当
$$
n\cdot v=0.
$$
此时 $n\cdot x$ 沿整条直线恒等于 $n\cdot x_0$。所以若
$n\cdot x_0=d$，则每一点都满足平面方程，直线包含于平面；若
$n\cdot x_0\ne d$，则没有任何点满足平面方程，直线与平面平行且不相交。

## 题 22.11 点到球面的距离与最近点 {#sol-22-11}

[返回对应试题](#prob-22-11)

**完整解答**

对任意 $x\in S$，反三角不等式给
$$
\|p-x\|\ge\bigl|\|p-c\|-\|x-c\|\bigr|
=\bigl|\|p-c\|-R\bigr|.
$$
若 $p\ne c$，令 $u=(p-c)/\|p-c\|$。取
$$
x_*=c+Ru,
$$
则 $x_*\in S$，并且 $p,c,x_*$ 共线，直接得到
$$
\|p-x_*\|=\bigl|\|p-c\|-R\bigr|.
$$
故下界达到。若 $p=c$，任意球面点都是最近点，距离为 $R$。

## 题 22.12 空间三角形面积 {#sol-22-12}

[返回对应试题](#prob-22-12)

**完整解答**

叉积模长等于以两个边向量为邻边的平行四边形面积 $\|q-p\|\|r-p\|\sin\theta$。三角形面积正好是该平行四边形的一半。

## 题 22.13 两平行直线距离 {#sol-22-13}

[返回对应试题](#prob-22-13)

**完整解答**

$q-p$ 在垂直于 $u$ 的方向上的分量长度就是两平行直线距离。叉积模为 $\|q-p\|\|u\|\sin\theta$，除以 $\|u\|$ 恰得该垂直分量长度。

## 题 22.14 点到超平面距离的 n 维公式 {#sol-22-14}

[返回对应试题](#prob-22-14)

**完整解答**

单位法向为 $a/\|a\|$。取超平面上一点 $y$，则 $a^T(x_0-y)=a^Tx_0-b$，其在单位法向上的投影绝对值即给下界。沿法向从 $x_0$ 移动到超平面可达到该下界。

## 题 23.11 椭圆离心率与准线 {#sol-23-11}

[返回对应试题](#prob-23-11)

**完整解答**

设 $P=(x,y)$。由椭圆方程，$PF^2=(x-c)^2+y^2=(a-ex)^2$，故 $PF=a-ex$（椭圆上 $x\le a<a/e$）。而到准线距离为 $a/e-x$，乘 $e$ 得 $a-ex$。

## 题 23.12 标准双曲线的切线方程 {#sol-23-12}

[返回对应试题](#prob-23-12)

**完整解答**

令
$$
F(x,y)=\frac{x^2}{a^2}-\frac{y^2}{b^2}-1.
$$
在曲线点 $(x_0,y_0)$ 处，梯度
$$
\nabla F(x_0,y_0)=\left(\frac{2x_0}{a^2},-\frac{2y_0}{b^2}\right)
$$
不为零，因此切线由
$$
\nabla F(x_0,y_0)\cdot((x,y)-(x_0,y_0))=0
$$
给出。展开后利用 $x_0^2/a^2-y_0^2/b^2=1$，即化为题中公式。

## 题 23.13 标准抛物线的切线方程 {#sol-23-13}

[返回对应试题](#prob-23-13)

**完整解答**

令 $F(x,y)=y^2-4ax$。在曲线点 $(x_0,y_0)$ 处
$$
\nabla F=(-4a,2y_0)\ne0.
$$
切线方程为
$$
-4a(x-x_0)+2y_0(y-y_0)=0.
$$
整理并使用 $y_0^2=4ax_0$：
$$
y_0y=2ax-2ax_0+y_0^2
=2a(x+x_0).
$$

## 题 23.14 隐式二次曲线的切线 {#sol-23-14}

[返回对应试题](#prob-23-14)

**完整解答**

正则水平集的法向是梯度 $\nabla F(p)$。切空间由所有与法向正交的位移 $x-p$ 构成，因此方程为 $\nabla F(p)^T(x-p)=0$；除以 $2$ 即得。

## 题 24.11 一般中心二次曲线的平移消线性项 {#sol-24-11}

[返回对应试题](#prob-24-11)

**完整解答**

代入并展开：$F=y^TQy-2g^Ty+g^TQ^{-1}g+2g^Ty-2g^TQ^{-1}g+c=y^TQy+c-g^TQ^{-1}g$。线性项完全抵消。

## 题 24.12 二次部分判别式的旋转不变性 {#sol-24-12}

[返回对应试题](#prob-24-12)

**完整解答**

相似/正交合同 $R^TQR=R^{-1}QR$ 保持迹与行列式。若 $Q=\begin{pmatrix}A&B/2\\B/2&C\end{pmatrix}$，则 $B^2-4AC=-4\det Q$，故也不变。

## 题 24.13 奇异二次部分时中心的全部解 {#sol-24-13}

[返回对应试题](#prob-24-13)

**完整解答**

中心平移的条件是一次项消失，即
$$
Qx_0=-g.
$$
因此中心存在恰好等价于 $-g$ 属于 $Q$ 的像。若 $x_0$ 是一个解，则另一个 $x$ 也是中心当且仅当
$$
Q(x-x_0)=0,
$$
即 $x-x_0\in\ker Q$。因此所有中心正是 $x_0+\ker Q$。当 $Q$ 可逆时核为零，于是中心唯一。

## 题 24.14 奇异情形中心化后的常数项 {#sol-24-14}

[返回对应试题](#prob-24-14)

**完整解答**

中心存在意味着 $g\in\operatorname{im}Q$。全部中心可写为
$$
x_0=-Q^+g+z,\qquad z\in\ker Q.
$$
因对称矩阵满足 $\operatorname{im}Q=(\ker Q)^\perp$，有 $g^Tz=0$。又 $Qx_0=-g$，故
$$
F(x_0)=x_0^TQx_0+2g^Tx_0+c
=g^Tx_0+c
=c-g^TQ^+g.
$$
由中心化展开式，线性项为零，所以
$$
F(x_0+y)=y^TQy+F(x_0),
$$
得到结论。

## 题 25.11 椭球切平面到中心的距离 {#sol-25-11}

[返回对应试题](#prob-25-11)

**完整解答**

切平面的法向量为 $Qp$，方程为
$$
(Qp)^Tx=1.
$$
一般超平面 $n^Tx=d$ 到原点的距离是 $|d|/\|n\|$。这里 $n=Qp$、$d=1$，故距离为
$$
\frac1{\|Qp\|}.
$$

## 题 25.12 椭球支撑函数 {#sol-25-12}

[返回对应试题](#prob-25-12)

**完整解答**

令 $y=Q^{1/2}x$，则约束为 $\|y\|\le1$，目标为 $(Q^{-1/2}u)^Ty$。由 Cauchy--Schwarz，最大值是 $\|Q^{-1/2}u\|=\sqrt{u^TQ^{-1}u}$，且沿该方向取到。

## 题 25.13 中心二次曲面的紧致性判据 {#sol-25-13}

[返回对应试题](#prob-25-13)

**完整解答**

若 $Q\succ0$，则
$$
\lambda_{\min}(Q)\|x\|^2\le x^TQx.
$$
故 $\rho>0$ 时 $S_\rho$ 有界；它又是连续函数的闭水平集，因此紧。$\rho=0$ 时正定性迫使 $x=0$，仍是非空紧集；$\rho<0$ 时为空。$Q\prec0$ 时对 $-Q$ 应用同样论证，得到 $\rho\le0$ 的结论。

若 $Q$ 不定，取正、负特征方向 $u,v$，对应特征值 $\lambda>0$、$-\mu<0$。方程在平面 $\operatorname{span}\{u,v\}$ 上化为
$$
\lambda a^2-\mu b^2=\rho.
$$
它对任意 $\rho$ 都有实解，并可令 $|b|\to\infty$ 产生无界解列。因此不定情形不可能既非空又紧。

## 题 25.14 球面的切平面与外部判据 {#sol-25-14}

[返回对应试题](#prob-25-14)

**完整解答**

令 $F(x)=\|x-c\|^2-R^2$，则
$$
\nabla F(p)=2(p-c),
$$
所以切平面为
$$
(p-c)\cdot(x-p)=0.
$$
利用 $(p-c)\cdot(p-c)=R^2$，等价于
$$
(p-c)\cdot(x-c)=R^2.
$$
超平面由线性函数
$$
L(x)=(p-c)\cdot(x-c)-R^2
$$
的零集给出，故任意点 $q$ 所在的半空间正由 $L(q)$ 的正、负号决定。

## 题 26.11 仿射变换保持仿射独立 {#sol-26-11}

[返回对应试题](#prob-26-11)

**完整解答**

仿射独立等价于差向量 $p_i-p_0$ 线性无关。像点差为 $A(p_i-p_0)$；可逆线性映射保持线性无关性，所以两者等价。

## 题 26.12 可逆仿射变换下超平面的方程 {#sol-26-12}

[返回对应试题](#prob-26-12)

**完整解答**

令 $y=Ax+b$，则 $x=A^{-1}(y-b)$。代回原方程：
$$
n^TA^{-1}(y-b)=d.
$$
因此
$$
(A^{-T}n)^Ty=d+(A^{-T}n)^Tb.
$$
故 $F(H)$ 的法向量可取 $A^{-T}n$。这也解释了为什么法向余向量按逆转置变换，而方向向量按 $A$ 变换。

## 题 26.13 仿射子空间的像 {#sol-26-13}

[返回对应试题](#prob-26-13)

**完整解答**

对 $x=p+u$，$F(x)=Ap+b+Au=F(p)+Au$，故像集合正是所述。若 $A$ 可逆，则 $A|_U$ 单射，$\dim A(U)=\dim U$。

## 题 26.14 平行体体积与行列式 {#sol-26-14}

[返回对应试题](#prob-26-14)

**完整解答**

单位立方体在线性映射 $x\mapsto Vx$ 下恰变为该平行体，其中 $V=[v_1\cdots v_n]$。行列式是线性映射对有向体积的缩放因子，故普通体积取其绝对值。

## 题 27.11 正定矩阵定义的椭球坐标变换 {#sol-27-11}

[返回对应试题](#prob-27-11)

**完整解答**

因为
$$
x^TQx=\|Q^{1/2}x\|_2^2=\|y\|_2^2,
$$
所以
$$
x^TQx\le1\iff\|y\|_2\le1.
$$
$Q^{1/2}$ 可逆，因此这是双射，逆变换为 $x=Q^{-1/2}y$。

但除非 $Q=I$（更一般地 $Q^{1/2}$ 为正交矩阵，而正定情形这迫使 $Q=I$），该线性变换不会保持普通欧几里得距离，所以不应称为欧几里得等距。它保持的是由 $Q$ 定义的度量与标准欧几里得度量之间的对应。

## 题 27.12 广义特征值的倒数对偶 {#sol-27-12}

[返回对应试题](#prob-27-12)

**完整解答**

若
$$
Ax=\lambda Bx,
\qquad x\ne0,
$$
则左乘 $x^T$ 得
$$
\lambda=\frac{x^TAx}{x^TBx}>0.
$$
于是原方程可改写为
$$
Bx=\lambda^{-1}Ax,
$$
所以 $\lambda^{-1}$ 是矩阵对 $(B,A)$ 的广义特征值，并且同一向量 $x$ 是对应广义特征向量。反向论证完全相同，故两个广义谱互为逐项倒数。注意整个推导没有使用 $AB=BA$。

## 题 27.13 白化变换 {#sol-27-13}

[返回对应试题](#prob-27-13)

**完整解答**

$\operatorname{Cov}(y)=\Sigma^{-1/2}\Sigma\Sigma^{-1/2}=I$。这里利用 $\Sigma^{-1/2}$ 对称，且平移不改变协方差。

## 题 27.14 正定度量下的 Cauchy--Schwarz {#sol-27-14}

[返回对应试题](#prob-27-14)

**完整解答**

令 $u=Q^{1/2}x,v=Q^{1/2}y$。则 $x^TQy=u^Tv$，而两个平方范数分别为 $x^TQx$ 与 $y^TQy$。应用普通 Cauchy--Schwarz 即得。

## 题 28.11 正交投影不增加 k 维体积 {#sol-28-11}

[返回对应试题](#prob-28-11)

**完整解答**

令 $V=[v_1\ \cdots\ v_k]$。投影后 Gram 矩阵为 $V^TPV$，原 Gram 矩阵为 $V^TV$。因为 $0\preceq P\preceq I$，所以
$$
0\preceq V^TPV\preceq V^TV.
$$
若 $V^TV$ 奇异，右侧体积为零且结论平凡。否则令 $G=V^TV\succ0$，则
$$
0\preceq G^{-1/2}V^TPVG^{-1/2}\preceq I,
$$
其特征值均在 $[0,1]$，故行列式不超过 $1$。乘回 $\det G$ 得 $\det(V^TPV)\le\det(V^TV)$，再开平方即得。

## 题 28.12 Gram 行列式为零的线性相关判据 {#sol-28-12}

[返回对应试题](#prob-28-12)

**完整解答**

令 $V=[v_1\ \cdots\ v_k]$，则 $G=V^TV$。对任意 $c\in\mathbb R^k$，
$$
c^TGc=\|Vc\|^2.
$$
因此
$$
Gc=0\iff c^TGc=0\iff Vc=0.
$$
于是 $\ker G=\ker V$。故 $G$ 奇异当且仅当 $V$ 有非零核，也就是列向量 $v_1,\dots,v_k$ 线性相关。

## 题 28.13 重心坐标与对面高之比 {#sol-28-13}

[返回对应试题](#prob-28-13)

**完整解答**

固定 $i$。存在仿射线性函数 $\ell_i$，使
$$
F_i=\{y:\ell_i(y)=0\},
\qquad
\ell_i(p_i)=1.
$$
由于 $p_j\in F_i$（$j\ne i$），有 $\ell_i(p_j)=0$。因此
$$
\ell_i(x)
=\sum_{j=0}^n\lambda_j\ell_i(p_j)
=\lambda_i.
$$
另一方面，仿射函数 $\ell_i$ 的梯度垂直于 $F_i$，所以它与到 $F_i$ 的有向距离只差一个固定比例常数。由 $\ell_i(p_i)=1$ 归一化可知
$$
\ell_i(x)=\frac{h_i(x)}{h_i(p_i)}.
$$
两式合并即得结论。

## 题 28.14 Cauchy--Binet 的体积解释 {#sol-28-14}

[返回对应试题](#prob-28-14)

**完整解答**

这正是 Cauchy--Binet 公式应用于 $A^TA$：$\det(A^TA)=\sum_I\det(A_I^T)\det(A_I)=\sum_I\det(A_I)^2$。几何上它说明 $n$ 维 Gram 体积平方等于所有坐标 $n$-投影体积平方之和。

## 题 29.11 非退化二次曲线的极性是对合 {#sol-29-11}

[返回对应试题](#prob-29-11)

**完整解答**

从点 $p$ 出发，先取极线 $\ell=Cp$，再取该线的极点：
$$
C^{-1}\ell=C^{-1}Cp=p.
$$
反过来，从直线 $\ell$ 出发，先取极点 $p=C^{-1}\ell$，再取其极线：
$$
Cp=CC^{-1}\ell=\ell.
$$
齐次坐标只确定到非零比例，因此上述等式在射影意义下恰说明极性是点与直线之间的对合对应。

## 题 29.12 共轭点的对称性 {#sol-29-12}

[返回对应试题](#prob-29-12)

**完整解答**

因为 $C$ 对称，标量满足
$$
p^TCq=(p^TCq)^T=q^TC^Tp=q^TCp.
$$
因此
$$
p^TCq=0\iff q^TCp=0.
$$
也就是说，$q$ 位于 $p$ 的极线上，当且仅当 $p$ 位于 $q$ 的极线上。这是极性几何中 La Hire 互反性的线性代数核心。

## 题 29.13 射影直线上的交比不变性 {#sol-29-13}

[返回对应试题](#prob-29-13)

**完整解答**

直接计算
$$
f(x)-f(y)
=\frac{(ad-bc)(x-y)}{(cx+d)(cy+d)}.
$$
把四个差分别代入交比。分子和分母中 $(ad-bc)^2$ 抵消，每个因子 $(cx_i+d)$ 也恰好在分子、分母各出现一次并抵消，剩下
$$
\frac{(x_3-x_1)(x_4-x_2)}{(x_3-x_2)(x_4-x_1)}.
$$
所以交比不变。

## 题 29.14 中心二次曲线的中心之极线 {#sol-29-14}

[返回对应试题](#prob-29-14)

**完整解答**

极超平面的齐次系数向量是
$$
CO=
\begin{pmatrix}Q&0\\0&-1\end{pmatrix}
\begin{pmatrix}0\\\vdots\\0\\1\end{pmatrix}
=
\begin{pmatrix}0\\\vdots\\0\\-1\end{pmatrix}.
$$
因此极超平面方程为
$$
( CO)^TX=-z=0,
$$
即 $z=0$，这正是仿射图中的无穷远超平面。该结论从射影极性角度刻画了“中心”。

## 题 30.11 等式约束二次优化的 KKT 矩阵可逆性 {#sol-30-11}

[返回对应试题](#prob-30-11)

**完整解答**

设
$$
K\binom{x}{\lambda}=0.
$$
则
$$
Hx+C^T\lambda=0,\qquad Cx=0.
$$
左乘第一式以 $x^T$，并用 $Cx=0$：
$$
x^THx+x^TC^T\lambda=x^THx+(Cx)^T\lambda=x^THx=0.
$$
因 $H\succ0$，得到 $x=0$。于是 $C^T\lambda=0$。$C$ 满行秩意味着 $C^T$ 单射，所以 $\lambda=0$。故 $K$ 的核为零；它是方阵，因此可逆。

## 题 30.12 广义 Rayleigh 商极值 {#sol-30-12}

[返回对应试题](#prob-30-12)

**完整解答**

令 $y=B^{1/2}x$，则 $R(x)=y^TCy/(y^Ty)$，其中 $C=B^{-1/2}AB^{-1/2}$ 对称。普通 Rayleigh 原理给极值为 $C$ 的最小、最大特征值，而它们正是广义特征值。

## 题 30.13 中心化矩阵与 PCA 的平移不变性 {#sol-30-13}

[返回对应试题](#prob-30-13)

**完整解答**

显然 $H^T=H$。又
$$
H^2=I-\frac2m\mathbf1\mathbf1^T+
\frac1{m^2}\mathbf1(\mathbf1^T\mathbf1)\mathbf1^T
=I-\frac1m\mathbf1\mathbf1^T=H.
$$
若样本均值为 $\bar x=X\mathbf1/m$，则
$$
XH=X-\bar x\mathbf1^T,
$$
故每一列都是 $x_j-\bar x$。若平移后 $X'=X+a\mathbf1^T$，则
$$
X'H=XH+a\mathbf1^TH=XH,
$$
因为 $\mathbf1^TH=0$。所以 PCA 基于中心化协方差时对整体平移不变。

## 题 30.14 两个仿射子空间的最短距离 {#sol-30-14}

[返回对应试题](#prob-30-14)

**完整解答**

任取
$$
x=p+u\in M,\qquad y=q+v\in N,
$$
则
$$
y-x=(q-p)+(v-u).
$$
由于 $-U=U$，当 $u\in U,v\in V$ 变化时，$v-u$ 恰遍历 $U+V$。因此
$$
\operatorname{dist}(M,N)
=\operatorname{dist}(q-p,U+V).
$$
有限维子空间 $U+V$ 是闭的，故正交投影定理给
$$
q-p
=P_{U+V}(q-p)
+P_{(U+V)^\perp}(q-p),
$$
且最短距离为
$$
\bigl\|P_{(U+V)^\perp}(q-p)\bigr\|.
$$

又因为 $-P_{U+V}(q-p)\in U+V$，可写成 $v_*-u_*$，
其中 $u_*\in U,v_*\in V$。于是
$$
x_*=p+u_*,
\qquad
y_*=q+v_*
$$
满足
$$
y_*-x_*
=P_{(U+V)^\perp}(q-p).
$$
所以最近点对确实存在，且其位移向量与 $U+V$ 正交。若 $M\cap N\ne\varnothing$，距离为 $0$，可取 $x_*=y_*$，此时位移向量为零。

# 进阶训练第七辑（80题）

## 题 1.15 右乘矩阵方程 XA=B 的相容性 {#prob-1-15}

[查看对应解答](#sol-1-15)

设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{p\times n}$。证明存在 $X\in\mathbb F^{p\times m}$ 使 $XA=B$ 当且仅当
$$
\ker A\subseteq\ker B.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 1.16 矩阵方程 AX=B 的解空间维数 {#prob-1-16}

[查看对应解答](#sol-1-16)

设 $A\in\mathbb F^{m\times n}$ 的秩为 $r$，$B\in\mathbb F^{m\times k}$，并假设 $AX=B$ 可解。证明全部解构成维数
$$
k(n-r)
$$
的仿射空间。

> 题源/归属：经典命题 · 自拟重述


## 题 1.17 Sylvester 方程的唯一可解性 {#prob-1-17}

[查看对应解答](#sol-1-17)

设 $A\in\mathbb C^{m\times m}$、$B\in\mathbb C^{n\times n}$，且
$$
\sigma(A)\cap\sigma(B)=\varnothing.
$$
证明对任意 $C\in\mathbb C^{m\times n}$，方程
$$
AX-XB=C
$$
有唯一解。

> 题源/归属：经典命题 · 自拟重述


## 题 2.15 Gram 矩阵与原矩阵同秩 {#prob-2-15}

[查看对应解答](#sol-2-15)

设 $A\in\mathbb F^{m\times n}$。证明
$$
\ker(A^*A)=\ker A,
\qquad
\operatorname{rank}(A^*A)=\operatorname{rank}A.
$$
同理证明 $\operatorname{rank}(AA^*)=\operatorname{rank}A$。

> 题源/归属：经典命题·自拟重述

## 题 2.16 矩阵幂秩降的单调性 {#prob-2-16}

[查看对应解答](#sol-2-16)

设 $A\in\mathbb F^{n\times n}$。证明序列
$$
d_k=\operatorname{rank}A^k-\operatorname{rank}A^{k+1}\qquad(k\ge0)
$$
单调不增。

> 题源/归属：经典命题 · 自拟重述


## 题 2.17 限制映射的秩公式 {#prob-2-17}

[查看对应解答](#sol-2-17)

设 $T:V\to W$ 为有限维线性映射，$U\le V$。证明
$$
\operatorname{rank}(T|_U)=\dim U-\dim(U\cap\ker T).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 3.15 加边行列式的 Schur 公式 {#prob-3-15}

[查看对应解答](#sol-3-15)

设 $A\in\mathbb F^{n\times n}$ 可逆。证明
$$
\det\begin{pmatrix}A&u\\v^T&\alpha\end{pmatrix}
=\det A\,\bigl(\alpha-v^TA^{-1}u\bigr).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 3.16 二重伴随矩阵恒等式 {#prob-3-16}

[查看对应解答](#sol-3-16)

设 $A\in\mathbb F^{n\times n}$，$n\ge2$，并先假设 $A$ 可逆。证明
$$
\operatorname{adj}(\operatorname{adj}A)=\det(A)^{\,n-2}A.
$$
并说明在 $\mathbb R$ 或 $\mathbb C$ 上该恒等式对任意 $A$ 都成立。

> 题源/归属：经典命题·自拟重述

## 题 3.17 行列式在任意点的微分 {#prob-3-17}

[查看对应解答](#sol-3-17)

设 $\mathbb F=\mathbb R$ 或 $\mathbb C$。证明映射 $\det:M_n(\mathbb F)\to\mathbb F$ 的 Fréchet 微分满足
$$
D(\det)_A[H]=\operatorname{tr}(\operatorname{adj}(A)H)
$$
对所有 $A,H$ 都成立。

> 题源/归属：经典命题 · 自拟重述


## 题 4.15 有限个真子空间不能覆盖空间 {#prob-4-15}

[查看对应解答](#sol-4-15)

设 $V$ 是无限域 $\mathbb F$ 上的有限维向量空间。证明 $V$ 不能写成有限个真子空间的并。

> 题源/归属：经典命题 · 自拟重述


## 题 4.16 同一子空间的补空间彼此同构 {#prob-4-16}

[查看对应解答](#sol-4-16)

设有限维向量空间满足
$$
V=U\oplus W=U\oplus W'.
$$
证明 $W\cong W'$，并说明二者都自然同构于商空间 $V/U$。

> 题源/归属：经典命题 · 自拟重述

## 题 4.17 第二同构定理的维数推论 {#prob-4-17}

[查看对应解答](#sol-4-17)

设 $U,W\le V$ 且 $V$ 有限维。证明
$$
\dim\frac{U+W}{W}=\dim U-\dim(U\cap W).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 5.15 复合映射何时不降秩 {#prob-5-15}

[查看对应解答](#sol-5-15)

设 $U$ 为有限维向量空间，$S:U\to V$、$T:V\to W$。证明
$$
\operatorname{rank}(TS)=\operatorname{rank}S
$$
当且仅当
$$
\operatorname{im}S\cap\ker T=\{0\}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 5.16 对偶映射的秩与核 {#prob-5-16}

[查看对应解答](#sol-5-16)

设 $T:V\to W$ 为有限维线性映射，对偶映射 $T^*:W^*\to V^*$ 定义为 $T^*\phi=\phi\circ T$。证明
$$
\ker T^*=(\operatorname{im}T)^0,
\qquad \operatorname{rank}T^*=\operatorname{rank}T.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 5.17 限制映射的秩--零度公式 {#prob-5-17}

[查看对应解答](#sol-5-17)

设 $T:V\to W$ 为线性映射，$U\le V$ 为有限维子空间。证明
$$
\dim U=\dim(U\cap\ker T)+\dim T(U).
$$

> 题源/归属：经典命题·自拟重述

## 题 6.15 加边矩阵的秩跳跃 {#prob-6-15}

[查看对应解答](#sol-6-15)

设 $A\in\mathbb F^{n\times n}$ 可逆，$u,v\in\mathbb F^n$，$\alpha\in\mathbb F$。证明
$$
\operatorname{rank}\begin{pmatrix}A&u\\v^T&\alpha\end{pmatrix}
=\begin{cases}
n,&\alpha=v^TA^{-1}u,\\
n+1,&\alpha\ne v^TA^{-1}u.
\end{cases}
$$

> 题源/归属：经典命题 · 自拟重述


## 题 6.16 Sherman--Morrison 公式 {#prob-6-16}

[查看对应解答](#sol-6-16)

设 $A$ 可逆且 $1+v^TA^{-1}u\ne0$。证明
$$
(A+uv^T)^{-1}
=A^{-1}-\frac{A^{-1}uv^TA^{-1}}{1+v^TA^{-1}u}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 6.17 一维 Schur 补的半正定判据 {#prob-6-17}

[查看对应解答](#sol-6-17)

设 $A\succ0$，$b\in\mathbb R^n$，$c\in\mathbb R$。证明
$$
\begin{pmatrix}A&b\\b^T&c\end{pmatrix}\succeq0
$$
当且仅当 $c-b^TA^{-1}b\ge0$。

> 题源/归属：经典命题 · 自拟重述


## 题 7.15 超平面方程在换基下的协变规则 {#prob-7-15}

[查看对应解答](#sol-7-15)

设仿射超平面在旧坐标中为
$$
a^Tx=c,
$$
且坐标换基为 $x=Py$，$P$ 可逆。证明在新坐标中方程为
$$
(P^Ta)^Ty=c.
$$

> 题源/归属：经典命题·自拟重述

## 题 7.16 Gram 行列式的换基缩放 {#prob-7-16}

[查看对应解答](#sol-7-16)

在实内积空间中，设一组向量的 Gram 矩阵为 $G$。若新向量组由旧向量组通过可逆系数矩阵 $P$ 得到，证明新 Gram 矩阵为
$$
G'=P^TGP,
$$
从而
$$
\det G'=(\det P)^2\det G.
$$

> 题源/归属：经典命题·自拟重述

## 题 7.17 双线性型行列式的换基缩放 {#prob-7-17}

[查看对应解答](#sol-7-17)

设双线性型在旧基下矩阵为 $G$，基变换满足 $[v]_{old}=P[v]_{new}$。证明新矩阵为 $G'=P^TGP$，并且
$$
\det G'=(\det P)^2\det G.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 8.15 两个投影乘积为零的判据 {#prob-8-15}

[查看对应解答](#sol-8-15)

设 $P,Q$ 为同一向量空间上的投影（$P^2=P,Q^2=Q$）。证明
$$
PQ=0\iff \operatorname{im}Q\subseteq\ker P.
$$
若 $P,Q$ 还是正交投影，说明该条件等价于 $\operatorname{im}P\perp\operatorname{im}Q$。

> 题源/归属：经典命题 · 自拟重述


## 题 8.16 正交投影的范数与等号 {#prob-8-16}

[查看对应解答](#sol-8-16)

设 $P$ 是正交投影。证明 $\|Px\|\le\|x\|$；若 $P\ne0$，则 $\|P\|_{op}=1$。并刻画 $\|Px\|=\|x\|$ 的情形。

> 题源/归属：经典命题 · 自拟重述


## 题 8.17 投影与镜面反射 {#prob-8-17}

[查看对应解答](#sol-8-17)

设 $P^2=P$，并令 $R=2P-I$。证明 $R^2=I$。进一步证明：$P$ 是正交投影当且仅当 $R$ 是正交（复数情形为酉）对合。

> 题源/归属：经典命题 · 自拟重述


## 题 9.15 互异谱下的谱投影分解 {#prob-9-15}

[查看对应解答](#sol-9-15)

设 $A$ 可对角化且互异特征值为 $\lambda_1,\dots,\lambda_m$。证明
$$
A=\sum_{j=1}^m\lambda_jP_j,
\qquad I=\sum_{j=1}^mP_j,
\qquad P_iP_j=\delta_{ij}P_j,
$$
其中 $P_j$ 为 Lagrange 谱投影。

> 题源/归属：经典命题 · 自拟重述


## 题 9.16 矩形乘积的特征多项式关系 {#prob-9-16}

[查看对应解答](#sol-9-16)

设 $A\in\mathbb F^{m\times n}$、$B\in\mathbb F^{n\times m}$，且 $m\ge n$。证明
$$
\det(\lambda I_m-AB)=\lambda^{m-n}\det(\lambda I_n-BA).
$$

> 题源/归属：经典命题·自拟重述

## 题 9.17 预解式迹与特征多项式的对数导数 {#prob-9-17}

[查看对应解答](#sol-9-17)

设 $\chi_A(z)=\det(zI-A)$。证明对 $z\notin\sigma(A)$，
$$
\operatorname{tr}(zI-A)^{-1}=\frac{\chi_A'(z)}{\chi_A(z)}.
$$

> 题源/归属：经典命题·自拟重述

## 题 10.15 Schur 酉三角化 {#prob-10-15}

[查看对应解答](#sol-10-15)

设 $A\in\mathbb C^{n\times n}$。证明存在酉矩阵 $U$，使
$$
U^*AU
$$
为上三角矩阵，其对角元是 $A$ 的特征值。

> 题源/归属：经典命题·自拟重述

## 题 10.16 可交换复矩阵的同时三角化 {#prob-10-16}

[查看对应解答](#sol-10-16)

设 $A_1,\dots,A_m\in\mathbb C^{n\times n}$ 两两可交换。证明存在同一个可逆矩阵 $P$ 使所有 $P^{-1}A_jP$ 同时上三角。

> 题源/归属：经典命题 · 自拟重述


## 题 10.17 可对角化的直和刻画 {#prob-10-17}

[查看对应解答](#sol-10-17)

设 $T$ 是有限维复向量空间上的线性算子。证明 $T$ 可对角化当且仅当
$$
V=\bigoplus_{\lambda\in\sigma(T)}E_\lambda.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 11.15 预解式的伴随矩阵表示 {#prob-11-15}

[查看对应解答](#sol-11-15)

设 $z\notin\sigma(A)$。证明
$$
(zI-A)^{-1}=\frac{\operatorname{adj}(zI-A)}{\chi_A(z)}.
$$
并说明矩阵元素都是 $z$ 的有理函数。

> 题源/归属：经典命题 · 自拟重述


## 题 11.16 矩阵多项式对最小多项式取余 {#prob-11-16}

[查看对应解答](#sol-11-16)

设 $\mu_A$ 的次数为 $d$。证明对任意多项式 $p(t)$，存在唯一次数 $<d$ 的多项式 $r(t)$ 使
$$
p(A)=r(A).
$$

> 题源/归属：经典命题·自拟重述

## 题 11.17 特征多项式产生的标量递推列 {#prob-11-17}

[查看对应解答](#sol-11-17)

设
$$
\chi_A(t)=t^n+c_{n-1}t^{n-1}+\cdots+c_0.
$$
固定向量 $x,y$，令 $u_k=x^*A^ky$。证明对所有 $k\ge0$，
$$
u_{k+n}+c_{n-1}u_{k+n-1}+\cdots+c_0u_k=0.
$$

> 题源/归属：经典命题·自拟重述

## 题 12.15 有限维 Riesz 表示定理 {#prob-12-15}

[查看对应解答](#sol-12-15)

设 $V$ 为有限维内积空间，$\phi:V\to\mathbb F$ 为线性泛函。按内积第一变量线性的约定，证明存在唯一 $y\in V$ 使
$$
\phi(x)=\langle x,y\rangle\qquad(\forall x\in V).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 12.16 Gram 矩阵的半正定性与秩 {#prob-12-16}

[查看对应解答](#sol-12-16)

设 $v_1,\dots,v_m$ 位于内积空间中，Gram 矩阵 $G=(\langle v_i,v_j\rangle)$。证明 $G\succeq0$，且
$$
\operatorname{rank}G=\dim\operatorname{span}\{v_1,\dots,v_m\}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 12.17 平行四边形恒等式恢复实内积 {#prob-12-17}

[查看对应解答](#sol-12-17)

设实赋范空间的范数满足平行四边形恒等式
$$
\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2.
$$
定义
$$
\langle x,y\rangle=\frac14(\|x+y\|^2-\|x-y\|^2).
$$
说明它给出一个内积并诱导原范数。

> 题源/归属：经典命题 · 自拟重述


## 题 13.15 满行秩矩阵的核投影公式 {#prob-13-15}

[查看对应解答](#sol-13-15)

设 $A\in\mathbb R^{m\times n}$ 满行秩。证明到 $\ker A$ 的正交投影为
$$
P_{\ker A}=I-A^T(AA^T)^{-1}A.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 13.16 到线性约束仿射集的最近点 {#prob-13-16}

[查看对应解答](#sol-13-16)

设 $A\in\mathbb R^{m\times n}$ 满行秩，约束集
$$
M=\{x:Ax=b\}\ne\varnothing.
$$
证明给定 $x_0$ 到 $M$ 的最近点为
$$
x_*=x_0-A^T(AA^T)^{-1}(Ax_0-b).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 13.17 秩亏最小二乘与伪逆 {#prob-13-17}

[查看对应解答](#sol-13-17)

设 $A\in\mathbb R^{m\times n}$ 任意。证明最小二乘问题
$$
\min_x\|Ax-b\|_2
$$
的全部解恰为正规方程 $A^TAx=A^Tb$ 的解；其中范数最小的解为 $A^+b$。

> 题源/归属：经典命题 · 自拟重述


## 题 14.15 最大特征值的凸性 {#prob-14-15}

[查看对应解答](#sol-14-15)

设 $A,B$ 为实对称矩阵，$0\le t\le1$。证明
$$
\lambda_{\max}(tA+(1-t)B)
\le t\lambda_{\max}(A)+(1-t)\lambda_{\max}(B).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 14.16 最小特征值的凹性 {#prob-14-16}

[查看对应解答](#sol-14-16)

设 $A,B$ 为实对称矩阵，$0\le t\le1$。证明
$$
\lambda_{\min}(tA+(1-t)B)
\ge t\lambda_{\min}(A)+(1-t)\lambda_{\min}(B).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 14.17 谱直径与最佳标量近似 {#prob-14-17}

[查看对应解答](#sol-14-17)

设 $A$ 为 Hermitian 矩阵。证明
$$
\min_{c\in\mathbb R}\|A-cI\|_2
=\frac{\lambda_{\max}(A)-\lambda_{\min}(A)}{2},
$$
并求最佳 $c$。

> 题源/归属：经典命题·自拟重述

## 题 15.15 Cholesky 分解的存在唯一性 {#prob-15-15}

[查看对应解答](#sol-15-15)

设 $A\in\mathbb R^{n\times n}$ 对称正定。证明存在唯一的下三角矩阵 $L$，对角元全正，使
$$
A=LL^T.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 15.16 Kantorovich 不等式 {#prob-15-16}

[查看对应解答](#sol-15-16)

设 $A\succ0$ 的特征值位于 $[m,M]$，$0<m\le M$。证明对任意 $x\ne0$，
$$
(x^TAx)(x^TA^{-1}x)
\le \frac{(M+m)^2}{4Mm}(x^Tx)^2.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 15.17 逆矩阵映射的算子凸性 {#prob-15-17}

[查看对应解答](#sol-15-17)

设 $A,B\succ0$，$0\le t\le1$。证明
$$
(tA+(1-t)B)^{-1}
\preceq tA^{-1}+(1-t)B^{-1}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 16.15 可逆矩阵逆的奇异值 {#prob-16-15}

[查看对应解答](#sol-16-15)

设 $A\in\mathbb C^{n\times n}$ 可逆，奇异值为
$$
\sigma_1(A)\ge\cdots\ge\sigma_n(A)>0.
$$
证明
$$
\sigma_j(A^{-1})=\frac1{\sigma_{n+1-j}(A)}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 16.16 奇异值的乘积上界 {#prob-16-16}

[查看对应解答](#sol-16-16)

设矩阵乘积 $AB$ 尺寸相容。证明对每个适用的 $k$，
$$
\sigma_k(AB)\le \|A\|_2\,\sigma_k(B),
$$
并同理证明
$$
\sigma_k(AB)\le \|B\|_2\,\sigma_k(A).
$$

> 题源/归属：经典命题·自拟重述

## 题 16.17 核范数与算子范数的对偶性 {#prob-16-17}

[查看对应解答](#sol-16-17)

设 $A\in\mathbb C^{m\times n}$，定义核范数 $\|A\|_*=\sum_i\sigma_i(A)$。证明
$$
\|A\|_*=
\max_{\substack{B\in\mathbb C^{m\times n}\\\|B\|_{op}\le1}}
|\operatorname{tr}(B^*A)|.
$$

> 题源/归属：经典命题 · 自拟重述

## 题 17.15 幂零矩阵秩序列的离散凸性 {#prob-17-15}

[查看对应解答](#sol-17-15)

设 $N$ 为幂零矩阵，$r_k=\operatorname{rank}N^k$。证明
$$
r_{k-1}-2r_k+r_{k+1}\ge0\qquad(k\ge1),
$$
并解释等号的 Jordan 块含义。

> 题源/归属：经典命题·自拟重述

## 题 17.16 幂零矩阵幂的秩公式 {#prob-17-16}

[查看对应解答](#sol-17-16)

沿用上一题记号。证明
$$
\operatorname{rank}N^k
=\sum_{j=1}^s\max(m_j-k,0).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 17.17 幺幂矩阵的有限对数 {#prob-17-17}

[查看对应解答](#sol-17-17)

设 $N^m=0$。定义
$$
L=\log(I+N)=\sum_{k=1}^{m-1}\frac{(-1)^{k+1}}kN^k.
$$
证明 $e^L=I+N$。

> 题源/归属：经典命题 · 自拟重述


## 题 18.15 非退化交替型迫使维数为偶数 {#prob-18-15}

[查看对应解答](#sol-18-15)

设 $V$ 为有限维实或复向量空间，$\omega$ 是非退化交替双线性型。证明 $\dim V$ 必为偶数。

> 题源/归属：经典命题 · 自拟重述


## 题 18.16 辛基的存在性 {#prob-18-16}

[查看对应解答](#sol-18-16)

设 $\omega$ 是 $2n$ 维向量空间上的非退化交替型。证明存在基
$$
e_1,f_1,\dots,e_n,f_n
$$
使
$$
\omega(e_i,e_j)=\omega(f_i,f_j)=0,
\qquad \omega(e_i,f_j)=\delta_{ij}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 18.17 非退化双线性型下的伴随算子公式 {#prob-18-17}

[查看对应解答](#sol-18-17)

设 $G$ 为可逆对称矩阵，并以
$$
\langle x,y\rangle_G=x^TGy
$$
定义非退化对称双线性型。给定线性算子矩阵 $A$，证明其关于该双线性型的伴随算子矩阵为
$$
A^{\dagger}=G^{-1}A^TG.
$$

> 题源/归属：经典命题·自拟重述

## 题 19.15 预解式范数的谱距离下界 {#prob-19-15}

[查看对应解答](#sol-19-15)

设 $A\in\mathbb C^{n\times n}$，$z\notin\sigma(A)$，范数取欧几里得范数诱导的算子 $2$-范数。证明
$$
\|(zI-A)^{-1}\|_2
\ge \frac1{\operatorname{dist}(z,\sigma(A))}.
$$

> 题源/归属：经典命题·自拟重述

## 题 19.16 二范数条件数的最小值 {#prob-19-16}

[查看对应解答](#sol-19-16)

设 $A$ 可逆。证明
$$
\kappa_2(A)=\|A\|_2\|A^{-1}\|_2\ge1,
$$
且等号成立当且仅当 $A=cU$，其中 $c>0$，$U$ 为正交（复数情形为酉）矩阵。

> 题源/归属：经典命题 · 自拟重述


## 题 19.17 谱半径对矩阵幂的乘法 {#prob-19-17}

[查看对应解答](#sol-19-17)

证明对任意方阵 $A$ 和正整数 $k$，
$$
\rho(A^k)=\rho(A)^k.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 20.15 Carathéodory 定理 {#prob-20-15}

[查看对应解答](#sol-20-15)

设 $S\subset\mathbb R^d$，$x\in\operatorname{conv}S$。证明存在至多 $d+1$ 个点 $p_0,\dots,p_d\in S$ 使
$$
x\in\operatorname{conv}\{p_0,\dots,p_d\}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 20.16 Radon 定理 {#prob-20-16}

[查看对应解答](#sol-20-16)

证明 $\mathbb R^d$ 中任意 $d+2$ 个点可分成两个不交子集，使它们的凸包相交。

> 题源/归属：经典命题 · 自拟重述


## 题 20.17 单纯形各面与重心坐标零集 {#prob-20-17}

[查看对应解答](#sol-20-17)

设 $p_0,\dots,p_n$ 仿射独立，$x=\sum_{i=0}^n\lambda_i p_i$ 且 $\sum_i\lambda_i=1$。证明：$x$ 属于与顶点 $p_j$ 相对的面
$$
\operatorname{conv}\{p_i:i\ne j\}
$$
当且仅当 $\lambda_j=0$ 且其余 $\lambda_i\ge0$。

> 题源/归属：经典命题·自拟重述

## 题 21.15 两平面交线的平面束 {#prob-21-15}

[查看对应解答](#sol-21-15)

设两个不平行平面为
$$
\Pi_1:n_1\cdot x=d_1,\qquad
\Pi_2:n_2\cdot x=d_2.
$$
证明每个形如
$$
\alpha(n_1\cdot x-d_1)+\beta(n_2\cdot x-d_2)=0,
\qquad(\alpha,\beta)\ne(0,0),
$$
的非退化方程都表示一个包含交线 $\Pi_1\cap\Pi_2$ 的平面；反之，每个包含该交线的平面都可这样表示。

> 题源/归属：经典命题·自拟重述

## 题 21.16 两平面交线上的一个显式点 {#prob-21-16}

[查看对应解答](#sol-21-16)

设 $n_1,n_2\in\mathbb R^3$ 不平行，平面
$$
n_1\cdot x=d_1,\qquad n_2\cdot x=d_2.
$$
令 $v=n_1\times n_2$。证明
$$
x_0=\frac{(d_1n_2-d_2n_1)\times v}{\|v\|^2}
$$
同时位于两个平面上，因此交线可写为 $x=x_0+tv$。

> 题源/归属：经典命题·自拟重述

## 题 22.15 关于线性子空间的镜面反射 {#prob-22-15}

[查看对应解答](#sol-22-15)

设 $U\le\mathbb R^n$，$P_U$ 为到 $U$ 的正交投影。证明
$$
R=2P_U-I
$$
是关于子空间 $U$ 的镜面反射：$R$ 在 $U$ 上恒等，在 $U^\perp$ 上取负，并满足 $R^T R=I$、$R^2=I$。

> 题源/归属：经典命题·自拟重述

## 题 22.16 高维两直线的距离公式 {#prob-22-16}

[查看对应解答](#sol-22-16)

在 $\mathbb R^n$ 中设
$$
L_1=p+\mathbb Ru,
\qquad L_2=q+\mathbb Rv,
$$
其中 $u,v$ 线性无关。证明
$$
\operatorname{dist}(L_1,L_2)
=\left\|P_{(\operatorname{span}\{u,v\})^\perp}(q-p)\right\|.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 23.15 椭圆的导演圆 {#prob-23-15}

[查看对应解答](#sol-23-15)

设椭圆
$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,
\qquad a>b>0.
$$
证明从点 $(h,k)$ 引出的两条切线互相垂直，当且仅当
$$
h^2+k^2=a^2+b^2,
$$
这条圆称为导演圆。

> 题源/归属：经典命题 · 自拟重述


## 题 23.16 椭圆外点的切点弦 {#prob-23-16}

[查看对应解答](#sol-23-16)

设 $P=(h,k)$ 为椭圆
$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1
$$
外一点，从 $P$ 向椭圆作两条切线，切点为 $T_1,T_2$。证明切点弦 $T_1T_2$ 的方程是
$$
\frac{hx}{a^2}+\frac{ky}{b^2}=1.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 24.15 非退化中心二次曲线的有界性判据 {#prob-24-15}

[查看对应解答](#sol-24-15)

设 $Q=Q^T$ 可逆，并已把中心型二次曲线平移成
$$
y^TQy=\rho.
$$
证明：其实点集非空且有界，当且仅当 $Q\succ0,\ \rho\ge0$，或 $Q\prec0,\ \rho\le0$。其中 $\rho=0$ 时实点集退化为单点 $\{0\}$；若要求非退化闭曲线，则必须严格同号。若 $Q$ 不定，则实点集总非空且无界。

> 题源/归属：经典命题·自拟重述

## 题 24.16 抛物型二次曲线的顶点与标准化 {#prob-24-16}

[查看对应解答](#sol-24-16)

设二次曲线已化为
$$
\lambda u^2+2\alpha u+2\beta v+c=0,
\qquad \lambda\ne0,\ \beta\ne0.
$$
求其顶点并把方程平移成标准抛物线形式。

> 题源/归属：经典命题 · 自拟重述

## 题 25.15 二次曲面的奇异点判据 {#prob-25-15}

[查看对应解答](#sol-25-15)

设
$$
F(x)=x^TQx+2g^Tx+c,
$$
其中 $Q=Q^T$。证明曲面 $F(x)=0$ 上的点 $p$ 是奇异点，当且仅当
$$
Qp+g=0,
\qquad F(p)=0.
$$

> 题源/归属：经典命题·自拟重述

## 题 25.16 外点到椭球的切线锥 {#prob-25-16}

[查看对应解答](#sol-25-16)

设椭球
$$
x^TQx=1,
\qquad Q\succ0,
$$
且外点 $p$ 满足 $p^TQp>1$。证明过 $p$ 的切线方向 $y\ne0$ 满足
$$
(p^TQy)^2=(p^TQp-1)(y^TQy).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 26.15 重心坐标的 Cramer 行列式公式 {#prob-26-15}

[查看对应解答](#sol-26-15)

设 $p_0,\dots,p_n\in\mathbb R^n$ 仿射独立，$x=\sum_i\lambda_i p_i$、$\sum_i\lambda_i=1$。证明 $\lambda_i$ 可由增广矩阵的 Cramer 法则表示为相应行列式之比。

> 题源/归属：经典命题·自拟重述

## 题 26.16 仿射变换保持二次部分的惯性 {#prob-26-16}

[查看对应解答](#sol-26-16)

设实二次曲线的二次部分为 $x^TQx$，$Q=Q^T$。在可逆仿射变换 $x=Py+q$ 下，证明新二次部分矩阵为
$$
Q'=P^TQP,
$$
因此 $Q$ 的秩与正、负惯性指数均保持不变。

> 题源/归属：经典命题·自拟重述

## 题 27.15 椭球的极体 {#prob-27-15}

[查看对应解答](#sol-27-15)

设
$$
E=\{x\in\mathbb R^n:x^TQx\le1\},\qquad Q\succ0.
$$
定义极体
$$
E^\circ=\{y:y^Tx\le1\ \text{对所有 }x\in E\}.
$$
证明
$$
E^\circ=\{y:y^TQ^{-1}y\le1\}.
$$

> 题源/归属：经典命题·自拟重述

## 题 27.16 椭球轴比与谱条件数 {#prob-27-16}

[查看对应解答](#sol-27-16)

设 $Q\succ0$，椭球 $x^TQx=1$。证明最长半轴与最短半轴之比为
$$
\sqrt{\kappa_2(Q)}
=\sqrt{\frac{\lambda_{\max}(Q)}{\lambda_{\min}(Q)}}.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 28.15 正 n 维正单纯形的体积 {#prob-28-15}

[查看对应解答](#sol-28-15)

设 $n$ 维正单纯形的每条边长均为 $a$。证明其体积为
$$
V_n=\frac{a^n}{n!}\sqrt{\frac{n+1}{2^n}}.
$$

> 题源/归属：经典命题·自拟重述

## 题 28.16 重心坐标的行列式公式 {#prob-28-16}

[查看对应解答](#sol-28-16)

设 $p_0,\dots,p_d\in\mathbb R^d$ 仿射无关。用 Cramer 法则证明点 $x$ 的重心坐标可由增广行列式比表示。

> 题源/归属：经典命题 · 自拟重述


## 题 29.15 直线与二次曲面的切触判别 {#prob-29-15}

[查看对应解答](#sol-29-15)

设
$$
F(x)=x^TQx+2g^Tx+c,
\qquad Q=Q^T,
$$
直线为 $x=p+tv$，且 $v^TQv\ne0$。证明该直线与二次曲面 $F=0$ 相切当且仅当
$$
\bigl(v^T(Qp+g)\bigr)^2=(v^TQv)F(p).
$$

> 题源/归属：经典命题 · 自拟重述


## 题 29.16 超平面的极点公式 {#prob-29-16}

[查看对应解答](#sol-29-16)

设中心非退化二次曲面
$$
x^TQx=1,
\qquad Q=Q^T\text{ 可逆}.
$$
给定超平面 $\ell^Tx=1$。证明其极点为
$$
p=Q^{-1}\ell,
$$
并证明该超平面是曲面的切平面当且仅当
$$
\ell^TQ^{-1}\ell=1.
$$

> 题源/归属：经典命题 · 自拟重述


## 题 30.15 正定二次能量的约束最小值公式 {#prob-30-15}

[查看对应解答](#sol-30-15)

设 $H\succ0$，$C\in\mathbb R^{m\times n}$ 满行秩，$d\in\mathbb R^m$。证明
$$
\min_{Cx=d}\frac12x^THx
=\frac12d^T(CH^{-1}C^T)^{-1}d,
$$
并求唯一极小点。

> 题源/归属：经典命题·自拟重述

## 题 30.16 PCA 的最优重构误差 {#prob-30-16}

[查看对应解答](#sol-30-16)

设 $S\succeq0$ 的特征值按
$$
\lambda_1\ge\cdots\ge\lambda_n\ge0
$$
排列，并设 $0\le k\le n$。在所有秩为 $k$ 的正交投影 $P$ 中，证明
$$
\min_P\operatorname{tr}((I-P)S)
=\sum_{j=k+1}^n\lambda_j.
$$
证明一个最优 $P$ 可取为投影到前 $k$ 个特征向量张成的子空间；并说明当截断处存在重特征值时，最优子空间可能不唯一。

> 题源/归属：经典命题 · 自拟重述

# 进阶训练第七辑完整解答

## 题 1.15 右乘矩阵方程 XA=B 的相容性 {#sol-1-15}

[返回对应试题](#prob-1-15)

**完整解答**

若 $XA=B$，则 $Az=0$ 蕴含 $Bz=XAz=0$，故核包含成立。反之，先在 $\operatorname{im}A\subseteq\mathbb F^m$ 上定义
$$
T(Az)=Bz.
$$
若 $Az_1=Az_2$，则 $z_1-z_2\in\ker A\subseteq\ker B$，所以 $Bz_1=Bz_2$，故 $T$ 良定义。把 $T$ 从 $\operatorname{im}A$ 线性延拓到整个 $\mathbb F^m$，取其矩阵为 $X$，便有 $XA=B$。


## 题 1.16 矩阵方程 AX=B 的解空间维数 {#sol-1-16}

[返回对应试题](#prob-1-16)

**完整解答**

取一个特解 $X_0$。所有解为 $X=X_0+Y$，其中 $AY=0$。把 $Y$ 按列写成 $Y=[y_1,\dots,y_k]$，条件等价于每个 $y_j\in\ker A$。因此齐次解空间同构于 $(\ker A)^k$，维数为
$$
k\dim\ker A=k(n-r).
$$
故非齐次解集是同维仿射空间。


## 题 1.17 Sylvester 方程的唯一可解性 {#sol-1-17}

[返回对应试题](#prob-1-17)

**完整解答**

分别作 Schur 分解 $A=UTU^*$、$B=VSV^*$，其中 $T=(t_{ik})$、$S=(s_{\ell j})$ 都是上三角矩阵。令
$$
Y=U^*XV,\qquad D=U^*CV.
$$
原方程等价于
$$
TY-YS=D.
$$
其 $(i,j)$ 元满足
$$
(t_{ii}-s_{jj})y_{ij}
=d_{ij}-\sum_{k>i}t_{ik}y_{kj}+\sum_{\ell<j}y_{i\ell}s_{\ell j}.
$$
按 $i=m,m-1,\dots,1$，并对每个固定 $i$ 按 $j=1,2,\dots,n$ 的顺序递推，右端只含已经确定的元素。Schur 形的对角元分别是 $A,B$ 的特征值，而 $\sigma(A)\cap\sigma(B)=\varnothing$，故
$$
t_{ii}-s_{jj}\ne0
$$
对所有 $i,j$ 成立。因此每个 $y_{ij}$ 都存在且唯一。最后 $X=UYV^*$，故对每个 $C$，Sylvester 方程都有唯一解。


## 题 2.15 Gram 矩阵与原矩阵同秩 {#sol-2-15}

[返回对应试题](#prob-2-15)

**完整解答**

若 $Ax=0$，当然 $A^*Ax=0$。反之若 $A^*Ax=0$，则
$$
0=x^*A^*Ax=\|Ax\|_2^2,
$$
故 $Ax=0$。所以
$$
\ker(A^*A)=\ker A.
$$
两者定义域同为 $\mathbb F^n$，由秩-零度定理立即得到
$$
\operatorname{rank}(A^*A)=\operatorname{rank}A.
$$
把同一论证应用于 $A^*$，得到
$$
\operatorname{rank}(AA^*)=\operatorname{rank}A^*=\operatorname{rank}A.
$$

## 题 2.16 矩阵幂秩降的单调性 {#sol-2-16}

[返回对应试题](#prob-2-16)

**完整解答**

由秩-零度定理，
$$
d_k=\dim\ker A^{k+1}-\dim\ker A^k.
$$
考虑映射
$$
\ker A^{k+2}/\ker A^{k+1}\longrightarrow
\ker A^{k+1}/\ker A^k,
\qquad [x]\mapsto[Ax].
$$
它良定义。若 $[Ax]=0$，则 $Ax\in\ker A^k$，即 $A^{k+1}x=0$，所以 $x\in\ker A^{k+1}$，故该映射单射。因此左侧维数不超过右侧，即 $d_{k+1}\le d_k$。


## 题 2.17 限制映射的秩公式 {#sol-2-17}

[返回对应试题](#prob-2-17)

**完整解答**

限制映射 $T|_U:U\to W$ 的核满足
$$
\ker(T|_U)=\{u\in U:T(u)=0\}=U\cap\ker T.
$$
对有限维空间 $U$ 上的线性映射 $T|_U$ 应用秩-零度定理，得到
$$
\dim U=\dim\ker(T|_U)+\operatorname{rank}(T|_U).
$$
代入上述核的描述即得
$$
\operatorname{rank}(T|_U)=\dim U-\dim(U\cap\ker T).
$$
这也说明限制到 $U$ 后“损失的维数”恰是 $U$ 中被 $T$ 消去的方向数。


## 题 3.15 加边行列式的 Schur 公式 {#sol-3-15}

[返回对应试题](#prob-3-15)

**完整解答**

左乘块下三角矩阵
$$
L=\begin{pmatrix}I&0\\-v^TA^{-1}&1\end{pmatrix},\qquad \det L=1,
$$
得到
$$
L\begin{pmatrix}A&u\\v^T&\alpha\end{pmatrix}
=\begin{pmatrix}A&u\\0&\alpha-v^TA^{-1}u\end{pmatrix}.
$$
右侧是块上三角矩阵，行列式等于两个对角块行列式之积，结论成立。


## 题 3.16 二重伴随矩阵恒等式 {#sol-3-16}

[返回对应试题](#prob-3-16)

**完整解答**

若 $A$ 可逆，则
$$
\operatorname{adj}A=\det(A)A^{-1}.
$$
因此
$$
\det(\operatorname{adj}A)=\det(A)^{n-1},
$$
且 $(\operatorname{adj}A)^{-1}=A/\det(A)$。再用一次伴随矩阵公式：
$$
\operatorname{adj}(\operatorname{adj}A)
=\det(\operatorname{adj}A)(\operatorname{adj}A)^{-1}
=\det(A)^{n-2}A.
$$
在 $\mathbb R$ 或 $\mathbb C$ 上，两边每个矩阵元都是 $A$ 的元素的多项式；可逆矩阵构成稠密开集，而两个多项式在该稠密集上相等，所以它们恒等，因而公式延拓到奇异矩阵。

## 题 3.17 行列式在任意点的微分 {#sol-3-17}

[返回对应试题](#prob-3-17)

**完整解答**

把 $A,H$ 的列分别记为 $a_1,\dots,a_n$ 与 $h_1,\dots,h_n$。由行列式对列的多线性，
$$
\det(A+H)=\det A
+\sum_{j=1}^n\det(a_1,\dots,h_j,\dots,a_n)+R(H),
$$
其中 $R(H)$ 中每一项至少含两列来自 $H$。在任一固定矩阵范数下，存在只依赖于 $A$ 邻域的常数 $C$，使
$$
|R(H)|\le C\|H\|^2
$$
当 $H\to0$ 时成立，因此 $R(H)=o(\|H\|)$。

第 $j$ 个一次项按该列展开为 $\sum_i C_{ij}(A)h_{ij}$，故全部一次项之和是
$$
\sum_{i,j}C_{ij}(A)h_{ij}
=\operatorname{tr}(\operatorname{adj}(A)H).
$$
因此
$$
\det(A+H)-\det A
=\operatorname{tr}(\operatorname{adj}(A)H)+o(\|H\|),
$$
这正说明 Fréchet 微分为
$$
D(\det)_A[H]=\operatorname{tr}(\operatorname{adj}(A)H).
$$
整个论证不要求 $A$ 可逆。


## 题 4.15 有限个真子空间不能覆盖空间 {#sol-4-15}

[返回对应试题](#prob-4-15)

**完整解答**

对每个真子空间 $U_j$，可取非零线性泛函 $\varphi_j$ 使 $U_j\subseteq\ker\varphi_j$。若 $V=\bigcup_{j=1}^mU_j$，则多项式
$$
P(v)=\prod_{j=1}^m\varphi_j(v)
$$
在 $V$ 上处处为零。但选定一组基后，$P$ 是若干非零一次多项式的乘积，因此是非零多项式；无限域上的非零多项式不可能在整个 $\mathbb F^n$ 上恒零，矛盾。


## 题 4.16 同一子空间的补空间彼此同构 {#sol-4-16}

[返回对应试题](#prob-4-16)

**完整解答**

商映射 $\pi:V\to V/U$ 限制到 $W$ 上。因 $V=U\oplus W$，每个陪集都有唯一的 $W$ 分量代表，所以 $\pi|_W:W\to V/U$ 是线性同构。同理 $\pi|_{W'}:W'\to V/U$ 也是同构。因此
$$
W\cong V/U\cong W'.
$$
这说明补空间虽不唯一，但其维数与线性同构类型由 $U\subset V$ 决定。

## 题 4.17 第二同构定理的维数推论 {#sol-4-17}

[返回对应试题](#prob-4-17)

**完整解答**

自然映射 $U\to(U+W)/W$，$u\mapsto u+W$ 是满射，核为 $U\cap W$。因此
$$
U/(U\cap W)\cong(U+W)/W.
$$
取维数即得所需公式。


## 题 5.15 复合映射何时不降秩 {#sol-5-15}

[返回对应试题](#prob-5-15)

**完整解答**

把 $T$ 限制在 $\operatorname{im}S$。其像为 $\operatorname{im}(TS)$，核为 $\operatorname{im}S\cap\ker T$。秩-零度定理给
$$
\operatorname{rank}S=\operatorname{rank}(TS)+\dim(\operatorname{im}S\cap\ker T),
$$
故等号恰好对应交空间为零。


## 题 5.16 对偶映射的秩与核 {#sol-5-16}

[返回对应试题](#prob-5-16)

**完整解答**

$T^*\phi=0$ 当且仅当 $\phi(Tv)=0$ 对所有 $v$ 成立，也就是 $\phi$ 在 $\operatorname{im}T$ 上恒零，因此核等于其湮灭子空间。于是
$$
\dim\ker T^*=\dim W-\dim\operatorname{im}T.
$$
再对 $T^*$ 用秩-零度定理：
$$
\operatorname{rank}T^*=\dim W-\dim\ker T^*=\dim\operatorname{im}T.
$$


## 题 5.17 限制映射的秩--零度公式 {#sol-5-17}

[返回对应试题](#prob-5-17)

**完整解答**

考虑限制映射 $T|_U:U\to W$。其核为
$$
\ker(T|_U)=U\cap\ker T,
$$
其像为 $T(U)$。对 $T|_U$ 直接应用秩--零度定理，即得
$$
\dim U=\dim(U\cap\ker T)+\dim T(U).
$$
这个公式常用于比较一个子空间在映射前后的维数损失。

## 题 6.15 加边矩阵的秩跳跃 {#sol-6-15}

[返回对应试题](#prob-6-15)

**完整解答**

用可逆分块初等变换把矩阵化为
$$
\begin{pmatrix}A&0\\0&\alpha-v^TA^{-1}u\end{pmatrix}.
$$
第一块秩为 $n$；右下角标量为零时不增加秩，非零时增加 $1$。


## 题 6.16 Sherman--Morrison 公式 {#sol-6-16}

[返回对应试题](#prob-6-16)

**完整解答**

记右端为 $R$，并令 $\alpha=v^TA^{-1}u$。直接相乘：
$$
(A+uv^T)R
=I+uv^TA^{-1}-\frac{u v^TA^{-1}+u\alpha v^TA^{-1}}{1+\alpha}
=I.
$$
同理可得 $R(A+uv^T)=I$，故 $R$ 是逆矩阵。题设分母非零保证公式有意义。


## 题 6.17 一维 Schur 补的半正定判据 {#sol-6-17}

[返回对应试题](#prob-6-17)

**完整解答**

对任意 $x,t$ 配方：
$$
\begin{pmatrix}x\\t\end{pmatrix}^T
\begin{pmatrix}A&b\\b^T&c\end{pmatrix}
\begin{pmatrix}x\\t\end{pmatrix}
=(x+tA^{-1}b)^TA(x+tA^{-1}b)+t^2(c-b^TA^{-1}b).
$$
第一项恒非负，因此若标量 Schur 补非负，则整个块矩阵半正定。反之取 $x=-tA^{-1}b$，即可迫使第二项对所有 $t$ 非负，从而得到必要性。


## 题 7.15 超平面方程在换基下的协变规则 {#sol-7-15}

[返回对应试题](#prob-7-15)

**完整解答**

直接将 $x=Py$ 代入：
$$
a^TPy=c.
$$
而 $a^TP=(P^Ta)^T$，故新坐标中的法向余向量为 $P^Ta$。这与余向量的换基法则一致，也说明几何超平面本身并未改变，只是坐标表示改变。

## 题 7.16 Gram 行列式的换基缩放 {#sol-7-16}

[返回对应试题](#prob-7-16)

**完整解答**

把旧向量按列排成矩阵 $X$，则 $G=X^TX$。新向量矩阵为 $X'=XP$，因此
$$
G'=(XP)^T(XP)=P^TX^TXP=P^TGP.
$$
取行列式得到
$$
\det G'=\det(P^T)\det G\det P=(\det P)^2\det G.
$$
因此 Gram 行列式的平方根按 $|\det P|$ 缩放，正对应平行体体积的换基规律。

## 题 7.17 双线性型行列式的换基缩放 {#sol-7-17}

[返回对应试题](#prob-7-17)

**完整解答**

若 $B(u,v)=[u]_{old}^TG[v]_{old}$，代入 $[u]_{old}=P[u]_{new}$、$[v]_{old}=P[v]_{new}$ 得
$$
B(u,v)=[u]_{new}^T(P^TGP)[v]_{new},
$$
故 $G'=P^TGP$。取行列式：
$$
\det G'=\det(P^T)\det G\det P=(\det P)^2\det G.
$$


## 题 8.15 两个投影乘积为零的判据 {#sol-8-15}

[返回对应试题](#prob-8-15)

**完整解答**

$PQ=0$ 当且仅当对每个 $x$ 有 $P(Qx)=0$，这恰好说明 $\operatorname{im}Q\subseteq\ker P$。若 $P$ 为正交投影，则 $\ker P=(\operatorname{im}P)^\perp$，故包含关系等价于 $\operatorname{im}Q\subseteq(\operatorname{im}P)^\perp$，也就是两个像空间正交。


## 题 8.16 正交投影的范数与等号 {#sol-8-16}

[返回对应试题](#prob-8-16)

**完整解答**

正交分解 $x=Px+(I-P)x$ 给
$$
\|x\|^2=\|Px\|^2+\|(I-P)x\|^2.
$$
因此 $\|Px\|\le\|x\|$，且等号当且仅当 $(I-P)x=0$，即 $x\in\operatorname{im}P$。若 $P\ne0$，取单位向量 $x\in\operatorname{im}P$ 即达到比值 $1$，故算子范数为 $1$。


## 题 8.17 投影与镜面反射 {#sol-8-17}

[返回对应试题](#prob-8-17)

**完整解答**

由 $P^2=P$，
$$
R^2=(2P-I)^2=4P^2-4P+I=I.
$$
若 $P=P^*$，则 $R=R^*$ 且 $R^2=I$，故 $R^*R=I$。反之若 $R$ 酉且 $R^2=I$，则 $R^{-1}=R$，而酉性又给 $R^{-1}=R^*$，所以 $R=R^*$。于是 $P=(R+I)/2$ 自伴，结合 $P^2=P$ 即为正交投影。


## 题 9.15 互异谱下的谱投影分解 {#sol-9-15}

[返回对应试题](#prob-9-15)

**完整解答**

在特征空间直和分解 $V=\bigoplus_jE_{\lambda_j}$ 上，$P_j$ 定义为保留第 $j$ 个分量、杀掉其他分量。因此投影之间两两正交（代数意义）且和为恒等；而 $A$ 在 $E_{\lambda_j}$ 上等于标量 $\lambda_j$，故 $A=\sum_j\lambda_jP_j$。Lagrange 多项式给出这些 $P_j$ 的显式公式。


## 题 9.16 矩形乘积的特征多项式关系 {#sol-9-16}

[返回对应试题](#prob-9-16)

**完整解答**

当 $\lambda\ne0$ 时，
$$
\det(\lambda I_m-AB)
=\lambda^m\det\!\left(I_m-\lambda^{-1}AB\right).
$$
由 Sylvester 行列式恒等式 $\det(I_m+UV)=\det(I_n+VU)$，
$$
\det\!\left(I_m-\lambda^{-1}AB\right)
=\det\!\left(I_n-\lambda^{-1}BA\right).
$$
于是
$$
\det(\lambda I_m-AB)
=\lambda^{m-n}\det(\lambda I_n-BA).
$$
两边都是 $\lambda$ 的多项式，并在所有非零 $\lambda$ 上相等，故恒等式对全部 $\lambda$ 成立。

## 题 9.17 预解式迹与特征多项式的对数导数 {#sol-9-17}

[返回对应试题](#prob-9-17)

**完整解答**

令 $M(z)=zI-A$。当 $z\notin\sigma(A)$ 时 $M(z)$ 可逆。Jacobi 行列式求导公式给
$$
\chi_A'(z)
=\det M(z)\,\operatorname{tr}(M(z)^{-1}M'(z)).
$$
而 $M'(z)=I$，故
$$
\chi_A'(z)=\chi_A(z)\operatorname{tr}(zI-A)^{-1}.
$$
除以非零的 $\chi_A(z)$ 即得。若把特征值按代数重数记为 $\lambda_j$，右端也等于 $\sum_j(z-\lambda_j)^{-1}$。

## 题 10.15 Schur 酉三角化 {#sol-10-15}

[返回对应试题](#prob-10-15)

**完整解答**

对 $n$ 归纳。由代数学基本定理，$A$ 有单位特征向量 $u_1$，设 $Au_1=\lambda_1u_1$。把 $u_1$ 扩充为一组正交规范基，记相应酉矩阵为 $U_1$。则
$$
U_1^*AU_1=
\begin{pmatrix}
\lambda_1&*\\
0&B
\end{pmatrix}.
$$
对 $(n-1)\times(n-1)$ 矩阵 $B$ 用归纳假设，存在酉矩阵 $V$ 使 $V^*BV$ 上三角。令
$$
U=U_1\begin{pmatrix}1&0\\0&V\end{pmatrix},
$$
则 $U$ 酉且 $U^*AU$ 上三角。其对角元就是上三角矩阵的特征值，也就是 $A$ 的全部特征值（计代数重数）。

## 题 10.16 可交换复矩阵的同时三角化 {#sol-10-16}

[返回对应试题](#prob-10-16)

**完整解答**

先证明两两可交换的一族复矩阵存在公共特征向量。对矩阵个数 $m$ 归纳。$m=1$ 时由代数学基本定理显然成立。设结论对 $m-1$ 个矩阵成立。若 $A_1$ 是标量矩阵，则只需对 $A_2,\dots,A_m$ 使用归纳假设。否则取 $A_1$ 的某个特征空间
$$
E=\ker(A_1-\lambda I),
$$
它非零且是 $A_2,\dots,A_m$ 的共同不变子空间，因为这些矩阵都与 $A_1$ 交换。将 $A_2|_E,\dots,A_m|_E$ 看成 $E$ 上的两两可交换矩阵族，由归纳假设可在 $E$ 中找到它们的公共特征向量；该向量同时也是 $A_1$ 的特征向量。故公共特征向量存在。

现在对空间维数 $n$ 归纳。取公共特征向量 $v_1$，则直线 $L=\mathbb Cv_1$ 对所有 $A_j$ 都不变。每个 $A_j$ 在商空间 $V/L$ 上诱导线性算子，而且诱导算子仍两两可交换。由维数归纳假设，可在 $V/L$ 中选取一组基，使全部诱导算子同时上三角。把这组商空间基的代表与 $v_1$ 合并为 $V$ 的基；在该基下所有 $A_j$ 的第一列除首元外为零，而右下角块同时上三角，因此所有 $A_j$ 同时上三角。


## 题 10.17 可对角化的直和刻画 {#sol-10-17}

[返回对应试题](#prob-10-17)

**完整解答**

若 $T$ 可对角化，特征向量组成一组基，按特征值分组便得到特征空间的直和。反之若空间等于各特征空间直和，从每个 $E_\lambda$ 取一组基，合并后得到 $V$ 的一组由特征向量组成的基，因此 $T$ 在该基下为对角矩阵。


## 题 11.15 预解式的伴随矩阵表示 {#sol-11-15}

[返回对应试题](#prob-11-15)

**完整解答**

因 $z\notin\sigma(A)$，$\chi_A(z)=\det(zI-A)\ne0$。应用逆矩阵的伴随公式立即得到所示表达式。伴随矩阵的每个元素是 $zI-A$ 的 $(n-1)$ 阶余子式，因此是次数至多 $n-1$ 的多项式；分母是特征多项式，所以每个矩阵元素都是有理函数。


## 题 11.16 矩阵多项式对最小多项式取余 {#sol-11-16}

[返回对应试题](#prob-11-16)

**完整解答**

对 $p$ 除以 $\mu_A$，由多项式除法存在唯一 $q,r$ 满足
$$
p=q\mu_A+r,
\qquad \deg r<d.
$$
代入 $A$ 并用 $\mu_A(A)=0$，得到
$$
p(A)=r(A).
$$
若另有次数 $<d$ 的 $r_1$ 也满足 $p(A)=r_1(A)$，则
$$
(r-r_1)(A)=0.
$$
但 $r-r_1$ 的次数小于 $d$；由最小多项式的最小性，只能 $r-r_1=0$。故余式唯一。

## 题 11.17 特征多项式产生的标量递推列 {#sol-11-17}

[返回对应试题](#prob-11-17)

**完整解答**

Cayley--Hamilton 定理给
$$
A^n+c_{n-1}A^{n-1}+\cdots+c_0I=0.
$$
右乘 $A^k$ 得
$$
A^{k+n}+c_{n-1}A^{k+n-1}+\cdots+c_0A^k=0.
$$
再左乘 $x^*$、右乘 $y$，便得到
$$
u_{k+n}+c_{n-1}u_{k+n-1}+\cdots+c_0u_k=0.
$$
因此任意固定标量观测序列 $u_k=x^*A^ky$ 都满足由特征多项式给出的 $n$ 阶常系数递推；若改用最小多项式，还可把阶数降到其次数。

## 题 12.15 有限维 Riesz 表示定理 {#sol-12-15}

[返回对应试题](#prob-12-15)

**完整解答**

取正交规范基 $e_1,\dots,e_n$。令
$$
y=\sum_{j=1}^n\overline{\phi(e_j)}\,e_j
$$
（实数域去掉共轭）。若 $x=\sum_jx_je_j$，则按第一变量线性，
$$
\langle x,y\rangle=\sum_jx_j\phi(e_j)=\phi(x).
$$
若 $y_1,y_2$ 都表示 $\phi$，则 $\langle x,y_1-y_2\rangle=0$ 对所有 $x$，取 $x=y_1-y_2$ 得 $y_1=y_2$。


## 题 12.16 Gram 矩阵的半正定性与秩 {#sol-12-16}

[返回对应试题](#prob-12-16)

**完整解答**

按本书“第一变量线性”的内积约定，$G_{ij}=\langle v_i,v_j\rangle$。对任意 $c=(c_1,\dots,c_m)^T$，令
$$
w=\sum_{j=1}^m\overline{c_j}\,v_j
$$
（实数域中去掉共轭）。则
$$
c^*Gc
=\sum_{i,j}\overline{c_i}c_j\langle v_i,v_j\rangle
=\langle w,w\rangle
=\|w\|^2\ge0.
$$
故 $G\succeq0$。

再证明秩公式。若 $Gc=0$，则对每个 $i$，
$$
0=(Gc)_i=\sum_jc_j\langle v_i,v_j\rangle
=\left\langle v_i,\sum_j\overline{c_j}v_j\right\rangle
=\langle v_i,w\rangle.
$$
而 $w\in\operatorname{span}\{v_1,\dots,v_m\}$，故 $w$ 与自身正交，只能 $w=0$。反之 $w=0$ 显然推出 $Gc=0$。因此 $\ker G$ 与向量组的线性关系空间经逐项共轭一一对应，二者维数相同。由秩--零度定理，
$$
\operatorname{rank}G=\dim\operatorname{span}\{v_1,\dots,v_m\}.
$$

## 题 12.17 平行四边形恒等式恢复实内积 {#sol-12-17}

[返回对应试题](#prob-12-17)

**完整解答**

记 $q(x)=\|x\|^2$，并定义
$$
B(x,y)=\frac14\bigl(q(x+y)-q(x-y)\bigr).
$$
显然 $B(x,y)=B(y,x)$，$B(x,x)=q(x)\ge0$，且 $B(x,x)=0$ 当且仅当 $x=0$。下面只需证明双线性。

由平行四边形恒等式，对任意 $x,y,z$ 有
$$
q(x+z+y)+q(x-z+y)=2q(x+y)+2q(z),
$$
以及
$$
q(x+z-y)+q(x-z-y)=2q(x-y)+2q(z).
$$
两式相减并除以 $4$，得到
$$
B(x+z,y)+B(x-z,y)=2B(x,y).
$$
把 $x,z$ 互换并利用 $B(-u,y)=-B(u,y)$，又得
$$
B(x+z,y)-B(x-z,y)=2B(z,y).
$$
联立两式即得
$$
B(x+z,y)=B(x,y)+B(z,y).
$$
所以 $B$ 对第一变量可加；由对称性，对第二变量也可加。

可加性给整数齐次性，继而给有理数齐次性。又由反三角不等式与范数连续性，$x\mapsto B(x,y)$ 连续，因此对任意实数 $a$，取有理数 $r_n\to a$，有
$$
B(ax,y)=\lim_nB(r_nx,y)=\lim_nr_nB(x,y)=aB(x,y).
$$
故 $B$ 是实双线性对称正定型，即内积。最后
$$
B(x,x)=\frac14(\|2x\|^2-0)=\|x\|^2,
$$
所以它诱导的范数恰为原范数。

## 题 13.15 满行秩矩阵的核投影公式 {#sol-13-15}

[返回对应试题](#prob-13-15)

**完整解答**

矩阵
$$
Q=A^T(AA^T)^{-1}A
$$
是到 $\operatorname{row}(A)=\operatorname{im}A^T$ 的正交投影：它对称且幂等，像为 $\operatorname{im}A^T$。又 $(\ker A)^\perp=\operatorname{im}A^T$。因此 $I-Q$ 正是到 $\ker A$ 的正交投影。


## 题 13.16 到线性约束仿射集的最近点 {#sol-13-16}

[返回对应试题](#prob-13-16)

**完整解答**

令修正量 $h=x_*-x_0$。最近点条件要求 $h\in(\ker A)^\perp=\operatorname{im}A^T$，故写 $h=-A^T\lambda$。约束 $A(x_0-A^T\lambda)=b$ 给
$$
AA^T\lambda=Ax_0-b.
$$
满行秩使 $AA^T$ 可逆，于是得到公式。该构造的残差沿法空间，故按正交投影定理确为唯一最近点。


## 题 13.17 秩亏最小二乘与伪逆 {#sol-13-17}

[返回对应试题](#prob-13-17)

**完整解答**

把 $b$ 正交分解为 $b=P_{\operatorname{col}A}b+r$，$r\perp\operatorname{col}A$。于是
$$
\|Ax-b\|^2=\|Ax-Pb\|^2+\|r\|^2,
$$
最小值在 $Ax=Pb$ 时达到；这等价于 $A^T(Ax-b)=0$，即正规方程。取 SVD $A=U\Sigma V^T$，所有最小二乘解在非零奇异值坐标上固定，在 $\ker A$ 坐标上任意；令核分量为零即得到唯一最小范数解 $A^+b$。


## 题 14.15 最大特征值的凸性 {#sol-14-15}

[返回对应试题](#prob-14-15)

**完整解答**

由 Rayleigh 原理，
$$
\lambda_{\max}(M)=\max_{\|x\|=1}x^TMx.
$$
对任意单位向量 $x$，
$$
x^T[tA+(1-t)B]x
\le t\lambda_{\max}(A)+(1-t)\lambda_{\max}(B).
$$
再对 $x$ 取最大值得结论。


## 题 14.16 最小特征值的凹性 {#sol-14-16}

[返回对应试题](#prob-14-16)

**完整解答**

用
$$
\lambda_{\min}(M)=\min_{\|x\|=1}x^TMx.
$$
对任意单位向量 $x$，$x^TAx\ge\lambda_{\min}(A)$、$x^TBx\ge\lambda_{\min}(B)$。线性组合后对 $x$ 取最小值即可。


## 题 14.17 谱直径与最佳标量近似 {#sol-14-17}

[返回对应试题](#prob-14-17)

**完整解答**

Hermitian 矩阵的谱范数等于特征值绝对值的最大值，因此
$$
\|A-cI\|_2
=\max_i|\lambda_i-c|
=\max\{\lambda_{\max}-c,\ c-\lambda_{\min}\}
$$
当 $c\in[\lambda_{\min},\lambda_{\max}]$。要使两个端点的最大距离最小，应令二者相等：
$$
\lambda_{\max}-c=c-\lambda_{\min}.
$$
故唯一最佳标量为
$$
c_*=(\lambda_{\max}+\lambda_{\min})/2,
$$
最小值就是谱直径的一半。

## 题 15.15 Cholesky 分解的存在唯一性 {#sol-15-15}

[返回对应试题](#prob-15-15)

**完整解答**

对 $n$ 归纳。写
$$
A=\begin{pmatrix}a&r^T\\r&B\end{pmatrix},\qquad a>0.
$$
令 $\ell_{11}=\sqrt a$、$\ell=r/\sqrt a$。Schur 补 $B-rr^T/a$ 仍正定，由归纳假设可唯一写成 $L_2L_2^T$，且 $L_2$ 下三角正对角。于是
$$
L=\begin{pmatrix}\sqrt a&0\\\ell&L_2\end{pmatrix}
$$
满足 $A=LL^T$。唯一性按第一列递归比较即可。


## 题 15.16 Kantorovich 不等式 {#sol-15-16}

[返回对应试题](#prob-15-16)

**完整解答**

在 $A$ 的正交特征基中，令 $p_i=y_i^2/\|y\|^2$，则 $p_i\ge0$、$\sum p_i=1$，并记
$$
a=\sum p_i\lambda_i,\qquad b=\sum p_i\lambda_i^{-1}.
$$
对每个 $\lambda\in[m,M]$，
$$
(M-\lambda)(\lambda-m)\ge0
\iff \lambda+\frac{Mm}{\lambda}\le M+m.
$$
加权求和得 $a+Mm\,b\le M+m$。又 $4Mm\,ab\le(a+Mm\,b)^2$，故
$$
ab\le\frac{(M+m)^2}{4Mm}.
$$
乘回 $\|x\|^4$ 即得。


## 题 15.17 逆矩阵映射的算子凸性 {#sol-15-17}

[返回对应试题](#prob-15-17)

**完整解答**

对任意固定 $x$，利用完成平方可得变分表示
$$
x^TA^{-1}x=\max_y\{2x^Ty-y^TAy\}.
$$
因此
$$
\begin{aligned}
x^T(tA+(1-t)B)^{-1}x
&=\max_y\{t(2x^Ty-y^TAy)+(1-t)(2x^Ty-y^TBy)\}\\
&\le t\max_y(2x^Ty-y^TAy)+(1-t)\max_y(2x^Ty-y^TBy)\\
&=x^T[tA^{-1}+(1-t)B^{-1}]x.
\end{aligned}
$$
对所有 $x$ 成立即得到 Loewner 次序下的不等式。


## 题 16.15 可逆矩阵逆的奇异值 {#sol-16-15}

[返回对应试题](#prob-16-15)

**完整解答**

若 $A=U\Sigma V^*$ 是 SVD，则
$$
A^{-1}=V\Sigma^{-1}U^*.
$$
因此 $A^{-1}$ 的奇异值集合就是 $1/\sigma_i(A)$；按从大到小重新排列后得到所给次序。


## 题 16.16 奇异值的乘积上界 {#sol-16-16}

[返回对应试题](#prob-16-16)

**完整解答**

由奇异值的极小极大公式，
$$
\sigma_k(AB)
=\min_{\dim S=n-k+1}\ \max_{\substack{x\in S\\\|x\|=1}}\|ABx\|.
$$
对任意单位向量 $x$，
$$
\|ABx\|\le\|A\|_2\,\|Bx\|.
$$
因此对每个候选子空间 $S$，
$$
\max_{x\in S,\|x\|=1}\|ABx\|
\le\|A\|_2
\max_{x\in S,\|x\|=1}\|Bx\|.
$$
再对 $S$ 取极小即得
$$
\sigma_k(AB)\le\|A\|_2\sigma_k(B).
$$
第二个不等式可对 $(AB)^*=B^*A^*$ 应用第一式，并利用 $\sigma_k(M^*)=\sigma_k(M)$、$\|B^*\|_2=\|B\|_2$ 得到。

## 题 16.17 核范数与算子范数的对偶性 {#sol-16-17}

[返回对应试题](#prob-16-17)

**完整解答**

写薄 SVD
$$
A=\sum_{i=1}^r\sigma_i u_iv_i^*.
$$
若 $\|B\|_{op}\le1$，则
$$
\operatorname{tr}(B^*A)
=\sum_{i=1}^r\sigma_i\operatorname{tr}(B^*u_iv_i^*)
=\sum_{i=1}^r\sigma_i\,v_i^*B^*u_i.
$$
因此
$$
|\operatorname{tr}(B^*A)|
\le\sum_{i=1}^r\sigma_i|u_i^*Bv_i|
\le\sum_{i=1}^r\sigma_i=\|A\|_*.
$$
若 $A\ne0$，取
$$
B_*=U_rV_r^*=\sum_{i=1}^r u_iv_i^*.
$$
则 $\|B_*\|_{op}=1$，且
$$
\operatorname{tr}(B_*^*A)=\sum_{i=1}^r\sigma_i=\|A\|_*.
$$
若 $A=0$，两边都为 $0$，任取 $\|B\|_{op}\le1$ 即可。因此最大值恰为核范数。

## 题 17.15 幂零矩阵秩序列的离散凸性 {#sol-17-15}

[返回对应试题](#prob-17-15)

**完整解答**

令 $d_k=\dim\ker N^k$，则 $r_k=n-d_k$。已知
$$
d_k-d_{k-1}
$$
等于大小至少为 $k$ 的 Jordan 块个数，因此该增量随 $k$ 单调不增：
$$
d_k-d_{k-1}\ge d_{k+1}-d_k.
$$
整理得
$$
2d_k\ge d_{k-1}+d_{k+1}.
$$
代入 $r_k=n-d_k$ 即得
$$
r_{k-1}-2r_k+r_{k+1}\ge0.
$$
该差实际上等于大小恰为 $k$ 的 Jordan 块个数；故等号当且仅当没有大小恰为 $k$ 的块。

## 题 17.16 幂零矩阵幂的秩公式 {#sol-17-16}

[返回对应试题](#prob-17-16)

**完整解答**

大小为 $m_j$ 的幂零 Jordan 块的 $k$ 次幂把前 $k$ 层链截掉，因此秩为 $\max(m_j-k,0)$。Jordan 直和的秩等于各块秩之和，故得到公式。


## 题 17.17 幺幂矩阵的有限对数 {#sol-17-17}

[返回对应试题](#prob-17-17)

**完整解答**

形式幂级数恒等式 $\exp(\log(1+t))=1+t$ 在 $\mathbb Q[[t]]$ 中成立。模 $t^m$ 后，两边仍相等。把 $t$ 替换为满足 $N^m=0$ 的矩阵 $N$，所有次数 $\ge m$ 的项自动消失，因此得到 $e^L=I+N$。这里所有参与计算的多项式都只含 $N$，彼此可交换。


## 题 18.15 非退化交替型迫使维数为偶数 {#sol-18-15}

[返回对应试题](#prob-18-15)

**完整解答**

若 $V=\{0\}$ 结论显然。取 $0\ne v_1\in V$。非退化性保证存在 $w_1$ 使 $\omega(v_1,w_1)\ne0$；缩放 $w_1$ 后可设
$$
\omega(v_1,w_1)=1.
$$
令 $E_1=\operatorname{span}\{v_1,w_1\}$。在基 $(v_1,w_1)$ 下，$\omega|_{E_1}$ 的矩阵为
$$
\begin{pmatrix}0&1\\-1&0\end{pmatrix},
$$
故其在 $E_1$ 上非退化。

定义
$$
E_1^{\omega}=\{x\in V:\omega(x,z)=0\ \forall z\in E_1\}.
$$
若 $x\in E_1\cap E_1^{\omega}$，则 $x$ 与 $E_1$ 中所有向量都正交于 $\omega$，而 $\omega|_{E_1}$ 非退化，所以 $x=0$。另一方面，条件
$$
\omega(x,v_1)=\omega(x,w_1)=0
$$
是两个线性无关的线性条件，因此 $\operatorname{codim}E_1^{\omega}=2$。故
$$
V=E_1\oplus E_1^{\omega}.
$$
若 $x\in E_1^{\omega}$ 且 $\omega(x,E_1^{\omega})=0$，则由 $x\in E_1^{\omega}$ 还知 $\omega(x,E_1)=0$，于是 $\omega(x,V)=0$。原型非退化迫使 $x=0$，所以 $\omega|_{E_1^{\omega}}$ 仍非退化。

因此每一步都能从空间中剥离一个二维非退化块。对维数归纳，最终
$$
\dim V=2r
$$
为偶数。

## 题 18.16 辛基的存在性 {#sol-18-16}

[返回对应试题](#prob-18-16)

**完整解答**

按上一题的二维剥离法归纳。先取 $e_1\ne0$，由非退化性选 $f_1$ 使 $\omega(e_1,f_1)=1$。令 $E_1=\operatorname{span}\{e_1,f_1\}$，则 $V=E_1\oplus E_1^{\omega}$，并且 $\omega|_{E_1^{\omega}}$ 仍非退化交替。对后者应用归纳假设，拼接各二维辛块即得。


## 题 18.17 非退化双线性型下的伴随算子公式 {#sol-18-17}

[返回对应试题](#prob-18-17)

**完整解答**

伴随的定义是对所有 $x,y$ 有
$$
\langle Ax,y\rangle_G=\langle x,A^\dagger y\rangle_G.
$$
左边为
$$
x^TA^TGy,
$$
右边为
$$
x^TG A^\dagger y.
$$
因该等式对任意 $x,y$ 成立，必须有
$$
A^TG=GA^\dagger.
$$
左乘 $G^{-1}$ 得
$$
A^\dagger=G^{-1}A^TG.
$$
当 $G=I$ 时退化为通常欧氏内积下的转置伴随。

## 题 19.15 预解式范数的谱距离下界 {#sol-19-15}

[返回对应试题](#prob-19-15)

**完整解答**

由于有限谱集上距离能取到最小值，可选 $\lambda\in\sigma(A)$ 使
$$
|z-\lambda|=\operatorname{dist}(z,\sigma(A)).
$$
在复数域中取对应单位特征向量 $v$，$Av=\lambda v$。于是
$$
(zI-A)v=(z-\lambda)v,
\qquad
(zI-A)^{-1}v=\frac1{z-\lambda}v.
$$
因此
$$
\|(zI-A)^{-1}\|_2
\ge\|(zI-A)^{-1}v\|_2
=\frac1{|z-\lambda|}
=\frac1{\operatorname{dist}(z,\sigma(A))}.
$$
若从实矩阵出发，可先在 $\mathbb C^n$ 上复化再应用同一论证。

## 题 19.16 二范数条件数的最小值 {#sol-19-16}

[返回对应试题](#prob-19-16)

**完整解答**

由奇异值公式，
$$
\kappa_2(A)=\frac{\sigma_{\max}(A)}{\sigma_{\min}(A)}\ge1.
$$
等号当且仅当所有奇异值相等于某个 $c>0$，即 $A^*A=c^2I$。于是 $U=A/c$ 满足 $U^*U=I$；反之 $A=cU$ 显然所有奇异值都等于 $c$，条件数为 $1$。


## 题 19.17 谱半径对矩阵幂的乘法 {#sol-19-17}

[返回对应试题](#prob-19-17)

**完整解答**

多项式谱映射给
$$
\sigma(A^k)=\{\lambda^k:\lambda\in\sigma(A)\}.
$$
因此
$$
\rho(A^k)=\max_{\lambda\in\sigma(A)}|\lambda|^k
=\left(\max_{\lambda\in\sigma(A)}|\lambda|\right)^k
=\rho(A)^k.
$$


## 题 20.15 Carathéodory 定理 {#sol-20-15}

[返回对应试题](#prob-20-15)

**完整解答**

先取一个有限凸表示 $x=\sum_{i=1}^m\lambda_ip_i$，$\lambda_i>0$、和为 $1$。若 $m\le d+1$ 已完成。若 $m>d+1$，则这些点仿射相关，存在不全为零的 $c_i$ 满足 $\sum c_i=0$、$\sum c_ip_i=0$。对足够小的 $t$，系数 $\lambda_i-tc_i$ 仍非负；取最大 $t>0$ 使至少一个系数降为零。新的系数仍和为 $1$ 且表示同一个 $x$，同时非零项数减少。重复直到至多 $d+1$ 项。


## 题 20.16 Radon 定理 {#sol-20-16}

[返回对应试题](#prob-20-16)

**完整解答**

$d+2$ 个点必仿射相关，因此存在不全为零的 $c_i$ 满足
$$
\sum_i c_i=0,
\qquad \sum_i c_ip_i=0.
$$
令 $I_+=\{i:c_i>0\}$、$I_-=\{i:c_i<0\}$。两者都非空，且
$$
s:=\sum_{I_+}c_i=-\sum_{I_-}c_i>0.
$$
于是
$$
\sum_{I_+}\frac{c_i}{s}p_i
=
\sum_{I_-}\frac{-c_i}{s}p_i.
$$
两边分别是两个不交点集的凸组合，因此公共值属于两个凸包的交。


## 题 20.17 单纯形各面与重心坐标零集 {#sol-20-17}

[返回对应试题](#prob-20-17)

**完整解答**

若 $x$ 属于该面，按凸包定义存在非负系数 $\mu_i$（$i\ne j$）满足
$$
x=\sum_{i\ne j}\mu_i p_i,\qquad \sum_{i\ne j}\mu_i=1.
$$
补上 $\mu_j=0$ 就得到一组重心坐标。由重心坐标唯一性，必有 $\lambda_j=0$ 且其余 $\lambda_i=\mu_i\ge0$。

反之，若这些条件成立，则 $x$ 本身就是其余顶点的凸组合，所以属于相对面。

## 题 21.15 两平面交线的平面束 {#sol-21-15}

[返回对应试题](#prob-21-15)

**完整解答**

若 $x\in\Pi_1\cap\Pi_2$，两个括号都为零，所以任意上述线性组合都经过交线。因 $n_1,n_2$ 不平行，非零组合 $\alpha n_1+\beta n_2$ 不会在非平凡系数组合下同时导致恒零方程，故得到平面。

反过来，包含交线的平面其法向必须垂直于交线方向 $n_1\times n_2$，所以法向属于 $\operatorname{span}\{n_1,n_2\}$，写成 $\alpha n_1+\beta n_2$。再取交线上任一点代入确定常数，便得到同一线性组合形式。

## 题 21.16 两平面交线上的一个显式点 {#sol-21-16}

[返回对应试题](#prob-21-16)

**完整解答**

利用向量三重积
$$
a\times(b\times c)=b(a\cdot c)-c(a\cdot b),
$$
令 $a=d_1n_2-d_2n_1$、$b=n_1$、$c=n_2$。计算可得
$$
n_1\cdot(a\times v)=d_1\|v\|^2,
\qquad
n_2\cdot(a\times v)=d_2\|v\|^2.
$$
除以 $\|v\|^2>0$，得到 $n_1\cdot x_0=d_1$、$n_2\cdot x_0=d_2$。又 $v$ 同时垂直于两个法向，因此 $x_0+tv$ 始终在两个平面内；交集是一条直线，故这就是全部交线。

## 题 22.15 关于线性子空间的镜面反射 {#sol-22-15}

[返回对应试题](#prob-22-15)

**完整解答**

由正交分解 $x=u+v$，其中 $u\in U$、$v\in U^\perp$，有 $P_Ux=u$，从而
$$
Rx=2u-(u+v)=u-v.
$$
因此 $R|_U=I$、$R|_{U^\perp}=-I$。连续施加两次恢复 $u+v$，故 $R^2=I$。又 $P_U^T=P_U$，于是 $R^T=R$，结合 $R^2=I$ 得
$$
R^TR=R^2=I.
$$
所以 $R$ 是正交变换，且正是关于 $U$ 的反射。

## 题 22.16 高维两直线的距离公式 {#sol-22-16}

[返回对应试题](#prob-22-16)

**完整解答**

两线上点之差的集合为
$$
(q-p)+\operatorname{span}\{u,v\}.
$$
因此两直线间最短距离就是向量 $q-p$ 到子空间 $\operatorname{span}\{u,v\}$ 的距离。由正交投影定理，这个距离正是其在正交补上的投影长度。


## 题 23.15 椭圆的导演圆 {#sol-23-15}

[返回对应试题](#prob-23-15)

**完整解答**

先处理两条切线都非竖直的情形。过 $P=(h,k)$ 的直线写成
$$
y-k=m(x-h),
\qquad y=mx+c,\quad c=k-mh.
$$
它与椭圆相切的充要条件是
$$
c^2=a^2m^2+b^2.
$$
因此两条切线斜率 $m_1,m_2$ 是
$$
(h^2-a^2)m^2-2hkm+(k^2-b^2)=0
$$
的两个根。当 $h^2\ne a^2$ 时，
$$
m_1m_2=\frac{k^2-b^2}{h^2-a^2}.
$$
两条非竖直切线互相垂直当且仅当 $m_1m_2=-1$，于是
$$
h^2+k^2=a^2+b^2.
$$

还需单独处理竖直切线边界。椭圆的竖直切线只有 $x=\pm a$。若 $P$ 在其中一条上，即 $h=\pm a$，则另一条切线与它垂直当且仅当另一条切线水平，而椭圆的水平切线只有 $y=\pm b$。因此此时垂直恰好等价于
$$
k=\pm b,
$$
也就是
$$
h^2+k^2=a^2+b^2.
$$
所以所有情形统一得到导演圆
$$
\boxed{h^2+k^2=a^2+b^2}.
$$

## 题 23.16 椭圆外点的切点弦 {#sol-23-16}

[返回对应试题](#prob-23-16)

**完整解答**

椭圆在点 $T=(x_0,y_0)$ 的切线为
$$
\frac{x_0x}{a^2}+\frac{y_0y}{b^2}=1.
$$
它通过 $P=(h,k)$ 当且仅当
$$
\frac{hx_0}{a^2}+\frac{ky_0}{b^2}=1.
$$
因此两个切点 $T_1,T_2$ 都位于直线 $hx/a^2+ky/b^2=1$ 上；两点确定直线，故这就是切点弦。


## 题 24.15 非退化中心二次曲线的有界性判据 {#sol-24-15}

[返回对应试题](#prob-24-15)

**完整解答**

正交对角化 $Q$。若 $Q\succ0$，则
$$
y^TQy\ge\lambda_{\min}\|y\|^2\ge0.
$$
所以 $\rho<0$ 时无实点；$\rho=0$ 时只有 $y=0$；$\rho>0$ 时得到有界非退化椭圆。$Q\prec0$ 时乘以 $-1$ 得完全相反的符号结论。

若 $Q$ 不定，可化为
$$
\lambda z_1^2-\mu z_2^2=\rho,
\qquad \lambda,\mu>0.
$$
对任意实 $\rho$ 都存在实解；并可令 $|z_2|\to\infty$，再取
$$
z_1^2=(\rho+\mu z_2^2)/\lambda
$$
得到无界解列。因此不定情形从不产生非空有界实点集。

## 题 24.16 抛物型二次曲线的顶点与标准化 {#sol-24-16}

[返回对应试题](#prob-24-16)

**完整解答**

对 $u$ 完全平方：
$$
\lambda\left(u+\frac{\alpha}{\lambda}\right)^2+2\beta v+c-\frac{\alpha^2}{\lambda}=0.
$$
令
$$
u'=u+\frac{\alpha}{\lambda},
\qquad
v'=v+\frac{c-\alpha^2/\lambda}{2\beta},
$$
则方程化为
$$
\lambda u'^2+2\beta v'=0,
$$
即
$$
v'=-\frac{\lambda}{2\beta}u'^2.
$$
故顶点为
$$
\left(-\frac{\alpha}{\lambda},\ \frac{\alpha^2/\lambda-c}{2\beta}\right).
$$

## 题 25.15 二次曲面的奇异点判据 {#sol-25-15}

[返回对应试题](#prob-25-15)

**完整解答**

隐式曲面的正则点要求梯度非零。这里
$$
\nabla F(x)=2(Qx+g).
$$
因此 $p$ 是曲面上的奇异点，恰好意味着一方面 $F(p)=0$，另一方面
$$
\nabla F(p)=0\iff Qp+g=0.
$$
两式合起来就是所述判据。若 $Q$ 可逆，则至多有一个奇异候选点 $p=-Q^{-1}g$。

## 题 25.16 外点到椭球的切线锥 {#sol-25-16}

[返回对应试题](#prob-25-16)

**完整解答**

直线 $x=p+ty$ 与椭球交点参数满足
$$
(y^TQy)t^2+2(p^TQy)t+(p^TQp-1)=0.
$$
直线与椭球相切当且仅当该二次方程有重根，即判别式为零：
$$
4(p^TQy)^2-4(y^TQy)(p^TQp-1)=0.
$$
约去 $4$ 即得切线锥方程。


## 题 26.15 重心坐标的 Cramer 行列式公式 {#sol-26-15}

[返回对应试题](#prob-26-15)

**完整解答**

设
$$
M=\begin{pmatrix}p_0&p_1&\cdots&p_n\\1&1&\cdots&1\end{pmatrix},
\qquad
\tilde x=\begin{pmatrix}x\\1\end{pmatrix}.
$$
仿射独立性等价于 $M$ 可逆，而重心坐标满足
$$
M\lambda=\tilde x.
$$
由 Cramer 法则，
$$
\lambda_i=\frac{\det M_i}{\det M},
$$
其中 $M_i$ 是把 $M$ 的第 $i$ 列替换为 $\tilde x$ 所得矩阵。这也正是“相应有向单纯形体积之比”的代数形式。

## 题 26.16 仿射变换保持二次部分的惯性 {#sol-26-16}

[返回对应试题](#prob-26-16)

**完整解答**

把 $x=Py+q$ 代入二次式。最高二次项只来自
$$
(Py)^TQ(Py)=y^T(P^TQP)y,
$$
所以 $Q'=P^TQP$。因为 $P$ 可逆，$Q'$ 与 $Q$ 合同。Sylvester 惯性定律说明合同保持正、负、零惯性指数，因而保持秩。故在实仿射分类中，二次部分的椭圆型、双曲型、抛物型（秩退化）性质不会被可逆仿射变换改变。

## 题 27.15 椭球的极体 {#sol-27-15}

[返回对应试题](#prob-27-15)

**完整解答**

对固定 $y$，在约束 $x^TQx\le1$ 下最大化 $y^Tx$。令 $z=Q^{1/2}x$，则 $\|z\|\le1$，且
$$
y^Tx=(Q^{-1/2}y)^Tz.
$$
由 Cauchy--Schwarz，最大值为
$$
\|Q^{-1/2}y\|=\sqrt{y^TQ^{-1}y},
$$
并在 $z$ 与 $Q^{-1/2}y$ 同向时达到。因此“对所有 $x\in E$ 有 $y^Tx\le1$”等价于
$$
\sqrt{y^TQ^{-1}y}\le1,
$$
即题述椭球。

## 题 27.16 椭球轴比与谱条件数 {#sol-27-16}

[返回对应试题](#prob-27-16)

**完整解答**

在 $Q$ 的正交特征基中，椭球方程为
$$
\sum_i\lambda_i y_i^2=1.
$$
第 $i$ 个主轴半长为 $a_i=1/\sqrt{\lambda_i}$。因此最长半轴为 $1/\sqrt{\lambda_{\min}}$，最短半轴为 $1/\sqrt{\lambda_{\max}}$，比值即为题中表达式。


## 题 28.15 正 n 维正单纯形的体积 {#sol-28-15}

[返回对应试题](#prob-28-15)

**完整解答**

从一个顶点引出 $n$ 条边向量 $v_1,\dots,v_n$。有 $\|v_i\|=a$，且因任意两端点间距离也是 $a$，
$$
a^2=\|v_i-v_j\|^2=2a^2-2v_i\cdot v_j,
$$
故 $v_i\cdot v_j=a^2/2$（$i\ne j$）。因此 Gram 矩阵为
$$
G=\frac{a^2}{2}(I+J),
$$
其中 $J$ 是全 $1$ 矩阵。$I+J$ 的特征值为 $n+1$（一次）和 $1$（$n-1$ 次），于是
$$
\det G=\frac{a^{2n}}{2^n}(n+1).
$$
平行体体积为 $\sqrt{\det G}$，单纯形体积再除以 $n!$，即得公式。

## 题 28.16 重心坐标的行列式公式 {#sol-28-16}

[返回对应试题](#prob-28-16)

**完整解答**

令
$$
M=\begin{pmatrix}p_0&\cdots&p_d\\1&\cdots&1\end{pmatrix},
\qquad \widetilde x=\binom{x}{1}.
$$
重心坐标满足 $M\lambda=\widetilde x$。因 $\det M\ne0$，Cramer 法则给
$$
\lambda_i=\frac{\det M_i}{\det M},
$$
其中 $M_i$ 是把第 $i$ 列替换为 $\widetilde x$ 的矩阵。这正是相应有向单纯形体积比。


## 题 29.15 直线与二次曲面的切触判别 {#sol-29-15}

[返回对应试题](#prob-29-15)

**完整解答**

代入直线得到关于 $t$ 的二次方程
$$
(v^TQv)t^2+2v^T(Qp+g)t+F(p)=0.
$$
在 $v^TQv\ne0$ 下，相切等价于二次方程有重根，即判别式为零。除以 $4$ 后恰得题中等式。


## 题 29.16 超平面的极点公式 {#sol-29-16}

[返回对应试题](#prob-29-16)

**完整解答**

点 $p$ 的极超平面定义为 $p^TQx=1$。若要求它等于 $\ell^Tx=1$，则 $Qp=\ell$，即 $p=Q^{-1}\ell$。该超平面是切平面当且仅当其极点 $p$ 位于曲面上：
$$
p^TQp=(Q^{-1}\ell)^TQ(Q^{-1}\ell)=\ell^TQ^{-1}\ell=1.
$$


## 题 30.15 正定二次能量的约束最小值公式 {#sol-30-15}

[返回对应试题](#prob-30-15)

**完整解答**

Lagrange 函数取
$$
L(x,\lambda)=\frac12x^THx+\lambda^T(Cx-d).
$$
驻点条件为
$$
Hx+C^T\lambda=0,
\qquad Cx=d.
$$
故
$$
x=-H^{-1}C^T\lambda,
$$
代入约束：
$$
-CH^{-1}C^T\lambda=d.
$$
因 $C$ 满行秩且 $H\succ0$，矩阵 $CH^{-1}C^T\succ0$，所以
$$
\lambda=-(CH^{-1}C^T)^{-1}d,
$$
从而唯一极小点为
$$
x_*=H^{-1}C^T(CH^{-1}C^T)^{-1}d.
$$
最后利用 $Cx_*=d$，
$$
x_*^THx_*=d^T(CH^{-1}C^T)^{-1}d,
$$
即得最小值公式。严格凸性保证该驻点就是唯一全局极小点。

## 题 30.16 PCA 的最优重构误差 {#sol-30-16}

[返回对应试题](#prob-30-16)

**完整解答**

因为
$$
\operatorname{tr}((I-P)S)
=\operatorname{tr}S-\operatorname{tr}(PS),
$$
所以问题等价于在所有秩为 $k$ 的正交投影中最大化
$\operatorname{tr}(PS)$。写
$$
P=UU^T,
\qquad U^TU=I_k,
$$
则
$$
\operatorname{tr}(PS)
=\operatorname{tr}(U^TSU).
$$
由 Ky Fan 最大迹原理，
$$
\operatorname{tr}(U^TSU)
\le\sum_{j=1}^k\lambda_j,
$$
并且取 $U$ 的列为任意一组对应于最大的 $k$ 个特征值的正交特征向量时达到等号。因此
$$
\min_P\operatorname{tr}((I-P)S)
=\sum_{j=1}^n\lambda_j-\sum_{j=1}^k\lambda_j
=\sum_{j=k+1}^n\lambda_j.
$$

当 $0<k<n$ 且
$$
\lambda_k>\lambda_{k+1},
$$
谱间隙把前 $k$ 个特征方向与其余方向分开，因此最优 $k$ 维子空间唯一，就是前 $k$ 个特征值对应的谱子空间。若
$$
\lambda_k=\lambda_{k+1},
$$
则截断点落在一个重特征值内部，可在该重特征空间中选取不同的适当维数子空间，因此最优投影一般不唯一。边界情形 $k=0,n$ 也由同一公式直接覆盖。

# 使用说明

本书现包含 30 讲系统知识体系与 500 道配套训练题。建议读者先独立完成题目，再利用“查看对应解答 / 返回对应试题”的双向链接核对证明结构，并重点检查每题的假设、退化边界、等号条件以及实数域/复数域差异。

本稿在既有多轮结构迭代与逐题复核的基础上，又执行了整稿结构检查、题号—解答配对检查、内部锚点检查、LaTeX 环境检查、术语一致性检查和代表页面视觉复核。对没有核验到唯一原题出处的内容，仍坚持不虚构具体年份、赛事或题号，统一按“经典命题·自拟重述”等方式标注。

# 参考文献（APA 第 7 版）

1. Axler, S. (2024). *Linear algebra done right* (4th ed.). Springer.
2. Hoffman, K., & Kunze, R. (1971). *Linear algebra* (2nd ed.). Prentice-Hall.
3. Horn, R. A., & Johnson, C. R. (2013). *Matrix analysis* (2nd ed.). Cambridge University Press.
4. Strang, G. (2006). *Linear algebra and its applications* (4th ed.). Brooks/Cole.
5. Gelfand, I. M. (1989). *Lectures on linear algebra*. Dover Publications.
6. Prasolov, V. V. (1994). *Problems and theorems in linear algebra*. American Mathematical Society.
7. Faddeev, D. K., & Sominskii, I. S. (1972). *Problems in higher algebra*. Mir Publishers.
8. Berger, M. (1987). *Geometry I*. Springer.
9. Coxeter, H. S. M. (1969). *Introduction to geometry* (2nd ed.). Wiley.
10. Hilbert, D., & Cohn-Vossen, S. (1999). *Geometry and the imagination*. AMS Chelsea Publishing.
11. Shafarevich, I. R., & Remizov, A. O. (2013). *Linear algebra and geometry*. Springer.
12. Andreescu, T., & Gelca, R. (2007). *Putnam and beyond*. Springer.

# 符号表

| 符号 | 含义 | 主要出现页 |
|---|---|---:|
| $\mathbb F$ | 底域，通常为 $\mathbb R$ 或 $\mathbb C$ | 22–23 |
| $A^*$ | 实情形为转置，复情形为共轭转置 | 22, 23, 33 |
| $\operatorname{rank}A$ | 矩阵或线性映射的秩 | 23–24 |
| $\ker T$ | 线性映射 $T$ 的核 | 23, 27 |
| $\operatorname{im}T$ | 线性映射 $T$ 的像 | 23, 27 |
| $\det A$ | 方阵 $A$ 的行列式 | 25 |
| $\operatorname{tr}A$ | 方阵 $A$ 的迹 | 31–32 |
| $\chi_A(t)$ | $A$ 的特征多项式 | 31 |
| $m_A(t)$ | $A$ 的最小多项式 | 31–32 |
| $E_\lambda(A)$ | 特征值 $\lambda$ 的特征空间 | 31 |
| $G_\lambda(A)$ | 特征值 $\lambda$ 的广义特征空间 | 39 |
| $A^+$ | Moore–Penrose 伪逆 | 35, 38 |
| $\rho(A)$ | 谱半径 | 40–41 |
| $\|A\|_2$ | 由欧几里得范数诱导的矩阵 $2$-范数 | 38, 40 |
| $\|A\|_F$ | Frobenius 范数 | 38 |
| $P_U$ | 到子空间 $U$ 的正交投影 | 34–35 |
| $U^\perp$ | 子空间 $U$ 的正交补 | 34 |
| $U\oplus W$ | 子空间的直和 | 29 |
| $A\succeq0$ / $A\succ0$ | 半正定 / 正定 | 36–37 |
| $\operatorname{adj}A$ | 伴随矩阵 | 25 |

# 术语索引

以下按拉丁字母关键词排序；页码列出知识体系或代表性训练中较主要的出现位置，而非穷尽全部出现页。

- **Affine space（仿射空间）**：23, 42, 43, 55, 207, 240
- **Barycentric coordinates（重心坐标）**：42, 49, 51, 61, 76
- **Cauchy–Schwarz inequality**：33, 58, 85, 143, 177
- **Cayley–Hamilton theorem**：32, 58, 84, 95, 103
- **Cholesky decomposition**：36–37, 248, 268
- **Condition number（条件数）**：40–41, 76, 108, 201, 226
- **Courant–Fischer principle**：36, 50, 105, 133, 153
- **Eckart–Young theorem**：38, 74, 106, 120, 135
- **Frobenius rank inequality**：28, 65, 94
- **Gershgorin circle theorem**：117, 131
- **Gram–Schmidt orthogonalization**：33–34, 51, 58, 85, 144
- **Jordan canonical form**：39, 75, 120, 136, 178
- **Kronecker product**：147, 164–165
- **Moore–Penrose pseudoinverse**：35, 38, 135, 207
- **PCA（主成分分析）**：54, 80, 113, 164, 190, 211
- **Polar / pole（极线 / 极点）**：53
- **QR decomposition**：73, 104, 112, 152, 173
- **Rayleigh quotient**：36, 50, 59, 79, 86, 112
- **Rouché–Capelli theorem**：23
- **Schur complement**：28–29, 37, 54, 66, 71
- **Singular value decomposition (SVD)**：23, 37–38, 59
- **Spectral radius（谱半径）**：40–41, 60, 76, 88, 107
- **Sylvester inertia law**：40, 75, 88, 107, 277
- **Woodbury identity**：28, 148, 168
