# 三千弱水 · GitHub 仓库总索引

## 2026-12-14 当前仓库与整理原则

> 历史审计归档：2026-10-26 的[十库整合审计](docs/REPOSITORY_AUDIT_2026-10-26.md)及[机器可读清单](docs/repository-registry-2026-10-26.json)仅供追溯当时的建议和风险，不代表当前仓库状态或已生效的重命名。现行清单与治理规则以本页 2026-12-14 记录为准。

通过 GitHub 仓库列表与默认分支递归 Git tree 分批核查：22 个未归档仓库，17 个私有、5 个公开；全部默认分支为 main。以下为本轮扫描时点的文件数（非原子快照；并行维护可使数字变化），不含目录、历史分支、子模块内部与压缩包内部。

| 仓库 | 职责 | 可见性 | 跟踪文件 |
| --- | --- | --- | ---: |
| [ruoshui_math_tran](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/translations) | 数学译著 | 私有 | 1080 |
| [ruoshui-math-notes](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/lecture-notes) | 数学讲义与研究 | 私有 | 3078 |
| [ruoshui-math-problem-archive](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/problem-collections) | 数学综合资料归档 | 私有 | 2403 |
| [math-delivery-packs](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/delivery-packs) | 交付成品与总索引 | 私有 | 136 |
| [ruoshui-math-exam](https://github.com/jackxiang0329-source/ruoshui-math-exam) | 组卷应用 | 私有 | 150 |
| [ruoshui-gaokao-math-archive](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/tree/main/gaokao) | 高考数学 | 私有 | 1518 |
| [ruoshui-physics-bank](https://github.com/jackxiang0329-source/ruoshui-physics-bank) | 物理题库 | 公开 | 111 |
| [ruoshui-chemistry-bank](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank) | 化学题库 | 公开 | 195 |
| [ruoshui_math_kaoyan](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/tree/main/postgraduate) | 考研数学 | 私有 | 540 |
| [ruoshui-physics-trans](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/physics/translations) | 物理译著 | 私有 | 1471 |
| [ruoshui-highschool-math](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/highschool) | 高中数学 | 私有 | 445 |
| [ruoshui-national-olympiads-bank](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank) | 奥赛上游资料镜像 | 公开 | 5968 |
| [ruoshui-math-analysis](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis) | 数学分析 | 私有 | 954 |
| [ruoshui-website](https://github.com/jackxiang0329-source/ruoshui-website) | 弱水百宝箱 | 公开 | 1267 |
| [ruoshui-linear-algebra](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/linear-algebra) | 线性代数 | 私有 | 80 |
| [ruoshui-college-math-competition](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/university) | 大学数学竞赛 | 私有 | 373 |
| [ruoshui-analytic-geometry](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analytic-geometry) | 解析几何 | 私有 | 37 |
| [ruoshui-qqbot](https://github.com/jackxiang0329-source/ruoshui-qqbot) | QQ机器人 | 私有 | 586 |
| [ruoshui-complex-analysis](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/complex-analysis) | 复分析 | 私有 | 107 |
| [ruoshui-electrical-electronics](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/engineering/electrical-electronics) | 电工电子 | 私有 | 853 |
| [ruoshui-probability-statistics](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/probability-statistics) | 概率统计 | 私有 | 83 |
| [RHMath-Micro](https://github.com/jackxiang0329-source/RHMath-Micro) | 中文数学专用小模型研发 | 公开 | 295 |
| 合计 | 22 库 | 17 私有 / 5 公开 | 21730 |

### 去重与架构治理（当前执行口径）

- 暂停以仓库数量为指标的大规模合并；保留独立学科、应用、上游镜像与交付仓库。统一入口、版本化模板、质检方法及编译说明，优先复用现有 vendor 与 templates 结构。
- 按 Git blob SHA 识别完全相同的内容；同名、同尺寸、相似题干或不同版本均不足以证明重复。先核对权威源、文件引用、构建、版权、访问级别及历史来源，再合并或移除。保留独立编译所需的类文件、字体、图像、许可和发布包；不要将私有内容或路径索引公开。
- 冻结审校证据及原始扫描件；跨仓库的重复审校记录只有在确认无需离线读取、固定来源提交和旧路径兼容后才能改成引用。不同版本的题解不按重复处理；同一题的不同独立证明应保留。
- 优先清理经验证的无引用重复副本、临时文件和可重建缓存。路径变化需同步修改引用；建立可回滚提交，执行实际测试和构建后才能称为验收通过。不重写 Git 历史、不强推、不删除整个仓库。
- 本轮默认分支扫描未发现匹配 .DS_Store、Thumbs.db、desktop.ini、__pycache__ 文件、.aux、.synctex.gz、.fls、.fdb_latexmk、.pyc 的跟踪文件。此结论不涵盖其他缓存类型或未跟踪文件。
- 分批指纹比较发现模板、许可证、封面/logo、试题配图及迁移审校稿的相同 blob。典型候选：数学讲义与数学分析两库高数上 500 题第63–67轮审校原稿；综合数学资料归档与大学竞赛库匈牙利竞赛 1992–2000 中文原稿；QQ机器人两份手册的四张同源截图。均须核对引用及职责后再去重，不将相同 blob 自动视为垃圾。Git 本身已在单仓对象库中复用相同 blob，路径精简不等于历史仓库磁盘缩减。
- math-delivery-packs 仅作为现有总索引和交付入口，非各学科的唯一源码库。新增版本以原项目权威源码为准，发布包只保留必要交付版本。先做可回滚的小批次整理，不改变公开/私有属性。

### 全仓长期治理总原则（2026-12-14 补充）

**仓库可以独立，正式源码必须唯一，公共规范必须统一，无用重复文件必须清理，有价值的历史成果必须保留。所有仓库的文件、目录和名称必须精简、简单、清晰；无用分支尽可能全部清理。** 本原则适用于全部现有及新建仓库的开发、译著、题库、讲义、交付和维护工作。

- 文件结构：按项目职责选择必要的现有目录（如 src、books、bank、docs、tools、tests、assets、vendor），不为统一形式而新建空目录；根目录仅留主要入口、构建配置和必要功能目录。减少无意义层级，不设置僵硬深度上限；按真实项目边界组织内容。
- 命名：新建普通文件、目录沿用小写英文 snake_case，工作流沿用 kebab-case；短、准确、稳定，必要时保留学科、题号、版本、原卷年份和语言标识。README.md、LICENSE、AGENTS.md、main.tex 及框架、上游数据约定优先。避免 final_final、new_new、copy、临时批次堆叠等无意义名称。存量路径改名必须检查大小写冲突、链接、引用、CI、部署及本地兼容，不能一键粗暴改名。
- 内容：同一成果只有一个正式维护源。保留独立编译必需依赖、合法授权、原始文献、可追溯审校证据及独立证明。历史报告优先追加既有账本或汇编并保留原提交；可重建产物、空壳、无引用副本及失效临时脚本按证据删除。不把重复字节等同于无用。
- 分支：main 为唯一默认正式维护分支。活跃工作使用简短的 feat/<topic>、fix/<topic>、qa/<topic>、docs/<topic> 等临时分支；避免每轮质检永久新建分支。已合并且无未保留成果、无活跃 PR、无保护规则、无部署/工作流/文档引用的分支及时删除。长期维护或发布分支按实际需要保留；备份分支的独有历史先验证可恢复的固定引用或授权归档，再精简。
- 分支清理门槛：逐一记录仓库、分支、最新 head SHA、main SHA、比较结果、PR、保护和外部引用。ahead_by=0 仅为可清理候选；squash/rebase 合并需要核查等价补丁及合并记录。存在未合并提交、独有资料、当前 Agent 并行写入或用途不明时不得直接删除。删除前重新确认远端 head 未变化；不得强推、重写历史、删除 main 或为了降低数量而牺牲可恢复性。
- 验收：每轮推进同时检查重复、目录、命名和分支，不另外制造重复规范文件；小批次提交、复核改动与引用，执行相关构建和测试。明确已提交、已测试、已发布、待核与权限受限的状态。

#### 分支初始盘点（2026-12-14）

通过 GitHub branches API 逐库分页读取全部 22 库，共 602 个分支，其中 580 个非默认分支。分批读取非原子快照，数量可随并行工作变化；不代表 580 个均可删除。

| 仓库 | 分支数 |
| --- | ---: |
| [ruoshui_math_tran](https://github.com/jackxiang0329-source/ruoshui_math_tran/branches) | 105 |
| [ruoshui-math-notes](https://github.com/jackxiang0329-source/ruoshui-math-notes/branches) | 106 |
| [ruoshui-math-problem-archive](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/branches) | 14 |
| [math-delivery-packs](https://github.com/jackxiang0329-source/math-delivery-packs/branches) | 8 |
| [ruoshui-math-exam](https://github.com/jackxiang0329-source/ruoshui-math-exam/branches) | 5 |
| [ruoshui-gaokao-math-archive](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-archive/branches) | 11 |
| [ruoshui-physics-bank](https://github.com/jackxiang0329-source/ruoshui-physics-bank/branches) | 77 |
| [ruoshui-chemistry-bank](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank/branches) | 13 |
| [ruoshui_math_kaoyan](https://github.com/jackxiang0329-source/ruoshui_math_kaoyan/branches) | 34 |
| [ruoshui-physics-trans](https://github.com/jackxiang0329-source/ruoshui-physics-trans/branches) | 1 |
| [ruoshui-highschool-math](https://github.com/jackxiang0329-source/ruoshui-highschool-math/branches) | 2 |
| [ruoshui-national-olympiads-bank](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank/branches) | 1 |
| [ruoshui-math-analysis](https://github.com/jackxiang0329-source/ruoshui-math-analysis/branches) | 9 |
| [ruoshui-website](https://github.com/jackxiang0329-source/ruoshui-website/branches) | 178 |
| [ruoshui-linear-algebra](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/branches) | 2 |
| [ruoshui-college-math-competition](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/branches) | 26 |
| [ruoshui-analytic-geometry](https://github.com/jackxiang0329-source/ruoshui-analytic-geometry/branches) | 2 |
| [ruoshui-qqbot](https://github.com/jackxiang0329-source/ruoshui-qqbot/branches) | 2 |
| [ruoshui-complex-analysis](https://github.com/jackxiang0329-source/ruoshui-complex-analysis/branches) | 1 |
| [ruoshui-electrical-electronics](https://github.com/jackxiang0329-source/ruoshui-electrical-electronics/branches) | 1 |
| [ruoshui-probability-statistics](https://github.com/jackxiang0329-source/ruoshui-probability-statistics/branches) | 1 |
| [RHMath-Micro](https://github.com/jackxiang0329-source/RHMath-Micro/branches) | 3 |
| 合计 | 602 |

抽样比较 main：ruoshui-physics-bank 的 compact-bank-six-topics 为 behind（ahead=0、behind=35），列为待查 PR、保护和引用的删除候选；ruoshui-math-notes 的 audit/beautiful-integrals-round80、ruoshui_math_tran 的 calculus-qa-round1-20261021、ruoshui-website 的 chat-android-1.0.1、ruoshui-math-analysis 的 build/problem-solving-guide-pdf 均有 1 个独有提交（diverged），须查明是否已等价迁入或保留后再处理。当前连接未提供删除远端 Git ref 操作，本轮仅完成分支盘点和抽样比较，未实际删除分支。全量候选鉴定、引用检查与安全删除仍待执行。

#### 2026-12-14 续审：高数500题跨仓库重复稿清理

- [数学分析仓库 0188f42](https://github.com/jackxiang0329-source/ruoshui-math-analysis/commit/0188f423c800621f01222356b9d1cbb3378c5730)：删除已迁入数学讲义仓库的五份第63—67轮候选稿副本（57,899字节），保留一个迁移入口、逐文件固定历史链接与原 Git blob SHA；正式归档仍位于 [数学讲义仓库](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/lecture-notes/gaoshu-upper-final-500/audit/imported-math-analysis)。前后完整 Git tree 对比通过：跟踪文件954→949，只有五份重复稿删除及一份 README 更新，其他 blob 不变，目标现行五份文件 SHA 与原稿完全一致。两个当时开放的数学分析 PR 均未修改该路径。未执行 XeLaTeX（未改编译源），旧 main 文件级链接需使用迁移入口中的固定历史链接。没有删除分支。

#### 2026-12-14 续审：施魏策尔竞赛历史稿去重

- [大学数学竞赛仓库 6f99d15](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/commit/6f99d15bc77bdb2921a34ff2215a1338d47fd32e)：删除与综合题库完全相同的1992—2000历史中文稿副本（70,761字节，blob `30a02e1e8af704ffb156b4094f1c76d875ba38b1`），保留本库历史固定链接及综合题库原始资料固定链接。前后完整 Git tree 对比通过，373→372文件，仅修改 README 和删除一份重复稿；五个 LaTeX 文件及其他所有文件 blob 不变。四份年代正文合计34章；独立程序实际校验六份 JSON 原文包中全部67份原文的路径唯一性、UTF-8 字节数及 Git blob SHA-1，共929,974字节，全部通过；同时回读两个历史稿并确认正文完全一致。本轮未运行原 Python 恢复工具或 XeLaTeX，不等同于数学证明或排版终审。综合题库其他赛事独有原始PDF和编译依赖不动；跨库不同版本的正式正文尚待逐项目比对，不因同名删除。

#### 2026-12-14 续审：共享质检规范与数学分析分支清单

- [数学分析 6b99414](https://github.com/jackxiang0329-source/ruoshui-math-analysis/commit/6b9941462cedaf7075e443fe9ec9b4e5d2230373)：撤下专题 open-analysis-and-number-theory 中重复的翻译质检规范（4,765字节，blob `5aa38c99d3777e0d4719d1c1287c58854e013a47`），复用 Gärding 译著原规范；保留固定历史链接。完整树对比949→948个文件，仅删除该副本并更新专题 README；新 README 的全部三个相对链接解析均存在。两个开放 PR 的文件列表均未涉及该目录。TeX、PDF 及其他文件保持原 blob；未执行 XeLaTeX，未查到该提交触发的 push workflow。
- 数学分析仓库8个非默认分支逐一按固定 head 与 main 比较（main `6b9941462cedaf7075e443fe9ec9b4e5d2230373`）。3个纯祖先备份分支列为优先清理候选，5个有独有提交，暂保留：

| 分支 | head | ahead | behind | 结论 |
| --- | --- | ---: | ---: | --- |
| backup/pre-deep-simplify-2026-11-22 | cbb28ecc21d097f8f8a3ca3f993855e4b4655972 | 0 | 415 | 祖先，待查引用 |
| backup/pre-simplify-2026-11-22 | ba6e6ad4fbdbff51b981a8cc064f025df2afd8be | 0 | 424 | 祖先，待查引用 |
| backup/pre-topic-3003-refactor-2026-11-22 | e32b19f30117f8f9331c424e31cf0ce2d8743c2a | 0 | 353 | 祖先，待查引用 |
| build/problem-solving-guide-pdf | ed91ff8fd82d77e7e8950f9d3e9de24da49e5e34 | 1 | 1433 | 保留待核 |
| integration/biler-analysis-solutions | aa4003c6d96c92ad455ee93c6e3588efb8228596 | 25 | 1345 | 开放PR #1 |
| qa/publishing-audit-3003-20261122 | 73d4a1c6fffd57c76164285021687f4afd189cdf | 10 | 286 | 开放PR #3 |
| refactor/graduate-analysis-algebra-20261122 | 056dd2cad6d012f419faec8bc6a01a0707ecb51a | 1 | 287 | 保留待核 |
| verify/problem-solving-guide-123 | 052460ff40b8fe4bc57a3d7a1c16bc1759f81cbf | 1 | 1408 | 保留待核 |

分支列表均报告未保护；但删除前仍需复核 ruleset、文档/工作流引用、当前 head 和并行工作。连接缺少远端分支删除操作，本轮未删除任何分支。22库清单已重新核对，重点扫描5库；不将其表述为22库全量新编译。

#### 2026-12-14 续审：电工电子图像复用及六库分支核查

- [电工电子 4da1794](https://github.com/jackxiang0329-source/ruoshui-electrical-electronics/commit/4da1794af91d8110ca1a2c02bbffcd5e2a3d5a11)：国家电网2000题工程的 image_177.jpg 与 image_018.jpg 同 blob `eccfbe00b2bc8312a8a2e9dd106ca1f31b1c5a78`（36,599字节），删除前者并将正文唯一一次旧路径引用改用后者。完整树对比853→852个文件，仅一份 TeX、一份 README、一个图像发生变动；新旧 TeX 文本除单个路径替换外完全一致。六份 TeX 的574处匹配到的显式 images/ 图像路径（573个不同路径）全部存在；主入口5个 input 文件全部存在。历史图片可由原提交恢复。README 旧编译成绩不代表新编译；本地 GitHub 域名无法解析、无法完整检出私有仓库，提交后未查询到 push workflow，未完成本次全书 XeLaTeX 验收。
- 本轮重新核对22库清单、完整扫描数学译著、物理译著、高中数学、考研数学、数学讲义、电工电子六库（7,486个跟踪文件，非原子快照）；未发现本轮匹配的常见编译缓存。高数500题的两组历史相似度 TSV 共86份同 blob 文件，其中现行校验脚本依赖第106轮文件，且开放PR #55 正在修改该项目 README、校验脚本及正文；保留全部轮次证据，不与活跃修订并行清理。后续宜统一历史轮次映射而非直接删除。
- 另逐一比较6库15个非主分支，9个已是 main 祖先、6个有独有提交。以下以固定分支头为依据，所有删除候选仍须核对最新 head、引用、保护规则和并行工作；未实际删除分支。

| 仓库 | 分支 | 固定 head | ahead | behind | 结论 |
| --- | --- | --- | ---: | ---: | --- |
| ruoshui-math-exam | archive/pre-file-consolidation | 0e4feaf7d642d7113ee3320e57fd22e9c1fb976a | 0 | 5 | 候选 |
| ruoshui-math-exam | exam/federated-practice-20261206 | 0360823e92994c6d292f750ae65fa09c33b4bf50 | 30 | 0 | 开放PR #5 |
| ruoshui-math-exam | feat/four-chemistry-bank-foundation-20261026 | 92724845232e7ee325d552c31a02392119ca9ce6 | 20 | 9 | 保留待核 |
| ruoshui-math-exam | feat/syllabus-source-wave-2027-oct24 | a938d62bd22c22174d8cded37ea9c6a5ef9815a8 | 613 | 9 | 开放PR #2 |
| math-delivery-packs | archive/pre-file-consolidation | 4ffaf7f3ee9d2f0b5b6715eea0e3f2110cbcc5c6 | 0 | 22 | 候选 |
| math-delivery-packs | audit/repository-consolidation-2026-10-26 | 24f221c3ac2b50b52e71f7ffb0df8b08c5ff765d | 3 | 23 | 开放PR #1 |
| math-delivery-packs | backup/pre-classification-2026-10-24 | daa7218eb73053877bd3062265b58ad2df676410 | 0 | 40 | 候选 |
| math-delivery-packs | backup/pre-classification-qa2-2026-10-24 | ac67a2241e9e9d68c4df350066cbdf7e191c161e | 0 | 35 | 候选 |
| math-delivery-packs | backup/pre-classification-qa4-2026-10-24 | 45f5e9bf0005ab2028e65afbe97bd1c3e2c68889 | 0 | 25 | 候选 |
| math-delivery-packs | backup/pre-classification-qa5-2026-10-24 | b579a341bb50ebbb2491c11c11ae239753900a93 | 0 | 24 | 候选 |
| math-delivery-packs | consolidation/route-deliveries-20261214 | 0b6c787eca765f1a040da0af5c7fd7bc347f5aaa | 0 | 7 | 候选 |
| ruoshui-highschool-math | archive/pre-round2-consolidation | 8c4a224d7fc12ef0901b7a54ef1816dfaa6ed028 | 0 | 75 | 候选 |
| ruoshui-qqbot | consolidation/napcatqq-20261214 | 4ad406df614953a5226d49d0f42ff96ac6739e1e | 0 | 3 | 候选 |
| ruoshui-linear-algebra | consolidation/analytic-geometry-notes-20261214 | 38288547722b73df8d82a5bba32958f39cadd9c8 | 2 | 0 | 开放PR #1 |
| ruoshui-analytic-geometry | consolidation/pinned-template-20261214 | 048187aea8352bf6e3ce3d7f2b3e3b603ae3bcef | 3 | 0 | 开放PR #1 |

#### 2026-12-14 续审：全仓复查、电工电子图片去重与交付分支

- 本轮再次从当前连接读取22个仓库的默认分支递归 Git tree，均完整返回（非原子快照；并行更新可能使数字变化），共观察到 21739 个跟踪 blob 路径（含本次去重后的电工电子树；未读取 ZIP 内部、子模块内部或全部历史分支）。常见系统缓存、TeX 临时产物、Python 字节码以及 `.bak`、`.tmp`、`.swp`、`.log` 匹配项均未发现。分支分页观察共 603 个，其中 581 个非默认分支；不代表全部可删除。
- [电工电子仓库 4da1794](https://github.com/jackxiang0329-source/ruoshui-electrical-electronics/commit/4da1794af91d8110ca1a2c02bbffcd5e2a3d5a11)：国家电网2000题项目删除一个36,599字节的同 SHA 图片副本，保留 `image_018.jpg`（blob `eccfbe00b2bc8312a8a2e9dd106ca1f31b1c5a78`），原 `image_177.jpg` 可从固定旧提交 `d69d699fe69df53c5a9f25b5268180c5e0c67d5c` 恢复。完整树比对853→852个文件，仅一处正文引用、项目 README 和删除图片三项变化；正文除路径替换外完全一致。实际复核6个 TeX 文件574处匹配的显式图片引用均存在，旧路径无残留。[远程构建49265337401](https://github.com/jackxiang0329-source/ruoshui-electrical-electronics/actions/runs/49265337401) 为failure，作业未提供步骤；本地克隆因 github.com DNS 解析失败而不可用，未完成本次整书编译，不能以历史641页构建冒充此次验收。
- 数学讲义仓库高数500题审计目录发现两组相同 blob 的历轮相似度报告，其中一组为仅含表头的报告；活跃构建脚本仍引用第106轮报告，其他历史记录有链接。暂保留，后续须先建立固定历史映射并更新全部引用。独立图书入口、许可、模板和必要资产即使字节一致也不直接删除。
- 当前活跃入口校正：[QQ机器人 main 入口](https://github.com/jackxiang0329-source/ruoshui-qqbot/blob/main/bot.py)、[插件](https://github.com/jackxiang0329-source/ruoshui-qqbot/tree/main/plugins)、[运行工具](https://github.com/jackxiang0329-source/ruoshui-qqbot/tree/main/ops)。NapCatQQ 的旧 README 快照已在[机器人历史文档](https://github.com/jackxiang0329-source/ruoshui-qqbot/tree/main/docs/legacy-napcatqq)；不据此声称原仓库全部历史已迁入。QQ 数学试题的 [迁移分支](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/consolidation/qq-problems-20261214) 与综合数学资料 main 比较仍有6个独有提交、落后8个提交，保持独立待验，不将分支稿视为正式源码。RHMath-Micro 是中文数学专用小模型研发项目，独立保留。

交付仓库7个非默认分支的固定 head 比较（main `c5e1c2b44ae9266f3996d7150fc1d5540309c542`）：

| 分支 | head | ahead | behind | 处置 |
| --- | --- | ---: | ---: | --- |
| archive/pre-file-consolidation | 4ffaf7f3ee9d2f0b5b6715eea0e3f2110cbcc5c6 | 0 | 23 | 候选，检查引用 |
| audit/repository-consolidation-2026-10-26 | 24f221c3ac2b50b52e71f7ffb0df8b08c5ff765d | 3 | 24 | 保留独有提交 |
| backup/pre-classification-2026-10-24 | daa7218eb73053877bd3062265b58ad2df676410 | 0 | 41 | 候选，README有历史引用 |
| backup/pre-classification-qa2-2026-10-24 | ac67a2241e9e9d68c4df350066cbdf7e191c161e | 0 | 36 | 候选，README有历史引用 |
| backup/pre-classification-qa4-2026-10-24 | 45f5e9bf0005ab2028e65afbe97bd1c3e2c68889 | 0 | 26 | 候选，检查引用 |
| backup/pre-classification-qa5-2026-10-24 | b579a341bb50ebbb2491c11c11ae239753900a93 | 0 | 25 | 候选，检查引用 |
| consolidation/route-deliveries-20261214 | 0b6c787eca765f1a040da0af5c7fd7bc347f5aaa | 0 | 8 | 候选，检查引用 |

均未报告分支保护，但有开放 PR #1；需核对其 head、规则、外部引用与并行写入。连接不支持删除远程 Git ref，本轮未实际删除分支。所有删除候选保留至可安全执行，不改变仓库可见性或重写历史。

#### 2026-12-14 续审：分支筛查工具

- 本轮重新核对22库清单，深审线性代数、解析几何、复分析、概率统计、组卷、电工电子、物理题库、化学题库、高考数学、国际奥赛、弱水百宝箱及RHMath-Micro共12库，10,663个跟踪文件（非原子快照）。未删除文件：保留上游题号映射和不同用途图标。
- 复用综合题库既有工具目录，新增 [branch_candidates.py](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/problem-collections/docs/consolidation/branch_candidates.py)，提交 [eae9d37](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/commit/eae9d37caf75689061ee908218de44e312fdf662)。Python字节码编译及真实临时Git仓库9项检查通过，回读blob与本地一致。详见[验收记录](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/problem-collections/docs/consolidation/QA-2026-12-14.md)。只读筛查不替代删除前核验，未实际删除分支。
- 电工电子远端失败任务49265337401的步骤为空，日志请求返回BlobNotFound，无法确定失败原因；不重复登记先前已记录的构建失败。本轮未完成全仓LaTeX编译。

#### 2026-12-14 续审：统一书稿质量规范及固定历史引用

- 核对22库清单，完整扫描数学译著、数学分析、数学讲义、交付归档、综合题库5库共7,671个跟踪文件（分批非原子快照）。两库书稿质量规范完全同字节；跨库同字节 glossary_math.tex 属独立TeX依赖候选，本轮保留。
- [数学分析 8077e61](https://github.com/jackxiang0329-source/ruoshui-math-analysis/commit/8077e61cc1c5f3dbfdade51557abc0687bd2f880)：数学译著仓库 [docs/math-book-quality-standard.md](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/mathematics/translations/docs/math-book-quality-standard.md) 作为唯一维护规范，原blob `812ab6d7a5a80d168c4cace452992b0ea5a0ee91` 完整保留。数学分析同路径改为兼容入口（8846→1197字节），保留同库固定历史回退链接；不因跨库访问差异而放宽质检。
- 同一提交将 repository-organization.md 中3个 backup 分支链接改为固定祖先提交 cbb28ecc21d097f8f8a3ca3f993855e4b4655972、ba6e6ad4fbdbff51b981a8cc064f025df2afd8be、e32b19f30117f8f9331c424e31cf0ce2d8743c2a；逐一 compare 确认 ahead=0。主分支回读，该文档旧 backup 链接0处，完整树仅两份管理文档变化，跟踪文件948不变，两个开放PR不涉及两份文件。此举仅解除已核实文档的分支依赖，不代表全库或外部引用均已清除；未删除分支，未改数学或编译源码，未执行XeLaTeX。

#### 2026-12-14 续审：组卷历史入口与本地编译回归

- 核对22库清单，扫描数学分析、综合题库、大学竞赛、交付归档、QQ机器人5库共4,444个跟踪文件，并专项核查组卷系统150文件、README及12份顶层docs Markdown。 [组卷系统 1d73cf0](https://github.com/jackxiang0329-source/ruoshui-math-exam/commit/1d73cf0d7fdb36a81e21d2bf63e56c292ba135da) 仅将历史样卷入口由 archive/pre-file-consolidation 改为固定提交 [0e4feaf](https://github.com/jackxiang0329-source/ruoshui-math-exam/tree/0e4feaf7d642d7113ee3320e57fd22e9c1fb976a/examples)，比较确认 ahead=0、behind=5，8份历史PDF全部存在。前后完整树150→150，仅README变化，主分支回读通过。未清理远端分支。
- 实际在 Node v22.16.0、XeLaTeX/CTeX 本地环境，取现行组卷源码 src/latex.js (blob a9f46eee399d2a2242288cd285f61a4c10a839b0) 及 src/blueprints.js (blob 2d87a4a4f9086c2d9787e0127aa186d020db3890)，本地 git hash-object 分别与GitHub一致。用四个 BLUEPRINTS 的 slots、分值、题型构造合成测试卷：选择题使用积分、填空使用标准极限、解答使用平方非负，填充题号、答案及评分细则。对每轨道调用 paperToTex 两次（有/无答案），每输出检查QTitle计数、答案计数、评分细则计数、卷ID，共32项通过。每份实际以 xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex 编译两轮，8/8份成功，16次；试题/解析页数分别 analysis 2/2、math1 4/5、math2 4/5、math3 4/5，共31页。pdfinfo 均为A4，最终日志匹配 Missing character、Overfull、Undefined control sequence、LaTeX Error 为0；pdftotext均能提取测试卷ID。
- 实际渲染math1试题与解析第一页：中文和公式可读，但试题第5题选项跨页、解析第3题评分细则标题落在页尾，视觉终验未通过。这是局部排版缺陷，非全书编译失败。未修改生成器，未运行仓库8份真实demo验收、全量npm测试或生产浏览器验收；合成试卷仅供回归，不入题库或发布。未完成全部22仓库编译。当前连接缺少删除远端分支操作，实际删除0个。

#### 2026-12-14 续审：组卷唯一 TeX 生成器实编修复

- 核对22库清单；组卷系统 main 150文件，两开放PR的 src/latex.js 和 tests/demo-tex-generation.test.js 均与修改前主分支blob相同。 [8ed8535](https://github.com/jackxiang0329-source/ruoshui-math-exam/commit/8ed853530b8352debc767fa71e3709c055d81176) 仅更新 src/latex.js，删除未使用 LABELS import，普通选择题预留9行空间（其他题保持4行），完整评分细则标题预留3行并紧跟下一段，避免孤立标题。不新增文件、平行生成器或不可分页的大盒子。前后Git tree 150→150，唯一修改文件符合预期；远端回读新blob b4b6074d187852e870d22c400c905110893d02ba 与本地实测一致。
- 复用上轮四轨道合成输入及实际 blueprint 源码，本地 Node 语法检查与32项生成断言通过，实际8份PDF双轮XeLaTeX共16次通过。页数 analysis 2/2、math1 4/6、math2 4/6、math3 4/6，合计34页，均为A4；最终日志匹配 Missing character、Overfull、Undefined control sequence、LaTeX Error 为0。对新旧真实PDF逐页文本提取对比：合成卷60组四选项全部同页、76处评分标题后同页出现步骤正文；上轮3处选项跨页及3处孤立标题均归零。9行预留仅为一般布局启发式，复杂长题仍可能跨页，未宣称实际全部题库或逐页人工视觉终验。
- 新提交 [远端CI 49270774959](https://github.com/jackxiang0329-source/ruoshui-math-exam/actions/runs/49270774959) 返回failure，job 151588202272无步骤记录，不能确定原因；本轮未运行仓库全量npm测试、真实demo PDF全套或生产浏览器验收，未执行22库全量编译。当前连接不支持远端分支删除；本轮实际删除文件0、分支0。

#### 2026-12-14 续审：全库文件树扫描与构建失败门禁

- 本轮分批取得22库全部主分支完整文件树，共21,755个跟踪文件（非原子快照）。相同迁移标记、独立编译输入与参考文献等保留，未实际删除文件或分支。
- [组卷系统 6bad0ed](https://github.com/jackxiang0329-source/ruoshui-math-exam/commit/6bad0ed5d8a4344aa933b0b8bbcce015afc7b833)：原离线构建器在XeLaTeX缺失时可能错误返回成功，现复用既有PDF完整性检查，独立临时目录编译两份文档，均通过后复制产物；失败保留诊断，不将旧输出当新产物。仅修改 tools/build_pdf.mjs，150→150文件，远端blob dbca2d8d707195ff955a9dafc9495c20cf067689 与本地测试文件一致。
- 实际 Node 22.16.0 语法检查通过；缺少编译器、编译非零退出、假成功但无PDF、截断PDF四种故障均返回非零，预置旧PDF保持不变；正常合成测试卷实际双轮XeLaTeX共4次，2份A4 PDF均1页、卷ID可提取，最终日志无匹配缺字、越界、Undefined control sequence、LaTeX Error，成功后临时目录清除。输出复制并非事务性发布；未验证复制中断、并发输出、全量题库、人工逐页视觉或生产部署。[远端CI 49272457255](https://github.com/jackxiang0329-source/ruoshui-math-exam/actions/runs/49272457255) failure，作业无步骤记录；未执行22库全部编译，远端分支删除接口仍不可用。

#### 2026-12-14 续审：构建回归固化及三库分支审计

- 核对22库清单，专项核查组卷系统、交付归档、高中数学、数学分析、大学竞赛、化学题库、RHMath-Micro。[组卷系统 596af54](https://github.com/jackxiang0329-source/ruoshui-math-exam/commit/596af54752d4cfcf8e8b7eeb460e760c75ba4036) 新增 tests/build-pdf.test.js（blob 16250be1e1bf9d0e436ec89d72b8480bf38b5366），远端与本地实际测试一致；150→151文件，仅新增必要回归入口。Node --test 实际6/6通过：缺编译器、非零退出、无输出、截断、第二份失败、两份包络通过后清理临时目录。模拟编译器只检查流程与包络，不能冒充真实PDF；Windows跳过POSIX夹具。另用已核对远端指纹的实际构建器与生成器，独立目录真实XeLaTeX双轮编译两份合成测试卷（4次），2份均1页A4、ID QA-BUILD-001可提取、匹配缺字/越界/Undefined control sequence/LaTeX Error为0，成功目录仅6份tex/pdf/log。未做全量题库或逐页视觉终验、复制中断或并发测试。[远端CI 49273828197](https://github.com/jackxiang0329-source/ruoshui-math-exam/actions/runs/49273828197) failure，作业151598672941未返回步骤明细，原因未确定。
- 逐一比较大学竞赛25、化学12、RHMath-Micro 2个非主分支，共39；以各库主分支固定SHA为基线，15个祖先候选、24个独有提交暂保留。大学竞赛基线6f99d15bc77bdb2921a34ff2215a1338d47fd32e：11个archive/pre-*清理备份分支全部ahead=0（behind依次205、206、204、203、202、197、194、189、184、173、166），MIGRATION.md 已保留各固定SHA；13个intake和1个refactor分支均ahead>0。化学基线69d92ecef5b501cf29e57261d8ed870887808a6e：archive/pre-advanced-only-cleanup-2026-10-28 (f797f3dfe4ffe4ada31e193459840f8b09512b88)、archive/pre-report-and-draft-cleanup (d4079a0e0ca8bcc70fa213f36c65124e9f355d42)、archive/pre-round2-consolidation (04d58d868e14f47aac80ee78697341ad3dbae2f6)、archive/pre-round3-consolidation (615162c92ed853f4b91a4b60279a71bad68771a4) ahead=0，其余8个feat分支均有独有提交（6个开放PR）。RHMath-Micro基线ecfb57da4a00e3834c24411f2dd1fc77ab96ec5b：两个研发分支均ahead=1。候选不等于可立即删除，需复核引用、保护规则、并行工作和最新head。当前连接无删除远端分支操作，本轮实际删除文件0、分支0，未执行全22库编译。

#### 2026-12-14 续审：错误文献副本清理与历史引用固定

- 核对22库清单，完整读取化学题库195、物理题库111、大学竞赛372、数学讲义3114、交付归档136、组卷151个跟踪文件，共4079（分批非原子快照）。高数500题历史相似度报告仍有相同blob，因历史轮次证据及活跃维护保留。
- [化学题库 5a9f561](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank/commit/5a9f5611303daa48fba0970c92a14ba370bbfd85)：README中 archive/pre-advanced-only-cleanup-2026-10-28 的链接改为固定提交 f797f3dfe4ffe4ada31e193459840f8b09512b88，基线69d92ec比较ahead=0、behind=526，无该分支开放PR；完整树仅README变化，195→195，远端回读确认原链接已替换。尚未核对全部外部引用，未删除分支。
- [大学竞赛 1fa739e](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/commit/1fa739e6157bc2891065e99903422775f0785fa9)：韩国竞赛 reference.bib 是越南赛事文献的误复制（523字节，blob 4102d7e62e6a0540d574dccb7ddec79b40bee63a）；韩国主稿、正文、类文件、进度备忘及bib全文回读，字节数与树记录一致，未见实际文献库引用；另核查4份工作流和5份工具，无开放PR。删除错误副本，进度备忘保留固定历史恢复入口，越南原件不变。完整树仅两路径变化，372→371，主分支回读确认删除和保留均正确；未编译韩国整书，不改数学内容。
- 组卷系统基线596af54752d4cfcf8e8b7eeb460e760c75ba4036：本轮实际重算本地4个源码blob（latex.js、pdf-output-integrity.js、build-pdf.test.js、build_pdf.mjs）与远端一致，Node --test 6/6通过，独立临时输出目录真实执行双轮XeLaTeX共4次，2份1页A4 PDF、QA-BUILD-001可提取，最终日志指定缺字、越界、未定义命令和LaTeX Error匹配均为0，输出仅六份tex/pdf/log。测试为合成卷非全量题库。本轮未重跑全部仓库编译，未实际删除分支；连接仍无删除远端分支操作。

### 旧索引说明

下面保留 2026-11-27 的详细路径索引与历史审计记录，供迁移追溯。旧列表中 ruoshui-math-qq-problems 和 NapCatQQ 未出现在本次连接可见清单，不据此判断其已删除；旧链接及 QQ 机器人 master 分支路径须重新核对。当前仓库清单以上表为准。

## 历史详细索引（2026-11-27）

按用途查找当时已核对的 20 个仓库。私有仓库需要使用有权限的 GitHub 账号打开。

## 竞赛与考试

| 仓库 | 用途 | 主要入口 |
| --- | --- | --- |
| [竞赛与数学资料归档](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/problem-collections) · `ruoshui-math-problem-archive` | 竞赛、资格考试、期刊与专题资料 | [大学生数学竞赛](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/problem-collections/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/README.md) · [大学竞赛总表](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/problem-collections/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/README.md) · [高校微积分与数学分析](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/exams/pku-thu-calculus) |
| [高中数学竞赛工作库](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/highschool) · `ruoshui-highschool-math` | 联赛、CMO 和 2026 全球高中竞赛的编排与核验 | [高中联赛](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/highschool/projects/national-high-school-math-league/README.md) · [CMO](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/highschool/projects/cmo/README.md) · [2026 全球竞赛](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/highschool/projects/international-2026/README.md) |
| [高考数学真题](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/tree/main/gaokao) · `ruoshui-gaokao-math-archive` | 历年高考卷、专题题解与旧卷精排 | [历年试卷](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/tree/main/gaokao/papers) · [卷目与命名](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/blob/main/gaokao/catalog/README.md) · [专题索引](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/blob/main/gaokao/topics/INDEX.md) |
| [考研数学资料库](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/tree/main/postgraduate) · `ruoshui_math_kaoyan` | 书级真题、习题解析、参考 PDF 和审校台账 | [逐书目录](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/blob/main/postgraduate/books/README.md) · [书目映射](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/blob/main/postgraduate/catalog/books.json) · [原始参考 PDF](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/tree/main/postgraduate/pdf) |
| [国际奥赛资料镜像](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank) · `ruoshui-national-olympiads-bank` | 第三方 Pythagoras 英文数据与网站资源 | [网站入口](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank/blob/main/index.html) · [本地竞赛数据](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank/tree/main/bank) · [大学竞赛数据](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank/tree/main/undergraduate) · [原许可说明](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank/blob/main/LICENSE) |

| [大学生数学竞赛](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/university) · `ruoshui-college-math-competition` | 赛事试题、独立解析与竞赛教材 | [仓库首页](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/university) |

## 学科题库与讲义

| 仓库 | 用途 | 主要入口 |
| --- | --- | --- |
| [数学分析](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis) · `ruoshui-math-analysis` | 习题集、讲义、译著、课程题库与图谱 | [书籍与讲义](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/books) · [译著](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/translations) · [高校题库](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/exams) · [专题图谱](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/topics) |
| [大学物理原创题库](https://github.com/jackxiang0329-source/ruoshui-physics-bank) · `ruoshui-physics-bank` | 六大领域的高难度综合题、分步解析与技术质检 | [题目源文件](https://github.com/jackxiang0329-source/ruoshui-physics-bank/tree/main/bank) · [题目索引](https://github.com/jackxiang0329-source/ruoshui-physics-bank/blob/main/data/index.csv) · [题目合订 TeX](https://github.com/jackxiang0329-source/ruoshui-physics-bank/blob/main/tex/questions.tex) |
| [大学化学原创题库](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank) · `ruoshui-chemistry-bank` | 无机、分析、有机、物化四科高阶综合题与待审解析 | [各辑题解与审校材料](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank/tree/main/editorial) · [续编与验收规程](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank/blob/main/editorial/NEXT_BATCH_100_QA_POLICY.md) · [正式发布清单](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank/blob/main/release/chemistry-approved-manifest.json) |
| [数学讲义与专题笔记](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/lecture-notes) · `ruoshui-math-notes` | 百图讲义、合订本和专题研究笔记 | [百图合订本](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/mathematics/lecture-notes/projects/collected-atlases/README.md) · [专题笔记](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/mathematics/lecture-notes/notes/README.md) · [讲义项目](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/lecture-notes/projects) |
| [QQ 群数学试题](https://github.com/jackxiang0329-source/ruoshui-math-qq-problems) · `ruoshui-math-qq-problems` | 群内及读者分享题目的题面、解析与质检 | [题目目录](https://github.com/jackxiang0329-source/ruoshui-math-qq-problems/tree/main/problems) · [结构化目录](https://github.com/jackxiang0329-source/ruoshui-math-qq-problems/blob/main/catalog.json) · [收录与质检规范](https://github.com/jackxiang0329-source/ruoshui-math-qq-problems/blob/main/CONTRIBUTING.md) |

| [线性代数与高等代数](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/linear-algebra) · `ruoshui-linear-algebra` | 教材、习题及证明详解 | [仓库首页](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/linear-algebra) |
| [解析几何](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analytic-geometry) · `ruoshui-analytic-geometry` | 教材与习题源码 | [仓库首页](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analytic-geometry) |

## 翻译与成品

| 仓库 | 用途 | 主要入口 |
| --- | --- | --- |
| [数学图书翻译源码](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/translations) · `ruoshui_math_tran` | 逐书维护译稿、图形、术语与审校记录 | [双语书目](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/mathematics/translations/CATALOG.md) · [图书项目](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/mathematics/translations/books/README.md) · [翻译流程](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/mathematics/translations/docs/translation-workflow.md) |
| [物理图书翻译源码](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/physics/translations) · `ruoshui-physics-trans` | 逐书维护物理与数学物理译稿及排版 | [双语书目](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/physics/translations/CATALOG.md) · [图书项目](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/physics/translations/books/README.md) · [翻译流程](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/physics/translations/docs/translation-workflow.md) |
| [数学交付成品](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/delivery-packs) · `math-delivery-packs` | 按主题归档的 PDF、ZIP 和交付目录 | [成品目录](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/delivery-packs/CATALOG.md) · [竞赛交付包](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/delivery-packs/GPT%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/01_%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98) · [历届大学生竞赛交付包](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/delivery-packs/GPT%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/01_%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B) |

## 软件与自动化

| 仓库 | 用途 | 主要入口 |
| --- | --- | --- |
| [考研数学组卷应用](https://github.com/jackxiang0329-source/ruoshui-math-exam) · `ruoshui-math-exam` | 组卷、题源索引、审题、PDF 导出与部署 | [项目路线图](https://github.com/jackxiang0329-source/ruoshui-math-exam/blob/main/ROADMAP.md) · [题目认证](https://github.com/jackxiang0329-source/ruoshui-math-exam/blob/main/docs/QUESTION-CERTIFICATION.md) · [PDF 验收](https://github.com/jackxiang0329-source/ruoshui-math-exam/blob/main/docs/PDF-ACCEPTANCE.md) |
| [QQ 机器人](https://github.com/jackxiang0329-source/ruoshui-qqbot) · `ruoshui-qqbot` | NoneBot2 与 NapCat 配合的新闻、数学推送及群管理 | [机器人入口](https://github.com/jackxiang0329-source/ruoshui-qqbot/blob/master/bot.py) · [插件目录](https://github.com/jackxiang0329-source/ruoshui-qqbot/tree/master/plugins) · [运行与维护脚本](https://github.com/jackxiang0329-source/ruoshui-qqbot/tree/master/ops) |

| [若水综合网站](https://github.com/jackxiang0329-source/ruoshui-website) · `ruoshui-website` | 网站、服务及部署源码 | [仓库首页](https://github.com/jackxiang0329-source/ruoshui-website) |
| [NapCatQQ](https://github.com/jackxiang0329-source/NapCatQQ) · `NapCatQQ` | 独立项目入口（当前仅 README） | [仓库首页](https://github.com/jackxiang0329-source/NapCatQQ) |

## 相近项目怎么找

- **全国大学生数学竞赛**：从[历届竞赛索引](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/problem-collections/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/README.md)进入。第 18 届五类初赛题解源码在数学题库，第 1–17 届的数学组和非数学组 ZIP 在交付仓库。
- **高中竞赛**：[高中竞赛工作库](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/highschool)用于联赛、CMO 和 2026 全球竞赛的在编稿与认证稿。[数学题库](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/problem-collections)保存跨赛事归档和较早批次，[国际奥赛镜像](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank)使用上游英文数据。
- **考研数学**：[考研数学资料库](https://github.com/jackxiang0329-source/ruoshui-math-exam-library/tree/main/postgraduate)找书、原卷和解析，[组卷应用](https://github.com/jackxiang0329-source/ruoshui-math-exam)找组卷与审题功能。
- **翻译与成品**：数学、物理译稿分别从各自的图书目录进入。已归档的跨项目成品从[交付目录](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/delivery-packs/CATALOG.md)查找。
- **QQ**：[群试题库](https://github.com/jackxiang0329-source/ruoshui-math-qq-problems)维护题目及解析，[机器人](https://github.com/jackxiang0329-source/ruoshui-qqbot)维护程序和运行文档。

## 旧链接与归档

- 数学翻译仓库的[历史译稿恢复说明](https://github.com/jackxiang0329-source/ruoshui-academic-library/blob/main/mathematics/translations/docs/legacy-books-branch-status.md)记录旧翻译工程的去向与待核内容。
- 数学题库的[目录迁移记录](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/problem-collections/docs/migration_2026_10_24.md)保留旧路径与备份分支对应。
- [旧版仓库索引及压缩包归档说明](https://github.com/jackxiang0329-source/math-delivery-packs/blob/bb60b9173ecae40aeaf5279d7b86e39e476232fe/MATH_REPOSITORIES.md)可用于核对历史名称、旧仓库快照与既有资料迁移。

## 跨仓库命名及首页精简规范

- 新建普通文件与目录采用小写英文 `snake_case`；GitHub Actions 工作流用 `kebab-case`，`README.md`、`LICENSE`、`AGENTS.md` 等标准入口和框架指定名称保持原样。
- 题库优先集中至 `bank/`，图书至 `books/` 或已有 `textbooks/`，编译与维护工具集中至 `scripts/` 或已有 `tools/`，报告与旧记录归入现有 `docs/` 或归档目录。现存功能目录须核验引用后再迁移；不强行统一框架约定。
- 各项目以最新默认分支为基线；逐一验证原题号、Git blob、交叉引用、构建依赖与生成物版本，不合并未经核验的旧分支，不把旧 PDF 标为最新。
- 本次全国竞赛镜像已将 282 份根目录 JSON 移到 `bank/`；原上游索引键保留。其余仓库的深层文件命名和生成物须逐库核验，本规范不代表迁移或编译已全部完成。


## 2026-11-27 深层目录审计基线

全20库默认分支递归 Git tree 均完整返回（QQ机器人为 master，其余 main）。以下为本轮修改前的固定提交统计：跟踪文件按 blob 计，不含子模块目标内文件、ZIP 内部文件及历史分支。重复项为同 SHA 的额外路径数，不代表可以删除；中文/空白路径仅是迁移候选，不等同于错误。

| 仓库 | 基线提交 | 文件 | 目录 | TeX | 同SHA额外文件 | 含汉字或空白路径文件 |
|---|---|---:|---:|---:|---:|---:|
| ruoshui_math_tran | [4f90b03](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/4f90b03) | 1065 | 90 | 574 | 20 | 6 |
| ruoshui-math-notes | [87609de](https://github.com/jackxiang0329-source/ruoshui-math-notes/tree/87609de) | 1294 | 62 | 1199 | 0 | 29 |
| ruoshui-math-problem-archive | [f75e5f4](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/f75e5f4) | 5473 | 227 | 855 | 123 | 5467 |
| math-delivery-packs | [a3c3941](https://github.com/jackxiang0329-source/math-delivery-packs/tree/a3c3941) | 120 | 45 | 8 | 0 | 103 |
| ruoshui-math-exam | [33a1286](https://github.com/jackxiang0329-source/ruoshui-math-exam/tree/33a1286) | 150 | 16 | 0 | 0 | 0 |
| ruoshui-math-qq-problems | [0ac943e](https://github.com/jackxiang0329-source/ruoshui-math-qq-problems/tree/0ac943e) | 25 | 11 | 3 | 0 | 1 |
| ruoshui-gaokao-math-archive | [b38766c](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-archive/tree/b38766c) | 1432 | 68 | 276 | 0 | 272 |
| ruoshui-physics-bank | [11f7977](https://github.com/jackxiang0329-source/ruoshui-physics-bank/tree/11f7977) | 96 | 28 | 7 | 0 | 4 |
| ruoshui-chemistry-bank | [69d92ec](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank/tree/69d92ec) | 195 | 27 | 17 | 0 | 0 |
| ruoshui_math_kaoyan | [d88e51d](https://github.com/jackxiang0329-source/ruoshui_math_kaoyan/tree/d88e51d) | 1492 | 73 | 1134 | 2 | 1045 |
| ruoshui-physics-trans | [5336278](https://github.com/jackxiang0329-source/ruoshui-physics-trans/tree/5336278) | 1456 | 29 | 972 | 0 | 3 |
| ruoshui-qqbot | [59262c8](https://github.com/jackxiang0329-source/ruoshui-qqbot/tree/59262c8) | 114 | 9 | 0 | 0 | 0 |
| ruoshui-highschool-math | [bd49bdb](https://github.com/jackxiang0329-source/ruoshui-highschool-math/tree/bd49bdb) | 430 | 30 | 334 | 0 | 2 |
| ruoshui-national-olympiads-bank | [3d82bce](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank/tree/3d82bce) | 5968 | 23 | 1 | 88 | 0 |
| ruoshui-math-analysis | [e7472ba](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/e7472ba) | 1023 | 103 | 565 | 22 | 91 |
| ruoshui-website | [fc12302](https://github.com/jackxiang0329-source/ruoshui-website/tree/fc12302) | 314 | 40 | 0 | 1 | 0 |
| ruoshui-linear-algebra | [4532289](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/tree/4532289) | 56 | 39 | 37 | 0 | 0 |
| NapCatQQ | [105f38e](https://github.com/jackxiang0329-source/NapCatQQ/tree/105f38e) | 1 | 0 | 0 | 0 | 0 |
| ruoshui-college-math-competition | [77fe9f2](https://github.com/jackxiang0329-source/ruoshui-college-math-competition/tree/77fe9f2) | 354 | 60 | 175 | 37 | 251 |
| ruoshui-analytic-geometry | [82c8a92](https://github.com/jackxiang0329-source/ruoshui-analytic-geometry/tree/82c8a92) | 19 | 11 | 16 | 0 | 0 |
| 合计 | 20库 | 21077 | 991 | 6173 | 293 | 7274 |

本轮实际修订：
- 数学分析：[75de6ad](https://github.com/jackxiang0329-source/ruoshui-math-analysis/commit/75de6ad902c76b0fa60b6bdc42482da8bea7f862)，消除唯一发现的大小写归一冲突（Aksoy 进度台账），权威原 blob 不变，修正目录及书目指向；文件净减1。
- QQ数学试题：[c72c5da](https://github.com/jackxiang0329-source/ruoshui-math-qq-problems/commit/c72c5da8471e2dcf243bad928b571ebdac36986e)，按现存题面重新推导3道独立题，补齐原像边界与不等式措辞，规范合订TeX名称并扩展PDF/TeX路径校验；专题合订本60题未在本轮逐题审查，原照片与PDF未重验。

逐题质量要求：以题号和确切源稿提交为单位，核对条件、解答、边界、独立推导和反例；另记来源核对、编译、视觉验收、版权与专家复核状态。结构审计不计为数学、物理或化学逐题审核。不得把旧PDF或历史CI结果当作新源码验收证据。软件仓库按功能测试与安全回归验收，不适用数学逐题计数。所有20库的深层命名迁移及完整逐题审核均尚未完成。


### 2026-11-27 深层续审：路径一致性与解析几何专项

- [全国数学竞赛 5fb5102](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank/commit/5fb5102383f7ff3abfe6368bb6fe38a0083a8de0)：网页声明的296个集合均映射到仓内真实文件，282个根文件迁移至bank后的路径全部衔接，保留原元数据键；尚未做浏览器全回归或逐题数学终审。
- [物理翻译 633bc28](https://github.com/jackxiang0329-source/ruoshui-physics-trans/commit/633bc28a777c546ebac10c06b4a96aa02e74726a)：牛顿原理第50轮3份质检证据统一英文下划线文件名，原blob SHA保持，2份维护文档更新链接；目录检查CI失败但作业无runner及步骤，不能确定源码错误。
- [解析几何 77de31e](https://github.com/jackxiang0329-source/ruoshui-analytic-geometry/commit/77de31ef5730e0308742082c6e447569a721d2b1)：在保留并行第六轮提交的基础上，重新核对丘维声答案习题1.1、1.2共33条现存题解，7处条件或定义校订；1.2第8题缺原题坐标，数值待核；第1题原图未复核。未重新核对原PDF、整书编译及视觉验收，不能计为33题出版终审。
- 本轮复查前次考研、数学分析两项与QQ数学题库共4个失败作业，均无实际执行步骤及runner名称；不得把无运行器证据的失败归因于源码，也不得宣称修复成功。大学化学上轮CI已通过。其余仓库的全面深层迁移及逐题终审仍未完成。
