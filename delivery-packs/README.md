# math-delivery-packs · 数学交付成品目录

本仓库保存 **数学交付成品与压缩交付包**，不等同于正在开发的翻译源码库。2026-10-24 第一轮调整 **91 个文件（含 60 个 ZIP）**，第二轮又修正 **5 个错分位置**；不改变二进制字节，原 Git 历史和撤销备份分支保留。仓库内少量非数学资料隔离在 `非数学资料/`，不计入数学分类。

- **[全部 22 个仓库总索引](MATH_REPOSITORIES.md)**：按用途查找题库、译稿、成品和软件，并查看当前仓库清单及安全去重规范。
- **[查看数学交付完整目录](CATALOG.md)**：列出 99 个数学作品条目，含已迁往数学分析仓库的成品。
- **[归类与 ZIP 质检报告](GPT%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/_%E7%AE%A1%E7%90%86/%E8%B4%A8%E6%A3%80%E6%8A%A5%E5%91%8A/README.md)**：按轮次查看历次分类和压缩包核验记录。
- `GPT翻译汇总/01_竞赛试题/`：中学竞赛、大学竞赛、竞赛训练。
- `GPT翻译汇总/02_考研与考试/`：考研数学、其他考试。
- `GPT翻译汇总/03_期刊征解/`：AMM、SSMA、数学启蒙等刊物的题解。
- `GPT翻译汇总/04_教材与讲义/`：数学分析、几何与三角、综合数学、习题专著。
- `GPT翻译汇总/05_专题与赏析/`：数论、几何、分析、不等式与解题方法。
- `GPT翻译汇总/06_数学科普/`：数学通识与数学应用模型。
- `GPT翻译汇总/07_数学文献与研究/`：研究论文、文献选读。
- `非数学资料/计算机与人工智能/`：原被混入数学科普的 AI、RAG、后端架构文件。
- `_管理/`：旧映射、**[首轮 91 项迁移表](GPT翻译汇总/_管理/归类对照_2026-10-24.tsv)** 、**[二轮 5 项修订表](GPT翻译汇总/_管理/归类二次质检_2026-10-24.tsv)** 、**[第四轮 1 项修订表](GPT翻译汇总/_管理/归类第四轮_2026-10-24.tsv)** 与 **[第五轮 1 项修订表](GPT翻译汇总/_管理/归类第五轮_2026-10-24.tsv)**；迁移脚本会自动把两轮路径合并成最终位置。

**本地同步注意**：旧 Windows 文件夹仍采用旧版路径。不能直接从旧文件夹无条件 `robocopy` 覆盖 GitHub 整理结果；先运行 `python scripts/migrate_local_paths.py --source "本地交付仓库根目录"` 预览，确认后加 `--apply`；再检查原路径是否仍有同名文件，否则旧文件会被重复提交。完整使用方法见下文。

---

## 数学分析资料

16 项已迁至[数学分析仓库](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis)，可从[本库目录](CATALOG.md)跳转。原始版本保留于[迁移前提交](https://github.com/jackxiang0329-source/math-delivery-packs/tree/8d6a9c8fece1cc0e1132d9e8d8993f2660846141)。

## 2026-12-15 跨目录去重

七份竞赛 ZIP 仅保留在 [大学生竞赛档案](../university/archives/)；[作品索引](CATALOG.md)仍可下载，[旧路径与 SHA 映射](docs/redirected-archives.tsv)供审计。旧本地镜像的副本仅报告，不自动删除或重新移动；核验后不得重新提交旧路径。数学分析跨库入口已同步至当前文库。另《全国大学生数学竞赛辅导教程·线性代数与解析几何篇》的 Markdown 源稿与大学竞赛教材目录逐字节一致，现只在[教材目录](../university/books/README.md)维护；交付目录保留对应 PDF，原 Markdown 下载链接改指正式源码。复核依据同一份旧路径与 SHA 映射。

## 本地镜像迁移与验证

```powershell
# 在克隆的仓库里运行；--source 指向包含 GPT翻译汇总 的根目录
python scripts/migrate_local_paths.py --source .
python scripts/migrate_local_paths.py --source . --apply
python scripts/check_classification.py --inspect-zips --inventory-output reports/zip_inventory.json
# 如要完整检查压缩包 CRC：追加 --verify-crc（需读取全部 ZIP 内容）
# 严格校验原始 Git blob 字节内容是否未变更（大文件会稍慢）
python scripts/check_classification.py --verify-hash
```

路径迁移基线保存在 `backup/pre-classification-2026-10-24`，第二轮前的基线另存于 `backup/pre-classification-qa2-2026-10-24`。所有既有 ZIP 保留为 ZIP，没有以 PDF 替换，也没有删除历史备份。

## 2026-12-16 ZIP 大小写冲突待修复

[实际 CI 运行](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/actions/runs/49775876906) 检查 47 个 ZIP、4526 个成员，唯一结构错误为 [几何不等式的证明方法.zip](GPT翻译汇总/05_专题与赏析/不等式与证明/几何不等式的证明方法.zip) 中 `Geometric_Inequalities_CN/QA_Remaining_R03/Progress.json`（756 字节，CRC32 `d803960e`）与同目录 `progress.json`（547 字节，CRC32 `6f97ab73`）的大小写碰撞。原 ZIP Git Blob `cca02182ee6e3a6d0e595da7a428c6119cf17b4f`，未修改。两个成员不同，不得按重复内容删除或在大小写不敏感文件系统直接解压覆盖。修复需在原始 ZIP 可访问时核对两个 JSON 的语义及引用、保留两份内容、重命名其中一个并更新引用，再核对所有成员的 SHA-256、CRC 和结构门禁。本轮仅增强 CI 错误定位和回归用例，门禁仍严格失败；未宣称归档已修复。
