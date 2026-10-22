# 长期记忆

## 编译环境（Windows MiKTeX）

- **xelatex** 编译中文数学 LaTeX，编译两次生成目录
- **模板**：elegantbook.cls（多伦多大学数学竞赛试题项目中有副本可复用）
- **常用宏包**：amsmath、amssymb、amsfonts、tikz、xcolor、tcolorbox、booktabs、graphicx、geometry、siunitx、pgfplots
- **环境问题**：Windows PowerShell 对中文路径编码有问题（GBK 解析），但 Python `-X utf8` 标志运行正常；命令行参数传递中文路径会失败，**用相对路径**。
- **字体警告**："not checked for updates" 是 MiKTeX 提示，不是错误。

## 翻译项目：基辅国立大学本科数学竞赛

- **源文件**：`C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\原版内容\图书翻译\Problem Books in Mathematics\Undergraduate Mathematics Competitions (1995–2016).pdf`
- **项目目录**：`C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\基辅国立大学数学竞赛\`
- **结构**：Part I 试题（按年份 chapter）+ Part II 解答（按年份 chapter）
- **范围**：**全书 1995–2026 年已全部翻译完成**（含延续竞赛）。原书 1995-2016（22 年）+ 延续 2017-2026（AoPS 竞赛）。
  - 1995-2016 原书：1995-2000 共 77 题、2001-2005 共 82 题、2006-2010 共 90 题、2011-2016 共 92 题 + 完整解答
  - 2017-2026 延续：2017、2018 仅试题（无解答）；2019-2022 试题+解答（解答原为乌克兰语，用 GLM-OCR 识别后翻译）；2023-2026 试题+英文解答
  - **最终 172 页 PDF**，编译 0 错误/0 Missing/0 Overfull/0 Underfull
- **源材料**：AoPS 社区 c818084（KyivMechmatCompetition），英文试题 PDF 与乌克兰语解答 PDF 存于 `_source/`
- **GLM-OCR 用法**：ocr_image MCP 工具可直接传入 PDF 路径识别乌克兰语数学文本（含 LaTeX 公式），输出乌克兰语，需人工翻译成中文
- **TikZ 图绘制**：elegantbook.cls 已自动加载 tikz（背景、计算、阴影、定位、适配库），无需额外 usepackage
- **PDF 几何图重绘原则**：用 TikZ coordinate/plot/draw 绘制矢量图，避免图片；用占位符替换 `\textbf{图 X\quad 描述}` 为 `\begin{center}\begin{tikzpicture}...\end{tikzpicture}\end{center}`

## 翻译注意事项

- **PDF 分数排版提取陷阱**：`2x = 2/(3x2+1) + 1/(3x+1)` 之类排版混乱的方程，**先看解答反推**，再修正题目（用 f(具体值)=0 验证）。常见陷阱：上标丢失（`2^x`→`2x`、`a^{sin x}`→`a sin x`）、嵌套根式→分数乱码。
- **write_to_file 大文件写空**：单次写入超大 .tex（约 >10KB）会失败（0 字节）。**分小块写入**，后半用 replace_in_file 追加。
- **插图处理**：原书有插图时（如第 7、8 题的几何图），用文字描述代替，不重画 TikZ。
- **Putnam 引用题**：题目部分保持"See Putnam..."引用，解答部分给出完整解法（与原书一致）。
- **章节合并年份**：每章一个 chapter（`\chapter{1995 年}`），不分子节（用 `\section*{一、二年级题目}` 和 `\section*{三、四年级题目}`）。
