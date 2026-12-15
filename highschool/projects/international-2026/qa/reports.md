# 2026 全球高中数学竞赛 · 历轮审计报告

- [第 121—124 轮 · 资料迁移与恢复](#rounds-121-124)
- [第 125—126 轮 · 历史文档与构建](#rounds-125-126)
- [第 127—130 轮 · 赛卷认证](#rounds-127-130)
- [第 131—135 轮 · 来源、数学与授权](#rounds-131-135)

<a id="rounds-121-124"></a>

## 第 121—124 轮 · 资料迁移与恢复

2026 全球高中数学竞赛 · 来源迁移与恢复记录（第 121—124 轮）

> 历史文稿按原顺序合并，原文件通过 Git 历史可追溯。历史“完成”字段不等于当前严格认证。

- [round121_migration_evidence.md](#record-round121-migration-evidence)
- [round122_TFJM_geometry_and_parameter_review.md](#record-round122-tfjm-geometry-and-parameter-review)
- [round123_chatgpt_library_recovery.md](#record-round123-chatgpt-library-recovery)
- [round124_library_batch_A.md](#record-round124-library-batch-a)
- [round124_library_batch_B.md](#record-round124-library-batch-b)
- [round124_library_batch_C.md](#record-round124-library-batch-c)
- [round124_library_batch_D_catalog_lineage.md](#record-round124-library-batch-d-catalog-lineage)
- [round124_library_recovery_coverage.md](#record-round124-library-recovery-coverage)

---

<a id="record-round121-migration-evidence"></a>

## round121_migration_evidence.md

*原路径：`international-2026/audits/round121_migration_evidence.md`*

# Round121 · 2026 global high-school mathematics competitions · migration and checked facts

Date: 2026-11-11. Destination: `jackxiang0329-source/ruoshui-highschool-math/international-2026/`. Source archival repo: `jackxiang0329-source/ruoshui-math-problem-archive/2026/`. Private GitHub repository: content under `working/` remains non-public study drafts pending rights and mathematical verification.

## Actual migration (historical, not net new)
- TFJM² 2026 V2: Eight research problems covered by section TeX Q1–Q7 (Q7 includes problems 7 and 8), plus Preamble and Appendix, all nine independently compilable. Self-contained master `working/TFJM2026_V2/TFJM2026_V2_full_working_corrected.tex` and new `build.sh` no longer depend on older `round109`, `round112`, `round119` directories. `Q3.tex` comes from corrected round119, `Q5.tex` and `Q6.tex` from round112; other sections from round109.
- Romania 2026 ONM Grade 11 and 12: Existing 4+4 question TeX study drafts, eight historic QC entries and rights notes. Only the official *scoring* PDFs were used historically, not independently verified original exam papers. Public translation permission is unconfirmed; do not promote.
- FEMSSISA 2026 Grade 10: Existing 20-question TeX study draft. Grade 10 + Grade 11 40-entry original-page audit, Grade 12 20-position legacy evidence, source-quality notes and independent authorial QA TeX. Q17 Grade10 and Grade11 Q4/Q12 remain unresolved; copyright permission also remains unresolved.

## 2026 TFJM² new independent limited check
Official source https://tfjm.org/wp-content/uploads/2026/01/index.pdf , physical page 1 and physical page 4 manually inspected during this round. Page 1 identifies Version 2 updated 8 January 2026 and **CC BY-SA 4.0**. Table of contents lists eight problems. Page 4 problem 3 part 2 states **s ∈ ]0,1[**, hence 0 < s < 1; the historical change to (0,1] was erroneous. The transplanted round119 Q3 retains strict right-open interval; outdated wording suggesting that V2 itself had not been obtained is corrected in the copy stored in this target repository. This new check does **not** imply all 11 original pages and 65 leaf questions were independently reverified in this round.

## Strict progress
Retain 2026-11-10 round120's strictly traceable baseline **3 of 50** (NZMO 2026 R1, NZMO R2, ETEAM V1). Round121 new strict-final full sets **0**, genuinely new translated questions **0**. Historical translated drafts are preserved but not counted anew. Older 51/52-candidate inventories, 37/43-set informal progress and 44/60 South African item counts are not equivalent to a strict 50-set verification.

## Compilation / permissions
- Build script is provided, but no new committed TeX or resultant PDF has been compiled and visually verified in this round, so no new compilation certification is claimed.
- Official rights: TFJM² CC BY-SA 4.0, under the same license for the Chinese derivative. Romanian and South African draft rights for public release **not** established. If repository visibility changes to public, review and remove or obtain permission for corresponding `working/` drafts first.
- The original project of Chinese nationwide math league examinations and its CI files are not modified.

## Remaining QC priorities
Independent full-page TFJM V2 eight-problem and 65-leaf re-review; geometry diagrams; Romania independent official paper evidence; FEMSSISA G10 Q17 / G11 Q4,Q12 and Grade12 official sources / rights; standalone double XeLaTeX, page-layout and source-artwork cross-check.


---

<a id="record-round122-tfjm-geometry-and-parameter-review"></a>

## round122_TFJM_geometry_and_parameter_review.md

*原路径：`international-2026/audits/round122_TFJM_geometry_and_parameter_review.md`*

# Round122 — TFJM² 2026 V2 几何与边界专项质检

官方原卷（CC BY-SA 4.0）：https://tfjm.org/wp-content/uploads/2026/01/index.pdf 。2026-11-11 对原 PDF **12 个物理页面 p0–p11** 全部进行了页图检查，原件为印刷页1–12：此前历史日志中的“11页”并非此次读取的物理页数。本轮定位以下两个可证实问题，不因此给65个末级问题整体发放终审认证。

## 第2题（原卷印刷页3–4，原物理页2–3）：图4两处几何近似误差

历史 TikZ 重绘中，第一组三点 L/Mone/Mtwo 的 Mone 坐标被写为 (0.85,0.45)，但后续点 Mtwo=(1.70,0.875)，它与直棒 L–Mtwo **不严格共线**；Mthree=(2.125,1.30) 与棒 Mtwo–T（T=(2.55,1.70)）也不严格共线。官方图4要求棒是直线且每棒恰好三点，故必须修正绘图参数，不修改数学题干。

现在改为 Mone=(0.85,0.4375) 与 Mthree=(2.125,1.2875)。交叉积校验 `cross(B-A,C-A)` 的四组结果为 0.00e+0 / 0.00e+0 / -4.44e-16 / 0.00e+0，对应 L–Mone–Mtwo、Mtwo–Mthree–T、T–Mfour–R、L–H–R。三层每层8点与4根分段棒（共24点、12棒），其中各纵向棒起点也已同步调整为新的精确中间点坐标，再加四根通过三层对应点的纵向棒，总计**24点、16棒**。几何图是数学关系重绘，而非官方原位像素复刻。

## 第5题（印刷页6–7，物理页5–6）：alpha局部边界条件与图6等步长

官方页6的总定义与第1(a)问题使用 `alpha in ]0,pi/2]`；**第1(b)问**的单独参数行使用 `alpha in [0,pi/2]`，即该小问写法允许0，与总定义字面不一致。此前 TeX 对 1(b) 直接写成开左端，属于**改变原印文字**。本轮恢复原印闭左端并加注解释，不擅自替出题方裁定冲突。

历史图6蓝色三段、橙色两段原先仅近似等长，容易被误读为数学模型。现改用三角函数生成精确长度一致的示意：
- 蓝色角度依次选10°、25°、20°（相对竖直），每段长度 l1=1.7；顶点 T=(1.5950871906,4.8123738734)；
- 橙色首段相对竖直向左25°、次段向右3°，等长 `l2=T_y/(cos(25°)+cos(3°))`，计算值 2.526263629973；
- 起点 O0=(2.5305179118,0.0000000000)，中间点 O1=(1.4628727679,2.2895724000)；两路线共用顶点T；
- 三段蓝线长度 1.700000000000, 1.700000000000, 1.700000000000，两段橙线长度 2.526263629973, 2.526263629973；最大计算偏差 4.441e-16；
- 可达锥示意半角取30°，5段与竖直的夹角均≤30°，所有步幅严格上升。**30°与长度皆属重绘参数，不是原题新假设。**

## 审计等级与残余事项
- 本轮完成上述两处可重复核验的纠错；其余题号与旧 65 条逐题清单仍保留旧审计状态。
- 未就所有文字、图形、选择项进行再次数学证明；不能把本轮浏览原卷全部物理页面等同于完整源题逐字逐符核对。
- **尚未在 GitHub Actions/本机完整执行新版主 TeX 双轮 XeLaTeX 与 PDF 逐页视觉验收**，即使几何公式数值检查通过，也不能冒称整卷 PDF 已严格编译通过。
- 对50套目标进度仍为严格认证 **3/50**；TFJM² 依旧是 working 草稿，净新增原译题 0。


---

<a id="record-round123-chatgpt-library-recovery"></a>

## round123_chatgpt_library_recovery.md

*原路径：`international-2026/audits/round123_chatgpt_library_recovery.md`*

# 2026年全球高中数学竞赛——第123轮：ChatGPT文件库历史资料恢复

**用户明确指出2026全球高中数学竞赛已保存在ChatGPT本地/文件库。确实存在，不应该仅在旧GitHub档案内重复找题。**

## 本轮真正入库的原有中文LaTeX
- `2026_全球高中数学竞赛_第1批_8套33题.tex`（原有8套/33个卷内题号），保存 `international-2026/working/library-restored/2026_Global_8sets_33q.tex`。
- `2026全球竞赛_新五批_第1批_6套50题_纯中文习题.tex`（原有6套/50个卷内题号），保存 `international-2026/working/library-restored/2026_CMO_CJMO_HMMT_6sets_50q.tex`。
- `2026_高中数学竞赛_Lehigh2026_完整25题_仅习题.tex`（原有1套/25个卷内题号），保存 `international-2026/working/library-restored/2026_Lehigh_25q.tex`。
- `2026_FEMSSISA_G11_20题_合并中文译稿.tex`（原有1套/20个卷内题号），保存 `international-2026/working/library-restored/2026_FEMSSISA_G11_20q_draft.tex`。
- `2026_HMMT_Guts_36题_中文忠实译录.tex`（原有1套/36个卷内题号），保存 `international-2026/working/library-restored/2026_HMMT_Guts_36q_draft.tex`。

五份为此前文件库已有的**可编辑完整文档**，并非本轮重新翻译。尤其南非FEMSSISA G11旧有20题合并中文TeX已找回，推翻了先前“仓库QA之外没有整份译稿”的不完整判断；仍不代表完成原卷独立终审。

## 已核实的ChatGPT历史合订本
- `2026全球高中数学竞赛_累计24套200题_严格高中版.pdf`（50页）。跨NZMO/UMO、IMO/EGMO/APMO/BMO/RMM/INMO、BWM、意大利、CMO/CJMO/HMMT、Lehigh，24套/200是历史卷内题号统计。
- `2026全球高中数学竞赛_累计40套376题_仅习题_含待官方复核卷.pdf`（83页）。该卷标题明确注明含**待官方复核卷**；40套和376题是历史文本存在口径，不能按严格已终审统计。
- `2026全球竞赛_新五批_第1批_6套50题_纯中文习题.pdf`（11页），有同名TeX入库。CMO第1—3题与CJMO第3—5题重复，6套50个卷内题号不等于50道互异题。

**法律/质检**：译稿保存在此私人仓库的`working/library-restored/`仅供用户继续核对。不保证所有赛事允许公开中文全文转载，不要改变可见性后直接公开。未重编PDF、未开展逐题源图交叉终审、未新增可信的严格完卷认证，因此追溯口径仍为**3/50**，而非把40套历史已译卷错报为“只有3套文件”或“全部完成终审”。

后续按ChatGPT Library中已有TeX/PDF/ZIP/CSV逐批补全、去重，然后回查官方原卷和授权。此目录与国内数学联赛现有文件互不覆盖。


---

<a id="record-round124-library-batch-a"></a>

## round124_library_batch_A.md

*原路径：`international-2026/audits/round124_library_batch_A.md`*

# Round124 / ChatGPT Library archived LaTeX, batch A

- 2026_AIME_I_II_完整30题_纯中文.tex → `international-2026/working/library-restored/2026_AIME_I_II_30q.tex`; AIME I and II; 30 paper question positions; from ChatGPT persistent Library file `file_0000000060ec81fda79d450ec0152245`. **Existing draft, not new translation; independent strict audit NOT performed**.
- 2026_CEMC_Euclid_10题_纯中文习题.tex → `international-2026/working/library-restored/2026_CEMC_Euclid_10q.tex`; CEMC Euclid; 10 questions; from ChatGPT persistent Library file `file_000000002c3481fd9b6c7a9a5be87da5`. **Existing draft, not new translation; independent strict audit NOT performed**.
- 2026_CEMC_Galois_Hypatia_8题_纯中文习题.tex → `international-2026/working/library-restored/2026_CEMC_Galois_Hypatia_8q.tex`; CEMC Galois/Hypatia; 4+4 questions; from ChatGPT persistent Library file `file_00000000c60481fdb3fc9d89772d98a8`. **Existing draft, not new translation; independent strict audit NOT performed**.
- 2026_CTMC_个人10_团队25_接力9_全44题中文终核.tex → `international-2026/working/library-restored/2026_CTMC_Individual_Team_Relay_44q.tex`; CTMC 10+25+9 positions; from ChatGPT persistent Library file `file_000000009fa881fd86df373af479d276`. **Existing draft, not new translation; independent strict audit NOT performed**.
- 2026_五国数学奥赛_5套30题_纯中文习题.tex → `international-2026/working/library-restored/2026_Five_Nations_Olympiad_30q.tex`; Five national olympiads; 30 positions, original source verification required; from ChatGPT persistent Library file `file_00000000125481fd91b62cf9ef9f881e`. **Existing draft, not new translation; independent strict audit NOT performed**.

CEMC permissions may differ from other competition publishers (e.g. noncommercial conditions); do not publish these files before checking respective terms. AIME original paper rights also require review. The presence of complete TeX does not certify a full official original-source QA.


---

<a id="record-round124-library-batch-b"></a>

## round124_library_batch_B.md

*原路径：`international-2026/audits/round124_library_batch_B.md`*

# Round124 B · ChatGPT local Library restored drafts

- `2026_全俄奥赛21题_纯中文习题.tex` → `international-2026/working/library-restored/2026_Russia_Olympiad_21q_draft.tex`. Russian olympiad 21 source positions, verify official paper. Source Library ID `file_0000000097f481fd99014eec60898ce4`; previously generated work, not new translation.
- `2026_墨西哥OMM_第3与4级_共30题_校验稿.tex` → `international-2026/working/library-restored/2026_Mexico_OMM_Grades3_4_30q_QA_draft.tex`. Mexico OMM grades 3 & 4 30 question positions, source figures still under QA. Source Library ID `file_00000000110c81f5ab194fafada938a8`; previously generated work, not new translation.
- `2026_意大利2026全国团体总决赛_完整21题_仅习题.tex` → `international-2026/working/library-restored/2026_Italy_Team_Final_21q.tex`. Italy team national final 21 question positions. Source Library ID `file_000000002c8481f589eed957526711d8`; previously generated work, not new translation.
- `2026_南非三年级_52题中文_43待终审基线7疑点2试录.tex` → `international-2026/working/library-restored/2026_FEMSSISA_Grades10_11_12_52position_uncertified.tex`. South African grades 10–12 52 historic translated positions: 43 not strictly approved, 7 doubtful, 2 preliminary. Source Library ID `file_00000000e3f081fda501c3292c25e0b2`; previously generated work, not new translation.
- `2026_COMIMa_22道高中奥赛训练题_纯中文.tex` → `international-2026/working/library-restored/2026_COMIMa_22_training_problems.tex`. Madagascar COMIMa 22 training questions; not necessarily one official competition paper. Source Library ID `file_000000005804820ca6322d25e49abcbd`; previously generated work, not new translation.

FEMSSISA 52 positions are historical progress statuses; 43 were **not final-certified**, 7 have source defects or doubts and 2 preliminary. All require individual source verification before publication, and are not equivalent to 52 certified unique questions. COMIMa 22 training positions are not one certified 2026 official exam. 2026 strict full-paper certified tally remains 3/50 pending independent audit. No compiled PDFs from this imported source have been inspected in the current round.


---

<a id="record-round124-library-batch-c"></a>

## round124_library_batch_C.md

*原路径：`international-2026/audits/round124_library_batch_C.md`*

# Round124 C · further historical ChatGPT Library TeX recovery

- `2026_HMMT_2月_四卷40题中文原题汇编.tex` archived as `international-2026/working/library-restored/2026_HMMT_Feb_Four_Rounds_40q_alt_master.tex`. Alternative source copy of 40 questions overlapping earlier CMO/CJMO/HMMT batch; original Library file ID `file_000000004e9081fd86a327e239d1169d`.
- `2026_南非三年级_正式可核44题_中文.tex` archived as `international-2026/working/library-restored/2026_FEMSSISA_Grades10_11_12_44_recheck_draft.tex`. Older 44 question cleaned archive, still not certified as whole papers; original Library file ID `file_00000000d21481fd8be3c31c6811e191`.
- `2026_全球高中数学竞赛_第2批续录_德国BWM两轮8题.tex` archived as `international-2026/working/library-restored/2026_Germany_BWM_Rounds1_2_8q.tex`. Germany BWM rounds 1 and 2, 8 total positions; original Library file ID `file_00000000086481fd88afa7cac1d475de`.
- `2026_全球高中数学竞赛_第2批续录_意大利2套22题.tex` archived as `international-2026/working/library-restored/2026_Italy_Individual_Semifinal_2papers_22q.tex`. Italy individual final and team semifinal, 22 positions; original Library file ID `file_00000000c52481fdae6a7ec6467b604a`.
- `2026_全球高中竞赛_续录_JMO_JGMO_BMO2_14题.tex` archived as `international-2026/working/library-restored/2026_Japan_JMO_JGMO_UK_BMO2_14q_draft.tex`. Japan JMO JGMO and UK BMO2, historic translated questions; original Library file ID `file_00000000e87c81fda0f4e83bc749e09f`.

Overlaps with other restored documents are expected. For example the 2026 HMMT 40-question four-round text is also included in the CMO/CJMO/HMMT 50-question six-paper volume. The FEMSSISA 44-question historic cleaned TeX and 52-position historic combined TeX are separate drafts of **the same underlying South African contests**, not 96 novel or certified questions. German, Italian, Japanese and British copyright for public reprinting not independently verified. No new strict-final papers; 3/50 remains baseline. No PDF compilation claimed.


---

<a id="record-round124-library-batch-d-catalog-lineage"></a>

## round124_library_batch_D_catalog_lineage.md

*原路径：`international-2026/audits/round124_library_batch_D_catalog_lineage.md`*

# 第124轮第D批：从ChatGPT Library恢复2026全球高中竞赛原始目录与后续进度

- 原 50 组来源索引（`2026全球高中数学竞赛_50组来源索引.csv`）为**最初2026-11-03编目时点**的静态快照；当时只有NZMO两轮已译的说明**已过时**，不应覆盖后来生成的几十套译卷资料。
- `2026全球高中数学竞赛_50组来源与中文翻译.tex` 是原50组目录和NZMO14题的早期可编辑文件，现仅保存在legacy研究资料，不重复视为14道净新增题。
- 两张51卷进度是ChatGPT文件库中后来留下的历史质检快照，和现在的严格50目标表**口径不同**；保留原始证据、不覆盖`tracking/round122_50sets_progress.csv`。
- 中国队选24题、伊朗队选11题的译稿为**选拔/训练题合订**，不自动算作2026正式竞赛整卷；原卷、版权、原题年级和答案需要单独复审。

**来源及保存路径**：
- 2026_中国队选24题_伊朗队选11题_纯中文习题.tex → `international-2026/working/library-restored/2026_China_Iran_Training_35q.tex`; source ChatGPT Library `file_00000000360481f8b4e31bbb6c1a6ba4`.
- 2026全球高中数学竞赛_50组来源索引.csv → `international-2026/tracking/library-originals/2026_50_source_index_legacy_2026-11-03.csv`; source ChatGPT Library `file_00000000614481fd8d9e5fd60b420da3`.
- 2026全球高中数学竞赛_50组来源与中文翻译.tex → `international-2026/working/library-restored/2026_50_source_index_and_NZMO_14q_legacy.tex`; source ChatGPT Library `file_00000000e7a0823095831ac59499c8de`.
- 2026全球高中竞赛_51卷_严格质检最新进度.csv → `international-2026/tracking/library-originals/2026_51_legacy_strict_review_snapshot.csv`; source ChatGPT Library `file_0000000015d081f5aa0c5ebc1e2af4c5`.
- 2026全球高中竞赛_51份唯一卷_严格质检增录34题_最新进度.csv → `international-2026/tracking/library-originals/2026_51_legacy_plus34_review_snapshot.csv`; source ChatGPT Library `file_000000000b9881fdbf775f5c12baf5c6`.

本轮为历史文件恢复，无新译，无独立全卷质量认证；此前终审证据口径仍为3/50。新仓库为私有，未经许可不得将授权未明的译稿公开再次发布。


---

<a id="record-round124-library-recovery-coverage"></a>

## round124_library_recovery_coverage.md

*原路径：`international-2026/audits/round124_library_recovery_coverage.md`*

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

<a id="rounds-125-126"></a>

## 第 125—126 轮 · 历史文档与构建

2026 全球高中数学竞赛 · 资料恢复与构建审核（第 125—126 轮）

> 全量归并历史阶段记录；原件可由 Git 历史恢复。曾生成 PDF 不等于当前构建或整卷授权终审通过。

- [round125_4_additional_zip_sources.md](#record-round125-4-additional-zip-sources)
- [round125_75CEMC_from_zip.md](#record-round125-75cemc-from-zip)
- [round125_archive_229_QA_rows_source_caveats.md](#record-round125-archive-229-qa-rows-source-caveats)
- [round125_library_batch_1.md](#record-round125-library-batch-1)
- [round125_library_batch_2.md](#record-round125-library-batch-2)
- [round125_library_batch_3.md](#record-round125-library-batch-3)
- [round125_library_batch_4.md](#record-round125-library-batch-4)
- [round125_recovery_and_build_qa_summary.md](#record-round125-recovery-and-build-qa-summary)
- [round125_xelatex_five_docs_and_url_fix.md](#record-round125-xelatex-five-docs-and-url-fix)
- [round125_xelatex_five_zip_sources.md](#record-round125-xelatex-five-zip-sources)
- [round126_all47_double_xelatex_and_11_overfull_fixes.md](#record-round126-all47-double-xelatex-and-11-overfull-fixes)
- [round126_cemc_official_html_15_questions.md](#record-round126-cemc-official-html-15-questions)
- [round126_five_more_real_xelatex_builds.md](#record-round126-five-more-real-xelatex-builds)
- [round126_twenty_new_xelatex_books_133_pages.md](#record-round126-twenty-new-xelatex-books-133-pages)

---

<a id="record-round125-4-additional-zip-sources"></a>

## round125_4_additional_zip_sources.md

*原路径：`international-2026/audits/round125_4_additional_zip_sources.md`*

# Round125: additional 4 editable LaTeX sources extracted from existing ChatGPT ZIP files

- `international-2026/working/library-restored/2026_CTMC_Team_Relay_34q_illustrated_from_zip.tex`; CTMC team25 relay9 full illustrated; overlaps 44q bundle; extracted source conversation file `file_00000000601c81fdb397b1a2d328b8d6`.
- `international-2026/working/library-restored/2026_CTMC_Individual_Fryer_14q_from_zip.tex`; CTMC individual10 and Fryer4; overlaps CTMC44 and separate Fryer; extracted source conversation file `file_00000000c36c8212be6a1cd0cd58c9a6`.
- `international-2026/working/library-restored/2026_French_Olympiad_National_full_from_zip.tex`; France 2026 national olympiad full Chinese archived PDF/TeX; official origin/rights need independent review; extracted source conversation file `file_000000002ab081fda7d3406e2ee044f3`.
- `international-2026/working/library-restored/2026_USAMO_USAJMO_12q_from_zip.tex`; USAMO & USAJMO 6+6 positions; same as previous 27q bundle but independently editable; extracted source conversation file `file_00000000ac3081fdb2cb581388da91d3`.

Provenance: `2026_CEMC_补齐19幅题图_累计33套316题_全套资料.zip`, `2026_全球数学竞赛_本轮123题_PDF_TeX_进度_资料包.zip`, and `2026_本轮法国美国三套完整中文题卷_PDF_TeX_CSV.zip`. Existing Chinese study drafts only, with historic overlaps. These four papers require fresh official figure/conditions and licensing checks before being counted among strict-final papers; no fresh translated questions created in this batch.


---

<a id="record-round125-75cemc-from-zip"></a>

## round125_75CEMC_from_zip.md

*原路径：`international-2026/audits/round125_75CEMC_from_zip.md`*

# Round125: CEMC Pascal/Cayley/Fermat 75 question TeX extracted from ChatGPT saved ZIP
Origin: `2026_CEMC_补齐19幅题图_累计33套316题_全套资料.zip`; exact inner file `2026_Pascal_Cayley_Fermat_75题_补齐原图版.tex` (original 28,638 UTF-8 bytes). Recovered to international-2026/working/library-restored/2026_CEMC_Pascal_Cayley_Fermat_75q_illustrated.tex.
Three original contest papers: Pascal grade9, Cayley grade10, Fermat grade11, 25 question positions each (75 total). This source has 1 section headings and 13 TikZ picture environments; historical source file mentions 13 redrawn original illustrated question positions. The 19-image QA CSV in same ZIP still needs import and full math/source recheck.
CEMC official problem copyright remains with its rights holder, CEMC educational material licensing has non-commercial conditions. The translated working source is for the private GitHub study repository. No new translations and no strict entire-paper signoff granted merely by recovery. No GitHub built PDF claimed.


---

<a id="record-round125-archive-229-qa-rows-source-caveats"></a>

## round125_archive_229_QA_rows_source_caveats.md

*原路径：`international-2026/audits/round125_archive_229_QA_rows_source_caveats.md`*

# Round125: source-aware question-level QA CSV recovered from original ChatGPT ZIPs

Five historical CSV records from archived ZIP packages, preserved for non-destructive provenance:

| CSV | Question/figure rows | Meaning |
|---|---:|---|
| CEMC figures | 19 | Figures originally redrawn; historic flags: {"需视觉复核":19}; do **not** claim all figures visually signed off |
| CEMC Pascal/Cayley/Fermat/CTMC | 123 | 123 positions across 2026 CEMC 75 + CTMC individual/Fryer14 + CTMC team/relay34; **this is not 123 new translations** |
| AIME I/II | 30 | 15+15 official question positions, source/rights still need independent check |
| Five Nations | 30 | FKMO and four European national olympiads; Korea/Poland rely partly on secondary sources |
| USAMO/USAJMO/AIMEII | 27 | 6+6+15 positions; AIME II overlaps the 30-row AIME crosswalk above |

All rows passed exact count and constant-column CSV structural checks. This only restores preexisting historic source records and does not certify any full paper. Current strict 50-target count remains 3/50. Source originals were stored in `2026_CEMC_补齐19幅题图_累计33套316题_全套资料.zip`, `2026_本轮7套60题_含累计PDF_TeX_逐题CSV.zip`, `2026全球高中竞赛_剩余14套分6批_第1批3套27题_严格质检交付.zip`.


---

<a id="record-round125-library-batch-1"></a>

## round125_library_batch_1.md

*原路径：`international-2026/audits/round125_library_batch_1.md`*

# Round125 batch 1: ChatGPT Library old study TeX recovery

- `2026_第1批_USAMO_USAJMO_AIMEII_27题合订.tex` -> `international-2026/working/library-restored/2026_USAMO_USAJMO_AIMEII_27q_legacy.tex`; USAMO/USAJMO/AIME II 27 positions; AIME II overlaps restored 30q; source ChatGPT Library `file_00000000b82881f5a5ff03b99aee47c9`.
- `2026_竞赛完整中文试题_3套20题.tex` -> `international-2026/working/library-restored/2026_NZMO_UMO_3papers_20q_legacy.tex`; NZMO two rounds and Utah UMO 20 positions; NZMO overlaps certified papers; source ChatGPT Library `file_00000000b988820cad50a2928fa1e245`.
- `2026_新增30题_中文纯习题.tex` -> `international-2026/working/library-restored/2026_Additional_30q_study_draft.tex`; historic addition 30 questions, source identity to check; source ChatGPT Library `file_00000000a75c81fd9b5a50474483924e`.
- `2026_三赛事23题_严格核验中文选题.tex` -> `international-2026/working/library-restored/2026_Three_Competitions_23q_excerpt.tex`; 23-question selections, may not be full papers; source ChatGPT Library `file_00000000382081fda6feb20662150430`.
- `2026_三赛事题干_意大利全21题_美国34题.tex` -> `international-2026/working/library-restored/2026_Italy_US_55_positions_excerpt.tex`; Italian 21 + US 34; overlapping full volumes; source ChatGPT Library `file_000000001e2881fda1b8fc37cfeed5c6`.

These are prior conversation study drafts, not freshly translated questions or strictly certified papers. Duplicates across CMO/HMMT/AIME/NZMO/Italy and uncertainty in source images/rights are retained, not erased. No XeLaTeX or official PDF page-by-page QA claimed in this batch.


---

<a id="record-round125-library-batch-2"></a>

## round125_library_batch_2.md

*原路径：`international-2026/audits/round125_library_batch_2.md`*

# Round125 batch 2: historic incomplete-study sources

- `2026_全球高中数学竞赛_第2批_8套81题_核验及中文试译.tex` -> `international-2026/working/library-restored/2026_Second_Batch_8sources_81index_partial_translation.tex`; 8-source 81-question references with partial Chinese translations, not 81 completed; source ChatGPT Library `file_00000000c5e881fd8c86971f501b1400`.
- `2026_全球高中数学竞赛_第2批继续_新增8道译题.tex` -> `international-2026/working/library-restored/2026_Second_Batch_8_question_partial_draft.tex`; partial historic 8 translated question positions; source ChatGPT Library `file_00000000f73081fdb500324ff4c9ba36`.
- `2026全球数学竞赛_新五批_第2次_14道题中文试录.tex` -> `international-2026/working/library-restored/2026_New_Five_Batches_R2_14q_tryout.tex`; 14 historic partial translations, not full papers; source ChatGPT Library `file_00000000344881fdb1ea7eabb8b8de2d`.
- `2026全球竞赛_新五批_第3次_7套精选14题_纯中文习题.tex` -> `international-2026/working/library-restored/2026_New_Five_Batches_R3_14q_across_7papers.tex`; 14 partial questions spread across seven original exams; source ChatGPT Library `file_0000000068b881fd94e95dd1558b8451`.
- `2026_法国学区竞赛_核验补录2题_纯中文.tex` -> `international-2026/working/library-restored/2026_France_District_Olympiad_2q_partial.tex`; French regional olympiad two verified study questions; not full exam; source ChatGPT Library `file_00000000a25481fd99173704b4a06a4b`.

All files are saved as legacy source text to avoid loss, not claimed as independently source-verified entire official papers. No commercial/public republication authorization concluded and no XeLaTeX checked.


---

<a id="record-round125-library-batch-3"></a>

## round125_library_batch_3.md

*原路径：`international-2026/audits/round125_library_batch_3.md`*

# Round125 batch 3: USAMTS, Italy and Japan/UK source history

- `2026_USAMTS_第38学年_前两轮10题中文忠实录入.tex` -> `international-2026/working/library-restored/2026_USAMTS_Year38_Rounds1_2_10q_private_study.tex`; USAMTS Y38 two rounds; official source and diagram rights pending; source ChatGPT Library `file_00000000528c81fdbed20d16e0e69039`.
- `2026_USAMTS_Year37_Round3_五题中文忠实译录.tex` -> `international-2026/working/library-restored/2026_USAMTS_Year37_Round3_5q_private_study.tex`; year37 round3; separate year scope; source ChatGPT Library `file_0000000003b881fdb7fd82a4b375fa7e`.
- `2026_全球数学竞赛_五次计划第5次_日英现有4道纯习题.tex` -> `international-2026/working/library-restored/2026_Japan_UK_4q_historical_fragment.tex`; JMO/BMO fragments overlap mixed Jap/UK 14-question draft; source ChatGPT Library `file_00000000457c8230a869f1229d2238ac`.
- `2026_仅习题_五次续录第3次_意大利总决赛3至11题.tex` -> `international-2026/working/library-restored/2026_Italy_Final_Q3_to_Q11_historical_patch.tex`; Italy final Q3–Q11 patch already in full Italy final draft; source ChatGPT Library `file_00000000b22881fdbe76f18132d9e654`.
- `2026_全球高中数学竞赛_仅习题_五次续录第1次_意大利地区赛9题.tex` -> `international-2026/working/library-restored/2026_Italy_Regional_9q_historical_partial.tex`; Italy regional nine-question partial, full 21-question PDF in Library; source ChatGPT Library `file_00000000b2a881fd8ee50208f62e1ec8`.

Original source rights, figure QA and completeness remain pending. Source files are preserved in private working archive only, no full-paper certification added. No XeLaTeX build claimed.


---

<a id="record-round125-library-batch-4"></a>

## round125_library_batch_4.md

*原路径：`international-2026/audits/round125_library_batch_4.md`*

# Round125 batch 4: version-controlled historical TeX alternatives and mathematical proof

- `2026_FEMSSISA_Grade10_20题_完整中文整卷.tex` -> `international-2026/working/library-restored/2026_FEMSSISA_Grade10_20q_historical_full.tex`; G10 official printed Q17 suspected garbled radical; retains historical trial; original ChatGPT Library ID `file_00000000246c81fdae935973504d9a09`.
- `2026_南非三个年级_42题可核中文合订.tex` -> `international-2026/working/library-restored/2026_FEMSSISA_threegrades_42q_historical_review.tex`; 42-question older reviewed version overlaps existing 44/52, no new certification; original ChatGPT Library ID `file_00000000519081fd9dbe4b71c9acd7a0`.
- `2026_CTMC_团队赛25题与接力赛9题位_中文补录.tex` -> `international-2026/working/library-restored/2026_CTMC_Team_Relay_34q_historical_supplement.tex`; older 34 team/relay questions contained in CTMC44 complete version; original ChatGPT Library ID `file_00000000102081fd924b42373652c520`.
- `2026_HMMT_Guts_完整36题_仅习题.tex` -> `international-2026/working/library-restored/2026_HMMT_Guts_36q_earlier_revision.tex`; earlier revision of existing HMMT Guts 36-question translation; original ChatGPT Library ID `file_00000000003881fd87fce6a966c1e700`.
- `2026_BMO2_第1题_完整中文与独立证明.tex` -> `international-2026/working/library-restored/2026_UK_BMO2_Q1_with_proof_historical.tex`; one independent mathematical proof, not a full four-question UK paper; original ChatGPT Library ID `file_00000000e64481fdb746bf78c0a529fe`.

This batch preserves source version differences; FEMSSISA 42, 44 and 52-position source documents have overlapping question pools. BMO2 independent Q1 proof must undergo a fresh mathematics check before final signoff. No net-new translated questions or strict-certified full papers.


---

<a id="record-round125-recovery-and-build-qa-summary"></a>

## round125_recovery_and_build_qa_summary.md

*原路径：`international-2026/audits/round125_recovery_and_build_qa_summary.md`*

# Round125 · 2026 global contest historic-source restoration and technical QA

- GitHub working directory now contains **47 independently editable LaTeX source documents** restored from historical ChatGPT Library files and embedded ZIP entries: **25 new files this round** after the 22 present at the end of Round124. A large portion are alternate versions or partial source documents, so these are **47 files**, not 47 distinct fully verified competitions or 47 new official papers.
- **15** different TeX documents passed **two XeLaTeX runs** locally. Complete PDF rendered on the local temporary QA machine for each, but **compiled PDFs not uploaded to GitHub**; only the source TeX, source QA and reproducible logs summary were committed. Only the first five documents' opening pages were visually spot-checked; none received an independent whole-paper translation and all-page graphic final signoff this round.
- Three corrected source documents use `xurl` ahead of `hyperref` to break long source URLs, reducing **4 total overfull \hbox warnings to 0** in the rerun builds, without changing mathematical problems.
- **229 historical QA rows** imported from three saved ZIPs (19 image audits, 123 mixed CEMC positions, 30 AIME, 30 Five Nations, 27 USAMO/USAJMO/AIME II). Rows across archives overlap; CEMC 19 diagram positions are marked “需视觉复核,” not accepted strict QA.
- First-time independent full TeX restoration from ZIP includes CEMC Pascal/Cayley/Fermat (**three 25-question contests, 75 paper-position problems, 13 editable TikZ pictures**) and French Olympiades 2026 national, USAMO 2026, USAJMO 2026, CTMC/Fryer. These are **older existing translations recovered**: net-new authored translation count 0, not 75 or 229.
- 2026 original legacy 50-slot source list is not the same set as the **strictly certified 3/50 target list**: NZMO R1, NZMO R2 and ETEAM. The original 50 list contains only the first two, while CEMC Pascal/Cayley/Fermat weren't in that 2026-11-03 original 50 list. Do not silently alter existing denominators or infer that old 40-set/376-question PDF was 40 strictly verified papers.
- Missing: source-by-source mathematical check vs official PDFs, full image comparisons for the 19 CEMC figures and many others, rights clearance for redistribution, and committed PDF build artifacts. Original 40-set/376-question (83 pages) is still an uncommitted ChatGPT Library PDF.

Detailed files:
- `tracking/round125_47_restored_tex_inventory.csv`: file paths and Git blob IDs
- `tracking/round125_15_xelatex_build_qa.csv`: results of actual double compilation and remaining caveats
- `tracking/round125_original50_crosswalk_refreshed.csv`: updated existing 50-slot evidence links without changing slot count
- `qa/library-restored/`: 229 historic QA rows
- `audits/round125_xelatex_five_docs_and_url_fix.md`, `audits/round125_xelatex_five_zip_sources.md` for separate two batches of real build QA.

**Strict independent certified paper tally remains 3/50.** All restored drafts stay in private working folder, not promoted to `certified/`.


---

<a id="record-round125-xelatex-five-docs-and-url-fix"></a>

## round125_xelatex_five_docs_and_url_fix.md

*原路径：`international-2026/audits/round125_xelatex_five_docs_and_url_fix.md`*

# Round125 · five complete-source XeLaTeX compile checks and verified URL overflow fixes

Input: Five exact **historic ChatGPT Library TeX** sources that were already copied to `working/library-restored/`. Build executed 2026-11-11 on local XeLaTeX/TeX Live with Noto CJK installed; command for each run: `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -output-directory DIR FILE.tex`, **two runs**. The resulting PDF bytes remain in temporary QA workspace, not yet uploaded as GitHub PDF files. First page of every result was rendered and visually spot-checked; this does **not** constitute all-page mathematical/layout final certification.

| Restored TeX source | Successful passes | PDF physical pages | Overfull hboxes before URL fix | After URL fix |
|---|---:|---:|---:|---:|
| `2026_AIME_I_II_30q.tex` | 2/2 | 4 | 0 | 0 |
| `2026_CEMC_Euclid_10q.tex` | 2/2 | 3 | 0 | 0 |
| `2026_CEMC_Galois_Hypatia_8q.tex` | 2/2 | 3 | 2 | **0** |
| `2026_CTMC_Individual_Team_Relay_44q.tex` | 2/2 | 10 | 0 | 0 |
| `2026_Five_Nations_Olympiad_30q.tex` | 2/2 | 5 | 1 | **0** |

Verified minimal fix: rearrange font/package list so `xurl` loads before `hyperref`, enabling correct line breaking of **long original official-source URLs**. Two further XeLaTeX passes on these patched versions completed with 0 overfull hboxes. No mathematical conditions or question text changed. Some output retained harmless CJK font-style substitution warnings; they should be reviewed in subsequent aesthetics sign-off.

**Scope limits**: build success ≠ translation correctness, does not verify authorship/rights and does not change the strict 3/50 whole-paper-certified baseline. Five foreign competition documents overlap with existing large volumes and are not 122 new questions.


---

<a id="record-round125-xelatex-five-zip-sources"></a>

## round125_xelatex_five_zip_sources.md

*原路径：`international-2026/audits/round125_xelatex_five_zip_sources.md`*

# Round125 · five additional extracted-archive TeX doubles: real XeLaTeX runs

Input sources: extracted files from three ZIP archives previously saved by ChatGPT; these five TeXs are now under `working/library-restored/`. Tested on 2026-11-11 using local XeLaTeX with Noto Serif/Sans CJK, twice per file, `-no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error`.

| Original extracted source | Test result | Physical PDF pages | Overfull hbox warnings |
|---|---|---:|---:|
| 2026 CEMC Pascal/Cayley/Fermat illustrated (75 paper question positions) | PASS 2/2 | source built | 0 |
| 2026 CTMC Team/Relay illustrated (25+9 positions) | PASS 2/2 | source built | 1 before fix → **0 after** |
| 2026 CTMC Individual/Fryer (10+4 positions) | PASS 2/2 | source built | 0 |
| 2026 French National Math Olympiad translated full draft | PASS 2/2 | source built | 0 |
| 2026 USAMO/USAJMO 2026 (12 positions) | PASS 2/2 | source built | 0 |

A complete PDF was produced for each in temporary local QA, but PDF files themselves are **not committed to GitHub**. New fix to CTMC illustrated `.tex` imports `xurl` before `hyperref` so the long CEMC official URL can break across lines; independently rerunning twice dropped its 1 overfull \hbox warning to zero. All question data preserved. The first five previously archived sources had also passed double XeLaTeX tests, with another 3 long-URL overfull warnings fixed in the prior commit.

**Total Round125 to this point: 10 input TeXs passed two local XeLaTeX runs each; 4 total long-URL layout overfull warnings removed by 3 small package edits.** This is technical typesetting QA only, not complete official-source/math/copyright proof; strict fully-certified 50-target count remains 3/50. No PDF of this build was source-image matched page by page in the current test batch.


---

<a id="record-round126-all47-double-xelatex-and-11-overfull-fixes"></a>

## round126_all47_double_xelatex_and_11_overfull_fixes.md

*原路径：`international-2026/audits/round126_all47_double_xelatex_and_11_overfull_fixes.md`*

# 第126轮 · ChatGPT Library 47/47可编辑历史LaTeX真实双遍编译完成

2026-11-11。原47份历史工作稿全部执行实际TeX Live XeLaTeX `-no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` 两遍，**47份文件、94次编译均成功**。注意：这其中包含有重叠的旧版本、片段及来源目录，**绝不等于47份不同竞赛官方整卷严格质检通过**。

## 本轮增量
- 第125轮旧记录：15份编译成功；第126轮第一批新增5份（28页），第二批新增15份（105页），最后12份（42页）。故本轮技术新完成**32份**、总**175个生成的物理PDF页**。
- 新32份所有PDF页面的文本抽取无少于20字符的近空白页面；检查仅为自动化预检，不能代替肉眼逐页原图与数学审查。
- 最后12份**12/12两遍成功**，但原版出现11处Overfull，集中4份：日本/英国单题（1处）、新五批第二次14题（7处）、第三次14题（1处）、第二批8套81题来源核验表（2处）。全部针对排版修复、四份再双遍XeLaTeX，**最终Overfull全部0**。
- 四个实际修复：日本/英国旧稿在整行横线后补加段落终止，避免横线与后一段意外同一行；新五批第二次在hyperref前加入xurl、减少表格最后一列宽度、修正fancyhdr页眉高度；第三次增加xurl支持长来源网址断行；8套核验表缩小末列宽0.31→0.28倍行宽。**数学题面、条件、答案没有修改**。
- 少量历史文档仍有Underfull警告（特别NZMO/UMO旧合订本5处、8套核验表1处），保留待后续美学微调；它们不改变PDF编译成功事实。
- 所有原PDF二进制构建产物仍暂存在临时QA环境，**没有上传GitHub**。在未逐页视觉、官方原卷逐题及授权核验前，严格通过数仍为**3/50**。

新累计表：`tracking/round126_47_xelatex_build_qa.csv`。原始第125轮表及第126轮35份中间表留存以供可追溯。


---

<a id="record-round126-cemc-official-html-15-questions"></a>

## round126_cemc_official_html_15_questions.md

*原路径：`international-2026/audits/round126_cemc_official_html_15_questions.md`*

# Round126: official 2026 CEMC Pascal/Cayley/Fermat source comparison, 15 questions

Sources: official CEMC HTML (not copied from third-party datasets):
- Pascal Grade 9: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026PascalContest.html
- Cayley Grade 10: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CayleyContest.html
- Fermat Grade 11: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026FermatContest.html

Checked exact items **Q1–Q5 of each competition = 15 independent question-level source comparisons**, by contrasting official 2026 CEMC mathematical givens, all five options in their original order, and original question index against the existing Chinese `working/library-restored/2026_CEMC_Pascal_Cayley_Fermat_75q_illustrated.tex`.

Findings:
- **15/15** of the question *text and A–E numerical/options* agree with official HTML for the checked subset. Examples: Pascal 8−7+6−5+4−3+2−1, Cayley 13+15+17, Fermat 101²−101 over 100.
- **Cayley Q4 and Fermat Q4** are illustrated questions. The source has a TikZ drawing at the correct question slot, but geometric fidelity to official diagrams was not visually certified in this pass, so their status stays **pending picture review**.
- **Pascal Q5** original refers to the visible edges of a pictured cube. The Chinese text preserves the information “9 visible edges” and all five options but **does not redraw the original generic cube**. Keep the source-figure omission flag for fidelity review.
- Remaining 60 of 75 CEMC questions still require individual original-source text/option audit. The 19 TikZ figure positions across PCF + CTMC match the old 19-row record according to `scripts/check_round126_cemc_figures.py`; position match is not graphical-semantic equivalence.
- No full-set upgrade from this 15-question check: total strictly final-certified **3/50** remains unchanged. No claim of independently proven answers (none were produced in this pass), nor permission for unrestricted republishing.

Per-question detail: `qa/round126_cemc_official_html_15_questions.csv`.


---

<a id="record-round126-five-more-real-xelatex-builds"></a>

## round126_five_more_real_xelatex_builds.md

*原路径：`international-2026/audits/round126_five_more_real_xelatex_builds.md`*

# 第126轮：新增5份既有试题TeX的真实双遍XeLaTeX构建与两处排版修复

执行日期：2026-11-11。采用 `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` 对原ChatGPT文件库 TeX 各执行**两遍**，从实际生成的PDF用 `pdfinfo` 读取物理页数，在真实日志中统计 `Overfull \hbox`。

| 已入库TeX | pass1 | pass2 | PDF页数 | 原overfull | 最终overfull |
|---|---|---|---:|---:|---:|
| 2026_HMMT_Guts_36q_draft.tex | PASS | PASS | 6 | 0 | 0 |
| 2026_USAMTS_Year38_Rounds1_2_10q_private_study.tex | PASS | PASS | 4 | 0 | 0 |
| 2026_Germany_BWM_Rounds1_2_8q.tex | PASS | PASS | 3 | 0 | 0 |
| 2026_Italy_Individual_Semifinal_2papers_22q.tex | PASS | PASS | 4 | 1 | 0 |
| 2026_Global_8sets_33q.tex | PASS | PASS | 11 | 1 | 0 |

- 意大利双卷：仅在宏包列表中 `hyperref` 之前加入 `xurl`，修复官方PDF长链接21.8pt溢出，题面**完全不变**。
- 国际8卷：原RMM第1日第3题三元多项式句式在行内数学模式排版出现13.9pt溢出；将同一数学陈述从内联改成显示公式 `P(x,y,z), Q(x,y,z), R(x,y,z)`，**不修改条件、数值或变量**，新 PDF overfull=0，underfull=0。
- 两份修复后均重新运行完整XeLaTeX双遍。已知日志字体替代警告不代表公式错误，原PDF及翻译授权仍需逐页人工核验。

**严格整卷终审仍为3/50**。本轮为真实编译与技术QA，暂存生成的PDF尚未以二进制文件推送GitHub，不能误报为仓库PDF已交付，也未宣称全部11页内容视觉终审通过。


---

<a id="record-round126-twenty-new-xelatex-books-133-pages"></a>

## round126_twenty_new_xelatex_books_133_pages.md

*原路径：`international-2026/audits/round126_twenty_new_xelatex_books_133_pages.md`*

# 第126轮：再完成20份历史高中竞赛LaTeX真实双遍构建

日期：2026-11-11。**第125轮完成15份**；本轮再实际运行20份，以 `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` 各执行两遍，实际检查真实TeX Live构建日志、生成PDF物理页数。

- **新增20份，20/20双遍通过**；其中第一组5份共有28页，第二组15份共有105页，合计新实际编译**133个物理PDF页面**。上一轮15份成功记录与本轮合并为 `tracking/round126_35_xelatex_build_qa.csv` 的35条独立源码记录。
- 已验证本轮生成的133个页面均有不少于20个文本字符，无明显空白缺页（仅为自动化空页检查，并非逐页视觉或数学复核）。
- 国际8卷第3题RMM长行内数学式与意大利长URL各有一个 `Overfull \\hbox`，已修改原TeX排版并重新双遍，最终**本轮20份全部0 overfull**，改动见 `audits/round126_five_more_real_xelatex_builds.md`。
- NZMO/UMO三卷旧学习稿中5条 `Underfull \\hbox` 仍保留为潜在美观问题；不影响TeX构建成功，不代表完全视觉审定。
- 中国/伊朗35题及马达加斯加22题属于历史精选/训练材料；南非42/44/52版本和HMMT汇编存在重复；不累计为独立2026官方试卷。
- 生成的临时PDF暂未以二进制文件推送GitHub。前35份中的15份仅曾经局部做过开页视觉抽查；**仍需官方原卷比对、许可、图形和各页阅读质检**。

**严格整卷独立终审3/50，不因本轮技术构建提高。**

## 本轮新增20份技术构建事实
| TeX | 生成PDF页数 | 原溢出 | 修后溢出 | underfull |
|---|---:|---:|---:|---:|
| `2026_HMMT_Guts_36q_draft.tex` | 6 | 0 | 0 | 0 |
| `2026_USAMTS_Year38_Rounds1_2_10q_private_study.tex` | 4 | 0 | 0 | 0 |
| `2026_Germany_BWM_Rounds1_2_8q.tex` | 3 | 0 | 0 | 0 |
| `2026_Italy_Individual_Semifinal_2papers_22q.tex` | 4 | 1 | 0 | 0 |
| `2026_Global_8sets_33q.tex` | 11 | 1 | 0 | 0 |
| `2026_CMO_CJMO_HMMT_6sets_50q.tex` | 11 | 0 | 0 | 0 |
| `2026_Lehigh_25q.tex` | 2 | 0 | 0 | 0 |
| `2026_FEMSSISA_Grades10_11_12_52position_uncertified.tex` | 12 | 0 | 0 | 0 |
| `2026_CTMC_Team_Relay_34q_historical_supplement.tex` | 7 | 0 | 0 | 0 |
| `2026_COMIMa_22_training_problems.tex` | 6 | 0 | 0 | 0 |
| `2026_China_Iran_Training_35q.tex` | 7 | 0 | 0 | 0 |
| `2026_Japan_JMO_JGMO_UK_BMO2_14q_draft.tex` | 4 | 0 | 0 | 0 |
| `2026_USAMO_USAJMO_AIMEII_27q_legacy.tex` | 4 | 0 | 0 | 0 |
| `2026_NZMO_UMO_3papers_20q_legacy.tex` | 7 | 0 | 0 | 5 |
| `2026_Additional_30q_study_draft.tex` | 5 | 0 | 0 | 0 |
| `2026_Three_Competitions_23q_excerpt.tex` | 4 | 0 | 0 | 0 |
| `2026_Italy_US_55_positions_excerpt.tex` | 7 | 0 | 0 | 0 |
| `2026_FEMSSISA_Grades10_11_12_44_recheck_draft.tex` | 10 | 0 | 0 | 0 |
| `2026_FEMSSISA_threegrades_42q_historical_review.tex` | 10 | 0 | 0 | 0 |
| `2026_HMMT_Feb_Four_Rounds_40q_alt_master.tex` | 9 | 0 | 0 | 0 |

<a id="rounds-127-130"></a>

## 第 127—130 轮 · 赛卷认证

2026 全球高中数学竞赛 · 认证与原卷核验（第 127—130 轮）

> 原始报告按轮次归档；保留各报告的质检限制、来源与版权说明，旧标题不代表今天仍有效的认证状态。

- [round127_Galois2026_independent_final.md](#record-round127-galois2026-independent-final)
- [round127_UMO2026_independent_final.md](#record-round127-umo2026-independent-final)
- [round128_Fryer2026_independent_final.md](#record-round128-fryer2026-independent-final)
- [round128_Hypatia_Euclid_independent_final.md](#record-round128-hypatia-euclid-independent-final)
- [round129_CEMC_PC_F_full_original_review.md](#record-round129-cemc-pc-f-full-original-review)
- [round129_pascal_seven_diagram_upgrades_pending_source_visual.md](#record-round129-pascal-seven-diagram-upgrades-pending-source-visual)
- [round130_CTMC_individual_independent_final.md](#record-round130-ctmc-individual-independent-final)
- [round130_CTMC_team_relay_independent_review.md](#record-round130-ctmc-team-relay-independent-review)
- [round130_Pascal_2026_independent_final.md](#record-round130-pascal-2026-independent-final)

---

<a id="record-round127-galois2026-independent-final"></a>

## round127_Galois2026_independent_final.md

*原路径：`international-2026/audits/round127_Galois2026_independent_final.md`*

# Round127 — 2026 CEMC Galois Grade 10, independent whole-paper source QA

Official source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026GaloisContest.html ; 2026 April 1 (Americas) / April 2 (elsewhere), time 75 min, **4 problems with 13 parts**. CEMC © University of Waterloo, CC BY-NC 4.0: https://cemc.uwaterloo.ca/copyright . Noncommercial educational adaptation with attribution only, not unrestricted resale.

Full official HTML source for Q1–Q4 and their **all 13 subparts** independently compared to existing Chinese archive `working/library-restored/2026_CEMC_Galois_Hypatia_8q.tex`. Exact arithmetic, congruence constraints, coordinates, inequality bounds and required proof-construction instructions all retained. The original Q2 ABC coordinate diagram has been independently redrawn by TikZ exactly at A(3,4), B(2,1), C(6,1), with correct adjacent point names; it does not imply geometric assumptions beyond the original source coordinates. No other math-essential original figures.

A separately compiled `certified/CEMC/Galois2026_4questions.tex` file extracted from already translated 8-question historical joint document (net new translated originals **0**); under local TeX Live, `xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` **PASS twice**, output **2 physical A4 pages** with no Overfull or Underfull boxes. All output pages individually rendered and visually checked. Warning about missing CJK monospaced family is a font fallback and does not affect the source statements or diagrams.

This is a **newly independently certified existing translated full paper**, increasing target strict whole-paper count **4/50 → 5/50**. Latest slot16 was unassigned. 47 archived documents count remains unchanged; standalone certified version is an extra derived source file. Further non-CEMC exam sheets still need source and rights QA; Hypatia remains pending because original question 3 figures have not yet been faithfully reillustrated.


---

<a id="record-round127-umo2026-independent-final"></a>

## round127_UMO2026_independent_final.md

*原路径：`international-2026/audits/round127_UMO2026_independent_final.md`*

# 2026 UMO Full-Paper Independent Source QA — 2026-11-11

Official source: https://utahmath.org/doc/2026UtahMathOlympiad.pdf ; 2026-04-11, 2 physical PDF pages, **all 6 questions directly compared using rendered PDF page screenshots**. Copyright and noncommercial educational use with attribution: https://utahmath.org/problems/ (UMO committee). This is **NOT** a CC or commercial-use blanket license.

Reused previously saved ChatGPT Library Chinese manuscript `working/library-restored/2026_NZMO_UMO_3papers_20q_legacy.tex`, extracting UMO only. Source page 1 problems 1–4, page 2 problems 5–6; each equation, domain restriction, quantifier, proof instruction, all Q6 (a)/(b), and all visual dependencies individually verified. Q2 dog vs James legal arrows and turn order, Q3 front/top/left 3x3 orange projection silhouettes and labels, and Q5 radial/left-turn n=2 diagram matched source at the structural level. No unauthorized copied original source images; TikZ redraw credited as independent figures.

Technical check: local TeX Live XeLaTeX `-no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error` run twice (PASS/PASS), output 3 A4 PDF pages, **0 overfull boxes**, all 3 pages rendered to PNG and visually reviewed. Four harmless underfull hbox and one CJK monospace fallback warning; no clipped diagrams. **Generated PDF not committed into GitHub as binary**, reproducible from this TeX.

This **promotes ONE EXISTING translated full paper** to independent strict source-and-typesetting certification, moving strict target count 3/50 -> 4/50; it adds 0 newly authored translations. Strict target slot 15 had been unassigned and is reserved for UMO. Per-question checks: `qa/round127_UMO2026_6question_official_QA.csv`.

---

<a id="record-round128-fryer2026-independent-final"></a>

## round128_Fryer2026_independent_final.md

*原路径：`international-2026/audits/round128_Fryer2026_independent_final.md`*

# 第128轮 CEMC Fryer 2026 九年级竞赛全卷独立核验

官方来源：
- 2026完整官方四题（HTML）：https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026FryerContest.html
- 2026官方原卷（PDF，4物理页）：https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Fryer%28E%29FINAL.pdf
- CC BY-NC 4.0版权声明（CEMC自有资源，署名、非商业）：https://cemc.uwaterloo.ca/copyright

## 来源与数学完整性

四道大题的12个末级小问完整逐项比对官方英文网页及原卷PDF的物理第2–3页。Q1三幅点阵原图直接查看，明确8×6外矩形、1×1缺口、第二幅三角形缺口底6高2、第三幅梯形AD5/BC3/CD8和向下延长面积两倍；Q2指数上限是 **2^53** 而不是253；Q3圆柱S/U/T/V/W与水面水平、`0<=WV<UV`、WV=0时水量一半、半径8高度12体积624π；Q4 Dunbar数列每项正整数、第二项严格大于第一项、所有有序对、41440乘积。**12/12原文语义、数学数字与量词PASS**，详见 `qa/round128_Fryer2026_12parts_official_QA.csv`。

## 图形全部补齐

在旧ChatGPT Library已存在的 `working/library-restored/2026_CTMC_Individual_Fryer_14q_from_zip.tex` 内独立提取Fryer4题；新增**5张可编辑TikZ图**：Q1(a/b/c)三幅点阵及不等比例向下延长，Q3倾斜前后两幅圆柱。原图PDF第2页和第3页已经截图对比：三幅点阵各位置关系、阴影区域与题中尺寸一致；倾斜水面图通过TikZ中 `WV=1-2tan25°` 构造水平水位，确保同时经过S和侧边UV上的W。并非原作者官方PNG图像，不附解题答案。

## 实际PDF技术检查

`certified/CEMC/Fryer2026_4questions.tex` 本地XeLaTeX **PASS/PASS**，生成**3页A4 PDF**，5张TikZ全部渲染、3页均人工查看，`Overfull 0`、`Underfull 0`、全部页面包含文本且未出现缺页。提交的Git blob SHA `c49e16285c8d5e74846cbc9bd94864734d5017bf` 与实际编译的本地LaTeX二进制内容的Git SHA完全一致。完成的是严格原题内容、图形结构与排版核验，不是所有数学解答的独立证明。编译生成的临时PDF并未作为Git二进制文件上传。

## 诚实计数

本次是用户已有12小问中文旧稿整卷晋级严格认证，**净新翻译数0**。若最新严格目标18号以后还有空槽，可从7/50晋级8/50。保留CEMC署名与非商业使用许可，不得公开商业售卖或冒充官方中文译本。


---

<a id="record-round128-hypatia-euclid-independent-final"></a>

## round128_Hypatia_Euclid_independent_final.md

*原路径：`international-2026/audits/round128_Hypatia_Euclid_independent_final.md`*

# 第128轮：2026 CEMC Hypatia 与 Euclid 整卷独立来源终审

日期 2026-11-11。现有中文稿来自ChatGPT历史文件库，并已在GitHub `working/library-restored`；**本轮原创新译0套、0题**。本轮晋级的是已有全卷的独立严格审查。

## 官方来源及版权

- Hypatia Grade 11（2026-04-01美洲、04-02其他地区）：官方原题 https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026HypatiaContest.html ，完整PDF https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Hypatia%28E%29FINAL.pdf 。
- Euclid（2026-03-31美洲、04-01其他地区）：官方原题 https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026EuclidContest.html ，完整PDF https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Euclid%28E%29FINAL.pdf 。
- 版权 https://cemc.uwaterloo.ca/copyright ：CEMC自有材料 **CC BY-NC 4.0**（署名、非商业），不等于无限制商业授权。保留原作、非官方中文翻译和改编说明。

## 逐题逐小问数学来源核验

- **Hypatia 4道大题、12小问**：官方原卷题1、2及文字Q3、Q4，特别核对峰形数 `0<A<B<C<10`、两个不等式阈值、圆半径36/10、49/12、18/5与相切关系、Sorensen三次正平方和的所有条件。原卷PDF物理页2–3（零基截图1、2），独立对照全部数学题目和附属几何图。
- **Euclid 10道大题、25小问**：官方原卷PDF物理页2–5（零基截图1–4）对照算式、量词、数域、图形、小问、特别提示/注释，不遗漏第10题两条闭式表达式说明。原稿里原卷日期与150分钟准确。对四张数学条件相关图独立补绘。逐条对照登记在 `qa/round128_Hypatia_Euclid_37parts_official_QA.csv`。

## 8幅可编辑TikZ几何结构证据

Hypatia（4组）：相切圆总示意；Q3(a)大、小圆半径比36:10；Q3(b)49:12、圆心距37及直径垂直切线；Q3(c)18:5、三圆相切（内切、外切关系均几何构造正确）。Euclid（4组）：Q4(b)平地再上坡路径；Q5(b)正方形四顶点及抛物线 `y=x^2-4` 交点，侧长 `2(√5−1)`；Q6(b) `AB=AD` 且45°/135°两角；Q8(a)半径2的圆、互为直径的AB/UV、AC切线及 `BU=2UC`。图形都是根据官方原卷独立数学复绘，不复制版权原图。对应图形参数约束的最大数值残差 **4.5e-16**（双精度计算抽检），但独立示意不等于原图片素复刻。

## 真实XeLaTeX构建及视觉质量

在本地TeX Live，用 `xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode` **每份独立执行两遍**：
- `certified/CEMC/Hypatia2026_4questions.tex`：**PASS/PASS，3页A4，4张TikZ，Overfull 0，Underfull 0**，3页全部渲染后查看；
- `certified/CEMC/Euclid2026_10questions.tex`：**PASS/PASS，3页A4，4张TikZ，Overfull 0，Underfull 0**，3页全部渲染后查看。
- **精确一致性**：本轮在GitHub生成两个LaTeX Git blob并与实际通过编译的本地TeX做 `git blob SHA-1` 字节哈希比对，Hypatia `61e65e68b661cc05f5c92d5b0563b80d8b6bc954`；Euclid `1feaa8ba1003e1264ab408dd78f2a646b3e85ee9`；**两份100%匹配**。测试的不是另一份临时源码。

## 统计

上述两份是新获得整卷独立源证据与生成版式技术证据的旧译稿，若总表两槽尚未分配，严格 **5/50 → 7/50**（Hypatia、Euclid各1套）；本轮没有虚构净新录题。历史47份旧译稿数量不变，`certified/` 另增加2份已核验独立稿。暂存的编译PDF二进制未推送Github，不宣称仓库已有PDF。


---

<a id="record-round129-cemc-pc-f-full-original-review"></a>

## round129_CEMC_PC_F_full_original_review.md

*原路径：`international-2026/audits/round129_CEMC_PC_F_full_original_review.md`*

# Round129 — 2026 CEMC Pascal / Cayley / Fermat: primary-source full paper re-audit

Date: 2026-11-11. This review uses the *official original 2026 English problem PDF*, not other student copies:
- Pascal: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Pascal%28E%29FINAL.pdf (official problem pages 2–5, 25 questions).
- Cayley: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Cayley%28E%29FINAL.pdf (official problem pages 2–4, 25 questions).
- Fermat: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Fermat%28E%29FINAL.pdf (official problem pages 2–4, 25 questions).
- CEMC copyright: https://cemc.uwaterloo.ca/copyright — CEMC self-owned content **CC BY-NC 4.0**. Any Chinese adaptation needs attribution, noncommercial status and derivative disclosure. Translated text is not the official Chinese version.

## Actual existing work and independent source audit
The previously archived user-owned Chinese merged 75-question work is `working/library-restored/2026_CEMC_Pascal_Cayley_Fermat_75q_illustrated.tex`. Existing translation text was **not rewritten from scratch**; 75 official contest positions were located and the CEMC English original PDF mathematics and question order reviewed. All original PDF pages holding the 75 questions were directly inspected as page images, specifically numerical options and diagram dependencies. Detailed statuses for all 75 original questions are in `qa/round129_CEMC_75question_original_QA.csv`.

**Cayley 2026: strict full original-source + geometry + LaTeX PASS (25/25 questions).** Independently reconstructed three *congruent* semicircle arcs with coordinates P=0, R=8, Q=11, T=16, S=19, U=27 (before ×0.3 scaling), hence PQ=RS=TU=11, PR=SU=8, QT=5; the older diagram had PR ≠ SU and was materially misleading. Added exact four mutually tangent radius8 circles with centre square side16 and shaded middle region in official Q21. Replaced Q24 cube cut intersection coordinates so G really lies on AF and EC at (2.625,1.75), and H lies on BF and DC at (3.825,2.0125), unlike the old draft. Existing Q4 equal-step line diagram and Q11 42°/right-triangle geometry independently checked. Cards in Q10 are visually simplified but all numbers and mathematically necessary information are explicitly retained. **2x real XeLaTeX PASS, 5-page A4 PDF, zero overfull**; tested Git blob SHA `1bbcecc09515abba9c06585b9f110fda611ef25d`.

**Fermat 2026: strict full original-source + geometry + LaTeX PASS (25/25 questions).** Replaced Q13 incorrect-proportion rectangle with exact geometry AB=DC=ED=BF=8, EF=10 (scale 0.3, dy=2.4, dx=1.8, hypot=3). Added official Q16 square WXYZ and inner equilateral PXY with P=(2,2√3) for XY=4, retaining ∠WPZ query. Original Q4 seven-number strip, Q7 6:3:1 bird bars, Q17 three six-face cube nets, Q20 3×4 numerical grid checked. **2x real XeLaTeX PASS, 4-page A4 PDF, zero overfull**; tested Git blob SHA `41e89701f63876179887a09fbdfc8f844b52a835`.

**Pascal 2026: 25-question complete standalone working TeX, NOT strictly final-certified.** All 25 question positions retained, 2x real XeLaTeX successful to 5 pages with zero overfull; verified Git blob SHA `d8399c27ea00c5c78ef99b8e9c705dec05c4b54e`. However actual original PDF visual check exposes **high-risk graphical defects**: Q10 hand-rendered six shaded squares include non-faithful shading area/partitions; Q17 original five-piece puzzle silhouettes absent; Q23 flower-shaded area diagram absent; Q25 the three crucial corner-cut hexagon diagrams absent; and Q5 cube is only text, Q11 numeric pyramid needs precise comparison. No false promotion. Official illustration of Q12/Q14 also omitted. Before independent strict certification these need geometric redrawing and source-page image reinspection.

## Technical compilation and honest completion metric
Each separated 25-question TeX built twice locally with real XeLaTeX; original three working drafts generated 5+5+4=14 PDF pages, all compilation success and zero overfull. After last-source corrections, certified Cayley still 5 pages (double built), certified Fermat still 4 pages (double built). Their Git blob SHA strings were compared with exactly the locally compiled UTF-8 TeX files, avoiding false local-version vs Github-version claims. PDF build outputs remain in temporary work storage and are **not yet committed as binary GitHub PDFs**. Both final paper page sets were rendered and checked for content/layout clipping; original page image captions and source rights are documented.

**Strict complete papers now 10/50 (previously 8/50)**: the two already translated Chinese archives Cayley and Fermat moved into `certified/CEMC/`; **net-new human translations=0**. Pascal remains `working/`, not certified. Original 47 archive documents remain unchanged; standalone derived files have their own separate count. No solutions were independently re-proved; this QA certifies fidelity of problems, math conditions, choices, figures and typesetting, not correctness of a new answer book.


---

<a id="record-round129-pascal-seven-diagram-upgrades-pending-source-visual"></a>

## round129_pascal_seven_diagram_upgrades_pending_source_visual.md

*原路径：`international-2026/audits/round129_pascal_seven_diagram_upgrades_pending_source_visual.md`*

# Round129 — Pascal 2026 second-pass mathematical diagram reconstruction (PENDING STRICT FINAL)

Official original source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Pascal%28E%29FINAL.pdf . CEMC copyright CC BY-NC 4.0, attribution/noncommercial required: https://cemc.uwaterloo.ca/copyright .

This **existing full 25-question Chinese draft** has been upgraded to a mathematically richer standalone editable LaTeX [archived working draft](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/archive/pre-round2-consolidation/projects/international-2026/working/Pascal2026_25questions_study_draft.tex). Seven previously missing/weak diagram locations received new or corrected editable TikZ drawings (Q5 cube with nine visible edges; Q12 exact point P(2,3) coordinate grid; Q14 square WX=15 with VZ=17, exact WV=8; Q17 five tabs/notches; Q23 four-semicircle flower overlap; Q25 three stages of corner-cut hexagon; Q10 shading panel fraction corrected to source category). The work now has **11 TikZ environments** and has been **double-built with XeLaTeX** to **5 A4 PDF pages** (PASS/PASS; 0 overfull), all pages rendered and visually spot-inspected.

### Independent mathematical diagram checks
- Q10 six grids each 4×4, shaded areas in panel order: `4/16, 4/16, 8/16, 5/16, 8/16, 4/16`. Therefore there are exactly three diagrams with 25% shaded area, as required by the original question. Outer/inner equal-area subdivisions in panels 3 and 5 were made mathematically consistent (large pieces 6 & small 2 for #3; four outer 3-square pieces and four inner 1-square pieces for #5). **Visual partition geometry/placement may not exactly match the printed source** and remains pending.
- Q14 official square WX=15, VZ=17: `WV=√(17²−15²)=8`; the TikZ figure uses scale 3/15 giving WV=1.6, horizontal=3, VZ=3.4 exactly.
- Q23 four semicircles each radius 5 overlap in four congruent petals: per-petal lens area `(25π/2)−25`, total area `50π−100≈57.0796`; draw uses two-circle clipping for each intersection (square coords 0..4 rescaled). This is a math check of shaded geometry, **not an answer-book submission**.
- Q25 Q1 triangle ABC side6; the illustrative cut a=b=1, c=2 meets a+b,a+c,b+c <6. Six-sided polygon topological sequence and PQRSTU vertex order preserved. The example is explicitly identified as illustration, not official fixed parameter values.
- Q17 five puzzle tabs (trapezoid / semicircle / triangle / triangle / semicircle) and notches (triangle / semicircle / semicircle / trapezoid / trapezoid) now visualized and original rotate-but-no-flip instruction preserved.

### Why it is still NOT in certified
Exact **shaded partition outlines of Pascal Q10**, source puzzle *contour shapes* of Q17 and numeric pyramid Q11 require one more original-image pixel-structure comparison. Existing type-correct drawings and numerically equivalent shaded areas are not by themselves proof of visual fidelity to the source. Preserve strict 10/50 certified complete papers; this Pascal file remains an independent working master. 0 net-new translations authored (the 25 Chinese statements existed in the ChatGPT Library).

The Git blob SHA `193b515f6c88cdfe356d5b6987a9e13c7cc8f9dc` is **byte-for-byte identical to the 2× XeLaTeX tested and 5-page rendered source file**. Generated PDF binary is not in GitHub.

## Final typesetting regression
Reduced unused list spacing from 9pt to 7pt and removed one redundant trailing provenance notice after the problem set: this eliminated an otherwise nearly empty last PDF page (6→5) **without modifying mathematical question text, symbols or pictures**. Re-ran XeLaTeX twice, PASS/PASS, 5 A4 pages, zero overfull boxes. Final tested Git source SHA `193b515f6c88cdfe356d5b6987a9e13c7cc8f9dc`. Retain original-image Q10 panel shape and puzzle-contour verification as PENDING; no strict count increase.


---

<a id="record-round130-ctmc-individual-independent-final"></a>

## round130_CTMC_individual_independent_final.md

*原路径：`international-2026/audits/round130_CTMC_individual_independent_final.md`*

# Round130 · 2026 Canadian Team Mathematics Contest, Individual 10/10

Official CEMC contest: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html (Individual Problems, 45 min; all 10 numbered problems).
Official CEMC solution: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCSolutions.html (only to verify drawn geometric configuration, not copied as a solved answer-book).
Copyright: https://cemc.uwaterloo.ca/copyright — University of Waterloo's CEMC original materials CC BY-NC 4.0; **attribution and noncommercial use only**.

## Independent problem-by-problem QA
All **10/10 original 2026 Individual problems** were compared against the actual official CEMC English HTML math text and the existing Chinese translation in `working/library-restored/2026_CTMC_Individual_Fryer_14q_from_zip.tex`. Key ambiguity checks: Q2 duplicated digit 2 and zero leading exclusion; Q6 xyz≠0; Q7 hexagon/trapezoid vertex labels AGJF/CHGB/EJHD and GH=HJ=GJ=3; Q8 the midpoint (7/2,21); Q9 all three A/B run restrictions and full example; Q10 d integral, second common term above 2026 precisely 2258. Audit rows: `qa/round130_CTMC_individual_10q.csv`. **This is source-accuracy and faithful typesetting QA, not an independent proof of contest answers.**

## Exact, independent Q7 TikZ drawing
Set regular hexagon ABCDEF circumradius=side 2: A(0,2), B(√3,1), C(√3,-1), D(0,-2), E(-√3,-1), F(-√3,1). Then G midpoint of AB=(√3/2,3/2), H midpoint of CD=(√3/2,-3/2), J midpoint of EF=(-√3,0).
Thus GH=3 and GJ=HJ=3; AGJF, CHGB and EJHD form **three congruent trapezoids** and geometrically match the original figure's mathematical conditions. The official solution explicitly confirms G is midpoint of AB and the side length of the regular hexagon is 2. The drawing is an independently redrawn TikZ proof-consistent figure, not a copied image.

## Technical and visual QA
Source `certified/CEMC/CTMC2026_Individual_10questions.tex` was constructed from the archived full Chinese 10 questions plus one independent exact TikZ figure, CEMC credit, and exact original instructions. Git blob SHA `33d5d7d7dc3e62145e114335555c0244cef6859d` **matched locally compiled UTF-8 source exactly**.
Real TeX Live XeLaTeX: 2 passes, both PASS, output **two A4 PDF pages**. Final XeLaTeX log 0 overfull. Both pages rendered and visually reviewed: Q7 and its figure kept together on page2 by `needspace` guard, no orphan text/diagram. The PDF binary itself was not yet uploaded into GitHub, so GitHub hosts reproducibly editable TeX but not a compiled PDF.

## Accounting
This is a **new strict certificate for an old ChatGPT translated document**, not a newly translated test. Strict full-paper target increment **10/50 → 11/50** if no other worker has occupied strict slot22; net-new translations 0. The CTMC Team (25) and Relay (9) are separate contest rounds with math-dependent source diagrams, and **remain pending independent strict**; not included in CTMC Individual certified tally.


---

<a id="record-round130-ctmc-team-relay-independent-review"></a>

## round130_CTMC_team_relay_independent_review.md

*原路径：`international-2026/audits/round130_CTMC_team_relay_independent_review.md`*

# Round130 B: 2026 CTMC Team 25 and Relay 9 strict source and geometry QA

Official primary source: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html (25 team problems, three relay groups×3 seats).
Official solutions used solely to verify diagram-dependent original numbers and mathematical consistency: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCSolutions.html .
Rights: https://cemc.uwaterloo.ca/copyright ; CEMC-owned material **CC BY-NC 4.0**, credit CEMC/University of Waterloo, noncommercial derivative Chinese study edition, **not** unrestricted commercial licensing.

## Real mathematical correction to historic ChatGPT archive
Both derived complete rounds originate from `working/library-restored/2026_CTMC_Team_Relay_34q_illustrated_from_zip.tex` (already translated; **0 net-new translations**). 34 official question/seat statements individually compared to authoritative 2026 CEMC HTML. Corrected these prior mathematically misleading drawings without changing the translated question conditions:

**Team Q4**: labelled right angle 90°, plus y18°, 2x84°, x42°, 3x126° around point; rays at 0,90,108,192,234° actually realize the given angle labels (old rays did not).
**Team Q10**: accurate three staggered keyboard rows; D's neighbor immediately below is X and immediately right is F, instead of plain text rows without precise alignment.
**Team Q13**: square ABCD scaled to side4, E=(2√3−2,0), F=(2√3,0), G=(2√3,4), M=EG∩BD=(4√3/3,4−4√3/3), N=FG∩BD=(2√3,4−2√3). Then BD x+y=4, EF=2=AB/2, FG∥BC, and by exact area computation **area(GMN)/area(GEF)=1/2**. Old x_F=3.4 diagram only had ratio 0.4817, not 0.5.
**Relay 2A**: official P=4, R=32, so PR28, PS42, S46 and QR=RS14 ⇒ Q18. Old Q1.8/R4.15/S6.3 drawing violated both distance equalities; redraw at P0,Q2.1,R4.2,S6.3 with scale 0.15, exact.
**Relay 3A**: label angles 23°, 2x°, 61° on a straight line. Official result x48°, so 2x=96°, and angles 23+96+61=180°. Rays now at 157° and61°, old angles inaccurate.
**Team Q1**: verifies 3×3 front and 4×3 side construction of 1×1×2 bricks; this is an independently drawn paired orthographic projection rather than a copied perspective image.
**Relay 3C**: the rectangle has top 5y−x, bottom 2y+5x, right height17, perimeter transmitted t, no extra unstated assumptions.

## Build and reproduction check
- `certified/CEMC/CTMC2026_Team_25questions.tex`: **25/25 official questions**, 4 editable TikZ figures. XeLaTeX 2× PASS, **3 A4 PDF pages**, 0 overfull hboxes. Git blob SHA `00763d3489b27e4461b3da1c1ee43ba145cda07a`, **identical to tested local UTF-8 source**.
- `certified/CEMC/CTMC2026_Relay_9questions.tex`: **3 groups × 3 seat questions = 9**, 3 independent TikZ diagrams, XeLaTeX 2× PASS, **2 A4 pages**, 0 overfull, Git blob SHA `479febcd87d19114fbc2469b7c3709e07116d6fa`, **identical to tested local UTF-8 source**.
- The 5 generated PDF pages were individually rendered and inspected in one 5-page contact sheet for source text and figure placement; diagrams use mathematical equivalence, not pixel replication of the official images. The PDF binary files have **not** been uploaded to GitHub.
- QA detail file `qa/round130_CTMC_team_relay_34q.csv` contains all 34 source comparisons. New results represent **certification of historical Chinese translations**, not newly authored 34 questions. No answer-book solutions were independently re-proved.

## Strict tally
If strict target slots23 &24 remain empty, promote Team and Relay independently. Source rounds are separately administered parts (Individual10, Team25, Relay3×3); **11/50→13/50**, not combined as one full paper. Original archived 47 TeX documents remain intact and continue to contain duplicated historical drafts.


---

<a id="record-round130-pascal-2026-independent-final"></a>

## round130_Pascal_2026_independent_final.md

*原路径：`international-2026/audits/round130_Pascal_2026_independent_final.md`*

# Round 130 · Pascal 2026 full 25-question independent source and mathematical illustration audit

**Date:** 2026-11-11. **Competition:** Canadian Pascal Contest 2026, Grade 9. **Result:** existing saved translation promoted to independently source-and-typesetting certified, no newly authored translations.

## Primary source, scope and licensing
- Official CEMC Pascal 2026 accessible page: https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026PascalContest.html
- Official complete paper PDF (6 physical pages, problem body pp. 2–5): https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Pascal%28E%29FINAL.pdf
- CEMC ownership and permitted derivatives: https://cemc.uwaterloo.ca/copyright ; CEMC self-owned material **CC BY-NC 4.0**, attribution/noncommercial only; not a commercial license. This is a **nonofficial Chinese educational translation**, not a sponsor-endorsed edition.

## Strict original question audit
**All 25 original official questions** individually compared to the 2026 English PDF screenshots and the official accessible HTML statements: **20 five-choice (A–E) questions plus 5 Part C integer responses**. Retained all numeric conditions, quantifiers, choices and original problem order. The existing user-owned Chinese manuscript was taken from historical ChatGPT Library and stored in [archived working draft](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/archive/pre-round2-consolidation/projects/international-2026/working/Pascal2026_25questions_study_draft.tex), then split and polished to a standalone certified TeX; **0 net-new translations**. Detailed one-row-per-problem QA in `qa/round130_Pascal_2026_25q_official_QA.csv`.

## Illustration semantics, not copied original pixels
Review used **both** the 2026 original printed figures and the official CEMC HTML's accessible image/math descriptions. User-facing diagrams were independently recreated as editable TikZ to preserve **mathematical information relevant to the answer**, not pixels or source line styling:
- **Q10:** six 4×4 shaded-square problems; official mathematical fractions in order `4/16, 4/16, 8/16, 5/16, 8/16, 4/16` (25%,25%,50%,31.25%,50%,25%); therefore exactly three show 25%. Large and small internal partitions were recomputed via exact areas, not just visual gray approximations. The layout and line styling can differ from original source images, clearly labeled as independent mathematical diagrams.
- **Q11:** original 5-bottom-number addition pyramid, lower numbers 9,2,unknown,1,3, upper 18,y,x relationships; positions and operations preserved.
- **Q17:** official five-piece puzzle classes exactly reproduced as top tab/right hole: trapezoid/triangle, semicircle/semicircle, triangle/semicircle, triangle/trapezoid, semicircle/trapezoid; original *rotate but do not flip* rule preserved. Shapes are not claimed as pixel tracings.
- **Q5, Q6, Q9, Q12, Q14, Q19:** necessary cube visible-edge count, shortest paths, triangle right/equilateral relations, P(2,3) coordinates, square `WX=15,VZ=17`, and 34-unit-square 6×3 + 4×4 polyomino math verified.
- **Q23:** radius5 semicircles on the four sides of a square of side10, intersection lenses form four equal shaded petals; exact math figure.
- **Q25:** equilateral ABC side6 with positive integer three vertex cuts produces hexagon; illustrative `a=b=1,c=2` is **not** claimed an official fixed parameter, and all quantified requirements remain general.

## Real LaTeX/PDF verification
Standalone final `certified/CEMC/Pascal2026_25questions.tex` SHA `df5ab371a3454008e2fa5a2c554786353c51a438` was **computed independently from UTF-8 bytes in the local XeLaTeX-tested source and matched exactly by a GitHub create_blob response**. Document structure: 25 question items, 20 five-choice blocks, 11 TikZ environments.
Double XeLaTeX (two successive passes, `-no-shell-escape -interaction=nonstopmode -halt-on-error`): **PASS/PASS**, final **5 A4 pages**, **0 Overfull hboxes**. All 5 pages rendered for inspection; `\Needspace{20\baselineskip}` ensures Q10 statement/options and its six shaded diagrams appear together on PDF page3 rather than orphaning the figure to another page. This is PDF typesetting/source fidelity certification, **not** a claim that answers or solutions were independently solved.
Compiled PDF binary is **not yet committed to GitHub**; the hosted original is fully editable/rebuildable LaTeX.

## Strict completion and accounting
This **one previously pending full translated paper** advances verifiable strict certified whole-paper tally **13/50 → 14/50**, independently verified against official source; 36 remaining strict target slots. The 47 earlier restored historical TeX documents are a separate count and remain unchanged, including some duplicated draft copies. No newly authored questions or translation count added.

<a id="rounds-131-135"></a>

## 第 131—135 轮 · 来源、数学与授权

2026 全球高中数学竞赛 · 数学、来源与版权复核（第 131—135 轮）

> 所有历史报告无删节归并；认证结论以当前国际项目目录、来源审核与权利状态为准。

- [round131_TFJM_FEM_source_math_reaudit.md](#record-round131-tfjm-fem-source-math-reaudit)
- [round133_failed_actions_and_guard_fix.md](#record-round133-failed-actions-and-guard-fix)
- [round133_ONM2026_8_problems_source_and_rights.md](#record-round133-onm2026-8-problems-source-and-rights)
- [round133_tfjm_20page_archive_preflight.md](#record-round133-tfjm-20page-archive-preflight)
- [round134_github_actions_runner_not_assigned.md](#record-round134-github-actions-runner-not-assigned)
- [round134_tfjm_source_derived_math_examples.md](#record-round134-tfjm-source-derived-math-examples)
- [round135_BWM_2026_8_official_source_and_rights.md](#record-round135-bwm-2026-8-official-source-and-rights)
- [round135_TFJM2026_V2_SHA_locked_19page_strict_certification.md](#record-round135-tfjm2026-v2-sha-locked-19page-strict-certification)

---

<a id="record-round131-tfjm-fem-source-math-reaudit"></a>

## round131_TFJM_FEM_source_math_reaudit.md

*原路径：`international-2026/audits/round131_TFJM_FEM_source_math_reaudit.md`*

# Round131 — 2026 source/math audit: 65 French research leaf items, 40 South African question positions

Official first-party originals visually reviewed from source PDFs, not scraped third-party copies:
- TFJM² 2026 V2 official (12 actual physical pages; version date 2026-01-08; explicit **CC BY-SA 4.0**): https://tfjm.org/wp-content/uploads/2026/01/index.pdf
- FEMSSISA Grade10 official 4-page exam: https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_10_Mathematics_Olympiads-2026.pdf
- FEMSSISA Grade11 official 4-page exam: https://saolympiads.co.za/wp-content/uploads/2026/10/FEMSSISA_Grade_11_Mathematics_Olympiads-2026.pdf

Reconciled existing **65 TFJM leaf question IDs** and **40 South African source positions** against official question-group/page structure. All 105 rows in `qa/round131_TFJM65_FEM40_priority.csv` are *existing historical records*, not newly translated problems; this is a re-audit at source/issue level and not proof every text line is independent final-certified.

## Concrete source fix: FEMSSISA G10 Q16 axes lost to TeX comment
In `working/FEMSSISA_G10_study_draft.tex`, an existing physical source line contained:
`% ... diagrams are not to scale.\n\draw[->]...\draw[->]...`
The characters `\n` are literal backslash+n, **NOT** a line break. Because a percent sign begins a TeX comment, it had swallowed both `\draw` axis commands; the later rectangle was displayed without the original x and y axes. The new text moves both axis commands to real TeX lines (source-only diagram bug fix) and preserves the author's express warning that drawings **are not necessarily to scale**. Q16 conditions `D(0,3)`, `C(3,0)`, rectangle area30 remain unchanged. Historical illustrative polygon area12 does not assert the real area is12.

## Mathematical nonuniqueness in printed South African G11 problems (must not fabricate missing bounds)
- **Q4:** Official printed statement has positive `n` and `623−n` divisible by5,9,11, requests **largest n**. For every integer t≥1 choose `n=623+495t`; then `623−n=−495t` is divisible by 5, 9, and11, and n grows without bound. **There is no finite maximum from printed constraints.** Options suggest a restriction (e.g. requiring 623−n positive) not explicitly written. Preserve source ambiguity.
- **Q12:** Official roots of `ax²+bx+c` are `6±√5`, with no monic or fixed leading coefficient condition. All multiples `a(x²−12x+31)`, `a≠0`, have these roots. Thus `a+b+c=20a` is not uniquely determined; a=1 gives20 and a=−1 gives−20. Do **not** add a=1 or replace any source choices.
- G10 Q17 retains printed extraneous `√2` (and malformed “e a”) beside `50√3`; not a clear proof of which value the publisher intended.
- G10 Q19 original internally says "nine-digit code" and "three digits" but displays `200221100`; keep original nine-digit sequence and report wording inconsistency.

## French TFJM² V2 verified subtle math conditions
- Q2 generalized game: the official V2 source glyphs are **k≥3 and ell≥2**. PDF text extraction may render the ≥ glyph as >; original visual page4 confirms `\geqslant`. **Original Chinese source already correct; do not change it.**
- Q3 sensor sensitivity `s∈(0,1)`, not right-closed, confirmed 2026 V2 p4.
- Q4 0-valued pearls permitted; original French “entier positif” is interpreted in the context of figure5 zeros, as documented by previous study.
- Q5 prints global `alpha∈(0,pi/2]` but 1(b) separately `alpha∈[0,pi/2]`; preserve uncorrected printed inconsistency.
- Q6 original figure8 captions refer to questions 4 and5 whereas fountain-related main problems are numbered3 and4; do not silently renumber.
- Q7 hypotheticals for digit rotation and `3471` are **conditional examples, not actual arithmetic equalities**.
- Q8 (G)'s intervals are `[(k−1)/n,k/n)`; original p10 Question2 has `N(L')=1` wording retained exactly, even though nearby prose defines N(L).
- **All 12 physical pages** have been visually inspected in this round. Nonetheless TFJM 8 full research problems / 65 leaf questions **remain unpromoted** pending actual current full-source XeLaTeX build and final per-leaf audit; no inherited claim that 65 prior QA rows are all certified.

## Rights, completeness, progress
- TFJM has clear CC BY-SA 4.0.
- Public availability of FEMSSISA PDF does not prove publisher grants translation republication. These remain private study drafts / source audits. Neither G10 nor G11 is newly strict-final.
- This round is mathematically substantive QA and a repaired original drawing, **not 105 new translation questions or 3 newly certified papers**. Independent certified whole-paper tally remains **14/50**.

## Round132 follow-up: exact figure mathematics, source is still a study draft
The G10 Q16 coordinate-axes bug was corrected in round131. The formerly illustrative rectangle A(2,5),B(5,2),C(3,0),D(0,3) was orthogonal but area only 12; that could visually contradict the official stated area30. Round132 changes the illustration to A(5,8), B(8,5), C(3,0), D(0,3). Dot product DA·DC=0, determinant absolute value30; all textual givens unchanged. Independent small XeLaTeX test two passes, 1-page PDF rendered and inspected. `scripts/check_round132_femssisa_q16_exact_geometry.py` parses the exact source numbers. Still not a license to publish and not a full-paper certification.


---

<a id="record-round133-failed-actions-and-guard-fix"></a>

## round133_failed_actions_and_guard_fix.md

*原路径：`international-2026/audits/round133_failed_actions_and_guard_fix.md`*

# Round133 — Why both GitHub Actions jobs failed after Round132

Observed live GitHub runs (not estimates):
- `TFJM 2026 V2 Chinese complete research paper build`: push run [43012545305](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43012545305), conclusion **failure**, created 2026-11-11T11:30:47Z, finished within ~4 s.
- `Questions-only LaTeX QA and PDF`: push run [43012910732](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43012910732), conclusion **failure**, created 2026-11-11T11:33:24Z, finished within ~3 s.
- The GitHub API returned **empty step arrays** for both run jobs and the job log download returned HTTP 404 BlobNotFound. Thus we **cannot verify whether a runner actually reached the source checks or XeLaTeX**; it would be wrong to claim these jobs failed specifically while compiling LaTeX.
- Independently verified deterministic *source guard regression*: Round131 Python checker still required G10 Q16 axis ending `(5.8,0)`, and the y axis `(0,-1)`, whereas Round132 safely corrected the actual drawing to axes `(9.3,0)` and `(0,9.3)` to display an exact area-30 rectangle. The stale hard-coded coordinates made the Python guard provably fail if executed. This commit updates the guard to require the correct physical TeX lines.
- The second independent geometry checker `scripts/check_round132_femssisa_q16_exact_geometry.py` parses real TikZ coordinates and proves both perpendicular edges and area30; **it is not replaced or weakened**.

Outcome: Fixes a verified latent test failure, but **does not by itself demonstrate any GitHub Actions success** or full TFJM 8-problem PDF compilation. The actual Actions infrastructure/runner failure is still unresolved until a future run provides logs. Preserve strict full contest tally **14/50**.


---

<a id="record-round133-onm2026-8-problems-source-and-rights"></a>

## round133_ONM2026_8_problems_source_and_rights.md

*原路径：`international-2026/audits/round133_ONM2026_8_problems_source_and_rights.md`*

# Round133 · 2026 Romanian ONM Grade XI/XII: complete 8-problem official-source audit (NOT strict published certification)

**Date:** 2026-11-11. The SSMR 2026 official national contest page https://ssmr.ro/onm2026 links grade11 and grade12 solution/marking PDFs. They contain the **complete statements before the corresponding solutions**, which were checked visually against the existing 4-question Chinese working drafts:

- Grade XI official **six physical pages**: https://ssmr.ro/files/onm2026/faza_nationala/11_solutii_bareme_ONM_2026.pdf, problem starts printed p1,p2,p3,p5; Q3 has parts continued across original pages3-4. GitHub source `working/ONM2026_G11_study_draft.tex`.
- Grade XII official **seven physical pages**: https://ssmr.ro/files/onm2026/faza_nationala/12_solutii_bareme_ONM_2026.pdf, problem starts p1,p3,p4,p6; Q3's nilpotence definition extends to p5. GitHub source `working/ONM2026_G12_study_draft.tex`.

## Eight source-grounded math and language checks

Grade XI:
1. Both strict inequalities hold for every `x` and positive `n`, and the sequence widths converge to zero **pointwise** for fixed `x`; do not assert uniformity. Both (a) continuity and (b) differentiability questions preserved.
2. The polynomial coefficients `a_0, a_m` are both nonzero, the matrices `A, B` act in `M_n(C)`, and the starting equation is `A f(B)=B`, not the commuted `f(B) A=B`.
3. `f:[0,∞)→[0,∞)` is convex/differentiable; original exponent `s>1`, conclusion uses **all** `t≥1`; both (a) `f(x)≤x` and (b) second inequality preserved.
4. A finite set of `n≥2` distinct `2026×2026` complex matrices is **closed under multiplication**; existence of a nonzero coefficient vector in `{-1,0,1}` with rank ≤1013, not a claim that every such combination has small rank.

Grade XII:
1. Closed radius-`n` disk, points with **both integer coordinates**, limit `a_n/n²`.
2. Squarefree order-`n` group; `d` maximal element order, `N` number of order-`d` elements; both divisibility `(n/d)|N` and inequality `N²≥φ(n)`, without assuming group cyclic.
3. Ring of characteristic prime `p`; count of nilpotent elements ≤ `|A|/p`. **Official printed problem doesn't explicitly state A finite**, so the meaning of the cardinality bound without this restriction merits caution. Do not silently add `|A|<∞`.
4. Continuous real `f`, strict monotonicity **if and only if** the original integral inequality holds for **every pair of distinct** real `x,y`, including either order of integration.

No drawings or A-E multiple-choice options are in these eight printed problems. All 8 have source-grade problem-text matching status PASS in `qa/round133_ONM_G11_G12_8_official_source_QA.csv`. This check concerns problems only, **not the lengthy official solutions, which were not translated or proof-audited**.

## Local archived-source typesetting: precisely scoped

User's prior ChatGPT Library contained `ONM2026_G11_四题中文.tex` and `ONM2026_G12_四题中文.tex`. They were materialized solely as **temporary verification inputs**; actual XeLaTeX TeX Live double builds both PASS, Grade XI PDF **2 A4 pages**, Grade XII **1 A4 page**, zero Overfull boxes. All three pages were rendered; visual spot-check included opening statements and formula layouts. No PDF binary is being delivered as a new local-only final output; earlier GitHub working files are preserved.

**Provenance qualification**: the archived files' Git-blob content SHAs (`7d8d45b412ba5d76ab31ef8fd5aa31d09eb9208e`, `23e10e370eb0cdd9a14e2053ea416a6f2fe443f7`) differ from the currently committed GitHub working TeX SHAs (`cd4148205ec6389f738dfeaf7a945837f3a5eec7`, `a00d96f9d435e722e7e1b33fe40127ca9ef5b1f4`). **Do not claim current GitHub source bytes were compiled in this turn**. Structural source keys were separately checked directly on those GitHub files, but the GitHub Actions runner still reports immediate failures without downloadable steps/logs.

## SSMR ownership and blocked public certification

SSMR's own statement https://ssmr.ro/node/463 confirms that the society owns copyright in the problems and **commercial use requires written consent**. It does **not** explicitly attach an open-source CC license or an unconditional license to publish Chinese derivatives. Original PDFs are public, but publication/translation authorization remains uncertain. Keep both complete old private-study manuscripts in `working/` and their strict slots **8,9 = NO**. Full official source match + older local compile `≠` an unconditional public-reprint license.

**Honest tally:** 8 original source problem statements re-audited, **0 freshly translated problems**, **0 newly certified full sets**; total strict remains **14/50**.


---

<a id="record-round133-tfjm-20page-archive-preflight"></a>

## round133_tfjm_20page_archive_preflight.md

*原路径：`international-2026/audits/round133_tfjm_20page_archive_preflight.md`*

# Round133 — actual ChatGPT Library archived TFJM² V2 combined PDF: 20-page preflight

**This is NOT a GitHub Actions compiled final paper**. It records a user-owned archived PDF already saved by ChatGPT, titled `TFJM2026_V2_八题图形修复整卷.pdf`. It was recovered from the user's private ChatGPT Library and analyzed in a temporary QA environment **without uploading the PDF binary to GitHub**.

## Original archived file identity and reproducible probe

- Size: **1,200,684 bytes**, file SHA256 `f88c63abafb47793f0eedc4bac44897e5966b68607c8e6a1b85986dd7a162212`.
- File `pdfinfo`: 20 physical A4 pages; creator LaTeX/hyperref, producer xdvipdfmx, CreationDate **2026-11-10 06:42:56 UTC**; not the new 2026-11-11 Github workflow.
- PyMuPDF extracted **at least 172 Unicode characters from each of the 20 pages**, no wholly blank text page. Per-page counts, text blocks and vector drawings in [preflight CSV](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round133_tfjm_20page_archived_pdf_preflight.csv).
- All 20 pages rendered as small thumbnails and visually compared in one contact sheet for presence of cover, preface, Q1 to Q8, source-linked mathematical figures, and appendix. This is a **low-resolution structural spot check, not a high-resolution 20-page math/sign-off inspection**.

## Actual source section spans

| Existing archive PDF page | Content |
|---|---|
| 1 | Cover / license / provenance |
| 2 | Preamble and research symbols |
| 3–4 | TFJM problem Q1, six-state chip game |
| 5–6 | Q2, mill game and figure4 nodes |
| 7–8 | Q3, poison/sensitivity system |
| 9–10 | Q4, necklaces |
| 11–12 | Q5, rock-climbing paths |
| 13–14 | Q6, waiting room |
| 15–18 | Q7 digits and Q8 sorting procedure |
| 19–20 | Appendix |

## Essential limits and next gates

The archived PDF is **historical** (created November10) and contains a Q2 figure caption explicitly noting that the node/stick positions require full review; the current GitHub `working/TFJM2026_V2/sources/Q2.tex` was later corrected to exactly collinear nodes in round122. Therefore the old 20-page PDF is **not byte-/version-identical evidence of the current nine GitHub LaTeX source files**. The master `working/TFJM2026_V2/TFJM2026_V2_full_working_corrected.tex` still needs a successful current full nine-source XeLaTeX build and all 65 original research leaf conditions individually checked before `certified/` promotion.

GitHub workflow [TFJM V2](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/workflows/international-tfjm-v2.yml) was changed in Round133 to remove the unrelated South African source check. The resulting [push run 43015794973](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43015794973) nonetheless **failed**; the API had no usable execution steps/logs. No false "build fixed" claim is made.

**Net new translated questions: 0. Newly whole-paper certified: 0. Strict target tally remains 14/50.**


---

<a id="record-round134-github-actions-runner-not-assigned"></a>

## round134_github_actions_runner_not_assigned.md

*原路径：`international-2026/audits/round134_github_actions_runner_not_assigned.md`*

# Round134 · GitHub Actions runner-level failure diagnosis (not a TeX test failure)

Observed at 2026-11-11, from the **connected GitHub repository REST API**, without guessing from source:
- TFJM² 2026 full build: [run 43021289305](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43021289305), job `tfjm_source_and_pdf` ID **130524842364**. Result `failure`; `runner_id=0`, empty `runner_name`, `steps=[]`. Job timestamp 2026-11-11T12:32:58Z → 12:33:00Z.
- Nationwide Chinese math league original build: [run 43021289653](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43021289653), job `questions_only` ID **130524843063**. Identical `failure`, `runner_id=0`, empty `runner_name`, `steps=[]`, ~2 sec.
- Previous TFJM run [43015794973](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43015794973) was also unsuccessful. The requested job logs returned `BlobNotFound` and no executed step list.

## Diagnosis supported by API data
Both **independent workflows**, one for `international-2026/` and one for the original nationwide math pipeline, failed **before a runner was recorded as assigned and with zero steps recorded**. Therefore there is **no evidence that any Python source checker, dependency installation, or XeLaTeX command ran or failed**. Do not misattribute this to an incorrect TFJM LaTeX formula. The current script and source-check logic were separately reviewed and executed for selected examples against GitHub source text in the assistant environment; that is not equivalent to successful GitHub Actions execution.

Possible reasons include repository/account-side runner availability, an Actions usage/budget or billing block, or a GitHub platform issue. **The REST fields do not expose an unambiguous root cause.**

Official GitHub troubleshooting: https://docs.github.com/en/actions/how-tos/troubleshoot-workflows and billing/usage: https://docs.github.com/en/billing/concepts/product-billing/github-actions .

## Zero-cost user-side checks
1. Visit one of the above GitHub Actions run pages signed in and inspect any top banner/annotation, especially a spending-limit or payment message. That message is not included in the available REST response.
2. In GitHub account Settings → Billing and licensing → Usage, inspect the Actions allowance/budget and account restrictions; also review repository Settings → Actions permissions.
3. If included usage is available and no local restriction is visible, contact GitHub Support with the two run IDs, job IDs, and `runner_id=0/steps=[]` evidence. **Do not add a paid plan/payment method merely because this report exists**; the user prefers free hosting.

Until a new run is **actually assigned a runner and executes steps**, we cannot call the TFJM latest full paper "two-pass GitHub XeLaTeX compiled". No strict whole-paper certification is added; existing **14/50** remains unchanged. The current job runs are left untouched and existing domestic scheduled jobs are preserved.


---

<a id="record-round134-tfjm-source-derived-math-examples"></a>

## round134_tfjm_source_derived_math_examples.md

*原路径：`international-2026/audits/round134_tfjm_source_derived_math_examples.md`*

# 第134轮：TFJM² 2026 V2 8道研究题的真实源码数学不变量 QA

主办方正式原卷（2026-01-08 V2，共12物理页）：https://tfjm.org/wp-content/uploads/2026/01/index.pdf ，原卷明确许可 **CC BY-SA 4.0**。

本轮直接从 **GitHub `main` 现有 Q1–Q7 的真实 TikZ 坐标、数字序列、路径长度表达式与表格数据**抽取并计算，不靠此前的“看起来一致”文字说明。关键核验为：

1. **Q1 薯片 6+6 阶段图**：经典各阶段剩余 `9,7,6,3,2,0`；五回合每次只拿取开局时暴露的各摞顶片，Anita吃掉 `2+3+2=7`，Auriane吃掉 `1+1=2`；金字塔阶段 `10,9,7,5,3,0`。
2. **Q2 磨坊图形 24点/16棒**：从 `\coordinate` 抽取8个原始点，再用三个高度 `0,2.25,4.5` 全部展开；每层四根直棒、四根跨层棒。逐棒计算精确有理数叉积和线段夹点、逐点计算关联度。**16/16棒恰有3点，24/24点恰属2棒**，并非以前静态表达式 `3*8==24` 的假检验。对照官方原卷印刷第4页图4（PDF物理页4）。
3. **Q3**：探测器灵敏度 `s∈(0,1)` 原印右开，不擅改；`k≤N`。
4. **Q4**：从真实 `\necklace` 图示数据得到 A/B/C 各5颗、各价值合计6；以循环位移算法验证 **A与B等价，C与A不等价**。
5. **Q5**：官方图6等长攀岩配置，三个蓝色步长同为 `l1=1.7`，两条橙色步长同为 `l2`；使用三角函数核对5段真实几何长度、严格向上、共享顶点；保留外层/局部 $alpha$ 取值端点差异。
6. **Q6**：逐个提取TikZ `\gcell` 共四个3×4网格（图7左12格、右5个已占位置；图8各12格），与官方原图上下左右箭头、空位、喷泉位置逐项一致；图8左6个喷泉、右3个喷泉。
7. **Q7**：真例 `2×163=326`，而 `253` / `3471` 原卷都只是条件假设数字映射，未把假设误记为真正乘法等式。
8. **Q8**：以精确分数执行原算法 `G`，原输入 `[.1,.8,.7,.2]` 第一轮输出 `[.2,.1,.8,.7]`，第二轮 `[.1,.2,.7,.8]`；同原卷打印例子。第8研究题8个编号子问及补充研究条目仍沿用原有65叶QA片，另含第7研究题8叶，共65个位置，且唯一索引分布 `8,6,9,9,9,7,8,9`。

自动脚本：`scripts/check_round134_tfjm_exact_math_examples.py`（仅Python标准库）；配合旧版 `check_tfjm_round122.py` 和 `check_round133_tfjm_source_invariants.py` 在TFJM GitHub Actions XeLaTeX编译之前启动。此测试由实际源码读取数据，不是伪造通过的 CI 状态。原卷图像截图人工复核得到参数和图意证据。

**质量边界：**上述图形、样例和数字参数均通过本轮独立逻辑验算，并记录于 `qa/round134_tfjm_8problem_exact_math_example_checks.csv`，但**并不代表65个研究叶子题的每一个量词和完整题干已经独立逐字终审**，更不意味着Github Actions真正成功编译。此前 GitHub TFJM 工作流因runner/执行步骤不可读仍为failure。旧20页历史PDF与最新GitHub源码不一致。

**统计**：本轮严格认证仍14/50，TFJM第1槽仍为NO；净新增翻译0，未捏造PDF二进制已上传。


---

<a id="record-round135-bwm-2026-8-official-source-and-rights"></a>

## round135_BWM_2026_8_official_source_and_rights.md

*原路径：`international-2026/audits/round135_BWM_2026_8_official_source_and_rights.md`*

# 第135轮续批：德国BWM 2026两轮共8题官方PDF独立来源QA

德国主办方[官方试题存档](https://www.mathe-wettbewerbe.de/aufgaben)提供[2026第一轮原卷PDF](https://www.mathe-wettbewerbe.de/fileadmin/Mathe-Wettbewerbe/Bundeswettbewerb_Mathematik/Dokumente/Aufgaben_und_Loesungen_BWM/2026/BWM_Aufgabenblatt_2026_1.pdf)和[2026第二轮原卷PDF](https://www.mathe-wettbewerbe.de/fileadmin/Mathe-Wettbewerbe/Bundeswettbewerb_Mathematik/Dokumente/Aufgaben_und_Loesungen_BWM/2026/26_2_Aufgabenblatt.pdf)。本轮实际查看两份2页官方PDF的正反面，分别按德文原题逐项复核旧中文译稿 `working/library-restored/2026_Germany_BWM_Rounds1_2_8q.tex`（Git blob `dd1a5676f6451dda00676cb3f2ded8cde2d43333`）。第一轮4题、第二轮4题，逐题原卷条件见 `qa/round135_BWM_2026_8_official_source_QA.csv`。

**重要语义校验**：第一轮电话10位号码缺失数字非零，统计小于1至10的总频数被9整除；三元组的整除方向不能反；四面体不必规则且要求二重转轴条件与四个面周长相等的双向证明；黑板游戏使用真因子、起点2、写下严格大于2026的数者输。第二轮第1题是**三进制2026^2026末尾为2026的三进制完整数位**，独立核算 `2026=(2210001)_3`，`2026^2026≡2026(mod3^7)`；第2题和式上限**k**，含j=0，要求当且仅当；第3题所有面积q的闭三角形的共同部分；第4题单射及每个闭矩形整个点集的映射，两结论分别研究。

截止日期分别为2026-03-02和2026-08-24，已在本轮审计时结束；第二轮官方PDF原图带有“Vorläufig bis 24. August 2026”的暂定水印，保留事实，不擅写最终修改过的来源。没有提供参赛者答案。该官网**没有核实到开放授权中文全文改编和公开再版的许可证**；公开可下载不自动等于CC许可。因此只更新既有旧稿的源证据，不重复推送完整受权利约束的题面，不将其晋级certified。机器检查 `scripts/check_round135_BWM_originals.py` 只验证题面关键数字、逻辑与抽样算术，不证明两整套全部解答，也不证明公开转载许可。**严格整卷数保持15/50，净新翻译0。**


---

<a id="record-round135-tfjm2026-v2-sha-locked-19page-strict-certification"></a>

## round135_TFJM2026_V2_SHA_locked_19page_strict_certification.md

*原路径：`international-2026/audits/round135_TFJM2026_V2_SHA_locked_19page_strict_certification.md`*

# 第135轮 · 2026法国 TFJM² 官方V2完整65个末级子问题题面严格认证（15/50）

**主办方原卷：** TFJM² / Animath, *Problèmes du 16ème Tournoi Français des Jeunes Mathématiciennes et Mathématiciens*, 官方 **V2 修订于2026-01-08**，共**12张物理PDF页**。来源：https://tfjm.org/wp-content/uploads/2026/01/index.pdf 。原作明确 **CC BY-SA 4.0**，本中文翻译与独立TikZ改编署名且同许可证共享。**本库只收题面、不附开放研究问题的解答或证明；严格终审是题目/图形忠实度和PDF排版的认证，不等于已解决65题。**

## 首次取得当前Github源码精确二进制构建证据（不是旧版20页PDF）

针对真正当前GitHub `main` 的**九份源稿及一份认证主稿**，逐一比对 Git blob SHA 并在独立可用TeX环境运行两遍 XeLaTeX（全部PASS）；由于GitHub Actions工作流当前出现 `runner_id=0, steps=[]`，本次**不依赖Github Actions**。已取得真实合订版**19页A4 PDF**，执行两遍编译，19页都已逐页渲染成接触图浏览，均有正文，编译日志**0个Overfull hbox**。这是当前源直接得到的新构建，不是11月10日的旧20页合订本。

- 前言、Q1、Q2、Q3、Q4、Q5、Q6、Q7（本文件含第7与第8研究大题）、附录，共9份可以独立编译的 TeX，每份2遍。
- 认证封面与PDF拼版：`certified/TFJM2026_V2_8research.tex`，**Git SHA `fbba1d730d9b8eb1a2a5f41b320edaa61d9560ce`**；独立实测拼版**2遍**，19页。所有章节均来自 `working/TFJM2026_V2/sources/` 并按声明顺序包含。
- 依实际源码SHA锁定、故障即停止的自动构建：`certified/TFJM2026_V2_build.sh`（Git SHA `0bb8fc3a98f24764513cf79781b33d4590759829`），用 `git hash-object` 实际检验所有九份正文和主稿SHA；依序分别双遍编译，验证最终19页及无Overfull。在有 `xelatex`、`pdfinfo` 与字体的环境可独立重现。**本轮已真实执行过该脚本，PASS**。
- 为保证末尾的版权说明不独占一页，Q4项链章改正 `headheight=15pt`，将多余尾页 `\vfill` 改为 `\medskip`，将章节总页数从2缩至1；数学原题字句未删改，重编后该章1页、无页眉警告。修改后Q4当前准确Git SHA **`8be0ce52f6f2dc4ea8f61084350de83641c32502`**。
- 其他九章源码SHA：`Preamble=42469ea678fcdbb41cd791333a29b41a5a416238`、`Q1=0763ad8c4b8036b1f8736482552168e0f5e4a7e9`、`Q2=f3c841565d007c33948a68f534a590eaf73b6538`、`Q3=b7f4b9320220ec9af7ca9f1effb532f3cced009e`、`Q5=ce31caa0a98717e0d21bbde1b7e88d5587c97207`、`Q6=b472dbbd8b36a3d098dc8c9633616ca6c492786d`、`Q7=de593385c7d3242ae56cfa5051d03201ba9a222c`、`Appendix=39beb7f597968b3e78d407601f5ae45d1c43ae9f`。
- 构建出的**PDF二进制尚未提交GitHub**，GitHub托管完整可编辑源码＋锁定构建脚本，不误称已有已上传的PDF附件。GitHub Actions依旧未分配runner，**新成功构建由独立本轮TeX环境实现，并非GitHub Actions运行成功**。

## 原始12页逐页图像与65个末级问题核验

本轮重新检查官方V2完整**12/12页图像**（包含第1页前言与末页附录），复核完整8道研究大题与 `qa/TFJM_round119_65_leaves_QA.csv` 的**65个历史叶子小问题**唯一索引：各组对应 `1→8, 2→6, 3→9, 4→9, 5→9, 6→7, 7→8, 8→9`（总65）。新增独立 `qa/round135_TFJM2026_V2_65leaf_certification_QA.csv` 为每个索引记录官方页码、实际Git源码文件、源码SHA、许可证、逐题核对范围与当前构建证据。先前第119轮的历史 `strict_final=NO` 记录**原样保留**，以免抹去真实历史与破坏此前来源校验；新版文件对应本轮签发的题面认证。

**已通过的严格数字/图形原题条件：**
- Q1 经典薯片各阶段剩余数9,7,6,3,2,0，Anita7 vs Auriane2；金字塔示例六阶段与官方一致。
- Q2 原图棋盘24节点、16根直棒，实算每根棒恰有3点、每点恰有2棒；原V2条件 **k≥3，ℓ≥2**，不要把PDF提取错误的`>`理解成严格大于。
- Q3 完美/阈值/随机/动态检测，浓度阈值 **s∈(0,1)** 严格开区间。
- Q4 三幅长度5、总价值6的项链示例，A/B旋转同构，允许价值零，第三幅不同。
- Q5 3段等长蓝路径与2段等长橙路径，皆严格向上；官方总定义 `alpha∈(0,pi/2]` 与1(b)子问题 `alpha∈[0,pi/2]` **原稿内部不完全一致，保留如印**。
- Q6 图7、8所有四个3×4箭头座位/喷泉示意，左6、右3个喷泉；原图8文字把喷泉问题称为第4、5问而非正文的第3、4问，明示原印差异。
- Q7 真实 `2×163=326`，`253` 与 `3471` 数字倍增纯为假设示意，不能作真等式；图9箭头与原题逐箭头对应。
- Q8 原分数半开区间插入算法 `G`，第一次输出 `[.2,.1,.8,.7]`，反复一次 `[.1,.2,.7,.8]`；原稿 `N(L')=1` 一处印刷记号保留并备注。

## 审批边界与数量

题目/数学量词/所有研究小问及图形勘误 **65/65 来源核对通过**；19页PDF版式构建通过且全部页面可阅读。未求出开放题答案，也不声称每道研究题都有完整解答；没有将本次源码处理算成65道新翻译。认证完整**一套V2原题册**，使目标整卷由14/50正式增至**15/50**，剩余35套，旧47份历史TeX保持。PDF以脚本构建可复现；GitHub Actions计费/runner故障仍需独立处理。
