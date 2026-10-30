# QA29｜清北微积分24题槽第三遍独立数学验算

main基线：8a4a95397a082686589b1cd1c8ede72cc421a52b；QA10—QA28历史966条、965唯一题槽（T1188重复）。本批24个新题槽，累计989/3031，剩余2042。

## 勘误 T0806

原题未限定a<b。反例a=b=0、f(0)=1使积分为0而函数不恒零。已直接修订题面为a<b，并在原解附日期及反例。

## 逐题验算
### T0083｜第1轮｜01-topics-foundations.tex第83槽

独立复算：2(√(n+1)−1)≤Σ_{k=1}^n k^{-1/2}≤2√n−1；除以√n夹逼得2。

结果：2。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:sample-or-third-party-not-certified-exam。

### E0079｜第1轮｜03-exams-historical.tex第79槽

独立复算：x'=e^t>0，y'=(1+t)e^t，dy/dx=1+t，d²y/dx²=(d/dt(1+t))/e^t=e^{-t}。

结果：1+t; e^{-t}。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### T0208｜第2轮｜01-topics-foundations.tex第208槽

独立复算：x→1^-指数趋∞故f→0；x→1^+指数趋0故f→1，跳跃间断；x=0亦使分母为0，定义域R\{0,1}。

结果：跳跃间断。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### E0166｜第2轮｜03-exams-historical.tex第166槽

独立复算：h=(1+g)^2，h'(1)=2(1+g(1))g'(1)=1，g'(1)=1，解得g(1)=−1/2。

结果：−1/2。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。

### T0291｜第3轮｜01-topics-foundations.tex第291槽

独立复算：x>0时ln y=sin(2x+1)ln x，求导得dy=x^{sin(2x+1)}[2cos(2x+1)ln x+sin(2x+1)/x]dx。

结果：归档微分式。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:sample-or-third-party-not-certified-exam。

### E0351｜第3轮｜03-exams-historical.tex第351槽

独立复算：x'=1+cos t≠0，y'=1+sin t，故dy=(1+sin t)/(1+cos t)dx。

结果：归档微分式。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。

### T0457｜第4轮｜01-topics-foundations.tex第457槽

独立复算：n>2|z|时用Log(1+z/n)=z/n−z²/(2n²)+O(n^{-3})，乘n趋z，指数连续得e^z=e^x(cos y+i sin y)。

结果：e^x(cos y+i sin y)。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### E0491｜第4轮｜03-exams-historical.tex第491槽

独立复算：独立重算Q03a：sin²(x²)=(1−cos(2x²))/2=Σ_{k≥1}(−1)^{k+1}2^{2k−1}x^{4k}/(2k)!；n=4k时导数为(4k)!(−1)^{k+1}2^{2k−1}/(2k)!，其余阶为0。

结果：归档分段高阶导数。状态：conditional_context_verified。

待核：needs-review:original-school-PDF-not-reopened；needs-review:prior-question-context-dependency。

### T0606｜第5轮｜01-topics-foundations.tex第606槽

独立复算：由Q01a定义D={x²+y²≤1}，f=x²−xy+y²=(x²+y²)/2+(x−y)²/2≥0，等号仅原点。

结果：min=0仅原点。状态：conditional_context_verified。

待核：needs-review:original-school-PDF-not-reopened；needs-review:prior-question-context-dependency。

### E0616｜第5轮｜03-exams-historical.tex第616槽

独立复算：0处连续要求b=1；左右导数2a与a+2b相等，得a=2，a+b=3；回代可导。

结果：3。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。

### T0651｜第6轮｜01-topics-foundations.tex第651槽

独立复算：t=tan x，积分化为∫dt/(t²+t+2)=2/√7 arctan((2t+1)/√7)+C；cos x=0处需分段调积分常数连续拼接。

结果：归档反正切原函数。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### E0751｜第6轮｜03-exams-historical.tex第751槽

独立复算：Jacobian=[[1,1],[4,8]]，det=4，逆矩阵=[[2,−1/4],[−1,1/4]]，u_x(3,4)=2。

结果：2。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。

### T0806｜第7轮｜01-topics-foundations.tex第806槽

独立复算：原题缺a<b，取a=b=0、f(0)=1，积分0但函数不恒零，原命题假。补a<b后，连续非负函数若某点正，则在正长度子区间下界正，积分必正；逆向显然。

结果：a<b时等价；已勘误。状态：original_statement_counterexample_corrected。

待核：needs-review:original-school-PDF-not-reopened；needs-review:original-training-not-school-exam；needs-review:original-statement-missing-a-less-than-b-corrected。

### E0811｜第7轮｜03-exams-historical.tex第811槽

独立复算：独立于前题：x=sin t，t∈(−π/2,π/2)，h=arctan(tan(π/4−t/2))=π/4−arcsin x/2，h'=−1/(2√(1−x²))，故被积函数=−2hh'，积分−h²+C。

结果：−h²+C。状态：conditional_context_verified。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate；needs-review:prior-question-context-dependency。

### T0931｜第8轮｜02-topics-advanced.tex第123槽

独立复算：a0=(e^π−1)/π；积分e^x cos(nx)、e^x sin(nx)得a_n=[(−1)^n e^π−1]/[π(1+n²)]、b_n=−n a_n；分段C¹函数在0、π收敛至左右均值1/2、e^π/2。

结果：归档Fourier系数及跳跃值。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。

### E1002｜第8轮｜03-exams-historical.tex第1002槽

独立复算：x=t,y=sin t，dy=cos t dt；密度e^{−t²}sin³t+sin(sin t)+(t cos(sin t)−sin³t)cos t为奇函数，区间[−π,π]积分0。

结果：0。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### T1066｜第9轮｜02-topics-advanced.tex第258槽

独立复算：df(2,1)=2dx+dy；位移(2t,t)，可微性给函数差=2(2t)+t+o(|t|)，除t趋5。

结果：5。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:sample-or-third-party-not-certified-exam。

### E1082｜第9轮｜03-exams-historical.tex第1082槽

独立复算：0<x_n<1时x_{n+1}=1−(1−x_n)²∈(0,1)，增量x_n(1−x_n)>0，单调有界；L=2L−L²且L≥x0>0故L=1；1−x_n=(1−x0)^{2^n}。

结果：1。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### T1203｜第10轮｜02-topics-advanced.tex第395槽

独立复算：∇u=(2x−yz,2−xz,−xy)，在(1,1,0)为(2,2,−1)，模长3，沿单位梯度方向导数3。

结果：3。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。

### E1288｜第10轮｜04-exams-current.tex第15槽

独立复算：底数=1+(b+2)/(x−2)>0（充分大x），(2x+1)ln底数→2(b+2)=2a，故a−b=2。

结果：2。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### T1321｜第11轮｜02-topics-advanced.tex第513槽

独立复算：连续f可Fubini换序：0≤z≤y≤x≤1，固定z的截面∫_z^1∫_y^1 dxdy=(1−z)²/2，得归档积分恒等式。

结果：归档积分恒等式。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:cross-source-exact-text-duplicate-candidate。

### E1371｜第11轮｜04-exams-current.tex第98槽

独立复算：s=x+y在方形[-1,1]²的截面权2−|s|，故∫_{−2}²|s|(2−|s|)ds=2∫_0²s(2−s)ds=8/3。

结果：8/3。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

### T1471｜第12轮｜02-topics-advanced.tex第663槽

独立复算：除以1+y²>0，得到d[x+x³/3+ln(1+y²)]=0，隐式等位曲线满足原微分形式，无除零丢解。

结果：x+x³/3+ln(1+y²)=C。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened；needs-review:sample-or-third-party-not-certified-exam。

### E1454｜第12轮｜04-exams-current.tex第181槽

独立复算：取对数L_n=n cos n ln(1+1/n²)，由0≤ln(1+t)≤t得|L_n|≤1/n→0，故原式趋e^0=1。

结果：1。状态：independent_derivation_matches_archived_answer。

待核：needs-review:original-school-PDF-not-reopened。

## 结构、真实性与编译限制

四份源TeX题答数分别808/808、692/692、1273/1273、258/258，共3031；本轮12轮各1专题+1试卷。原/改Git blob SHA及24组完整题答见JSON。
跨源精确同文候选8槽；本次原学校试卷PDF打开0页，全部来源认证仍待核。结构一致性检查不等于数学证明；整书XeLaTeX成功构建尚无凭证。
