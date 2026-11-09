# 第88轮｜2026 NZMO 第一轮、第二轮疑题/版权/编译日志

## 官方源与授权
- R1：https://www.mathsolympiad.org.nz/competitions/nzmo/files/problems.php?round=1&year=2026（3页，题面PDF物理页2–3，第1–5题第2页，第6–9题第3页）
- R2：https://www.mathsolympiad.org.nz/competitions/nzmo/files/problems.php?round=2&year=2026（2页，题面第2页，1–5题）
- 主办方发布公告（2026-10-27）：https://mathsolympiad.org.nz/news/?article=155
- 主办方许可说明：https://www.mathsolympiad.org.nz/resources/ ，所有NZMOC发布的非保密资源按CC BY 4.0许可公开使用，须署名。
- 署名：New Zealand Mathematical Olympiad Committee（NZMOC），中文翻译/排版：三千弱水杂谈。本译文按CC BY 4.0许可发布。
- 未复制Jane Street赞助商标志，避免非必要第三方商标再版。

## 精确核查
- R1 9题、R2 5题，全部基于官方PDF图片核验，未使用答案。
- R1 Q3网页文字层将∛2误作√32；实际官方PDF图片明确是三次根式\sqrt[3]{2}；已使用三次根式。
- R1 Q5提取文字层的分式、括号和换行错乱，已按官方PDF原图重排为三个方程（右端4，1，-1）。
- R1 Q7原图确为4×3个顶点的网格，蓝色边分别为左侧下段、内侧第二竖线的上段、顶边最右段；蓝色斜线经过中间顶点但该点不计作穿边。已逐条重绘。TikZ保留组合与入射关系，不声称像素级复制原图。
- R2 Q3三个四次幂与7/4已核对。R2 Q4空集积、两个不同子集产生15/2的例子已经完整保留。
- 未新增原卷没有的假设或隐含限制；若原题可能有定义域歧义，保持原文意义。

## 原始PDF本地可读取性
- 已经通过网页PDF查看器打开原卷并直接检查R1第2、3页和R2第2页的图像。
- 本地直接下载原PDF没有成功，**没有官方原PDF字节哈希**。
- 中文TeX/PDF的构建、题号完整性、边界以及链接检查基于可读本地文件执行。

## 严格去重边界
- 对本地现存第69至87轮TeX/CSV全局搜索NZMO / New Zealand Mathematical Olympiad / 新西兰数学奥林匹克未命中；GitHub搜索亦无匹配，但不能代替全仓库历史源码穷尽审计。
- 故14题为本轮实际新译，*跨全部43套历史试卷的严格净新增*仍须回填原始目录与最终去重。
- 原50套完成数与剩余数暂不能用未经审计37套直接声称完成。

## 遗留问题（与本轮新西兰原卷无关）
- 南非FEMSSISA Grade 10第17题的破损公式；Grade 12尚待逐题中文录入和终核。
- 墨西哥OMM第4级第15题蜘蛛网图、USAMTS第一轮第4题半圆图待精确重绘。
- 法国Rennes / Asie官方原卷仍未取得完整核验材料。

## 本轮产出与编译
- R1：完整9题译录，XeLaTeX连续两遍成功，中文PDF共2页。
- R2：完整5题译录，XeLaTeX连续两遍成功，中文PDF共1页。
- 源PDF标题及所有14个题号已在生成PDF文本中校验为连续。
- Overfull、Underfull、LaTeX Error、Missing character 检查：0。
- 中文PDF每个有文字的块均在页面边界内。
- 不包含任何解答。