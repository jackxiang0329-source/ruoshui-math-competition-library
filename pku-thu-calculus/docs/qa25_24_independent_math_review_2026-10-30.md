# 清北微积分 QA25：24题逐题独立数学复算与历史去重勘误

基线 main `60bfa99abda84d8015e88829d850fa8b2c6fb413`。已逐题核读完整LaTeX题面、原解与条件，并独立复算24个新题槽，12轮各1专题+1试卷。24题数学结论均与归档相符，无须修改四份原书TeX。

**重要历史勘误：** QA10—QA24共870条复核记录，但T1188在QA16和QA24均出现，只有869个历史唯一题槽。QA24保留24条真实复算、但新增唯一题槽为23而非24，累计改为869/3031；本轮新增24个互异且与历史无交集的ID后，累计**893/3031**，剩余**2138**。已更新QA24账本及报告并改正结构脚本。

**结构检查：**四份TeX分别808/808、692/692、1273/1273、258/258题/答，合计3031；逐项抽取的24题答均与GitHub源文件一致，Git blob SHA见台账。此结构检查不等于数学证明。**来源和编译：**本次未打开学校原始PDF（0页），同文重复候选仍待语义级核定，原创训练不得冒充校方正式考试题，尚无整书XeLaTeX成功构建证据。

## T0009｜第1轮｜专题

原题完整LaTeX：

```tex
\problem{HW04-01}{步长增量与无穷远增长}{设函数在 $(a,+\infty)$ 上局部有界，且 $f(x+1)-f(x)\to+\infty$，证明 $f(x)/x\to+\infty$（$x\to+\infty$）。}
```

原解完整LaTeX：

```tex
\solution 任取 $M>0$，可取 $B>\max\{a,0\}$，使 $t\ge B$ 时 $f(t+1)-f(t)>2M$。局部有界性保证 $C=\inf_{B\le t\le B+1} f(t)>-\infty$。把 $x\ge B+1$ 写成 $x=t+n$，其中 $B\le t<B+1$、$n\in\mathbb N$，逐项相加得
\[f(x)=f(t)+\sum_{k=0}^{n-1}[f(t+k+1)-f(t+k)]\ge C+2Mn.\]
由于 $n/x\to1$，故 $\liminf_{x\to\infty}f(x)/x\ge2M$；$M$ 任意，极限为 $+\infty$。
```

**独立复算：**任意M>0，取B使t≥B时f(t+1)−f(t)>3M。局部有界给C=inf_[B,B+1]f>−∞。x=t+n（B≤t<B+1）时f(x)≥C+3Mn，且n/x→1，故liminf f(x)/x≥3M；M任意，极限为+∞。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## E0002｜第1轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{选择2：幂级数内点绝对收敛}
若 $\sum_{n=0}^\infty a_n(x-2)^n$ 在 $x=-3$
收敛，判断 $\sum_{n=0}^\infty a_n$
为 A绝对收敛、B条件收敛、C发散或D不能确定。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 原幂级数在离中心2距离5的点收敛，
故收敛半径至少为5。
$x=1$ 距中心为1，落在开收敛圆内，因此
$\sum|a_n(1-2)^n|=\sum|a_n|<\infty$。
答案 $\boxed{\mathrm A}$。
仅需知道一个边界收敛点，无须确定其端点行为。
```

**独立复算：**x=−3处收敛使b_n=a_n(−5)^n→0，故存在C>0使|a_n|≤C5^(−n)。与收敛几何级数比较，∑|a_n|<∞，选A。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## T0132｜第2轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{清华微积分A1期末样卷·F14（第三方镜像）}
计算 $\lim_{n\to\infty}\sum_{k=1}^n\frac{n}{(n+k)^2}$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 整理为右端点黎曼和
\[\frac1n\sum_{k=1}^n\frac1{(1+k/n)^2}\longrightarrow
\int_0^1\frac{dt}{(1+t)^2}
=\boxed{\frac12},\]
因被积函数在闭区间连续。
```

**独立复算：**原和为(1/n)∑_(k=1)^n(1+k/n)^(−2)，是连续函数在[0,1]上的右黎曼和；极限∫_0^1(1+t)^(−2)dt=1/2。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## E0134｜第2轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空 5}
椭圆 $L^+:x^2/a^2+y^2/b^2=1$（$a,b>0$）逆时针，求 $\oint_{L^+}(x\,dy-y\,dx)/(x^2+y^2)$。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 该微分形式是极角的微分 $d\arg(x+iy)$。椭圆逆时针包围原点一次，故绕数为一，积分为 $\boxed{2\pi}$。亦可参数化 $x=a\cos t,y=b\sin t$ 后积分验证。
```

**独立复算：**参数化x=a cos t、y=b sin t，t∈[0,2π]，分子xdy−ydx=ab dt。每象限换u=tan t得ab∫_0^∞du/(a²+b²u²)=π/2，四象限总和2π（a,b>0）。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0586(T1264)。

## T0251｜第3轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{原创综合复习 · 有无穷远极限的周期函数 · PKUTHU-1411（非真题）}
设 $f:\mathbb R\to\mathbb R$ 周期为 $T>0$，且 $\lim_{x\to\infty}f(x)=L$ 有限，证明 $f$ 常等于 $L$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 任意固定 $x$，由周期性有 $f(x)=f(x+nT)$ 对所有正整数 $n$ 成立。令 $n\to\infty$，因 $x+nT\to\infty$，可知 $f(x)=L$。不需要连续性。
```

**独立复算：**固定任意x，f(x)=f(x+nT)，T>0使x+nT→∞，右边由假设趋L，因此f(x)=L；不需要连续性。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；明确原创训练，非正式校方试卷。

## E0257｜第3轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空 5}
设 $D=\{(x,y):|x|+|y|\le1\}$，计算 $\iint_D(x+|y|)\,dx\,dy$。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 区域关于 $y$ 轴对称，故 $x$ 的积分为零。固定 $y$ 时 $x$ 的截面长为 $2(1-|y|)$，于是
\[\iint_D|y|dA=\int_{-1}^1 2|y|(1-|y|)dy
=4\int_0^1(y-y^2)dy=\boxed{\frac23}.\]
\textbf{来源纠错：}民间参考答案给 $1$，与按菱形实际截面求和不符。
```

**独立复算：**对称性使∫_D x dA=0。固定y，横截长2(1−|y|)，所以∫_D|y|dA=2∫_(−1)^1|y|(1−|y|)dy=4(1/2−1/3)=2/3。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0614(T1295)。

## T0376｜第4轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{清华2015微积分A(1)期中·可导延拓的商函数导数（Q02a）}
设 $f\in C^2(\mathbb R)$ 且 $f(0)=0$，定义 $g(x)=f(x)/x$（$x\ne0$）、$g(0)=f'(0)$。求 $g'(x)$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 在 $x\ne0$ 时由商法则
\[\boxed{g'(x)=\frac{xf'(x)-f(x)}{x^2}}.\]
由二阶 Taylor 公式 $f(x)=f'(0)x+\frac12f''(0)x^2+o(x^2)$，得
\[\boxed{g'(0)=\frac12 f''(0)}.\]
```

**独立复算：**x≠0时g'=(xf'−f)/x²；x=0时由f(h)=hf'(0)+h²f''(0)/2+o(h²)得[g(h)−g(0)]/h→f''(0)/2。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## E0387｜第4轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空 4}
设 $z=x^y$，求 $\dfrac{\partial^2z}{\partial x\partial y}$。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 在实数范围内须取 $x>0$。先求 $z_y=x^y\ln x$，对 $x$ 求导得到
\[\boxed{z_{xy}=x^{y-1}(1+y\ln x)}.\]
```

**独立复算：**实数域x>0上x^y=e^(y ln x)。先求z_y=x^y ln x，再求z_xy=x^(y−1)(1+y ln x)，域内光滑可交换次序。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## T0501｜第5轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{清华2011级微积分A(1)期中·两根式差的无穷小阶（F09）}
求 $x\to0$ 时 $\sqrt{1+\tan x}-\sqrt{1-\sin x}$ 与 $x^k$ 同阶的 $k$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 使用 $\sqrt{1+u}=1+\frac12u+O(u^2)$，
\[\sqrt{1+\tan x}-\sqrt{1-\sin x}
=\frac{\tan x+\sin x}{2}+O(x^2)=x+O(x^2).\]
所以 $\boxed{k=1}$。


% === THU 2012 A1 historical midterm; independent corrected answers ===
```

**独立复算：**零附近sqrt(1+tan x)=1+tan x/2+O(x²)，sqrt(1−sin x)=1−sin x/2+O(x²)；差=(tan x+sin x)/2+O(x²)=x+O(x²)，故一阶k=1。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0198(E0350)。

## E0514｜第5轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{计算 4（1）}
设 $g\in C^2(\mathbb R)$，$g(0)=1$，$g'(0)=-1$，定义
\[f(x)=\begin{cases}[g(x)-e^{-x}]/x,&x\ne0,\\a,&x=0.\end{cases}\]
求使 $f$ 在实轴连续的 $a$。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 由 $g(x)=1-x+o(x)$ 和 $e^{-x}=1-x+o(x)$，有
\[\lim_{x\to0}\frac{g(x)-e^{-x}}x=0.\]
所以连续的充要条件是 $\boxed{a=0}$。
```

**独立复算：**g(0)=1、g'(0)=−1，故g(x)=1−x+o(x)，而e^(−x)=1−x+o(x)。商[g(x)−e^(−x)]/x→0，连续充要条件a=0。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0066(T0224)。

## T0630｜第6轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{清华 2024—2025 学年·微积分 A1·期末——积分与泰勒极限}
求 $\displaystyle\lim_{x\to0}\frac{x-\sin x}{\int_0^x\frac{\ln(1+t^3)}t\,dt}$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 当 $t\to0$ 时，$\ln(1+t^3)=t^3+O(t^6)$，所以
\[
\int_0^x\frac{\ln(1+t^3)}t\,dt
=\int_0^x(t^2+O(t^5))\,dt=\frac{x^3}{3}+O(x^6).
\]
同时 $x-\sin x=\frac{x^3}{6}+O(x^5)$。故两侧极限均为
\[\boxed{\frac12}.\]
```

**独立复算：**ln(1+t³)/t=t²+O(t⁵)（t=0连续延拓），积分为x³/3+O(x⁶)；x−sin x=x³/6+O(x⁵)，比值趋1/2。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## E0642｜第6轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空 9}
设 $f(x)=\frac{x-1}{x+2}$，求 $f^{(10)}(0)$。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 恒等变形 $f(x)=1-\frac3{x+2}$，所以
\[f^{(10)}(x)=-3\cdot10!\,(x+2)^{-11}\quad(\text{十阶导符号为负}).\]
代入得到 $\boxed{f^{(10)}(0)=-3\cdot10!/2^{11}}$。
```

**独立复算：**f=1−3(x+2)^(−1)，d^10[(x+2)^(−1)]=10!(x+2)^(−11)，故f^(10)(0)=−3·10!/2^11。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0143(T0383)。

## T0753｜第7轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{清华2016级微积分A(1)期末·双端广义积分与对数参数（F13）}
设 $p>0$，求使
\[\int_0^\infty\frac{dx}{(1+x^{2p})[\ln(1+x)]^p}\]
收敛的 $p$ 范围。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 在 $x\to0^+$，被积式与 $x^{-p}$ 同阶，要求 $p<1$。在 $x\to\infty$，与 $x^{-2p}(\ln x)^{-p}$ 同阶；由于 $p>0$，在本问题中此端收敛当且仅当 $p>1/2$（$p=1/2$ 时为 $1/[x(\ln x)^{1/2}]$，发散）。故 $\boxed{1/2<p<1}$。
```

**独立复算：**零端被积式~x^(−p)，须p<1；无穷远~x^(−2p)(ln x)^(−p)，p>1/2收敛，p<1/2发散，p=1/2时∫dx/[x sqrt(ln x)]发散。合并1/2<p<1。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0294(E0667)。

## E0770｜第7轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空1：Cesàro型加权平均}
已知 $\lim_{n\to\infty}a_n=3$，求
\[
\lim_{n\to\infty}
\frac{(a_1)^2+(2a_2)^2+\cdots+(na_n)^2}{n^3}.
\]
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 因 $a_n^2\to9$ 且
$\sum_{k=1}^nk^2=n(n+1)(2n+1)/6\sim n^3/3$，
由Stolz--Cesàro定理，或对有界权重作Toeplitz平均，
\[
\frac{\sum_{k=1}^nk^2a_k^2}{n^3}
=\frac{\sum_{k=1}^nk^2a_k^2}{\sum_{k=1}^nk^2}
\frac{\sum_{k=1}^nk^2}{n^3}
\longrightarrow9\cdot\frac13=\boxed3.
\]
```

**独立复算：**a_k²→9，非负权k²的加权平均(∑k²a_k²)/(∑k²)→9；∑k²/n³→1/3，故极限3。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## T0877｜第8轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{北大高等数学 A(下)·交错奇数调和级数的和（PKU-2025-A2-FINAL-Q4b）}
求 $\sum_{n=0}^\infty(-1)^n/(2n+1)$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 由 $\arctan t=\sum_{n=0}^\infty(-1)^nt^{2n+1}/(2n+1)$（$0\le t<1$），利用 Abel 定理令 $t\uparrow1$；同时该交错级数由 Leibniz 判别法收敛，所以
\[\boxed{\sum_{n=0}^\infty\frac{(-1)^n}{2n+1}=\arctan1=\frac\pi4}.\]
```

**独立复算：**0≤r<1时积分几何级数给arctan r=∑_(n≥0)(−1)^n r^(2n+1)/(2n+1)；原交错级数由Leibniz收敛，Abel定理令r↑1得π/4。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0357(E1503)。

## E0908｜第8轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空 4}
令 $L_\lambda:x^2+y^2=\lambda^2$（$\lambda>0$）逆时针方向，求
\[\frac1{\pi\lambda^2}\oint_{L_\lambda}
(\sin x+y+e^y)\,dx+(3x+xe^y)\,dy.\]
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 设 $P=\sin x+y+e^y$，$Q=3x+xe^y$，则
\[Q_x-P_y=(3+e^y)-(1+e^y)=2.\]
由 Green 公式积分为 $2\pi\lambda^2$，除以面积归一因子得到 $\boxed2$。
```

**独立复算：**P=sin x+y+e^y、Q=3x+xe^y，Green定理中Q_x−P_y=(3+e^y)−(1+e^y)=2。逆时针圆周积分2πλ²，除πλ²为2。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0437(T1024)。

## T1002｜第9轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{北大高等数学 A·二次齐次函数的 Euler 恒等式（PKU-2026-A1-EXAM-Q4a）}
设 $f\in C^1(\mathbb R^2)$ 满足 $f(tx,ty)=t^2f(x,y)$，且 $f(1,2)=0,\ f_x(1,2)=5$。求 $f_y(1,2)$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 对缩放参数 $t$ 在 $t=1$ 处求导，得 Euler 恒等式
\[x f_x(x,y)+y f_y(x,y)=2f(x,y).\]
在 $(1,2)$ 代入 $5+2f_y(1,2)=0$，得
\[\boxed{f_y(1,2)=-\frac52}.\]
```

**独立复算：**对t在1处微分f(tx,ty)=t²f(x,y)，得xf_x+yf_y=2f。代(1,2)和已知f_x=5、f=0，得f_y=−5/2。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## E1029｜第9轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空 2}
计算 $y=\frac23x^{3/2}$ 在 $0\le x\le8$ 上的弧长。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 由 $y'=\sqrt x$，弧长为
$\displaystyle L=\int_0^8\sqrt{1+x}\,dx
=\left.\frac23(1+x)^{3/2}\right|_0^8=\boxed{\frac{52}{3}}$。
```

**独立复算：**y=(2/3)x^(3/2)在[0,8]可导，y'=sqrt x；弧长∫_0^8sqrt(1+x)dx=(2/3)(9^(3/2)−1)=52/3。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## T1128｜第10轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{清华2008级多元微积分期中·径向因子函数的原点可微充要条件（P01）}
设 $f(x,y)=\sqrt{x^2+y^2}\,\varphi(x,y)$，$\varphi$ 在原点连续。证明 $f$ 在原点可微当且仅当 $\varphi(0,0)=0$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans $f(0,0)=0$。若 $\varphi(0,0)=c\ne0$，沿 $x$ 轴的右差商 $f(h,0)/h=|h|\varphi(h,0)/h$ 当 $h\to0^+$ 趋 $c$，当 $h\to0^-$ 趋 $-c$，故偏导数不存在，不能可微。若 $c=0$，连续性给出 $\varphi(x,y)=o(1)$，因而 $f(x,y)=o(r)$，$r=\sqrt{x^2+y^2}$，所以 $f$ 在原点可微且微分为零。
```

**独立复算：**设r=sqrt(x²+y²)。若φ(0)=0且连续，则φ=o(1)，f=r o(1)=o(r)，故原点可微且微分0。若φ(0)=c≠0，沿x轴差商sgn(h)φ(h,0)左右极限c、−c不等，偏导不存在。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0488(E0251)。

## E1152｜第10轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{填空 3 · 黎曼和}
计算 $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n(n+3k)^{-1}$。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 该和等于 $\frac1n\sum_{k=1}^n(1+3k/n)^{-1}$，
收敛到 $\int_0^1(1+3t)^{-1}dt=\boxed{\frac{\ln4}{3}}$。
```

**独立复算：**和式=(1/n)∑_(k=1)^n(1+3k/n)^(−1)，黎曼和极限∫_0^1(1+3t)^(−1)dt=ln4/3。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## T1253｜第11轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{清华2005级多元微积分期末·上半球向外通量（F07）}
半径 $a>0$ 的上半球面 $S^+$ 向外定向，求
\[\iint_{S^+}x\,dy\wedge dz+y\,dz\wedge dx+z\,dx\wedge dy.\]
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans 向量场为 $(x,y,z)$，散度为 $3$。用底面 $z=0$ 封口时底面通量为零。Gauss 定理得
\[\boxed{3\cdot\frac12\frac{4\pi a^3}3=2\pi a^3}.\]
```

**独立复算：**F=(x,y,z)，div F=3。上半球用z=0底盘封口，底盘F·(−e_z)=0。半球体积2πa³/3，故外向半球通量3·2πa³/3=2πa³。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；跨源同文候选XT0575(E0053)。

## E1278｜第11轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{I05}
判断：若初等函数 $f(x)$ 在其定义域上单调递减，则其反函数在其定义域上也单调递减。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 正确。在存在反函数的前提下，令 $u_1<u_2$ 且 $x_i=f^{-1}(u_i)$。若 $x_1\le x_2$，单调递减将给出 $u_1\ge u_2$，矛盾；因此 $x_1>x_2$，反函数也递减。反函数的定义域是原函数的值域。
```

**独立复算：**存在反函数意味着f单射；单调不增加单射即严格递减。u1<u2，若f^(−1)(u1)≤f^(−1)(u2)，递减性推出u1≥u2矛盾，故反函数严格递减。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。

## T1376｜第12轮｜专题

原题完整LaTeX：

```tex
\begin{taskbox}{原创训练 · 闭曲面上旋度通量为零 · PKUTHU-1452}
若 $F$ 在包围有界体积 $V$ 的光滑闭曲面 $S$ 的邻域为 $C^2$ 向量场，证明 $\iint_S(\nabla\times F)\cdot n\,dS=0$。
\end{taskbox}
```

原解完整LaTeX：

```tex
\ans \textbf{严格注意定义域：}题目仅要求 $F$ 在闭曲面 $S$ 的邻域内具有 $C^2$ 正则性，\emph{并未}假设 $F$ 在所围体积 $V$ 的内部有定义，因此不能直接对 $V$ 应用散度定理。将有向光滑闭曲面分割为有限个定向光滑面片（或采用闭曲面的广义 Stokes 公式）；每片上由 Stokes 公式有
\[\iint_{S_j}(\nabla\times F)\cdot n\,dS=\oint_{\partial S_j}F\cdot d\mathbf r.\]
相邻面片的共有边方向相反，全部边界线积分两两抵消；因为 $S$ 没有边界，得到
\[\boxed{\iint_S(\nabla\times F)\cdot n\,dS=0}.\]
若\emph{额外}给出 $F\in C^2$ 于 $\overline V$ 的邻域，才可改用 $\operatorname{div}(\operatorname{curl}F)=0$ 和 Gauss 定理直接证明。
```

**独立复算：**闭曲面S无边界，F仅需在S邻域C²。将S作一致定向的有限光滑面片分割，各片Stokes公式给旋度通量=边界环流；内部边在两片的诱导方向相反而抵消，故总通量0，无需F在体积内部有定义。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开；明确原创训练，非正式校方试卷。

## E1405｜第12轮｜试卷

原题完整LaTeX：

```tex
\begin{paperbox}{第三题 (2) · 双曲函数换元}
求 $y=\ln(e^x+\sqrt{1+e^{2x}})$ 的导数。
\end{paperbox}
```

原解完整LaTeX：

```tex
\ans 这是 $y=\operatorname{arsinh}(e^x)$，
故由 $\frac{d}{du}\operatorname{arsinh}u=(1+u^2)^{-1/2}$
与链式法则，
$\boxed{y'=\frac{e^x}{\sqrt{1+e^{2x}}}}$。
```

**独立复算：**y=arsinh(e^x)，e^x>0，利用arsinh'(u)=1/sqrt(1+u²)与链式法则，y'=e^x/sqrt(1+e^(2x))，全实轴成立。

**结论：**数学结果吻合。**needs-review：**原学校PDF未重新打开。


## 统计

本批24个独立新增题槽（12专题、12试卷）；同文候选10槽；原学校PDF新核0页；数学原解修订0处；累计唯一第三遍893/3031，余2138。