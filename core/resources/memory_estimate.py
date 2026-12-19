"""메모리 상한에 쓰이는 순수 정수 연산. IO/실제 할당 없음."""
from __future__ import annotations

from core.contracts.engine import is_uint, require
from core.contracts.recipe import INT_MAX


def _uint(value: int) -> int:
    require(is_uint(value), "MEMORY_UINT")
    return value


def checked_add(left: int, right: int) -> int:
    left, right = _uint(left), _uint(right)
    require(left <= INT_MAX - right, "MEMORY_OVERFLOW")
    return left + right


def checked_mul(left: int, right: int) -> int:
    left, right = _uint(left), _uint(right)
    require(right == 0 or left <= INT_MAX // right, "MEMORY_OVERFLOW")
    return left * right


def ceil_div(value: int, divisor: int) -> int:
    value, divisor = _uint(value), _uint(divisor)
    require(divisor > 0, "MEMORY_DIVISOR")
    quotient, remainder = divmod(value, divisor)
    return checked_add(quotient, int(remainder != 0))


def align_up(value: int, alignment: int) -> int:
    return checked_mul(ceil_div(value, alignment), alignment)


def ceil_basis_points(value: int, basis_points: int) -> int:
    """0..10000 bp를 올림 적용. 최대 정수에서도 중간 overflow 방지."""
    value = _uint(value)
    require(is_uint(basis_points, 10_000), "MEMORY_BASIS_POINTS")
    quotient, remainder = divmod(value, 10_000)
    return checked_add(checked_mul(quotient, basis_points),
                       ceil_div(checked_mul(remainder, basis_points), 10_000))
