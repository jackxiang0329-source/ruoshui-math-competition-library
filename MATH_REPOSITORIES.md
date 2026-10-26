# 三千弱水 · GitHub 数学仓库总索引

> **2026-10-26 更新提示：** 本文是 2026-10-24 的历史导航快照，部分仓库链接已不在当前可访问仓库清单中。后续操作请优先查看 [最新的 10 仓库整合审计](docs/REPOSITORY_AUDIT_2026-10-26.md) 与 [机器可读仓库清单](docs/repository-registry-2026-10-26.json)。审计中提及的拟重命名目标**尚未生效**，请勿把旧库当作已归档或已删除。

最近核查：2026-10-24。按照 **生产源码 / 数学题库 / 交付成品 / 数学研究 / 软件项目** 分类，不按 ZIP/PDF 格式划分仓库。

## 一、书稿与翻译

| 仓库 | 角色 | 存储约定 |
|---|---|---|
| [math_tran](https://github.com/jackxiang0329-source/math_tran) | 正在推进的数学书籍翻译、LaTeX、数学质检、CI | 每本书单独 `books/<id>/`；不上传重复的整书 PDF/ZIP |
| [math-book-translations](https://github.com/jackxiang0329-source/math-book-translations) | 较早独立翻译项目与本地快照 | 每书一目录；保留原译稿及 `_history/` Git bundle |
| [math-delivery-packs](https://github.com/jackxiang0329-source/math-delivery-packs) | 完整 PDF 与 ZIP 交付物 | 按竞赛/考试/期刊/教材/专题/科普/研究再按学科细分 |

## 二、题库与研究资料

| 仓库 | 角色 | 存储约定 |
|---|---|---|
| [math-problem-bank](https://github.com/jackxiang0329-source/math-problem-bank) | 竞赛、期刊征解、考试、社区帖子、专题习题、数学文献 | 按来源分，不把普通习题和社交帖子混入竞赛、期刊 |
| [ruoshui-qq-mathproblems](https://github.com/jackxiang0329-source/ruoshui-qq-mathproblems) | QQ 群征集/交流的独立试题 | 单题编号、题源、严格质检、隐私脱敏 |
| [math-misc-notes](https://github.com/jackxiang0329-source/math-misc-notes) | 数学分析报告、科普、MSE、数学人物及建模 | 区分数学专业材料和跨学科补充材料 |

## 三、应用程序与题库服务

| 仓库 | 角色 | 分类说明 |
|---|---|---|
| [ruoshui-math-exam](https://github.com/jackxiang0329-source/ruoshui-math-exam) | 数学考试系统及题库管理 Web 应用 | 源代码 / 数据库迁移 / 测试 / 部署；不是 PDF 仓库 |
| [Math_QQBot](https://github.com/jackxiang0329-source/Math_QQBot) | 数学 QQ 机器人与试卷服务 | 机器人代码与服务配置 |
| [Math_QQBot1021](https://github.com/jackxiang0329-source/Math_QQBot1021) | 另一个 QQ 机器人与题库版本 | 暂保持独立；未验证可与上一个直接合并 |

## 四、保留的空仓库

- [AIforMath](https://github.com/jackxiang0329-source/AIforMath)：当前无提交的空仓库；未擅自作为其他项目的资料库。
- [ruoshui-qq-math](https://github.com/jackxiang0329-source/ruoshui-qq-math)：当前空仓库；QQ 群试题实际使用 `ruoshui-qq-mathproblems`。

## ZIP、bundle 和分卷压缩资源的区别

1. **交付 ZIP**：主目录应在 `math-delivery-packs/GPT翻译汇总/`，目录按内容主题再细分。2026-10-24 已在本仓库调整 60 个 ZIP 的位置；详见 [交付清单](CATALOG.md) 与 [文件迁移对照](GPT翻译汇总/_管理/归类对照_2026-10-24.tsv)。
2. **书稿项目自带 ZIP**：可跟随独立书稿项目保存，如 `math-book-translations/图书翻译/数学分析原理【Rudin】/归档压缩包/`。不能仅凭同名就断言和交付仓库的 ZIP 是同一版。
3. **Git `.bundle`**：`math-problem-bank/_history/` 的 3 个、`math-book-translations/_history/` 的 1 个，是仓库历史封装，**不能按普通教材压缩包移动或去重**。
4. **插图分卷归档**：`math_tran/books/math-made-visual-cn/figure-assets/figures.tar.gz.part001` 至 `part017` 是一个插图归档的 17 个分卷，必须全部保留并按书本说明拼接、验 SHA-256，不能把每个分卷当独立 ZIP。
5. **非数学交付材料**：AI 智能体、RAG、后端架构等已从数学科普独立归入 `非数学资料/计算机与人工智能/`，避免混入数学分类；尚未迁移到另一个独立仓库。

## 以后新增内容的归档顺序

- 翻译中的书籍先放 `math_tran/books/<book-id>/`；有独立历史的旧译稿仍在 `math-book-translations/`。
- 真题、征解题、社交数学问题归 `math-problem-bank/` 对应来源；QQ 群分享题使用独立 QQ 题目编号仓库。
- 经确认的交付 PDF/ZIP 归 `math-delivery-packs/`，**首先识别题目类型及书稿主题，其次标记交付格式**。
- 软件和机器人代码不投放进资料归档仓库。
- 清理重复大包之前必须比较 SHA-256、项目版本、页数、源码及构建状态；**不能只比较文件名**。

## 审核边界与回滚

这次已逐项对照仓库树和文件名、文件类型。通过 Git blob/tree SHA 验证**搬运没有修改文件字节**，但没有解压 60 个大型 ZIP 逐个核对内页与版本内容。因此分类依据是已有文件名、项目描述和目录上下文，不应描述为“逐包内容已全面质检”。四个做过实际目录调整的仓库均有 `backup/pre-classification-2026-10-24` 备份分支。

**警示**：`math-delivery-packs`、`math-problem-bank`、`math-book-translations`、`math-misc-notes` 的原始本地镜像目录也需同步迁移；直接从旧目录重新拷贝会再次引入错误分类。
