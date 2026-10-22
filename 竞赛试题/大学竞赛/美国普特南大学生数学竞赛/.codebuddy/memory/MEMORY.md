# 项目长期约定：美国普特南大学生数学竞赛（中译本）

项目根目录：`c:\Users\zyx12\Desktop\办公汇总\CodeBuddy\美国普特南大学生数学竞赛`
- `chapters/`：中译稿（`p20XX.tex` 试题、`s20XX.tex` 解答）
- `prob_tex/20XX.tex`、`res_tex/20XXs.tex`：英文原档（只读，校对基准）
- 主文件：`PutnamFull.tex` / `PutnamMath.tex` / `PutnamProblems.tex`

## 已由 team-lead 裁决并全队执行的规则（2026-09-03）

1. **`\section*{}` / `\label{}` / `\pageref{}` 禁令的判据**：禁止的是*改写或删除这些命令本身、改动标签名*；**不禁止**排版修复。
   - 判据：看 `\label` 与「（见试题第 `\pageref{…}` 页）」是否**被挤进正文句子中间**（会造成渲染缺陷）。若是，允许修复：三个命令逐字节保留，只把解题者署名移入正文开头、把标签与「见试题第…页」还原到小节标题行。
   - 若标签已整洁排在小节头行尾、只是署名夹在中间，则不动。

2. **订正原档笔误**：在被改的句子/公式后紧跟「（译注：原文作 X，应为/已订正为 Y。）」。无十足把握的疑似笔误**不臆改、不加译注**，仅上报存疑。
   - 2026-09-03 已全书统一：87 处译注全部为前缀式 `（译注：原文……。）`，无 `\emph{}` 包裹、无「原文此处/原稿/原档」字样、无后缀「——译注」。

3. **术语**（全书统一）：
   - squarish → 「近平方的／近平方整数」（不要译成「平方的」，易与完全平方数混淆）
   - commutant → 「交换子」（**不是**「换位子群」，后者是 derived subgroup）
   - Pfaffian → 「普法夫行列式」
   - orthocenter 垂心 / circumcenter 外心 / centroid 重心 / incenter 内心；if and only if 当且仅当；without loss of generality 不失一般性；telescoping series 裂项级数；partition 划分；permutation 置换；expected value 期望；determinant 行列式；eigenvalue 特征值；bijection 双射；convex 凸；lemma 引理；corollary 推论

4. **标点与标题**：一律全角中文标点。解法标题统一为「解法一：」「注：」「变体：」「重述：」（Reinterpretation）。1995–2002 为早期整理版，保留「第一解：」「第二解（某某提供）：」「另一解法：」等原始形态，不做跨年代强行统一。

5. **文献出处与 URL 必须完整保留**（`\url{...}`）；原档 Remark 中大量带 OEIS / AoPS / 期刊卷期页码，是最易漏译的部分。

## 分工

- qc-c：2011–2018；qc-a：1995–2002；qc-b、qc-d：其余年份。

## 工具经验

- 本工作区**中文检索不可靠**：`Select-String` 与 ripgrep 对中文模式会返回 0 命中。核对中文改动须用 `read_file`。
- 校验 LaTeX 配对：用 PowerShell 统计每文件 `{`/`}` 是否相等、`$` 计数是否为偶数；正常文件应为 12 个 `\section*{}`、12 个 `\pageref{}`（`\label{}` 可能多于 12，因含 `\label{eq:...}` 等式标签）。
- **elegantbook 定理计数器**：tcolorbox 定理环境（lemma/theorem 等）计数器名为 `tcb@cnt@lemma` 等，重置须写 `\makeatletter\setcounter{tcb@cnt@lemma}{0}\makeatother`，不能直接 `\setcounter{lemma}{0}`。
- **术语统一**：全书用「可微」不用「可导」；「原文作」不用「原文此处作/原稿/原档」。
