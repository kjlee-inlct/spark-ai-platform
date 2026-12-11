"""인벤토리 검증기의 독립 fixture 및 부정 시험."""
import copy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import source_inventory as inv


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.entry = ("a" * 40, "100644", "blob", 5)
        self.entries = {"dir/a": self.entry}
        self.doc = {
            "schema_version": 1, "truncated": False, "tree_sha": "b" * 40,
            "counts": {"entries": 2, "trees": 1, "files": 1},
            "baseline_summary": {"UNCHANGED": 1}, "removed_paths": [],
            "files": [{"path": "dir/a", "blob_sha": self.entry[0],
                       "mode": self.entry[1], "type": self.entry[2], "size": 5,
                       "baseline_status": "UNCHANGED", "category": "test",
                       "disposition": "REVIEW", "inspection_level": "PATH_ONLY",
                       "rationale": "fixture"}],
        }

    def check(self, doc):
        return inv.validate(doc, "b" * 40, 1, self.entries, self.entries)

    def test_valid(self):
        self.assertEqual(self.check(self.doc), [])

    def test_corrupt_rows(self):
        for key, value in (("blob_sha", "0" * 40), ("mode", "100755"),
                           ("type", "commit"), ("size", 6), ("path", "extra"),
                           ("baseline_status", "ADDED"), ("rationale", "")):
            with self.subTest(key=key):
                doc = copy.deepcopy(self.doc)
                doc["files"][0][key] = value
                self.assertTrue(self.check(doc))

    def test_missing_duplicate(self):
        for rows in ([], self.doc["files"] * 2):
            with self.subTest(rows=len(rows)):
                doc = copy.deepcopy(self.doc)
                doc["files"] = rows
                self.assertTrue(self.check(doc))

    def test_corrupt_metadata(self):
        for key, value in (("tree_sha", "0" * 40), ("truncated", True),
                           ("schema_version", 2), ("counts", {}),
                           ("baseline_summary", {}), ("removed_paths", ["x"])):
            with self.subTest(key=key):
                doc = copy.deepcopy(self.doc)
                doc[key] = value
                self.assertTrue(self.check(doc))

    def test_real_git_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=root).decode().strip()
            git("init", "-q")
            git("config", "user.name", "fixture")
            git("config", "user.email", "fixture@example.invalid")
            (root / "dir").mkdir()
            (root / "dir" / "a").write_bytes(b"hello")
            git("add", ".")
            git("commit", "-qm", "fixture")
            sha = git("rev-parse", "HEAD")
            tree_sha, dirs, entries = inv.tree(root, sha)
            doc = copy.deepcopy(self.doc)
            doc.update(input_commit=sha, baseline_commit=sha, tree_sha=tree_sha)
            doc["files"][0]["blob_sha"] = entries["dir/a"][0]
            self.assertEqual(inv.verify(root, doc), [])
            (root / "dir" / "a").write_bytes(b"changed")
            git("add", ".")
            git("commit", "-qm", "later")
            self.assertEqual(inv.verify(root, doc), [])
            with self.assertRaises(ValueError):
                inv.tree(root, "HEAD")


if __name__ == "__main__":
    unittest.main()
