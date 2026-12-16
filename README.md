# 三千弱水 · 数学竞赛资源库

[统一目录与命名规范](docs/library-layout-standard.md)

本仓库为合并后的正式研发入口。各项目保留独立源码、书目、质量记录和构建入口；迁入不代表数学终审或实际编译通过。

## 内容导航

### 按学习阶段

- [高中数学竞赛](highschool/README.md)
- [大学生数学竞赛](university/README.md)

### 按资源用途

- [综合数学题库](problem-collections/README.md)
- [数学交付成品](delivery-packs/README.md)

## 维护与审计

[容量报告](maintenance/capacity-report.md) · [迁移审计](docs/migration-audit/) · [研发指令](AGENTS.md)

## 统一研发与容量规范

- 优先维护本库现有项目，不重新创建已迁移的旧仓库或重复录入资料。
- 保留题源、原始附件、版权信息、历史审校记录和原 Git 历史；仅经核验后处置可再生产物。
- 800 MiB 为软上限（838,860,800 字节）；600 MiB 提示，700 MiB 预警，800 MiB 专项治理。分别审计当前跟踪文件总大小、去重后的 Git blob、Git 对象存储和 LFS；不将 GitHub size 等同于工作树大小。
- 发布 PDF、ZIP 前核验重复内容；不可无备份删除唯一原件，不擅自重写历史。
- 原项目的嵌套 GitHub Actions 工作流不会自动成为根工作流，需分别恢复和验收。
- [迁移审计记录](docs/migration-audit/)保留原始路径及提交信息，不作为旧仓库仍可访问的承诺。

## 综合仓库导航

- [综合学术文库](https://github.com/jackxiang0329-source/ruoshui-academic-library)
- [高考数学资料库](https://github.com/jackxiang0329-source/ruoshui-gaokao-math-library) · [考研数学资料库](https://github.com/jackxiang0329-source/ruoshui-postgraduate-math-library)

> 本轮重整不改变原始书稿或二进制内容；容量报告及链接修复以工作流实际结果为准。

## 公共排版依赖

[根 vendor/](vendor/) 是固定版本 ElegantBook 与弱水排版模板的唯一维护源。原子项目 `vendor/` 路径均使用 Git 相对符号链接兼容，不再复制模板；新项目直接引用根依赖。

- `delivery-packs/vendor` → `../vendor`
- `highschool/vendor` → `../vendor`
- `problem-collections/vendor` → `../vendor`
- `university/vendor` → `../vendor`

整理前提交：`1dd5ec09ad33f186d5233867290734d4ffac7e66`，原始模板树 SHA：`557139327cc98b973e112876c287f4d6736c8013`。Linux/macOS 正常检出；Windows 需启用支持符号链接的 Git 检出（开发者模式及 `core.symlinks=true`），否则请直接使用根 `vendor/`。单独下载子目录时需同时获取根依赖。未完成复编前不视为出版验收。

与根 ElegantBook 4.7 类文件 SHA 完全相同的 28 份项目内 `elegantbook.cls` 已改用相对 Git 符号链接，原编译路径不变；不同定制版本、版权和原始资料不变。独立分发须解引用并包含实际类文件，Windows 需启用支持符号链接的 Git 检出。整理前固定提交 `a5d51a3d47d9a54cb172886551234a3dca6f1b2d`；尚待各项目实际复编。

### 公共书籍图像资源

根目录 `vendor/shared-book-assets/` 集中保存两组经 Git Blob SHA 核验完全相同的公共封面与蓝色标志（logo-blue.png：28 份；cover.jpg：24 份）。原项目路径使用相对符号链接；不同图像和原始资料不变。独立打包须解引用，Windows 需支持 Git 符号链接。整理前固定提交 `b6f6e18e28815417a90934bf9c138e19b23aa33a`，尚未实际复编或独立分发验收。

### 公共 TikZ 排版宏

根 [`vendor/shared-book-assets/base.tex`](vendor/shared-book-assets/base.tex) 集中维护 6 份 Git Blob 完全一致的 `base.tex`（原 SHA：`f60510011786910e3647ccbe68b8f239aba55915`）；原项目入口均为相对 Git 符号链接。题目、书稿、PDF 与历史记录不变。整理前固定提交 `26557dd22518e4a4b84f7901000db1521e57e0d2`。Windows 检出和独立打包须遵循上文符号链接要求；各项目实际复编仍待验收。

### 公共插图与品牌资源

在 `vendor/shared-book-assets/` 集中维护完全一致的 `founder.png`（5 份）、`scatter.jpg`（5 份）和 `ruoshui-wechat.jpg`（原名“三千弱水杂谈公众号.jpg”，5 份）。原路径保留相对 Git 符号链接；不替换其他插图，不修改题目、正文、PDF 或历史记录。整理前固定提交 `77895f2661924c3da46293a92bdb6f641462e5a5`。各资源保持原 Git Blob SHA，Windows 检出与独立打包遵循上文要求，实际复编待验收。

### BeautyBook V10.0 共享模板

两处法国大学生数学竞赛项目的 `beautybook.cls` 与完整 `stys/` 树经 SHA 核验完全一致，集中至 [`vendor/beautybook/10.0/`](vendor/beautybook/10.0/)。原类文件和样式目录保留相对 Git 符号链接；两处正文、参考文献、PDF 与原始历史均不变。类文件原 Blob `07a93c65b715da289e1e8f470813eebabdfebe2b`，样式树 `8f0b77e99d09c1582f414151c2dd89c107f72910`，整理前固定提交 `3e04e34c2e5c1f93a3a950d29764b7521f042967`。Windows 须启用 Git 符号链接支持，独立打包须解引用整个样式目录，实际复编尚待验收。

### 定制类文件与俄系竞赛封面

按完整 Git Blob SHA 合并两组定制 ElegantBook 类文件（8 份、6 份）及 2 份俄系竞赛封面。权威文件位于 `vendor/shared-book-assets/`；类文件以原 SHA 前八位区分，绝不将不同版本混为一份。原编译入口使用相对 Git 符号链接，内容 SHA 不变。整理前固定提交 `0851fe81c4c2836954dd420513d60ddc3d3beee7`。历史题源、版权和 PDF 不变；Windows 检出、独立打包及实际复编要求同上。

| 原路径 | 唯一资源 |
|---|---|
| `problem-collections/专题习题/俄罗斯数学竞赛习题合集/cover.jpg` | `vendor/shared-book-assets/russian-competition-cover.jpg` |
| `problem-collections/竞赛试题/大学竞赛/莫斯科大学数学竞赛/cover.jpg` | `vendor/shared-book-assets/russian-competition-cover.jpg` |
| `problem-collections/杂志试题/数学通报1953-1955/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `problem-collections/竞赛试题/大学竞赛/匈牙利大学生数学竞赛/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `problem-collections/竞赛试题/大学竞赛/美国普特南大学生数学竞赛/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `problem-collections/竞赛试题/高中竞赛/高中数学联赛几何/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `problem-collections/网络数学/X数学帖子翻译汇总/mathbook/生成/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `problem-collections/资格考试/大学入学考试/剑桥大学STEP数学入学考试/生成/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `university/competitions/海外/Putnam-普特南数学竞赛/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `university/competitions/海外/Schweitzer-匈牙利大学生数学竞赛/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-3c711616.cls` |
| `delivery-packs/经典拓展文章合集/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |
| `problem-collections/专题习题/个人习题整理/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |
| `problem-collections/杂志试题/100道西班牙皇家数学杂志征解题解析/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |
| `problem-collections/杂志试题/RMM征解习题解答/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |
| `problem-collections/研究与文献/拉玛努金早期文章选译/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |
| `problem-collections/资格考试/大学入学考试/法国X-ENS数学入学考试/elegantbook.cls` | `vendor/shared-book-assets/elegantbook-802a08bc.cls` |

### 赛事封面与书目共享（2026-12-16）

同一赛事跨分类入口的封面及参考文献按原 Git Blob SHA 核验后集中维护；原编译路径保留相对符号链接，独立分发须解引用。不得把不同赛事的书目混作一份。

| 共享资源 | 原 SHA | 兼容入口 |
|---|---|---|
| [cmc-2026-cover.tex](vendor/shared-book-assets/cmc-2026-cover.tex) | `c75b7b0b1d4b081646f8f0dfd552a3e7190277fb` | [综合题库](problem-collections/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC18%E5%B1%8A-2026-%E5%88%9D%E8%B5%9B/cover.tex)、[大学竞赛](university/competitions/%E5%9B%BD%E5%86%85/CMC-%E5%85%A8%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/2026-%E7%AC%AC18%E5%B1%8A-%E5%88%9D%E8%B5%9B/cover.tex) |
| [france-smf-junior.bib](vendor/shared-book-assets/france-smf-junior.bib) | `8a4c881c89cf5cbda23c0d9e43907bae3ffa4834` | [综合题库](problem-collections/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E6%B3%95%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/ref.bib)、[大学竞赛](university/competitions/%E6%B5%B7%E5%A4%96/France-%E6%B3%95%E5%9B%BD%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/ref.bib) |
| [vietnam-vmo.bib](vendor/shared-book-assets/vietnam-vmo.bib) | `4102d7e62e6a0540d574dccb7ddec79b40bee63a` | [综合题库](problem-collections/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%B6%8A%E5%8D%97%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/reference.bib)、[大学竞赛](university/competitions/%E6%B5%B7%E5%A4%96/Vietnam-%E8%B6%8A%E5%8D%97%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/reference.bib) |

整理前提交 `e0c35965f7eb1bb68d7eb3c4ce1f69a66adbb341`。六个入口对应的文件内容完全保持一致，原题、解答、PDF、版权及历史审校不变，整书复编待验收。另发现 `problem-collections/竞赛试题/大学竞赛/韩国大学生数学竞赛/reference.bib` 内容为越南 VMO 来源，保留原文件供来源核实，不与越南共享书目建立链接。此为待核书目异常，不是已完成的学术勘误。
