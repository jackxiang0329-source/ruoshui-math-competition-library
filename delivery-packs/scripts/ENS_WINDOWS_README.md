# ENS 数学讲义 Windows 一键归档

已修复旧版 `run_ens_archive_windows.ps1` 的 PowerShell 5.1 原生程序标准错误输出导致中断的问题，并增加执行日志、依赖检查、自动安装以及双击启动器。

## 2026-10-24 实际诊断结论

Windows 11 / PowerShell 5.1 的实机报告确认：Git、GitHub CLI、Python、winget 全部存在；GitHub 主页返回 HTTP 200；但 ENS 数学官网根目录和讲义目录均超时。原诊断中 `gh.exe --version` 的 -1 退出码，是 `Select-Object -First 2` 过早关闭 gh 标准输出造成的假象，已修复，不代表 gh 安装损坏。

因此应**首先定位 ENS 网络/DNS/IPv6 问题**。诊断更新版会显示 DNS 解析结果与强制 IPv4 的 HTTPS 检测。归档程序新增 `--ipv4` 选项，Windows 一键程序会优先强制 IPv4。如果强制 IPv4 仍超时，请勿反复重新安装 Git/Python/gh；应检查 ENS 服务是否恢复、网络环境是否能连通，或稍后重试。官网仍在官方课程目录中被引用，当前并无充分依据声称永久关停。

在 ENS 服务无法连通、无法核验 robots.txt 时，归档脚本会明确停止（不抓取/不推送 PDF），并保留日志。

## 运行失败时优先执行诊断（2026-10-24 增补）

先把下面两份文件保存到和原启动器相同的文件夹，再双击 **diagnose_ens_windows.cmd**：

- [diagnose_ens_windows.cmd](diagnose_ens_windows.cmd) — 不安装软件、不读取 GitHub 密钥
- [diagnose_ens_windows.ps1](diagnose_ens_windows.ps1) — 仅检查 Windows 环境与 GitHub/ENS 连通性

窗口会保留并自动在记事本打开报告；日志保存在系统临时目录，文件名为 ENS_Diagnostic_YYYYMMDD_HHMMSS.txt。将报告中缺失命令（MISSING）与访问失败（FAILED）部分发来即可定位问题。**诊断通过之前，不要再次执行下载脚本。**

## 使用方式

**必须把下面两个文件保存到同一个文件夹**（直接点击 GitHub 页面不等于运行脚本）：

- [双击启动器 run_ens_archive_windows.cmd](run_ens_archive_windows.cmd)
- [执行脚本 run_ens_archive_windows.ps1](run_ens_archive_windows.ps1)

在 Windows 资源管理器双击 **run_ens_archive_windows.cmd**，不必以管理员方式启动。CMD 仅给这次运行设置 `-ExecutionPolicy Bypass`，不会修改系统的永久策略。

如没有 Git、GitHub CLI 或 Python 3，脚本优先使用 `winget` 安装，可能弹出系统确认并需要重开窗口。GitHub 账号授权通过 `gh auth login --web` 完成；浏览器已登录并不自动等于本地 GitHub CLI 已授权。脚本不会明文要求或存储 GitHub 私人令牌。

## 实际步骤

1. 检查系统依赖和 GitHub 登录状态；
2. 使用稀疏克隆（sparse checkout）连接私有仓库，减少本地下载；
3. 从 [ENS 官方数学讲义目录](https://www.math.ens.psl.eu/lenseignement/polycopies-de-cours/) 查找可下载的 PDF；
4. 遵循 robots.txt、大小限制，检查 PDF 文件头并生成 index.csv 和 SHA-256；
5. 有新增文件时自动 git commit / git push，推送到 **math-delivery-packs** 私有仓库。

## 故障诊断

失败时窗口不会立即消失，显示 ERROR 与日志文件路径。日志位于 `%TEMP%\ens-ulm-YYYYMMDD-HHMMSS.log`。

- `winget not found`：安装 Windows App Installer 或手动安装 Git / Python / GitHub CLI。
- `GitHub browser sign-in failed`：首次使用 GitHub CLI 需要重新在浏览器完成授权；Windows 浏览器登录状态不能替代 CLI 认证。
- `Clone private repository failed`：检查 GitHub CLI 认证、Git 网络访问或仓库权限。
- `Cannot verify robots.txt`：该机器暂时无法从 ENS 官网核验爬虫规则，并不是 PowerShell 执行政策问题。
- `No Download links found`：官网可访问但页面结构、下载按钮或访问权限可能发生变化，需要检查实际 HTML。
- `git push ... failed`：检查仓库写权限、网络和 GitHub 文件大小限制。

**注意：** GitHub Actions 云端任务此前是“没有任何步骤就失败”，不等于 Windows 本地脚本失败。ENS 讲义并未获得统一公开转载许可；本归档应保持私有用于个人学习。
