"""Test-only P2 evidence adapter. No manifest-defined command execution.

Reuse P1's strict evidence types and evaluator. Predecessor transfer inventory,
RA semantic requirements and narrow concrete SOURCE_ONLY cases are distinct.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict
import hashlib
import json

from p1_acceptance import (CaseKey, CaseOutcome, RunContext, SPY_NAMES, Status,
                           collect_outcomes, evaluate_acceptance, load_manifest)

BASE = "b902f06b606470790baea89dfb098b1800a8e927"
TREE = "83878af667941e7e4c2f985239b71dd94961c45d"
PREFIX = "tests/manifest/p9/"
INDEXES = (
    ("p2.1-ro-transfer", 8, 80),
    ("p2.2-mp-transfer", 10, 63),
    ("p2.3-ps-rl-transfer", 13, 77),
)
PLAN = "docs/spark-ai-platform/plans/P2-resources/P2.4-resource-acceptance/implement_plan.md"
RA_IDS = tuple(f"RA-{i:02}" for i in range(1, 9))
EXPECTED_CASES = {
    CaseKey("RA-01", "estimate-not-admission", "fake-gb10-ro-v1"): 6,
    CaseKey("RA-02", "scope-and-freshness", "fake-gb10-ro-v1"): 6,
    CaseKey("RA-03", "pressure-unknown-not-admission", "fake-gb10-ro-v1"): 5,
    CaseKey("RA-06", "separate-fs-ple-inputs", "fake-gb10-ro-v1"): 5,
    CaseKey("RA-07", "missing-authority-and-cancel", "fake-gb10-ro-v1"): 5,
}
# Exact independent allowlist; inventory commands are evidence pointers only.
RESOURCE_CMD = ("python3", "-m", "unittest", "discover", "-s", "tests/integration",
                "-p", "test_p2_resource_acceptance.py", "-v")
EVIDENCE_CMD = RESOURCE_CMD[:-2] + ("test_p2_evidence_acceptance.py", "-v")
def _legacy(*methods):
    return ("python3", "-m", "unittest", *methods, "-v")


REPRESENTATIVES = {
    "RA-01": (RESOURCE_CMD,),
    "RA-02": (RESOURCE_CMD, _legacy(
        "test_flash_ats_check.TheCheck.test_hmm_and_none_are_refused_with_the_reason",
        "test_flash_ats_check.TheCheck.test_what_nvidia_smi_does_not_name_leaves_the_engine_to_decide"),
        _legacy("test_ple_table.TableFiles.test_index_rejects_absolute_and_parent_relative_shard_names")),
    "RA-03": (RESOURCE_CMD, _legacy(
        "test_engine_preflight.WhatBlocksAStart.test_unknown_memory_accounting_never_claims_release",
        "test_engine_preflight.WhatBlocksAStart.test_duplicate_known_gpu_rows_cannot_credit_release_twice"),
        _legacy("test_proxy_floor_stop.FloorStop.test_invalid_memory_cannot_end_the_existing_floor_episode")),
    "RA-04": (EVIDENCE_CMD,),
    "RA-05": (_legacy("test_engine_preflight.WhatBlocksAStart.test_nothing_held_starts_at_once",
                      "test_engine_preflight.WhatBlocksAStart.test_a_driver_that_does_not_answer_is_refused"),),
    "RA-06": (RESOURCE_CMD, _legacy(
        "dashboard.tests.test_registry.WhatARevisionTakes.test_repository_blob_identity_includes_device",
        "dashboard.tests.test_registry.WhatARevisionTakes.test_unreadable_blob_is_not_a_complete_zero")),
    "RA-07": (RESOURCE_CMD,),
    "RA-08": (EVIDENCE_CMD,),
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha256(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def canonical(data) -> bytes:
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def decode(data: bytes):
    def pairs(items):
        out = {}
        for key, value in items:
            require(key not in out, "DUPLICATE_JSON_KEY")
            out[key] = value
        return out

    def constant(_):
        raise ValueError("NON_JSON_NUMBER")

    require(type(data) is bytes and 0 < len(data) <= 1_000_000, "JSON_SIZE")
    return json.loads(data.decode("utf-8"), object_pairs_hook=pairs, parse_constant=constant)


def _expected_groups():
    result = {}
    for owner, prefix, count, filename in (
        ("P2.1", "RO", 8, "p2.1-ro-transfer-"),
        ("P2.2", "MP", 10, "p2.2-mp-transfer-"),
        ("P2.3", "PS", 8, "p2.3-ps-rl-transfer-ps-"),
        ("P2.3", "RL", 5, "p2.3-ps-rl-transfer-rl-"),
    ):
        for index in range(1, count + 1):
            result[(owner, f"{prefix}-{index:02}")] = f"{PREFIX}{filename}{index:02}.json"
    return result


def validate_transfer_inventory(data: bytes, read_input):
    try:
        return _validate_transfer_inventory(data, read_input)
    except (KeyError, TypeError, AttributeError, IndexError, UnicodeError) as exc:
        raise ValueError("INVENTORY_MALFORMED") from exc


def _validate_transfer_inventory(data: bytes, read_input):
    """Compare against independently selected historical input bytes.

    read_input is a caller-supplied historical *data* reader. All paths come from
    the static allowlist; neither the manifest nor any source command is executed.
    Exact owner/group/variant, disposition, result and original source records
    remain anchored at BASE. Future P9 edits do not mutate this receipt.
    """
    raw = decode(data)
    require(type(raw) is dict and set(raw) == {
        "schema_version", "scope", "source_commit", "source_tree", "indexes",
        "inherited_groups", "ra_plan", "ra_groups", "representative_environment", "p9_result"
    }, "INVENTORY_SHAPE")
    require(type(raw["schema_version"]) is int and raw["schema_version"] == 1
            and raw["scope"] == "SOURCE_ONLY" and raw["source_commit"] == BASE
            and raw["source_tree"] == TREE and raw["p9_result"] == "NOT_RUN", "INVENTORY_SCOPE")
    require(raw["representative_environment"] == {
        "PYTHONPATH": "tests", "PYTHONDONTWRITEBYTECODE": "1",
        "working_dir": ".", "timeout_seconds": 120}, "ENVIRONMENT")
    require(type(raw["indexes"]) is list and len(raw["indexes"]) == 3, "INDEX_COUNT")
    original_shards = set()
    scope = None
    for entry, (prefix, group_count, variant_count) in zip(raw["indexes"], INDEXES):
        path = PREFIX + prefix + ".json"
        source_bytes = read_input(path)
        source = decode(source_bytes)
        require(entry == {"path": path, "sha256": sha256(source_bytes),
                          "groups": group_count, "variants": variant_count}, "INDEX_PIN")
        require(source["original_group_count"] == group_count
                and source["transfer_variant_records"] == variant_count, "INDEX_COUNTS")
        original_shards.update(s["path"] for s in source["shards"])
        if prefix.startswith("p2.3"):
            scope = source["source_scope_disposition"]["ra_scope"]
    expected = _expected_groups()
    require(original_shards == set(expected.values()), "SHARD_PATHS")
    require(type(raw["inherited_groups"]) is list and len(raw["inherited_groups"]) == 31,
            "GROUP_COUNT")
    seen = set()
    variant_keys = set()
    states = Counter()
    routes = Counter()
    for entry in raw["inherited_groups"]:
        key = (entry["owner"], entry["group"])
        require(key in expected and key not in seen and entry["path"] == expected[key],
                "OWNER_GROUP_DUPLICATE_OR_PATH")
        seen.add(key)
        source_bytes = read_input(expected[key])
        source = decode(source_bytes)
        require(len(source["groups"]) == 1, "SHARD_GROUP_COUNT")
        group = source["groups"][0]
        require((group["owner_task"], group["original_group_id"]) == key, "SHARD_OWNER")
        variants = [{"id": v["variant_id"], "disposition": v["disposition"],
                     "routes": v["routes"], "result": v["p9_result"]} for v in group["variants"]]
        require(entry == {"owner": key[0], "group": key[1], "path": expected[key],
                          "sha256": sha256(source_bytes), "variants": variants}, "SHARD_PIN_OR_VARIANT")
        for v in variants:
            vk = (*key, v["id"])
            require(vk not in variant_keys and v["result"] == "NOT_RUN"
                    and v["disposition"] in ("TEST_DEFERRED", "BLOCKED")
                    and len(v["routes"]) == 1 and v["routes"][0] in ("P9.1", "P9.2"),
                    "INHERITED_VARIANT_STATE")
            variant_keys.add(vk)
            states[v["disposition"]] += 1
            routes.update(v["routes"])
    require(seen == set(expected) and len(variant_keys) == 220
            and states == {"TEST_DEFERRED": 139, "BLOCKED": 81}
            and routes == {"P9.1": 155, "P9.2": 65}, "INHERITED_TOTALS")
    plan = read_input(PLAN)
    require(raw["ra_plan"] == {"path": PLAN, "sha256": sha256(plan)}, "RA_PLAN_PIN")
    rows = {line.split("|")[1].strip(): line for line in plan.decode().splitlines()
            if line.startswith("| RA-")}
    require(set(rows) == set(RA_IDS) == set(scope), "RA_INPUT_GROUPS")
    require(type(raw["ra_groups"]) is list and len(raw["ra_groups"]) == 8, "RA_COUNT")
    ra_seen = set()
    blocked = 0
    for group in raw["ra_groups"]:
        key = group["group"]
        require(key in RA_IDS and key not in ra_seen, "RA_GROUP")
        ra_seen.add(key)
        r = scope[key]
        src = {"id": key.lower() + "-source-boundary", "source_scope": "SOURCE_BOUNDARY_ONLY",
               "expected_assertion": r["required_existing_source_review"],
               "disposition": "TEST_DEFERRED", "owner": "P2.4",
               "routes": ["P9.1", "P9.2"] if key == "RA-08" else ["P9.2"],
               "p9_result": "NOT_RUN", "command_argv": None, "required_fixtures": [],
               "representative_commands": [list(argv) for argv in REPRESENTATIVES[key]]}
        variants = [src]
        if key != "RA-08":
            variants.append({"id": key.lower() + "-actual-feature",
                "source_scope": "ACTUAL_FEATURE_OR_PROOF_MISSING",
                "expected_assertion": r["unimplemented_or_unauthorized_scope"],
                "disposition": "BLOCKED", "owner": "P2.4", "routes": ["P9.2"],
                "p9_result": "NOT_RUN", "command_argv": None, "required_fixtures": [],
                "representative_commands": [], "followup_review_tasks": r["followup_review_tasks"]})
            blocked += 1
        require(group == {"owner": "P2.4", "group": key, "original_spec_row": rows[key],
                          "scope_ref": PREFIX + "p2.3-ps-rl-transfer.json#source_scope_disposition.ra_scope." + key,
                          "requirement_refs": ["F01", "F02", "F11"],
                          "risk_refs": ["SA-04", "SA-05"],
                          "rights_refs": ["SOURCE_ONLY", "G7", "R03", "B02"],
                          "variants": variants}, "RA_SCOPE_OR_SELECTOR")
    require(ra_seen == set(RA_IDS) and blocked == 7, "RA_TOTALS")
    return {"inherited_groups": 31, "inherited_variants": 220, "inherited_deferred": 139,
            "inherited_blocked": 81, "ra_groups": 8, "ra_variants": 15,
            "ra_deferred": 8, "ra_blocked": 7, "p9_result": "NOT_RUN"}


def load_cases(manifest: bytes):
    specs = load_manifest(decode(manifest))
    require({s.key: s.expected_assertions for s in specs} == EXPECTED_CASES, "CASE_REGISTRY")
    require(all(s.module_id == "p2-resource-ro" and s.requirement_ids == ("F02", "F11")
                and s.risk_ids == ("SA-04", "SA-05") for s in specs), "CASE_SCOPE")
    return specs


def expected_identity(spec, manifest: bytes, fixture: bytes, context: RunContext, inventory: bytes):
    """Bind exact input/context/fixture/specification, not the outcome.

    Context is independently supplied by the test. No product recipe, owner
    authorization or P9 selector is inferred from this SOURCE_ONLY evidence.
    """
    return sha256(canonical({"scope": "P2_RESOURCE_RO_TEST_ONLY", "spec": asdict(spec),
                             "manifest": sha256(manifest), "fixture": sha256(fixture),
                             "inventory": sha256(inventory), "context": asdict(context)}))


def evaluate_receipt(run, manifest: bytes, fixture: bytes, expected_context: RunContext,
                     inventory: bytes):
    specs = load_cases(manifest)
    identities = {s.key: expected_identity(s, manifest, fixture, expected_context, inventory)
                  for s in specs}
    return evaluate_acceptance(run, specs, identities, expected_context)


def run_resource_cases(manifest: bytes, fixture: bytes, context: RunContext,
                       inventory: bytes, read_input):
    """Fixed registry execution. No CLI, dynamic import/command from the manifest.

    Spies surround only the already imported in-memory product observation calls;
    historical metadata reads are outside that gate and never runtime targets.
    """
    from p2_resource_cases import run_case
    require(type(context) is RunContext and context.valid() and context.scope == "SOURCE_ONLY",
            "RUN_CONTEXT")
    validate_transfer_inventory(inventory, read_input)
    specs = load_cases(manifest)
    raw_fixture = decode(fixture)
    cumulative = dict.fromkeys(SPY_NAMES, 0)
    outcomes = []
    for spec in specs:
        identity = expected_identity(spec, manifest, fixture, context, inventory)
        passed, checks, spies = run_case(spec.key, raw_fixture)
        for name, count in spies.items():
            cumulative[name] += count
        outcomes.append(CaseOutcome(spec.key, Status.PASS if passed else Status.FAIL,
                                    checks, 0, identity,
                                    None if passed else "CASE_ASSERTION_OR_EFFECT"))
    return collect_outcomes(context, tuple(outcomes), cumulative)
