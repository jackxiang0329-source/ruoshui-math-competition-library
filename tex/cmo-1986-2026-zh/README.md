# CMO 1986—2026 中文试题 LaTeX 书稿（个人研究归档）

本目录是《全国数学奥林匹克竞赛历年试题汇编（1986—2026）》的本地 LaTeX 编译源码归档。
包含 41 年、246 道中文题面和 65 份独立 TikZ 插图源文件，以及编译脚本。

## 编译

需 XeLaTeX、ctex、TikZ/PGF、tcolorbox 和字体 Noto Serif CJK SC、Noto Sans CJK SC、Linux Libertine O、Lato。

```sh
bash build.sh
```

主文件：`CMO_1986-2026_中文试题汇编_65图精修版.tex`。所有配图由 `figures/YYYY-N.tex` 引入。

## 源文及授权说明

英文题面参考 `Eisatopon/national-olympiads-bank` 的 `China-olympiad-problems.json`；原站：https://github.com/Eisatopon/national-olympiads-bank 。原项目 `LICENSE` 对应用、汇编和大规模数据复制、重发布有明确限制。**本目录只作当前私人仓库中的个人学习与编辑归档，不得在未取得必要授权时公开发布、镜像或再许可第三方内容。**

中文翻译与 TikZ 重绘并非原竞赛组织者发布的官方试卷。部分非唯一几何构型是满足条件的示意图，不代替数学证明；全书尚未逐题与官方原卷完成独立校审，不能标注为出版终验通过。

不包含 PDF 或编译缓存。原源仓库未修改。
