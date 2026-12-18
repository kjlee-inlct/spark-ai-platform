"""Explicit, immutable engine plugin catalog.

Only the trusted composition root supplies Python callbacks. A recipe cannot
import, install, enable or replace a plugin. This is not runtime authority.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Callable

from core.contracts.engine import EngineDescriptor, failure, is_id, is_uint, require
from core.contracts.engine_ports import EngineAdapter
from core.contracts.recipe import ExtensionValidator, ExtensionValidators, RecipeBody, Result, ResultStatus

CONTRACT_VERSION = 1
OPERATIONS = (
    "discover", "capabilities", "validate_recipe", "estimate_resources",
    "build_launch_plan", "observe", "health", "generation_probe", "stop_plan",
    "collect_metrics",
)


class PluginState(StrEnum):
    EXPERIMENTAL = "EXPERIMENTAL"
    ACTIVE = "ACTIVE"
    DEPRECATED = "DEPRECATED"
    DISABLED = "DISABLED"
    RETIRED = "RETIRED"


@dataclass(frozen=True, slots=True)
class EnginePlugin:
    """Versioned registration; metadata may remain after code retirement."""
    family: str
    adapter_version: str
    extension_schema_version: int
    contract_version: int
    state: PluginState
    validator: ExtensionValidator | None
    factory: Callable[[EngineDescriptor], EngineAdapter] | None

    def __post_init__(self):
        require(is_id(self.family) and is_id(self.adapter_version), "PLUGIN_ID")
        require(is_uint(self.extension_schema_version) and self.extension_schema_version > 0
                and is_uint(self.contract_version) and self.contract_version > 0,
                "PLUGIN_VERSION")
        require(type(self.state) is PluginState, "PLUGIN_STATE")
        require((self.validator is None or callable(self.validator))
                and (self.factory is None or callable(self.factory)), "PLUGIN_CALLBACK")
        if self.state in (PluginState.ACTIVE, PluginState.EXPERIMENTAL):
            require(self.validator is not None and self.factory is not None,
                    "PLUGIN_CALLBACK_REQUIRED")
        if self.state is PluginState.RETIRED:
            require(self.factory is None, "RETIRED_FACTORY")


@dataclass(frozen=True, slots=True)
class PluginCatalog:
    """Immutable, caller-owned snapshot. Replace explicitly, never hot-reload.

    Admission checks here apply to new adapter selection, not the authority to
    launch or mutate a workload. Historical records are independent of this
    catalog. A retained parser is read-only and does not enable a plugin.
    """
    entries: tuple[EnginePlugin, ...]

    def __post_init__(self):
        require(type(self.entries) is tuple and all(type(p) is EnginePlugin for p in self.entries),
                "PLUGIN_ENTRIES")
        keys = tuple((p.family, p.adapter_version) for p in self.entries)
        require(len(set(keys)) == len(keys), "PLUGIN_DUPLICATE")

    def describe(self, family: str, adapter_version: str) -> Result[EnginePlugin]:
        if not is_id(family) or not is_id(adapter_version):
            return failure(ResultStatus.INVALID, "PLUGIN_ID")
        for plugin in self.entries:
            if (plugin.family, plugin.adapter_version) == (family, adapter_version):
                return Result(ResultStatus.OK, plugin)
        return failure(ResultStatus.UNSUPPORTED, "PLUGIN_UNREGISTERED")

    @staticmethod
    def _eligible(plugin: EnginePlugin, include_experimental: bool) -> bool:
        return (plugin.contract_version == CONTRACT_VERSION
                and (plugin.state is PluginState.ACTIVE
                     or (include_experimental and plugin.state is PluginState.EXPERIMENTAL)))

    def resolve(self, descriptor: EngineDescriptor, *,
                include_experimental: bool = False) -> Result[EngineAdapter]:
        """Construct a pure adapter for this exact immutable descriptor."""
        if type(descriptor) is not EngineDescriptor or type(include_experimental) is not bool:
            return failure(ResultStatus.INVALID, "PLUGIN_RESOLVE_INPUT")
        found = self.describe(descriptor.family, descriptor.adapter_version)
        if found.status is not ResultStatus.OK:
            return Result(found.status, issue=found.issue)
        plugin = found.value
        if plugin.contract_version != CONTRACT_VERSION:
            return failure(ResultStatus.UNSUPPORTED, "PLUGIN_CONTRACT_VERSION")
        if not self._eligible(plugin, include_experimental):
            return failure(ResultStatus.BLOCKED, "PLUGIN_STATE_BLOCKED")
        try:
            adapter = plugin.factory(descriptor)
            if (getattr(adapter, "descriptor", None) != descriptor
                    or not all(callable(getattr(adapter, name, None)) for name in OPERATIONS)):
                return failure(ResultStatus.INVALID, "PLUGIN_FACTORY_MISMATCH")
        except Exception:
            return failure(ResultStatus.FAILED, "PLUGIN_FACTORY_FAILED")
        return Result(ResultStatus.OK, adapter)

    def _validators(self, *, historical: bool, include_experimental: bool) -> ExtensionValidators:
        # P1.1 dispatch is by family/schema, whereas plugins are by
        # family/adapter version. Group only the eligible entries, then dispatch
        # again on the exact declared adapter version, without fallback.
        selected = tuple(p for p in self.entries if p.validator is not None
                         and (historical or self._eligible(p, include_experimental)))
        keys = sorted({(p.family, p.extension_schema_version) for p in selected})

        def callback_for(family: str, schema_version: int):
            candidates = tuple(p for p in selected
                               if (p.family, p.extension_schema_version) == (family, schema_version))

            def validate(body: RecipeBody) -> bool:
                if type(body) is not RecipeBody:
                    return False
                try:
                    engine = body.fields["engine"]
                    ext = body.fields["extensions"]
                    if (engine["family"] != family or ext["family"] != family
                            or type(ext["schema_version"]) is not int
                            or ext["schema_version"] != schema_version):
                        return False
                    for plugin in candidates:
                        if engine["adapter_version"] == plugin.adapter_version:
                            return plugin.validator(body) is True
                except Exception:
                    # Never surface callback input or exception text.
                    return False
                return False

            return validate

        return ExtensionValidators(tuple((f, v, callback_for(f, v)) for f, v in keys))

    def new_recipe_validators(self, *, include_experimental: bool = False) -> ExtensionValidators:
        require(type(include_experimental) is bool, "PLUGIN_EXPERIMENTAL_POLICY")
        return self._validators(historical=False, include_experimental=include_experimental)

    def historical_validators(self) -> ExtensionValidators:
        """Read-only revalidation of retained schemas; not for new admission."""
        return self._validators(historical=True, include_experimental=False)
