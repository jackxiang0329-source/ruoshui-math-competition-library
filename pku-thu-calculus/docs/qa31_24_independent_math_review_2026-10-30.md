# QA31｜清华、北大微积分第三遍独立数学验算（2026-10-30）

本轮基于main提交 `908a6ca55b683b25c4c9997033c2af5b2e67c106` 的README、四份原书、QA10—QA30历史台账与逐题原生LaTeX，新增**24个历史未验唯一题槽**，专题12、试卷12，原12轮各1+1。历史1014条记录对应1013个唯一ID（T1188在QA16与QA24重复），本批ID与历史无交集。累计**1037/3031**，剩余**1994**。

**勘误：T0384** 旧解仅知 $\varphi$ 在 $a$ 点可导却对邻域任意 $x$ 使用链式法则，论证超出条件；结论 $f'(0)=2Ab$ 正确，已将原书改为点态一阶展开证明（包括 $b=0$）。**E0517** 原题从 $n=2$ 递推却缺少 $x_1$，只能在明确补正 $n\ge1$ 下得极限0。**E0648** 正则点可能为竖直切线。**T0880、T1006** 依赖前题，已实际核读T0879、T1005完整题答并在快照中归档，仍保留依赖标记。

本批9个跨来源精确同文候选、1个明确原创训练题槽T1383；学校原始试卷PDF本轮**未打开（0页）**，24题槽均保留来源或题目性质 `needs-review`。结构一致性扫描不是数学证明；整书XeLaTeX成功构建仍未验收。

源Git blob SHA（修订前 → 修订后）：
- `01-topics-foundations.tex`：`dac4a92b05a1318c95e19ce826aa7d2445705fd1` → `0da52b9560510b01f81976b51374838a85fe46de`
- `02-topics-advanced.tex`：`23952fb7592fa49275285a29bf95bca8f5fd9be3` → `23952fb7592fa49275285a29bf95bca8f5fd9be3`
- `03-exams-historical.tex`：`714708dca3a9f709055af25f9eed268c17e2dc14` → `714708dca3a9f709055af25f9eed268c17e2dc14`
- `04-exams-current.tex`：`4901ebc6ff2201418b69d94587a04bcec46b7851` → `4901ebc6ff2201418b69d94587a04bcec46b7851`

四份原书实际核读并检查结构：题目/解答分别为808/808、692/692、1273/1273、258/258，合计3031组。每题完整题面、归档解答及T0384勘误前后快照在 `meta/qa31_24_full_question_answer_snapshot_2026-10-30.json`；下列每条均为本轮独立推导，机器台账在 `meta/qa31_24_strict_math_checks_2026-10-30.json`。

## 24题逐项独立验算

### T0011｜第1轮｜01-topics-foundations.tex 第11槽

令 $F(x)=\sin x+\cos x-1-x+x^2$。$F(0)=F'(0)=0$，$F''=2-\sin x-\cos x\ge2-\sqrt2>0$，故 $x>0$ 时 $F>0$。另设 $G(x)=(1+x)\ln(1+x)-\arctan x$，则 $G(0)=0$ 且 $G'=\ln(1+x)+1-(1+x^2)^{-1}\ge0$（$x\ge0$）；两不等式成立。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### E0006｜第1轮｜03-exams-historical.tex 第6槽

令 $u=(x-1)^2\ge0$。原幂级数半径为2，$u=2$ 为发散的正端点，$u>2$ 亦发散；$0\le u<2$ 收敛，不能用原左端点 $u=-2$ 的收敛性。故实收敛区间恰为 $(1-\sqrt2,1+\sqrt2)$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### T0131｜第2轮｜01-topics-foundations.tex 第131槽

$T_\pm(t)=\sqrt{7\pm t}$ 均把 $[0,4]$ 映入自身，且 Lipschitz 常数至多 $1/(2\sqrt3)<1/3$。相邻根式前 $n-1$ 层相同，$|a_{n+1}-a_n|\le4\cdot3^{-(n-1)}$，从而为Cauchy列。由 $a_{n+2}=T_-(T_+(a_n))$ 得 $L=\sqrt{7-\sqrt{7+L}}$；平方整理 $(L-2)(L+3)(L^2-L-7)=0$，$L\in[0,\sqrt7]$ 唯一合格根为2，代回成立。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### E0131｜第2轮｜03-exams-historical.tex 第131槽

积分域为 $y^2\le x\le y+2$，交点 $(-1,1)$、$(2,4)$（按 $(y,x)$ 记）。固定 $x$ 时 $-\sqrt x\le y\le\sqrt x$ 且 $y\ge x-2$；$0\le x\le1$ 下界为 $-\sqrt x$，$1\le x\le4$ 下界为 $x-2$。故交换次序得到两段积分，与归档一致。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T1261。

### T0259｜第3轮｜01-topics-foundations.tex 第259槽

$t\to1$ 时两个根式增量分别为 $\frac12(t-1)+o(t-1)$、$\frac13(t-1)+o(t-1)$，比值为 $3/2$。$x\to\infty$ 时分子 $\sqrt{x+\sqrt x}=O(\sqrt x)$、分母 $\ge x$，故第二极限为0。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### E0263｜第3轮｜03-exams-historical.tex 第263槽

$P_y=6xy^2=Q_x$，且定义域为单连通的 $\mathbb R^2$。由 $\Phi_x=P$ 得 $\Phi=x^3+x^2y^3+C(y)$；比较 $\Phi_y=3x^2y^2+C'(y)=Q$，得 $C'(y)=-6y^5$。因此通积分 $x^3+x^2y^3-y^6=C$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T1301。

### T0384｜第4轮｜01-topics-foundations.tex 第384槽

原解从仅知 $\varphi$ 在 $a$ 可导擅自写邻域任意点的链式法则，缺少前提。由 $\varphi(a+t)=\varphi(a)+At+o(|t|)$，固定 $b\ne0$ 时 $f(h)=2Abh+o(|h|)$，故 $f'(0)=2Ab$；$b=0$ 时 $f\equiv0$ 亦成立。答案未变，旧证明已在原书改为只用点态可导性的一阶展开，并注明勘误。

**数学状态：**`corrected_unjustified_neighborhood_chain_rule`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0644。

### E0389｜第4轮｜03-exams-historical.tex 第389槽

微分得 $1+y'+z'=0$、$x/a^2+yy'/b^2+zz'/c^2=0$。消去 $z'=-1-y'$ 后 $(y/b^2-z/c^2)y'=z/c^2-x/a^2$。题设 $abc\ne0$ 且 $c^2y\ne b^2z$ 保证分母非零，得到归档公式。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### T0505｜第5轮｜01-topics-foundations.tex 第505槽

令 $u=x+\sqrt\pi$，有 $x^2+2\sqrt\pi x=u^2-\pi$，故 $f=-\sin(u^2)=\sum_{k\ge0}(-1)^{k+1}u^{4k+2}/(2k+1)!$。比较 Taylor 系数，$n=4k+2$ 时导数为 $(-1)^{k+1}(4k+2)!/(2k+1)!$，其余非负整数 $n$ 时为0。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0512。

### E0517｜第5轮｜03-exams-historical.tex 第517槽

原印刷只规定 $x_0>0$ 却从 $n=2$ 开始递推，$x_1$ 未定义，不能认证原题无条件成立。仅对归档明确声明的编辑补正 $x_n=\ln(1+x_{n-1})$（$n\ge1$）：$0<\ln(1+t)<t$（$t>0$），数列正且递减，极限 $L\ge0$ 满足 $L=\ln(1+L)$，所以 $L=0$。原卷仍需核对。

**数学状态：**`conditional_original_recursion_index_missing`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:original-recursion-index-missing-x1`。

### T0628｜第6轮｜01-topics-foundations.tex 第628槽

记 $L=b-a>0,D=|f(b)-f(a)|$。若 $D=0$ 则平凡。若所有内点 $|f''|<K=4D/L^2$，由 $f'(a)=f'(b)=0$ 及对 $f'$ 用中值定理，有 $|f'(x)|<K\min(x-a,b-x)$。积分得 $D\le\int_a^b|f'|<K L^2/4=D$，矛盾，故存在所求点。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### E0648｜第6轮｜03-exams-historical.tex 第648槽

参数导数 $x'(t)=e^t+2t$、$y'(t)=e^t(\sin t+\cos t)$，故仅在 $x'(t)\ne0$ 时 $dy/dx=y'/x'$。$e^t+2t$ 严格递增，在 $(-1/2,0)$ 唯一零点 $t_0$，但 $y'(t_0)>0$；该点曲线正则却为竖直切线，$dy/dx$ 不存在。归档已注明这一条件，保留标记。

**数学状态：**`conditional_vertical_tangent_domain`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`、`needs-review:regular-point-can-have-vertical-tangent`。同文候选：T0388。

### T0756｜第7轮｜01-topics-foundations.tex 第756槽

令 $I(b)=\int_0^\infty[\arctan(bx)-\arctan(ax)]\,dx/x$。对任意紧参数区间 $b\ge b_0>0$，被积函数对 $b$ 的导数为 $(1+b^2x^2)^{-1}$，受可积函数 $(1+b_0^2x^2)^{-1}$ 控制，故 $I'(b)=\pi/(2b)$。$I(a)=0$，于是 $I(b)=\frac\pi2\ln(b/a)$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0250。

### E0773｜第7轮｜03-exams-historical.tex 第773槽

$\ln(1+1/x)=x^{-1}-\frac12x^{-2}+\frac13x^{-3}+O(x^{-4})$。对正底数取对数后为 $x[1-x\ln(1+1/x)]=\frac12-\frac1{3x}+O(x^{-2})\to\frac12$，故极限 $\sqrt e$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### T0880｜第8轮｜02-topics-advanced.tex 第72槽

实际核读前题T0879：$f$ 为 $2\pi$ 周期奇函数，在 $[0,\pi]$ 上 $f=x(\pi-x)$，$b_n=4(1-(-1)^n)/(\pi n^3)$。Parseval：$\int_{-\pi}^\pi f^2=\pi\sum b_n^2=(64/\pi)\sum_{\mathrm{odd}}n^{-6}$；直接积分左边 $2\int_0^\pi x^2(\pi-x)^2dx=\pi^5/15$，得奇数和 $\pi^6/960$。再除以 $1-2^{-6}=63/64$，得到 $\sum_{n\ge1}n^{-6}=\pi^6/945$。前题完整题答已附快照。

**数学状态：**`independent_derivation_with_previous_problem_context`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`、`needs-review:previous-problem-context-dependent`。同文候选：E1506。

### E0899｜第8轮｜03-exams-historical.tex 第899槽

取 $u=(x+y)/\sqrt2,v=(x-y)/\sqrt2$，则 $f=\sqrt2\,u e^{-u^2-v^2}$。正值最大时 $v=0$，对 $u>0$ 求导 $e^{-u^2}(1-2u^2)$，在 $u=1/\sqrt2$ 达到 $e^{-1/2}$，对应 $(x,y)=(1/2,1/2)$；奇对称给最小值 $-e^{-1/2}$，对应 $(-1/2,-1/2)$。函数连续，值域为两极值间闭区间。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### T1006｜第9轮｜02-topics-advanced.tex 第198槽

实际核读前题T1005：由 $u>0$ 和 $uu_{xy}=u_xu_y$，$(\ln u)_{xy}=(uu_{xy}-u_xu_y)/u^2=0$。矩形域上 $v=\ln u$ 满足 $v(x,y)=v(x,0)+v(1,y)-v(1,0)$。代入边界得 $v=\ln x-(x^2+y^2)/2$，所以 $u=xe^{-(x^2+y^2)/2}$（$x>0$）；前题完整题答已附快照。

**数学状态：**`independent_derivation_with_previous_problem_context`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:previous-problem-context-dependent`。

### E1026｜第9轮｜03-exams-historical.tex 第1026槽

$a_n=n^x/\prod_{k=1}^n(1+x/k)$。对 $0<x<1$，对数严格凹性给 $\ln(1+x/k)>x\ln(1+1/k)$，所以分母 $>(n+1)^x>n^x$，得 $0<a_n<1$。又 $\ln(a_{n+1}/a_n)=x\ln(1+1/n)-\ln(1+x/(n+1))$；其关于 $x$ 的导数 $\ln(1+1/n)-1/(n+1+x)>0$，在 $x=0$ 为0，故 $a_{n+1}>a_n$，单调有界即收敛。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### T1127｜第10轮｜02-topics-advanced.tex 第319槽

由 $(x+y)^2\le2(x^2+y^2)=4z^2$ 及 $x+y=5-3z$ 得 $|5-3z|\le2|z|$，解为 $1\le z\le5$。$z=1$ 时 $x+y=2,x^2+y^2=2$，故 $x=y=1$；$z=5$ 时 $x+y=-10,x^2+y^2=50$，故 $x=y=-5$。距 $xOy$ 平面为 $z$，最近与最远点分别为 $(1,1,1)$、$(-5,-5,5)$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0249。

### E1159｜第10轮｜03-exams-historical.tex 第1159槽

$\sin x/x=1-x^2/6+O(x^4)$，故 $(\sin x/x)^{1/3}=1-x^2/18+O(x^4)$；$e^{-x^2/3}=1-x^2/3+O(x^4)$。差为 $(5/18)x^2+O(x^4)$，故无穷小阶为2。第三方异文仍须核源。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### T1258｜第11轮｜02-topics-advanced.tex 第450槽

原被积场在圆盘中心奇异，不能直接对原场在整个圆盘用Stokes。沿单位球与平面交线 $L$ 分母恒为1，因此环流等于光滑替代场 $\widetilde A=(y+1,z+2,x+3)$ 的环流。其旋度 $(-1,-1,-1)$，从 $+z$ 看逆时针对应单位法向量 $(1,1,1)/\sqrt3$，圆盘面积 $\pi$，故环流 $-\pi\sqrt3$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0060。

### E1283｜第11轮｜04-exams-current.tex 第10槽

对 $f=(1+x)^{-1}$ 归纳，$f^{(n)}=(-1)^n n!(1+x)^{-n-1}$，再求导得到 $f^{(n+1)}=(-1)^{n+1}(n+1)!(1+x)^{-n-2}$；$n=0$ 为基例。定义域 $x\ne-1$，选A。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。

### T1383｜第12轮｜02-topics-advanced.tex 第575槽

极坐标雅可比为 $r$，故 $I=\int_0^{2\pi}d\theta\int_0^R e^{-\lambda r^2}r\,dr=(\pi/\lambda)(1-e^{-\lambda R^2})$。$\lambda,R>0$；题面明确“非学校真题”的原创训练。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`、`needs-review:explicit-original-training`。

### E1409｜第12轮｜04-exams-current.tex 第136槽

任取 $x_0\in[a,b]$，令 $m=|f(x_0)|>0$。连续性使相对邻域内 $|f(x)-f(x_0)|<\min(m/2,\varepsilon m^2/2)$，从而 $|f(x)|>m/2$ 且 $|1/f(x)-1/f(x_0)|<\varepsilon$。两端点采用区间相对邻域，故全闭区间连续。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened`。


## 复核边界与后续

原学校试卷PDF未重新打开，不能把本轮数学验算视为来源认证；9个同文候选只是精确文本重复，不等于语义去重结论。T0384原TeX勘误已保留原错误与更正理由。结构守卫脚本供仓库实际执行，不能替代逐题数学证明；需单独检查GitHub Actions日志才能确认整书PDF编译。