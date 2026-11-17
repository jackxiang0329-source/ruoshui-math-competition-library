# Konhauser Problemfest 历年试题中文题意与解答

美国高校三人团体数学竞赛。每章按原卷保留题号，附中文题意和完整解答。

| 年份 | 题数 | 源码 |
| --- | ---: | --- |
| 1993 | 10 | [1993.tex](years/1993.tex) |
| 1994 | 10 | [1994.tex](years/1994.tex) |
| 1995 | 10 | [1995.tex](years/1995.tex) |
| 1996 | 10 | [1996.tex](years/1996.tex) |
| 1997 | 10 | [1997.tex](years/1997.tex) |
| 1998 | 10 | [1998.tex](years/1998.tex) |
| 1999 | 10 | [1999.tex](years/1999.tex) |
| 2000 | 10 | [2000.tex](years/2000.tex) |
| 2001 | 10 | [2001.tex](years/2001.tex) |
| 2002 | 10 | [2002.tex](years/2002.tex) |
| 2003 | 10 | [2003.tex](years/2003.tex) |
| 2004 | 10 | [2004.tex](years/2004.tex) |
| 2005 | 10 | [2005.tex](years/2005.tex) |
| 2006 | 10 | [2006.tex](years/2006.tex) |
| 2007 | 10 | [2007.tex](years/2007.tex) |
| 2008 | 10 | [2008.tex](years/2008.tex) |
| 2009 | 10 | [2009.tex](years/2009.tex) |
| 2010 | 10 | [2010.tex](years/2010.tex) |
| 2011 | 10 | [2011.tex](years/2011.tex) |
| 2012 | 10 | [2012.tex](years/2012.tex) |
| 2013 | 10 | [2013.tex](years/2013.tex) |
| 2014 | 10 | [2014.tex](years/2014.tex) |
| 2015 | 10 | [2015.tex](years/2015.tex) |
| 2016 | 10 | [2016.tex](years/2016.tex) |
| 2017 | 10 | [2017.tex](years/2017.tex) |
| 2018 | 10 | [2018.tex](years/2018.tex) |
| 2019 | 10 | [2019.tex](years/2019.tex) |
| 2020 | 10 | [2020.tex](years/2020.tex) |
| 2021 | 10 | [2021.tex](years/2021.tex) |
| 2022 | 10 | [2022.tex](years/2022.tex) |
| 2023 | 10 | [2023.tex](years/2023.tex) |
| 2024 | 10 | [2024.tex](years/2024.tex) |
| 2025 | 10 | [2025.tex](years/2025.tex) |
| 2026 | 10 | [2026.tex](years/2026.tex) |

## 编译

安装含 [ElegantBook](https://ctan.org/pkg/elegantbook) 和中文字体支持的 TeX Live。
在本目录用 XeLaTeX 编译两次。第二次更新目录。

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

当前合订版收录 1993–2026 年的 34 章共 340 题。已对照历年原卷完成全部 340 题的逐题复核，核对题设、证明、边界情形和计算。后续复核补充了部分题目的构造、模型条件和极限分类，也给出了 2008 年第 9 题的全部解、2010 年第 7 题的最大公因数分类和 2023 年第 9 题的完整概率分布。进一步复核补充了 1994 年第 4 题的最小周期、1995 年第 3 题的最长稳定时间、1997 年第 10 题的最短反例长度和 2024 年第 4 题的最大值证明。又补充了 2001 年第 7 题的全部最优布置、第 8 题的距离表实现条件，以及 2004 年第 3 题中下界不能取到且可任意逼近的证明。另给出了 2013 年第 5 题两种先手的精确判据、2016 年第 1 题的最短时间证明，以及 2020 年第 9 题各候选最小公倍数的解数。再补充了 2008 年第 7 题所有长度的点积分类、2012 年第 5 题的最少启动次数和 2024 年第 6 题的最短指令长度。2004 年 10 题已按学院留存的完整试卷收录，其中第 10 题末段取自原 PDF 的文字层。2012 年依据麦卡莱斯特学院公开文件目录中找到的原卷及参考解答收录。又穷尽了 1996 年第 2 题的多重集，证明了 2021 年第 9 题的最少清空步数，并列出了 2023 年第 5 题的全部最优面额组合。合订版已用 TeX Live 2025、ElegantBook 4.7 和 XeLaTeX 连续编译两次，生成 130 页 PDF，单页目录含 34 个年度条目。精简安装需补齐模板所用的中文字体、`newtx`、`tex-gyre`、`bbding`、`adforn`、`fixtounicode` 与 `biblatex` 等依赖。

[麦卡莱斯特学院历年试题档案](https://www.macalester.edu/mscs/studentopportunities/competitions/konhauserproblemfest/)。
各章开头另有对应原卷链接。
