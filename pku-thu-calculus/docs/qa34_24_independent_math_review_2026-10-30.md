# QA34 清华／北大微积分题库第三遍独立数学验算（2026-10-30）

- 基准 main commit：`e596d3c9d128e5f92c48161a10718e5997932afe`；本轮24题槽（专题12、试卷12），原12轮各1+1；历史1086条记录、1085唯一槽，已知T1188在QA16/QA24重复。本批24 ID已逐轮与QA10—QA33台账检查无交集。
- 累计1109/3031，尚余1922。来源真实性独立于数学验算：本轮学校原始PDF新打开0页，24槽全部needs-review；跨源严格同文候选14槽，语义去重尚未完成。结构扫描不构成数学证明。
- 原书修订：T1124在 y<0 的积分路径穿过 x=0，原被积式在那里未定义，需补充反常积分／可去奇点延拓约定；T1497原解引用“上题计算”与实际上一题不符，已直接补上积分计算及勘误说明。原题均未增加或删除。
- 本轮实际核读每题完整题面、归档解答、条件及定义域，逐项独立复算；详细原文见JSON快照，计算依据如下。T1124数学结果按补充积分约定条件成立，不应算作无条件通过。

| 轮次 | 专题题槽 | 试卷题槽 |
|---|---|---|
| 1 | T0123 | E0123 |
| 2 | T0249 | E0251 |
| 3 | T0370 | E0380 |
| 4 | T0493 | E0501 |
| 5 | T0623 | E0635 |
| 6 | T0749 | E0761 |
| 7 | T0862 | E0890 |
| 8 | T0998 | E1020 |
| 9 | T1124 | E1143 |
| 10 | T1249 | E1272 |
| 11 | T1373 | E1403 |
| 12 | T1497 | E1502 |

## 逐题独立验算依据

### T0123 · 第1轮 · 01-topics-foundations.tex #123

对 t>0 有 0<ln(1+t)<t；归纳得到 x_n 严格递减且保持正值。极限 L≥0 满足 L=ln(1+L)，而 t>0 时 ln(1+t)<t，故 L=0。初值 x_0>0 保证递推各项有定义。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### E0123 · 第1轮 · 03-exams-historical.tex #123

直接计算 a_n=(1/π)∫_0^π e^x cos(nx)dx=[(-1)^n e^π−1]/[π(1+n²)]；b_n=(1/π)∫_0^π e^x sin(nx)dx=−n a_n，a_0=(e^π−1)/π。分段 C¹ 周期延拓满足 Dirichlet 条件；0 mod 2π 处跳跃均值为1/2，π mod 2π 处为 e^π/2。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### T0249 · 第2轮 · 01-topics-foundations.tex #249

由 sin t=t−t³/6+O(t⁵)、cos t=1−t²/2+O(t⁴)，得 cot t=t⁻¹−t/3+O(t³)。令 t=πx，πcot(πx)−1/x=−π²x/3+O(x³)，双侧极限0；仅在 x≠0 且靠近0时讨论。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### E0251 · 第2轮 · 03-exams-historical.tex #251

令 r=√(x²+y²)。若 φ(0,0)=0，连续性给 φ=o(1)，故 f=r o(1)=o(r)，在原点以零线性映射可微。若 c=φ(0,0)≠0，沿 x 轴的左右差商分别趋 c、−c，偏导不存在，必要性成立。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### T0370 · 第3轮 · 01-topics-foundations.tex #370

实值底数要求 (x+1)/x>0，即 x>0 或 x<−1。ln f=x ln(1+1/x)，导数为 ln(1+1/x)−1/(x+1)，乘 f 即归档式；边界 x=−1,0 均排除。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### E0380 · 第3轮 · 03-exams-historical.tex #380

设 y=e^(−x)u，直接展开 y''+2y'+y=e^(−x)u''；解 u''=3x+2 得 u=x³/2+x²+C₁x+C₂。代回满足原二阶方程，两个积分常数齐全。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### T0493 · 第4轮 · 01-topics-foundations.tex #493

ln(1+x)=x−x²/2+x³/3+O(x⁴)，故分子=−3x²/2+x³/3+O(x⁴)；sin(x²)=x²+O(x⁶)，分母在小非零 x 不为零，极限 −3/2。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### E0501 · 第4轮 · 03-exams-historical.tex #501

dy/dx=e^x+cos x，若该值非零，由一维逆函数定理局部存在反函数，dx/dy=1/(e^x+cos x)。不作全局可逆性断言。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### T0623 · 第5轮 · 01-topics-foundations.tex #623

令 m=∫₀¹f，利用 ∫₀¹(f−m)=0，展开 J(c)=∫(f−m)²+(c−m)²；系数严格正，唯一最优常数 m。连续性保证各积分有限；题目明确原创。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:explicit-original-training-not-school-exam。

### E0635 · 第5轮 · 03-exams-historical.tex #635

同一切线且过原点给 f(0)=0、f'(0)=2。设 h=4/n>0，则 n f(4/n)=4(f(h)−f(0))/h→8；无需 f 的高阶光滑性。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### T0749 · 第6轮 · 01-topics-foundations.tex #749

积分域 0≤x≤1、x≤t≤√x 等价于 0≤t≤1、t²≤x≤t。sin(t)/t 在 t=0 连续延拓为1，Fubini 适用；交换次序后 ∫₀¹(1−t)sin t dt=1−sin1。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### E0761 · 第6轮 · 03-exams-historical.tex #761

先核读 E0760：f(x,y)=xy³/(x²+y²)（非原点），f(0,0)=0。单位方向 a²+b²=1 下 f(ta,tb)=t²ab³，差商=t ab³→0；两侧或单侧方向导数均为0。依赖 E0760 的完整函数定义。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate；needs-review:depends-on-E0760。

### T0862 · 第7轮 · 02-topics-advanced.tex #54

用 ln(cos x+sin x)=x−x²+(2/3)x³−(2/3)x⁴+O(x⁵)；另设 R=∑c_k x^k，将 (−1+x+2x²)R=x 比较系数得 c₁=−1,c₂=−1,c₃=−3,c₄=−5。两式均在零点邻域分母及对数真数合法。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### E0890 · 第7轮 · 03-exams-historical.tex #890

在 x>−1 邻域 ln(1+x)=x−x²/2+O(x³)，故 2y ln(1+x)=2xy+O(|x|²|y|)，后者总次数≥3。exp 展开为1+2xy+o(x²+y²)，无 x² 或 y² 二阶项。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### T0998 · 第8轮 · 02-topics-advanced.tex #190

u×v=(2a,−4,−2)，面积平方=4a²+20=24，a>0 得 a=1；u·(v×w)=2−4b，体积 |2−4b|=2 得 b∈{0,1}，b<1/2 故 b=0。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### E1020 · 第8轮 · 03-exams-historical.tex #1020

f'=e^(−x²)(1−2x²)，f''=e^(−x²)(4x³−6x)。在 x>0，驻点1/√2为唯一最大，拐点√(3/2)；f→0 (x→∞)，水平渐近线 y=0。x=0 不属于定义域，不能列为曲线上极值点。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### T1124 · 第9轮 · 02-topics-advanced.tex #316

代换 u=y²x 后（y≠0）F=∫_{y³}^{y⁴} sin u/u du，连续延拓 sin u/u 在0取1；求导为 [4sin(y⁴)−3sin(y³)]/y。若 y>0 是通常定积分；若 y<0 原核在跨零区间无定义，需反常积分或连续延拓约定。若额外定义 F(0)=0，F=O(|y|³) 给 F'(0)=0。已在原解补注积分约定。

状态：`conditional_validity_with_integral_convention`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate；needs-review:negative-y-improper-integral-convention。

### E1143 · 第9轮 · 03-exams-historical.tex #1143

令 t=tan x 得 I=∫₀¹(1+t²)/(1+t⁴)dt。再令 u=t−1/t，du=(1+1/t²)dt，且 (1+t²)/(1+t⁴)dt=du/(u²+2)；上下限 −∞、0，故 I=π/(2√2)，不依赖引用未证明的 Beta 积分。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### T1249 · 第10轮 · 02-topics-advanced.tex #441

有向面积元 dx∧dy=n_z dS，球面外法向 n_z=z。故积分为 ∫_S z³ dS；关于 z↦−z 对称抵消，值0。方向取外侧不影响零结论。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。

### E1272 · 第10轮 · 03-exams-historical.tex #1272

0<x₁<1 导致 x_n 正且严格下降，极限 L=L(1−L) 故 L=0。设 a_n=1/x_n，则 a_{n+1}−a_n=1/(1−x_n)→1，由 Stolz–Cesàro 得 a_n/n→1，因而 nx_n→1。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### T1373 · 第11轮 · 02-topics-advanced.tex #565

在去原点平面直接求偏导，∂_x F₂=∂_y F₁=(y²−x²)/(x²+y²)²，旋度为0。单位圆逆时针参数 γ=(cos t,sin t)，F(γ)=γ'，环流∫₀^{2π}1dt=2π，故不可能是全域梯度场；题目明确原创。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:explicit-original-training-not-school-exam。

### E1403 · 第11轮 · 04-exams-current.tex #130

x=0 时 ln y(0)=0 得 y(0)=1。定义 G=ln(x²+y)−x³y−sin x，G_y(0,1)=1≠0，隐函数定理成立。G_x(0,1)=−1，所以 y'(0)=−G_x/G_y=1；局部对数定义域 x²+y>0。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34。

### T1497 · 第12轮 · 02-topics-advanced.tex #689

对 ln x 的单调性，在每个 [k,k+1] 比较端点矩形，得 ln((n−1)!)<∫₁ⁿln x dx<ln(n!)；且 ln(n!)<∫₁ⁿln x dx+ln n。直接积分 ∫₁ⁿln x dx=n ln n−n+1，指数化得两侧严格界 n≥2。n=1 两侧等号；已修正原解误指前题已计算积分的交叉引用。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate；needs-review:original-exam-PDF-uncorroborated。

### E1502 · 第12轮 · 04-exams-current.tex #229

在 |x|<1/2 时分母 1+2x>0，角 π/4−arctan(2x) 落在 arctan 主值区间且其正切为 (1−2x)/(1+2x)。用 arctan z=Σ(−1)^n z^(2n+1)/(2n+1)，|z|<1，得半径1/2及归档式。

状态：`independent_derivation_matches_archived_answer`；待复核：needs-review:school-original-PDF-not-opened-in-QA34；needs-review:cross-source-exact-text-duplicate。


## 结构与来源审计

- `01-topics-foundations.tex`：题面808／解析808，最终源blob `0da52b9560510b01f81976b51374838a85fe46de`。
- `02-topics-advanced.tex`：题面692／解析692，最终源blob `bc8049784dee6d565e150e3715d72e6f3db1bbe2`。
- `03-exams-historical.tex`：题面1273／解析1273，最终源blob `18741541b32acdf8c22d78a4eec5a5ffff134a96`。
- `04-exams-current.tex`：题面258／解析258，最终源blob `4901ebc6ff2201418b69d94587a04bcec46b7851`。

严格文本归一化跨源候选：E0123↔T0931；T0249↔E0805；E0251↔T1128；T0370↔E0618；E0380↔T1433；T0493↔E0025；E0501↔T0362；E0635↔T0379；T0749↔E0585；E0761↔T1241；T1124↔E0245；T1249↔E0049；T1497↔E0809；E1502↔T0876。本批原创训练 T0623、T1373；E0761前题 E0760 完整快照另附。学校PDF本轮未打开；整书XeLaTeX/PDF构建未取得成功验收凭证，CI以GitHub Actions实际运行结果为准。
