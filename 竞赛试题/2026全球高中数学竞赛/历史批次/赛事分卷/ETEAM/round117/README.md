# 第117轮｜ETEAM2026 V1 九题原卷整卷终审

官方原卷（13页）: https://eteam-tournament.org/wp-content/uploads/2026/04/Problem_ETEAM_2026-final-version-1.pdf
原作者：ETEAM 2026 Problem Committee；原作许可 **CC BY-SA 4.0**，本中文题面与可编辑TikZ同许可，不附解答。

本轮基线 main `7737823731473ed465fc78d6c74a5b8e6dd27902`。历史第87轮已录入全部9大题，经过第113–116轮各项质检，现对照官方V1 PDF第1—13页图片复核了共**85项末级问题**。本轮**净新增原题0道、首次译完整卷0套、既有完整译卷新增严格终审通过1套**。NZMO前两轮已具独立认证记录，故50个目标槽位可信累计目前**3/50套**，另外47个仍待同等核验，不等于未录入。

重要修复：Q1 Fig1、Fig3由不匹配原图的同心等半径填充换成原图六个不等半径边界圆与四个内部圆盘的严格相切结构；D'2在上、D'4在下、D'3在左、D'1在右。通过21组相切数值约束，外圆正交且无重叠；新图是**数学关系严格保真**的矢量重建，不是原截图像素复制，坐标只是绘图参数而非官方题设。

文件：`ETEAM2026_all9_Q1_figures_source_verified.tex` 是仓库内九道研究题完整中文TeX，可运行 `bash build.sh` 双次编译；`round117_question_QA.csv` 有85项校核；`round117_50sets_progress.csv` 记录50个槽位；`figure3_geometry_exact.csv`、`figure3_tangency_checks.csv` 提供独立复算数据；`round117_issues_license.md` 记录版权和限制。

**本地可下载交付：**另有8分卷+1整卷可编辑XeLaTeX源码、18页整卷PDF、2页Q1 PDF、双次编译日志和SHA-256校验，已全部两次编译成功并做逐页视觉及文本越界检查（0处）。PDF二进制不在GitHub；本仓库的单文件TeX与本地编译版并非逐字节相同，不能误称远端文件已经本地编译。

其他考研和数学项目的定时任务未修改。
