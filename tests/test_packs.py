from __future__ import annotations

import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

from tools.build_packs import pack_bytes
from tools.verify_evidence import ROOT, case_directories, validate_case


class CaseIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.case = Path(self.temporary.name) / "case"
        shutil.copytree(case_directories()[0], self.case)

    def change_manifest(self, mutate):
        path = self.case / "challenge.json"
        manifest = json.loads(path.read_text())
        mutate(manifest)
        path.write_text(json.dumps(manifest), encoding="utf-8")

    def test_all_published_evidence_and_downloads_match(self):
        for case in case_directories():
            with self.subTest(case=case.name):
                name, expected = pack_bytes(case)
                self.assertEqual((ROOT / "downloads" / name).read_bytes(), expected)

    def test_altered_evidence_is_rejected(self):
        manifest = validate_case(self.case)
        path = self.case / manifest["evidence"][0]["path"]
        path.write_bytes(path.read_bytes() + b"changed")
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            pack_bytes(self.case)

    def test_missing_evidence_is_rejected(self):
        manifest = validate_case(self.case)
        (self.case / manifest["evidence"][0]["path"]).unlink()
        with self.assertRaisesRegex(ValueError, "Missing evidence"):
            validate_case(self.case)

    def test_path_traversal_is_rejected(self):
        self.change_manifest(lambda m: m["evidence"][0].update(path="evidence/../../outside.txt"))
        with self.assertRaisesRegex(ValueError, "Unsafe case path"):
            pack_bytes(self.case)

    def test_unlisted_evidence_is_rejected(self):
        (self.case / "evidence" / "unexpected.txt").write_text("Unlisted")
        with self.assertRaisesRegex(ValueError, "directory and manifest disagree"):
            pack_bytes(self.case)

    def test_unrelated_private_files_are_not_packaged(self):
        (self.case / "grading_reference.json").write_text('{"private":true}')
        (self.case / "author_notes.txt").write_text("Private notes")
        _, data = pack_bytes(self.case)
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            self.assertIsNone(archive.testzip())
            self.assertFalse(any("grading_reference" in n or "author_notes" in n for n in archive.namelist()))

    def test_hash_manifests_cannot_disagree(self):
        (self.case / "SHA256SUMS.txt").write_text("")
        with self.assertRaisesRegex(ValueError, "manifests|SHA256SUMS"):
            validate_case(self.case)

    def test_pack_is_independent_of_source_file_timestamps(self):
        import os
        _, before = pack_bytes(self.case)
        for path in self.case.rglob("*"):
            if path.is_file():
                os.utime(path, (1700000000, 1700000000))
        _, after = pack_bytes(self.case)
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
