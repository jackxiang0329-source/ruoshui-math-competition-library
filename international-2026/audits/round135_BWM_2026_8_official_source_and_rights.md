# 第135轮续批：德国BWM 2026两轮共8题官方PDF独立来源QA

德国主办方[官方试题存档](https://www.mathe-wettbewerbe.de/aufgaben)提供[2026第一轮原卷PDF](https://www.mathe-wettbewerbe.de/fileadmin/Mathe-Wettbewerbe/Bundeswettbewerb_Mathematik/Dokumente/Aufgaben_und_Loesungen_BWM/2026/BWM_Aufgabenblatt_2026_1.pdf)和[2026第二轮原卷PDF](https://www.mathe-wettbewerbe.de/fileadmin/Mathe-Wettbewerbe/Bundeswettbewerb_Mathematik/Dokumente/Aufgaben_und_Loesungen_BWM/2026/26_2_Aufgabenblatt.pdf)。本轮实际查看两份2页官方PDF的正反面，分别按德文原题逐项复核旧中文译稿 `working/library-restored/2026_Germany_BWM_Rounds1_2_8q.tex`（Git blob `dd1a5676f6451dda00676cb3f2ded8cde2d43333`）。第一轮4题、第二轮4题，逐题原卷条件见 `qa/round135_BWM_2026_8_official_source_QA.csv`。

**重要语义校验**：第一轮电话10位号码缺失数字非零，统计小于1至10的总频数被9整除；三元组的整除方向不能反；四面体不必规则且要求二重转轴条件与四个面周长相等的双向证明；黑板游戏使用真因子、起点2、写下严格大于2026的数者输。第二轮第1题是**三进制2026^2026末尾为2026的三进制完整数位**，独立核算 `2026=(2210001)_3`，`2026^2026≡2026(mod3^7)`；第2题和式上限**k**，含j=0，要求当且仅当；第3题所有面积q的闭三角形的共同部分；第4题单射及每个闭矩形整个点集的映射，两结论分别研究。

截止日期分别为2026-03-02和2026-08-24，已在本轮审计时结束；第二轮官方PDF原图带有“Vorläufig bis 24. August 2026”的暂定水印，保留事实，不擅写最终修改过的来源。没有提供参赛者答案。该官网**没有核实到开放授权中文全文改编和公开再版的许可证**；公开可下载不自动等于CC许可。因此只更新既有旧稿的源证据，不重复推送完整受权利约束的题面，不将其晋级certified。机器检查 `scripts/check_round135_BWM_originals.py` 只验证题面关键数字、逻辑与抽样算术，不证明两整套全部解答，也不证明公开转载许可。**严格整卷数保持15/50，净新翻译0。**
