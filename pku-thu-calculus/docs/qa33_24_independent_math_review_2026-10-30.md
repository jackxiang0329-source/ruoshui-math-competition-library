# QA33 · 清北微积分第三遍独立数学验算（24题槽）

**审查范围：**唯一仓库 `jackxiang0329-source/ruoshui-math-problem-archive` 的 `pku-thu-calculus`；QA10—QA32历史1062条记录、1061个唯一ID（T1188重复一次），本批24个新ID与历史无交集；累计**1085/3031**，剩余**1946**。原12轮各1专题和1试卷。所有24组原生LaTeX题面与解析在同批完整快照JSON中逐字留存。

**勘误：**E0889原题仅给出$f$在$(1,1)$的两个偏导数，不足以保证复合函数可导；本轮已直接修订`book/03-exams-historical.tex`，在题面补充局部$C^1$条件，在解析中保留原条件缺口说明。原书勘误提交 `4cb6956abd248e536d08c402dece33f7ffed14d1`。T1123是既有第三方答案勘误复验，不重复算新勘误。

**来源与构建限制：**学校原始试卷PDF本轮新打开0页，24题槽仍为来源`needs-review`；14题槽为跨来源精确同文候选（尚未语义去重），T0621、T0861、T1372明确原创训练，不计正式学校考试真题。无整书XeLaTeX/PDF成功验收凭证。结构检查不等于数学证明。

## 1. T0122（第1轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[0]`，源文件 `book/01-topics-foundations.tex`，第122题槽。

**独立复算：**T(x)=c(1+x)/(c+x) 满足 T'(x)>0 且 T(√c)=√c，故 (0,√c] 不变；T(x)-x=(c-x²)/(c+x)≥0。数列单调不减有上界，极限 L>0 满足 L²=c，故 L=√c；端点初值时是常数列。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33。

## 2. E0122（第1轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[1]`，源文件 `book/03-exams-historical.tex`，第122题槽。

**独立复算：**f(0,0)=1，梯度=(0,-1)。二阶偏导依次为 -cos x/(1+y)、sin x/(1+y)²、2cos x/(1+y)³。沿线段 t↦(tx,ty) 用一元 Taylor-Lagrange 定理，得 f=1-y+(1/2)(x,y)H(θx,θy)(x,y)^T；需 |y|<1 避开极点。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：T1107。

## 3. T0248（第2轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[2]`，源文件 `book/01-topics-foundations.tex`，第248题槽。

**独立复算：**g(t)=s(t+1)-s(t) 在 [0,9] 连续；Σ_{j=0}^9 g(j)=1000。十数平均100，若无恰等100者，则必有一小于100、一大于100，介值定理给出 τ∈[0,9] 使 g(τ)=100。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：E1328。

## 4. E0250（第2轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[3]`，源文件 `book/03-exams-historical.tex`，第250题槽。

**独立复算：**原积分在 x→0 时分子为 (b-a)x+O(x³)，无穷远差为 O(1/x)，故收敛。对 b 求导可由可积上界 1/(1+a²x²) 控制，得 I'(b)=∫_0^∞ dx/(1+b²x²)=π/(2b)，且 I(a)=0，故 I(b)=(π/2)ln(b/a)。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：T0756。

## 5. T0369（第3轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[4]`，源文件 `book/01-topics-foundations.tex`，第369题槽。

**独立复算：**连续性使 b=1；左右导数分别为 2a 与 a+2b，令二者相等得 a=2，故 a+b=3。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：E0616。

## 6. E0379（第3轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[5]`，源文件 `book/03-exams-historical.tex`，第379题槽。

**独立复算：**参数区间内 y≥0、dx/dt=-√2 sin t<0。旋转体积 V=π√2∫ y(t)²sin t dt=2π(5/3-π/2)；弧长元 ds=√2dt，侧面积 S=2π√2∫ y(t)dt=2√2π(2-π/2)。两端 y=0 无端盖。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：T0835。

## 7. T0492（第4轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[6]`，源文件 `book/01-topics-foundations.tex`，第492题槽。

**独立复算：**原式拆为 [ln(1-x)+x]/x² + [f(x)-1]/x；首项由 ln(1-x)=-x-x²/2+O(x³) 趋 -1/2。总式趋0，故所求极限为1/2。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：E0023。

## 8. E0500（第4轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[7]`，源文件 `book/03-exams-historical.tex`，第500题槽。

**独立复算：**sin2x=2x+O(x³)，e^(2ax)-1=2ax+O(x²)，故非零点函数极限为2+2a。与零点指定值a相等当且仅当a=-2。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：T0221。

## 9. T0621（第5轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[8]`，源文件 `book/01-topics-foundations.tex`，第621题槽。

**独立复算：**(x,2y) 是单位向量，x+y=(x,2y)·(1,1/2)。Cauchy不等式给绝对值≤√5/2，等号在 (x,y)=±(2/√5,1/(2√5)) 取得；题面明确为原创训练。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:explicit-original-training。

## 10. E0634（第5轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[9]`，源文件 `book/03-exams-historical.tex`，第634题槽。

**独立复算：**sin²x=x²(1-x²/3+O(x⁴))，所以 1/sin²x=1/x²+1/3+O(x²)，差的双侧极限为 -1/3。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：T0509。

## 11. T0748（第6轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[10]`，源文件 `book/01-topics-foundations.tex`，第748题槽。

**独立复算：**部分分式为 1/[2(x+1)]+(1-x)/[2(x²+1)]；原函数是 (1/2)ln(x+1)-(1/4)ln(x²+1)+(1/2)arctan x，代入0、1得 (1/4)ln2+π/8。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：E0582。

## 12. E0760（第6轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[11]`，源文件 `book/03-exams-historical.tex`，第760题槽。

**独立复算：**|xy³/(x²+y²)|≤|xy|≤(x²+y²)/2→0，对所有趋近路径成立；与 f(0,0)=0 一致，故连续。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33。

## 13. T0861（第7轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[12]`，源文件 `book/02-topics-advanced.tex`，第53题槽。

**独立复算：**原式等于 (1/n)Σ√(k/n)，即连续函数√t在[0,1]的右端点Riemann和，极限∫_0^1√t dt=2/3。此题为原创训练。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:explicit-original-training。

## 14. E0889（第7轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[13]`，源文件 `book/03-exams-historical.tex`，第889题槽。

**独立复算：**原题仅有点偏导，不能推出复合函数可导；已修订原TeX补充局部C¹。令 h(x)=f(x,x)，h(1)=1，h'(1)=2+3=5；链式法则 g'(1)=f_x(1,1)+f_y(1,1)h'(1)=2+3·5=17。

**数学结论：**math_pass_after_editorial_C1_hypothesis_erratum。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:original-missing-C1-condition-corrected。

## 15. T0997（第8轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[14]`，源文件 `book/02-topics-advanced.tex`，第189题槽。

**独立复算：**令 y=100-x，0≤x≤100，利润 P=10x+9y-[400+2x+3y+0.01(3x²+xy+3y²)]=-0.05x²+7x-100=145-0.05(x-70)²，故最优(70,30)，利润145。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：E0954。

## 16. E1019（第8轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[15]`，源文件 `book/03-exams-historical.tex`，第1019题槽。

**独立复算：**Σk³=[n(n+1)/2]²，Σk²=n(n+1)(2n+1)/6，故比值恰为 3(n+1)/[2(2n+1)]，极限3/4。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33。

## 17. T1123（第9轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[16]`，源文件 `book/02-topics-advanced.tex`，第315题槽。

**独立复算：**F=x²-3y²-z²在(2,1,1)为0，梯度(4,-6,-2)非零。切平面 4(x-2)-6(y-1)-2(z-1)=0，即2x-3y-z=0。原归档第三方答案勘误仍有效。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate；needs-review:prior-third-party-answer-erratum。同文候选：E0244。

## 18. E1142（第9轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[17]`，源文件 `book/03-exams-historical.tex`，第1142题槽。

**独立复算：**cos1>0，上端无奇点；ln(cos x)=-x²/2+O(x⁴)，被积函数在0附近等价于 -x^(2-p)/2。幂积分收敛当且仅当2-p>-1，即p<3。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33。

## 19. T1247（第10轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[18]`，源文件 `book/02-topics-advanced.tex`，第439题槽。

**独立复算：**柱坐标Jacobian为r，0≤r≤1，0≤z≤r，0≤φ≤2π，故三重积分为 ∫_0^{2π}∫_0^1∫_0^r f(r cosφ,r sinφ,z)r dz dr dφ。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：E0046。

## 20. E1271（第10轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[19]`，源文件 `book/03-exams-historical.tex`，第1271题槽。

**独立复算：**对(1+t)^n分别求一、二阶导数并令t=1，得Σk C(n,k)=n2^(n-1)、Σk(k-1)C(n,k)=n(n-1)2^(n-2)。相加即Σk²C(n,k)=n(n+1)2^(n-2)，n=1亦成立。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33。

## 21. T1372（第11轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[20]`，源文件 `book/02-topics-advanced.tex`，第564题槽。

**独立复算：**Green公式：Q_x-P_y=3(x²+y²)。变换x=au,y=bv，单位圆上∫∫u²=∫∫v²=π/4，故逆时针环流为3πab(a²+b²)/4。原文明确为原创训练。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:explicit-original-training。

## 22. E1401（第11轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[21]`，源文件 `book/04-exams-current.tex`，第128题槽。

**独立复算：**f=x∏_{k=1}^n(x+k)，求导后在x=0，含x因子的一项消失，余项∏_{k=1}^n k=n!。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33。

## 23. T1496（第12轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[22]`，源文件 `book/02-topics-advanced.tex`，第688题槽。

**独立复算：**设G(x)=∫_a^x f(t)dt，连续性给G'=f（端点单侧）。原函数F也有F'=f，故F-G在(a,b)导数为0而为常数；代x=a得G(x)=F(x)-F(a)，取x=b得Newton-Leibniz公式。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：E0802。

## 24. E1501（第12轮）

**完整原题和归档解答：**`meta/qa33_24_full_question_answer_snapshot_2026-10-30.json` 的 `pairs[23]`，源文件 `book/04-exams-current.tex`，第228题槽。

**独立复算：**c=lnα，α^(1/n)=1+c/n+c²/(2n²)+O(n^-3)，√(1+1/n)=1+1/(2n)-1/(8n²)+O(n^-3)。差为(c-1/2)/n+(c²/2+1/8)/n²+O(n^-3)。c≠1/2时调和项发散；c=1/2时为1/(4n²)+O(n^-3)绝对收敛，故α=√e。

**数学结论：**independent_derivation_matches_archived_answer。**保留待核：**needs-review:school-original-PDF-not-reopened-in-QA33；needs-review:cross-source-exact-text-duplicate。同文候选：T0875。

## 可追溯性

四份原书的题框/解答框分别为808/808、692/692、1273/1273、258/258，总计3031对。源Git blob SHA见JSON台账的 `source_git_blob_sha_before` 和 `source_git_blob_sha_after`，其中03文件已因E0889勘误更新。历史ID检查、12轮分布及24组题答快照核对结果另由同批回归守卫复验。**数学逐题验算、结构扫描、来源认证、PDF编译分别统计，不互相替代。**
