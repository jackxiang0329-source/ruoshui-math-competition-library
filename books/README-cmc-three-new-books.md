# 三本大学生数学竞赛教材 · ElegantBook 4.7 录入工程

2026-11-24 首批：19 个不同原书题号，19 份独立解析。三份扫描源实际共 1186 页，均未完成全文转写；原书印刷解答尚未全面比对，整页终审 0/1186，编译未验收。原 PDF 未上传。

| 教材 | 工程 | PDF 物理页 | 首批题号 | 当前续录位置 |
|---|---|---:|---|---|
| 全国大学生数学竞赛复习全书（第2版） | [源码](yin-yang-cmc-review-2ed/main.tex) | 453 | 第二章（一）1–10（PDF 71） | PDF 72；第一章知识点仍待录 |
| 全国大学生数学夏令营数学竞赛试题及解答 | [源码](xu-lu-summer-camp-contest/main.tex) | 237 | 第一届 1–6（PDF 20） | 同页第二届第一试第1题；第一届原解 PDF 35 起待核 |
| 大学生数学竞赛习题精讲（第3版） | [源码](chen-cmc-exercises-3ed/main.tex) | 496 | 第一章 1.1 例1–3（PDF 19–20） | PDF 21 例4；前置知识点仍待录 |

## 编译方式

复用现有 [ElegantBook 4.7 原版类文件](chen-zhong-contest-2024/elegantbook.cls)，不重复制模板；须安装 XeLaTeX、latexmk、中文字体及模板所需 TeX Live 依赖。

从仓库根目录执行（POSIX shell）：

```sh
root="$(pwd)"
for dir in yin-yang-cmc-review-2ed xu-lu-summer-camp-contest chen-cmc-exercises-3ed; do
  (cd "books/$dir" && TEXINPUTS="$root/books/chen-zhong-contest-2024//:" latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex) || exit 1
done
```

上述为构建指令，不是已通过的构建报告。

## 按原书目录持续补齐

- 复习全书：基础篇（知识点、基础自测题）、提高篇（专题分析、竞赛参考题）、实战篇（历届全国竞赛题）。
- 夏令营：第一至八届试题，按届对应原书解答；分别校核原题和独立解析。
- 习题精讲：七章要点、例题与习题及其对应解答，附录竞赛试卷；保留节号、原例号、习题号。
- 逐页建立物理页码/印刷页码对应，记录源 PDF SHA-256（已写入各 main.tex），识别有疑问时保留待核标记。
- 数学公式全部使用原生 LaTeX；条件、量词、上下标、等号边界和收敛性逐项复核；不得把空章节、计划、扫描图片或单纯构建成功计作录入题目。
- 首批重点待复核：复习全书第5题正常数与正整数区别、第10题微积分基本定理适用条件；夏令营第一届第1题闭半轴端点的严格正值条件；习题精讲例2 原题表述完整性。
- 仅在原文核对、数学复核、编译和页面验收后标记终审通过。
