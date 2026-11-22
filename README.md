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
