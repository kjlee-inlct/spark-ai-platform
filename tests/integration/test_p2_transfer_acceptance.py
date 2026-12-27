"""P2.4 handoff keeps semantic variants, route targets and source receipts separate."""
import hashlib
from pathlib import Path
import subprocess
import sys
import unittest

TESTS = Path(__file__).resolve().parents[1]
ROOT = TESTS.parent
sys.path.insert(0, str(TESTS))
from p2_acceptance import decode, validate_transfer_inventory
from test_p2_resource_acceptance import read_input

SOURCE = "62634ac60b74f650170face13f6c555f8a9ef4d8"
TREE = "b9c97c1201619e64c84820ca1bbcff0077ddd2fb"
INDEX = TESTS / "manifest/p9/p2.4-ra-transfer.json"
INVENTORY = "tests/fixtures/p2/acceptance/transfer_inventory.json"
REPRESENTATIVES = (
    "tests/fixtures/p2/acceptance/acceptance_manifest.json",
    "tests/fixtures/p2/acceptance/fake_gb10.json",
    "tests/p2_acceptance.py", "tests/p2_resource_cases.py",
    "tests/integration/test_p2_resource_acceptance.py",
    "tests/integration/test_p2_evidence_acceptance.py",
)


def historical(path):
    return subprocess.check_output(["git", "show", f"{SOURCE}:{path}"], cwd=ROOT, timeout=10)


def pin(path):
    return {"path": path, "sha256": "sha256:" + hashlib.sha256(historical(path)).hexdigest()}


def validate(index):
    if set(index) != {"schema_version", "owner", "scope", "source_commit", "source_tree",
                      "inventory", "inherited", "ra", "source_representatives", "actual_gates",
                      "p9_result"}:
        raise ValueError("INDEX_SHAPE")
    if (type(index["schema_version"]) is not int or index["schema_version"] != 1
            or (index["owner"], index["scope"], index["source_commit"], index["source_tree"],
                index["p9_result"]) != ("P2.4", "SOURCE_ONLY", SOURCE, TREE, "NOT_RUN")
            or index["inventory"] != pin(INVENTORY)):
        raise ValueError("INDEX_PIN_SCOPE")
    if subprocess.check_output(["git", "rev-parse", f"{SOURCE}^{{tree}}"], cwd=ROOT,
                               timeout=10).decode().strip() != TREE:
        raise ValueError("TREE")
    data = historical(INVENTORY)
    counts = validate_transfer_inventory(data, read_input)
    expected = {"mode": "REFERENCE_ONLY", "groups": counts["inherited_groups"],
                "variants": counts["inherited_variants"], "deferred": counts["inherited_deferred"],
                "blocked": counts["inherited_blocked"], "p9_result": "NOT_RUN"}
    if index["inherited"] != expected:
        raise ValueError("INHERITED")
    targets = [{"owner": group["owner"], "group": group["group"], "variant": variant["id"],
                "route": route, "disposition": variant["disposition"], "result": "NOT_RUN",
                "command_argv": None, "required_fixtures": []}
               for group in decode(data)["ra_groups"] for variant in group["variants"]
               for route in variant["routes"]]
    keys = {(r["owner"], r["group"], r["variant"], r["route"]) for r in targets}
    if len(keys) != len(targets) or len(keys) != 16 or index["ra"] != {
            "groups": 8, "variants": 15, "deferred": 8, "blocked": 7, "route_targets": targets}:
        raise ValueError("ROUTE_TARGETS")
    if index["source_representatives"] != {"case_count": 5, "assertion_count": 27,
            "local_integration_methods": 11, "local_legacy_methods": 10,
            "p9_result": "NOT_RUN", "pins": [pin(p) for p in REPRESENTATIVES]}:
        raise ValueError("REPRESENTATIVE_PINS")
    gates = [{"route": route, "proof": proof, "approval": "SEPARATE_REQUIRED",
              "result": "NOT_RUN"} for route, proof in (
        ("P9.3", "actual GB10 device/ATS/PLE/engine/ownership and verified release"),
        ("P9.4", "actual peak/pressure/stability/threshold calibration"),
        ("P9.5", "approved storage/install/recovery and restoration evidence"),
    )]
    if index["actual_gates"] != gates:
        raise ValueError("ACTUAL_GATES")


class TransferAcceptanceTests(unittest.TestCase):
    def test_exact_route_targets_and_reference_only(self):
        validate(decode(INDEX.read_bytes()))

    def test_route_duplication_promotion_and_gate_bypass_rejected(self):
        for kind in ("duplicate", "route", "actual", "inherited", "source", "approval", "proof", "selector"):
            with self.subTest(kind=kind):
                raw = decode(INDEX.read_bytes())
                if kind == "duplicate":
                    raw["ra"]["route_targets"].append(raw["ra"]["route_targets"][0])
                elif kind == "route":
                    raw["ra"]["route_targets"][-1]["route"] = "P9.3"
                elif kind == "actual":
                    raw["ra"]["route_targets"][1]["result"] = "PASS"
                elif kind == "inherited":
                    raw["inherited"]["mode"] = "NEW_REGISTRATION"
                elif kind == "source":
                    raw["source_representatives"]["pins"][0]["sha256"] = "sha256:" + "0"*64
                elif kind == "approval":
                    raw["actual_gates"][0]["approval"] = "NOT_REQUIRED"
                elif kind == "proof":
                    raw["actual_gates"][0]["proof"] = "fake proof"
                else:
                    raw["ra"]["route_targets"][0]["command_argv"] = ["true"]
                with self.assertRaises(ValueError):
                    validate(raw)
