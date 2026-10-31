# 出版与核验说明

## 读者版本

全书采用统一 A4 双面排版、装订边距、简化页眉、分层字号与柔和题框，封面采用原生 TikZ 矢量绘制，不引用学校徽章或官方名义。题目保留来源编号；整卷坚持“先试题、后解析”，方便独立训练。

专题题 1500、试卷题目条目 1531，合计 3031 个题槽；**不等于 3031 道去重后的学校真题**。个别题目来源为非官方整理资料或存在原题缺条件、答案印误等问题，不应省略题内必要勘误。

## 机器核验和限制

- 题槽数量、题解对应、内部链接、标题、排序等：由 `scripts/preflight_book.py` 与 `scripts/qa_edition_layout.py` 静态检查。
- QA 数据归档：由 `scripts/audit_metadata.py` 校验 JSON 与最新覆盖率记录。
- 逐轮数学复核：截至 2026-10-31 QA56 台账记录 3031/3031 题槽第三遍复核；具体结果含缺条件、原卷疑点、答案勘误，不意味着全部无条件正确。
- 学校原始 PDF 的逐页核对、不同题槽的语义去重、连续两遍 XeLaTeX 的编译及视觉巡检均为**独立验收项目**，不能以静态 QA 替代。

## 资料精简及历史追溯

为避免阶段工作记录进入读者目录，已精简冗余 QA 日志页面、旧版增量检查脚本和重复 PDF 工作流。数学复核的原始 JSON 证据与来源表仍在 `meta/`、`exams/` 中，不因界面清理而删除。

阶段报告的完整 Git 历史基线：[整理前 QA 文档](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/0f51789768c071df9ee4a73f2165a1a2a151bb92/pku-thu-calculus/docs)，旧版脚本亦可在该提交中恢复。这里的删除只清理现行工作树，**不改写历史提交**。实际出现的数学勘误不得因“去草稿语言”而被删去。

## 构建

```bash
python3 pku-thu-calculus/scripts/preflight_book.py
python3 pku-thu-calculus/scripts/qa_edition_layout.py
python3 pku-thu-calculus/scripts/audit_metadata.py
cd pku-thu-calculus/book
xelatex -halt-on-error -interaction=nonstopmode main.tex
xelatex -halt-on-error -interaction=nonstopmode main.tex
```

PDF 成品还需核查溢出盒、孤行寡行、跨页题框、图形尺寸、字体嵌入、目录跳转与印刷出血条件。项目不把构建配置当作 PDF 已验收的证明。
