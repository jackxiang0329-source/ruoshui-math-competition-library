#!/usr/bin/env python3
"""Validate source references and numbered-problem ledger; not a math or PDF audit."""
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ledger = json.loads((ROOT / "PROGRESS.json").read_text(encoding="utf-8"))
read = lambda path: path.read_text(encoding="utf-8")
def clean(s):
    return re.sub(r"(?<!\\)%[^\n]*", "", s)
def pages(s):
    return re.sub(r"[-–—]+", "-", re.sub(r"\s+", "", str(s)))
main = clean(read(ROOT / "main.tex"))
names = re.findall(r"\\input\{([^}]+)\}", main)
files = [ROOT / (n + ".tex") for n in names]
assert len(set(names)) == len(names), "Duplicate input reference"
assert all(f.is_file() for f in files), "Missing input file"
assert set(files) == set(ROOT.glob("*.tex")) - {ROOT / "main.tex"}, "Unreferenced TeX source"
# 合稿按原分段复用原有逐题核验逻辑，避免丢失小节编号。
sources = [("main.tex", main)]
seen_parts = set()
for f in files:
    raw = read(f)
    parts = re.split(r"^% SOURCE-PART ([^\n ]+\.tex) ([0-9a-f]{40})\s*$", raw, flags=re.M)
    assert not parts[0].strip() and len(parts) > 1 and (len(parts) - 1) % 3 == 0, f"Invalid source-part layout: {f}"
    for i in range(1, len(parts), 3):
        name, original_sha, body = parts[i:i+3]
        assert name not in seen_parts, f"Duplicate original segment {name}"
        seen_parts.add(name)
        sources.append((name, clean(body)))
assert seen_parts == set(ledger["source_layout"]["historical_to_current"]), "Missing or unexpected original segment"
assert all(ledger["source_layout"]["historical_to_current"][name] == f.name
           for f in files for name in re.findall(r"^% SOURCE-PART ([^\n ]+\.tex) ", read(f), re.M)), "Segment in wrong chapter"
ex = Counter()
hw = Counter()
sol = 0
for name, src in sources:
    assert not re.search(r"\\begin\{exercise\}", src), f"{name}: native environment conflicts with legacy alias"
    assert not re.search(r"\\newcommand\{\\exercise\}", src), f"{name}: conflicting macro"
    if name == "main.tex":
        parts = re.split(r"\\section\{[^}]+\}", src)
        for i, part in enumerate(parts[1:], 1):
            ex.update((f"1.{i}", int(n), pages(pg)) for n, pg in re.findall(r"\\ex\{(\d+)\}\{([^}]+)\}", part))
    else:
        examples = re.findall(r"\\ex\{(\d+)\}\{([^}]+)\}", src)
        if examples:
            group = re.match(r"chapter\d+-(\d+\.\d+)-", name)
            assert group, f"Cannot locate example section in {name}"
            ex.update((group.group(1), int(n), pages(pg)) for n, pg in examples)
    hw.update((n, pages(pg)) for n, pg in re.findall(r"\\exercise\{([^}]+)\}\{([^}]+)\}", src))
    sol += len(re.findall(r"\\sol\b", src)) - len(re.findall(r"\\newcommand\{\\sol\}", src))
    # 每道题必须恰有一个独立解析入口；总数相等不能替代逐题检查。
    markers = list(re.finditer(r"\\(?:ex|exercise)\{([^}]+)\}\{([^}]+)\}", src))
    for index, marker in enumerate(markers):
        end = markers[index + 1].start() if index + 1 < len(markers) else len(src)
        block = src[marker.end():end]
        count = len(re.findall(r"\\sol\b", block))
        assert count == 1, f"{name}: record {marker.group(1)} has {count} solution markers"
    # 仅作静态配对检查；TeX 宏展开、条件分支及最终版式仍需实际编译。
    assert len(re.findall(r"(?<!\\)\$", src)) % 2 == 0, f"{name}: unmatched dollar delimiter"
    assert len(re.findall(r"\\\[", src)) == len(re.findall(r"\\\]", src)), f"{name}: unmatched display delimiter"
    depth = 0
    for brace in re.finditer(r"(?<!\\)[{}]", src):
        depth += 1 if brace.group() == "{" else -1
        assert depth >= 0, f"{name}: closing brace before opening brace"
    assert depth == 0, f"{name}: unmatched braces"
    stack = []
    for match in re.finditer(r"\\(begin|end)\{([^}]+)\}", src):
        kind, env = match.groups()
        if kind == "begin":
            stack.append(env)
        else:
            assert stack and stack[-1] == env, f"{name}: mismatched environment {env}"
            stack.pop()
    assert not stack, f"{name}: unclosed environments {stack}"

expected_ex = Counter((key, int(row["id"]), pages(row["printed_pages"])) for key, rows in ledger["sections"].items() for row in rows)
expected_hw = Counter()
for key, rows in ledger["exercises"].items():
    prefix = key.replace("综合题", "综合")
    expected_hw.update((f'{prefix}-{row["id"]}', pages(row["printed_pages"])) for row in rows)
for rows in ledger["appendix"].values():
    expected_hw.update((row["id"], pages(row["printed_pages"])) for row in rows)
assert ex == expected_ex, f"Examples mismatch: missing {expected_ex-ex}; extra {ex-expected_ex}"
assert hw == expected_hw, f"Exercises/appendix mismatch: missing {expected_hw-hw}; extra {hw-expected_hw}"
assert all(v == 1 for v in ex.values()) and all(v == 1 for v in hw.values()), "Repeated record"
assert sum(ex.values()) + sum(hw.values()) == ledger["source_records"], "Ledger total mismatch"
assert sum(len(v) for v in ledger["appendix"].values()) == ledger["appendix_records"], "Appendix total mismatch"
print(f"Source index OK: {len(files)} included files, {sum(ex.values())} examples, {sum(hw.values())} exercises/appendix, {ledger['source_records']} total.")
assert sol == ledger["source_records"], "Independent-analysis marker total mismatch"
print(f"Independent-analysis markers: {sol}; per-record marker and static delimiter/environment checks enabled, not mathematical or compilation verification.")
