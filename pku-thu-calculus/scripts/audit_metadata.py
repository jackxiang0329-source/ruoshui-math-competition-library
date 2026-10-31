#!/usr/bin/env python3
"""Validate JSON evidence and current 3031-slot review ledger (not proof validity)."""
from pathlib import Path
import json
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "meta"
def main():
    paths = sorted(META.glob("*.json"))
    assert 5 <= len(paths) <= 32, "Audit records should stay curated; see archive branch for historical rounds."
    assert paths, "missing source metadata"
    for path in paths:
        with path.open(encoding="utf-8") as fh:
            json.load(fh)
    latest = META / "qa56_stage16_last_3_answer_variant_independent_math_2026-10-31.json"
    record = json.loads(latest.read_text(encoding="utf-8"))
    assert record["combined_third_pass_slot_coverage"] == 3031
    assert record["prior_coverage"] == 3028
    assert record["added_new_independent_math_slots"] == 3
    assert record["remaining_slot_ids"] == 0
    assert len(record["records"]) == 3
    assert len({row["slot"] for row in record["records"]}) == 3
    assert not record["all_source_authentication_complete"]
    assert not record["whole_bank_semantic_dedup_complete"]
    assert not record["whole_book_ci_success_verified"]
    books = ["01-topics-foundations.tex", "02-topics-advanced.tex",
             "03-exams-historical.tex", "04-exams-current.tex"]
    assert all((ROOT / "book" / x).is_file() for x in books)
    print(f"PASS: {len(paths)} JSON evidence files parse; QA56 ledger records 3031/3031 slots.")
    print("NOTE: This does not certify independent mathematical validity, provenance, or PDF layout.")
if __name__ == "__main__":
    main()
