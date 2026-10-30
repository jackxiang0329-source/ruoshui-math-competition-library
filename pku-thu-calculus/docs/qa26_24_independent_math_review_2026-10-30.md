# QA26｜24个新题槽第三遍独立数学验算（2026-10-30）

基线 `f26caf36327cd3093447c899bc4600a1afba4fb9`。QA10—QA25历史894条记录、893个唯一题槽（T1188在QA16/QA24重复），本轮24个新ID无历史交集；专题12、试卷12，12轮各1+1。累计 **917/3031**，剩余 **2114**。四份源TeX结构为808+692+1273+258=3031题答对；已核对Git blob SHA。学校原始PDF本轮重开0页，整书XeLaTeX/PDF编译尚未验收。

逐题完整原生LaTeX题面和归档解答保存于 [`meta/qa26_24_full_question_answer_snapshot_2026-10-30.json`](../meta/qa26_24_full_question_answer_snapshot_2026-10-30.json)，独立复算和审查状态的JSON台账为 [`meta/qa26_24_strict_math_checks_2026-10-30.json`](../meta/qa26_24_strict_math_checks_2026-10-30.json)。下列独立推导基于逐题原文阅读；结构校验不替代数学证明。

## T0007（第1轮，01-topics-foundations.tex）

**复算结论**：\(F(x)=\sqrt{|x|},\quad G(x)=\operatorname{sgn}(x)\sqrt{|x|}\ (-1<x<1),\ G(2k+1)=0.\)

**独立推导记录**：偶延拓必须取F(x)=sqrt(|x|)。奇延拓在(-1,1)由G(x)=sgn(x)sqrt(|x|)决定。2-周期性要求G(1)=G(-1)，奇性又要求G(-1)=-G(1)，故奇整数值必为0；按2平移得到全实轴上的奇函数，原区间[0,1)的值不变。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## E0001（第1轮，03-exams-historical.tex）

**复算结论**：\(\sum(-1)^n(a_n-1/n)\) 条件收敛（B）。

**独立推导记录**：记A_n=(-1)^na_n，B_n=(-1)^n/n。由于a_n>0且sum a_n有限，sum A_n绝对收敛；sum B_n交错收敛但不绝对收敛，故sum(A_n-B_n)收敛。若其绝对收敛，则sum |B_n|≤sum|A_n-B_n|+sum|A_n|有限，与调和级数发散矛盾，故B条件收敛。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## T0126（第2轮，01-topics-foundations.tex）

**复算结论**：\(\lim_{n\to\infty}\sum_{k=n}^{2n}1/k=\int_1^2dt/t=\ln2.\)

**独立推导记录**：令S_n=sum_{k=n}^{2n}1/k=(1/n)sum_{k=n}^{2n}(k/n)^(-1)。删去首项1/n后为[1,2]上1/t的右端点黎曼和，故S_n→int_1^2dt/t=ln2。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0037（E0211）。

## E0129（第2轮，03-exams-historical.tex）

**复算结论**：\(\nabla f(0)=0,\quad f(h)-f(0)=o(\|h\|).\)

**独立推导记录**：对任意单位向量v，h_v(r)=f(rv)满足h_v'(r)=(rv·grad f(rv))/r>0(r>0)。连续延拓到r=0给f(rv)>f(0)，原点是唯一严格全局极小点。f在原点可微，极小点满足grad f(0)=0，于是f(h)-f(0)=o(||h||)，所求极限0。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0474（T1113）。

## T0255（第3轮，01-topics-foundations.tex）

**复算结论**：\(x_{n_k},y_{n_k}\to x_*\Rightarrow|f(x_{n_k})-f(y_{n_k})|\to0.\)

**独立推导记录**：若不一致连续，则存在epsilon>0及x_n,y_n∈[a,b]使|x_n-y_n|<1/n但|f(x_n)-f(y_n)|≥epsilon。紧性取x_nk→x*，则y_nk→x*；连续性使函数值差→0，矛盾。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；source-class:original-training-not-official-exam。

## E0261（第3轮，03-exams-historical.tex）

**复算结论**：\(dS=\sqrt2\,dA,\quad A=\sqrt2\pi.\)

**独立推导记录**：圆锥是z=r(x,y)图像，除顶点外r_x=x/r、r_y=y/r，面积元sqrt(1+r_x²+r_y²)dA=sqrt2 dA。投影x²+y²≤2x即(x-1)²+y²≤1，面积π；顶点为零测集，故面积sqrt2π。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0618（T1299）。

## T0377（第4轮，01-topics-foundations.tex）

**复算结论**：\(g'(x)=\frac{xf'(x)-f(x)}{x^2}\to\frac12f''(0)=g'(0).\)

**独立推导记录**：承接Q02a的f∈C²、f(0)=0、g(x)=f(x)/x(x≠0)、g(0)=f'(0)。Taylor给f(x)=f'(0)x+f''(0)x²/2+o(x²)，f'(x)=f'(0)+f''(0)x+o(x)。故g'(x)=(xf'(x)-f(x))/x²→f''(0)/2=g'(0)。单独本题未重述前题条件，保留上下文依赖。

**状态**：independent_derivation_matches_with_context_or_regular_branch；needs-review:original-school-PDF-not-reopened；needs-review:depends-on-Q02a-context。

## E0385（第4轮，03-exams-historical.tex）

**复算结论**：\(\lim \frac{x^2}{x+y}\ln(1-1/x)=-1,\quad L=e^{-1}.\)

**独立推导记录**：x→+∞、y→0时x+y>0，底数1-1/x>0。取对数得[x/(x+y)]·[x ln(1-1/x)]→1·(-1)=-1，故原极限exp(-1)。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0082（T0240）。

## T0502（第5轮，01-topics-foundations.tex）

**复算结论**：\(\sqrt[3]{\cos x}-e^{-x^2/6}=-x^4/36+O(x^6),\quad\sin(x^2)-\ln(1+x^2)=x^4/2+O(x^6),\quad L=-1/18.\)

**独立推导记录**：ln cos x=-x²/2-x⁴/12+O(x⁶)，所以(cos x)^(1/3)=exp(-x²/6-x⁴/36+O(x⁶))=1-x²/6-x⁴/72+O(x⁶)。exp(-x²/6)=1-x²/6+x⁴/72+O(x⁶)，分子=-x⁴/36+O(x⁶)。sin(x²)-ln(1+x²)=x⁴/2+O(x⁶)，商→-1/18。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0199（E0446）。

## E0513（第5轮，03-exams-historical.tex）

**复算结论**：\(D=(-\infty,0]\cup(1,\infty),\quad f''=\frac{3f}{4x^2(x-1)^2}>0,\quad f(3/2)=3\sqrt3/2.\)

**独立推导记录**：实定义域由x³/(x-1)≥0且x≠1得(-∞,0]∪(1,∞)。在光滑支上f'/f=(2x-3)/(2x(x-1))，f''=3f/[4x²(x-1)²]>0。左支单调降至f(0)=0，右支(1,3/2)降、(3/2,∞)升，f(3/2)=3sqrt3/2；无内部拐点。x→1+时f→∞；x→±∞由f²=x²+x+1+1/(x-1)得斜渐近线y=x+1/2和y=-x-1/2。原解附示意图两支及渐近线一致。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## T0626（第6轮，01-topics-foundations.tex）

**复算结论**：\(\int_{-1}^1P_n(x)q(x)\,dx=0\quad(\deg q<n).\)

**独立推导记录**：Rodrigues式中(x²-1)^n在±1具有n重零点，对deg q<n分部积分n次边界项全消且q^(n)=0，故∫_{-1}^1P_nq=0。若P_n在区间内符号变号零点只有k<n个，取q为这些零点的一次因子乘积，则P_nq连续不变号且不恒零，积分非零，矛盾。次数恰n，故n个互异内点零点。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## E0643（第6轮，03-exams-historical.tex）

**复算结论**：\(f(x)=1/x\ (x\ne0),\ f(0)=0\)：第二类无穷间断点。

**独立推导记录**：固定x≠0，[(n-1)x]/[nx²+1]→1/x；x=0时各项0，故f(0)=0。右侧极限+∞、左侧极限-∞，均非有限，故0为第二类无穷间断点。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0073（T0231）。

## T0752（第7轮，01-topics-foundations.tex）

**复算结论**：\(\int_{-1}^1(x+\sqrt{\pi^2-x^2})^2dx=2\pi^2.\)

**独立推导记录**：展开(x+sqrt(π²-x²))²=π²+2x sqrt(π²-x²)，后项在[-1,1]为奇函数且可积，积分0，常数项积分2π²。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0293（E0662）。

## E0769（第7轮，03-exams-historical.tex）

**复算结论**：\(g(y)\sim\frac{\pi f(0)}2y^{\alpha-1}\ (y\downarrow0),\quad\text{连续}\iff\alpha>1.\)

**独立推导记录**：y>0时核连续且在y0>0附近被连续有界函数控制。令x=yt，则g(y)=y^(α-1)∫_0^(1/y) f(yt)/(1+t²)dt。f在[0,1]连续且正，支配收敛得积分→f(0)π/2>0。因此y→0+时α>1极限0、α=1极限f(0)π/2、0<α<1趋+∞；结合g(0)=0，恰α>1连续。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0308（T0769）。

## T0876（第8轮，02-topics-advanced.tex）

**复算结论**：\(F(x)=\frac\pi4-\sum_{n=0}^\infty\frac{(-1)^n(2x)^{2n+1}}{2n+1},\quad |x|<1/2.\)

**独立推导记录**：当|x|<1/2时1+2x>0且π/4-arctan(2x)∈(0,π/2)，其正切=(1-2x)/(1+2x)，故主值反正切等式成立。对arctan(2x)按几何级数积分得sum_{n≥0}(-1)^n(2x)^(2n+1)/(2n+1)，半径1/2。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0356（E1502）。

## E0897（第8轮，03-exams-historical.tex）

**复算结论**：\(\max f=e^{1/2}\sin\sqrt2,\quad\min f=-e^{1/2}\sin\sqrt2.\)

**独立推导记录**：在圆x²+y²=1上u=x+y∈[-sqrt2,sqrt2]且xy=(u²-1)/2，目标Φ(u)=exp((u²-1)/2)sin u。Φ'(u)=exp((u²-1)/2)[u sin u+cos u]>0，因为|u|≤sqrt2<π/2、u sin u≥0。最大、最小在u=±sqrt2，即x=y=±1/sqrt2，值±exp(1/2)sin(sqrt2)。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## T1001（第9轮，02-topics-advanced.tex）

**复算结论**：\(\nabla F(P)=(4,5,4),\quad D_eF(P)=13/\sqrt5.\)

**独立推导记录**：∇F=(2x+yz,2y+xz,2z+xy)，在(1,2,1)为(4,5,4)。单位方向e=(2,1,0)/sqrt5，内积(8+5)/sqrt5=13/sqrt5。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## E1024（第9轮，03-exams-historical.tex）

**复算结论**：\(I=\frac1e\int_{-1}^1\frac{du}{2\cosh u}=\frac{2\arctan e-\pi/2}{e}.\)

**独立推导记录**：D(x)=e^x+e^(2-x)关于x=1对称，令x→2-x得I=∫(2-x)/D，两式相加2I=2∫1/D。设u=x-1，D=2e cosh u，故I=e^(-1)∫_{-1}^1du/(2cosh u)=e^(-1)[arctan(e^u)]_{-1}^1=(2arctan e-π/2)/e。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## T1126（第10轮，02-topics-advanced.tex）

**复算结论**：\(z_{xy}=\frac{1-f_{ss}-f_{sz}(z_x+z_y)-f_{zz}z_xz_y}{f_z},\quad f_z\ne0.\)

**独立推导记录**：写s=x+y、F(x,y,z)=xy-f(s,z)。隐函数正则点必须f_z≠0。F_x=y-f_s、F_y=x-f_s、F_z=-f_z，故z_x=(y-f_s)/f_z、z_y=(x-f_s)/f_z。对y-f_s-f_z z_x=0再按y求导，得到f_z z_xy=1-f_ss-f_sz(z_x+z_y)-f_zz z_x z_y。原题缺f_z≠0的保证，结果为条件解。

**状态**：independent_derivation_matches_with_context_or_regular_branch；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:implicit-regularity-f_z-nonzero-not-in-question。同文候选：XT0486（E0248）。

## E1155（第10轮，03-exams-historical.tex）

**复算结论**：\(H'(x)=3x^2g(x^3)-2xg(x^2),\quad g(0)=1,\quad H'(0)=0.\)

**独立推导记录**：令g(t)=sin t/t(t≠0)、g(0)=1，则g连续。Leibniz法则对所有实x给H'(x)=3x²g(x³)-2xg(x²)，在x=0两项均0；x≠0化为[3sin(x³)-2sin(x²)]/x。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## T1255（第11轮，02-topics-advanced.tex）

**复算结论**：\(\oint_{L^+}\frac{ax\,dy-by\,dx}{|x|+|y|}=4(a+b).\)

**独立推导记录**：菱形|x|+|y|≤2面积为(4·4)/2=8，边界分母恒2。逆时针Green公式给∮xdy=8、∮ydx=-8，所以积分(1/2)(8a+8b)=4(a+b)。a+b≠0时民间0答案错误，现归档已纠正。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。同文候选：XT0577（E0055）。

## E1279（第11轮，04-exams-current.tex）

**复算结论**：\(\lim_{x\to0}(x^4+x)/x=1\)：C。

**独立推导记录**：x⁴+x=x(1+x³)，当x→0时比x的商→1，因此等价无穷小为x，选择C；无需限制为单侧极限。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened。

## T1379（第12轮，02-topics-advanced.tex）

**复算结论**：\(\|\mathbf r_\theta\times\mathbf r_\varphi\|=R^2\sin\theta,\quad A=4\pi R^2.\)

**独立推导记录**：假定R>0，参数r(θ,φ)=R(sinθcosφ,sinθsinφ,cosθ)，0≤θ≤π、0≤φ≤2π，叉积长度R²sinθ，面积∫_0^(2π)∫_0^πR²sinθdθdφ=4πR²。

**状态**：independent_derivation_matches_archived_answer；needs-review:original-school-PDF-not-reopened；source-class:original-training-not-official-exam。

## E1406（第12轮，04-exams-current.tex）

**复算结论**：\(y''=\frac{e^{2y}(2-xe^y)}{(1-xe^y)^3},\quad1-xe^y\ne0.\)

**独立推导记录**：隐式F=y-1-xe^y=0，正则分支要求F_y=1-xe^y≠0。微分得y'=e^y/(1-xe^y)，再次微分得y''=e^(2y)(2-xe^y)/(1-xe^y)^3。若xe^y=1（对应y=2、x=e^-2）则无法由隐函数定理得到局部可微y(x)，不可无条件套用公式。

**状态**：independent_derivation_matches_with_context_or_regular_branch；needs-review:original-school-PDF-not-reopened；needs-review:implicit-regularity-branch。

## 验收边界

本批24槽中21槽直接吻合归档数学结论，3槽为条件性验算（T0377承接前题，T1126与E1406依赖隐函数正则条件）。11槽跨源同文候选仍待语义去重；T0255、T1379明确为原创训练。24槽均未重新核验学校原卷PDF。没有发现需要修订当前原书TeX的数学错误。未取得GitHub Actions成功构建的证据，不能称整书PDF已编译成功。
