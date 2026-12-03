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
