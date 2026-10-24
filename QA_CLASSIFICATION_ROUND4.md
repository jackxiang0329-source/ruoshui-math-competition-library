# 第四轮分类质检与 ZIP 内部审计方案（2026-10-24）

## 本轮已核实的结果

基于 `main` 分支 Git 树核验第一轮 91 项、第二轮 5 项路径映射：共 96 条路径链，源文件 Git blob SHA 与最终目标一致，字节数一致，旧路径没有残留；数学作品索引覆盖率为 **99/99**。其中 `GPT翻译汇总/` 下数学类 ZIP 为 **58**，`非数学资料/` 中还有 **2** 个计算机类 ZIP，整个仓库共 **60** 个 ZIP。

**重要边界**：这些是 Git 元数据质检。对私有 ZIP 的内部文件、CRC 和数学正确性，本次对话的 GitHub 接口不能直接读取二进制数据；只有 GitHub Actions 在实际工作区运行新脚本后，才可依报告判定内部结构。

## 已修改：1 个高置信度体裁归类

| 原路径 | 新路径 | 文件身份 |
|---|---|---|
| `GPT翻译汇总/04_教材与讲义/数学分析/高等数学应用题100例.pdf` | `GPT翻译汇总/04_教材与讲义/习题专著/高等数学应用题100例.pdf` | Git blob SHA `e0273b126260bde768cf91e881a5a2bf83c4bb06`，999011 字节 |

该资料以“应用题100例”作为明确题集体裁，划入习题专著更准确。本次只调整路径，**未根据文件名声称已检查 PDF 中每道题**。新增 [第四轮迁移表](GPT翻译汇总/_管理/归类第四轮_2026-10-24.tsv)，保留前两轮原始表；`scripts/migrate_local_paths.py` 与 `scripts/check_classification.py` 现按三张表顺序解析链式路径。

## 新增 ZIP 成员级质检工具

运行 `scripts/audit_zip_members.py`，只扫描压缩包，不抽取文件：

1. 枚举压缩包的**每一个成员名**，提供内部格式、原始/压缩字节数、成员 CRC32、根目录分布及总计数。
2. 发现文件路径穿越（`../`、绝对路径、Windows 盘符）、重复或大小写冲突成员名时记为结构错误。
3. 对加密文件、软链接、异常高压缩比、解压体积过大及缺乏明显数学文档的包作**人工复核标记**。
4. 对中学竞赛目录里明显出现 `STEP`、`Putnam`、`IMC`、`考研真题` 等内部文件名，提示可能混入其他考试资料；它是启发式线索，不能替代人工判断。
5. 可选 `--verify-crc` 读取全部 ZIP 成员校验 CRC。**压缩包自身 CRC 通过并不证明 PDF 或 LaTeX 数学正确。**

### 本地严格复核

```bash
# 先查看 Git 路径分类、迁移链、目录索引
python3 scripts/check_classification.py --verify-hash

# 取得完整 ZIP 成员清单及风险表；只读，不解压
python3 scripts/audit_zip_members.py --json-output reports/zip_member_audit.json --tsv-output reports/zip_member_review.tsv --fail-on-structural-errors

# 必要时逐成员 CRC（读取压缩内容，耗时更长）
python3 scripts/audit_zip_members.py --verify-crc --fail-on-structural-errors
```

GitHub 工作流会自动产生 `zip_member_audit.json`、`zip_member_review.tsv` 和原有的 `zip_inventory.json`，并以 Artifact 保存；这些文件是**待核验的机器检查产物**，不能在工作流未显示成功时宣称质检合格。

## 仍需人工或原文证据处理的条目

- `RMM_2008-2026_试题解析.zip`：Romanian Master of Mathematics 与 Romanian Mathematical Magazine 缩写冲突；暂维持中学竞赛，待核对内部封面。
- `圆锥曲线的几何性质.zip` / `圆锥曲线的几何性质_中译.zip`：两包 SHA 不同，不能仅根据题名合并。
- `数学分析原理_Rudin.zip`：与历史翻译库 Rudin ZIP 不同 SHA；须逐包比较内部目录、内容与版本。
- `Zeta5_无理性证明解读.pdf`：独立数学真伪审核，不能把归类通过当作证明成立。
- `罗马尼亚奥赛_数分线代题.zip`：已归大学竞赛，但赛事官方名称与层级需在压缩包中查证。

## 回滚与数据安全

本轮新增备份分支 `backup/pre-classification-qa4-2026-10-24`。本次路径搬迁复用原 Git blob SHA，不重新压缩、不清除 ZIP、不改写 PDF。已有历史分支和前两轮记录均保留；本地镜像同步前务必执行新的三级路径迁移脚本。
