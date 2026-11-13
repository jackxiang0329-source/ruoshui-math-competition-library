#!/usr/bin/env python3
"""Extract standalone TeX papers and build XeLaTeX PDFs from the 2026 collections."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


COLLECTIONS = Path(__file__).resolve().parents[1] / "working" / "collections"
ID = r"[A-Z0-9][A-Z0-9-]*"
MARKER = re.compile(rf"^% === ({ID}) \[(additional-2026|g20-2026)\] ===\n", re.M)
VOLUME = re.compile(r"[a-z][a-z0-9-]*")


@dataclass(frozen=True)
class Paper:
    identifier: str
    catalog: str
    source: bytes
    line: int


def load_volume(path):
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    matches = list(MARKER.finditer(text))
    if not matches or any(line.strip() and not line.startswith("%")
                          for line in text[:matches[0].start()].splitlines()):
        raise ValueError(f"Invalid collection header: {path}")
    papers = {}
    for i, match in enumerate(matches):
        identifier, catalog = match.groups()
        stop = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        source = text[match.end():stop]
        if identifier in papers or not re.search(r"^\\documentclass\b", source, re.M) or not re.search(
            r"^\\end\{document\}\s*(?:%[^\n]*)?$", source, re.M
        ):
            raise ValueError(f"Invalid or duplicate paper {identifier} in {path.name}")
        line = text.count("\n", 0, match.end()) + 1
        papers[identifier] = Paper(identifier, catalog, source.encode("utf-8"), line)
    return papers


def load_collections():
    volumes = {path.stem: load_volume(path) for path in sorted(COLLECTIONS.glob("*.tex"))}
    identifiers = [key for papers in volumes.values() for key in papers]
    if len(set(identifiers)) != len(identifiers):
        raise ValueError("A paper appears in more than one collection")
    return volumes


def write_index(volumes):
    lines = [
        "# 2026 高中数学竞赛 · TeX 合订卷",
        "",
        "按国家和区域查阅。下表的卷号与各原卷编号独立。点击赛卷代码可定位合订源码中的完整单卷。",
        "",
        "单卷提取和合订 PDF 的命令见[编译说明](../../README.md#合订卷编译)。",
        "",
        "| 合订卷 | 赛卷数 |",
        "|---|---:|",
    ]
    for volume, papers in volumes.items():
        title = (COLLECTIONS / f"{volume}.tex").read_text(encoding="utf-8").splitlines()[0][2:]
        lines.append(f"| [{title}](#{volume}) | {len(papers)} |")
    for volume, papers in volumes.items():
        path = COLLECTIONS / f"{volume}.tex"
        title = path.read_text(encoding="utf-8").splitlines()[0][2:]
        lines.extend(["", f'<a id="{volume}"></a>', "", f"## {title}", "",
                      "| 赛卷代码 | 目录 |", "|---|---|"])
        for paper in papers.values():
            slug = paper.identifier.lower()
            label = "G20" if paper.catalog == "g20-2026" else "全球补充"
            lines.append(f'| <a id="{slug}"></a>[{paper.identifier}]({path.name}#L{paper.line})'
                         f' | [{label}](../{paper.catalog}/README.md) |')
    (COLLECTIONS / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def compile_paper(paper, directory):
    directory.mkdir(parents=True, exist_ok=True)
    tex = directory / f"{paper.identifier}.tex"
    tex.write_bytes(paper.source)
    command = ["xelatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode", tex.name]
    for number in (1, 2):
        result = subprocess.run(command, cwd=directory, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log = directory / f"pass-{number}.txt"
        log.write_bytes(result.stdout)
        if result.returncode:
            tail = "\n".join(result.stdout.decode("utf-8", errors="replace").splitlines()[-22:])
            raise ValueError(f"{paper.identifier}: XeLaTeX pass {number} failed\n{tail}")
    return tex.with_suffix(".pdf")


def build_volume(volume, papers, output, jobs):
    from pypdf import PdfWriter

    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="contest-2026-") as temp:
        with ThreadPoolExecutor(max_workers=jobs) as executor:
            files = executor.map(lambda p: compile_paper(p, Path(temp) / p.identifier), papers.values())
            writer = PdfWriter()
            for paper, pdf in zip(papers.values(), files, strict=True):
                writer.append(pdf, outline_item=paper.identifier, import_outline=True)
        result = output / f"{volume}.pdf"
        writer.write(result)
        writer.close()
        print(result)


def add_paper(path, volume, catalog, volumes):
    if not VOLUME.fullmatch(volume) or not re.fullmatch(ID, path.stem):
        raise ValueError("Use a lowercase volume name and an uppercase paper code")
    if any(path.stem in papers for papers in volumes.values()):
        raise ValueError(f"Paper already indexed: {path.stem}")
    source = path.read_bytes()
    text = source.decode("utf-8")
    if (path.suffix != ".tex" or MARKER.search(text) or not source.endswith(b"\n")
            or not re.search(r"^\\documentclass\b", text, re.M)
            or not re.search(r"^\\end\{document\}\s*(?:%[^\n]*)?$", text, re.M)):
        raise ValueError("Expected a standalone UTF-8 .tex paper ending in a newline")
    collection = COLLECTIONS / f"{volume}.tex"
    if not collection.exists():
        raise ValueError(f"Choose an existing collection: {volume}")
    with collection.open("ab") as stream:
        stream.write(f"% === {path.stem} [{catalog}] ===\n".encode("ascii") + source)
    write_index(load_collections())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="list volume, original catalog and paper code")
    commands.add_parser("index", help="refresh the linked collection index")
    extract = commands.add_parser("extract", help="restore the original standalone TeX")
    extract.add_argument("paper")
    extract.add_argument("output", type=Path)
    build = commands.add_parser("build", help="compile both passes and assemble a bookmarked PDF")
    build.add_argument("volume")
    build.add_argument("output", type=Path)
    build.add_argument("--jobs", type=int, default=4)
    add = commands.add_parser("add", help="append a verified standalone TeX to a collection")
    add.add_argument("paper", type=Path)
    add.add_argument("volume")
    add.add_argument("catalog", choices=["additional-2026", "g20-2026"])
    args = parser.parse_args()
    volumes = load_collections()
    if args.command == "list":
        for volume, papers in volumes.items():
            for paper in papers.values():
                print(volume, paper.catalog, paper.identifier, sep="\t")
    elif args.command == "index":
        write_index(volumes)
    elif args.command == "extract":
        paper = next((papers[args.paper] for papers in volumes.values() if args.paper in papers), None)
        if paper is None:
            parser.error(f"Unknown paper: {args.paper}")
        args.output.mkdir(parents=True, exist_ok=True)
        path = args.output / f"{paper.identifier}.tex"
        with path.open("xb") as stream:
            stream.write(paper.source)
        print(path)
    elif args.command == "build":
        if args.volume not in volumes or args.jobs < 1:
            parser.error("Choose an indexed volume and a positive job count")
        build_volume(args.volume, volumes[args.volume], args.output.resolve(), args.jobs)
    else:
        add_paper(args.paper, args.volume, args.catalog, volumes)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
