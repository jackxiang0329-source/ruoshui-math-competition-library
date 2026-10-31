# QA32｜清华、北大微积分第三遍独立数学验算（2026-10-30）

基于 main 提交 `e7c1c6ce0f953a6f7df6788421c375e6e1ca77dd`，实际读取 README、四份原书、QA10—QA31 历史台账。历史1038条第三遍复核记录对应1037个唯一题槽，重复为 T1188（QA16、QA24）；本批24个ID在历史去重位图中均未出现。新增专题12、试卷12，原12轮各1+1。累计 **1061/3031**，剩余 **1970**。

原学校PDF本轮打开 **0页**；本批24题保留来源或题目性质的 needs-review，跨来源精确同文候选 **17** 槽。T0777属第三方样卷镜像，E1099明确标“样题”；E0623、T1105公式均须限定非退化正则点。第三遍数学复算与原始来源认证、语义去重、PDF编译验收分别统计。

四份原书的实际题框/解答数量与源 Git blob SHA：

- `01-topics-foundations.tex`：808/808；`0da52b9560510b01f81976b51374838a85fe46de`
- `02-topics-advanced.tex`：692/692；`23952fb7592fa49275285a29bf95bca8f5fd9be3`
- `03-exams-historical.tex`：1273/1273；`714708dca3a9f709055af25f9eed268c17e2dc14`
- `04-exams-current.tex`：258/258；`4901ebc6ff2201418b69d94587a04bcec46b7851`

本批无原书TeX勘误；结构计数、原文题答配对、历史ID去重、源Git blob SHA、12轮分配已执行；结构检查不等于数学证明。完整原题/归档解答在 `meta/qa32_24_full_question_answer_snapshot_2026-10-30.json`，JSON逐题台账在 `meta/qa32_24_strict_math_checks_2026-10-30.json`。

## 24题独立推导

### T0118｜第1轮｜01-topics-foundations.tex 第118槽

偶数子列 $x_{2k}=1/(2k)+1/2\to1/2$，奇数子列 $x_{2k+1}=1/(2k+1)-1/2\to-1/2$；两子列穷尽全部正整数项，故所有子列极限的最大者为 $1/2$，即 $\limsup x_n=1/2$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0342。

### E0048｜第1轮｜03-exams-historical.tex 第48槽

按方向 $A\to B$ 参数化 $x=1-t,y=t$（$0\le t\le1$），有 $dx=-dt,dy=dt$。代入 $P=2-3t,Q=1-3t$ 得 $P\,dx+Q\,dy=(-1)\,dt$，积分为 $-1$；若反向则符号相反，方向已核。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T1248。

### T0241｜第2轮｜01-topics-foundations.tex 第241槽

设 $r=\sqrt{x^2+y^2}$，当 $0<r<1$，$|y\ln(x^2+y^2)|\le 2r|\ln r|$，而 $r|\ln r|\to0$。故函数极限为0，与规定 $f(0,0)=0$ 相等，原点连续；对数仅在 $r>0$ 的部分使用。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0520。

### E0154｜第2轮｜03-exams-historical.tex 第154槽

令 $h=-x$，则 $[f(1)-f(1-x)]/x=[f(1+h)-f(1)]/h$。由于 $f$ 在1附近可导，极限就是 $f'(1)=-1$，切线斜率为 $-1$，无需知道 $f(1)$ 的具体值。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T0331。

### T0365｜第3轮｜01-topics-foundations.tex 第365槽

由 $a>0,x>0,b>0$，可写 $f(x)=\exp((\ln a)x^b)$。微分得 $f'(x)=a^{x^b}(\ln a)b x^{b-1}$；$a=1$ 时导数为0，与公式相容。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0506。

### E0368｜第3轮｜03-exams-historical.tex 第368槽

在 $[0,\pi]$，$\sin x\ge0$ 且 $\sin x-\sin^3x=\sin x\cos^2x$，故根号为 $\sqrt{\sin x}|\cos x|$。按 $\pi/2$ 分段并作 $u=\sin x$，积分为 $2\int_0^1\sqrt u\,du=4/3$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T0703、T0738、E1240。

### T0404｜第4轮｜01-topics-foundations.tex 第404槽

在有向积分 $\int_0^x f(x-t)\,dt$ 中置 $u=x-t$，即使 $x<0$ 也有 $g(x)=\int_0^x f(u)\,du$。连续性保证微积分基本定理适用，故 $g'(x)=f(x)$，并未假设 $f$ 可导。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0567。

### E0461｜第4轮｜03-exams-historical.tex 第461槽

取 $F=x^2+y^2+z^2-9$、$G=z-xy$，在 $(1,2,2)$ 有 $F=G=0$，$\nabla F=(2,4,4)$、$\nabla G=(-2,-1,1)$，叉积 $(8,-10,6)\ne0$。交线正则，切线是两切平面的交：$x+2y+2z=9$、$2x+y-z=2$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T1177。

### T0517｜第5轮｜01-topics-foundations.tex 第517槽

当 $t\to0$，$e^{t^2}=1+t^2+O(t^4)$；带符号积分 $\int_0^x e^{t^2}dt=x+x^3/3+O(x^5)$。分子为 $-x^3/3+O(x^5)$，分母 $x^2\sin x=x^3+O(x^5)$，两侧极限均为 $-1/3$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0568。

### E0623｜第5轮｜03-exams-historical.tex 第623槽

$y'(x)=\sin x+x\cos x$。仅在 $\sin x+x\cos x\ne0$ 的局部可逆点，反函数定理给 $dx/dy=1/(\sin x+x\cos x)$；若导数为零，不能直接使用此公式，保留条件。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`、`needs-review:regularity-condition-required`。同文候选：T0375。

### T0745｜第6轮｜01-topics-foundations.tex 第745槽

由 $F'=f$ 于 $[0,1]$，置 $u=x/2$ 得 $\int_0^2f(x/2)dx=2\int_0^1f(u)du=2(F(1)-F(0))=2(3-0)=6$；积分仅取原函数给定的定义区间。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0571。

### E0711｜第6轮｜03-exams-historical.tex 第711槽

$x^6|x|$ 在 $x\ge0$ 为 $x^7$、在 $x<0$ 为 $-x^7$。零点处0至6阶导数均存在且为0；六阶导数左右为 $\pm7!x$，第七阶导数在0的左右差商为 $\pm7!$，不相等，故最高阶为6。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T0395。

### T0777｜第7轮｜01-topics-foundations.tex 第777槽

在 $[-\pi/4,\pi/4]$，$\cos x\ne0$。$x^3\sec^2x$ 是奇函数，积分为0；其余 $\int\sec^2x\,dx=\tan x$，端点差 $1-(-1)=2$。第三方样卷来源不作正式原卷认证。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:third-party-mirror-not-official-original`。

### E0871｜第7轮｜03-exams-historical.tex 第871槽

在 $x=1$ 代入原恒等式得 $f(1)=-1$。对 $x$ 近1且非零，由恒等式解出 $f(x)=[2\int_1^x f(t)dt-x^2]/x$；连续 $f$ 保证右侧可导。微分原式得 $2f=f+xf'+2x$，故 $f'(1)=f(1)-2=-3$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`。

### T0917｜第8轮｜02-topics-advanced.tex 第109槽

对非零 $x$，级数项绝对值 $u_n=(n+1)|x|^{2n+1}/2^{n+1}$，比值 $u_{n+1}/u_n=((n+2)/(n+1))|x|^2/2\to|x|^2/2$。故 $|x|<\sqrt2$ 绝对收敛，$|x|>\sqrt2$ 发散；$|x|=\sqrt2$ 时通项不趋0，半径为 $\sqrt2$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0096。

### E1010｜第8轮｜03-exams-historical.tex 第1010槽

当 $|x|\to\infty$，$u=(x^2+1)^{-1}\to0$，$\sin u=u+O(u^3)$，所以 $x^2\sin u=x^2/(x^2+1)+O(x^{-4})\to1$。因此 $y-(x+1)\to0$，斜渐近线 $y=x+1$，正负无穷远均成立。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`。

### T1105｜第9轮｜02-topics-advanced.tex 第297槽

令 $F(x,y,z)=x^2y+y^2z+z^2x-3$。有 $F_x=2xy+z^2$、$F_z=y^2+2zx$。仅在 $F_z\ne0$ 的正则点可用隐函数定理并得到 $z_x=-(2xy+z^2)/(y^2+2zx)$；在退化点不能无条件断言。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`、`needs-review:regularity-condition-required`。同文候选：E0118。

### E1099｜第9轮｜03-exams-historical.tex 第1099槽

参数 $t=0$ 对应点 $(x,y)=(0,1)$，导数 $(x',y')=(2t+\cos t,1-\sin t)$ 在0为 $(1,1)\ne(0,0)$。故切线斜率1，方程 $y-1=x$。题面标注“样题”，不作为正式校方试卷认证。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:sample-question-not-official-exam`。

### T1164｜第10轮｜02-topics-advanced.tex 第356槽

$g(0,0)=0$，且 $\sqrt{x^2+y^4}\le\sqrt{x^2}+\sqrt{y^4}=|x|+y^2\to0$，故二元极限等于函数值，原点连续；函数在全实平面有定义。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0402。

### E1263｜第10轮｜03-exams-historical.tex 第1263槽

对 $a,b>0$、$x>0$，$a^{x^b}=\exp((\ln a)x^b)$，故 $f'(x)=b x^{b-1}(\ln a)a^{x^b}$。若 $a=1$，公式为0，符合常函数情形。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`。

### T1298｜第11轮｜02-topics-advanced.tex 第490槽

线段由 $(-1,0)$ 至 $(0,1)$，取 $x=-1+t,y=t$，$0\le t\le1$；$dx/dt=dy/dt=1$，所以 $ds=\sqrt{1^2+1^2}\,dt=\sqrt2\,dt$。于是 $\int_L(x+3y)ds=\sqrt2\int_0^1(-1+4t)dt=\sqrt2$，方向不影响第一类线积分。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：E0260。

### E1376｜第11轮｜04-exams-current.tex 第103槽

分子分母同除 $3^n$，得到 $[1+(2/3)^n]/[1+n^2/3^n]$。$(2/3)^n\to0$；由比值 $((n+1)^2/3^{n+1})/(n^2/3^n)\to1/3<1$ 知 $n^2/3^n\to0$，故极限1。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`、`needs-review:cross-source-exact-text-duplicate`。同文候选：T0085。

### T1420｜第12轮｜02-topics-advanced.tex 第612槽

在不穿越0的区间设 $p=y'$，方程化为 $p'+3p/x=0$。积分因子 $|x|^3$ 或直接分离变量得 $p=Cx^{-3}$，再积分 $y=C_1x^{-2}+C_2$；两独立解在每个 $x>0$ 或 $x<0$ 区间构成通解。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`。

### E1462｜第12轮｜04-exams-current.tex 第189槽

$F=x^2+3xy+y^2+1$ 在 $M(2,-1)$ 为 $4-6+1+1=0$，$\nabla F=(2x+3y,3x+2y)|_M=(1,4)\ne0$。法线沿梯度，故 $y+1=4(x-2)$，即 $y=4x-9$。

**数学状态：**`independent_derivation_matches_archived_answer`。**待复核：**`needs-review:school-original-PDF-not-reopened-in-QA32`。

## 验收边界

本批学校原始PDF未新打开，来源真实性未新增认证；精确文本重复尚未进行语义级去重。整书XeLaTeX/PDF是否成功必须以本提交对应GitHub Actions真实运行结果为准；本报告不声称已编译成功。QA32 Python守卫脚本提交后仍需在仓库环境执行，不能把脚本存在等同于执行成功。
