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

## 2026-12-03：赛事历史审计文档合订

将单文件历史批次按赛事合订，所有原文逐字保留，保留原路径、原轮次和原提交链接。合订文件不代表新的终审认证；原正文、TeX、CSV、PDF及正式构建入口不变。

| 原文件 | 合订位置 |
| --- | --- |
| [TFJM/round92/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round92/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` |
| [TFJM/round93/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round93/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` |
| [TFJM/round94/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round94/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` |
| [TFJM/round95/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round95/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` |
| [TFJM/round96/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round96/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` |
| [TFJM/round100/source_audit_2026-11-09.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round100/source_audit_2026-11-09.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` |
| [TFJM/round101/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round101/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` |
| [FEMSSISA/Grade_11/round86_qc_2026-11-09.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_11/round86_qc_2026-11-09.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md` |
| [FEMSSISA/Grade_10/round104/source_verified_Q19.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round104/source_verified_Q19.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md` |
| [FEMSSISA/Grade_10/round106/source_verified_Q19_patch.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round106/source_verified_Q19_patch.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md` |
| [FEMSSISA/Grade_10/round107/Q16_diagram_geometry_audit.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round107/Q16_diagram_geometry_audit.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md` |
| [FEMSSISA/round108_crosscheck_2026-11-10.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f14d5d0af75217a6fa3032c105b45271af708676/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/round108_crosscheck_2026-11-10.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md` |

## 2026-12-03：博士资格考试年份层级精简

哈佛与伯克利的历年试题、原版试卷和参考题解文件名已包含年份场次，取消重复的 `YYYY年/` 层级；迁移前 [完整快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/272b155ac9945869b7a49860fb40b5ffa84cef3d)。共215份正文，原 blob SHA 不变，原稿来源行号与待核标记不变。目录内索引链接同步重写，保留相同的行号锚点。OCR 原稿中的图片引用原样保留，不代表已修复原图缺失。映射规则：`院校/类别/YYYY年/YYYY年场次材料.md` → `院校/类别/YYYY年场次材料.md`。不合并不同场次，也不将原版试卷与题解混同。

## 2026-12-03：日期批次纯审计资料合订（11月6日、7日）

仅归并不含TeX、PDF等独立试卷源码的11个历史批次；原Markdown全文保留，结构化台账的blob SHA与文件模式不变。保留日期、原轮次、原文件链接及历史完成口径。旧快照：[整理前版本](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/010e17cc93800ba1f3a73dd28e81b7e6867d198d)。

| 原路径 | 现路径 |
| --- | --- |
| [2026-11-06/run-33/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-33/compile-audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第33轮_编译审计.json` |
| [2026-11-06/run-33/omm-level4-qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-33/omm-level4-qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第33轮_OMM-Nivel4逐题质检.csv` |
| [2026-11-06/run-33/summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-33/summary.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/历史质检记录.md` |
| [2026-11-06/run-34/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-34/compile-audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第34轮_编译审计.json` |
| [2026-11-06/run-34/remaining-issues.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-34/remaining-issues.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第34轮_遗留疑题.csv` |
| [2026-11-06/run-34/south-africa-grade-summary.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-34/south-africa-grade-summary.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第34轮_南非各年级摘要.csv` |
| [2026-11-06/run-34/south-africa-qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-34/south-africa-qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第34轮_南非逐题质检.csv` |
| [2026-11-06/run-34/summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-34/summary.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/历史质检记录.md` |
| [2026-11-06/run-35/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-35/compile-audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第35轮_编译审计.json` |
| [2026-11-06/run-35/south-africa-qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-35/south-africa-qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第35轮_南非逐题质检.csv` |
| [2026-11-06/run-35/summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-35/summary.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/历史质检记录.md` |
| [2026-11-06/run-36/candidate-register.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-36/candidate-register.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第36轮_候选卷登记.csv` |
| [2026-11-06/run-36/comc-12-question-qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-36/comc-12-question-qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第36轮_COMC-12题质检.csv` |
| [2026-11-06/run-36/comc-c2-figure-qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-36/comc-c2-figure-qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第36轮_COMC-C2图形质检.csv` |
| [2026-11-06/run-36/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-36/compile-audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第36轮_编译审计.json` |
| [2026-11-06/run-36/summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-36/summary.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/历史质检记录.md` |
| [2026-11-06/run-37/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-37/compile-audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第37轮_编译审计.json` |
| [2026-11-06/run-37/remaining-issues.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-37/remaining-issues.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第37轮_遗留疑题.csv` |
| [2026-11-06/run-37/source-anomalies-released.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-37/source-anomalies-released.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第37轮_原卷异常放行记录.csv` |
| [2026-11-06/run-37/south-africa-qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-37/south-africa-qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/第37轮_南非逐题质检.csv` |
| [2026-11-06/run-37/summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06/run-37/summary.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06/历史质检记录.md` |
| [2026-11-07/run-38/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-38/compile-audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第38轮_编译审计.json` |
| [2026-11-07/run-38/italy-female-21-progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-38/italy-female-21-progress.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第38轮_意大利女子赛21题进度.csv` |
| [2026-11-07/run-38/plan43-pending.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-38/plan43-pending.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第38轮_原43套计划待核.csv` |
| [2026-11-07/run-38/south-africa-6-issues.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-38/south-africa-6-issues.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第38轮_南非6项疑题.csv` |
| [2026-11-07/run-38/summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-38/summary.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-39/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-39/compile-audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第39轮_编译审计.json` |
| [2026-11-07/run-39/omm-q15-correction.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-39/omm-q15-correction.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-39/south-africa-correction.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-39/south-africa-correction.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-39/summary.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-39/summary.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第39轮_工作摘要.json` |
| [2026-11-07/run-47-italian-finale/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47-italian-finale/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-47-italian-finale/意大利女子数学团体赛2026_21题逐题状态.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47-italian-finale/%E6%84%8F%E5%A4%A7%E5%88%A9%E5%A5%B3%E5%AD%90%E6%95%B0%E5%AD%A6%E5%9B%A2%E4%BD%93%E8%B5%9B2026_21%E9%A2%98%E9%80%90%E9%A2%98%E7%8A%B6%E6%80%81.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第47轮_意大利女子赛_意大利女子数学团体赛2026_21题逐题状态.csv` |
| [2026-11-07/run-47-italian-finale/第47轮_全球计划摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47-italian-finale/%E7%AC%AC47%E8%BD%AE_%E5%85%A8%E7%90%83%E8%AE%A1%E5%88%92%E6%91%98%E8%A6%81.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第47轮_全球计划摘要.csv` |
| [2026-11-07/run-47-italian-finale/第47轮_版权与编译审计摘要.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47-italian-finale/%E7%AC%AC47%E8%BD%AE_%E7%89%88%E6%9D%83%E4%B8%8E%E7%BC%96%E8%AF%91%E5%AE%A1%E8%AE%A1%E6%91%98%E8%A6%81.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-48-omm-q15-graph-final-audit/OMM_Nivel4_Q15_graph_qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-48-omm-q15-graph-final-audit/OMM_Nivel4_Q15_graph_qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第48轮_OMM-Nivel4-Q15图形质检.csv` |
| [2026-11-07/run-48-omm-q15-graph-final-audit/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-48-omm-q15-graph-final-audit/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-48-omm-q15-graph-final-audit/SouthAfrica_FEMSSISA_2026_status_correction.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-48-omm-q15-graph-final-audit/SouthAfrica_FEMSSISA_2026_status_correction.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第48轮_南非FEMSSISA状态更正.csv` |
| [2026-11-07/run-48-omm-q15-graph-final-audit/audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-48-omm-q15-graph-final-audit/audit.json) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第48轮_审计记录.json` |
| [2026-11-07/run-48-omm-q15-graph-final-audit/global_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-48-omm-q15-graph-final-audit/global_progress.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第48轮_全球进度.csv` |
| [2026-11-07/run-49-south-africa-consolidation/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-49-south-africa-consolidation/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-49-south-africa-consolidation/global-progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-49-south-africa-consolidation/global-progress.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第49轮_全球进度.csv` |
| [2026-11-07/run-49-south-africa-consolidation/south-africa-6-issues.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-49-south-africa-consolidation/south-africa-6-issues.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第49轮_南非6项疑题.csv` |
| [2026-11-07/run-51-obm-nivel3-audit/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-51-obm-nivel3-audit/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |
| [2026-11-07/run-51-obm-nivel3-audit/progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-51-obm-nivel3-audit/progress.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第51轮_进度.csv` |
| [2026-11-07/run-51-obm-nivel3-audit/qc.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-51-obm-nivel3-audit/qc.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第51轮_逐题质检.csv` |
| [2026-11-07/run-51-obm-nivel3-audit/source-rights.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/010e17cc93800ba1f3a73dd28e81b7e6867d198d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-51-obm-nivel3-audit/source-rights.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` |

## 2026-12-03：11月8日历史审计批次归并

将第61—78轮的19个纯审计子目录归并到日期目录；36份Markdown原文合订为1份，42份CSV、JSON及历史校验清单原始字节不变。第66轮两组记录使用独立语义前缀，避免覆盖。所有原路径、原文链接、现行结构化台账链接见[历史质检记录](../%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/%E5%8E%86%E5%8F%B2%E8%B4%A8%E6%A3%80%E8%AE%B0%E5%BD%95.md)。原校验清单保留历史交付文件名，不直接作为当前目录的校验命令。试卷源码与独立工程未移动。整理前[完整快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/6c6d2b91f40d7fbd5f759bcccd1f32ab957727fb)。

## 2026-12-03：网络数学 OCR 按账号合订

首批 `sonukg4india2` 的78份 Markdown OCR 正文合订为 `文本/sonukg4india2.json`，以原始文件名为键，保留每条 `git_blob` 和完整 UTF-8 文本，逐条重算原 Git blob SHA 一致。原账号目录取消；索引编号、来源链接、TeX 和 PDF 不变。`生成/ocr_text.py` 提供共享读取入口，`make_content.py` 和 `filter_cn.py` 兼容散件及合订格式，散件优先。历史原件见[合订前快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/96ff16d52b835ff3e5ca353d2d2c8b8d700e5c58/%E7%BD%91%E7%BB%9C%E6%95%B0%E5%AD%A6/%E6%95%B0%E5%AD%A6%E7%A4%BE%E4%BA%A4%E5%B9%B3%E5%8F%B0/X%E6%95%B0%E5%AD%A6%E5%B8%96%E5%AD%90%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/mathbook/%E6%96%87%E6%9C%AC/sonukg4india2)。本轮仅做文本存储与读取适配，不重新评价 OCR 数学正确性。

## 2026-12-03：SeriesIntegral OCR 正文继续合订

沿用现行 `ocr_text.py` 读取协议，将 `文本/SeriesIntegral/` 下94份 Markdown 合订为 `文本/SeriesIntegral.json`。保留原文件名、完整正文与 Git blob SHA；逐条重算 SHA-1 及 UTF-8 字节数，94/94 一致。来源编号、索引、TeX、PDF 及其他账号文件不动；内容相同但来源不同的记录亦各自保留。原目录撤销，净减少93个文件、1个目录；本次不评价 OCR 数学正确性，不声明已重新编译。原路径可由[合订前快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/481fe1c1e2241cc38246b95466edfb3a93aab6e2/%E7%BD%91%E7%BB%9C%E6%95%B0%E5%AD%A6/%E6%95%B0%E5%AD%A6%E7%A4%BE%E4%BA%A4%E5%B9%B3%E5%8F%B0/X%E6%95%B0%E5%AD%A6%E5%B8%96%E5%AD%90%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/mathbook/%E6%96%87%E6%9C%AC/SeriesIntegral)回溯。

## 2026-12-03：第11、31、32轮早期审计归并

三个仅含元数据的目录取消；8份Markdown合订为1份，8份CSV按原blob迁移，文件名统一为 `第NN轮_事项.csv`。旧记录的版权说明及各轮次统计口径均保留；仅调整标题层级和现行相对链接。未更改任何TeX/PDF或试题正文，未重新编译。总目录入口已更新。

| 历史原路径 | 现行路径 |
|---|---|
| [PurpleComet_2026_第11轮/30题逐题核验.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/PurpleComet_2026_%E7%AC%AC11%E8%BD%AE/30%E9%A2%98%E9%80%90%E9%A2%98%E6%A0%B8%E9%AA%8C.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第11轮_PurpleComet_30题逐题核验.csv` |
| [PurpleComet_2026_第11轮/43套台账口径纠偏说明.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/PurpleComet_2026_%E7%AC%AC11%E8%BD%AE/43%E5%A5%97%E5%8F%B0%E8%B4%A6%E5%8F%A3%E5%BE%84%E7%BA%A0%E5%81%8F%E8%AF%B4%E6%98%8E.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第11轮` |
| [PurpleComet_2026_第11轮/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/PurpleComet_2026_%E7%AC%AC11%E8%BD%AE/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第11轮` |
| [PurpleComet_2026_第11轮/来源与版权记录.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/PurpleComet_2026_%E7%AC%AC11%E8%BD%AE/%E6%9D%A5%E6%BA%90%E4%B8%8E%E7%89%88%E6%9D%83%E8%AE%B0%E5%BD%95.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第11轮` |
| [第31轮_COMC2026新增与南非答案键复核/COMC2026_12题质检摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC31%E8%BD%AE_COMC2026%E6%96%B0%E5%A2%9E%E4%B8%8E%E5%8D%97%E9%9D%9E%E7%AD%94%E6%A1%88%E9%94%AE%E5%A4%8D%E6%A0%B8/COMC2026_12%E9%A2%98%E8%B4%A8%E6%A3%80%E6%91%98%E8%A6%81.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第31轮_COMC2026_12题质检摘要.csv` |
| [第31轮_COMC2026新增与南非答案键复核/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC31%E8%BD%AE_COMC2026%E6%96%B0%E5%A2%9E%E4%B8%8E%E5%8D%97%E9%9D%9E%E7%AD%94%E6%A1%88%E9%94%AE%E5%A4%8D%E6%A0%B8/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第31轮` |
| [第31轮_COMC2026新增与南非答案键复核/全球高中竞赛候选卷登记_第31轮.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC31%E8%BD%AE_COMC2026%E6%96%B0%E5%A2%9E%E4%B8%8E%E5%8D%97%E9%9D%9E%E7%AD%94%E6%A1%88%E9%94%AE%E5%A4%8D%E6%A0%B8/%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E5%80%99%E9%80%89%E5%8D%B7%E7%99%BB%E8%AE%B0_%E7%AC%AC31%E8%BD%AE.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第31轮_全球高中竞赛候选卷登记.csv` |
| [第31轮_COMC2026新增与南非答案键复核/南非2026_第31轮_9项未决原卷问题摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC31%E8%BD%AE_COMC2026%E6%96%B0%E5%A2%9E%E4%B8%8E%E5%8D%97%E9%9D%9E%E7%AD%94%E6%A1%88%E9%94%AE%E5%A4%8D%E6%A0%B8/%E5%8D%97%E9%9D%9E2026_%E7%AC%AC31%E8%BD%AE_9%E9%A1%B9%E6%9C%AA%E5%86%B3%E5%8E%9F%E5%8D%B7%E9%97%AE%E9%A2%98%E6%91%98%E8%A6%81.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第31轮_南非2026_9项未决原卷问题摘要.csv` |
| [第31轮_COMC2026新增与南非答案键复核/南非FEMSSISA2026_60题_第31轮逐题状态.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC31%E8%BD%AE_COMC2026%E6%96%B0%E5%A2%9E%E4%B8%8E%E5%8D%97%E9%9D%9E%E7%AD%94%E6%A1%88%E9%94%AE%E5%A4%8D%E6%A0%B8/%E5%8D%97%E9%9D%9EFEMSSISA2026_60%E9%A2%98_%E7%AC%AC31%E8%BD%AE%E9%80%90%E9%A2%98%E7%8A%B6%E6%80%81.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第31轮_南非FEMSSISA2026_60题逐题状态.csv` |
| [第31轮_COMC2026新增与南非答案键复核/第31轮_进度摘要.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC31%E8%BD%AE_COMC2026%E6%96%B0%E5%A2%9E%E4%B8%8E%E5%8D%97%E9%9D%9E%E7%AD%94%E6%A1%88%E9%94%AE%E5%A4%8D%E6%A0%B8/%E7%AC%AC31%E8%BD%AE_%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第31轮` |
| [第32轮_CLMC2026新增/CAND-11_候选卷登记增量.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC32%E8%BD%AE_CLMC2026%E6%96%B0%E5%A2%9E/CAND-11_%E5%80%99%E9%80%89%E5%8D%B7%E7%99%BB%E8%AE%B0%E5%A2%9E%E9%87%8F.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第32轮_CAND-11_候选卷登记增量.csv` |
| [第32轮_CLMC2026新增/CLMC2026_15题逐题翻译与严格质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC32%E8%BD%AE_CLMC2026%E6%96%B0%E5%A2%9E/CLMC2026_15%E9%A2%98%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E4%B8%A5%E6%A0%BC%E8%B4%A8%E6%A3%80.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第32轮_CLMC2026_15题逐题翻译与严格质检.csv` |
| [第32轮_CLMC2026新增/CLMC2026_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC32%E8%BD%AE_CLMC2026%E6%96%B0%E5%A2%9E/CLMC2026_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第32轮` |
| [第32轮_CLMC2026新增/COMC2026_C2_第32轮官方原图复核记录.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC32%E8%BD%AE_CLMC2026%E6%96%B0%E5%A2%9E/COMC2026_C2_%E7%AC%AC32%E8%BD%AE%E5%AE%98%E6%96%B9%E5%8E%9F%E5%9B%BE%E5%A4%8D%E6%A0%B8%E8%AE%B0%E5%BD%95.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第32轮` |
| [第32轮_CLMC2026新增/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC32%E8%BD%AE_CLMC2026%E6%96%B0%E5%A2%9E/README.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md#第32轮` |
| [第32轮_CLMC2026新增/第32轮_全球进度与CLMC新增.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/fb799e786a0ad857693998625cd446490f6695d3/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%AC%AC32%E8%BD%AE_CLMC2026%E6%96%B0%E5%A2%9E/%E7%AC%AC32%E8%BD%AE_%E5%85%A8%E7%90%83%E8%BF%9B%E5%BA%A6%E4%B8%8ECLMC%E6%96%B0%E5%A2%9E.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第32轮_全球进度与CLMC新增.csv` |


## 2026-12-03：FEMSSISA、TFJM、AIME II 与罗马尼亚 ONM 历史批次精简

FEMSSISA 第102、103、105轮的6份Markdown原文并入现有赛事历史质检记录，6份CSV保留原blob；TFJM第98、99轮的3份Markdown原文并入现有赛事历史质检记录，4份CSV保留原blob；AIME II 第40轮1份原文并入早期赛事与台账既有合订记录，2份CSV原blob迁移；Romania/ONM/round90三份记录原blob迁移至Romania，取消两层冗余目录。保留所有来源、历史判断、版权与工作稿链接；更新总目录入口。共取消8个子目录，净减少10个文件，不修改TeX/PDF/数学正文，不重新编译。

历史原件见[整理前固定快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/e85bf0e293a5daec9c6c399a5196b110239a18fe)；每份合订原文及CSV的原路径见现行合订文件。

| 原目录或文件 | 现行位置 |
|---|---|
| [历史批次/赛事分卷/FEMSSISA/Grade_10/round102](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round102) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`及第102轮CSV |
| [历史批次/赛事分卷/FEMSSISA/Grade_10/round103](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round103) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`及第103轮CSV |
| [历史批次/赛事分卷/FEMSSISA/Grade_10/round105](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round105) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`及第105轮CSV |
| [历史批次/赛事分卷/TFJM/round98](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round98) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md`及第98轮CSV |
| [历史批次/赛事分卷/TFJM/round99](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round99) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md`及第99轮CSV |
| [aime-ii-progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/AIME-II-%E7%AC%AC40%E8%BD%AE/aime-ii-progress.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第40轮_AIME-II逐题进度.csv` |
| [plan43-pending.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/AIME-II-%E7%AC%AC40%E8%BD%AE/plan43-pending.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第40轮_43套计划待核.csv` |
| [AIME-II 第40轮 summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/AIME-II-%E7%AC%AC40%E8%BD%AE/summary.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md` |
| [eight_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/Romania/ONM/round90/eight_question_QA.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/Romania/第90轮_ONM_八题逐题质检.csv` |
| [progress_50sets.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/Romania/ONM/round90/progress_50sets.csv) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/Romania/第90轮_ONM_50套进度.csv` |
| [issues_and_copyright.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e85bf0e293a5daec9c6c399a5196b110239a18fe/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/Romania/ONM/round90/issues_and_copyright.md) | `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/Romania/第90轮_ONM_质检与版权记录.md` |


## 2026-12-03：伯克利、哈佛博士资格考试配套资料归并

伯克利8份指南和讲义合订为1份，哈佛4份指南合订为1份、6份命题草稿及待核资料合订为1份。共18份原文合订为3份，净减少15个文件、6个目录。各资料块保留原文件全字节、原类别、固定快照和SHA，场次待核不升级认证；README入口、18条精确来源行号、既有进度记录同步更新。原有图片引用保留，未重新下载图片或编译。历年试题、原版试卷、参考题解及哈佛专题样题本轮不动。

[整理前快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/0c77e8006bd01960a57cd01a459b62ced12e01e5)


## 2026-12-03：FEMSSISA 第89轮与 CEMC 第42轮资料归并

第89轮 README 原文并入 FEMSSISA 既有历史质检记录，三份 TeX/CSV 原 blob 移入赛事目录并统一采用第89轮前缀，取消 Grade_10/round89 两层目录。第42轮来源版权日志原文并入该轮既有 README。两份独立 Markdown 净减少，数学正文、逐题 CSV 和历史版权结论不变；本轮未重新编译。

[整理前固定快照](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/f15ae67c69693f237ac88218a053549fd9cb65a8)。

- [20_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f15ae67c69693f237ac88218a053549fd9cb65a8/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round89/20_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第89轮_Grade10逐题质检.csv`
- [FEMSSISA_2026_G10_all20_chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f15ae67c69693f237ac88218a053549fd9cb65a8/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round89/FEMSSISA_2026_G10_all20_chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第89轮_FEMSSISA2026_Grade10_20题中文译稿.tex`
- [round89_50set_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f15ae67c69693f237ac88218a053549fd9cb65a8/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round89/round89_50set_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第89轮_50套进度.csv`
- [竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/Grade_10/round89/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f15ae67c69693f237ac88218a053549fd9cb65a8/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/Grade_10/round89/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`
- [竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-42/source-copyright-log.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/f15ae67c69693f237ac88218a053549fd9cb65a8/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-42/source-copyright-log.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-42/README.md`


## 2026-12-03：CEMC 第43轮 Galois 与 Hypatia 文档合订

六份 Markdown 原文合订到现有 `run-43/README.md`，保留每份原件固定链接与 blob SHA，净减少5个文件；不改两份数学TeX、逐题CSV、进度表和编译审计JSON，历史进度冲突仍保留，不重新编译。

- [README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0e73527a45d5e3c9d370e7a6f1246a9141491163/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-43/README.md`（原件 1）
- [2026_CEMC_Galois_README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0e73527a45d5e3c9d370e7a6f1246a9141491163/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Galois_README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-43/README.md`（原件 2）
- [2026_CEMC_Galois_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0e73527a45d5e3c9d370e7a6f1246a9141491163/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Galois_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-43/README.md`（原件 3）
- [2026_CEMC_Hypatia_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0e73527a45d5e3c9d370e7a6f1246a9141491163/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Hypatia_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-43/README.md`（原件 4）
- [GitHub提交与回读记录.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0e73527a45d5e3c9d370e7a6f1246a9141491163/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/GitHub%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E8%AF%BB%E8%AE%B0%E5%BD%95.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-43/README.md`（原件 5）
- [第43轮_两套CEMC补充卷实际工作汇总.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0e73527a45d5e3c9d370e7a6f1246a9141491163/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/%E7%AC%AC43%E8%BD%AE_%E4%B8%A4%E5%A5%97CEMC%E8%A1%A5%E5%85%85%E5%8D%B7%E5%AE%9E%E9%99%85%E5%B7%A5%E4%BD%9C%E6%B1%87%E6%80%BB.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/run-43/README.md`（原件 6）


## 2026-12-03：第44、45轮 CEMC 历史批次扁平归并

5份Markdown全文并入既有日期历史质检记录，11份TeX（含压缩稿）、CSV、JSON原blob迁移至日期目录，统一第44/45轮前缀，取消2个批次子目录。历史原件链接及现行索引完整保留；不修改数学正文、不重新编译。

- [run-44/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-44/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第44轮。
- [run-44/第44轮_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-44/%E7%AC%AC44%E8%BD%AE_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第44轮。
- [run-44/2026_CEMC_Pascal_25题_逐题翻译与严格质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-44/2026_CEMC_Pascal_25%E9%A2%98_%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E4%B8%A5%E6%A0%BC%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第44轮_2026_CEMC_Pascal_25题_逐题翻译与严格质检.csv`
- [run-44/2026_CEMC_Pascal_27幅图形逐项质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-44/2026_CEMC_Pascal_27%E5%B9%85%E5%9B%BE%E5%BD%A2%E9%80%90%E9%A1%B9%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第44轮_2026_CEMC_Pascal_27幅图形逐项质检.csv`
- [run-44/2026_CEMC_Pascal_Grade9_25题_中文忠实译录.tex.gz](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-44/2026_CEMC_Pascal_Grade9_25%E9%A2%98_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex.gz) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第44轮_2026_CEMC_Pascal_Grade9_25题_中文忠实译录.tex.gz`
- [run-44/第44轮_全球高中竞赛实际进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-44/%E7%AC%AC44%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E5%AE%9E%E9%99%85%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第44轮_全球高中竞赛实际进度摘要.csv`
- [run-44/第44轮_编译与逐题完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-44/%E7%AC%AC44%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E9%80%90%E9%A2%98%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第44轮_编译与逐题完整性审计.json`
- [run-45/GitHub提交与回读记录.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/GitHub%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E8%AF%BB%E8%AE%B0%E5%BD%95.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第45轮。
- [run-45/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第45轮。
- [run-45/第45轮_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/%E7%AC%AC45%E8%BD%AE_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第45轮。
- [run-45/2026_CEMC_Fryer_12分问_逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/2026_CEMC_Fryer_12%E5%88%86%E9%97%AE_%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第45轮_2026_CEMC_Fryer_12分问_逐题翻译与质检.csv`
- [run-45/2026_CEMC_Fryer_5幅TikZ图形逐项质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/2026_CEMC_Fryer_5%E5%B9%85TikZ%E5%9B%BE%E5%BD%A2%E9%80%90%E9%A1%B9%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第45轮_2026_CEMC_Fryer_5幅TikZ图形逐项质检.csv`
- [run-45/2026_CEMC_Fryer_Grade9_4题_中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/2026_CEMC_Fryer_Grade9_4%E9%A2%98_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第45轮_2026_CEMC_Fryer_Grade9_4题_中文忠实译录.tex`
- [run-45/2026_CEMC_五套竞赛状态更新.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/2026_CEMC_%E4%BA%94%E5%A5%97%E7%AB%9E%E8%B5%9B%E7%8A%B6%E6%80%81%E6%9B%B4%E6%96%B0.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第45轮_2026_CEMC_五套竞赛状态更新.csv`
- [run-45/第45轮_全球高中竞赛实际进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/%E7%AC%AC45%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E5%AE%9E%E9%99%85%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第45轮_全球高中竞赛实际进度摘要.csv`
- [run-45/第45轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/2962fa9368cc21700ee6a5777a2943b978365bd9/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-45/%E7%AC%AC45%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第45轮_编译与完整性审计.json`


## 2026-12-03：第50、52轮历史批次扁平归并

4份Markdown全文并入既有日期历史质检记录，7份TeX、CSV、JSON原blob迁移至日期目录，统一轮次前缀，取消2个批次子目录。原图待复核事项原样保留；不修改数学正文、不重新编译。

- [run-50-toulouse-supplement/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-50-toulouse-supplement/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第50轮。
- [run-50-toulouse-supplement/source_license_and_issues.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-50-toulouse-supplement/source_license_and_issues.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第50轮。
- [run-50-toulouse-supplement/2026_Toulouse_2026_55_questions_Chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-50-toulouse-supplement/2026_Toulouse_2026_55_questions_Chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第50轮_2026_Toulouse_2026_55_questions_Chinese.tex`
- [run-50-toulouse-supplement/2026_Toulouse_55-question_QC.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-50-toulouse-supplement/2026_Toulouse_55-question_QC.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第50轮_2026_Toulouse_55-question_QC.csv`
- [run-50-toulouse-supplement/progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-50-toulouse-supplement/progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第50轮_Toulouse全球进度.csv`
- [run-52-nzmo-q7-figure-audit/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-52-nzmo-q7-figure-audit/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第52轮。
- [run-52-nzmo-q7-figure-audit/第52轮_NZMO修订与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-52-nzmo-q7-figure-audit/%E7%AC%AC52%E8%BD%AE_NZMO%E4%BF%AE%E8%AE%A2%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第52轮。
- [run-52-nzmo-q7-figure-audit/2026_NZMO1与NZMO2_14题中文忠实译录_第52轮补图修订.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-52-nzmo-q7-figure-audit/2026_NZMO1%E4%B8%8ENZMO2_14%E9%A2%98%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95_%E7%AC%AC52%E8%BD%AE%E8%A1%A5%E5%9B%BE%E4%BF%AE%E8%AE%A2.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第52轮_2026_NZMO1与NZMO2_14题中文忠实译录_第52轮补图修订.tex`
- [run-52-nzmo-q7-figure-audit/2026_NZMO_14题逐题复核与图形质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-52-nzmo-q7-figure-audit/2026_NZMO_14%E9%A2%98%E9%80%90%E9%A2%98%E5%A4%8D%E6%A0%B8%E4%B8%8E%E5%9B%BE%E5%BD%A2%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第52轮_2026_NZMO_14题逐题复核与图形质检.csv`
- [run-52-nzmo-q7-figure-audit/第52轮_全球高中竞赛进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-52-nzmo-q7-figure-audit/%E7%AC%AC52%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第52轮_全球高中竞赛进度摘要.csv`
- [run-52-nzmo-q7-figure-audit/第52轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/e01525500a120614bf0c858f70c78400d8664961/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-52-nzmo-q7-figure-audit/%E7%AC%AC52%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第52轮_编译与完整性审计.json`


## 2026-12-03：第47、53轮历史批次扁平归并

6份Markdown全文并入既有日期历史质检记录，10份TeX、CSV、JSON原blob迁移至日期目录，统一轮次前缀，取消2个批次子目录。原有历史判断及待核事项原样保留；不修改数学正文、不重新编译。

- [run-47/GitHub提交与回读记录.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/GitHub%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E8%AF%BB%E8%AE%B0%E5%BD%95.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第47轮。
- [run-47/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第47轮。
- [run-47/第47轮_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/%E7%AC%AC47%E8%BD%AE_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第47轮。
- [run-47/2026_CEMC_CTMC_Team_Problems_Q1-6_中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/2026_CEMC_CTMC_Team_Problems_Q1-6_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第47轮_2026_CEMC_CTMC_Team_Problems_Q1-6_中文忠实译录.tex`
- [run-47/2026_CEMC_CTMC_Team_Problems_Q1-6_逐题质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/2026_CEMC_CTMC_Team_Problems_Q1-6_%E9%80%90%E9%A2%98%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第47轮_2026_CEMC_CTMC_Team_Problems_Q1-6_逐题质检.csv`
- [run-47/2026_CEMC_CTMC_赛段进度更新.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/2026_CEMC_CTMC_%E8%B5%9B%E6%AE%B5%E8%BF%9B%E5%BA%A6%E6%9B%B4%E6%96%B0.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第47轮_2026_CEMC_CTMC_赛段进度更新.csv`
- [run-47/第47轮_全球进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/%E7%AC%AC47%E8%BD%AE_%E5%85%A8%E7%90%83%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第47轮_全球进度摘要.csv`
- [run-47/第47轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-47/%E7%AC%AC47%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第47轮_编译与完整性审计.json`
- [run-53-euclid-and-sa-audit/原43套计划_第53轮名册对账.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/%E5%8E%9F43%E5%A5%97%E8%AE%A1%E5%88%92_%E7%AC%AC53%E8%BD%AE%E5%90%8D%E5%86%8C%E5%AF%B9%E8%B4%A6.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第53轮。
- [run-53-euclid-and-sa-audit/第53轮_Euclid四幅TikZ图形几何约束复核.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/%E7%AC%AC53%E8%BD%AE_Euclid%E5%9B%9B%E5%B9%85TikZ%E5%9B%BE%E5%BD%A2%E5%87%A0%E4%BD%95%E7%BA%A6%E6%9D%9F%E5%A4%8D%E6%A0%B8.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第53轮。
- [run-53-euclid-and-sa-audit/第53轮_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/%E7%AC%AC53%E8%BD%AE_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第53轮。
- [run-53-euclid-and-sa-audit/2026_CEMC_Euclid_10题逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/2026_CEMC_Euclid_10%E9%A2%98%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第53轮_2026_CEMC_Euclid_10题逐题翻译与质检.csv`
- [run-53-euclid-and-sa-audit/2026_CEMC_Euclid_2026_10题_中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/2026_CEMC_Euclid_2026_10%E9%A2%98_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第53轮_2026_CEMC_Euclid_2026_10题_中文忠实译录.tex`
- [run-53-euclid-and-sa-audit/南非FEMSSISA_六项原卷疑点_第53轮逐页复核.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/%E5%8D%97%E9%9D%9EFEMSSISA_%E5%85%AD%E9%A1%B9%E5%8E%9F%E5%8D%B7%E7%96%91%E7%82%B9_%E7%AC%AC53%E8%BD%AE%E9%80%90%E9%A1%B5%E5%A4%8D%E6%A0%B8.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第53轮_南非FEMSSISA_六项原卷疑点_第53轮逐页复核.csv`
- [run-53-euclid-and-sa-audit/第53轮_全球高中竞赛实际进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/%E7%AC%AC53%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E5%AE%9E%E9%99%85%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第53轮_全球高中竞赛实际进度摘要.csv`
- [run-53-euclid-and-sa-audit/第53轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b623066175945982e12cf4f360d173030a8c21e1/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-53-euclid-and-sa-audit/%E7%AC%AC53%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第53轮_编译与完整性审计.json`


## 2026-12-03：第54、55轮历史批次扁平归并

5份Markdown全文并入既有日期历史质检记录，11份TeX、CSV、JSON及原交付校验清单原blob迁移至日期目录，统一轮次前缀，取消2个批次子目录。历史校验清单不改，不声称已核验未入库交付件；不修改数学正文、不重新编译。

- [run-54-comima-national/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第54轮。
- [run-54-comima-national/第54轮_43套计划历史状态纠偏.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/%E7%AC%AC54%E8%BD%AE_43%E5%A5%97%E8%AE%A1%E5%88%92%E5%8E%86%E5%8F%B2%E7%8A%B6%E6%80%81%E7%BA%A0%E5%81%8F.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第54轮。
- [run-54-comima-national/第54轮_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/%E7%AC%AC54%E8%BD%AE_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第54轮。
- [run-54-comima-national/2026_COMIMa_35项分问逐题质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/2026_COMIMa_35%E9%A1%B9%E5%88%86%E9%97%AE%E9%80%90%E9%A2%98%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第54轮_2026_COMIMa_35项分问逐题质检.csv`
- [run-54-comima-national/2026_COMIMa_马达加斯加全国数学奥林匹克_中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/2026_COMIMa_%E9%A9%AC%E8%BE%BE%E5%8A%A0%E6%96%AF%E5%8A%A0%E5%85%A8%E5%9B%BD%E6%95%B0%E5%AD%A6%E5%A5%A5%E6%9E%97%E5%8C%B9%E5%85%8B_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第54轮_2026_COMIMa_马达加斯加全国数学奥林匹克_中文忠实译录.tex`
- [run-54-comima-national/第54轮_43套计划状态简表.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/%E7%AC%AC54%E8%BD%AE_43%E5%A5%97%E8%AE%A1%E5%88%92%E7%8A%B6%E6%80%81%E7%AE%80%E8%A1%A8.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第54轮_43套计划状态简表.csv`
- [run-54-comima-national/第54轮_全球高中竞赛进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/%E7%AC%AC54%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第54轮_全球高中竞赛进度摘要.csv`
- [run-54-comima-national/第54轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-54-comima-national/%E7%AC%AC54%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第54轮_编译与完整性审计.json`
- [run-55-pamo-2026/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第55轮。
- [run-55-pamo-2026/第55轮_PAMO来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/%E7%AC%AC55%E8%BD%AE_PAMO%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第55轮。
- [run-55-pamo-2026/2026_PAMO_6题逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/2026_PAMO_6%E9%A2%98%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第55轮_2026_PAMO_6题逐题翻译与质检.csv`
- [run-55-pamo-2026/2026_PAMO_泛非数学奥林匹克_6题中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/2026_PAMO_%E6%B3%9B%E9%9D%9E%E6%95%B0%E5%AD%A6%E5%A5%A5%E6%9E%97%E5%8C%B9%E5%85%8B_6%E9%A2%98%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第55轮_2026_PAMO_泛非数学奥林匹克_6题中文忠实译录.tex`
- [run-55-pamo-2026/SHA256SUMS.txt](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/SHA256SUMS.txt) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第55轮_原交付校验清单.txt`
- [run-55-pamo-2026/第55轮_2026全球高中竞赛最新进度.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/%E7%AC%AC55%E8%BD%AE_2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E6%9C%80%E6%96%B0%E8%BF%9B%E5%BA%A6.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第55轮_2026全球高中竞赛最新进度.csv`
- [run-55-pamo-2026/第55轮_原43套五项待核事项.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/%E7%AC%AC55%E8%BD%AE_%E5%8E%9F43%E5%A5%97%E4%BA%94%E9%A1%B9%E5%BE%85%E6%A0%B8%E4%BA%8B%E9%A1%B9.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第55轮_原43套五项待核事项.csv`
- [run-55-pamo-2026/第55轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/3ea70a2154197cb4a306e3b8345581b42677e47b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-55-pamo-2026/%E7%AC%AC55%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第55轮_编译与完整性审计.json`


## 2026-12-03：第46轮历史批次扁平归并

5份Markdown全文并入既有日期历史质检记录，5份TeX、CSV、JSON及原交付校验清单原blob迁移至日期目录，统一轮次前缀，取消1个批次子目录。历史校验清单不改，不声称已核验未入库交付件；不修改数学正文、不重新编译。

- [run-46/GitHub提交与回读记录.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/GitHub%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E8%AF%BB%E8%AE%B0%E5%BD%95.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第46轮。
- [run-46/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第46轮。
- [run-46/第46轮_实际工作摘要.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/%E7%AC%AC46%E8%BD%AE_%E5%AE%9E%E9%99%85%E5%B7%A5%E4%BD%9C%E6%91%98%E8%A6%81.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第46轮。
- [run-46/第46轮_意大利女子数学团体赛进度更新.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/%E7%AC%AC46%E8%BD%AE_%E6%84%8F%E5%A4%A7%E5%88%A9%E5%A5%B3%E5%AD%90%E6%95%B0%E5%AD%A6%E5%9B%A2%E4%BD%93%E8%B5%9B%E8%BF%9B%E5%BA%A6%E6%9B%B4%E6%96%B0.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第46轮。
- [run-46/第46轮_来源版权与范围日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/%E7%AC%AC46%E8%BD%AE_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E8%8C%83%E5%9B%B4%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第46轮。
- [run-46/2026_CEMC_CTMC_个人赛段_10题中文译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/2026_CEMC_CTMC_%E4%B8%AA%E4%BA%BA%E8%B5%9B%E6%AE%B5_10%E9%A2%98%E4%B8%AD%E6%96%87%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第46轮_2026_CEMC_CTMC_个人赛段_10题中文译录.tex`
- [run-46/2026_CEMC_CTMC_个人赛段_10题逐题质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/2026_CEMC_CTMC_%E4%B8%AA%E4%BA%BA%E8%B5%9B%E6%AE%B5_10%E9%A2%98%E9%80%90%E9%A2%98%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第46轮_2026_CEMC_CTMC_个人赛段_10题逐题质检.csv`
- [run-46/SHA256SUMS.txt](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/SHA256SUMS.txt) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第46轮_原交付校验清单.txt`
- [run-46/第46轮_全球实际进度与遗留台账.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/%E7%AC%AC46%E8%BD%AE_%E5%85%A8%E7%90%83%E5%AE%9E%E9%99%85%E8%BF%9B%E5%BA%A6%E4%B8%8E%E9%81%97%E7%95%99%E5%8F%B0%E8%B4%A6.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第46轮_全球实际进度与遗留台账.csv`
- [run-46/第46轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/948f3be165232293e1aacaa5a99a98bbd8a132ad/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-46/%E7%AC%AC46%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第46轮_编译与完整性审计.json`


## 2026-12-03：第56—58轮历史批次扁平归并

6份Markdown全文并入既有日期历史质检记录，17份TeX、CSV、JSON及原交付校验清单原blob迁移至日期目录，统一轮次前缀，取消3个批次子目录。原交付校验清单不改，不声称已核验未入库交付件；不修改数学正文、不重新编译。

- [run-56-aime-ii/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第56轮。
- [run-56-aime-ii/第56轮_AIME_II_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/%E7%AC%AC56%E8%BD%AE_AIME_II_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第56轮。
- [run-56-aime-ii/2026_AIME_II_15题中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/2026_AIME_II_15%E9%A2%98%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第56轮_2026_AIME_II_15题中文忠实译录.tex`
- [run-56-aime-ii/2026_AIME_II_15题逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/2026_AIME_II_15%E9%A2%98%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第56轮_2026_AIME_II_15题逐题翻译与质检.csv`
- [run-56-aime-ii/SHA256SUMS.txt](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/SHA256SUMS.txt) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第56轮_原交付校验清单.txt`
- [run-56-aime-ii/第56轮_全球高中竞赛进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/%E7%AC%AC56%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第56轮_全球高中竞赛进度摘要.csv`
- [run-56-aime-ii/第56轮_原43套计划对账.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/%E7%AC%AC56%E8%BD%AE_%E5%8E%9F43%E5%A5%97%E8%AE%A1%E5%88%92%E5%AF%B9%E8%B4%A6.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第56轮_原43套计划对账.csv`
- [run-56-aime-ii/第56轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-56-aime-ii/%E7%AC%AC56%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第56轮_编译与完整性审计.json`
- [run-57-omm-nivel4/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第57轮。
- [run-57-omm-nivel4/第57轮_OMM_Nivel4_来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/%E7%AC%AC57%E8%BD%AE_OMM_Nivel4_%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第57轮。
- [run-57-omm-nivel4/2026_墨西哥OMM_Nivel4_15题_完整中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/2026_%E5%A2%A8%E8%A5%BF%E5%93%A5OMM_Nivel4_15%E9%A2%98_%E5%AE%8C%E6%95%B4%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第57轮_2026_墨西哥OMM_Nivel4_15题_完整中文忠实译录.tex`
- [run-57-omm-nivel4/2026_墨西哥OMM_Nivel4_15题_逐题翻译与严格质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/2026_%E5%A2%A8%E8%A5%BF%E5%93%A5OMM_Nivel4_15%E9%A2%98_%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E4%B8%A5%E6%A0%BC%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第57轮_2026_墨西哥OMM_Nivel4_15题_逐题翻译与严格质检.csv`
- [run-57-omm-nivel4/SHA256SUMS.txt](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/SHA256SUMS.txt) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第57轮_原交付校验清单.txt`
- [run-57-omm-nivel4/第57轮_全球高中竞赛进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/%E7%AC%AC57%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第57轮_全球高中竞赛进度摘要.csv`
- [run-57-omm-nivel4/第57轮_原43套计划对账.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/%E7%AC%AC57%E8%BD%AE_%E5%8E%9F43%E5%A5%97%E8%AE%A1%E5%88%92%E5%AF%B9%E8%B4%A6.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第57轮_原43套计划对账.csv`
- [run-57-omm-nivel4/第57轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-57-omm-nivel4/%E7%AC%AC57%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第57轮_编译与完整性审计.json`
- [run-58-south-africa-grade10-11/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-58-south-africa-grade10-11/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第58轮。
- [run-58-south-africa-grade10-11/issue_log.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-58-south-africa-grade10-11/issue_log.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第58轮。
- [run-58-south-africa-grade10-11/2026_SouthAfrica_G10_G11_8Q.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-58-south-africa-grade10-11/2026_SouthAfrica_G10_G11_8Q.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第58轮_2026_SouthAfrica_G10_G11_8Q.tex`
- [run-58-south-africa-grade10-11/SHA256SUMS.txt](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-58-south-africa-grade10-11/SHA256SUMS.txt) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第58轮_原交付校验清单.txt`
- [run-58-south-africa-grade10-11/audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-58-south-africa-grade10-11/audit.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第58轮_编译与完整性审计.json`
- [run-58-south-africa-grade10-11/progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-58-south-africa-grade10-11/progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第58轮_南非三卷与43套计划进度.csv`
- [run-58-south-africa-grade10-11/questions_audit.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0466513bd0d48675bd2faa37dea8fb7ebd61d7bf/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-58-south-africa-grade10-11/questions_audit.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第58轮_8题逐题核验.csv`


## 2026-12-03：第59—60轮历史批次扁平归并

4份Markdown全文并入既有日期历史质检记录，10份TeX、CSV、JSON及原交付校验清单原blob迁移至日期目录，统一轮次前缀，取消2个批次子目录。原交付校验清单不改，不声称已核验未入库交付件；不修改数学正文、不重新编译。

- [run-59-south-africa-grade10-11/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-59-south-africa-grade10-11/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第59轮。
- [run-59-south-africa-grade10-11/第59轮_南非疑题与来源日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-59-south-africa-grade10-11/%E7%AC%AC59%E8%BD%AE_%E5%8D%97%E9%9D%9E%E7%96%91%E9%A2%98%E4%B8%8E%E6%9D%A5%E6%BA%90%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第59轮。
- [run-59-south-africa-grade10-11/2026_南非Grade10-11_第59轮_3题待核补录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-59-south-africa-grade10-11/2026_%E5%8D%97%E9%9D%9EGrade10-11_%E7%AC%AC59%E8%BD%AE_3%E9%A2%98%E5%BE%85%E6%A0%B8%E8%A1%A5%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第59轮_2026_南非Grade10-11_第59轮_3题待核补录.tex`
- [run-59-south-africa-grade10-11/SHA256SUMS.txt](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-59-south-africa-grade10-11/SHA256SUMS.txt) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第59轮_原交付校验清单.txt`
- [run-59-south-africa-grade10-11/第59轮_3题逐题核验.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-59-south-africa-grade10-11/%E7%AC%AC59%E8%BD%AE_3%E9%A2%98%E9%80%90%E9%A2%98%E6%A0%B8%E9%AA%8C.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第59轮_3题逐题核验.csv`
- [run-59-south-africa-grade10-11/第59轮_南非三卷与43套计划进度.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-59-south-africa-grade10-11/%E7%AC%AC59%E8%BD%AE_%E5%8D%97%E9%9D%9E%E4%B8%89%E5%8D%B7%E4%B8%8E43%E5%A5%97%E8%AE%A1%E5%88%92%E8%BF%9B%E5%BA%A6.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第59轮_南非三卷与43套计划进度.csv`
- [run-59-south-africa-grade10-11/第59轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-59-south-africa-grade10-11/%E7%AC%AC59%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第59轮_编译与完整性审计.json`
- [run-60-south-africa-grade12/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-60-south-africa-grade12/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第60轮。
- [run-60-south-africa-grade12/第60轮_Grade12来源版权与疑题日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-60-south-africa-grade12/%E7%AC%AC60%E8%BD%AE_Grade12%E6%9D%A5%E6%BA%90%E7%89%88%E6%9D%83%E4%B8%8E%E7%96%91%E9%A2%98%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/历史质检记录.md` 第60轮。
- [run-60-south-africa-grade12/2026_南非Grade12_Q3_Q6_Q15_Q17_Q20_原卷补核.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-60-south-africa-grade12/2026_%E5%8D%97%E9%9D%9EGrade12_Q3_Q6_Q15_Q17_Q20_%E5%8E%9F%E5%8D%B7%E8%A1%A5%E6%A0%B8.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第60轮_2026_南非Grade12_Q3_Q6_Q15_Q17_Q20_原卷补核.tex`
- [run-60-south-africa-grade12/SHA256SUMS.txt](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-60-south-africa-grade12/SHA256SUMS.txt) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第60轮_原交付校验清单.txt`
- [run-60-south-africa-grade12/第60轮_Grade12五题逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-60-south-africa-grade12/%E7%AC%AC60%E8%BD%AE_Grade12%E4%BA%94%E9%A2%98%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第60轮_Grade12五题逐题翻译与质检.csv`
- [run-60-south-africa-grade12/第60轮_全球高中竞赛进度.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-60-south-africa-grade12/%E7%AC%AC60%E8%BD%AE_%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E8%BF%9B%E5%BA%A6.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第60轮_全球高中竞赛进度.csv`
- [run-60-south-africa-grade12/第60轮_编译与完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/c338107c86cd0f04828f3ffd51300ac1798a0e97/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08/run-60-south-africa-grade12/%E7%AC%AC60%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-08/第60轮_编译与完整性审计.json`


## 2026-12-03：第42、43轮历史批次扁平归并

2份既有合订Markdown全文并入日期历史质检记录，11份TeX（含压缩稿）、CSV、JSON原blob迁移至日期目录，统一轮次前缀，取消最后2个日期批次子目录。保留历史原件及现行文件索引；不修改数学正文、不重新编译。

- [run-42/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-42/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第42轮。
- [run-42/2026_CEMC_Cayley_Grade10_25题_中文忠实译录.tex.gz](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-42/2026_CEMC_Cayley_Grade10_25%E9%A2%98_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex.gz) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第42轮_2026_CEMC_Cayley_Grade10_25题_中文忠实译录.tex.gz`
- [run-42/compile-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-42/compile-audit.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第42轮_编译与完整性审计.json`
- [run-42/question-progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-42/question-progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第42轮_Cayley逐题质检.csv`
- [run-43/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史质检记录.md` 第43轮。
- [run-43/2026_CEMC_Galois_13个分问_逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Galois_13%E4%B8%AA%E5%88%86%E9%97%AE_%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_2026_CEMC_Galois_13个分问_逐题翻译与质检.csv`
- [run-43/2026_CEMC_Galois_Grade10_中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Galois_Grade10_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_2026_CEMC_Galois_Grade10_中文忠实译录.tex`
- [run-43/2026_CEMC_Galois_第43轮逐题与进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Galois_%E7%AC%AC43%E8%BD%AE%E9%80%90%E9%A2%98%E4%B8%8E%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_2026_CEMC_Galois_第43轮逐题与进度摘要.csv`
- [run-43/2026_CEMC_Galois_编译与逐题完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Galois_%E7%BC%96%E8%AF%91%E4%B8%8E%E9%80%90%E9%A2%98%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_2026_CEMC_Galois_编译与逐题完整性审计.json`
- [run-43/2026_CEMC_Hypatia_12个分问_逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Hypatia_12%E4%B8%AA%E5%88%86%E9%97%AE_%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_2026_CEMC_Hypatia_12个分问_逐题翻译与质检.csv`
- [run-43/2026_CEMC_Hypatia_Grade11_中文忠实译录.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/2026_CEMC_Hypatia_Grade11_%E4%B8%AD%E6%96%87%E5%BF%A0%E5%AE%9E%E8%AF%91%E5%BD%95.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_2026_CEMC_Hypatia_Grade11_中文忠实译录.tex`
- [run-43/第43轮_全球竞赛实际进度摘要.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/%E7%AC%AC43%E8%BD%AE_%E5%85%A8%E7%90%83%E7%AB%9E%E8%B5%9B%E5%AE%9E%E9%99%85%E8%BF%9B%E5%BA%A6%E6%91%98%E8%A6%81.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_全球竞赛实际进度摘要.csv`
- [run-43/第43轮_编译与逐题完整性审计.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0529fa3a61bcef901ca3728b6ead7b123e0e9756/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07/run-43/%E7%AC%AC43%E8%BD%AE_%E7%BC%96%E8%AF%91%E4%B8%8E%E9%80%90%E9%A2%98%E5%AE%8C%E6%95%B4%E6%80%A7%E5%AE%A1%E8%AE%A1.json) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/第43轮_编译与逐题完整性审计.json`


## 2026-12-03：TFJM 第91、97轮历史批次扁平归并

3份Markdown全文并入既有赛事历史质检记录，8份独立TeX、CSV原blob迁移至赛事目录，统一轮次前缀，取消2个批次子目录。保留V1/V2版本证据，不覆盖后期整卷编译依赖，不重新编译。

- [round91/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round91/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` 第91轮。
- [round91/issues_sources_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round91/issues_sources_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` 第91轮。
- [round91/24_leaf_questions_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round91/24_leaf_questions_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第91轮_24项末级分问质检.csv`
- [round91/50_sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round91/50_sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第91轮_50套进度.csv`
- [round91/TFJM2026_V1_Q3_chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round91/TFJM2026_V1_Q3_chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第91轮_TFJM2026_V1_Q3_chinese.tex`
- [round91/TFJM2026_V1_Q7_Q8_chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round91/TFJM2026_V1_Q7_Q8_chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第91轮_TFJM2026_V1_Q7_Q8_chinese.tex`
- [round97/issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round97/issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md` 第97轮。
- [round97/TFJM2026_V2_Q3_review.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round97/TFJM2026_V2_Q3_review.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第97轮_TFJM2026_V2_Q3_review.tex`
- [round97/TFJM2026_V2_Q7_Q8_review.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round97/TFJM2026_V2_Q7_Q8_review.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第97轮_TFJM2026_V2_Q7_Q8_review.tex`
- [round97/round97_50sets.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round97/round97_50sets.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第97轮_50套进度.csv`
- [round97/round97_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/63e9e4059df90cef41a87c025fb61281f7bc5b88/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round97/round97_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第97轮_逐题质检.csv`


## 2026-12-03：ETEAM第87轮与NZMO第88轮独立资料归并

3份原说明合订为2份赛事层历史记录（取代原文件，不增独立报告），7份独立TeX、CSV原blob迁移至赛事目录，统一轮次前缀，取消2个批次子目录，净减少1个文件。保留后续整卷工作稿及原始版本，不重新编译。

- [ETEAM/round87/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round87/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md` 第87轮。
- [ETEAM/round87/67_questions_qa.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round87/67_questions_qa.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第87轮_67项分问质检.csv`
- [ETEAM/round87/ETEAM2026_all9_chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round87/ETEAM2026_all9_chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第87轮_ETEAM2026_all9_chinese.tex`
- [ETEAM/round87/round87_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round87/round87_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第87轮_50套进度.csv`
- [NZMO/round88/compile_hash_audit.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round88/compile_hash_audit.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/历史质检记录.md` 第88轮。
- [NZMO/round88/issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round88/issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/历史质检记录.md` 第88轮。
- [NZMO/round88/14_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round88/14_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第88轮_14题逐题质检.csv`
- [NZMO/round88/50set_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round88/50set_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第88轮_50套进度.csv`
- [NZMO/round88/NZMO2026_R1_9_chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round88/NZMO2026_R1_9_chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第88轮_NZMO2026_R1_9_chinese.tex`
- [NZMO/round88/NZMO2026_R2_5_chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/16119585d80a3574b29101d503e239205d95d293/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round88/NZMO2026_R2_5_chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第88轮_NZMO2026_R2_5_chinese.tex`


## 2026-12-03：TFJM第108轮与ETEAM第113轮归并

4份历史说明原文合订至2份既有赛事记录；8份独立TeX/CSV按原blob迁移并规范轮次命名；2份TFJM TeX与第109轮构建源码的blob及文件模式完全相同，保留后期构建位置。共取消2个轮次目录，净减少6个文件。未改写数学正文、CSV字段或构建脚本，未重新编译。旧文件可由固定基线提交查阅。

- [TFJM/round108/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round108/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第108轮`（原文合订）。
- [TFJM/round108/round108_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round108/round108_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第108轮`（原文合订）。
- [TFJM/round108/round108_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round108/round108_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第108轮_逐题质检.csv`（原blob迁移）。
- [TFJM/round108/round108_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round108/round108_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第108轮_50套进度.csv`（原blob迁移）。
- [TFJM/round108/Appendix.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round108/Appendix.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/round109/sources/Appendix.tex`（相同blob去重）。
- [TFJM/round108/Preamble.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round108/Preamble.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/round109/sources/Preamble.tex`（相同blob去重）。
- [ETEAM/round113/round113_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/round113_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第113轮`（原文合订）。
- [ETEAM/round113/round113_q1_fig3_source_audit.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/round113_q1_fig3_source_audit.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第113轮`（原文合订）。
- [ETEAM/round113/ETEAM2026_all9_Q1_figure3_corrected.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/ETEAM2026_all9_Q1_figure3_corrected.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第113轮_ETEAM2026_all9_Q1_figure3_corrected.tex`（原blob迁移）。
- [ETEAM/round113/ETEAM2026_official_frontmatter_chinese.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/ETEAM2026_official_frontmatter_chinese.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第113轮_ETEAM2026_official_frontmatter_chinese.tex`（原blob迁移）。
- [ETEAM/round113/round113_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/round113_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第113轮_50套进度.csv`（原blob迁移）。
- [ETEAM/round113/round113_50sets_progress_full.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/round113_50sets_progress_full.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第113轮_50套完整进度.csv`（原blob迁移）。
- [ETEAM/round113/round113_full_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/round113_full_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第113轮_完整逐题质检.csv`（原blob迁移）。
- [ETEAM/round113/round113_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/bedae376fa6d3b9a497735b8020840f1aef5099a/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round113/round113_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第113轮_逐题质检.csv`（原blob迁移）。


## 2026-12-03：ETEAM第114—117轮历史资料扁平归并

8份说明全文合订至既有赛事质检记录（仅更新链接及文件引用），4个轮次目录取消；独立TeX/CSV以原blob迁移，构建脚本保留各轮行为并适配新文件名，避免不同轮次日志混用。未重新编译，不改变历史数学质检结论。原文件均可通过固定提交查阅。

- [round114/ETEAM2026_Q2_standalone_figure_sourcechecked.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/ETEAM2026_Q2_standalone_figure_sourcechecked.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第114轮_ETEAM2026_Q2_standalone_figure_sourcechecked.tex`（原blob迁移）。
- [round114/ETEAM2026_Q6_standalone_figure_sourcechecked.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/ETEAM2026_Q6_standalone_figure_sourcechecked.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第114轮_ETEAM2026_Q6_standalone_figure_sourcechecked.tex`（原blob迁移）。
- [round114/ETEAM2026_all9_Q2_Q6_figures_sourcechecked.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/ETEAM2026_all9_Q2_Q6_figures_sourcechecked.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第114轮_ETEAM2026_all9_Q2_Q6_figures_sourcechecked.tex`（原blob迁移）。
- [round114/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第114轮`（原说明合订）。
- [round114/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第114轮_编译.sh`（迁移并修复编译文件路径）。
- [round114/round114_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/round114_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第114轮_50套进度.csv`（原blob迁移）。
- [round114/round114_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/round114_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第114轮`（原说明合订）。
- [round114/round114_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round114/round114_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第114轮_逐题质检.csv`（原blob迁移）。
- [round115/ETEAM2026_Q7_Q8_Q9_Chinese_sourcechecked.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round115/ETEAM2026_Q7_Q8_Q9_Chinese_sourcechecked.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第115轮_ETEAM2026_Q7_Q8_Q9_Chinese_sourcechecked.tex`（原blob迁移）。
- [round115/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round115/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第115轮`（原说明合订）。
- [round115/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round115/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第115轮_编译.sh`（迁移并修复编译文件路径）。
- [round115/round115_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round115/round115_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第115轮_50套进度.csv`（原blob迁移）。
- [round115/round115_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round115/round115_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第115轮`（原说明合订）。
- [round115/round115_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round115/round115_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第115轮_逐题质检.csv`（原blob迁移）。
- [round116/ETEAM2026_Q3_Q4_Q5_from_nine_source.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round116/ETEAM2026_Q3_Q4_Q5_from_nine_source.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第116轮_ETEAM2026_Q3_Q4_Q5_from_nine_source.tex`（原blob迁移）。
- [round116/ETEAM2026_all9_Q3_Q5_source_audited.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round116/ETEAM2026_all9_Q3_Q5_source_audited.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第116轮_ETEAM2026_all9_Q3_Q5_source_audited.tex`（原blob迁移）。
- [round116/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round116/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第116轮`（原说明合订）。
- [round116/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round116/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第116轮_编译.sh`（迁移并修复编译文件路径）。
- [round116/round116_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round116/round116_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第116轮_50套进度.csv`（原blob迁移）。
- [round116/round116_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round116/round116_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第116轮`（原说明合订）。
- [round116/round116_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round116/round116_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第116轮_逐题质检.csv`（原blob迁移）。
- [round117/ETEAM2026_all9_Q1_figures_source_verified.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/ETEAM2026_all9_Q1_figures_source_verified.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第117轮_ETEAM2026_all9_Q1_figures_source_verified.tex`（原blob迁移）。
- [round117/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第117轮`（原说明合订）。
- [round117/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第117轮_编译.sh`（迁移并修复编译文件路径）。
- [round117/figure3_geometry_exact.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/figure3_geometry_exact.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第117轮_图3精确几何.csv`（原blob迁移）。
- [round117/figure3_tangency_checks.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/figure3_tangency_checks.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第117轮_图3相切核验.csv`（原blob迁移）。
- [round117/round117_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/round117_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第117轮_50套进度.csv`（原blob迁移）。
- [round117/round117_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/round117_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/历史质检记录.md#第117轮`（原说明合订）。
- [round117/round117_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/d6a91d76857aa9cfbda0d307315c73be6d45587f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/ETEAM/round117/round117_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/ETEAM/第117轮_逐题质检.csv`（原blob迁移）。


## 2026-12-03：NZMO第111轮、FEMSSISA第118轮、USAMTS第120轮归并

6份历史说明合订至3份赛事记录（USAMTS原两份合为一份），独立TeX/CSV原blob迁移，3份编译脚本适配规范文件名，取消3个轮次目录，净减少5个文件。仅修改路径及索引，不修改数学题面、质检结论，不重新编译。

- [NZMO/round111/NZMO2026_R1_full_chinese_verified.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round111/NZMO2026_R1_full_chinese_verified.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第111轮_NZMO2026_R1_full_chinese_verified.tex`（原blob迁移）。
- [NZMO/round111/NZMO2026_R2_full_chinese_verified.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round111/NZMO2026_R2_full_chinese_verified.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第111轮_NZMO2026_R2_full_chinese_verified.tex`（原blob迁移）。
- [NZMO/round111/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round111/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/历史质检记录.md#第111轮`（原说明合订）。
- [NZMO/round111/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round111/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第111轮_编译.sh`（迁移并修复编译路径）。
- [NZMO/round111/round111_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round111/round111_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第111轮_50套进度.csv`（原blob迁移）。
- [NZMO/round111/round111_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round111/round111_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/历史质检记录.md#第111轮`（原说明合订）。
- [NZMO/round111/round111_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/NZMO/round111/round111_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/NZMO/第111轮_逐题质检.csv`（原blob迁移）。
- [FEMSSISA/round118/FEMSSISA_2026_Grade10_11_source_image_QA_report.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/round118/FEMSSISA_2026_Grade10_11_source_image_QA_report.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第118轮_FEMSSISA_2026_Grade10_11_source_image_QA_report.tex`（原blob迁移）。
- [FEMSSISA/round118/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/round118/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md#第118轮`（原说明合订）。
- [FEMSSISA/round118/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/round118/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第118轮_编译.sh`（迁移并修复编译路径）。
- [FEMSSISA/round118/round118_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/round118/round118_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第118轮_50套进度.csv`（原blob迁移）。
- [FEMSSISA/round118/round118_FEMSSISA_40question_source_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/round118/round118_FEMSSISA_40question_source_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第118轮_40题源文质检.csv`（原blob迁移）。
- [FEMSSISA/round118/round118_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/FEMSSISA/round118/round118_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md#第118轮`（原说明合订）。
- [USAMTS/round120/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/USAMTS/历史质检记录.md#第120轮`（原说明合订）。
- [USAMTS/round120/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/USAMTS/第120轮_编译.sh`（迁移并修复编译路径）。
- [USAMTS/round120/round120_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/round120_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/USAMTS/第120轮_50套进度.csv`（原blob迁移）。
- [USAMTS/round120/round120_GitHub_verified_audit.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/round120_GitHub_verified_audit.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/USAMTS/第120轮_GitHub_verified_audit.tex`（原blob迁移）。
- [USAMTS/round120/round120_USAMTS_10_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/round120_USAMTS_10_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/USAMTS/第120轮_10题逐题质检.csv`（原blob迁移）。
- [USAMTS/round120/round120_USAMTS_12_leaf_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/round120_USAMTS_12_leaf_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/USAMTS/第120轮_12项末级分问质检.csv`（原blob迁移）。
- [USAMTS/round120/round120_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/97b5afd2729d0ad57543f8a4cd27865de0f8cb71/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS/round120/round120_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/USAMTS/历史质检记录.md#第120轮`（原说明合订）。


## 2026-12-03：TFJM第109、112、119轮源码与历史质检统一归并

6份历史说明合订，3份旧构建脚本统一为1份，2份同blob源码复用已存在的第97轮文件；全部不同版本TeX、CSV原blob迁移，保留三份历史主文件。直接按各轮源码映射构建，消除第119轮需要先运行第112轮才能取得继承文件的隐含依赖。取消3个轮次目录及3个sources子目录，净减少10个文件。未重新编译，不更改数学内容或历史认证口径。

- [round109/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第109轮`（历史说明合订）。
- [round109/TFJM2026_V2_full_working.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/TFJM2026_V2_full_working.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_TFJM2026_V2_full_working.tex`（原blob迁移）。
- [round109/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/编译.sh`（统一构建入口）。
- [round109/round109_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/round109_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_50套进度.csv`（原blob迁移）。
- [round109/round109_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/round109_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第109轮`（历史说明合订）。
- [round109/round109_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/round109_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_逐题质检.csv`（原blob迁移）。
- [round109/sources/Appendix.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Appendix.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_Appendix.tex`（原blob迁移）。
- [round109/sources/Preamble.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Preamble.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_Preamble.tex`（原blob迁移）。
- [round109/sources/Q1.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Q1.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_Q1.tex`（原blob迁移）。
- [round109/sources/Q2.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Q2.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_Q2.tex`（原blob迁移）。
- [round109/sources/Q3.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Q3.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第97轮_TFJM2026_V2_Q3_review.tex`（相同blob去重）。
- [round109/sources/Q4.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Q4.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_Q4.tex`（原blob迁移）。
- [round109/sources/Q5.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Q5.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_Q5.tex`（原blob迁移）。
- [round109/sources/Q6.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Q6.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第109轮_Q6.tex`（原blob迁移）。
- [round109/sources/Q7.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round109/sources/Q7.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第97轮_TFJM2026_V2_Q7_Q8_review.tex`（相同blob去重）。
- [round112/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第112轮`（历史说明合订）。
- [round112/TFJM2026_V2_full_working.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/TFJM2026_V2_full_working.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第112轮_TFJM2026_V2_full_working.tex`（原blob迁移）。
- [round112/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/编译.sh`（统一构建入口）。
- [round112/round112_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/round112_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第112轮_50套进度.csv`（原blob迁移）。
- [round112/round112_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/round112_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第112轮`（历史说明合订）。
- [round112/round112_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/round112_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第112轮_逐题质检.csv`（原blob迁移）。
- [round112/sources/Q3.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/sources/Q3.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第112轮_Q3.tex`（原blob迁移）。
- [round112/sources/Q5.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/sources/Q5.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第112轮_Q5.tex`（原blob迁移）。
- [round112/sources/Q6.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round112/sources/Q6.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第112轮_Q6.tex`（原blob迁移）。
- [round119/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第119轮`（历史说明合订）。
- [round119/TFJM2026_V2_full_working_corrected.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/TFJM2026_V2_full_working_corrected.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第119轮_TFJM2026_V2_full_working_corrected.tex`（原blob迁移）。
- [round119/build.sh](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/build.sh) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/编译.sh`（统一构建入口）。
- [round119/round119_50sets_progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/round119_50sets_progress.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第119轮_50套进度.csv`（原blob迁移）。
- [round119/round119_FEMSSISA_G12_20question_evidence.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/round119_FEMSSISA_G12_20question_evidence.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第119轮_FEMSSISA_G12_20题来源核验.csv`（原blob迁移）。
- [round119/round119_TFJM65_question_QA.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/round119_TFJM65_question_QA.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第119轮_65项末级分问质检.csv`（原blob迁移）。
- [round119/round119_issues_license.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/round119_issues_license.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/历史质检记录.md#第119轮`（历史说明合订）。
- [round119/round119_source_QA_report.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/round119_source_QA_report.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第119轮_来源质检报告.tex`（原blob迁移）。
- [round119/sources/Q3.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/0b75650025a4c27a9af5e6a9032d221b3d2fde1b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/TFJM/round119/sources/Q3.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/TFJM/第119轮_Q3.tex`（原blob迁移）。


## 2026-12-03：IMO、OMM、FEMSSISA及CEMC分散资料归并

6个冗余子目录取消；原TeX、压缩TeX、CSV、JSON均按原blob迁移，10份旧说明合订至3个索引或历史记录，其中补充卷README替代原4份说明。第27轮来源日志与第26轮共享前文已按文本前缀精确去重。未改变数学内容和历史认证结论，未重新编译。历史路径使用固定提交追溯。

- [IMO2026_第28轮/IMO2026_六题中文试卷.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/IMO2026_%E7%AC%AC28%E8%BD%AE/IMO2026_%E5%85%AD%E9%A2%98%E4%B8%AD%E6%96%87%E8%AF%95%E5%8D%B7.tex) → `竞赛试题/2026全球高中数学竞赛/第28轮_IMO2026_六题中文试卷.tex`（原blob迁移）。
- [IMO2026_第28轮/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/IMO2026_%E7%AC%AC28%E8%BD%AE/README.md) → `竞赛试题/2026全球高中数学竞赛/第28轮_来源与疑题日志.md`（原说明合订）。
- [IMO2026_第28轮/逐题翻译与质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/IMO2026_%E7%AC%AC28%E8%BD%AE/%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/第28轮_IMO2026_逐题质检.csv`（原blob迁移）。
- [OMM_Nivel4_第28轮/Nivel4_完整中文试题_蜘蛛网拓扑修订.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/OMM_Nivel4_%E7%AC%AC28%E8%BD%AE/Nivel4_%E5%AE%8C%E6%95%B4%E4%B8%AD%E6%96%87%E8%AF%95%E9%A2%98_%E8%9C%98%E8%9B%9B%E7%BD%91%E6%8B%93%E6%89%91%E4%BF%AE%E8%AE%A2.tex) → `竞赛试题/2026全球高中数学竞赛/第28轮_OMM_Nivel4_完整中文试题_蜘蛛网拓扑修订.tex`（原blob迁移）。
- [OMM_Nivel4_第28轮/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/OMM_Nivel4_%E7%AC%AC28%E8%BD%AE/README.md) → `竞赛试题/2026全球高中数学竞赛/第28轮_来源与疑题日志.md`（原说明合订）。
- [OMM_Nivel4_第28轮/逐题进度与图形质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/OMM_Nivel4_%E7%AC%AC28%E8%BD%AE/%E9%80%90%E9%A2%98%E8%BF%9B%E5%BA%A6%E4%B8%8E%E5%9B%BE%E5%BD%A2%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/第28轮_OMM_Nivel4_逐题与图形质检.csv`（原blob迁移）。
- [南非FEMSSISA2026_第26轮/60题逐题核验.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/60%E9%A2%98%E9%80%90%E9%A2%98%E6%A0%B8%E9%AA%8C.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第26轮_60题逐题核验.csv`（原blob迁移）。
- [南非FEMSSISA2026_第26轮/Grade10_完整中文题面.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/Grade10_%E5%AE%8C%E6%95%B4%E4%B8%AD%E6%96%87%E9%A2%98%E9%9D%A2.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第26轮_Grade10_完整中文题面.tex`（原blob迁移）。
- [南非FEMSSISA2026_第26轮/Grade11_完整中文题面.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/Grade11_%E5%AE%8C%E6%95%B4%E4%B8%AD%E6%96%87%E9%A2%98%E9%9D%A2.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第26轮_Grade11_完整中文题面.tex`（原blob迁移）。
- [南非FEMSSISA2026_第26轮/Grade12_完整中文题面.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/Grade12_%E5%AE%8C%E6%95%B4%E4%B8%AD%E6%96%87%E9%A2%98%E9%9D%A2.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第26轮_Grade12_完整中文题面.tex`（原blob迁移）。
- [南非FEMSSISA2026_第26轮/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`（原说明合订）。
- [南非FEMSSISA2026_第26轮/三年级卷编译质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/%E4%B8%89%E5%B9%B4%E7%BA%A7%E5%8D%B7%E7%BC%96%E8%AF%91%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第26轮_三年级卷编译质检.csv`（原blob迁移）。
- [南非FEMSSISA2026_第26轮/全球高中竞赛进度与计数.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E8%BF%9B%E5%BA%A6%E4%B8%8E%E8%AE%A1%E6%95%B0.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第26轮_全球高中竞赛进度与计数.csv`（原blob迁移）。
- [南非FEMSSISA2026_第26轮/疑题与来源日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC26%E8%BD%AE/%E7%96%91%E9%A2%98%E4%B8%8E%E6%9D%A5%E6%BA%90%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`（原说明合订）。
- [南非FEMSSISA2026_第27轮/60题逐题核验.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC27%E8%BD%AE/60%E9%A2%98%E9%80%90%E9%A2%98%E6%A0%B8%E9%AA%8C.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第27轮_60题逐题核验.csv`（原blob迁移）。
- [南非FEMSSISA2026_第27轮/Grade10_完整中文题面.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC27%E8%BD%AE/Grade10_%E5%AE%8C%E6%95%B4%E4%B8%AD%E6%96%87%E9%A2%98%E9%9D%A2.tex) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第27轮_Grade10_完整中文题面.tex`（原blob迁移）。
- [南非FEMSSISA2026_第27轮/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC27%E8%BD%AE/README.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`（原说明合订）。
- [南非FEMSSISA2026_第27轮/全球高中竞赛进度与计数.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC27%E8%BD%AE/%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E7%AB%9E%E8%B5%9B%E8%BF%9B%E5%BA%A6%E4%B8%8E%E8%AE%A1%E6%95%B0.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第27轮_全球高中竞赛进度与计数.csv`（原blob迁移）。
- [南非FEMSSISA2026_第27轮/合订稿编译质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC27%E8%BD%AE/%E5%90%88%E8%AE%A2%E7%A8%BF%E7%BC%96%E8%AF%91%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第27轮_合订稿编译质检.csv`（原blob迁移）。
- [南非FEMSSISA2026_第27轮/图形补正清单.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC27%E8%BD%AE/%E5%9B%BE%E5%BD%A2%E8%A1%A5%E6%AD%A3%E6%B8%85%E5%8D%95.csv) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/第27轮_图形补正清单.csv`（原blob迁移）。
- [南非FEMSSISA2026_第27轮/疑题与来源日志.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%97%E9%9D%9EFEMSSISA2026_%E7%AC%AC27%E8%BD%AE/%E7%96%91%E9%A2%98%E4%B8%8E%E6%9D%A5%E6%BA%90%E6%97%A5%E5%BF%97.md) → `竞赛试题/2026全球高中数学竞赛/历史批次/赛事分卷/FEMSSISA/历史质检记录.md`（原说明合订）。
- [补充卷_CEMC_Euclid2026_第39轮/2026_CEMC_Euclid_25小问逐题翻译与图形质检.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7_CEMC_Euclid2026_%E7%AC%AC39%E8%BD%AE/2026_CEMC_Euclid_25%E5%B0%8F%E9%97%AE%E9%80%90%E9%A2%98%E7%BF%BB%E8%AF%91%E4%B8%8E%E5%9B%BE%E5%BD%A2%E8%B4%A8%E6%A3%80.csv) → `竞赛试题/2026全球高中数学竞赛/补充卷/第39轮_CEMC_Euclid_25项分问质检.csv`（原blob迁移）。
- [补充卷_CEMC_Euclid2026_第39轮/2026_CEMC_Euclid_Grade12_中文题面.tex.gz](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7_CEMC_Euclid2026_%E7%AC%AC39%E8%BD%AE/2026_CEMC_Euclid_Grade12_%E4%B8%AD%E6%96%87%E9%A2%98%E9%9D%A2.tex.gz) → `竞赛试题/2026全球高中数学竞赛/补充卷/第39轮_CEMC_Euclid_Grade12_中文题面.tex.gz`（原blob迁移）。
- [补充卷_CEMC_Euclid2026_第39轮/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7_CEMC_Euclid2026_%E7%AC%AC39%E8%BD%AE/README.md) → `竞赛试题/2026全球高中数学竞赛/补充卷/README.md`（原说明合订）。
- [补充卷/2026-CEMC-Fermat-Grade11/2026_CEMC_Fermat_Grade11_中文题面.tex](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/2026-CEMC-Fermat-Grade11/2026_CEMC_Fermat_Grade11_%E4%B8%AD%E6%96%87%E9%A2%98%E9%9D%A2.tex) → `竞赛试题/2026全球高中数学竞赛/补充卷/第41轮_CEMC_Fermat_Grade11_中文题面.tex`（原blob迁移）。
- [补充卷/2026-CEMC-Fermat-Grade11/README.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/2026-CEMC-Fermat-Grade11/README.md) → `竞赛试题/2026全球高中数学竞赛/补充卷/README.md`（原说明合订）。
- [补充卷/2026-CEMC-Fermat-Grade11/plan-43-pending.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/2026-CEMC-Fermat-Grade11/plan-43-pending.csv) → `竞赛试题/2026全球高中数学竞赛/补充卷/第41轮_CEMC_Fermat_43套待办.csv`（原blob迁移）。
- [补充卷/2026-CEMC-Fermat-Grade11/progress.csv](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/2026-CEMC-Fermat-Grade11/progress.csv) → `竞赛试题/2026全球高中数学竞赛/补充卷/第41轮_CEMC_Fermat_逐题质检.csv`（原blob迁移）。
- [补充卷/2026-CEMC-Fermat-Grade11/quality-audit.json](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/2026-CEMC-Fermat-Grade11/quality-audit.json) → `竞赛试题/2026全球高中数学竞赛/补充卷/第41轮_CEMC_Fermat_编译质检.json`（原blob迁移）。
- [补充卷/2026-CEMC-Fermat-Grade11/round41-summary.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/2026-CEMC-Fermat-Grade11/round41-summary.md) → `竞赛试题/2026全球高中数学竞赛/补充卷/README.md`（原说明合订）。
- [补充卷/2026-CEMC-Fermat-Grade11/source-and-copyright.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/26345367bdb43f7469bce4cb43ea5c57c0beedc6/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%A1%A5%E5%85%85%E5%8D%B7/2026-CEMC-Fermat-Grade11/source-and-copyright.md) → `竞赛试题/2026全球高中数学竞赛/补充卷/README.md`（原说明合订）。


## 2026-12-03：日期批次机器可读审计合订与早期摘要归并

2026-11-06、07、08三日期的41份JSON与TXT合订为3份 `历史审计与校验档案.json`，保留原文件名、Git blob、字节数、原始全文及JSON解析数据；历史质检记录链接改指合订档案。第28轮交付摘要和第30轮南非审计摘要合入既有记录，候选卷CSV统一轮次前缀且原blob不变。独立数学正文、CSV及编译源码不改动，不重新编译。旧文件由基线 `b3a9969956ae1b26008e94940f58c4cae80ecd56` 恢复。净减少40个文件。
- `竞赛试题/2026全球高中数学竞赛/第28轮_交付摘要.md` → `竞赛试题/2026全球高中数学竞赛/第28轮_来源与疑题日志.md`。
- `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/第30轮_南非60题审计摘要.md` → `竞赛试题/2026全球高中数学竞赛/历史批次/早期赛事与台账/历史质检记录.md`。
- `竞赛试题/2026全球高中数学竞赛/全球高中竞赛候选卷登记_第28轮.csv` → `竞赛试题/2026全球高中数学竞赛/第28轮_全球高中竞赛候选卷登记.csv`。


## 2026-12-03：仓库管理文档归并

统一管理入口：旧编辑器历史记录和目录迁移说明并入本文件，哈佛与伯克利的进度文件并入各自 README。原文正文保留，标题调整为二级或三级，原始文件可通过下列链接恢复。独立试题、题解、来源索引、PDF、TeX及构建脚本均不改动。

- [原 docs/editor_history.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b28f28a212cb5b81aa461825655f4eb3b88607b6/docs/editor_history.md) → `docs/file_consolidation.md`。
- [原 docs/migration_2026_10_24.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b28f28a212cb5b81aa461825655f4eb3b88607b6/docs/migration_2026_10_24.md) → `docs/file_consolidation.md`。
- [原 资格考试/博士资格考试/加州大学伯克利分校数学博士预备考试/PROGRESS.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b28f28a212cb5b81aa461825655f4eb3b88607b6/%E8%B5%84%E6%A0%BC%E8%80%83%E8%AF%95/%E5%8D%9A%E5%A3%AB%E8%B5%84%E6%A0%BC%E8%80%83%E8%AF%95/%E5%8A%A0%E5%B7%9E%E5%A4%A7%E5%AD%A6%E4%BC%AF%E5%85%8B%E5%88%A9%E5%88%86%E6%A0%A1%E6%95%B0%E5%AD%A6%E5%8D%9A%E5%A3%AB%E9%A2%84%E5%A4%87%E8%80%83%E8%AF%95/PROGRESS.md) → `资格考试/博士资格考试/加州大学伯克利分校数学博士预备考试/README.md`。
- [原 资格考试/博士资格考试/哈佛大学历年数学博士资格考试/PROGRESS.md](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/blob/b28f28a212cb5b81aa461825655f4eb3b88607b6/%E8%B5%84%E6%A0%BC%E8%80%83%E8%AF%95/%E5%8D%9A%E5%A3%AB%E8%B5%84%E6%A0%BC%E8%80%83%E8%AF%95/%E5%93%88%E4%BD%9B%E5%A4%A7%E5%AD%A6%E5%8E%86%E5%B9%B4%E6%95%B0%E5%AD%A6%E5%8D%9A%E5%A3%AB%E8%B5%84%E6%A0%BC%E8%80%83%E8%AF%95/PROGRESS.md) → `资格考试/博士资格考试/哈佛大学历年数学博士资格考试/README.md`。

## 题库重新分类：2026-10-24

按资料来源分类：竞赛、期刊征解、资格/入学考试、网络数学、个人习题和数学文献分别管理。保留原 Git tree SHA，未重新编码或删除任何子文件。

| 旧目录 | 新目录 | 文件数 | 原 tree SHA |
|---|---|---:|---|
| `杂志试题/X数学帖子翻译汇总` | `网络数学/数学社交平台/X数学帖子翻译汇总` | 6826 | `a1cf74a35b35af7435913b5329386317e0bf0390` |
| `杂志试题/个人习题整理` | `专题习题/个人习题整理` | 7 | `d0a37788e7c9c2b3cc3110311bcd14d4e5f4ce9c` |
| `杂志试题/拉玛努金早期文章选译` | `研究与文献/拉玛努金早期文章选译` | 83 | `bfbb63477815946a4d49473b00fece734f50a970` |
| `竞赛试题/入学试题` | `资格考试/大学入学考试` | 10 | `ce2a4911be57a832d23a2b22dd4467dcbc1f404f` |
| `竞赛试题/大学竞赛/四本习题合集（合并文件）` | `专题习题/四本习题合集（合并文件）` | 70 | `494f14de996fa07e5625f0d5baae8def62ebefee` |

备份分支：`backup/pre-classification-2026-10-24`。原有 3 个 Git 历史包可在[归档分支的 `_history/`](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-round2-consolidation/_history)获取。下次同步本地 Windows 资料前，必须先应用此目录映射，避免旧路径重新出现。

## 编辑器历史记录

原有 `.codebuddy/` 记录保存在[整理前的归档分支](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup)。以下链接可直接打开原目录。

- [竞赛试题/大学竞赛/丘成桐大学生数学竞赛](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E4%B8%98%E6%88%90%E6%A1%90%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/.codebuddy)
- [竞赛试题/大学竞赛/印第安纳大学数学竞赛](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8D%B0%E7%AC%AC%E5%AE%89%E7%BA%B3%E5%A4%A7%E5%AD%A6%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/.codebuddy)
- [竞赛试题/大学竞赛/国际大学生数学竞赛试题](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%9B%BD%E9%99%85%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/.codebuddy)
- [竞赛试题/大学竞赛/基辅国立大学数学竞赛](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%9F%BA%E8%BE%85%E5%9B%BD%E7%AB%8B%E5%A4%A7%E5%AD%A6%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/.codebuddy)
- [竞赛试题/大学竞赛/多伦多大学数学竞赛试题](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%A4%9A%E4%BC%A6%E5%A4%9A%E5%A4%A7%E5%AD%A6%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/.codebuddy)
- [竞赛试题/大学竞赛/美国普特南大学生数学竞赛](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E7%BE%8E%E5%9B%BD%E6%99%AE%E7%89%B9%E5%8D%97%E5%A4%A7%E5%AD%A6%E7%94%9F%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/.codebuddy)
- [竞赛试题/大学竞赛/莫斯科大学数学竞赛试题](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%8E%AB%E6%96%AF%E7%A7%91%E5%A4%A7%E5%AD%A6%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/.codebuddy)
- [竞赛试题/大学竞赛/近畿大学数学竞赛试题](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/%E5%A4%A7%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E8%BF%91%E7%95%BF%E5%A4%A7%E5%AD%A6%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/.codebuddy)
- [网络数学/数学社交平台/X数学帖子翻译汇总/mathbook](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E7%BD%91%E7%BB%9C%E6%95%B0%E5%AD%A6/%E6%95%B0%E5%AD%A6%E7%A4%BE%E4%BA%A4%E5%B9%B3%E5%8F%B0/X%E6%95%B0%E5%AD%A6%E5%B8%96%E5%AD%90%E7%BF%BB%E8%AF%91%E6%B1%87%E6%80%BB/mathbook/.codebuddy)
- [资格考试/剑桥大学数学系入学考试及解析（Step 2&3）](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/archive/pre-report-and-draft-cleanup/%E8%B5%84%E6%A0%BC%E8%80%83%E8%AF%95/%E5%89%91%E6%A1%A5%E5%A4%A7%E5%AD%A6%E6%95%B0%E5%AD%A6%E7%B3%BB%E5%85%A5%E5%AD%A6%E8%80%83%E8%AF%95%E5%8F%8A%E8%A7%A3%E6%9E%90%EF%BC%88Step%202%263%EF%BC%89/.codebuddy)


## 2026-12-03：11月6日历史台账合订与日期目录扁平化

原13份文件中的11份CSV合入既有JSON档案，保存原文件名、路径、字节数、Git blob、CSV全文及解析后的行数组。原JSON记录不变，质检记录的当前链接同步指向新档案并保留CSV原件链接。原日期子目录取消，两个保留文件采用日期前缀命名。本轮不动任何独立试题、译稿或编译源码，不更改历史质检状态。

- [2026-11-06 整目录原件](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/79bc96bc0b2cb08240c0debb2ca7a2a57f4486e0/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-06) → `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06_历史质检记录.md`、`竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-06_历史审计与校验档案.json`。


## 2026-12-03：11月7日首批12份历史CSV合订

原路径、全文、逐行数据、字节数及 Git blob 保留在 `竞赛试题/2026全球高中数学竞赛/历史批次/日期批次/2026-11-07/历史审计与校验档案.json`；质检记录中的对应链接同步修改。原始文件可由基线 `acc951d922f523d4b88b648a02768938a4fdaef7` 恢复。独立译稿、编译源码及历史质检状态不变；本批净减12个文件，目录暂保留。


## 2026-12-03：11月7日历史台账合订完成与日期目录扁平化

本轮新增归并30份CSV（14+14+2），加上前轮12份，共42份；原文、路径、字节数、Git blob及解析行完整保存，档案共59条记录。12份独立译稿（含2份压缩源码）原blob迁移至日期批次上一级，Markdown相对链接同步，日期目录取消。未重新编译，未更改历史质检状态。本轮净减少30个文件及1个目录。

- [11月7日完整归并前目录](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/d8ddfa58c38bafeb36c014ed9c3eacfe4a75894b/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-07)。


## 2026-12-03：11月8日历史台账合订完成与日期目录扁平化

45份CSV原文、路径、字节数、Git blob及解析行完整保存，档案共64条记录。5份独立译稿原blob迁移，日期目录取消。未重新编译或更改历史质检状态。本阶段净减少45个文件及1个目录。

- [完整归并前目录](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/2495cfdd155bed85bd21904a2cca00b153817899/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A5%E6%9C%9F%E6%89%B9%E6%AC%A1/2026-11-08)。


## 2026-12-03：赛事分卷历史台账合订与ONM目录扁平化

ETEAM 16份、FEMSSISA 17份、TFJM 17份、NZMO 4份、USAMTS 3份，共57份历史CSV分别合为5份统一命名的JSON档案。ONM 2份CSV合入原质检记录并改名 `ONM_历史质检记录.md`，原Romania子目录取消。全部59份CSV保存原文、原路径、原Git blob、字节数及逐行解析数据，原件通过固定提交恢复。独立数学源码、构建脚本、历史验收口径不变；未重新编译。本轮净减54个文件及1个目录。

- [整理前赛事分卷](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/efd015ff8a78ac054fd59da6dd3d95c4b5699b6f/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7)。


## 2026-12-03：早期赛事、第28轮与补充卷台账合订

早期赛事16份CSV、第28轮5份CSV、补充卷3份CSV及1份JSON，共25份原记录分别合为3份统一命名的档案；全文、路径、Git blob、字节数、逐行或原JSON数据完整保存，质检与导航链接同步。独立数学源码及压缩稿不变，未重新编译。净减少22个文件。

- [早期赛事归并前目录](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/f9b013f6db90ed76beeb84d64c1fea2c7c4fd7d0/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E6%97%A9%E6%9C%9F%E8%B5%9B%E4%BA%8B%E4%B8%8E%E5%8F%B0%E8%B4%A6)。
- [第28轮与补充卷归并前目录](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/0e2977baf0ffba0c15a0cd95701af351db47fe2d/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B)。


## 2026-12-03：RMM历史说明合订与USAMTS单轮目录扁平化

- RMM与RSME来源不同，保留两套数学正文和各自工程；纠正RMM索引误置，将旧README和翻译质检规范原文完整保留在现有README中，取消独立规范文件。未解答主文件与PDF统一为同名，正文不改。
- USAMTS单轮目录取消，历史质检记录和结构化档案增加赛事名前缀；第120轮TeX、构建脚本及JSON原Git blob迁移至赛事分卷同级，更新现行链接，历史固定提交链接不改。
- 本轮净减1个文件、1个目录；未新增数学题目，未重新编译，不改变历史验收状态。
- [整理前RMM目录](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/6d9184ae2556b51585d7be9e5bd81e199dc78426/%E6%9D%82%E5%BF%97%E8%AF%95%E9%A2%98/RMM%E5%BE%81%E8%A7%A3%E4%B9%A0%E9%A2%98%E8%A7%A3%E7%AD%94)；[整理前USAMTS目录](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/6d9184ae2556b51585d7be9e5bd81e199dc78426/%E7%AB%9E%E8%B5%9B%E8%AF%95%E9%A2%98/2026%E5%85%A8%E7%90%83%E9%AB%98%E4%B8%AD%E6%95%B0%E5%AD%A6%E7%AB%9E%E8%B5%9B/%E5%8E%86%E5%8F%B2%E6%89%B9%E6%AC%A1/%E8%B5%9B%E4%BA%8B%E5%88%86%E5%8D%B7/USAMTS)。


## 2026-12-03：伯克利1977—1979年历年试题无损合订

9份原文合订为1份，保留场次及原始内容和历史SHA，9条来源目标行号逐段校验，净减8个文件，目录暂保留。未重新编译，不改变数学质检状态。


## 2026-12-03：伯克利1980—1982年历年试题无损合订

9份原文合订为1份，保留场次及原始内容和历史SHA，9条来源目标行号逐段校验，净减8个文件，目录暂保留。未重新编译，不改变数学质检状态。


## 2026-12-03：伯克利1983—1985年历年试题无损合订

9份原文合订为1份，保留场次及原始内容和历史SHA，9条来源目标行号逐段校验，净减8个文件，目录暂保留。未重新编译，不改变数学质检状态。


## 2026-12-03：伯克利1986—1989年历年试题无损合订

8份原文合订为1份，保留场次及原始内容和历史SHA，8条来源目标行号逐段校验，净减7个文件，目录暂保留。未重新编译，不改变数学质检状态。


## 2026-12-03：伯克利1977—1989年四阶段卷再合订

四卷合为一卷，35场次正文及来源注释无损保留，35条来源映射和导航核对通过，净减3文件。未重新编译。


## 2026-12-03：伯克利1990—1994年历年试题无损合订

10份原文合订为1份，保留场次及原始内容和历史SHA，10条来源目标行号逐段校验，净减9个文件，目录暂保留。未重新编译，不改变数学质检状态。


## 2026-12-03：伯克利1990—1999年年代卷合订完成

10份独立原文与1份阶段卷合为1份，20个场次原文、来源注释及历史SHA保留，20条来源目标行号及导航核对通过，净减10文件。未重新编译。


## 2026-12-03：伯克利2000—2004年历年试题无损合订

10份原文合一，原始正文、场次、历史SHA保留，11条来源映射及10条导航核对通过，净减9个文件。未重新编译。


## 2026-12-03：伯克利2000—2009年年代卷合订完成

10份独立原文与1份阶段卷合为1份，20场次原文、来源注释及历史SHA保留，21条来源目标行号及20条导航核对通过，净减10文件。未重新编译。


## 2026-12-03：伯克利2010—2014年历年试题无损合订

10份原文合一，原始正文、场次、历史SHA保留，10条来源映射及10条导航核对通过，净减9个文件。未重新编译。


## 2026-12-03：伯克利2015—2017年历年试题无损合订

6份场次原文无损合为 `历年试题/2015-2017年历年试题.md`，全部原文、场次、历史SHA保留，6条来源映射逐段核对，6条导航同步；正文文件由42份减为37份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利2010—2019年历年试题无损合订

将两份阶段卷与2018—2019年4份独立场次无损合为 `历年试题/2010-2019年历年试题.md`，20场次原文及历史SHA保留，20条来源映射逐段核对，20条导航同步；正文文件由37份减为32份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利2020—2022年历年试题无损合订

6份场次原文无损合为 `历年试题/2020-2022年历年试题.md`，全部原文、场次、历史SHA保留，6条来源映射逐段核对，6条导航同步；正文文件由32份减为27份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利2023—2025年历年试题无损合订

6份场次原文无损合为 `历年试题/2023-2025年历年试题.md`，全部原文、场次、历史SHA保留，6条来源映射逐段核对，6条导航同步；正文文件由27份减为22份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利2020—2026年历年试题无损合订

将两份阶段卷与2026年春季独立场次无损合为 `历年试题/2020-2026年历年试题.md`，13场次原文及历史SHA保留，13条来源映射逐段核对，13条导航同步；正文文件由22份减为20份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利原版试卷无损合订与目录扁平化

6份原版试卷无损合为 `2023-2026年原版试卷（场次候选）.md`，移至考试资料根目录，取消原版试卷子目录；保留场次候选状态、全部原文及历史SHA，14条来源行号逐段核对、6条导航及6条分类链接同步；正文文件由20份减为15份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利2022—2024年参考题解无损合订

5份参考题解无损合为 `参考题解/2022-2024年试题与参考解答（场次候选）.md`，保留场次候选状态、全部原文和历史SHA，10条来源行号逐段核对、5条导航及5条分类链接同步；正文文件由15份减为11份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利参考题解无损合订与目录扁平化

将阶段卷及2025—2026年3份参考题解无损合为 `2022-2026年试题与参考解答（场次候选）.md`，移至考试资料根目录，取消参考题解子目录；保留全部8份原文、场次候选状态和历史SHA，18条来源行号逐段核对、8条导航及9条分类链接同步；正文文件由11份减为8份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：伯克利历年试题目录扁平化

5份年代卷原Git blob SHA不变，直接移至考试资料根目录，取消历年试题子目录，108条场次导航及109条来源行号链接仅更新路径，行号和正文不变。正文仍为8份，108个历年场次不变。未做数学终审或重新编译。


## 2026-12-03：哈佛1990—1993年历年试题无损合订

6份场次原文无损合为 `历年试题/1990-1993年历年试题.md`，全部原文、场次、历史SHA和10处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由122份减为117份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛1994—1996年历年试题无损合订

6份场次原文无损合为 `历年试题/1994-1996年历年试题.md`，全部原文、场次、历史SHA和5处图片引用保留，8条来源映射逐段核对，6条导航同步；正文文件由117份减为112份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛1997—1999年历年试题无损合订

6份场次原文无损合为 `历年试题/1997-1999年历年试题.md`，全部原文、场次、历史SHA和12处图片引用保留，9条来源映射逐段核对，6条导航同步；正文文件由112份减为107份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛1990—1999年历年试题无损合订

三份阶段卷无损合为 `历年试题/1990-1999年历年试题.md`，18个场次、全部原文、历史SHA和27处图片引用保留，23条来源映射逐段核对，18条导航同步；正文文件由107份减为105份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2000—2002年历年试题无损合订

5份场次原文无损合为 `历年试题/2000-2002年历年试题.md`，全部原文、场次、历史SHA和0处图片引用保留，8条来源映射逐段核对，5条导航同步；正文文件由105份减为101份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2003—2005年历年试题无损合订

6份场次原文无损合为 `历年试题/2003-2005年历年试题.md`，全部原文、场次、历史SHA和7处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由101份减为96份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2006—2008年历年试题无损合订

6份场次原文无损合为 `历年试题/2006-2008年历年试题.md`，全部原文、场次、历史SHA和0处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由96份减为91份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2000—2009年历年试题无损合订

三份阶段卷及2009年两份场次无损合为 `历年试题/2000-2009年历年试题.md`，19个场次、全部原文、历史SHA和7处图片引用保留，22条来源映射逐段核对，19条导航同步；正文文件由91份减为87份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2010—2012年历年试题无损合订

6份场次原文无损合为 `历年试题/2010-2012年历年试题.md`，全部原文、场次、历史SHA和0处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由87份减为82份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2013—2015年历年试题无损合订

5份场次原文无损合为 `历年试题/2013-2015年历年试题.md`，全部原文、场次、历史SHA和1处图片引用保留，5条来源映射逐段核对，5条导航同步；正文文件由82份减为78份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2016—2019年历年试题无损合订

6份场次原文无损合为 `历年试题/2016-2019年历年试题.md`，全部原文、场次、历史SHA和1处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由78份减为73份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2010—2019年历年试题无损合订

三份阶段卷无损合为 `历年试题/2010-2019年历年试题.md`，17个场次、全部原文、历史SHA和2处图片引用保留，17条来源映射逐段核对，17条导航同步；正文文件由73份减为71份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2020—2022年历年试题无损合订

5份场次原文无损合为 `历年试题/2020-2022年历年试题.md`，全部原文、场次、历史SHA和0处图片引用保留，5条来源映射逐段核对，5条导航同步；正文文件由71份减为67份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2023—2025年历年试题无损合订

5份场次原文无损合为 `历年试题/2023-2025年历年试题.md`，全部原文、场次、历史SHA和0处图片引用保留，5条来源映射逐段核对，5条导航同步；正文文件由67份减为63份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2020—2026年历年试题无损合订

两份阶段卷及2026年两份场次无损合为 `历年试题/2020-2026年历年试题.md`，12个场次、全部原文、历史SHA和0处图片引用保留，12条来源映射逐段核对，12条导航同步；正文文件由63份减为60份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛历年试题目录扁平化

4份年代卷原Git blob SHA不变，直接移至考试资料根目录，取消历年试题子目录，66条场次导航及74条来源行号链接仅更新路径，行号和正文不变。正文仍为60份，66个历年场次不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2008—2012年参考题解无损合订

6份参考题解原文无损合为根目录 `2008-2012年参考题解.md`，全部原文、场次、历史SHA和1处图片引用保留，7条来源映射逐段核对，6条导航同步；正文文件由60份减为55份，66个历年试题场次与27份原始题解资料单元不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2013—2015年参考题解无损合订

5份参考题解原文无损合为根目录 `2013-2015年参考题解.md`，全部原文、场次、历史SHA和1处图片引用保留，5条来源映射逐段核对，5条导航同步；正文文件由55份减为51份，66个历年试题场次与27份原始题解资料单元不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2016—2019年参考题解无损合订

4份参考题解原文无损合为根目录 `2016-2019年参考题解.md`，全部原文、场次、历史SHA和0处图片引用保留，4条来源映射逐段核对，4条导航同步；正文文件由51份减为48份，66个历年试题场次与27份原始题解资料单元不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2020—2022年参考题解无损合订

5份参考题解原文无损合为根目录 `2020-2022年参考题解.md`，全部原文、场次、历史SHA和2处图片引用保留，5条来源映射逐段核对，5条导航同步；正文文件由48份减为44份，66个历年试题场次与27份原始题解资料单元不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛2023—2026年参考题解无损合订及目录扁平化

7份参考题解原文无损合为根目录 `2023-2026年参考题解.md`，8条来源映射逐段核对、7条导航同步，1处图片引用保留；本轮27份参考题解统一为5份合订卷，原参考题解子目录取消。正文文件由60份减为38份；66个历年试题场次、27份题解资料单元不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛代数基础专题样题无损合订

6份专题样题原文无损合为根目录 `专题样题-代数基础.md`，全部原文、专题、历史SHA和0处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由38份减为33份，27个专题不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛几何与拓扑专题样题无损合订

6份专题样题原文无损合为根目录 `专题样题-几何与拓扑.md`，全部原文、专题、历史SHA和0处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由33份减为28份，27个专题不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛分析与微分方程专题样题无损合订

6份专题样题原文无损合为根目录 `专题样题-分析与微分方程.md`，全部原文、专题、历史SHA和0处图片引用保留，6条来源映射逐段核对，6条导航同步；正文文件由28份减为23份，27个专题不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛数论与应用数学专题样题无损合订

5份专题样题原文无损合为根目录 `专题样题-数论与应用数学.md`，全部原文、专题、历史SHA和0处图片引用保留，5条来源映射逐段核对，5条导航同步；正文文件由23份减为19份，27个专题不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛数学基础与抽象结构专题样题无损合订

4份专题样题原文无损合为根目录 `专题样题-数学基础与抽象结构.md`，全部原文、专题、历史SHA和0处图片引用保留，4条来源映射逐段核对，4条导航同步；正文文件由19份减为16份，27个专题不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：哈佛专题样题总卷无损合订及目录扁平化

五份中间合订卷无损合为根目录 `专题样题.md`，27个专题、全部原文、历史SHA及原有来源说明保留，27条来源映射逐段核对、27条专题导航同步；27份原始专题样题最终仅保留1份合订文件，取消专题样题子目录；正文文件由16份减为12份。全项目本轮正文文件由60份减为12份，66个试题场次、27份参考题解资料单元、27个专题均不变。未做数学终审、图片原件核验或重新编译。


## 2026-12-03：丘成桐大学生数学竞赛笔试源文件合订

丘成桐大学生数学竞赛：将6份笔试学科正文按原输入顺序无损内联至 YauMath.tex，原文及宏保持不变，逐文件反向还原校验通过，原文件 Git blob SHA 注记保留，取消 chapters 子目录。保留原 PDF、模板及图片，未重新编译或数学终审。


## 2026-12-03：丘成桐大学生数学竞赛口试源文件合订

丘成桐大学生数学竞赛：将6份口试学科正文按原输入顺序无损内联至 YauMath.tex，原文及宏保持不变，逐文件反向还原校验通过，原文件 Git blob SHA 注记保留，取消 chapters_oral 子目录。笔试及口试共12份正文全部合入主文件。保留原 PDF、模板及图片，未重新编译或数学终审。


## 2026-12-03：多伦多大学数学竞赛统一编译入口与第一批正文合订

多伦多大学数学竞赛：总卷 TorontoMathAll.tex 覆盖两旧独立入口的23个输入章节，逐入口输入顺序一致；旧入口完整内容及SHA以注释保留于总卷，主分支取消两个旧独立编译入口；5份前言与章节原文可逆内联，取消相应独立源文件。保留总卷PDF、模板及封面。未重新编译，跨项目外部引用尚未穷尽检查。


## 2026-12-03：多伦多大学数学竞赛第5—10章源文件合订

多伦多大学数学竞赛：第5—10章6份正文按原输入顺序无损内联至 TorontoMathAll.tex，原文及宏保持不变，逐文件反向还原校验通过，原文件 Git blob SHA 注记保留。保留原 PDF、模板及图片，未重新编译或数学终审。


## 2026-12-03：多伦多大学数学竞赛附录及续编合订

多伦多大学数学竞赛：第11章、附录A/B、索引及2016—2017年6份正文按原输入顺序无损内联至 TorontoMathAll.tex，逐文件反向还原校验通过，原文件 Git blob SHA 注记保留，取消 chapters 子目录。保留原 PDF、模板及图片，未重新编译或数学终审。


## 2026-12-03：多伦多大学数学竞赛续编全部合订

多伦多大学数学竞赛：2018—2023年6份正文按原输入顺序无损内联至 TorontoMathAll.tex，逐文件反向还原校验通过，原文件 Git blob SHA 注记保留，取消 chapters2 子目录；23份分章文件和两个重复独立入口均已归并，保留总卷PDF、模板、图片；未重新编译或数学终审。


## 2026-12-03：韩国、法国大学生数学竞赛正文合订及入口命名统一

韩国24章、法国4章正文分别按原输入位置原文内联至各自同名主文件，反向截取与旧正文完全相同，原文件 Git blob SHA 分别为 `6e34cf92a31698ae6f796d317294ab6f4730659d`、`d3161fe91f466ca7e0ef1771ed067965da7e3502`；取消两份 content.tex，韩国翻译进度备忘同步更新正文位置。丘成桐 YauMath.tex/pdf 和多伦多 TorontoMathAll.tex/pdf 分别改为与项目目录同名的中文文件名，四个 Git blob SHA 不变，大学竞赛导航同步更新。保留现有 PDF、模板、图像及独立来源记录；未重新编译或数学终审，法国模板已有外部图像依赖未核验，外部仓库旧链接未穷尽。


## 2026-12-03：印第安纳大学数学竞赛第一批章节合订及命名统一

前言、历史及第1—10份题目共12份按原输入位置逐字内联，原Git blob SHA注记保留，逐份反向提取一致。主文件及PDF由 IndianaMath.tex/pdf 改为与目录同名的中文文件名，PDF blob不变，大学竞赛导航同步。取消仅用于旧Windows绝对路径建目录及初始化复制模板的 _makedir.py、_setup.py（原件见父提交），保留3份独立原始试卷PDF和全部编译素材。其余39份正文保留原输入，后续分批合订。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：印第安纳竞赛题目全部合订

第11—23份题目逐字内联至主文件，共13份，逐份反向提取一致，原blob SHA注记保留；23份题目全部合订，25份解答待续。未重新编译或数学终审。


## 2026-12-03：印第安纳竞赛解答首批合订

第1—13份解答逐字内联至主文件，逐份反向提取一致，原blob SHA注记保留；其余12份解答与历史章节待续。未重新编译或数学终审。


## 2026-12-03：印第安纳竞赛全部正文合订完成并取消章节目录

第14—25份解答及补充历史共13份逐字内联至主文件，逐份反向提取一致，原blob SHA注记保留。累计51份正文（23份题目、25份解答、3份前言历史）全部内联，取消 chapters 目录，两个旧初始化脚本已于首批移除，原PDF和3份原始资料及编译素材保留。项目文件由61减至8。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：越南2017—2019年提议题及解答无损合订、印第安纳原始资料目录扁平化

越南竞赛：9份 dx2017—2019 代数、分析、解答原文按 content1719.tex 既有输入顺序逐字内联，逐份反向提取一致，原blob SHA保留，取消9份分散文件。总卷 content_all.tex 与16份旧正文的逐行初筛存在差异（包括标题、题面），未以总卷覆盖旧版本，仍保留其余历史正文，未作逐题数学终审。印第安纳竞赛：3份2024—2026年原始解答PDF逐个按原blob移动至项目根目录，中文年份文件名，取消 res_papers 子目录，文件内容不变。未重新编译，跨仓库旧链接未穷尽核验。


## 2026-12-03：基辅竞赛主入口统一及1995—2002年试题合订

前言、试题与解答两部分目录、1995—2002年试题共11份原输入按位置内联，逐份反向提取一致，原blob SHA注记保留；两部分目录后续子输入以嵌套标记可逆替换。主文件与PDF改为目录同名中文名称，PDF blob不变，大学竞赛导航同步。原始试卷、文本提取、质检脚本保留。2017—2018年原主文件没有独立解答章，未虚构补入。未重新编译或数学终审。


## 2026-12-03：基辅竞赛2003—2015年试题合订

13份历年试题按原输入位置逐字内联，逐份反向提取一致，原blob SHA保留；未重新编译或数学终审。


## 2026-12-03：基辅竞赛2016—2026年试题合订

11份历年试题按原输入位置逐字内联，逐份反向提取一致，原blob SHA保留；1995—2026年32份试题全部归并。未重新编译或数学终审。


## 2026-12-03：基辅竞赛1995—2007年解答合订

13份历年解答按原输入位置逐字内联，逐份反向提取一致，原blob SHA保留；未重新编译或数学终审。


## 2026-12-03：基辅竞赛2008—2016、2019—2022年解答合订

13份历年解答按原输入位置逐字内联，逐份反向提取一致，原blob SHA保留；未重新编译或数学终审。


## 2026-12-03：基辅竞赛全部正文合订并取消章节目录

2023—2026年4份解答原文逐字内联，反向提取一致；累计65份（32份试题、30份现有解答、前言及两部分目录3份），两份嵌套目录反向还原通过，取消 chapters 目录。2017—2018年原无独立解答章，保留原始资料，不虚构补齐。旧本地质检记录写入脚本 _memupd.py 的原文转录至此，SHA `7227da0f890a663d23284055116ee9548e9343cc`，取消独立脚本；下列历史记录不代表本轮重新编译。项目文件108减至42，原始PDF与提取文本保留。未重新编译或数学终审、外部旧链接未穷尽核验。

```python
p = r'C:\Users\zyx12\Desktop\办公汇总\CodeBuddy\编译文件\基辅国立大学数学竞赛\.codebuddy\memory\2026-08-24.md'
t = open(p, encoding='utf-8').read()
addition = '''

## 第十一批：用 3 个 code-explorer 子代理并行质检+公式溢出修复

- 用户要求用多个子代理进行全文质检（"有些明显编译的公式都在边框外"）
- 派 3 个子代理分别审查 1995-2003、2004-2013、2014-2026 批次，发现大量疑似超宽公式
- 用 PyMuPDF 编写 `_overflow_detail.py` 精确检测 PDF 中实际溢出页面（x 坐标 > 页宽-25pt）：**14 个页面有溢出**
- 根因：大量 `\\[...\\]` 显示公式块包含多行公式（用换行符分隔）但**没有用 aligned 环境也没有 `\\\\`**，LaTeX 把多行换行符当作空格，整个块变成单个超长公式，导致溢出
- 系统性修复（逐一用 aligned 拆分超长公式）：
  - p2_2010 L228-232（Gram 行列式展开）、L114-117（det B 化简）、L215、L220-222
  - p2_2012 L268-270（函数方程归纳步）
  - p2_2013 L75-79（Taylor 级数展开）
  - p2_2015 L136-139（Hermite 积分渐近）
  - p2_2016 L120-123（v'(0) L'Hospital）
  - p2_2019 L142-146（E(S_n/n)²）、L74-79（三矩阵连乘）
  - p2_2020 L130-134（e^x 展开）、L69-72（Taylor 展开）
  - p2_2021 L74-76（三矩阵连乘）、L78-80（三等式）、L142-146（r(k) 求和）
  - p2_2024 L106-113（det B 验证）
  - p2_2025 L136-139（Hermite 积分）
  - p2_2026 L120-123（v'(0) L'Hospital）
- 修复后编译 0 错误、0 缺字、**PyMuPDF 0 溢出**（所有 14 个溢出页面已修）
- PDF 仍 171 页（修复后基本无变化）
'''
t2 = t + addition
open(p, 'w', encoding='utf-8').write(t2)
print('updated')
```


## 2026-12-03：莫斯科大学竞赛主入口统一及第一层正文合订

前言和六个部分入口共7份按原输入位置逐字内联，反向提取一致，原blob SHA保留，后续嵌套输入按原顺序继续归并。主文件及PDF改为与目录同名中文名称，PDF blob不变，大学竞赛导航同步。未重新编译或数学终审。


## 2026-12-03：莫斯科竞赛第一部分试题合订

12份原试题、对抗赛、几何拓扑及圣彼得堡补充资料按原输入位置逐字内联，反向提取一致，保留原blob SHA；未重新编译或数学终审。


## 2026-12-03：莫斯科竞赛解答及分析专题合订

7份解答及4份分析竞赛正文按原输入位置逐字内联，反向提取一致，原blob SHA保留；未重新编译或数学终审。


## 2026-12-03：莫斯科竞赛主卷全部正文合订

全俄竞赛3份、讨论班2份及附录1份原文逐字内联；累计36份原文合订，六个嵌套部分反向还原通过，取消主卷 chapters 目录，主卷5个文件保留，附属题集继续独立整理。未重新编译或数学终审、外部旧链接未穷尽核验。


## 2026-12-03：贝尔科维奇题集全部现有正文合订

11份原有章节（含译者前言）逐字内联、逐份反向提取一致，原blob SHA注记保留；取消 chapters 目录，TEX/PDF统一目录同名中文名称，PDF blob不变。原第3—10章文件极短，原样保留，不声称翻译已经完成。项目16个文件减为5个。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：戈尔巴乔夫题集首批正文合订

译者前言、原前言及前10份专题源文件共12份逐字内联，逐份反向提取一致，原blob SHA保留。其余11份仍保持原编译输入。未重新编译或数学终审。


## 2026-12-03：戈尔巴乔夫题集全部正文合订并统一名称

剩余10份专题及1份答案源文件按原输入位置逐字内联，逐份反向提取一致；累计23份合订，原blob SHA保留，取消 chapters 目录。主文件及PDF改为与目录同名中文名称，PDF blob不变。make.bat 改为在本目录寻找唯一TEX入口，保留两遍XeLaTeX编译，取消固定C盘目录联接；原脚本SHA `bb1733af7bc2b5cc2a59298678bac4350aa6c4a7`，见下方原文。项目29个文件减至6个。未重新编译、未运行新脚本或数学终审，外部旧链接未穷尽核验。

```bat
@echo off
cd /d %~dp0
if exist C:\mbuild1 rmdir C:\mbuild1 >nul 2>&1
mklink /J C:\mbuild1 "%CD%" >nul 2>&1
cd /d C:\mbuild1
xelatex -interaction=nonstopmode Gorbachev.tex
xelatex -interaction=nonstopmode Gorbachev.tex
```


## 2026-12-03：剑桥STEP与法国X-ENS统一归入大学入学考试

- 剑桥STEP：`资格考试/剑桥大学数学系入学考试及解析（Step 2&3）` → `资格考试/大学入学考试/剑桥大学STEP数学入学考试`，整棵 Git 子树 `21c5bcb074353e0c2b63d614356faad3ee3b200c` 原样迁移，266份文件（含原PDF、文本提取、生成源码、模板及脚本）不变；旧目录名称只保留在历史记录。STEP脚本原有本地绝对路径依赖尚待单独修复。
- 法国X-ENS：`资格考试/大学入学考试/ENS-MathD` → `资格考试/大学入学考试/法国X-ENS数学入学考试`；原主文件 XENS_Book.tex 与正文 xens_content.tex 按原输入位置逐字合订，正文反向截取一致，原正文 blob SHA `67551bbfb17a1e86d4b5f5cf9fbba108c544f229`；主稿及PDF统一为 法国X-ENS数学入学考试.tex/pdf，原 PDF blob `99c1d22085aebeacf2d4e0f52ada833041c8ac31` 不变，独立术语表、记号表、招生简章、模板和工具保留。主稿编译命令注释同步改名。
- 根导航更新，历史归并记录中的旧路径保持原样；未重新编译、未做数学终审，跨仓库旧链接未穷尽核验。


## 2026-12-03：剑桥 STEP 全部分卷按年度无损合订

原 62 份分卷（2011、2014—2025 年，共 2,117,155 字节）按 content.tex 既有顺序归入 13 个年度 TEX 文件，逐份反向截取与原文一致，保留原文件路径及 Git blob SHA 注记，取消 papers 子目录及中间 content.tex。主入口与成品统一为 剑桥大学STEP数学入学考试.tex/pdf，PDF blob 不变。年度文件留在生成目录，不新增层级；考虑正文超过 2 MB，保留年度编辑边界，未进行单文件强制拼接。原始 PDF、两类文本提取、模板和图片保持原 blob。build.py、progress.py、qc.py 切换年度结构与相对项目路径；make_content.py 改为仅向项目外新建暂存目录生成骨架，extract.py、xml2text.py 改用 PATH 或环境变量配置 Poppler。脚本及 LaTeX 未实际运行或编译，原有字体依赖仍保留；外部旧链接未穷尽验证，未进行数学终审。原文件可由父提交恢复。

年度合订文件 Git blob SHA：
- 2011年STEP考试资料.tex：`92af3e74a61085e47fdb731b14b29ab77cf6689c`
- 2014年STEP考试资料.tex：`1a15aab928e49142e53814fd09e780278de72f50`
- 2015年STEP考试资料.tex：`5b1fe77c71143cfb3e941e786fb10e091d911559`
- 2016年STEP考试资料.tex：`60eb7af8407d6f1234978da3fde4446bb9d71867`
- 2017年STEP考试资料.tex：`a85ce5cde9937f93bac6409b7d50a50b12164cd2`
- 2018年STEP考试资料.tex：`2c4954ca0bbebe6d9d5c5ce97c3a7f11250ab8d6`
- 2019年STEP考试资料.tex：`c18e7e2a989dd403b251eb371c7a5eb7b6a251dd`
- 2020年STEP考试资料.tex：`b9c8727f4c8aa85591c2b331e87301372a9ba4d6`
- 2021年STEP考试资料.tex：`7a4f6e4643e0103ff0fc055f3b0eb01044d4b37a`
- 2022年STEP考试资料.tex：`4d8e9c29e4a1bd69970cbbb404ad1fddf518e514`
- 2023年STEP考试资料.tex：`2b746dbeb1970ad638aa440035906f15c6a0be30`
- 2024年STEP考试资料.tex：`f85a3acbec8832aea7b39174ac5aae70e0a52f79`
- 2025年STEP考试资料.tex：`ed1e7071e80323257e0313b614a05e3fdcd48195`


## 2026-12-03：X数学推文重复OCR散件首批无损合订及成品目录扁平化

扫描全部散件，识别38组完全一致的Git blob（76份原Markdown）。按既有 format=1 账号JSON格式归并：BuzzFrenzyTV 2份、Diarytells 50份、MaureenNeesp6k 10份、USDescartes 2份、chris_juravich 10份、fpmarin 2份。全部76条保留原账号、日期编号、UTF-8原文、原Git blob SHA，逐条重新计算 Git blob SHA-1 一致；相同正文的独立来源记录未删除。6个账号JSON新建，76份散件移除，净减70文件；剩余散件仍由既有 ocr_text.py 兼容读取，已有两账号JSON、生成TEX、索引及原始资料保持原样。此次非逐题语义去重。

成品目录仅有一份PDF，原样迁至 mathbook/X数学推文合集.pdf，原blob `7a087636273c605e47675c77b9db7333e32461f1` 不变，取消成品目录。build.py 和 _xls_update.py 输出路径同步，build.py 清理改用 os.remove，原质检逻辑保留。未执行编译及脚本；历史绝对路径输入、外部旧链接仍待核验。原文件可由父提交恢复。


## 2026-12-03：BuzzFrenzyTV账号OCR文本全部合订

将该账号剩余100份Markdown散件全部归入既有 BuzzFrenzyTV.json，连同上一轮已合订2份共102条，按原日期编号排序；每条保留原UTF-8正文及Git blob SHA，102条重新计算Git blob SHA-1全部一致。原散件总69,378字节，取消 BuzzFrenzyTV/ 子目录，不新增文件。新合订文件blob `59baeeaa1cd44c56e004fe52404415ea70b185c4`；原合订文件及原散件可由父提交恢复。保留全部独立来源记录、原图、生成TEX、PDF及索引；既有 ocr_text.py 支持该格式，不更改读取接口。未执行编译或生成脚本，未作数学终审，外部旧链接未穷尽核验。


## 2026-12-03：LCW872账号OCR文本全部合订

将 LCW872 账号全部108份Markdown散件按原日期编号归入同名 `LCW872.json`（format=1），原始正文共193812字节。逐份核对原树blob SHA、UTF-8字节长度，并从合订JSON重新解析计算Git blob SHA-1，108条全部一致。移除108份散件并新增1份合订，净减107文件，取消该账号散件目录；新合订blob `9c981e23975b0668f8163923272572fed2e87172`。保留所有来源编号、原图、生成TEX、PDF及索引；现有 `ocr_text.py`、`make_content.py`、`filter_cn.py` 兼容，无需修改接口。未执行编译或生成脚本，未做数学终审，外部旧链接未穷尽核验。原文件可由父提交恢复。


## 2026-12-03：MaureenNeesp6k 账号 OCR 全部无损合订

将剩余159份 Markdown 散件与既有10条合订记录按原始日期编号统一归入 `MaureenNeesp6k.json`（format=1），总计169条，正文共125770 UTF-8字节。159份散件与原树 Git blob SHA-1 及字节长度逐一比对；已有10条也校验原合订 blob 及各记录 Git blob SHA-1；重新解析新 JSON 后169条 SHA-1 全部一致，无编号冲突。删除159份散件，原合订文件就地更新，净减159个文件、1个目录。新合订blob `cc6bd45d0e3daef7399edeb54882dbefbe92e141`。除合订和此审计日志外，其他原文件 blob 保持不变。兼容既有 OCR 读取接口；未执行 LaTeX 编译、数学内容终审或外部旧链接检查。父提交可恢复全部原件。


## 2026-12-03：matheorems 账号 OCR 全部无损合订

将161份 Markdown 散件按原日期编号合订为 `matheorems.json`（format=1），正文共102040 UTF-8字节。逐份核验原树 Git blob SHA-1 与 UTF-8 字节长度，重新解析新 JSON 后161条 SHA-1 全部一致，无编号冲突。删除161份散件、新建1份同名合订文件，净减160个文件、取消1个散件目录。新合订blob `2514294d649a95be52d1099e75860e9b77a22372`。除合订和审计日志外其余原文件 blob 保持不变；沿用现有 OCR 读取格式。未执行 LaTeX 编译、逐题数学终审或外部旧链接检查。父提交可恢复全部原件。


## 2026-12-03：chris_juravich 账号 OCR 全部无损合订

将剩余407份 Markdown 散件与既有10条合订记录按原始日期编号统一归入 `chris_juravich.json`（format=1），总计417条，正文共456860 UTF-8字节。407份散件与原树 Git blob SHA-1 及字节长度逐一比对；已有10条也校验原合订 blob 及各记录 Git blob SHA-1；重新解析新 JSON 后417条 SHA-1 全部一致，无编号冲突。删除407份散件，原合订文件就地更新，净减407个文件、1个目录。新合订blob `519b80a751c3de8ebd51c3cf487c17c66e35eb8a`。除合订和此审计日志外，其他原文件 blob 保持不变。沿用既有 OCR 读取格式；未执行 LaTeX 编译、数学内容终审或外部旧链接检查。父提交可恢复全部原件。


## 2026-12-03：fpmarin 账号 OCR 分批无损合订

将 8 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 2 条与新增 8 条共 10 条。新增正文共 4258 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 8 个文件，剩余散件目录暂保留。新合订 blob `ec99206704424fb07e8402a514c5271510774a2a`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第二批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 10 条与新增 12 条共 22 条。新增正文共 6346 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `0561a50b4e9eed6c624b32cbc0a1c7a708bd846b`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第三批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 22 条与新增 12 条共 34 条。新增正文共 15838 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `b68b52779c21e3d6bedeac0af122d964a440ef74`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第四批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 34 条与新增 12 条共 46 条。新增正文共 8853 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `563058d5dbb573501eb9a7dc92a766687a729367`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第五批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 46 条与新增 12 条共 58 条。新增正文共 21410 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `96f6800d89df6dbbb14b147ab51ab90ed29140fd`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第六批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 58 条与新增 12 条共 70 条。新增正文共 15929 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `9442c637f776a31ec7c727a55a2622144e9011d3`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第七批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 70 条与新增 12 条共 82 条。新增正文共 18522 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `51466b7c31931ff2dab943d5381d07c2400a1dbf`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第八批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 82 条与新增 12 条共 94 条。新增正文共 15306 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `c3390295c3ecf4a7da20a8f2561e7ac3679a50b6`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第九批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 94 条与新增 12 条共 106 条。新增正文共 13841 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `aa6d6f62334619053f89303b482f88acb236eebe`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 106 条与新增 12 条共 118 条。新增正文共 17011 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `280c901c53235d97ca7f42c7e34aab92514c6426`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十一批无损合订

将 12 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 118 条与新增 12 条共 130 条。新增正文共 12113 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 12 个文件，剩余散件目录暂保留。新合订 blob `3d42d55a5d7860661f08c415814b7f7b5b96da7f`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十二批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 130 条与新增 13 条共 143 条。新增正文共 18034 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `ec91f0b70f5840edc9d9cbd656c1ba2fec9f013c`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十三批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 143 条与新增 13 条共 156 条。新增正文共 14245 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `1b03f264aad44cb2edb563fe44146bad42980c07`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十四批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 156 条与新增 13 条共 169 条。新增正文共 17080 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `637ca788094c4035bb05486ec0e4b578e7adf63b`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十五批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 169 条与新增 13 条共 182 条。新增正文共 15380 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `c93c669ec65b9f98d3f9364a44c077fe9300bcfa`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十六批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 182 条与新增 13 条共 195 条。新增正文共 19429 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `8a283e02f3b81ab697fa39c29fcd38cdf03e676d`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十七批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 195 条与新增 13 条共 208 条。新增正文共 15169 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `74afb6ad945f07f946a11c09da63a7aee25a1136`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十八批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 208 条与新增 13 条共 221 条。新增正文共 15324 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `5c603e7d181f47690bdcaf56d31a75e1f2a25762`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第十九批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 221 条与新增 13 条共 234 条。新增正文共 14307 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `da4f6c1cb079dd28ea6f1efc9a4538ee9806f4ba`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第二十批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 234 条与新增 13 条共 247 条。新增正文共 18578 UTF-8 字节，逐份核验原树 blob SHA-1、字节长度及合订 JSON 反向解析 SHA-1；编号无冲突。净减 13 个文件，剩余散件目录暂保留。新合订 blob `363da9b7badad8428ebb4190abbe18f7b9b222cd`。未重新编译或数学终审，外部旧链接未穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第二十一批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 247 条与新增 13 条共 260 条。新增正文共 18463 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有正文及新增正文的 Git blob SHA-1、新增字节长度、编号唯一性和合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 195 份散件目录暂保留。新合订 blob `e26a7891c7d547b785dc4529a64fa921504124eb`。本批保持原正文与编号，不作数学终审、重新编译或外部旧链接穷尽核验。


## 2026-12-03：fpmarin 账号 OCR 第二十二批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 260 条与新增 13 条共 273 条。新增正文共 16893 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 182 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `5cdcf7dae2b7598e96b3a53910336cd63466f9c6`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第二十三批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 273 条与新增 13 条共 286 条。新增正文共 16307 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 169 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `f91ab5f96b72d6282d9bc0f06924eeeed2617f93`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第二十四批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 286 条与新增 13 条共 299 条。新增正文共 20177 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 156 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `ac3deac276510130ced2edb313728203fc915465`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第二十五批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 299 条与新增 13 条共 312 条。新增正文共 16944 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 143 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `22064fcfe570222c5635b6f06a672a7648854c54`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第二十六批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 312 条与新增 13 条共 325 条。新增正文共 15442 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 130 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `b8c023229a67e572ee14ee005048a090c403c2d4`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第二十七批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 325 条与新增 13 条共 338 条。新增正文共 17760 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 117 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `14a2488b2336a54f465492cbfcbda8dbc0a5de22`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第二十八批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 338 条与新增 13 条共 351 条。新增正文共 15961 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 104 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `efb1aacdb083ddb62ad1c1cf5557e8c7063497fd`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第二十九批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 351 条与新增 13 条共 364 条。新增正文共 11565 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 91 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `e3b73039f65409631a29a6fc08c082593819b91d`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第三十批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 364 条与新增 13 条共 377 条。新增正文共 17222 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 78 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `5ddda09bbc897535197b257215b44633f7907dab`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第三十一批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 377 条与新增 13 条共 390 条。新增正文共 14668 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 65 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `2522b502d1b68374fa928a7154fc916cdd964065`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第三十二批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 390 条与新增 13 条共 403 条。新增正文共 18574 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 52 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `cfb44c3fd7d0c52b156de5fb522f04ce7c98a40d`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第三十三批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 403 条与新增 13 条共 416 条。新增正文共 18002 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 39 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `9f410546e2e11c9f53649fc4066727670c1cc712`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第三十四批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 416 条与新增 13 条共 429 条。新增正文共 17514 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 26 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `4c120f97ef1abf8336889fc9f7b70ae505a9d9b5`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第三十五批无损合订

将 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 429 条与新增 13 条共 442 条。新增正文共 22715 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 13 份散件。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `23b5a5e27dbfea9fbfdc8cfd63dd187d6efcd970`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：fpmarin 账号 OCR 第三十六批无损合订（收尾）

将最后 13 份 Markdown 散件并入现有 fpmarin.json（format=1），原有 442 条与新增 13 条共 455 条。新增正文共 25792 UTF-8 字节；核验原合订文件与原整理记录的 Git blob SHA-1、全部原有及新增正文 SHA-1、新增字节长度、编号唯一性及键名格式、JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 0 份散件，移除已无内容的 fpmarin 散件目录。保留日期_编号.md 统一键名及原文，不新增汇总目录。新合订 blob `6567f6a32daaba0fc66d6dd3708f357551244c2b`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：Diarytells 账号 OCR 正文继续无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 50 条与新增 13 条共 63 条。新增正文共 1383 UTF-8 字节。按原树 blob SHA-1 分组读取相同正文，但保留每个原始编号与完整正文；复用已验证正文 0 份，读取新增 13 个不同 blob。逐条核验原树 SHA-1、字节长度、编号唯一性及键名格式、原有及新增正文 JSON 反向解析 SHA-1。净减 13 个文件，剩余 735 份散件。不新增汇总目录。新合订 blob `d3fade87c64b14b0388277ba5213d1001dac7f98`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-03：Diarytells 账号 OCR 第二批剩余正文无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 63 条与新增 13 条共 76 条。新增正文共 1548 UTF-8 字节；逐条核验原树 SHA-1、字节长度、编号唯一性及键名格式、原有及新增正文 JSON 反向解析 SHA-1。净减 13 个文件，剩余 722 份散件。不新增汇总目录。新合订 blob `45464f3b54a0784492e8172f6bd1474e3e39a20e`。未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第三批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 76 条与新增 13 条共 89 条。新增正文共 1859 UTF-8 字节；逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 709 份散件；不新增目录。新合订 blob `dce9b8e75916cd0720e7e9c313e69e21cc5bb2b7`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第四批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 89 条与新增 13 条共 102 条。新增正文共 5459 UTF-8 字节；逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 696 份散件；不新增目录。新合订 blob `0f581a48a423f0fc7232af62124f3fe47a408dc9`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第五批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 102 条与新增 13 条共 115 条。新增正文共 2583 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 683 份散件；不新增目录。新合订 blob `083c87a9fafe7c744679c3ca177ede8ac845fb5f`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第六批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 115 条与新增 13 条共 128 条。新增正文共 2903 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 670 份散件；不新增目录。新合订 blob `012a478a841b5ef008f3fecedda106799765c557`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第七批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 128 条与新增 13 条共 141 条。新增正文共 1368 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 657 份散件；不新增目录。新合订 blob `8848d823e1c75711a8c28db2abe7c6fb0ff873bf`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第八批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 141 条与新增 13 条共 154 条。新增正文共 1466 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 644 份散件；不新增目录。新合订 blob `58d0e310d376bb3ad0a4d2a93f32a977a55fe42e`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第九批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 154 条与新增 13 条共 167 条。新增正文共 1635 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 631 份散件；不新增目录。新合订 blob `de5b452b08d0d7f2fb66e94ae02f2b9dad98aed1`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第十批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 167 条与新增 13 条共 180 条。新增正文共 1289 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 618 份散件；不新增目录。新合订 blob `b3d1b4452c722c807b29c3899fde240964e9ea81`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Diarytells 账号 OCR 第十一批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 180 条与新增 13 条共 193 条。新增正文共 1898 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 605 份散件；不新增目录。新合订 blob `3b746cc0fe777ece2342fa7e5dcf03adb0dc1193`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：大学竞赛目录及主文件统一命名（多伦多大学）

将 `竞赛试题/大学竞赛/多伦多大学数学竞赛试题/` 改为 `竞赛试题/大学竞赛/多伦多大学数学竞赛/`，同时统一主 TeX 与 PDF 文件名为 `多伦多大学数学竞赛.tex`、`多伦多大学数学竞赛.pdf`。5 个文件全部按原 blob 原样迁移，封面、模板、Logo、试题与题解无内容更改。同步修复大学竞赛 README 的目录链接和源码链接；检查根 README、竞赛总 README、根 .gitignore 及主 TeX 的显式文件依赖，未发现其他需改动的现行路径。历史归档链接不改写。原目录在本提交父版本可恢复。未执行 XeLaTeX 或穷尽外部链接核验。


## 2026-12-04：Diarytells 账号 OCR 第十二批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 193 条与新增 13 条共 206 条。新增正文共 1776 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 592 份散件；不新增目录。新合订 blob `50112ae9fc86c0ae5fc81958cff41b236b801ae8`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：四项大学竞赛目录及主文件统一命名

统一移除赛事目录和同名主 TeX、PDF 文件的冗余“试题”后缀：`莫斯科大学数学竞赛试题` → `莫斯科大学数学竞赛`；`法国大学生数学竞赛试题` → `法国大学生数学竞赛`；`近畿大学数学竞赛试题` → `近畿大学数学竞赛`；`国际大学生数学竞赛试题` → `国际大学生数学竞赛`。共迁移 313 个文件，其中 311 个文件的 blob 原样保留，仅修改莫斯科、近畿项目 README 的链接、文件名及编译示例，并更新大学竞赛总索引。目录内部相对层级不变，原始资料、题目、题解、模板及既有 PDF 不修改。已核对四个主 TeX 的显式依赖、莫斯科构建脚本和 IMC .gitignore；历史归档链接不改写。未执行 XeLaTeX 或穷尽其他仓库及外部旧链接核验。原目录在本提交父版本可恢复。


## 2026-12-04：Diarytells 账号 OCR 第十三批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 206 条与新增 13 条共 219 条。新增正文共 2493 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 579 份散件；不新增目录。新合订 blob `ee4247a3c90bd2ba48dbdb92e7e86568061d6ca8`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：网络数学取消单一子项目中间目录

取消仅包含一个子项目的 `网络数学/数学社交平台/` 中间层，将 `网络数学/数学社交平台/X数学帖子翻译汇总/` 整体迁移至 `网络数学/X数学帖子翻译汇总/`。复用原 Git tree `07d7a2c9654f71a09fe3315c685fa518387e67d4`，1561 个文件的 blob 和内部相对层级完全不变；净减少 1 个目录，文件数不变。同步更新根 .gitignore 中 3 条 OCR 缓存及扫描报告忽略规则。核对项目内 46 个 Python/BAT/PowerShell 脚本及主要 TeX 入口的旧仓库路径引用，未发现依赖该中间层的显式路径；部分脚本既有 Windows 本机绝对路径问题仍保留，未运行脚本、重新编译或穷尽外部链接。根 README 的网络数学分类链接仍有效。历史归档链接及旧路径记录保持不变。若从旧归档恢复 OCR 缓存，需在恢复旧路径后将缓存移入 `网络数学/X数学帖子翻译汇总/X_Images/_xtools/_ocr_cache/`。父版本可完整恢复原布局。


## 2026-12-04：Diarytells 账号 OCR 第十四批无损合订

将 13 份 Markdown 散件并入现有 Diarytells.json（format=1），原有 219 条与新增 13 条共 232 条。新增正文共 4502 UTF-8 字节；按 blob 去重读取 13 个新正文，但保留全部编号，逐条核验原树 blob SHA-1、字节长度、编号唯一性及键名格式、合订 JSON 反向解析后的全部正文 SHA-1。净减 13 个文件，剩余 566 份散件；不新增目录。新合订 blob `270ba4167372d16911a53663ac83379243405b1a`。原图、索引、生成源码、其他数学文件不修改；未重新编译、数学终审或穷尽核验外部旧链接。


## 2026-12-04：Konhauser Problemfest 年度源码无损合订（1993—2004）

将 12 个年度 TeX 依原载入顺序原文合订为 `历年试题与题解-1993-2004.tex`，共 12 章 120 题、原正文 153579 UTF-8 字节；各章前加入原路径及 Git blob 注释。逐章核验原树 SHA-1、字节数、题数及合订正文反向截取 SHA-1，无外部输入文件依赖或 endinput 指令。更新 main.tex 的 input 列表及 README 的年度入口，保留原年度顺序、原题号和全部解答；净减少 11 个文件。未重新编译或逐题数学终审。父提交可恢复原年度文件。


## 2026-12-04：Konhauser Problemfest 年度源码无损合订（2005—2016）

将 12 个年度 TeX 依原载入顺序原文合订为 `历年试题与题解-2005-2016.tex`，共 12 章 120 题、原正文 154862 UTF-8 字节；各章前加入原路径及 Git blob 注释。逐章核验原树 SHA-1、字节数、题数及合订正文反向截取 SHA-1，无外部输入文件依赖或 endinput 指令。更新 main.tex 的 input 列表及 README 的年度入口，保留原年度顺序、原题号和全部解答；净减少 11 个文件。未重新编译或逐题数学终审。父提交可恢复原年度文件。


## 2026-12-04：Konhauser Problemfest 年度源码无损合订（2017—2026）

将 10 个年度 TeX 依原载入顺序原文合订为 `历年试题与题解-2017-2026.tex`，共 10 章 100 题、原正文 125782 UTF-8 字节；各章前加入原路径及 Git blob 注释。逐章核验原树 SHA-1、字节数、题数及合订正文反向截取 SHA-1，无外部输入文件依赖或 endinput 指令。更新 main.tex 的 input 列表及 README 的年度入口，保留原年度顺序、原题号和全部解答；净减少 9 个文件。至此 1993—2026 年的 34 个年度散件归并为三个连续年份合订文件，取消 years 目录，合计净减 31 个文件。未重新编译或逐题数学终审。各次父提交可恢复原年度文件。


## 2026-12-04：第十八届全国大学生数学竞赛初赛试卷与解答源码无损合订

将 papers/ 和 solutions/ 内共 10 个卷别源码按原载入顺序分别合订为 `初赛试卷.tex`、`参考解答.tex`，保留五套试卷各 6 道大题及一一对应的 30 道解答、所有小问、公式和评分节点。原正文共 47395 UTF-8 字节；逐文件校验原 Git blob SHA-1、字节数、合订原文反向截取 SHA-1，30 个题面 ID 与解答 ID 顺序完全一致且无重复。更新 main.tex 和 README，封面、文档类及其他项目不改。净减 8 个文件、2 个目录。未执行 XeLaTeX 重新编译或逐题数学终审。父提交可恢复原文件。


## 2026-12-04：IMC 历史题解合排原稿无损合订（1994—2004）

将 11 个旧年度 TeX 文件归并为 `历史题解合排-1994-2004.tex`，完整保留旧题解、公式、题号与注释；原文共 194476 UTF-8 字节，各段附原路径与 Git blob SHA-1。逐文件核验原树 SHA-1 和字节数，并逐段反向截取核验。检查无外部 input/include 依赖；不改当前正式试题与题解主稿、原始 PDF 或提取文本。大学竞赛索引同步更新，净减 10 个文件。未重新编译、数学终审或穷尽外部旧链接；父提交可恢复原件。


## 2026-12-04：IMC 历史题解合排原稿无损合订（2005—2015）

将 11 个旧年度 TeX 文件归并为 `历史题解合排-2005-2015.tex`，完整保留旧题解、公式、题号与注释；原文共 227435 UTF-8 字节，各段附原路径与 Git blob SHA-1。逐文件核验原树 SHA-1 和字节数，并逐段反向截取核验。检查无外部 input/include 依赖；不改当前正式试题与题解主稿、原始 PDF 或提取文本。大学竞赛索引同步更新，净减 10 个文件。未重新编译、数学终审或穷尽外部旧链接；父提交可恢复原件。


## 2026-12-04：IMC 历史题解合排原稿无损合订（2016—2026）

将 11 个旧年度 TeX 文件归并为 `历史题解合排-2016-2026.tex`，完整保留旧题解、公式、题号与注释；原文共 224457 UTF-8 字节，各段附原路径与 Git blob SHA-1。逐文件核验原树 SHA-1 和字节数，并逐段反向截取核验。检查无外部 input/include 依赖；不改当前正式试题与题解主稿、原始 PDF 或提取文本。大学竞赛索引同步更新，净减 10 个文件。至此 33 个历史年度文件归为 3 个合订文件，取消 chapters 目录，合计净减 30 个文件、1 个目录。未重新编译、数学终审或穷尽外部旧链接；父提交可恢复原件。


## 2026-12-04：近畿大学数学竞赛原题提取文本无损合订（第03至09回）

将7份 TXT 合订为 `原始资料/历届原题提取文本-第03至09回.txt`，原正文共 42324 UTF-8 字节，逐份核验原树 blob SHA-1、字节数、合订正文反向截取 SHA-1。净减6个文件，不新增目录；原始PDF、主TeX、模板及既有编译产物不改。更新项目README；主TeX无显式TXT输入依赖。未重新编译、数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：近畿大学数学竞赛原题提取文本无损合订（第10至16回）

将7份 TXT 合订为 `原始资料/历届原题提取文本-第10至16回.txt`，原正文共 62610 UTF-8 字节，逐份核验原树 blob SHA-1、字节数、合订正文反向截取 SHA-1。净减6个文件，不新增目录；原始PDF、主TeX、模板及既有编译产物不改。更新项目README；保留第11回原文本不完整说明。未重新编译、数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：近畿大学数学竞赛原题提取文本无损合订（第17至22回）

将6份 TXT 合订为 `原始资料/历届原题提取文本-第17至22回.txt`，原正文共 43939 UTF-8 字节，逐份核验原树 blob SHA-1、字节数、合订正文反向截取 SHA-1。净减5个文件，不新增目录；原始PDF、主TeX、模板及既有编译产物不改。更新项目README。未重新编译、数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：近畿大学数学竞赛原题提取文本无损合订（第23至27回及2020特别版）

将6份 TXT 合订为 `原始资料/历届原题提取文本-第23至27回及2020特别版.txt`，原正文共 45435 UTF-8 字节，逐份核验原树 blob SHA-1、字节数、合订正文反向截取 SHA-1。净减5个文件，不新增目录；至此26份原题提取文本归并为4份，合计净减22个文件。原始PDF、主TeX、模板及既有编译产物不改。更新项目README。未重新编译、数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：基辅国立大学数学竞赛竞赛原档提取文本无损合订（2017—2022）

将6份comp原提取TXT合订为 `原始资料/竞赛原档提取文本-2017-2022.txt`，原文共 19844 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1，保留原文件名及原始标识。净减5个文件，不新增目录；19份原始PDF、主TeX、模板、现有PDF不改。主TeX无显式TXT输入依赖，更新README及迁移对应表。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：基辅国立大学数学竞赛学院及补充原档提取文本无损合订（2020—2022）

将5份mechmat、mm22ol、mm22sm原提取TXT合订为 `原始资料/学院及补充原档提取文本-2020-2022.txt`，原文共 79510 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1，保留原文件名及原始标识，不推测卷别。净减4个文件，不新增目录；原始PDF、主TeX、模板、现有PDF不改。更新README及迁移对应表。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：基辅国立大学数学竞赛英文试题与题解提取文本无损合订（2023—2026）

将7份英文原提取TXT合订为 `原始资料/英文试题与题解提取文本-2023-2026.txt`，原文共 70826 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减6个文件；基辅18份原提取文本现归并为3份，累计净减15个文件。19份原始PDF、主TeX、模板、现有PDF不改。更新README及迁移对应表。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文试题提取文本无损合订（1987—2000）

将6份原提取TXT合订为 `原始资料/原文试题提取文本-1987-2000.txt`，原文共 25405 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1，保留实际收录年份。净减5个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿均不改。更新README及extract.py：新提取集中记录至重新提取文本.json，按源PDF与正文SHA-256标识版本，不覆盖历史原文或恢复年度散件。脚本尚未实际运行或验证并发写入；未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文试题提取文本无损合订（2001—2007）

将7份原提取TXT合订为 `原始资料/原文试题提取文本-2001-2007.txt`，原文共 40028 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减6个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文试题提取文本无损合订（2008—2014）

将7份原提取TXT合订为 `原始资料/原文试题提取文本-2008-2014.txt`，原文共 34828 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减6个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文试题提取文本无损合订（2015—2021）

将7份原提取TXT合订为 `原始资料/原文试题提取文本-2015-2021.txt`，原文共 34752 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减6个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文试题提取文本无损合订（2022—2024）

将3份原提取TXT合订为 `原始资料/原文试题提取文本-2022-2024.txt`，原文共 17592 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减2个文件；30份原文试题提取文本全部归并为5份，累计净减25个文件。原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛英文试题提取文本无损合订（2000—2008）

将7份原提取TXT合订为 `原始资料/英文试题提取文本-2000-2008.txt`，原文共 29008 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减6个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛英文试题提取文本无损合订（2009—2015）

将6份原提取TXT合订为 `原始资料/英文试题提取文本-2009-2015.txt`，原文共 22571 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减5个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛英文试题提取文本无损合订（2016—2022）

将6份原提取TXT合订为 `原始资料/英文试题提取文本-2016-2022.txt`，原文共 23622 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减5个文件；19份英文试题提取文本全部归并为3份，累计净减16个文件。原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文题解提取文本无损合订（2009—2012）

将5份原提取TXT（含2012年另稿）合订为 `原始资料/原文题解提取文本-2009-2012.txt`，原文共 166692 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。另稿独立分段，不认定为重复。净减4个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文题解提取文本无损合订（2013—2017）

将5份原提取TXT合订为 `原始资料/原文题解提取文本-2013-2017.txt`，原文共 188262 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减4个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文题解提取文本无损合订（2018—2021）

将4份原提取TXT合订为 `原始资料/原文题解提取文本-2018-2021.txt`，原文共 176273 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减3个文件，不新增目录；原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：匈牙利大学生数学竞赛原文题解提取文本无损合订（2022—2025）

将4份原提取TXT合订为 `原始资料/原文题解提取文本-2022-2025.txt`，原文共 170941 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减3个文件；18份原文题解（含另稿）全部归并为4份，累计净减14个文件。三种提取文本合计67份归并为12份，净减55个文件。原始PDF、主TeX、OCR图片、旧中文稿及提取脚本均不改。更新README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC 原始资料目录统一与文件命名规范化

将 `pdf/`、`txt/` 合并为 `原始资料/`，共迁移190份文件（95份PDF、95份TXT），全部沿用原blob SHA-1，不改原文。按年份、天次、试题/题解/原档及评分标准命名，未知类型不猜测。净减1个目录，文件数不变；核查8份TeX源码未发现旧目录或原文件显式依赖，更新大学竞赛README及项目.gitignore（保留原始PDF跟踪）。历史迁移记录保持原样；外部旧链接未穷尽核验，未重新编译或数学终审。原路径可从父提交恢复。命名对应表（旧文件 → 新文件）：

- `pdf/imc1994.pdf` → `原始资料/1994-原档.pdf`（同名TXT相同映射）
- `pdf/imc1995.pdf` → `原始资料/1995-原档.pdf`（同名TXT相同映射）
- `pdf/imc1996.pdf` → `原始资料/1996-原档.pdf`（同名TXT相同映射）
- `pdf/imc1997-day1.pdf` → `原始资料/1997-第1天-原档.pdf`（同名TXT相同映射）
- `pdf/imc1997-day2.pdf` → `原始资料/1997-第2天-原档.pdf`（同名TXT相同映射）
- `pdf/imc1998-day1.pdf` → `原始资料/1998-第1天-原档.pdf`（同名TXT相同映射）
- `pdf/imc1998-day2.pdf` → `原始资料/1998-第2天-原档.pdf`（同名TXT相同映射）
- `pdf/imc1999-day1.pdf` → `原始资料/1999-第1天-原档.pdf`（同名TXT相同映射）
- `pdf/imc1999-day2.pdf` → `原始资料/1999-第2天-原档.pdf`（同名TXT相同映射）
- `pdf/imc2000-day1.pdf` → `原始资料/2000-第1天-原档.pdf`（同名TXT相同映射）
- `pdf/imc2000-day2.pdf` → `原始资料/2000-第2天-原档.pdf`（同名TXT相同映射）
- `pdf/imc2001-day1.pdf` → `原始资料/2001-第1天-原档.pdf`（同名TXT相同映射）
- `pdf/imc2001-day2.pdf` → `原始资料/2001-第2天-原档.pdf`（同名TXT相同映射）
- `pdf/imc2002-day1.pdf` → `原始资料/2002-第1天-原档.pdf`（同名TXT相同映射）
- `pdf/imc2002-day2.pdf` → `原始资料/2002-第2天-原档.pdf`（同名TXT相同映射）
- `pdf/imc2003-day1-solutions.pdf` → `原始资料/2003-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2003-day2-solutions.pdf` → `原始资料/2003-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2004-day1-solutions.pdf` → `原始资料/2004-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2004-day2-solutions.pdf` → `原始资料/2004-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2005-day1-solutions.pdf` → `原始资料/2005-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2005-day2-solutions.pdf` → `原始资料/2005-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2006-day1-solutions.pdf` → `原始资料/2006-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2006-day2-solutions.pdf` → `原始资料/2006-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2007-day1-solutions.pdf` → `原始资料/2007-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2007-day2-solutions.pdf` → `原始资料/2007-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2008-day1-solutions.pdf` → `原始资料/2008-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2008-day2-solutions.pdf` → `原始资料/2008-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2009-day1-solutions.pdf` → `原始资料/2009-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2009-day2-solutions.pdf` → `原始资料/2009-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2010-day1-solutions.pdf` → `原始资料/2010-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2010-day2-solutions.pdf` → `原始资料/2010-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2011-day1-solutions.pdf` → `原始资料/2011-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2011-day2-solutions.pdf` → `原始资料/2011-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2012-day1-questions.pdf` → `原始资料/2012-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2012-day1-solutions.pdf` → `原始资料/2012-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2012-day2-questions.pdf` → `原始资料/2012-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2012-day2-solutions.pdf` → `原始资料/2012-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2013-day1-questions.pdf` → `原始资料/2013-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2013-day1-solutions.pdf` → `原始资料/2013-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2013-day2-questions.pdf` → `原始资料/2013-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2013-day2-solutions.pdf` → `原始资料/2013-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2014-day1-questions.pdf` → `原始资料/2014-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2014-day1-solutions.pdf` → `原始资料/2014-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2014-day2-questions.pdf` → `原始资料/2014-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2014-day2-solutions.pdf` → `原始资料/2014-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2015-day1-questions.pdf` → `原始资料/2015-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2015-day1-solutions.pdf` → `原始资料/2015-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2015-day2-questions.pdf` → `原始资料/2015-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2015-day2-solutions.pdf` → `原始资料/2015-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2016-day1-questions.pdf` → `原始资料/2016-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2016-day1-solutions.pdf` → `原始资料/2016-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2016-day2-questions.pdf` → `原始资料/2016-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2016-day2-solutions.pdf` → `原始资料/2016-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2017-day1-questions.pdf` → `原始资料/2017-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2017-day1-solutions.pdf` → `原始资料/2017-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2017-day2-questions.pdf` → `原始资料/2017-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2017-day2-solutions.pdf` → `原始资料/2017-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2018-day1-questions.pdf` → `原始资料/2018-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2018-day1-solutions.pdf` → `原始资料/2018-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2018-day2-questions.pdf` → `原始资料/2018-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2018-day2-solutions.pdf` → `原始资料/2018-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2019-day1-questions.pdf` → `原始资料/2019-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2019-day1-solutions.pdf` → `原始资料/2019-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2019-day2-questions.pdf` → `原始资料/2019-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2019-day2-solutions.pdf` → `原始资料/2019-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2020-day1-questions.pdf` → `原始资料/2020-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2020-day1-solutions.pdf` → `原始资料/2020-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2020-day2-questions.pdf` → `原始资料/2020-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2020-day2-solutions.pdf` → `原始资料/2020-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2021-day1-questions.pdf` → `原始资料/2021-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2021-day1-solutions.pdf` → `原始资料/2021-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2021-day2-questions.pdf` → `原始资料/2021-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2021-day2-solutions.pdf` → `原始资料/2021-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2022-day1-questions.pdf` → `原始资料/2022-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2022-day1-solutions.pdf` → `原始资料/2022-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2022-day2-questions.pdf` → `原始资料/2022-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2022-day2-solutions.pdf` → `原始资料/2022-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2023-day1-questions.pdf` → `原始资料/2023-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2023-day1-solutions.pdf` → `原始资料/2023-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2023-day2-questions.pdf` → `原始资料/2023-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2023-day2-solutions.pdf` → `原始资料/2023-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2024-day1-questions.pdf` → `原始资料/2024-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2024-day1-solutions.pdf` → `原始资料/2024-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2024-day2-questions.pdf` → `原始资料/2024-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2024-day2-solutions.pdf` → `原始资料/2024-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2025-day1-questions.pdf` → `原始资料/2025-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2025-day1-solutions.pdf` → `原始资料/2025-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2025-day2-questions.pdf` → `原始资料/2025-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2025-day2-solutions.pdf` → `原始资料/2025-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2026-day1-questions.pdf` → `原始资料/2026-第1天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2026-day1-solutions.pdf` → `原始资料/2026-第1天-题解.pdf`（同名TXT相同映射）
- `pdf/imc2026-day2-questions.pdf` → `原始资料/2026-第2天-试题.pdf`（同名TXT相同映射）
- `pdf/imc2026-day2-solutions.pdf` → `原始资料/2026-第2天-题解.pdf`（同名TXT相同映射）
- `pdf/marking_schemes_day1.pdf` → `原始资料/评分标准-第1天.pdf`（同名TXT相同映射）
- `pdf/marking_schemes_day2.pdf` → `原始资料/评分标准-第2天.pdf`（同名TXT相同映射）


## 2026-12-04：IMC原档提取文本无损合订（1994—1998）

将7份原提取TXT合订为 `原始资料/原档提取文本-1994-1998.txt`，原文共 74752 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减6个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC原档提取文本无损合订（1999—2002）

将8份原提取TXT合订为 `原始资料/原档提取文本-1999-2002.txt`，原文共 62709 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件；15份早期原档提取文本全部归并为2份，累计净减13个文件。原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC题解提取文本无损合订（2003—2006）

将8份原提取TXT合订为 `原始资料/题解提取文本-2003-2006.txt`，原文共 74865 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC题解提取文本无损合订（2007—2010）

将8份原提取TXT合订为 `原始资料/题解提取文本-2007-2010.txt`，原文共 80516 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC题解提取文本无损合订（2011—2014）

将8份原提取TXT合订为 `原始资料/题解提取文本-2011-2014.txt`，原文共 87203 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC题解提取文本无损合订（2015—2018）

将8份原提取TXT合订为 `原始资料/题解提取文本-2015-2018.txt`，原文共 71473 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC题解提取文本无损合订（2019—2022）

将8份原提取TXT合订为 `原始资料/题解提取文本-2019-2022.txt`，原文共 76406 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC题解提取文本无损合订（2023—2026）

将8份原提取TXT合订为 `原始资料/题解提取文本-2023-2026.txt`，原文共 87612 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件；48份题解文本全部归并为6份。原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC试题提取文本无损合订（2012—2015）

将8份原提取TXT合订为 `原始资料/试题提取文本-2012-2015.txt`，原文共 11084 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC试题提取文本无损合订（2016—2019）

将8份原提取TXT合订为 `原始资料/试题提取文本-2016-2019.txt`，原文共 10805 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC试题提取文本无损合订（2020—2023）

将8份原提取TXT合订为 `原始资料/试题提取文本-2020-2023.txt`，原文共 10582 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减7个文件，不新增目录；原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：IMC剩余试题与评分标准提取文本无损合订

将2024—2026年6份试题TXT、2份评分标准TXT分别合订为 `原始资料/试题提取文本-2024-2026.txt` 和 `原始资料/评分标准提取文本.txt`，原文共 24408 UTF-8 字节，逐份核验原树blob SHA-1、字节数与反向截取SHA-1。净减6个文件；至此IMC原始95份TXT全部归并为13份，累计净减82个文件。95份原始PDF、主TeX和历史题解均不改。更新大学竞赛README。未重新编译、逐题数学终审或穷尽外部链接；父提交可恢复散件。


## 2026-12-04：普特南竞赛题解提取文本无损合订（1995—2001）

将7份年度TXT合订为 `原始资料/题解提取文本-1995-2001.txt`，原正文共84310 UTF-8字节；逐份核验原树blob SHA-1、字节数及合订正文反向截取SHA-1，净减6个文件，不新增目录。保留62份原始年度LaTeX、四份现行合订正文、三个编译入口及现有PDF；项目README同步更新。三个主TeX未显式输入原TXT；未重新编译、逐题数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：普特南竞赛题解提取文本无损合订（2002—2008）

将7份年度TXT合订为 `原始资料/题解提取文本-2002-2008.txt`，原正文共177341 UTF-8字节；逐份核验原树blob SHA-1、字节数及合订正文反向截取SHA-1，净减6个文件，不新增目录。保留62份原始年度LaTeX、四份现行合订正文、三个编译入口及现有PDF；项目README同步更新。三个主TeX未显式输入原TXT；未重新编译、逐题数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：普特南竞赛题解提取文本无损合订（2009—2015）

将7份年度TXT合订为 `原始资料/题解提取文本-2009-2015.txt`，原正文共154152 UTF-8字节；逐份核验原树blob SHA-1、字节数及合订正文反向截取SHA-1，净减6个文件，不新增目录。保留62份原始年度LaTeX、四份现行合订正文、三个编译入口及现有PDF；项目README同步更新。三个主TeX未显式输入原TXT；未重新编译、逐题数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：普特南竞赛题解提取文本无损合订（2016—2022）

将7份年度TXT合订为 `原始资料/题解提取文本-2016-2022.txt`，原正文共208468 UTF-8字节；逐份核验原树blob SHA-1、字节数及合订正文反向截取SHA-1，净减6个文件，不新增目录。保留62份原始年度LaTeX、四份现行合订正文、三个编译入口及现有PDF；项目README同步更新。三个主TeX未显式输入原TXT；未重新编译、逐题数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：普特南竞赛题解提取文本无损合订（2023—2025）

将3份年度TXT合订为 `原始资料/题解提取文本-2023-2025.txt`，原正文共83286 UTF-8字节；逐份核验原树blob SHA-1、字节数及合订正文反向截取SHA-1，净减2个文件，不新增目录。至此31份年度题解TXT全部合订为5份，累计净减26个文件。保留62份原始年度LaTeX、四份现行合订正文、三个编译入口及现有PDF；项目README同步更新。三个主TeX未显式输入原TXT；未重新编译、逐题数学终审或穷尽外部旧链接；父提交可恢复散件。


## 2026-12-04：剑桥STEP原始资料目录扁平化及命名统一

将 `PDF/`、`文本/`、`文本/xml/` 归并为单一 `原始资料/`。63份PDF、63份版式文本、63份上下标提取文本一一对应，合计189份，75926859字节，全部直接复用原Git blob SHA-1，未去重或改写原文。取消2个净冗余目录（原3个目录归为1个），文件总数不变。保留官方卷名作为关联键，统一三类文件后缀：

- `PDF/<卷名>.pdf` → `原始资料/<卷名>.pdf`
- `文本/<卷名>.txt` → `原始资料/<卷名>-版式.txt`
- `文本/xml/<卷名>.txt` → `原始资料/<卷名>-上下标.txt`

同步调整 extract.py、xml2text.py、make_content.py、qc.py 的目录及后缀引用，主TeX注释补充旧路径映射。13份年度TeX正文（含历史路径与原blob注释）、既有PDF、模板与其余项目不改；历史注释按上述规则定位，不视为当前可执行路径。创建新树后逐项核验189份目标blob及未涉及文件一致性。未实际运行Poppler、Python生成脚本、XeLaTeX或逐题数学终审，外部旧链接未穷尽核验。父提交可恢复原路径。


## 2026-12-04：STEP试题提取文本年度归档（2014年首批）

将2014年STEP 1/2/3试题的版式与上下标提取文本共6份无损归入 `原始资料/提取文本-2014.json`，原正文87437 UTF-8字节；每个原散件名作为 records 键，版本列表首项记录原Git blob SHA-1、字节数及原文。逐份核验原树及JSON解码反向校验。新增共用 text_archive.py（新增1个文件，含历史版本校验及原子写入），extract.py、xml2text.py 的批量提取写入年度归档，不重建散件；make_content.py 兼容读取已归档首版及未迁移散件。新提取结果保留不同版本，原散件尚未审计时不自动删除。主TeX补充定位规则；63份原始PDF、13份年度正文及现有成品不改。6份归1份，扣除共用脚本新增后全库净减4份。脚本尚未实际执行、未验证并发（约定单进程顺序运行）、未重新编译或数学终审；外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2011、2014及通用答题册）

将剩余2014年4份报告及解答提取文本追加至既有年度归档，同时将2011年2份与通用答题册2份分别归入 `提取文本-2011.json`、`提取文本-通用.json`。本批8份原文438996字节，新建2份归档，净减6个文件。2014年归档原有6份与新增4份均逐项反向校验；63份PDF、年度正文、生成机制及其他项目不改。原始路径作为记录键，未运行Python脚本、重新编译或进行数学终审，外部旧链接未穷尽验证；父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2015年）

将12份版式及上下标提取文本无损归入 `提取文本-2015.json`，原正文436027 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减11个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2016年）

将12份版式及上下标提取文本无损归入 `提取文本-2016.json`，原正文587610 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减11个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2017年）

将12份版式及上下标提取文本无损归入 `提取文本-2017.json`，原正文441800 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减11个文件。原有空文本记录（2017_STEP_MarkScheme-上下标.txt）保留为零字节，不视为成功提取；待从原PDF重新提取。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2018年）

将12份版式及上下标提取文本无损归入 `提取文本-2018.json`，原正文558682 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减11个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2019年）

将12份版式及上下标提取文本无损归入 `提取文本-2019.json`，原正文585574 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减11个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2020年）

将12份版式及上下标提取文本无损归入 `提取文本-2020.json`，原正文561643 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减11个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2021年）

将8份版式及上下标提取文本无损归入 `提取文本-2021.json`，原正文351054 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减7个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2022年）

将8份版式及上下标提取文本无损归入 `提取文本-2022.json`，原正文390344 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减7个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2023年）

将8份版式及上下标提取文本无损归入 `提取文本-2023.json`，原正文389100 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减7个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2024年）

将8份版式及上下标提取文本无损归入 `提取文本-2024.json`，原正文366928 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减7个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。


## 2026-12-04：STEP提取文本年度归档（2025年）

将8份版式及上下标提取文本无损归入 `提取文本-2025.json`，原正文776088 UTF-8字节；逐份校验原树blob SHA-1、字节数及JSON反向解码。净减7个文件。原始PDF、年度LaTeX正文及其他项目不改，不新增目录。采用既有年度归档与读写机制；未实际运行Python生成脚本、重新编译或逐题数学终审，外部旧链接未穷尽验证，父提交可恢复散件。至此126份既有提取文本全部归入14份年度及通用归档，含既有2017年零字节记录，未将其计为有效提取。
