"""Static, source-only P2.3 transfer reconciliation; never execute manifest argv.

The independent expected keys below reflect the 13 original specification rows.
Representative examples are not resolved P9 fixtures or execution selectors.
"""
import ast
import copy
import json
import re
import subprocess
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "2113b46e9c226565e14e9334daad1e6bc61caf83"
TREE = "39a507de5bc3d577b96e2acc7a224f9f1ee5de7a"
PREFIX = "tests/manifest/p9/p2.3-ps-rl-transfer"
INDEX = PREFIX + ".json"
PLAN = "docs/spark-ai-platform/plans/P2-resources/P2.3-ple-storage/implement_plan.md"
INVENTORY = "docs/spark-ai-platform/plans/P9-validation/TRANSFER-GROUPS-P1-P4.md"
# The D/B split preserves the distinction between existing source and unavailable
# actual feature/authority. None of these keys is a P9 executed test case.
EXPECTED = {
    "PS-01": ("legacy-ats-hmm-none legacy-multiple-device",
              "exact-device-backend unknown-and-rc0-bypass stale-partial-identity non-ats-backend"),
    "PS-02": ("in-place-or-copy logical-allocated-observation partial-alias-allocation",
              "sparse-rewrite-upper resident-bound no-double-ple pinned-host-uma"),
    "PS-03": ("selected-index-mapping same-size-wrong-hash wrong-replacement-pin truncated-copy",
              "manifest-exact-chain corrupt-or-wrong-artifact"),
    "PS-04": ("relative-path-traversal shared-store-mapping hardlink-writer-alias replaced-name-recheck missing-target",
              "approved-external-mount concurrent-reader-writer-toctou"),
    "PS-05": ("same-device-minimum separate-disk-and-links byte-floor device-inode-identity overflow-invalid-byte",
              "mount-namespace-identity inode-quota-budget"),
    "PS-06": ("partial-current-not-stale h3-unrelated-and-alias download-revision-subset image-legacy-peak",
              "compressed-unpacked-layer copy-staging-rewrite-rollback no-unsupported-credit"),
    "PS-07": ("named-ref-strict shared-store-owner distinct-file-identity partial-scan-unknown stale-partial-versus-download",
              "exact-content-reader-lock physical-extent-reclaim"),
    "PS-08": ("prepare-mount-guard",
              "read-only-full-assessment memory-disk-conjunction cancel-deadline-scope complete-reader-evidence"),
    "RL-01": ("", "stale-revision-cas owner-generation-plan-boot duplicate-key-replay all-domains-atomic-intent concurrent-admission"),
    "RL-02": ("", "pending-active pending-active-to-releasing blocked-held-timeout-crash-expiry reconcile-restart released-replay"),
    "RL-03": ("", "stable-distinct-window duplicate-reordered-stale exact-owned-absence pressure-residual-threshold boot-identity-revision cancel-timeout-revalidate"),
    "RL-04": ("", "memory-storage-independent persistent-artifact-transfer foreign-reader-lock actual-available-after-cleanup exact-receipt-idempotency"),
    "RL-05": ("", "minimum-port-conjunction preflight-before-drain post-release-reestimate no-authority-bypass"),
}
EXPECTED_EXTRA = {
    "PS-01": {"P9.3"}, "PS-02": {"P9.3", "P9.4", "P9.5"},
    "PS-03": {"P9.3", "P9.5"}, "PS-04": {"P9.5"},
    "PS-05": {"P9.5"}, "PS-06": {"P9.5"}, "PS-07": {"P9.5"},
    "PS-08": {"P9.3"}, "RL-01": set(), "RL-02": {"P9.5"},
    "RL-03": {"P9.3", "P9.4"}, "RL-04": {"P9.5"}, "RL-05": set(),
}


def reject_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate JSON key: {key}")
        out[key] = value
    return out


def reject_constant(value):
    raise ValueError(f"non-JSON number: {value}")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"),
                      object_pairs_hook=reject_duplicates,
                      parse_constant=reject_constant)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, timeout=15)


def validate_inventory(index, shards):
    """Check the exact provisional inventory and non-executable state."""
    def require(ok, msg):
        if not ok:
            raise ValueError(msg)

    require(index["schema_version"] == 1 and index["record_kind"] == "P2.3_PS_RL_TRANSFER_INVENTORY_INDEX", "schema")
    require(index["source_commit"] == BASE and index["source_tree"] == TREE, "source identity")
    require(index["state"] == "PROVISIONAL_TRANSFER_CHECK4_AUTHORITY_BLOCKED_CHECK5_FINAL_ACCEPTANCE_PENDING", "acceptance state")
    require(index["original_group_count"] == 13, "group count")
    require(index["inventory_receipt"]["p9_result"] == "NOT_RUN", "receipt result")
    expected_paths = {f"{PREFIX}-{gid.lower()}.json" for gid in EXPECTED}
    require(set(shards) == expected_paths, "shard paths")
    rows = index["shards"]
    require(len(rows) == 13 and {r["path"] for r in rows} == expected_paths, "index shard identity")
    counts, dispositions, conditional = Counter(), Counter(), Counter()
    all_groups = set()
    all_keys = set()
    for entry in rows:
        shard = shards[entry["path"]]
        require(shard["source_commit"] == BASE and shard["source_tree"] == TREE, "shard source")
        require(shard["schema_version"] == 1 and shard["record_kind"] == "P2.3_PS_RL_TRANSFER_SHARD", "shard schema")
        require(shard["index_ref"] == INDEX and len(shard["groups"]) == 1, "shard ownership")
        group = shard["groups"][0]
        gid = group["original_group_id"]
        require(gid in EXPECTED and gid not in all_groups and group["owner_task"] == "P2.3", "owner-qualified group")
        all_groups.add(gid)
        require(entry["path"] == f"{PREFIX}-{gid.lower()}.json" and entry["group_ids"] == [gid], "index group identity")
        deferred, blocked = EXPECTED[gid]
        expected = {f"{gid.lower()}-{s}": "TEST_DEFERRED" for s in deferred.split()}
        expected.update({f"{gid.lower()}-{s}": "BLOCKED" for s in blocked.split()})
        variants = group["variants"]
        require(len(variants) == len(expected) == entry["variant_count"], "variant count")
        group_examples = {r["test_path"] for r in group["minimum_evidence_refs"]}
        for v in variants:
            key = v["variant_id"]
            require(key in expected and key not in all_keys, "missing, extra or duplicate variant")
            all_keys.add(key)
            require(v["disposition"] == expected[key] and v["p9_result"] == "NOT_RUN", "disposition/result")
            require(v["command_argv"] is None and v["required_fixtures"] == [], "unresolved argv/fixture")
            require(len(v["routes"]) == 1 and v["routes"][0] in ("P9.1", "P9.2"), "primary route")
            require(v["due_stage"] == v["routes"][0], "due stage")
            extra = v["conditional_routes"]
            require(len(extra) == len(set(extra)) and set(extra) <= EXPECTED_EXTRA[gid], "conditional route")
            require(v["timeout_seconds"] == 120 and v["working_dir"] == "." and
                    v["environment_allowlist"] == {"PYTHONDONTWRITEBYTECODE": "1"}, "isolation plan")
            require(v["approval_scope"].startswith("SOURCE_ONLY") and
                    all(v[x] for x in ("expected_assertion", "expected_outcome", "reason", "prerequisites",
                                       "isolation", "prior_result_receipt_refs")), "required fields/approval")
            if v["disposition"] == "BLOCKED":
                require(v["selector_state"] == "BLOCKED_NO_SELECTOR" and
                        v["source_scope"] == "BLOCKED_NEW_FEATURE_OR_PROOF" and
                        v["representative_example_refs"] == [] and
                        v["representative_method_refs"] == [], "blocked selector")
            else:
                require(v["selector_state"] == "P9_TO_RESOLVE" and
                        v["source_scope"] == "ORIGINAL_PATCH_OR_READ_ONLY" and
                        bool(v["representative_example_refs"]) and
                        set(v["representative_example_refs"]) <= group_examples and
                        bool(v["representative_method_refs"]), "example provenance")
            counts.update(v["routes"]); dispositions.update([v["disposition"]]); conditional.update(extra)
    require(all_groups == set(EXPECTED), "group coverage")
    require(len(all_keys) == index["transfer_variant_records"] == 77, "total variants")
    require(counts == {"P9.1": 43, "P9.2": 34} and
            index["counts"] == {"p91": 43, "p92": 34}, "route counts")
    require(dispositions == {"TEST_DEFERRED": 29, "BLOCKED": 48} and
            index["scope_counts"] == {"original_patch_or_read_only": 29, "blocked_new_feature_or_proof": 48}, "scope counts")
    require(conditional == {"P9.3": 26, "P9.4": 8, "P9.5": 41} and
            dict(conditional) == index["conditional_route_reference_counts"], "conditional counts")


class P23TransferManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = read_json(ROOT / INDEX)
        cls.shards = {str(p.relative_to(ROOT)): read_json(p)
                      for p in (ROOT / "tests/manifest/p9").glob("p2.3-ps-rl-transfer-*.json")}

    def test_inventory_exact_keys_counts_and_states(self):
        validate_inventory(self.index, self.shards)

    def test_original_rows_and_source_pins(self):
        self.assertEqual(git("rev-parse", BASE + "^{tree}").decode().strip(), TREE)
        self.assertEqual(git("merge-base", "--is-ancestor", BASE, "HEAD"), b"")
        plan = git("show", f"{BASE}:{PLAN}").decode().splitlines()
        inventory = git("show", f"{BASE}:{INVENTORY}").decode().splitlines()
        row = next(line for line in inventory if line.startswith("| P2.3 |"))
        self.assertEqual(set(re.findall(r"(?:PS|RL)-\d{2}", row)), set(EXPECTED))
        self.assertIn("P9.1/2", row)
        pins = self.index["source_assets_and_golden_digests"]["git_blob_sha"]
        # Historical pins must resolve; do not freeze future legitimate product changes.
        self.assertEqual(len(pins), 56)
        for path, expected in pins.items():
            with self.subTest(path=path):
                self.assertEqual(git("rev-parse", f"{BASE}:{path}").decode().strip(), expected)
        for shard in self.shards.values():
            group = shard["groups"][0]
            ref = group["spec_refs"][0]
            self.assertEqual(ref["path"], PLAN)
            line = plan[ref["line"] - 1]
            self.assertTrue(line.startswith(f"| {group['original_group_id']} |"))
            self.assertEqual(line, group["original_spec_row"])
            for ref in group["spec_refs"]:
                self.assertEqual(ref["commit"], BASE)
                self.assertEqual(ref["blob"], pins[ref["path"]])
            for ref in group["implementation_source_refs"]:
                self.assertEqual(ref["git_blob_sha"], pins[ref["path"]])
            for ref in group["minimum_evidence_refs"]:
                self.assertEqual(ref["git_blob_sha"], pins[ref["test_path"]])
                self.assertEqual(ref["scope"], "REPRESENTATIVE_METHOD_NOT_FULL_VARIANT")
            for path in group["source_acceptance_refs"]:
                self.assertIn(path, pins)
            for v in group["variants"]:
                for path in v["prior_result_receipt_refs"] + v["representative_example_refs"]:
                    self.assertIn(path, pins)

    def test_representative_methods_resolve_without_executing(self):
        refs = set()
        for shard in self.shards.values():
            for v in shard["groups"][0]["variants"]:
                for ref in v["representative_method_refs"]:
                    path = ref["test_path"]
                    self.assertIn(path, v["representative_example_refs"])
                    self.assertEqual(ref["scope"], "REPRESENTATIVE_ONLY_NOT_P9_SELECTOR")
                    cls, method = ref["test_id"].split(".")
                    source = ast.parse(git("show", f"{BASE}:{path}").decode())
                    matching = [n for n in source.body if isinstance(n, ast.ClassDef) and n.name == cls]
                    self.assertEqual(len(matching), 1)
                    self.assertEqual(len([n for n in matching[0].body if isinstance(n, ast.FunctionDef)
                                          and n.name == method]), 1)
                    refs.add((path, cls, method))
        self.assertEqual(len(refs), 67)
        # Local receipt is a historical, allowlisted representative selection only.
        run = self.index["local_representative_recheck"]
        expected_argv = {
            f"{path.removeprefix('tests/').removesuffix('.py').replace('/', '.')}.{cls}.{method}"
            for path, cls, method in refs
        }
        self.assertEqual(run["argv"][:4], ["python3", "-m", "unittest", "-v"])
        self.assertEqual(len(run["argv"][4:]), 67)
        self.assertEqual(set(run["argv"][4:]), expected_argv)
        self.assertEqual(run["input_source_commit"], BASE)
        self.assertEqual(run["input_source_tree"], TREE)
        self.assertEqual((run["collected"], run["passed"], run["failures"], run["errors"],
                          run["skips"], run["return_code"]), (67, 67, 0, 0, 0, 0))
        self.assertEqual(run["p9_result"], "NOT_RUN")

    def test_history_preserved(self):
        h = self.index["historical_execution"]
        self.assertEqual(h["input_head"], BASE)
        self.assertEqual(h["input_tree"], TREE)
        self.assertEqual(h["input_ci_run_id"], 52030846912)
        self.assertEqual(h["representative_source_ci_run_id"], 52030412223)
        self.assertEqual(git("rev-parse", h["representative_source_head"] + "^{tree}").decode().strip(),
                         h["representative_source_tree"])
        self.assertEqual(h["p9_result"], "NOT_RUN")
        self.assertEqual(h["scope"], "REPRESENTATIVE_METHOD_ONLY")
        self.assertIn("D-P23-08", h["historical_disposition"])
        self.assertIn("D-P23-10", h["historical_disposition"])
        pins = self.index["source_assets_and_golden_digests"]["git_blob_sha"]
        for ref in h["history_refs"]:
            self.assertIn(ref, pins)

    def test_cross_phase_risk_and_dependency_trace(self):
        x = self.index["cross_phase_trace"]
        expected = {"SA02-F02": ["RL-01", "RL-02", "RL-05"]}
        for key in ("SA01-F13", "SA01-F23", "SA01-F24", "SA02-F06", "SA02-F07", "SA02-F10"):
            expected[key] = ["PS-04", "PS-06", "PS-07", "PS-08", "RL-02", "RL-04", "RL-05"]
        self.assertEqual(x["risk_to_group"], expected)
        self.assertEqual(x["state"], "CROSS_PHASE_DEPENDENCY_BLOCKED_NO_AUTHORITY")
        self.assertEqual(x["authority_owner"], ["P3.1", "P3.2", "P5", "P8"])
        refs = x["risk_sources"] + x["dependency_sources"]
        self.assertEqual(len({r["path"] for r in refs}), 5)
        for ref in refs:
            self.assertEqual(ref["commit"], BASE)
            self.assertEqual(git("rev-parse", f"{BASE}:{ref['path']}").decode().strip(), ref["blob"])
        parent = git("show", f"{BASE}:{x['risk_sources'][0]['path']}").decode()
        self.assertIn("SA02-F02 | RL-01/02/05", parent)
        self.assertIn("SA01-F13/F23/F24, SA02-F06/F07/F10 | PS-04/06/07/08, RL-02/04/05", parent)
        p24 = git("show", f"{BASE}:{x['dependency_sources'][0]['path']}").decode()
        self.assertIn("선행 P2.3 SOURCE_VERIFIED/이관/실제 통합 CI", p24)
        p3 = git("show", f"{BASE}:{x['dependency_sources'][1]['path']}").decode()
        self.assertIn("선행 P2 전체 SOURCE_VERIFIED/이관/실제 통합 CI 및 P3 READY", p3)
        for shard in self.shards.values():
            group = shard["groups"][0]
            refs = {key for key, ids in expected.items() if group["original_group_id"] in ids}
            self.assertEqual(set(group.get("cross_phase_risk_refs", [])), refs)
            self.assertTrue(refs <= set(group["risk_refs"]))

    def test_scope_disposition_preserves_blockers_and_dispatch(self):
        x = self.index["source_scope_disposition"]
        self.assertEqual(x["decision"], "APPROVED_SOURCE_ONLY_LEGACY_PATCH_ACCEPTANCE_SEQUENCE")
        self.assertEqual(x["decision_input"], "f0ddd2e13380cb5648121a39ec895784c7c15b09")
        self.assertEqual(x["p22_hold"], "D1-D5_HOLD_UNCHANGED")
        self.assertIs(x["new_authority_enabled"], False)
        self.assertEqual(x["p9_result"], "NOT_RUN")
        expected_owners = {
            "PS-01": "P3.3", "PS-02": "P3.3", "PS-03": "P5.1",
            "PS-04": "P5.1", "PS-05": "P8.1", "PS-06": "P8.1",
            "PS-07": "P5.1", "PS-08": "P3.3", "RL-01": "P3.1",
            "RL-02": "P3.1", "RL-03": "P3.2", "RL-04": "P3.1",
            "RL-05": "P3.2",
        }
        self.assertEqual(set(x["groups"]), set(EXPECTED))
        self.assertEqual(set(x["ra_scope"]), {f"RA-{i:02}" for i in range(1, 9)})
        count = 0
        for group, record in x["groups"].items():
            expected = {group.lower() + "-" + v for v in EXPECTED[group][1].split()}
            self.assertEqual(set(record["blocked_variant_ids"]), expected)
            self.assertEqual(len(record["blocked_variant_ids"]), len(expected))
            self.assertEqual(record["implementation_review_owner"], expected_owners[group])
            self.assertEqual(record["original_owner"], "P2.3")
            self.assertEqual(record["state"], "BLOCKED")
            self.assertEqual(record["p9_result"], "NOT_RUN")
            self.assertTrue(record["resolution_gate"])
            self.assertTrue(record["cooperating_tasks"])
            count += len(expected)
        self.assertEqual(count, 48)
        for key, record in x["ra_scope"].items():
            self.assertEqual(record["execution_result"], "NOT_RUN")
            self.assertTrue(record["required_existing_source_review"])
            self.assertTrue(record["unimplemented_or_unauthorized_scope"])
            self.assertEqual(bool(record["followup_review_tasks"]), key != "RA-08")
        self.assertTrue((ROOT / x["decision_ref"]).is_file())

    def test_duplicate_json_rejected(self):
        with self.assertRaises(ValueError):
            json.loads('{"owner_task":"P2.3","owner_task":"P2.2"}', object_pairs_hook=reject_duplicates)
        with self.assertRaises(ValueError):
            json.loads('{"value":NaN}', parse_constant=reject_constant)

    def test_no_missing_duplicate_or_wrong_owner(self):
        p = PREFIX + "-ps-01.json"
        for mode in ("missing", "duplicate", "owner", "altered-source"):
            with self.subTest(mode=mode):
                shards = copy.deepcopy(self.shards)
                g = shards[p]["groups"][0]
                if mode == "missing":
                    g["variants"].pop()
                elif mode == "duplicate":
                    g["variants"][1] = copy.deepcopy(g["variants"][0])
                elif mode == "owner":
                    g["owner_task"] = "P2.2"
                else:
                    shards[p]["source_commit"] = "0" * 40
                with self.assertRaises(ValueError):
                    validate_inventory(self.index, shards)

    def test_no_result_or_selector_promotion_and_no_fake_routes(self):
        p = PREFIX + "-rl-01.json"
        for patch in ({"p9_result": "PASS"}, {"disposition": "TEST_DEFERRED"},
                      {"command_argv": ["bash", "install.sh"]}, {"required_fixtures": ["unverified"]},
                      {"selector_state": "P9_TO_RESOLVE"}, {"representative_example_refs": ["tests/test_engine_preflight.py"]},
                      {"routes": ["P9.3"]}, {"conditional_routes": ["P9.5"]},
                      {"conditional_routes": ["P9.5", "P9.5"]}):
            with self.subTest(patch=patch):
                shards = copy.deepcopy(self.shards)
                shards[p]["groups"][0]["variants"][0].update(patch)
                with self.assertRaises(ValueError):
                    validate_inventory(self.index, shards)


if __name__ == "__main__":
    unittest.main(verbosity=2)
