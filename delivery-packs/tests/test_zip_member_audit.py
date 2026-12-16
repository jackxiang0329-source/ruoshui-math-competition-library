#!/usr/bin/env python3
"""Small synthetic ZIP fixtures for the read-only audit tool."""
import importlib.util
import pathlib
import tempfile
import unittest
import warnings
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("zip_member_audit", ROOT / "scripts" / "audit_zip_members.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ArchiveMemberAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(self.temp.cleanup)
        self.folder = pathlib.Path(self.temp.name)

    def make_zip(self, members):
        path = self.folder / "sample.zip"
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                for name, content in members:
                    archive.writestr(name, content)
        return path

    def codes(self, data):
        return {item["rule"] for item in data["review"]}

    def test_normal_archive_and_crc(self):
        data = module.audit(self.make_zip([("source/main.tex", "hello"), ("output.pdf", b"%PDF-1.4")]), True)
        self.assertEqual(data["files"], 2)
        self.assertEqual(data["crc_ok"], True)
        self.assertNotIn("unsafe_member_path", self.codes(data))
        self.assertNotIn("duplicate_member_path", self.codes(data))

    def test_unsafe_path_is_rejected(self):
        data = module.audit(self.make_zip([("../escape.tex", "x")]), False)
        self.assertIn("unsafe_member_path", self.codes(data))

    def test_casefold_name_collision(self):
        data = module.audit(self.make_zip([("CHAPTER.TEX", "a"), ("chapter.tex", "b")]), False)
        self.assertIn("duplicate_member_path", self.codes(data))

    def test_casefold_collision_preserves_distinct_member_metadata(self):
        data = module.audit(self.make_zip([("Progress.json", "abc"), ("progress.json", "longer")]), False)
        self.assertEqual(data["files"], 2)
        self.assertEqual([m["name"] for m in data["members"]], ["Progress.json", "progress.json"])
        self.assertNotEqual(data["members"][0]["crc32"], data["members"][1]["crc32"])
        self.assertIn("duplicate_member_path", self.codes(data))

    def test_documentless_zip_is_flagged_for_review(self):
        data = module.audit(self.make_zip([("arbitrary.bin", b"x")]), False)
        self.assertIn("no_obvious_document_source", self.codes(data))

    def test_category_parsing(self):
        self.assertEqual(module.archive_category("GPT翻译汇总/01_竞赛试题/中学竞赛/KMO.zip"),
                         ("01_竞赛试题", "中学竞赛"))

if __name__ == "__main__":
    unittest.main()
