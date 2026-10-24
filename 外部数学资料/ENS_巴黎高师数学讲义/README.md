# ENS Ulm（巴黎高等师范学院）数学课程讲义归档

> 归档状态：采集脚本与 GitHub Actions 工作流已提交；2026-10-24 首次 Actions 作业、失败作业重试及 Ubuntu 22.04 备用运行器测试均在启动阶段失败，**尚无成功下载并推送的 PDF 记录**。以本目录的 PDF 实际文件和 index.csv 为准。

## 来源与边界

- ENS 数学系官方讲义目录：https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/
- 收集范围仅限该目录列出的公开下载链接，不包含作业与练习目录或需要身份验证的资源。
- ENS 原网页并未在该讲义列表统一声明全部作品可再分发。文件版权仍归作者/权利人所有；请将归档留在**私有仓库**用于个人学习，不得据此认为存在公开镜像或商业传播授权。
- 尊重 robots.txt、限速、文件大小、跨站重定向检查；不能抓取时如实记录，绝不绕过访问限制。

## 实际文件

- pdf/：下载并验证 %PDF- 文件头的 PDF，采用原文件标题与链接 SHA-256 前 12 位命名。
- index.csv：完整文件名、ENS 下载 URL、SHA-256、字节数和下载/跳过状态。
- 未下载的 PDF 不得计入已完成数。

## 执行方式

GitHub：Actions → Archive ENS Ulm math lecture PDFs → Run workflow。现已三次核验：首次运行 40080358394、同任务重试，以及切换 ubuntu-22.04 后运行 40081356943，全部在执行步骤前失败，暂无实际的 PDF 下载。此现象更符合 GitHub Actions 账户/计费/运行器调度限制；不代表 ENS 服务器已经关闭。请在个人 Settings → Billing and licensing 中检查 Actions 配额、预算与付款状态，并在本仓库 Settings → Actions → General 检查策略。运行页：https://github.com/jackxiang0329-source/math-delivery-packs/actions/runs/40081356943

Windows（当 GitHub-hosted runner 不可用时）：使用仓库 scripts/run_ens_archive_windows.ps1；安装 Git、GitHub CLI 和 Python 3，并在 PowerShell 中执行此脚本。脚本会借助 gh auth 进行授权，从 ENS 直接下载 PDF，然后提交并推送到此私有仓库，不会硬编码访问令牌。

## 质量控制

- 不根据网页列出的讲义数量声称下载已完成；实际以 CSV 与文件为准。
- PDF 必须符合基本文件头检查，记录 SHA-256 与字节数。
- 拒绝非 PDF、无授权跳转、单文件大于 90 MiB、累计超过 1 GiB 或被 robots 禁止的地址。
- 幂等：已有 PDF 不重复下载；同名讲义用源链接指纹区分。

最后更新：2026-10-24
