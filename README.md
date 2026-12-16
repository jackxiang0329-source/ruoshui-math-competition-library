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

[根 vendor/](vendor/) 是公共排版模板及资源的维护入口；原项目路径按需保留相对 Git 符号链接。不同定制版本、原始题源、版权与历史记录保持独立。

[共享资源路径、版本 SHA、迁移记录及验收要求](docs/library-layout-standard.md#公共排版依赖)统一维护在现有目录规范中。Windows 检出须支持 Git 符号链接，独立分发须解引用；静态去重不等于整书复编通过。

<a name="公共书籍图像资源"></a>
<a name="公共-tikz-排版宏"></a>
<a name="公共插图与品牌资源"></a>
<a name="beautybook-v100-共享模板"></a>
<a name="定制类文件与俄系竞赛封面"></a>
<a name="赛事封面与书目共享2026-12-16"></a>
