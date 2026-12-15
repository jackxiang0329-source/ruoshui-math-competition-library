# -*- coding: utf-8 -*-
"""按合订年度文件中的来源标记统计各原卷录入进度。"""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
pattern = re.compile(r"^% BEGIN-SOURCE (papers/\S+) [0-9a-f]{40}\n(.*?)\n% END-SOURCE \1$", re.M | re.S)
done, pending = [], []
for path in sorted(root.glob("????年STEP考试资料.tex"), reverse=True):
    text = path.read_text(encoding="utf-8")
    blocks = list(pattern.finditer(text))
    if not blocks or len(blocks) != text.count("% BEGIN-SOURCE "):
        raise SystemExit(f"来源标记缺失或不完整：{path.name}")
    for match in blocks:
        name, body = match.groups()
        sections = len(re.findall(r"\\subsection\*", body))
        todo = len(re.findall(r"^\s*%\s*待译", body, re.M))
        (pending if todo else done).append((name, sections, todo))
print(f"已录入完成: {len(done)} 份")
print(f"仍待录入: {len(pending)} 份")
print(f"全书剩余占位符: {sum(x[2] for x in pending)}")
for name, sections, todo in pending:
    print(f"{name}: {sections-todo}/{sections} 题")
