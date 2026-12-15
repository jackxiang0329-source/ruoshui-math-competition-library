# 全国大学生数学竞赛 · 数学专业类 · 第 1—17 届

主文件：`main.tex`，成品：`main.pdf`，分析预览：`analysis-preview.pdf`，统计：`stats/round-topics.csv`，工具：`scripts/analyze.py`。

> 来源原件：`archives/国内/CMC/CMC-数学专业类-2009至2026-原始汇编.zip`。ZIP 内容与原始字节哈希可追溯；历届真题真伪及数学正确性仍待复核。

## 导入清单

# 全国大学生数学竞赛历届真题 — 数学组

原始文件：`archives/国内/CMC/CMC-数学专业类-2009至2026-原始汇编.zip`（SHA-256 `b5e6686450b37bcab32d7f03ed4dde167c94c9d5a654561b3174c7f5836f59e1`）

已解包 7 个文件，总大小 1054839 字节。
压缩包名称标注的 2009–2026 不代表每年完整；已进行 ZIP CRC 与 SHA-256 文件校验，但真题真实性和答案正确性尚待核验。

## 文件索引

- `main.tex`（188136 B）
- `main.pdf`（597487 B）
- `竞赛大纲与历届试题数据分析_独立预览.pdf`（255621 B）
- `scripts/analyze.py`（4500 B）
- `stats/round-topics.csv`（6554 B）
- `统计方法及数据说明.md`（1148 B）
- `README_编译与复核.md`（1393 B）


## 编译和质量复核（原版说明整合）

# 全国大学生数学竞赛_数学专业类_第01-17届_大纲与数据分析增强版

## 编译
请使用安装了Noto Serif CJK SC、Noto Sans CJK SC、TeX Gyre Termes和TeX Gyre Heros字体的TeX Live / XeLaTeX。

```sh
xelatex -interaction=nonstopmode "main.tex"
xelatex -interaction=nonstopmode "main.tex"
```

数据文件：`stats/round-topics.csv`；统计说明见`统计方法及数据说明.md`。全部428道大题保持与上一版相同，仅重写正文前的竞赛大纲与数据分析章节。

## 统计复算

```sh
python3 scripts/analyze.py "main.tex"
```

复算结果写入 `stats/round-topics.csv`。关键词统计只是文本命中情况，不是逐题人工标注的考点或官方分值。

## 内容来源与对照

- 2026年度中国数学会第十八届竞赛通知：https://www.cms.org.cn/Home/comp/comp_details/id/1449.html
- 历史细目参考：https://math.jlu.edu.cn/info/1080/1986.htm
- 非数学专业类统计体例参考：用户此前整理的 `CMC_nonmath_01_17_latest_syllabus_analysis_2026.pdf`，其统计样本为42套，而数学专业类本版独立统计60套。


## 统计来源与方法（原版说明整合）

# 统计数据说明

参考：《非数学专业类第1—17届最新版大纲与统计》中的时间分段、逐届分析、关键词覆盖交叉表和复算说明。

数学专业类数据独立从本资料包的 `.tex` 正文（`\mainmatter` 之后）切分统计：17届，普通初赛24套、补赛6套、决赛30套；合计60套428道大题。

1. 试卷按照 `\section{}` 独立计数，普通初赛、补赛和决赛互斥；低高年级的相同题独立计数。
2. 每个 `\begin{problem}` 作为一道大题；填空题内部小题不累加。
3. 关键词覆盖是特定词形和LaTeX命令检索，每卷每主题只计一次，不能解释为主考点人工归类、分值比例或命题概率；兼有误检漏检风险。
4. 按第1—5、6—10、11—15、16—17届分段，与非数学专业类同口径；样本量分别为11、15、26和8卷。
5. 官方考试内容按2026年第十八届赛事通知摘述；课程知识细目是基于早期公开考纲的解释，并非主办方2026年独立颁布的逐项大纲。
6. 非数学专业类对照表仅比较已收录卷数（42套），不直接比较题量或难度。

