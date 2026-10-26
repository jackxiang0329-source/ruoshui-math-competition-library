# 三千弱水 · GitHub 仓库整合审计（第一阶段）

> 审计日期：2026-10-26。范围：GitHub 连接可访问且归属 `jackxiang0329-source` 的仓库。**这是一份非破坏性审计和建议书，不是已经完成的重命名、跨库迁移或内容级去重报告。**

## 1. 审计结果和边界

- 通过 GitHub 已连接账户的 `list_repositories(owner=jackxiang0329-source)`、`list_repositories_by_affiliation(owner)` 核对：**10 个可访问仓库，当前全部 private，均未归档**。
- 读取了这 10 个仓库的根目录（GitHub Contents API），其中大部分另读取 README、主要书目目录、迁移/审计报告或重点子目录。
- **没有**下载和逐一哈希比对所有 PDF、ZIP、子模块原文件或私有大体量仓库对象；没有全面遍历每个文件、计算全库代码重复率；没有验证线上 Cloudflare、Vercel、GitHub Actions 的依赖和部署。
- 2026-10-24 的旧总索引列出 `Math_QQBot`、`Math_QQBot1021`、`AIforMath`、`ruoshui-qq-math` 等名称。当前 GitHub 连接对这些名称查询结果为 404/不在可访问仓库列表，**只能判定“当前不可访问”，不能推断一定已删除**。
- 历史质检文档中的数量反映其审计日，不应被误写成 2026-10-26 的全量实时统计。

## 2. 已核实仓库与建议归宿

| 当前仓库 | 当前职责/证据 | 建议目标 | 阶段 | 风险 |
|---|---|---|---|---|
| [math_tran](https://github.com/jackxiang0329-source/math_tran) | `books/` 下当前有 10 个书稿项目；独立质量/进度/CI | `ruoshui-math-books` | 保留为数学译著**权威源码**；重命名稍后 | 高：Release URL、CI、旧链接、本地镜像 |
| [math-book-translations](https://github.com/jackxiang0329-source/math-book-translations) | `图书翻译/` 当前有 14 个子项目，包含《实分析与复分析基础【Aksoy】》及其大量 TeX/QA 文件；另有 Git bundle | 逐书迁至 `ruoshui-math-books`；全部确认后将旧仓库归档 | **待迁移，不得立即归档** | 极高：独有书稿、版权、分支/历史 |
| [math-delivery-packs](https://github.com/jackxiang0329-source/math-delivery-packs) | ZIP/PDF/历史交付及旧总索引；2026-10-24 报告记录 58 个数学 ZIP | 已核实的正式成品逐步改用相应源码库 Releases；旧仓库最终只读归档 | 待验收 | 高：同名异版 ZIP、无源码成品、外部链接 |
| [math-problem-bank](https://github.com/jackxiang0329-source/math-problem-bank) | 竞赛、期刊、网络题库、历史 bundle；包含早期 `university-physics/` | `ruoshui-math-problem-archive` | 保留，划清原始资料与正式题库边界 | 中高：旧大学物理副本、海量资料 |
| [math-misc-notes](https://github.com/jackxiang0329-source/math-misc-notes) | 数学史、科普、专题、建模等 | `ruoshui-math-notes` | 低风险候选重命名 | 中：旧引用/本地同步 |
| [ruoshui-math-exam](https://github.com/jackxiang0329-source/ruoshui-math-exam) | Web 组卷系统、D1 migrations、部署脚本 | 保持原名 | 核心应用 | 高：生产迁移和线上依赖，**不并入题库资料仓库** |
| [ruoshui-qq-mathproblems](https://github.com/jackxiang0329-source/ruoshui-qq-mathproblems) | QQ 来源问题、独立编号、脱敏审核 | `ruoshui-math-qq-problems` | 可候选重命名 | 中：题目链接及出处引用 |
| [ruoshui-gaokao-math-archive](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-archive) | 高考真题/导数专项，11 个上游子模块和部分实体镜像 | `ruoshui-math-gaokao-archive` | 先完成来源/子模块审计，后重命名 | 高：来源许可证、gitlinks、镜像未完成 |
| [ruoshui-university-physics](https://github.com/jackxiang0329-source/ruoshui-university-physics) | 独立 TeX + 元数据，README 记录 100 道样板题（全部待独立复核） | `ruoshui-physics-bank` | 主动维护权威物理题库；重命名前确认引用 | 中 |
| [ruoshui-chemistry-bank](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank) | 目前以 README/设计原则为主，尚无专家审核发布题库 | 保持原名 | 核心新项目 | 低 |

**目标不是立刻把 10 个减少成 8 个。** 可以把“约 8 个维护中 + 2 个归档历史库”作为长期方向；只有把两份历史库的独有内容逐项移交成功后，才具备归档条件。

## 3. 有证据的交叉重叠

### A. 大学物理早期副本（强证据）

- 位置 A：`math-problem-bank/university-physics/data/problems.json`，24 道（六大模块各 4 道）。
- 位置 B：`ruoshui-university-physics/data/problems.json`，36 道历史快照。比较 24 个共同 ID：**全部存在；23 道原有字段完全一致，W003 的 `solution` 与 `answer` 有修订**。
- 位置 B 的 README 另说明如今权威来源为 `bank/<ID>/question.tex`、`solution.tex` 和 `meta.json`，已有 **100 道样板题**；因此第二份 `data/problems.json` 也不是最新版权威题面。
- **行动**：先对旧 24 道与新版 `bank/` 单题 TeX 及解答做 24/24 逐题核验，再考虑把位置 A 改为只读历史或从工作树移出；禁止直接删除、覆盖 W003 或据 JSON 快照宣称题目级同文一致。

### B. 数学译稿两库职责交叉（待逐书核查）

- `math_tran/books/` 共有 10 个子书目项目；`math-book-translations/图书翻译/` 有 14 个项目，包括 `实分析与复分析基础【Aksoy】`、Rudin、Zorich、波利亚等。
- 这是“**职责重复**”，不是已经证明的“24 本书内容重复”。现有目录标题不同，至少部分是**独有作品**，不能直接按仓库名归并或归档。
- **行动**：建立书籍唯一 ID / 作者 / 原著版本 / 语言 / TeX 入口 / QA / 图片 / 构建状态清单；逐书比对并迁移独有版本，保留历史及进度。

### C. 通用模板与译稿片段重复（已经登记）

已有 [QA_CLASSIFICATION_ROUND3.md](../QA_CLASSIFICATION_ROUND3.md) 给出 `glossary_math.tex`、`翻译质检规范.md`、`base.tex` 和贝尔科维奇译稿单章的跨库相同 Git blob SHA。
- 这些属于**模板复用/单文件重复**，不能推导为整本书或整个题库可安全删除。
- 优先建立受版本管理的公共模板/规范来源，不需要为每个同 SHA 文件建立一个新仓库。

### D. 交付 ZIP 的重复风险（未达到删除证据）

[QA_ZIP_CONTENTS_2026-10-24.md](../QA_ZIP_CONTENTS_2026-10-24.md) 记录：在当时的 58 个数学 ZIP 中，22 个只核对了中央目录、合计 208 个条目，另外 36 个尚未做相同检查；**未核 CRC、未全文比对**。还存在外部“300题”与包内 PDF“360题”的命名冲突。
- 文件名相似、容量接近、单一 blob SHA 相同、解压目录相似等需要分等级看待。
- 只有对比题目来源、内部文件 SHA、作品版本、页数、排版构建记录后才能确认“内容冗余”。

## 4. 命名和职责规则

- 统一前缀 `ruoshui-`，全部小写、连字符，不用下划线及含糊缩写。
- 推荐主模式：`ruoshui-<学科>-<用途>`，如 `ruoshui-physics-bank`；避免一会儿 `math-...` 一会儿 `...-math...`。
- `*-books` 保存可构建出版级书稿源码，按 `books/<book-id>/` 一书一工程。
- `*-archive` 保存带来源、固定版本、授权状态的原始资料；不能仅因资料进入 archive 就当作题库已审核。
- `*-bank` 存结构化题目、唯一题号、答案与 QA；正式组卷系统只读取已审版本索引。
- `*-exam` 是应用/组卷服务，不将教材或历史成品整体放入应用代码仓库。
- 相同题目跨系统使用稳定 `source_id`、`problem_id`、`source_sha`、`review_status`，避免多份文本成为多个事实来源。
- 正式 PDF 优先由原始源码 CI 生成并上传 Releases；历史 ZIP、原文、无法复编素材按归档证据另行保存。

## 5. 分阶段迁移及验收门禁

1. **P0：冻结误操作**：在所有关键仓库保留默认分支/历史、记录当前 commit SHA、分支/标签/Release、依赖 URL、备份回滚点；不直接删除历史。
2. **P1：统一治理导航**：维护本报告和机器可读清单；统一 README/Description/Topics，不在未完成迁移时声称新 URL 已生效。
3. **P2：低风险重命名**：先审 `math-misc-notes`、QQ/Physics 的 Actions、Pages、Webhook、本地 remote 与相关反向引用；确认后逐个改名并运行回归测试。
4. **P3：历史书稿逐书迁入**：以独有的 Aksoy 等工程起步；每书比对 TeX/插图/术语/QA/版权记录，保持固定 ID 与 git 历史可追溯；完整构建验收前原仓库不得归档。
5. **P4：题库去重**：先核旧物理 24 题（尤其 W003）；再建跨库 SHA+文本规范化相似度提示，不自动删除模板/题面/题解。
6. **P5：PDF/ZIP 迁移**：逐包校验 CRC、内部 SHA、版本、页数、来源许可证和重建能力；对没有等价发布位置的包保留原地址。
7. **P6：最后归档**：完成链接修正、所有独有内容校验、权限/密钥/构建审核，再分别归档旧版译稿库及交付包库（而不是删除）。

### 重命名注意

GitHub 通常重定向旧仓库链接和 git remote，但**GitHub Pages 项目网址**不享有同样保障；**被别的工作流用 `uses: owner/old-repo@...` 引用的 GitHub Action 不会自动重定向**。必须先排查外部调用及本地仓库配置。见 [GitHub 官方重命名说明](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository)。归档会让仓库只读，见 [GitHub 官方归档说明](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories)。

## 6. 后续需要形成的证据表

| 清单 | 验收依据 |
|---|---|
| 全部仓库的源/目标 URL 映射 | ID、默认分支 SHA、Actions、Pages、Releases、子模块 |
| 全部书稿归属表 | 原书名/版本、独立 TeX 工程、图像、QA、可复编、历史来源 |
| 跨库重复候选表 | Git blob SHA、源文件 SHA-256、归一化题干相似度、人工判定 |
| ZIP 内容审计表 | CRC、成员 SHA、目录清单、PDF 页数和版本、许可 |
| 迁移验收和回滚表 | 新旧位置、测试记录、核验人、完成时间、撤销步骤 |

> 当前这一阶段只提交审计和建议文件；无删除、重命名、仓库归档、生产部署或自动清理。