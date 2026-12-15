# 国际大学生数学竞赛（IMC）

[主入口](main.tex)。现有1994–2026年试题及解答正文按年代分组，正式正文未作改动。旧原始文本目录仍可通过[整理前快照](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/tree/f5914a26f004a7ab642076b3489b1cc996feb414/competitions/%E5%9B%BD%E9%99%85/IMC-%E5%9B%BD%E9%99%85%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B)查看。

## 原始文本资料包

95份原文集中为8份 UTF-8 JSON 资料包，包含完整原文、原路径、字节数和 Git blob SHA-1。已对原文逐字节核验，未丢弃换行或字符。

| 资料包 | 原文件数 | 文件名范围 |
| --- | ---: | --- |
| [sources-01.json](sources-01.json) | 12 | imc1994.txt — imc2001-day1.txt |
| [sources-02.json](sources-02.json) | 12 | imc2001-day2.txt — imc2007-day1-solutions.txt |
| [sources-03.json](sources-03.json) | 12 | imc2007-day2-solutions.txt — imc2012-day2-questions.txt |
| [sources-04.json](sources-04.json) | 12 | imc2012-day2-solutions.txt — imc2015-day2-questions.txt |
| [sources-05.json](sources-05.json) | 12 | imc2015-day2-solutions.txt — imc2018-day2-questions.txt |
| [sources-06.json](sources-06.json) | 12 | imc2018-day2-solutions.txt — imc2021-day2-questions.txt |
| [sources-07.json](sources-07.json) | 12 | imc2021-day2-solutions.txt — imc2024-day2-questions.txt |
| [sources-08.json](sources-08.json) | 11 | imc2024-day2-solutions.txt — marking_schemes_day2.txt |

在仓库根目录运行 `python tools/source_bundles.py --project IMC` 校验；加 `--list` 列出原路径，加 `--restore 恢复目录` 原样恢复到指定目录。亦可在 JSON 中检索原文件名和正文。
