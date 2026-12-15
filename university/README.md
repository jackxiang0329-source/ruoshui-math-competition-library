# 大学生数学竞赛试题与解析库

国内外大学生数学竞赛试题、独立解析、教材、原始资料及质量核验。以可编辑 LaTeX 和可追溯来源为原则。

## 目录

| 目录 | 内容 |
| --- | --- |
| [competitions](competitions/README.md) | 赛事：国内、国际、海外 |
| [books](books/README.md) | 竞赛教材、辅导讲义与进度 |
| [archives](archives/) | 原始 ZIP 资料，不改字节 |
| [datasets](datasets/) | 结构化题库与来源质检数据 |
| [tools](tools/) | 构建、校验与来源检查脚本 |
| [根工作流](../.github/workflows/) | 当前 GitHub Actions 构建与检查 | 
| [历史工作流](../docs/migration-audit/workflows/nested-workflow-index.md) | 迁移保留的旧配置，非执行入口 |

## 当前项目

- [三本全国大学生数学竞赛教材](books/README-cmc-three-new-books.md)：第115批，现有1660题号全部纳入复算范围，尚未完成原扫描终审或 XeLaTeX 验收。
- [陈仲、蔡燧林双书](books/README-math-contest-books.md)：最新账本与来源复核；[历史质检索引](books/QC_HISTORY.md)。
- [蒲和平教材](books/pu-heping-contest-2ed/README.md)：当前进度、构建与来源检查。
- [前苏联与俄罗斯三书](competitions/海外/Soviet-Russian-3Books/README.md)：三卷主稿、题号与解析账本；[历史质检索引](competitions/海外/Soviet-Russian-3Books/QC_HISTORY.md)。
- [PTN 1938–2007](competitions/海外/PTN-美国大学生数学竞赛/1938-2007-ElegantBook/README.md)：普特南专书独立录入账本。

## 命名与维护

赛事目录按国内／国际／海外归类，使用英文标识加中文名称；教材目录沿用稳定英文短名；新工程入口统一为 `main.tex`，进度统一为 README 或 PROGRESS.json。已核验的赛事工程按年代或正式分编合稿并统一入口；未核验工程保持原路径，以免破坏相对引用或自动构建。公共工具统一放入 tools/。原始文本优先按赛事集中为 `sources-*.json`，保留完整原文、原路径、字节数及 Git blob SHA；使用 `python tools/source_bundles.py` 校验，亦可按赛事或文件名恢复。分批质检优先追加既有账本，不再无节制新建文件。

历史报告已归档，不丢失原始内容。完整整理前版本：[固定快照](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/tree/f0f661b0d7ecb53492cca3ba05c345772e1ad017) · [迁移说明](MIGRATION.md)。编译和数学终审须另行验收；结构检查不等于数学证明正确。
