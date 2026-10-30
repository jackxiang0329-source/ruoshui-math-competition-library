# QA27｜24个新题槽第三遍独立数学验算（2026-10-30）

基线 `892d70b9241ff80ff037cc0ece97230411060d69`。实际从main读取四份原生LaTeX、README、QA10—QA26历史台账（918条记录、917个唯一ID；T1188在QA16/QA24重复），新选24个与历史无交集的题槽，12轮各1专题+1试卷。累计 **941/3031**，剩余 **2090**。本轮逐题阅读原题、归档解答、定义域与条件并独立复算，24个数学结论吻合；没有发现需要修改原书数学解答的错误。

学校原始PDF本轮实际打开 **0页**，因此任何题槽均不视为校方来源新认证。跨源精确同文候选 8 槽，明确原创训练 4 槽；它们不是8道新的唯一正式真题。整书 XeLaTeX/PDF 成功编译尚无本轮验收凭证。结构扫描不替代数学证明。

原生完整题面、原解的逐题快照：[`meta/qa27_24_full_question_answer_snapshot_2026-10-30.json`](../meta/qa27_24_full_question_answer_snapshot_2026-10-30.json)。机器可读逐题台账：[`meta/qa27_24_strict_math_checks_2026-10-30.json`](../meta/qa27_24_strict_math_checks_2026-10-30.json)。

## 源文件Git blob SHA与结构检查

| 文件 | 题框 | 解析 | Git blob SHA |
|---|---:|---:|---|
| 01-topics-foundations.tex | 808 | 808 | `958fb975e3da9696409590361a8481c24bad3174` |
| 02-topics-advanced.tex | 692 | 692 | `23952fb7592fa49275285a29bf95bca8f5fd9be3` |
| 03-exams-historical.tex | 1273 | 1273 | `714708dca3a9f709055af25f9eed268c17e2dc14` |
| 04-exams-current.tex | 258 | 258 | `4901ebc6ff2201418b69d94587a04bcec46b7851` |

已在本次操作中实际运行四份TeX的题框/解析计数、题答原文包含性、12轮均衡、历史位图ID去重及源Git blob SHA对照；另提交可重复执行的结构守卫脚本，不能据此声称CI已通过或数学证明由脚本完成。

## T0064（第1轮，01-topics-foundations.tex 第64槽）

**独立复算结论：** 0。

**逐步数学验算：** 有理化得 0<√(n+1)−√n=1/(√(n+1)+√n)≤1/(2√n)。给定 ε>0，取整数 N>1/(4ε²)，则 n>N 时差小于 ε。量词和端点 n>N 均成立。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0064`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## E0072（第1轮，03-exams-historical.tex 第72槽）

**独立复算结论：** e。

**逐步数学验算：** 当 x→0+ 时底数 (1−cos x)/sin x=tan(x/2)>0。其对数为 ln x−ln2+o(1)，故对数幂的极限为1，原幂式极限为 e；必须限定右极限。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0072`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## T0205（第2轮，01-topics-foundations.tex 第205槽）

**独立复算结论：** 1/2。

**逐步数学验算：** sin(2x)=2x−(4/3)x³+O(x⁵)，arcsin x=x+x³/6+O(x⁵)。分子为 x+O(x³)，分母为 2x+O(x³)，对 x≠0 相除得 1/2。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0205`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0052（E0321）。

## E0162（第2轮，03-exams-historical.tex 第162槽）

**独立复算结论：** 0。

**逐步数学验算：** 令 t=1−x→0+。ln x=ln(1−t)=−t+O(t²)，因此 ln x ln(1−x)=−t ln t+O(t²|ln t|)→0。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0162`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0051（T0203）。

## T0286（第3轮，01-topics-foundations.tex 第286槽）

**独立复算结论：** −2。

**逐步数学验算：** 连续被积函数允许用微积分基本定理，F′(x)=cos(π(x²)²)·2x=2x cos(πx⁴)。代入 x=1 得 −2；无额外定义域限制。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0286`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## E0342（第3轮，03-exams-historical.tex 第342槽）

**独立复算结论：** 1/2。

**逐步数学验算：** 偶数项 1/(2m)+1/2→1/2，奇数项 1/(2m+1)−1/2→−1/2。所有项属于这两子列，故 limsup 为两子列极限较大者 1/2。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0342`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0032（T0118）。

## T0451（第4轮，01-topics-foundations.tex 第451槽）

**独立复算结论：** 双边不等式成立；x=0 等号。

**逐步数学验算：** 令 h(x)=x−ln(1+x)=∫₀ˣ t/(1+t)dt。对 0≤t≤x，有 t/(1+x)≤t/(1+t)≤t，积分得 x²/[2(1+x)]≤h(x)≤x²/2。若 x>0，内点 0<t<x 上两侧严格，故两边均严格；x=0 两边等号。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0451`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:explicit-original-training-not-a-school-exam。

## E0486（第4轮，03-exams-historical.tex 第486槽）

**独立复算结论：** a=4。

**逐步数学验算：** 令 u=x−a，则 Σuⁿ/n 在 −1≤u<1 收敛：u=−1 为交错调和，u=1 为调和发散，|u|>1 项不趋零。因此收敛域为 [a−1,a+1)。题设在 x=3 收敛且所有 x<3 发散，要求其最左收敛点为3，即 a−1=3，a=4。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0486`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0401（T0944）。

## T0622（第5轮，01-topics-foundations.tex 第622槽）

**独立复算结论：** 最大值1/2，最小值−1/2。

**逐步数学验算：** 由 2|xy|≤x²+y²≤1 得 −1/2≤xy≤1/2。等号须 x²+y²=1 且 |x|=|y|；同号的两点 (±1/√2,±1/√2) 取最大，异号的两点 (±1/√2,∓1/√2) 取最小。题目标明原创训练，不能归作校方试题。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0622`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:explicit-original-training-not-a-school-exam。

## E0611（第5轮，03-exams-historical.tex 第611槽）

**独立复算结论：** 1/2。

**逐步数学验算：** 置 t=1/x→0+，ln(1+t)=t−t²/2+O(t³)，故 x²ln(1+1/x)=x−1/2+O(1/x)。原差趋于 1/2。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0611`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0067（T0225）。

## T0642（第6轮，01-topics-foundations.tex 第642槽）

**独立复算结论：** x/[a²√(a²+x²)]+C。

**逐步数学验算：** 对 g(x)=x(a²+x²)^(−1/2) 求导：g′=(a²+x²)^(−1/2)−x²(a²+x²)^(−3/2)=a²/(a²+x²)^(3/2)。因 a>0，除以 a² 合法，积分式对所有实 x 成立。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0642`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## E0746（第6轮，03-exams-historical.tex 第746槽）

**独立复算结论：** 2。

**逐步数学验算：** 在 y>0 上 z=y^x=exp(x ln y)，先对 x 求导得 z_x=y^x ln y，再对 y 得 z_xy=y^(x−1)(x ln y+1)。在 (1,e) 得 1·(1+1)=2。混合偏导在该正则域内连续。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0746`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## T0798（第7轮，01-topics-foundations.tex 第798槽）

**独立复算结论：** n!/a^(n+1)。

**逐步数学验算：** a>0 时 x^n e^(−ax) 在无穷远可积。I₀=1/a；n≥1 分部积分，端点 x^n e^(−ax) 在0与∞均为0，I_n=(n/a)I_(n−1)，归纳得 n!/a^(n+1)。n=0 单独处理边界。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0798`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:explicit-original-training-not-a-school-exam。

## E0808（第7轮，03-exams-historical.tex 第808槽）

**独立复算结论：** n ln n−n+1。

**逐步数学验算：** 分部积分令 u=ln x、dv=dx，原函数 x ln x−x；在 x=n 与 x=1 代入得 n ln n−n+1。n=1 时结果0，与定积分一致。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0808`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## T0923（第8轮，02-topics-advanced.tex 第923槽）

**独立复算结论：** 3e²。

**逐步数学验算：** 将 n+1 分成 n 与1。Σ₂ⁿ/n!=e²，Σ n2ⁿ/n!=2Σ_(n≥1)2^(n−1)/(n−1)!=2e²；相加为3e²，绝对收敛允许拆分。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T0923`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0385（E0221）。

## E0996（第8轮，03-exams-historical.tex 第996槽）

**独立复算结论：** e。

**逐步数学验算：** 微分 d(xe^y)=e^y dx+xe^y dy，原线积分是恰当微分，取终点 (1,1) 的 xe^y=e，起点 (0,0) 为0，结果e。曲线 y=x³ 不影响值。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E0996`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## T1049（第9轮，02-topics-advanced.tex 第1049槽）

**独立复算结论：** (0,1,−1)。

**逐步数学验算：** 对 V=(P,Q,R) 用 curl V=(R_y−Q_z,P_z−R_x,Q_x−P_y)。各分量分别为 3y²−2z、1−3x²、2x−1，在原点得 (0,1,−1)。多项式场满足所需光滑性。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T1049`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## E1070（第9轮，03-exams-historical.tex 第1070槽）

**独立复算结论：** −4。

**逐步数学验算：** 在 |x|<1/2 的去心邻域，2x−1<0 且 2x+1>0，因此分子 (1−2x)−(1+2x)=−4x；对 x≠0 商恒为−4，极限−4。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E1070`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## T1248（第10轮，02-topics-advanced.tex 第1248槽）

**独立复算结论：** −1。

**逐步数学验算：** 沿 A→B 参数化 x=1−t,y=t,0≤t≤1。dx=−dt,dy=dt；积分核变为 −(2−3t)+(1−3t)=−1，积分为−1。方向不可反转。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T1248`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0571（E0048）。

## E1280（第10轮，04-exams-current.tex 第1280槽）

**独立复算结论：** 5（C）。

**逐步数学验算：** 对每个 n≥1 有 5ⁿ≤3ⁿ+4ⁿ+5ⁿ≤3·5ⁿ。取正的 n 次方根得 5≤原式≤5·3^(1/n)，两端趋5，因此选C。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E1280`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## T1333（第11轮，02-topics-advanced.tex 第1333槽）

**独立复算结论：** 0。

**逐步数学验算：** D={|x|+|y|≤1} 在交换 (x,y)↔(y,x) 下不变，分母 √(1+x²+y²)>0 不变，分子 x²−y² 变号。变量替换的Jacobian绝对值为1，积分等于负自身，故为0。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T1333`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。精确同文候选：XT0651（E0543）。

## E1364（第11轮，04-exams-current.tex 第1364槽）

**独立复算结论：** 2ln(1+√2)。

**逐步数学验算：** 被积函数偶，积分=2∫₀¹dx/√(1+x²)。令 x=sinh t，dx=cosh t dt，得到 2arsinh(1)=2ln(1+√2)。实区间内分母无零。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E1364`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

## T1500（第12轮，02-topics-advanced.tex 第1500槽）

**独立复算结论：** u_t=u_xx；初值 sin(kx)。

**逐步数学验算：** 对 t>0，u_t=−k²e^(−k²t)sin(kx)，u_xx=−k²e^(−k²t)sin(kx)，两者相等；在 t=0 按右时间导数同样成立。初始温度 u(x,0)=sin(kx)。题目标明原创训练。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `T1500`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:explicit-original-training-not-a-school-exam。

## E1448（第12轮，04-exams-current.tex 第1448槽）

**独立复算结论：** 正确；f′(0)=0。

**逐步数学验算：** 当 x→0，|x²sin(1/x)|≤x²→0，故连续。差商 [f(h)−f(0)]/h=h sin(1/h)，绝对值≤|h|→0，因此在0可导且导数为0；无需假定导函数在0连续。

**原题及归档解答：** 完整原生LaTeX见本轮JSON快照对应 `E1448`，已逐项对照源文件。**状态：** independent_derivation_matches_archived_answer。needs-review:original-school-PDF-not-reopened。

