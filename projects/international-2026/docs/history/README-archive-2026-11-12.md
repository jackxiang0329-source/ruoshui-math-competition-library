# 国际竞赛项目 README · 2026-11-12 历史存档

> 保留旧 README 全文。旧轮次统计及“已完成”指称仅适用于历史阶段，请以现行 README 和 CATALOG 为准。

# 2026 全球高中数学竞赛 50 套专项（独立于全国联赛）
 
本目录自 2026-11-11 起作为全球 50 套专项的 GitHub 续录位置；**不要把全球赛卷放进根目录的全国高中数学联赛纯试题汇编**，也不改动 `main-questions.tex` 与既有 CI 校验。

## 已严格终审的完整中文赛卷（累计 15/50）
- `certified/NZMO/NZMO2026_R1_9questions.tex`：新西兰 NZMO 2026 第一轮，9 题；CC BY 4.0；此前第111轮严格核验。
- `certified/NZMO/NZMO2026_R2_5questions.tex`：新西兰 NZMO 2026 第二轮，5 题；CC BY 4.0；此前第111轮严格核验。
- `certified/ETEAM/ETEAM2026_V1_9questions.tex`：ETEAM 2026 V1，9 道研究题（85个末级问题）；CC BY-SA 4.0；此前第117轮严格核验。
- `certified/UMO/UMO2026_6questions.tex`：**美国犹他数学奥林匹克 UMO 2026，全6题**；官方2页原卷逐题核验、三组图示核对，双遍XeLaTeX实测生成3页中文PDF并逐页查看；允许署名的非商业教育用途。本轮旧稿晋级认证，非新增翻译。
- `certified/CEMC/Galois2026_4questions.tex`：**加拿大 CEMC Galois 2026 十年级完整4大题（全部13小问）**；官方HTML逐小问核对、精确坐标图可编辑TikZ补绘；双遍XeLaTeX编译生成2页中文PDF并全部视觉查看，CC BY-NC 4.0署名非商业；历史旧稿重新终审晋级。
- `certified/CEMC/Hypatia2026_4questions.tex`：**2026 Hypatia 十一年级4题／12小问**；官方PDF和网页逐题核对，四组圆相切图补绘，双遍XeLaTeX生成3页并全页查验，CC BY-NC 4.0署名非商业。
- `certified/CEMC/Euclid2026_10questions.tex`：**2026 Euclid 10题／25小问**；官方原卷核验、四张精确几何示意和两条原印闭式备注，双遍XeLaTeX生成3页全页检查，CC BY-NC 4.0署名非商业。
- `certified/CEMC/Fryer2026_4questions.tex`：**2026 Fryer 九年级4题／12小问**；官方2页正文核验、3幅点阵与2幅圆柱图全部补绘，双遍XeLaTeX生成3页并全页视觉复查；CC BY-NC 4.0署名非商业。
- `certified/CEMC/Cayley2026_25questions.tex`：**2026 Cayley十年级25题**；全卷原PDF文本及选项核验，精确重构三段半圆、四切圆和三维切割交点，XeLaTeX双遍生成5页，2026-11-11晋级。
- `certified/CEMC/Fermat2026_25questions.tex`：**2026 Fermat十一年级25题**；全卷核验，修正矩形所有8/10长度并补全正方形内等边三角形，XeLaTeX双遍生成4页，2026-11-11晋级。
- `certified/CEMC/CTMC2026_Individual_10questions.tex`：**2026 CTMC 加拿大团体赛个人赛完整10题**；官方全部10题独立逐条核对，第7题正规六边形及GHJ等边三角形精确重绘，双遍XeLaTeX生成2页并逐页检查，许可CC BY-NC 4.0。
- `certified/CEMC/CTMC2026_Team_25questions.tex`：**2026 CTMC 团队赛完整25题**；依据CEMC官方全部题面独立逐题核对，4张图、扇形角度和面积平分图精确修正；两遍XeLaTeX编译3页。
- `certified/CEMC/CTMC2026_Relay_9questions.tex`：**2026 CTMC 接力赛三组9席完整题**；按官方原题与解答校正数轴、直线角度、矩形标签；两遍XeLaTeX编译2页。
- `certified/CEMC/Pascal2026_25questions.tex`：**2026 Pascal 九年级25题**；全部25题原题、20组选项、Q10六幅阴影图数学等价分区、Q17五块拼图及其他解题相关图形对照CEMC官方原卷和无障碍说明；双遍XeLaTeX通过生成5页。署名CC BY-NC 4.0。
- `certified/TFJM2026_V2_8research.tex`：**法国TFJM² 2026官方V2研究题册，全部8道研究大题／65个末级子问题**；12页法文原卷逐页核对、全部9份当前GitHub章节源码双遍XeLaTeX、19页合订本双遍构建并全页渲染查看。CC BY-SA 4.0 同许可证改编；不含解答。使用 `certified/TFJM2026_V2_build.sh` SHA锁定重建。
 
以上十五份均为**已有译稿迁入或重新严格认证，净新增翻译题0**；不得误报为本轮新增三套。此前的部分题稿曾本地双遍编译和逐页检查，**迁入后的三份 GitHub 文件本轮尚未重新 XeLaTeX 编译，不声明其在本仓库已构建通过**。所有原作署名及改编许可均应保留。原题与授权来源见各 TeX 文件及 `qa/`。
 
## 50套项目进度与待核
- `tracking/50sets_strict_baseline_round120.csv` 为 2026-11-10 第120轮 50 个**目标槽位**严格质检表。当前已认证15套，其余35个槽位尚未获得同等级整卷终审；空槽**不等于没有历史题稿**。
- `qa/USAMTS_round120_10questions_source_only.csv` 仅为 2026 年两轮十题官方来源定位与图形条件审计；**没有上传受限制的原卷全文或图**。
- `audits/USAMTS_round120_source_audit_from_library.tex` 从已有 ChatGPT 文件库原始 TeX 稿迁入，是原创来源审计，**不是新翻译的整卷**。
- 早期“51份唯一卷/52套候选表”属于另一套历史候选清单，含未独立审核的完成标记，不能与此处 3/50 严格统计混算。更新时应去重并保留来源证据、版权状态、疑题日志。
 
## 下一步有来源的优先队列
1. TFJM² 2026 V2：**已在第135轮完整题面终审**，未来继续校订版式或研究题解答但不得把同套旧译稿重复计数。
2. FEMSSISA Grade 10、11：各 20 题已有来源质检，仍有原印条件及许可待核；Grade 12 原卷待证。
3. Romania ONM Grade 11、12：已有历史中文 TeX，继续原卷逐页独立核验与公开改编权限检查。
4. 其他赛事：仅在真实 2026 官方原卷、题号、许可均可追踪时入库。USAMTS、BMO、Rennes/Asie、OMM 等不得拿索引冒充全文。
 
## 已从历史文件库接入的 51 卷候选清单
- `tracking/legacy_51_unique_2026-11-04.csv`：2026-11-04 既有 51 卷去重候选表，**历史草稿状态**，不是 51 套严格认证。
- `tracking/legacy_51_southafrica_2026-11-05.csv`：2026-11-05 南非卷补录更新后的 51 行候选总表。两表均从既有文件库内容迁移；不能重复计数、不能以早期“完整”自动抵消第120轮终审缺口。
 
## 第121轮补录与跨库迁移（2026-11-11）
- `working/TFJM2026_V2/`：8 道研究大题、9 份可单独编译的 TeX 源稿、整卷拼版主文件及无需旧轮目录的 `build.sh`；官方 2026-01-08 V2 确认第3题 (0<s<1)，历史65个末级问题的QA见 `qa/TFJM_round119_65_leaves_QA.csv`。
- `working/Romania_ONM_2026/`：11/12年级各4题，旧译稿暂存，公开再版许可和独立原题卷终核待确认。
- `working/FEMSSISA_2026/`：十年级20题旧学习稿，十/十一年级40题原印定位及十二年级20项历史证据；数学疑义待查。
- 源码及风险见 `audits/round121_migration_evidence.md`，轮次工作表见 `tracking/round121_migrated_working_status.csv`。**新终审0、既有可追溯终审3/50**。不把历史草稿重复记为新完成套卷。

最新50套可核查进度：[`tracking/round121_50sets_progress.csv`](../../tracking/history/round121_50sets_progress.csv)；新增槽位路径记录：[`tracking/round121_status_readme.md`](../../tracking/history/round121_status_readme.md)。严格完成数仍为 **3/50**。

## 第122轮：TFJM² 几何与数学条件修正
- 第2题图4：修正两处非精确共线节点及纵向连线的起点坐标，保留24节点/16直棒关系。
- 第5题：按原印保留第1(b)问 \(\alpha\in[0,\pi/2]\)（全题总定义另为左开区间），图6用三角函数构造等步长路线与可行的30°示意锥。
- 新增 `scripts/check_tfjm_round122.py`，新版 TFJM `build.sh` 在 XeLaTeX 前执行源码几何、源区间和50槽位校验；脚本存在不等于已执行构建或PDF逐页终审。
- 质检数据见 `qa/round122_TFJM_targeted_QA.csv` 与 `audits/round122_TFJM_geometry_and_parameter_review.md`。最新表为 `tracking/round122_50sets_progress.csv`；严格认证仍是**3/50**。

## 第123—124轮：ChatGPT 文件库已有题稿集中恢复
- 已从 ChatGPT 已保存文件恢复 **22 份可编辑 LaTeX 文档**至 `working/library-restored/`，覆盖 IMO/EGMO/APMO、BWM、AIME、HMMT、CEMC、CTMC、CMO/CJMO、意大利、俄罗斯、墨西哥、南非等已有译稿与训练选题。存在交叉复用，**不能叠加卷内题号计算净新题数**。
- 每份文件及 Git blob 见 [round124_22_tex_inventory.csv](../../tracking/round124_22_tex_inventory.csv)；历史初始50组对照表见 [round124_original_50_catalog_crosswalk.csv](../../tracking/round124_original_50_catalog_crosswalk.csv)，对应 [质检与计数说明](../../audits/history-recovery-121-124.md#record-round124-library-recovery-coverage)。
- 此前保存在ChatGPT的 `2026全球高中数学竞赛_累计40套376题_仅习题_含待官方复核卷.pdf` 是历史合订稿，**PDF仍在ChatGPT Library，未上传GitHub**。其中部分卷待官方原图和版权复核。第123—124轮是恢复旧译题，新增严格终审仍为0；当前可追溯严格整卷证据总数 **3/50**。
- 历史原始50组、51/52卷候选表与第122轮严格50槽目标表并非同一名单，不可混淆。

## 第125轮：ChatGPT历史 TeX + ZIP 内原稿最大量恢复和实际排版质检
- `working/library-restored/` 由22份增至**47份可编辑TeX**（本轮**净增25份文件**，不是新增25套不重复原题）；源文件Git SHA、字节及去重备注见 [47份文件清单](../../tracking/round125_47_restored_tex_inventory.csv)。
- 找回压缩包中未单独入库的 **CEMC Pascal/Cayley/Fermat 共75题带13个TikZ图**、法国全国卷、USAMO/USAJMO 12题及CTMC/Fryer等源稿；CEMC的19个图形仍标“需视觉复核”。
- 已对**15份LaTeX源稿双遍实测XeLaTeX**，均成功；对3个文件修复长URL排版溢出4处；详见 [实测编译表](../../tracking/round125_15_xelatex_build_qa.csv)。
- 从原ChatGPT ZIP恢复**229条历史逐题/图形质检行**至`qa/library-restored/`，有历史重叠与待核状态；不得视为229道新增题或严格通过。
- 原50组与现有文件路径对照见 [第125轮更新表](../../tracking/round125_original50_crosswalk_refreshed.csv)，具体口径见 [本轮审计](../../audits/history-recovery-build-125-126.md#record-round125-recovery-and-build-qa-summary)。**严格终审仍3/50，新增终审0；PDF编译文件仅临时检测，未同步GitHub。**

## 第126轮：历史47份TeX全量真实双遍编译与19幅图形结构审计
- 已对 `working/library-restored/` 的**全部47份历史TeX文档**进行实际XeLaTeX两遍构建（合计94次通过），本轮新完成32份。详见 [47份编译记录](../../tracking/round126_47_xelatex_build_qa.csv) 与 [第126轮排版修复报告](../../audits/history-recovery-build-125-126.md#record-round126-all47-double-xelatex-and-11-overfull-fixes)。这是编译通过，不是47套竞赛严格认证。
- 四份老题稿的11个原版行溢出已修复并重编，**全47份最终overfull=0**；不修改数学条件。
- CEMC Pascal/Cayley/Fermat 75道题的13幅图与CTMC团队25题/接力9席的6幅图，合计**19幅**均已由标准库脚本验证存在于正确题号下；[结构核验脚本](../../scripts/check_round126_cemc_figures.py) 可独立运行，明细见 [19幅图结构结果](../../qa/round126_19_diagram_locations.csv)。**尚未逐图比对官方原图，不能算数学图形终审。**
- 严格整卷完成数仍为**3/50**，暂存PDF尚未推送仓库；全球专项的工作目录与国内联赛持续任务完全隔离。

## 第127轮：GitHub首页可见47份题稿，新晋级2份完整认证

- [直接打开全部47份旧译稿及15份严格整卷的总目录](../../CATALOG.md)。
- 最新目标表：[round127_50sets_progress.csv](../../tracking/history/round127_50sets_progress.csv) · **严格整卷14/50**。
- UMO：完整6道正式题、官方2页原卷、3组图示、2遍XeLaTeX和3页中文译卷，证据见[完整终审报告](../../audits/history-certification-127-130.md#record-round127-umo2026-independent-final)；署名且仅限非商业教育。
- 47份可编辑资料**不等于47套严格认证**；此前历史恢复进度、图形疑点、版权限制原样保留。

- Galois 2026：官方[2026年4月Galois 4题](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026GaloisContest.html)的13个末级问题全核；[逐小问检查表](../../qa/round127_Galois2026_13parts_source_QA.csv)与[终审报告](../../audits/history-certification-127-130.md#record-round127-galois2026-independent-final)。

## 第128轮：另两份CEMC全卷严格晋级

Hypatia、Euclid 两份旧中文译稿共 **14道大题、37个原卷小问**，本轮独立对照CEMC官方2026年完整题面和原卷PDF，8幅示意图依据数学条件精确构造，所有页面双遍XeLaTeX及全页渲染通过，源文件在GitHub的blob SHA与真实编译稿完全一致。证据见 [37条逐小问QA](../../qa/round128_Hypatia_Euclid_37parts_official_QA.csv) 和 [整卷严格终审报告](../../audits/history-certification-127-130.md#record-round128-hypatia-euclid-independent-final)。**严格整卷现为7/50，历史47份可编辑稿仍在working，不重复算净新翻译。**

- Fryer 2026：新增第8份完整赛卷 [正式TeX](../../certified/CEMC/Fryer2026_4questions.tex)，[12小问QA表](../../qa/round128_Fryer2026_12parts_official_QA.csv)，[完整审计](../../audits/history-certification-127-130.md#record-round128-fryer2026-independent-final)。本轮3份新认证全是旧译稿晋级，净新增翻译0。

## 第129轮：25+25题正式全卷晋级，Pascal另25题暂留工作稿

- [Cayley正式25题源稿](../../certified/CEMC/Cayley2026_25questions.tex) + [Fermat正式25题源稿](../../certified/CEMC/Fermat2026_25questions.tex)，均依据官方2026全部原卷页查证并实际XeLaTeX双遍成功，两者补正了此前数学图形的错误，**严格整卷由8/50→10/50**。
- [Pascal完整25题待核译稿](../../working/CEMC_2026/Pascal2026_25questions_study_draft.tex)已拆分、构建，但Q10阴影、Q17拼图、Q23四瓣花、Q25剪角等关键图形没有严格通过，不得计入certified。
- [75题逐卷逐题来源／图形状态](../../qa/round129_CEMC_75question_original_QA.csv)与[两份新认证及待核问题清单](../../audits/history-certification-127-130.md#record-round129-cemc-pc-f-full-original-review)保存原卷来源和修改数学不变量证据。所有旧稿以前已译，**净新翻译0**；生成的PDF二进制仍未推送GitHub。

## 第130轮：CTMC个人赛10题晋级第11份严格整卷

- [完整10题TeX](../../certified/CEMC/CTMC2026_Individual_10questions.tex) · [10题独立原文QA](../../qa/round130_CTMC_individual_10q.csv) · [官方来源和精确六边形图数学复核](../../audits/history-certification-127-130.md#record-round130-ctmc-individual-independent-final)。
- CTMC团队赛25题和接力9席已于同轮完成官方2026题面全量数学条件质检、原图等价重绘和双遍XeLaTeX构建，并独立晋级 certified；本轮净新增翻译0。

## 第130轮续批：CTMC团队和接力全量34题完成严格核查

- [团队赛25题TeX](../../certified/CEMC/CTMC2026_Team_25questions.tex)、[接力9席TeX](../../certified/CEMC/CTMC2026_Relay_9questions.tex)；[34条逐题独立原文QA](../../qa/round130_CTMC_team_relay_34q.csv)、[精确图形修复审计](../../audits/history-certification-127-130.md#record-round130-ctmc-team-relay-independent-review)。
- 两份各双遍XeLaTeX均通过，合计生成5页PDF并逐页抽检，修复团队题13图面积误差与接力题2A数轴错误。**严格总数13/50，净新翻译0，PDF二进制尚未提交**。

## 第130轮 Pascal 完整25题晋级第14份终审整卷

- 原[25题已翻译工作稿](../../working/CEMC_2026/Pascal2026_25questions_study_draft.tex)数学条件复核后正式保留[完整终审版](../../certified/CEMC/Pascal2026_25questions.tex)，[25条逐题原卷QA](../../qa/round130_Pascal_2026_25q_official_QA.csv)、[原图数学等价性及编译质检报告](../../audits/history-certification-127-130.md#record-round130-pascal-2026-independent-final)可查。
- Q10六图阴影比例与Q17五种凸起/凹口类型依据主办方可访问的图形描述逐图验证，独立TikZ只要求数学等价，不声称原图像素相同。双遍XeLaTeX通过，5页无溢出，**严格整卷14/50、净新翻译0**。

## 第131轮：法国TFJM²65项与南非FEMSSISA40题原卷复核（严格总数仍14/50）

- 官方资料复核与题位风险归档：[105条原始题位核对](../../qa/round131_TFJM65_FEM40_priority.csv)（TFJM²既有65项，南非G10/G11各20题），[来源与数学条件审计](../../audits/history-audits-131-135.md#record-round131-tfjm-fem-source-math-reaudit)。此为旧稿质检，不计新翻译。
- 实际修复南非十年级第16题TikZ：原 `%...` 注释行里的字面 `\n` 吞掉坐标轴绘制；现放到真实新行。通过**独立一页复现样例**的 XeLaTeX 双遍编译、PDF渲染查看，0 overfull；这不是对整份20题PDF的全页终审。
- G11题4原条件可取无界 `n=623+495t`，题12两根仅推出 `a+b+c=20a`；两道原卷印刷歧义均保留，不编造隐含假设。
- 法国原卷Q2 `k≥3,ℓ≥2`（按**PDF图像**，不可按损坏文本层理解为大于号）；Q3 `s∈(0,1)`、Q5两处角度端点差异、Q6图8编号疑义均保持；TFJM原卷**12物理页**全部查看，尚缺当前完整整卷实际重编译及65末级逐题终审，不晋级。
- [可复跑的零依赖数学／来源回归脚本](../../scripts/check_round131_international_source_guards.py)，最新[50套目标表](../../tracking/round131_50sets_progress.csv)：**14/50 严格认证未发生变化，剩余36套**。国际专项文件与国内联赛定时任务隔离。


## 第132轮：南非十年级第16题精确几何修图与法国TFJM自动构建

- [FEMSSISA十年级研究稿](../../working/FEMSSISA_2026/FEMSSISA_G10_study_draft.tex) 的第16题在第131轮恢复坐标轴之后，**本轮进一步修正旧图不满足面积30**的错误。新图原样保留 $D(0,3)$、$C(3,0)$，采用 $A(5,8)$、$B(8,5)$，即 $\vec{DA}\cdot\vec{DC}=0$ 且 $|\det(\vec{DA},\vec{DC})|=30$。这些坐标只是可行几何图，并不向官方题干增加条件；原卷明确说明示意图不必按比例。
- [自动几何回归脚本](../../scripts/check_round132_femssisa_q16_exact_geometry.py) 从**实际TeX源码坐标**直接计算垂直和面积，不接受只在审计文字里声称正确。精确重绘已做**真实XeLaTeX双遍、1页PDF渲染与人工查看**，无Overfull；这一技术复核并不等于FEMSSISA整套20题已终审。
- 新增独立GitHub Actions [TFJM2026 V2整卷PDF编译流程](../../../../.github/workflows/international-tfjm-v2.yml)，按正确的来源次序依次构建前言、Q1–Q7（其中Q7文件含第7、8两道研究题）、附录与主合订本。只在相关工作区变更或手动触发，成功时PDF保存为**14天GitHub Actions构建工件**，不声称刚提交即已编译成功，须以后续Actions结果为准。
- 主仓库原有全国高中数学联赛的构建流程不改动版式，仅附加两项快速国际专项Python数学回归检查。**严格总数仍14/50**，版权未核实的南非与尚待当前完整构建的法国仍不冒充已终审。


## 第133轮：法国TFJM构建回归与罗马尼亚两卷8道原题逐题复核

- **已确认的自动化问题：** GitHub Actions 最近TFJM²整卷流程及国内联赛构建均快速失败，官方API没有执行步骤，日志下载404，**无法确认失败由XeLaTeX还是运行器引起**。[排错与旧轴误报修复](../../audits/history-audits-131-135.md#record-round133-failed-actions-and-guard-fix)已提交。TFJM²流程不再拿南非的旧源码检查作为独立构建的门槛，改用[法国9源码+65子题独立回归](../../scripts/check_round133_tfjm_source_invariants.py)；只有实际成功的 Actions 执行才能证明整卷已重新编译。
- **罗马尼亚ONM 2026 G11/G12：**[全部8题官方原文逐题核验表](../../qa/round133_ONM_G11_G12_8_official_source_QA.csv)与[官方来源、版权及排版审计](../../audits/history-audits-131-135.md#record-round133-onm2026-8-problems-source-and-rights)已补入。本人已核对SSMR完整解答评分PDF中8道题的原题部分及跨页条件。用户ChatGPT保存的**历史版本TeX**真实双遍编译：G11 2页、G12 1页、均零Overfull；这两份历史源的Git blob SHA与**当前GitHub文件不同**，故不能声称本轮已成功编译GitHub原版。新增[8题原文关键条件检查脚本](../../scripts/check_round133_onm_originals.py)。
- SSMR官方[版权声明](https://ssmr.ro/node/463)强调商业使用需要书面授权，但不提供可直接认定中文译稿自由公开传播的许可证。罗马尼亚两卷仍放在研究稿，十二年级第3题“环是否有限”原印疑义未自作补充。法国TFJM²原卷有CC BY-SA 4.0，但整卷GitHub CI依旧未获成功证明。
- [最新版50槽来源与严格认证表](../../tracking/round135_50sets_progress_BWM_audit.csv)保持**14/50严格整卷通过、36套待核**，并分别刷新罗马尼亚第8、第9槽的证据。**没有虚报新翻译题数、新认证数或GitHub整卷成功编译数。**

## 第133轮：TFJM²已存20页PDF归档预检（不能代替新版GitHub源码构建）

- 在 ChatGPT 保存的老文件库找回**20物理页**的 TFJM² V2 历史中文合订PDF并做全页文本、矢量图形对象和低分辨率渲染盘点；所有页面都有文本，前言/研究Q1–Q8/附录均有对应页。[20页逐页预检](../../qa/round133_tfjm_20page_archived_pdf_preflight.csv) · [档案来源与当前版本差异报告](../../audits/history-audits-131-135.md#record-round133-tfjm-20page-archive-preflight)。
- 这份11月10日旧PDF**不是11月11日GitHub最新9份TFJM TeX的构建结果**，图4还有待复核旧版说明；新的TFJM GitHub Actions构建仍失败，没有可用日志。严格认证继续为**14/50**；不把老合订PDF冒充当前严格终审卷。

## 第134轮：八道法国研究题源码数学结构独立回归（仍14/50）

[原题组8项数学证明式回归登记](../../qa/round134_tfjm_8problem_exact_math_example_checks.csv) · [独立源证据与边界](../../audits/history-audits-131-135.md#record-round134-tfjm-source-derived-math-examples) · [从实际TeX重建数学几何的Python测试](../../scripts/check_round134_tfjm_exact_math_examples.py)。本轮精确校核第1题7:2薯片分配、第2题24点16棒且点棒度数正确、第4题项链旋转等价、第5题攀岩路线等长、第6题4幅箭头喷泉表格、第7题真假数字示例、第8题算法两轮行为，另保留第3题灵敏度严格端点。**65条旧题位不是65道新翻译；最新GitHub Actions实际构建与全卷独立终审未完成，严格认证继续14/50。**

## 第134轮：GitHub Actions 运行器未获分配（与LaTeX源码错误区分）

GitHub 2026-11-11 的法国TFJM²和国内联赛两条不同工作流都在约2秒后失败：两份job JSON均给出 `runner_id=0`、运行器名称为空、`steps=[]`。这意味着**没有任何Python或XeLaTeX步骤被执行**，无法凭这两次失败推断源码错误。[GitHub API证据与零付费排障步骤](../../audits/history-audits-131-135.md#record-round134-github-actions-runner-not-assigned)。**法国新版本仍未成功构建，认证仍14/50**。

## 第135轮：TFJM² 2026 V2八道研究大题／65项题面完成最新源码真实双遍构建与严格认证

- [整卷中文认证TeX](../../certified/TFJM2026_V2_8research.tex) · [无需GitHub Actions运行器的SHA锁定完整构建脚本](../../certified/TFJM2026_V2_build.sh) · [65条逐题源码与原卷核验表](../../qa/round135_TFJM2026_V2_65leaf_certification_QA.csv) · [19页实际双遍构建及整卷审计](../../audits/history-audits-131-135.md#record-round135-tfjm2026-v2-sha-locked-19page-strict-certification)。
- 当前GitHub九份子章源TeX及认证主稿均使用真实XeLaTeX连续双遍成功，Q4末页孤立说明改排后总页数**19页**，19页全部渲染观察、没有Overfull警告；源码Git SHA逐项核对。GitHub Actions依旧没有分配runner，因此不能宣称Actions成功。历史47个TeX原稿保留，新翻译0，**题面认证总数从14/50升至15/50**；不包含开放问题的证明或答案。

## 第135轮续批：德国BWM两轮8题来源QA（不计入15套）

[8道原卷德文题面核验](../../qa/round135_BWM_2026_8_official_source_QA.csv) · [来源、数学敏感条件与许可报告](../../audits/history-audits-131-135.md#record-round135-bwm-2026-8-official-source-and-rights) · [复算检查脚本](../../scripts/check_round135_BWM_originals.py)。第一、二轮每轮4题，实际对照主办方官方PDF图像；2026第一轮3月2日及第二轮8月24日截止已过。虽然原题条件与已存中文旧稿一致，**未取得可核证的中文公开再版开放许可**，故仅增加两个完整待核候选槽位26、27，原有严格**15/50**不变，净新翻译0。

## 编辑与构建
各 `.tex` 是独立的 XeLaTeX 文档；使用含 `ctexart`、`Noto CJK`、`amsmath` 与 TikZ 的 TeX 环境，分别运行两遍 `xelatex -no-shell-escape 文件名.tex`，再人工检查 PDF 图形与页边界。不要声称未实际运行的构建通过。
 
## 迁移来源
旧位置为 `jackxiang0329-source/ruoshui-math-problem-archive/2026/` 下 ETEAM/round117、NZMO/round111、USAMTS/round120。保留旧仓库存档不删除；未来全球 50 套专项优先提交**本仓库此目录**，与国内联赛题目及其持续定时任务互不干扰。
