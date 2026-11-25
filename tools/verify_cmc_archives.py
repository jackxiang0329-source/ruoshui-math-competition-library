#!/usr/bin/env python3
"""Verify archived CMC ZIP members and extracted source files, not math proofs."""
from pathlib import Path
import hashlib
import json
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "datasets/qc/undergraduate/domestic-cmc-archives/manifest.json"

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def main() -> None:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    checked = merged = 0
    for archive in data["sources"]:
        path = ROOT / archive["archive"]
        if sha256(path.read_bytes()) != archive["archive_sha256"]:
            raise ValueError("Archive SHA mismatch: " + str(path))
        with zipfile.ZipFile(path) as zf:
            bad = zf.testzip()
            if bad is not None:
                raise ValueError("Archive CRC mismatch: " + bad)
            for entry in archive["files"]:
                original = zf.read(entry["archive_member"])
                if sha256(original) != entry["sha256"]:
                    raise ValueError("Archive member SHA mismatch: " + entry["archive_member"])
                if "source_part" in entry:
                    # Compare exact preserved source bytes with the ZIP member.
                    target = ROOT / entry["consolidated_into"]
                    part = entry["source_part"]
                    payload = target.read_bytes()
                    marker = b"^% SOURCE-PART " + re.escape(part.encode("utf-8")) + b" " + entry["original_git_blob_sha"].encode("ascii") + b"\n"
                    matches = re.findall(marker + rb"(.*?)^% END-SOURCE-PART\n", payload, flags=re.M | re.S)
                    if len(matches) != 1 or matches[0] not in (original, original + b"\n"):
                        raise ValueError("Consolidated source bytes mismatch: " + part)
                    merged += 1
                elif "consolidated_into" in entry:
                    merged += 1
                    if not (ROOT / entry["consolidated_into"]).is_file():
                        raise FileNotFoundError(entry["consolidated_into"])
                else:
                    destination = ROOT / entry["repository_path"]
                    payload = destination.read_bytes()
                    if "current_git_blob_sha" in entry:
                        git_object = b"blob " + str(len(payload)).encode("ascii") + b"\x00" + payload
                        if hashlib.sha1(git_object).hexdigest() != entry["current_git_blob_sha"]:
                            raise ValueError("Edited script Git blob SHA mismatch: " + str(destination))
                    elif sha256(payload) != entry["sha256"]:
                        raise ValueError("Extracted source SHA mismatch: " + str(destination))
                checked += 1
    print(json.dumps({"archive_members_verified": checked,
        "standalone_archive_files": checked - merged,
        "source_documents_merged_to_readme": merged,
        "math_proof_qc_status": "not_verified"}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
