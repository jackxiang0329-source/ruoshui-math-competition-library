# 三千弱水 · 高中数学竞赛 LaTeX 资料库

**专门存储高中数学联赛与高中数学竞赛试题、严格解析、质量检查记录和可编译 LaTeX 源码。**

采用 **ElegantBook** 中文书籍模板（如 TeX 环境已安装 `elegantbook.cls`）；没有模板时自动切换为 `ctexbook` 兼容排版。全部数学公式使用 LaTeX，图片使用 TikZ 绘制。编译引擎为 XeLaTeX。

## 首批实际进度

| 年份 | 录入 | 质检情况 |
| --- | ---: | --- |
| 1981 | 3 题 | 已核验 |
| 2002 | 5 题 | 第 5 题存在选项等值歧义 |
| 2003 | 2 题 | 已核验 |
| **合计** | **10 题** | **不代表全书录入完成** |

## 已上传资料来源

- S1：1981—2004 年全国高中数学联赛历届真题全编详解；上传 PDF 共 **272 页**。
- S2：文件名《2003—2022 年全国高中数学联赛》；上传 PDF 共 **150 页**，其书内从 2002 年题目开始。
- 两本资料在 2002—2004 年间重叠，后续应逐题查重。原始图书扫描 PDF 不上传至本仓库。

## 仓库结构

```text
main.tex                       ElegantBook / ctexbook 主文件
tex/style.tex                  中文字体、题目框、解答框、配色
tex/years/1981.tex             1981 年题目和严格解析
tex/years/2002.tex             2002 年题目和严格解析
tex/years/2003.tex             2003 年题目和严格解析
data/sources.csv               来源与上传 PDF 信息
data/problems.csv              题号、试次、原书页码、答案与状态
qa/verification.md             数学质检和勘误
scripts/check_manifest.py      源码和清单一致性检测
scripts/build.sh               本地 XeLaTeX 编译
.github/workflows/build.yml    GitHub Actions 自动检测与编译
```

## 编译和质检

```bash
python3 scripts/check_manifest.py
bash scripts/build.sh
```

需要 XeLaTeX、latexmk，以及 ctex、tcolorbox、TikZ、amsmath 等常用宏包。建议安装 ElegantBook；无模板时可以使用 ctexbook 兼容编译。产物：`build/main.pdf`。

## 录入规范

1. 每道题一个稳定 ID，保留原题号、年份、试次、来源 PDF 页码、印刷页码。
2. 解答应完整证明，并校验定义域、边界条件、等号成立条件。
3. 检测到原题或原书选项、题解有争议时，登记 `source_ambiguity`，不擅自声称唯一正确。
4. 必须先验证题目与解答配对、跨书重叠和选项有效性，再计入 `verified`。
5. 尚未录入的年份、题号不以虚构题目填补；增加年份后更新 `main.tex` 和 CSV 索引。

## 著作权说明

本仓库为**私有资料整理项目**，仅存储本次根据用户提供资料编校的少量题目、原创推导、样式及工具源码。原始出版物可能受到著作权保护；在确认相关授权之前请维持私有，不公开上传或分发原书扫描 PDF。ElegantBook 模板独立遵循其原许可证，源码本身不复制该模板。

ElegantBook 官方项目：<https://github.com/ElegantLaTeX/ElegantBook>。
