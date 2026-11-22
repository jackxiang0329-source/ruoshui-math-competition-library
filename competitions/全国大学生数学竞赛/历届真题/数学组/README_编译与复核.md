# 全国大学生数学竞赛_数学专业类_第01-17届_大纲与数据分析增强版

## 编译
请使用安装了Noto Serif CJK SC、Noto Sans CJK SC、TeX Gyre Termes和TeX Gyre Heros字体的TeX Live / XeLaTeX。

```sh
xelatex -interaction=nonstopmode "全国大学生数学竞赛_数学专业类_第01-17届_大纲与数据分析增强版.tex"
xelatex -interaction=nonstopmode "全国大学生数学竞赛_数学专业类_第01-17届_大纲与数据分析增强版.tex"
```

数据文件：`逐卷统计与关键词覆盖.csv`；统计说明见`统计方法及数据说明.md`。全部428道大题保持与上一版相同，仅重写正文前的竞赛大纲与数据分析章节。

## 统计复算

```sh
python3 paper_theme_analysis.py "全国大学生数学竞赛_数学专业类_第01-17届_大纲与数据分析增强版.tex"
```

复算结果写入 `逐卷统计与关键词覆盖.csv`。关键词统计只是文本命中情况，不是逐题人工标注的考点或官方分值。

## 内容来源与对照

- 2026年度中国数学会第十八届竞赛通知：https://www.cms.org.cn/Home/comp/comp_details/id/1449.html
- 历史细目参考：https://math.jlu.edu.cn/info/1080/1986.htm
- 非数学专业类统计体例参考：用户此前整理的 `CMC_nonmath_01_17_latest_syllabus_analysis_2026.pdf`，其统计样本为42套，而数学专业类本版独立统计60套。
