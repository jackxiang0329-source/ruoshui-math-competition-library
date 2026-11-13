# 2026-11-14 俄罗斯 OMMO 决赛逐卷质检

俄罗斯联合高校数学奥林匹克 2026 年 2 月 1 日线下决赛，11 年级赛事。主办方发布四个不同版本，均保留原编号 1–10。

- [主办方赛事页](https://olympiads.mccme.ru/ommo/26/index.html)
- [官方四页题面](https://olympiads.mccme.ru/ommo/26/ommo2026-var.pdf)，SHA-256：d6b481a84755fbbca7340ec2fe9100f2ad8841349835f722ca5273318b4631fa
- [官方 24 页题解](https://olympiads.mccme.ru/ommo/26/ommo2026-sol.pdf)，SHA-256：17311f1e80e792a6cfc1b517bfa991f36d19b8b3f568756944a5720379e3a58d
- [官方复核评分标准](https://olympiads.mccme.ru/ommo/26/ommo2026-crit-fin.pdf)

## 逐卷核验

| 中文 TeX | 原卷 PDF 页 | 官方题解 PDF 页 | 题位 | 中文解答 | 双遍 XeLaTeX / 校样 |
|---|---:|---:|---:|---|---|
| [V1](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/89113013bf1f766285964e82a4a6549b97c05ab8/projects/international-2026/working/additional-2026/RU-OMMO-FINAL-V1-2026.tex) | 1 | 1–6 | 10 | 1、3、5、9、10 | 通过 / 2 页 |
| [V2](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/89113013bf1f766285964e82a4a6549b97c05ab8/projects/international-2026/working/additional-2026/RU-OMMO-FINAL-V2-2026.tex) | 2 | 7–12 | 10 | 1、3、5、9、10 | 通过 / 2 页 |
| [V3](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/89113013bf1f766285964e82a4a6549b97c05ab8/projects/international-2026/working/additional-2026/RU-OMMO-FINAL-V3-2026.tex) | 3 | 13–18 | 10 | 1、3、5、9、10 | 通过 / 2 页 |
| [V4](https://github.com/jackxiang0329-source/ruoshui-highschool-math/blob/89113013bf1f766285964e82a4a6549b97c05ab8/projects/international-2026/working/additional-2026/RU-OMMO-FINAL-V4-2026.tex) | 4 | 19–24 | 10 | 1、3、5、9、10 | 通过 / 2 页 |

| 原题号 | 对照四页原卷检查点 | 跨版本关系 |
|---|---|---|
| 1 | 立方根与内层平方根覆盖范围，V4 两个分数均在外层根号内 | 同一立方差方法，参数有变 |
| 2 | 每队三人、三门题；逐条核对六人陈述中“只”“恰好”和否定范围 | 同一逻辑结构，人物及命题不同 |
| 3 | 反向/同向间隔分别为 3/6、4/12、8/24、6/12 分钟；均问弗拉基米尔的一圈时间及所有可能值 | 同一相对速度模型 |
| 4 | 斜边、高、交点及等周条件；各版分别保留角度、长度、距离、面积等给定量和所求量 | 同一几何构型，已知与所求不同 |
| 5 | 取整左侧的分子和分母；V1 为平方、V2 为平方根、V3 为立方、V4 为立方根 | 同一取整方法，代换与参数不同 |
| 6 | 四个数正且两两不同；四版的 $Y$ 分别不等于余切、余弦、正切、正弦 | 识别问题的四种条件 |
| 7 | 四版首式相同；前两版圆心为 $(0,1)$，后两版为 $(1,0)$；奇数版求奇数解、偶数版求最多解 | 共用首式，圆心或目标不同 |
| 8 | 底面直角、边长、柱高、起点在线段上的比例、速度和终点下标逐版核对 | 同一表面最短路模型，尺寸和端点不同 |
| 9 | V1/V2 取最大，V3/V4 取最小；逐版核系数 | 四题经函数缩放或变号化成同一方程 |
| 10 | 分母为 $k^2+k$，末项下标 $q-1$；右端分母依次为 43、41、47、53 | 同一裂项求和，质数参数不同 |

原卷为解答题，无选择项、独立标号小问或题面配图。第 4、8 题原题面以文字给出构型，官方题解中的辅助图随题解链接查阅。V3、V4 第 4 题角度等式在原卷换行两端各有一个等号，中文稿合写并记录。第 6 题按页图保留 $Y\ne$，该写法给出第四个数的限制条件。

对照项目总目录、补充目录、G20 目录、俄罗斯历史合订稿和相关赛卷。基线文件树中未见 OMMO 决赛同卷，莫斯科数学奥赛 MMO、全俄奥赛 VSOS、高等经济大学“最高水平”奥赛及沙雷金赛均为不同赛事。**本批净新增 4 份独立版本、40 个题位、20 道中文选题解答，旧稿拆分 0 份。** 四个版本相同题号具有上述变式关系，40 为题位计数。补充目录累计 296 份独立 TeX、1,479 个题位。

本地使用 XeTeX（TeX Live 2025/dev）、ctex 和 Noto CJK 字体，逐卷两遍运行 XeLaTeX，第二遍未见编译错误、缺字、版心溢出或警告。检查生成的全部 8 页校样，每卷第 1 页为完整题面，第 2 页为选题解答。源码 SHA-256：

- V1：e08abebd362e60a062154a81584975d53d686bb500c05f93e5bb8457ed6520e6
- V2：e29e6b73b483685c4ca2bbeed9eb488a1691ce28f4e40f27d13a04797be0baf2
- V3：eb6a5dcb9211387747d501f354446a3979f8f71bf9d298a9e3c6e45fb5f05804
- V4：6001422b276018c8643a1a9d4e7293c2fb4bfe220b7e0f98d0ce6b02b4e91d70
