# 清华 × 北大数学合订本：唯一 PDF 编译与质检

唯一正式源码：`pku-thu-calculus/book/main.tex`。唯一正式 PDF：由该文件双轮 XeLaTeX 编译形成的 `main.pdf`。**不生成、不交付独立年份分册作为正式结果。**

当前源码含1500道专题题及完整解答、29套按原题序重新排版的整卷（共625个解答条目）；2007年11月清华一元微积分期中21题、2008年11月一元微积分期中22题、2010年11月微积分A(1)期中21题（22个分问解答）以及第2轮8套与第3轮11套历史卷均直接位于主文件第二编。114道原创训练题并非两校真题。历史来源登记不代表试卷全部完成转录。

严格分级：来源登记、原题逐页核验、数学重述、独立解答、章节归类核查、合订主书源码结构检查、完整PDF实编译、PDF页面视觉校验、数学二次审校，必须单独记录。不得把2007年独立卷的既往编译记录当作总合订本PDF已通过。

运行：
```bash
python3 pku-thu-calculus/scripts/qa_book.py --source-only
cd pku-thu-calculus/book
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
cd ..
python3 scripts/qa_book.py
```
GitHub Actions统一入口：`.github/workflows/pku-thu-calculus-build.yml`；成功后下载单一 `PKU-THU-calculus-complete-book` artifact。未见成功记录前不得宣称PDF验收完成。

## 大体积主文件说明
当前主书已超过 GitHub Contents API 的1 MiB单文件内容响应阈值；该接口可返回空 `content`，**不能据此判断主书为空或被删除**。维护者应先读取仓库递归树中的 `pku-thu-calculus/book/main.tex` blob SHA，再使用 `GET /repos/jackxiang0329-source/ruoshui-math-problem-archive/git/blobs/<sha>` 或 git clone 获取完整源码。后续所有轮次仍只向这一本主书合并，不另建独立卷文件。第3/6轮源码已恢复29个独立试卷章节及625份解答。合订PDF成功编译前，不允许宣称PDF已完成。
