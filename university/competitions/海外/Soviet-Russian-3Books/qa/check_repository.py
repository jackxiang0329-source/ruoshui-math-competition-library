#!/usr/bin/env python3
"""Audits static TeX linkage, structural syntax, problem IDs and progress totals.
Does NOT compile XeLaTeX or prove mathematical results.
"""
import json
import re
import sys
from pathlib import Path

# 合稿后在临时兼容目录复原原有分片；不改仓库、不跳过历史校验。
import shutil
import tempfile

_SOURCE_VIEW = None

def source_view(project: Path) -> Path:
    global _SOURCE_VIEW
    ledger = json.loads((project / "progress.json").read_text(encoding="utf-8"))
    layout = ledger.get("source_layout", {}).get("volumes")
    if not layout:
        return project
    _SOURCE_VIEW = tempfile.TemporaryDirectory(prefix="soviet-russian-qc-")
    repo = project.parents[2]
    view_repo = Path(_SOURCE_VIEW.name)
    view = view_repo / project.relative_to(repo)
    shutil.copytree(project, view, ignore=shutil.ignore_patterns("build", "*.pdf", "*.aux", "*.log", "__pycache__"))
    workflow = Path(".github/workflows/soviet-russian-tex.yml")
    (view_repo / workflow).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(repo / workflow, view_repo / workflow)
    for volume, plan in layout.items():
        folder = view / volume
        mapping = plan["historical_to_current"]
        main_file = folder / "main.tex"
        master = main_file.read_text(encoding="utf-8")
        actual = re.findall(r"^\\input\{([^}]+)\}", master, flags=re.M)
        assert actual == plan["compiled_inputs"], f"{volume}: compact inputs/order mismatch"
        quarantine = plan["quarantine_file"]
        assert quarantine not in actual, f"{volume}: draft accidentally compiled"
        targets = actual + [quarantine]
        assert len(set(targets)) == len(targets) and set(mapping.values()) == set(targets), volume
        assert {f.relative_to(folder).as_posix() for f in folder.rglob("*.tex")} == set(targets) | {"main.tex"}, f"{volume}: unexpected TeX source"
        seen = set()
        original_order = []
        for target in targets:
            assert re.fullmatch(r"[a-z0-9-]+\.tex", target), target
            raw = (folder / target).read_text(encoding="utf-8")
            pieces = re.split(r"^% SOURCE-PART ([^\n ]+\.tex) ([0-9a-f]{40})\n", raw, flags=re.M)
            assert not pieces[0].strip() and len(pieces) > 1 and (len(pieces)-1) % 3 == 0, target
            expanded = []
            for i in range(1, len(pieces), 3):
                name, original_sha, body = pieces[i:i+3]
                path = Path(name)
                assert not path.is_absolute() and ".." not in path.parts, name
                assert name not in seen and mapping.get(name) == target, name
                assert ("drafts" in path.parts) == (target == quarantine), name
                assert not (folder / name).exists(), f"Conflicting legacy path: {name}"
                seen.add(name)
                (folder / name).parent.mkdir(parents=True, exist_ok=True)
                (folder / name).write_text(body, encoding="utf-8")
                if target != quarantine:
                    expanded.append(r"\input{" + name + "}")
                    original_order.append(name)
            if target != quarantine:
                master = master.replace(r"\input{" + target + "}", "\n".join(expanded), 1)
            (folder / target).unlink()
        assert seen == set(mapping), f"{volume}: missing source segments"
        assert original_order == plan["original_input_order"], f"{volume}: original order changed"
        main_file.write_text(master, encoding="utf-8")
    return view

ROOT = source_view(Path(__file__).resolve().parent.parent)
BOOKS = ("USSR-I-上编", "USSR-II-下编", "Russia-546-早期俄罗斯")
QUESTION = re.compile(r"\\(?:appsrcproblem|srcproblem)\{([^}]+)\}")
SOLUTION = re.compile(r"\\(?:appsolproblem|solproblem)\{([^}]+)\}")
INPUT = re.compile(r"\\input\{([^}]+)\}")
ENV = re.compile(r"\\(begin|end)\{([^}]+)\}")


def decomment(text):
    lines = []
    for line in text.splitlines():
        escaped = 0
        out = []
        for char in line:
            if char == "%" and escaped % 2 == 0:
                break
            out.append(char)
            escaped = escaped + 1 if char == "\\" else 0
        lines.append("".join(out))
    return "\n".join(lines)


def source(path):
    return decomment(path.read_text(encoding="utf-8"))


def check_tex(path, errors):
    body = source(path)
    depth = 0
    negative = False
    slashes = 0
    for char in body:
        if char == "{" and slashes % 2 == 0:
            depth += 1
        if char == "}" and slashes % 2 == 0:
            depth -= 1
            negative |= depth < 0
        slashes = slashes + 1 if char == "\\" else 0
    if depth or negative:
        errors.append(f"braces: {path}: depth={depth}, early-close={negative}")
    stack = []
    for kind, name in ENV.findall(body):
        if kind == "begin":
            stack.append(name)
        elif not stack or stack.pop() != name:
            errors.append(f"environment mismatch: {path}: {name}")
    if stack:
        errors.append(f"unclosed environment: {path}: {stack}")
    return body


def main():
    errors, included_counts = [], {}
    for book in BOOKS:
        folder = ROOT / book
        entry = check_tex(folder / "main.tex", errors)
        inputs = INPUT.findall(entry)
        included_counts[book] = len(inputs)
        if len(set(inputs)) != len(inputs):
            errors.append(f"duplicate inputs in {book}")
        for rel in inputs:
            if rel.startswith("drafts/") or "/drafts/" in rel:
                errors.append(f"compiled quarantined draft: {book}/{rel}")
                continue
            file = folder / rel
            if not file.is_file():
                errors.append(f"missing input: {book}/{rel}")
            else:
                check_tex(file, errors)
        if book != BOOKS[2]:
            hist = folder / "solutions/accelerated06-backfill.tex"
            if not hist.is_file():
                errors.append(f"missing historical proof file: {hist}")
            else:
                all_q = set()
                for file in (folder / "chapters").glob("*.tex"):
                    all_q.update(QUESTION.findall(source(file)))
                for q in SOLUTION.findall(source(hist)):
                    if q not in all_q:
                        errors.append(f"orphan historical proof: {book}/{q}")
    appendix = ROOT / BOOKS[2] / "appendices"
    q_ids, s_ids = {}, {}
    for file in appendix.glob("*-questions.tex"):
        for q in QUESTION.findall(check_tex(file, errors)):
            if q in q_ids:
                errors.append(f"repeated appendix source ID: {q}")
            q_ids[q] = str(file)
    for file in appendix.glob("*-solutions.tex"):
        for q in SOLUTION.findall(check_tex(file, errors)):
            if q in s_ids:
                errors.append(f"repeated appendix solution ID: {q}")
            s_ids[q] = str(file)
            if q not in q_ids:
                errors.append(f"orphan appendix solution: {q}")
    progress = json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))
    if sum(b["problems_transcribed"] for b in progress["books"]) != progress["total_record_count"]:
        errors.append("core question count mismatch")
    if sum(b["independent_solutions"] for b in progress["books"]) != progress["total_solution_or_refutation_count"]:
        errors.append("core solution count mismatch")
    appendix_progress = progress.get("independent_appendix", {})
    if appendix_progress.get("source_records") != len(q_ids):
        errors.append("appendix question count mismatch")
    if appendix_progress.get("independent_solutions") != len(s_ids):
        errors.append("appendix solution count mismatch")
    # Seventh continuation: independently auditable count and provenance gates.
    cont = progress.get("continuation_round_07", {})
    if cont:
        book_ids = {"USSR-I-上编": "USSR-I",
                    "USSR-II-下编": "USSR-II",
                    "Russia-546-早期俄罗斯": "RUS-546"}
        expected_by_book = cont.get("per_book", {})
        actually_added = 0
        for book, key in book_ids.items():
            folder = ROOT / book
            newfile = folder / "solutions/continuation07-proof-repairs.tex"
            if not newfile.is_file():
                errors.append(f"missing continuation07 file: {newfile}")
                continue
            s = SOLUTION.findall(check_tex(newfile, errors))
            if len(s) != len(set(s)):
                errors.append(f"repeated continuation07 solution ID in {book}")
            questions = set()
            for source_file in (folder / "chapters").glob("*.tex"):
                questions.update(QUESTION.findall(source(source_file)))
            for identifier in s:
                if identifier not in questions:
                    errors.append(f"continuation07 proof without stored question: {book}/{identifier}")
            expected = expected_by_book.get(key)
            if expected != len(s):
                errors.append(f"continuation07 count mismatch in {book}: {len(s)} vs {expected}")
            actually_added += len(s)
        if actually_added != cont.get("new_independent_solutions", 0):
            errors.append("continuation07 overall new-proof count mismatch")
        legacy = sum(progress.get(f"batch{i:02d}_independent_solution_count", 0)
                     for i in range(1, 5))
        added8 = 0
        cont8 = progress.get("continuation_round_08", {})
        if cont8:
            for book, key in book_ids.items():
                folder = ROOT / book
                newfile = folder / "solutions/continuation08-pending-proofs.tex"
                if not newfile.is_file():
                    errors.append(f"missing continuation08 file: {newfile}")
                    continue
                new_ids = SOLUTION.findall(check_tex(newfile, errors))
                if len(new_ids) != len(set(new_ids)):
                    errors.append(f"duplicate continuation08 IDs: {book}")
                if len(new_ids) != cont8.get("per_book", {}).get(key):
                    errors.append(f"continuation08 per-book count mismatch: {book}")
                source_count = {}
                for src in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(src)):
                        source_count[identifier] = source_count.get(identifier, 0) + 1
                old_ids = set()
                for prior in (folder / "solutions").glob("*.tex"):
                    if prior != newfile:
                        old_ids.update(SOLUTION.findall(source(prior)))
                for identifier in new_ids:
                    if source_count.get(identifier, 0) != 1:
                        errors.append(
                            f"continuation08 source ID missing/ambiguous: {book}/{identifier}")
                    if identifier in old_ids:
                        errors.append(
                            f"continuation08 duplicate of prior proof: {book}/{identifier}")
                entry = source(folder / "main.tex")
                ref = "solutions/continuation08-pending-proofs.tex"
                if f"\\input{{{ref}}}" not in entry:
                    errors.append(f"continuation08 not included in main: {book}")
                if book == BOOKS[2]:
                    if entry.index(f"\\input{{{ref}}}") > entry.index("\\appendix"):
                        errors.append("continuation08 Russian core entered after appendix")
                added8 += len(new_ids)
            if added8 != cont8.get("new_independent_solutions_or_refutations"):
                errors.append("continuation08 overall count mismatch")
            if cont8.get("new_source_question_records") != 0:
                errors.append("continuation08 cannot claim new unseen scan sources")
        added9 = 0
        cont9 = progress.get("continuation_round_09", {})
        if cont9:
            for book, key in book_ids.items():
                folder = ROOT / book
                newfile = folder / "solutions/continuation09-existing-questions.tex"
                if not newfile.is_file():
                    errors.append(f"missing continuation09 file: {newfile}")
                    continue
                new_ids = SOLUTION.findall(check_tex(newfile, errors))
                if len(new_ids) != len(set(new_ids)):
                    errors.append(f"duplicate continuation09 IDs: {book}")
                if len(new_ids) != cont9.get("per_book", {}).get(key):
                    errors.append(f"continuation09 per-book count mismatch: {book}")
                source_count = {}
                for src in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(src)):
                        source_count[identifier] = source_count.get(identifier, 0) + 1
                prior_ids = set()
                for prior in (folder / "solutions").glob("*.tex"):
                    if prior != newfile:
                        prior_ids.update(SOLUTION.findall(source(prior)))
                for identifier in new_ids:
                    if source_count.get(identifier, 0) != 1:
                        errors.append(
                            f"continuation09 source ID missing/ambiguous: {book}/{identifier}")
                    if identifier in prior_ids:
                        errors.append(
                            f"continuation09 repeats existing proof ID: {book}/{identifier}")
                entry = source(folder / "main.tex")
                ref = "solutions/continuation09-existing-questions.tex"
                if f"\\input{{{ref}}}" not in entry:
                    errors.append(f"continuation09 not included in main: {book}")
                elif book == BOOKS[2] and entry.index(
                        f"\\input{{{ref}}}") > entry.index("\\appendix"):
                    errors.append("continuation09 Russian core entered after appendix")
                added9 += len(new_ids)
            if added9 != cont9.get("new_independent_solutions_or_refutations"):
                errors.append("continuation09 overall count mismatch")
            if cont9.get("new_source_question_records") != 0:
                errors.append("continuation09 cannot claim unverified new source entries")
        added10 = 0
        cont10 = progress.get("continuation_round_10", {})
        if cont10:
            for book, key in book_ids.items():
                folder = ROOT / book
                newfile = folder / "solutions/continuation10-new-proofs.tex"
                if not newfile.is_file():
                    errors.append(f"missing continuation10 file: {newfile}")
                    continue
                new_ids = SOLUTION.findall(check_tex(newfile, errors))
                if len(new_ids) != len(set(new_ids)):
                    errors.append(f"duplicate continuation10 proof IDs: {book}")
                if len(new_ids) != cont10.get("per_book", {}).get(key):
                    errors.append(f"continuation10 per-book count mismatch: {book}")
                source_count = {}
                for src in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(src)):
                        source_count[identifier] = source_count.get(identifier, 0) + 1
                old_ids = set()
                for previous in (folder / "solutions").glob("*.tex"):
                    if previous != newfile:
                        old_ids.update(SOLUTION.findall(source(previous)))
                for identifier in new_ids:
                    if source_count.get(identifier, 0) != 1:
                        errors.append(
                            f"continuation10 source missing/ambiguous: {book}/{identifier}")
                    if identifier in old_ids:
                        errors.append(
                            f"continuation10 duplicates prior proof: {book}/{identifier}")
                entry = source(folder / "main.tex")
                ref = "solutions/continuation10-new-proofs.tex"
                if f"\\input{{{ref}}}" not in entry:
                    errors.append(f"continuation10 missing main input: {book}")
                elif book == BOOKS[2] and entry.index(
                        f"\\input{{{ref}}}") > entry.index("\\appendix"):
                    errors.append("continuation10 Russian core included after appendix")
                added10 += len(new_ids)
            if added10 != cont10.get("new_independent_solutions_or_refutations"):
                errors.append("continuation10 new solution total mismatch")
            if cont10.get("new_source_question_records") != 0:
                errors.append("continuation10 cannot claim unseen new source entries")
        added11 = 0
        cont11 = progress.get("continuation_round_11", {})
        if cont11:
            for book, key in book_ids.items():
                folder = ROOT / book
                newfile = folder / "solutions/continuation11-backfill.tex"
                if not newfile.is_file():
                    errors.append(f"missing continuation11 file: {newfile}")
                    continue
                new_ids = SOLUTION.findall(check_tex(newfile, errors))
                if len(new_ids) != len(set(new_ids)):
                    errors.append(f"duplicate continuation11 IDs: {book}")
                if len(new_ids) != cont11.get("per_book", {}).get(key):
                    errors.append(f"continuation11 per-book count mismatch: {book}")
                source_count = {}
                for sf in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(sf)):
                        source_count[identifier] = source_count.get(identifier, 0) + 1
                prior_ids = set()
                for older in (folder / "solutions").glob("*.tex"):
                    if older != newfile:
                        prior_ids.update(SOLUTION.findall(source(older)))
                for identifier in new_ids:
                    if source_count.get(identifier, 0) != 1:
                        errors.append(
                            f"continuation11 source ID missing or nonunique: {book}/{identifier}")
                    if identifier in prior_ids:
                        errors.append(
                            f"continuation11 duplicate of older proof: {book}/{identifier}")
                entry = source(folder / "main.tex")
                ref = "solutions/continuation11-backfill.tex"
                if f"\\input{{{ref}}}" not in entry:
                    errors.append(f"continuation11 missing main input: {book}")
                elif book == BOOKS[2] and entry.index(
                        f"\\input{{{ref}}}") > entry.index("\\appendix"):
                    errors.append("continuation11 Russian core entered after appendix")
                added11 += len(new_ids)
            if added11 != cont11.get("new_independent_solutions_or_refutations"):
                errors.append("continuation11 overall count mismatch")
            if cont11.get("new_source_question_records") != 0:
                errors.append("continuation11 must not claim unseen PDF source questions")
        added12 = 0
        cont12 = progress.get("continuation_round_12", {})
        if cont12:
            for book, key in book_ids.items():
                folder = ROOT / book
                newfile = folder / "solutions/continuation12-residual-analysis.tex"
                if not newfile.is_file():
                    errors.append(f"missing continuation12 file: {newfile}")
                    continue
                new_ids = SOLUTION.findall(check_tex(newfile, errors))
                if len(new_ids) != len(set(new_ids)):
                    errors.append(f"duplicate continuation12 proof IDs: {book}")
                if len(new_ids) != cont12.get("per_book", {}).get(key):
                    errors.append(f"continuation12 per-book count mismatch: {book}")
                source_count = {}
                for chapter in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(chapter)):
                        source_count[identifier] = source_count.get(identifier, 0) + 1
                previously_solved = set()
                for older in (folder / "solutions").glob("*.tex"):
                    if older != newfile:
                        previously_solved.update(SOLUTION.findall(source(older)))
                for identifier in new_ids:
                    if source_count.get(identifier, 0) != 1:
                        errors.append(
                            f"continuation12 source missing/ambiguous: {book}/{identifier}")
                    if identifier in previously_solved:
                        errors.append(
                            f"continuation12 repeats an older proof: {book}/{identifier}")
                entry = source(folder / "main.tex")
                ref = "solutions/continuation12-residual-analysis.tex"
                if f"\\input{{{ref}}}" not in entry:
                    errors.append(f"continuation12 not included in main: {book}")
                elif book == BOOKS[2] and entry.index(
                        f"\\input{{{ref}}}") > entry.index("\\appendix"):
                    errors.append("continuation12 Russian core placed after appendix")
                added12 += len(new_ids)
            if added12 != cont12.get("new_independent_solutions_or_refutations"):
                errors.append("continuation12 overall count mismatch")
            if cont12.get("new_source_question_records") != 0:
                errors.append("continuation12 may not claim unseen PDF source questions")
        # Thirteenth round: includes page-qualified original source IDs.
        added13 = 0
        cont13 = progress.get("continuation_round_13", {})
        if cont13:
            files_for_book = {
                BOOKS[0]: ["continuation13-conditional-geometry.tex"],
                BOOKS[1]: ["continuation13-unique.tex",
                           "continuation13-page-qualified.tex"],
                BOOKS[2]: ["continuation13-remaining.tex"],
            }
            for book, key in book_ids.items():
                folder = ROOT / book
                src_count = {}
                for src in (folder / "chapters").glob("*.tex"):
                    for source_id in QUESTION.findall(source(src)):
                        src_count[source_id] = src_count.get(source_id, 0) + 1
                fresh = []
                for basename in files_for_book[book]:
                    file = folder / "solutions" / basename
                    if not file.is_file():
                        errors.append(f"round13 missing solution file: {file}")
                        continue
                    new_ids = SOLUTION.findall(check_tex(file, errors))
                    fresh.extend(new_ids)
                    entry = source(folder / "main.tex")
                    expected_ref = "solutions/" + basename
                    if f"\\input{{{expected_ref}}}" not in entry:
                        errors.append(f"round13 missing main inclusion: {book}/{basename}")
                    elif book == BOOKS[2] and entry.index(
                            f"\\input{{{expected_ref}}}") > entry.index("\\appendix"):
                        errors.append(f"round13 Russian proof after appendix: {basename}")
                if len(fresh) != len(set(fresh)):
                    errors.append(f"round13 duplicate proof IDs: {book}")
                if len(fresh) != cont13.get("per_book", {}).get(key):
                    errors.append(f"round13 per-book count mismatch: {book}")
                old_ids = set()
                new_names = set(files_for_book[book])
                for file in (folder / "solutions").glob("*.tex"):
                    if file.name not in new_names:
                        old_ids.update(SOLUTION.findall(source(file)))
                for identifier in fresh:
                    if src_count.get(identifier, 0) != 1:
                        errors.append(
                            f"round13 source missing or ambiguous: {book}/{identifier}")
                    if identifier in old_ids:
                        errors.append(f"round13 repeated historical proof: {book}/{identifier}")
                added13 += len(fresh)
            lower = ROOT / BOOKS[1]
            expected_source_keys = [
                "14-p12", "14-p15", "14-p18", "14-p22",
                "16-p12", "16-p15", "16-p22",
                "27-p13", "27-p16", "27-p24"
            ]
            counts = {}
            for src in (lower / "chapters").glob("*.tex"):
                for identifier in QUESTION.findall(source(src)):
                    counts[identifier] = counts.get(identifier, 0) + 1
            for identifier in expected_source_keys:
                if counts.get(identifier, 0) != 1:
                    errors.append(f"round13 page-qualified source broken: {identifier}")
            for identifier in ["14", "16", "27"]:
                if counts.get(identifier, 0):
                    errors.append(f"round13 old ambiguous source key remains: {identifier}")
            if len(expected_source_keys) != cont13.get("source_page_qualified_id_repairs"):
                errors.append("round13 source-key repair count mismatch")
            if added13 != cont13.get("new_independent_solutions_or_refutations"):
                errors.append("round13 overall new proof count mismatch")
            if cont13.get("new_source_question_records") != 0:
                errors.append("round13 cannot claim new unverified source records")
        # Round 14: high-difficulty proofs and strict counterexamples.
        added14 = 0
        cont14 = progress.get("continuation_round_14", {})
        if cont14:
            new_by_book = {
                BOOKS[0]: [],
                BOOKS[1]: ["continuation14-hard-geometry.tex"],
                BOOKS[2]: ["continuation14-strict-refutation.tex"],
            }
            for book, key in book_ids.items():
                folder = ROOT / book
                source_count = {}
                for chapter in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(chapter)):
                        source_count[identifier] = source_count.get(identifier, 0) + 1
                latest_ids = []
                for basename in new_by_book[book]:
                    latest = folder / "solutions" / basename
                    if not latest.is_file():
                        errors.append(f"round14 missing new file: {latest}")
                        continue
                    new_ids = SOLUTION.findall(check_tex(latest, errors))
                    latest_ids.extend(new_ids)
                    main_tex = source(folder / "main.tex")
                    ref = "solutions/" + basename
                    token = f"\\input{{{ref}}}"
                    if token not in main_tex:
                        errors.append(f"round14 missing main input: {book}/{basename}")
                    elif book == BOOKS[2] and main_tex.index(
                            token) > main_tex.index("\\appendix"):
                        errors.append("round14 Russian solution after appendix")
                if len(latest_ids) != len(set(latest_ids)):
                    errors.append(f"round14 repeats ID internally: {book}")
                if len(latest_ids) != cont14.get("per_book", {}).get(key):
                    errors.append(f"round14 per-book number mismatch: {book}")
                existing_ids = set()
                latest_files = set(new_by_book[book])
                for oldfile in (folder / "solutions").glob("*.tex"):
                    if oldfile.name not in latest_files:
                        existing_ids.update(SOLUTION.findall(source(oldfile)))
                for identifier in latest_ids:
                    if source_count.get(identifier, 0) != 1:
                        errors.append(
                            f"round14 source ID not unique: {book}/{identifier}")
                    if identifier in existing_ids:
                        errors.append(
                            f"round14 duplicated previous solution: {book}/{identifier}")
                # Historic round14 pending IDs are a snapshot, not a live
                # invariant: later rounds legitimately solve them and may
                # page-qualify older ambiguous source labels.
                for historic_id in cont14.get(
                        "pending_unique_source_ids_for_review", {}).get(key, []):
                    if source_count.get(historic_id, 0) != 1:
                        errors.append(
                            f"round14 historic pending source lost: {book}/{historic_id}")
                added14 += len(latest_ids)
            if added14 != cont14.get("new_independent_solutions_or_refutations"):
                errors.append("round14 overall new solution count mismatch")
            if cont14.get("new_source_question_records") != 0:
                errors.append("round14 may not invent new unseen book questions")
        # Round 15: provenance-aware page keys and new conditional analyses.
        added15 = 0
        cont15 = progress.get("continuation_round_15", {})
        if cont15:
            new_by_book = {
                BOOKS[0]: ["continuation15-ambiguous-hyperbola.tex"],
                BOOKS[1]: [
                    "continuation15-conditional-geometry.tex",
                    "continuation15-page2-backfill.tex",
                    "continuation15-page6-7-backfill.tex"],
                BOOKS[2]: [],
            }
            for book, key in book_ids.items():
                folder = ROOT / book
                src_count = {}
                for chapter in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(chapter)):
                        src_count[identifier] = src_count.get(identifier, 0) + 1
                new_ids = []
                for name in new_by_book[book]:
                    file = folder / "solutions" / name
                    if not file.is_file():
                        errors.append(f"round15 missing solution file: {file}")
                        continue
                    new_ids.extend(SOLUTION.findall(check_tex(file, errors)))
                    main_file = source(folder / "main.tex")
                    token = f"\\input{{solutions/{name}}}"
                    if token not in main_file:
                        errors.append(f"round15 missing main input: {book}/{name}")
                    elif book == BOOKS[2] and main_file.index(
                            token) > main_file.index("\\appendix"):
                        errors.append(f"round15 Russian solution after appendix: {name}")
                if len(new_ids) != len(set(new_ids)):
                    errors.append(f"round15 repeats fresh IDs: {book}")
                if len(new_ids) != cont15.get("per_book", {}).get(key):
                    errors.append(f"round15 wrong per-book new count: {book}")
                all_old_ids = set()
                new_names = set(new_by_book[book])
                for old in (folder / "solutions").glob("*.tex"):
                    if old.name not in new_names:
                        all_old_ids.update(SOLUTION.findall(source(old)))
                for identifier in new_ids:
                    if src_count.get(identifier) != 1:
                        errors.append(
                            f"round15 source missing or not unique: {book}/{identifier}")
                    if identifier in all_old_ids:
                        errors.append(
                            f"round15 duplicate of existing answer: {book}/{identifier}")
                added15 += len(new_ids)
            lower = ROOT / BOOKS[1]
            source_count = {}
            for chapter in (lower / "chapters").glob("*.tex"):
                for identifier in QUESTION.findall(source(chapter)):
                    source_count[identifier] = source_count.get(identifier, 0) + 1
            page_keys = [
                f"{n}-p{page}"
                for n in (1, 2, 6, 7)
                for page in (11, 14, 16 if n in (1, 2) else 17, 21, 28)
            ]
            for identifier in page_keys:
                if source_count.get(identifier) != 1:
                    errors.append(f"round15 page key not unique: {identifier}")
            for identifier in ("1", "2", "6", "7"):
                if identifier in source_count:
                    errors.append(f"round15 legacy ambiguous source ID: {identifier}")
            if len(page_keys) != cont15.get("source_page_qualified_id_repairs"):
                errors.append("round15 source key repair count mismatch")
            # Preserve the historic solution-to-source mapping, including
            # the page11 first subpart of original question 7.
            required_old_solution_keys = [
                "1-p11", "1-p14", "1-p16", "1-p21", "1-p28",
                "2-p11", "2-p14", "2-p16",
                "6-p11", "6-p14", "6-p21",
                "7-p11(1)", "7-p21",
            ]
            old_label_count = {}
            for file in (lower / "solutions").glob("*.tex"):
                for identifier in SOLUTION.findall(source(file)):
                    old_label_count[identifier] = old_label_count.get(identifier, 0) + 1
            for identifier in required_old_solution_keys:
                if old_label_count.get(identifier) != 1:
                    errors.append(f"round15 repaired historical proof label missing: {identifier}")
            for identifier in ("1", "2", "6", "7", "7(1)"):
                if identifier in old_label_count:
                    errors.append(f"round15 obsolete solution alias remains: {identifier}")
            if len(required_old_solution_keys) != cont15.get("legacy_solution_id_repairs"):
                errors.append("round15 historic solution-key repair count mismatch")
            groups = sum(v > 1 for v in source_count.values())
            excess = sum(v - 1 for v in source_count.values())
            # Historic round15 values are upper bounds after later rounds
            # eliminate duplicates; they are not permanent live targets.
            if groups > cont15.get("remaining_lower_ambiguous_source_id_groups"):
                errors.append("round15 duplicate groups regressed beyond snapshot")
            if excess > cont15.get("remaining_lower_ambiguous_excess_source_records"):
                errors.append("round15 excess source aliases regressed beyond snapshot")
            if added15 != cont15.get("new_independent_solutions_or_refutations"):
                errors.append("round15 new solution total mismatch")
            if cont15.get("new_source_question_records") != 0:
                errors.append("round15 cannot invent unverified source PDF entries")
        # Round 16: lower source IDs are now entirely page-qualified and unique.
        cont16 = progress.get("continuation_round_16", {})
        added16 = 0
        if cont16:
            fresh_names = {
                BOOKS[0]: [],
                BOOKS[1]: [
                    "continuation16-rekeyed-analyses.tex",
                    "continuation16-further-proofs.tex",
                    "continuation16-counterexamples-and-analysis.tex",
                    "continuation16-periodic-rearrangement.tex"],
                BOOKS[2]: [],
            }
            for book, key in book_ids.items():
                folder = ROOT / book
                src_counts = {}
                for chapter in (folder / "chapters").glob("*.tex"):
                    for identifier in QUESTION.findall(source(chapter)):
                        src_counts[identifier] = src_counts.get(identifier, 0) + 1
                new_ids = []
                for name in fresh_names[book]:
                    newfile = folder / "solutions" / name
                    if not newfile.is_file():
                        errors.append(f"round16 missing new TeX: {newfile}")
                        continue
                    new_ids.extend(SOLUTION.findall(check_tex(newfile, errors)))
                    main_file = source(folder / "main.tex")
                    token = f"\\input{{solutions/{name}}}"
                    if token not in main_file:
                        errors.append(f"round16 missing main input: {book}/{name}")
                    elif book == BOOKS[2] and main_file.index(
                            token) > main_file.index("\\appendix"):
                        errors.append("round16 Russian core after appendix")
                if len(new_ids) != len(set(new_ids)):
                    errors.append(f"round16 repeats its own solution IDs: {book}")
                if len(new_ids) != cont16.get("per_book", {}).get(key):
                    errors.append(f"round16 book count mismatch: {book}")
                existing = set()
                newfiles = set(fresh_names[book])
                for older in (folder / "solutions").glob("*.tex"):
                    if older.name not in newfiles:
                        existing.update(SOLUTION.findall(source(older)))
                for identifier in new_ids:
                    if src_counts.get(identifier) != 1:
                        errors.append(
                            f"round16 source identifier not unique: {book}/{identifier}")
                    if identifier in existing:
                        errors.append(
                            f"round16 repeated older proof: {book}/{identifier}")
                added16 += len(new_ids)

            lower = ROOT / BOOKS[1]
            count = {}
            for chapter in (lower / "chapters").glob("*.tex"):
                for identifier in QUESTION.findall(source(chapter)):
                    count[identifier] = count.get(identifier, 0) + 1
            if sum(count.values()) != cont16.get("lower_book_source_record_count"):
                errors.append("round16 lower source record count mismatch")
            if len(count) != cont16.get("lower_book_unique_source_id_count"):
                errors.append("round16 lower unique IDs mismatch")
            if any(v != 1 for v in count.values()):
                errors.append("round16 still has duplicate lower source identifiers")
            former = set(str(i) for i in cont16.get(
                "changed_original_number_values", []))
            if any(raw in count for raw in former):
                errors.append("round16 still has unqualified ambiguous numbers")
            converted = [
                label for label in count
                if label.split("-p", 1)[0] in former
                and re.fullmatch(r"[0-9]+-p[0-9]+", label)
            ]
            if len(converted) != cont16.get("source_page_qualified_id_repairs"):
                errors.append("round16 converted source label count mismatch")
            old_solution_keys = [
                "5-p11", "9-p12", "11-p12", "13-p12",
                "3-p14", "4-p14", "5-p14", "8-p14",
                "12-p15", "12-p17", "15-p15", "4-p17", "5-p17",
                "3-p21", "5-p21", "8-p21", "9-p22", "10-p22",
                "3-p28", "4-p28", "5-p28",
                "11-p22", "13-p22", "17-p22",
                "18-p12", "21-p13", "22-p13", "24-p13",
                "25-p13", "26-p13",
                "20-p16", "21-p16", "28-p16", "21-p18", "22-p18",
                "31-p19", "32-p19", "33-p19", "34-p19", "40-p20",
                "19-p23", "20-p23", "22-p23", "23-p23",
                "25-p23", "28-p24", "32-p24", "33-p24",
                "34-p24", "30-p24", "38-p25", "26-p23",
            ]
            previous_counts = {}
            for file in (lower / "solutions").glob("*.tex"):
                for identifier in SOLUTION.findall(source(file)):
                    previous_counts[identifier] = previous_counts.get(identifier, 0) + 1
            if len(old_solution_keys) != cont16.get("legacy_solution_id_repairs"):
                errors.append("round16 historical solution-rekey total mismatch")
            for label in old_solution_keys:
                if previous_counts.get(label) != 1:
                    errors.append(f"round16 old proof page key missing/duplicated: {label}")
                if count.get(label) != 1:
                    errors.append(f"round16 old proof source not unique: {label}")
            if sum(v > 1 for v in count.values()) != cont16.get(
                    "remaining_lower_ambiguous_source_id_groups"):
                errors.append("round16 duplicate source group target not reached")
            if sum(v - 1 for v in count.values()) != cont16.get(
                    "remaining_lower_ambiguous_excess_source_records"):
                errors.append("round16 excess duplicate source count not zero")
            if added16 != cont16.get("new_independent_solutions_or_refutations"):
                errors.append("round16 independent analysis count mismatch")
            if cont16.get("new_source_question_records") != 0:
                errors.append("round16 cannot claim new unverified source scans")
        # Round 17: nine source-linked analyses or strict refutations.
        added17 = 0
        cont17 = progress.get("continuation_round_17", {})
        if cont17:
            lower = ROOT / BOOKS[1]
            names = [
                "continuation17-six-rigorous-analyses.tex",
                "continuation17-marked-blocks.tex",
                "continuation17-skew-derivative-counterexample.tex",
                "continuation17-q-functional-equation.tex",
            ]
            new_ids = []
            main_source = source(lower / "main.tex")
            for name in names:
                newfile = lower / "solutions" / name
                if not newfile.is_file():
                    errors.append(f"round17 missing TeX: {newfile}")
                    continue
                new_ids.extend(SOLUTION.findall(check_tex(newfile, errors)))
                if main_source.count(f"\\input{{solutions/{name}}}") != 1:
                    errors.append(f"round17 main.tex missing/repeats {name}")
            ledger_ids = cont17.get("source_ids", [])
            if sorted(new_ids) != sorted(ledger_ids):
                errors.append("round17 new IDs differ from progress ledger")
            if len(new_ids) != len(set(new_ids)):
                errors.append("round17 repeats proof identifiers")
            if len(new_ids) != 9:
                errors.append("round17 expected nine analyses")
            src_counts = {}
            for chapter in (lower / "chapters").glob("*.tex"):
                for label in QUESTION.findall(source(chapter)):
                    src_counts[label] = src_counts.get(label, 0) + 1
            prior_solution_ids = set()
            for prior in (lower / "solutions").glob("*.tex"):
                if prior.name not in names:
                    prior_solution_ids.update(SOLUTION.findall(source(prior)))
            for label in new_ids:
                if src_counts.get(label) != 1:
                    errors.append(
                        f"round17 source identifier not unique: {label}")
                if label in prior_solution_ids:
                    errors.append(
                        f"round17 duplicates older proof: {label}")
            if src_counts.get("27-p13") != 1 or "27-p13" in new_ids:
                errors.append("round17 must not count 27-p13 alias")
            if "7-p11(1)" not in prior_solution_ids:
                errors.append("round17 historic partial proof lost")
            added17 = len(new_ids)
            if added17 != cont17.get("new_independent_solutions_or_refutations"):
                errors.append("round17 new proof count mismatch")
            if cont17.get("new_source_question_records") != 0:
                errors.append("round17 cannot add unverified source records")
            if cont17.get("original_printed_answers_newly_verified") != 0:
                errors.append("round17 must not claim printed answer checks")
            if cont17.get("per_book", {}) != {
                    "USSR-I": 0, "USSR-II": 9, "RUS-546": 0}:
                errors.append("round17 per-book statistics mismatch")
        # Round 18: cover remaining genuinely distinct lower-volume sources.
        # A proof record may still be a conditional result or external theorem
        # reduction, so structural completion is not mathematical final QC.
        added18 = 0
        cont18 = progress.get("continuation_round_18", {})
        if cont18:
            lower = ROOT / BOOKS[1]
            fresh_names = [
                "continuation18-four-hard-backfills.tex",
                "continuation18-geometry-and-curves.tex",
                "continuation18-brouncker-continued-fraction.tex",
            ]
            main_body = source(lower / "main.tex")
            new_ids = []
            for name in fresh_names:
                fpath = lower / "solutions" / name
                if not fpath.is_file():
                    errors.append(f"round18 missing source file: {fpath}")
                    continue
                new_ids.extend(SOLUTION.findall(check_tex(fpath, errors)))
                if main_body.count(f"\\input{{solutions/{name}}}") != 1:
                    errors.append(f"round18 missing/repeated main input: {name}")
            if len(new_ids) != 7 or len(set(new_ids)) != 7:
                errors.append("round18 expected seven distinct analyses")
            if sorted(new_ids) != sorted(cont18.get("source_ids", [])):
                errors.append("round18 proof IDs mismatch progress ledger")
            src_counts = {}
            for chapter in (lower / "chapters").glob("*.tex"):
                for identifier in QUESTION.findall(source(chapter)):
                    src_counts[identifier] = src_counts.get(identifier, 0) + 1
            old_solution_ids = set()
            all_solution_ids = set(new_ids)
            for old in (lower / "solutions").glob("*.tex"):
                if old.name not in fresh_names:
                    old_ids = set(SOLUTION.findall(source(old)))
                    old_solution_ids.update(old_ids)
                    all_solution_ids.update(old_ids)
            for identifier in new_ids:
                if src_counts.get(identifier) != 1:
                    errors.append(f"round18 nonunique source: {identifier}")
                if identifier in old_solution_ids:
                    errors.append(f"round18 repeated old solution: {identifier}")
            # 27-p13 explicitly says "same as previous problem";
            # the mathematical content is already solved under 26-p13.
            residual = set(src_counts) - all_solution_ids - {"27-p13"}
            if residual:
                errors.append(
                    "round18 unmatched genuine lower sources: " +
                    ",".join(sorted(residual)))
            if src_counts.get("27-p13") != 1 or "26-p13" not in all_solution_ids:
                errors.append("round18 same-as-above source alias broken")
            added18 = len(new_ids)
            if added18 != cont18.get("new_independent_solutions_or_refutations"):
                errors.append("round18 ledger proof increment mismatch")
            if cont18.get("per_book") != {
                    "USSR-I": 0, "USSR-II": 7, "RUS-546": 0}:
                errors.append("round18 per-book counts mismatch")
            if cont18.get("new_source_question_records") != 0:
                errors.append("round18 claimed unverified new source")
            if cont18.get("original_printed_answers_newly_verified") != 0:
                errors.append("round18 claimed unverified printed answers")
        # TRI_VOLUME_SOURCE_SET_AUDIT_ROUND18
        # Audits all currently transcribed IDs, not whole original books.
        # Counts of \solproblem include conditional analyses / repeats;
        # they are not an independent certification of answer correctness.
        from collections import Counter
        full_book_expectations = {
            BOOKS[0]: {
                "question_records": 424,
                "solution_records": 424,
                "unmatched_sources": set(),
                "orphan_solution_labels": set(),
                "duplicate_solution_groups": {},
            },
            BOOKS[1]: {
                "question_records": 316,
                "solution_records": 319,
                "unmatched_sources": {"27-p13"},
                "orphan_solution_labels": {"7-p11(1)"},
                "duplicate_solution_groups": {
                    "POLY-52": 2, "POLY-53": 2, "POLY-54": 2},
            },
            BOOKS[2]: {
                "question_records": 415,
                "solution_records": 414,
                "unmatched_sources": {"262"},
                "orphan_solution_labels": set(),
                "duplicate_solution_groups": {},
            },
        }
        for volume, target in full_book_expectations.items():
            root = ROOT / volume
            q_labels = [
                x for path in (root / "chapters").glob("*.tex")
                for x in QUESTION.findall(source(path))]
            s_labels = [
                x for path in (root / "solutions").glob("*.tex")
                for x in SOLUTION.findall(source(path))]
            qc = Counter(q_labels)
            sc = Counter(s_labels)
            if len(q_labels) != target["question_records"]:
                errors.append(
                    f"round18 all-book source count regression: {volume}")
            if len(s_labels) != target["solution_records"]:
                errors.append(
                    f"round18 all-book solution-record count regression: {volume}")
            if any(value != 1 for value in qc.values()):
                errors.append(
                    f"round18 duplicate source keys in volume: {volume}")
            if set(qc) - set(sc) != target["unmatched_sources"]:
                errors.append(
                    f"round18 unmatched source key set changed: {volume} "
                    f"{sorted(set(qc) - set(sc))}")
            if set(sc) - set(qc) != target["orphan_solution_labels"]:
                errors.append(
                    f"round18 unmatched proof key set changed: {volume} "
                    f"{sorted(set(sc) - set(qc))}")
            duplicate_groups = {
                identifier: n
                for identifier, n in sc.items() if n > 1}
            if duplicate_groups != target["duplicate_solution_groups"]:
                errors.append(
                    f"round18 historical duplicate proof keys changed: {volume} "
                    f"{duplicate_groups}")
        # ROUND19_STRICT_REPAIR_QC: no new official source/proof IDs.
        # Refuse to count a revised proof or Russian research draft as a new
        # independently verified original question.
        cont19 = progress.get("continuation_round_19", {})
        if cont19:
            lower = ROOT / BOOKS[1]
            revised = lower / "solutions/continuation18-brouncker-continued-fraction.tex"
            if not revised.is_file():
                errors.append("round19 revised 17-p12 proof absent")
            else:
                revised_body = check_tex(revised, errors)
                if SOLUTION.findall(revised_body) != ["17-p12"]:
                    errors.append("round19 17-p12 proof ID duplicated or lost")
                if "Brouncker" in revised_body and "\\url{" in revised_body:
                    errors.append("round19 proof still depends on external Brouncker URL")
                if "(-1)^n" not in revised_body or "(2n+1)!!" not in revised_body:
                    errors.append("round19 exact alternating identity or double factorial missing")
            russia = ROOT / BOOKS[2]
            draft = russia / "drafts/rus262-zero-rigidity-and-analytic-series.draft.tex"
            if not draft.is_file():
                errors.append("round19 Russian 262 draft not found")
            else:
                draft_body = check_tex(draft, errors)
                if SOLUTION.findall(draft_body):
                    errors.append("round19 Russian 262 research draft contains formal proof ID")
            if "rus262-zero-rigidity-and-analytic-series.draft.tex" in source(
                    russia / "main.tex"):
                errors.append("round19 non-counted Russian 262 draft accidentally compiled")
            script = ROOT / "qa/test_math_regressions.py"
            if not script.is_file():
                errors.append("round19 math regression test script missing")
            workflow = ROOT.parents[2] / ".github/workflows/soviet-russian-tex.yml"
            if not workflow.is_file():
                errors.append("round19 math regression GitHub workflow missing")
            elif "qa/test_math_regressions.py" not in source(workflow):
                errors.append("round19 math regression script not referenced in workflow")
            if cont19.get("new_source_question_records") != 0 or (
                    cont19.get("new_independent_solutions_or_refutations") != 0):
                errors.append("round19 must not inflate proof/source totals")
            if cont19.get("original_printed_answers_verified_this_round") != 0:
                errors.append("round19 cannot claim original answer verification")
        if (legacy + actually_added + added8 + added9 + added10 + added11 + added12 + added13 + added14 + added15 + added16 + added17 + added18
                != progress["total_solution_or_refutation_count"]):
            errors.append("historic batches + continuation07 through 18 totals mismatch")
        if progress.get("total_including_independent_appendix", {}).get(
                "independent_solutions") != (
                progress["total_solution_or_refutation_count"] + len(s_ids)):
            errors.append("combined core-plus-appendix proof count mismatch")
        if cont.get("new_source_question_records") != 0:
            errors.append("continuation07 must not claim unverified new source entries")
    print(json.dumps({
        "core_sources": progress["total_record_count"],
        "core_independent_proofs": progress["total_solution_or_refutation_count"],
        "appendix_sources": len(q_ids),
        "appendix_independent_proofs": len(s_ids),
        "main_file_input_counts": included_counts,
        "errors": errors,
        "real_xelatex_compiled": False
    }, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
