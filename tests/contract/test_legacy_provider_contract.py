"""P1.3 합성 RecipeProvider와 P1.1/1.2 strict plugin/manifest/plan 연결."""
import hashlib
import json
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import Mock, patch

from core.compatibility.legacy_catalog import DeclarationSource, SourceProvenance, load_catalog
from core.compatibility.legacy_profiles import (
    ProfileSource, ProfileSourcePin, installer_default, load_profile_rules, resolve_profile, resolve_target,
)
from core.compatibility.legacy_provider import FixtureBinding, load_recipe_provider
from core.contracts.engine import PlanScope, descriptor_from_recipe
from core.contracts.identity import verify_artifacts
from core.contracts.recipe import ResultStatus
import test_engine_fixture_contract as prior
import test_engine_sglang_synthetic_contract as third

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "tests/fixtures/p1/legacy"


class LegacyProviderContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        g = json.loads((FIX / "lane-inventory.json").read_text())
        pin = SourceProvenance(g["source_sha"], g["source_blob"])
        reader = Mock()
        reader.read.return_value = DeclarationSource(pin, (ROOT / pin.source_path).read_bytes())
        cls.catalog = load_catalog(reader, pin).value
        pins = tuple(ProfileSourcePin(**d) for d in json.loads((FIX / "profile-pins.json").read_text()))
        cls.rules = load_profile_rules(cls.catalog, tuple(ProfileSource(p,(ROOT/p.path).read_bytes()) for p in pins), pins).value
        cls.rows = json.loads((FIX / "fixture-bindings.json").read_text())
        cls.bindings = tuple(FixtureBinding(r["target"],r["mode"],r["memory_class"],r["digest"],
                                          (FIX/r["recipe"]).read_bytes()) for r in cls.rows)

    def ok(self, result):
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        return result.value

    def reject(self, result, status=None, code=None):
        self.assertNotEqual(result.status, ResultStatus.OK)
        self.assertIsNone(result.value)
        if status is not None:
            self.assertEqual(result.status, status, result.issue)
        if code is not None:
            self.assertEqual(result.issue.code, code)

    def factory(self, rows=None, plugins=third.CATALOG):
        return load_recipe_provider(self.catalog,self.rules,self.bindings if rows is None else rows,third.POLICY,plugins)

    def profile(self, target, mode="native", cls="128"):
        return self.ok(resolve_profile(self.ok(resolve_target(target,self.catalog)),mode,cls,self.catalog,self.rules))

    def mutated(self, index, update):
        b = self.bindings[index]
        data = json.loads(b.recipe_bytes)
        update(data)
        body = data["body"]
        digest = "sha256:"+hashlib.sha256(json.dumps(body,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
        data["declared_digest"] = digest
        return replace(b,expected_digest=digest,recipe_bytes=json.dumps(data).encode())

    def test_exact_alias_digest_profile_and_engine_plans(self):
        provider = self.ok(self.factory())
        digests, plan_digests, manifests = set(), set(), {}
        for row in self.rows:
            with self.subTest(target=row["target"]):
                profile = self.profile(row["target"])
                r = self.ok(provider.resolve(row["alias"]))
                self.assertEqual(r.digest,row["digest"])
                self.assertEqual(r,self.ok(provider.get_by_digest(row["digest"])))
                self.assertEqual(r,self.ok(provider.select(profile,row["digest"],synthetic=True)))
                self.assertEqual(r.body.fields["model"]["quantization"],row["quantization"])
                self.assertEqual(r.body.fields["engine"]["family"],row["family"])
                self.assertEqual(r.body.fields["settings"]["context_tokens"]["value"],row["context"])
                self.assertEqual(r.body.fields["settings"]["concurrency"]["value"],row["slots"])
                payloads = {k:v.encode() for k,v in json.loads((FIX/row["bytes"]).read_bytes()).items()}
                verified = verify_artifacts(r.manifest,prior.MemoryReader(payloads),third.POLICY)
                self.ok(verified)
                adapter = self.ok(third.CATALOG.resolve(self.ok(descriptor_from_recipe(r))))
                valid = self.ok(adapter.validate_recipe(r,third.POLICY))
                plan = self.ok(adapter.build_launch_plan(valid,verified,PlanScope.SYNTHETIC,third.POLICY))
                self.assertEqual(plan.recipe_digest,r.digest)
                digests.add(r.digest); plan_digests.add(plan.plan_digest)
                manifests[row["target"]]=r.manifest.digest
        self.assertEqual(len(digests),5)
        self.assertEqual(len(plan_digests),5)
        self.assertNotEqual(manifests["flash-unsloth"],manifests["flash-unsloth-iq3"])
        self.assertNotEqual(manifests["flash-local"],manifests["flash-unsloth"])

    def test_actual_alias_no_fixture_fallback(self):
        provider = self.ok(self.factory())
        self.reject(provider.resolve("qwen3.8-27b"),ResultStatus.INVALID,"ALIAS_AMBIGUOUS")
        self.reject(provider.resolve("flash-unsloth"),ResultStatus.INVALID,"ALIAS_AMBIGUOUS")
        self.reject(provider.resolve("flash-local"),ResultStatus.BLOCKED,"ACTUAL_RECIPE_UNVERIFIED")
        self.reject(provider.resolve("nemotron"),ResultStatus.UNSUPPORTED,"TARGET_UNSUPPORTED")
        self.reject(provider.resolve(""),ResultStatus.INVALID,"ALIAS_INPUT")
        self.reject(provider.resolve("legacy-fixture-missing"),ResultStatus.UNKNOWN,"ALIAS_UNKNOWN")

    def test_selection_and_digest_mismatch(self):
        provider = self.ok(self.factory())
        row = self.rows[0]
        p = self.profile(row["target"])
        self.reject(provider.select(p,row["digest"],synthetic=False),ResultStatus.BLOCKED,"ACTUAL_RECIPE_UNVERIFIED")
        self.reject(provider.select(p,self.rows[1]["digest"],synthetic=True),ResultStatus.STALE,"SELECTION_IDENTITY_MISMATCH")
        self.reject(provider.get_by_digest("sha256:"+"0"*64),ResultStatus.UNKNOWN,"DIGEST_UNKNOWN")
        self.reject(provider.get_by_digest("latest"),ResultStatus.INVALID,"DIGEST_INPUT")
        self.reject(provider.select(self.profile(row["target"],"1m"),row["digest"],synthetic=True),
                    ResultStatus.UNKNOWN,"PROFILE_FIXTURE_UNAVAILABLE")
        self.reject(provider.select(replace(p,concurrency=999),row["digest"],synthetic=True),ResultStatus.STALE,"SELECTION_IDENTITY_MISMATCH")
        d = self.ok(installer_default("flash-unsloth",self.catalog,self.rules))
        prof = self.ok(resolve_profile(d,"native","128",self.catalog,self.rules))
        self.reject(provider.select(prof,self.rows[2]["digest"],synthetic=True),ResultStatus.BLOCKED,"EXPLICIT_TARGET_REQUIRED")

    def test_wrong_digest_duplicate_and_missing_bindings(self):
        self.reject(self.factory(()),ResultStatus.UNKNOWN,"FIXTURE_UNAVAILABLE")
        self.reject(self.factory(self.bindings + self.bindings[:1]),ResultStatus.INVALID,"FIXTURE_DUPLICATE")
        wrong = replace(self.bindings[0],expected_digest="sha256:"+"0"*64)
        self.reject(self.factory((wrong,)),ResultStatus.STALE,"FIXTURE_DIGEST_MISMATCH")
        self.reject(self.factory((replace(self.bindings[0],target="image"),)),ResultStatus.UNSUPPORTED,"TARGET_UNSUPPORTED")

    def test_missing_revision_dangling_and_bad_manifest(self):
        for update in (
            lambda d:d["body"]["model"].pop("immutable_revision"),
            lambda d:d["body"]["model"].__setitem__("immutable_revision","latest"),
            lambda d:d["body"]["model"]["artifacts"][-1].__setitem__("revision","f"*40),
            lambda d:d["body"]["model"]["artifacts"].pop(),
        ):
            self.reject(self.factory((self.mutated(1,update),)))

    def test_wrong_family_quant_alias_profile_rejected(self):
        # Valid Q4 envelope cannot be admitted under the IQ3 public target.
        q4 = self.mutated(1,lambda d:d["body"]["settings"].__setitem__("served_alias",self.rows[2]["alias"]))
        self.reject(self.factory((replace(q4,target="flash-unsloth-iq3"),)))
        foreign = self.mutated(0,lambda d:d["body"]["settings"].__setitem__("served_alias",self.rows[1]["alias"]))
        self.reject(self.factory((replace(foreign,target="flash-unsloth"),)),ResultStatus.UNSUPPORTED,"FIXTURE_FAMILY_MISMATCH")
        self.reject(self.factory((self.mutated(0,lambda d:d["body"]["settings"].__setitem__("served_alias","qwen3.8-27b")),)),
                    ResultStatus.INVALID,"FIXTURE_ALIAS_MISMATCH")
        self.reject(self.factory((replace(self.bindings[0],mode="1m"),)))
        changed = self.mutated(0,lambda d:d["body"]["model"].__setitem__("quantization","fp8"))
        self.reject(self.factory((changed,)),ResultStatus.INVALID,"FIXTURE_QUANT_MISMATCH")
        changed_alias = self.mutated(0,lambda d:d["body"]["settings"].__setitem__("served_alias","legacy-fixture-flash-local-1m-128"))
        self.reject(self.factory((replace(changed_alias,mode="1m"),)),ResultStatus.INVALID,"FIXTURE_PROFILE_MISMATCH")

    def test_actual_artifact_byte_check_separate_and_no_effect(self):
        with patch("builtins.open",side_effect=AssertionError) as io, \
             patch("socket.socket",side_effect=AssertionError) as net, \
             patch("subprocess.Popen",side_effect=AssertionError) as proc, \
             patch("os.system",side_effect=AssertionError) as shell:
            p = self.ok(self.factory())
            r = self.ok(p.resolve(self.rows[1]["alias"]))
            self.reject(verify_artifacts(r.manifest,prior.MemoryReader({}),third.POLICY))
            for spy in (io,net,proc,shell):
                spy.assert_not_called()
        with self.assertRaises(TypeError):
            p._aliases["new"]=None

    def test_cross_target_artifact_proof_stays_distinct(self):
        p = self.ok(self.factory())
        q4 = self.ok(p.resolve(self.rows[1]["alias"]))
        iq3 = self.ok(p.resolve(self.rows[2]["alias"]))
        q4_bytes = {k:v.encode() for k,v in json.loads((FIX/self.rows[1]["bytes"]).read_bytes()).items()}
        self.reject(verify_artifacts(iq3.manifest,prior.MemoryReader(q4_bytes),third.POLICY))
        checked = verify_artifacts(q4.manifest,prior.MemoryReader(q4_bytes),third.POLICY)
        self.ok(checked)
        adapter = self.ok(third.CATALOG.resolve(self.ok(descriptor_from_recipe(iq3))))
        valid = self.ok(adapter.validate_recipe(iq3,third.POLICY))
        self.reject(adapter.build_launch_plan(valid,checked,PlanScope.SYNTHETIC,third.POLICY),ResultStatus.STALE)

    def test_missing_plugin_fails_closed(self):
        class Bad:
            def new_recipe_validators(self):
                raise RuntimeError("private")
        result=self.factory(plugins=Bad())
        self.reject(result,ResultStatus.FAILED,"FIXTURE_PROVIDER_FAILED")
        self.assertNotIn("private",repr(result))


if __name__ == "__main__":
    unittest.main()
