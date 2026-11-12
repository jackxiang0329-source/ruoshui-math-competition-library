# 脚本入口

## 本地构建

- `bash scripts/build_questions_only.sh`：全国高中数学联赛纯试题册。
- `bash scripts/build.sh`：仅部分年份的解析册。
- `bash cmo/build.sh`：中国数学奥林匹克独立书稿（从 CMO 目录自行编译）。
- 国际赛卷按 [国际项目说明](../international-2026/README.md) 和对应独立 `build.sh` 编译。

## 校验

- `python3 scripts/check_repo_layout.py`：检查重组后的路径、分卷、图形、Markdown 内部链接。
- `python3 scripts/check_questions_only.py`：题面、CSV 索引及来源一致性。
- `python3 scripts/check_question_partitions.py`：六编分期与水印。
- `python3 scripts/check_external_sources.py`：外部题面登记与分卷核验。
- `check_tikz_stage*.py`：各年代 TikZ 回归；其他 `check_tikz_*.py` 为专项数学测试。
- `check_round*.py`：题目及独立几何条件回归；未经来源/数学验证不删除。
- `prepare_questions_publication.py`：正式版的标题和编校注记处理；`check_publication_pdf.py`：PDF 文本检验。

`create_and_push.sh` 现在会用 `git add -A` 正确追踪 `cmo/`、`international-2026/`、`docs/` 和全部入口文件；运行前请审查暂存区。GitHub Actions 曾出现运行器不可用，不能据此推断脚本本身已通过完整 CI。
