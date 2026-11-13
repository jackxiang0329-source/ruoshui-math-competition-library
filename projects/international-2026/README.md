# 2026 全球高中数学竞赛 · 专项题库

本项目**独立于全国高中数学联赛和 CMO**；工作状态按“已认证／待核／历史稿”分开，不能因同一份试卷存在多个版本而重复计数。

## 一页导航

| 类别 | 文件／目录 | 使用说明 |
|---|---|---|
| **严格审核通过的赛卷** | [CATALOG.md](CATALOG.md) · [certified/](certified/) | 当前 **15/50 套**有独立题面及来源审核记录；具体授权条款逐卷确认 |
| 待核学习稿 | [working/](working/) | 包括历史迁移件、部分题卷或待独立审核的文本，不计入认证套数 |
| 结构化质检 | [qa/](qa/) | 数学、图形、来源、版权、分问题号和重印问题 |
| 审计报告 | [audits/](audits/) | 分四册归并旧轮次报告；原报告 Git 历史可追溯 |
| 进度及版本 | [tracking/](tracking/)
- 历史进度快照集中于 [tracking/history/](tracking/history/)。 | **最新记录**：[第135轮补核表](tracking/round135_50sets_progress_BWM_audit.csv)；历次进度不代表当前认证 |
| 审核程序 | [scripts/](scripts/) | 来源一致性、几何构造和独立数学回归脚本 |

## 四册归档报告

- [第121—124轮：资料迁移与恢复](audits/history-recovery-121-124.md)
- [第125—126轮：历史文档恢复与构建](audits/history-recovery-build-125-126.md)
- [第127—130轮：独立赛卷认证](audits/history-certification-127-130.md)
- [第131—135轮：来源、数学、授权复核](audits/history-audits-131-135.md)

## 严格状态约定

- **15/50** 是截至既有审核资料的严格认证套数，不能把 47 份历史 TeX 稿或历史版本当成 47 套已认证卷。
- `certified/` 内每卷保留原作者、许可与来源；`working/` 内资料待复核，不能不经授权直接公开全文。
- 历史原卷的 PDF 构建记录 ≠ 当前 GitHub CI 重跑成功；自动工作流曾出现未分配运行器的失败。
- TFJM² V2 的九个章节及整卷主文件在 `working/TFJM2026_V2/`；对应已核验题面在 `certified/`，**不要重复计数**。

## 操作指引

从仓库根目录执行。

```bash
python3 projects/international-2026/scripts/check_round131_international_source_guards.py
python3 projects/international-2026/scripts/check_round132_femssisa_q16_exact_geometry.py
```

独立赛卷使用 XeLaTeX 双遍编译，并检查数学图形；相关工作流见 `.github/workflows/international-tfjm-v2.yml`。以上命令为运行入口，不是本次 CI 已通过的声明。

[旧 README 全文（只读存档）](docs/history/README-archive-2026-11-12.md)
