# 普特南数学竞赛（Putnam）

- [完整试题与解答](main.tex)（1995–2025，31年各一章试题、一章解答）
- [仅试题](problems-only.tex) · [仅解答](solutions-only.tex)：共用同一套正文。
- [PTN 1938–2007 专书](../PTN-美国大学生数学竞赛/1938-2007-ElegantBook/README.md)：独立来源和进度，仍在原路径维护。
- 31份原始解答文本归入资料包，原路径可恢复。
- 62份旧版 prob_tex、res_tex 未被三个现行入口引用，保存在[整理前固定快照](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/tree/1dd16fb272f596580b0b7e66eb5caa9267b32d2e/competitions/%E6%B5%B7%E5%A4%96/Putnam-%E6%99%AE%E7%89%B9%E5%8D%97%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B)，不宣称与现行稿逐字等同。

正式正文按年代合并，原文件名和 Git blob 标记均保留。编译时在本目录用 XeLaTeX / latexmk；本轮未进行实际编译验收。

## 原始文本资料包

31份原文集中为3份 UTF-8 JSON 资料包，包含完整原文、原路径、字节数和 Git blob SHA-1。已对原文逐字节核验，未丢弃换行或字符。

| 资料包 | 原文件数 | 文件名范围 |
| --- | ---: | --- |
| [sources-01.json](sources-01.json) | 11 | 1995s.txt — 2005s.txt |
| [sources-02.json](sources-02.json) | 10 | 2006s.txt — 2015s.txt |
| [sources-03.json](sources-03.json) | 10 | 2016s.txt — 2025s.txt |

在仓库根目录运行 `python tools/source_bundles.py --project Putnam` 校验；加 `--list` 列出原路径，加 `--restore 恢复目录` 原样恢复到指定目录。亦可在 JSON 中检索原文件名和正文。
