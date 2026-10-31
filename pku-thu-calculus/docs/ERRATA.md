# 数学勘误：T1268 旋度推导的错误中间式

- 日期：2026-10-31。
- 源文件：`book/02-topics-advanced.tex`，题槽 T1268；完全同文伙伴 E0138 位于 `book/03-exams-historical.tex`。
- 性质：**旧版书稿有一行错误中间等式；现行正文已修正，最终答案不变**。
- 校方原始 PDF 尚无新增逐页核验记录，不能认定错误来自校方参考答案还是第三方整理环节。本勘误只针对历史 TeX 版本。

令
\[
R=x^2+y^2,\quad P=\frac{xR^\lambda}{y},\quad Q=-\frac{x^2R^\lambda}{y^2}, \qquad y>0.
\]

整理前版本 T1268 写成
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

现行书稿已删除错误中间公式，只保留正确逐项求导；历史版本及原始 QA blob SHA 作为审计证据留存在归档分支，不以当前书稿的 blob SHA 冒充历史 SHA。

证据：[原始逐题复核证据](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/archive/pku-thu-calculus-evidence-2026-10-31/pku-thu-calculus/meta/qa55_stage03_11_exact_body_mates_independent_math_2026-10-31.json)。
