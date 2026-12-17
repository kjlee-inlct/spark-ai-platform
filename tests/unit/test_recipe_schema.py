"""P1.1-2A: 구문/불변 입력 경계의 자체 합성 CPU 시험."""

import unittest
from dataclasses import FrozenInstanceError

from core.contracts.recipe import (
    MAX_BYTES, MAX_DEPTH, MAX_NODES, MAX_STRING, parse_strict_json,
)


class StrictJsonTests(unittest.TestCase):
    def reject(self, raw, code):
        result = parse_strict_json(raw)
        self.assertIsNone(result.value)
        self.assertIsNotNone(result.issue)
        self.assertEqual(result.issue.code, code)
        self.assertEqual(result.issue.field_path, "$")

    def test_immutable_nested_snapshot(self):
        result = parse_strict_json(b'{"a":[{"b":false},1,null]}')
        self.assertIsNone(result.issue)
        doc = result.value
        self.assertIs(doc.root["a"][0]["b"], False)
        self.assertEqual(doc.root["a"][1:], (1, None))
        with self.assertRaises(TypeError):
            doc.root["a"][0]["b"] = True
        with self.assertRaises(TypeError):
            doc.root["a"][0] = None
        with self.assertRaises(FrozenInstanceError):
            doc.root = {}

    def test_duplicate_keys_and_redaction(self):
        for raw in (b'{"private_marker":1,"private_marker":2}',
                    b'{"a":{"x":1,"x":2}}',
                    br'{"a":1,"\u0061":2}'):
            with self.subTest(raw=raw):
                self.reject(raw, "DUPLICATE_KEY")
                self.assertNotIn("private_marker", repr(parse_strict_json(raw)))

    def test_numbers(self):
        valid = parse_strict_json(b'{"min":-9223372036854775808,"max":9223372036854775807}')
        self.assertIsNone(valid.issue)
        for token in (b'9223372036854775808', b'-9223372036854775809', b'9'*5000):
            self.reject(b'{"x":'+token+b'}', "INTEGER_RANGE")
        for token in (b'1.0', b'1e0', b'NaN', b'Infinity', b'-Infinity'):
            self.reject(b'{"x":'+token+b'}', "NON_INTEGER_NUMBER")

    def test_unicode(self):
        self.reject(b'{"x":"\xff"}', "INVALID_UNICODE")
        self.reject(br'{"x":"\ud800"}', "INVALID_UNICODE")
        self.reject(br'{"\udfff":0}', "INVALID_UNICODE")
        self.reject(br'{"x":"e\u0301"}', "NON_NFC")
        self.reject(br'{"e\u0301":0}', "NON_NFC")
        self.assertIsNone(parse_strict_json('{"x":"é"}'.encode()).issue)
        self.assertIsNone(parse_strict_json(br'{"x":"\ud83d\ude00"}').issue)

    def test_root_and_malformed(self):
        self.reject("{}", "INPUT_TYPE")
        self.reject(bytearray(b"{}"), "INPUT_TYPE")
        for raw in (b'[]', b'null', b'1', b'true'):
            self.reject(raw, "ROOT_TYPE")
        for raw in (b'{', b'{}{}', b'{"a":}', b'}', b'\xef\xbb\xbf{}'):
            self.reject(raw, "INVALID_JSON")

    def test_limits(self):
        self.reject(b' '*(MAX_BYTES+1), "INPUT_LIMIT")
        self.reject(b'{"x":'+b'['*MAX_DEPTH+b'0'+b']'*MAX_DEPTH+b'}', "DEPTH_LIMIT")
        self.assertIsNone(parse_strict_json(b'{"x":'+b'['*(MAX_DEPTH-1)+b'0'+b']'*(MAX_DEPTH-1)+b'}').issue)
        self.reject(b'{"x":"'+b'a'*(MAX_STRING+1)+b'"}', "STRING_LIMIT")
        self.reject(b'{"'+b'a'*(MAX_STRING+1)+b'":0}', "STRING_LIMIT")
        self.reject(b'{"x":['+b'0,'*MAX_NODES+b'0]}', "NODE_LIMIT")
        self.assertIsNone(parse_strict_json(b'{"x":"'+b'a'*MAX_STRING+b'"}').issue)

    def test_depth_ignores_escaped_quotes_and_brackets(self):
        raw = br'{"x":"\"[[[[{{{{\\","y":1}'
        self.assertIsNone(parse_strict_json(raw).issue)


if __name__ == "__main__":
    unittest.main()
