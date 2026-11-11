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
