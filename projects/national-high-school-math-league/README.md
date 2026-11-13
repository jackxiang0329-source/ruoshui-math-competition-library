# 全国高中数学联赛历年试题汇编

- [纯试题合订本](main-questions.tex) 收录 1981—2026 年共 58 个年度或卷别，按 [六编分期](docs/highschool-competition-periodization.md) 组织。
- [部分年份解析册](main.tex) 收录部分已录入的试题与解析。
- [league-tex/](league-tex/) 包含分年题面、解析、TikZ 图形、证明、版式及前置页。
- [data/](data/) 和 [qa/](qa/) 保存题号、来源及质检记录。纯试题索引共 911 道，逐题状态以 [题库索引](data/question-only-index.csv)、[总质检表](qa/full-audit-12-rounds.md) 和 [逐题详报](qa/full-audit-rounds-1981-2026.md) 为准。

## 构建

从本项目目录执行。

```bash
bash scripts/build_questions_only.sh
bash scripts/build.sh
```

## 校验

- `python3 scripts/check_questions_only.py` 检查题面、CSV 索引及来源一致性。
- `python3 scripts/check_question_partitions.py` 检查六编分期与水印。
- `python3 scripts/check_external_sources.py` 检查外部题面登记与分卷核验。
- `check_tikz_stage*.py`、`check_tikz_*.py` 和 `check_round*.py` 用于图形和题目的专项回归。
- `prepare_questions_publication.py` 和 `check_publication_pdf.py` 分别用于准备发布版源稿与检查 PDF 文本。
- [编辑与质检规范](qa/verification.md) · [三批几何补图台账](qa/geometry-figure-three-stage-plan.md)
