# math-delivery-packs · 数学交付成品目录

本仓库保存 **数学交付成品与压缩交付包**，不等同于正在开发的翻译源码库。2026-10-24 第一轮调整 **91 个文件（含 60 个 ZIP）**，第二轮又修正 **5 个错分位置**；不改变二进制字节，原 Git 历史和撤销备份分支保留。仓库内少量非数学资料隔离在 `非数学资料/`，不计入数学分类。

- **[查看 11 个数学相关仓库总导航](MATH_REPOSITORIES.md)**：各仓库职责、压缩包与历史备份区别、后续资料归类原则。
- **[查看数学交付完整目录](CATALOG.md)**：列出 99 个数学类文件（含 58 个数学 ZIP），不再把管理台账和计算机资料混入作品清单。
- **[第五轮 ZIP 内部实检：22 包 / 208 个成员](QA_ZIP_CONTENTS_2026-10-24.md)**：确认一个竞赛级别存疑问题与一个 300/360 题数命名冲突。
- **[第四轮分类质检及 ZIP 内容清单工具](QA_CLASSIFICATION_ROUND4.md)**：修订习题资料归档，新增压缩包成员级安全审核和风险清单。
- **[第三轮分类质检及跨仓库重复核验](QA_CLASSIFICATION_ROUND3.md)**：列出待确认分类、内容完整性边界和重点数学真伪风险。
- **[查看第二轮分类质检](QA_CLASSIFICATION_ROUND2.md)**：纠错依据、与首轮迁移路径衔接、未完成的 ZIP 内部检查。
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

**其他仓库导航**：[译著源码 math_tran](https://github.com/jackxiang0329-source/math_tran) · [历史翻译工程 math-book-translations](https://github.com/jackxiang0329-source/math-book-translations) · [竞赛/期刊题库 math-problem-bank](https://github.com/jackxiang0329-source/math-problem-bank) · [专题笔记 math-misc-notes](https://github.com/jackxiang0329-source/math-misc-notes) · [QQ 群试题](https://github.com/jackxiang0329-source/ruoshui-qq-mathproblems)
