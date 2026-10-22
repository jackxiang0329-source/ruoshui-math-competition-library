# 项目长期记忆

## 项目：莫斯科大学数学竞赛试题集（中文编译本）

- **目标**：把 `原版内容\数学竞赛\莫斯科大学数学竞赛试题` 下的俄文竞赛资料译成中文，
  用 elegantbook 模板排成中文图书。
- **工作区**：`莫斯科大学数学竞赛试题\`；主文件 `MoscowMath.tex`，正文在 `chapters\`。
- **模板来源**：参照 `编译完毕\竞赛试题\基辅国立大学数学竞赛`（同为 elegantbook、同款封面/Logo）。

## 排版与工程约定

- 编译：`python C:\Users\zyx12\.codebuddy\skills\0801mathskill\scripts\compile_verify.py MoscowMath`
  （XeLaTeX 编两次 + 错误/Missing character 检查）；再用
  `check_overflow.py MoscowMath.pdf 40` 检查溢出。要求：0 错误、0 缺字、0 溢出。
- 收尾：删 `*.aux/.log/.out/.toc/.bcf/run.xml/pass*.log`（脚本 `msu_work/cleanup.py`、`cleanup2.py`），
  工作区只留 `MoscowMath.tex`、`MoscowMath.pdf`、`chapters/`、`elegantbook.cls`、`cover.jpg`、`logo-blue.png`。
- 当前规模：**81 页，六部分**（详见 `2026-09-01.md`）。六部分：一 试题、二 解答与提示、
  三 莫斯科大学分析奥林匹克试题（2007--2026，题答分离、原文献仅试题）、四 全俄、
  五 讨论班专题、六 附录竞赛论文。
- 素材目录（`原版内容\数学竞赛\莫斯科大学数学竞赛试题`）已按
  「两位序号\_机构\_内容\_年份\_性质」统一重命名，编号 01--11（详见 `2026-09-01.md`）。
  新增素材请沿用同一命名规则，并同步更新正文与目录。
- 俄文（西里尔）文字一律用 `\rus{...}` 包裹（字体 Times New Roman），否则 elegantbook 的
  TeXGyreTermesX 会缺字。
- 人名首次出现给出中文译名，必要时附俄文缩写（如 В.\,И.~博加切夫）。
- 原文献的笔误/省略，中文版按数学正确性订正并以「译注」说明，不臆补解答。
- 章节命名：试题 `p1_<年份>.tex`，解答 `p2_<年份>.tex`，由 `part1.tex` / `part2.tex` 汇总。

## 环境要点

- `execute_command` 无法可靠处理中文路径 → 脚本一律放在
  `C:\Users\zyx12\AppData\Local\Temp\msu_work\`（纯 ASCII），中文路径写在脚本内。
- 编译中文路径项目时，`.ps1` 中的中文会乱码 → 先用 `cmd /c mklink /J C:\mbuild "<中文项目路径>"`
  建 ASCII 联接，再 `cd /d C:\mbuild && xelatex -interaction=nonstopmode MoscowMath.tex`（编两次）。
  校验：日志里搜 `LaTeX Error` / `Undefined control sequence` / `Emergency stop` / `Missing character`
  / `Overfull` / `Underfull`。
- 扉页（line 58）出现的 `Missing character: There is no ... in TeXGyreTermesX` 属**误报**：
  俄文经 `\rus{}` 走 Times New Roman，实际已正确渲染（文本提取可验证），可忽略。
- 俄文数学 PDF 的提取/OCR 方案见 `2026-09-01.md`。

## 俄语数学文献翻译常见坑（实战沉淀，2026-09，供后续降难度）

### A. 字体与渲染（最关键）
- 凡西里尔字母必须 `\rus{...}` 包裹，走 Times New Roman；否则 elegantbook 默认 TeXGyreTermesX
  缺西里尔字，显示为方块/空白。
- 扉页等人名处的日志 `Missing character: There is no ... in TeXGyreTermesX` 是**误报**——
  文字已通过 `\rus` 正确渲染（用 PDF 文本提取可验证），勿被该告警误导而反复“修”。
- 人名缩写点用 `\,` 细空格 + `~` 防换行：`В.\,И.~博加切夫`。

### B. 术语与译名对照
- 机构/赛事：олимпиада=奥林匹克；Всероссийская олимпиада=全俄（数学）奥林匹克；
  Петербургская=圣彼得堡；математический бой/бои=数学战斗（数学擂台）；кружок=讨论班；
  олимпиада по математике=数学奥林匹克。
- 高频缩写：т.е.=即(that is)；и т.д.=等等；и т.п.=诸如此类；напр.=例如；см.=见/参见；
  др.=其他；п.=пункт（条/款）；задача=题；решение=解答；указание=提示；ответ=答案。
- 数学词：непрерывный=连续；дифференцируемый=可微；выпуклый=凸；симметричный=对称；
  собственное значение=特征值；собственный вектор=特征向量；сопряжённый=共轭；
  ортогональный=正交；сходимость=收敛；ряд=级数；интеграл=积分；производная=导数；
  предел=极限；множество=集合；отображение=映射；гомеоморфизм=同胚；изоморфизм=同构。
- 人名：首现给中文译名+俄文缩写；父称缩写（И. 等）照写。

### C. OCR / PDF 提取坑
- 扫描件、法文/俄文题优先用 **GLM-OCR（智谱大模型）**；普通 OCR 对斜体俄文+公式混排易错。
- 字母-数字混淆高发：о/O↔0；з↔3；у↔4；х 与拉丁 x 同形但读音不同；в↔8（手写体偶见）；т↔т。
- 西里尔易混：ш/щ；и/й；л/и；ё 常被写作 е，需按语义判断。
- 符号：∫ 与字母；∑ 与 E/Σ；∏ 与 Π；绝对值/范数 ‖·‖ 与 ||、与俄文 Ⅱ；
  √ 与 √；约等号 ≈ 与 ~（俄文常把“近似”写作 ≈）。
- 矢量 PDF 几何图用 `page.get_drawings` 提取坐标零误差转 TikZ，比目测重建保真。
- 多栏/双栏公式与正文交错时，OCR 可能把上下栏错位拼接，需对照原页人工复核。

### D. 体例与订正
- 原文献笔误/省略：中文版按数学正确性订正并加「译注」说明，**不臆补**解答。
- 收尾体例如 `\begin{flushright}（原文献仅给出试题，未附解答。）\end{flushright}`。
- 俄文条/款 п. 对应中文“题/款”；保持与源 PDF 题数一致（曾逐页核对分析奥林匹克 19 年度题数吻合）。

### E. 核对/QC 陷阱（降低后续难度）
- `read_file` 行号前缀 `N:` 会与公式首字符 `=` 拼接成 `N:=` 的视觉假象，
  曾误判 vseros 推导链大量误用 `:=`；实际全书 `:=` 均为“记/令/设 …:=…”的正确定义记号。
  核对公式遇 `N:=` 务必先确认是行号还是真 `:=`。
- 中文路径编译：`.ps1` 内中文乱码 → `mklink /J C:\mbuild "<中文项目路径>"` 后 `xelatex` 两次；
  `compile_verify.py` 在本机 GBK 控制台因打印 `⚠`(U+26A0) 抛 UnicodeEncodeError 退出，
  故改用直接 `xelatex` + 查 log（搜 LaTeX Error / Undefined control sequence / Emergency stop /
  Missing character / Overfull / Underfull），再用 `check_overflow.py MoscowMath.pdf 40` 验溢出。
