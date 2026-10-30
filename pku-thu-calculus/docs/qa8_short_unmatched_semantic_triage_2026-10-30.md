# QA8 · 164个短题面未匹配槽位的定向语义复核（进展批次）

日期：2026-10-30。延续QA6的164个“规范化全文未匹配”短题槽。本批对其中部分进行**题面数学目标和条件**的人工比较，保留所有试卷题槽，不新增或删改正文。

**本批已逐槽人工分类 62/164 条，尚有 102 条待独立语义核对。** 未分类条目完整列入机读账本，不冒称已经完成164题的终验。既有3031/3031二审覆盖不重复计功。本批新录入原题/解析框均为0。

## 一、已分类题槽对应关系

| QA6未匹配槽 | 相关题槽 | 关系标记 | 审核判断 |
|---|---|---|---|
| T0002 | T0020、T0021 | whole_vs_subquestions | 整题包含两个不等式子问，不能与任一单独子题视为全文同题。 |
| T0004 | T0026 | same_goal_variant | 相同根式函数的定义域和值域；“与/和”差异不改变任务。 |
| T0020 | T0002 | subquestion_of_composite | 第一条绝对值不等式属于T0002的一部分。 |
| T0021 | T0002 | subquestion_of_composite | 第二条绝对值比较不等式属于T0002的一部分。 |
| T0024 | T0003 | subquestion_of_composite | 求f(√2)属于T0003四项任务之一；T0023和T0025是其他子问，不能等同。 |
| T0026 | T0004 | same_goal_variant | 同根式、同两项目标。 |
| T0041 | T0070 | same_goal_variant | 均要求证明cos(n)数列不收敛，T0070显式说明弧度。 |
| T0189 | T0152 | subquestion_of_composite | 三次多项式实根存在性是T0152的第一项。 |
| T0190 | T0152 | subquestion_of_composite | tan x=x有无限多根是T0152的第二项。 |
| T0291 | E1096 | same_goal_variant | 同底同指数求全微分，均要求x>0。 |
| T0429 | T0011 | subquestion_of_composite | 正弦余弦严格下界为T0011第一项，不应吞并其第二个不等式。 |
| T0435 | E0082 | same_goal_variant | ln x≤a(x−1)对所有x>0寻找实参数，数学要求相同。 |
| T0550 | T0629、E1030 | same_goal_variant | 均为x(1−x)^3在(0,1)的极大点。 |
| T0554 | E1087 | same_goal_variant | xe^{1/x}在正半轴最小点。 |
| T0555 | E1103 | same_goal_variant | 同绝对值三次函数在[0,2]上最大值。 |
| T0557 | E1105 | same_goal_variant | 同五次方程唯一正实根的证明。 |
| T0611 | E1136 | same_goal_variant | 同三次曲线拐点的横坐标。 |
| T0688 | E1153 | same_goal_variant | 同0到2区间\|1−x\|定积分。 |
| T0815 | E1158 | same_goal_variant | 同弧长问题y=2x^{3/2}、同区间[0,1]。 |
| T1057 | T1325、E0476、E1194 | same_goal_variant | 同单位球面上(x+1)^2第一型曲面积分，E1194将球面写成方程。 |
| T1058 | E0477 | same_goal_variant | 同向量场(x+y+z,xy+yz+zx,xyz)求散度。 |
| T1388 | E0868、E1018、E1036 | same_equation_domain_caveat | x²y''+xy'−4y=0；有x>0与x≠0不同版，通解常数应在各不穿过0的区间独立。 |
| T1390 | E1150 | same_equation_local_solution | y'=(1+2x)(1+y²)，通解tan(x+x²+C)仅在避开正切极点的区间；不能宣称每个非平凡解在全R存在。 |
| T1393 | E0873 | same_general_solution_not_ivp | y''−3y'+2y=e^x的通解；T1444/E0668/E0689额外给初值，是不同任务。 |
| T1404 | T1427、E0372、E1244 | same_equation_domain_caveat | Euler方程x²y''−xy'−3y=0；x>0与x≠0的定义域要求不同。 |
| T1405 | T1428、E0373、E1245 | same_goal_variant | 同耦合常系数二元微分系统的通解。 |
| T1407 | T1430、E0375、E1247 | same_goal_variant | 同特征根−3±i的二阶ODE通解。 |
| T1427 | T1404、E0372、E1244 | same_equation_domain_caveat | 与T1404方程相同，但此处显示x≠0，不能默认一组积分常数跨越0。 |
| T1431 | E0376 | same_equation_local_solution | 同y'=y/x+tan(y/x)，须单列常角解并排除tan极点。 |
| T1432 | E0377 | same_equation_domain_caveat | 同Bernoulli方程，题面有x≠0或未显式说明；通解包含y≡0。 |
| E0073 | T0324 | same_goal_variant | 同f(x)=cos²(ax)求五阶导数。 |
| E0078 | T0572 | same_goal_variant | 同f(x)=x/3−x^{2/3}求下降区间，需注意x=0可导性。 |
| E0177 | T0576、E0169 | same_goal_variant | 同ln(1+x²)在0的99阶导数；必须按奇偶幂系数计算。 |
| E0376 | T1431 | same_equation_local_solution | 微分方程同T1431，须保留局部分支选择。 |
| E0377 | T1432 | same_equation_domain_caveat | 同Bernoulli方程；包含零解且分x正则区间。 |
| E0553 | T1458、E0305 | same_goal_variant | 同e^y dx+(xe^y−2y)dy=0求通解。 |
| E0727 | T1219 | same_goal_variant | 同z=arccos(x/y)求全微分，应限定实值且\|x/y\|<1。 |
| E0728 | T1220 | same_goal_different_evaluation_point_guard | 同x^y y^x在(1,1)全微分；E0452/T1169在(1,2)求值，不能合并。 |
| E0868 | T1388、E1018、E1036 | same_equation_domain_caveat | 同Euler方程，区别在是否明示x>0。 |
| E0873 | T1393 | same_general_solution_not_ivp | 通解题不等于T1444中给初值的唯一解题。 |
| E0901 | 前文依赖 | context_dependent_not_comparable | 只写承第16题的I(t)连续性，必须回看前置I的定义；与T0755/E0675无关。 |
| E0903 | 前文依赖 | context_dependent_not_comparable | 同一卷第16题的I(t)积分求值，必须回溯定义；E1452是逆函数题，并非同题。 |
| E1030 | T0550、T0629 | same_goal_variant | 同四次函数极大点。 |
| E1032 | E1014 | same_goal_variant | 同变上限积分∫_0^x\|e^t−1\|dt分x正负讨论。 |
| E1036 | T1388、E0868、E1018 | same_equation_domain_caveat | 同Euler方程，x=0是奇点，通解按开区间。 |
| E1058 | T1422、E1119 | same_goal_variant | 同y'=e^x+e^{x+y}，求解的定义域由变换后的分母决定。 |
| E1072 | T0385、E0645 | same_goal_variant | 同y=e^x+arctan x求逆函数导数。 |
| E1087 | T0554 | same_goal_variant | 正半轴xe^{1/x}最小点。 |
| E1091 | T0289 | same_goal_variant | 与E1072题面中e^x+arctan x只是加法调序，求逆函数导数。 |
| E1096 | T0291 | same_goal_variant | 同x^{sin(2x+1)}求微分。 |
| E1103 | T0555 | same_goal_variant | 同绝对值三次函数闭区间最大值。 |
| E1105 | T0557 | same_goal_variant | 同唯一正根证明。 |
| E1120 | T1423、E1059 | same_goal_variant | 同一阶Euler型初值问题x dy+(x−2y)dx=0, y(1)=0。 |
| E1136 | T0611 | same_goal_variant | 同拐点问题。 |
| E1150 | T1390 | same_equation_local_solution | 同分离变量方程；正切解仅局部存在。 |
| E1153 | T0688 | same_goal_variant | 同绝对值积分。 |
| E1158 | T0815 | same_goal_variant | 同幂曲线弧长。 |
| E1208 | T0945、E0490、T0908 | same_goal_broader_variant | 幂级数任务相同；T0908还要求全部阶导数，不能把T0908标为仅此子问。 |
| E1236 | T0702、T0737、E0364 | same_goal_variant | ∫x²e^x，短题与此前长题完全同文组有交叠，不应新计一道独立题。 |
| E1244 | T1404、T1427、E0372 | same_equation_domain_caveat | Euler方程通解保留x≠0或正负分支说明。 |
| E1245 | T1405、T1428、E0373 | same_goal_variant | 同常系数二元系统。 |
| E1247 | T1407、T1430、E0375 | same_goal_variant | 同复根二阶齐次方程。 |

## 二、禁止误合并的重点情形

- **T1393 ↔ T1444/E0668/E0689**（general_solution_vs_initial_value）：同一非齐次方程，但前者求通解、后者有y(0)=y'(0)=1，后者唯一解e^{2x}−xe^x。
- **E0728 ↔ E0452/T1169**（evaluation_point_differs）：相同x^y y^x，但一题在(1,1)而另题在(1,2)计算微分，答案不同。
- **E0903 ↔ E1452**（false_positive_generic_symbols）：I(t)含参积分与f^{-1}(1/x²)逆函数完全不同，之前公式近邻匹配绝非同题。
- **E0901 ↔ T0755/E0675**（false_positive_interval_only）：共同出现[0,+∞)但内容分别是I(t)连续性与积分Hardy型不等式。
- **T1404 ↔ T1427**（domain_scope_differs）：一题x>0、另一题x≠0；x<0积分常数需要另定。
- **T0002 ↔ T0020/T0021**（whole_vs_component）：整题有两个独立不等式子题，不能将T0002与某一个子题完全等同。
- **E1208 ↔ T0908**（extra_derivatives）：同幂级数，但T0908另求各阶导数，数学目标不全同。
- **E0374 ↔ T1429**（archival_wording_defect）：E0374将二阶标量常微分方程写作“方程组”，保留原文、标注待核而非擅自改题。

## 三、代表性数学复算与检查范围边界

- 一阶Bernoulli方程 `y'−6y/x=−xy²`：必须先列出零解；非零解 `y=8x⁶/(x⁸+8C)`，在各`x≠0`且分母不为0的连通区间成立。这是局部正则解族，不是一条跨零点的全局公式。
- 线性二阶 `y''−3y'+2y=e^x`：通解 `C₁e^x+C₂e^{2x}−xe^x`；加上`y(0)=y'(0)=1`后唯一解 `e^{2x}−xe^x`。不能把不同考核命令当成同一题。
- `z=arccos(x/y)` 的全微分须有 `y≠0` 与 `|x/y|<1`；不能把未说明的定义域作为任意实数域。
- 对单位球面`S`，`∬_S(x+1)² dS=∬_S x² dS+area(S)=4π/3+4π=16π/3`；这与相应槽位的题面目标一致。
- `x²y''−xy'−3y=0` 的解族在正负半轴上各为 `C₁x³+C₂/x`，系数在两个连通分量可分别取值。

上述是抽查的代表题目与条件验证，**不宣称**本批所有已分类条目的证明逐式重算或学校官方原卷逐页核验。

## 四、剩余工作

- 仍有 **102个短题槽**尚未逐一完成语义配对（其中包括需要前置卷内条件的题）。
- 整体独立原题数不可简单用3031减去703组、68组、89组或本轮关系数，候选集合存在重叠。
- 原先21项源题缺陷、GitHub Actions失败的PDF构建及整书逐页审阅均保持开放状态。

机读账本：[QA8题槽审查、条件差异与待核项目](../meta/qa8_short_unmatched_semantic_triage_2026-10-30.json)。
