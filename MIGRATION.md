# 目录规范化和精简记录（2026-11-22）

## 赛事迁移路径（均相对于 competitions/）

| 旧目录 | 新目录 |
| --- | --- |
| `Konhauser-Problemfest` | `海外/Konhauser-Problemfest` |
| `丘成桐大学生数学竞赛` | `国内/Yau-丘成桐大学生数学竞赛` |
| `全国大学生数学竞赛` | `国内/CMC-全国大学生数学竞赛` |
| `匈牙利大学生数学竞赛` | `海外/Schweitzer-匈牙利大学生数学竞赛` |
| `印第安纳大学数学竞赛` | `海外/Indiana-印第安纳大学数学竞赛` |
| `国际大学生数学竞赛试题` | `国际/IMC-国际大学生数学竞赛` |
| `基辅国立大学数学竞赛` | `海外/Kyiv-基辅大学数学竞赛` |
| `多伦多大学数学竞赛试题` | `海外/Toronto-多伦多大学数学竞赛` |
| `法国大学生数学竞赛试题` | `海外/France-法国大学生数学竞赛` |
| `美国普特南大学生数学竞赛` | `海外/Putnam-普特南数学竞赛` |
| `莫斯科大学数学竞赛试题` | `海外/Moscow-莫斯科大学数学竞赛` |
| `越南大学生数学竞赛` | `海外/Vietnam-越南大学生数学竞赛` |
| `韩国大学生数学竞赛` | `海外/Korea-韩国大学生数学竞赛` |

## CMC 目录变更

- `历届真题/数学组` → `历史汇编/数学专业类`；`历届真题/非数学组` → `历史汇编/非数学专业类`。
- `第18届-2026-初赛` → `2026-第18届-初赛`。
- `补充专题/books/.../appendices/cmc` → `专项训练/高等数学证明题`、`专项训练/线性代数证明题`。
- 数学专业类主文件改为 `main.tex`、`main.pdf`；统计和脚本分别入 `stats/`、`scripts/`。
- 非数学专业类 `main.tex`、`main.pdf`、`chapters/roundXX.tex` 保持；两份统计 CSV 和脚本分别移入 `stats/`、`scripts/`。
- 六份 ZIP 内 Markdown 说明与两个导入索引并入两份 README；原始 ZIP 不删除，哈希保持完整。

## ZIP、书籍及删除范围

- `archives/大学竞赛/` 的 6 份 ZIP 以地区及比赛标识重新归档并统一文件名；训练 ZIP 放入 `archives/训练资料/`；ZIP 内容和 Git blob SHA 未修改。
- 两部辅导教程统一放入 `books/CMC-辅导教程/`，名称为 `数学分析.md`、`线性代数与解析几何.md`。历史数学分析 PDF 原件仍在 `math-delivery-packs` 仓库。
- 移除原 `competitions/近畿大学数学竞赛试题/` 的 3 个共用素材（没有任何试题或解答）。
- 其余可编译工程的同名 `cover.jpg`、`logo-blue.png`、`elegantbook.cls` 予以保留，避免破坏相对依赖。

## 审计

- CMC 两份 ZIP 的原始文件 SHA-256、每个条目的文件名和迁移后路径见 `datasets/qc/undergraduate/domestic-cmc-archives/manifest.json`。
- 新校验脚本：`python tools/verify_cmc_archives.py`，检查 ZIP CRC、SHA-256 与整理后文件一致性。
- 本轮按文件字节和目录引用组织迁移，尚不能宣称所有 LaTeX 工程已经编译通过或数学证明通过严格质检。

## 2026-11-25 第一轮全仓库精简

整理前完整快照：`f0f661b0d7ecb53492cca3ba05c345772e1ad017`，归档分支 `archive/pre-cleanup-2026-11-25`。主分支撤下93份教材散列质检报告、20份苏俄历史报告，原文件与 blob 均保留在固定快照；分别建立历史索引，19份教材数学复核报告按原报告名合并到两份汇编，检查脚本改为验证对应分段。苏俄第17–19轮报告仍保留原路径。工具 `scripts/check_math_book_sources.py` 迁移到 `tools/check_math_book_sources.py`，同步更新工作流与已查阅的说明。仓库首页精简、教材入口统一，原历史首页在快照可查。未改动任何 TeX、PDF、ZIP、图片及题库数据，不声称构建通过。

## 2026-11-25 第二轮：赛事 LaTeX 工程合稿

整理前完整快照 `f374093f28ea07d9c2f362d4681e4e4ac2bea464`，备份分支 `archive/pre-chapter-cleanup-2026-11-25`。

- Konhauser：34个年度源文件合并为4个 `years-起年-止年.tex`，保留34章、340题标题及全部原有正文。
- Yau：`YauMath.tex` 改名 `main.tex`；笔试、口试12份学科源文件合为 `written.tex`、`oral.tex`，保留原12章及编排。
- IMC：`IMC.tex` 改名 `main.tex`；66份现行题目、解答文件合并为8份按年代命名的文件；原 `chapters/years.tex` 的66章顺序直接保留在入口及合稿中，未被现行主稿引用的33份旧式题解合编源码归档于整理前快照（非宣称逐字重复），95份原始 txt 留存主分支。保留题目与解答交叉引用标签。所有合并分段均注明原路径及 Git blob SHA。
- 赛事导航同步更新；正在续录的教材和 PTN 专书路径暂不移动，以免破坏现行续录任务。未改变编译模板、题库数据或定时任务。

本轮结构与内容迁移检查不等同于实际 XeLaTeX 编译或数学终审。原始旧路径通过固定快照可完整恢复。
