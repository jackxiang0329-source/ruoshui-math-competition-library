# 匈牙利施魏策尔大学生数学竞赛

[主入口](main.tex) · [历史中文总稿（原始资料）](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/ea8f1c96c53317b91ec3d4d7c98578c7809ce15c/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8C%88%E7%89%99%E5%88%A9%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%9F%E5%A7%8B%E8%B5%84%E6%96%99/1992-2000-%E4%B8%AD%E6%96%87%E8%AF%95%E9%A2%98%E4%B8%8E%E9%A2%98%E8%A7%A3%E5%8E%9F%E7%A8%BF.md) · [本库历史快照](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/blob/759a942f2ecccd40370147a0302e2538910d6bad/competitions/%E6%B5%B7%E5%A4%96/Schweitzer-%E5%8C%88%E7%89%99%E5%88%A9%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/historical-1992-2000.md)

34个年度正文按原先从新到旧的顺序合为4份年代文件；完整性标签原样保留。模板、封面和 Logo 保持原字节。旧本地目录和两份一次性诊断/修补脚本归档于[整理前快照](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/tree/f5914a26f004a7ab642076b3489b1cc996feb414/competitions/%E6%B5%B7%E5%A4%96/Schweitzer-%E5%8C%88%E7%89%99%E5%88%A9%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B)。

在本目录运行 `python build.py` 构建，`python qc.py` 生成静态质检报告；`download.py`、`extract.py 年份` 使用相对路径 raw-pdf/、raw-text/。原稿引用的公众号图片不在仓库，现仅在图片存在时插入。原有 SimSun/SimHei 字体依赖未更改。本轮未实跑 XeLaTeX 或这些脚本。

## 原始文本资料包

67份原文集中为6份 UTF-8 JSON 资料包，包含完整原文、原路径、字节数和 Git blob SHA-1。已对原文逐字节核验，未丢弃换行或字符。

| 资料包 | 原文件数 | 文件名范围 |
| --- | ---: | --- |
| [sources-01.json](sources-01.json) | 12 | t_1987_p.txt — t_2003_e.txt |
| [sources-02.json](sources-02.json) | 12 | t_2003_p.txt — t_2009_s.txt |
| [sources-03.json](sources-03.json) | 12 | t_2010_e.txt — t_2013_s.txt |
| [sources-04.json](sources-04.json) | 12 | t_2014_e.txt — t_2017_s.txt |
| [sources-05.json](sources-05.json) | 12 | t_2018_e.txt — t_2022_e.txt |
| [sources-06.json](sources-06.json) | 7 | t_2022_p.txt — t_2025_sol.txt |

在仓库根目录运行 `python tools/source_bundles.py --project Schweitzer` 校验；加 `--list` 列出原路径，加 `--restore 恢复目录` 原样恢复到指定目录。亦可在 JSON 中检索原文件名和正文。

## 2026-12-14 重复历史稿整理

`historical-1992-2000.md` 与综合题库原始资料中的1992—2000中文原稿逐字节相同（Git blob `30a02e1e8af704ffb156b4094f1c76d875ba38b1`，70,761字节）。本库主分支不再保存重复正文；通过上述固定链接可在本库历史中恢复，或查看原始资料库的同一版本。现行编译入口及四份年代正文不变，合计34个年度章节；原文资料包、维护脚本、模板、图像全部保留。此项不意味着两库所有赛事正文已完成合并或数学终审。
