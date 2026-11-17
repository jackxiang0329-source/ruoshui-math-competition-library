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
| 2004 | 3 | [2004.tex](years/2004.tex)（官网选录，第 1–3 题） |
| 2005 | 10 | [2005.tex](years/2005.tex) |
| 2006 | 10 | [2006.tex](years/2006.tex) |
| 2007 | 10 | [2007.tex](years/2007.tex) |
| 2008 | 10 | [2008.tex](years/2008.tex) |
| 2009 | 10 | [2009.tex](years/2009.tex) |
| 2010 | 10 | [2010.tex](years/2010.tex) |
| 2011 | 10 | [2011.tex](years/2011.tex) |
| 2012 | — | 官网档案未附原卷 |
| 2013 | 10 | [2013.tex](years/2013.tex) |
| 2014 | 10 | [2014.tex](years/2014.tex) |
| 2015 | 10 | [2015.tex](years/2015.tex) |
| 2016 | 10 | [2016.tex](years/2016.tex) |
| 2017 | 10 | [2017.tex](years/2017.tex) |
| 2018 | 10 | [2018.tex](years/2018.tex) |
| 2019 | 10 | [2019.tex](years/2019.tex) |
| 2020 | 10 | [2020.tex](years/2020.tex) |

## 编译

安装含 [ElegantBook](https://ctan.org/pkg/elegantbook) 和中文字体支持的 TeX Live。
在本目录用 XeLaTeX 编译两次。第二次更新目录。

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

当前合订版收录 1993–2020 年已核验的 27 章共 263 题。2004 年收录官网选录的第 1–3 题，2012 年仍待补原卷。合订版已用 TeX Live 2025、ElegantBook 4.7 和 XeLaTeX 连续编译两次，生成 88 页 PDF 和 27 个年度目录条目。精简安装需补齐模板所用的中文字体、`newtx`、`tex-gyre`、`bbding`、`adforn`、`fixtounicode` 与 `biblatex` 等依赖。

[麦卡莱斯特学院历年试题档案](https://www.macalester.edu/mscs/studentopportunities/competitions/konhauserproblemfest/)。
各章开头另有对应原卷链接。
