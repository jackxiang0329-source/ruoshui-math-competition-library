#!/usr/bin/env python3
"""List or extract an original file from the 2026 competition archive."""

import argparse
from contextlib import contextmanager
from io import TextIOWrapper
from pathlib import Path
from zipfile import ZipFile


ARCHIVE = Path(__file__).resolve().parents[1] / "archive" / "records.zip"


@contextmanager
def open_text(member, *, encoding="utf-8"):
    with ZipFile(ARCHIVE) as archive, archive.open(member) as data:
        with TextIOWrapper(data, encoding=encoding, newline="") as text:
            yield text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("member", nargs="?", help="original project-relative path")
    parser.add_argument("output", nargs="?", type=Path, help="destination file")
    args = parser.parse_args()
    if bool(args.member) != bool(args.output):
        parser.error("provide both member and output, or omit both to list")
    with ZipFile(ARCHIVE) as archive:
        if args.member is None:
            for name in archive.namelist():
                print(name)
            return
        try:
            source = archive.read(args.member)
        except KeyError:
            parser.error(f"unknown archived file: {args.member}")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("xb") as output:
            output.write(source)


if __name__ == "__main__":
    main()
