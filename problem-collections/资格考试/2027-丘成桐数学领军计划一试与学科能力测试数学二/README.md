# 2027 年丘成桐数学领军计划一试（数学一）与学科能力测试（数学二）讲义

**三千弱水杂谈 · 数学专题讲义**

本目录保存两卷合订本的 **LaTeX 完整编译源码**。封面、水印、前言、两卷试题及详解、试卷结构与数据分析均写在同一个 `main.tex` 中；无需额外图片或子文档。原试卷名称与录入内容以讲义正文为准，本资料不是学校官方发布的参考答案。

## 文件

| 文件 | 说明 |
| --- | --- |
| [main.tex](main.tex) | 合订本主文件，包括封面、中文正文与水印 |
| [build.sh](build.sh) | Linux/macOS 下三轮 XeLaTeX 编译脚本 |
| [build.ps1](build.ps1) | Windows PowerShell 下三轮 XeLaTeX 编译脚本 |
| [.gitignore](.gitignore) | 排除临时编译产物 |

## 编译环境

- TeX Live 或 MiKTeX，必须安装 XeLaTeX、`ctex`、`fontspec`、`tcolorbox`、`tikz/pgf`、`amsmath` 等源码引用的宏包。
- 需要安装以下中文字体，名称与源码完全一致：**Noto Serif CJK SC**、**Noto Sans CJK SC**、**Noto Sans Mono CJK SC**。字体不随仓库分发；缺少字体时先在系统中安装，再编译。
- 请使用 XeLaTeX，不使用 pdfLaTeX；无需开启 shell-escape。

### Windows PowerShell

在本目录执行：

```powershell
.\build.ps1
```

生成文件：`build/main.pdf`。

### Linux / macOS

```bash
bash build.sh
```

生成文件：`build/main.pdf`。也可以手动执行三轮：

```bash
mkdir -p build
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
```

多轮编译用于更新目录、交叉引用和页码。完成后应检查 `build/main.log` 中是否存在 TeX 错误、字体缺字、超宽行等问题，并在 PDF 阅读器中核对封面、目录、公式、中文以及逐页水印。**编译成功不等于数学证明已经独立审稿。**

## 关于辅助工具

题目整理、解答思路、公式核验和文字润色过程中使用了 GPT 与 DeepSeek 辅助。数学结论需要依据正式推导与复核判断，不以工具生成为独立正确性证明。
