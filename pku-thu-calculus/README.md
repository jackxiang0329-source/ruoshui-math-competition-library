# 北大 × 清华｜高等数学与微积分历年试题题解（统一合订本）

> 本项目只有一套正式读者成品：`book/main.tex` 及据此生成的 `main.pdf`。每份历年试卷均**直接并入合订本正文**，不独立开册、不另外发布分卷 PDF。非两校官方出版。

## 唯一阅读入口

- **[总合订本 LaTeX](book/main.tex)**：现含1500道专题题及对应解答，第二编按原卷题序收录8套公开来源试卷、162个独立解答条目；第三编为汇总来源与收录说明。
- **[历年真题收录总表](exams/2007-2026/README.md)**：2007—2026来源发现、整卷转录和缺档状态。此表仅作内部追踪，不能当作已完成卷数。
- **[统一 PDF 编译](../../actions/workflows/pku-thu-calculus-build.yml)**：只对 `book/main.tex` 进行整书双轮 XeLaTeX 编译，成功后的构建产物是唯一完整合订本 PDF。

## 2026-10-29 合订修正

2007年11月清华一元微积分期中卷的**14道填空、5道计算、2道证明及21份解答**已直接排入 `book/main.tex` 的历年整卷部分（总计8套、162个解答条目）。上一轮另存的 `exams/2007-2018/thu_2007_calculus_midterm_solved.tex` 是多余副本，现予移除；独立编译件不作为项目正式交付。原始民间汇编第3—4页的两处文字歧义在合订本内保留说明。

原末尾114道原创训练题已开展分类复核，本轮之前累计17处明确调整，稳定题号、书内章节与元数据同步；尚不能宣称其余均经独立数学二审。

## 覆盖与质量口径

- 清华微积分A／高等微积分公开资源库：现登记72份PDF文件，其中题面版和答案版可能重复。
- 早期民间汇编：32条历年目录标题，只有2007年的上述卷通过整卷数学重述并合订。
- 清华2007—2025及北大近20年期中、期末、小测**仍远未完整收齐与完成LaTeX录入**；专题题目、作业、模拟题不能冒充真题整卷。
- 1500题与8套整卷的**源码结构核验**、校方原件认证、数学二审、合订本 PDF 实际编译是不同关卡；只有实际成功的整书编译才可称 PDF 已验收。

## 链接约定

书内只保留资料库级汇总入口，不按年份、题目建立大量超链接。来源URL、原卷页码、题号追踪存放于内部CSV／JSON。

[清华数学资料库](https://github.com/mathsdream/THU-math-source) · [清华课程资料库](https://github.com/PKUanonym/REKCARC-TSC-UHT) · [北大数学系教师资料](https://math.pku.edu.cn/teachers/wangjj/) · [北大高等数学课程资源](https://fengxuanrui.github.io/)

## 统一编译

从仓库根目录执行：

```bash
python3 pku-thu-calculus/scripts/qa_book.py --source-only
cd pku-thu-calculus/book
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
cd ..
python3 scripts/qa_book.py
```

需要XeLaTeX、CTeX、TikZ、tcolorbox、Noto CJK和Poppler。**在完整合订本流水线成功之前，不把单独试卷PDF当作合订本验收。**
