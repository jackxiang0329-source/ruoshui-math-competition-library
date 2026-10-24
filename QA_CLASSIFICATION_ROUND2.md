# 第二轮分类质检记录（2026-10-24）

本轮核查全部交付文件的文件名、上轮分类、历史路径映射和目录职责；**未逐个解压 ZIP，也未检查 ZIP 内的数学公式**。本轮按现有来源证据执行 5 个 Git blob 原样搬移，共 44478454 字节，不重压缩也不改写源文件。

## 确认改正的目录

| 文件 | 修订方向 |
|---|---|
| `罗马尼亚奥赛_数分线代题.zip` | 原分类记录为大学生数学竞赛，内容为数分与线代 |
| `MathReflections_2026-05.zip` | 独立 Mathematical Reflections 期刊栏目 |
| `SSMA_2007-2026_征解题.zip` | 独立 SSMA 期刊栏目 |
| `瑞士基础数学_1996-2026_征解题.zip` | 按独立刊物归档 |
| `迷人的证明_优雅数学之旅.zip` | 一般证明专著不等同于不等式专著 |

详细路径、SHA 与字节数：[`归类二次质检_2026-10-24.tsv`](GPT翻译汇总/_管理/归类二次质检_2026-10-24.tsv)。第一轮 91 个文件的映射仍保持原样，二次迁移与第一轮形成连续路径链；不要重写旧台账。

## 重点确认未误归类

- `RMM_2008-2026_试题解析.zip`：历史文件名是历年竞赛，年份始于 2008，与 **Romanian Master of Mathematics** 的历届年份相符；保留 `中学竞赛`，不要因另有 `Romanian Mathematical Magazine` 也简称 RMM 而误迁移。
- `_history/*.bundle` 是独立 Git 历史备份，不是可解压教材 ZIP。
- 交付库中的 `数学分析原理_Rudin.zip` 与翻译历史仓库的同书 ZIP blob SHA 不同，**尚未证明重复**，继续保留两版。
- `figures.tar.gz.part001` 至 `part017` 位于 `math_tran`，是 17 个插图分卷，不可作为独立教材包移动或删除。

## 限制与后续复核

1. 只能从 Git 获取 ZIP 元数据、大小和 Git blob SHA；连接暂不支持直接读取私有仓库二进制 ZIP 的内容，因此不能宣布 60 个 ZIP 均已打开检查或 CRC 全过。
2. `scripts/check_classification.py --inspect-zips` 可在实际克隆的 Git 工作区验证 ZIP 中央目录；`--verify-crc` 执行完整 CRC 校验。GitHub CI 使用只读中央目录检查，**不等于数学题解质检**。
3. 两次路径映射均有 SHA，`--verify-hash` 检查仍在当前 Git 树中的同一 ZIP 字节是否与原始版本相同（Git blob SHA-1）。
4. 备份分支 `backup/pre-classification-2026-10-24` 与 `backup/pre-classification-qa2-2026-10-24` 可回滚文件路径。
