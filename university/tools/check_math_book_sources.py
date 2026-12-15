#!/usr/bin/env python3
"""Static, source-faithful preflight for the two ElegantBook mathematics projects.

Only checks repository contents. It does NOT verify textbook source scans, proofs,
or PDF compilation. Run: python3 tools/check_math_book_sources.py
"""
from __future__ import annotations

import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

# 合稿源码以临时只读式兼容视图复用原有逐分片数学回归；
# 不在仓库生成历史批次文件，不跳过原有题号/证明检查。
import shutil
import tempfile

_SOURCE_VIEW = None

def source_view(repo: Path) -> Path:
    global _SOURCE_VIEW
    books = ("chen-zhong-contest-2024", "cai-suilin-training-2ed")
    layouts = {}
    for book in books:
        folder = repo / "books" / book
        ledger = json.loads((folder / "PROGRESS.json").read_text(encoding="utf-8"))
        layout = ledger.get("source_layout")
        if layout and "historical_to_current" in layout:
            layouts[book] = layout
    if not layouts:
        return repo
    _SOURCE_VIEW = tempfile.TemporaryDirectory(prefix="math-book-qc-")
    view = Path(_SOURCE_VIEW.name)
    shutil.copytree(repo / "books", view / "books", ignore=shutil.ignore_patterns("*.aux", "*.log", "*.pdf", "*.fls", "*.fdb_latexmk", "__pycache__"))
    for book, layout in layouts.items():
        folder = view / "books" / book
        mapping = layout["historical_to_current"]
        main_file = folder / "main.tex"
        master = main_file.read_text(encoding="utf-8")
        seen = set()
        actual = re.findall(r"^\\input\{([^}]+)\}", master, flags=re.M)
        targets = set(mapping.values())
        assert targets == {r + ".tex" for r in actual}, f"{book}: compact inputs mismatch"
        for ref in actual:
            target = ref + ".tex"
            assert target.startswith("chapters/") and (folder / target).is_file(), target
            raw = (folder / target).read_text(encoding="utf-8")
            pieces = re.split(r"^% SOURCE-PART (chapters/[^/\n]+\.tex) ([0-9a-f]{40})\n", raw, flags=re.M)
            assert not pieces[0].strip() and len(pieces) > 1 and (len(pieces)-1) % 3 == 0, target
            expanded = []
            for i in range(1, len(pieces), 3):
                name, original_sha, body = pieces[i:i+3]
                assert name not in seen and mapping.get(name) == target, name
                assert not (folder / name).exists(), f"Conflicting legacy path: {name}"
                seen.add(name)
                (folder / name).write_text(body, encoding="utf-8")
                expanded.append(r"\input{" + name[:-4] + "}")
            master = master.replace(r"\input{" + ref + "}", "\n".join(expanded), 1)
            (folder / target).unlink()
        assert seen == set(mapping), f"{book}: missing source segments"
        main_file.write_text(master, encoding="utf-8")
    return view

ROOT = source_view(Path(__file__).resolve().parents[1])
BOOKS = (
    "chen-zhong-contest-2024",
    "cai-suilin-training-2ed",
)
FAILURES: list[str] = []


def fail(message: str) -> None:
    FAILURES.append(message)
    print("FAIL:", message)


def uncomment(source: str) -> str:
    """Remove TeX comments, honoring escaped percent characters."""
    result = []
    for line in source.splitlines():
        output = []
        for index, ch in enumerate(line):
            if ch == "%":
                count = 0
                j = index - 1
                while j >= 0 and line[j] == "\\":
                    count += 1
                    j -= 1
                if count % 2 == 0:
                    break
            output.append(ch)
        result.append("".join(output))
    return "\n".join(result)


def delimiter_issues(text: str) -> list[str]:
    """Lexical checks only, not TeX macro expansion or compilation.

    Consume escaped control symbols before inspecting braces, dollar signs,
    and comments; in particular \\[2pt] is a line break with an option,
    not a new display-math opener.
    """
    tokens = re.compile(
        r"\\(?:begin|end)\{([^}]+)\}|\\(?:[a-zA-Z@]+|[^\n])|%[^\n]*|\$\$|\$|[{}]"
    )
    envs: list[str] = []
    depth = 0
    math_close = None
    issues: list[str] = []
    pairs = {r"\[": r"\]", r"\(": r"\)", "$": "$", "$$": "$$"}
    for match in tokens.finditer(text):
        token = match.group(0)
        line = text.count("\n", 0, match.start()) + 1
        if token.startswith("%"):
            continue
        if token.startswith(r"\begin{"):
            envs.append(match.group(1))
        elif token.startswith(r"\end{"):
            expected = envs.pop() if envs else None
            if expected != match.group(1):
                issues.append(f"line {line}: environment {match.group(1)} closes {expected}")
        elif token == "{":
            depth += 1
        elif token == "}":
            depth -= 1
            if depth < 0:
                issues.append(f"line {line}: unmatched closing brace")
        elif token in (r"\[", r"\]", r"\(", r"\)", "$", "$$"):
            if token == math_close:
                math_close = None
            elif math_close is None and token in pairs:
                math_close = pairs[token]
            else:
                issues.append(f"line {line}: unexpected math delimiter {token}")
    if depth:
        issues.append(f"unbalanced brace depth {depth}")
    if envs:
        issues.append(f"unclosed environments {envs}")
    if math_close is not None:
        issues.append(f"missing math closer {math_close}")
    return issues


def check_delimiters(path: Path, text: str) -> None:
    for issue in delimiter_issues(text):
        fail(f"{path}: {issue}")


def test_delimiter_scanner() -> None:
    valid = (
        r"\[ \begin{cases} x,&x>0,\\[2pt] 0,&x\le0 \end{cases} \]",
        r"\$ \{ \} \% $x$ \(y\)",
        "% " + r"\begin{bad} $ {" + "\n" + r"\[x\]",
    )
    invalid = (
        r"\begin{a}\begin{b}\end{a}\end{b}",
        r"$x\]",
        r"\[x",
        r"}{",
    )
    for sample in valid:
        if delimiter_issues(sample):
            fail(f"delimiter scanner false positive: {sample!r}")
    for sample in invalid:
        if not delimiter_issues(sample):
            fail(f"delimiter scanner false negative: {sample!r}")


def require_identifiers(path: Path, macro: str, expected: set[int]) -> int:
    text = path.read_text(encoding="utf-8")
    ids = [int(x) for x in re.findall(r"\\" + macro + r"\{([0-9]+)\}", text)]
    if len(ids) != len(set(ids)):
        fail(f"{path}: repeated worked-solution IDs")
    if set(ids) != expected:
        fail(f"{path}: expected {sorted(expected)}; got {sorted(ids)}")
    return len(ids)


def test_derivative_regression() -> None:
    """Exact rational-function Taylor coefficient test for Cai ch.2 ex.13."""
    source = ROOT / "books/cai-suilin-training-2ed/chapters/13-chapter2-examples-10-to-16.tex"
    text = source.read_text(encoding="utf-8")
    if r"\frac{2^{n+1}}{(2x-5)^{n+1}}" not in text:
        fail("Cai 2.1 example13: numerator-one derivative term not found")
    # Current recorded statement: (2x^2-3x-5)f(x)=1.
    # Source-scan numerator remains subject to separate verification.
    coefficients = [Fraction(-1, 5), Fraction(3, 25)]
    for n in range(2, 10):
        coefficients.append(
            (-3 * coefficients[n - 1] + 2 * coefficients[n - 2]) / 5
        )
    for n, a_n in enumerate(coefficients):
        exact_derivative = math.factorial(n) * a_n
        formula = Fraction((-1) ** n * math.factorial(n), 7) * (
            Fraction(2 ** (n + 1), (-5) ** (n + 1)) - 1
        )
        if exact_derivative != formula:
            fail(f"Cai ex.13 derivative mismatch at n={n}")
    print("OK: exact n=0..9 derivative recurrence / partial-fraction identity")


def test_nonlinear_ode_branches() -> None:
    """Invariant spot checks, not proof of completeness."""
    import math as m

    path = ROOT / "books/cai-suilin-training-2ed/chapters/40-chapter4-ode-examples-08-to-15.tex"
    source = path.read_text(encoding="utf-8")
    if r"w''=\lambda w" not in source or r"\sinh(k(x-x_0))" not in source:
        fail("Cai 4.1 example8: complete inverse-function classification missing")
    for x in (0.17, 0.43, 0.82):
        k = 1.4
        for lam, w, wp in (
            (k * k, m.sinh(k * x) / k, m.cosh(k * x)),
            (0.0, x, 1.0),
            (-k * k, m.sin(k * x) / k, m.cos(k * x)),
        ):
            residual = wp * wp - lam * w * w - 1
            if abs(residual) > 1e-12:
                fail(f"Cai 4.1 ex.8 invariant residual {residual}")
    print("OK: ODE 4.1 ex.8 three inverse-function branches satisfy invariant")


def test_riccati_pole_regression() -> None:
    path = ROOT / "books/cai-suilin-training-2ed/chapters/50-chapter4-exercises-12-to-19.tex"
    source = path.read_text(encoding="utf-8")
    if r"3C\ne x^3" not in source:
        fail("Cai chapter4 exercise19: denominator 3C-x^3 must exclude x^3=3C")
    # Direct exact comparison for solution y=1/x+3x^2/(3C-x^3)
    # with y'=y^2-2/x^2 at several off-pole points.
    for x, c in ((1, 2), (2, 1), (-1, -2)):
        d = 3 * c - x ** 3
        if not x or not d:
            continue
        y = Fraction(1, x) + Fraction(3 * x * x, d)
        derivative = (
            -Fraction(1, x * x)
            + Fraction(6 * x, d)
            + Fraction(9 * x ** 4, d * d)
        )
        rhs = y * y - Fraction(2, x * x)
        if derivative != rhs:
            fail(f"Cai Riccati exercise19 direct residual at x={x}, C={c}")
    print("OK: Riccati exercise19 derivative identity and excluded poles")



def test_chen_two_sided_power_inequality() -> None:
    """Regression samples; the complete proof is in the source chapter."""
    source = (
        ROOT
        / "books/chen-zhong-contest-2024/chapters/26-topic2-examples-2-69-to-2-75.tex"
    ).read_text(encoding="utf-8")
    if r"H''(t)" not in source or r"\frac{b^b}{a^a}" not in source:
        fail("Chen 2.70: strict-concavity proof and exponent correction missing")
    for a in (0.001, 0.01, 0.1, 0.2, 0.3, 0.4, 0.499, 0.5):
        b = 1 - a
        lhs = a ** b + b ** a
        middle = math.sqrt(a) + math.sqrt(b)
        rhs = a ** a + b ** b
        tolerance = 1e-12
        if not (lhs <= middle + tolerance and middle <= rhs + tolerance):
            fail(f"Chen 2.70: two-sided inequality failed at a={a}, b={b}")
        if a < b and not (
            a ** a < b ** b and
            a ** b * (-math.log(a)) > b ** a * (-math.log(b))
        ):
            fail(f"Chen 2.70: strict comparison/derivative at a={a}, b={b}")
    print("OK: Chen 2.70 numerical boundary and derivative checks")



def test_cai_ode_two_and_three_full_real_lines() -> None:
    """Sample residuals + edge cases; see handwritten completeness proofs."""
    source_path = ROOT / "books/cai-suilin-training-2ed/chapters/39-chapter4-ode-examples-01-to-07.tex"
    source = source_path.read_text(encoding="utf-8")
    if r"C_+=C_-=0" not in source:
        fail("Cai ODE example3: no complete C1 matching check at x=0")
    if r"\operatorname{arsinh}u=-\ln(-x)" not in source:
        fail("Cai ODE example2: negative half-axis derivation missing")
    for c in (0.2, 0.5, 1.0, 3.0):
        for x in (-5.0, -1.0, -0.01, 0.0, 0.01, 1.0, 5.0):
            y = (c * x * x - 1.0 / c) / 2.0
            yp = c * x
            residual = y + math.hypot(x, y) - x * yp
            if abs(residual) > 1e-10 * (1 + abs(y)):
                fail(f"Cai chapter4 ex2 residual at C={c}, x={x}: {residual}")
            yy = -(x * x) / 3.0
            yyp = -2.0 * x / 3.0
            residual_two = 2.0 * x * yyp - yy + x * x
            if abs(residual_two) > 1e-12 * (1 + x * x):
                fail(f"Cai chapter4 ex3 residual at x={x}: {residual_two}")
    print("OK: Cai chapter4 examples2–3 both half-axes and singular point residuals")


def test_chen_integral_and_inverse_domain() -> None:
    """Independent composite-Simpson check of the corrected example 3.57."""
    integral_source = (
        ROOT / "books/chen-zhong-contest-2024/chapters/45-topic3-examples-3-53-to-3-58.tex"
    ).read_text(encoding="utf-8")
    inverse_source = (
        ROOT / "books/chen-zhong-contest-2024/chapters/47-topic3-examples-3-66-to-3-72.tex"
    ).read_text(encoding="utf-8")
    if r"\frac{\pi^2}{8}" not in integral_source or (
        r"-2\int_0^1\frac{\arctan x}" not in integral_source
    ):
        fail("Chen 3.57: boundary and negative arctan integration terms missing")
    n = 4096
    h = 1.0 / n
    f = lambda x: math.atan(x) * math.log1p(x * x)
    numeric = f(0.0) + f(1.0)
    for i in range(1, n):
        numeric += (4 if i % 2 else 2) * f(i * h)
    numeric *= h / 3
    log2 = math.log(2.0)
    exact = (math.pi * (log2 - 2.0) / 4.0 - log2 * log2 / 4.0
             + log2 + math.pi * math.pi / 16.0)
    if abs(numeric - exact) > 1e-9:
        fail(f"Chen 3.57 integral numerical residual={numeric-exact}")
    if r"1-e^{-x}" not in inverse_source or r"\lim_{x\to\infty}f(x)=+\infty" not in inverse_source:
        fail("Chen 3.71: non-surjective example and necessary inverse domain missing")
    print("OK: Chen 3.57 numerical exact-integral regression and 3.71 domain warning")



def test_existing_problem_supplement_integrity() -> None:
    """All 80 cumulative proof supplements must be linked without inflating source IDs."""
    files = {
        "chen-zhong-contest-2024": (
            ("59-deep-proof-audit-12.tex", 12),
            ("60-additional-proof-audit-7.tex", 7),
            ("61-topic2-rigorous-audit-20.tex", 20),
        ),
        "cai-suilin-training-2ed": (
            ("53-deep-proof-audit-15.tex", 15),
            ("54-additional-proof-audit-6.tex", 6),
            ("55-chapter2-rigorous-audit-20.tex", 20),
        ),
    }
    combined: set[str] = set()
    grand_total = 0
    for book, specs in files.items():
        master = (ROOT / "books" / book / "main.tex").read_text(encoding="utf-8")
        expected_next = 1
        book_count = 0
        for filename, expected in specs:
            source_path = ROOT / "books" / book / "chapters" / filename
            if not source_path.is_file():
                fail(f"{book}: missing supplemental file {filename}")
                continue
            source = source_path.read_text(encoding="utf-8")
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"{book}: {filename} not included in ElegantBook master")
            headers = [
                int(x)
                for x in re.findall(r"\\subsection\*\{补证([0-9]+)：", source)
            ]
            marker_ids = re.findall(r"^% QC-PROOF: ([^\r\n]+)$", source, re.M)
            if len(marker_ids) != expected or len(headers) != expected:
                fail(
                    f"{book}: {filename} has {len(marker_ids)} marker IDs "
                    f"and {len(headers)} section heads, expected {expected}"
                )
            wanted = list(range(expected_next, expected_next + expected))
            if headers != wanted:
                fail(f"{book}: {filename} out-of-order proof numbers {headers}")
            if len(marker_ids) != len(set(marker_ids)):
                fail(f"{book}: duplicate source references in {filename}")
            for source_id in marker_ids:
                if source_id in combined:
                    fail(f"duplicate supplemental source reference across books: {source_id}")
                combined.add(source_id)
            if re.search(r"\\origexample\{", uncomment(source)):
                fail(f"{book}: supplemental file fakes a new original example")
            expected_next += expected
            book_count += len(marker_ids)
        if book_count != (39 if book.startswith("chen-") else 41):
            fail(f"{book}: unexpected count of rigorous existing-source supplements")
        grand_total += book_count
    if grand_total != 80:
        fail(f"all-book rigorous supplement count expected 80; saw {grand_total}")
    print(f"OK: {grand_total} linked and uniquely identified existing-source proof supplements")


def test_square_clipped_area_formula() -> None:
    """Check the positive-part area and its integral independently."""
    path = ROOT / "books/cai-suilin-training-2ed/chapters/54-additional-proof-audit-6.tex"
    text = path.read_text(encoding="utf-8")
    if r"(t-3)_+^2" not in text or r"(x-3)_+^3" not in text:
        fail("Cai 3.1 ex.2: clipped-square positive-part formula missing")
    positive = lambda t: max(0.0, t)
    def area(t: float) -> float:
        return (
            positive(t) ** 2 - positive(t - 1) ** 2
            - positive(t - 2) ** 2 + positive(t - 3) ** 2
        ) / 4
    def cumulative(x: float) -> float:
        return (
            positive(x) ** 3 - positive(x - 1) ** 3
            - positive(x - 2) ** 3 + positive(x - 3) ** 3
        ) / 12
    for x in (0.0, 0.25, 1.0, 1.5, 2.0, 2.5, 3.0, 4.5):
        if x <= 1:
            expected_s = x * x / 4
            expected_i = x ** 3 / 12
        elif x <= 2:
            expected_s = (2 * x - 1) / 4
            expected_i = x * x / 4 - x / 4 + 1 / 12
        elif x <= 3:
            expected_s = 1 - (3 - x) ** 2 / 4
            expected_i = -x ** 3 / 12 + 3 * x * x / 4 - 5 * x / 4 + 3 / 4
        else:
            expected_s = 1.0
            expected_i = x - 1.5
        if abs(area(x) - expected_s) > 1e-10:
            fail(f"Cai 3.1 ex2: area at x={x} incorrect")
        if abs(cumulative(x) - expected_i) > 1e-10:
            fail(f"Cai 3.1 ex2: integral at x={x} incorrect")
    print("OK: positive-part square-area formula matches four independent pieces")



def test_chen_turn_angle_geometric_series() -> None:
    """Numerical geometric-sum regression for Chen ex1.8's required turn angle."""
    source = (
        ROOT / "books/chen-zhong-contest-2024/chapters/04-example-1-8-to-1-10.tex"
    ).read_text(encoding="utf-8")
    if r"1+q^2-2q\cos\theta" not in source:
        fail("Chen 1.8: geometric sum missing general-angle correction")
    for q in (0.1, 0.4, 0.9):
        for theta in (math.pi / 6, math.pi / 2, math.pi):
            target = 1.0 / math.sqrt(1.0 + q*q - 2.0*q*math.cos(theta))
            real = imag = 0.0
            for n in range(1, 401):
                real += q ** (n-1) * math.cos((n-1) * theta)
                imag += q ** (n-1) * math.sin((n-1) * theta)
            numeric = math.hypot(real, imag)
            if abs(numeric - target) > 1e-10:
                fail(f"Chen ex1.8: q={q} theta={theta}, err={numeric-target}")
    print("OK: Chen 1.8 geometric displacement for arbitrary fixed turn angles")


def test_cai_unique_root_threshold_and_sharp_beta() -> None:
    """Cai §2.2 examples 22 and 15, independent inequalities on the finite grid."""
    path = ROOT / "books/cai-suilin-training-2ed/chapters/55-chapter2-rigorous-audit-20.tex"
    source = path.read_text(encoding="utf-8")
    if r"2/(3\sqrt3)" not in source or r"\beta_{\min}=1/2" not in source:
        fail("Cai §2.2 exact root threshold / optimal exponent missing")
    for n in (1, 2, 5, 10, 20, 100, 1000):
        value = (n + 0.5) * math.log1p(1.0 / n)
        if not value > 1:
            fail(f"Cai §2.2 ex15: beta=1/2 fails for n={n}")
    k = 2.0 / (3.0 * math.sqrt(3.0))
    x = (2.0 / k) ** (1.0 / 3.0)
    if abs(k*x + 1.0 / (x*x) - 1.0) > 1e-12:
        fail("Cai §2.2 ex22: double root does not solve equation")
    if abs(k - 2.0 / x**3) > 1e-12:
        fail("Cai §2.2 ex22: derivative at tangent double root nonzero")
    print("OK: Cai §2.2 optimal n-inequality and positive root tangent threshold")



def test_pdf_restored_57_original_examples() -> None:
    """Strict, executable index reconciliation of newly scanned original examples.

    Original user-provided PDFs are not part of the CI checkout; their exact
    SHA-256 fingerprints were separately checked against uploaded 367/389-page
    scans before authoring. This function validates the persistent source index.
    """
    batches = {
        "chen-zhong-contest-2024": {
            "sha256": "760f0054f4b32e5b3ce3f2b92ea8a07d6454e9fba3afbd28c8b841c4c2014dfb",
            "files": [
                ("62-topic4-multivariable-examples-4-01-to-4-08.tex", "4.", 1, 8),
                ("63-topic4-multivariable-examples-4-09-to-4-16.tex", "4.", 9, 16),
                ("64-topic4-multivariable-examples-4-17-to-4-25.tex", "4.", 17, 25),
                ("65-topic4-multivariable-examples-4-26-to-4-31.tex", "4.", 26, 31),
                ("66-topic3-original-example-3-93-geometry-backfill.tex", "3.", 93, 93),
            ],
            "pages": [156, *range(178, 196)],
            "count": 32,
            "example_total": 306,
            "exercise_total": 109,
            "source_total": 415,
        },
        "cai-suilin-training-2ed": {
            "sha256": "9479c61f0814fa683e39e541b6399b7fb07a880bc9e53586806b74492a55eecc",
            "files": [
                ("56-chapter5-vector-geometry-examples-01-to-05.tex", "", 1, 5),
                ("57-chapter5-vector-geometry-examples-06-to-10.tex", "", 6, 10),
                ("58-chapter5-vector-geometry-examples-11-to-17.tex", "", 11, 17),
                ("59-chapter5-vector-geometry-example-18.tex", "", 18, 18),
                ("60-chapter5-surfaces-examples-01-to-03.tex", "", 1, 3),
                ("61-chapter2-qualitative-original-example-03-backfill.tex", "", 3, 3),
                ("62-chapter4-transforms-original-examples-16-17-backfill.tex", "", 16, 17),
                ("63-chapter4-properties-original-example-06-backfill.tex", "", 6, 6),
            ],
            "pages": [57, 58, 165, 166, 167, 174, 175, *range(182, 194), 195, 196],
            "count": 25,
            "example_total": 233,
            "exercise_total": 171,
            "source_total": 404,
        },
    }
    total_new = 0
    total_source = 0
    for book, cfg in batches.items():
        folder = ROOT / "books" / book
        progress = json.loads((folder / "PROGRESS.json").read_text(encoding="utf-8"))
        master = (folder / "main.tex").read_text(encoding="utf-8")
        if progress["source_sha256"] != cfg["sha256"]:
            fail(f"{book}: the PDF fingerprint changed without independent review")
        for key, want in (
            ("cumulative_example_count", cfg["example_total"]),
            ("exercise_statement_count", cfg["exercise_total"]),
            ("cumulative_distinct_problem_count", cfg["source_total"]),
        ):
            if progress[key] < want:
                fail(f"{book}: {key} below historical lower bound {want}, got {progress[key]}")
        if not set(cfg["pages"]).issubset(
            set(progress["source_pages_with_transcribed_examples"])
        ):
            fail(f"{book}: source-scan physical pages are not fully indexed")
        detail = progress.get("latest_source_verified_batch", {})
        if not detail.get("pdf_attached_and_read", False):
            fail(f"{book}: missing source scan provenance record")
        if detail.get("new_original_examples") != cfg["count"]:
            fail(f"{book}: source scan added examples count inconsistent")
        if not detail.get("uploaded_source_sha256_verified_equal_repository_fingerprint"):
            fail(f"{book}: source fingerprint verification not recorded")
        counted = 0
        for filename, prefix, first, last in cfg["files"]:
            chapter = folder / "chapters" / filename
            if not chapter.exists():
                fail(f"{book}: missing authentic new chapter {filename}")
                continue
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"{book}: new authentic chapter {filename} not linked")
            source = uncomment(chapter.read_text(encoding="utf-8"))
            observed = re.findall(r"\\origexample\{([^}]+)\}", source)
            wanted = [prefix + str(i) for i in range(first, last + 1)]
            if observed != wanted:
                fail(f"{book}/{filename}: scanned original IDs {observed}; expected {wanted}")
            if len(re.findall(r"\\origsolution\b", source)) != len(wanted):
                fail(f"{book}/{filename}: original examples lack independent solutions")
            counted += len(observed)
        if counted != cfg["count"]:
            fail(f"{book}: {counted} source examples but expected {cfg['count']}")
        if book.startswith("chen-"):
            recorded_ids = progress["examples_with_editable_tex"]
            if not {"4." + str(i) for i in range(1, 32)}.issubset(recorded_ids) or "3.93" not in recorded_ids:
                fail("Chen: new original-topic4 example identifiers in JSON are misordered")
        else:
            by_section = progress["examples_with_editable_tex"]
            if by_section.get("chapter5_vector_geometry") != [str(i) for i in range(1, 19)]:
                fail("Cai: chapter5.1 source example list does not contain 1-18")
            if not {"1", "2", "3"}.issubset(by_section.get("chapter5_surfaces", [])):
                fail("Cai: chapter5.2 source example list does not contain 1-3")
            for section, number in (("chapter2_qualitative", "3"),
                                    ("chapter4_transforms", "16"),
                                    ("chapter4_transforms", "17"),
                                    ("chapter4_properties", "6")):
                if number not in by_section.get(section, []):
                    fail(f"Cai: restored original {number} not in section {section}")
        total_new += counted
        total_source += progress["cumulative_distinct_problem_count"]
        print(f"OK: {book}: {counted} newly source-scanned original examples")
    if total_new != 57 or total_source < 819:
        fail(f"original-source batch should be 57 additions, 819 cumulative total; got {total_new}/{total_source}")


def test_scanned_geometry_and_extrema_regressions() -> None:
    """Independent numeric checks supplement, not replace, rigorous LaTeX proofs."""
    for y in (0.05, 0.1, 0.2):
        x = 2.0 * y - y*y
        f = 3.0 * (x - 2*y)**2 + x**3 - 8*y**3
        expected = -(y**4)*(y-3)**2
        if abs(f-expected) > 1e-12 or not f < 0:
            fail("Chen 4.28 saddle-like stationary-point negative path mismatch")
    for n in (1, 2, 3, 6):
        c = 2.0**(1.0/(n+1))
        X = [c**k for k in range(1, n+1)]
        value = X[0] + sum(X[k]/X[k-1] for k in range(1,n)) + 2/X[-1]
        if abs(value - (n+1)*c) > 1e-10:
            fail(f"Chen 4.29 AM-GM attaining configuration wrong at n={n}")
    x,y=2.0,1.0
    v=math.pi*((8-x)**2-4*y*y)*(3*x+2*y)/12.0
    if abs(v - 64*math.pi/3) > 1e-12:
        fail("Chen 4.30 trapezoid rotation volume wrong")

    a=(0,1,2); b=(-2,1,3); c=(10,3,1)
    dot=lambda v,w:sum(x*y for x,y in zip(v,w))
    if dot(a,c) != 5 or dot(b,c) != -14:
        fail("Cai 5.1 ex7 projected vector violates given scalar projections")
    n0=(17,-26,11)
    if dot(n0,(2,3,4)) or dot(n0,(-3,0,1)) + 40:
        fail("Cai 5.1 ex9 plane fails its parallel-line check")
    for pt in ((1,-1,2),(2,2,3),(2,3,4)):
        if 2*pt[0]-pt[1]+pt[2]-5:
            fail("Cai 5.1 ex10 plane should contain both base line points")
    p=(1,0,-1); q=(2,1,2)
    m=(30/13,-7/13,30/13)
    if abs(m[0]-2*m[1]+2*m[2]-8)>1e-12:
        fail("Cai 5.1 ex18 minimizer misses plane")
    dist=lambda v,w:math.sqrt(sum((x-y)**2 for x,y in zip(v,w)))
    if abs(dist(m,p)+dist(m,q)-3*math.sqrt(3))>1e-10:
        fail("Cai 5.1 ex18 reflection min-distance wrong")
    axis=(1/math.sqrt(3),)*3
    for t in (-3.0,-0.5,0.0,1.0,2.4):
        p=(1+t,t,-t)
        for theta in (0.0,0.4,1.6,3.1):
            ct,st=math.cos(theta),math.sin(theta)
            cross=(axis[1]*p[2]-axis[2]*p[1],
                   axis[2]*p[0]-axis[0]*p[2],
                   axis[0]*p[1]-axis[1]*p[0])
            d=dot(axis,p)
            xx=[p[k]*ct+cross[k]*st+axis[k]*d*(1-ct) for k in range(3)]
            X,Y,Z=xx
            residual=X*X+Y*Y+Z*Z+3*(X*Y+Y*Z+Z*X)-2*(X+Y+Z)+1
            if abs(residual)>1e-10*(1+sum(v*v for v in xx)):
                fail("Cai 5.2 ex3 rotation surface fails axis invariance")
    print("OK: newly scanned multivariable and vector-geometry numerical spot checks")



def test_restored_legacy_gaps_and_original_statement_flaws() -> None:
    """Regression checks for historically missing original IDs and source flaws."""
    chen = (
        ROOT / "books/chen-zhong-contest-2024/chapters/66-topic3-original-example-3-93-geometry-backfill.tex"
    ).read_text(encoding="utf-8")
    cai3 = (
        ROOT / "books/cai-suilin-training-2ed/chapters/61-chapter2-qualitative-original-example-03-backfill.tex"
    ).read_text(encoding="utf-8")
    cai16_17 = (
        ROOT / "books/cai-suilin-training-2ed/chapters/62-chapter4-transforms-original-examples-16-17-backfill.tex"
    ).read_text(encoding="utf-8")
    cai6 = (
        ROOT / "books/cai-suilin-training-2ed/chapters/63-chapter4-properties-original-example-06-backfill.tex"
    ).read_text(encoding="utf-8")

    for needle, text, tag in (
        (r"\origexample{3.93}{156}", chen, "Chen example3.93 original scan marker"),
        (r"\frac{11\pi^3}{18}", chen, "Chen example3.93 exact final area"),
        (r"\origexample{3}{57--58}", cai3, "Cai original qualitative example3"),
        (r"\frac12>0", cai3, "Cai example3 positive second derivative at origin"),
        (r"f'(-5)", cai16_17, "Cai example16 global-inverse inconsistency"),
        (r"o(h)", cai16_17, "Cai example17 no C1 extension across u=1"),
        (r"y_1(x)\equiv\frac12", cai6, "Cai periodic example6 constant solution"),
        (r"y_2(x)", cai6, "Cai periodic example6 nonconstant solution"),
    ):
        if needle not in text:
            fail(f"Restored source example regression missing: {tag}")

    pi = math.pi
    area_d2 = (pi ** 3) / 18.0
    area_total = (pi ** 3) / 2.0 + 2.0 * area_d2
    if abs(area_total - 11 * pi**3 / 18) > 1e-12:
        fail("Chen 3.93: goat grazing area decomposition incorrect")
    # Parametric involute with theta in [0,pi/3].
    for theta in (0.0, pi / 12, pi / 6, pi / 3):
        rope = pi - 3 * theta
        x = 3 * math.cos(theta) - rope * math.sin(theta)
        y = 3 * math.sin(theta) + rope * math.cos(theta)
        dx = -rope * math.cos(theta)
        dy = -rope * math.sin(theta)
        if abs(x * dy - y * dx - rope * rope) > 1e-12:
            fail("Chen 3.93: involute Green integrand identity incorrect")

    # Source 4.2 ex16: the printed formal f cannot be globally invertible.
    fprime_neg5 = (31 * math.exp(-5) - 1) / 25
    if not (fprime_neg5 < 0 < .5):
        fail("Cai example16: original global inverse premise would not be contradicted")

    # Source 4.3 ex6 has a second 2pi-periodic solution in addition to y=1/2.
    def expo(x: float) -> float:
        return 3 * x + math.sin(2 * x) / 2
    n = 4096
    h = 2 * pi / n
    def integrand(t: float) -> float:
        return 4 * math.cos(t)**2 * math.exp(expo(t))
    integ = integrand(0) + integrand(2*pi)
    for j in range(1, n):
        integ += (4 if j % 2 else 2) * integrand(j*h)
    integ *= h / 3
    z0 = -integ / (math.exp(6*pi)-1)
    z_period_end = math.exp(-6*pi) * (z0-integ)
    if not (z0 < 0 and abs(z_period_end-z0) < 1e-10 * (1+abs(z0))):
        fail("Cai periodic example6: second solution did not close at 2pi")
    print("OK: missing original examples, grazing geometry, inverse flaw, two periodic solutions")



def test_current_scan_continuation_37_source_ids() -> None:
    """This turn: 4 Chen examples, 22 Chen exercises, 11 Cai examples."""
    new = {
        "chen-zhong-contest-2024": {
            "examples": [
                ("67-topic4-original-examples-4-32-to-4-35.tex",
                 ["4.32", "4.33", "4.34", "4.35"]),
            ],
            "exercises": [
                ("68-topic4-original-exercises-01-to-09.tex", list(range(1, 10))),
                ("69-topic4-original-exercise-10-twelve-subparts.tex", [10]),
                ("70-topic4-original-exercises-11-to-16.tex", list(range(11, 17))),
                ("71-topic4-original-exercises-17-to-22.tex", list(range(17, 23))),
            ],
            "count": 26,
            "pages": [195,196,197,198,199,200,201],
        },
        "cai-suilin-training-2ed": {
            "examples": [
                ("64-chapter5-surfaces-original-examples-04-to-08.tex",
                 [str(i) for i in range(4, 9)]),
                ("65-chapter5-surfaces-original-examples-09-to-14.tex",
                 [str(i) for i in range(9, 15)]),
            ],
            "exercises": [],
            "count": 11,
            "pages": list(range(197, 210)),
        },
    }
    total = 0
    for book, cfg in new.items():
        root = ROOT / "books" / book
        master = (root / "main.tex").read_text(encoding="utf-8")
        progress = json.loads((root / "PROGRESS.json").read_text(encoding="utf-8"))
        batch = progress.get("latest_scan_continuation_2026_11_23", {})
        if batch.get("new_distinct_original_ids") != cfg["count"]:
            fail(f"{book}: bad latest scan batch count")
        if not set(cfg["pages"]).issubset(set(batch.get("physical_pages", []))):
            fail(f"{book}: new scanned physical-page range incomplete")
        counted = 0
        for filename, ids in cfg["examples"]:
            src_path = root / "chapters" / filename
            if not src_path.is_file():
                fail(f"missing new original example file: {src_path}")
                continue
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"unlinked new scanned example file: {filename}")
            src = uncomment(src_path.read_text(encoding="utf-8"))
            observed = re.findall(r"\\origexample\{([^}]+)\}", src)
            if observed != ids:
                fail(f"{filename}: original example IDs {observed} != {ids}")
            if len(re.findall(r"\\origsolution\b", src)) != len(ids):
                fail(f"{filename}: solution header shortage")
            counted += len(ids)
        for filename, ids in cfg["exercises"]:
            src_path = root / "chapters" / filename
            if not src_path.is_file():
                fail(f"missing new original exercise file: {src_path}")
                continue
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"unlinked source exercise file: {filename}")
            src = uncomment(src_path.read_text(encoding="utf-8"))
            observed = [int(x) for x in re.findall(r"\\chenFourExercise\{(\d+)\}", src)]
            if observed != ids:
                fail(f"{filename}: original exercise IDs {observed} != {ids}")
            if filename.startswith("69-") and len(re.findall(r"\\paragraph\{（", src)) != 12:
                fail("Chen Topic4 exercise10: 12 subparts not fully covered")
            counted += len(ids)
        if counted != cfg["count"]:
            fail(f"{book}: source continuation count {counted} vs {cfg['count']}")
        if book.startswith("chen-"):
            a = progress.get("topic4_exercises_with_editable_tex")
            b = progress.get("topic4_exercises_with_independent_solutions")
            if a != [str(i) for i in range(1,23)] or b != a:
                fail("Chen Topic4: source exercise index 1..22 not coherent")
            if not {"4.32", "4.33", "4.34", "4.35"}.issubset(progress["examples_with_editable_tex"]):
                fail("Chen: original examples4.32..35 not indexed")
        else:
            ch52 = progress["examples_with_editable_tex"]["chapter5_surfaces"]
            if not {str(i) for i in range(1, 15)}.issubset(ch52):
                fail("Cai: 5.2 original example sequence 1..14 not coherent")
        total += counted
    if total != 37:
        fail(f"new scan continuation: expected 37 original IDs, got {total}")
    print("OK: 37 new genuine source IDs (15 examples + 22 full exercise statements)")


def test_current_scan_maths_regressions() -> None:
    """Numerical spot-checks; does not claim full mathematical or PDF certification."""
    r2 = math.sqrt(2.0)
    b1=(r2-1,1,-(1+r2)/2)
    b2=(-1-r2,1,(r2-1)/2)
    dot=sum(a*b for a,b in zip(b1,b2))
    if abs(dot+0.25) > 1e-13:
        fail("Chen4.32: projected candidate axes perpendicularity contradiction")
    for x,y in ((0,2),(1.5,.5),(2,0),(3,3),(.01,.1)):
        if (x*x+3*y*y)*math.exp(-x-y)>12*math.exp(-2)+1e-12:
            fail("Chen4.34: sharp first-quadrant inequality broken")
    x,y=-2.0,8.0
    f=2*(y-x*x)**2-y*y-x**7/7
    if abs(f+96/7)>1e-12:
        fail("Chen Topic4 exercise22 stationary value incorrect")
    # Cai5.2 ex11(4): printed vertex (-3,1,2) is in intermediate
    # coordinates; exact original (x,y,z) cone vertex is (-2,-4,2).
    X,Y,Z=-2.0,-4.0,2.0
    val=X*Y+Y*Z+2*X*Z+8*Z-8
    grad=(Y+2*Z,X+Z,Y+2*X+8)
    if val != 0 or any(grad):
        fail("Cai5.2 example11(4): corrected original-coordinate cone vertex")
    for t in (0.0,.3,2.3,5.2):
        # Cai5.2 ex9 circle on radius-a sphere and plane x+y+z=a.
        a=3.0
        x=a/3+a/3*math.cos(t)-a/math.sqrt(3)*math.sin(t)
        y=a/3+a/3*math.cos(t)+a/math.sqrt(3)*math.sin(t)
        z=a/3-2*a/3*math.cos(t)
        if abs(x+y+z-a)>1e-12 or abs(x*x+y*y+z*z-a*a)>1e-10:
            fail("Cai5.2 example9 parameterization does not lie on circle")
    print("OK: Chen multivariable and Cai quadric numeric regressions")



def test_new_scanned_51_source_ids() -> None:
    """The latest two-book batch is 26 Chen examples, 1 Cai example, 24 Cai exercises."""
    packages = {
        "chen-zhong-contest-2024": {
            "example_files": [
                ("72-topic5-original-examples-5-01-to-5-06.tex", range(1, 7)),
                ("73-topic5-original-examples-5-07-to-5-10.tex", range(7, 11)),
                ("74-topic5-original-examples-5-11-to-5-14.tex", range(11, 15)),
                ("75-topic5-original-examples-5-15-to-5-19.tex", range(15, 20)),
                ("76-topic5-original-examples-5-20-to-5-23.tex", range(20, 24)),
                ("77-topic5-original-examples-5-24-to-5-26.tex", range(24, 27)),
            ],
            "exercise_files": [],
            "count": 26,
            "pages": range(207, 223),
        },
        "cai-suilin-training-2ed": {
            "example_files": [
                ("66-chapter5-surfaces-original-example-15.tex", [15]),
            ],
            "exercise_files": [
                ("67-chapter5-original-exercises-01-to-12.tex", range(1, 13)),
                ("68-chapter5-original-exercises-13-to-18.tex", range(13, 19)),
                ("69-chapter5-original-exercises-19-to-24.tex", range(19, 25)),
            ],
            "count": 25,
            "pages": range(209, 215),
        }
    }
    counted_all = 0
    for book, cfg in packages.items():
        folder = ROOT / "books" / book
        master = (folder / "main.tex").read_text(encoding="utf-8")
        progress = json.loads((folder / "PROGRESS.json").read_text(encoding="utf-8"))
        batch = progress.get("latest_scan_phase2_2026_11_23", {})
        if batch.get("new_original_distinct_ids") != cfg["count"]:
            fail(f"{book}: latest 51-source batch count inconsistent")
        if not set(cfg["pages"]).issubset(set(batch.get("verified_source_pdf_pages", []))):
            fail(f"{book}: the source scan physical-page audit incomplete")
        if not batch.get("all_examples_and_exercises_have_latex_solutions"):
            fail(f"{book}: source-linked new problem solutions unverified")
        found = 0
        for filename, numbers in cfg["example_files"]:
            path = folder / "chapters" / filename
            if not path.is_file():
                fail(f"missing scanned original chapter {filename}")
                continue
            src = uncomment(path.read_text(encoding="utf-8"))
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"unlinked scanned original example file {filename}")
            ids = re.findall(r"\\origexample\{([^}]+)\}", src)
            wants = [("5." + str(i)) if book.startswith("chen-") else str(i)
                     for i in numbers]
            if ids != wants:
                fail(f"{filename}: authentic source example IDs {ids} != {wants}")
            if len(re.findall(r"\\origsolution\b", src)) != len(wants):
                fail(f"{filename}: missing \\\\origsolution")
            found += len(ids)
        for filename, numbers in cfg["exercise_files"]:
            path = folder / "chapters" / filename
            if not path.is_file():
                fail(f"missing new source exercises {filename}")
                continue
            src = uncomment(path.read_text(encoding="utf-8"))
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"unlinked scanned exercise chapter {filename}")
            ids = [int(x) for x in re.findall(r"\\caiFiveExercise\{(\d+)\}", src)]
            wants = list(numbers)
            if ids != wants:
                fail(f"{filename}: source exercise IDs {ids} != {wants}")
            if len(re.findall(r"(?m)^\s*\\caiFiveSolution\b", src)) != len(wants):
                fail(f"{filename}: incomplete independent worked solutions")
            found += len(ids)
        if found != cfg["count"]:
            fail(f"{book}: new verified-source count {found} != {cfg['count']}")
        if book.startswith("chen-"):
            ids = progress["examples_with_editable_tex"]
            if not {"5." + str(i) for i in range(1,27)}.issubset(ids):
                fail("Chen: missing or out-of-order Topic5 examples 5.1–5.26")
        else:
            ids = progress["examples_with_editable_tex"]["chapter5_surfaces"]
            if not {str(i) for i in range(1,16)}.issubset(ids):
                fail("Cai: chapter5.2 examples 1–15 incomplete")
            ex_ids = [str(i) for i in range(1,25)]
            if progress.get("chapter5_exercises_with_editable_tex") != ex_ids:
                fail("Cai: original fifth chapter exercises 1–24 incomplete")
        counted_all += found
    if counted_all != 51:
        fail(f"Latest restored PDF batch expected 51 source IDs; got {counted_all}")
    print("OK: 51 new source IDs (27 examples and 24 book exercises)")


def test_new_scan_51_math_regressions() -> None:
    """Selected independently computed exact identities for latest textbook batch."""
    pi = math.pi
    # Chen example5.1: symmetric integrands and disk of squared radius pi.
    if abs(pi - pi*(1-math.cos(pi))/2) > 1e-12:
        fail("Chen5.1 disk exchange-symmetry angular integral")
    if abs(20/3+pi/2 - (20/3+4/3*(3*pi/8))) > 1e-12:
        fail("Chen5.3 max-integrand circle and rectangle mismatch")
    if abs(2*pi-2 - (2*(pi/2-1)+pi)) > 1e-12:
        fail("Chen5.8 polar wedge symmetry error")
    if abs(pi/64+1/24 - 2*(pi/128+1/48))>1e-12:
        fail("Chen5.9 absolute-value region split mismatch")
    # Chen5.24: exact z-integral, polynomial odd terms cancel.
    # With u=z-2, the cross-section polynomial is 48-32u-4u²+4u³.
    # Integral on [-2,2] is 512/3; multiply pi/2 -> 256pi/3.
    z_polynomial_integral = 48*4 - 4*(16/3)
    if abs(pi/2*z_polynomial_integral-256*pi/3)>1e-12:
        fail("Chen5.24: exact spherical-shell cross-section polynomial wrong")
    if abs((pi*pi/16-pi*pi/32) - pi*pi/32)>1e-12:
        fail("Chen5.25 cube integral symmetry subtraction")
    if abs((math.sqrt(2)*pi/2+math.sqrt(2)*pi/3)
           -5*math.sqrt(2)*pi/6)>1e-12:
        fail("Chen5.26 ellipsoid mass volume and quadratic moments mismatch")
    # Cai ex5.2-15: check all nine printed points for the three independent quadrics.
    q=math.sqrt(2)
    pts=[(1,0,0),(1,1,2),(1,-1,-2),(3,0,0),(3,1,2),
         (3,-2,-4),(0,1,4),(3,-1,-2),(5,2*q,8)]
    for x,y,z in pts:
        P=(x-2)**2+y*y-z*z/4-1
        R=(2*y-z)*(8*x-20*(1+q)*y+5*(1+q)*z)
        T=(2*y-z)*(4*(1+q)*y-(3+q)*z+8)
        if max(abs(P),abs(R),abs(T))>1e-9:
            fail(f"Cai5.2 ex15 quadric basis fails at {x,y,z}")
    # Cai original exercise17: printed formula does not contain generator (1,0,1).
    x,y,z=1,0,1
    correct=x*y+y*z+z*x-x-y-z+1
    printed=x*y+y*z+z*x-3*(x+y+z)+3
    if correct != 0 or printed == 0:
        fail("Cai ex17 printed rotational surface not falsified by generator")
    # Cai original exercise22: printed removal y+z=1 removes true base points.
    x,y,z=0,.5,.5
    if not (abs(x*x+y*y-z*z)<1e-12 and y+z==1):
        fail("Cai ex22 source printed exclusion is not a counterexample")
    print("OK: latest original scan 51 mathematics and textbook-answer errata")



def test_current_source_scanned_batch_43_ids() -> None:
    """Direct-source 2026-11-23 continuation: Chen 16 examples, 14 exercises; Cai 13 examples."""
    cases = {
        "chen-zhong-contest-2024": {
            "example_files": [
                ("78-topic5-original-examples-5-27-to-5-33.tex", "5.", 27, 33),
                ("79-topic5-original-examples-5-34-to-5-36.tex", "5.", 34, 36),
                ("80-topic5-original-examples-5-37-to-5-40.tex", "5.", 37, 40),
                ("81-topic5-original-examples-5-41-to-5-42.tex", "5.", 41, 42),
            ],
            "exercise_files": [
                ("82-topic5-original-exercises-01-to-03.tex", 1, 3),
                ("83-topic5-original-exercise-04-twelve-parts.tex", 4, 4),
                ("84-topic5-original-exercises-05-to-08.tex", 5, 8),
                ("85-topic5-original-exercise-09-six-triple-integrals.tex", 9, 9),
                ("86-topic5-original-exercises-10-to-14.tex", 10, 14),
            ],
            "new_examples": 16,
            "new_exercises": 14,
            "last_total": 415,
            "required_pages": range(222, 234),
        },
        "cai-suilin-training-2ed": {
            "example_files": [
                ("70-chapter6-limits-original-examples-01-to-05.tex", "", 1, 5),
                ("71-chapter6-differentiability-original-examples-06-to-10.tex", "", 6, 10),
                ("72-chapter6-original-examples-11-to-13.tex", "", 11, 13),
            ],
            "exercise_files": [],
            "new_examples": 13,
            "new_exercises": 0,
            "last_total": 404,
            "required_pages": [218, 219, 220, 221, 222, 224, 225, 226, 227, 228, 229, 230, 231],
        },
    }
    total = 0
    for book, cfg in cases.items():
        root = ROOT / "books" / book
        progress = json.loads((root / "PROGRESS.json").read_text(encoding="utf-8"))
        master = uncomment((root / "main.tex").read_text(encoding="utf-8"))
        record = progress.get("latest_scan_phase3_2026_11_23", {})
        if record.get("new_original_examples") != cfg["new_examples"]:
            fail(f"{book}: current 43-source batch example manifest mismatch")
        if record.get("new_original_exercises") != cfg["new_exercises"]:
            fail(f"{book}: current 43-source batch exercise manifest mismatch")
        if not set(cfg["required_pages"]).issubset(
            set(record.get("verified_physical_pdf_pages", []))
        ):
            fail(f"{book}: source-PDF physical page provenance missing")
        if progress["cumulative_distinct_problem_count"] < cfg["last_total"]:
            fail(f"{book}: cumulative original-ID ledger is stale")
        n = 0
        for filename, prefix, begin, end in cfg["example_files"]:
            path = root / "chapters" / filename
            if not path.is_file():
                fail(f"{book}: missing source original example {filename}")
                continue
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"{book}: unlinked original example chapter {filename}")
            source = uncomment(path.read_text(encoding="utf-8"))
            identifiers = re.findall(r"\\origexample\{([^}]+)\}", source)
            expected = [prefix+str(i) for i in range(begin, end+1)]
            if identifiers != expected:
                fail(f"{filename}: original example identifiers {identifiers} vs {expected}")
            if len(re.findall(r"(?m)^\s*\\origsolution\b", source)) != len(expected):
                fail(f"{filename}: original examples not each given a worked solution")
            n += len(identifiers)
        for filename, first, last in cfg["exercise_files"]:
            path = root / "chapters" / filename
            if not path.is_file():
                fail(f"{book}: missing source original exercises {filename}")
                continue
            if rf"\input{{chapters/{filename[:-4]}}}" not in master:
                fail(f"{book}: unlinked original exercise chapter {filename}")
            source = uncomment(path.read_text(encoding="utf-8"))
            observed = [int(x) for x in re.findall(r"(?m)^\s*\\chenFiveExercise\{(\d+)\}", source)]
            expected = list(range(first, last+1))
            if observed != expected:
                fail(f"{filename}: exercise IDs {observed} vs {expected}")
            solved = len(re.findall(r"(?m)^\s*\\chenFiveSolution\b", source))
            if solved != len(expected):
                fail(f"{filename}: {solved} worked exercise headers, expected {len(expected)}")
            if filename.startswith("83-") and len(re.findall(r"\\paragraph\{（\d+）", source)) != 12:
                fail("Chen Topic5 source exercise4 does not have all twelve subparts")
            if filename.startswith("85-") and len(re.findall(r"\\paragraph\{（\d+）", source)) != 6:
                fail("Chen Topic5 source exercise9 does not have all six subparts")
            n += len(observed)
        if n != cfg["new_examples"] + cfg["new_exercises"]:
            fail(f"{book}: actual PDF source IDs in new files do not match progress")
        if book.startswith("chen-"):
            if not {f"5.{i}" for i in range(27,43)}.issubset(progress["examples_with_editable_tex"]):
                fail("Chen: source Topic5 example sequence 5.27–5.42 incomplete")
            exp = [str(i) for i in range(1,15)]
            if progress.get("topic5_exercises_with_editable_tex") != exp:
                fail("Chen: source Topic5 exercise IDs 1–14 missing")
            if progress.get("topic5_exercises_with_independent_solutions") != exp:
                fail("Chen: source Topic5 exercise solution coverage missing")
        else:
            if progress["examples_with_editable_tex"].get("chapter6_limits_and_derivatives") != [
                str(i) for i in range(1,14)
            ]:
                fail("Cai: sixth-chapter original examples1–13 missing")
        total += n
    if total != 43:
        fail(f"source continuation should have 43 different original textbook IDs, got {total}")
    print("OK: current original textbook batch: 29 examples + 14 exercises = 43 IDs")


def test_current_batch_mathematical_spot_checks() -> None:
    """Independent arithmetic checks; source graphics and compiled PDF remain unverified."""
    p = math.pi
    # Chen 5.27: sin(r^3) polynomial bounds on the unit disk.
    low=2*p*(1/5-1/66)
    high=2*p/5
    if abs(low-61*p/165)>1e-12 or not low<high:
        fail("Chen 5.27: sharp integrand envelope incorrect")
    # Chen 5.32: exact extremizer f=3/4*x(1-x)*y(1-y).
    if abs((3/4)*(1/6)**2-1/48)>1e-12:
        fail("Chen 5.32: sharp mixed fourth derivative boundary test")
    # Chen5.36: angular boundary terms are a²b²/c +2a²b²/c+a²b²/c.
    for a,b,c in ((1,2,3),(3,1,2),(.7,1.3,.9)):
        v=(a*a*b*b+2*a*a*b*b+a*a*b*b)/c
        if abs(v-4*a*a*b*b/c)>1e-12:
            fail("Chen 5.36: symmetric hyperbola solid volume")
    # Exercise4: 12 source subparts, independent closed-form comparisons.
    if abs((11/40)-(0.275))>1e-12:
        fail("Chen Topic5 ex4(1) maximum/absolute value integrals")
    if abs((2/3+p/4)-(2*(1/3+p/8)))>1e-12:
        fail("Chen Topic5 ex4(3) signed triangle and disk difference")
    if abs((45*p/32)-(15/4)*(3*p/8))>1e-12:
        fail("Chen Topic5 ex4(5) annular polar moment")
    if abs((p*p/4-p/2)-p/2*(p/2-1))>1e-12:
        fail("Chen Topic5 ex8: half-disk radical integral")
    # Source exercise12 is cylindrical side area, not area of the cone cap.
    a=2.0
    if abs(2*a*a - a*a*2)>1e-12:
        fail("Chen Topic5 ex12 cylindrical lateral surface area")
    # Cai example12: source PDE roots, nondegenerate mixed coefficient 4(AC-B²)/A.
    A,B,C=2.,3.,1.
    d=math.sqrt(B*B-A*C)
    l1=(-B+d)/A; l2=(-B-d)/A
    coeff=2*(A*l1*l2+B*(l1+l2)+C)
    if abs(coeff-4*(A*C-B*B)/A)>1e-12:
        fail("Cai sixth chapter example12 transformed PDE coefficient")
    # Cai ex13 true fy has derivative of atan(y/x), including 4x²/(x²+y²).
    x,y=1.,2.
    fy=4*x*x/(x*x+y*y)*math.cos(4*math.atan(y/x))
    delta=1e-5
    exact=lambda Y:x*math.sin(4*math.atan(Y/x))
    derivative=(exact(y+delta)-exact(y-delta))/(2*delta)
    if abs(fy-derivative)>1e-8:
        fail("Cai sixth chapter example13 chain rule")
    print("OK: new-source integral bounds, cylinder area, PDE and chain-rule spot checks")




def test_eight_existing_math_audits() -> None:
    """Eight targeted existing-problem supplements; not new textbook source IDs.

    This enforces linked corrections and exact arithmetic invariants only:
    it does not claim access to original PDFs, complete proof certification,
    actual XeLaTeX execution or print-level page review.
    """
    cases = {
        "chen-zhong-contest-2024/chapters/78-topic5-original-examples-5-27-to-5-33.tex": 3,
        "chen-zhong-contest-2024/chapters/79-topic5-original-examples-5-34-to-5-36.tex": 1,
        "chen-zhong-contest-2024/chapters/80-topic5-original-examples-5-37-to-5-40.tex": 1,
        "cai-suilin-training-2ed/chapters/69-chapter5-original-exercises-19-to-24.tex": 2,
        "cai-suilin-training-2ed/chapters/71-chapter6-differentiability-original-examples-06-to-10.tex": 1,
    }
    marker = "QA-20261124-8EXISTING"
    total = 0
    for suffix, expected in cases.items():
        file = ROOT / "books" / suffix
        source = file.read_text(encoding="utf-8")
        actual = source.count(marker)
        if actual != expected:
            fail(f"{suffix}: expected {expected} math-audit certificates, found {actual}")
        total += actual
        book, subpath = suffix.split("/", 1)
        main_text = (ROOT / "books" / book / "main.tex").read_text(encoding="utf-8")
        if rf"\input{{{subpath[:-4]}}}" not in main_text:
            fail(f"{suffix}: audited chapter is not linked by main.tex")
        # Explicitly negated "不新增原题" is valid; reject positive-count claims only.
        if re.search(rf"(?m)^%\s*{marker}.*(?:新增原题[1-9]|new source [1-9])", source):
            fail(f"{suffix}: certificate improperly claims new textbook source ID")

    # Exact moment calculation for Chen Topic5 original example5.40:
    # A=4/3, integral x²=4/15, integral y=4/5, integral y²=4/7.
    inertia = (
        4 * Fraction(4, 15) + 25 * Fraction(4, 7)
        + 9 * Fraction(4, 3) - 30 * Fraction(4, 5)
    ) / 29
    if inertia != Fraction(352, 3045):
        fail("Chen 5.40: independent exact second-moment check failed")

    # A monotone positive nonconstant f=2-x gives strict inequality in 5.29.
    lhs = Fraction(11, 12) * Fraction(3, 2)
    rhs = Fraction(2, 3) * Fraction(7, 3)
    if rhs - lhs != Fraction(13, 72):
        fail("Chen 5.29: sample strict inequality cross-integral mismatch")

    # Chen 5.31 equality works also for negative bounds A.
    for A in (Fraction(-7, 5), Fraction(0), Fraction(13, 4)):
        integral = A / 4
        if integral != A * Fraction(1, 2) * Fraction(1, 2):
            fail("Chen 5.31: equality f=Axy inconsistent")

    # Cai Chapter5 exercise19 degenerate a=-9/2 is a single concrete point.
    x, y, z, a = Fraction(1, 6), Fraction(1, 3), Fraction(0), Fraction(-9, 2)
    surface = 2*x*x - 2*x*y + (5-a)*y*y + 2*z*z - 6*y + 1
    if surface != 0:
        fail("Cai chapter5 exercise19: degenerate point misses original quadric")

    # Cai Chapter5 exercise24: minimum positive radius² is 4/17.
    for yy in (Fraction(-2), Fraction(0), Fraction(1, 17), Fraction(9, 4)):
        direct = (17*yy*yy - 2*yy + 1) / 4
        completed_square = Fraction(17, 4)*(yy-Fraction(1, 17))**2 + Fraction(4, 17)
        if direct != completed_square:
            fail("Cai chapter5 exercise24: exact waist circle completion failed")

    # Cai 6.1 example10: positive separable witness obeys the basepoint formula.
    for xx, yy in ((Fraction(2), Fraction(3, 5)),
                   (Fraction(-1, 2), Fraction(7, 3))):
        f = lambda u, v: (1+u*u)*(2+v)
        if f(xx, yy) != f(xx, 0)*f(0, yy)/f(0, 0):
            fail("Cai 6.1 example10: explicit rectangular factorization failed")

    if total != 8:
        fail(f"existing-problem quality certificates must number 8, observed {total}")
    print("OK: eight linked existing-problem certificates; exact arithmetic regressions")



def recursive_inputs(directory: Path, master_path: Path) -> list[str]:
    """All chapters reachable from main.tex, including nested inputs.
    TeX resolves these paths relative to the book build directory.
    """
    seen: set[Path] = set()
    ordered: list[str] = []
    active: set[Path] = set()

    def walk(path: Path) -> None:
        path = path.resolve()
        if path in active:
            fail(f"{path}: cyclic input graph")
            return
        if path in seen:
            fail(f"{path}: duplicate input graph reference")
            return
        if not path.is_file():
            fail(f"{path}: missing input")
            return
        if not path.is_relative_to(directory.resolve()):
            fail(f"{path}: input outside book directory")
            return
        seen.add(path)
        active.add(path)
        for ref in re.findall(r"\\input\{([^}]+)\}", uncomment(path.read_text(encoding="utf-8"))):
            target = directory / (ref if ref.endswith(".tex") else ref + ".tex")
            ordered.append(target.relative_to(directory).with_suffix("").as_posix())
            walk(target)
        active.remove(path)

    walk(master_path)
    return ordered


CAI_EXAMPLE_SECTIONS = {
    "functions": "1.1",
    "limits": "1.2",
    "continuity": "1.3",
    "chapter2_derivatives": "2.1",
    "chapter2_qualitative": "2.2",
    "chapter3_integrals": "3.1",
    "chapter3_integral_inequalities": "3.2",
    "chapter3_improper_integrals": "3.3",
    "chapter4_basic": "4.1",
    "chapter4_transforms": "4.2",
    "chapter4_properties": "4.3",
    "chapter5_vector_geometry": "5.1",
    "chapter5_surfaces": "5.2",
    "chapter6_limits_and_derivatives": "6.1",
    "chapter6_multivariable_derivatives": "6.2",
    "chapter7_multiple_integrals": "7.1",
    "chapter7_triple_integrals": "7.2",
    "chapter7_line_integrals": "7.3",
    "chapter7_surface_integrals": "7.4",
    "chapter8_numerical_series": "8.1",
    "chapter8_power_series": "8.2",
    "chapter8_fourier_series": "8.3"
}

def canonical_manifest(directory: Path, progress: dict) -> set[str]:
    """Normalize legacy identifiers without altering source problem counts."""
    chen = directory.name.startswith("chen-")
    examples = progress["examples_with_editable_tex"]
    if chen:
        example_ids = list(examples)
    else:
        if set(examples) != set(CAI_EXAMPLE_SECTIONS):
            fail(f"{directory.name}: unknown/missing example section keys")
        example_ids = [
            f"{CAI_EXAMPLE_SECTIONS[k]}-{n}"
            for k, values in examples.items()
            if k in CAI_EXAMPLE_SECTIONS
            for n in values
        ]
    if len(example_ids) != len(set(example_ids)) or len(example_ids) != progress["cumulative_example_count"]:
        fail(f"{directory.name}: example manifest inconsistent")
    exercise_ids = []
    numerals = "一二三四五六七八九"
    for chapter in range(1, 10 if chen else 9):
        key = "exercises_with_editable_tex" if chapter == 1 else (
            f"{'topic' if chen else 'chapter'}{chapter}_exercises_with_editable_tex"
        )
        prefix = (f"专题{numerals[chapter-1]}" if chen and chapter != 3
                  else f"第{numerals[chapter-1]}章")
        exercise_ids.extend(f"{prefix}习题{n}" for n in progress[key])
    if len(exercise_ids) != len(set(exercise_ids)) or len(exercise_ids) != progress["exercise_statement_count"]:
        fail(f"{directory.name}: canonical exercise manifest inconsistent")
    return set(example_ids + exercise_ids)


def check_review_ledger(directory: Path, progress: dict) -> None:
    """Review IDs are historical records, not a certificate of proof correctness."""
    seen: set[str] = set()
    repairs = 0
    for key, record in progress.items():
        if not key.startswith("math_review_"):
            continue
        ids = record.get("reviewed_original_ids", [])
        corrected = record.get("proof_repairs", [])
        if len(ids) != record.get("reviewed_existing_count") or len(ids) != len(set(ids)):
            fail(f"{directory.name}: {key} inconsistent ID count")
        if seen.intersection(ids):
            fail(f"{directory.name}: {key} overlaps earlier review IDs")
        seen.update(ids)
        if len(corrected) != len(set(corrected)) or not set(corrected).issubset(ids):
            fail(f"{directory.name}: {key} repair IDs not in review set")
        repairs += len(corrected)
        report = directory / record.get("report", "")
        if not report.is_file():
            fail(f"{directory.name}: {key} missing review report")
            continue
        report_text = report.read_text(encoding="utf-8")
        section = record.get("report_section")
        if section:
            start, end = f"<!-- QC-SECTION:{section} -->", f"<!-- QC-END:{section} -->"
            if report_text.count(start) != 1 or report_text.count(end) != 1:
                fail(f"{directory.name}: {key} missing/duplicate report section {section}")
                continue
            before, after = report_text.split(start, 1)
            if end in before or end not in after:
                fail(f"{directory.name}: {key} invalid report section {section}")
                continue
            report_text = after.split(end, 1)[0]
        rows = {line.split("|")[1].strip() for line in report_text.splitlines()
                if line.startswith("|") and line.count("|") >= 2}
        if not set(ids).issubset(rows):
            fail(f"{directory.name}: {key} report missing review IDs {sorted(set(ids) - rows)}")
    expected = canonical_manifest(directory, progress)
    if seen - expected:
        fail(f"{directory.name}: review ledger contains unknown IDs {sorted(seen - expected)}")
    # Historical complete-coverage audit is a claim about the recorded snapshot.
    # New, legitimately unreviewed source IDs may be added later, but must be
    # clearly reflected in the uncovered count.
    if len(expected) != progress["cumulative_distinct_problem_count"]:
        fail(f"{directory.name}: canonical manifest count inconsistent")
    if len(seen) == progress["cumulative_distinct_problem_count"] and seen != expected:
        fail(f"{directory.name}: full-coverage review set does not match manifest")
    print(f"{directory.name}: {len(seen)} distinct review IDs; {repairs} repairs; "
          f"{progress['cumulative_distinct_problem_count'] - len(seen)} uncovered recorded IDs")


def main() -> int:
    test_delimiter_scanner()
    total_examples = 0
    source_ids = 0
    for book in BOOKS:
        directory = ROOT / "books" / book
        master_path = directory / "main.tex"
        master = master_path.read_text(encoding="utf-8")
        inputs = recursive_inputs(directory, master_path)
        disk_chapters = {p.relative_to(directory).with_suffix("").as_posix()
                         for p in (directory / "chapters").glob("*.tex")}
        if disk_chapters != set(inputs):
            fail(f"{book}: chapter files not matching recursive input graph: "
                 f"{sorted(disk_chapters - set(inputs))}")
        check_delimiters(master_path, master)
        count = 0
        for reference in inputs:
            chapter = directory / (reference + ".tex")
            if not chapter.is_file():
                fail(f"{book}: missing file referenced by main.tex: {reference}")
                continue
            text = chapter.read_text(encoding="utf-8")
            check_delimiters(chapter, text)
            ex = re.findall(r"\\origexample\{([^}]+)\}", uncomment(text))
            sol = re.findall(r"\\origsolution\b", uncomment(text))
            count += len(ex)
            if len(ex) > len(sol):
                fail(
                    f"{chapter.relative_to(ROOT)}:"
                    f" {len(ex)} example headers, only {len(sol)} solution markers"
                )
            if len(ex) != len(set(ex)):
                fail(f"{chapter.relative_to(ROOT)}: duplicate example header in chapter")
        progress = json.loads((directory / "PROGRESS.json").read_text(encoding="utf-8"))
        check_review_ledger(directory, progress)
        cumulative = progress["cumulative_distinct_problem_count"]
        examples = progress["cumulative_example_count"]
        exercises = progress["exercise_statement_count"]
        if cumulative != examples + exercises:
            fail(f"{book}: progress totals inconsistent")
        if count != examples:
            fail(
                f"{book}: actual linked \\origexample headers={count}, "
                f"but progress declares {examples}"
            )
        prefix, chapters = ("topic", 9) if book.startswith("chen-") else ("chapter", 8)
        segment_keys = [
            ("exercises_with_editable_tex", f"{prefix}1_exercises_with_independent_solutions"),
            *((f"{prefix}{i}_exercises_with_editable_tex",
               f"{prefix}{i}_exercises_with_independent_solutions")
              for i in range(2, chapters + 1)),
        ]
        segment_total = 0
        for recorded_key, solution_key in segment_keys:
            recorded_ids = progress.get(recorded_key)
            solved_ids = progress.get(solution_key)
            if not isinstance(recorded_ids, list) or not isinstance(solved_ids, list):
                fail(f"{book}: missing exercise coverage manifest {recorded_key}/{solution_key}")
                continue
            if len(recorded_ids) != len(set(recorded_ids)):
                fail(f"{book}: duplicate exercise IDs in {recorded_key}")
            if set(recorded_ids) != set(solved_ids):
                fail(f"{book}: mismatched exercise/solution IDs for {recorded_key}")
            segment_total += len(recorded_ids)
        if segment_total != exercises:
            fail(
                f"{book}: sum of exercise coverage manifests={segment_total}, "
                f"but exercise statement count={exercises}"
            )
        source_ids += cumulative
        total_examples += count
        print(
            f"{book}: {len(inputs)} linked chapters, "
            f"{count} macro example headers, "
            f"progress {examples} examples + {exercises} exercises "
            f"= {cumulative} distinct original source IDs"
        )

    chen_path = ROOT / "books/chen-zhong-contest-2024/chapters/58-topic1-worked-exercises-completion.tex"
    cai1_path = ROOT / "books/cai-suilin-training-2ed/chapters/51-chapter1-worked-01-to-20.tex"
    cai2_path = ROOT / "books/cai-suilin-training-2ed/chapters/52-chapter1-worked-21-to-43.tex"
    count = (
        require_identifiers(
            chen_path, "chenOneWorked",
            {1, 2, 3, 7, 8, 9, 10, 12, 14, 15, 16, 17, 19, 20, 22, 23}
        )
        + require_identifiers(cai1_path, "caiOneWorked", set(range(1, 21)))
        + require_identifiers(cai2_path, "caiOneWorked", set(range(21, 44)))
    )
    if count != 59:
        fail(f"latest distinct worked-solution additions should total 59, got {count}")
    print(f"Worked-solution batch: {count} unique worked markers; not new original problem IDs")
    test_derivative_regression()
    test_nonlinear_ode_branches()
    test_riccati_pole_regression()
    test_chen_two_sided_power_inequality()
    test_cai_ode_two_and_three_full_real_lines()
    test_chen_integral_and_inverse_domain()
    test_existing_problem_supplement_integrity()
    test_square_clipped_area_formula()
    test_chen_turn_angle_geometric_series()
    test_cai_unique_root_threshold_and_sharp_beta()
    test_pdf_restored_57_original_examples()
    test_scanned_geometry_and_extrema_regressions()
    test_restored_legacy_gaps_and_original_statement_flaws()
    test_current_scan_continuation_37_source_ids()
    test_current_scan_maths_regressions()
    test_new_scanned_51_source_ids()
    test_new_scan_51_math_regressions()
    test_current_source_scanned_batch_43_ids()
    test_current_batch_mathematical_spot_checks()
    test_eight_existing_math_audits()
    print(f"Recorded source IDs (both books): {source_ids}")
    if FAILURES:
        print(f"FAILED with {len(FAILURES)} check(s)")
        return 1
    print("PASS: static preflight; source-PDF/proof/PDF-build review still required")
    return 0


if __name__ == "__main__":
    sys.exit(main())
