# 目录归并记录

2026 年高中竞赛的五组历史资料归入同一个项目。整组目录移动保留原文件内容。

| 旧路径 | 新路径 |
| --- | --- |
| [`2026/`](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-file-consolidation/2026) | [`竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/`](../%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/) |
| [`runs/`](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-file-consolidation/runs) | [`竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/`](../%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/) |
| [`run40/`](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-file-consolidation/run40) | [`竞赛试题/2026全球高中数学竞赛/历史批次/AIME-II-第40轮/`](../%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/AIME-II-%E7%AC%AC40%E8%BD%AE/) |
| [`supplementary/`](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-file-consolidation/supplementary) | [`竞赛试题/2026全球高中数学竞赛/补充卷/`](../%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/) |
| [`竞赛试题/2026/`](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-file-consolidation/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026) | [`竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/`](../%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A9%E6%9C%9F%E8%B5%9B%E4%BA%8B%E4%B8%8E%E5%8F%B0%E8%B4%A6/) |

## 网络数学 OCR 缓存

- [原 OCR 缓存（3,456 个文件）](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-file-consolidation/%E7%BD%91%E7%BB%9C%E6%95%B0%E5%AD%A6/%E6%95%B0%E5%AD%A6%E7%A4%BE%E4%BA%A4%E5%B9%B3%E5%8F%B0/X%E6%95%B0%E5%AD%A6%E5%B8%96%E5%AD%90%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/X_Images/_xtools/_ocr_cache)保存在归档分支。同名且内容一致的正文有 3,210 份，其余 246 份缓存也可从归档恢复。
- OCR 旧脚本需要缓存时，在仓库根目录先执行 `git fetch origin refs/heads/archive/pre-file-consolidation`，再执行 `git restore --source=FETCH_HEAD --worktree -- '网络数学/数学社交平台/X数学帖子翻译汇总/X_Images/_xtools/_ocr_cache'`。

## 旧项目和生成日志

- [三个 Git 历史包](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-round2-consolidation/_history)保存原独立仓库的提交历史，按原文件名下载。
- [大学物理 24 题样板](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-round2-consolidation/university-physics)与[当时的构建工作流](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/archive/pre-round2-consolidation/.github/workflows/ruoshui-physics.yml)一并归档。现行题库见[大学物理题库](https://github.com/jackxiang0329-source/ruoshui-physics-bank)。
- 网络数学的 `_cache_sync.txt` 与 `_cache_vs_images.txt` 由扫描工具输出，旧结果见[归档分支](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-round2-consolidation/%E7%BD%91%E7%BB%9C%E6%95%B0%E5%AD%A6/%E6%95%B0%E5%AD%A6%E7%A4%BE%E4%BA%A4%E5%B9%B3%E5%8F%B0/X%E6%95%B0%E5%AD%A6%E5%B8%96%E5%AD%90%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/X_Images/_xtools)。

## 2026-12-03：字节级去重与冗余入口归并

本轮以 Git blob SHA 相等为正文副本合并的必要条件；保留常规文本、XML 抽取文本的不同版本，不删除任何独立试题、解析、PDF、图片或正式 LaTeX 工程。原始提交：[整理前快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/23f8f50914b0814df9f3afe13f899b9233b3393c)。

| 移除的原路径 | 保留位置或说明 |
| --- | --- |
| `资格考试/剑桥大学数学系入学考试及解析（Step 2&3）/文本/2018_STEP3_ExaminersReport+Solutions+MarkScheme.xml.txt` | `资格考试/剑桥大学数学系入学考试及解析（Step 2&3）/文本/xml/2018_STEP3_ExaminersReport+Solutions+MarkScheme.txt`（相同 blob：`4a8a43d45ede846a7cce176b3c56c16b74ec4679`） |
| `资格考试/剑桥大学数学系入学考试及解析（Step 2&3）/文本/2019_STEP2_ExaminersReport+Solutions+MarkScheme.xml.txt` | `资格考试/剑桥大学数学系入学考试及解析（Step 2&3）/文本/xml/2019_STEP2_ExaminersReport+Solutions+MarkScheme.txt`（相同 blob：`08cabb57069569d7166b7789fe96adfee775df5e`） |
| `资格考试/剑桥大学数学系入学考试及解析（Step 2&3）/文本/2019_STEP3_ExaminersReport+Solutions+MarkScheme.xml.txt` | `资格考试/剑桥大学数学系入学考试及解析（Step 2&3）/文本/xml/2019_STEP3_ExaminersReport+Solutions+MarkScheme.txt`（相同 blob：`1f6dc859fbf0c0abc70460a0446846259920d0bc`） |
| `pku-thu-calculus/README.md` | 根目录 `README.md` 的北大、清华微积分入口，合并迁移及历史版本说明 | 
| `专题习题/四本习题合集（合并文件）/testimg.tex` | 仅封面图测试，无试题或解析，正式模板、封面和构建脚本不变；可由整理前快照恢复 |

命名规则：STEP XML 抽取底本统一使用 `文本/xml/<原试卷文件名>.txt`，取消根文本目录的 `.xml.txt` 重复命名。历史记录、不同帖子来源编号、空抽取状态和独立工程的同内容模板不直接删除；需验证索引、构建和来源关系后另行处理。
