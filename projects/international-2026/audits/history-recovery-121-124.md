# 2026 全球高中数学竞赛 · 来源迁移与恢复记录（第 121—124 轮）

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

