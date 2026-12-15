# 2027 年韩国高考数学（中文译解）

2027 学年度韩国大学修学能力考试（2026 年 11 月 19 日举行）的数学试卷中文整理版。

- **[main.pdf](main.pdf)**：试题与完整解析，含简明目录和“公众号：三千弱水杂谈”水印（25 页）。
- **[main.tex](main.tex)**：对应 XeLaTeX 主源码，共同部分 22 题，三个选考科目各 8 题，总计 46 题。
- **[source_and_figures.zip](source_and_figures.zip)**：完整可编译源码与配图（内含 `main.tex` 和 5 张 PNG 配图）。
- **[build.sh](build.sh)**：Linux/macOS 编译脚本。

## 本地编译

需要 XeLaTeX、ctex、tcolorbox、eso-pic 等 TeX Live 宏包及 Noto Serif CJK SC / Noto Sans CJK SC 字体。

```bash
bash build.sh
```

或自行解压 `source_and_figures.zip` 后，在解压目录执行两次 `xelatex -interaction=nonstopmode -halt-on-error main.tex`，以更新目录页码和交叉引用。

本目录为非官方中文译解与排版资料；其数学结论及解题过程仍应按原卷核对，不等同于韩国官方试卷授权译本。
