# 三千弱水 · 高中数学竞赛题库

**主要入口** · [高中联赛](projects/national-high-school-math-league/README.md) · [CMO](projects/cmo/README.md) · [2026 全球竞赛](projects/international-2026/README.md) · [全部仓库索引](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/delivery-packs/MATH_REPOSITORIES.md)

三个项目统一放在 [`projects/`](projects/)。新增赛事或题册时，在该目录下添加同级项目目录，并在下表登记入口。

| 项目 | 主入口 | 更多资料 |
|---|---|---|
| 全国高中数学联赛（1981—2026） | [项目说明](projects/national-high-school-math-league/README.md) · [纯试题合订本](projects/national-high-school-math-league/main-questions.tex) | [分年试题](projects/national-high-school-math-league/league-tex/questions/) · [图形](projects/national-high-school-math-league/league-tex/diagrams/) · [六编划分依据](projects/national-high-school-math-league/README.md#periodization) · [部分解析](projects/national-high-school-math-league/main.tex) |
| 中国数学奥林匹克（CMO） | [项目说明](projects/cmo/README.md) | [独立题册源码](projects/cmo/) |
| 2026 全球高中数学竞赛 | [项目说明](projects/international-2026/README.md) | [严格认证目录](projects/international-2026/README.md#contest-catalog) · [认证稿](projects/international-2026/certified/) · [国别与区域合订卷](projects/international-2026/working/collections/README.md) |

## 构建与检查

从仓库根目录执行。编译需要 XeLaTeX、latexmk、CTeX、TikZ 和相应 CJK 字体。

```bash
python3 scripts/check_repo_layout.py
bash projects/national-high-school-math-league/scripts/build_questions_only.sh
bash projects/national-high-school-math-league/scripts/build.sh
bash projects/cmo/build.sh
```

国际赛卷按 [独立项目说明](projects/international-2026/README.md) 逐卷构建。GitHub Actions 的构建状态以对应运行记录为准。

## 历史记录

- [原 README 完整流水日志（2026-11-12 存档）](docs/history.md#league-work-log)
- [2026-11-12 仓库整理记录](docs/history.md#reorganization-2026-11-12)
