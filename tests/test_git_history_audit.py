import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import git_history_audit as audit


class RefTests(unittest.TestCase):
    def test_peel_and_difference(self):
        origin = {"refs/heads/main": "a", "refs/tags/v1": "b",
                  "refs/tags/v1^{}": "c"}
        upstream = {"refs/heads/main": "a", "refs/tags/v1": "b",
                    "refs/tags/v1^{}": "d", "refs/tags/v2": "e"}
        result = audit.compare(origin, upstream)
        self.assertEqual(result["different"], ["refs/tags/v1^{}"])
        self.assertEqual(result["missing"], ["refs/tags/v2"])
        self.assertEqual(result["matched"], ["refs/heads/main", "refs/tags/v1"])

    def test_unavailable(self):
        self.assertEqual(audit.compare(None, {}), {"status": "BLOCKED"})
        self.assertIsNone(audit.refs({"rc": 128}))

    def test_parse(self):
        self.assertEqual(audit.refs({"rc": 0, "stdout": "a\trefs/tags/v1\n"}),
                         {"refs/tags/v1": "a"})


if __name__ == "__main__":
    unittest.main()
