# math-delivery-packs · 数学交付成品目录

本仓库保存 **数学交付成品与压缩交付包**，不等同于正在开发的翻译源码库。2026-10-24 已按学科重编目录，整理 **91 个文件（含 60 个 ZIP）**；不改变二进制字节，原 Git 历史和撤销备份分支保留。仓库内少量非数学资料隔离在 `非数学资料/`，不计入数学分类。

- **[查看 11 个数学相关仓库总导航](MATH_REPOSITORIES.md)**：各仓库职责、压缩包与历史备份区别、后续资料归类原则。
- **[查看全部交付文件索引](CATALOG.md)**：按内容主题列出所有 ZIP、PDF、LaTeX 文件。
- `GPT翻译汇总/01_竞赛试题/`：中学竞赛、大学竞赛、竞赛训练。
- `GPT翻译汇总/02_考研与考试/`：考研数学、其他考试。
- `GPT翻译汇总/03_期刊征解/`：AMM、SSMA、数学启蒙等刊物的题解。
- `GPT翻译汇总/04_教材与讲义/`：数学分析、几何与三角、综合数学、习题专著。
- `GPT翻译汇总/05_专题与赏析/`：数论、几何、分析、不等式与解题方法。
- `GPT翻译汇总/06_数学科普/`：数学通识与数学应用模型。
- `GPT翻译汇总/07_数学文献与研究/`：研究论文、文献选读。
- `非数学资料/计算机与人工智能/`：原被混入数学科普的 AI、RAG、后端架构文件。
- `_管理/`：旧映射、**[本次全部旧路径→新路径的迁移对照](GPT翻译汇总/_管理/归类对照_2026-10-24.tsv)**。

**本地同步注意**：旧 Windows 文件夹仍采用旧版路径。不能直接从旧文件夹无条件 `robocopy` 覆盖 GitHub 整理结果；先运行 `python scripts/migrate_local_paths.py --source "本地交付仓库根目录"` 预览，确认后加 `--apply`；再检查原路径是否仍有同名文件，否则旧文件会被重复提交。完整使用方法见下文。

---

## 本地镜像迁移与验证

```powershell
# 在克隆的仓库里运行；--source 指向包含 GPT翻译汇总 的根目录
python scripts/migrate_local_paths.py --source .
python scripts/migrate_local_paths.py --source . --apply
python scripts/check_classification.py
# 严格校验迁移目标是否与原 Git blob 内容一致（大文件会稍慢）
python scripts/check_classification.py --verify-hash
```

路径迁移基线保存在 `backup/pre-classification-2026-10-24`。所有既有 ZIP 保留为 ZIP，没有以 PDF 替换，也没有删除历史备份。

**其他仓库导航**：[译著源码 math_tran](https://github.com/jackxiang0329-source/math_tran) · [历史翻译工程 math-book-translations](https://github.com/jackxiang0329-source/math-book-translations) · [竞赛/期刊题库 math-problem-bank](https://github.com/jackxiang0329-source/math-problem-bank) · [专题笔记 math-misc-notes](https://github.com/jackxiang0329-source/math-misc-notes) · [QQ 群试题](https://github.com/jackxiang0329-source/ruoshui-qq-mathproblems)
