# 基辅大学数学竞赛

[主入口](main.tex)。32份试题年度和30份解答年度按年代合并为8份，原稿没有2017、2018年解答文件，不补造缺失内容。18份原始文本完整归入资料包，原路径可恢复。原有本机绝对路径的记忆更新脚本及分章原件保留在[整理前快照](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/tree/73278400f6891b6761eff6539ba3add386e93539/competitions/%E6%B5%B7%E5%A4%96/Kyiv-%E5%9F%BA%E8%BE%85%E5%A4%A7%E5%AD%A6%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B)。此次未实际重新编译。


## 原始文本资料包

18份原文集中为2份 UTF-8 JSON 资料包，包含完整原文、原路径、字节数和 Git blob SHA-1。已对原文逐字节核验，未丢弃换行或字符。

| 资料包 | 原文件数 | 文件名范围 |
| --- | ---: | --- |
| [sources-01.json](sources-01.json) | 9 | 2017_comp2017.txt — 2022_mechmat2022.txt |
| [sources-02.json](sources-02.json) | 9 | 2022_mm22ol.txt — 2026_solutions_en.txt |

在仓库根目录运行 `python tools/source_bundles.py --project Kyiv` 校验；加 `--list` 列出原路径，加 `--restore 恢复目录` 原样恢复到指定目录。亦可在 JSON 中检索原文件名和正文。
