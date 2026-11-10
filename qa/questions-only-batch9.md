# 纯试题册 · 第 9/10 批（2013—2016 年）转录与质检记录

日期：2026-11-10

## 书目来源与本批实际题量

原始依据：**S2**，用户上传《2003—2022 年全国高中数学联赛.pdf》（文件实际 391 页）。
以书内年份标题、题目编号为准；本批未使用原书“解答”部分拼凑试题，也未额外添加答案或解析。

| 年份 | S2 PDF 页序 | 原书印刷页 | 一试题数 | 二试题数 | 合计 |
| --- | --- | --- | ---: | ---: | ---: |
| 2013 | 185—187（187页下半开始解答） | 170—172 | 11 | 4 | 15 |
| 2014 | 196—198（198页下半开始解答） | 181—183 | 11 | 4 | 15 |
| 2015 | 210—212（212页下半开始解答） | 195—197 | 11 | 4 | 15 |
| 2016 | 222—224（224页下半开始解答） | 207—209 | 11 | 4 | 15 |
| **本批新增** | | | **44** | **16** | **60** |

原书各年题号分别为13.1—13.15、14.1—14.15、15.1—15.15、16.1—16.15。
纯试题书中采用 2013-01—2013-15 等稳定编号，全部包含独立的 rsproblem 环境。

累计纯试题册：**584 道**（本批60道新转录；此前524道沿用，不重复计数）。
分年 LaTeX 路径：tex/questions/2013.tex、2014.tex、2015.tex、2016.tex，
并由 main-questions.tex 按年份引入；原有带解析的 tex/years/ 未变更。

## 逐题仍需终校的17项

| ID | PDF页 | 状态 | 终校关注点 |
| --- | --- | --- | --- |
| 2013-07 | 185 | needs_original_notation_check | 嵌套根式 $\sqrt y$、$\sqrt{x-y}$ 及系数4、2 的位置 |
| 2013-12 | 186 | needs_figure_comparison | 弦 AB 三等分点 E、F，弧上点 P 与交点 C、D 的圆内点序 |
| 2013-15 | 187 | needs_original_notation_check | n<2^k 及“存在2k个不被n整除的整数”的数量词 |
| 2014-06 | 196 | needs_original_notation_check | 三个线段绝对值等式的系数3、4与两焦点编号 |
| 2014-09 | 197 | needs_figure_comparison | 抛物线双切线、切点弦、P、Q、R、O的平面位置 |
| 2014-13 | 197—198 | needs_figure_comparison | 外接圆切线 BD、CE、交点F/G、M/N；证明 AM=AN 跨页 |
| 2014-14 | 198 | needs_original_notation_check | 对任意两个非空子集的交中最小元素与两个子集最大元素均不同的完整量词 |
| 2015-03 | 210 | needs_original_notation_check | 递推 $z_{n+1}=\overline{z_n}+1+ni$ 中共轭号、n的系数 |
| 2015-06 | 210 | needs_original_notation_check | 区域两因式 $(|x|+|3y|-6)(|3x|+|y|-6)\le0$ 的绝对值范围 |
| 2015-10 | 211 | needs_original_notation_check | 六个两两乘积的有理数集合，含 -24、-2、-3/2、-1/8、1、3 |
| 2015-14 | 211 | needs_figure_comparison | 两圆 O、Ω 的相交点、弧 P、K、D、E、F 的相对位置 |
| 2015-15 | 211—212 | needs_original_notation_check | 幂指数 $(k-1)n+1$ 与阶乘分式 $(kn)!/n!$，题目跨页 |
| 2016-02 | 222 | needs_original_notation_check | 复数 z、w 两个乘式的共轭标记及系数2 |
| 2016-03 | 222 | needs_original_notation_check | 三个对数底数u、v、w与原式中的复合真数vw |
| 2016-11 | 223 | needs_figure_comparison | 抛物线、圆C1/C2与 x轴、直线 OP 和P/Q/F的精确关系 |
| 2016-13 | 224 | needs_figure_comparison | X、B、C、Y顺次排列，外心O1/O2与交点U/V的几何图 |
| 2016-15 | 224 | needs_original_notation_check | 向上取整 $\lceil p a_{n-1}/n\rceil$ 与整除关系 $n\mid(pa_{n-1}+1)$ |

上述为显式记录的终校风险，并不代表其余43道已经完成出版级终校。
原图未完全复刻的题目附 S2 精确页码，不能把图形来源说明误作完整题图。

## 已完成的结构操作

- 60 道题全部直接提交 GitHub；无本地-only 成品。
- 原卷一试11题、二试4题；年份唯一 ID 从 YYYY-01 顺序编号到 YYYY-15。
- 全部原题只在 tex/questions/ 里；不含 rssolution 或 rsanswer。
- 统一更新 main-questions.tex、data/question-only-index.csv、data/question-only-batches.csv 和 README.md。
- 带解析历史档案 tex/years/ 未修改。
- 最终以 GitHub 远端的 CSV/TeX 一致性检查结果为准，需和云端XeLaTeX编译是否成功分开陈述。

## 下一阶段

第 **10/10 批：2017—2021 年**（按上传原书实际上限；不臆造书中缺少的2022年题目）。
继续仅录试题，不录答案与解析；完成后可对全册实施一次针对原图、符号、缺失条件及 PDF 构建的统一严格质检。
