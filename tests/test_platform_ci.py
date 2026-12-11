"""경량 검사기가 잘못된 경로, 상태, 의존성을 거부하는지 확인한다."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("platform_ci", Path(__file__).resolve().parents[1] / "tools/platform_ci.py")
CI = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CI)


class PolicyTests(unittest.TestCase):
    def check(self, extra="", paths=()):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            names = list(CI.ENTRY) + [CI.DOCS + "workflow/" + x for x in
                     ("CURRENT.md", "GIT-WORKFLOW.md", "TASK-BRANCH-PR-MAP.md")]
            names += ["plan.md", *paths]
            for name in names:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("", encoding="utf-8")
            (root / "task.md").write_text(
                "| [x] | P0.1 | 기반 | DONE | NONE | [plan](plan.md) | docs/p0.1-base | NONE |\n"
                + extra, encoding="utf-8")
            return CI.validate(root, names)

    def test_valid(self):
        self.assertEqual(self.check(), [])

    def test_case_collision(self):
        self.assertTrue(any("충돌" in x for x in self.check(paths=("X.md", "x.md"))))

    def test_wrong_state(self):
        self.assertTrue(any("상태" in x for x in self.check(
            "| [x] | P0.2 | 작업 | TODO | P0.1 | [plan](plan.md) | docs/p0.2-task | NONE |")))

    def test_missing_plan(self):
        self.assertTrue(any("누락" in x for x in self.check(
            "| [ ] | P0.2 | 작업 | TODO | P0.1 | [plan](absent.md) | docs/p0.2-task | NONE |")))

    def test_cycle(self):
        self.assertTrue(any("순환" in x for x in self.check(
            "| [ ] | P0.2 | 작업 | TODO | P0.3 | [plan](plan.md) | docs/p0.2-task | NONE |\n"
            "| [ ] | P0.3 | 작업 | TODO | P0.2 | [plan](plan.md) | docs/p0.3-task | NONE |")))

    def test_duplicate_branch(self):
        self.assertTrue(any("중복" in x for x in self.check(
            "| [ ] | P0.2 | 작업 | TODO | P0.1 | [plan](plan.md) | docs/p0.1-base | NONE |")))


if __name__ == "__main__":
    unittest.main()
