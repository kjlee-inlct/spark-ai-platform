"""고정 Lane 선언을 실행하지 않고 읽는 immutable 호환 Catalog."""
from __future__ import annotations

import ast
import hashlib
import re
from dataclasses import dataclass, field
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping, Protocol

from core.contracts.recipe import (
    INT_MAX, INT_MIN, MAX_BYTES, MAX_DEPTH, MAX_NODES, MAX_STRING,
    Result, ResultStatus, ValidationIssue,
)


class AdapterGroup(StrEnum):
    CA01 = "CA01"
    CA02 = "CA02"
    CA03 = "CA03"
    CA04 = "CA04"
    CA05 = "CA05"
    CA06 = "CA06"
    CA07 = "CA07"
    CA08 = "CA08"


class ExecutionGroup(StrEnum):
    GPU_SWITCH = "GPU_SWITCH"
    GPU_SIDE = "GPU_SIDE"
    CPU_SIDE = "CPU_SIDE"


# 제품 인벤토리가 아니라 인정된 engine/kind 분류 규칙이다.
_GROUPS = MappingProxyType({
    ("sglang", "text"): (AdapterGroup.CA01, ExecutionGroup.GPU_SWITCH),
    ("vllm", "text"): (AdapterGroup.CA02, ExecutionGroup.GPU_SWITCH),
    ("llamacpp", "text"): (AdapterGroup.CA03, ExecutionGroup.GPU_SWITCH),
    ("llamacpp", "transcribe"): (AdapterGroup.CA03, ExecutionGroup.GPU_SWITCH),
    ("tensorfold", "text"): (AdapterGroup.CA04, ExecutionGroup.GPU_SWITCH),
    ("diffusion", "image"): (AdapterGroup.CA05, ExecutionGroup.GPU_SWITCH),
    ("diffusion", "video"): (AdapterGroup.CA05, ExecutionGroup.GPU_SWITCH),
    ("torch", "embed"): (AdapterGroup.CA06, ExecutionGroup.CPU_SIDE),
    ("sglang", "ocr"): (AdapterGroup.CA07, ExecutionGroup.GPU_SIDE),
    ("own", "speech"): (AdapterGroup.CA08, ExecutionGroup.CPU_SIDE),
})
_FIELDS = frozenset({"unit", "installer", "flags", "kind", "engine", "b12x",
                     "targets", "heavy_64", "served", "provider", "ports", "fits_64", "title"})
_TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}")
_SHA = re.compile(r"[0-9a-f]{40}")


class _Rejected(ValueError):
    def __init__(self, code: str, status: ResultStatus = ResultStatus.INVALID):
        super().__init__(code)
        self.code, self.status = code, status


def _require(condition: bool, code: str) -> None:
    if not condition:
        raise _Rejected(code)


def _token(value: object) -> bool:
    return type(value) is str and _TOKEN.fullmatch(value) is not None


def _port(value: object) -> bool:
    return type(value) is int and 1 <= value <= 65535


def _string(value: object) -> bool:
    return (type(value) is str and 0 < len(value) <= MAX_STRING
            and not any(ord(c) < 32 or 0xD800 <= ord(c) <= 0xDFFF for c in value))


@dataclass(frozen=True, slots=True)
class SourceProvenance:
    """호출자가 검증한 Git commit/path/blob pin. 자체 원격 증명은 수행하지 않는다."""
    source_sha: str
    source_blob: str
    source_path: str = "lanes/lane_registry.py"

    def __post_init__(self) -> None:
        _require(all(type(s) is str and _SHA.fullmatch(s) for s in
                     (self.source_sha, self.source_blob)), "SOURCE_PIN")
        _require(type(self.source_path) is str and self.source_path == "lanes/lane_registry.py",
                 "SOURCE_PATH")


@dataclass(frozen=True, slots=True)
class DeclarationSource:
    provenance: SourceProvenance
    raw: bytes


class DeclarationReader(Protocol):
    def read(self, expected: SourceProvenance) -> DeclarationSource | None: ...


@dataclass(frozen=True, slots=True)
class LegacyLaneDescriptor:
    lane_id: str
    unit: str
    installer: str
    flags: bool
    engine_family: str
    kind: str
    b12x: bool
    targets: tuple[str, ...]
    heavy_64: tuple[str, ...]
    served: str | None
    provider: str | None
    declared_ports: tuple[int, ...]
    fits_64: bool
    title: str | None
    provenance: SourceProvenance
    adapter_group: AdapterGroup = field(init=False)
    execution_group: ExecutionGroup = field(init=False)

    def __post_init__(self) -> None:
        _require(type(self.provenance) is SourceProvenance, "SOURCE_PIN")
        _require(all(_token(x) for x in (self.lane_id, self.unit, self.installer,
                                         self.engine_family, self.kind)), "FIELD_TOKEN")
        _require(self.unit.endswith(".service") and self.installer.endswith(".sh"), "FIELD_PATH")
        _require(all(type(x) is bool for x in (self.flags, self.b12x, self.fits_64)), "FIELD_BOOL")
        pair = _GROUPS.get((self.engine_family, self.kind))
        if pair is None:
            raise _Rejected("ENGINE_KIND", ResultStatus.UNSUPPORTED)
        adapter, execution = pair
        object.__setattr__(self, "adapter_group", adapter)
        object.__setattr__(self, "execution_group", execution)
        for items in (self.targets, self.heavy_64):
            _require(type(items) is tuple and all(_token(x) for x in items), "FIELD_TARGETS")
            _require(len(set(items)) == len(items), "DUPLICATE_TARGET")
        _require(bool(self.targets) == (execution is ExecutionGroup.GPU_SWITCH), "SWITCH_GROUP")
        _require(set(self.heavy_64) <= set(self.targets) and (not self.heavy_64 or self.fits_64),
                 "HEAVY_POLICY")
        _require(not self.b12x or self.engine_family == "vllm", "B12X_FAMILY")
        _require(all(x is None or _token(x) for x in (self.served, self.provider)), "FIELD_ALIAS")
        _require(self.title is None or _string(self.title), "FIELD_TITLE")
        _require(type(self.declared_ports) is tuple and all(_port(p) for p in self.declared_ports),
                 "FIELD_PORTS")
        _require(len(set(self.declared_ports)) == len(self.declared_ports), "DUPLICATE_PORT")
        _require(len(self.declared_ports) == (2 if self.kind in {"ocr", "speech"} else 1),
                 "PORT_COUNT")

    @property
    def source_sha(self) -> str:
        return self.provenance.source_sha

    @property
    def source_blob(self) -> str:
        return self.provenance.source_blob


@dataclass(frozen=True, slots=True)
class LegacyTargetDescriptor:
    target: str
    lane: LegacyLaneDescriptor

    def __post_init__(self) -> None:
        _require(type(self.lane) is LegacyLaneDescriptor and _token(self.target)
                 and self.target in self.lane.targets, "TARGET_MEMBERSHIP")

    @property
    def lane_id(self) -> str:
        return self.lane.lane_id

    @property
    def declared_fits_64(self) -> bool:
        """선언상 정책일 뿐 현재 장비의 admission 증거가 아니다."""
        return self.lane.fits_64 and self.target not in self.lane.heavy_64


@dataclass(frozen=True, slots=True)
class LegacyCatalog:
    lanes: tuple[LegacyLaneDescriptor, ...]
    provenance: SourceProvenance
    text_port: int
    target_index: Mapping[str, LegacyTargetDescriptor] = field(init=False)
    ca_map: Mapping[AdapterGroup, tuple[LegacyLaneDescriptor, ...]] = field(init=False)

    def __post_init__(self) -> None:
        _require(type(self.provenance) is SourceProvenance and _port(self.text_port), "SOURCE_SHAPE")
        _require(type(self.lanes) is tuple and bool(self.lanes), "LANE_SHAPE")
        ids: set[str] = set()
        units: set[str] = set()
        index: dict[str, LegacyTargetDescriptor] = {}
        groups: dict[AdapterGroup, list[LegacyLaneDescriptor]] = {}
        for lane in self.lanes:
            _require(type(lane) is LegacyLaneDescriptor and lane.provenance == self.provenance,
                     "LANE_PROVENANCE")
            _require(lane.lane_id not in ids and lane.unit not in units, "DUPLICATE_LANE")
            ids.add(lane.lane_id)
            units.add(lane.unit)
            _require(lane.kind != "text" or lane.declared_ports == (self.text_port,), "TEXT_PORT")
            groups.setdefault(lane.adapter_group, []).append(lane)
            for target in lane.targets:
                _require(target not in index, "DUPLICATE_TARGET")
                index[target] = LegacyTargetDescriptor(target, lane)
        object.__setattr__(self, "target_index", MappingProxyType(index))
        object.__setattr__(self, "ca_map", MappingProxyType({k: tuple(v) for k, v in groups.items()}))


def _bound_tree(tree: ast.AST) -> None:
    stack = [(tree, 1)]
    count = 0
    while stack:
        node, depth = stack.pop()
        count += 1
        _require(count <= MAX_NODES, "NODE_LIMIT")
        _require(depth <= MAX_DEPTH, "DEPTH_LIMIT")
        if isinstance(node, ast.Constant):
            value = node.value
            if type(value) is str:
                _require(len(value) <= MAX_STRING and not any(0xD800 <= ord(c) <= 0xDFFF for c in value),
                         "STRING_LIMIT")
            elif type(value) is int:
                _require(INT_MIN <= value <= INT_MAX, "INTEGER_RANGE")
        stack.extend((child, depth + 1) for child in ast.iter_child_nodes(node))


def _literal(node: ast.AST, text_port: int | None) -> object:
    if type(node) is ast.Constant and type(node.value) in (str, int, bool, type(None)):
        return node.value
    if type(node) is ast.Name and node.id == "TEXT_PORT" and text_port is not None:
        return text_port
    if type(node) is ast.Tuple:
        return tuple(_literal(x, text_port) for x in node.elts)
    if type(node) is ast.Dict:
        result: dict[str, object] = {}
        for key_node, value_node in zip(node.keys, node.values, strict=True):
            _require(type(key_node) is ast.Constant and type(key_node.value) is str, "DICT_KEY")
            key = key_node.value
            _require(key not in result, "DUPLICATE_KEY")
            result[key] = _literal(value_node, text_port)
        return result
    raise _Rejected("NON_LITERAL")


def _declarations(raw: bytes, provenance: SourceProvenance) -> LegacyCatalog:
    source = raw.decode("utf-8", errors="strict")
    _require(not source.startswith("\ufeff"), "SOURCE_ENCODING")
    tree = ast.parse(source, mode="exec")
    _bound_tree(tree)
    text_port: int | None = None
    lanes: dict[str, object] | None = None
    helpers: set[str] = set()
    for i, stmt in enumerate(tree.body):
        if i == 0 and type(stmt) is ast.Expr and type(stmt.value) is ast.Constant and type(stmt.value.value) is str:
            continue
        if type(stmt) is ast.Assign and len(stmt.targets) == 1 and type(stmt.targets[0]) is ast.Name:
            name = stmt.targets[0].id
            if name == "TEXT_PORT" and text_port is None and lanes is None and not helpers:
                value = _literal(stmt.value, None)
                _require(_port(value), "TEXT_PORT")
                text_port = value
                continue
            if name == "LANES" and text_port is not None and lanes is None and not helpers:
                value = _literal(stmt.value, text_port)
                _require(type(value) is dict and bool(value), "LANE_SHAPE")
                lanes = value
                continue
        # 기존 두 조회 helper의 body는 해석하지 않고 버린다. decorator/default/annotation도 실행되지 않는다.
        if (type(stmt) is ast.FunctionDef and lanes is not None and not stmt.decorator_list
                and stmt.name in {"lanes", "targets"} and stmt.name not in helpers):
            helpers.add(stmt.name)
            continue
        raise _Rejected("TOP_LEVEL_STATEMENT")
    _require(text_port is not None and lanes is not None, "MISSING_DECLARATION")
    descriptors = []
    for lane_id, values in lanes.items():
        _require(type(values) is dict and values.keys() == _FIELDS, "LANE_FIELDS")
        descriptors.append(LegacyLaneDescriptor(
            lane_id, values["unit"], values["installer"], values["flags"], values["engine"],
            values["kind"], values["b12x"], values["targets"], values["heavy_64"], values["served"],
            values["provider"], values["ports"], values["fits_64"], values["title"], provenance,
        ))
    return LegacyCatalog(tuple(descriptors), provenance, text_port)


def _failure(status: ResultStatus, code: str) -> Result[LegacyCatalog]:
    return Result(status, issue=ValidationIssue(code, "$.legacy", "Legacy declaration rejected"))


def load_catalog(reader: DeclarationReader, expected: SourceProvenance) -> Result[LegacyCatalog]:
    """주입 reader의 bytes를 검증한다. 파일/네트워크/실행 권한을 획득하지 않는다."""
    if type(expected) is not SourceProvenance:
        return _failure(ResultStatus.INVALID, "SOURCE_PIN")
    try:
        source = reader.read(expected)
    except OSError:
        return _failure(ResultStatus.UNKNOWN, "SOURCE_UNAVAILABLE")
    except Exception:
        return _failure(ResultStatus.FAILED, "SOURCE_READER_FAILED")
    if source is None:
        return _failure(ResultStatus.UNKNOWN, "SOURCE_UNAVAILABLE")
    try:
        _require(type(source) is DeclarationSource and type(source.provenance) is SourceProvenance,
                 "SOURCE_SHAPE")
        _require(type(source.raw) is bytes, "INPUT_TYPE")
        _require(len(source.raw) <= MAX_BYTES, "INPUT_LIMIT")
        if source.provenance != expected:
            return _failure(ResultStatus.STALE, "SOURCE_PIN_MISMATCH")
        blob = hashlib.sha1(b"blob " + str(len(source.raw)).encode("ascii") + b"\0" + source.raw,
                            usedforsecurity=False).hexdigest()
        if blob != expected.source_blob:
            return _failure(ResultStatus.STALE, "SOURCE_BLOB_MISMATCH")
        return Result(ResultStatus.OK, _declarations(source.raw, expected))
    except _Rejected as exc:
        return _failure(exc.status, exc.code)
    except UnicodeError:
        return _failure(ResultStatus.INVALID, "SOURCE_ENCODING")
    except RecursionError:
        return _failure(ResultStatus.INVALID, "DEPTH_LIMIT")
    except (SyntaxError, ValueError):
        return _failure(ResultStatus.INVALID, "SOURCE_SYNTAX")
