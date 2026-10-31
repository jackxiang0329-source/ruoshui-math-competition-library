# QA55 重要数学勘误：T1268 原书旋度中间式不恒等

- 日期：2026-10-31。
- 源文件：`book/02-topics-advanced.tex`，题槽 T1268；完全同文伙伴 E0138 位于 `book/03-exams-historical.tex`。
- 性质：**现存原书推导中某行数学等式错误，但后续重新逐项求导和最终答案正确**。
- 校方原始 PDF 本阶段未重新打开，不能认定该行是否来自原始参考答案，还是整理阶段引入。数学勘误只针对当前仓库的 TeX。

令
\[
R=x^2+y^2,\quad P=\frac{xR^\lambda}{y},\quad Q=-\frac{x^2R^\lambda}{y^2}, \qquad y>0.
\]

T1268 现存档开头写成
\[
Q_x-P_y=-(1+2\lambda)\frac{xR^\lambda}{y^2}
-2\lambda\frac{xR\,R^{\lambda-1}}{y^2}.
\]
这不是未合并的等价式，因为右端实际等于
\[
-(1+4\lambda)\frac{xR^\lambda}{y^2}
\]
（在通常非退化参数下与真旋度不同）。

**准确逐项计算**
\[
P_y=-\frac{xR^\lambda}{y^2}+2\lambda xR^{\lambda-1},\qquad
Q_x=-\frac{2xR^\lambda}{y^2}-\frac{2\lambda x^3R^{\lambda-1}}{y^2}.
\]
所以
\[
\begin{aligned}
Q_x-P_y
&=-\frac{xR^\lambda}{y^2}
-2\lambda xR^{\lambda-1}\left(1+\frac{x^2}{y^2}\right)\\
&=-(1+2\lambda)\frac{xR^\lambda}{y^2}.
\end{aligned}
\]

令其在整个开半平面上恒零得 \(\lambda=-\frac12\)。反向在此参数下旋度恒零，而上半平面 \(y>0\) 单连通，故保守。即**最终答案 \(\lambda=-1/2\) 正确，错误只在前置“未完全合并”中间公式**。

E0138 的当前归档使用正确逐项求导，没有上述多出来的一项。

建议未来有计划地修订 TeX 时，直接删去 T1268 的错误首行，将上述正确逐项推导作为唯一旋度证明。但目前四份原书的 Git blob SHA 已被 QA10—QA55 历史证据引用，**本轮不直接更动源 TeX，以免旧历史 SHA 和文本快照失配**；应在原书修改事务同时进行源 SHA 迁移和旧证据历史冻结说明。

证据：[QA55 第三阶段逐题独立复核](../meta/qa55_stage03_11_exact_body_mates_independent_math_2026-10-31.json)。
