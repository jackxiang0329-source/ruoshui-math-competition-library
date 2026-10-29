"""Read the only five TeX sources, expanded in canonical compilation order."""
from pathlib import Path
import re

PART_FILES = (
    "01-topics-foundations.tex",
    "02-topics-advanced.tex",
    "03-exams-historical.tex",
    "04-exams-current.tex",
)
INPUT_LINE = re.compile(r"(?m)^\\input\{([^{}\r\n]+)\}\r?\n")


def load_book_source(root: Path) -> str:
    book = root / "book"
    actual = {p.name for p in book.glob("*.tex") if p.is_file()}
    expected = {"main.tex", *PART_FILES}
    assert actual == expected, ("Exactly five book .tex files required", sorted(actual ^ expected))
    main = (book / "main.tex").read_text(encoding="utf-8")
    references = INPUT_LINE.findall(main)
    assert references == list(PART_FILES), ("Incorrect \\input order or missing part", references)
    assert main.count(r"\begin{document}") == main.count(r"\end{document}") == 1
    assert re.search(r"\\(?:include|input)\s*\{", INPUT_LINE.sub("", main)) is None
    chunks = {}
    for name in PART_FILES:
        part = (book / name).read_text(encoding="utf-8")
        assert not any(s in part for s in (r"\documentclass", r"\begin{document}", r"\end{document}"))
        assert re.search(r"\\(?:input|include)\s*\{", part) is None, name
        assert r"\chapter{" in part or r"\part{" in part, name
        chunks[name] = part
    merged = INPUT_LINE.sub(lambda m: chunks[m.group(1)], main)
    assert merged.count(r"\begin{document}") == merged.count(r"\end{document}") == 1
    return merged
