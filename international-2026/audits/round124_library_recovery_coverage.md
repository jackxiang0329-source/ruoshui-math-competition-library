# 第124轮：ChatGPT本地2026全球竞赛工作底稿覆盖率与严格终审口径

- 2026-11-11 已将**22个历史可编辑完整TeX文件**直接恢复到 `working/library-restored/`，并保留5批追溯信息（Round123及Round124 A/B/C/D）。来源均为此前 ChatGPT 文件库，**非本轮新增翻译**。
- 原50组来源目录采用 `tracking/library-originals/2026_50_source_index_legacy_2026-11-03.csv`；它是初始编目，不能把其“仅NZMO已译”的2026-11-03声明当作今天的最新事实。按照逐槽位确实找到的旧稿位置建立 `tracking/round124_original_50_catalog_crosswalk.csv`。
- 历史原卷PDF `2026全球高中数学竞赛_累计40套376题_仅习题_含待官方复核卷.pdf`（**83物理页**）和 `2026全球高中数学竞赛_累计24套200题_严格高中版.pdf`（**50物理页**）保存在ChatGPT文件库，尚未上传二进制原PDF到GitHub。所谓40套是历史学习稿覆盖数，标题明确含待官方复核卷，**不是本轮严格认证40套**。
- 2026年严格全卷通过的 **3/50** 来源于另一个持续质检目标表：NZMO第1轮、新西兰NZMO第2轮、ETEAM V1（ETEAM不在2026-11-03那份原始50目录），因此这份旧50目录只有2个与之重合的严格认证条目。**两张表不是相同的50张票据**，不得直接相减或把所有旧完成标记加总。
- 已发现重复：CMO的前3题和CJMO最后3题交叉重复；HMMT四轮在两份TeX里重复保存；FEMSSISA三年级44题稿与52题位稿是**重叠版本**；旧50组及后续51卷有赛事/级别调整；大多赛事对中文译本公开再版权利尚未清楚。
- 本轮仅对文件结构和来源名称做了恢复核查，**没有重新XeLaTeX编译22份资料、没有逐页重新对照官方来源图片、没有独立数学终审。**

## 原50组的文献状态统计（按历史目录匹配，而非完成认证）
- `CHATGPT_LIBRARY_PARTIAL_PDF_ONLY`: 2 槽
- `CHATGPT_LIBRARY_PDF_ONLY_NOT_YET_COPIED`: 6 槽
- `HIGH_SCHOOL_ELIGIBILITY_CHECK`: 3 槽
- `HISTORIC_FULL_PAPER_TEX_QA_FLAGGED`: 2 槽
- `HISTORIC_FULL_PAPER_TEX_SOURCE_CHECK_PENDING`: 23 槽
- `HISTORIC_GRADE_STUDY_DRAFT_WITH_UNRESOLVED_ISSUES`: 3 槽
- `PARTIAL_ARCHIVED_TEX_NOT_FULLY_TRANSLATED`: 2 槽
- `SOURCE_INDEX_ONLY_NOT_TRANSLATED`: 4 槽
- `SOURCE_INDEX_OR_PARTIAL_ONLY`: 2 槽
- `STRICT_CERTIFIED_IN_SEPARATE_TARGET_TRACKER`: 2 槽
- `TRAINING_COLLECTION_NOT_SINGLE_OFFICIAL_PAPER`: 1 槽

## 优先工作顺序
1. 使用本地TeX与原2026官方PDF逐卷对照，先做结构与条件审查、图片校核，**避免重复翻译**；
2. 与ChatGPT的83页40套376题存档逐卷对账，恢复目前只存在PDF、尚未恢复LaTeX的正式卷；
3. 区分主办方官方原卷、许可开放的改编稿、私有研究译稿、可能跨年或不属高中组的训练题；
4. 最后才将逐题验证、完整卷源文、XeLaTeX双遍编译、PDF视觉终审全部通过的试卷晋级`certified/`并更新严格完成数。
