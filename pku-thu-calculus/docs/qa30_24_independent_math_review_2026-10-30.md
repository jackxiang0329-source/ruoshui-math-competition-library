# QA30：清华、北大微积分第三遍独立数学验算（2026-10-30）

本轮在QA29累计989个唯一题槽基础上，独立核读并复算24个历史未验题槽（专题12、试卷12；原12轮各1+1），累计1013/3031，剩余2018。QA10—QA29共990条历史记录/989唯一ID（T1188重复），本批与QA10—19和QA20—29分别实际去重，未碰撞。

四份原书Git blob SHA：01-topics-foundations.tex=dac4a92b05a1318c95e19ce826aa7d2445705fd1；02-topics-advanced.tex=23952fb7592fa49275285a29bf95bca8f5fd9be3；03-exams-historical.tex=714708dca3a9f709055af25f9eed268c17e2dc14；04-exams-current.tex=4901ebc6ff2201418b69d94587a04bcec46b7851。
实际结构计数：808+692+1273+258=3031题，归档解答同数；四份原书本轮未修改。

**认证边界：**学校原始PDF本批打开0页；24槽均保留来源needs-review。9槽跨来源精确同文候选、2槽明确原创训练；E0515依赖前题E0514，已核读其完整条件；E0003按现有量词A、C、D皆为非空Cauchy充分选项，原单选不唯一，须核原卷。结构扫描不是数学证明，未取得整书XeLaTeX成功构建凭证。

## 逐题完整原文、解析与独立复算

### T0010｜第1轮｜01-topics-foundations.tex 第10槽

```tex
\problem{HW05-02}{四种基本求导}{分别求导：$y_1=(ax+b)/(cx+d)$（$ad-bc\ne0$），$y_2=\sin x/x$，$y_3=\frac1{2a}\ln\left|\frac{a+x}{a-x}\right|$（$a\ne0$），以及 $y_4=\tan x-\frac13\tan^2x+\frac15\tan^3x$；只在各式定义域内部讨论。}
```

```tex
\solution 商法则直接给出
\[\boxed{\left(\frac{ax+b}{cx+d}\right)'=\frac{ad-bc}{(cx+d)^2}}\quad(cx+d\ne0),\qquad
\boxed{\left(\frac{\sin x}{x}\right)'=\frac{x\cos x-\sin x}{x^2}}\quad(x\ne0).\]
其余两小问依次为
\[\boxed{\left(\frac1{2a}\ln\left|\frac{a+x}{a-x}\right|\right)'=\frac1{a^2-x^2}}\quad(a\ne0,\ |x|\ne|a|),\]
\[\boxed{\left(\tan x-\frac13\tan^2 x+\frac15\tan^3 x\right)'=\sec^2x\left(1-\frac23\tan x+\frac35\tan^2x\right)}.\]
于是原题四个求导小问均已列明。
```

独立复算：商法则给(ad−bc)/(cx+d)^2与(xcosx−sinx)/x²；对数项先微分ln|a+x|−ln|a−x|，得(1/(a+x)+1/(a−x))/(2a)=1/(a²−x²)；tan项设u=tanx，导数sec²x(1−2u/3+3u²/5)。各自在题设定义域内部成立。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### E0003｜第1轮｜03-exams-historical.tex 第3槽

```tex
\begin{paperbox}{选择3：Cauchy判别法的一致量词}
设 $\{x_n\}$ 为实数列，$n,p$ 为任意自然数。
原卷四选项分别以
\[
\begin{array}{ll}
\mathrm A:&|x_{n+p}-x_n|<(n+p)/n^2,\\
\mathrm B:&|x_{n+p}-x_n|<(\ln p)/n^2,\\
\mathrm C:&|x_{n+p}-x_n|<1/\sqrt{n+p},\\
\mathrm D:&|x_{n+p}-x_n|<np/(n^2+p^2)
\end{array}
\]
作为对所有 $n,p$ 的限制；选能够\emph{非空地}
保证 $\{x_n\}$ 为Cauchy列的充分条件。
\end{paperbox}
```

```tex
\ans \textbf{按当前归档的量词与选项文字，A、C、D均为非空的Cauchy充分条件；原单选答案C不唯一。}

\textbf{A（倍增分段法）：}设任意整数 $m>n\ge1$。
取 $k\ge0$ 使 $2^k n\le m<2^{k+1}n$。
沿 $n,2n,\ldots,2^kn,m$ 作望远镜分段；
对每一个 $N=2^jn$，若下一点不超过 $2N$，
由A条件
\[
|x_{N+p}-x_N|<\frac{N+p}{N^2}\le\frac2N
\quad(1\le p\le N).
\]
若末端与前一点重合，略去该段。因此
\[
|x_m-x_n|
<\sum_{j=0}^{k}\frac{2}{2^jn}
<\frac4n.
\]
上界与 $m$ 无关，令 $n\to\infty$ 即得Cauchy性质。
例如 $x_n=1/n$ 满足A，说明此条件非空且
\emph{并不}强迫数列为常数。

\textbf{C：}对任意 $\varepsilon>0$，取
$N>\varepsilon^{-2}$，则 $n\ge N,p\ge1$ 时
\[
|x_{n+p}-x_n|<\frac1{\sqrt{n+p}}
\le\frac1{\sqrt N}<\varepsilon.
\]
事实上固定 $n$ 令 $p\to\infty$，还可推出
$x_{n+p}\to x_n$；极限唯一性说明C条件强迫常数列。

\textbf{D：}对任意固定 $n$，若对所有 $p\ge1$ 有
\[
|x_{n+p}-x_n|<\frac{np}{n^2+p^2},
\]
令 $p\to\infty$，右侧趋0，亦得
$x_{n+p}\to x_n$。比较不同固定 $n$ 的尾部极限，
知 $x_n$ 对所有 $n$ 相同，故D也强迫常数列。
常数列使C、D左侧均为0而右侧恒正，故均非空。

\textbf{B：}如原卷确写 $\ln p/n^2$，
$p=1$ 时右侧为0，严格不等式不能满足，
故B条件没有满足者。

综上，按当前TeX题面有效选项为
$\boxed{\mathrm A,\mathrm C,\mathrm D}$，
不是仅C。\textbf{来源待核：}若原始试卷确为单选且标答C，
应逐字复核A、C、D公式以及 $n,p$ 的量词，
不能凭第三方答案删掉有效选项。
```

独立复算：A倍增链n,2n,…,m逐段差≤2/(2^jn)，总差<4/n，故Cauchy且x_n=1/n是非恒定例。C由右端≤1/√n得Cauchy，固定n令p→∞还强迫常数；D固定n令p→∞，np/(n²+p²)→0，尾极限为x_n，故亦强迫常数；B取p=1有ln1=0，严格不等式不可能。有效非空选项A、C、D，原单选不唯一。

数学状态：independently_confirmed_archived_source_defect；保留：needs-review:school-original-PDF-not-reopened、needs-review:original-single-choice-nonunique。

### T0130｜第2轮｜01-topics-foundations.tex 第130槽

```tex
\begin{taskbox}{北大2017数学分析I·作业4·交错调和部分和的收敛证明（Q05）}
证明数列
\[a_n=\sum_{k=1}^n\frac{(-1)^{k-1}}k\]
收敛。
\end{taskbox}
```

```tex
\ans 令 $s_m=a_{2m}$。直接求差，
\[s_{m+1}-s_m=\frac1{2m+1}-\frac1{2m+2}>0,\]
故偶数部分和单调递增。又 $a_{2m}<a_{2m-1}\le1$，故 $s_m$ 有上界 $1$，于是收敛到某 $L$。奇数部分和满足 $a_{2m+1}=s_m+1/(2m+1)\to L$，所以奇偶子列趋同一极限，从而 $\{a_n\}$ 收敛。若还需求其值，可由幂级数 $\ln(1+x)=\sum_{k\ge1}(-1)^{k-1}x^k/k$ 在 $x\uparrow1$ 的 Abel 极限得到 $\boxed{L=\ln2}$。
```

独立复算：偶部分和s_m=a_{2m}满足s_{m+1}−s_m=1/(2m+1)−1/(2m+2)>0，且s_m≤1，故收敛。奇部分和a_{2m+1}=s_m+1/(2m+1)趋同一极限；另由Abel极限可求其值ln2。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### E0130｜第2轮｜03-exams-historical.tex 第130槽

```tex
\begin{paperbox}{填空 1}
设 $F(x)=\int_0^x\frac{\ln(1+xy)}{y}\,dy$，按 $y=0$ 处的连续延拓解释被积函数。求 $F'(x)$。
\end{paperbox}
```

```tex
\ans Leibniz 公式给出
\[F'(x)=\frac{\ln(1+x^2)}x+\int_0^x\frac{dy}{1+xy}
=\frac{2\ln(1+x^2)}x,\quad x\ne0.\]
在 $x=0$，由 $F(x)=x^2+o(x^2)$ 得 $F'(0)=0$，与上述公式的连续延拓一致。
```

独立复算：沿积分路径xy≥0，ln(1+xy)实值。Leibniz法则给F'(x)=ln(1+x²)/x+∫_0^x(1+xy)^{-1}dy=2ln(1+x²)/x(x≠0)；F(x)=x²+o(x²)，所以F'(0)=0。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate。

### T0258｜第3轮｜01-topics-foundations.tex 第258槽

```tex
\begin{taskbox}{原创复习综合题 · 幂指函数在右端点的极限 · PKUTHU-1482（非学校真题）}
对 $x>0$ 定义 $f(x)=x^x$。求 $f'(x)$、$\lim_{x\downarrow0}f(x)$，并判定可连续延拓的函数在0右导数是否有限。
\end{taskbox}
```

```tex
\ans 由 $f(x)=e^{x\log x}$ 得 $f'(x)=x^x(\log x+1)$。因 $x\log x\to0$，可定义 $f(0)=1$ 使其连续。右端差商利用指数均值公式：
\[\frac{x^x-1}{x}=\frac{e^{x\log x}-1}{x\log x}\,\log x\longrightarrow-\infty,\]
故延拓函数没有有限的右导数。
```

独立复算：x^x=e^{xlnx}，导数x^x(lnx+1)；xlnx→0故右极限1。补f(0)=1，右差商=[(e^{xlnx}−1)/(xlnx)]lnx→−∞，无有限右导数。此题明确原创。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:explicit-original-training。

### E0262｜第3轮｜03-exams-historical.tex 第262槽

```tex
\begin{paperbox}{填空 10}
设 $S^+$ 为半径 $R>0$ 的球面外侧，求
\[\iint_{S^+}x^3\,dy\wedge dz+y^3\,dz\wedge dx+z^3\,dx\wedge dy.\]
\end{paperbox}
```

```tex
\ans 场 $F=(x^3,y^3,z^3)$ 的散度为 $3(x^2+y^2+z^2)=3r^2$。由 Gauss 公式积分
\[\iiint_{r\le R}3r^2dV=3\cdot4\pi\int_0^Rr^4dr=\boxed{\frac{12\pi R^5}{5}}.\]
民间提示写 $4\pi R^5$，与散度积分直接计算不符。
```

独立复算：div(x³,y³,z³)=3(x²+y²+z²)=3r²，外法向球面通量=∫球3r²dV=12π∫_0^Rr⁴dr=12πR⁵/5；归档已指出民间提示4πR⁵不符。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate、needs-review:folk-hint-disagrees-with-correct-flux。

### T0378｜第4轮｜01-topics-foundations.tex 第378槽

```tex
\begin{taskbox}{清华2015微积分A(1)期中·参数曲线的二阶导数（Q04）}
设 $t>0$，曲线 $x=t+e^t,\ y=t-\ln t$，求 $d^2y/dx^2$。
\end{taskbox}
```

```tex
\ans 由 $dx/dt=1+e^t$、$dy/dt=(t-1)/t$，得 $dy/dx=(t-1)/[t(1+e^t)]$。对 $t$ 求导再除以 $1+e^t$，得到
\[\boxed{\frac{d^2y}{dx^2}=\frac{1+e^t(1+t-t^2)}{t^2(1+e^t)^3}}.\]
```

独立复算：x'=1+e^t>0，y'=1−1/t。dy/dx=(t−1)/[t(1+e^t)]；对t求导再除1+e^t，得[1+e^t(1+t−t²)]/[t²(1+e^t)³]。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate。

### E0384｜第4轮｜03-exams-historical.tex 第384槽

```tex
\begin{paperbox}{填空 1}
将定义在区间 $(0,\pi)$ 上的函数 $e^x$ 展成周期为 $2\pi$ 的正弦 Fourier 级数，记 $S(x)$ 为该级数的和函数，求 $S(0)$。
\end{paperbox}
```

```tex
\ans 奇延拓后的周期函数在原点左右极限为 $-1,1$。由 Fourier 级数在跳跃点取两侧极限平均值，得 $\boxed{S(0)=0}$。
```

独立复算：e^x在(0,π)的正弦展开相当于奇延拓的2π周期Fourier级数；0左右极限为−1、1，收敛值取平均0；每个正弦基函数在0也为0。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### T0503｜第5轮｜01-topics-foundations.tex 第503槽

```tex
\begin{taskbox}{清华2013级微积分A(1)期中·三角组合的首个非零 Taylor 阶（F01）}
当 $x\to0$，求 $3x-4\sin x+\sin x\cos x$ 的首个非零无穷小阶数。
\end{taskbox}
```

```tex
\ans 由
\[\sin x=x-\frac{x^3}{6}+\frac{x^5}{120}+O(x^7),\quad
\sin x\cos x=\frac12\sin2x=x-\frac{2x^3}{3}+\frac{2x^5}{15}+O(x^7),\]
得 $3x-4\sin x+\sin x\cos x=\frac1{10}x^5+O(x^7)$。故与 $x^5$ 同阶，$\boxed{p=5}$。
```

独立复算：sinx=x−x³/6+x⁵/120+O(x⁷)，sinxcosx=x−2x³/3+2x⁵/15+O(x⁷)。3x−4sinx+sinxcosx的1、3阶消去，5阶系数−4/120+2/15=1/10，首阶5。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### E0515｜第5轮｜03-exams-historical.tex 第515槽

```tex
\begin{paperbox}{计算 4（2）}
承接 Q04a 的函数，并取连续所需的 $a=0$。证明其在 $0$ 可导，求 $f'(0)$，并写出 $x\ne0$ 时的导数。
\end{paperbox}
```

```tex
\ans 利用二阶 Taylor 展开，
\[g(x)=1-x+\frac{g''(0)}2x^2+o(x^2),\qquad
e^{-x}=1-x+\frac12x^2+o(x^2),\]
故
\[f(x)=\frac{g''(0)-1}2x+o(x),\quad
\boxed{f'(0)=\frac{g''(0)-1}2}.\]
而 $x\ne0$ 时使用商法则，
\[\boxed{f'(x)=\frac{x[g'(x)+e^{-x}]-g(x)+e^{-x}}{x^2}}.\]
```

独立复算：实际核读前题E0514：g∈C²(R)，g(0)=1,g'(0)=−1，f=(g−e^{−x})/x，f(0)=a；连续取a=0。Taylor给g−e^{−x}=(g''(0)−1)x²/2+o(x²)，故f'(0)=(g''(0)−1)/2。x≠0时商法则得[x(g'+e^{−x})−g+e^{−x}]/x²。保留前题依赖。

数学状态：verified_with_required_previous_question_context；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate、needs-review:previous-question-E0514-context。

前题E0514的完整LaTeX题答亦已保存在本批JSON快照中。

### T0627｜第6轮｜01-topics-foundations.tex 第627槽

```tex
\problem{HW07-07}{线性一阶微分不等式的极限}{若 $f$ 在 $(a,+\infty)$ 可导且 $f(x)+f'(x)\to\ell\in\mathbb R\cup\{\pm\infty\}$，证明 $f(x)\to\ell$。}
```

```tex
\solution 记 $g=f+f'$，固定 $x_0>a$。乘积分因子 $e^x$ 积分得
\[f(x)=e^{-(x-x_0)}f(x_0)+\int_{x_0}^xe^{-(x-t)}g(t)\,dt.\]
若 $\ell$ 有限，写 $g=\ell+(g-\ell)$，常数项的贡献趋于 $\ell$，剩余卷积项将积分分成有界前段和任意小的尾段，得极限为 $0$。若 $\ell=+\infty$，任取 $K>0$，从充分大处有 $g(t)>2K$，由上式可得 $\liminf f(x)\ge2K$；故极限为正无穷。$\ell=-\infty$ 对 $-f$ 应用正无穷情形即可。
```

独立复算：令h=f+f'，积分因子得f(x)=e^{−(x−x0)}f(x0)+∫_{x0}^xe^{−(x−t)}h(t)dt。h→有限ℓ时将h−ℓ拆成指数衰减前段与小尾段，得f→ℓ；h→+∞时任给M尾部h≥2M，核质量趋1使liminf f≥2M；−∞对−f同理。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### E0645｜第6轮｜03-exams-historical.tex 第645槽

```tex
\begin{paperbox}{填空 12}
设 $y=e^x+\arctan x$，求其反函数的导数 $dx/dy$。
\end{paperbox}
```

```tex
\ans 因为 $dy/dx=e^x+1/(1+x^2)>0$，函数严格递增，故
\[\boxed{\frac{dx}{dy}=\frac1{e^x+1/(1+x^2)}
=\frac{x^2+1}{(x^2+1)e^x+1}}.\]
```

独立复算：y'=e^x+1/(1+x²)>0，函数在R严格增，反函数在值域上存在；反函数导数为1/[e^x+1/(1+x²)]=(1+x²)/[(1+x²)e^x+1]。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate。

### T0755｜第7轮｜01-topics-foundations.tex 第755槽

```tex
\begin{taskbox}{清华2016级微积分A(1)期末·Hardy 积分不等式的四倍常数（P02）}
设 $f$ 在 $[0,+\infty)$ 上连续，令 $g(x)=\int_0^xf(t)\,dt$。(1) 若 $A,B\in(0,+\infty)$，证明
\[\int_A^B\frac{g(x)^2}{x^2}dx=\frac{g(A)^2}{A}-\frac{g(B)^2}{B}+2\int_A^B\frac{f(x)g(x)}x\,dx.\]
(2) 若 $\int_0^\infty f(x)^2dx<\infty$，证明
\[\int_0^\infty\frac{g(x)^2}{x^2}dx\le4\int_0^\infty f(x)^2dx.\]
\end{taskbox}
```

```tex
\ans 因为 $g'=f$，且
\[\left(-\frac{g(x)^2}x\right)'=\frac{g(x)^2}{x^2}-2\frac{f(x)g(x)}x,\]
在 $[A,B]$ 积分便得 (1)。对 (2)，Cauchy--Schwarz 给出
\[\frac{g(A)^2}{A}=\frac1A\left(\int_0^Af(t)dt\right)^2\le\int_0^Af(t)^2dt\to0\quad(A\downarrow0).\]
固定 $B>0$，令 $I_B=\int_0^Bg(x)^2/x^2dx$、$J_B=\int_0^Bf(x)^2dx$。由 (1) 令 $A\downarrow0$ 并舍去非正端项 $-g(B)^2/B$，可得
\[I_B\le2\int_0^B\frac{|f(x)g(x)|}x\,dx
\le2\sqrt{I_BJ_B}.\]
故 $I_B\le4J_B\le4\int_0^\infty f^2$。最后令 $B\to\infty$，由非负积分的单调极限得到结论。
```

独立复算：g'=f，(−g²/x)'=g²/x²−2fg/x，积分得(1)。g(A)²/A≤∫_0^Af²→0。固定B，I_B=∫_0^Bg²/x²，J_B=∫_0^Bf²，(1)舍去−g(B)²/B并用Cauchy–Schwarz得I_B≤2√(I_BJ_B)，故I_B≤4J_B；B→∞由单调收敛得(2)。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate。

### E0771｜第7轮｜03-exams-historical.tex 第771槽

```tex
\begin{paperbox}{填空2：三角复合极限}
计算 $\displaystyle\lim_{x\to0}\frac{x^3}{\sin x-\sin(\sin x)}$。
\end{paperbox}
```

```tex
\ans Taylor公式
$\sin x=x-x^3/6+O(x^5)$，
$\sin(\sin x)=\sin x-(\sin x)^3/6+O(x^5)$，
所以分母 $=x^3/6+O(x^5)$。
原极限为 $\boxed6$。
```

独立复算：sin(sinx)=sinx−(sinx)³/6+O(x⁵)，所以sinx−sin(sinx)=x³/6+O(x⁵)，原比值趋6。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### T0878｜第8轮｜02-topics-advanced.tex 第70槽

```tex
\begin{taskbox}{北大高等数学 A(下)·交错三余数分母级数求和（PKU-2025-A2-FINAL-Q5）}
求 $\sum_{n=1}^\infty\frac{(-1)^n}{3n-1}$。
\end{taskbox}
```

```tex
\ans 令 $n=k+1$，用 $1/(3k+2)=\int_0^1t^{3k+1}dt$，且可由 Abel 极限定理交换极限，
\[\sum_{n=1}^\infty\frac{(-1)^n}{3n-1}=-\int_0^1\frac{t}{1+t^3}\,dt.\]
部分分式为
\[\frac t{1+t^3}=-\frac1{3(t+1)}+\frac{t+1}{3(t^2-t+1)}.\]
直接积分并代入端点，$\int_0^1t/(1+t^3)dt=\pi/(3\sqrt3)-\ln2/3$，故答案
\[\boxed{\frac{\ln2}{3}-\frac{\pi}{3\sqrt3}}.\]
```

独立复算：换n=k+1，和=−Σ_{k≥0}(−1)^k/(3k+2)=−∫_0^1t/(1+t³)dt（由Abel极限正当化）。分式t/(1+t³)=−1/[3(t+1)]+(t+1)/[3(t²−t+1)]；积分为π/(3√3)−ln2/3，故和为ln2/3−π/(3√3)。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate。

### E0898｜第8轮｜03-exams-historical.tex 第898槽

```tex
\begin{paperbox}{解答14（8分）：全微分与势函数}
已知
\[
(ax y^3-y^2\cos x)\,dx+
(1+by\sin x+3x^2y^2)\,dy
\]
是某二元函数 $f(x,y)$ 的全微分，
求 $a,b$ 和 $f(x,y)$。
\end{paperbox}
```

```tex
\ans 记两系数为 $P,Q$，
全微分的必要条件 $P_y=Q_x$ 给出
\[
3axy^2-2y\cos x=by\cos x+6xy^2.
\]
比较各系数得 $\boxed{a=2,\;b=-2}$。
于是
$P=2xy^3-y^2\cos x$，
对 $x$ 积分：
$f=x^2y^3-y^2\sin x+H(y)$。
再用 $f_y=Q$ 得 $H'(y)=1$，
故
\[
\boxed{f(x,y)=x^2y^3-y^2\sin x+y+C}.
\]
微分验证即可知这些值充分。
```

独立复算：全微分要求P_y=Q_x：3axy²−2ycosx=bycosx+6xy²，故a=2,b=−2。积分P得f=x²y³−y²sinx+H(y)，对y微分比较Q得H'=1，故f=x²y³−y²sinx+y+C；回代验证。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### T1004｜第9轮｜02-topics-advanced.tex 第196槽

```tex
\begin{taskbox}{北大高等数学 A·零混合偏导数的加性分离（PKU-2026-A1-EXAM-Q5a）}
在 $D=(0,\infty)\times\mathbb R$ 上，$u\in C^2(D)$ 且 $u_{xy}=0$。证明 $u(x,y)=A(x)+B(y)$，其中 $A,B$ 二阶连续可导。
\end{taskbox}
```

```tex
\ans 对固定 $x$，$\partial_yu_x(x,y)=0$，故 $u_x(x,y)$ 与 $y$ 无关。选固定 $x_0=1,y_0=0$，则 $u_x(x,y)=u_x(x,0)$。对 $x$ 从 $1$ 至任意正数积分，得到
\[u(x,y)=u(1,y)+u(x,0)-u(1,0).\]
取 $A(x)=u(x,0)-u(1,0)$、$B(y)=u(1,y)$，两者均为 $C^2$，结论成立。
```

独立复算：u_xy=0说明对固定x，u_x与y无关。固定(1,0)，对x积分得到u(x,y)−u(1,y)=u(x,0)−u(1,0)，取A(x)=u(x,0)−u(1,0)，B(y)=u(1,y)；两者C²。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### E1025｜第9轮｜03-exams-historical.tex 第1025槽

```tex
\begin{paperbox}{解答 6 · 积分方程诱导的微分方程}
设 $f:[0,\infty)\to\mathbb R$ 可导、$f(0)=1$，且
\[(1+x^2)f'(x)+(1+x^2)f(x)-2\int_0^xtf(t)dt=0.\]
求 $f'$ 并证明 $e^{-x}\le f(x)\le1$。
\end{paperbox}
```

```tex
\ans  原式在 $x=0$ 给 $f'(0)=-1$。设 $G(x)=(1+x^2)(f'(x)+f(x))-2\int_0^xtf(t)dt\equiv0$。为避免预先假定 $f''$ 存在，先从恒等式把 $f'$ 表为连续函数，得到 $f\in C^2$，再求导：
\[(1+x^2)f''+(1+x^2+2x)f'=0.\]
于是 $((1+x^2)e^xf')'=0$，用 $f'(0)=-1$ 得
\[\boxed{f'(x)=-\frac{e^{-x}}{1+x^2}},\qquad f(x)=1-\int_0^x\frac{e^{-t}}{1+t^2}dt.\]
对 $x\ge0$，$-e^{-x}\le f'(x)\le0$；从零积分便得 $\boxed{e^{-x}\le f(x)\le1}$。
```

独立复算：原式在x=0给f'(0)=−1。由积分恒等式先知f'连续，继而f∈C²；求导得(1+x²)f''+(1+x²+2x)f'=0，即[(1+x²)e^xf']'=0。故f'=−e^{−x}/(1+x²)，f=1−∫_0^xe^{−t}/(1+t²)dt，夹逼e^{−x}≤f≤1。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### T1131｜第10轮｜02-topics-advanced.tex 第323槽

```tex
\begin{taskbox}{清华2009级多元微积分期中·球面和平面交线上隐函数导数（F03）}
由 $x+y+z=0$、$x^2+y^2+z^2=1$ 局部定义 $y=y(x)$、$z=z(x)$，求 $dy/dx$（$y\ne z$）。
\end{taskbox}
```

```tex
\ans 对两式求导，得
\[1+y'+z'=0,\quad x+yy'+zz'=0.\]
用 $z'=-1-y'$ 消元，得到 $(y-z)y'=z-x$，所以 $\boxed{y'=(z-x)/(y-z)}$。
```

独立复算：两隐式关系微分得1+y'+z'=0及x+yy'+zz'=0。消去z'得(y−z)y'=z−x，因y≠z，故y'=(z−x)/(y−z)；该条件也保证局部可解。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate。

### E1160｜第10轮｜03-exams-historical.tex 第1160槽

```tex
\begin{paperbox}{解答 1 · 反常积分收敛}
讨论 $\displaystyle\int_0^\infty\frac{x^p\ln x}{(1+x^2)^2}\,dx$
对哪些实数 $p$ 收敛。
\end{paperbox}
```

```tex
\ans 当 $x\downarrow0$，其绝对值与 $x^p|\ln x|$ 同阶，
局部积分收敛当且仅当 $p>-1$；当 $x\to\infty$，
与 $x^{p-4}\ln x$ 同阶，尾积分收敛当且仅当 $p<3$。
两端不得相互抵消作为广义积分的定义。
故收敛（且绝对收敛）的充要条件是
$\boxed{-1<p<3}$；两边界均发散。
```

独立复算：x→0时绝对值同阶x^p|lnx|，可积当且仅当p>−1；x→∞时同阶x^{p−4}lnx，可积当且仅当p<3；端点p=−1、3均对数发散，故−1<p<3。两端必须分别收敛。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### T1257｜第11轮｜02-topics-advanced.tex 第449槽

```tex
\begin{taskbox}{清华2005级多元微积分期末·抛物面外向曲面积分（Q01）}
设 $S^+$ 是 $z=x^2+y^2$、$0\le z\le1$ 的抛物面部分，取上方有界体的外向方向。计算
\[\iint_{S^+}(x+z)\,dy\wedge dz+3z\,dx\wedge dy.\]
\end{taskbox}
```

```tex
\ans 外向矢量面积元 $(2x,2y,-1)\,dxdy$，投影为单位圆盘 $D$。于是
\[I=\iint_D(2x^2+2x(x^2+y^2)-3(x^2+y^2))dxdy.\]
中间项是奇函数积分为零，其余为 $-x^2-3y^2$。因 $\int_Dx^2dA=\int_Dy^2dA=\pi/4$，得 $\boxed{-\pi}$。
```

独立复算：抛物面z=x²+y²上方有界体的外法向面积元为(2x,2y,−1)dxdy。通量=∫单位圆盘[2x(x+x²+y²)−3(x²+y²)]dxdy；奇项2x(x²+y²)积分0，余−x²−3y²。二阶矩各π/4，故−π。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:cross-source-exact-text-duplicate。

### E1282｜第11轮｜04-exams-current.tex 第9槽

```tex
\begin{paperbox}{II04}
选择：若 $f(x)=\begin{cases}\frac{1-\cos\sqrt x}{ax},&x>0,\\x+b,&x\le0,\end{cases}$ 是连续函数（$a\ne0$），则（A）$ab=\frac12$；（B）$ab=-\frac12$；（C）$ab=0$；（D）$ab=2$。
\end{paperbox}
```

```tex
\ans 在零点右极限为 $\lim_{x\downarrow0}(1-\cos\sqrt x)/(ax)=1/(2a)$，左极限和函数值为 $b$。连续等价于 $b=1/(2a)$，故 $\boxed{ab=1/2}$，选 A。
```

独立复算：1−cos√x=x/2+O(x²)，x↓0右极限1/(2a)；x≤0支在0取b，连续需b=1/(2a)，a≠0，故ab=1/2，选A。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

### T1381｜第12轮｜02-topics-advanced.tex 第573槽

```tex
\begin{taskbox}{原创复习综合题 · 极坐标变换的 Jacobian · PKUTHU-1487（非学校真题）}
证明坐标变换 $x=r\cos\theta,\ y=r\sin\theta$ 的 Jacobian 行列式为 $r$，并说明 $r\ge0$ 时面积元表达式。
\end{taskbox}
```

```tex
\ans 求偏导矩阵
\[\frac{\partial(x,y)}{\partial(r,\theta)}=
\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix}.\]
行列式为 $r(\cos^2\theta+\sin^2\theta)=r$。当 $r\ge0$，面积元为 $dx\,dy=r\,dr\,d\theta$（适用于坐标一一覆盖且边界忽略重合的区域）。
```

独立复算：偏导矩阵[[cosθ,−r sinθ],[sinθ,r cosθ]]的行列式r(cos²θ+sin²θ)=r；r≥0且区域几乎处处一一覆盖时面积元rdrdθ。题面明确原创复习题。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened、needs-review:explicit-original-training。

### E1408｜第12轮｜04-exams-current.tex 第135槽

```tex
\begin{paperbox}{第四题 · 介值定理}
证明方程 $\sin x+x+1=0$ 在
$(-\pi/2,\pi/2)$ 内至少有一个根。
\end{paperbox}
```

```tex
\ans 令 $g(x)=\sin x+x+1$，
它在闭区间 $[-\pi/2,\pi/2]$ 连续，且
\[
g(-\pi/2)=-1-\pi/2+1=-\pi/2<0,
\qquad
g(\pi/2)=1+\pi/2+1>0.
\]
由介值定理，存在 $\xi\in(-\pi/2,\pi/2)$，
使 $g(\xi)=0$。事实上 $g'=1+\cos x>0$
在该开区间成立，所以根还唯一（原题仅要求存在）。
```

独立复算：g=sinx+x+1在[−π/2,π/2]连续，左端g=−π/2<0，右端g=2+π/2>0，介值定理给开区间零点；g'=1+cosx>0，故还唯一。

数学状态：independent_derivation_matches_archived_answer；保留：needs-review:school-original-PDF-not-reopened。

