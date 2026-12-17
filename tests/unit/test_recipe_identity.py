"""Canonical vectors and injected byte integrity (P1.1 step 3)."""
import copy
import hashlib
import json
import unittest
from dataclasses import replace
from unittest.mock import patch

from core.contracts.identity import (
    ArtifactRead, ArtifactReadState, canonical_bytes, canonical_json_bytes,
    local_manifest_digest, parse_recipe, recipe_digest, verify_artifacts,
)
from core.contracts.recipe import ResultStatus
from test_recipe_body import EXTENSIONS, FIXTURES, POLICY, encode, fixture


class FakeReader:
    def __init__(self, payloads, change=None):
        self.payloads = payloads
        self.change = change
        self.calls = []

    def read(self, req):
        self.calls.append(req)
        if self.change:
            override = self.change(req)
            if override is not None:
                return override
        key = req.scope + "/" + req.descriptor.path
        if key not in self.payloads:
            return ArtifactRead(ArtifactReadState.ABSENT)
        raw = self.payloads[key]
        return ArtifactRead(ArtifactReadState.PRESENT, req,
                            (raw[i:i+7] for i in range(0, len(raw), 7)))


def payloads(family="vllm"):
    return {k: v.encode("utf-8") for k, v in
            json.loads((FIXTURES / f"fx-{family}-01-bytes.json").read_bytes()).items()}


def parse(data, policy=POLICY, extensions=EXTENSIONS):
    return parse_recipe(encode(data), policy, extensions)


def with_index(data, raw):
    a = next(x for x in data["body"]["model"]["artifacts"] if x["role"] == "index")
    a["size_bytes"] = len(raw)
    a["sha256"] = hashlib.sha256(raw).hexdigest()


class IdentityTests(unittest.TestCase):
    def candidate(self, family="vllm"):
        result = parse(fixture(family))
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        return result.value

    def reject(self, data, code, status=ResultStatus.INVALID):
        result = parse(data)
        self.assertEqual(result.status, status)
        self.assertEqual(result.issue.code, code)
        self.assertIsNone(result.value)

    def check_failure(self, candidate, reader, code, status=ResultStatus.INVALID, policy=POLICY):
        result = verify_artifacts(candidate.manifest, reader, policy)
        self.assertEqual(result.status, status, result.issue)
        self.assertEqual(result.issue.code, code)
        self.assertIsNone(result.value)
        self.assertNotIn("private_marker", repr(result))

    def test_primitive_golden_and_unicode(self):
        raw = canonical_json_bytes({"b": ["x", False], "a": 1})
        self.assertEqual(raw, b'{"a":1,"b":["x",false]}')
        self.assertEqual(hashlib.sha256(raw).hexdigest(),
                         "051e8179ebf94d018d1658fc06f7096ba7994b36bb0cc0888414724407212a3e")
        self.assertEqual(canonical_json_bytes({"é": "한\n", "a": [2, 1]}),
                         '{"a":[2,1],"é":"한\\n"}'.encode())
        self.assertNotEqual(canonical_json_bytes([1, 2]), canonical_json_bytes([2, 1]))
        for bad in (1.0, float("nan"), 2**63, "e\u0301", "\ud800", {1: 2}):
            with self.assertRaises(ValueError):
                canonical_json_bytes(bad)

    def test_full_independent_golden_and_permutation(self):
        digests = json.loads((FIXTURES / "golden-digests.json").read_bytes())
        for family in ("vllm", "llamacpp"):
            candidate = self.candidate(family)
            expected = (FIXTURES / f"fx-{family}-01.golden.json").read_bytes()
            self.assertEqual(canonical_bytes(candidate.body), expected)
            self.assertEqual(candidate.digest, digests[family]["recipe"])
            self.assertEqual(candidate.digest, "sha256:" + hashlib.sha256(expected).hexdigest())
            self.assertEqual(candidate.manifest.digest, digests[family]["model"])
            original = fixture(family)
            # sort_keys and whitespace independent of producer's canonical function.
            alt = parse_recipe(json.dumps(original, sort_keys=True, indent=4).encode(),
                               POLICY, EXTENSIONS)
            self.assertEqual(alt.value.digest, candidate.digest)
            self.assertEqual(recipe_digest(alt.value.body), candidate.digest)

    def test_declared_digest_compare(self):
        data = fixture()
        candidate = self.candidate()
        data["declared_digest"] = candidate.digest
        self.assertEqual(parse(data).value.digest, candidate.digest)
        data["declared_digest"] = "sha256:" + "0"*64
        self.reject(data, "RECIPE_DIGEST_MISMATCH")

    def test_identity_changes(self):
        original = self.candidate()
        changes = [
            lambda b: b.update(revision="r2"),
            lambda b: b["engine"].update(image_digest="sha256:" + "7"*64),
            lambda b: b["model"].update(quantization="bf16"),
            lambda b: b["model"]["artifacts"][1].update(sha256="9"*64),
            lambda b: b["verification_plan"].update(test_version="2"),
            lambda b: b["settings"]["argv"].append({"kind": "literal", "value": "serve"}),
            lambda b: b["settings"].update(served_alias="other-alias"),
        ]
        for change in changes:
            data = fixture()
            change(data["body"])
            result = parse(data)
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
            self.assertNotEqual(result.value.digest, original.digest)

    def test_manifest_completeness(self):
        data = fixture()
        data["body"]["model"]["artifacts"].pop(0)
        self.reject(data, "INCOMPLETE_SAFETENSORS")
        data = fixture()
        data["body"]["model"]["artifacts"][1]["path"] = data["body"]["model"]["artifacts"][2]["path"]
        self.reject(data, "DUPLICATE_ARTIFACT_PATH")
        data = fixture()
        data["body"]["model"]["artifacts"][0]["size_bytes"] = 0
        self.reject(data, "EMPTY_ARTIFACT")
        data = fixture("llamacpp")
        data["body"]["model"]["artifacts"].pop()
        self.reject(data, "INCOMPLETE_GGUF")
        data = fixture("llamacpp")
        data["body"]["model"]["artifacts"][2]["path"] = "model-00005-of-00004.gguf"
        self.reject(data, "INCOMPLETE_GGUF")
        data = fixture()
        data["body"]["model"]["artifacts"][1]["path"] = "not-a-shard.gguf"
        self.reject(data, "ARTIFACT_FORMAT")

    def test_local_manifest_pin_and_policy(self):
        data = fixture()
        model = data["body"]["model"]
        source = {"kind": "owned_local", "root_id": "fixture-root", "relative_path": "models"}
        digest = local_manifest_digest(source, model["format"], model["artifacts"])
        source["manifest_digest"] = digest
        model.update(source=source, immutable_revision=digest)
        for a in model["artifacts"]:
            a["revision"] = digest
        candidate = parse(data).value
        self.assertIsNotNone(candidate)
        reader = FakeReader(payloads())
        self.assertEqual(verify_artifacts(candidate.manifest, reader, POLICY).status, ResultStatus.OK)
        reader = FakeReader(payloads())
        self.check_failure(candidate, reader, "POLICY_DENIED", ResultStatus.BLOCKED,
                           policy=replace(POLICY, roots=frozenset()))
        self.assertEqual(reader.calls, [])
        model["artifacts"][1]["sha256"] = "0"*64
        self.reject(data, "LOCAL_MANIFEST_DIGEST_MISMATCH")

    def test_scoped_streams_both_fixtures_no_io(self):
        for family, count in (("vllm", 3), ("llamacpp", 5)):
            candidate = self.candidate(family)
            raw = payloads(family)
            reader = FakeReader(raw)
            with patch("builtins.open", side_effect=AssertionError("I/O")) as file_spy, \
                 patch("socket.socket", side_effect=AssertionError("network")) as net_spy, \
                 patch("subprocess.Popen", side_effect=AssertionError("process")) as proc_spy:
                result = verify_artifacts(candidate.manifest, reader, POLICY)
                for spy in (file_spy, net_spy, proc_spy):
                    spy.assert_not_called()
            self.assertEqual(result.status, ResultStatus.OK, result.issue)
            self.assertEqual(result.value.artifact_count, count)
            self.assertEqual(result.value.size_bytes, sum(map(len, raw.values())))
            self.assertEqual(result.value.manifest_digest, candidate.manifest.digest)
            self.assertEqual(len(reader.calls), count)

    def test_absent_shard_draft_and_same_size_corruption(self):
        for family, missing in (("vllm", "model/shard-1.safetensors"),
                                ("llamacpp", "draft/draft.gguf"),
                                ("llamacpp", "model/model-00004-of-00004.gguf")):
            candidate = self.candidate(family)
            raw = payloads(family)
            del raw[missing]
            self.check_failure(candidate, FakeReader(raw), "ARTIFACT_ABSENT")
        candidate = self.candidate()
        raw = payloads()
        key = "model/shard-1.safetensors"
        raw[key] = b"x"*len(raw[key])
        self.check_failure(candidate, FakeReader(raw), "ARTIFACT_HASH_MISMATCH")
        raw[key] += b"x"
        self.check_failure(candidate, FakeReader(raw), "ARTIFACT_SIZE_MISMATCH")

    def test_index_weight_map_exact_and_nonempty(self):
        for raw, code in (
            (b'{"weight_map":{}}', "INVALID_INDEX"),
            (b'{"weight_map":{"x":"../shard-1.safetensors"}}', "INDEX_SHARD_MISMATCH"),
            (b'{"weight_map":{"x":"shard-1.safetensors"}}', "INDEX_SHARD_MISMATCH"),
            (b'{"weight_map":{"x":"shard-1.safetensors","y":"missing.safetensors"}}', "INDEX_SHARD_MISMATCH"),
        ):
            data = fixture()
            with_index(data, raw)
            candidate = parse(data).value
            self.assertIsNotNone(candidate)
            data_bytes = payloads()
            data_bytes["model/model.index.json"] = raw
            self.check_failure(candidate, FakeReader(data_bytes), code)

    def test_reader_scope_revision_and_unavailable(self):
        candidate = self.candidate()
        for state, status, code in (
            (ArtifactReadState.UNKNOWN, ResultStatus.UNKNOWN, "ARTIFACT_UNAVAILABLE"),
            (ArtifactReadState.BLOCKED, ResultStatus.BLOCKED, "ARTIFACT_SCOPE_BLOCKED"),
        ):
            reader = FakeReader({}, lambda req: ArtifactRead(state))
            self.check_failure(candidate, reader, code, status)
        def wrong(req):
            return ArtifactRead(ArtifactReadState.PRESENT,
                                replace(req, descriptor=replace(req.descriptor, revision="0"*40)),
                                (b"ignored",))
        self.check_failure(candidate, FakeReader({}, wrong), "ARTIFACT_IDENTITY_MISMATCH", ResultStatus.STALE)
        def unreadable(req):
            raise OSError("private_marker")
        self.check_failure(candidate, FakeReader({}, unreadable), "ARTIFACT_UNAVAILABLE", ResultStatus.UNKNOWN)

    def test_invalid_reader_chunk_and_generator_close(self):
        candidate = self.candidate()
        closed = []
        def invalid(req):
            def stream():
                try:
                    yield b""
                    yield b"never"
                finally:
                    closed.append(True)
            return ArtifactRead(ArtifactReadState.PRESENT, req, stream())
        self.check_failure(candidate, FakeReader({}, invalid), "INVALID_ARTIFACT_CHUNK", ResultStatus.FAILED)
        self.assertEqual(closed, [True])

    def test_reader_cleanup_before_iteration(self):
        candidate = self.candidate()

        class OpenChunks:
            def __init__(self):
                self.iterations = self.closes = 0

            def __iter__(self):
                self.iterations += 1
                raise AssertionError("unaccepted stream iterated")

            def close(self):
                self.closes += 1

        for state, status, code in (
            (ArtifactReadState.PRESENT, ResultStatus.STALE, "ARTIFACT_IDENTITY_MISMATCH"),
            (ArtifactReadState.UNKNOWN, ResultStatus.UNKNOWN, "ARTIFACT_UNAVAILABLE"),
            (ArtifactReadState.BLOCKED, ResultStatus.BLOCKED, "ARTIFACT_SCOPE_BLOCKED"),
            (ArtifactReadState.ABSENT, ResultStatus.INVALID, "ARTIFACT_ABSENT"),
            ("PRESENT", ResultStatus.FAILED, "INVALID_READER_RESPONSE"),
        ):
            with self.subTest(state=state):
                chunks = OpenChunks()
                def reply(req):
                    wrong = replace(req, descriptor=replace(req.descriptor, revision="0"*40))
                    return ArtifactRead(state, wrong, chunks)
                self.check_failure(candidate, FakeReader({}, reply), code, status)
                self.assertEqual((chunks.iterations, chunks.closes), (0, 1))

    def test_reader_distinct_resources_and_cleanup_error(self):
        candidate = self.candidate()
        events = []

        class Iterator:
            def __iter__(self):
                return self

            def __next__(self):
                return b""

            @property
            def close(self):
                events.append("iterator-close")
                raise RuntimeError("private_marker")

        class Chunks:
            def __iter__(self):
                return Iterator()

            def close(self):
                events.append("chunks-close")

        reader = FakeReader({}, lambda req: ArtifactRead(ArtifactReadState.PRESENT, req, Chunks()))
        self.check_failure(candidate, reader, "ARTIFACT_READER_CLOSE_FAILED", ResultStatus.FAILED)
        self.assertEqual(events, ["iterator-close", "chunks-close"])

    def test_reader_iter_failure_still_closes_source(self):
        candidate = self.candidate()
        events = []

        class Chunks:
            def __iter__(self):
                raise OSError("private_marker")

            def close(self):
                events.append("close")

        reader = FakeReader({}, lambda req: ArtifactRead(ArtifactReadState.PRESENT, req, Chunks()))
        self.check_failure(candidate, reader, "ARTIFACT_UNAVAILABLE", ResultStatus.UNKNOWN)
        self.assertEqual(events, ["close"])


    def test_forged_manifest_no_reader_calls(self):
        candidate = self.candidate()
        reader = FakeReader(payloads())
        bad = replace(candidate.manifest, digest="sha256:" + "0"*64)
        result = verify_artifacts(bad, reader, POLICY)
        self.assertEqual(result.status, ResultStatus.INVALID)
        self.assertEqual(result.issue.code, "MANIFEST_IDENTITY_MISMATCH")
        self.assertEqual(reader.calls, [])


if __name__ == "__main__":
    unittest.main()
