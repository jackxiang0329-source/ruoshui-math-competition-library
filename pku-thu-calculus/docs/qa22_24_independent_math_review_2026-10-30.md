# QA22｜24个新题槽第三遍独立数学验算

基于main `6d50285291225b3493369dd6b139a9f97a121b12` 的QA21（774/3031），本批逐题核读四份原生TeX完整题面与已归档解答，并对24个未做第三遍的题槽独立复算。专题12、试卷12，原12轮各1+1。24项数学结果与当前归档一致，未发现需要修改原TeX的数学错误。本批只计实际完成的24题，未虚报100题。

累计第三遍 **798/3031**，剩余 **2233**。本次原学校PDF打开0页；来源或重复候选仍需复核21槽，其中精确文本重复候选10槽，明确原创训练3槽不能算学校正式试卷题。原书新增题框0、修改原TeX 0；未取得本批XeLaTeX/PDF成功编译凭证。

## 第1轮

**T0016**（`01-topics-foundations.tex`）：任取x。若f(x)>x，则严格递增推出f(f(x))>f(x)>x，违反f²(x)=x；若f(x)<x亦得f²(x)<f(x)<x。只能f(x)=x；恒等映射确实满足。

**E0051**（`03-exams-historical.tex`）：记P=2x+y+z、Q=x+2y+z、R=x+y+2z。curl A=(R_y−Q_z,P_z−R_x,Q_x−P_y)=(1−1,1−1,1−1)=0。

## 第2轮

**T0243**（`01-topics-foundations.tex`）：0≤1−cos(xy)≤x²y²/2，且4x²y²≤(x²+y²)²。故0≤原比值≤(x²+y²)/8→0，二维任意路径均成立。

**E0139**（`03-exams-historical.tex`）：散度按定义∂x(xy)+∂y(e^{yz})+∂z(sin zx)=y+ze^{yz}+x cos(zx)。

## 第3轮

**T0308**（`01-topics-foundations.tex`）：x>0；(ln x/x)'=(1−ln x)/x²。在x=1斜率为1，点为(1,0)，故切线y=x−1。

**E0354**（`03-exams-historical.tex`）：t=0时(x,y)=(1,1)，x'=e^t+cos t=2，y'=4−sin t=4，斜率2，切线y−1=2(x−1)，即y=2x−1。

## 第4轮

**T0414**（`01-topics-foundations.tex`）：f'(0)=lim_{h→0}h sin(1/h²)=0。x≠0时f'=2x sin(1/x²)−(2/x)cos(1/x²)；取x_n=(2πn)^(−1/2)，f'(x_n)=−2/x_n→−∞，故零附近无界。

**E0460**（`03-exams-historical.tex`）：G=x²+y²+sin y−z²在(1,0,1)为0，梯度(2x,2y+cos y,−2z)在该点为(2,1,−2)≠0，切平面2(x−1)+y−2(z−1)=0。

## 第5轮

**T0616**（`01-topics-foundations.tex`）：a,b>0，端点值0而内点正。f'/f=a/x−b/(1−x)=[a−(a+b)x]/[x(1−x)]，仅在x=a/(a+b)由正变负，唯一最大值a^a b^b/(a+b)^(a+b)。

**E0598**（`03-exams-historical.tex`）：u=x,v=y−x；F(u,v)=f(x,y)。链式法则f_x=F_u−F_v，f_y=F_v，相加F_u，因此方程化为F_u=0。

## 第6轮

**T0639**（`01-topics-foundations.tex`）：x>0，令t=√x，则dx=2t dt，∫dx/[√x(1+x)]=2∫dt/(1+t²)=2 arctan√x+C，求导回代一致。

**E0699**（`03-exams-historical.tex`）：令u=1/(x+1)，x sin u=[x/(x+1)](sin u/u)→1；另(2x²+1)/[x(4x−3)]→1/2，故原极限1/2。

## 第7轮

**T0790**（`01-topics-foundations.tex`）：a>0保证绝对收敛。设I=∫e^(−ax)sin bx，J=∫e^(−ax)cos bx；分部积分得I=(b/a)J、J=1/a−(b/a)I，解得I=b/(a²+b²)，b=0也成立。

**E0883**（`03-exams-historical.tex`）：F=e^z−xy−yz−zx，F(1,1,0)=0，∇F在该点=(-1,-1,-1)非零，切平面−(x−1)−(y−1)−z=0，即x+y+z=2。

## 第8轮

**T0940**（`02-topics-advanced.tex`）：周期延拓在0的右极限f(0+)=2，左极限f(0−)=f(2−)=8。分段光滑Fourier级数在跳跃点取左右平均值，S(0)=(2+8)/2=5。

**E1017**（`03-exams-historical.tex`）：t=tan x，dx=dt/(1+t²)，3sin²x+cos²x=(3t²+1)/(1+t²)>0。积分为∫₀^∞dt/(1+3t²)=π/(2√3)。

## 第9轮

**T1067**（`02-topics-advanced.tex`）：y>0时z=y^x=e^{x ln y}。z_x=y^x ln y，z_xy=y^{x−1}(x ln y+1)，代入(1,e)为2。

**E1112**（`03-exams-historical.tex`）：设H(s)=∫₀^s e^{t²}dt，则H'=e^{s²}。原式H(x²)−H(x)，导数2x e^{x⁴}−e^{x²}，x=0亦成立。

## 第10轮

**T1179**（`02-topics-advanced.tex`）：沿x轴g(h,0)=h，沿y轴g(0,h)=−h，且g(0,0)=0。故g_x(0,0)=lim h/h=1，g_y(0,0)=lim(−h)/h=−1；不由此推断可微。

**E1198**（`03-exams-historical.tex`）：单位球关于x↦−x不变，连续被积多项式x^99 y^100 z^101在反射下变号，体积Jacobian绝对值1，积分等于其相反数，只能为0。

## 第11轮

**T1279**（`02-topics-advanced.tex`）：参数t∈[0,2π]，dx=−sin t dt，dz=dt，故∫_L y dx+x dz=∫₀^{2π}(−sin²t+cos t)dt=−π，方向与参数递增一致。

**E1379**（`04-exams-current.tex`）：(2n+1)/[n²(n+1)²]=1/n²−1/(n+1)²。前N项和1−1/(N+1)²→1，级数和1。

## 第12轮

**T1427**（`02-topics-advanced.tex`）：x≠0时试解x^m，特征式m(m−1)−m−3=(m−3)(m+1)=0。独立解x³、1/x，Wronskian=−4x≠0；任一不含0区间通解C₁x³+C₂/x，正负半轴常数可不同。

**E1441**（`04-exams-current.tex`）：|x|/x在x=0未定义，而分段函数在x=0定义且值−1。函数相等要求定义域及对应值相同，故两式不是同一函数。

## 核验记录与边界

已实际读取四份TeX并数得题框 808+692+1273+258=3031；已读取QA10—QA21的12份台账，历史774个ID互异，本批24个均未重复；四份源Git blob SHA与QA21一致，12轮均衡。源SHA：`01-topics-foundations.tex` `1fdd3554685ddcf126f68dc33e74a659825b6be3`；`02-topics-advanced.tex` `748196fc5c1b440814379e7a8b4979e5a2da8ca4`；`03-exams-historical.tex` `714708dca3a9f709055af25f9eed268c17e2dc14`；`04-exams-current.tex` `4901ebc6ff2201418b69d94587a04bcec46b7851`。原题及答案的完整TeX摘录、字符区间见 `meta/qa22_24_full_question_answer_snapshot_2026-10-30.json`；逐题验算、来源与去重待复核标记见 `meta/qa22_24_strict_math_checks_2026-10-30.json`。结构检查不能替代数学证明，数学复算不能替代原学校PDF来源认证或整书PDF构建验收。
