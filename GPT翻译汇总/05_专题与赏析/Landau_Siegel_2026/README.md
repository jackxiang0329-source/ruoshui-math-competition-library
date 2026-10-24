# Landau–Siegel 例外零点的排除（2026）
 
四页 A4 中文数论讲义，包含 Landau–Siegel 零点问题的历史背景、2026 年新证明的核心方法及参考文献。文稿已进行术语、中文行文、数学推导抽样与排版质检。
 
## 文件
 
- `Landau_Siegel_四页A4_术语统一美化定稿.pdf`：可直接阅读与打印的四页成品（编译成功后归档）。
- `Landau_Siegel_四页A4_术语统一美化定稿.tex`：XeLaTeX 完整可编辑源码。
- `Landau_Siegel_全文质检报告.md`：逐项记录术语、行文、公式与排版检查。
- `Landau_Siegel_四页A4_源码PDF及质检报告.zip`：PDF、源码、质检记录和编译说明的归档包（编译成功后归档）。
 
## 编译
 
需安装 XeLaTeX/latexmk，及 `ctex`、`unicode-math`、`tcolorbox`、`titlesec` 等宏包；字体依赖 TeX Gyre Termes、STIX Math、Noto Serif CJK SC、Noto Sans CJK SC。
 
```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error Landau_Siegel_四页A4_术语统一美化定稿.tex
```
 
生成的 PDF 应为 **A4、4 页**。GitHub Actions 的 `Build Landau–Siegel PDF` 工作流设计为在源码更新后复编，检查页数并将 PDF 与 ZIP 归档入库；**是否实际生成请以仓库目录中的文件和 Actions 运行结果为准**。如 Actions 无法运行，可在本地编译后通过 GitHub 网页的 `Add file → Upload files` 上传 PDF 与 ZIP。
 
## 内容说明
 
本讲义是基于公开研究论文的中文证明思路导读，**不是独立的完整证明**；引用的技术引理及其适用条件应以作者原论文为准。文献链接列于 PDF 最后一页。
