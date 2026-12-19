"""Static P1 transfer reconciliation; not a P9 runner or variant PASS."""
import ast
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = "tests/fixtures/p1/transfer_trace.json"
LG06 = "tests/manifest/p9/p1.4-lg06-transfer.json"
SPEC = "docs/spark-ai-platform/plans/P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md"
OPERATIONS = (
    "discover", "capabilities", "validate_recipe", "estimate_resources",
    "build_launch_plan", "observe", "health", "generation_probe",
    "stop_plan", "collect_metrics",
)
EXPECTED_GROUPS = (
    [("P1.1", f"RC-{i:02}") for i in range(1, 12)]
    + [("P1.2", f"EA-{i:02}") for i in range(1, 13)]
    + [("P1.3", f"LG-{i:02}") for i in range(1, 6)]
    + [("P1.4", "LG-06")]
)
EXPECTED_LG06 = ['recipe-digest-mismatch-missing','engine-digest-mismatch-missing','model-manifest-digest-mismatch-missing','plan-digest-mismatch-missing','hardware-id-mismatch-missing','test-version-mismatch-missing','environment-id-mismatch-missing','workload-id-mismatch-missing','owner-id-mismatch-missing','generation-id-mismatch-missing','scope-mismatch','explicit-not-applicable','history-fail','history-not-run','history-skipped-by-policy','history-blocked','history-upstream-reported','cross-family-receipt','synthetic-no-promotion','legacy-endpoint-binding','immutable-retry-history']


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def decode(raw):
    return json.loads(raw, object_pairs_hook=unique_object)


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw,
                        usedforsecurity=False).hexdigest()


def require(condition, label):
    if not condition:
        raise ValueError(label)


def reconcile(trace, documents):
    """Compare independent frozen expected keys with registered original rows."""
    require(trace["schema_version"] == 1 and trace["p9_result"] == "NOT_RUN", "trace state")
    require(len(trace["prior_blob_pins"]) == 12, "prior pin count")
    require(set(documents) == set(trace["prior_blob_pins"]) | {LG06}, "document set")
    for path, pin in trace["prior_blob_pins"].items():
        require(blob(documents[path]) == pin, "prior blob mismatch")
    ledgers = {path: decode(raw) for path, raw in documents.items()}
    expected = {}
    for group in trace["groups"]:
        key = group["owner_task"], group["original_group_id"]
        require(key not in expected, "duplicate expected group")
        variants = [tuple(v) for v in group["variants"]]
        require(bool(variants) and len({v[0] for v in variants}) == len(variants),
                "empty or duplicate expected variant")
        expected[key] = (group["path"], variants)
    require(list(expected) == EXPECTED_GROUPS, "original group set")
    require([v[0] for v in expected[("P1.4", "LG-06")][1]] == EXPECTED_LG06,
            "LG-06 specification set")
    actual = {}
    counts = Counter()
    # The two historical index files describe shards, not additional groups.
    ea_index = "tests/manifest/p9/p1.2-ea-transfer.json"
    lg_index = "tests/manifest/p9/p1.3-lg-transfer.json"
    for path, doc in ledgers.items():
        if path in (ea_index, lg_index):
            continue
        for group in doc["groups"]:
            key = group["owner_task"], group["original_group_id"]
            require(key not in actual, "duplicate registered group")
            variants = []
            ids = set()
            for variant in group["variants"]:
                vid, route = variant["variant_id"], variant["due_stage"]
                require(bool(vid) and vid not in ids, "duplicate registered variant")
                ids.add(vid)
                require(route in ("P9.1", "P9.2") and variant["routes"] == [route], "route")
                require(variant["p9_result"] == "NOT_RUN"
                        and variant["disposition"] == "TEST_DEFERRED", "result promotion")
                require(bool(variant["expected_assertion"]), "missing assertion")
                variants.append((vid, route))
                counts[route] += 1
            actual[key] = (path, variants)
    require(actual == expected, "variant inventory mismatch")
    ea = ledgers[ea_index]
    for row in ea["groups"]:
        path, variants = actual[(row["owner_task"], row["original_group_id"])]
        require(path == row["shard"] and len(variants) == row["expected_variant_coverage"], "EA index")
    for row in ea["variant_shards"]:
        groups = [(key, variants) for key, (path, variants) in actual.items() if path == row["path"]]
        require([key[1] for key, _ in groups] == row["original_group_ids"]
                and sum(len(v) for _, v in groups) == row["variant_count"], "EA shard")
    for row in ledgers[lg_index]["shards"]:
        groups = [(key, variants) for key, (path, variants) in actual.items() if path == row["path"]]
        require([key[1] for key, _ in groups] == row["groups"]
                and sum(len(v) for _, v in groups) == row["variants"]
                and blob(documents[row["path"]]) == row["blob"], "LG index")
    totals = {"groups": len(actual), "variants": sum(counts.values()), **counts}
    require(totals == trace["counts"] == {"groups": 29, "variants": 242, "P9.1": 197, "P9.2": 45},
            "totals")
    return totals


class TransferTraceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trace = decode((ROOT / MANIFEST).read_bytes())
        cls.docs = {path: (ROOT / path).read_bytes()
                    for path in (*cls.trace["prior_blob_pins"], LG06)}

    def test_all_original_groups_and_variant_routes(self):
        self.assertEqual(reconcile(self.trace, self.docs)["variants"], 242)
        spec = (ROOT / SPEC).read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^\| ((?:RC|EA|LG)-\d{2})(?: [^|]+)? \|", spec, re.M),
                         [group for _, group in EXPECTED_GROUPS])

    def test_reject_missing_duplicate_expected_group_and_variant(self):
        for change in ("missing", "duplicate", "variant"):
            with self.subTest(change=change):
                trace = deepcopy(self.trace)
                if change == "missing":
                    trace["groups"].pop()
                elif change == "duplicate":
                    trace["groups"].append(trace["groups"][0])
                else:
                    trace["groups"][0]["variants"].append(trace["groups"][0]["variants"][0])
                with self.assertRaises(ValueError):
                    reconcile(trace, self.docs)

    def test_reject_changed_prior_blob(self):
        docs = dict(self.docs)
        path = next(iter(self.trace["prior_blob_pins"]))
        docs[path] += b" "
        with self.assertRaisesRegex(ValueError, "prior blob"):
            reconcile(self.trace, docs)

    def test_reject_lg06_missing_duplicate_wrong_route_and_promoted_result(self):
        for change in ("missing", "duplicate", "route", "result"):
            with self.subTest(change=change):
                docs = dict(self.docs)
                doc = decode(docs[LG06])
                rows = doc["groups"][0]["variants"]
                if change == "missing":
                    rows.pop()
                elif change == "duplicate":
                    rows.append(rows[0])
                elif change == "route":
                    rows[0]["routes"] = ["P9.3"]
                else:
                    rows[0]["p9_result"] = "PASS"
                docs[LG06] = json.dumps(doc).encode()
                with self.assertRaises(ValueError):
                    reconcile(self.trace, docs)

    def test_duplicate_json_key_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON"):
            decode(b'{"key":1,"key":2}')

    def test_operation_module_and_minimum_evidence_trace(self):
        self.assertEqual(tuple(self.trace["operations"]), OPERATIONS)
        protocol = ast.parse((ROOT / "core/contracts/engine_ports.py").read_bytes())
        adapter = next(node for node in protocol.body
                       if isinstance(node, ast.ClassDef) and node.name == "EngineAdapter")
        self.assertEqual(tuple(n.name for n in adapter.body if isinstance(n, ast.FunctionDef)), OPERATIONS)
        self.assertEqual(self.trace["families"], ["vllm", "llamacpp", "sglang-synthetic"])
        self.assertEqual(len(self.trace["modules"]), 9)
        for paths in self.trace["modules"].values():
            self.assertTrue(paths)
            for path in paths:
                ast.parse((ROOT / path).read_bytes())
        core = ast.parse((ROOT / self.trace["minimum_evidence"]["core"]).read_bytes())
        methods = {n.name for n in ast.walk(core) if isinstance(n, ast.FunctionDef)}
        for v in decode(self.docs[LG06])["groups"][0]["variants"]:
            for ref in v["minimum_evidence_refs"]:
                self.assertIn(ref["method"], methods)
        calls = {n.func.attr for n in ast.walk(core) if isinstance(n, ast.Call)
                 and isinstance(n.func, ast.Attribute)
                 and isinstance(n.func.value, ast.Name) and n.func.value.id == "adapter"}
        self.assertTrue(set(OPERATIONS) <= calls)
        self.assertEqual(self.trace["legacy_counts"],
                         {"lanes": 22, "targets": 29, "ca": 8, "root_builtin": 9})
        golden = decode((ROOT / "tests/fixtures/p1/legacy/lane-inventory.json").read_bytes())
        self.assertEqual((len(golden["lanes"]), len(golden["ca_counts"]),
                          len(golden["root_builtin_targets"])), (22, 8, 9))
        self.assertEqual(sum(len(row[golden["fields"].index("targets")]) for row in golden["lanes"]), 29)
        runner = decode((ROOT / self.trace["minimum_evidence"]["runner_manifest"]).read_bytes())
        self.assertEqual(len(runner["cases"]), 2)
        self.assertEqual({case["group_id"] for case in runner["cases"]}, {"HARNESS"})


if __name__ == "__main__":
    unittest.main()
