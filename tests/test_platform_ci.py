"""경량 검사기가 잘못된 경로, 상태, 의존성을 거부하는지 확인한다."""
import importlib.util
import hashlib
import json
import subprocess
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


class SourceReviewHoldTests(unittest.TestCase):
    def test_exact_pin_and_independent_observation_change(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = "core/resources/memory_estimate.py"
            independent = "core/resources/collection.py"
            raw = b"existing source\n"
            (root / path).parent.mkdir(parents=True)
            (root / path).write_bytes(raw)
            (root / independent).write_text("independent fix\n")
            blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
            self.assertEqual(CI.validate_source_review_hold(
                root, (path, independent), {path: blob}, {path, independent}), [])

    def test_modified_removed_and_new_resource_module_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = "core/resources/memory_estimate.py"
            missing = "core/compatibility/legacy_profiles.py"
            new = "core/resources/new_policy.py"
            (root / path).parent.mkdir(parents=True)
            (root / path).write_text("unreviewed expansion\n")
            errors = CI.validate_source_review_hold(
                root, (path, new), {path: "0" * 40, missing: "0" * 40}, {path})
            self.assertEqual(len(errors), 3)
            self.assertTrue(any("보호 경로 변경" in e and path in e for e in errors))
            self.assertTrue(any("보호 경로 누락" in e and missing in e for e in errors))
            self.assertTrue(any("신규 자원 경로" in e and new in e for e in errors))

    def test_tracked_path_read_failure_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            errors = CI.validate_source_review_hold(
                Path(directory), ("held.py",), {"held.py": "0" * 40}, set())
            self.assertEqual(len(errors), 1)
            self.assertIn("읽기 실패", errors[0])


    def test_p23_repin_only_exact_historical_caller_and_provenance(self):
        # Full Git history in platform-ci (fetch-depth: 0). Preserve the old
        # oracle and check the new one against actual commit objects, not against
        # a hash computed from a possibly changed current source.
        root = CI.ROOT
        old_head = "2bc0e5538c296320567a527349b5167bd279b055"
        new_source = "6a843c528cd93aa5dc261ffca4128df680c18014"
        switch_source = "cfb9b25f147e23eef226b1d3710fadb4c71a6a18"
        prior_receipt = "fcec43f08d143c2eea0cfaf2255c654e27c40fa2"
        source_3e = "c28e38eb0a298d7a69d1ccee364359d3e4616b4b"
        receipt_3e = "565562e3f4fc2ded01d053179b36895aa84e0fa5"
        source_3f = "33a3d5cb3a8fba81cad7d49d21b53616a5a3359e"
        source_p31 = "f9db95dfb6c1ddd0679434a41b281c4d2dd35c61"
        parent_p31 = "ef2e342d0f628268366c813b3b8dc50d0a794aae"
        profile = "tests/fixtures/p1/legacy/profile-pins.json"
        registry = "tests/fixtures/p1/legacy/lane-inventory.json"
        installer = "lanes/install-flash-local.sh"

        def raw(ref, path):
            return subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=root)

        def blob(data):
            return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

        prior = json.loads(raw(old_head, profile))
        expected = json.loads(raw(old_head, profile))
        self.assertEqual(len(expected), 7)
        for item in expected:
            item["source_sha"] = new_source
            if item["path"] == installer:
                self.assertEqual(item["blob"], "be99cb7a26c2a3953b51efa677df41952a338731")
                item["blob"] = "720644174dbe13d8ce1a410b95c97c4c7559baa1"
            self.assertEqual(blob(raw(new_source, item["path"])), item["blob"])
        historic = json.loads(raw(prior_receipt, profile))
        self.assertEqual(historic, expected)
        self.assertEqual(sum(a["blob"] != b["blob"] for a, b in zip(prior, historic)), 1)
        self.assertEqual(blob(raw(prior_receipt, profile)), "cbdf63d452cee4e492926f5c530318993cc16634")
        for item in expected:
            item["source_sha"] = source_3e
            if item["path"] == "install.sh":
                self.assertEqual(item["blob"], "392533e641cc49e04a7970b43ee2d03f89946a2a")
                item["blob"] = "234e73b6bbe3b0d99e781bb411ea6441d04b272d"
            self.assertEqual(blob(raw(source_3e, item["path"])), item["blob"])
        root_receipt = json.loads(raw(receipt_3e, profile))
        self.assertEqual(root_receipt, expected)
        self.assertEqual(sum(a["blob"] != b["blob"] for a, b in zip(historic, root_receipt)), 1)
        self.assertEqual(blob(raw(receipt_3e, profile)), "52970ab4ab79d2528cfc7a2b60286ee21c5242f7")
        self.assertEqual(raw(parent_p31, profile), raw(receipt_3e, profile))
        for item in expected:
            item["source_sha"] = source_p31
            if item["path"] == "install.sh":
                self.assertEqual(item["blob"], "234e73b6bbe3b0d99e781bb411ea6441d04b272d")
                item["blob"] = "3b3c53edef940d256a9613796e747212547948e6"
            self.assertEqual(blob(raw(source_p31, item["path"])), item["blob"])
            self.assertEqual(blob((root / item["path"]).read_bytes()), item["blob"])
        current = json.loads((root / profile).read_bytes())
        self.assertEqual(current, expected)
        self.assertEqual(sum(a["blob"] != b["blob"] for a, b in zip(root_receipt, current)), 1)
        self.assertEqual(CI.P22_HELD_BLOBS[profile], blob((root / profile).read_bytes()))
        inventory = json.loads(raw(old_head, registry))
        inventory["source_sha"] = new_source
        self.assertEqual(json.loads(raw(prior_receipt, registry)), inventory)
        self.assertEqual(blob(raw(new_source, "lanes/lane_registry.py")), inventory["source_blob"])
        inventory["source_sha"] = source_3e
        self.assertEqual(json.loads(raw(receipt_3e, registry)), inventory)
        self.assertEqual(raw(parent_p31, registry), raw(receipt_3e, registry))
        self.assertEqual(blob(raw(source_3e, "lanes/lane_registry.py")), inventory["source_blob"])
        inventory["source_sha"] = source_p31
        self.assertEqual(json.loads((root / registry).read_bytes()), inventory)
        self.assertEqual(blob(raw(source_p31, "lanes/lane_registry.py")), inventory["source_blob"])
        self.assertEqual(blob(raw(switch_source, "switch-model.sh")), "de8614875cf897ff9fa8b84fd5981b9406627025")
        self.assertEqual(blob(raw(prior_receipt, "switch-model.sh")), "de8614875cf897ff9fa8b84fd5981b9406627025")
        self.assertEqual(blob(raw(source_3e, "switch-model.sh")), "f78c767304644fabab1f904c009139cdcf626c7d")
        previous = raw(receipt_3e, "switch-model.sh")
        self.assertEqual(blob(previous), "f78c767304644fabab1f904c009139cdcf626c7d")
        self.assertEqual(subprocess.check_output(
            ["git", "rev-parse", source_3f + "^"], cwd=root
        ).decode().strip(), receipt_3e)
        self.assertEqual(subprocess.check_output(
            ["git", "diff-tree", "--no-commit-id", "--name-only", "-r", source_3f], cwd=root
        ).decode().splitlines(), ["switch-model.sh"])
        self.assertEqual(blob(raw(source_3f, "switch-model.sh")), "5da3bb1bb55d400d83d7b14c7b95976b140c2bea")
        self.assertEqual(blob((root / "switch-model.sh").read_bytes()), "5da3bb1bb55d400d83d7b14c7b95976b140c2bea")
        for path in (profile, registry, *CI.P22_HELD_BLOBS):
            self.assertEqual(raw(source_3f, path), raw(receipt_3e, path))
            self.assertEqual(raw(source_p31, path), raw(source_3f, path))
            if path not in (profile, registry):
                self.assertEqual((root / path).read_bytes(), raw(source_3f, path))
        self.assertEqual(subprocess.check_output(
            ["git", "rev-parse", source_p31 + "^"], cwd=root
        ).decode().strip(), parent_p31)
        self.assertEqual(subprocess.check_output(
            ["git", "diff-tree", "--no-commit-id", "--name-only", "-r", source_p31], cwd=root
        ).decode().splitlines(), ["install.sh"])
        self.assertEqual(subprocess.check_output(
            ["git", "diff-tree", "--no-commit-id", "--name-only", "-r", source_3e], cwd=root
        ).decode().splitlines(), ["install.sh", "switch-model.sh"])
        # The three independent synthetic source pins remain the original bytes.
        self.assertEqual({p: v for p, v in CI.P22_HELD_BLOBS.items() if p != profile}, {
            "core/compatibility/legacy_profiles.py": "c584f1058d23a383c7b4bff3a4e8a9e7e6ca5251",
            "core/resources/memory_estimate.py": "3059c9ad2c9148fca0e801b4886b760367b628ac",
            "core/resources/memory_types.py": "5f417b497580dd6dd1db92a1efa123048f3529f4",
        })


if __name__ == "__main__":
    unittest.main()
