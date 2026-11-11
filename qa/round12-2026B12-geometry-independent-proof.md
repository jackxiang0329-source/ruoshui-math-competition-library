# 2026 全国高中数学联赛 B 卷加试第 12 题：独立长度证明及源图风险

## 题目版本与来源限制

此证明逐条基于本库现有 2026-B12 的独立中文题面：
单位圆 \(\Omega\) 的直径 \(PR\)，中点 \(H\) 位于 \(PO\)，
\(T\in OR\) 且 \(TR=1/3\)，\(TQ\perp PR\)；
圆周上的 \(S\) 使 \(RS=TQ\)；弦 \(PS\) 上的 \(M,N\)
满足 \(OM\parallel TN\parallel RS\)；
圆上 \(K\) 满足 \(PK=PM\)，\(P\) 点圆切线上的 \(L\) 满足 \(PL=MN\)；
弦 \(RK\) 上 \(C\) 满足 \(RC=RH\)，线段 \(RL\) 上 \(D\) 满足 \(CD\parallel KL\)。

[公开作者对该题的数学条件及尺规作图结构的讨论](https://www.encifanggen.com/article/h_605d9b3d38946d60)
提供了文本层面的交叉参照，但**并非正式考试原卷扫描**。
本轮没有取得可重新查看的原卷 B 卷加试第 12 题高清图像；
故这里不能把 B12 标为来源图像首核或最终严格验收通过。

## 长度追踪：从单位圆到相似三角形

**1. 起始圆的两条弦。**
\(PR=2\)，\(OR=1\)，\(OT=OR-TR=2/3\)，
由直角三角形 \(OTQ\)：
\[
TQ^2=1-OT^2=1-\frac49=\frac59.
\]
又 \(RS=TQ\)，且 \(PR\) 为直径，
所以 \(\angle PSR=90^\circ\)；勾股定理给出
\[
PS^2=PR^2-RS^2=4-\frac59=\boxed{\frac{31}{9}}.
\]

**2. 两组平行线求分段比例。**
在 \(\triangle PRS\) 中，\(O\) 是 \(PR\) 的中点，
且 \(OM\parallel RS\)，从而
\[
PM=\frac{PS}{2}.
\]
再利用 \(TN\parallel RS\) 和
\[
\frac{PT}{PR}=\frac{PO+OT}{PR}
=\frac{1+2/3}{2}=\frac56,
\]
可知 \(PN=5PS/6\)。因此
\[
MN=PN-PM=\frac{PS}{3}.
\]

**3. 两个直角三角形。**
\(PK=PM=PS/2\)，而 \(K\) 在以 \(PR\) 为直径的圆上；
故 \(PK\perp RK\)，
\[
RK^2=PR^2-PK^2=4-\frac14PS^2
=4-\frac{31}{36}=\boxed{\frac{113}{36}}.
\]
切线 \(PL\perp PR\)，且 \(PL=MN=PS/3\)，于是
\[
RL^2=PR^2+PL^2=4+\frac19PS^2
=4+\frac{31}{81}=\boxed{\frac{355}{81}}.
\]

**4. 最后一次相似。**
\(H\) 为 \(PO\) 的中点，故 \(RH=RO+OH=3/2\)。
题设 \(RC=RH=3/2\)，且 \(CD\parallel KL\)，
使 \(\triangle RCD\sim\triangle RKL\)，因而
\[
\frac{RD}{RL}=\frac{RC}{RK}=\frac{3/2}{RK}.
\]
由此
\[
RD^2=RL^2\frac{(3/2)^2}{RK^2}
=\frac{355}{81}\cdot\frac94\cdot\frac{36}{113}
=\boxed{\frac{355}{113}},
\qquad
\boxed{RD=\sqrt{\frac{355}{113}}}.
\]
因 \(RD\) 是长度，所以取正平方根。

## 精确计算与终验界限

四个关键平方量
\(TQ^2=5/9\)、\(PS^2=31/9\)、
\(RK^2=113/36\)、\(RL^2=355/81\)
和 \(RD^2=355/113\) 已用有理数分数精确计算再验证，
非小数值拟合。可使用仓库中
scripts/check_round12_2026B_independent_math.py
进行独立自动一致性回归。

**当前结论仅为本库B12既有数学条件下的完整推导**；
此前TikZ示意仍未与原卷官方高清图最终逐点校对，
全册XeLaTeX / Actions / PDF输出尚未完成严格验收。
不升级 source_image_first_pass，不升级 final_approved。

## 2026-11-12：B12示意图从近似小数改为精确坐标

原独立TikZ图使用Q/S/K/M/N/L/C/D多处小数近似，不能严格满足圆方程、平行与共点关系。以三倍绘图单位（绘图圆半径3，对应题设圆半径1）设置P=(-3,0)、R=(3,0)、T=(2,0)，重构Q=(2,-sqrt(5))、S=(13/6,sqrt(155)/6)、K=(-41/24,sqrt(3503)/24)、M=(-5/12,sqrt(155)/12)、N=(47/36,5sqrt(155)/36)、L=(-3,-sqrt(31)/3)、C=(3-3sqrt(113)/8,3sqrt(31)/8)、D=(3-54/sqrt(113),-3sqrt(31)/sqrt(113))。以SymPy对圆周、垂直、平行、等长、切线、点位及最终RD平方值等19项约束作精确符号验证，所有等式残差为0，C及D的分点比例均为9/sqrt(113)，介于0与1之间。修改后的TikZ单页XeLaTeX编译退出码0、生成1页PDF并实际目视检查。回归脚本另含可在Python标准库运行的同构数值防回归检查。原卷高清图来源、点位选侧、整册编译及许可终验仍不通过；不改变任何source_image_first_pass或final_approved标记。参考原题数学文字独立核对：https://www.encifanggen.com/article/h_605d9b3d38946d60 。
