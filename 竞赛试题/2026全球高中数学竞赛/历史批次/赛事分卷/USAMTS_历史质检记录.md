# USAMTS 2026—2027 历史质检记录


## 第120轮

原批次说明固定版本：https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/README.md。以下保留历史内容及验收口径，文件引用按新路径调整。第120轮资料现与 ONM 等赛事同层归档；原始 Git 固定提交链接保持不变。

### 原批次说明

# Round120 — USAMTS Y38 2026–2027 official source / geometry audit

GitHub main checked against Round119 baseline `20a3f1f6c63bce4b6651f1110e1a46820dc457ff`. See 本节版权与勘误 for exact source and rights limitations.

This archive **does not contain the copyrighted official competition original statement**. First-round official PDF has four pages and five questions; second round is a three-page published official PDF with five questions. All seven page images were checked through the official PDF viewing tool. A diagram-free original audit of first-round 4/1/38 semicircles documents why treating them as collinear diameter halves is unsafe. Second-round 1/2/38 official figure has eight rows and 36 circles; audit PDF contains an **original empty scaffold only**, not the printed problem.

Files:
- **GitHub:** 第120轮_GitHub_verified_audit.tex (2-page compact authorial source audit), double XeLaTeX compiled locally; remote blob matches local `git hash-object` exactly. `第120轮_编译.sh` reproduces it.\n- **Chat ZIP:** round120_USAMTS_source_audit.tex and its double-compiled 4-page detailed audit PDF with original 36-node structure sketch, no answers.
- 第120轮_10题逐题质检.csv (10 official main problems, topic summaries only)
- 第120轮_12项末级分问质检.csv (12 explicitly asked leaf parts)
- 第120轮_50套进度.csv (50 rows copied from round119 and updated slots 11/12/13/14, not counted as new)
- 本节版权与勘误: remaining issues, licenses, historic 3 strictly certified paper records
- 第120轮_编译.sh: compile twice with XeLaTeX; Noto CJK fonts required.

**Zero** new translated problems, **zero** new full Chinese papers, **zero** newly strictly certified papers. An index or an original topic summary is never counted as newly translated content. The rounds still need verified rights permission for full Chinese republication. Previous Maths and graduate exam timers were not changed.


### 第120轮版权与勘误

# 第120轮：官方来源／待核事项／版权声明

- **GitHub baseline**：在本轮开始时读取最新 main，`20a3f1f6c63bce4b6651f1110e1a46820dc457ff`。
- **USAMTS 第一轮 PDF**：https://files.usamts.org/Problems_38_1.pdf ，四页。逐页截图核验，原印 1/1/38—5/1/38。第三物理页内的 4/1/38 为半圆图题。
- **USAMTS 第二轮 PDF**：https://files.usamts.org/Problems_38_2.pdf ，三页。逐页截图核验，原印 1/2/38—5/2/38。第二物理页的三角形排列共有 1+2+…+8=36 个圆点。
- **版权**：两题册末页均标注 © 2026 Art of Problem Solving Initiative, Inc.；目前未取得明确允许整卷中文翻译／公开再版的授权。因此只发布本轮独立编写的源资料及数学条件审计，不在公开GitHub提交试题全文或原图。
- **半圆图 4/1/38**：官方物理第3页，题干中三个半径 a、b、r；两小半圆的准确直径连线／端点位置在原印图中构成问题条件。**不能**预设两个小半圆的直径在同一水平底边上，也不能把 Arbelos 示意当作官方原图。本轮不伪称已经精确复刻：图仍待可授权的原始矢量图或定向坐标重建并逐项验收。
- **第一轮第1题**：源图为 5×5 个方格及外围约束，各行列共5两位数、包含有圈位置；没有逐格转录印刷数字前禁止发布“忠实试卷”。
- **第二轮第1题**：官方第一题三角格有8行、36个圆点，三角形中的数字代表周围三数字的最小公倍数；原印数值尚未独立转录。下面示意图只画结构，不复制题目及预填值。
- **原卷规则**：每轮5题、每题5分，第一题的数字解不要求证明唯一；其余题必须完整证明。第一轮截止2026-10-13，第二轮截止2026-11-30（均为官网原卷标示）。
- **法国Rennes／Asie**：2026 APMEP 档案有这两类条目 https://www.apmep.fr/Olympiades-2026 ，但其文本化档案没有稳定可核的直达PDF附件，本轮不将索引记作官方整卷检查。https://www.apmep.fr/Mentions-legales 对非官方文档的转载要求作者许可；未获授权不直接公开全译稿。
- **墨西哥OMM蜘蛛网**：已有 run-48 与 run-57 的历史质检记录，尚未验证“两个/三个x”描述冲突，不重复计算。
- **其他遗留**：南非FEMSSISA G12 Q3/Q6/Q15/Q20及Q2/Q17原印字符、G10 Q17、G11 Q4/Q12、TFJM V2整卷终审。
- **严格计数**：本轮净新增试题0、新形成完整译卷0套、新增整卷终审0套。沿用此前证据可追溯3套；剩余47个50套目标槽位尚无同等认证，不等于没有历史译稿。历史37/43及南非44/60只是未经整体复审基线。
- **排他约束**：未修改或取消其他数学与考研定时自动化。


### 本轮文件索引

- [第120轮_编译.sh](%E7%AC%AC120%E8%BD%AE_%E7%BC%96%E8%AF%91.sh)（原文件 `build.sh`）。
- [第120轮_50套进度.csv](USAMTS_历史审计与校验档案.json)（[归并前原件](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d717952786fc4a5de60c398d9d3b52c4373a7191/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/%E7%AC%AC120%E8%BD%AE_50%E5%A5%97%E8%BF%9B%E5%BA%A6.csv)）（原文件 `round120_50sets_progress.csv`）。
- [第120轮_GitHub_verified_audit.tex](%E7%AC%AC120%E8%BD%AE_GitHub_verified_audit.tex)（原文件 `round120_GitHub_verified_audit.tex`）。
- [第120轮_10题逐题质检.csv](USAMTS_历史审计与校验档案.json)（[归并前原件](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d717952786fc4a5de60c398d9d3b52c4373a7191/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/%E7%AC%AC120%E8%BD%AE_10%E9%A2%98%E9%80%90%E9%A2%98%E8%B4%A8%E6%A3%80.csv)）（原文件 `round120_USAMTS_10_question_QA.csv`）。
- [第120轮_12项末级分问质检.csv](USAMTS_历史审计与校验档案.json)（[归并前原件](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d717952786fc4a5de60c398d9d3b52c4373a7191/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/%E7%AC%AC120%E8%BD%AE_12%E9%A1%B9%E6%9C%AB%E7%BA%A7%E5%88%86%E9%97%AE%E8%B4%A8%E6%A3%80.csv)）（原文件 `round120_USAMTS_12_leaf_QA.csv`）。


## 历史结构化台账合订

本次将3份CSV合入[历史审计与校验档案.json](USAMTS_历史审计与校验档案.json)，保留原文、原路径、原Git blob、字节数及逐行数据，不改变历史质检口径。原件：
- [第120轮_10题逐题质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d717952786fc4a5de60c398d9d3b52c4373a7191/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/%E7%AC%AC120%E8%BD%AE_10%E9%A2%98%E9%80%90%E9%A2%98%E8%B4%A8%E6%A3%80.csv)
- [第120轮_12项末级分问质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d717952786fc4a5de60c398d9d3b52c4373a7191/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/%E7%AC%AC120%E8%BD%AE_12%E9%A1%B9%E6%9C%AB%E7%BA%A7%E5%88%86%E9%97%AE%E8%B4%A8%E6%A3%80.csv)
- [第120轮_50套进度.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d717952786fc4a5de60c398d9d3b52c4373a7191/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/%E7%AC%AC120%E8%BD%AE_50%E5%A5%97%E8%BF%9B%E5%BA%A6.csv)
