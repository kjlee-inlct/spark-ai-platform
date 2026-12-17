"""명시적인 adapter 등록/선택. 자동 import, fallback 또는 실행 없음."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, TypeVar

from core.contracts.engine import failure, is_id, require
from core.contracts.recipe import Result, ResultStatus

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class AdapterRegistry(Generic[T]):
    """trusted composition root가 주입하는 exact family/version 등록표."""
    entries: tuple[tuple[str, str, T], ...]

    def __post_init__(self):
        require(type(self.entries) is tuple and all(
            type(item) is tuple and len(item) == 3 and is_id(item[0])
            and is_id(item[1]) and item[2] is not None for item in self.entries),
            "ADAPTER_ENTRY")
        require(len({item[:2] for item in self.entries}) == len(self.entries),
                "ADAPTER_DUPLICATE")

    def resolve(self, family: str, version: str) -> Result[T]:
        if not is_id(family) or not is_id(version):
            return failure(ResultStatus.INVALID, "ADAPTER_ID")
        for f, v, adapter in self.entries:
            if (f, v) == (family, version):
                return Result(ResultStatus.OK, adapter)
        return failure(ResultStatus.UNSUPPORTED, "ADAPTER_UNREGISTERED")
