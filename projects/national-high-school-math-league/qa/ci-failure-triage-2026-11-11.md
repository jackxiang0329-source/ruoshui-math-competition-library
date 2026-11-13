# 2026-11-11 高联GitHub Actions失败取证（并非最终验收记录）

GitHub仓库：`jackxiang0329-source/ruoshui-highschool-math`，默认分支`main`。
在修复2022 A1补赛加试第13—15题题号错配后，
读取GitHub Actions公开API可确认：

- 本轮代码提交：`6248da56eced7b5fc235ebbad979d05441854c67`。
- 与该提交关联的自动工作流：
  [Questions-only LaTeX QA and PDF 运行43020199242](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43020199242)。
- 查询结果显示工作流`completed`、`conclusion=failure`；
  唯一的`questions_only`作业`id=130521185839`同样显示`failure`。
- 当时的作业步骤接口未返回可辨认的分步步骤（`steps=[]`）；
  作业日志接口返回`404 BlobNotFound`，无法凭现有工具核实
  失败究竟发生在静态验证、来源脚本、国际试题防回归检查、
  XeLaTeX构建，还是作业启动／平台运行器阶段。
  **不得擅自猜测错误原因或声称修复成功。**
- 上一轮提交`71186a88744498aed3e4af94500034bb00085799`
  对应的[运行43018795686](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43018795686)
  也为`completed/failure`，不能将这次失败简单归因于本次题号调整。

当前`.github/workflows/build.yml`中
按顺序执行：

1. `python3 scripts/check_questions_only.py`
2. `python3 scripts/check_external_sources.py`
3. `python3 international-2026/scripts/check_round131_international_source_guards.py`
   及`check_round132_femssisa_q16_exact_geometry.py`
4. XeLaTeX构建`main-questions.tex`及PDF上传。

下一步取证需在GitHub Actions运行页面查看具体“Annotations”
和作业失败提示（包括如有的计费、运行器分配、权限或任务日志错误），
或重新运行并读取作业完整日志，**确认错误源之后才采取修复**。

此次A1题号错配与索引一致性回归检查已推送至`main`，
但尚无GitHub Actions跑通或整册XeLaTeX PDF通过的证据。
所以保持全库最终严格批准**0道**，
来源首核统计**854/911**，不借本次CI调查增加已通过数量。
