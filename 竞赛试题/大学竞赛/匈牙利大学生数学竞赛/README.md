# 匈牙利大学生数学竞赛（施魏策尔竞赛）

- [中文合订源码](%E5%8C%88%E7%89%99%E5%88%A9%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B.tex) · [现有 PDF](%E5%8C%88%E7%89%99%E5%88%A9%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B.pdf)
- 正文覆盖 1992—2025 年，34 个年度章节，按原来新至旧顺序排列，保留完整性状态标签；1987 年原始资料单独保存。
- 原始资料集中于 `原始资料/`，按年份、原文试题、英文试题、原文题解及文件格式命名。旧中文总稿、2012 年另稿、OCR 图片及未分类插图均保留，不认定为重复。
- `python build.py`：运行 XeLaTeX 两遍，成功后替换 PDF。现有 PDF 仅改名，未重新编译。
- `python download.py`：按原站点文件名下载，保存为规范中文文件名。
- `python extract.py 2024`：提取指定年份 PDF 文本（需 pypdf，会更新对应提取文本）。
- `python qc.py`：扫描合订正文，生成 _qc.txt。
- 原有 diag.py、fix2009.py 是针对旧年度单文件的诊断/一次性修复脚本，不适用合订正文，保留在[迁移前 Git 版本](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/4de27730fc1c09bc1930413b1d01e16771d75f14/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8C%88%E7%89%99%E5%88%A9%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%94%9F%E6%88%90)中，不再次执行。维护脚本已进行路径调整，尚未实际运行验证。
