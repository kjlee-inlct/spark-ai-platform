"""원본을 import/실행하지 않는 독립 선언 및 실패 경계 시험."""
import ast
import hashlib
import json
import re
import unittest
from collections import Counter
from dataclasses import FrozenInstanceError, replace
from pathlib import Path
from unittest.mock import Mock, patch

from core.compatibility.legacy_catalog import (
    DeclarationSource, SourceProvenance, load_catalog,
)
from core.contracts.recipe import MAX_BYTES, ResultStatus

ROOT = Path(__file__).resolve().parents[2]


def blob(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw,
                        usedforsecurity=False).hexdigest()


def constants(relative, names):
    """독립 시험 oracle: boxmem/recipe의 지정 literal assignment만 대조."""
    tree = ast.parse((ROOT / relative).read_bytes())
    return {stmt.targets[0].id: ast.literal_eval(stmt.value)
            for stmt in tree.body if isinstance(stmt, ast.Assign)
            and len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name)
            and stmt.targets[0].id in names}


class LegacyCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.golden = json.loads((ROOT / "tests/fixtures/p1/legacy/lane-inventory.json").read_text())
        cls.pin = SourceProvenance(cls.golden["source_sha"], cls.golden["source_blob"])
        cls.raw = (ROOT / cls.pin.source_path).read_bytes()

    def read(self, raw=None, *, repin=False, source=None):
        raw = self.raw if raw is None else raw
        pin = replace(self.pin, source_blob=blob(raw)) if repin else self.pin
        reader = Mock()
        reader.read.return_value = DeclarationSource(pin, raw) if source is None else source
        result = load_catalog(reader, pin)
        reader.read.assert_called_once_with(pin)
        return result

    def catalog(self):
        result = self.read()
        self.assertEqual(result.status, ResultStatus.OK, result.issue)
        self.assertIsNone(result.issue)
        return result.value

    def reject(self, raw, code, status=ResultStatus.INVALID):
        result = self.read(raw, repin=True)
        self.assertEqual((result.status, result.value, result.issue.code), (status, None, code))
        self.assertEqual(result.issue.field_path, "$.legacy")

    def mutate(self, before, after):
        self.assertIn(before, self.raw)
        return self.raw.replace(before, after, 1)

    def test_all_fields_independent_golden(self):
        catalog = self.catalog()
        self.assertEqual(blob(self.raw), self.pin.source_blob)
        self.assertEqual(catalog.provenance, self.pin)
        self.assertEqual(catalog.text_port, self.golden["text_port"])
        rows = []
        for lane in catalog.lanes:
            self.assertEqual((lane.source_sha, lane.source_blob), (self.pin.source_sha, self.pin.source_blob))
            rows.append([list(v) if isinstance(v, tuple) else v
                         for v in (getattr(lane, k) for k in self.golden["fields"])])
        self.assertEqual(rows, self.golden["lanes"])
        self.assertEqual(len(rows), 22)
        self.assertEqual(len(catalog.target_index), 29)
        self.assertEqual({k: len(v) for k, v in catalog.ca_map.items()}, self.golden["ca_counts"])
        self.assertEqual(Counter(l.execution_group for l in catalog.lanes), self.golden["execution_counts"])

    def test_boxmem_independent_order_and_policy(self):
        c = self.catalog()
        b = constants("lanes/boxmem.py", {"LANES", "TARGETS", "FITS_64", "HEAVY_64"})
        self.assertEqual(tuple(l.lane_id for l in c.lanes), b["LANES"])
        self.assertEqual(list((k, v.lane_id) for k, v in c.target_index.items()), list(b["TARGETS"].items()))
        self.assertEqual(tuple(l.lane_id for l in c.lanes if l.fits_64), b["FITS_64"])
        self.assertEqual(tuple(t for l in c.lanes for t in l.heavy_64), b["HEAVY_64"])
        self.assertEqual({k for k,v in c.target_index.items() if v.declared_fits_64},
                         {"stock", "uncensored", "arete", "daisyrose", "nemotron"})

    def test_reference_blobs(self):
        for path, pin in (
            ("lanes/boxmem.py", "510af274be3da0048c212d9b0c6d81d41d958f26"),
            ("install.sh", "234e73b6bbe3b0d99e781bb411ea6441d04b272d"),
            # 3-F: exact H3 credit patch from 33a3d5cb3a8fba81cad7d49d21b53616a5a3359e.
            ("switch-model.sh", "5da3bb1bb55d400d83d7b14c7b95976b140c2bea"),
            # Historical reader blob 8b76892e26c1f36a56c33ddb992df54b184cc5cb is preserved.
            # Previous current reader 87b42719d78d93d93dda550a242fdfd7e08d43e2 remains in Git history.
            ("dashboard/recipes.py", "b833f103a49f64550c8ae4f8f5e8f20121971d98"),
        ):
            with self.subTest(path=path):
                self.assertEqual(blob((ROOT / path).read_bytes()), pin)

    def test_root_builtin_distinct_from_switch_targets(self):
        root = (ROOT / "install.sh").read_text()
        case = root.split('case "$MODEL_CHOICE" in\n', 1)[1].split("\nesac", 1)[0]
        choices = re.findall(r"^  ([a-z0-9-]+)\)", case, re.M)
        self.assertEqual(choices, self.golden["root_builtin_targets"])
        self.assertEqual(list(constants("dashboard/recipes.py", {"BUILTIN_IDS"})["BUILTIN_IDS"]), choices)
        self.assertEqual(len(choices), 9)
        self.assertNotIn("27b", self.catalog().target_index)

    def test_switch_allowlist_exact(self):
        raw = (ROOT / "switch-model.sh").read_text()
        match = re.search(r'case "\$CHOICE" in ([a-z0-9|\-]+)\) ;;', raw)
        self.assertIsNotNone(match)
        self.assertEqual(match.group(1).split("|"), list(self.catalog().target_index))

    def test_side_groups_shared_ports_absence_and_alias(self):
        c = self.catalog()
        lanes = {l.lane_id:l for l in c.lanes}
        self.assertEqual({l.declared_ports for l in c.lanes if l.kind == "text"}, {(30000,)})
        self.assertEqual(lanes["ocr"].declared_ports, (30032, 30034))
        self.assertEqual(lanes["speech"].declared_ports, (30024, 30025))
        self.assertFalse(lanes["speech"].flags)
        self.assertIsNone(lanes["speech"].title)
        for name in ("ocr", "speech", "embeddings", "clipstral"):
            self.assertEqual(lanes[name].targets, ())
            self.assertNotIn(name, c.target_index)
            self.assertIsNone(lanes[name].served)
        self.assertNotIn("qwen3.8-27b", c.target_index)
        self.assertNotIn("Stock", c.target_index)
        self.assertNotIn("", c.target_index)
        self.assertIs(c.target_index["stock"].lane, lanes["27b"])
        self.assertIs(c.target_index["flash-unsloth-iq3"].lane, lanes["flash-unsloth"])

    def test_immutable_snapshot(self):
        c = self.catalog()
        with self.assertRaises(FrozenInstanceError):
            c.lanes[0].flags = False
        with self.assertRaises(TypeError):
            c.target_index["other"] = c.target_index["stock"]
        with self.assertRaises(TypeError):
            c.ca_map["CA01"] = ()
        with self.assertRaises(ValueError):
            replace(c.lanes[0], targets=["stock"])
        with self.assertRaises(ValueError):
            replace(c, lanes=list(c.lanes))

    def test_duplicate_lane_key(self):
        self.reject(self.mutate(b'"flash": {', b'"27b": {'), "DUPLICATE_KEY")

    def test_duplicate_field_key(self):
        self.reject(self.mutate(b'"flags": True,', b'"flags": True, "flags": True,'), "DUPLICATE_KEY")

    def test_duplicate_targets_within_lane(self):
        self.reject(self.mutate(b'"stock", "uncensored",', b'"stock", "stock",'), "DUPLICATE_TARGET")

    def test_duplicate_targets_across_lanes(self):
        self.reject(self.mutate(b'("flash", "flash-nvda"', b'("stock", "flash-nvda"'), "DUPLICATE_TARGET")

    def test_field_set_strict(self):
        self.reject(self.mutate(b'"flags": True,', b'"extra": True,'), "LANE_FIELDS")
        self.reject(self.mutate(b'"flags": True,', b''), "LANE_FIELDS")

    def test_unsupported_pair(self):
        self.reject(self.mutate(b'"engine": "sglang"', b'"engine": "alien"'),
                    "ENGINE_KIND", ResultStatus.UNSUPPORTED)

    def test_boolean_and_ports_type(self):
        self.reject(self.mutate(b'"flags": True', b'"flags": 1'), "FIELD_BOOL")
        for invalid in (b'True', b'0', b'65536'):
            with self.subTest(invalid=invalid):
                self.reject(self.mutate(b'TEXT_PORT = 30000', b'TEXT_PORT = ' + invalid), "TEXT_PORT")
        self.reject(self.mutate(b'(TEXT_PORT,)', b'(30001,)'), "TEXT_PORT")
        self.reject(self.mutate(b'(30032, 30034)', b'(30032, 30032)'), "DUPLICATE_PORT")

    def test_heavy_policy_and_side_switch(self):
        self.reject(self.mutate(b'("fp8", "uncensored-fp8")', b'("not-a-target",)'), "HEAVY_POLICY")
        self.reject(self.mutate(b'"targets": (), "heavy_64": ()', b'"targets": ("fake",), "heavy_64": ()'),
                    "SWITCH_GROUP")

    def test_nonliteral_forms(self):
        for bad in (b'bad()', b'obj.attr', b'UNDECLARED', b'[1]', b'(x for x in ())', b'1+2'):
            with self.subTest(bad=bad):
                self.reject(self.mutate(b'TEXT_PORT = 30000', b'TEXT_PORT = ' + bad), "NON_LITERAL")
        self.reject(self.mutate(b'LANES = {', b'LANES = {**OTHER,'), "DICT_KEY")

    def test_top_level_execution_rejected(self):
        for statement in (b'import os', b'open("private")', b'TEXT_PORT += 1', b'TEXT_PORT = 30000',
                          b'LANES = {}', b'if True:\n    LANES = {}', b'@run\ndef lanes(): pass'):
            with self.subTest(statement=statement):
                self.reject(self.raw + b"\n" + statement + b"\n", "TOP_LEVEL_STATEMENT")

    def test_syntax_encoding_and_limits(self):
        self.reject(b'\xff', "SOURCE_ENCODING")
        self.reject(b'\xef\xbb\xbf' + self.raw, "SOURCE_ENCODING")
        self.reject(b'LANES = {', "SOURCE_SYNTAX")
        self.reject(b' ' * (MAX_BYTES + 1), "INPUT_LIMIT")
        self.reject(b'TEXT_PORT = ' + b'(' * 36 + b'1' + b',)' * 36, "DEPTH_LIMIT")
        self.reject(b'TEXT_PORT = 30000\nLANES = {"x":"' + b'a' * 65537 + b'"}', "STRING_LIMIT")
        self.reject(b'TEXT_PORT = 9223372036854775808', "INTEGER_RANGE")

    def test_missing_declarations(self):
        self.reject(b'TEXT_PORT = 30000', "MISSING_DECLARATION")
        self.reject(b'LANES = {}', "TOP_LEVEL_STATEMENT")

    def test_wrong_pin_or_changed_content_is_stale(self):
        result = self.read(self.mutate(b'"27b": {', b'"renamed": {'))
        self.assertEqual((result.status, result.issue.code), (ResultStatus.STALE, "SOURCE_BLOB_MISMATCH"))
        result = self.read(source=DeclarationSource(replace(self.pin, source_sha="a"*40), self.raw))
        self.assertEqual((result.status, result.issue.code), (ResultStatus.STALE, "SOURCE_PIN_MISMATCH"))
        with self.assertRaises(ValueError):
            replace(self.pin, source_path="../secret")

    def test_reader_failures_and_error_redaction(self):
        reader = Mock()
        for error, status in ((PermissionError("PRIVATE"), ResultStatus.UNKNOWN),
                              (RuntimeError("PRIVATE"), ResultStatus.FAILED)):
            reader.read.side_effect = error
            result = load_catalog(reader, self.pin)
            self.assertEqual(result.status, status)
            self.assertIsNone(result.value)
            self.assertNotIn("PRIVATE", repr(result))
        reader.read.side_effect = None
        reader.read.return_value = None
        self.assertEqual(load_catalog(reader, self.pin).status, ResultStatus.UNKNOWN)
        reader.read.return_value = DeclarationSource(self.pin, bytearray(self.raw))
        self.assertEqual(load_catalog(reader, self.pin).issue.code, "INPUT_TYPE")

    def test_no_execution_or_io_and_helpers_inert(self):
        raw = self.raw.replace(b'return tuple(lane for lane, f in LANES.items() if all(f[k] == v for k, v in fields.items()))',
                               b'return open("PRIVATE")')
        self.assertNotEqual(raw, self.raw)
        pin = replace(self.pin, source_blob=blob(raw))
        reader = Mock()
        reader.read.return_value = DeclarationSource(pin, raw)
        with patch("builtins.open", side_effect=AssertionError), \
             patch("builtins.eval", side_effect=AssertionError), \
             patch("builtins.exec", side_effect=AssertionError), \
             patch("os.system", side_effect=AssertionError), \
             patch("subprocess.run", side_effect=AssertionError), \
             patch("socket.socket", side_effect=AssertionError):
            result = load_catalog(reader, pin)
        self.assertEqual(result.status, ResultStatus.OK)


if __name__ == "__main__":
    unittest.main()
