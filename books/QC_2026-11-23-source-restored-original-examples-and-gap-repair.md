# 双书原书扫描恢复：57道新原例及5道旧缺口补录 · 严格质检记录

日期：2026-11-23。全部推送至 jackxiang0329-source/ruoshui-college-math-competition 的 main 分支；未生成本地交付PDF。

## 1. 原书身份与统计

本轮两份原PDF已上传，实际物理页分别为367（陈仲）与389（蔡燧林），文件SHA-256分别为：

- 陈仲：760f0054f4b32e5b3ce3f2b92ea8a07d6454e9fba3afbd28c8b841c4c2014dfb
- 蔡燧林：9479c61f0814fa683e39e541b6399b7fb07a880bc9e53586806b74492a55eecc

两指纹与历史进度表中原扫描指纹一致。本轮直接阅读扫描页面，而非仅按既有录入生成补证。

| 真实指标 | 陈仲2024 | 蔡燧林第2版 | 合计 |
|---|---:|---:|---:|
| 本轮新增不同原书例题 | 32 | 25 | **57** |
| 累计原书例题 | 260 | 208 | **468** |
| 累计原书练习 | 73 | 147 | 220 |
| **累计真实原书题号** | **333** | **355** | **688** |
| 以往原题的独立补充证明 | 39 | 41 | 80 |
| 本轮新增且链接到主文件的章节 | 5 | 8 | 13 |

**新增的57道原书题号不包含历史80份补证，也不包含以往220道章末练习。**

## 2. 陈仲：32道原书例题

专题四4.1—4.31新录31道，物理PDF页178—195，各题都与原扫描对应，独立LaTeX详解，分四个章节：
- chapters/62-topic4-multivariable-examples-4-01-to-4-08.tex：4.1—4.8，共8题
- chapters/63-topic4-multivariable-examples-4-09-to-4-16.tex：4.9—4.16，共8题
- chapters/64-topic4-multivariable-examples-4-17-to-4-25.tex：4.17—4.25，共9题
- chapters/65-topic4-multivariable-examples-4-26-to-4-31.tex：4.26—4.31，共6题

另从物理PDF页156、印刷页146**完整找回旧缺口例3.93**（圆形房屋拴山羊吃草），新文件
chapters/66-topic3-original-example-3-93-geometry-backfill.tex。
半圆面积为π³/2，墙外上、下对称的两个渐开线区域面积各为π³/18，因此总面积
**11π³/18 平方米**，与原书结果一致。
采用 Green 公式及渐开线参数 x=3cosθ−(π−3θ)sinθ、
y=3sinθ+(π−3θ)cosθ 来直接证明，而不依赖旧缺失配图。
本题已按正确顺序放在3.92与3.94之间；原例题索引同样在此处插入3.93。

## 3. 蔡燧林：25道原书例题

第五章5.1例1—18、5.2例1—3新录21道（物理PDF页182—193、195—196）：
- chapters/56-chapter5-vector-geometry-examples-01-to-05.tex：5.1例1—5，共5题
- chapters/57-chapter5-vector-geometry-examples-06-to-10.tex：5.1例6—10，共5题
- chapters/58-chapter5-vector-geometry-examples-11-to-17.tex：5.1例11—17，共7题
- chapters/59-chapter5-vector-geometry-example-18.tex：5.1例18，共1题
- chapters/60-chapter5-surfaces-examples-01-to-03.tex：5.2例1—3，共3题

原书物理页194主要是理论说明，故不虚报成新例题来源页。

另补回4道原例旧缺口：
- chapters/61-chapter2-qualitative-original-example-03-backfill.tex：第二章2.2例3，物理PDF页57—58；由原方程证明f''(0)=1/2、全区间f''>0与唯一极小值。
- chapters/62-chapter4-transforms-original-examples-16-17-backfill.tex：第四章4.2例16、17，物理PDF页165—167。
- chapters/63-chapter4-properties-original-example-06-backfill.tex：第四章4.3例6，物理PDF页174—175。

### 保留原书题面并严格指出三处原书数学缺陷

1. **第四章4.2例16**：源题要求f在整个实轴可导且有反函数，原书填空形式为f(x)=e^x+(1−e^x)/x（x=0延拓为0）。但导数在x=−5为负、在x=0为正；连续且全实轴可逆的实函数必须严格单调。因此不存在符合所有源题条件的全局f。形式答案只有在适当局部区间可逆。
2. **第四章4.2例17**：源书形式解在u=y/x>1上成立，而原题要求对全体x>0,y>0有连续一阶导数。原一阶ODE在u=1处强制f(1)=0，作一阶极限展开后，方程左侧为o(u−1)、右侧为−2(u−1)+O((u−1)²)，矛盾。故不存在满足整个正象限条件的C1全局解。
3. **第四章4.3例6**：源题称Riccati方程y'=4y²cos²x+2y sin²x−1有唯一2π周期解，实际存在y≡1/2，且z=1/(y−1/2)满足的周期系数线性ODE拥有一条严格负的2π周期解，进而得到另一个不同的周期解。经变换后周期边值初值唯一，故恰好两条周期解，不是原书所称唯一。

上述三处均不擅自改写作者原题；在LaTeX正文同时保留印刷口径、局部有效结果与清楚的质检反例／条件。

## 4. 编校核对与质量边界

- 本轮13个新原题章节均由相应主文件 main.tex 在源书章节顺序引用，例题头与解析头逐项配齐。
- 既有 PROGRESS.json 保留早期题号及原书指纹，原书新增57道的类别索引、物理PDF页与累计数按真实值更新。
- scripts/check_math_book_sources.py 的新断言检查原PDF指纹、57个新原例标记、两个教材新增章节引用、正确累计688原书题号以及部分数学残差、几何计算。
- **未成功确认GitHub Actions运行了任何实际步骤，也未确认XeLaTeX已成功编译**。前次任务失败时runner未分配、steps为空，不能误判为数学或TeX内容被编译判错。
- 已重读的源页不等于“完成全书每页的全部文字、所有题目、插图、索引和排版终审”；进度字段 fully_transcribed_source_pages 仍为空。
- 其余原书未录例题与后续章节仍可继续按现已恢复的原PDF录入。

**本轮真实交付：57道新原书例题及独立LaTeX解析（含5道历史缺口），已直接推送GitHub main；未编造扫描页或宣称整书已完工。**
