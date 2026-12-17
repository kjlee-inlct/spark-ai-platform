#!/usr/bin/env python3
"""Offline regression: generated Git objects only, no external source fetch."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE if (HERE / "upstream_archive.py").exists() else HERE.parent / "tools"))
from upstream_archive import capture, destination, digest, refs


class ArchiveTest(unittest.TestCase):
    def setUp(self):
        self.old_umask = os.umask(0o077)
        self.tmp = tempfile.TemporaryDirectory()
        self.p = Path(self.tmp.name)
        self.src = self.p / "origin"
        self.src.mkdir()
        self.root = self.p / "archives"
        self.root.mkdir()
        self.bundles = self.p / "bundles"
        self.bundles.mkdir()
        self.g("init", "-b", "main")
        self.g("config", "user.name", "Fixture")
        self.g("config", "user.email", "fixture@example.invalid")
        (self.src / "x.txt").write_text("one")
        self.g("add", "x.txt")
        self.g("commit", "-m", "one")
        self.a = self.g("rev-parse", "HEAD")
        self.g("tag", "-a", "v1", "-m", "v1")
        self.g("branch", "extra")

    def tearDown(self):
        self.tmp.cleanup()
        os.umask(self.old_umask)

    def g(self, *args):
        return subprocess.check_output(["git", "-C", str(self.src), *args],
                                       text=True, stderr=subprocess.DEVNULL).strip()

    def take(self, *pins, restore=False):
        return capture("r01", str(self.src), pins, self.root, self.bundles,
                       restore=restore, local=True)

    def test_first_capture_verify_only(self):
        a = self.take(self.a)
        self.assertEqual(a["status"], "ARCHIVE_VERIFIED", a)
        self.assertEqual(a["restore"], "NOT_RUN")
        self.assertEqual(a["fsck"], "PASS")
        self.assertEqual(a["bundle_verify"], "PASS")
        self.assertEqual(digest(Path(a["bundle"])), a["bundle_sha256"])
        self.assertEqual(a["pin_results"][self.a]["tree_entries"], 1)

    def test_update_preserves_previous_objects_and_bundle(self):
        a = self.take(self.a, restore=True)
        self.assertEqual(a["status"], "RESTORE_VERIFIED", a)
        old_bundle = Path(a["bundle"])
        old_tag = self.g("rev-parse", "v1")
        (self.src / "x.txt").write_text("two")
        self.g("commit", "-am", "two")
        b = self.g("rev-parse", "HEAD")
        self.g("branch", "-D", "extra")
        self.g("tag", "-d", "v1")
        result = self.take(self.a, restore=True)
        self.assertEqual(result["status"], "RESTORE_VERIFIED", result)
        retained = refs(self.root / "r01" / "mirror.git")
        for sha in (self.a, b, old_tag):
            self.assertEqual(retained[f"refs/archive/r01/{sha}"], sha)
        self.assertEqual(digest(old_bundle), a["bundle_sha256"])
        self.assertNotEqual(result["bundle"], a["bundle"])

    def test_missing_pin_is_partial(self):
        result = self.take("0" * 39 + "1")
        self.assertEqual(result["status"], "PARTIAL", result)
        self.assertEqual(result["pin_results"]["0" * 39 + "1"]["status"], "BLOCKED")
        self.assertEqual(result["bundle_verify"], "PASS")

    def test_archive_path_inside_worktree_refused(self):
        with self.assertRaises(RuntimeError):
            destination(self.src / "archive")

    def test_immutable_ref_mismatch_blocks_capture(self):
        first = self.take(self.a)
        self.assertEqual(first["status"], "ARCHIVE_VERIFIED", first)
        repo = self.root / "r01" / "mirror.git"
        (self.src / "x.txt").write_text("two")
        self.g("commit", "-am", "two")
        b = self.g("rev-parse", "HEAD")
        second = self.take(self.a)
        self.assertEqual(second["status"], "ARCHIVE_VERIFIED", second)
        subprocess.check_call(["git", "-C", str(repo), "update-ref", f"refs/archive/r01/{self.a}", b])
        result = self.take(self.a)
        self.assertEqual(result["status"], "BLOCKED", result)
        self.assertIn("Archive namespace/identity mismatch", result["reason"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
