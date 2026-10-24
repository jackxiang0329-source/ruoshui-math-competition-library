# 长期记忆 —— mathbook（《X 数学推文合集》）

## 项目结构与流水线（生成/ 目录）
1. `文本/<账号>/<编号>.md`：GLM-OCR 识别出的 Markdown（题面与公式混排，`$$...$$` 独立公式、`$...$` 行内公式，OCR 噪声多）。
2. `filter_cn.py` → `_entries_cn.tsv`：筛掉中学数学与基础微积分（score>=2 保留；3243 条留 2433 条）。
3. `make_content.py` → `accounts/<账号>.tex` + `content.tex`：文本转 LaTeX（含数学清理、HTML 表格结构化、超宽公式 adjustbox 缩放、译文回填）。
4. `build.py`：复制为 `_main.tex` → xelatex 两遍 → 输出 `成品/X数学推文合集.pdf` → 写 `_build_report.txt`（错误/缺字/Overfull）→ 清理 `_main.*`。

## 翻译
- 译文缓存 `生成/_tr_cache.json`（键 = `make_content.py` 里 masked 后的原文片段，值 = 中文；空串表示删行）。
- 补译流程：`make_content.py` 把未命中片段写入 `_todo.tsv` → `_todo_split.py` 分流 → `_rule_translate.py`（短句规则）→ `_mkbatch.py` 切批 → `_run_translate.py` 批量翻译 → `_merge_tr.py` 合并缓存。
- **模型凭据**：`~/.codebuddy/mcp.json` → `mcpServers["GLM-OCR MCP"].env.GLMOCR_API_KEY`；接口 `https://open.bigmodel.cn/api/paas/v4/chat/completions`，其中 **`glm-4-flash` 免费可用**（air/plus/long 均提示余额不足）。

## 排版经验（elegantbook + XeLaTeX）
- 独立公式防溢出用 `\begin{adjustbox}{max width=\linewidth}$\displaystyle …$`（**不要**用 `\resizebox{\linewidth}`：会把窄公式放大）。
- 提高 `\tolerance=2500`、`\emergencystretch=8em` 可把段落级 Overfull 从 50 降到 3。
- `§`、`①-⑳` 用 `\mbsym`（内部切到 SimSun）；`′ ∬ ∭ ∮` 等换成 `\ensuremath{\iint}` 之类；阿拉伯文/Ng 一律删。
- 缺字自查：`Select-String _pass2.log -Pattern 'Missing character'` 应为 0。

## 踩坑不变量（都是踩过才知道的，改动前先看这里）
- **逐行删行的兜底必须放行环境骨架行**：`LATEX_JUNK` 的 `\begin{center}` 也匹配 `center`，
  我的"出口兜底"曾把 7449 组 `\begin{center}`/`\end{center}` 一起删掉，独立公式退化成段落内联盒，
  形成跨 100 行的巨型段落 → Overfull 7→448、页数 858→576。现在用 `SCAFFOLD` 白名单放行。
- **`re.sub` 的"替换模板"与"lambda 返回值"反斜杠语义不同**：模板里 `\\` = 一个 `\`，
  但 lambda 返回值是字面量，写 `r"\\operatorname{arccot}"` 会落下 `\\operatorname`，
  数学模式下 `\\` 是换行 → 上百个 `Missing } inserted`、文档中止（100 错上限）。
- **不要删 array/matrix 里的 `\\`**：行内公式"`\\` 一律删"的老逻辑会连 `array` 的行分隔符一起删，
  加上 OCR 常丢 `\\` → 一行 `&` 多于列数 → `Extra alignment tab`。现有 `fix_array_rows` 按列数补行。
- **`\not` + 普通字母**会被 LaTeX 拼成不存在的 `\ng`（数学字体无字形，报缺字 ŋ）→ 删 `\not`
  （用 `(?![A-Za-z])` 避免误伤 `\notin`）。`\textcircled` 在数学模式无效 → 套 `\text{}`（逆序断言保幂等）。
- **`_run_translate.py` 不要用于超长片段**（OCR 残缺的整段表格 blob，几千字）：
  模型会截断（4000 字 → 一句话），写入缓存即丢内容。这类内容走**结构性处理**：
  按 `> >` 拆行 + 术语表 `TABLE_TERMS`/`EN_PHRASES` 确定性对照 + `NOISE_LINE` 删界面残留。
- **字体连字不要动**：`TeXGyreTermesX` 自带 fi/fl 连字，PDF 复制出 `ﬁ`（仅影响检索）。
  `\setmainfont{...}[Ligatures=NoCommon]` 会换掉 newtx 整套度量（858→576 页），代价太大，已放弃。
- **诊断先看日志**：`_pass3.log` 里 `Missing character` 前常有 `Command \X invalid in math mode on input line N`，
  配合"回溯最近打开的 `accounts/*.tex`"即可定位（警告本身不带文件名）。

## "排不出来的公式块"处理范式（`_bad*_blocks.txt` / `_fix_blocks.json` / `_skipped.tsv`）
- **判定标准只有一个：书内编译**。单块 standalone 编译（把块塞进最小文档）**不是可信判据**——
  实测 10 块单独通过、书内全崩：很长的公式块落在 `entrybox`（`breakable` tcolorbox）里时，
  日志先 `Package tcolorbox Warning: Using nobreak failed`，再 `Runaway argument? $\displaystyle ...`
  + `Forbidden control sequence ... \__tl_tl_head:w`，文档中止。`adjustbox` 加 `max totalheight` 对它无效。
- **LaTeX 每遍最多报 100 错** → 一次只暴露一个坏块。收敛流程：
  `_reblack.py`（从 `_pass*.log` 的 `accounts/X.tex:行号` 往上找最近的 `% MB:` hash，写回 `_bad_blocks.txt`）
  → **必须重跑 `make_content.py`**（黑名单只作用于生成阶段，否则编译的还是旧 tex）
  → `build.py --passes 1`（约 4 分钟，够查错）→ 再查，直到 0 错 → 最后跑完整 3 遍。
- `% MB:` 标记是 **5 个字符**：取 hash 用 `s.split(':', 1)[1]` 或 `s[5:]`；写 `s[6:]` 会少一位，黑名单永不命中。
- `_fix_blocks.json`（hash → 修正后的原始 body）：`display_lines` 先按**原始** body 的 hash 查覆盖表，
  命中则用修正后的 body 重排（新 hash 自然不在黑名单里）。`_recover.py` 用"补/删花括号 + 编译验证"生成它。
- **原图已不在本地**：`c:\MathTrans\downloads\<账号>\` 只有 `metadata.json`/`archive.sqlite3`，
  0 张图片 → 残缺块无法回原图重转写，只能机械修复或如实登记（书末"识别异常条目一览"按页交叉引用）。

## 全量质检与公式排版范式（2026-09-23）
- **`qc_full.py` 是全量逐行质检器**（3 秒扫 2.7MB）：解析成 节→条目→元素（正文行/公式块），
  逐行跑全部规则，**所有命中**写 `_qc_full.tsv`，控制台只打印分类计数。用户明确要求"不要抽检"时用它。
  - 写逐行扫描的 while 循环：**每条分支都必须 `i += 1`**（漏了会死循环挂死质检器）。
  - 正则禁用嵌套量词（`(?:[A-Za-z]{2,}[ ,.'-]+){1,}` 在长行上指数回溯）；切片 `s[i:]` 在循环里是 O(n²)。
  - 英文判定要收紧：命中常见虚词表 / CamelCase / 超长小写串才算英文，否则 `\int u dv`、拼合噪声全误报。
- **公式对齐**（用户最在意的一条）：多行公式必须 `rows_to_env()` **显式写 `\\`**（数学模式换行＝空格，
  只堆源码换行会让整串公式挤成一行），并在**第一个顶层关系号前插 `&`** 升级成 `aligned`（按 =、<、≈、⇒ 对齐）。
  长链按 `chain_split(limit=52)` 贪心拆行；单列 `array{l}` 推导剥壳升级 aligned；表格/cases/含环境的块不动。
- **四处"假行分隔/假对齐点"**：花括号内、环境内、`\left...\right` 组内、**`[...]` 可选参数内**
  （`\xrightarrow[R \to \infty]{}` 里的 `\\` 被当行分隔会报 `Misplaced \cr` 并让整份文档中止）。
- **序号**：`\subsection*` 按日期小节内顺序重编（001,002,003…）；`\label` 仍用 md 文件名，
  所以交叉引用和异常一览的页码回指不受影响（异常一览用 `DISPNUM` 取显示号）。
- **英文残留**用确定性术语表清洗：`MATH_EN_GLOSSARY` + `EN_GROUP`（只替换 `\text|mathrm|textrm|operatorname`
  组内；换成中文后必须改 `\text{}`，罗马字体无汉字字形）+ `MATH_BARE_EN`；作者署名日期用 `zh_author()`。

## 外部质检清单的处理范式（2026-09-23）
- **先核实、再动手**：外部清单（如用户给的 xlsx）常基于**旧版产物**。拿清单逐条对当前 tex/PDF 跑一遍
  统计（`_verify.py`/`_locate.py` 之类），把"清单说"与"当前实际"分列，只改仍然存在的。
  本轮 46 条"未翻译英文"里绝大多数其实已修。
- **链接核验不要裸搜 `/URI`**：PDF 1.7 用对象流压缩，字节里搜不到（实测 0 匹配但链接在）。
  可靠办法：`pdftohtml -xml -i -stdout | grep href`。
- `hyperref` 由 elegantbook 载入，追加设置只能用 `\hypersetup{}`（`\usepackage[...]{hyperref}` 会 option clash）。
- 中文若落在 `\mathrm{}`/`\texttt{}` 等拉丁字体里 → `Missing character: There is no 年 in font ntx-...`。
  `gloss_math_en` 必须处理"内容未变但含中文且命令不是 `\text`"的情形。
- 改 xlsx（无 pandas/openpyxl 时）：直接改 zip 内 `xl/worksheets/sheetN.xml`；**注意 XML 可能带 `x:` 命名空间前缀**。

## 已交付指标（2026-09-23）
`python make_content.py && python build.py` → **1027 页 · 错误 0 · 缺字 0 · Overfull 0 · Underfull 31**；
`成品/X数学推文合集.pdf`。全量质检（`qc_full.py` → `_qc_full.tsv`）残留 820 条，主要是
`ROW_EN_PROSE` 324（多为数学里的伪英文误报）、`ROW_MULTI_REL_LONG` 228（行本就够短）、
`ROW_TEXT_EN` 198（零星英文术语）。页数由 858 增到 1027 是预期结果（公式拆行对齐，不再缩放）。

## 当前交付指标（2026-09-22）
`python make_content.py && python build.py` → **858 页 · 错误 0 · 缺字 0 · Overfull 0 · Underfull 32**；
`成品/X数学推文合集.pdf`。正文未翻译英文散文 0 行（残留仅 3 处专名/引文）。
遗留：`_skipped.tsv` 里 **23** 处 OCR 括号错位、书内排不出来的公式块（已按页交叉引用列出）。
本轮另加两个通用数学修复：`\\` 后紧跟 `[` 需断开（否则被当可选长度参数）；
参数自带花括号的双脚本 `^{a}^{b}`/`_{a}_{b}` 需括号感知合并。

## 踩坑不变量（第二轮，2026-09-24 新增）
- **清洗用的"删字符"正则绝不能碰数学关系号**：`ANGLE_RUN = re.compile(r"[<>]{1,}")` 本意是清 HTML 标签，
  结果把全书**所有** `<` `>` 关系号删掉（`\delta>0` → `\delta 0`、`x>1\Rightarrow y<2` → `x 1\Rightarrow y 2`），
  严格不等式的关系号整体消失——用户反映"很多数学题是错的"的一大来源。
  现规则只匹配真标签：`</?[A-Za-z][^<>]{0,60}>|<[A-Za-z/][^<>]{0,60}/?>|<[<>]>|&lt;|&gt;`
  （`&lt;`/`&gt;` 还原成 `<`/`>`），修复后 PDF 里恢复 444 个 `>`、852 个 `<`。
  **教训：写"清理噪音"的规则时，先想清楚它会不会误伤数学内容；任何 `<`/`>`/`&`/`%` 级别的通配都要小样本单测。**
- **md 里一个公式必须写在同一行**：`$$...$$` 里换行会被管道当成两段/两行拆开，导致
  `\left(` 与 `\right)` 分家（实测 `Missing \right. inserted` + `Extra \right.`，2 个编译错误）。
- 推导块末端的"空关系行"（只有 `& =`）来自 OCR 截断，已在 `display_lines` 里过滤
  （把 `\\ & = + -` 和空白去掉后为空即丢弃）。

## 版式规则（用户 2026-09-23 明确，冲突时的裁决）
- **题面（试题）保持居中**；其余按外部质检规范：短公式与说明**同行**（左对齐）、
  多步短推导合并成一个 aligned、长推导在关系号处对齐、最终答案可单独居中（每题 1–2 处）。
  背景：第二轮质检说"居中过多"（单行居中块 4760、居中:左对齐 5.15:1），而用户此前要求
  "单行公式要居中"——裁决是**只有题面例外**。改完后比例 2.47:1、Underfull 1296→33、页数 1206→1181。

## 用户偏好
- 不要绕道做"定位/诊断"式的长流程，直接改文件、快速出结果；但**明确要求"逐行检测、不要偷懒"时**，
  要用脚本做全量统计（命中页数/行数）再改，不能只改看得见的一处。
- 成品要：全中文、排版紧凑整齐、无源码泄漏、无越界、公式大小与对齐统一。
- 关注点先后：① 有没有翻译 ② 排版美不美观 ③ 有没有错乱。
- 要求过的产物形态：目录（章 + 条数 + 页码）、条目分区框、来源链接、来源与体例说明章节。
