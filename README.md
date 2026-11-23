# 大学生数学竞赛试题与解析库

国内、国际及海外大学生数学竞赛题目、解析、LaTeX 源码和质量检查记录的整理库。

## 目录导航

| 资料类型 | 目录 |
| --- | --- |
| 国内、国际及海外竞赛 | [`competitions/`](competitions/README.md) |
| 原始竞赛压缩包 | [`archives/`](archives/) |
| 相关辅导教程 | [`books/CMC-辅导教程/`](books/CMC-辅导教程/) |
| 结构化题库 | [`datasets/undergraduate/`](datasets/undergraduate/) |
| 质检与来源追踪 | [`datasets/qc/undergraduate/`](datasets/qc/undergraduate/) |
| ZIP 哈希校验工具 | [`tools/verify_cmc_archives.py`](tools/verify_cmc_archives.py) |
| 旧路径对照与整理记录 | [`MIGRATION.md`](MIGRATION.md) |

## 统一命名

- **赛事目录：** `competitions/{国内|国际|海外}/{英文简称}-{中文赛事名称}/`，如 `国内/CMC-全国大学生数学竞赛`。
- **年份、届次：** `YYYY-第NN届-阶段/`；不明年份不凭空补写。
- **组别：** `数学专业类/`、`非数学专业类/`，各自独立。
- **资料类型：** `papers/`、`solutions/`、`chapters/`、`stats/`、`scripts/`；独立汇编主稿统一优先 `main.tex` 和 `main.pdf`。
- **原 ZIP：** `赛事标识-资料类型-年份范围-原始汇编.zip`，归档年份仅作名称标签。
- **旧 LaTeX 项目：** 保留已有主文件和相对引用路径，不为统一命名而破坏编译。
- **说明文档：** 同一汇编的编译、来源与统计说明合并为 `README.md`，原字节与哈希保存在 ZIP 及来源清单中。

重复模板的 Git Blob 本就可复用；除空占位外不盲目删除旧工程素材。**完整性核验不等于真题真实性或数学证明严格质检。**

查看 [迁移记录及原路径映射](MIGRATION.md)。

## 前苏联上／下编与俄罗斯《546题》——第18轮

三书项目入口：[Soviet-Russian-3Books](competitions/海外/Soviet-Russian-3Books/README.md) · [第18轮严格质检](competitions/海外/Soviet-Russian-3Books/QC_CONTINUATION_18.md) · [进度账本](competitions/海外/Soviet-Russian-3Books/progress.json)。

截至2026-11-22：三书主体已有 **1155条来源记录、1157条数学分析／严格反例／条件性结果记录**，另有独立附录27题与26条解析。下编316个来源ID均已有相应分析或明确“同上题”的交叉引用；**这不代表原著全书收录、全部答案严格终审或XeLaTeX编译已通过**。原三本扫描PDF尚未恢复，仍需来源逐页质检。

**三书第19轮复核：** 下编17-p12已由外引Brouncker公式改为自包含反正切级数及严格余项证明；俄罗斯第262题增加有限时间斜率爆破与负高度分支转向定理（仍属不计数研究稿）；新增数学精确回归测试。保持三书主体 **1155来源／1157解析记录**，含附录 **1182来源／1183解析记录**。详见[第19轮质检报告](competitions/海外/Soviet-Russian-3Books/QC_CONTINUATION_19.md)。

## 新增：高等数学竞赛两本教材 ElegantBook 源码

- [陈仲《高等数学竞赛题解析教程（2024）》](books/chen-zhong-contest-2024/)：367 页扫描原书；当前只核录 2 道例题，尚未完成全文。
- [蔡燧林《高等数学竞赛培训教程（第2版）》](books/cai-suilin-training-2ed/)：389 页扫描原书；当前只核录 2 道例题，尚未完成全文。
- [进度与编译说明](books/README-math-contest-books.md)：两个工程共 756 页，采用现有 ElegantBook 类与 XeLaTeX；完整转录与质量复核仍待进行。


**2026-11-23 第一批更新：** 两本书本轮新增 35 道可编辑 LaTeX 例题及解析，累计 39 道，**未完成 756 页原书全文转写**。详见 [分10批计划及真实进度](books/PLAN_10_BATCHES.md)。


**2026-11-23 第二次增量推进：** 两本教材本轮新增36道可编辑LaTeX例题及整理解析、66道章末练习和对应原书印刷简答。当前累计75道例题+66道练习=141条题目记录，**不等于两本合计756页全文已录完**。见[两书进度与源码](books/README-math-contest-books.md)、[十批计划与待办](books/PLAN_10_BATCHES.md)。严谨数学终审、完整逐页转录及XeLaTeX成品编译尚未完成。

**本轮数学教程录入继续（2026-11-23）：** 陈仲书专题2例2.1–2.14、蔡书第二章2.1例1–16及2.2例1、2、4–8，共新增37道，累计**151道例题＋66道章末练习＝217条题号记录**。仅为部分页段的可编辑LaTeX录入，完整页审校仍未完成。详见[十批计划](books/PLAN_10_BATCHES.md)。

**2026-11-23 最新续录：** 本轮新增39道可编辑LaTeX例题及解析（陈仲22题、蔡燧林17题），截至本轮累计**151道例题＋66道章末练习＝217条题号记录**。原书756页仍未整页全文完成；参见 [十批计划](books/PLAN_10_BATCHES.md) 与 [本轮校勘记录](books/QC_2026-11-23-continuation.md)。

**2026-11-23 续录更新：** 本轮从两书最新扫描页新增**37道例题＋24道第二章习题详解＝61条新记录**；当前累计**188道例题＋90道章末练习＝278条题号记录**。该数量不代表两本书756页完成全文转写，静态代码检查也不代表XeLaTeX成功编译。详见[十批计划](books/PLAN_10_BATCHES.md)及[本轮质检](books/QC_2026-11-23-pages62-85.md)。
