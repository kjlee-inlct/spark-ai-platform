"""메모리 상한에 쓰이는 순수 정수 연산. IO/실제 할당 없음."""
from __future__ import annotations

from decimal import Decimal

from core.compatibility.legacy_catalog import LegacyCatalog
from core.compatibility.legacy_profiles import (
    ROOT, ProfileSource, ProfileSourcePin, check_recipe_context, load_profile_rules,
    resolve_profile, resolve_target,
)
from core.contracts.engine import is_digest, is_id, is_uint, require
from core.contracts.recipe import INT_MAX, Result, ResultStatus, ValidationIssue
from dashboard import recipes
from .memory_types import (
    STANDARD_PHASES, ComponentKind, ComponentSemantics, DemandEstimate, LegacyMemoryInput,
    MemoryComponent, MemoryPolicy, MemoryProfileKey, OverlapKind, OverlapProof,
    overlap_member_digest,
)


def resolve_legacy_memory_input(catalog: LegacyCatalog, sources: tuple[ProfileSource, ...],
                                expected: tuple[ProfileSourcePin, ...], target: str,
                                mode: str, memory_class: str) -> Result[LegacyMemoryInput]:
    """P1.3 pin/selection과 원본 dashboard recipe를 재사용하는 읽기 전용 입력 경계.

    SGLang builtin과 vLLM/llama.cpp installer의 엔진별 선언만 수용한다.
    선언 class/fraction/GMU는 물리 용량, byte 상한 또는 MemoryProfileKey가
    아니다. 생략된 flag는 생략 상태 유지; 설치 및 실행 상태는 확인하지 않는다.
    """
    rules = load_profile_rules(catalog, sources, expected)
    if rules.status is not ResultStatus.OK:
        return Result(rules.status, issue=rules.issue)
    selected = resolve_target(target, catalog)
    if selected.status is not ResultStatus.OK:
        return Result(selected.status, issue=selected.issue)
    profile = resolve_profile(selected.value, mode, memory_class, catalog, rules.value)
    if profile.status is not ResultStatus.OK:
        return Result(profile.status, issue=profile.issue)
    lane = selected.value.descriptor.lane_id
    family = selected.value.descriptor.lane.engine_family
    if lane not in ("27b", "flash", "flash-local", "flash-unsloth"):
        return Result(ResultStatus.UNSUPPORTED, issue=ValidationIssue(
            "MEMORY_RECIPE_LANE_UNSUPPORTED", "$.memory", "No connected installer declaration"))
    # 위 load_profile_rules에서 raw bytes와 모든 pin을 이미 대조했다.
    by_path = {part.pin.path: part.raw.decode("utf-8") for part in sources}
    try:
        if lane in ("flash-local", "flash-unsloth"):
            declared = profile.value
            tokens, requests = declared.context_tokens, declared.concurrency
            require(type(tokens) is int and tokens > 0 and type(requests) is int
                    and requests > 0, "MEMORY_PROFILE_DECLARATION")
            assigns = recipes.parse_assignments(by_path[declared.source.path])
            if lane == "flash-local" and family == "vllm":
                # 원본 render_unit의 __MAXLEN__/__SEQS__/__GMU__ 치환 선언.
                gmu = Decimal(assigns["FLASH_LOCAL_GMU"]) * 10_000
                require(gmu.is_finite() and 0 < gmu <= 10_000
                        and gmu == gmu.to_integral_value(), "MEMORY_GMU_DECLARATION")
                return Result(ResultStatus.OK, LegacyMemoryInput(
                    declared, declared.source,
                    {"max_model_len": tokens, "max_num_seqs": requests,
                     "gpu_memory_utilization": float(gmu / 10_000)}, {}, None,
                    engine_family=family, gpu_memory_utilization_bp=int(gmu),
                    context_conditional=(mode == "1m")))
            require(lane == "flash-unsloth" and family == "llamacpp",
                    "MEMORY_ENGINE_FAMILY")
            # 원본은 shared window를 거절한다. -c = 요청별 context * slots.
            require(assigns["FLASH_UNSLOTH_SHARED"] == "0", "MEMORY_SHARED_WINDOW")
            kv = assigns["FLASH_UNSLOTH_IQ3_KV" if target == "flash-unsloth-iq3"
                         else "FLASH_UNSLOTH_KV"]
            factor = assigns["FLASH_UNSLOTH_YARN"]
            require(kv in ("", "f16", "q8_0"), "MEMORY_KV_DECLARATION")
            if mode == "1m":
                kv, factor = "q8_0", "4"  # 원본 render_unit의 1m override
            serve = {"ctx_size": checked_mul(tokens, requests), "parallel": requests}
            if kv:
                serve.update(cache_type_k=kv, cache_type_v=kv)
            if factor:
                require(factor.isascii() and factor.isdecimal() and not factor.startswith("0")
                        and 2 <= int(factor) <= INT_MAX, "MEMORY_YARN_DECLARATION")
                serve.update(rope_scaling="yarn", yarn_orig_ctx=262144, rope_scale=int(factor))
            return Result(ResultStatus.OK, LegacyMemoryInput(
                declared, declared.source, serve, {}, None, engine_family=family))
        require(family == "sglang", "MEMORY_ENGINE_FAMILY")
        assigns = recipes.parse_assignments(by_path[ROOT])
        tier = assigns.get("FLASH_TIER") if lane == "flash" else None
        if lane == "flash" and tier not in recipes.TIER_ARGS:
            return Result(ResultStatus.UNKNOWN, issue=ValidationIssue(
                "MEMORY_FLASH_TIER_UNKNOWN", "$.memory", "Explicit installer tier missing or unknown"))
        recipe = recipes.builtin(target, assigns,
                                 {profile.value.source.path.rsplit("/", 1)[-1]:
                                  by_path[profile.value.source.path]}, context_mode=mode)
        if (recipes.validate(recipe) or recipe["id"] != target or recipe["lane"] != lane
                or recipe["engine"]["family"] != "sglang"):
            raise ValueError("recipe validation")
        serve = recipe["serve"]
        context = check_recipe_context(profile.value, serve)
        if context.status is not ResultStatus.OK:
            return Result(context.status, issue=context.issue)
        ple_budget = None
        if lane == "flash":
            # P1.3의 partial profile(None)은 설치 상태를 알 수 없다는 의미로 유지.
            # 기존 tier table/parser를 재사용해 builtin 치환의 선언값을 대조한다.
            tier_serve = recipes.profile_from_text(recipes.TIER_ARGS[tier])["serve"]
            if (type(tier_serve.get("max_running_requests")) is not int
                    or type(serve.get("max_running_requests")) is not int
                    or any(serve.get(k) != v for k, v in tier_serve.items())
                    or type(serve.get("page_size")) is not int
                    or serve.get("ple_offload_backend") != "file"
                    or recipe["switches"].get("--ple-offload-embedding") is not True):
                raise ValueError("flash declaration mismatch")
            raw_budget = assigns.get("PLE_RSS_BUDGET_GB")
            if (type(raw_budget) is not str or not raw_budget.isascii()
                    or not raw_budget.isdecimal() or len(raw_budget) > 9
                    or recipe["env"].get("SGLANG_QWEN4_PLE_FILE_RSS_BUDGET_GB") != raw_budget
                    or int(raw_budget) <= 0):
                raise ValueError("PLE declaration mismatch")
            ple_budget = int(raw_budget)
            if Decimal(str(serve["mem_fraction"])) != Decimal(assigns["FLASH_MEM_FRACTION"]):
                raise ValueError("flash fraction mismatch")
        elif (type(serve.get("max_running_requests")) is not int
                or serve.get("max_running_requests") != profile.value.concurrency):
            raise ValueError("concurrency mismatch")
        # 원본 validator가 범위를 검증한 SGLang fraction만 정확한 bp로 변환한다.
        fraction = Decimal(str(serve["mem_fraction"])) * 10_000
        if not fraction.is_finite() or fraction != fraction.to_integral_value():
            raise ValueError("fraction precision")
        return Result(ResultStatus.OK, LegacyMemoryInput(
            profile.value, rules.value.root_pin, serve, recipe["switches"], int(fraction),
            tier, ple_budget))
    except (KeyError, TypeError, ValueError, ArithmeticError):
        return Result(ResultStatus.INVALID, issue=ValidationIssue(
            "MEMORY_RECIPE_DECLARATION", "$.memory", "Legacy recipe input rejected"))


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


def _failure(status: ResultStatus, code: str) -> Result[DemandEstimate]:
    return Result(status, issue=ValidationIssue(code, "$.memory", code))


def _sum(values) -> int:
    total = 0
    for value in values:
        total = checked_add(total, value)
    return total


def summarize_demand(policy: MemoryPolicy, key: MemoryProfileKey, plan_input_digest: str,
                     architecture: str, domain_id: str, phases: tuple[str, ...],
                     components: tuple[MemoryComponent, ...],
                     proofs: tuple[OverlapProof, ...] = ()) -> Result[DemandEstimate]:
    """합성 단일 UMA pool 상한. 미입증 lifetime은 모든 phase에서 동시 존재로 처리.

    명시적 evidence reference는 identity/coverage를 대조하는 입력 계약이며,
    증거 원문 검증, 실측 인증, profile mode 선택 및 admission은 이 함수의 책임이 아니다.
    """
    try:
        require(type(policy) is MemoryPolicy and type(key) is MemoryProfileKey
                and is_digest(plan_input_digest) and is_id(architecture) and is_id(domain_id),
                "MEMORY_DEMAND_ID")
        require(type(phases) is tuple and 0 < len(phases) <= 256
                and all(is_id(p) for p in phases) and len(set(phases)) == len(phases),
                "MEMORY_PHASES")
        require(type(components) is tuple and len(components) <= 256
                and all(type(c) is MemoryComponent for c in components)
                and len({c.component_id for c in components}) == len(components),
                "MEMORY_COMPONENTS")
        require(type(proofs) is tuple and len(proofs) <= 128
                and all(type(p) is OverlapProof for p in proofs), "MEMORY_PROOFS")
        if architecture not in policy.supported_arch:
            return _failure(ResultStatus.UNSUPPORTED, "MEMORY_ARCH_UNSUPPORTED")
        if not set(STANDARD_PHASES).issubset(phases):
            return _failure(ResultStatus.BLOCKED, "MEMORY_PHASE_COVERAGE")
        if {c.kind for c in components} != set(ComponentKind):
            return _failure(ResultStatus.BLOCKED, "MEMORY_COMPONENT_COVERAGE")
        for kind in ComponentKind:
            group = tuple(c for c in components if c.kind is kind)
            require(all(c.applicable for c in group) or
                    (len(group) == 1 and not group[0].applicable), "MEMORY_APPLICABILITY_CONFLICT")
        require(all(c.domain_id == domain_id for c in components), "MEMORY_DOMAIN_MISMATCH")
        active = {c.component_id: c for c in components if c.applicable}
        if not any(c.kind is ComponentKind.WEIGHTS for c in active.values()):
            return _failure(ResultStatus.BLOCKED, "MEMORY_WEIGHTS_REQUIRED")
        if key.draft_manifest_digest is not None and not any(
                c.kind is ComponentKind.DRAFT_WEIGHTS for c in active.values()):
            return _failure(ResultStatus.BLOCKED, "MEMORY_DRAFT_REQUIRED")
        if any(c.upper_bytes is None for c in active.values()):
            return _failure(ResultStatus.BLOCKED, "MEMORY_BOUND_UNKNOWN")
        phase_sets = {cid: set(phases if c.phases is None else c.phases) for cid, c in active.items()}
        require(all(s.issubset(phases) for s in phase_sets.values()), "MEMORY_PHASE_UNKNOWN")

        covered: set[str] = set()
        groups: list[tuple[OverlapProof, tuple[MemoryComponent, ...]]] = []
        for proof in proofs:
            ids = set(proof.member_ids)
            require(ids.issubset(active) and not ids.intersection(covered), "MEMORY_OVERLAP_COVERAGE")
            members = tuple(active[cid] for cid in proof.member_ids)
            require(proof.profile_digest == key.profile_digest
                    and proof.plan_input_digest == plan_input_digest
                    and proof.member_digest == overlap_member_digest(members), "MEMORY_OVERLAP_IDENTITY")
            if proof.kind is OverlapKind.SHARED:
                require(all(c.semantics is ComponentSemantics.ADDITIONAL for c in members)
                        and members[0].backing_id is not None
                        and all(c.backing_id == members[0].backing_id for c in members),
                        "MEMORY_SHARED_BACKING")
            else:
                parent = active[proof.parent_id]
                children = tuple(c for c in members if c.component_id != parent.component_id)
                require(parent.semantics is ComponentSemantics.INCLUSIVE
                        and all(c.semantics is ComponentSemantics.ADDITIONAL
                                and phase_sets[c.component_id].issubset(phase_sets[parent.component_id])
                                for c in children), "MEMORY_INCLUSIVE_LIFETIME")
                # 상한이 상세 자식들의 동시 상한 합을 덮는 경우에만 대체 허용.
                for phase in phase_sets[parent.component_id]:
                    require(parent.upper_bytes >= _sum(c.upper_bytes for c in children
                            if phase in phase_sets[c.component_id]), "MEMORY_INCLUSIVE_BOUND")
            covered.update(ids)
            groups.append((proof, members))
        if any(c.semantics is ComponentSemantics.INCLUSIVE and cid not in covered
               for cid, c in active.items()):
            return _failure(ResultStatus.BLOCKED, "MEMORY_INCLUSIVE_UNPROVEN")

        phase_bounds = []
        for phase in phases:
            total = _sum(c.upper_bytes for cid, c in active.items()
                         if cid not in covered and phase in phase_sets[cid])
            for proof, members in groups:
                if proof.kind is OverlapKind.SHARED:
                    bound = max((c.upper_bytes for c in members
                                 if phase in phase_sets[c.component_id]), default=0)
                else:
                    parent = active[proof.parent_id]
                    bound = parent.upper_bytes if phase in phase_sets[parent.component_id] else 0
                total = checked_add(total, bound)
            phase_bounds.append((phase, total))
        peak = max(bound for _, bound in phase_bounds)
        margin = max(policy.margin_bytes, ceil_basis_points(peak, policy.margin_bp))
        required = checked_add(peak, margin)
        return Result(ResultStatus.OK, DemandEstimate(key, policy.policy_digest, plan_input_digest,
                      policy.mode, architecture, domain_id, components, proofs, tuple(phase_bounds),
                      peak, margin, required, policy.scope))
    except ValueError as exc:
        return _failure(ResultStatus.INVALID, str(exc))
