"""Recipe 입력의 엄격한 JSON 경계. 구문 성공은 schema/운영 수용이 아니다."""

from __future__ import annotations

import json
import unicodedata
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

MAX_BYTES = 1024 * 1024
MAX_DEPTH = 32
MAX_NODES = 100_000
MAX_STRING = 65_536
INT_MIN = -(2**63)
INT_MAX = 2**63 - 1


@dataclass(frozen=True, slots=True)
class ValidationIssue:
    code: str
    field_path: str
    safe_message: str


@dataclass(frozen=True, slots=True)
class ParsedDocument:
    """구문 검증된 snapshot. ValidatedRecipe 또는 실행 권한이 아님."""
    root: Mapping[str, object]


@dataclass(frozen=True, slots=True)
class JsonResult:
    value: ParsedDocument | None
    issue: ValidationIssue | None


class _Rejected(ValueError):
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def _reject(code: str) -> None:
    raise _Rejected(code)


def _integer(token: str) -> int:
    # int() 자체의 환경별 digit 제한에 의존하지 않는다.
    if len(token.lstrip("-")) > 19:
        _reject("INTEGER_RANGE")
    value = int(token)
    if not INT_MIN <= value <= INT_MAX:
        _reject("INTEGER_RANGE")
    return value


def _noninteger(_: str) -> None:
    _reject("NON_INTEGER_NUMBER")


def _pairs(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            _reject("DUPLICATE_KEY")
        result[key] = value
    return result


def _string(value: str) -> str:
    if len(value) > MAX_STRING:
        _reject("STRING_LIMIT")
    if any(0xD800 <= ord(c) <= 0xDFFF for c in value):
        _reject("INVALID_UNICODE")
    if not unicodedata.is_normalized("NFC", value):
        _reject("NON_NFC")
    return value


def _depth_guard(text: str) -> None:
    """decoder 재귀 진입 전에 문자열 밖 container 깊이를 제한한다."""
    depth = 0
    quoted = escaped = False
    for char in text:
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char in "[{":
            depth += 1
            if depth > MAX_DEPTH:
                _reject("DEPTH_LIMIT")
        elif char in "]}":
            depth -= 1
            if depth < 0:
                _reject("INVALID_JSON")


def _freeze(root: object) -> object:
    count = 0

    def visit(value: object) -> object:
        nonlocal count
        count += 1
        if count > MAX_NODES:
            _reject("NODE_LIMIT")
        if isinstance(value, dict):
            # 키도 aggregate node 및 문자열 제한에 포함한다.
            return MappingProxyType({visit(k): visit(v) for k, v in value.items()})
        if isinstance(value, list):
            return tuple(visit(v) for v in value)
        if isinstance(value, str):
            return _string(value)
        return value

    return visit(root)


def parse_strict_json(raw: bytes) -> JsonResult:
    """UTF-8 bytes만 수용하고 입력 원문/키/값을 오류에 노출하지 않는다."""
    try:
        if type(raw) is not bytes:
            _reject("INPUT_TYPE")
        if len(raw) > MAX_BYTES:
            _reject("INPUT_LIMIT")
        text = raw.decode("utf-8", errors="strict")
        if text.startswith("\ufeff"):
            _reject("INVALID_JSON")
        _depth_guard(text)
        root = json.loads(
            text, object_pairs_hook=_pairs, parse_int=_integer,
            parse_float=_noninteger, parse_constant=_noninteger,
        )
        if not isinstance(root, dict):
            _reject("ROOT_TYPE")
        return JsonResult(ParsedDocument(_freeze(root)), None)
    except _Rejected as exc:
        code = exc.code
    except UnicodeError:
        code = "INVALID_UNICODE"
    except RecursionError:
        code = "DEPTH_LIMIT"
    except ValueError:
        code = "INVALID_JSON"
    return JsonResult(None, ValidationIssue(code, "$", "Recipe JSON input rejected"))
