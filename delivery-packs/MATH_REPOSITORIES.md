# 三千弱水 · GitHub 仓库总索引

本页只维护现行入口和跨库治理规则。2026-12-16 通过 GitHub 仓库列表与自有仓库列表交叉核对，当前连接可见 12 个未归档自有仓库，默认分支均为 main。下表为公开入口；另有两个私有应用仓库，仅在授权账户内访问。默认分支为 main 不等于仅有 main 分支。

## 现行仓库

| 仓库 | 唯一主要职责 |
| --- | --- |
| [ruoshui-academic-library](https://github.com/jackxiang0329-source/ruoshui-academic-library) | 综合学术文库：数学讲义、译著、物理与工程 |
| [ruoshui-math-competition-library](https://github.com/jackxiang0329-source/ruoshui-math-competition-library) | 数学竞赛、综合题集与交付成品 |
| [ruoshui-gaokao-math-library](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-library) | 高考数学原卷、专题与解析 |
| [ruoshui-postgraduate-math-library](https://github.com/jackxiang0329-source/ruoshui-postgraduate-math-library) | 考研数学原卷、图书与解析 |
| [ruoshui-physics-bank](https://github.com/jackxiang0329-source/ruoshui-physics-bank) | 大学物理题库、教材与译著 |
| [ruoshui-chemistry-bank](https://github.com/jackxiang0329-source/ruoshui-chemistry-bank) | 大学化学原创题库与审校 |
| [ruoshui-national-olympiads-bank](https://github.com/jackxiang0329-source/ruoshui-national-olympiads-bank) | 国际奥赛资料与上游镜像 |
| [ruoshui-website](https://github.com/jackxiang0329-source/ruoshui-website) | 弱水百宝箱网站 |
| [RHMath-Micro](https://github.com/jackxiang0329-source/RHMath-Micro) | 数学专用小模型研发 |
| [ruoshui-math-visualization](https://github.com/jackxiang0329-source/ruoshui-math-visualization) | 数学视觉奇观：数学三维视频工程 |

## 内容导航

- 综合学术文库：[数学讲义](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/lecture-notes) · [数学分析](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis) · [数学译著](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/translations) · [工程](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/engineering)。
- 数学竞赛文库：[高中竞赛](../highschool/) · [大学竞赛](../university/) · [综合题集](../problem-collections/) · [交付成品](./)。
- 高考、考研及物理、化学资料从各自现行仓库首页进入，不再维护重复的跨库书目。

## 去重与架构治理（当前执行口径）

统一文库结构详见[目录与命名规范](../docs/library-layout-standard.md)。按职责维护唯一权威源码，公共依赖优先复用根 vendor 或现有共享模板，避免新建空壳目录、重复书目和批次报告。

- 新建通用目录及稳定项目 ID 遵守文库现行 kebab-case 规范；Python 模块、框架、上游镜像及标准入口保持各自约定。存量改名先检查大小写冲突、路径引用、构建、部署和本地兼容。
- Git blob SHA 相同仅是去重候选；须核对引用、版权、来源、独立编译、历史证据及权限。保留原始题源、独立证明、必要发布产物和版本化依赖。
- 同一成果只保留一个正式维护源；派生文件标明生成方式。历史报告集中在已有账本或固定提交，不重复创建规范文件。
- 在现有 main 上小批次非强制提交，不新增研发分支、不重写历史。删除旧分支前验证独有提交、等价合并、PR、保护规则、外部引用及最新 head；连接不支持的操作如实报告。
- 变更后核对完整树差异、引用、相关测试与实际构建，区分源码提交、测试、编译与发布状态。容量以跟踪字节、唯一 blob、Git 对象及 LFS 分开衡量。

## 旧链接与归档

旧 20/22 库清单、旧项目名、历史分支统计、历次去重记录、命名旧口径及迁移证据均保存在[整理前完整索引（固定提交 53f6f6c）](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/53f6f6c7a565f546bac6e57c27d6ff8b6df5a293/delivery-packs/MATH_REPOSITORIES.md)。历史数据不作为现行仓库或分支数量；旧章节链接可在该快照中查阅。原始文件及 Git 历史未删除。

本轮只更新现行导航，未修改书稿、程序、题库或编译产物；完整构建和分支清理不属于本次索引验收。
