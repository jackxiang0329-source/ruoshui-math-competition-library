# 近畿大学数学竞赛（1998--2025）

近畿大学理工学部理学科数学コース主办的数学竞赛（近畿大学数学コンテスト）历年试题的中文翻译（XeLaTeX + elegantbook 排版）。

## 收录范围

- 第1回（平成10年度，1998）～ 第27回（令和7年度，2025）
- 2020年度"ブレイク"特别版（精选历届题目汇编）

## 目录结构

```
近畿大学数学竞赛试题/
├── KindaiMath.tex        # 主文件（编译入口）
├── KindaiMath.pdf        # 编译产物
├── elegantbook.cls       # 模板
├── cover.jpg / logo-blue.png
├── chapters/             # 各回翻译章节
│   ├── preface.tex       # 前言
│   ├── r01.tex ~ r27.tex # 第1回~第27回
│   └── rbreak.tex        # ブレイク特别版
├── _source/              # 原始 PDF（28 份）
└── _texts/               # 提取的文本层（28 份，第1、2、11回为扫描件文本不完整）
```

## 编译方法

```bash
xelatex -interaction=nonstopmode KindaiMath.tex
xelatex -interaction=nonstopmode KindaiMath.tex   # 需编译两次生成目录
```

## 说明

- 各回题目较多含 A 问题（高中知识可解）与 B 问题（需稍高阶数学），书中保留原题号与分值。
- 个别题目含几何示意图（结绳、开关、网格等），翻译中以文字描述为主，未重绘插图。
- 第1回、第2回为扫描件，第11回文本层损坏，这三份基于 OCR 识别翻译，个别公式如需精确核对可对照 `_source/` 中原始 PDF。
