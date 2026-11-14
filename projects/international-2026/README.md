# 2026 全球高中数学竞赛 · 专项题库

本项目**独立于全国高中数学联赛和 CMO**；工作状态按“已认证／待核／历史稿”分开，不能因同一份试卷存在多个版本而重复计数。

## 导航

| 资料 | 入口 |
|---|---|
| 合订卷 | [按国家和区域查阅](working/collections/README.md) |
| 赛卷 | [认证目录](#contest-catalog) · [认证稿](certified/) · [待核稿](working/) |
| G20 国家 | [2026 年 19 国、六批收集与翻译目录](working/g20-2026/README.md) |
| 补充赛卷 | [全球补充赛卷（481 份、2,795 个题位）](working/additional-2026/README.md) · [本批逐卷质检](qa/batches-2026-11-14.md#batch-2026-11-14-houston-precalculus-statistics-geometry) · [上一批逐卷质检](qa/batches-2026-11-14.md#batch-2026-11-14-houston-algebra-calculation) |
| 质检 | [质检总入口](qa/README.md) · [来源、勘误与授权](qa/source-and-rights.md) |
| 进度与归档 | [当前 50 套](tracking/progress.csv) · [历轮快照](#tracking) · [历史资料](archive/README.md) |
| 工具 | [编译与校验说明](#操作指引) · [校验脚本](scripts/) |

## 操作指引

从仓库根目录执行。

```bash
python3 projects/international-2026/scripts/check_round131_international_source_guards.py
python3 projects/international-2026/scripts/check_round132_femssisa_q16_exact_geometry.py
```

独立赛卷使用 XeLaTeX 双遍编译，并检查数学图形；相关工作流见 `.github/workflows/international-tfjm-v2.yml`。以上命令为运行入口，不是本次 CI 已通过的声明。

### 合订卷编译

补充赛卷与 G20 工作稿统一收在[合订卷目录](working/collections/README.md)。每个合订 TeX 内用分隔行保存完整单卷源码，包括原有导言区。用脚本提取单卷，或双遍编译各卷后合成带书签的 PDF。各卷沿用自己的字体、题号、几何图和版式。

~~~bash
python3 projects/international-2026/scripts/contest_collections.py list
python3 projects/international-2026/scripts/contest_collections.py extract RU-OMMO-FINAL-V1-2026 build/contest
python3 projects/international-2026/scripts/contest_collections.py build russia build/contest
~~~

单卷提取只需 Python 3.10 或更新版本。合订 PDF 还需 pypdf、XeLaTeX、原卷使用的 TeX 宏包和 Noto CJK 字体。新增赛卷先在临时目录完成独立 TeX 和双遍质检，再用 `add 单卷.tex 合订卷名 additional-2026` 写入合订卷并刷新目录。G20 主目录用 `g20-2026`。题位累计仍按原卷计数。

[旧 README 全文（只读存档）](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/tracking/history/work-log.md)

<a id="contest-catalog"></a>

## 赛卷总目录

> **严格终审通过：15/50套**。**GitHub已有47份历史可编辑LaTeX文档**（部分重复、未认证或仅局部题）。**47份均有双遍XeLaTeX成功记录**。47是历史文件数，不等于47份不同的严格认证赛卷。

## 15份严格终审整卷

1. [NZMO 2026 第一轮（9题）](certified/NZMO2026_R1_9questions.tex)
2. [NZMO 2026 第二轮（5题）](certified/NZMO2026_R2_5questions.tex)
3. [ETEAM 2026 V1（9道研究大题）](certified/ETEAM2026_V1_9questions.tex)
4. **[UMO 美国犹他数学奥林匹克2026（6题）](certified/UMO2026_6questions.tex)** · [主办方原卷](https://utahmath.org/doc/2026UtahMathOlympiad.pdf) · [独立质检](qa/reports.md#record-round127-umo2026-independent-final)
5. **[CEMC Galois 2026 十年级（4道大题、13小问）](certified/CEMC/Galois2026_4questions.tex)** · [官方原题](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026GaloisContest.html) · [13小问终审](qa/reports.md#record-round127-galois2026-independent-final)

6. **[CEMC Hypatia 2026（4题／12小问）](certified/CEMC/Hypatia2026_4questions.tex)** · [官方题面](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026HypatiaContest.html) · [整卷核验](qa/reports.md#record-round128-hypatia-euclid-independent-final)
7. **[CEMC Euclid 2026（10题／25小问）](certified/CEMC/Euclid2026_10questions.tex)** · [官方题面](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026EuclidContest.html) · [整卷核验](qa/reports.md#record-round128-hypatia-euclid-independent-final)

8. **[CEMC Fryer 2026（4题／12小问）](certified/CEMC/Fryer2026_4questions.tex)** · [官方题面](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026FryerContest.html) · [全部12小问核验](qa/reports.md#record-round128-fryer2026-independent-final)

9. **[CEMC Cayley 2026（十年级，25题）](certified/CEMC/Cayley2026_25questions.tex)** · [官方原卷](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Cayley%28E%29FINAL.pdf) · [逐卷图形／来源核验](qa/reports.md#record-round129-cemc-pc-f-full-original-review)
10. **[CEMC Fermat 2026（十一年级，25题）](certified/CEMC/Fermat2026_25questions.tex)** · [官方原卷](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026Fermat%28E%29FINAL.pdf) · [逐卷图形／来源核验](qa/reports.md#record-round129-cemc-pc-f-full-original-review)

11. **[CEMC CTMC 2026个人赛（10题）](certified/CEMC/CTMC2026_Individual_10questions.tex)** · [CEMC官方题面](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html) · [全部10题终审](qa/reports.md#record-round130-ctmc-individual-independent-final)

12. **[CEMC CTMC 2026团队赛（25题）](certified/CEMC/CTMC2026_Team_25questions.tex)** · [官方题面](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html) · [数学图形质检](qa/reports.md#record-round130-ctmc-team-relay-independent-review)
13. **[CEMC CTMC 2026接力赛（3组9席）](certified/CEMC/CTMC2026_Relay_9questions.tex)** · [官方题面](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026CTMCProblems.html) · [34题逐题审核](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round130_CTMC_team_relay_34q.csv)

14. **[CEMC Pascal 2026（九年级，25题）](certified/CEMC/Pascal2026_25questions.tex)** · [官方2026题面](https://cemc.uwaterloo.ca/sites/default/files/documents/2026/2026PascalContest.html) · [25题独立原图数学核验](qa/reports.md#record-round130-pascal-2026-independent-final)

15. **[法国TFJM² 2026官方V2八道研究题／65个末级题面](certified/TFJM2026_V2_8research.tex)** · [官方12页原卷](https://tfjm.org/wp-content/uploads/2026/01/index.pdf) · [独立SHA锁定构建脚本](certified/TFJM2026_V2_build.sh) · [65条逐问题面认证](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round135_TFJM2026_V2_65leaf_certification_QA.csv) · [19页真实XeLaTeX构建审计](qa/reports.md#record-round135-tfjm2026-v2-sha-locked-19page-strict-certification)。

## Pascal 历史工作稿（供版本溯源，不另计一套）

- [Pascal 25 题认证稿](certified/CEMC/Pascal2026_25questions.tex)含已核验的 Q10 图形分区和 Q17 凸起凹口。[早期译稿](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/archive/pre-round2-consolidation/projects/international-2026/working/Pascal2026_25questions_study_draft.tex)可供版本对照。

## GitHub构建阻塞说明（2026-11-11）

[法国整卷与国内联赛作业均未分配运行器的API证据](qa/reports.md#record-round134-github-actions-runner-not-assigned)：最新两次失败的job `runner_id=0`、`steps=[]`。**这不是已执行过Python或XeLaTeX却未通过的日志**；GitHub账户用量、许可或平台问题需要在运行页面核查。历史20页PDF不等于当前源码成功构建。



## 当前重点待核的国际整卷（不计入15份认证）

| 国别 / 赛事 | 已有可编辑中文资料 | 主要待核事项 |
|---|---|---|
| 法国 TFJM² 2026 V2 | [现已晋级正式认证稿](certified/TFJM2026_V2_8research.tex) | 第135轮已完成12页原卷／65项题面和九份最新源码加19页整卷的实际双遍构建；GitHub Actions仍失败但已由独立环境取得真实构建结果；**本行仅用于与历史待审稿对照，不再作为待核候选重复计数** |
| 南非 FEMSSISA 10年级 | [完整20题中文稿](working/FEMSSISA_G10_study_draft.tex) | 第16题按真实面积30和直角重绘，第17题保留原印异常，译文再版许可未明确 |
| 南非 FEMSSISA 11年级 | [完整20题中文稿](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/working/library-restored/2026_FEMSSISA_G11_20q_draft.tex) | 第4题原条件允许无界n，第12题二次式首项未固定；版权许可待查 |
| 罗马尼亚 ONM 2026 十一年级 | [完整4题中文学习稿](working/ONM2026_G11_study_draft.tex) | 评分细则中原题已核，独立原题册及译稿公开授权待查 |
| 罗马尼亚 ONM 2026 十二年级 | [完整4题中文学习稿](working/ONM2026_G12_study_draft.tex) | 源题跨页复杂条件与译文出版授权待查 |

[第131轮105个历史题位核验](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round131_TFJM65_FEM40_priority.csv) · [数学疑点审计](qa/reports.md#record-round131-tfjm-fem-source-math-reaudit) · [第132轮南非精确矩形验算脚本](scripts/check_round132_femssisa_q16_exact_geometry.py) · [最新50套严格目标进度（14/50）](tracking/progress-history.csv)。题位核验数**不等于**新翻译题目数或严格终审整卷数。

## 罗马尼亚官方8题复核（未晋级）
- [十一年级4题中文工作稿](working/ONM2026_G11_study_draft.tex)、[十二年级4题中文工作稿](working/ONM2026_G12_study_draft.tex)已经逐题比对SSMR官方2026年6页／7页原始评分文档内完整题干，[8题质检表](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round133_ONM_G11_G12_8_official_source_QA.csv)、[核验与版权报告](qa/reports.md#record-round133-onm2026-8-problems-source-and-rights)可查。历史ChatGPT源码生成的3页PDF技术测试不等于本仓库当前SHA构建通过；SSMR版权明确商业使用需书面同意，非商业译稿公开许可未明，故**不增加严格认证数**。

## 德国 BWM 2026第一、二轮（8题原文已核，许可仍待核）
- [已有两卷8题中文研究稿](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/working/library-restored/2026_Germany_BWM_Rounds1_2_8q.tex) · [2026官方原卷](https://www.mathe-wettbewerbe.de/aufgaben) · [8题原文QA](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round135_BWM_2026_8_official_source_QA.csv) · [版权风险报告](qa/reports.md#record-round135-bwm-2026-8-official-source-and-rights)。未确认自由公开改编许可，**不能纳入15份认证整卷**。

## 历史工作稿

47 份历史 TeX、旧快照和逐题证据见[归档索引](archive/README.md)。

## 质量与构建

- [最新50套严格终审进度（15/50）](tracking/progress.csv)
- [47份已归档历史源稿与SHA](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/tracking/round125_47_restored_tex_inventory.csv)
- [47份两遍XeLaTeX实测记录](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/tracking/historical-build-checks.csv)
- [CEMC 19幅图位置核验](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round126_19_diagram_locations.csv)
- [UMO 6题原卷逐题质检](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/qa/round127_UMO2026_6question_official_QA.csv)

原50组来源表与2026年严格质检目标50槽表**名单不同**，不可混算。历史题面也不代表已获公开再版许可；UMO需保留署名、仅限非商业教育用途。

<a id="tracking"></a>

## 进度与历史快照

- [当前进度](tracking/progress.csv) 记录 50 个赛卷席位，截至第 135 轮有 15 套通过严格审核。
- [历轮进度表](tracking/progress-history.csv) 用 `snapshot` 字段区分 13 个快照。TFJM 来源校验分别使用第 122、131 轮的数据。
- [历史候选与来源档案](archive/README.md) · [历史构建核验](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/tracking/historical-build-checks.csv) · [旧目录对照表](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/d6ede6e33df6d5041e5906fb3a567562a592eeb0/projects/international-2026/tracking/historical-catalog-crosswalk.csv)。
- TFJM² V2 的九个章节及工作稿主文件在 [工作目录](working/TFJM2026_V2/)，对应的认证版入口在 [认证目录](#contest-catalog)。
