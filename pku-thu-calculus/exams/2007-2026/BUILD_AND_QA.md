# 清华 × 北大数学合订本：5份 TeX 源码，1份完整 PDF

正式入口：`pku-thu-calculus/book/main.tex`。按顺序引用 `01-topics-foundations.tex`、`02-topics-advanced.tex`、`03-exams-historical.tex`、`04-exams-current.tex`，**只有 main.tex 可作为独立主文档编译**。书籍总计1500题专题题解、47套整理卷、990份卷内解答。所有源文档身份、第三方认证限制、数学二审状态保持原有等级。

新增专题题请在01、02文件的对应章节插入；早年卷在03中编辑；2013年至今及年份待考卷在04中编辑，**务必放在 `\\part{查卷说明与资料汇总}` 之前**。不要创建第六份 TeX 文件，也不要单独编译试卷 PDF。新增后同步更新来源信息与题解计数断言。

验证命令：

```bash
python3 pku-thu-calculus/scripts/qa_book.py --source-only
python3 pku-thu-calculus/scripts/qa_exam_archive.py
cd pku-thu-calculus/book
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
cd ..
python3 scripts/qa_book.py
```

完整 PDF 仍使用 GitHub Actions `.github/workflows/pku-thu-calculus-build.yml` 提供的 `main.pdf`，监听任何 `book/*.tex` 变更。首次多文件拆分已逐字重组比对，完全等于旧版源码（拆分前 commit `f250d63b5e529c4a6e7f31aa63ff05681fff758b`）；但**源码一致性不等于实际 XeLaTeX/PDF 或专家数学二审已经完成**。
